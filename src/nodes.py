import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

from src.state import SayPlanState
from src.utils import sayplan_search_prompt, sayplan_plan_prompt
from data.scene_graph import update_sg, count_rooms, collapsed_sg
import data.scene_graph as scene_data

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0)

def setup_node(state: SayPlanState):
    """
    Initializes the graph state if input is minimal.
    """
    raw_scene_name = state.get("scene_name")
    existing_graph = state.get("scene_graph")
    
    # Check if we need to reload
    should_reload = False
    
    if not existing_graph:
        should_reload = True
    elif raw_scene_name:
         # Compare names loosely
         if existing_graph.get("name", "").lower() != raw_scene_name.lower():
             print(f"DEBUG: Scene change detected: {existing_graph.get('name')} -> {raw_scene_name}. Reloading.")
             should_reload = True
             
    if not should_reload:
        return {}
        
    # If reloading, we proceed to load logic below

    
    # Prioritize state input
    raw_scene_name = state.get("scene_name")
    if not raw_scene_name:
         # Default if not provided
         raw_scene_name = "Lindenwood"
    
    # Strip quotes just in case
    raw_scene_name = raw_scene_name.strip('"\'')
    
    upper_name = raw_scene_name.upper()
    
    try:
        if hasattr(scene_data, upper_name):
            print(f"DEBUG: Found {upper_name} in scene_data")
            full_graph = getattr(scene_data, upper_name)
        else:
            print(f"DEBUG: Loading dynamic scene {raw_scene_name}")
            from src.loader import load_scene
            full_graph = load_scene(raw_scene_name)
            print(f"DEBUG: Loaded graph name: {full_graph.get('name')}")
            print(f"DEBUG: Agent start: {full_graph.get('agent', {}).get('position')}")

    except Exception as e:
        print(f"Error loading scene {raw_scene_name}: {e}")
        import traceback
        traceback.print_exc()
        raise e
        
    return {
        "scene_graph": full_graph,
        "collapsed_graph": collapsed_sg(full_graph),
        "memory": [],
        "goal": state.get("goal", ""),
        "scene_name": raw_scene_name,
        "search_attempts": 0,
        "failed_attempts": 0,
        "plan_attempts": 0,
        "plan": "",
        "feedback": ""
    }

def search_node(state: SayPlanState):
    """
    Executes one step of the SayPlan search loop.
    """
    goal = state["goal"]
    collapsed_graph = state["collapsed_graph"]
    memory = state.get("memory", [])
    full_scene_graph = state["scene_graph"]
    
    # Generate Prompt
    sys_msg_content, user_msg_content = sayplan_search_prompt(goal, collapsed_graph, memory)
    
    # Construct message history, including past interactions to provide error feedback context
    history = state.get("messages", [])
    
    # We only keep the last few messages to maintain context of recent failures without cluttering
    # especially if we are in a loop.
    recent_history = history[-6:] if history else []
    
    messages = [SystemMessage(content=sys_msg_content)] + recent_history + [HumanMessage(content=user_msg_content)]
    
    # DEBUG: Condensed Prompt Info
    print(f"\n[DEBUG: Search Node Input]")
    print(f"Goal: {goal}")
    print(f"Graph Keys (Nodes): {list(collapsed_graph['rooms'].keys())[:5]}... (Total {len(collapsed_graph['rooms'])})")
    print(f"Memory: {memory}")
    
    # Debug info about history
    if recent_history:
        print(f"[DEBUG: History] Included {len(recent_history)} recent messages")

    # Call LLM
    response = llm.invoke(messages)
    content = response.content
    
    try:
        # Parse Output
        clean_content = content.replace("```json", "").replace("```", "").strip()
        parsed = json.loads(clean_content)
        
        mode = parsed.get("mode")
        command_obj = parsed.get("command", {})
        
        # DEBUG: Output Info
        thought = parsed.get("chain_of_thought") or parsed.get("reasoning") or "No thought"
        print(f"[DEBUG: LLM Thought]: {thought[:150]}...")
        print(f"[DEBUG: Parsed Command]: {command_obj}")


        # Check if mode is explicitly planning or command name indicates planning
        # The prompt says command: {"command_name": "Environment API call"...}
        
        cmd_name = command_obj.get("command_name")
        node_name = command_obj.get("node_name")
        search_attempts = state.get("search_attempts", 0) + 1
        
        if mode == "planning" or cmd_name == "verify_plan":
             print(f"[DEBUG: Action] Switching to PLAN MODE")
             return {"search_attempts": search_attempts, "messages": [AIMessage(content=content)]}

        if cmd_name == "expand_node":
            if node_name and node_name not in memory:
                print(f"[DEBUG: Action] EXPAND {node_name}")
                collapsed_graph = update_sg(collapsed_graph, full_scene_graph, "expand", node_name)
                memory.append(node_name)
                return {
                    "collapsed_graph": collapsed_graph, 
                    "memory": memory,
                    "search_attempts": search_attempts,
                    "failed_attempts": 0,  # Reset failure counter
                    "messages": [AIMessage(content=str(parsed))]
                }
            else:
                 # Track consecutive failures
                 failed_attempts = state.get("failed_attempts", 0) + 1
                 
                 print(f"[DEBUG: Action] SKIPPING EXPAND {node_name} (Already in memory)")
                 return {
                    "search_attempts": search_attempts,
                    "failed_attempts": failed_attempts,
                    "messages": [AIMessage(content=f"Node '{node_name}' already explored. Please choose a different node.")]
                }
        elif cmd_name == "contract_node":
            if node_name and node_name in memory:
                print(f"[DEBUG: Action] CONTRACT {node_name}")
                collapsed_graph = update_sg(collapsed_graph, full_scene_graph, "contract", node_name)
                memory.remove(node_name)
                return {
                    "collapsed_graph": collapsed_graph, 
                    "memory": memory,
                    "search_attempts": search_attempts,
                    "messages": [AIMessage(content=str(parsed))]
                }
            else:
                 # Node not expanded or invalid
                 print(f"[DEBUG: Action] Cannot CONTRACT {node_name} (Not expanded)")
                 return {
                    "search_attempts": search_attempts,
                    "messages": [AIMessage(content=f"Cannot contract {node_name}: Node is not expanded.")]
                }
        else:
            # Handle invalid commands like 'goto' in exploring mode
            print(f"[DEBUG: Action] INVALID COMMAND {cmd_name} in exploring mode")
            return {
                "search_attempts": search_attempts,
                "messages": [AIMessage(content=f"Invalid command '{cmd_name}'. In 'exploring' mode, you can ONLY use 'expand_node' or 'contract_node'. To use 'move', you must switch to 'planning' mode and include it in the plan string.")]
            }
            
    except Exception as e:
        print(f"[DEBUG: Error] {str(e)}")
        return {"error": f"Search parsing error: {str(e)}", "search_attempts": state.get("search_attempts", 0) + 1, "messages": [AIMessage(content=f"Error: {e}")]}
    
    return {"messages": [AIMessage(content="Continue search")]}

