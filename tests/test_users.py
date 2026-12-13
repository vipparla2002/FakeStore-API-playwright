import pytest
from playwright.sync_api import expect

from utils.schema import assert_matches_schema


def test_list_users(users):
    response = users.list()

    expect(response).to_be_ok()
    items = response.json()
    assert len(items) == 10
    for item in items:
        assert_matches_schema(item, "user")


@pytest.mark.parametrize("user_id", [1, 5, 10])
def test_get_user(users, user_id):
    response = users.get(user_id)

    expect(response).to_be_ok()
    body = response.json()
    assert_matches_schema(body, "user")
    assert body["id"] == user_id


def test_users_sorted_descending_with_limit(users):
    ids = [u["id"] for u in users.list(sort="desc", limit=3).json()]

    assert ids == [10, 9, 8]
