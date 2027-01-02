"""Loopback availability service 1.0.0. A local marker forces a failed check."""

from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

IDENTITY = sha256(Path(__file__).read_bytes()).hexdigest()


class Status(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/status":
            self.send_error(404)
            return
        down = Path("down").exists()
        self.send_response(503 if down else 200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "http://127.0.0.1:18715")
        self.send_header("X-Service", f"1.0.0 {IDENTITY}")
        self.end_headers()
        self.wfile.write(b'{"error":"unavailable"}' if down else b'{"available":true}')


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 18714), Status) as server:
        server.serve_forever()
