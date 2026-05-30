from abc import ABC, abstractmethod

from app.core.config import Settings
from app.schemas.plan import (
    ApiRoute,
    ChatRequest,
    DatabaseTable,
    Feature,
    ProjectGenerateRequest,
    ProjectPlan,
    RiskItem,
    RoadmapPhase,
    TechStack,
)


class AIProvider(ABC):
    name: str
    model_name: str

    @abstractmethod
    async def generate_plan(self, request: ProjectGenerateRequest) -> ProjectPlan:
        raise NotImplementedError

    @abstractmethod
    async def refine_plan(self, plan: ProjectPlan, request: ChatRequest) -> str:
        raise NotImplementedError


class DemoAIProvider(AIProvider):
    name = "demo"
    model_name = "deterministic-planner"

    async def generate_plan(self, request: ProjectGenerateRequest) -> ProjectPlan:
        title = _title_from_idea(request.idea)
        return ProjectPlan(
            title=title,
            summary=(
                f"{title} is a portfolio-grade AI developer tool planned around "
                f"{request.preferred_stack}. It turns a rough idea into a validated, "
                "exportable engineering blueprint with modern AI workflow practices."
            ),
            target_users=[part.strip() for part in request.target_users.split(",") if part.strip()]
            or ["developers", "students"],
            problem_statement=(
                "Teams and learners often have strong app ideas but lack a clear path from "
                "concept to architecture, API design, data modeling, security, testing, and deployment."
            ),
            core_features=[
                Feature(
                    name="AI project generator",
                    description="Create a structured project plan from a natural-language idea.",
                    priority="must-have",
                ),
                Feature(
                    name="Plan refinement chat",
                    description="Ask follow-up questions and improve specific sections of the plan.",
                    priority="must-have",
                ),
                Feature(
                    name="Markdown export",
                    description="Export generated plans as professional project documentation.",
                    priority="must-have",
                ),
                Feature(
                    name="Saved project history",
                    description="Store generated plans and revisit them from the dashboard.",
                    priority="should-have",
                ),
            ],
            advanced_features=[
                Feature(
                    name="LangGraph workflow",
                    description="Split planning into analysis, architecture, validation, and review nodes.",
                    priority="should-have",
                ),
                Feature(
                    name="RAG technology knowledge base",
                    description="Retrieve curated architecture guidance before generating recommendations.",
                    priority="should-have",
                ),
                Feature(
                    name="AI evaluation suite",
                    description="Score output quality for completeness, modernity, and security coverage.",
                    priority="could-have",
                ),
            ],
            tech_stack=TechStack(
                backend=["Python 3.12+", "FastAPI", "Pydantic v2", "SQLAlchemy 2.x"],
                frontend=["Jinja2", "HTMX-ready HTML", "Vanilla JavaScript", "Modern CSS"],
                database=["SQLite for local demo", "PostgreSQL for production", "pgvector future RAG"],
                ai=["LangChain provider boundary", "LangGraph workflow design", "Structured output"],
                devops=["Docker", "GitHub Actions", "Ruff", "Pytest"],
            ),
            architecture=[
                "FastAPI routes receive validated requests and delegate to service classes.",
                "AI providers are isolated behind an interface so demo and real model modes share one contract.",
                "Plans are persisted as structured JSON plus Markdown for export and display.",
                "Future RAG can attach pgvector retrieval before the planning workflow.",
            ],
            api_routes=[
                ApiRoute(method="GET", path="/", purpose="Render dashboard with recent projects."),
                ApiRoute(method="POST", path="/projects/generate", purpose="Generate and save a plan."),
                ApiRoute(method="GET", path="/projects/{project_id}", purpose="Show project detail."),
                ApiRoute(method="POST", path="/projects/{project_id}/chat", purpose="Refine a saved plan."),
                ApiRoute(method="POST", path="/projects/{project_id}/export", purpose="Export Markdown."),
            ],
            database_tables=[
                DatabaseTable(
                    name="projects",
                    fields=["id", "title", "idea", "generated_plan_json", "generated_plan_markdown"],
                    purpose="Store generated project plans.",
                ),
                DatabaseTable(
                    name="messages",
                    fields=["id", "project_id", "role", "content", "created_at"],
                    purpose="Store project-specific refinement chat history.",
                ),
                DatabaseTable(
                    name="ai_runs",
                    fields=["id", "project_id", "workflow_name", "model_provider", "status"],
                    purpose="Audit AI calls and prepare for observability.",
                ),
            ],
            ai_workflows=[
                "Analyze the idea and infer project type.",
                "Generate requirements and feature priorities.",
                "Generate architecture, API routes, and data model.",
                "Review for missing security, testing, deployment, and future-readiness.",
                "Validate the final response against a Pydantic schema.",
            ],
            security_plan=[
                "Read secrets from environment variables only.",
                "Keep .env files ignored and ship only .env.example placeholders.",
                "Validate requests with Pydantic models.",
                "Add rate limiting before public deployment.",
                "Avoid logging API keys or full sensitive prompts.",
            ],
            testing_plan=[
                "Unit test schema validation and Markdown rendering.",
                "Integration test project generation and detail pages.",
                "Mock real LLM calls in CI.",
                "Add evaluation fixtures for common app ideas.",
            ],
            deployment_plan=[
                "Use Docker for repeatable runtime packaging.",
                "Deploy FastAPI behind an ASGI server.",
                "Use managed PostgreSQL in production.",
                "Store exports outside Git and restrict access by project ownership.",
            ],
            roadmap=[
                RoadmapPhase(
                    name="MVP",
                    goal="Generate, save, view, chat, and export project plans.",
                    tasks=["Build FastAPI app", "Add database models", "Add demo AI provider", "Create UI"],
                ),
                RoadmapPhase(
                    name="AI Depth",
                    goal="Add real provider support and workflow orchestration.",
                    tasks=["Add LangChain provider", "Introduce LangGraph nodes", "Track AI runs"],
                ),
                RoadmapPhase(
                    name="Production Polish",
                    goal="Improve quality, observability, and deployment.",
                    tasks=["Add evals", "Add OpenTelemetry", "Add PostgreSQL/pgvector deployment"],
                ),
            ],
            risks=[
                RiskItem(
                    risk="AI output becomes too generic.",
                    mitigation="Use structured schemas, refinement chat, and future RAG context.",
                ),
                RiskItem(
                    risk="Secrets accidentally leak into the repository.",
                    mitigation="Ignore .env files, use placeholders only, and load keys from environment.",
                ),
                RiskItem(
                    risk="Model provider APIs change.",
                    mitigation="Keep provider-specific logic behind one interface.",
                ),
            ],
            future_upgrades=[
                "PostgreSQL + pgvector knowledge retrieval.",
                "LangGraph persisted checkpoints.",
                "Mermaid architecture diagram export.",
                "GitHub issue and repo scaffold generation.",
                "OpenTelemetry traces and AI quality dashboard.",
            ],
        )

    async def refine_plan(self, plan: ProjectPlan, request: ChatRequest) -> str:
        return (
            f"Refinement note for **{plan.title}**\n\n"
            f"Request: {request.message}\n\n"
            "Recommended update:\n"
            "- Keep the MVP focused on generate, save, refine, and export.\n"
            "- Add the requested detail as a new section instead of disturbing the core architecture.\n"
            "- Validate any generated structure with Pydantic before saving it.\n"
            "- If the request adds production behavior, add tests and an observability event with it."
        )


