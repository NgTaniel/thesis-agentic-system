import os

from langchain_openai import ChatOpenAI
from .stages import STAGES
from .state import State
from .gate import create_grade, escalate, asking, confirmation
# from typing_extensions import Annotated, TypedDict, Literal
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.types import interrupt, Command

graph = StateGraph(State)

def requirements(state: State):
    req = interrupt("requirements")
    return {}


    
for stage in STAGES:
    # graph.add_node(stage.name, create_node(stage))
    graph.add_node(f"{stage.name}_gate", create_grade(stage))
    graph.add_node(f"{stage.name}_ask", asking(stage))
    graph.add_node(f"{stage.name}_confirm", confirmation(stage))
    # graph.add_edge(f"{stage.name}_ask", f"{stage.name}_gate")

graph.add_edge(START, f"{STAGES[0].name}_ask")
graph.add_node("requirements", requirements)
graph.add_node("escalate", escalate)
graph.add_edge("requirements", END)

build = graph