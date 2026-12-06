"""Reusable assertions with compact, actionable failure messages."""
from jsonschema import validate as validate_schema
from jsonschema.exceptions import ValidationError
import requests


def assert_status(response: requests.Response, expected: int) -> None:
    assert response.status_code == expected, (
        f"Expected HTTP {expected}, got {response.status_code}. "
        f"Response body: {response.text[:1000]}"
    )


def assert_json_content_type(response: requests.Response) -> None:
    content_type = response.headers.get("Content-Type", "")
    assert "application/json" in content_type.lower(), (
        f"Expected JSON content type, got: {content_type!r}"
    )


def assert_schema(payload: dict, schema: dict) -> None:
    try:
        validate_schema(instance=payload, schema=schema)
    except ValidationError as exc:
        raise AssertionError(f"JSON Schema validation failed: {exc.message}") from exc
