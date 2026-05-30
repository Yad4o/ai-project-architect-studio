# AI Project Architect Studio

A FastAPI + LangChain/LangGraph-inspired AI developer planning app. It converts a rough product idea into a structured software architecture plan, supports project-specific refinement chat, stores history, and exports Markdown documentation.

## Features

- FastAPI backend with modular routers and service layer
- Pydantic v2 schemas for structured AI output
- SQLAlchemy persistence with SQLite by default and PostgreSQL-ready configuration
- Safe settings via environment variables only
- Demo AI provider that works without secrets
- Optional OpenAI/LangChain provider when `OPENAI_API_KEY` is configured
- Simple server-rendered UI with clean CSS and small JavaScript helpers
- Markdown export for generated plans
- Tests for core app behavior and AI schema validation

## Quick Start

```bash
cd ai-project-architect-studio
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

## Configuration

Copy `.env.example` only if you need local overrides, then keep your real `.env` untracked.

```bash
copy .env.example .env
```

The app never needs real secrets for demo mode. To use an actual LLM provider, set:

```text
AI_PROVIDER=openai
OPENAI_API_KEY=your_key_here
```

Python 3.11+ is supported locally. The Docker image uses Python 3.12.

## Architecture

```text
UI -> FastAPI Routers -> Services -> AI Provider / Workflow -> Database / Exporter
```

The current implementation keeps the AI provider pluggable. `DemoAIProvider` produces deterministic portfolio-quality plans without network access. `OpenAILangChainProvider` is loaded lazily only when selected, so secrets and optional AI dependencies stay isolated.

## Commands

```bash
pytest
ruff check .
uvicorn app.main:app --reload
```

## Security Notes

- `.env` and `.env.*` are ignored.
- `.env.example` contains placeholders only.
- API keys are read from process environment.
- Generated exports are ignored by Git.
- The app does not log API keys or raw environment values.
