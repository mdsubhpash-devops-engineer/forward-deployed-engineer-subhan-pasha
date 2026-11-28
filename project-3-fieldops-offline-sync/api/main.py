import sys, os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.queue import add_to_queue, get_queue, sync_all
from src.conflict import resolve_conflict

class Handler(BaseHTTPRequestHandler):
    def _send(self, data):
        body = json.dumps(data).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            self._send({"project":"FieldOps - Project 3 - Subhan Pasha"})
        elif self.path == "/queue":
            self._send({"queue": get_queue(), "count": len(get_queue())})
        elif self.path == "/sync":
            self._send(sync_all())
        elif self.path == "/conflict-demo":
            local = {"timestamp": 100, "data": "Worker A - Machine Fixed"}
            server = {"timestamp": 90, "data": "Worker B - Machine Checked"}
            self._send(resolve_conflict(local, server))
        else:
            self._send({"error":"not found"})
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode() if length>0 else "{}"
        try: data = json.loads(raw)
        except: data = {}
        if self.path == "/add-task":
            item = add_to_queue(data.get("worker_id","W1"), data.get("task","Inspect"), data.get("data",""))
            self._send({"saved_offline": True, "item": item})
        else:
            self._send({"error":"not found"})
    def log_message(self, *a): pass

print("FieldOps running on http://localhost:8002")
HTTPServer(("127.0.0.1", 8002), Handler).serve_forever()
