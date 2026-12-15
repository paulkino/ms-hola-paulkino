import os
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

CHAO_URL = os.environ.get("CHAO_URL", "http://localhost:8001")


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/hola":
            try:
                with urllib.request.urlopen(f"{CHAO_URL}/chao", timeout=3) as r:
                    chao = r.read().decode()
                self._send(200, f"hola -> {chao}")
            except Exception as e:
                self._send(502, f"error llamando a ms-chao: {e}")
        elif self.path == "/live":
            self._send(200, "ok")
        else:
            self._send(404, "not found")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()