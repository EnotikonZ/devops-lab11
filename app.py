import os
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def route(path):
    if path == "/health":
        return 200, "OK"

    if path == "/":
        version = os.getenv("APP_VERSION", "2.0")
        return 200, f"""
        <html lang="ru">
        <meta charset="UTF-8">
        <h1>Лабораторная работа № 11 — CI/CD</h1>
        <h2>Cloud-native приложение</h2>
        <p>Версия: {version}</p>
        <p>Pod: {socket.gethostname()}</p>
        <p>Выполнил: Семешко А.А.</p>
        </html>
        """

    return 404, "Not Found"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = route(self.path)
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
