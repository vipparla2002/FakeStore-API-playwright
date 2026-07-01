from api.cart_api import CartAPI
from jsonschema import validate
from schemas.cart_schema import cart_schema


product_ids = [1, 2, 3]


def test_get_cart_for_multiple_ids(api_client):

    cart = CartAPI(api_client)

    for product_id in product_ids:

        response = cart.get_cart(product_id)

        assert response.status == 200

        body = response.json()

        # schema validation reused
        validate(instance=body, schema=cart_schema)