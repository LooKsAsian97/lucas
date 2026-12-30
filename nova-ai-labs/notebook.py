"""Local AI lab notebook with dated work entries."""
from datetime import datetime
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading

from modules.models import list_models

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "work-log.json"
LOCK = threading.Lock()
APP_ID = "nova-local-lab-notebook"


def entries():
    return json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []


def add_entry(title, notes):
    if not isinstance(title, str) or not isinstance(notes, str):
        raise ValueError("Enter a title and notes.")
    title, notes = title.strip(), notes.strip()
    if not title or not notes or len(title) > 120 or len(notes) > 4000:
        raise ValueError("Use a title up to 120 characters and notes up to 4,000.")
    entry = {"time": datetime.now().astimezone().isoformat(timespec="seconds"),
             "title": title, "notes": notes}
    with LOCK:
        rows = entries()
        rows.append(entry)
        temp = LOG.with_suffix(".tmp")
        temp.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
        temp.replace(LOG)
    return entry


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, content_type="application/json"):
        body = data if isinstance(data, bytes) else json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.reply(200, (ROOT / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/health":
            self.reply(200, {"app": APP_ID})
        elif self.path == "/entries":
            with LOCK:
                self.reply(200, entries())
        elif self.path == "/models":
            try:
                self.reply(200, {"models": list_models()})
            except (OSError, ValueError, http.client.HTTPException):
                self.reply(200, {"models": [], "error": "Open Ollama to see installed models."})
        else:
            self.reply(404, {"error": "Not found."})

    def do_POST(self):
        if self.path != "/entries":
            self.reply(404, {"error": "Not found."})
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 20000:
                raise ValueError("The entry is too long.")
            data = json.loads(self.rfile.read(size))
            entry = add_entry(data.get("title"), data.get("notes"))
            self.reply(200, entry)
        except (ValueError, OSError, TypeError) as exc:
            self.reply(400, {"error": str(exc)})

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8768), Handler) as server:
        server.serve_forever()
