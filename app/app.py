#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import html
import json

HOST = "127.0.0.1"
PORT = 5000

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._json(200, {"status": "ok"})
        elif parsed.path == "/":
            self._html(200, "<h1>MCP Benchmark Demo App</h1><p>Use /search?q=demo.</p>")
        elif parsed.path == "/search":
            q = parse_qs(parsed.query).get("q", [""])[0]
            safe_q = html.escape(q)
            self._html(200, f"<h1>Search</h1><p>Query: {safe_q}</p>")
        else:
            self._html(404, "<h1>Not Found</h1>")

    def _json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _html(self, status, body):
        data = ("<!doctype html><html><body>" + body + "</body></html>").encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        return

if __name__ == "__main__":
    print(f"Serving demo app on http://{HOST}:{PORT}")
    HTTPServer((HOST, PORT), App).serve_forever()
