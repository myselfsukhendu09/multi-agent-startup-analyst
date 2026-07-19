from typing import Any

from agents.base import BaseAgent


class RiskAssessmentAgent(BaseAgent):
    name = "risk"
    description = "Identifies and scores regulatory, competitive, and execution risks"

    async def _execute(self) -> dict[str, Any]:
        inputs = self._read_inputs()
        market = inputs.get("market", {})
        financial = inputs.get("financial", {})
        prompt = (
            f"You are a risk analyst. Identify risks for {self.payload.company_name}.\n"
            f"Market context: {market}\n"
            f"Financial context: {financial}\n"
            f"Return JSON with keys: risks (list of objects with category, likelihood, "
            f"impact, mitigation, score), overall_risk_score, confidence."
        )
        raw = await self.llm.complete(prompt, json_mode=True)
        if not isinstance(raw, dict):
            raw = {"summary": str(raw)}
        self._broadcast("risk_complete", {"result": raw})
        return raw
