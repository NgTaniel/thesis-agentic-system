import os
import psycopg

from fastapi import FastAPI, APIRouter, Request, status, HTTPException
from uuid import uuid4
from graph.build import build
from contextlib import asynccontextmanager
from langgraph.checkpoint.postgres import PostgresSaver
from api.models import ProjectResponse, AnswerRequest, ProjectSummary
from langgraph.types import Command
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

from graph.stages import STAGES

router = APIRouter()

load_dotenv()

# Later on: Get listing all project threads for the sidebar component
def init_projects_table():
    with psycopg.connect(os.getenv("POSTGRES_URL")) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS projects (
            thread_id TEXT PRIMARY KEY,
            name TEXT NOT NULL DEFAULT 'Untitled project',
            created_at TIMESTAMPTZ NOT NULL DEFAULT now()
        )
    """)
        
# pseudocode (lifespan)
# open PostgresSaver connection, checkpointer.setup(), graph = build.compile(checkpointer), store both on app
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_projects_table()

    with PostgresSaver.from_conn_string(os.getenv("POSTGRES_URL")) as con:
        con.setup()
        app.state.graph = build.compile(checkpointer=con)
        yield # generator func pauses function execution, saves current state

app = FastAPI(lifespan=lifespan)

# prevent vite client blockage
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])

# runs the gate and graph nodes, minimises lag across stages
def run_graph_response(graph, thread_id, result, config):
    state = graph.get_state(config)
    values = state.values
    

    if result and "__interrupt__" in result:
        pending = result["__interrupt__"][-1].value
    elif state.tasks and state.tasks[0].interrupts:
        pending = state.tasks[0].interrupts[0].value
    else:
        pending = None

    node_next = state.next[0] if state.next else None

    stage = (node_next.removesuffix("_gate").removesuffix("_ask").removesuffix("_confirm") if node_next else values.get("stuck_on"))
    verdict = (values.get("verdicts") or {}).get(stage)

    if pending is None and verdict:
        pending = verdict.get("follow_up_question")

    return {
        "thread_id": thread_id,
        "stage": stage,
        "question": pending,
        "verdict": verdict,
        "verdicts": values.get("verdicts", {}),
        "attempts": values.get("attempts", {}).get(stage, 0),
        "artefacts": values.get("artefacts", {}),
        "complete": pending is None,
        "stage_complete": bool(node_next and node_next.endswith("_confirm")),
        "placeholder": next((s.placeholder for s in STAGES if s.name == stage), ""),
        "intro": next((s.intro for s in STAGES if s.name == stage), ""),
        "history": values.get("history", []),
        "project_complete": node_next == "requirements",
    }

# endpoint for producing a project thread
@router.post("/projects", response_model=ProjectResponse)
def project_item(request: Request):
    thread_id = str(uuid4())
    config = {"configurable": { "thread_id": thread_id }}
    graph = request.app.state.graph

    with psycopg.connect(os.getenv("POSTGRES_URL")) as conn:
        conn.execute("INSERT INTO projects (thread_id) VALUES (%s)", (thread_id,))

    result = graph.invoke({}, config)

    return run_graph_response(graph, thread_id, result, config)

# remaining endpoints
# - Post /projects/{thread_id}/answer, body: {answer: str}, config = {thread_id}, if no pending interrupt: "nothing"
# result = graph.invoke(), return run_graph_response()
@router.post("/projects/{thread_id}/answer", response_model=ProjectResponse)
def project_answer(request: Request, thread_id: str, body: AnswerRequest):
    config = {"configurable": { "thread_id": thread_id }}

    graph = request.app.state.graph
    state = graph.get_state(config)

    if not (state.tasks and state.tasks[0].interrupts):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="There is nothing to answer"
        ) 
    if state.values.get("artefacts", {}) == {}:
        with psycopg.connect(os.getenv("POSTGRES_URL")) as conn:
            raw_ans = body.answer[:60]
            proj_name = raw_ans.rsplit(" ", 1)[0] + "..." if len(body.answer) > 60 else body.answer
            conn.execute(
                "UPDATE projects SET name = %s WHERE thread_id = %s AND name = 'Untitled project'",
                (proj_name, thread_id),
            )

    result = graph.invoke(Command(resume=body.answer), config)

    return run_graph_response(graph, thread_id, result, config)

# - Get /projects/{thread_id}, config = {thread_id}, state=get_state(), return run_graph_response()
@router.get("/projects/{thread_id}", response_model=ProjectResponse)
def receive_threads(request: Request, thread_id: str):
    config = {"configurable": { "thread_id": thread_id }}
    graph = request.app.state.graph
    
    return run_graph_response(graph, thread_id, None, config)

# navigates to a specific position for review
@router.post("/projects/{thread_id}/goto/{stage}", response_model=ProjectResponse)
def project_goto(request: Request, thread_id: str, stage: str):
    config = {"configurable": { "thread_id": thread_id }}
    graph = request.app.state.graph
    exist_verdicts = graph.get_state(config).values.get("verdicts", {})
    # artefacts = graph.get_state(config).values.get("artefacts", {})
    # existing = artefacts.get(stage, "")

    verdicts = {**exist_verdicts,
                stage: {"fail_criterion": "revisiting", 
                        "follow_up_question": "You are revisiting this stage. Edit your current answer below and re-submit: "}}

    graph.update_state(config, {"verdicts": verdicts, "stuck_on": stage}, as_node=f"{stage}_ask")
    # print("after update, next:", graph.get_state(config).next)

    # result = graph.invoke(None, config)

    # print("after invoke, next:", graph.get_state(config).next)
    # print("interrupt:", result.get("__interrupt__"))

    return run_graph_response(graph, thread_id, None, config)

@router.get("/projects", response_model=list[ProjectSummary])
def list_projects():
    with psycopg.connect(os.getenv("POSTGRES_URL")) as conn:
        rows = conn.execute(
            "SELECT thread_id, name, created_at FROM projects ORDER BY created_at DESC"
        ).fetchall()
    
    return [{"thread_id": row[0], "name": row[1], "created_at": row[2].isoformat()} for row in rows]

app.include_router(router)