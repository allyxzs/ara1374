import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import demo_project, plan
from .web import PAGE


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1374", "porta": 13740})
        elif self.path == "/api/demo":
            self._json(200, plan(demo_project()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/plan":
            self._json(404, {"error": "not found"})
            return
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, plan(data))
        except Exception as e:  # invalid input -> 400, never crash the server
            self._json(400, {"error": str(e)})

    def log_message(self, *args):
        pass


def serve():
    print("ARA 1374 Indigenous Languages Atelier at http://127.0.0.1:13740")
    HTTPServer(("127.0.0.1", 13740), Handler).serve_forever()
