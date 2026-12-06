"""Main module of the StudyFlow application."""

import os

from dotenv import load_dotenv
from flask import Flask, render_template

from models import db
from routes.auth import auth_bp
from routes.subjects import subjects_bp
from routes.tasks import tasks_bp

load_dotenv()

app = Flask(__name__)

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
