from app.schemas.plan import ProjectPlan


def plan_to_markdown(plan: ProjectPlan) -> str:
    lines: list[str] = [
        f"# {plan.title}",
        "",
        "## Summary",
        plan.summary,
        "",
        "## Problem Statement",
        plan.problem_statement,
        "",
        "## Target Users",
        *_bullets(plan.target_users),
        "",
        "## Core Features",
        *_feature_bullets(plan.core_features),
        "",
        "## Advanced Features",
        *_feature_bullets(plan.advanced_features),
        "",
        "## Tech Stack",
        *_stack_lines(plan),
        "",
        "## Architecture",
        *_bullets(plan.architecture),
        "",
        "## API Routes",
        *[f"- `{route.method} {route.path}`: {route.purpose}" for route in plan.api_routes],
        "",
        "## Database Tables",
        *[
            f"- `{table.name}`: {table.purpose} Fields: {', '.join(table.fields)}"
            for table in plan.database_tables
        ],
        "",
        "## AI Workflows",
        *_bullets(plan.ai_workflows),
        "",
        "## Security Plan",
        *_bullets(plan.security_plan),
        "",
        "## Testing Plan",
        *_bullets(plan.testing_plan),
        "",
        "## Deployment Plan",
        *_bullets(plan.deployment_plan),
        "",
        "## Roadmap",
        *_roadmap_lines(plan),
        "",
        "## Risks",
        *[f"- **{item.risk}** Mitigation: {item.mitigation}" for item in plan.risks],
        "",
        "## Future Upgrades",
        *_bullets(plan.future_upgrades),
        "",
    ]
    return "\n".join(lines)


def _bullets(items: list[str]) -> list[str]:
    return [f"- {item}" for item in items]


def _feature_bullets(features) -> list[str]:
    return [
        f"- **{feature.name}** ({feature.priority}): {feature.description}"
        for feature in features
    ]


def _stack_lines(plan: ProjectPlan) -> list[str]:
    stack = plan.tech_stack
    return [
        f"- Backend: {', '.join(stack.backend)}",
        f"- Frontend: {', '.join(stack.frontend)}",
        f"- Database: {', '.join(stack.database)}",
        f"- AI: {', '.join(stack.ai)}",
        f"- DevOps: {', '.join(stack.devops)}",
    ]


def _roadmap_lines(plan: ProjectPlan) -> list[str]:
    lines: list[str] = []
    for phase in plan.roadmap:
        lines.append(f"### {phase.name}")
        lines.append(phase.goal)
        lines.extend(_bullets(phase.tasks))
        lines.append("")
    return lines

