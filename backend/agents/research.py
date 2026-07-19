from typing import Any

from agents.base import BaseAgent


class ResearchAgent(BaseAgent):
    name = "research"
    description = "Gathers and summarises data about the startup"

    async def _execute(self) -> dict[str, Any]:
        prompt = self._build_prompt()
        raw = await self.llm.complete(prompt, json_mode=True)
        if isinstance(raw, dict):
            result = raw
        else:
            result = {"summary": str(raw)}
        self._remember("last_summary", result)
        self._broadcast("research_complete", {"result": result})
        return result

    def _build_prompt(self) -> str:
        return (
            f"You are a research analyst. Summarise the startup.\n"
            f"Company: {self.payload.company_name}\n"
            f"Website: {self.payload.website_url}\n"
            f"Profile: {self.payload.company_profile}\n"
            f"News: {' '.join(self.payload.news_articles)}\n"
            f"Return JSON with keys: company_name, mission, product_summary, "
            f"founding_team (list), traction (object), funding_history (list), "
            f"news_summary, confidence."
        )
