from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        # Login once per user (session cookie set hoti hai)
        self.client.post(
            "/login",
            data={
                "username": "PES1UG23AM346",
                "password": "PES1UG23AM346"
            }
        )

    @task
    def view_events(self):
        # Clean request without unnecessary params
        self.client.get("/events")