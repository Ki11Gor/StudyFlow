
"""Local load testing for StudyFlow."""

import os

from locust import HttpUser, task, between
from locust.exception import StopUser


class StudyFlowUser(HttpUser):
    host = "http://127.0.0.1:8080"
    wait_time = between(1, 3)

    def on_start(self):
        # Allow local testing only
        if self.client.base_url.rstrip("/") != "http://127.0.0.1:8080":
            raise StopUser()

        # Login before testing protected endpoints
        with self.client.post(
            "/api/login",
            json={
                "email": os.environ["STUDYFLOW_TEST_EMAIL"],
                "password": os.environ["STUDYFLOW_TEST_PASSWORD"]
            },
            catch_response=True,
            allow_redirects=False,
            timeout=10
        ) as response:
            authenticated = response.status_code == 200

            if not authenticated:
                response.failure("Login failed")

        if not authenticated:
            raise StopUser()

    @task
    def studyflow_scenario(self):
        # Open the dashboard
        self.client.get(
            "/",
            allow_redirects=False,
            timeout=10
        )

        # Retrieve academic tasks
        self.client.get(
            "/api/tasks",
            allow_redirects=False,
            timeout=10
        )

        # Retrieve statistics
        self.client.get(
            "/api/statistics",
            allow_redirects=False,
            timeout=10
        )
