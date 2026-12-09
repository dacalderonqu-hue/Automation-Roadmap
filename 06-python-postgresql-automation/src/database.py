
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine, URL


# Load environment variables from the project .env file.
load_dotenv(override=True)


def get_database_url() -> URL:
    password = os.getenv("POSTGRES_PASSWORD")

    if not password:
        raise ValueError("POSTGRES_PASSWORD is not configured")

    return URL.create(
        drivername="postgresql+psycopg",
        username="automation_user",
        password=password,
        host="127.0.0.1",
        port=5433,
        database="automation_db",
    )


def get_engine() -> Engine:
    return create_engine(
        get_database_url(),
        pool_pre_ping=True,
        echo=False,
    )


def test_connection() -> None:
    engine = get_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database(), current_user")
            )

            database, user = result.fetchone()

            print(f"Connected to database: {database}")
            print(f"Connected as user: {user}")

    finally:
        engine.dispose()


if __name__ == "__main__":
    test_connection()
