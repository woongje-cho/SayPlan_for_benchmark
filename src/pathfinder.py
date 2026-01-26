
import collections
import re

def find_shortest_path(sg: dict, start_node: str, end_node: str):
    """
    Finds the shortest path between start_node and end_node using BFS.
    Returns a list of nodes [start_node, ..., end_node].
    If no path is found, returns None.
    """
    if start_node == end_node:
        return [start_node]
    
    # Check if nodes exist
    if start_node not in sg["rooms"] or end_node not in sg["rooms"]:
        # Fallback: check if they are formatted differently or try case insensitive?
        # For now assume strict matching.
        return None

    queue = collections.deque([[start_node]])
    visited = {start_node}
    
    while queue:
        path = queue.popleft()
        node = path[-1]
        
        if node == end_node:
            return path
        
        # Get neighbors
        neighbors = sg["rooms"][node].get("neighbor", [])
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
                
    return None

def refine_plan(sg: dict, plan_str: str, current_pos: str):
    """
    Refines a high-level plan by expanding goto actions into step-by-step paths.
    
    Args:
        sg: The scene graph dictionary.
        plan_str: The plan string, e.g., "(move robot_0 kitchen bedroom) (pick-one-hand robot_0 hand_0 apple_1)"
        current_pos: The agent's current room/position.
        
    Returns:
        A refined plan string with detailed goto steps.
    """
    if not plan_str:
        return ""
    
    # Parse actions: (action arg1 arg2...)
    actions = re.findall(r'\((.*?)\)', plan_str)
    
    refined_actions = []
    agent_loc = current_pos
    
    for action_content in actions:
        # CRITICAL: Don't split action_content by spaces here!
        # Item names can have spaces like "potted plant_49"
        # We'll handle parsing more carefully
        
        # Find the first word as action name
        first_space = action_content.find(' ')
        if first_space == -1:
            # No arguments (e.g., "done")
            action_name = action_content.strip()
            args_part = ""
        else:
            action_name = action_content[:first_space].strip()
            args_part = action_content[first_space:].strip()
        
            # [Modified for OntoPlan]: Parse PDDL arguments (split by space)
            # NEW Parsing for PDDL style: (action arg1 arg2 ...)
            # We assume objects use UNDERSCORES, no spaces.
            parts = args_part.split()
            
            # Action specific handling
            # Action specific handling
            if action_name == "move":
                # (move robot_0 from to)
                # Target is the last arg
                target_loc = parts[-1] if parts else args_part
                
                # Find path
                path = find_shortest_path(sg, agent_loc, target_loc)
                
                if path:
                    # Generate a sequence of move actions
                    # [Modified for OntoPlan]: Use (move robot from to) format instead of (goto to)
                    for step in path[1:]:
                        refined_actions.append(f"(move robot_0 {agent_loc} {step})")
                        agent_loc = step
                else:
                    refined_actions.append(f"({action_content})")
                    
            elif action_name == "done":
                # Skip done action
                continue

            else:
                # Keep all other actions as-is (pick, access, release, open, close)
                # Preserve original content
                refined_actions.append(f"({action_content})")
            
    return " ".join(refined_actions)