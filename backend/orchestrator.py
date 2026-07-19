import asyncio
import uuid
from datetime import datetime
from typing import Any

import config
from agents.research import ResearchAgent
from agents.market import MarketAnalysisAgent
from agents.financial import FinancialAnalysisAgent
from agents.risk import RiskAssessmentAgent
from agents.report import ReportGenerationAgent
from message_bus import MessageBus
from memory import save_run, load_run
from models import (
    AgentOutput,
    AgentStatus,
    CollaborationMetrics,
    HumanReview,
    InputPayload,
    Message,
    WorkflowRun,
    WorkflowState,
)


AGENT_ORDER = ["research", "market", "financial", "risk", "report"]
AGENT_CLASSES = {
    "research": ResearchAgent,
    "market": MarketAnalysisAgent,
    "financial": FinancialAnalysisAgent,
    "risk": RiskAssessmentAgent,
    "report": ReportGenerationAgent,
}

HUMAN_PAUSE_AFTER = {"research"} if config.HUMAN_APPROVAL_ENABLED else set()


class Orchestrator:
    def __init__(self):
        self._runs: dict[str, WorkflowRun] = {}

    def create_run(self, payload: InputPayload) -> WorkflowRun:
        run_id = str(uuid.uuid4())[:8]
        run = WorkflowRun(
            run_id=run_id,
            state=WorkflowState.IDLE,
            payload=payload,
            agents={name: AgentOutput(agent=name, status=AgentStatus.PENDING) for name in AGENT_ORDER},
            messages=[],
            final_report={},
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        self._runs[run_id] = run
        save_run(run)
        return run

    def get_run(self, run_id: str) -> WorkflowRun | None:
        if run_id in self._runs:
            return self._runs[run_id]
        run = load_run(run_id)
        if run:
            self._runs[run_id] = run
        return run

    def list_runs(self) -> list[WorkflowRun]:
        return list(self._runs.values())

    async def start_run(self, run_id: str) -> WorkflowRun:
        run = self.get_run(run_id)
        if not run or run.state not in (WorkflowState.IDLE, WorkflowState.PAUSED):
            return run

        run.state = WorkflowState.RUNNING
        run.updated_at = datetime.utcnow()
        save_run(run)

        asyncio.create_task(self._execute_workflow(run_id))
        return run

    async def _execute_workflow(self, run_id: str) -> None:
        run = self.get_run(run_id)
        if not run:
            return

        bus = MessageBus()
        run.messages = bus.messages
        payload = run.payload

        for agent_name in AGENT_ORDER:
            run = self.get_run(run_id)
            if not run or run.state == WorkflowState.PAUSED:
                break

            agent_cls = AGENT_CLASSES[agent_name]
            agent = agent_cls(run_id, bus, payload)

            if run.agents[agent_name].status == AgentStatus.COMPLETED and not run.human_override:
                continue

            output = await agent.run()
            run.agents[agent_name] = output
            run.messages = bus.get_all()
            run.updated_at = datetime.utcnow()
            save_run(run)

            if agent_name in HUMAN_PAUSE_AFTER and output.status == AgentStatus.COMPLETED:
                if not run.human_override:
                    run.state = WorkflowState.PAUSED
                    run.updated_at = datetime.utcnow()
                    save_run(run)
                    break

        run = self.get_run(run_id)
        if run and run.state == WorkflowState.RUNNING:
            report_agent = run.agents.get("report")
            if report_agent and report_agent.status == AgentStatus.COMPLETED:
                run.final_report = report_agent.output
            run.state = WorkflowState.COMPLETED
            run.updated_at = datetime.utcnow()
            save_run(run)

    def submit_human_review(self, run_id: str, review: HumanReview) -> WorkflowRun | None:
        run = self.get_run(run_id)
        if not run:
            return None
        run.human_override = {
            "approved": review.approve,
            "overrides": review.overrides,
            "notes": review.notes,
            "reviewed_at": datetime.utcnow().isoformat(),
        }
        if not review.approve:
            run.state = WorkflowState.IDLE
            for name in run.agents:
                run.agents[name] = AgentOutput(agent=name, status=AgentStatus.PENDING)
        else:
            run.state = WorkflowState.PAUSED
        run.updated_at = datetime.utcnow()
        save_run(run)
        return run

    def compute_metrics(self, run_id: str) -> CollaborationMetrics:
        run = self.get_run(run_id)
        if not run:
            return CollaborationMetrics(
                agreement_rate=0.0,
                conflict_count=0,
                message_count=0,
                agent_influence={},
                consensus_score=0.0,
            )

        messages = run.messages
        total = len(messages)
        if total == 0:
            total = 1

        influences = {}
        for name in AGENT_ORDER:
            count = len([m for m in messages if m.sender == name])
            influences[name] = round(count / total, 2)

        risk_scores = []
        for name in ["research", "market", "financial", "risk"]:
            out = run.agents[name].output
            if isinstance(out, dict):
                conf = out.get("confidence", 0.5)
                risk_scores.append(conf)

        agreement = round(sum(risk_scores) / len(risk_scores), 2) if risk_scores else 0.5
        conflicts = sum(1 for m in messages if m.message_type == "conflict")

        return CollaborationMetrics(
            agreement_rate=agreement,
            conflict_count=conflicts,
            message_count=len(messages),
            agent_influence=influences,
            consensus_score=round(agreement * (1 - min(conflicts, 5) / 5), 2),
        )
