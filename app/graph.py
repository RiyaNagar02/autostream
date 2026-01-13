from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.nodes import intent_node, product_node, lead_node


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("intent", intent_node)
    graph.add_node("product", product_node)
    graph.add_node("lead", lead_node)

    graph.set_entry_point("intent")

    def route(state):
        if state["intent"] == "PRODUCT_QUERY":
            return "product"
        if state["intent"] == "HIGH_INTENT":
            return "lead"
        return "product"

    graph.add_conditional_edges("intent", route)

    # Go to END instead of looping back
    # This ends the graph execution after each node
    graph.add_edge("product", END)
    graph.add_edge("lead", END)

    return graph.compile()