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
_ = stream.output

print("Stream Interrupts: ", stream.interrupts)

# resumes all interrupts and workflows
resume_mapping = {
    i.id: f"answer for {i.value}" for i in stream.interrupts
}

resumed = build.stream_events(Command(resume=resume_mapping), config, version="v3")

print("Final state: ", resumed.output)
