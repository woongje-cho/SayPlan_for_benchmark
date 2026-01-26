"""
Agent-based SayPlan Workflow
Single agent with tools for exploration, planning, and verification
"""

import json
from typing import Annotated
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from src.state import SayPlanState
from data.scene_graph import update_sg
from src.pathfinder import refine_plan as dijkstra_refine
from src.sayplan_simulator import SayPlanSimulator

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0)

def create_sayplan_tools(state: SayPlanState):
    """
    Create tools bound to current state.
    Tools will have access to scene_graph, memory, etc.
    """
    from langchain_core.tools import tool
    
    @tool
    def expand_node(node_name: str) -> str:
        """
        Expand a room node to reveal its contents (objects, assets).
        
        Args:
            node_name: Name of room to expand (e.g., "kitchen_19", "bedroom_6")
        
        Returns:
            Confirmation message with discovered items
        """
        nonlocal state
        
        if node_name in state["memory"]:
            return f"ERROR: Node '{node_name}' is already expanded. Choose a different node."
        
        if node_name not in state["scene_graph"]["rooms"]:
            return f"ERROR: Node '{node_name}' does not exist in scene graph."
        
        # Perform expansion
        new_graph = update_sg(
            state["collapsed_graph"],
            state["scene_graph"],
            "expand",
            node_name
        )
        
        state["collapsed_graph"] = new_graph
        state["memory"].append(node_name)
        
        # Report what was found
        items = new_graph["rooms"][node_name].get("items", {})
        if items:
            item_list = ", ".join(items.keys())
            return f"Expanded '{node_name}'. Found items: {item_list}"
        else:
            return f"Expanded '{node_name}'. No items found."
    
    @tool
    def contract_node(node_name: str) -> str:
        """
        Contract a room node to hide its contents and save memory.
        
        Args:
            node_name: Name of room to contract
        
        Returns:
            Confirmation message
        """
        nonlocal state
        
        if node_name not in state["memory"]:
            return f"ERROR: Node '{node_name}' is not expanded. Cannot contract."
        
        # Perform contraction
        new_graph = update_sg(
            state["collapsed_graph"],
            state["scene_graph"],
            "contract",
            node_name
        )
        
        state["collapsed_graph"] = new_graph
        state["memory"].remove(node_name)
        
        return f"Contracted '{node_name}'. Memory freed."
    
    @tool
    def create_and_verify_plan(plan: str) -> str:
        """
        Create a task plan and verify it using forward simulation.
        
        Args:
            plan: High-level plan string with actions like:
                  "(goto kitchen_20) (access book_78) (pickup book_78) (goto bedroom_9) (release book_78)"
        
        Returns:
            Verification result - either "SUCCESS" or detailed error message
        """
        nonlocal state
        
        # Refine plan (expand goto actions with Dijkstra)
        agent_pos = state["scene_graph"]["agent"]["position"]
        refined_plan = dijkstra_refine(state["scene_graph"], plan, agent_pos)
        
        # Verify with simulator
        simulator = SayPlanSimulator(state["scene_graph"])
        is_valid, feedback = simulator.verify_plan(refined_plan, state["goal"])
        
        # Update state
        state["plan"] = refined_plan
        state["feedback"] = feedback
        state["plan_attempts"] = state.get("plan_attempts", 0) + 1
        
        if is_valid:
            return f"SUCCESS: Plan is valid! {feedback}"
        else:
            return f"FAILED: {feedback}. Please revise the plan."
    
    return [expand_node, contract_node, create_and_verify_plan]


def agent_node(state: SayPlanState):
    """
    Main agent node that uses tools to explore and plan.
    """
    # Create state-bound tools
    tools = create_sayplan_tools(state)
    
    # System prompt
    system_prompt = """You are an excellent graph planning agent for robotic task planning.

Your goal: {goal}

You have access to a 3D scene graph representation. Initially, only room nodes are visible.

WORKFLOW:
1. EXPLORATION PHASE: Use expand_node() to discover objects in relevant rooms
2. PLANNING PHASE: Once you find necessary objects, use create_and_verify_plan()
3. If plan fails, explore more or revise the plan

TOOLS AVAILABLE:
- expand_node(node_name): Reveal room contents
- contract_node(node_name): Hide room contents to save memory
- create_and_verify_plan(plan): Generate and validate task plan

IMPORTANT RULES:
- Never expand nodes already in Memory
- Plan format: "(action arg) (action arg) ..." 
- Available actions: goto, access, pickup, release, open, close

CURRENT STATE:
- Explored Rooms (Memory): {memory}
- Plan Attempts: {plan_attempts}"""
    
    # Format system message
    system_msg = system_prompt.format(
        goal=state["goal"],
        memory=state["memory"],
        plan_attempts=state.get("plan_attempts", 0)
    )
    
    # User message with scene graph
    user_msg = f"""Current Scene Graph:
{json.dumps(state["collapsed_graph"], indent=2)}

What should you do next?"""
    
    if state.get("feedback"):
        user_msg += f"\n\nPrevious Plan Feedback: {state['feedback']}"
    
    # Create agent
    agent = create_react_agent(llm, tools)
    
    # Invoke agent
    result = agent.invoke({
        "messages": [
            SystemMessage(content=system_msg),
            HumanMessage(content=user_msg)
        ]
    })
    
    # Extract messages
    return {
        "messages": result["messages"],
        "collapsed_graph": state["collapsed_graph"],
        "memory": state["memory"],
        "plan": state.get("plan"),
        "feedback": state.get("feedback"),
        "plan_attempts": state.get("plan_attempts", 0)
    }
