import json

def sayplan_output_format():
    return {
        "chain_of_thought": "break your problem down into a series of intermediate reasoning steps to help you determine your next command",
        "reasoning": "justify why the next action is important",
        "mode": "exploring", 
        "command": {
            "command_name": "expand_node",
            "node_name": "node to perform an operation on",
            "plan": "task plan if in planning mode"
        }
    }

BASE_SYSTEM_PROMPT = """Agent Role: You are an excellent graph planning agent. Given a graph
representation of an environment, you can explore the graph by expanding
nodes to find the items of interest. You can then use this graph to generate a
step-by-step task plan that the agent can follow to solve a given instruction.

Environment Functions:
Environment Functions:
# [Modified for OntoPlan]: Updated Action Schema to match OntoPlan PDDL Domain
# Replaced SayPlan's simplified actions (goto, pickup) with PDDL actions (move, pick-one-hand, etc.)
Environment Functions (PDDL):
move(robot, from, to): Move robot from one location to another.
access(robot, item, location): Approach an item in a location.
pick-one-hand(robot, hand, item): Pick up a unimanual item.
place-to-location-one-hand(robot, hand, item, location): Place item on floor/location.
place-on-one-hand(robot, hand, item, surface): Place item on top of another object.
place-in-one-hand(robot, hand, item, container): Place item inside a container.
power-on(robot, item): Turn on an appliance.
power-off(robot, item): Turn off an appliance.
open(robot, item): Open a container/door.
close(robot, item): Close a container/door.
done(): Task completed.

# [Modified for OntoPlan]: Added constants for PDDL syntax
Constants to use:
robot: "robot_0"
hand: "hand_0"
item/location names: Use underscores for spaces (e.g. "potted_plant" instead of "potted plant").

Environment State:
ontop_of(<asset>): Object is located on <asset>
inside_of(<asset>): Object is located inside <asset>
inside_hand: Object is currently being grasped by the robot/agent
closed: Asset can be opened
open: Asset can be closed or kept open
on: Asset is currently on
off: Asset is currently off
accessible: The object is not accessible if it is inside an asset and the
asset state is "closed".

Environment API:
expand_node(<node>): Reveal assets/objects connected to a room/floor node.
contract_node(<node>): Hide assets/objects, reducing graph size for memory
constraints.
verify_plan(): Verify generated plan in the scene graph environment.

Output Response Format:
{
    "chain_of_thought": "break your problem down into a series of intermediate reasoning steps to help you determine your next command",
    "reasoning": "justify why the next action is important",
    "mode": "exploring" OR "planning",
    "command": {
        "command_name": "Must be 'expand_node', 'contract_node' (exploring) or 'verify_plan' (planning)",
        "node_name": "node to perform an operation on (for expand/contract)",
        # [Modified for OntoPlan]: Updated example plan string to PDDL format
        "plan": "PDDL-style plan string, e.g. '(move robot_0 kitchen bedroom) (access robot_0 cup_1 bedroom)'"
    }
}
Ensure the response can be parsed by Python json.loads.
"""

