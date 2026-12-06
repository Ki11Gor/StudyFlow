"""Academic task management and statistics API."""

from datetime import datetime

from flask import Blueprint, request, jsonify

from models import db, Task
from routes.helpers import get_current_user_id, get_user_subject


tasks_bp = Blueprint("tasks", __name__)

VALID_PRIORITIES = ["low", "medium", "high"]
VALID_STATUSES = ["planned", "in_progress", "completed"]


def task_to_dict(task):
    """Convert a task into a dictionary."""
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "deadline": task.deadline.isoformat() if task.deadline else None,
        "priority": task.priority,
        "status": task.status,
        "subject_id": task.subject_id
    }


def get_user_task(task_id, user_id):
    """Return a task owned by the current user."""
    return Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()


def parse_deadline(deadline_value):
    """Convert a deadline string into a date."""
    if not deadline_value:
        return None

    return datetime.strptime(
        deadline_value,
        "%Y-%m-%d"
    ).date()


@tasks_bp.route("/api/tasks", methods=["GET"])
def get_tasks():
    """Return all tasks owned by the current user."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    tasks = Task.query.filter_by(user_id=user_id).all()

    return jsonify([
        task_to_dict(task) for task in tasks
    ]), 200


@tasks_bp.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Return a specific task."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    task = get_user_task(task_id, user_id)

    if not task:
        return jsonify({"error": "Завдання не знайдено"}), 404

    return jsonify(task_to_dict(task)), 200


@tasks_bp.route("/api/tasks", methods=["POST"])
def create_task():
    """Create a new academic task."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    data = request.get_json()

    if not data:
        return jsonify({"error": "Дані не передані"}), 400

    title = data.get("title", "").strip()
    description = data.get("description", "").strip()
    subject_id = data.get("subject_id")
    deadline_value = data.get("deadline")
    priority = data.get("priority", "medium")
    status = data.get("status", "planned")

    if not title:
        return jsonify({"error": "Назва завдання є обов'язковою"}), 400

    if not subject_id:
        return jsonify({"error": "Необхідно вибрати предмет"}), 400

    subject = get_user_subject(subject_id, user_id)

    if not subject:
        return jsonify({"error": "Предмет не знайдено"}), 404

    if priority not in VALID_PRIORITIES:
        return jsonify({"error": "Некоректний пріоритет"}), 400

    if status not in VALID_STATUSES:
        return jsonify({"error": "Некоректний статус"}), 400

    try:
        deadline = parse_deadline(deadline_value)
    except ValueError:
        return jsonify({
            "error": "Некоректний формат дедлайну. Використовуйте YYYY-MM-DD"
        }), 400

    task = Task(
        title=title,
        description=description,
        deadline=deadline,
        priority=priority,
        status=status,
        subject_id=subject_id,
        user_id=user_id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Завдання успішно створено",
        "task": task_to_dict(task)
    }), 201


@tasks_bp.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """Update an existing academic task."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    task = get_user_task(task_id, user_id)

    if not task:
        return jsonify({"error": "Завдання не знайдено"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "Дані не передані"}), 400

    if "title" in data:
        title = str(data["title"]).strip()

        if not title:
            return jsonify({"error": "Назва завдання не може бути порожньою"}), 400

        task.title = title

    if "description" in data:
        task.description = str(data["description"]).strip()

    if "subject_id" in data:
        subject_id = data["subject_id"]

        subject = get_user_subject(subject_id, user_id)

        if not subject:
            return jsonify({"error": "Предмет не знайдено"}), 404

        task.subject_id = subject_id

    if "priority" in data:
        if data["priority"] not in VALID_PRIORITIES:
            return jsonify({"error": "Некоректний пріоритет"}), 400

        task.priority = data["priority"]

    if "status" in data:
        if data["status"] not in VALID_STATUSES:
            return jsonify({"error": "Некоректний статус"}), 400

        task.status = data["status"]

    if "deadline" in data:
        try:
            task.deadline = parse_deadline(data["deadline"])
        except ValueError:
            return jsonify({
                "error": "Некоректний формат дедлайну. Використовуйте YYYY-MM-DD"
            }), 400

    db.session.commit()

    return jsonify({
        "message": "Завдання успішно оновлено",
        "task": task_to_dict(task)
    }), 200


@tasks_bp.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete an academic task."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    task = get_user_task(task_id, user_id)

    if not task:
        return jsonify({"error": "Завдання не знайдено"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Завдання успішно видалено"
    }), 200


@tasks_bp.route("/api/tasks/upcoming", methods=["GET"])
def get_upcoming_tasks():
    """Return unfinished tasks ordered by deadline."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    tasks = Task.query.filter(
        Task.user_id == user_id,
        Task.status != "completed",
        Task.deadline.isnot(None)
    ).order_by(Task.deadline.asc()).all()

    return jsonify([
        task_to_dict(task) for task in tasks
    ]), 200


@tasks_bp.route("/api/statistics", methods=["GET"])
def get_statistics():
    """Return task completion statistics."""
    user_id = get_current_user_id()

    if not user_id:
        return jsonify({"error": "Необхідна авторизація"}), 401

    total = Task.query.filter_by(user_id=user_id).count()
    planned = Task.query.filter_by(
        user_id=user_id,
        status="planned"
    ).count()
    in_progress = Task.query.filter_by(
        user_id=user_id,
        status="in_progress"
    ).count()
    completed = Task.query.filter_by(
        user_id=user_id,
        status="completed"
    ).count()

    completion_percent = 0

    if total > 0:
        completion_percent = round((completed / total) * 100, 1)

    return jsonify({
        "total": total,
        "planned": planned,
        "in_progress": in_progress,
        "completed": completed,
        "completion_percent": completion_percent
    }), 200
