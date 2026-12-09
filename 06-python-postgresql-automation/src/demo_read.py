
from src.repository import get_post_by_external_id


if __name__ == "__main__":
    post = get_post_by_external_id(1001)

    if post:
        print("Post found:")
        print(post)
    else:
        print("Post not found.")
