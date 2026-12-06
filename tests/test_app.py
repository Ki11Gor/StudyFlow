"""Automated tests for the StudyFlow API."""

import pytest
from flask import Flask

from models import db
from routes.auth import auth_bp
from routes.subjects import subjects_bp
from routes.tasks import tasks_bp


@pytest.fixture(name="client")
def test_client_fixture():
    """Create an isolated Flask test client."""
    test_app = Flask(__name__)

    test_app.config["TESTING"] = True
    test_app.config["SECRET_KEY"] = "test-secret-key"
    test_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    test_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(test_app)

    test_app.register_blueprint(auth_bp)
    test_app.register_blueprint(subjects_bp)
    test_app.register_blueprint(tasks_bp)

    with test_app.app_context():
        db.create_all()

        try:
            with test_app.test_client() as client:
                yield client

        finally:
            db.session.remove()
            db.drop_all()
            db.engine.dispose()


def test_register_success(client):
    """Verify register success."""
    response = client.post(
        "/api/register",
        json={
            "username": "student",
            "email": "student@test.com",
            "password": "123456"
        }
    )

    assert response.status_code == 201
    assert response.get_json(
    )["message"] == "Користувача успішно зареєстровано"


def test_register_invalid_email(client):
    """Verify register invalid email."""
    response = client.post(
        "/api/register",
        json={
            "username": "student",
            "email": "incorrect-email",
            "password": "123456"
        }
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Некоректна електронна адреса"


def test_login_success(client):
    """Verify login success."""
    client.post(
        "/api/register",
        json={
            "username": "student",
            "email": "student@test.com",
            "password": "123456"
        }
    )

    response = client.post(
        "/api/login",
        json={
            "email": "student@test.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Авторизація успішна"


def test_create_subject(client):
    """Verify create subject."""
    client.post(
        "/api/register",
        json={
            "username": "student",
            "email": "student@test.com",
            "password": "123456"
        }
    )

    client.post(
        "/api/login",
        json={
            "email": "student@test.com",
            "password": "123456"
        }
    )

    response = client.post(
        "/api/subjects",
        json={
            "name": "Програмування"
        }
    )

    assert response.status_code == 201
    assert response.get_json()["subject"]["name"] == "Програмування"


def test_create_task_and_statistics(client):
    """Verify create task and statistics."""
    client.post(
        "/api/register",
        json={
            "username": "student",
            "email": "student@test.com",
            "password": "123456"
        }
    )

    client.post(
        "/api/login",
        json={
            "email": "student@test.com",
            "password": "123456"
        }
    )

    subject_response = client.post(
        "/api/subjects",
        json={
            "name": "Програмування"
        }
    )

    subject_id = subject_response.get_json()["subject"]["id"]

    task_response = client.post(
        "/api/tasks",
        json={
            "title": "Практична робота",
            "description": "Перевірка роботи тестів",
            "subject_id": subject_id,
            "deadline": "2026-09-30",
            "priority": "high",
            "status": "planned"
        }
    )

    assert task_response.status_code == 201

    response = client.get("/api/statistics")
    statistics = response.get_json()

    assert response.status_code == 200
    assert statistics["total"] == 1
    assert statistics["planned"] == 1
    assert statistics["completed"] == 0

    # Additional tests for StudyFlow 2.0


def register_and_login(client):
    """Register and login."""
    response = client.post(
        "/api/register",
        json={
            "username": "student",
            "email": "student@test.com",
            "password": "123456"
        }
    )
    assert response.status_code == 201

    response = client.post(
        "/api/login",
        json={
            "email": "student@test.com",
            "password": "123456"
        }
    )
    assert response.status_code == 200


def create_subject(client, name):
    """Create subject."""
    response = client.post(
        "/api/subjects",
        json={"name": name}
    )
    assert response.status_code == 201

    return response.get_json()["subject"]["id"]


def create_task(client, subject_id):
    """Create task."""
    response = client.post(
        "/api/tasks",
        json={
            "title": "Тестове завдання",
            "description": "Перевірка функціоналу",
            "subject_id": subject_id,
            "deadline": "2027-01-15",
            "priority": "high",
            "status": "planned"
        }
    )
    assert response.status_code == 201

    return response.get_json()["task"]["id"]


# Test 6. Incorrect password
def test_login_wrong_password(client):
    """Verify login wrong password."""
    register_and_login(client)
    client.post("/api/logout")

    response = client.post(
        "/api/login",
        json={
            "email": "student@test.com",
            "password": "wrong-password"
        }
    )

    assert response.status_code == 401


# Test 7. Logout
def test_logout(client):
    """Verify logout."""
    register_and_login(client)

    assert client.get("/api/tasks").status_code == 200

    response = client.post("/api/logout")

    assert response.status_code == 200

    assert client.get("/api/tasks").status_code == 401


# Test 8. Unauthorized access
def test_unauthorized_access(client):
    """Verify unauthorized access."""
    endpoints = [
        "/api/subjects",
        "/api/tasks",
        "/api/tasks/1",
        "/api/tasks/upcoming",
        "/api/statistics"
    ]

    for endpoint in endpoints:
        response = client.get(endpoint)
        assert response.status_code == 401


# Test 9. Update subject
def test_update_subject(client):
    """Verify update subject."""
    register_and_login(client)

    subject_id = create_subject(client, "Програмування")

    response = client.put(
        f"/api/subjects/{subject_id}",
        json={"name": "Вебпрограмування"}
    )

    assert response.status_code == 200
    assert response.get_json()["subject"]["name"] == "Вебпрограмування"

    subjects = client.get("/api/subjects").get_json()

    assert any(
        subject["id"] == subject_id
        and subject["name"] == "Вебпрограмування"
        for subject in subjects
    )


# Test 10. Delete subject
def test_delete_subject(client):
    """Verify delete subject."""
    register_and_login(client)

    subject_id = create_subject(client, "Математика")

    response = client.delete(
        f"/api/subjects/{subject_id}"
    )

    assert response.status_code == 200

    subjects = client.get("/api/subjects").get_json()

    assert subjects == []


# Test 11. Update task and change subject
def test_update_task(client):
    """Verify update task."""
    register_and_login(client)

    subject1 = create_subject(client, "Програмування")
    subject2 = create_subject(client, "Бази даних")

    task_id = create_task(client, subject1)

    response = client.put(
        f"/api/tasks/{task_id}",
        json={
            "title": "Оновлене завдання",
            "description": "Оновлений опис",
            "subject_id": subject2,
            "priority": "medium",
            "status": "completed",
            "deadline": "2027-01-20"
        }
    )

    assert response.status_code == 200

    response = client.get(f"/api/tasks/{task_id}")
    assert response.status_code == 200

    task = response.get_json()

    assert task["title"] == "Оновлене завдання"
    assert task["description"] == "Оновлений опис"
    assert task["subject_id"] == subject2
    assert task["priority"] == "medium"
    assert task["status"] == "completed"
    assert task["deadline"] == "2027-01-20"


# Test 12. Delete task
def test_delete_task(client):
    """Verify delete task."""
    register_and_login(client)

    subject_id = create_subject(client, "Програмування")
    task_id = create_task(client, subject_id)

    response = client.delete(
        f"/api/tasks/{task_id}"
    )

    assert response.status_code == 200

    response = client.get(f"/api/tasks/{task_id}")

    assert response.status_code == 404
