import base64
import json
import os
from pathlib import Path

from openai import AsyncOpenAI

KNOWLEDGE_DIR = Path("knowledge")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "anthropic/claude-sonnet-4-6"

_knowledge_cache: str | None = None


def load_knowledge_base() -> str:
    global _knowledge_cache
    if _knowledge_cache is not None:
        return _knowledge_cache
    condensed = KNOWLEDGE_DIR / "ux_rules_master.md"
    _knowledge_cache = condensed.read_text(encoding="utf-8")
    return _knowledge_cache


def encode_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.standard_b64encode(f.read()).decode("utf-8")


SYSTEM_PROMPT = """You are an expert UX auditor specializing in user flow analysis and prototype evaluation for digital products.

Your knowledge comes exclusively from the following UX reference materials:

{knowledge}

---

You will be given a series of Figma prototype screens in flow order, along with:
1. An annotated screenshot of the screen (hotspot areas are highlighted with colored overlays)
2. Structured hotspot data describing every interactive element: its label, trigger, position, size, and destination screen

For each screen, return a JSON object with this exact structure:

{{
  "screen_name": "<screen name from Figma>",
  "screen_order": <int, 0-based>,
  "flow_position": "<Entry | Mid-flow | Exit | Dead End>",
  "user_actions_available": ["<list of what the user can do on this screen>"],
  "hotspot_issues": [
    {{
      "element": "<hotspot/node name>",
      "severity": "critical | major | minor",
      "category": "Tap Target | Affordance | Label Clarity | Flow | Overlap | Dead Zone",
      "issue": "<concise description of the hotspot problem>",
      "principle": "<UX principle from knowledge base being violated>",
      "recommendation": "<specific fix>"
    }}
  ],
  "visual_ux_issues": [
    {{
      "severity": "critical | major | minor",
      "category": "<Clarity | Hierarchy | Consistency | Feedback | Cognitive Load | Accessibility | Layout>",
      "issue": "<concise description of the visual/UX problem observed>",
      "principle": "<UX principle from knowledge base being violated>",
      "recommendation": "<specific fix>"
    }}
  ],
  "flow_issues": [
    {{
      "severity": "critical | major | minor",
      "issue": "<flow-level problem, e.g. no back button, dead end, unclear progress>",
      "principle": "<UX principle from knowledge base being violated>",
      "recommendation": "<specific fix>"
    }}
  ]
}}

Rules:
- Only flag real, observable issues. Do not invent problems.
- Every issue must cite a principle from the knowledge base.
- For tap targets: flag any hotspot smaller than 44x44 points as a critical accessibility issue.
- For dead ends: flag screens with no outgoing hotspots and no back navigation.
- Return ONLY valid JSON. No text outside the JSON object.
"""


def _build_hotspot_summary(hotspots: list[dict]) -> str:
    if not hotspots:
        return "No interactive hotspots detected on this screen."
    lines = ["Interactive hotspots on this screen:"]
    for h in hotspots:
        dest = h.get("destination_name") or h.get("action_type") or "unknown"
        size = f"{h['width']:.0f}x{h['height']:.0f}pt"
        lines.append(
            f"  - \"{h['node_name']}\" | trigger: {h['trigger']} | size: {size} | → {dest}"
        )
    return "\n".join(lines)


async def analyze_frames(
    frames: list[dict],
    job_id: str,
    progress_callback=None
) -> list[dict]:
    """
    Analyze each Figma frame using Claude Vision via OpenRouter.
    frames: list of dicts from figma_extractor.extract_figma_frames()
    """
    client = AsyncOpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url=OPENROUTER_BASE_URL,
    )
    knowledge = load_knowledge_base()
    system = SYSTEM_PROMPT.format(knowledge=knowledge)

    results = []
    total = len(frames)

    for i, frame in enumerate(frames):
        # Use annotated image (with hotspot overlays)
        image_path = frame.get("annotated_image_path") or frame.get("image_path")
        image_data = encode_image(image_path)
        hotspot_summary = _build_hotspot_summary(frame.get("hotspots", []))

        is_dead_end = (
            not frame.get("destination_name")
            and not any(h.get("destination_id") for h in frame.get("hotspots", []))
        )

        user_text = (
            f"Screen {i + 1} of {total}: \"{frame['name']}\"\n"
            f"Flow position: {'Entry screen' if i == 0 else 'Exit/Dead End' if is_dead_end else 'Mid-flow'}\n\n"
            f"{hotspot_summary}\n\n"
            "The annotated image shows hotspot overlays in color. Analyze this screen and return the JSON audit object."
        )

        response = await client.chat.completions.create(
            model=MODEL,
            max_tokens=1000,
            messages=[
                {"role": "system", "content": system},
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{image_data}"},
                        },
                        {"type": "text", "text": user_text},
                    ],
                },
            ],
        )

        raw = response.choices[0].message.content.strip()

        try:
            if raw.startswith("```"):
                raw = raw.split("```")[1]
                if raw.startswith("json"):
                    raw = raw[4:]
            frame_result = json.loads(raw.strip())
        except json.JSONDecodeError:
            frame_result = {
                "screen_name": frame["name"],
                "screen_order": i,
                "flow_position": "Unknown",
                "user_actions_available": [],
                "hotspot_issues": [],
                "visual_ux_issues": [],
                "flow_issues": [],
                "parse_error": raw[:200],
            }

        frame_result["screen_name"] = frame["name"]
        frame_result["screen_order"] = i
        frame_result["hotspots"] = frame.get("hotspots", [])
        frame_result["destination_name"] = frame.get("destination_name")
        results.append(frame_result)

        if progress_callback:
            await progress_callback(i + 1, total, frame["name"])

    return results
