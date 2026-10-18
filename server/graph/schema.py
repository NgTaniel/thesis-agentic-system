from pydantic import BaseModel, Field

class ProblemGate(BaseModel):
    """Pre-criterion assessment of a student's problem statement, and the following evaluation of the design thinking process"""

    is_problem_not_solution: bool = Field(description="Please describe what the issue is, not what is to be built")
    has_specific_user: bool = Field(description="Name a specific user group that is mostly affected")
    has_current_pain: bool = Field(description="List their current or past pain points")
    has_consequence: bool = Field(description="State the consequence of neglecting these pain points")
    fail_criterion: str | None = Field(description="Name the criterion that should be addressed first, otherwise None if all passes")
    follow_up_question: str = Field(description="One follow-up question to prompt the student to understand the gap independently")