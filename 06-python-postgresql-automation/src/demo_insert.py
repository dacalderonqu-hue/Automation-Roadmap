
from src.repository import insert_post


if __name__ == "__main__":
    insert_post(
        external_id=1001,
        user_id=1,
        title="My first database record",
        body="Successfully inserted using SQLAlchemy and PostgreSQL.",
    )
