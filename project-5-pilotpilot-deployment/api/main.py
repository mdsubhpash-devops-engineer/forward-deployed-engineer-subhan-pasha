import sys, os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.deploy import canary_deploy, rollback, status

class Handler(BaseHTTPRequestHandler):
    def _send(self, data):
        body = json.dumps(data).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            self._send({"project":"PilotPilot - Project 5 - Subhan Pasha"})
        elif self.path == "/status":
            self._send(status())
        elif self.path == "/deploy-1":
            self._send(canary_deploy(1))
        elif self.path == "/deploy-10":
            self._send(canary_deploy(10))
        elif self.path == "/deploy-50":
            self._send(canary_deploy(50))
        elif self.path == "/deploy-100":
            self._send(canary_deploy(100))
        elif self.path == "/rollback":
            self._send(rollback())
        else:
            self._send({"error":"not found"})
    def log_message(self, *a): pass

print("PilotPilot running on http://localhost:8004")
HTTPServer(("127.0.0.1", 8004), Handler).serve_forever()
