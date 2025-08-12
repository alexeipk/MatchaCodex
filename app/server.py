"""Minimal web server providing registration, login and email verification."""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import hashlib
import secrets
import os
from pathlib import Path

from . import database
from . import mailer

TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates"


def render_template(name: str, **context) -> str:
    """Load a template file and replace {{key}} with values."""
    content = (TEMPLATE_DIR / name).read_text()
    for key, value in context.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    return content


class RequestHandler(BaseHTTPRequestHandler):
    """Handle HTTP requests in a very small framework-less manner."""

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            self.respond(render_template("home.html"))
        elif parsed.path == "/register":
            self.respond(render_template("register.html"))
        elif parsed.path == "/login":
            self.respond(render_template("login.html"))
        elif parsed.path == "/verify":
            token = parse_qs(parsed.query).get("token", [""])[0]
            database.verify_user(token)
            self.respond(render_template("verify.html"))
        else:
            self.send_error(404)

    def do_POST(self):
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode()
        data = parse_qs(body)

        if parsed.path == "/register":
            username = data.get("username", [""])[0]
            email = data.get("email", [""])[0]
            password = data.get("password", [""])[0]
            token = secrets.token_hex(16)
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            database.add_user(username, email, password_hash, token)
            try:
                mailer.send_verification_email(email, token)
            except Exception:
                # Mail sending may fail if credentials are missing; ignore for demo
                pass
            self.respond(render_template("home.html", message="Check your email."))
        elif parsed.path == "/login":
            username = data.get("username", [""])[0]
            password = data.get("password", [""])[0]
            user = database.get_user(username)
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            if user and user[3] == password_hash and user[4]:
                self.respond(
                    render_template("home.html", message=f"Welcome {username}!")
                )
            else:
                self.respond(
                    render_template("login.html", message="Invalid credentials or not verified.")
                )
        else:
            self.send_error(404)

    def respond(self, content: str) -> None:
        """Send a basic HTTP response."""
        encoded = content.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)


def run() -> None:
    """Start the HTTP server."""
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    database.init_db()
    httpd = HTTPServer((host, port), RequestHandler)
    print(f"Serving on http://{host}:{port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run()
