
# This file contains unit tests for the webhook receiver application.
# It uses the pytest framework to test various scenarios for receiving lead data via webhooks.
import pytest
# Import the Flask application and the processed_events set from the webhook_receiver module
from webhook_receiver import app, processed_events

# Define a pytest fixture to create a test client for the Flask application
@pytest.fixture
def client():
    # Set the Flask application to testing mode to enable error catching and other test features
    app.config["TESTING"] = True

    # Reset event storage before each test.
    processed_events.clear()

    # Use the Flask test client to simulate requests to the application
    with app.test_client() as test_client:
        yield test_client # Provide the test client to the test functions for making requests to the Flask application

# Define a test function to verify that a valid lead payload is processed correctly
def test_valid_lead(client):
    payload = {
        "event_id": "evt_1001",
        "event": "lead.created",
        "data": {
            "name": "Michael Scott",
            "email": "michael@example.com"
        }
    }

    response = client.post("/webhook/leads", json=payload)

    # Assert that the response status code is 200 (OK) and that the response message indicates successful receipt of the lead
    assert response.status_code == 200
    assert response.json["message"] == "Lead received successfully"

# Define a test function to verify that duplicate events are handled correctly
def test_duplicate_event(client):
    payload = {
        "event_id": "evt_1002",
        "event": "lead.created",
        "data": {
            "name": "Jim Halpert",
            "email": "jim@example.com"
        }
    }

    first_response = client.post("/webhook/leads", json=payload)
    second_response = client.post("/webhook/leads", json=payload)

    assert first_response.status_code == 200
    assert second_response.status_code == 200
    assert second_response.json["message"] == "Event already processed"

# Define a test function to verify that invalid JSON payloads are handled correctly
def test_invalid_json(client):
    response = client.post(
        "/webhook/leads",
        data="this is not json",
        content_type="application/json"
    )

    assert response.status_code == 400

# Define a test function to verify that missing event_id in the payload is handled correctly
def test_missing_event_id(client):
    payload = {
        "event": "lead.created",
        "data": {
            "name": "Pam Beesly",
            "email": "pam@example.com"
        }
    }

    response = client.post("/webhook/leads", json=payload)

    assert response.status_code == 400

# Define a test function to verify that missing event type in the payload is handled correctly
def test_missing_lead_fields(client):
    payload = {
        "event_id": "evt_1005",
        "event": "lead.created",
        "data": {
            "name": "Dwight Schrute"
        }
    }

    response = client.post("/webhook/leads", json=payload)

    assert response.status_code == 400

# Define a test function to verify that unsupported event types are handled correctly
def test_unsupported_event(client):
    payload = {
        "event_id": "evt_1006",
        "event": "customer.deleted",
        "data": {}
    }

    response = client.post("/webhook/leads", json=payload)

    assert response.status_code == 400
