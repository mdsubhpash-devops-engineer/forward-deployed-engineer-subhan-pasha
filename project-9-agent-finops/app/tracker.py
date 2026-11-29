import json
from datetime import datetime
from app.pricing import cost_for
class FinOpsTracker:
    def __init__(self, monthly_budget=5000):
        self.monthly_budget = monthly_budget
        self.calls = []
    def log(self, user, agent, model, input_tokens, output_tokens):
        cost = cost_for(model, input_tokens, output_tokens)
        entry = {"time": datetime.now().isoformat(), "user": user, "agent": agent, "model": model, "input_tokens": input_tokens, "output_tokens": output_tokens, "total_tokens": input_tokens+output_tokens, "cost_inr": round(cost, 4)}
        self.calls.append(entry)
        with open("finops_log.jsonl", "a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry
    def total_cost(self):
        return round(sum(c["cost_inr"] for c in self.calls), 2)
    def budget_status(self):
        total = self.total_cost()
        pct = (total / self.monthly_budget * 100) if self.monthly_budget else 0
        if pct >= 100:
            return f"BLOCKED! Budget crossed: Rs.{total} / Rs.{self.monthly_budget}"
        if pct >= 80:
            return f"WARNING! 80% crossed: Rs.{total} / Rs.{self.monthly_budget}"
        return f"OK: Rs.{total} / Rs.{self.monthly_budget} ({pct:.1f}%)"
