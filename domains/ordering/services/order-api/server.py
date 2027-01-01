"""Read-only order eligibility demo."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import urlopen

INVENTORY = os.getenv("INVENTORY_URL", "http://127.0.0.1:8081")


def eligibility():
    try:
        with urlopen(f"{INVENTORY}/v1/stock/demo", timeout=2) as response:
            count = json.load(response)["available"]
        if type(count) is not int or count < 0:
            raise ValueError("Invalid stock count")
        return 200, {"orderable": count > 0}
    except (OSError, ValueError, KeyError, TypeError):
        return 503, {"error": "Inventory unavailable"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            return
        if self.path != "/v1/eligibility/demo":
            self.send_error(404)
            return
        status, result = eligibility()
        body = json.dumps(result).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
