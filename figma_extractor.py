import io
import re
import time
import httpx
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FIGMA_API = "https://api.figma.com/v1"
FRAMES_DIR = Path("frames")

# Only analyze real screen frames — skip component/asset nodes
SKIP_TYPES = {"COMPONENT", "COMPONENT_SET", "VECTOR", "BOOLEAN_OPERATION", "STAR", "ELLIPSE", "POLYGON", "RECTANGLE", "LINE", "TEXT"}

HOTSPOT_COLORS = {
    "ON_CLICK": (99, 102, 241, 120),
    "ON_HOVER": (34, 197, 94, 120),
    "AFTER_TIMEOUT": (234, 179, 8, 120),
    "ON_DRAG": (249, 115, 22, 120),
}
DEFAULT_COLOR = (99, 102, 241, 120)


def parse_file_key(url: str) -> str:
    match = re.search(r"figma\.com/(?:proto|design|file)/([a-zA-Z0-9]+)", url)
    if not match:
        raise ValueError(f"Could not extract file key from URL: {url}")
    return match.group(1)


def parse_start_node_id(url: str) -> str | None:
    """
    Extract the prototype starting node ID from a Figma URL.
    Prefers starting-point-node-id (the true flow entry point) over node-id.
    Returns ID in colon format (e.g. 5276:429909) for Figma API compatibility.
    """
    # First priority: starting-point-node-id
    match = re.search(r"starting-point-node-id=([0-9A-Za-z%_:-]+)", url)
    if match:
        raw = match.group(1)
        decoded = raw.replace("%3A", ":").replace("%3a", ":").replace("-", ":")
        # Normalize: should be digits:digits
        parts = re.findall(r"\d+", decoded)
        if len(parts) >= 2:
            return f"{parts[0]}:{parts[1]}"

    # Fallback: node-id
    match = re.search(r"[?&]node-id=([0-9]+-[0-9]+|[0-9]+:[0-9]+)", url)
    if match:
        return match.group(1).replace("-", ":")

    return None


def _headers(token: str) -> dict:
    return {"X-Figma-Token": token}


def _get(client: httpx.Client, url: str, token: str, params: dict = None) -> dict:
    r = client.get(url, headers=_headers(token), params=params)
    if not r.is_success:
        raise ValueError(f"Figma API {r.status_code}: {r.text[:400]}")
    return r.json()


def _fetch_nodes_batch(client: httpx.Client, file_key: str, node_ids: list[str], token: str) -> dict[str, dict]:
    """
    Fetch multiple nodes in a single API call.
    Returns dict of node_id -> document node.
    node_ids should be in colon format.
    """
    colon_ids = [nid.replace("-", ":") for nid in node_ids]
    data = _get(client, f"{FIGMA_API}/files/{file_key}/nodes", token, params={"ids": ",".join(colon_ids)})
    nodes = data.get("nodes", {})
    result = {}
    for nid in colon_ids:
        entry = nodes.get(nid) or nodes.get(nid.replace(":", "-"))
        if entry and entry.get("document"):
            result[nid] = entry["document"]
    return result


def _collect_hotspots(node: dict, frame_bounds: dict) -> list[dict]:
    if node is None:
        return []
    hotspots = []
    interactions = node.get("interactions") or []
    if interactions:
        bbox = node.get("absoluteBoundingBox")
        if bbox:
            rel_x = bbox["x"] - frame_bounds["x"]
            rel_y = bbox["y"] - frame_bounds["y"]
            for interaction in interactions:
                if not interaction:
                    continue
                trigger = (interaction.get("trigger") or {}).get("type", "ON_CLICK")
                actions = interaction.get("actions") or []
                if not actions:
                    action = interaction.get("action") or {}
                    actions = [action] if action else []
                for action in actions:
                    if not action:
                        continue
                    dest_id = action.get("destinationId")
                    action_type = action.get("type") or ""
                    hotspots.append({
                        "node_name": node.get("name") or "Unnamed",
                        "trigger": trigger,
                        "action_type": action_type,
                        "destination_id": dest_id,
                        "x": rel_x,
                        "y": rel_y,
                        "width": bbox["width"],
                        "height": bbox["height"],
                    })
    for child in node.get("children") or []:
        if (child or {}).get("type") not in SKIP_TYPES:
            hotspots.extend(_collect_hotspots(child, frame_bounds))
    return hotspots


