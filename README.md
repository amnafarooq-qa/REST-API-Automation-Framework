# REST API Automation Framework (Python + pytest + Requests)

A reusable REST API test framework demonstrating environment configuration, a session-based API client, retry policy, request/response logging, JSON Schema contract checks, reusable assertions, parametrized tests, and HTML reporting.

> **API under test:** [JSONPlaceholder](https://jsonplaceholder.typicode.com/), a public fake REST API for testing and prototyping. Its write endpoints simulate operations; they do not persist changes to the server. This is a deliberate test-target limitation, not a defect in this framework.

## Features

- Reusable `ApiClient` built on `requests.Session`
- Base URL and timeout configured with environment variables
- Retry handling for transient server errors and rate limits
- Shared response assertions and JSON Schema validation
- Positive, negative, CRUD-style and data-driven tests
- pytest markers for smoke, regression and contract tests
- HTML execution report and structured logging
- GitHub Actions workflow

## Layout

```text
03-rest-api-pytest-framework/
├── .github/workflows/ci.yml
├── clients/api_client.py
├── config/settings.py
├── schemas/post.schema.json
├── tests/conftest.py
├── tests/test_posts.py
├── tests/test_users.py
├── utils/assertions.py
├── utils/logger.py
├── .env.example
├── pytest.ini
└── requirements.txt
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Windows: Copy-Item .env.example .env
pytest
```

Python 3.10+ is recommended.

## Run tests

```bash
pytest -m smoke
pytest -m regression
pytest -m contract
pytest tests/test_posts.py -v
pytest -k "create or update"
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `API_BASE_URL` | `https://jsonplaceholder.typicode.com` | API host |
| `API_TIMEOUT_SECONDS` | `15` | Per-request timeout |
| `API_RETRIES` | `2` | Retry count for transient failures |

## Coverage

| Resource | Coverage |
|---|---|
| Posts | List, get by ID, create, update, patch, delete, missing route |
| Users | List and validate user contract fields |
| Contracts | JSON Schema validation for post payloads |
| Reliability | Timeout, retry adapter and useful failure messages |

## Important test-target note

JSONPlaceholder is intentionally a fake API. A successful POST/PUT/PATCH/DELETE response verifies request construction and response handling, but it does **not** prove that server-side data was persisted. The tests assert the documented simulated response behavior. For a production engagement, replace the base URL and adapt endpoint contracts to the client's API specification.

## Reports

The test run writes `reports/api-test-report.html`. Test logs are printed to the console. Reports are generated locally/inside CI and are not committed to the repository.

## License

MIT. See `LICENSE`.
