import json
import os
from datetime import datetime
from typing import Any, Optional

import config
from models import InputPayload, WorkflowRun


def _ensure_dir():
    os.makedirs(config.MEMORY_DIR, exist_ok=True)


def save_run(run: WorkflowRun) -> None:
    _ensure_dir()
    path = os.path.join(config.MEMORY_DIR, f"{run.run_id}.json")
    with open(path, "w", encoding="utf-8") as f:
        f.write(run.model_dump_json())


def load_run(run_id: str) -> Optional[WorkflowRun]:
    _ensure_dir()
    path = os.path.join(config.MEMORY_DIR, f"{run_id}.json")
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return WorkflowRun.model_validate_json(f.read())


def list_runs() -> list[WorkflowRun]:
    _ensure_dir()
    runs = []
    for name in os.listdir(config.MEMORY_DIR):
        if name.endswith(".json"):
            with open(os.path.join(config.MEMORY_DIR, name), "r", encoding="utf-8") as f:
                try:
                    runs.append(WorkflowRun.model_validate_json(f.read()))
                except Exception:
                    continue
    return sorted(runs, key=lambda r: r.created_at, reverse=True)


def save_agent_state(run_id: str, agent_name: str, state: dict[str, Any]) -> None:
    _ensure_dir()
    path = os.path.join(config.MEMORY_DIR, f"{run_id}_{agent_name}.json")
    state["_updated_at"] = datetime.utcnow().isoformat()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def load_agent_state(run_id: str, agent_name: str) -> dict[str, Any]:
    _ensure_dir()
    path = os.path.join(config.MEMORY_DIR, f"{run_id}_{agent_name}.json")
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
