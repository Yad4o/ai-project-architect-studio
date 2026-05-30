from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_dashboard_renders():
    with TestClient(app) as client:
        response = client.get("/")

    assert response.status_code == 200
    assert "Create Project Plan" in response.text


def test_generate_project_redirects_to_detail():
    with TestClient(app) as client:
        response = client.post(
            "/projects/generate",
            data={
                "idea": "Build an AI planner that creates architecture documents.",
                "complexity": "portfolio",
                "preferred_stack": "FastAPI, LangChain, PostgreSQL",
                "target_users": "developers",
            },
            follow_redirects=False,
        )

    assert response.status_code == 303
    assert response.headers["location"].startswith("/projects/")

