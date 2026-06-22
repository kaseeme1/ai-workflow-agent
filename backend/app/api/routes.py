from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from ..services.ai import stream_answer
from ..services.workflow import run_workflow, example_fetch_action, example_transform_action

router = APIRouter()


# ---------------------------------------------------------------------------
# Streaming answer endpoint
# ---------------------------------------------------------------------------

class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask(body: QuestionRequest):
    """
    Stream a cited answer from Groq.
    Sends Server-Sent Events (text/event-stream).
    """
    def event_stream():
        for chunk in stream_answer(body.question):
            yield f"data: {chunk}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


# ---------------------------------------------------------------------------
# Workflow endpoint
# ---------------------------------------------------------------------------

class WorkflowRequest(BaseModel):
    input: dict = {}


@router.post("/workflow/run")
async def run_workflow_endpoint(body: WorkflowRequest):
    """
    Execute the multi-step workflow pipeline.
    Replace the example steps with your real workflow steps.
    """
    steps = [
        {"name": "Fetch data", "action": example_fetch_action},
        {"name": "Transform data", "action": example_transform_action},
    ]

    result = await run_workflow(steps, body.input)
    return {"status": "completed", "result": result}
