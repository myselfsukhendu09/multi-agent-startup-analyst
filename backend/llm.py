import json
import random
from abc import ABC, abstractmethod
from typing import Any

import config


class LLMClient(ABC):
    @abstractmethod
    async def complete(self, prompt: str, json_mode: bool = False) -> str | dict:
        pass


class SimulatedLLM(LLMClient):
    def __init__(self):
        self.buzzwords = [
            "AI-powered", "platform", "SaaS", "marketplace", "API-first",
            "data-driven", "automation", "enterprise-grade", "scalable"
        ]
        self.risks = [
            "regulatory uncertainty", "customer concentration", "burn rate",
            "competitive pressure", "technical execution", "market timing"
        ]

    async def complete(self, prompt: str, json_mode: bool = False) -> str | dict:
        lowered = prompt.lower()
        if "investment principal" in lowered or "write a structured memo" in lowered:
            return self._report_output(lowered)
        if "financial analyst" in lowered or "revenue model" in lowered:
            return self._financial_output(lowered)
        if "risk analyst" in lowered:
            return self._risk_output(lowered)
        if "market analyst" in lowered and "tam" in lowered:
            return self._market_output(lowered)
        if "research analyst" in lowered or "summarise" in lowered:
            return self._research_output(lowered)
        return "Simulated response."

    def _extract_company(self, text: str) -> str:
        for token in text.split():
            if token[0].isupper() and len(token) > 3:
                return token
        return "The Startup"

    def _research_output(self, text: str) -> dict[str, Any]:
        company = self._extract_company(text)
        product = random.choice(self.buzzwords)
        return {
            "company_name": company,
            "mission": f"{company} builds a {product} solution that helps businesses operate more efficiently.",
            "product_summary": f"A {product} platform automating workflows for mid-market customers.",
            "founding_team": ["CEO — ex-Product lead", "CTO — former engineer at BigTech", "Head of Sales — sector veteran"],
            "traction": {"mrr_usd": random.randint(20000, 200000), "customers": random.randint(10, 150), "growth_rate": random.randint(10, 80)},
            "funding_history": [{"round": "Seed", "amount": "$1.2M", "date": "2023"}],
            "news_summary": "Recent coverage highlights product launch and early enterprise traction.",
            "confidence": 0.75
        }

    def _market_output(self, text: str) -> dict[str, Any]:
        return {
            "tam_usd": random.randint(1, 20) * 1000000000,
            "sam_usd": random.randint(100, 900) * 1000000,
            "som_usd": random.randint(10, 100) * 1000000,
            "growth_drivers": ["Digital transformation", "Remote work adoption", "AI automation"],
            "customer_segments": ["Mid-market SaaS", "Enterprise IT", "SMBs"],
            "industry_growth_rate": round(random.uniform(0.08, 0.35), 2),
            "confidence": 0.70
        }

    def _financial_output(self, text: str) -> dict[str, Any]:
        revenue = random.randint(200000, 2000000)
        burn = random.randint(50000, 400000)
        return {
            "revenue_model": "Subscription plus usage-based tiers",
            "annual_revenue_usd": revenue,
            "monthly_burn_usd": burn,
            "runway_months": random.randint(8, 24),
            "gross_margin": round(random.uniform(0.60, 0.85), 2),
            "ltv_cac_ratio": round(random.uniform(2.0, 6.0), 1),
            "valuation_multiple": round(random.uniform(3.0, 12.0), 1),
            "confidence": 0.65
        }

    def _risk_output(self, text: str) -> dict[str, Any]:
        risks = []
        for i in range(4):
            risks.append({
                "category": random.choice(self.risks),
                "likelihood": random.choice(["low", "medium", "high"]),
                "impact": random.choice(["low", "medium", "high"]),
                "mitigation": "Standard board oversight and quarterly reviews.",
                "score": random.randint(2, 9)
            })
        risks.sort(key=lambda x: x["score"], reverse=True)
        return {"risks": risks, "overall_risk_score": round(sum(r["score"] for r in risks) / len(risks), 1), "confidence": 0.68}

    def _report_output(self, text: str) -> dict[str, Any]:
        return {
            "recommendation": random.choice(["Invest", "Watch", "Pass"]),
            "rationale": "Agents converged on a moderate-positive view with manageable risks.",
            "strengths": ["Strong team fit", "Large addressable market", "Clear product wedge"],
            "concerns": ["Early stage metrics", "Competitive landscape", "Burn rate"],
            "citations": ["Research Agent output", "Market Agent output", "Financial Agent output", "Risk Agent output"]
        }


class OpenAILLM(LLMClient):
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        self.api_key = api_key
        self.model = model

    async def complete(self, prompt: str, json_mode: bool = False) -> str | dict:
        try:
            import openai
            client = openai.AsyncOpenAI(api_key=self.api_key)
            kwargs = {
                "model": self.model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": config.TEMPERATURE,
            }
            if json_mode:
                kwargs["response_format"] = {"type": "json_object"}
            resp = await client.chat.completions.create(**kwargs)
            content = resp.choices[0].message.content
            if json_mode:
                return json.loads(content)
            return content
        except Exception as exc:
            return {"error": str(exc)}


def get_llm() -> LLMClient:
    if config.LLM_PROVIDER == "openai" and config.OPENAI_API_KEY:
        return OpenAILLM(config.OPENAI_API_KEY, config.MODEL_NAME)
    return SimulatedLLM()
