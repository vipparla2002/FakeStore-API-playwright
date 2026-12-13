from datetime import date

import pytest
from playwright.sync_api import expect

from utils.config import MISSING_ID, NEW_CART, PASSWORD, UPDATED_CART, USERNAME
from utils.schema import assert_matches_schema


@pytest.mark.parametrize("cart_id", range(1, 8))
def test_get_cart(carts, cart_id):
    """POS-003, for every stored cart."""
    response = carts.get(cart_id)

    expect(response).to_be_ok()
    body = response.json()
    assert_matches_schema(body, "cart")
    assert body["id"] == cart_id


def test_carts_for_user(carts):
    response = carts.for_user(2)

    expect(response).to_be_ok()
    items = response.json()
    assert items
    assert {c["userId"] for c in items} == {2}


def test_carts_in_date_range(carts):
    start, end = date(2020, 1, 1), date(2020, 3, 1)
    response = carts.list(startdate=start.isoformat(), enddate=end.isoformat())

    expect(response).to_be_ok()
    dates = [date.fromisoformat(c["date"][:10]) for c in response.json()]
    assert dates
    assert all(start <= d <= end for d in dates), dates


def test_get_missing_cart_returns_empty_result(carts):
    """NEG-002: the test case accepts "an appropriate error response or empty result"."""
    response = carts.get(MISSING_ID)

    assert response.ok or response.status in (400, 404)
    if response.ok:
        assert response.json() is None


@pytest.mark.smoke
def test_create_cart(carts):
    """POS-002."""
    response = carts.create(NEW_CART)

    assert response.status == 201
    body = response.json()
    assert_matches_schema(body, "cart_write")
    assert body == {"id": body["id"], **NEW_CART}


def test_update_cart(carts):
    response = carts.update(1, UPDATED_CART)

    expect(response).to_be_ok()
    body = response.json()
    assert_matches_schema(body, "cart_write")
    assert body == {"id": 1, **UPDATED_CART}


def test_patch_cart_replaces_products(carts):
    change = {"products": [{"productId": 3, "quantity": 1}]}
    response = carts.patch(1, change)

    expect(response).to_be_ok()
    assert response.json() == {"id": 1, **change}


def test_delete_cart_returns_the_deleted_cart(carts):
    response = carts.delete(1)

    expect(response).to_be_ok()
    body = response.json()
    assert_matches_schema(body, "cart")
    assert body["id"] == 1


@pytest.mark.smoke
def test_cart_lifecycle(auth, carts):
    """E2E-001 as far as FakeStore allows: log in, create, update, delete.

    FakeStore does not store writes, so reading the new cart back (steps 3, 6 and 8 of the
    manual case) is covered in test_known_quirks.py.
    """
    login = auth.login(USERNAME, PASSWORD)
    assert login.status == 201

    created = carts.create(NEW_CART)
    assert created.status == 201
    cart_id = created.json()["id"]

    updated = carts.update(cart_id, UPDATED_CART)
    expect(updated).to_be_ok()
    assert updated.json() == {"id": cart_id, **UPDATED_CART}

    expect(carts.delete(cart_id)).to_be_ok()
