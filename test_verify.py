
import sys
import os
sys.path.append(os.getcwd())
from src.simulator import verify_plan
from src.simulator import get_domain_path, get_problem_path

domain = "ontoplan"
scene = "Klickitat"
plan_str = "(goto agent1 living_room_21 kitchen_19)\n(access agent1 sink_69 kitchen_19)\n(done)"

# Create a dummy plan file
with open("temp_plan.pddl", "w") as f:
    f.write(plan_str)

domain_path = get_domain_path(domain)
problem_path = get_problem_path(scene, domain)

print(f"Domain: {domain_path}")
print(f"Problem: {problem_path}")
print(f"Plan: {plan_str}")

import subprocess

VAL_BINARY = "/home/woong/benchmark/VAL/build/linux64/Release/bin/Validate"
command = [VAL_BINARY, "-v", domain_path, problem_path, "temp_plan.pddl"]
print(f"Running: {' '.join(command)}")
result = subprocess.run(command, capture_output=True, text=True)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)

is_valid = "Plan valid" in result.stdout
print(f"Valid: {is_valid}")
# print(f"Feedback: {feedback}")

if os.path.exists("temp_plan.pddl"):
    os.remove("temp_plan.pddl")
