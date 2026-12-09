from src.api_client import fetch_posts


if __name__ == "__main__":
    posts = fetch_posts()

    print(f"Total posts retrieved: {len(posts)}")

    print("\nFirst post:")
    print(posts[0])