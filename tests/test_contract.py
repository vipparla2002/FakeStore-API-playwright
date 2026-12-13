import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

SNAPSHOTS = Path(__file__).resolve().parent.parent / "snapshots"


@pytest.mark.contract
def test_cart_1_matches_snapshot(carts):
    """Seed data other tests rely on. Any change, even one value, shows up as a diff."""
    expected = json.loads((SNAPSHOTS / "cart_1.json").read_text(encoding="utf-8"))
    response = carts.get(1)

    expect(response).to_be_ok()
    assert response.json() == expected


@pytest.mark.contract
@pytest.mark.parametrize(
    ("path", "content_type"),
    [("/products", "application/json"), ("/carts", "application/json"), ("/users", "application/json")],
)
def test_list_endpoints_return_json(api, path, content_type):
    response = api.get(path)

    expect(response).to_be_ok()
    assert response.headers["content-type"].startswith(content_type)
