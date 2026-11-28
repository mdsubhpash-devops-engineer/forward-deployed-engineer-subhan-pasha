# Copyright (c) 2026 Mohammad Subhan Pasha. All Rights Reserved.
# Project 1: SafeGate MCP Server
import asyncio, uuid

pending = {}

async def request_approval(action, path):
    req_id = str(uuid.uuid4())[:8]
    pending[req_id] = {"action": action, "path": path, "status": "PENDING"}
    print(f"APPROVAL NEEDED [{req_id}]: {action} on {path} - Check http://localhost:8000/approvals")
    # Real lo Slack ki pothundi, demo lo 30 sec wait
    for i in range(30):
        await asyncio.sleep(1)
        if pending[req_id]["status"] == "APPROVED":
            return True
        if pending[req_id]["status"] == "DENIED":
            return False
    return False

def approve_request(req_id):
    if req_id in pending:
        pending[req_id]["status"] = "APPROVED"
        return True
    return False

def deny_request(req_id):
    if req_id in pending:
        pending[req_id]["status"] = "DENIED"
        return True
    return False
