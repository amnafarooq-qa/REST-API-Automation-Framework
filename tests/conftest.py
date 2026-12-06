from pathlib import Path
import json
import pytest
from clients.api_client import ApiClient


@pytest.fixture
def api_client():
    with ApiClient() as client:
        yield client


@pytest.fixture(scope="session")
def post_schema():
    schema_path = Path(__file__).parents[1] / "schemas" / "post.schema.json"
    return json.loads(schema_path.read_text(encoding="utf-8"))
