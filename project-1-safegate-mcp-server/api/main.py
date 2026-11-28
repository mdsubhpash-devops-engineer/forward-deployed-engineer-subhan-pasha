# Copyright (c) 2026 Mohammad Subhan Pasha. All Rights Reserved.
import sys, json
sys.path.insert(0, "src")
from http.server import BaseHTTPRequestHandler, HTTPServer
from approval import pending, approve_request, deny_request

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        if self.path == "/":
            data = {"project": "SafeGate - Project 1 - Subhan Pasha"}
        elif self.path == "/approvals":
            data = pending
        else:
            data = {"error": "not found"}
        self.wfile.write(json.dumps(data).encode())
    def do_POST(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        parts = self.path.strip("/").split("/")
        if len(parts) == 3 and parts[0] == "approvals":
            req_id = parts[1]
            if parts[2] == "approve":
                ok = approve_request(req_id)
                self.wfile.write(json.dumps({"status": "APPROVED" if ok else "NOT FOUND"}).encode())
                return
            if parts[2] == "deny":
                ok = deny_request(req_id)
                self.wfile.write(json.dumps({"status": "DENIED" if ok else "NOT FOUND"}).encode())
                return
        self.wfile.write(json.dumps({"error": "bad request"}).encode())
    def log_message(self, format, *args):
        print(f"[SafeGate] {self.path}")

print("SafeGate running on http://localhost:8000")
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
