from playwright.sync_api import sync_playwright
from utils.config import BASE_URL


class APIClient:

    def __init__(self):
        self.playwright = sync_playwright().start()
        self.request_context = self.playwright.request.new_context(
            base_url=BASE_URL
        )

    def get(self, endpoint):
        return self.request_context.get(endpoint)

    def post(self, endpoint, data=None):
        return self.request_context.post(endpoint, data=data)

    def put(self, endpoint, data=None):
        return self.request_context.put(endpoint, data=data)

    def delete(self, endpoint):
        return self.request_context.delete(endpoint)

    def close(self):
        self.request_context.dispose()
        self.playwright.stop()