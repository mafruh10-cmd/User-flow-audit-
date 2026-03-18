import asyncio
import base64
import json
import os
import uuid
from pathlib import Path

import aiofiles
from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from aggregator import aggregate
from analyzer import analyze_frames
from figma_extractor import extract_figma_frames

load_dotenv()

app = FastAPI(title="User Flow Audit")

OUTPUTS_DIR = Path("outputs")
UPLOADS_DIR = Path("uploads")
OUTPUTS_DIR.mkdir(exist_ok=True)
UPLOADS_DIR.mkdir(exist_ok=True)

jobs: dict[str, dict] = {}

ALLOWED_IMAGE_TYPES = {"image/png", "image/jpeg", "image/webp", "image/gif"}


# ── Static & frontend ─────────────────────────────────────────────────────────

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def index():
    async with aiofiles.open("static/index.html", "r") as f:
        return await f.read()


# ── V1: Figma prototype audit ─────────────────────────────────────────────────

class AuditRequest(BaseModel):
    figma_url: str
    figma_token: str


@app.post("/audit/start")
async def start_audit(req: AuditRequest):
    if not req.figma_url.strip():
        raise HTTPException(400, "figma_url is required")
    if not req.figma_token.strip():
        raise HTTPException(400, "figma_token is required")

    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "status": "running", "mode": "figma",
        "progress": 0, "total": 0,
        "current_screen": "Fetching Figma file...",
        "report": None, "error": None,
    }
    asyncio.create_task(_run_figma_audit(job_id, req.figma_url, req.figma_token))
    return {"job_id": job_id, "status": "running"}


async def _run_figma_audit(job_id: str, figma_url: str, figma_token: str):
    job = jobs[job_id]

    def add_log(message: str):
        job.setdefault("logs", []).append(message)
        job["current_screen"] = message

    def figma_log(message: str, step: str = "", current: int = 0, total: int = 0):
        job["current_screen"] = message
        job["step"] = step
        if total > 0:
            job["step_progress"] = current
            job["step_total"] = total
        job.setdefault("logs", []).append(message)

    try:
        add_log("Starting audit...")
        frames = await asyncio.to_thread(extract_figma_frames, figma_url, figma_token, job_id, figma_log)

        if not frames:
            raise ValueError("No screens could be extracted. Check that the prototype link includes a valid starting-point-node-id.")

        job["total"] = len(frames)
        add_log(f"Found {len(frames)} screens. Starting AI analysis...")

        async def on_progress(current: int, total: int, screen: str):
            job["progress"] = current
            job["total"] = total
            msg = f"Analyzing screen {current}/{total}: {screen}"
            job["current_screen"] = msg
            job["step"] = "analyze"
            job.setdefault("logs", []).append(msg)

        frame_results = await analyze_frames(frames, job_id, progress_callback=on_progress)

        add_log("Aggregating findings...")
        report = aggregate(frame_results)

        add_log("Building report...")
        async with aiofiles.open(OUTPUTS_DIR / f"{job_id}_report.json", "w") as f:
            await f.write(json.dumps(report, indent=2))

        job["report"] = report
        job["status"] = "complete"
        add_log("Audit complete.")

    except Exception as e:
        job["status"] = "error"
        job["error"] = str(e)


# ── V2: Screenshot audit ──────────────────────────────────────────────────────

@app.post("/audit/screenshots/start")
async def start_screenshot_audit(
    files: list[UploadFile] = File(...),
    screen_names: str = Form(default=""),
    flow_description: str = Form(default=""),
):
    if not files:
        raise HTTPException(400, "At least one screenshot is required.")

    # Validate file types
    for f in files:
        if f.content_type not in ALLOWED_IMAGE_TYPES:
            raise HTTPException(400, f"Unsupported file type: {f.content_type}. Use PNG, JPEG, or WebP.")

    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "status": "running", "mode": "screenshots",
        "progress": 0, "total": len(files),
        "current_screen": "Reading screenshots...",
        "report": None, "error": None,
    }

    # Read file contents immediately before background task
    file_data = []
    names_list = [n.strip() for n in screen_names.split(",") if n.strip()]
    for i, upload in enumerate(files):
        content = await upload.read()
        name = names_list[i] if i < len(names_list) else upload.filename or f"Screen {i+1}"
        file_data.append({
            "name": name,
            "content": content,
            "content_type": upload.content_type,
        })

    asyncio.create_task(_run_screenshot_audit(job_id, file_data, flow_description))
    return {"job_id": job_id, "status": "running"}