from src.pathfinder import refine_plan

def planning_node(state: SayPlanState):
    """
    Generates a plan based on the explored graph.
    """
    goal = state["goal"]
    collapsed_graph = state["collapsed_graph"]
    feedback = state.get("feedback")
    full_graph = state["scene_graph"]
    memory = state.get("memory", [])
    
    # Generate Prompt
    sys_msg_content, user_msg_content = sayplan_plan_prompt(goal, collapsed_graph, memory, feedback)
    messages = [SystemMessage(content=sys_msg_content), HumanMessage(content=user_msg_content)]
    
    # Call LLM
    response = llm.invoke(messages)
    content = response.content
    
    try:
        print(f"[DEBUG: Planning] Raw LLM Response:\n{content[:500]}...")
        clean_content = content.replace("```json", "").replace("```", "").strip()
        parsed = json.loads(clean_content)
        
        print(f"[DEBUG: Planning] Parsed JSON: {parsed}")
        
        command_obj = parsed.get("command", {})
        plan = command_obj.get("plan")
        
        if not plan:
            print(f"[DEBUG: Planning] WARNING - No plan in command object!")
            return {
                "error": "LLM did not provide a plan",
                "messages": [AIMessage(content=content)],
                "plan_attempts": state.get("plan_attempts", 0) + 1
            }
        
        # Convert list to string if needed
        if isinstance(plan, list):
            print(f"[DEBUG: Planning] Converting list plan to string")
            plan = " ".join(plan)
        
        print(f"[DEBUG: Planning] Extracted plan: {plan}")
        
        # Refine Plan (Dijkstra)
        current_pos = full_graph["agent"]["position"]
        refined_plan = refine_plan(full_graph, plan, current_pos)
        
        print(f"[DEBUG: Planning] Refined plan: {refined_plan}")
        
        return {"plan": refined_plan, "messages": [AIMessage(content=content)]}
        
    except json.JSONDecodeError as e:
        print(f"[DEBUG: Planning] JSON Parse Error: {str(e)}")
        print(f"[DEBUG: Planning] Failed content: {clean_content[:500]}")
        return {
            "error": f"Planning JSON parse error: {str(e)}",
            "messages": [AIMessage(content=content)],
            "plan_attempts": state.get("plan_attempts", 0) + 1
        }
    except Exception as e:
        print(f"[DEBUG: Planning] Generic error: {str(e)}")
        return {
            "error": f"Planning error: {str(e)}",
            "messages": [AIMessage(content=content)],
            "plan_attempts": state.get("plan_attempts", 0) + 1
        }

def verify_node(state: SayPlanState):
    """
    Verifies the generated plan using Python state machine simulator.
    (Original SayPlan approach - no PDDL)
    """
    from src.sayplan_simulator import SayPlanSimulator
    
    plan = state.get("plan")
    goal = state.get("goal", "")
    scene_graph = state.get("scene_graph", {})
    
    if not plan:
        return {"feedback": "No plan generated."}
    
    # Create simulator and verify
    simulator = SayPlanSimulator(scene_graph)
    is_valid, feedback = simulator.verify_plan(plan, goal)
    
    return {"feedback": feedback, "plan_attempts": state.get("plan_attempts", 0) + 1}