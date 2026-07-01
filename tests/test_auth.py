from api.auth_api import AuthAPI


def test_valid_login(api_client):

    auth = AuthAPI(api_client)

    response = auth.login("mor_2314", "83r5^_")

    assert response.status == 200

    body = response.json()

    assert "token" in body