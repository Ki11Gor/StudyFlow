"""Main module of the StudyFlow application."""

import os
from time import perf_counter

from dotenv import load_dotenv
from flask import Flask, render_template, g, jsonify
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from logging_config import configure_logging

from models import db
from routes.auth import auth_bp
from routes.subjects import subjects_bp
from routes.tasks import tasks_bp

load_dotenv()

app = Flask(__name__)
configure_logging(app)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "sqlite:///studyflow.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["TEMPLATES_AUTO_RELOAD"] = True

secret_key = os.getenv("SECRET_KEY")

if not secret_key:
    raise RuntimeError("SECRET_KEY is not configured")

app.config["SECRET_KEY"] = secret_key

db.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(subjects_bp)
app.register_blueprint(tasks_bp)

@app.before_request
def start_request_timer():
    """Record the request start time."""
    g.request_start = perf_counter()


@app.after_request
def log_request(response):
    """Log HTTP request details."""

    duration_ms = round(
        (perf_counter() - g.request_start) * 1000,
        2
    )

    app.logger.info(
        "HTTP request completed",
        extra={
            "status_code": response.status_code,
            "duration_ms": duration_ms
        }
    )

    return response


@app.after_request
def add_security_headers(response):
    """Add security headers to HTTP responses."""

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self'; "
        "img-src 'self' data:; "
        "font-src 'self'; "
        "connect-src 'self'; "
        "object-src 'none'; "
        "base-uri 'self'; "
        "form-action 'self'; "
        "frame-ancestors 'none'"
    )

    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    if response.mimetype in ("text/html", "application/json"):
        response.headers["Cache-Control"] = "no-store, private"

    return response


@app.route("/health", methods=["GET"])
def health_check():
    """Check application and database readiness."""

    try:
        db.session.execute(text("SELECT 1"))

        return jsonify({
            "status": "healthy",
            "application": "StudyFlow",
            "database": "connected"
        }), 200

    except SQLAlchemyError:
        app.logger.exception("Database health check failed")

        return jsonify({
            "status": "unhealthy",
            "application": "StudyFlow",
            "database": "unavailable"
        }), 503

@app.route("/")
def index():
    """Render the home page."""
    return render_template("index.html")


@app.route("/login")
def login_page():
    """Render the login page."""
    return render_template("login.html")


@app.route("/register")
def register_page():
    """Render the registration page."""
    return render_template("register.html")


@app.route("/subjects")
def subjects_page():
    """Render the subjects page."""
    return render_template("subjects.html")


@app.route("/tasks")
def tasks_page():
    """Render the tasks page."""
    return render_template("tasks.html")


@app.route("/tasks/add")
def add_task_page():
    """Render the task creation form."""
    return render_template("add_task.html")


@app.route("/tasks/edit/<int:task_id>")
def edit_task_page(task_id):
    """Render the task editing form."""
    return render_template("edit_task.html", task_id=task_id)


@app.route("/statistics")
def statistics_page():
    """Render the statistics page."""
    return render_template("statistics.html")


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG", "0") == "1"
    )
