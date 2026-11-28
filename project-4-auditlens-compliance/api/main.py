import sys, os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.scanner import scan_text

class Handler(BaseHTTPRequestHandler):
    def _send(self, data):
        body = json.dumps(data).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            self._send({"project":"AuditLens - Project 4 - Subhan Pasha"})
        elif self.path == "/demo-clean":
            self._send(scan_text("Hello world, this is safe document."))
        elif self.path == "/demo-violation":
            self._send(scan_text("User email john@gmail.com SSN 123-45-6789 password = secret123 api_key = xyz123"))
        else:
            self._send({"error":"not found"})
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode() if length>0 else "{}"
        try: data = json.loads(raw)
        except: data = {}
        if self.path == "/scan":
            self._send(scan_text(data.get("text","")))
        else:
            self._send({"error":"not found"})
    def log_message(self, *a): pass

print("AuditLens running on http://localhost:8003")
HTTPServer(("127.0.0.1", 8003), Handler).serve_forever()
