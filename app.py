"""econ-iq: serve the web page and a tiny JSON API using only the standard library.

Run:  python app.py            (opens http://127.0.0.1:8000)
      python app.py --port 9000 --no-browser
"""

import argparse
import json
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from econ_iq import advise

STATIC_DIR = Path(__file__).parent / "static"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/advice":
            self._advice(parse_qs(parsed.query))
        else:
            super().do_GET()

    def _advice(self, query):
        try:
            result = advise(
                money=query.get("money", ["800"])[0],
                loss_streak=query.get("streak", ["0"])[0],
                round_number=query.get("round", ["1"])[0],
                side=query.get("side", ["T"])[0],
            )
            self._json(200, result)
        except (ValueError, TypeError) as error:
            self._json(400, {"error": str(error)})

    def _json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print(f"[econ-iq] {self.address_string()} {fmt % args}")


def main():
    parser = argparse.ArgumentParser(description="CS2 round economy advisor")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="do not open a browser tab")
    args = parser.parse_args()

    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}"
    print(f"econ-iq running at {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
