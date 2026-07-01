from api.cart_api import CartAPI


def test_cart_full_crud_flow(api_client):

    cart = CartAPI(api_client)

    # CREATE
    create_payload = {
        "userId": 1,
        "date": "2024-01-01",
        "products": [
            {"productId": 1, "quantity": 2}
        ]
    }

    create_res = cart.create_cart(create_payload)
    assert create_res.status == 200

    cart_id = create_res.json().get("id")

    # GET
    get_res = cart.get_cart(cart_id)
    assert get_res.status == 200

    # UPDATE
    update_payload = {
        "userId": 1,
        "date": "2024-01-03",
        "products": [
            {"productId": 2, "quantity": 5}
        ]
    }

    update_res = cart.update_cart(cart_id, update_payload)
    assert update_res.status == 200

    # DELETE
    delete_res = cart.delete_cart(cart_id)
    assert delete_res.status == 200