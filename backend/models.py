from datetime import datetime
from enum import Enum
from typing import Any, Optional
from pydantic import BaseModel, Field


class InputPayload(BaseModel):
    website_url: str = ""
    pitch_deck_url: str = ""
    company_profile: str = ""
    news_articles: list[str] = Field(default_factory=list)
    company_name: str = ""
    stage: str = ""


class AgentStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    WAITING = "waiting"
    COMPLETED = "completed"
    FAILED = "failed"


class WorkflowState(str, Enum):
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"


class Message(BaseModel):
    sender: str
    recipient: str
    message_type: str
    payload: dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class AgentOutput(BaseModel):
    agent: str
    status: AgentStatus
    output: dict[str, Any] = Field(default_factory=dict)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error: Optional[str] = None


class WorkflowRun(BaseModel):
    run_id: str
    state: WorkflowState
    payload: InputPayload
    agents: dict[str, AgentOutput]
    messages: list[Message]
    final_report: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime
    updated_at: datetime
    human_override: Optional[dict[str, Any]] = None


class HumanReview(BaseModel):
    approve: bool
    overrides: dict[str, Any] = Field(default_factory=dict)
    notes: str = ""


class CollaborationMetrics(BaseModel):
    agreement_rate: float
    conflict_count: int
    message_count: int
    agent_influence: dict[str, float]
    consensus_score: float
