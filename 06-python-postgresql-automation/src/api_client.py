import requests

from src.logger import get_logger


API_URL = "https://jsonplaceholder.typicode.com/posts"

logger = get_logger(__name__)


def fetch_posts() -> list[dict]:
    logger.info("Sending GET request to %s", API_URL)

    try:
        response = requests.get(API_URL, timeout=15)

        response.raise_for_status()

        posts = response.json()

        logger.info(
            "Successfully retrieved %s posts.",
            len(posts)
        )

        return posts

    except requests.RequestException:
        logger.exception("API request failed.")
        raise