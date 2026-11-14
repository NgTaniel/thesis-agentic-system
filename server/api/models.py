from pydantic import BaseModel

class AnswerRequest(BaseModel):
    answer: str

class ProjectResponse(BaseModel):
    thread_id: str
    stage: str | None
    question: str | None
    verdict: dict | None
    verdicts: dict
    attempts: int
    artefacts: dict
    complete: bool
    stage_complete: bool
    placeholder: str
    intro: str
    history: list
    project_complete: bool

class ProjectSummary(BaseModel):
    thread_id: str
    name: str
    created_at: str