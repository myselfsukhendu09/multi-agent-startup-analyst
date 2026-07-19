# Agent Reference

## Research Agent

Collects and summarises all available inputs: website, pitch deck, profile, and news. Outputs:

- `company_name`
- `mission`
- `product_summary`
- `founding_team`
- `traction`
- `funding_history`
- `news_summary`
- `confidence`

## Market Analysis Agent

Sizes the market and identifies trends. Reads the Research Agent output. Outputs:

- `tam_usd`, `sam_usd`, `som_usd`
- `growth_drivers`
- `customer_segments`
- `industry_growth_rate`
- `confidence`

## Financial Analysis Agent

Evaluates revenue model, burn, and unit economics. Reads Research and Market outputs. Outputs:

- `revenue_model`
- `annual_revenue_usd`
- `monthly_burn_usd`
- `runway_months`
- `gross_margin`
- `ltv_cac_ratio`
- `valuation_multiple`
- `confidence`

## Risk Assessment Agent

Identifies and scores risks. Reads Market and Financial outputs. Outputs:

- `risks` (list of `{category, likelihood, impact, mitigation, score}`)
- `overall_risk_score`
- `confidence`

## Report Generation Agent

Aggregates the previous outputs into a structured investment memo. Outputs:

- `company_overview`
- `market_opportunity`
- `competitive_landscape`
- `risks_and_concerns`
- `financial_summary`
- `investment_recommendation` with `recommendation`, `rationale`, `strengths`, `concerns`, `citations`

## Adding a New Agent

1. Create a file in `backend/agents/` that inherits from `BaseAgent`.
2. Implement `_execute()` and broadcast output.
3. Register the agent in `orchestrator.py` under `AGENT_ORDER` and `AGENT_CLASSES`.
4. Optionally add a human pause point in `HUMAN_PAUSE_AFTER`.
5. Add the agent icon and description in `frontend/src/components/WorkflowGraph.jsx`.
