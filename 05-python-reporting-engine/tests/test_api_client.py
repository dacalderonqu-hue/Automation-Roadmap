import pytest
import requests
from unittest.mock import patch, Mock

from src.api_client import APIClient


def test_get_successful_response():
    client = APIClient("https://example.com")

    mock_response = Mock()
    mock_response.json.return_value = [
        {"id": 1, "title": "Test post"}
    ]

    with patch("src.api_client.requests.get", return_value=mock_response): # Mock the requests.get method to return the mock_response
        result = client.get("/posts") # Call the get method of APIClient with the endpoint "/posts"

    assert result == [{"id": 1, "title": "Test post"}] # Check that the result matches the expected data


def test_get_connection_error():
    client = APIClient("https://example.com")

    with patch(
        "src.api_client.requests.get",
        side_effect=requests.exceptions.ConnectionError # Simulate a ConnectionError when requests.get is called
    ):
        with pytest.raises(RuntimeError, match="Connection error occurred while requesting"):
            client.get("/posts")