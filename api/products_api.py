from playwright.sync_api import APIRequestContext, APIResponse


class ProductsAPI:
    def __init__(self, request: APIRequestContext):
        self.request = request

    def list(self, **params) -> APIResponse:
        return self.request.get("/products", params=params or None)

    def get(self, product_id: int) -> APIResponse:
        return self.request.get(f"/products/{product_id}")

    def categories(self) -> APIResponse:
        return self.request.get("/products/categories")

    def in_category(self, category: str) -> APIResponse:
        return self.request.get(f"/products/category/{category}")
