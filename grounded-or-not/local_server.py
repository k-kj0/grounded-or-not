"""Small local web page for checker.py. Run: python local_server.py"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from checker import check

FILES = {"/": ("index.html", "text/html"),
         "/examples.json": ("examples.json", "application/json"),
         "/robot.png": ("robot.png", "image/png"),
         "/robot-unsure.png": ("robot-unsure.png", "image/png"),
         "/robot-bad.png": ("robot-bad.png", "image/png")}


class Handler(BaseHTTPRequestHandler):
    def send(self, body, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path not in FILES:
            return self.send_error(404)
        name, kind = FILES[self.path]
        try:
            with open(name, "rb") as f:
                self.send(f.read(), kind)
        except FileNotFoundError:
            self.send_error(404)

    def do_POST(self):
        try:
            size = int(self.headers["Content-Length"])
            data = json.loads(self.rfile.read(size))
            result = check(data["policy"], data["answer"])
        except (KeyError, TypeError, ValueError, AttributeError):
            return self.send_error(400)
        self.send(json.dumps(result).encode(), "application/json")


if __name__ == "__main__":
    print("Open http://localhost:8000")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
