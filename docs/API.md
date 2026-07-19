# API Reference

Base URL: `http://localhost:8000`

## Create a run

```http
POST /runs
Content-Type: application/json

{
  "company_name": "Acme AI",
  "website_url": "https://acme.ai",
  "pitch_deck_url": "",
  "company_profile": "Automated compliance platform for fintechs.",
  "news_articles": ["Acme AI raises seed round"],
  "stage": "seed"
}
```

Response: `WorkflowRun` object.

## Start a run

```http
POST /runs/{run_id}/start
```

Returns immediately and begins the workflow in the background.

## Get a run

```http
GET /runs/{run_id}
```

## List runs

```http
GET /runs
```

## Submit human review

```http
POST /runs/{run_id}/review
Content-Type: application/json

{
  "approve": true,
  "overrides": {},
  "notes": "Looks good, continue."
}
```

If `approve` is true, the workflow continues. If false, the run resets to idle.

## Get collaboration metrics

```http
GET /runs/{run_id}/metrics
```

Returns agreement rate, conflict count, message count, agent influence, and consensus score.

## Health check

```http
GET /health
```

Returns the current LLM provider and status.
