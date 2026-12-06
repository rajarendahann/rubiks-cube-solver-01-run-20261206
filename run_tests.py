import subprocess
import os
import json
import filecmp

cwd = "/home/agentuser/rubiks-01-run-20261206"
kit_dir = "/home/agentuser/rubiks-kit/rubiks-cube-solver-01-run-20261206-kit"

input_dir = os.path.join(kit_dir, "practice", "input")
ref_dir = os.path.join(kit_dir, "practice", "reference")
out1_dir = os.path.join(cwd, "practice_output_1")
out2_dir = os.path.join(cwd, "practice_output_2")
scores_dir = os.path.join(cwd, "practice_scores")

# Run 1
env = os.environ.copy()
env["MAKEFUN_INPUT_DIR"] = input_dir
env["MAKEFUN_OUTPUT_DIR"] = out1_dir
res1 = subprocess.run(["node", "main.ts"], cwd=cwd, env=env, capture_output=True, text=True)
if res1.returncode != 0:
    print("Run 1 failed:", res1.stderr)
    exit(1)

# Run 2
env["MAKEFUN_OUTPUT_DIR"] = out2_dir
res2 = subprocess.run(["node", "main.ts"], cwd=cwd, env=env, capture_output=True, text=True)
if res2.returncode != 0:
    print("Run 2 failed:", res2.stderr)
    exit(1)

# Verify byte-identical outputs across i001..i010
identical = True
for i in range(1, 11):
    cube_id = f"i{i:03d}"
    f1 = os.path.join(out1_dir, cube_id, "solution.txt")
    f2 = os.path.join(out2_dir, cube_id, "solution.txt")
    if not os.path.exists(f1) or not os.path.exists(f2) or not filecmp.cmp(f1, f2, shallow=False):
        print(f"Mismatch or missing file in {cube_id}!")
        identical = False

if not identical:
    print("Outputs are not byte-identical across runs.")
    exit(1)

print("Byte-identical outputs across two runs: CONFIRMED")

# Run scorer
env_score = os.environ.copy()
env_score["MAKEFUN_INPUT_DIR"] = input_dir
env_score["MAKEFUN_OUTPUT_DIR"] = out1_dir
env_score["MAKEFUN_REFERENCE_DIR"] = ref_dir
env_score["MAKEFUN_SCORES_DIR"] = scores_dir

res_score = subprocess.run(["npx", "tsx", os.path.join(kit_dir, "program", "scorer", "score.ts")], cwd=cwd, env=env_score, capture_output=True, text=True)
if res_score.returncode != 0:
    print("Scorer failed:", res_score.stderr)
    exit(1)

with open(os.path.join(scores_dir, "scores.json"), "r") as f:
    scores = json.load(f)

score_val = scores.get("score", 0)
mean_points = score_val / 1000.0
valid_count = scores.get("answered", 0)
instances = scores.get("instances", 10)

print(f"PRACTICE_SCORE={mean_points:.3f}")
print(f"PRACTICE_VALID={valid_count}/{instances}")
