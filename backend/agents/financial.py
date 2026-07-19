from typing import Any

from agents.base import BaseAgent


class FinancialAnalysisAgent(BaseAgent):
    name = "financial"
    description = "Evaluates revenue model, burn, and unit economics"

    async def _execute(self) -> dict[str, Any]:
        inputs = self._read_inputs()
        research = inputs.get("research", {})
        traction = research.get("traction", {})
        prompt = (
            f"You are a financial analyst. Evaluate the startup's financial profile.\n"
            f"Company: {self.payload.company_name}\n"
            f"Traction: {traction}\n"
            f"Return JSON with keys: revenue_model, annual_revenue_usd, monthly_burn_usd, "
            f"runway_months, gross_margin, ltv_cac_ratio, valuation_multiple, confidence."
        )
        raw = await self.llm.complete(prompt, json_mode=True)
        if not isinstance(raw, dict):
            raw = {"summary": str(raw)}
        self._broadcast("financial_complete", {"result": raw})
        return raw
