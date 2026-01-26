from langgraph.graph import StateGraph, START, END
import json
from src.state import SayPlanState
from src.nodes import search_node, planning_node, setup_node, verify_node

def route_search(state: SayPlanState):
    """Decide whether to continue searching or switch to planning."""
    
    # Check if last message indicates switch to planning mode
    try:
        content = state["messages"][-1].content
        clean_content = content.replace("```json", "").replace("```", "").strip()
        parsed = json.loads(clean_content)
        
        mode = parsed.get("mode")
        command = parsed.get("command", {})
        cmd_name = command.get("command_name")
        
        if mode == "planning" or cmd_name == "verify_plan":
            return "planning_node"
            
    except:
        # Fallback to string check if parsing fails
        if "planning" in content.lower() and "mode" in content.lower():
            return "planning_node"
            
    return "search_node"

def route_verification(state: SayPlanState):
    """Decide whether to retry planning or finish."""
    feedback = state.get("feedback")
    if feedback and "Plan succeeded" in feedback:
        return END
    
    if state.get("plan_attempts", 0) > 3:
        return END # Give up
        
    return "planning_node"

from src.state import SayPlanState, SayPlanInput

def build_graph():
    workflow = StateGraph(SayPlanState, input=SayPlanInput, output=SayPlanState)
    
    workflow.add_node("setup_node", setup_node)
    workflow.add_node("search_node", search_node)
    workflow.add_node("planning_node", planning_node)
    workflow.add_node("verify_node", verify_node)
    
    workflow.add_edge(START, "setup_node")
    workflow.add_edge("setup_node", "search_node")
    
    workflow.add_conditional_edges(
        "search_node",
        route_search,
        {
            "search_node": "search_node",
            "planning_node": "planning_node"
        }
    )
    
    workflow.add_edge("planning_node", "verify_node")
    
    workflow.add_conditional_edges(
        "verify_node",
        route_verification,
        {
            "planning_node": "planning_node",
            END: END
        }
    )
    
    return workflow.compile()

graph = build_graph()
