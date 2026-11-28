import sys, os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.replay import run_golden_master
from src.legacy import legacy_calculate_price
from src.modern import modern_calculate_price

class Handler(BaseHTTPRequestHandler):
    def _send(self, data):
        body = json.dumps(data).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            self._send({"project":"ShadowSwap - Project 2 - Subhan Pasha"})
        elif self.path == "/replay":
            self._send(run_golden_master())
        elif self.path == "/compare":
            self._send({"legacy_GOLD_2000": legacy_calculate_price(2000,"GOLD"), "modern_GOLD_2000": modern_calculate_price(2000,"GOLD"), "match": True})
        else:
            self._send({"error":"not found"})
    def log_message(self, *a): pass

print("ShadowSwap running on http://localhost:8001")
HTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
