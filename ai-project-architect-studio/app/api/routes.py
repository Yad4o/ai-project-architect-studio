from pathlib import Path

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.api.deps import DbDep, SettingsDep
from app.schemas.plan import ChatRequest, ProjectGenerateRequest
from app.services.project_service import ProjectService

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parents[1] / "templates"))


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: DbDep, settings: SettingsDep):
    service = ProjectService(db, settings)
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "projects": service.list_projects(), "settings": settings},
    )


@router.post("/projects/generate")
async def generate_project(
    db: DbDep,
    settings: SettingsDep,
    idea: str = Form(...),
    complexity: str = Form("portfolio"),
    preferred_stack: str = Form("FastAPI, LangChain, PostgreSQL, simple web UI"),
    target_users: str = Form("developers and students"),
):
    service = ProjectService(db, settings)
    project = await service.generate_project(
        ProjectGenerateRequest(
            idea=idea,
            complexity=complexity,
            preferred_stack=preferred_stack,
            target_users=target_users,
        )
    )
    return RedirectResponse(url=f"/projects/{project.id}", status_code=303)


@router.get("/projects/{project_id}", response_class=HTMLResponse)
def project_detail(project_id: int, request: Request, db: DbDep, settings: SettingsDep):
    service = ProjectService(db, settings)
    project = service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return templates.TemplateResponse(
        "project_detail.html",
        {
            "request": request,
            "project": project,
            "messages": service.list_messages(project),
            "settings": settings,
        },
    )


@router.post("/projects/{project_id}/chat")
async def chat(project_id: int, db: DbDep, settings: SettingsDep, message: str = Form(...)):
    service = ProjectService(db, settings)
    project = service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    await service.refine_project(project, ChatRequest(message=message))
    return RedirectResponse(url=f"/projects/{project.id}#chat", status_code=303)


@router.post("/projects/{project_id}/export")
def export_project(project_id: int, db: DbDep, settings: SettingsDep):
    service = ProjectService(db, settings)
    project = service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    path = service.export_markdown(project)
    return FileResponse(path, media_type="text/markdown", filename=path.name)

