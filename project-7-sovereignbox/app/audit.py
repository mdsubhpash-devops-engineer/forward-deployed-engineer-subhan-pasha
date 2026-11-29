import json
from datetime import datetime
class Audit:
    def log(self, user, query, status, tokens=0):
        entry = {"time": datetime.now().isoformat(), "user": user, "query": query, "status": status, "tokens": tokens, "cost": tokens*0.00001}
        with open("audit.jsonl", "a") as f:
            f.write(json.dumps(entry)+"\n")
        print(f"[AUDIT] {user} -> {status} | Tokens: {tokens}")
