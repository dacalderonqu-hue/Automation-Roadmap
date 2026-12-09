def validate_post(post: dict) -> bool:
    # Validate the structure and content of a post dictionary.
    required_fields = ["id", "userId", "title", "body"]

    for field in required_fields:
        if field not in post:
            return False

        if post[field] is None:
            return False

    # Validate id, userId, title, and body fields
    if not isinstance(post["id"], int):
        return False
    
    if not isinstance(post["userId"], int):
        return False

    if not isinstance(post["title"], str) or not post["title"].strip():
        return False

    if not isinstance(post["body"], str) or not post["body"].strip():
        return False

    return True