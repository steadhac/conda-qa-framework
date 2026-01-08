"""
test_api.py

Pytest-based automated tests for the FastAPI Iris prediction endpoint.

This suite verifies the /predict endpoint, which serves a machine learning model trained on the Iris dataset.
The endpoint predicts the species of an Iris flower (setosa, versicolor, or virginica) based on four input features:
- sepal_length
- sepal_width
- petal_length
- petal_width

Each test case below corresponds to a documented test case in the test plan.

Test Cases:
    API1: Valid prediction request
    API2: Missing feature field
    API3: Invalid data type
    API4: Extra/unexpected field

Author: Carolina Steadham
Date: 2026-01-06
"""

import requests

# The backend must be running on this URL for tests to pass.
BASE_URL = "http://127.0.0.1:8001/predict"

def test_API1_valid_prediction_request():
    """
    API1: Valid prediction request

    Sends a POST request to /predict with all required Iris features as floats.
    Expects:
        - HTTP 200 OK
        - Response JSON includes 'prediction' (class index) and 'class_name' (species name)
        - Example: {"prediction": 0, "class_name": "setosa"}
    """
    payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "class_name" in data
    # Optionally, check that the class_name is one of the expected species
    assert data["class_name"] in ["setosa", "versicolor", "virginica"]

def test_API2_missing_feature_field():
    """
    API2: Missing feature field

    Sends a POST request to /predict with one required field missing.
    Expects:
        - HTTP 422 Unprocessable Entity
        - The API should reject incomplete input and not attempt prediction.
    """
    payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        # "petal_width" missing
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 422

def test_API3_invalid_data_type():
    """
    API3: Invalid data type

    Sends a POST request to /predict with an invalid data type (string instead of float).
    Expects:
        - HTTP 422 Unprocessable Entity
        - The API should validate input types and reject invalid data.
    """
    payload = {
        "sepal_length": "not_a_float",
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 422

def test_API4_extra_unexpected_field():
    """
    API4: Extra/unexpected field

    Sends a POST request to /predict with an extra, unexpected field.
    Expects:
        - HTTP 200 OK
        - The API should ignore extra fields and return a valid prediction.
        - Response JSON includes 'prediction' and 'class_name'
    """
    payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
        "extra_field": 123
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "class_name" in data
    assert data["class_name"] in ["setosa", "versicolor", "virginica"]