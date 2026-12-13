from playwright.sync_api import APIRequestContext, APIResponse


class CartsAPI:
    def __init__(self, request: APIRequestContext):
        self.request = request

    def list(self, **params) -> APIResponse:
        return self.request.get("/carts", params=params or None)

    def get(self, cart_id: int) -> APIResponse:
        return self.request.get(f"/carts/{cart_id}")

    def for_user(self, user_id: int) -> APIResponse:
        return self.request.get(f"/carts/user/{user_id}")

    def create(self, payload: dict) -> APIResponse:
        return self.request.post("/carts", data=payload)

    def update(self, cart_id: int, payload: dict) -> APIResponse:
        return self.request.put(f"/carts/{cart_id}", data=payload)

    def patch(self, cart_id: int, payload: dict) -> APIResponse:
        return self.request.patch(f"/carts/{cart_id}", data=payload)

    def delete(self, cart_id: int) -> APIResponse:
        return self.request.delete(f"/carts/{cart_id}")
