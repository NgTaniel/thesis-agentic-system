from pydantic import BaseModel

class AnswerRequest(BaseModel):
    answer: str

class ProjectResponse(BaseModel):
    thread_id: str
    stage: str | None
    question: str | None
    verdict: dict | None
    attempts: int
    artefacts: dict
    complete: bool
    