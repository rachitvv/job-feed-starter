"""GET /jobs?city=Pune&q=analyst  (standard library only)."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search

JOBS = load(Path(__file__).parent / "data" / "jobs.json")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path.rstrip("/") != "/jobs":
            return self.send_json(404, {"error": "not found", "try": "/jobs?city=Pune&q=analyst"})
        params = parse_qs(url.query)
        results = search(JOBS, city=params.get("city", [None])[0], role_contains=params.get("q", [None])[0])
        self.send_json(200, results)

    def send_json(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://localhost:{port}/jobs")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
