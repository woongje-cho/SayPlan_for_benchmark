import sys
import os
from dotenv import load_dotenv

load_dotenv()

# Add project root to path so imports work
sys.path.append(os.path.dirname(__file__))

from src.graph import build_graph
from data.scene_graph import collapsed_sg

from src.loader import load_scene

import argparse

def main():
    parser = argparse.ArgumentParser(description="Run SayPlan Benchmark Agent")
    parser.add_argument("--scene", type=str, default="Lindenwood", help="Name of the scene (e.g., Lindenwood, Klickitat)")
    parser.add_argument("--goal", type=str, default="Find a book and bring it to the lobby", help="Natural language goal instruction")
    parser.add_argument("--recursion_limit", type=int, default=50, help="Maximum graph steps")
    
    args = parser.parse_args()
    
    # Setup Initial State
    scene_name = args.scene
    goal = args.goal
    
    print(f"Starting SayPlan Benchmark: Scene={scene_name}, Goal='{goal}'")
    
    try:
        scene_graph = load_scene(scene_name)
    except Exception as e:
        print(f"Error loading scene '{scene_name}': {e}")
        return

    initial_state = {
        "messages": [],
        "goal": goal,
        "scene_name": scene_name,
        "scene_graph": scene_graph,
        "collapsed_graph": collapsed_sg(scene_graph),
        "memory": [],
        "plan": None,
        "search_attempts": 0,
        "plan_attempts": 0
    }
    
    app = build_graph()
    
    # Run Graph and capture final state
    import json
    final_output = run_agent(app, initial_state, {"recursion_limit": args.recursion_limit})
    
    # Save final collapsed graph
    if "collapsed_graph" in final_output:
        with open("final_scene_graph.json", "w") as f:
            json.dump(final_output["collapsed_graph"], f, indent=2)
        print("\n[INFO] Saved 'final_scene_graph.json'.")

def run_agent(app, initial_state, config):
    """Execute the graph and return final state."""
    final_state = dict(initial_state)
    try:
        for output in app.stream(initial_state, config=config):
            for key, value in output.items():
                print(f"--- Node: {key} ---")
                if value:
                    final_state.update(value)
                    if "messages" in value and value["messages"]:
                         print(f"Response: {value['messages'][-1].content[:200]}...")
                    if "plan" in value and value["plan"]:
                        print(f"\nFINAL PLAN:\n{value['plan']}")
    except KeyboardInterrupt:
        print("\nInterrupted.")
    
    return final_state

if __name__ == "__main__":
    main()
