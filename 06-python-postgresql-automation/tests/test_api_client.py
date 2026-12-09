from unittest.mock import Mock, patch

from src.api_client import fetch_posts


@patch("src.api_client.requests.get")
def test_fetch_posts_success(mock_get):
    ''' This test checks if the fetch_posts function correctly retrieves posts from the API and handles the response as expected.'''
    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "userId": 1,
            "id": 1,
            "title": "Test post",
            "body": "Test body",
        }
    ]

    mock_get.return_value = mock_response

    posts = fetch_posts()

    mock_get.assert_called_once()

    mock_response.raise_for_status.assert_called_once()

    assert len(posts) == 1
    assert posts[0]["title"] == "Test post"


@patch("src.api_client.requests.get")
def test_fetch_posts_http_error(mock_get):
    ''' This test checks if the fetch_posts function correctly raises an exception when the API request fails.'''
    mock_response = Mock()

    mock_response.raise_for_status.side_effect = Exception(
        "HTTP error"
    )

    mock_get.return_value = mock_response

    try:
        fetch_posts()
        assert False, "Expected an exception"
    except Exception as error:
        assert str(error) == "HTTP error"