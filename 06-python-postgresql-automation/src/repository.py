from sqlalchemy import text
from src.database import get_engine
from src.validators import validate_post
from src.logger import get_logger

logger = get_logger(__name__)

def insert_posts(posts: list[dict]) -> dict:
    engine = get_engine()

    query = text("""
        INSERT INTO posts (external_id, user_id, title, body)
        VALUES (:external_id, :user_id, :title, :body)
        ON CONFLICT (external_id) DO NOTHING
    """)

    inserted_count = 0
    skipped_count = 0
    invalid_count = 0

    logger.info("Starting insertion of %s posts.", len(posts))

    try:
        with engine.begin() as connection:
            for post in posts:

                if not validate_post(post):
                    invalid_count += 1
                    logger.warning(
                        "Rejected invalid post: %s",
                        post.get("id", "unknown")
                    )
                    continue

                result = connection.execute(
                    query,
                    {
                        "external_id": post["id"],
                        "user_id": post["userId"],
                        "title": post["title"],
                        "body": post["body"],
                    },
                )

                if result.rowcount > 0:
                    inserted_count += 1
                    logger.debug(
                        "Inserted post: %s",
                        post["id"]
                    )
                else:
                    skipped_count += 1
                    logger.debug(
                        "Skipped duplicate post: %s",
                        post["id"]
                    )

        logger.info(
            "Database insertion completed | Inserted: %s | Skipped: %s | Invalid: %s",
            inserted_count,
            skipped_count,
            invalid_count,
        )

        return {
            "inserted": inserted_count,
            "skipped": skipped_count,
            "invalid": invalid_count,
        }

    except Exception:
        logger.exception("Database insertion failed.")
        raise

    finally:
        engine.dispose()

def get_post_by_external_id(external_id: int) -> dict | None:
    '''Retrieves a post from the database by its external_id.'''
    engine = get_engine()

    query = text("""
        SELECT id, external_id, user_id, title, body, created_at
        FROM posts
        WHERE external_id = :external_id
    """)

    try:
        with engine.connect() as connection:
            result = connection.execute(
                query,
                {"external_id": external_id},
            )

            row = result.mappings().first()

            return dict(row) if row else None

    finally:
        engine.dispose()

def update_post(
    external_id: int,
    title: str,
    body: str,
) -> bool:
    '''Updates an existing post in the database. Returns True if the post was updated, False otherwise.'''
    engine = get_engine()

    query = text("""
        UPDATE posts
        SET title = :title,
            body = :body
        WHERE external_id = :external_id
    """)

    try:
        with engine.begin() as connection:
            result = connection.execute(
                query,
                {
                    "external_id": external_id,
                    "title": title,
                    "body": body,
                },
            )

            updated = result.rowcount > 0

        return updated

    finally:
        engine.dispose()

def delete_post(external_id: int) -> bool:
    '''Deletes a post from the database by its external_id. Returns True if the post was deleted, False otherwise.'''
    engine = get_engine()

    query = text("""
        DELETE FROM posts
        WHERE external_id = :external_id
    """)

    try:
        with engine.begin() as connection:
            result = connection.execute(
                query,
                {"external_id": external_id},
            )

            deleted = result.rowcount > 0

        return deleted

    finally:
        engine.dispose()
        