
from src.repository import update_post, get_post_by_external_id


if __name__ == "__main__":
    updated = update_post(
        external_id=1001,
        title="Updated database record",
        body="This post was successfully updated using SQLAlchemy.",
    )

    if updated:
        print("Post updated successfully.")

        post = get_post_by_external_id(1001)
        print("Updated post:")
        print(post)
    else:
        print("Post not found. Nothing was updated.")
