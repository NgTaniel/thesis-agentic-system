import os

from fastapi import FastAPI, APIRouter, Request
from uuid import uuid4
from graph.build import build
from contextlib import asynccontextmanager
from langgraph.checkpoint.postgres import PostgresSaver
from models import ProjectResponse, AnswerRequest
from dotenv import load_dotenv


router = APIRouter()

load_dotenv()

# pseudocode (lifespan)
# open PostgresSaver connection, checkpointer.setup(), graph = build.compile(checkpointer), store both on app
@asynccontextmanager
async def lifespan(app: FastAPI):
    with PostgresSaver.from_conn_string(os.getenv("POSTGRES_URL")) as con:
        con.setup()
        app.state.graph = build.compile(checkpointer=con)
        yield # generator func pauses function execution, saves current state

app = FastAPI(lifespan=lifespan)

def run_graph_response(graph, thread_id, result, config):
    state = graph.get_state(config)
    values = state.values

    if result and "__interrupt__" in result:
        pending = result["__interrupt__"][-1].value
    elif state.tasks and state.tasks[0].interrupts:
        pending = state.tasks[0].interrupts[0].value
    else:
        pending = None

    stage = values.get("stuck_on")
    verdict = (values.get("verdicts") or {}).get(stage)

    return {
        "thread_id": thread_id,
        "stage": stage,
        "question": pending,
        "verdict": verdict,
        "attempts": values.get("attempts", {}).get(stage, 0),
        "artefacts": values.get("artefacts", {}),
        "complete": pending is None
    }

# endpoint for producing a project thread
@router.post("/projects", response_model=ProjectResponse)
def project_item(request: Request):
    thread_id = str(uuid4())
    config = {"configurable": { "thread_id": thread_id }}
    graph = request.app.state.graph

    result = graph.invoke({}, config)

    return run_graph_response(graph, thread_id, result, config)

# remaining endpoints
# - Post /projects/{thread_id}/answer, body: {answer: str}, config = {thread_id}, if no pending interrupt: "nothing"
# result = graph.invoke(), return run_graph_response()
# - Get /projects/{thread_id}, config = {thread_id}, state=get_state(), return run_graph_response()
# Later on: Get listing all project threads for the sidebar component

app.include_router(router)