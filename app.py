"""Small HTTP entry point for the job feed."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search


JOBS = load(Path(__file__).parent / "data" / "jobs.json")


class JobHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/jobs":
            self.send_error(404, "Not found")
            return

        params = parse_qs(url.query)
        results = search(
            JOBS,
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
        )
        body = json.dumps(results).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"Job feed running on port {port}")
    ThreadingHTTPServer(("0.0.0.0", port), JobHandler).serve_forever()
