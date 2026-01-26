import json
import os
import re

def parse_ttl_connectivity(ttl_path: str):
    """
    Parses a TTL file to find room connectivity (doors/openings).
    Returns a dictionary mapping room_id to a list of connected room_ids (neighbors).
    e.g. { "kitchen_27": ["dining_room_18", "corridor_12"], ... }
    """
    if not os.path.exists(ttl_path):
        print(f"Warning: Connectivity file not found: {ttl_path}")
        return {}

    connections = {}

    def add_edge(u, v):
        if u not in connections: connections[u] = set()
        if v not in connections: connections[v] = set()
        connections[u].add(v)
        connections[v].add(u)

    # Simple regex based parsing for lines like ":isOpeningOf :corridor_9 ;"
    # We look for blocks defined by :opening_X or :door_X or :stairs_X
    # and map the connected spaces.
    
    with open(ttl_path, 'r') as f:
        content = f.read()

    # Find all linkage blocks (Doors, Openings, Stairs)
    # Pattern: :[some_id] rdf:type :(Door|Opening|Stairs) ; ... [lines of :isXOf :room_id] ... .
    
    # We can just iterate through the file line by line and track "current linkage object"
    # Or simpler: find groups of lines that share a subject and extract targets.
    
    # Strategy: Split by " ." to get statements/blocks
    blocks = content.split(" .")
    
    for block in blocks:
        # Check if this block describes a connection (Door, Opening, Stairs)
        if "rdf:type :Door" in block or "rdf:type :Opening" in block or "rdf:type :Stairs" in block:
            # Extract all :isXOf :room_name targets
            # Matches :isDoorOf :room_name or :isOpeningOf :room_name or :isStairsOf :room_name
            targets = re.findall(r':is[a-zA-Z]+Of :([a-zA-Z0-9_]+)', block)
            
            # Link all targets in this block to each other
            # e.g. if a door connects A and B, add edge (A, B)
            for i in range(len(targets)):
                for j in range(i + 1, len(targets)):
                    add_edge(targets[i], targets[j])
                    
    # Convert sets to lists
    return {k: list(v) for k, v in connections.items()}

