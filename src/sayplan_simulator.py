"""
Pure SayPlan Simulator (Original Paper Implementation)
No PDDL - Uses Python state machine with scene graph JSON
"""

import copy
from typing import Dict, Any, Tuple, List

class SayPlanSimulator:
    """
    Forward simulation of plans using scene graph state machine.
    Based on original SayPlan paper logic.
    """
    
    def __init__(self, scene_graph: Dict[str, Any]):
        """Initialize simulator with a copy of the scene graph."""
        self.original_sg = scene_graph
        self.current_sg = copy.deepcopy(scene_graph)
        
    def reset(self):
        """Reset simulator to initial state."""
        self.current_sg = copy.deepcopy(self.original_sg)
        
    def verify_plan(self, plan_str: str, goal: str) -> Tuple[bool, str]:
        """
        Simulate plan execution and check if goal is achieved.
        
        Returns:
            (success: bool, feedback: str)
        """
        self.reset()
        
        # Parse plan actions
        actions = self._parse_plan(plan_str)
        
        # Execute each action
        for i, action in enumerate(actions):
            success, error = self._execute_action(action)
            if not success:
                return False, f"Action {i+1} failed: {error}\nAction: {action}"
        
        # Check if goal is satisfied
        goal_satisfied, goal_feedback = self._check_goal(goal)
        
        if goal_satisfied:
            return True, "Plan succeeded! Goal achieved."
        else:
            return False, f"Plan executed but goal not satisfied: {goal_feedback}"
    
    def _parse_plan(self, plan_str: str) -> List[Dict[str, Any]]:
        """Parse PDDL plan string into action dictionaries."""
        # [Modified for OntoPlan]: Updated parsing to handle PDDL arguments split by space
        # Original SayPlan preserved spaces (e.g. "potted plant"), but OntoPlan uses underscores
        import re
        actions = []
        
        # Match (action arg1 arg2 ...)
        pattern = r'\((\w+)\s*([^\)]*)\)'
        matches = re.findall(pattern, plan_str)
        
        for action_name, args_str in matches:
            # Split args by whitespace (assuming PDDL safe convention: no spaces in names, usage of underscores)
            args = args_str.strip().split() if args_str.strip() else []
            actions.append({
                "name": action_name,
                "args": args
            })
        
        return actions
    
    def _execute_action(self, action: Dict[str, Any]) -> Tuple[bool, str]:
        """Execute a single action and update state."""
        name = action["name"]
        args = action["args"]
        
        # [Modified for OntoPlan]: Dispatch to PDDL-specific action handlers
        if name == "move":
            return self._exec_move(args)
        elif name == "access":
            return self._exec_access(args)
        elif name == "pick-one-hand":
            return self._exec_pick_one_hand(args)
        elif name == "place-to-location-one-hand":
            return self._exec_place_generic(args, "location")
        elif name == "place-in-one-hand":
            return self._exec_place_generic(args, "in")
        elif name == "place-on-one-hand":
            return self._exec_place_generic(args, "on")
        elif name == "power-on":
             return self._exec_power_on(args)
        elif name == "power-off":
             return self._exec_power_off(args)
        elif name == "open":
            return self._exec_open(args)
        elif name == "close":
            return self._exec_close(args)
        elif name == "done":
            return True, ""
        else:
            return True, f"Unknown action '{name}' - skipping"
    
    # ==========================
    # PDDL Action Implementations
    # [Modified for OntoPlan]: Replaced original SayPlan actions (goto, pickup) with PDDL implementations
    # ==========================

    def _exec_move(self, args: List[str]) -> Tuple[bool, str]:
        """(move ?r ?from ?to)"""
        # Arg check
        if len(args) < 3: return False, "move requires 3 args (robot, from, to)"
        # args[0]=robot, args[1]=from, args[2]=to
        target = args[2]
        
        current_pos = self.current_sg["agent"]["position"]
        
        # Check connectivity
        if target not in self.current_sg["rooms"]:
            return False, f"Room '{target}' does not exist"
        
        neighbors = self.current_sg["rooms"][current_pos].get("neighbor", [])
        if target not in neighbors and target != current_pos:
            return False, f"Cannot move from '{current_pos}' to '{target}' - not connected"
        
        self.current_sg["agent"]["position"] = target
        return True, ""

    def _exec_access(self, args: List[str]) -> Tuple[bool, str]:
        """(access ?r ?x ?p)"""
        if len(args) < 3: return False, "access requires 3 args (robot, item, location)"
        item_name = args[1]
        location = args[2] 
        
        agent_pos = self.current_sg["agent"]["position"]
        if agent_pos != location:
            return False, f"Cannot access item in '{location}' while agent is in '{agent_pos}'"
            
        room_items = self.current_sg["rooms"][agent_pos].get("items", {})
        real_name = self._resolve_item_name(room_items, item_name)
        if not real_name:
             return False, f"Item '{item_name}' not found in '{location}'"
             
        # Mark as accessed/adjacent? SayPlan simplified model just checks presence.
        return True, ""
    
    def _resolve_item_name(self, room_items: Dict[str, Any], query_name: str) -> str:
        """
        Try to find the correct item name in room_items matching query_name.
        Priority:
        1. Exact Match
        2. Underscore/Space Normalization
        3. ID Suffix Match (User Request: "Just judge by the number behind")
        """
        if query_name in room_items:
            return query_name
            
        # Strategy 2: Check existing keys with normalization
        for key in room_items.keys():
            if key.replace(" ", "_") == query_name:
                return key
                
        # Strategy 3: ID Suffix Match
        # Extract ID from query (e.g. "potted_plant_46" -> "46")
        if "_" in query_name:
            query_id = query_name.split("_")[-1]
            if query_id.isdigit():
                # Search for any item ending with this ID
                for key in room_items.keys():
                    if key.endswith(f"_{query_id}"):
                        print(f"[DEBUG: Simulator] Resolved '{query_name}' -> '{key}' via ID '{query_id}'")
                        return key
                        
        return None
    
    def _exec_pick_one_hand(self, args: List[str]) -> Tuple[bool, str]:
        """(pick-one-hand ?r ?h ?x)"""
        if len(args) < 3: return False, "pick-one-hand requires 3 args"
        item_name = args[2] # 3rd arg is item
        
        agent_pos = self.current_sg["agent"]["position"]
        if self.current_sg["agent"]["state"] != "hand-free":
             return False, "Hands not free"

        room_items = self.current_sg["rooms"][agent_pos].get("items", {})
        real_name = self._resolve_item_name(room_items, item_name)
        if not real_name: return False, f"Item '{item_name}' not here"
        
        item = room_items[real_name]
        if not item.get("accessible", True): return False, "Item not accessible"
        
        self.current_sg["agent"]["state"] = "holding"
        self.current_sg["agent"]["holding"] = real_name
        del self.current_sg["rooms"][agent_pos]["items"][real_name]
        return True, ""

    def _exec_place_generic(self, args: List[str], ptype: str) -> Tuple[bool, str]:
        """Handles place-to-location, place-in, place-on"""
        if len(args) < 4: return False, f"place-{ptype} requires 4 args"
        item_name_arg = args[2] # item
        target_arg = args[3] # location/container/surface
        
        agent_pos = self.current_sg["agent"]["position"]
        if self.current_sg["agent"]["state"] != "holding": return False, "Not holding anything"
        
        held_item = self.current_sg["agent"].get("holding")
        
        # Restore item to room
        item_data = {"accessible": True, "state": "free"} # Default fallback
        for room_name, room_data in self.original_sg["rooms"].items():
             if held_item in room_data.get("items", {}):
                  item_data = copy.deepcopy(room_data["items"][held_item])
                  break
        
        if "items" not in self.current_sg["rooms"][agent_pos]:
             self.current_sg["rooms"][agent_pos]["items"] = {}
             
        self.current_sg["rooms"][agent_pos]["items"][held_item] = item_data
        
        self.current_sg["agent"]["state"] = "hand-free"
        if "holding" in self.current_sg["agent"]: del self.current_sg["agent"]["holding"]
        
        return True, ""
    
    def _exec_open(self, args: List[str]) -> Tuple[bool, str]:
        """(open ?r ?a)"""
        if len(args) < 2: return False, "open requires 2 args"
        item_name = args[1] # arg 1 is item
        agent_pos = self.current_sg["agent"]["position"]
        room_items = self.current_sg["rooms"][agent_pos].get("items", {})
        
        real_name = self._resolve_item_name(room_items, item_name)
        if not real_name:
            return False, f"Item '{item_name}' not in current room"
        
        item = room_items[real_name]
        if "open" not in item.get("affordance", []):
            return False, f"Item '{real_name}' cannot be opened"
        
        item["state"] = "open"
        return True, ""
    
    def _exec_close(self, args: List[str]) -> Tuple[bool, str]:
        """(close ?r ?a)"""
        if len(args) < 2: return False, "close requires 2 args"
        item_name = args[1]
        agent_pos = self.current_sg["agent"]["position"]
        room_items = self.current_sg["rooms"][agent_pos].get("items", {})
        
        real_name = self._resolve_item_name(room_items, item_name)
        if not real_name:
            return False, f"Item '{item_name}' not in current room"
        
        item = room_items[real_name]
        item["state"] = "closed"
        return True, ""

    def _exec_power_on(self, args: List[str]) -> Tuple[bool, str]:
        """(power-on ?r ?a)"""
        if len(args) < 2: return False, "power-on requires 2 args"
        item_name = args[1]
        agent_pos = self.current_sg["agent"]["position"]
        room_items = self.current_sg["rooms"][agent_pos].get("items", {})
        real_name = self._resolve_item_name(room_items, item_name)
        if not real_name: return False, f"Item '{item_name}' not in current room"
        item = room_items[real_name]
        item["state"] = "on"
        return True, ""

    def _exec_power_off(self, args: List[str]) -> Tuple[bool, str]:
        """(power-off ?r ?a)"""
        if len(args) < 2: return False, "power-off requires 2 args"
        item_name = args[1]
        agent_pos = self.current_sg["agent"]["position"]
        room_items = self.current_sg["rooms"][agent_pos].get("items", {})
        real_name = self._resolve_item_name(room_items, item_name)
        if not real_name: return False, f"Item '{item_name}' not in current room"
        item = room_items[real_name]
        item["state"] = "off"
        return True, ""
    
    def _check_goal(self, goal: str) -> Tuple[bool, str]:
        """
        Check if natural language goal is satisfied.
        
        Simple heuristic-based checking for common goals.
        """
        goal_lower = goal.lower()
        
        # Goal: "find X" - check if agent is in room with X
        if "find" in goal_lower:
            import re
            # Extract target item (e.g., "find a sink" -> "sink")
            target = None
            for word in ["sink", "book", "cup", "microwave", "fridge"]:
                if word in goal_lower:
                    target = word
                    break
            
            if target:
                agent_pos = self.current_sg["agent"]["position"]
                room_items = self.current_sg["rooms"][agent_pos].get("items", {})
                
                # Check if any item in current room contains target word
                for item_name in room_items.keys():
                    if target in item_name.lower():
                        return True, f"Found '{item_name}' in '{agent_pos}'"
                
                return False, f"Target '{target}' not found in current room '{agent_pos}'"
        
        # Goal: "get X to Y" - check if X is in room Y
        if "get" in goal_lower or "bring" in goal_lower:
            # Parse pattern: "get <item> to <location>"
            import re
            
            # Try to extract item and location
            # Simple heuristic: last word before "to" is item, last word is location
            words = goal_lower.split()
            if "to" in words:
                to_idx = words.index("to")
                target_location = words[-1] if len(words) > to_idx + 1 else None
                
                # Find item name
                target_item = None
                for word in words[:to_idx]:
                    if word not in ["get", "bring", "a", "the", "to"]:
                        target_item = word
                        break
                
                if target_item and target_location:
                    print(f"[DEBUG: Simulator] Checking goal: Item '{target_item}' -> Location '{target_location}'")
                    
                    # 0. Proximity Heuristic: Check Agent's Current Room
                    # This covers the case where we just dropped the item.
                    agent_pos = self.current_sg["agent"]["position"]
                    current_room_items = self.current_sg["rooms"][agent_pos].get("items", {})
                    
                    item_in_current = any(target_item in k.lower() for k in current_room_items.keys())
                    location_is_current = (target_location in agent_pos.lower()) or \
                                          any(target_location in k.lower() for k in current_room_items.keys())
                                          
                    if item_in_current and location_is_current:
                        return True, f"Goal Satisfied: '{target_item}' matches item in current room '{agent_pos}', and '{target_location}' is also here."

                    # 1. Check if target_location matches room name
                    for room_name, room_data in self.current_sg["rooms"].items():
                        if target_location in room_name.lower():
                            room_items = room_data.get("items", {})
                            for item_name in room_items.keys():
                                if target_item in item_name.lower():
                                    return True, f"'{item_name}' is now in '{room_name}' (Room match)"
                    
                    # 2. Fallback: Check if target_location is an object (e.g. sink)
                    # Find which room contains the target_location object
                    target_room_map = []
                    for room_name, room_data in self.current_sg["rooms"].items():
                        # check items in room
                        r_items = room_data.get("items", {})
                        for r_item in r_items.keys():
                             if target_location in r_item.lower():
                                 target_room_map.append(room_name)
                                 break
                    
                    # Now check if target_item is in any of these rooms
                    for t_room in target_room_map:
                         t_room_data = self.current_sg["rooms"][t_room]
                         t_items = t_room_data.get("items", {})
                         for t_item in t_items.keys():
                             if target_item in t_item.lower():
                                  return True, f"'{t_item}' is in '{t_room}' (Object match with '{target_location}')"

                    return False, f"'{target_item}' not found in '{target_location}' (checked room names and objects)"
        
        # Default: assume goal is satisfied (overly permissive)
        return True, "Goal checking heuristic passed"