import pytest
from pydantic import ValidationError

from app.ai.providers import DemoAIProvider
from app.schemas.plan import ProjectGenerateRequest
from app.services.markdown import plan_to_markdown


@pytest.mark.asyncio
async def test_demo_provider_returns_valid_plan():
    provider = DemoAIProvider()
    plan = await provider.generate_plan(
        ProjectGenerateRequest(
            idea="Build an AI research assistant for PDF documents with citations.",
            complexity="portfolio",
            preferred_stack="FastAPI, LangChain, PostgreSQL",
            target_users="students, researchers",
        )
    )

    assert plan.title
    assert plan.core_features
    assert plan.tech_stack.backend


@pytest.mark.asyncio
async def test_markdown_contains_major_sections():
    provider = DemoAIProvider()
    plan = await provider.generate_plan(
        ProjectGenerateRequest(idea="Build an AI project planner for developers.")
    )
    markdown = plan_to_markdown(plan)

    assert "## API Routes" in markdown
    assert "## Security Plan" in markdown
    assert "## Future Upgrades" in markdown


def test_generation_request_rejects_short_ideas():
    with pytest.raises(ValidationError):
        ProjectGenerateRequest(idea="too short")

