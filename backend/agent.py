import operator
import os

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI

from typing_extensions import Annotated, TypedDict
from langgraph.types import interrupt, Command
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

llm = ChatOpenAI(
    model="claude-sonnet-4-5",
    base_url="https://openrouter.ai/api/v1", 
    api_key=os.getenv("OPENROUTER_API_KEY"),
    max_tokens=1024
    )


# defining nodes
class State(TypedDict):
    val: Annotated[list[str], operator.add]

def node_a(state: State):
    ans = interrupt("Welcome, what is the problem you are trying to address? Begin a new project here or pick up from where you left off earlier")
    res = llm.invoke(
        f"The student user is trying to solve this problem {ans}\n"
        "Is this statement a problem or a solution"
        "Frame the problem, but do not give away the answer"
    )

    return {"val": [res.content]}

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
