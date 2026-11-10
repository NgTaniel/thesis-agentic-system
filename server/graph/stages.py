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
    placeholder: str = ""
    intro: str = ""

STAGES = [
    Stage(
        name="problem",
        artefact="problem statement",
        question="What problem are you attempting to address?",
        source="problem-framing",
        schema=ProblemGate,
        next="persona",
        context=[],
        placeholder="Describe who is struggling and what goes wrong for them...",
        intro="Before designing anything, you need to be clear on what is wrong and for whom. The checks below are what the agent looks for in a well-framed problem."
    ),
    Stage(
        name="persona",
        artefact="persona",
        question="Who is one specific person affected, and what interrupts them?",
        source="persona",
        schema=PersonaGate,
        next="journey",
        context=["problem"],
        placeholder="Describe one person, their goal and what interferes them...",
        intro="A persona transforms your problem into a specific person, with a scenario showing a moment the problem interfered with them. The checks below are what the agent is looking for."
    ),
    Stage(
        name="journey",
        artefact="user journey",
        question="What activities does this person do, step by step without your solution?",
        source="user-journey",
        schema=JourneyGate,
        next="scope",
        context=["problem", "persona"],
        placeholder="For the journey, start off with Step 1: they realise they need...",
        intro="Map what this person does today without any solution, shows where their effort is wasted. The criteria below are what the agent looks for."
    ),
    Stage(
        name="scope",
        artefact="scope",
        question="List your features/requirements and split them into Must, Should, Could and Won't have.",
        source="moscow",
        schema=ScopeGate,
        next="requirements",
        context=["problem", "persona", "journey"],
        placeholder="List requirements the user and system needs, starting from: Must have: ... Should have: ... Could have: ...",
        intro="Now it is time to decide what you would build. Remember that every must-have should trace back to the problem you framed, and the checks are what the agent is looking for."
    )
]