from src.repository import insert_posts


if __name__ == "__main__":
    test_posts = [
        {
            "id": 2001,
            "userId": 1,
            "title": "Valid test post",
            "body": "This record should be inserted."
        },
        {
            "id": 2002,
            "userId": 1,
            "title": "",
            "body": "This record should be rejected."
        }
    ]

    results = insert_posts(test_posts)

    print("Validation ingestion results:")
    print(f"Inserted: {results['inserted']}")
    print(f"Skipped: {results['skipped']}")
    print(f"Invalid: {results['invalid']}")