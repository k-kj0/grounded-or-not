"""Vercel function: receives a policy and an answer, returns the verdicts."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from checker import check


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            size = int(self.headers["Content-Length"])
            data = json.loads(self.rfile.read(size))
            body = json.dumps(check(data["policy"], data["answer"])).encode()
        except (KeyError, TypeError, ValueError, AttributeError):
            return self.send_error(400)
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)
