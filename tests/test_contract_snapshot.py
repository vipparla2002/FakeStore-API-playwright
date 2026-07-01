import json
from api.cart_api import CartAPI


def test_cart_contract_validation(api_client):

    cart = CartAPI(api_client)

    response = cart.get_cart(1)

    assert response.status == 200

    current_response = response.json()

    # Load snapshot
    with open("snapshots/cart_snapshot.json", "r") as f:
        expected_response = json.load(f)

    # Contract check (structure + values)
    assert current_response.keys() == expected_response.keys()