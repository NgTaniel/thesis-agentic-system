import operator
from typing import TypedDict, Annotated

def merge_dict(first: dict, second: dict) -> dict:
    return {**first, **second}

class State(TypedDict):
    artefacts: Annotated[dict, merge_dict]
    verdicts: Annotated[dict, merge_dict]
    attempts: Annotated[dict, merge_dict]
    stuck_on: str
    history: Annotated[list, operator.add]