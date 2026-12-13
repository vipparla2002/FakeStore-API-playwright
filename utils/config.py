"""Test data for fakestoreapi.com.

The login below is one of the public sample accounts listed in FakeStore's own /users data.
"""

USERNAME = "mor_2314"
PASSWORD = "83r5^_"

CATEGORIES = ["electronics", "jewelery", "men's clothing", "women's clothing"]

NEW_CART = {"userId": 1, "date": "2024-01-01", "products": [{"productId": 1, "quantity": 2}]}
UPDATED_CART = {"userId": 1, "date": "2024-01-03", "products": [{"productId": 2, "quantity": 5}]}

MISSING_ID = 999999
