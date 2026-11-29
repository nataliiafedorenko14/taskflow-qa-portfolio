"""Simple load test for the TaskFlow API (locust).

Run against a locally started server:
    uvicorn app.main:app --port 8000 &
    locust -f load/locustfile.py --headless -u 10 -r 2 -t 30s --host http://127.0.0.1:8000

Simulates a typical reader: log in once, then browse projects and tasks.
"""
from __future__ import annotations

from locust import HttpUser, between, task


class TaskFlowUser(HttpUser):
    wait_time = between(0.2, 0.8)

    def on_start(self):
        r = self.client.post(
            "/api/auth/login",
            json={"email": "member@test.local", "password": "member123"},
        )
        token = r.json()["access_token"]
        self.client.headers.update({"Authorization": f"Bearer {token}"})

    @task(3)
    def list_tasks(self):
        self.client.get("/api/tasks?page=1&page_size=20", name="/api/tasks")

    @task(2)
    def list_projects(self):
        self.client.get("/api/projects", name="/api/projects")

    @task(1)
    def filter_tasks(self):
        self.client.get("/api/tasks?status=todo&priority=high",
                        name="/api/tasks (filtered)")

    @task(1)
    def me(self):
        self.client.get("/api/auth/me", name="/api/auth/me")
