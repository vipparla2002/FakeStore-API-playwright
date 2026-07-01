from api.cart_api import CartAPI
from jsonschema import validate
from schemas.cart_schema import cart_schema


def test_cart_schema_validation(api_client):

    cart = CartAPI(api_client)

    response = cart.get_cart(1)

    assert response.status == 200

    body = response.json()

    validate(instance=body, schema=cart_schema)