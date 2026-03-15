from langgraph.graph import StateGraph, END

from app.graph.generate import generate
from app.graph.state import GraphState
from app.graph.nodes import retrieve

def build_graph():

    workflow = StateGraph(GraphState)

    workflow.add_node("retrieve", retrieve)
    workflow.add_node("generate", generate)

    workflow.set_entry_point("retrieve")

    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", END)

    return workflow.compile()