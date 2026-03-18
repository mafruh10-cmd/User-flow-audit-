import asyncio
import json
import os
import uuid
from pathlib import Path

import aiofiles
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from aggregator import aggregate
from analyzer import analyze_frames
from figma_extractor import extract_figma_frames

load_dotenv()

app = FastAPI(title="User Flow Audit")

OUTPUTS_DIR = Path("outputs")
OUTPUTS_DIR.mkdir(exist_ok=True)

# In-memory job store
jobs: dict[str, dict] = {}


# ── Static & frontend ─────────────────────────────────────────────────────────

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def index():
    async with aiofiles.open("static/index.html", "r") as f:
        return await f.read()


# ── Start audit from Figma URL ────────────────────────────────────────────────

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
        "status": "running",
        "figma_url": req.figma_url,
        "progress": 0,
        "total": 0,
        "current_screen": "Fetching Figma file...",
        "report": None,
        "error": None,
    }

    asyncio.create_task(_run_audit(job_id, req.figma_url, req.figma_token))
    return {"job_id": job_id, "status": "running"}


async def _run_audit(job_id: str, figma_url: str, figma_token: str):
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

        # Step 1: Extract frames from Figma
        frames = await asyncio.to_thread(extract_figma_frames, figma_url, figma_token, job_id, figma_log)

        if not frames:
            raise ValueError(
                f"No screen images could be extracted. "
                f"Visited {len(frames)} nodes but none had exportable images. "
                f"Check that the prototype link includes a valid starting-point-node-id."
            )

        job["total"] = len(frames)
        add_log(f"Found {len(frames)} screens. Starting AI analysis...")

        # Step 2: Analyze with Claude Vision
        async def on_progress(current: int, total: int, screen: str):
            job["progress"] = current
            job["total"] = total
            msg = f"Analyzing screen {current}/{total}: {screen}"
            job["current_screen"] = msg
            job["step"] = "analyze"
            job.setdefault("logs", []).append(msg)

        frame_results = await analyze_frames(frames, job_id, progress_callback=on_progress)

        # Step 3: Aggregate
        add_log("Aggregating findings...")
        report = aggregate(frame_results)

        add_log("Building report...")
        report_path = OUTPUTS_DIR / f"{job_id}_report.json"
        async with aiofiles.open(report_path, "w") as f:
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