class OpenAILangChainProvider(AIProvider):
    name = "openai"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.model_name = settings.openai_model

    async def generate_plan(self, request: ProjectGenerateRequest) -> ProjectPlan:
        if not self.settings.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY is required when AI_PROVIDER=openai.")

        from langchain.agents import create_agent
        from langchain_openai import ChatOpenAI

        model = ChatOpenAI(model=self.settings.openai_model, api_key=self.settings.openai_api_key)
        agent = create_agent(
            model=model,
            tools=[],
            response_format=ProjectPlan,
            system_prompt=(
                "You are a senior software architect. Generate modern, practical, "
                "portfolio-grade FastAPI and AI application plans. Avoid outdated libraries."
            ),
        )
        result = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": (
                            f"Idea: {request.idea}\n"
                            f"Complexity: {request.complexity}\n"
                            f"Preferred stack: {request.preferred_stack}\n"
                            f"Target users: {request.target_users}"
                        ),
                    }
                ]
            }
        )
        return result["structured_response"]

    async def refine_plan(self, plan: ProjectPlan, request: ChatRequest) -> str:
        if not self.settings.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY is required when AI_PROVIDER=openai.")

        from langchain_openai import ChatOpenAI

        model = ChatOpenAI(model=self.settings.openai_model, api_key=self.settings.openai_api_key)
        response = await model.ainvoke(
            (
                "Refine this project plan with a concise, actionable update.\n\n"
                f"Project title: {plan.title}\n"
                f"Summary: {plan.summary}\n"
                f"User request: {request.message}"
            )
        )
        return str(response.content)


def get_ai_provider(settings: Settings) -> AIProvider:
    if settings.ai_provider.lower() == "openai":
        return OpenAILangChainProvider(settings)
    return DemoAIProvider()


def _title_from_idea(idea: str) -> str:
    cleaned = " ".join(idea.strip().split())
    words = [word.strip(".,:;!?") for word in cleaned.split()[:6]]
    title = " ".join(word.capitalize() for word in words if word)
    return title or "AI Project Architect Studio"

