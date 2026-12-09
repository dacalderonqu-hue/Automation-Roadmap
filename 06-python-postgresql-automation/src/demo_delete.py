from src.repository import delete_post


if __name__ == "__main__":
    deleted = delete_post(999999)

    if deleted:
        print("Post deleted successfully.")
    else:
        print("Post not found. Nothing was deleted.")