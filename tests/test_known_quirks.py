"""Behaviour that differs from what the test cases or common REST practice expect.

Each test states the expectation and is a strict xfail: it is reported, does not break the build,
and turns the build red if FakeStore ever changes, so the suite never silently goes stale.
"""

import pytest

from utils.config import MISSING_ID, NEW_CART, PASSWORD, USERNAME

pytestmark = pytest.mark.known_quirk


@pytest.mark.xfail(raises=AssertionError, reason="FakeStore answers 200 (null or an empty body) for ids that do not exist")
@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("GET", f"/carts/{MISSING_ID}"),
        ("GET", f"/products/{MISSING_ID}"),
        ("GET", f"/users/{MISSING_ID}"),
        ("PUT", f"/carts/{MISSING_ID}"),
        ("DELETE", f"/carts/{MISSING_ID}"),
    ],
)
def test_missing_resource_returns_404(authed_api, method, path):
    response = authed_api.fetch(path, method=method, data=NEW_CART if method == "PUT" else None)

    assert response.status == 404


@pytest.mark.xfail(raises=AssertionError, reason="FakeStore accepts an empty cart and answers 201 with a new id")
def test_create_cart_rejects_empty_payload(carts):
    """NEG-003: "API should reject the request or return a validation error response"."""
    response = carts.create({})

    assert response.status in (400, 422)


@pytest.mark.xfail(raises=AssertionError, reason="FakeStore does not store writes; the new cart cannot be read back")
def test_created_cart_can_be_read_back(carts):
    """E2E-001 step 3: retrieve the created cart."""
    cart_id = carts.create(NEW_CART).json()["id"]

    assert carts.get(cart_id).json() is not None


@pytest.mark.xfail(raises=AssertionError, reason="For products, limit is applied before sort, so desc+limit=5 gives ids 5..1")
def test_products_sort_desc_with_limit_returns_highest_ids(products):
    ids = [p["id"] for p in products.list(sort="desc", limit=5).json()]

    assert ids == [20, 19, 18, 17, 16]


@pytest.mark.xfail(raises=AssertionError, reason="FakeStore returns every user's password in plain text")
def test_user_payload_hides_password(users):
    assert "password" not in users.get(1).json()


@pytest.mark.xfail(raises=AssertionError, reason="The bearer token is not checked: an obviously invalid one is accepted")
def test_invalid_token_is_rejected(playwright, base_url):
    context = playwright.request.new_context(base_url=base_url, extra_http_headers={"Authorization": "Bearer not-a-token"})
    try:
        assert context.post("/carts", data=NEW_CART).status == 401
    finally:
        context.dispose()
