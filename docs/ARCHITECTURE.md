# Architecture

## Overview

The application is split into two parts:

- **Backend** (`backend/`): Python/FastAPI service that hosts the agent orchestrator, the agent implementations, REST API, and persistence layer.
- **Frontend** (`frontend/`): React/Vite app that provides the user interface.

## Backend Structure

```
backend/
├── main.py              # FastAPI app and routes
├── orchestrator.py      # Workflow engine
├── models.py            # Pydantic data models
├── config.py            # Environment-based config
├── llm.py               # LLM interface and providers
├── memory.py            # JSON persistence
├── message_bus.py       # Inter-agent message store
├── requirements.txt
└── agents/
    ├── base.py          # Base agent class
    ├── research.py
    ├── market.py
    ├── financial.py
    ├── risk.py
    └── report.py
```

## Agent Design

Each agent inherits from `BaseAgent`. It receives:

- A `run_id` for memory and traceability.
- A `MessageBus` to read messages from other agents.
- The original `InputPayload`.

Agents run one at a time in the order: research → market → financial → risk → report. Each agent reads earlier outputs from the bus and then broadcasts its own output. This keeps the dependencies explicit and makes it easy to add new agents or reorder them.

The `ReportGenerationAgent` does not call a raw LLM prompt directly for the final memo; it instead structures the earlier agent outputs into the required memo sections and asks the LLM only for the final recommendation and rationale.

## Communication Protocol

Agents use a simple message bus. Messages have:

- `sender`: agent name
- `recipient`: agent name or `broadcast`
- `message_type`: e.g. `output`, `research_complete`
- `payload`: arbitrary JSON
- `timestamp`: UTC time

This is lightweight and persisted as part of the run state.

## Persistence

Every run is saved to `memory/` as JSON. Each agent also stores its own state file so it can resume across sessions. The orchestrator loads all runs on startup, which means you can restart the server and continue where you left off.

## Human-in-the-Loop

If `HUMAN_APPROVAL_ENABLED` is true (default), the workflow pauses after the Research Agent. The frontend shows an approve/reject panel. Approving continues the workflow; rejecting resets the run to idle so the team can refine inputs and restart.

## LLM Abstraction

`llm.py` defines an abstract `LLMClient` and two implementations:

- `SimulatedLLM`: deterministic-ish heuristics for demo use.
- `OpenAILLM`: real OpenAI API client.

Adding another provider means implementing the `complete` method and updating `get_llm()`.
