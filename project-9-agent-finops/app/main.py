from app.tracker import FinOpsTracker
from app.dashboard import show_dashboard
def main():
    print("AGENT FINOPS DASHBOARD v1.0 - Every Token = Money")
    tracker = FinOpsTracker(monthly_budget=5000)
    tracker.log("subhan", "support-agent", "gpt-4o", 1200, 800)
    tracker.log("rahul", "code-agent", "gpt-4o", 5000, 3000)
    tracker.log("subhan", "support-agent", "gpt-4o-mini", 2000, 1000)
    tracker.log("priya", "research-agent", "claude-3-sonnet", 8000, 2000)
    tracker.log("rahul", "code-agent", "gpt-4o", 6000, 4000)
    tracker.log("subhan", "support-agent", "llama-3-local", 5000, 5000)
    show_dashboard(tracker)
if __name__ == "__main__":
    main()
