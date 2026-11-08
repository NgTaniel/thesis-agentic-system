from pydantic import BaseModel, Field

# helper class for the fail criterion, clearer reasoning and follow-up socratic (removes repetition)
class BaseGate(BaseModel):
    reasoning: str = Field(description="Two or three sentences explaining what you found in the student's answer, with reference to their specific wording. State what is present before what is missing, and address them as 'you'.")
    fail_criterion: str | None = Field(description="Name the criterion that should be addressed first, otherwise None if all passes")
    follow_up_question: str = Field(description="One follow-up question to prompt the student to understand the gap independently")

class ProblemGate(BaseGate):
    """Pre-criterion assessment of a student's problem statement, and the following evaluation of the design thinking process"""

    is_problem_not_solution: bool = Field(description="Please describe what the issue is, not what is to be built")
    has_specific_user: bool = Field(description="Name a specific user group that is mostly affected")
    has_current_pain: bool = Field(description="List their current or past pain points")
    has_consequence: bool = Field(description="State the consequence of neglecting these pain points")

class PersonaGate(BaseGate):
    """Criteria of a student's persona"""

    is_grounded_in_problem: bool = Field(description="Introduce the persona that is built from their pain points and empirical research")
    has_goal: bool = Field(description="State what the persona hopes to achieve and accomplish through a product or service")
    has_frustration: bool = Field(description="Highlight what are their main frustrations are caused by the surrounding problems")

class JourneyGate(BaseGate):
    """Criteria of the user's journey"""

    describes_state: bool = Field(description="What happens now without the solution")
    sequential_steps: bool = Field(description="Follows the chronological process to view how the user interacts with a product or system")
    breakdown: bool = Field(description="States specifically where the journey fails")

class ScopeGate(BaseGate):
    """Evaluating the requirements according to MOSCOW (Must have, Should have, Could have, Won't have)"""

    has_moscow_split: bool = Field(description="Clear distinguishment between requirements should must, should, could or won't have that is relevant for the problem")
    bounded_list: bool = Field(description="What is realistic for the timeline")
    problem_traceability: bool = Field(description="Can features and requirements be traced back to the user problem?")
    untraceable_features: list[str] = Field(description="List features that cannot be traced to the specific problem")

class InputKind(BaseModel):
    """Whether the student's input is an attempt at the artefact or a question about the process."""

    is_attempt: bool = Field(description="True if this is a genuine attempt at the artefact. False if it is a question, a request for help, confusion, or off-topic.")
    reply: str | None = Field(description="If it is not an attempt, a short helpful answer to what they asked. None otherwise.")