async def _run_screenshot_audit(job_id: str, file_data: list[dict], flow_description: str):
    job = jobs[job_id]

    def add_log(message: str):
        job.setdefault("logs", []).append(message)
        job["current_screen"] = message

    try:
        add_log(f"Preparing {len(file_data)} screenshots for analysis...")

        # Build frames list in the same format analyzer.py expects
        job_dir = UPLOADS_DIR / job_id
        job_dir.mkdir(parents=True, exist_ok=True)

        frames = []
        for i, fd in enumerate(file_data):
            ext = "png" if "png" in fd["content_type"] else "jpg"
            img_path = job_dir / f"screen_{i:03d}.{ext}"
            img_path.write_bytes(fd["content"])

            frames.append({
                "id": f"screen_{i}",
                "name": fd["name"],
                "order": i,
                "image_path": str(img_path),
                "annotated_image_path": str(img_path),  # no annotation for screenshots
                "hotspots": [],
                "destination_name": file_data[i+1]["name"] if i + 1 < len(file_data) else None,
                "flow_description": flow_description,
            })

        job["total"] = len(frames)
        add_log(f"Analyzing {len(frames)} screens...")

        async def on_progress(current: int, total: int, screen: str):
            job["progress"] = current
            job["total"] = total
            msg = f"Analyzing screen {current}/{total}: {screen}"
            job["current_screen"] = msg
            job["step"] = "analyze"
            job.setdefault("logs", []).append(msg)

        frame_results = await analyze_frames(frames, job_id, progress_callback=on_progress)

        add_log("Aggregating findings...")
        report = aggregate(frame_results)

        add_log("Building report...")
        async with aiofiles.open(OUTPUTS_DIR / f"{job_id}_report.json", "w") as f:
            await f.write(json.dumps(report, indent=2))

        job["report"] = report
        job["status"] = "complete"
        add_log("Audit complete.")

    except Exception as e:
        job["status"] = "error"
        job["error"] = str(e)


# ── SSE progress ──────────────────────────────────────────────────────────────

@app.get("/audit/progress/{job_id}")
async def audit_progress(job_id: str):
    if job_id not in jobs:
        raise HTTPException(404, "Job not found")

    async def event_stream():
        sent_log_count = 0
        while True:
            j = jobs.get(job_id, {})
            logs = j.get("logs", [])
            new_logs = logs[sent_log_count:]
            sent_log_count = len(logs)
            data = {
                "status": j.get("status"),
                "progress": j.get("progress", 0),
                "total": j.get("total", 0),
                "current_screen": j.get("current_screen", ""),
                "step": j.get("step", ""),
                "step_progress": j.get("step_progress", 0),
                "step_total": j.get("step_total", 0),
                "new_logs": new_logs,
                "error": j.get("error"),
            }
            yield f"data: {json.dumps(data)}\n\n"
            if j.get("status") in ("complete", "error"):
                break
            await asyncio.sleep(0.5)

    return StreamingResponse(event_stream(), media_type="text/event-stream")


# ── Report ────────────────────────────────────────────────────────────────────

@app.get("/audit/report/{job_id}")
async def get_report(job_id: str):
    job = jobs.get(job_id)
    if not job:
        raise HTTPException(404, "Job not found")
    if job["status"] != "complete":
        raise HTTPException(400, f"Audit not complete. Status: {job['status']}")
    return JSONResponse(job["report"])