APPENDIX_K = """
Example:
Instruction: make a coffee for Tom and place it in his room
3D Scene Graph: {nodes: {room: [{id: bobs_room}, {id: toms_room}, {id:
jacks_room}, {id: kitchen}, {id: livingroom}], pose: [{id: pose1},
{id: pose2}, {id: pose3}, {id: pose4}, {id: pose5}], agent: [{location:
bobs_room, id: agent}]}, links: [bobs_room↔pose1, bobs_room↔agent,
toms_room↔pose1, toms_room↔pose2, toms_room↔pose5, jacks_room↔pose2,
jacks_room↔pose3, kitchen↔pose3, kitchen↔pose4, kitchen↔pose5,
livingroom↔pose4]}
Memory: []
SayPlan [Mode->Search]: {
    "chain_of_thought": "explore graph for coffee mug, coffee machine and somewhere to place the coffee-> perform common sense exploration first-> explore toms room-> explore kitchen-> if items not found then explore other nodes",
    "reasoning": "i will expand toms room",
    "mode": "exploring",
    "command": {"command_name": "expand_node", "node_name": "toms_room"}
}
Scene Graph Simulator: <Updated 3D scene graph>
Memory: [toms_room]
SayPlan [Mode->Search]: {
    "chain_of_thought": "i have found a wardrobe in tom's room-> leave this node expanded-> the coffee mug is not in his room-> still have not found the coffee machine-> kitchen might have coffee machine and coffee mug-> explore this node next",
    "reasoning": "i will expand the kitchen next",
    "mode": "exploring",
    "command": {"command_name": "expand_node", "node_name": "kitchen"}
}
Scene Graph Simulator: <Updated 3D scene graph>
Memory: [toms_room, kitchen]
SayPlan [Mode->Search]: {
    "chain_of_thought": "i've found the coffee machine in the kitchen-> the coffee mug however is not in the kitchen-> i will explore other unexpanded nodes now for the coffee mug-> jacks room, bobs room and the living room are unexplored yet-> i will try jack's room next",
    "reasoning": "i will expand jacks room next",
    "mode": "exploring",
    "command": {"command_name": "expand_node", "node_name": "jacks_room"}
}
Scene Graph Simulator: <Updated 3D scene graph>
Memory: [toms_room, kitchen, jacks_room]
SayPlan [Mode->Search]: {
    "chain_of_thought": "jacks room does not have anything relevant towards solving this task-> I should contract this node to save token memory-> i will explore other unexplored nodes after doing this",
    "reasoning": "contract jack's room to save memory",
    "mode": "exploring",
    "command": {"command_name": "contract_node", "node_name": "jacks_room"}
}
Scene Graph Simulator: <Updated 3D scene graph>
Memory: [toms_room, kitchen, jacks_room]
SayPlan [Mode->Search]: {
    "chain_of_thought": "i have found a wardrobe in tom's room and coffee machine in the kitchen-> the coffee mug is still required for the task-> explore a new room next",
    "reasoning": "i will expand bob's room as it is unexplored",
    "mode": "exploring",
    "command": {"command_name": "expand_node", "node_name": "bobs_room"}
}
Scene Graph Simulator: <Updated 3D scene graph>
Memory: [toms_room, kitchen, jacks_room, bobs_room]
SayPlan [Mode->Search]: {
    "chain_of_thought": "i have found the coffee mug, the coffee machine and tom's wardrobe on the graph-> search complete-> I will switch to planning mode-> collect coffee mug-> generate plan for making coffee-> place coffee mug on Tom's wardrobe",
    "reasoning": "I will generate a task plan using the identified subgraph",
    "mode": "planning",
    "command": {"command_name": "verify_plan"}
}
"""

