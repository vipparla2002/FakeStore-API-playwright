from playwright.sync_api import APIRequestContext, APIResponse


class AuthAPI:
    def __init__(self, request: APIRequestContext):
        self.request = request

    def login(self, username: str | None = None, password: str | None = None) -> APIResponse:
        body = {k: v for k, v in {"username": username, "password": password}.items() if v is not None}
        return self.request.post("/auth/login", data=body)