def _collect_destinations(node: dict) -> list[str]:
    """
    Collect all destination node IDs reachable from this frame's interactions.
    Follows any action with a destinationId regardless of action type,
    since Figma API uses varying types (NODE, NAVIGATE, OVERLAY, SWAP etc).
    """
    dest_ids = []
    for interaction in (node.get("interactions") or []):
        if not interaction:
            continue
        actions = interaction.get("actions") or []
        if not actions:
            action = interaction.get("action") or {}
            actions = [action] if action else []
        for action in actions:
            if not action:
                continue
            dest_id = action.get("destinationId")
            if dest_id:
                dest_ids.append(dest_id)
    for child in node.get("children") or []:
        if child and child.get("type") not in SKIP_TYPES:
            dest_ids.extend(_collect_destinations(child))
    return dest_ids


def _iter_all_nodes(node: dict):
    """Yield all nodes recursively."""
    yield node
    for child in node.get("children") or []:
        if child:
            yield from _iter_all_nodes(child)


def _sample_interactions(node: dict, max_samples: int = 5) -> list[dict]:
    """Return a sample of raw interaction action data for debugging."""
    samples = []
    for child in _iter_all_nodes(node):
        for interaction in (child.get("interactions") or []):
            if not interaction:
                continue
            actions = interaction.get("actions") or []
            if not actions:
                action = interaction.get("action") or {}
                actions = [action] if action else []
            for action in actions:
                if action:
                    samples.append({
                        "node": child.get("name", "?")[:20],
                        "trigger": (interaction.get("trigger") or {}).get("type"),
                        "action_type": action.get("type"),
                        "destinationId": action.get("destinationId"),
                    })
                    if len(samples) >= max_samples:
                        return samples
    return samples


def _safe_name(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "_", name)[:40]


def _annotate_frame(img_data: bytes, hotspots: list[dict], out_path: Path, scale: int = 2):
    img = Image.open(io.BytesIO(img_data)).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for h in hotspots:
        x = int(h["x"] * scale)
        y = int(h["y"] * scale)
        w = int(h["width"] * scale)
        ht = int(h["height"] * scale)
        color = HOTSPOT_COLORS.get(h["trigger"], DEFAULT_COLOR)
        draw.rectangle([x, y, x + w, y + ht], fill=color)
        draw.rectangle([x, y, x + w, y + ht], outline=color[:3] + (255,), width=2)
        label = f"{h['node_name']} → {h.get('destination_name') or h['action_type']}"
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 11 * scale // 2)
        except Exception:
            font = ImageFont.load_default()
        draw.text((x + 4, y + 2), label, fill=(255, 255, 255, 230), font=font)
    Image.alpha_composite(img, overlay).convert("RGB").save(str(out_path), format="PNG")


