from collections import defaultdict
def show_dashboard(tracker):
    print("\n========== AGENT FINOPS DASHBOARD ==========")
    print(f"TOTAL CALLS: {len(tracker.calls)} | TOTAL COST: Rs.{tracker.total_cost()} | BUDGET: Rs.{tracker.monthly_budget}")
    print(f"STATUS: {tracker.budget_status()}")
    by_agent = defaultdict(lambda: {"calls": 0, "cost": 0})
    by_user = defaultdict(lambda: {"calls": 0, "cost": 0})
    by_model = defaultdict(lambda: {"calls": 0, "cost": 0})
    for c in tracker.calls:
        by_agent[c["agent"]]["calls"] += 1
        by_agent[c["agent"]]["cost"] += c["cost_inr"]
        by_user[c["user"]]["calls"] += 1
        by_user[c["user"]]["cost"] += c["cost_inr"]
        by_model[c["model"]]["calls"] += 1
        by_model[c["model"]]["cost"] += c["cost_inr"]
    print("\n--- COST BY AGENT ---")
    for k, v in sorted(by_agent.items(), key=lambda x: x[1]["cost"], reverse=True):
        print(f"  {k}: {v['calls']} calls - Rs.{round(v['cost'], 2)}")
    print("\n--- COST BY USER ---")
    for k, v in sorted(by_user.items(), key=lambda x: x[1]["cost"], reverse=True):
        print(f"  {k}: {v['calls']} calls - Rs.{round(v['cost'], 2)}")
    print("\n--- COST BY MODEL ---")
    for k, v in sorted(by_model.items(), key=lambda x: x[1]["cost"], reverse=True):
        print(f"  {k}: {v['calls']} calls - Rs.{round(v['cost'], 2)}")
    top = max(by_agent.items(), key=lambda x: x[1]["cost"]) if by_agent else None
    if top:
        print(f"\nTOP SPENDER AGENT: {top[0]} - Rs.{round(top[1]['cost'], 2)} - Optimize this first!")
