# Copyright (c) 2026 Mohammad Subhan Pasha. All Rights Reserved.
# Project 1: SafeGate MCP Server
import json
from datetime import datetime

def log_audit(action, path, status, user="ai-agent"):
    entry = {"time": str(datetime.now()), "action": action, "path": path, "status": status, "user": user}
    print(f"[AUDIT] {entry}")
    with open("audit.log", "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry
