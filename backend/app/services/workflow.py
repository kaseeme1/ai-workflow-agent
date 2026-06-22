"""
Workflow service — executes multi-step pipelines via secure API calls.
Add your own steps by writing functions that accept and return a context dict.
"""

from typing import Any


async def run_workflow(steps: list[dict], initial_context: dict[str, Any]) -> dict[str, Any]:
    context = initial_context.copy()

    for step in steps:
        step_name = step.get("name", "unnamed step")
        action = step.get("action")

        if not callable(action):
            raise ValueError(f"Step '{step_name}' is missing a callable 'action'.")

        print(f"[workflow] Running step: {step_name}")
        context = await action(context)

    return context


# ---------------------------------------------------------------------------
# Example actions — replace with your real integrations
# ---------------------------------------------------------------------------

async def example_fetch_action(context: dict) -> dict:
    """Placeholder: fetch data from an external API."""
    context["fetched_data"] = {"example": True}
    return context


async def example_transform_action(context: dict) -> dict:
    """Placeholder: transform the fetched data."""
    raw = context.get("fetched_data", {})
    context["transformed_data"] = {k: str(v).upper() for k, v in raw.items()}
    return context
