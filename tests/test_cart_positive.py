from api.cart_api import CartAPI


# -------------------------
# POS-001: Create Cart
# -------------------------
def test_create_cart(api_client):

    cart = CartAPI(api_client)

    payload = {
        "userId": 1,
        "date": "2024-01-01",
        "products": [
            {"productId": 1, "quantity": 2}
        ]
    }

    response = cart.create_cart(payload)

    assert response.status == 200

    body = response.json()
    assert "id" in body


# -------------------------
# POS-002: Get Cart
# -------------------------
def test_get_cart(api_client):

    cart = CartAPI(api_client)

    response = cart.get_cart(1)

    assert response.status == 200

    body = response.json()
    assert "id" in body


# -------------------------
# POS-003: Update Cart
# -------------------------
def test_update_cart(api_client):

    cart = CartAPI(api_client)

    payload = {
        "userId": 1,
        "date": "2024-01-02",
        "products": [
            {"productId": 2, "quantity": 3}
        ]
    }

    response = cart.update_cart(1, payload)

    assert response.status == 200

    body = response.json()
    assert body["userId"] == 1