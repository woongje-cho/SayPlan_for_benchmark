"""
SayPlan Tools for LangChain Agent
Converts SayPlan operations into LangChain tools for function calling.
"""

from langchain_core.tools import tool
from typing import Dict, Any, List
import json
from src.scene_graph import update_sg
from src.pathfinder import refine_plan as path_refine
from src.sayplan_simulator import SayPlanSimulator

@tool
def expand_node(node_name: str) -> str:
    """
    Expand a node in the scene graph to reveal its connected objects and assets.
    
    Args:
        node_name: Name of the room/node to expand (e.g., "kitchen_19")
        
    Returns:
        Status message about expansion
    """
    # Note: This tool will be bound with state context
    return f"expand:{node_name}"


@tool
def contract_node(node_name: str) -> str:
    """
    Contract a node in the scene graph to hide objects and reduce memory usage.
    
    Args:
        node_name: Name of the room/node to contract
        
    Returns:
        Status message about contraction
    """
    return f"contract:{node_name}"


@tool  
def switch_to_planning() -> str:
    """
    Switch from exploration mode to planning mode.
    Call this when you have explored enough rooms to create a plan.
    
    Returns:
        Confirmation message
    """
    return "mode:planning"


@tool
def generate_and_verify_plan(plan: str) -> str:
    """
    Generate a high-level task plan and verify it using forward simulation.
    
    Args:
        plan: Task plan as string with actions in parentheses, e.g.:
              "(goto kitchen_20) (access book_78) (pickup book_78) (goto bedroom_9) (release book_78)"
    
    Returns:
        Verification result: "success" or error message
    """
    return f"verify:{plan}"