APPENDIX_L = """
Example:
Instruction: make a coffee for Tom and place it in his room
3D Scene Graph: {nodes: {room: [{id: bobs_room}, {id: toms_room}, {id:
jacks_room}, {id: kitchen}, {id: livingroom}], pose: [{id: pose1},
{id: pose2}, {id: pose3}, {id: pose4}, {id: pose5}], agent: [{location:
bobs_room, id: agent}], asset: [{room: toms_room, state: free,
affordances: [release], id: bed2}, {room: toms_room, state: closed,
affordances: [open, close, release], id: wardrobe2}, {room: kitchen,
state: closed, affordances: [open, close, release], id: fridge},
{room: kitchen, affordances: [turn_on, turn_off], state: off, id:
coffee_machine}, {room: bobs_room, state: free, affordances: [release],
id: bed1}, {room: bobs_room, state: closed, affordances: [open, close,
release], id: wardrobe1}], object: [{affordances: [pickup], state:
inside_of(wardrobe1), attributes: "blue", id: coffee_mug}]}, links:
[bobs_room↔pose1, bobs_room↔agent, bobs_room↔bed1, bobs_room↔wardrobe1,
toms_room↔pose1, toms_room↔pose2, toms_room↔pose5, toms_room↔bed2,
toms_room↔wardrobe2, jacks_room↔pose2, jacks_room↔pose3, kitchen↔pose3,
kitchen↔pose4, kitchen↔pose5, kitchen↔fridge, kitchen↔coffee_machine,
livingroom↔pose4, wardrobe1↔coffee_mug]}
Memory: [toms_room, kitchen, jacks_room, bobs_room]
SayPlan [Mode->Planning]: {
    "chain_of_thought": "i have found the coffee mug, the coffee machine and tom's wardrobe on the graph-> search complete-> I will switch to planning mode-> collect coffee mug-> generate plan for making coffee-> place coffee mug on Tom's wardrobe",
    "reasoning": "I will generate a task plan using the identified subgraph",
    "mode": "planning",
    "command": {
        "command_name": "verify_plan",
        "node_name": "",
        "plan": "(move robot_0 bobs_room kitchen) (access robot_0 coffee_mug kitchen) (pick-one-hand robot_0 hand_0 coffee_mug) (move robot_0 kitchen toms_room) (access robot_0 wardrobe2 toms_room) (place-on-one-hand robot_0 hand_0 coffee_mug wardrobe2) (done)"
    }
}
Path Planner: plan: [move(robot_0, bobs_room, kitchen) > access(robot_0, coffee_mug, kitchen) > pick-one-hand(robot_0, hand_0, coffee_mug) > move(robot_0, kitchen, toms_room) > access(robot_0, wardrobe2, toms_room) > place-on-one-hand(robot_0, hand_0, coffee_mug, wardrobe2) > done]
Scene Graph Simulator (Feedback): "coffee_mug is not accessible"
Memory: [toms_room, kitchen, jacks_room, bobs_room]
SayPlan [Mode->Planning]: {
    "chain_of_thought": "the coffee mug was not accessible-> the wardrobe it is in is currently closed-> I update the plan to open the wardrobe first-> generate plan for making coffee-> place coffee mug on Tom's wardrobe",
    "reasoning": "I will generate a task plan using the identified subgraph and the feedback from the simulator",
    "mode": "planning",
    "command": {
        "command_name": "verify_plan",
        "node_name": "",
        "plan": "(move robot_0 bobs_room kitchen) (access robot_0 wardrobe1 kitchen) (open robot_0 wardrobe1) (access robot_0 coffee_mug kitchen) (pick-one-hand robot_0 hand_0 coffee_mug) ... (done)"
    }
}
"""

def sayplan_search_prompt(goal: str, sg: dict, memory: list = []):
    """Generate search prompt exactly as in SayPlan paper."""
    content = BASE_SYSTEM_PROMPT
    
    # Calculate candidates
    # sg is { "rooms": { ... }, ... } based on previous context, unless it's the full nested text structure?
    # The user example shows "3D Scene Graph: {nodes: ...}" but strictly following python json.dumps(sg).
    # Assuming sg is the collapsed_graph passed from nodes.py which usually has "rooms".
    # Let's be safe and try to find keys.
    candidates = []
    if isinstance(sg, dict) and "rooms" in sg:
         candidates = [k for k in sg["rooms"].keys() if k not in memory]
    
    candidates_str = ", ".join(candidates)

    prompt = f"""{APPENDIX_K}
Instruction: {goal}
3D Scene Graph: {json.dumps(sg, indent=2)}
Memory: {memory}
Valid Candidates (Unexplored): [{candidates_str}]
Constraint 1: You MUST choose a node from 'Valid Candidates'. DO NOT choose a node listed in 'Memory'.
Constraint 2: In 'exploring' mode, Allowed commands are ONLY 'expand_node' and 'contract_node'. DO NOT use 'move', 'pick-one-hand', etc. as command_name.
Constraint 3: EFFICIENCY PRIORITY: Once the goal object(s) and target location(s) are visible in the '3D Scene Graph', you MUST immediately switch to 'planning' mode. Do not explore irrelevant rooms.
"""
    return content, prompt

def sayplan_plan_prompt(goal: str, sg: dict, memory: list = [], feedback: str = None):
    """Generate planning prompt exactly as in SayPlan paper."""
    content = BASE_SYSTEM_PROMPT
    
    feedback_text = f"\nScene Graph Simulator (Feedback): {feedback}" if feedback else ""
    
    prompt = f"""{APPENDIX_L}
Instruction: {goal}
3D Scene Graph: {json.dumps(sg, indent=2)}
Memory: {memory}
{feedback_text}
Constraint: You are in 'planning' mode. You MUST generate a valid plan string in the 'plan' field. usage: (move ...) (pick-one-hand ...) etc. DO NOT use 'exploring' mode or 'expand_node' command. Use underscores for names!
"""
    return content, prompt