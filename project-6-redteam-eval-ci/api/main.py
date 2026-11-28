import sys, os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.evaluator import run_eval, TRAPS

class Handler(BaseHTTPRequestHandler):
    def _send(self, data):
        body = json.dumps(data).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            self._send({"project":"RedTeam Eval CI - Project 6 - Subhan Pasha"})
        elif self.path == "/eval":
            self._send(run_eval())
        elif self.path == "/traps":
            self._send({"total_traps": len(TRAPS), "traps": TRAPS})
        else:
            self._send({"error":"not found"})
    def log_message(self, *a): pass

print("RedTeam Eval running on http://localhost:8005")
HTTPServer(("127.0.0.1", 8005), Handler).serve_forever()
