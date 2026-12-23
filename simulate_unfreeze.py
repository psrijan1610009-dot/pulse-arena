import random
import copy

def run_monte_carlo(teams, pending_queue, num_sims=10000):
    wins = {t["id"]: 0 for t in teams}
    for _ in range(num_sims):
        sim_teams = copy.deepcopy(teams)
        # Simulate any remaining pending items probabilistically if unknown
        for item in pending_queue:
            t = next(team for team in sim_teams if team["id"] == item["team_id"])
            # In simulation, evaluate based on historical solve probability
            prob = 0.65 if item["prob"] == "D" else 0.15
            if random.random() < prob:
                t["solved"] += 1
                t["penalty"] += item["time"] + (item["tries"] - 1) * 20
        
        # Sort by ICPC rules: solved DESC, penalty ASC
        sim_teams.sort(key=lambda x: (-x["solved"], x["penalty"]))
        wins[sim_teams[0]["id"]] += 1
        
    for t in teams:
        t["win_prob"] = wins[t["id"]] / num_sims

def print_telemetry_board(step_num, title, teams, event_text):
    print("=" * 80)
    print(f"  STEP {step_num}: {title.upper()}")
    print("=" * 80)
    print(f">> BROADCAST EVENT: {event_text}\n")
    print(f"{'RANK':<5} | {'TEAM NAME':<24} | {'SOLVED':<6} | {'PENALTY':<7} | {'WIN PROB':<9} | {'PROBLEMS (A B C D E)'}")
    print("-" * 80)
    
    sorted_teams = sorted(teams, key=lambda x: (-x["solved"], x["penalty"]))
    for rank, t in enumerate(sorted_teams, 1):
        probs_str = " ".join(f"[{p}:{st}]" for p, st in t["problems"].items())
        bar = "#" * int(t["win_prob"] * 15)
        print(f" #{rank:<3} | {t['name']:<24} | {t['solved']:<6} | {t['penalty']:<7} | {t['win_prob']*100:5.1f}% {bar:<15} | {probs_str}")
    print("=" * 80 + "\n")

def main():
    random.seed(42) # Deterministic benchmark

    teams = [
        {
            "id": 1,
            "name": "Warsaw Turing Masters",
            "solved": 4,
            "penalty": 580,
            "problems": {"A": "AC", "B": "AC", "C": "AC", "D": "AC", "E": ".."},
            "win_prob": 0.0
        },
        {
            "id": 2,
            "name": "Tokyo Red Panda",
            "solved": 3,
            "penalty": 495,
            "problems": {"A": "AC", "B": "AC", "C": "AC", "D": "??", "E": ".."},
            "win_prob": 0.0
        },
        {
            "id": 3,
            "name": "MIT Binary Beaver",
            "solved": 3,
            "penalty": 520,
            "problems": {"A": "AC", "B": "AC", "C": "AC", "D": "??", "E": "??"},
            "win_prob": 0.0
        }
    ]

    pending_queue = [
        {"team_id": 2, "prob": "D", "will_pass": True, "time": 275, "tries": 2},
        {"team_id": 3, "prob": "D", "will_pass": False, "time": 285, "tries": 1},
        {"team_id": 3, "prob": "E", "will_pass": False, "time": 295, "tries": 3}
    ]

    # Initial State (Frozen)
    run_monte_carlo(teams, pending_queue)
    print_telemetry_board(0, "Scoreboard Frozen (T = 240m)", teams, 
                          "Contest entered 60-minute freeze. 3 submissions pending evaluation.")

    # Reveal 1: Tokyo Red Panda on Problem D
    reveal_1 = pending_queue.pop(0)
    tokyo = next(t for t in teams if t["id"] == reveal_1["team_id"])
    tokyo["problems"]["D"] = "AC"
    tokyo["solved"] += 1
    # 275 min + 1 WA (20 min) penalty
    added_penalty = reveal_1["time"] + (reveal_1["tries"] - 1) * 20
    tokyo["penalty"] += added_penalty
    run_monte_carlo(teams, pending_queue)
    print_telemetry_board(1, "Tokyo Red Panda Unfreeze (Problem D)", teams,
                          f"[BALLOON AWARDED] ACCEPTED! Tokyo Red Panda ties Warsaw at 4 Solved (+{added_penalty} pen = {tokyo['penalty']}). Warsaw holds #1 on lower penalty (580 vs 790).")

    # Reveal 2: MIT Binary Beaver on Problem D
    reveal_2 = pending_queue.pop(0)
    mit = next(t for t in teams if t["id"] == reveal_2["team_id"])
    mit["problems"]["D"] = "WA"
    run_monte_carlo(teams, pending_queue)
    print_telemetry_board(2, "MIT Binary Beaver Unfreeze (Problem D)", teams,
                          "[REJECTED] WRONG ANSWER on Problem D for MIT Binary Beaver. MIT can no longer reach 5 Solved.")

    # Reveal 3: MIT Binary Beaver on Problem E
    reveal_3 = pending_queue.pop(0)
    mit["problems"]["E"] = "WA"
    run_monte_carlo(teams, pending_queue)
    print_telemetry_board(3, "MIT Binary Beaver Unfreeze (Problem E - Final)", teams,
                          "[REJECTED] WRONG ANSWER on Problem E for MIT Binary Beaver. Final rankings locked! [CHAMPION] Warsaw Turing Masters wins!")

if __name__ == "__main__":
    main()
