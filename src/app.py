"""Minimal stdlib HTTP status service for software-factory regression testing."""

from __future__ import annotations

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import pathlib

WEB_DIR = pathlib.Path(__file__).resolve().parents[1] / "web"


def health() -> dict[str, str]:
    """Return service health payload."""
    return {"status": "ok"}


def get_version() -> dict[str, str]:
    """Return service version metadata payload."""
    return {"version": "0.1.0", "status": "ok"}


def list_items() -> list[dict[str, str]]:
    """Return static sample items for status display."""
    return [
        {"id": "item-1", "name": "Gateway", "state": "active"},
        {"id": "item-2", "name": "Worker", "state": "idle"},
    ]


def count_items() -> dict[str, int]:
    """Return the number of entries in `list_items()`."""
    return {"count": len(list_items())}


def dispatch_get(raw_path: str) -> tuple[int, str, bytes]:
    """Dispatch a GET request path and return `(status, content_type, body)`."""
    path = raw_path.split("?", 1)[0]
    if path == "/health":
        return 200, "application/json; charset=utf-8", json.dumps(health()).encode("utf-8")
    if path == "/version":
        return 200, "application/json; charset=utf-8", json.dumps(get_version()).encode("utf-8")
    if path == "/items":
        return 200, "application/json; charset=utf-8", json.dumps(list_items()).encode("utf-8")
    if path == "/items/count":
        return 200, "application/json; charset=utf-8", json.dumps(count_items()).encode("utf-8")
    if path == "/":
        return 200, "text/html; charset=utf-8", (WEB_DIR / "index.html").read_bytes()
    if path == "/styles.css":
        return 200, "text/css; charset=utf-8", (WEB_DIR / "styles.css").read_bytes()
    return 404, "application/json; charset=utf-8", json.dumps({"error": "not_found"}).encode("utf-8")


class AppHandler(BaseHTTPRequestHandler):
    """Simple HTTP handler serving JSON endpoints and static web status assets."""

    def _send_bytes(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        status, content_type, body = dispatch_get(self.path)
        self._send_bytes(status, content_type, body)

    def log_message(self, fmt: str, *args: object) -> None:
        return


def create_server(host: str = "127.0.0.1", port: int = 0) -> ThreadingHTTPServer:
    """Create a configured ThreadingHTTPServer bound to `(host, port)`."""
    return ThreadingHTTPServer((host, port), AppHandler)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the sandbox status server.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args(argv)
    server = create_server(host=args.host, port=args.port)
    try:
        print(f"Serving on http://{args.host}:{args.port}")
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
