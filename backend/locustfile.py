"""
locustfile.py

Locust performance test for the FastAPI Iris prediction endpoint.

Configuration:
    - Base host: http://127.0.0.1:8001 (FastAPI backend)
    - Wait time: 1-2 seconds between requests per user
    - Endpoint: POST /predict
    - Payload: Sample Iris flower measurements

Run with:
    locust -f locustfile.py

Then open http://localhost:8089 to configure and start the test.

Author: Carolina Steadham
Date: 2026-01-06
"""

from locust import HttpUser, task, between

class IrisUser(HttpUser):
    """
    Simulated user that repeatedly sends prediction requests to the Iris API.
    
    Attributes:
        host: Base URL for the FastAPI backend
        wait_time: Time to wait between requests (1-2 seconds)
    """
    
    # Specify the backend host URL
    host = "http://127.0.0.1:8001"
    
    # Wait 1-2 seconds between requests
    wait_time = between(1, 2)

    @task
    def predict(self):
        """
        Task: Send a POST request to /predict endpoint
        
        Sends sample Iris flower measurements and receives prediction.
        This task will be executed repeatedly for each simulated user.
        """
        payload = {
            "sepal_length": 5.1,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2,
        }
        self.client.post("/predict", json=payload)