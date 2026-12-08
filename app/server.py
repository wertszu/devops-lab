"""HTTP-сервис: GET /health, GET /notes, POST /notes."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import redis

from app.notes import clean
from app.store import open_store

STORE = open_store()


def route(method, path, body):
    """Вернуть код ответа и данные для JSON."""
    try:
        if (method, path) == ("GET", "/health"):
            STORE.ping()
            return 200, {"status": "ok"}
        if (method, path) == ("GET", "/notes"):
            return 200, STORE.all()
        if (method, path) == ("POST", "/notes"):
            data = json.loads(body)
            text = clean(data.get("text") if isinstance(data, dict) else None)
            STORE.add(text)
            return 201, {"text": text}
        return 404, {"error": "нет такого адреса"}
    except ValueError as error:
        return 400, {"error": str(error)}
    except redis.RedisError:
        return 503, {"error": "база недоступна"}


class Handler(BaseHTTPRequestHandler):
    def respond(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        code, data = route(self.command, self.path, body)
        payload = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
        self.send_response(code)
        kind = "text/plain" if isinstance(data, str) else "application/json"
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.end_headers()
        self.wfile.write(payload.encode())

    do_GET = do_POST = respond

    def log_message(self, *args):
        """Стандартный текстовый лог http.server отключён."""


def main():
    port = int(os.environ.get("PORT", "8080"))
    ThreadingHTTPServer(("", port), Handler).serve_forever()
