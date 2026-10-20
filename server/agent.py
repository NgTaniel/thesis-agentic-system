import operator
import os
import sys

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command
from langgraph.checkpoint.postgres import PostgresSaver

from graph.build import build

# def design(state: State):
#     ans = interrupt("Welcome, what is the problem you are trying to address? Begin a new project here or pick up from where you left off earlier")
#     res = llm.invoke(
#         f"The student user is trying to solve this problem {ans}\n"
#         "Is this statement a problem or a solution"
#         "Frame the problem, but do not give away the answer"
#     )

#     return {"val": [res.content]}

# class GraphState(TypedDict):
#     messages: list[BaseMessage]
#     context: str
#     answer: str

# llm = ChatOpenAI(model="gpt-4o-mini")
# retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# def retrieve_node(state: GraphState):
#     query = state["messages"][-1].content
#     docs = retriever.invoke(query)
#     context_text = "\n\n".join([d.page_content for d in docs])
#     return {"context": context_text}

# def generate_node(state: GraphState):
#     question = state["messages"][-1].content
#     context = state["context"]
#     prompt = f"Answer the question using the context below.\n\nContext:\n{context}\n\nQuestion: {question}"
#     response = llm.invoke(prompt)
#     return {"answer": response.content}

# # Build LangGraph workflow
# workflow = StateGraph(GraphState)
# workflow.add_node("retrieve", retrieve_node)
# workflow.add_node("generate", generate_node)

# workflow.add_edge(START, "retrieve")
# workflow.add_edge("retrieve", "generate")
# workflow.add_edge("generate", END)
load_dotenv()

# connection string for postgressaver
POSTGRE_URL = os.getenv("POSTGRES_URL")

thread = sys.argv[1] if len(sys.argv) > 1 else "1"
config = {"configurable": {"thread_id": thread}}

with PostgresSaver.from_conn_string(POSTGRE_URL) as checkpointer:

    # table setup
    checkpointer.setup()

    # new test: python3 agent.py test-a
    # compile langgraph
    graph = build.compile(checkpointer=checkpointer)

    # To stream events to drive run, sequential nodes hitting interrupt
    # stream = graph.stream_events({}, config, version="v3")
    # _ = stream.output
    result = graph.invoke({}, config)

    # print("Stream Interrupts: ", stream.interrupts)
    while "__interrupt__" in result:
        # resumes all interrupts and workflows
        # resume_mapping = {}
        inter = result["__interrupt__"][-1]
        ans = input(f"\n[{inter.value}]")
        result = graph.invoke(Command(resume=ans), config)

        print(f"interrupts pending: {[i.value[:50] for i in result['__interrupt__']]}")

        # enables user input and execution pauses for the above "build" graph
        # for index in stream.interrupts:
        #     ans = input(f"\n[{index.value}]")
        #     resume_mapping[index.id] = ans

        # stream = graph.stream_events(Command(resume=resume_mapping), config, version="v3")
        # _ = stream.output

    print("\nFinal state: ", graph.get_state(config).values)
