from src.api_client import fetch_posts
from src.repository import insert_posts
from src.logger import get_logger
from src.report_generator import generate_ingestion_report

logger = get_logger(__name__)


def main() -> None:
    logger.info("Starting API-to-PostgreSQL ingestion.")

    try:
        posts = fetch_posts()

        logger.info("Retrieved %s posts from API.", len(posts))

        results = insert_posts(posts)
        report_path = generate_ingestion_report(results,total_retrieved=len(posts))

        logger.info("Report saved at: %s", report_path)
        logger.info(
            "Ingestion results | Inserted: %s | Skipped: %s | Invalid: %s",
            results["inserted"],
            results["skipped"],
            results["invalid"],
        )

        logger.info("Ingestion completed successfully.")

    except Exception:
        logger.exception("Ingestion failed.")
        raise


if __name__ == "__main__":
    main()