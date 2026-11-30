"""Serve the explorer and a projection of the mounted CSV."""
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from observations import observations


class Explorer(SimpleHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/api/observations":
            return super().do_GET()
        try:
            payload = json.dumps(observations(), ensure_ascii=False).encode()
        except (OSError, KeyError, ValueError) as error:
            self.log_error("Cannot read mounted data: %s", error)
            return self.send_error(503, "The EnviDat data connector is unavailable")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    handler = partial(Explorer, directory=str(Path(__file__).resolve().parent / "web"))
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("RENKU_SESSION_PORT", "8080"))), handler).serve_forever()
