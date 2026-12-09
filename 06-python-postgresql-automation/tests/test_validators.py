from src.validators import validate_post


def test_valid_post():
    # This test checks if a valid post passes the validation.
    post = {
        "id": 1,
        "userId": 1,
        "title": "Valid title",
        "body": "Valid body"
    }

    assert validate_post(post) is True


def test_post_with_empty_title():
    # This test checks if a post with an empty title fails the validation.
    post = {
        "id": 2,
        "userId": 1,
        "title": "",
        "body": "Valid body"
    }

    assert validate_post(post) is False


def test_post_missing_id():
    # This test checks if a post missing the 'id' field fails the validation.
    post = {
        "userId": 1,
        "title": "Valid title",
        "body": "Valid body"
    }

    assert validate_post(post) is False

def test_post_with_invalid_id_type():
    # This test checks if a post with an invalid 'id' type (non-integer) fails the validation.
    post = {
        "id": "abc",
        "userId": 1,
        "title": "Valid title",
        "body": "Valid body"
    }

    assert validate_post(post) is False


def test_post_with_empty_body():
    # This test checks if a post with an empty body fails the validation.
    post = {
        "id": 3,
        "userId": 1,
        "title": "Valid title",
        "body": "   "
    }

    assert validate_post(post) is False