def extract_figma_frames(figma_url: str, token: str, job_id: str, log=None) -> list[dict]:
    def emit(message, step="", current=0, total=0):
        if log:
            log(message, step, current, total)

    file_key = parse_file_key(figma_url)
    start_node_id = parse_start_node_id(figma_url)

    if not start_node_id:
        raise ValueError(
            "Could not find a starting screen in this URL. "
            "Please open the prototype in Figma, click the starting screen, and copy the URL from the browser."
        )

    emit("Connecting to Figma...", "connect")

    with httpx.Client(timeout=120) as client:
        # Step 1: BFS — batch fetch nodes to minimise API calls and avoid rate limits
        BATCH_SIZE = 5
        RATE_DELAY = 1.0  # seconds between batch requests

        visited_ids: list[str] = []
        seen: set[str] = set()
        frame_nodes: dict[str, dict] = {}

        start_colon = start_node_id.replace("-", ":")
        queue = [start_colon]
        seen.add(start_colon)

        emit("Loading prototype screens...", "load_frames", 0, 1)

        while queue:
            batch = queue[:BATCH_SIZE]
            queue = queue[BATCH_SIZE:]

            emit(
                f"Loading screens {len(visited_ids)+1}–{len(visited_ids)+len(batch)} "
                f"({len(queue)} more queued)...",
                "load_frames", len(visited_ids), len(visited_ids) + len(batch) + len(queue)
            )

            nodes_data = _fetch_nodes_batch(client, file_key, batch, token)
            time.sleep(RATE_DELAY)

            for colon_id in batch:
                node = nodes_data.get(colon_id)
                if not node or node.get("type") in SKIP_TYPES:
                    continue

                visited_ids.append(colon_id)
                frame_nodes[colon_id] = node

                dest_ids = _collect_destinations(node)

                # Debug: print raw interaction data to server console
                if len(visited_ids) == 1:
                    sample = _sample_interactions(node)
                    print(f"\n=== DEBUG ===")
                    print(f"Screen: '{node.get('name')}' | type: {node.get('type')}")
                    print(f"dest_ids found: {dest_ids}")
                    print(f"Sample interactions: {sample}")
                    print(f"Raw interactions on frame node itself: {node.get('interactions')}")
                    print(f"=============\n")

                for dest_id in dest_ids:
                    colon_dest = dest_id.replace("-", ":")
                    if colon_dest not in seen:
                        seen.add(colon_dest)
                        queue.append(colon_dest)

        if not visited_ids:
            raise ValueError(
                f"No screens found from starting node {start_node_id}. "
                f"The node may be a component or asset, not a screen frame."
            )

        # Build name lookup
        frame_id_to_name = {nid: frame_nodes[nid].get("name", f"Screen {i+1}") for i, nid in enumerate(visited_ids)}

        emit(f"Found {len(visited_ids)} screens in this prototype flow. Exporting images...", "export", 0, len(visited_ids))

        # Step 2: Export images (batch of 10)
        image_urls: dict[str, str] = {}
        batch_size = 10
        for i in range(0, len(visited_ids), batch_size):
            batch = visited_ids[i:i + batch_size]
            batch_num = i // batch_size + 1
            total_batches = (len(visited_ids) + batch_size - 1) // batch_size
            emit(f"Exporting screen images (batch {batch_num}/{total_batches})...", "export", i, len(visited_ids))
            # Figma images API accepts both colon and dash formats
            colon_batch = [nid.replace("-", ":") for nid in batch]
            img_resp = _get(
                client,
                f"{FIGMA_API}/images/{file_key}",
                token,
                params={"ids": ",".join(colon_batch), "format": "png", "scale": "2"},
            )
            image_urls.update(img_resp.get("images", {}))
            time.sleep(1.0)

        # Step 3: Download + annotate
        job_dir = FRAMES_DIR / job_id
        job_dir.mkdir(parents=True, exist_ok=True)

        result = []
        for i, node_id in enumerate(visited_ids):
            frame = frame_nodes[node_id]
            emit(f"Downloading & annotating: {frame.get('name', '')}", "download", i + 1, len(visited_ids))

            img_url = (
                image_urls.get(node_id)
                or image_urls.get(node_id.replace("-", ":"))
                or image_urls.get(node_id.replace(":", "-"))
            )
            if not img_url:
                continue

            img_data = client.get(img_url, timeout=60).content
            img_path = job_dir / f"frame_{i:04d}_{_safe_name(frame.get('name', ''))}.png"
            img_path.write_bytes(img_data)

            bbox = frame.get("absoluteBoundingBox") or {"x": 0, "y": 0, "width": 0, "height": 0}
            hotspots = _collect_hotspots(frame, bbox)
            for h in hotspots:
                h["destination_name"] = frame_id_to_name.get(h["destination_id"], h.get("destination_id", ""))

            annotated_path = job_dir / f"annotated_{i:04d}_{_safe_name(frame.get('name', ''))}.png"
            _annotate_frame(img_data, hotspots, annotated_path, scale=2)

            dest_ids = _collect_destinations(frame)
            dest_name = frame_id_to_name.get(dest_ids[0]) if dest_ids else None

            result.append({
                "id": node_id,
                "name": frame.get("name", f"Screen {i+1}"),
                "order": i,
                "image_path": str(img_path),
                "annotated_image_path": str(annotated_path),
                "hotspots": hotspots,
                "destination_name": dest_name,
            })

    return result
