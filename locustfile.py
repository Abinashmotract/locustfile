from locust import HttpUser, task, between
import random
import string
import datetime

def random_string(length=12):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

class JobPostUser(HttpUser):
    wait_time = between(1, 2)  # Wait time between tasks

    @task
    def post_job(self):
        headers = {
            "Authorization": "Bearer <YOUR_VALID_JWT_TOKEN>",
            "Content-Type": "application/json"
        }

        payload = {
            "title": f"Test Job {random_string()}",
            "longitude": None,
            "latitude": None,
            "jobRadius": "undefined",
            "jobAddressLine": "",
            "estimatedBudget": "1000000",
            "city": "Melbourne",
            "requirements": "Load test " + random_string(50),
            "timeframe": {
                "from": int(datetime.datetime.now().timestamp()),
                "to": int(datetime.datetime.now().timestamp()) + 86400
            },
            "date": datetime.datetime.utcnow().isoformat() + "Z"
        }

        self.client.post("/api/jobpost/jobpost", json=payload, headers=headers)
