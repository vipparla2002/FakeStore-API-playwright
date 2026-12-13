# FakeStore API tests: Playwright + pytest

[![API tests](https://github.com/vipparla2002/FakeStore-API-playwright/actions/workflows/api-tests.yml/badge.svg)](https://github.com/vipparla2002/FakeStore-API-playwright/actions/workflows/api-tests.yml)

**TL;DR:** A runnable API test suite for the public [FakeStore API](https://fakestoreapi.com), written in Python with Playwright's `APIRequestContext` and pytest. It covers auth, products, carts and users with JSON Schema checks and parametrized cases. It also documents 10 places where FakeStore behaves differently from what you'd expect, each as a strict `xfail`. CI runs when started by hand (Actions → API tests → Run workflow), and the HTML and JUnit reports are kept as build artifacts.

## What it shows

- **One HTTP client per run:** a session-scoped Playwright `APIRequestContext` built on pytest-playwright's fixtures, with `base_url` in `pytest.ini` (override it with `--base-url`). No browser is needed.
- **Real contract checks:** JSON Schemas in `schemas/` with required fields, types, ranges and `additionalProperties: false`. A failure lists every violation with its JSON path.
- **Data-driven tests:** `@pytest.mark.parametrize` over product, user and cart ids, categories, limits, sort orders and every way a login can fail.
- **Known quirks, as strict xfails:** behaviour that differs from the expectation is recorded, not hidden and not left red (see below). If FakeStore ever changes, the build turns red, so the suite never goes stale silently.
- **Fail fast:** a health check stops the run with one clear message if the API is down or blocks the runner, instead of 50 confusing failures.
- **CI:** runs only when started by hand from the Actions tab. The pass/fail table goes to the job summary, and HTML and JUnit reports are uploaded as artifacts.

## Coverage

The manual cases in [`test-cases/APItestCases.csv`](test-cases/APItestCases.csv) map to these tests:

| Manual case | Test |
|---|---|
| POS-001 Login returns a token | `test_auth.py::test_login_returns_token` (also checks the token's `user` claim) |
| POS-002 Create a cart | `test_carts.py::test_create_cart` |
| POS-003 Get a cart, check its schema | `test_carts.py::test_get_cart` (all 7 stored carts) |
| NEG-001 Invalid credentials | `test_auth.py::test_login_is_rejected` (wrong password, unknown user, missing password, empty body) |
| NEG-002 Invalid cart id | `test_carts.py::test_get_missing_cart_returns_empty_result` |
| NEG-003 Cart with missing fields | `test_known_quirks.py::test_create_cart_rejects_empty_payload` (xfail, see below) |
| E2E-001 Cart lifecycle | `test_carts.py::test_cart_lifecycle`, with the read-back steps in `test_known_quirks.py::test_created_cart_can_be_read_back` |

Beyond the manual cases, the suite covers:
- product listing, single items, categories, limits and sorting;
- users;
- carts by user and by date range;
- PUT, PATCH and DELETE echoes;
- a snapshot of seed cart 1;
- content-type checks.

That's 54 tests in about 35 seconds.

## Known FakeStore behaviours

FakeStore is a demo API, and some of its behaviour differs from the manual test cases or from common REST practice. Each difference below is a strict `xfail` with its reason in the report.

| Behaviour observed | Expected | Where the expectation comes from | Test |
|---|---|---|---|
| A missing cart, product or user, or PUT and DELETE on a missing cart, answers `200` with `null` or an empty body | `404 Not Found` | Common REST practice. For a GET on a missing cart, NEG-002 also accepts "an empty result", and `test_get_missing_cart_returns_empty_result` passes on that | `test_missing_resource_returns_404` (5 cases) |
| `POST /carts` with `{}` answers `201` with a new id | Rejected | NEG-003: "API should reject the request or return a validation error response." | `test_create_cart_rejects_empty_payload` |
| A created cart can't be read back (`GET` returns `null`) | Readable after create | E2E-001 step 3: "Retrieve the created cart using GET" | `test_created_cart_can_be_read_back` |
| `/products?sort=desc&limit=5` returns ids 5→1, while `/users?sort=desc&limit=3` returns 10→8 | The 5 highest ids | Consistency with `/users` (FakeStore's docs don't describe the two combined) | `test_products_sort_desc_with_limit_returns_highest_ids` |
| `GET /users/{id}` includes the password in plain text | Never returned | Common security practice | `test_user_payload_hides_password` |
| An invalid bearer token is accepted | `401` | Common practice for token auth (FakeStore doesn't claim to enforce it) | `test_invalid_token_is_rejected` |

The suite still sends a real token (`authed_api` fixture) to show the pattern a production client would use.

## Run it locally

```bash
git clone https://github.com/vipparla2002/FakeStore-API-playwright.git
cd FakeStore-API-playwright

python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

```bash
pytest                           # everything
pytest -m smoke                  # critical path only
pytest -m "not known_quirk"      # skip the documented quirks
pytest -k carts                  # tests matching a name
pytest --base-url http://localhost:3000   # point at another deployment
```

Results are written to `reports/report.html` and `reports/junit.xml`.

![pytest-html report](docs/report.png)

## Project layout

```text
.
├── .github/workflows/api-tests.yml   # CI: manual runs only; job summary and report artifacts
├── api/                              # thin wrappers: one method per endpoint, returning the response
│   ├── auth_api.py
│   ├── carts_api.py
│   ├── products_api.py
│   └── users_api.py
├── schemas/                          # JSON Schemas: cart, cart_write, product, user, login
├── snapshots/cart_1.json             # seed cart the contract test compares against
├── test-cases/APItestCases.csv       # manual test cases the automation is based on
├── tests/
│   ├── conftest.py                   # API client, health check, login token, wrappers
│   ├── test_auth.py
│   ├── test_products.py
│   ├── test_carts.py
│   ├── test_users.py
│   ├── test_contract.py
│   └── test_known_quirks.py
├── utils/
│   ├── config.py                     # test data and the public sample login
│   └── schema.py                     # assert_matches_schema helper
├── pytest.ini                        # base_url, markers, strict xfail, reports
└── requirements.txt
```

## Next steps

- A Postman collection run in CI against the same API.
- Contract tests against an OpenAPI description, if FakeStore publishes one.
- A small load test against a self-hosted copy (load-testing a free public API isn't fair to its owner).