def load_scene(scene_name: str, base_data_path: str = None):
    """
    Loads a scene graph from JSON and TTL files.
    
    Args:
        scene_name: e.g. "Lindenwood"
        base_data_path: Path to 'data' dir. If None, derived relative to file.
        
    Returns:
        dict: The complete scene graph dictionary compatible with SayPlan.
    """
    if base_data_path is None:
        base_data_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        base_data_path = os.path.join(base_data_path, "data")
        
    # Paths to search for the main scene JSON
    candidate_json_paths = [
        # 1. Original 3DSG structure: data/env/Scene/Scene_origin/Scene.json
        os.path.join(base_data_path, "env", scene_name, f"{scene_name}_origin", f"{scene_name}.json"),
        # 2. Flat in env root: data/env/Scene.json
        os.path.join(base_data_path, "env", f"{scene_name}.json"),
        # 3. Inside folder but flat: data/env/Scene/Scene.json
        os.path.join(base_data_path, "env", scene_name, f"{scene_name}.json"),
        # 4. In 'origin' folder: data/env/Scene/origin/Scene.json
        os.path.join(base_data_path, "env", scene_name, "origin", f"{scene_name}.json")
    ]
    
    json_path = None
    for path in candidate_json_paths:
        if os.path.exists(path):
            json_path = path
            break
            
    if not json_path:
        raise FileNotFoundError(f"Scene JSON not found in any of: {candidate_json_paths}")
        
    # Determine directory for TTL (assume relative to found JSON or in origin)
    # If we found it in _origin, ttl is there.
    # If we found it in env root, where is TTL? assume env root or origin dir.
    env_dir = os.path.dirname(json_path)
    ttl_path = os.path.join(env_dir, "static.ttl")
    
    # Check fallback for TTL
    if not os.path.exists(ttl_path):
         # Try original structure for TTL specifically
         ttl_origin = os.path.join(base_data_path, "env", scene_name, f"{scene_name}_origin", "static.ttl")
         if os.path.exists(ttl_origin):
             ttl_path = ttl_origin



    # 1. Load JSON (Attributes)
    with open(json_path, 'r') as f:
        data = json.load(f)
        
    # Output structure
    scene_graph = {
        "name": scene_name.lower(),
        "rooms": {},
        "agent": {
            "position": "lobby_32", # Default starter
            "state": "hand-free"
        }
    }
    
    # Helper to find room by ID (int) -> Name (str)
    # The JSON uses ID integers for linkage, but we want name strings like "kitchen_27"
    # Actually, look at JSON: "room": { "1": { "scene_category": "bathroom", ... } }
    # And TTL uses :bathroom_1 (or similar? No, TTL uses explicit names like :bathroom_1)
    
    # Let's check consistency first.
    # JSON room keys are IDs ("1", "2").
    # TTL uses ":bathroom_1". 
    # Wait, the JSON "id": 1, "scene_category": "bathroom".
    # Is "bathroom_1" in TTL just category_id?
    # Let's assume the name mapping is {category}_{id}.
    
    # We need to map JSON room IDs to the canonical name used in TTL so we can merge neighbors.
    
    id_to_name = {}
    
    # Process Rooms
    rooms_data = data["output"]["room"]
    for r_id, r_info in rooms_data.items():
        cat = r_info["scene_category"]
        int_id = r_info["id"]
        # Construct name: e.g. bathroom_1
        room_name = f"{cat}_{int_id}"
        id_to_name[int_id] = room_name
        
        scene_graph["rooms"][room_name] = {
            "items": {},
            "neighbor": [], # Will fill from TTL
            "floor_number": r_info.get("floor_number", "A") # Extra metadata
        }
        
    # 2. Load Connectivity (TTL)
    # TTL names must match our constructed names
    neighbors_map = parse_ttl_connectivity(ttl_path)
    
    for room_name, neighbors in neighbors_map.items():
        if room_name in scene_graph["rooms"]:
            scene_graph["rooms"][room_name]["neighbor"] = neighbors
            
    # 3. Process Objects/Items
    # JSON: "object": { "1": { "class_": "oven", "parent_room": 27, "action_affordance": [...] } }
    objects_data = data["output"]["object"]
    for o_id, o_info in objects_data.items():
        cls = o_info["class_"]
        parent_room_id = o_info["parent_room"]
        
        # Map parent room ID to name
        if parent_room_id not in id_to_name:
            # Maybe it's an int in the dict but string key?
            # Convert to int just in case, though JSON keys are strings "1".
            # The value inside is int "parent_room": 27
            # id_to_name keys should be ints.
            continue 
            
        room_name = id_to_name[parent_room_id]
        
        # Construct item name: {class_}_{id}
        item_name = f"{cls}_{o_info['id']}"
        
        # Affordances
        # Map raw affordances to SayPlan style if needed, or keep raw
        affordances = o_info.get("action_affordance", [])
        
        # State
        # Some objects have "isOpen" in TTL which is dynamic. 
        # But for static loading, we might defaults or parse dynamic.ttl
        # For now, default to "free" or simple state
        state = "free"
        
        item_data = {
            "accessible": True, # Assume accessible
            "affordance": affordances,
            "state": state,
            "id": o_info["id"]
        }
        
        scene_graph["rooms"][room_name]["items"][item_name] = item_data

    # Set initial agent position to a valid room (e.g. first lobby or living room found)
    # Set initial agent position to a valid room
    # Priority: lobby > living_room > corridor > any
    found_start = False
    for r in scene_graph["rooms"]:
        if "lobby" in r:
            scene_graph["agent"]["position"] = r
            found_start = True
            break
    
    if not found_start:
        for r in scene_graph["rooms"]:
            if "living_room" in r:
                scene_graph["agent"]["position"] = r
                found_start = True
                break
                
    if not found_start:
         for r in scene_graph["rooms"]:
            if "corridor" in r:
                scene_graph["agent"]["position"] = r
                found_start = True
                break

    if not found_start and scene_graph["rooms"]:
        # Fallback to any first room
        scene_graph["agent"]["position"] = list(scene_graph["rooms"].keys())[0]
            
    return scene_graph

if __name__ == "__main__":
    # Test
    sg = load_scene("Lakeville")
    print(f"Loaded {len(sg['rooms'])} rooms.")
    print(f"Sample Room: {list(sg['rooms'].keys())[0]}")
    if "neighbor" in sg['rooms'][list(sg['rooms'].keys())[0]]:
        print(f"Neighbors: {sg['rooms'][list(sg['rooms'].keys())[0]]['neighbor']}")
    print(f"Agent Start Position: {sg['agent']['position']}")
