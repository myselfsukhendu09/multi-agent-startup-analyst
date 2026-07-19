# Multi-Agent Startup Analyst

A small but complete AI-powered investment research system that uses multiple specialised agents to analyse a startup and produce a structured investment memo.

The system is built as a Python backend (FastAPI) that runs five collaborating agents, and a React frontend that visualises the workflow, lets you submit companies, and surfaces the final recommendation.

## Quick Start

### 1. Install the backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Run the backend

```bash
uvicorn main:app --reload --port 8000
```

### 3. Install and run the frontend

```bash
cd frontend
npm install
npm run dev
```

Then open `http://localhost:5173` in your browser.

## What it does

1. You submit a company name, website, pitch deck, profile, and news links.
2. The Research Agent collects and summarises the raw data.
3. After the Research Agent finishes, the workflow pauses for human review (if enabled).
4. Once approved, the Market, Financial, and Risk Agents run in sequence, reading each other's outputs.
5. The Report Agent writes the final investment memo.
6. The dashboard shows the report, raw agent outputs, and collaboration metrics.

## LLM Configuration

By default the backend uses a simulated LLM so the app works without API keys. To use a real model, set environment variables in `backend/.env`:

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
MODEL_NAME=gpt-4o
```

See `docs/ARCHITECTURE.md` and `docs/API.md` for more detail.
