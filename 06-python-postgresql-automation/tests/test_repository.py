import pytest

from src.repository import (
    insert_posts,
    get_post_by_external_id,
    update_post,
    delete_post,
)


@pytest.fixture
def test_post():
    ''' This fixture provides a test post for database operations.'''
    return {
        "id": 9001,
        "userId": 1,
        "title": "Pytest database record",
        "body": "Testing PostgreSQL repository operations.",
    }


def test_insert_and_read_post(test_post):
    ''' This test checks if a post can be inserted into the database and then read back correctly.'''
    result = insert_posts([test_post])

    assert result["inserted"] == 1

    post = get_post_by_external_id(9001)

    assert post is not None
    assert post["title"] == "Pytest database record"

    delete_post(9001)


def test_update_post(test_post):
    ''' This test checks if a post can be updated in the database.'''
    insert_posts([test_post])

    updated = update_post(
        external_id=9001,
        title="Updated pytest record",
        body="Updated successfully.",
    )

    assert updated is True

    post = get_post_by_external_id(9001)

    assert post["title"] == "Updated pytest record"

    delete_post(9001)


def test_delete_post(test_post):
    ''' This test checks if a post can be deleted from the database.'''
    insert_posts([test_post])

    deleted = delete_post(9001)

    assert deleted is True
    assert get_post_by_external_id(9001) is None