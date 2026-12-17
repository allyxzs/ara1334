import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import create_project, demo_input
from .web import PAGE

PORT = 13340


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode(),
                   "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1334", "porta": PORT})
        elif self.path.startswith("/api/demo"):
            lang = "en"
            if "lang=" in self.path:
                lang = self.path.split("lang=", 1)[1].split("&")[0]
            try:
                self._json(200, create_project(demo_input(), lang))
            except ValueError as e:
                self._json(400, {"error": str(e)})
        elif self.path in ("/", "/index.html"):
            self._send(200, PAGE.encode(), "text/html; charset=utf-8")
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/create":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            lang = data.pop("lang", "en") if isinstance(data, dict) else "en"
            self._json(200, create_project(data, lang))
        except Exception as e:
            self._json(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def serve():
    print(f"ARA 1334 Literature Atelier at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
