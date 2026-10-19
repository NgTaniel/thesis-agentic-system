from pydantic import BaseModel
from dataclasses import dataclass, field
from .schema import ProblemGate, PersonaGate, JourneyGate, ScopeGate

# context is used to list specific, prior artefacts to include in the prompt so the gate can judge against it
@dataclass
class Stage:
    name: str
    artefact: str
    question: str
    source: str
    schema: type[BaseModel]
    next: str
    context: list[str] = field(default_factory=list)

STAGES = [
    Stage(
        name="problem",
        artefact="problem statement",
        question="What problem are you attempting to address?",
        source="problem-framing",
        schema=ProblemGate,
        next="persona",
        context=[]
    ),
    Stage(
        name="persona",
        artefact="persona",
        question="Who is one specific person affected, and what interrupts them?",
        source="persona",
        schema=PersonaGate,
        next="journey",
        context=["problem"]
    ),
    Stage(
        name="journey",
        artefact="user journey",
        question="What activities does this person do, step by step without your solution?",
        source="user-journey",
        schema=JourneyGate,
        next="scope",
        context=["problem", "persona"]
    ),
    Stage(
        name="scope",
        artefact="scope",
        question="List your features/requirements and split them into Must, Should, Could and Won't have.",
        source="moscow",
        schema=ScopeGate,
        next="requirements",
        context=["problem", "persona", "journey"]
    )
]