import operator

from langgraph.types import interrupt, Command
from langgraph.graph import StateGraph, START, END
from typing_extensions import Annotated, TypedDict
from langgraph.checkpoint.memory import InMemorySaver


# defining nodes
class State(TypedDict):
    val: Annotated[list[str], operator.add]

def node_a(state: State):
    value_a = interrupt("node_a")
    return {"val": [f"a:{value_a}"]}

def node_b(state: State):
    value_b = interrupt("node_b")
    return {"val": [f"b:{value_b}"]}

# defining the graph
build = (
    StateGraph(State)
    .add_node("node_a", node_a)
    .add_node("node_b", node_b)
    .add_edge(START, "node_a")
    .add_edge("node_a", "node_b")
    .add_edge("node_b", END)
    .compile(checkpointer=InMemorySaver())
)

config = {"configurable": {"thread_id": "1"}}

# To stream events to drive run, sequential nodes hitting interrupt
stream = build.stream_events({"val": []}, config, version="v3")

print("Stream Interrupts: ", stream.interrupts)
while stream.interrupts:
    # resumes all interrupts and workflows
    resume_mapping = {}

    # enables user input and execution pauses for the above "build" graph
    for index in stream.interrupts:
        ans = input(f"\n[{index.value}]")
        resume_mapping[index.id] = ans

    stream = build.stream_events(Command(resume=resume_mapping), config, version="v3")
    _ = stream.output


print("Final state: ", stream.output)
