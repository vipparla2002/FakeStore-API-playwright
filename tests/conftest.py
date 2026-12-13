from collections.abc import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Error, Playwright

from api.auth_api import AuthAPI
from api.carts_api import CartsAPI
from api.products_api import ProductsAPI
from api.users_api import UsersAPI
from utils.config import PASSWORD, USERNAME

JSON_HEADERS = {"Accept": "application/json"}


def _new_context(playwright: Playwright, base_url: str, headers: dict[str, str]) -> APIRequestContext:
    return playwright.request.new_context(base_url=base_url, extra_http_headers=headers, timeout=15_000)


@pytest.fixture(scope="session")
def api(playwright: Playwright, base_url: str) -> Iterator[APIRequestContext]:
    """One HTTP client for the whole run. base_url comes from pytest.ini (override with --base-url)."""
    context = _new_context(playwright, base_url, JSON_HEADERS)
    # Fail the run once, clearly, instead of every test failing when the API is down or blocks the runner.
    try:
        health = context.get("/products/1")
    except Error as exc:
        pytest.exit(f"FakeStore API unreachable at {base_url}: {str(exc).splitlines()[0]}", returncode=3)
    if not health.ok:
        pytest.exit(f"FakeStore API unhealthy at {base_url}: HTTP {health.status} {health.status_text}", returncode=3)
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def auth_token(api: APIRequestContext) -> str:
    response = AuthAPI(api).login(USERNAME, PASSWORD)
    assert response.status == 201, f"Login for the test account failed: HTTP {response.status} {response.text()}"
    return response.json()["token"]


@pytest.fixture(scope="session")
def authed_api(playwright: Playwright, base_url: str, api, auth_token: str) -> Iterator[APIRequestContext]:
    """Sends the bearer token the way a real client would. FakeStore does not enforce it (see README)."""
    context = _new_context(playwright, base_url, {**JSON_HEADERS, "Authorization": f"Bearer {auth_token}"})
    yield context
    context.dispose()


@pytest.fixture
def auth(api) -> AuthAPI:
    return AuthAPI(api)


@pytest.fixture
def products(api) -> ProductsAPI:
    return ProductsAPI(api)


@pytest.fixture
def users(api) -> UsersAPI:
    return UsersAPI(api)


@pytest.fixture
def carts(authed_api) -> CartsAPI:
    return CartsAPI(authed_api)


def pytest_html_report_title(report):
    report.title = "FakeStore API tests (Playwright + pytest)"
