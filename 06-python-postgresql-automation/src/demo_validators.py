from src.validators import validate_post


valid_post = {
    "id": 101,
    "userId": 1,
    "title": "Valid post",
    "body": "This is a valid post body."
}

invalid_post = {
    "id": 102,
    "userId": 1,
    "title": "",
    "body": "This post has an empty title."
}


if __name__ == "__main__":
    print("Testing valid post:")
    print(validate_post(valid_post))

    print("\nTesting invalid post:")
    print(validate_post(invalid_post))