from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any

import config
from llm import get_llm
from message_bus import MessageBus
from models import AgentOutput, AgentStatus, InputPayload
from memory import save_agent_state, load_agent_state


class BaseAgent(ABC):
    name: str = "base"
    description: str = ""

    def __init__(self, run_id: str, bus: MessageBus, payload: InputPayload):
        self.run_id = run_id
        self.bus = bus
        self.payload = payload
        self.llm = get_llm()
        self.output = AgentOutput(agent=self.name, status=AgentStatus.PENDING)
        self.memory = load_agent_state(run_id, self.name)

    def _remember(self, key: str, value: Any) -> None:
        self.memory[key] = value
        save_agent_state(self.run_id, self.name, self.memory)

    def _recall(self, key: str) -> Any:
        return self.memory.get(key)

    def _broadcast(self, message_type: str, payload: dict[str, Any]) -> None:
        self.bus.send(self.name, "broadcast", message_type, payload)

    def _request(self, recipient: str, message_type: str, payload: dict[str, Any]) -> None:
        self.bus.send(self.name, recipient, message_type, payload)

    def _read_inputs(self) -> dict[str, Any]:
        inputs = {"company_name": self.payload.company_name, "website": self.payload.website_url}
        for msg in self.bus.get_all():
            if msg.recipient == self.name or msg.recipient == "broadcast":
                inputs.setdefault(msg.sender, msg.payload)
        return inputs

    async def run(self) -> AgentOutput:
        self.output.status = AgentStatus.RUNNING
        self.output.started_at = datetime.utcnow()
        try:
            result = await self._execute()
            self.output.output = result
            self.output.status = AgentStatus.COMPLETED
            self.output.completed_at = datetime.utcnow()
            self._broadcast("output", {"agent": self.name, "result": result})
        except Exception as exc:
            self.output.status = AgentStatus.FAILED
            self.output.error = str(exc)
        return self.output

    @abstractmethod
    async def _execute(self) -> dict[str, Any]:
        pass
