import os
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import config
from memory import list_runs
from models import HumanReview, InputPayload, WorkflowRun
from orchestrator import Orchestrator


orch = Orchestrator()


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs(config.MEMORY_DIR, exist_ok=True)
    for run in list_runs():
        orch._runs[run.run_id] = run
    yield


app = FastAPI(title="Multi-Agent Startup Analyst", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/runs", response_model=WorkflowRun)
async def create_run(payload: InputPayload):
    return orch.create_run(payload)


@app.post("/runs/{run_id}/start", response_model=WorkflowRun)
async def start_run(run_id: str):
    run = orch.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return await orch.start_run(run_id)


@app.get("/runs/{run_id}", response_model=WorkflowRun)
async def get_run(run_id: str):
    run = orch.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return run


@app.get("/runs", response_model=list[WorkflowRun])
async def list_all_runs():
    return orch.list_runs()


@app.post("/runs/{run_id}/review", response_model=WorkflowRun)
async def submit_review(run_id: str, review: HumanReview):
    run = orch.submit_human_review(run_id, review)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    if review.approve:
        run = await orch.start_run(run_id)
    return run


@app.get("/runs/{run_id}/metrics")
async def get_metrics(run_id: str):
    run = orch.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return orch.compute_metrics(run_id)


@app.get("/health")
async def health():
    return {"status": "ok", "llm_provider": config.LLM_PROVIDER}


static_path = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_path):
    app.mount("/", StaticFiles(directory=static_path, html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=config.PORT, reload=True)
