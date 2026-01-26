"""
Tool-Based Agent Graph for SayPlan
Uses single agent with tools instead of multiple nodes
"""

from langgraph.graph import StateGraph, START, END
from src.state import SayPlanState, SayPlanInput
from src.nodes import setup_node
from src.agent_node import agent_node


def route_agent(state: SayPlanState):
    """Decide whether agent should continue or end."""
    
    # Check if plan succeeded
    feedback = state.get("feedback", "")
    if feedback and "success" in feedback.lower():
        return END
    
    # Check attempt limits
    if state.get("plan_attempts", 0) >= 5:
        print("[WARN] Max plan attempts reached")
        return END
    
    # Continue
    return "agent_node"


def build_graph():
    """Build tool-based agent graph."""
    workflow = StateGraph(SayPlanState, input=SayPlanInput, output=SayPlanState)
    
    # Add nodes
    workflow.add_node("setup_node", setup_node)
    workflow.add_node("agent_node", agent_node)
    
    # Define edges
    workflow.add_edge(START, "setup_node")
    workflow.add_edge("setup_node", "agent_node")
    
    # Agent loop
    workflow.add_conditional_edges(
        "agent_node",
        route_agent,
        {
            "agent_node": "agent_node",
            END: END
        }
    )
    
    return workflow.compile()


graph = build_graph()
