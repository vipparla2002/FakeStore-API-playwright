import base64
import json

import pytest

from utils.config import PASSWORD, USERNAME
from utils.schema import assert_matches_schema


def _jwt_claims(token: str) -> dict:
    payload = token.split(".")[1]
    return json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))


@pytest.mark.smoke
def test_login_returns_token(auth):
    """POS-001."""
    response = auth.login(USERNAME, PASSWORD)

    assert response.status == 201
    body = response.json()
    assert_matches_schema(body, "login")
    assert _jwt_claims(body["token"])["user"] == USERNAME


@pytest.mark.parametrize(
    ("username", "password", "status", "message"),
    [
        pytest.param(USERNAME, "wrong-password", 401, "username or password is incorrect", id="wrong-password"),
        pytest.param("no_such_user", PASSWORD, 401, "username or password is incorrect", id="unknown-user"),
        pytest.param(USERNAME, None, 400, "username and password are not provided in JSON format", id="missing-password"),
        pytest.param(None, None, 400, "username and password are not provided in JSON format", id="empty-body"),
    ],
)
def test_login_is_rejected(auth, username, password, status, message):
    """NEG-001, plus the other ways a login can fail."""
    response = auth.login(username, password)

    assert response.status == status
    assert response.text() == message
