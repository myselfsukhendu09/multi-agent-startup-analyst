from typing import Any

from agents.base import BaseAgent


class MarketAnalysisAgent(BaseAgent):
    name = "market"
    description = "Sizes the target market and identifies trends"

    async def _execute(self) -> dict[str, Any]:
        inputs = self._read_inputs()
        research = inputs.get("research", {})
        product = research.get("product_summary", "a technology product")
        prompt = (
            f"You are a market analyst. Size the market for: {product}.\n"
            f"Company: {self.payload.company_name}\n"
            f"Return JSON with keys: tam_usd, sam_usd, som_usd, growth_drivers (list), "
            f"customer_segments (list), industry_growth_rate, confidence."
        )
        raw = await self.llm.complete(prompt, json_mode=True)
        if not isinstance(raw, dict):
            raw = {"summary": str(raw)}
        self._broadcast("market_complete", {"result": raw})
        return raw
