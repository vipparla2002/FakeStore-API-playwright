class AuthAPI:

    def __init__(self, client):
        self.client = client

    def login(self, username, password):

        payload = {
            "username": username,
            "password": password
        }

        response = self.client.post("/auth/login", data=payload)
        return response