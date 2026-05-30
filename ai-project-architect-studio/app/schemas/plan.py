from pydantic import BaseModel, Field


class Feature(BaseModel):
    name: str
    description: str
    priority: str = Field(pattern="^(must-have|should-have|could-have)$")


class TechStack(BaseModel):
    backend: list[str]
    frontend: list[str]
    database: list[str]
    ai: list[str]
    devops: list[str]


class ApiRoute(BaseModel):
    method: str
    path: str
    purpose: str


class DatabaseTable(BaseModel):
    name: str
    fields: list[str]
    purpose: str


class RoadmapPhase(BaseModel):
    name: str
    goal: str
    tasks: list[str]


class RiskItem(BaseModel):
    risk: str
    mitigation: str


class ProjectPlan(BaseModel):
    title: str
    summary: str
    target_users: list[str]
    problem_statement: str
    core_features: list[Feature]
    advanced_features: list[Feature]
    tech_stack: TechStack
    architecture: list[str]
    api_routes: list[ApiRoute]
    database_tables: list[DatabaseTable]
    ai_workflows: list[str]
    security_plan: list[str]
    testing_plan: list[str]
    deployment_plan: list[str]
    roadmap: list[RoadmapPhase]
    risks: list[RiskItem]
    future_upgrades: list[str]


class ProjectGenerateRequest(BaseModel):
    idea: str = Field(min_length=10, max_length=4000)
    complexity: str = "portfolio"
    preferred_stack: str = "FastAPI, LangChain, PostgreSQL, simple web UI"
    target_users: str = "developers and students"


class ChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=2000)

