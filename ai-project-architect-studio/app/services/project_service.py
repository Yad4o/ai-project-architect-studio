import json
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.ai.providers import get_ai_provider
from app.core.config import Settings
from app.models.ai_run import AIRun
from app.models.message import Message
from app.models.project import Project
from app.schemas.plan import ChatRequest, ProjectGenerateRequest, ProjectPlan
from app.services.markdown import plan_to_markdown


class ProjectService:
    def __init__(self, db: Session, settings: Settings) -> None:
        self.db = db
        self.settings = settings

    def list_projects(self) -> list[Project]:
        return list(self.db.scalars(select(Project).order_by(Project.created_at.desc())).all())

    def get_project(self, project_id: int) -> Project | None:
        return self.db.get(Project, project_id)

    async def generate_project(self, request: ProjectGenerateRequest) -> Project:
        provider = get_ai_provider(self.settings)
        plan = await provider.generate_plan(request)
        markdown = plan_to_markdown(plan)
        project = Project(
            title=plan.title,
            idea=request.idea,
            complexity=request.complexity,
            preferred_stack=request.preferred_stack,
            target_users=request.target_users,
            generated_plan_json=plan.model_dump_json(indent=2),
            generated_plan_markdown=markdown,
        )
        self.db.add(project)
        self.db.flush()
        self.db.add(
            AIRun(
                project_id=project.id,
                workflow_name="project_planner",
                model_provider=provider.name,
                model_name=provider.model_name,
                status="succeeded",
            )
        )
        self.db.commit()
        self.db.refresh(project)
        return project

    async def refine_project(self, project: Project, request: ChatRequest) -> Message:
        provider = get_ai_provider(self.settings)
        plan = ProjectPlan.model_validate(json.loads(project.generated_plan_json))
        self.db.add(Message(project_id=project.id, role="user", content=request.message))
        response = await provider.refine_plan(plan, request)
        message = Message(project_id=project.id, role="assistant", content=response)
        self.db.add(message)
        self.db.add(
            AIRun(
                project_id=project.id,
                workflow_name="project_refinement",
                model_provider=provider.name,
                model_name=provider.model_name,
                status="succeeded",
            )
        )
        self.db.commit()
        self.db.refresh(message)
        return message

    def list_messages(self, project: Project) -> list[Message]:
        return list(
            self.db.scalars(
                select(Message)
                .where(Message.project_id == project.id)
                .order_by(Message.created_at.asc())
            ).all()
        )

    def export_markdown(self, project: Project) -> Path:
        self.settings.export_dir.mkdir(exist_ok=True)
        safe_title = "".join(
            char.lower() if char.isalnum() else "-" for char in project.title
        ).strip("-")
        path = self.settings.export_dir / f"{project.id}-{safe_title or 'project-plan'}.md"
        path.write_text(project.generated_plan_markdown, encoding="utf-8")
        return path

