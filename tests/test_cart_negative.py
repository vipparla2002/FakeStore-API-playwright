from api.cart_api import CartAPI


# -------------------------
# NEG-001: Invalid Cart ID GET
# -------------------------
def test_get_invalid_cart(api_client):

    cart = CartAPI(api_client)

    response = cart.get_cart(999999)

    assert response.status in [400, 404]


# -------------------------
# NEG-002: Create Cart with missing fields
# -------------------------
def test_create_cart_invalid_payload(api_client):

    cart = CartAPI(api_client)

    payload = {}  # invalid

    response = cart.create_cart(payload)

    assert response.status in [400, 422]


# -------------------------
# NEG-003: Update non-existing cart
# -------------------------
def test_update_invalid_cart(api_client):

    cart = CartAPI(api_client)

    payload = {
        "userId": 1,
        "date": "2024-01-01",
        "products": []
    }

    response = cart.update_cart(999999, payload)

    assert response.status in [400, 404]