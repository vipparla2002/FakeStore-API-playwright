from playwright.sync_api import APIRequestContext, APIResponse


class UsersAPI:
    def __init__(self, request: APIRequestContext):
        self.request = request

    def list(self, **params) -> APIResponse:
        return self.request.get("/users", params=params or None)

    def get(self, user_id: int) -> APIResponse:
        return self.request.get(f"/users/{user_id}")
