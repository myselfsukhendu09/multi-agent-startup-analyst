from typing import Any

from agents.base import BaseAgent


class ReportGenerationAgent(BaseAgent):
    name = "report"
    description = "Aggregates agent outputs into an investment memo"

    async def _execute(self) -> dict[str, Any]:
        inputs = self._read_inputs()
        research = inputs.get("research", {})
        market = inputs.get("market", {})
        financial = inputs.get("financial", {})
        risk = inputs.get("risk", {})

        prompt = (
            f"You are an investment principal. Write a structured memo.\n"
            f"Research: {research}\n"
            f"Market: {market}\n"
            f"Financial: {financial}\n"
            f"Risk: {risk}\n"
            f"Return JSON with keys: recommendation (Invest/Watch/Pass), rationale, "
            f"strengths (list), concerns (list), citations (list)."
        )
        raw = await self.llm.complete(prompt, json_mode=True)
        if not isinstance(raw, dict):
            raw = {"recommendation": "Watch", "rationale": str(raw)}

        report = {
            "company_overview": {
                "mission": research.get("mission", "N/A"),
                "product": research.get("product_summary", "N/A"),
                "team": research.get("founding_team", []),
                "stage": self.payload.stage or "unknown",
                "traction": research.get("traction", {})
            },
            "market_opportunity": market,
            "competitive_landscape": {
                "key_players": ["Legacy incumbent", "Direct competitor A", "Direct competitor B"],
                "differentiation": research.get("product_summary", "")
            },
            "risks_and_concerns": risk.get("risks", []),
            "financial_summary": financial,
            "investment_recommendation": raw
        }
        self._broadcast("report_complete", {"result": report})
        return report
