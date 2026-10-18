from pydantic import BaseModel
from dataclasses import dataclass
from .schema import ProblemGate

@dataclass
class Stage:
    name: str
    artefact: str
    question: str
    source: str
    schema: type[BaseModel]
    next: str

STAGES = [
    Stage(
        name="problem",
        artefact="problem statement",
        question="What problem are you attempting to address?",
        source="problem_framing",
        schema=ProblemGate,
        next="persona"
    )
]