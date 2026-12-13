import pytest
from playwright.sync_api import expect

from utils.config import CATEGORIES
from utils.schema import assert_matches_schema


@pytest.mark.smoke
def test_list_products(products):
    response = products.list()

    expect(response).to_be_ok()
    items = response.json()
    assert len(items) == 20
    assert len({p["id"] for p in items}) == len(items), "product ids must be unique"
    for item in items:
        assert_matches_schema(item, "product")


@pytest.mark.parametrize("product_id", [1, 7, 20])
def test_get_product(products, product_id):
    response = products.get(product_id)

    expect(response).to_be_ok()
    body = response.json()
    assert_matches_schema(body, "product")
    assert body["id"] == product_id


def test_categories(products):
    response = products.categories()

    expect(response).to_be_ok()
    assert sorted(response.json()) == sorted(CATEGORIES)


@pytest.mark.parametrize("category", CATEGORIES)
def test_products_in_category(products, category):
    response = products.in_category(category)

    expect(response).to_be_ok()
    items = response.json()
    assert items, f"no products in {category!r}"
    assert {p["category"] for p in items} == {category}


@pytest.mark.parametrize("limit", [1, 5, 10])
def test_limit(products, limit):
    response = products.list(limit=limit)

    expect(response).to_be_ok()
    assert len(response.json()) == limit


@pytest.mark.parametrize(("order", "reverse"), [("asc", False), ("desc", True)])
def test_sort(products, order, reverse):
    ids = [p["id"] for p in products.list(sort=order).json()]

    assert ids == sorted(ids, reverse=reverse)


def test_unknown_category_is_empty(products):
    response = products.in_category("no-such-category")

    expect(response).to_be_ok()
    assert response.json() == []
