import pytest
from utils.assertions import assert_status, assert_json_content_type, assert_schema


@pytest.mark.smoke
def test_list_posts_returns_collection(api_client):
    response = api_client.get("/posts")
    assert_status(response, 200)
    assert_json_content_type(response)
    payload = response.json()
    assert isinstance(payload, list)
    assert len(payload) == 100


@pytest.mark.smoke
@pytest.mark.contract
def test_get_post_by_id_matches_contract(api_client, post_schema):
    response = api_client.get("/posts/1")
    assert_status(response, 200)
    assert_json_content_type(response)
    payload = response.json()
    assert_schema(payload, post_schema)
    assert payload["id"] == 1


@pytest.mark.regression
@pytest.mark.parametrize("post_id", [1, 2, 10, 100])
def test_known_post_ids_return_matching_id(api_client, post_id):
    response = api_client.get(f"/posts/{post_id}")
    assert_status(response, 200)
    assert response.json()["id"] == post_id


@pytest.mark.regression
@pytest.mark.contract
def test_create_post_returns_created_payload(api_client, post_schema):
    request_body = {"title": "Automation framework", "body": "API regression test", "userId": 7}
    response = api_client.post("/posts", json=request_body)
    assert_status(response, 201)
    payload = response.json()
    assert payload["title"] == request_body["title"]
    assert payload["body"] == request_body["body"]
    assert payload["userId"] == request_body["userId"]
    assert payload["id"] == 101
    assert_schema(payload, post_schema)


@pytest.mark.regression
def test_update_post_returns_updated_fields(api_client):
    request_body = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}
    response = api_client.put("/posts/1", json=request_body)
    assert_status(response, 200)
    payload = response.json()
    assert payload["id"] == 1
    assert payload["title"] == "Updated title"
    assert payload["body"] == "Updated body"


@pytest.mark.regression
def test_patch_post_changes_only_requested_field(api_client):
    response = api_client.patch("/posts/1", json={"title": "Patched title"})
    assert_status(response, 200)
    payload = response.json()
    assert payload["id"] == 1
    assert payload["title"] == "Patched title"


@pytest.mark.regression
def test_delete_post_returns_success(api_client):
    response = api_client.delete("/posts/1")
    assert_status(response, 200)
    assert response.json() == {}


@pytest.mark.regression
def test_unknown_route_returns_not_found(api_client):
    response = api_client.get("/not-a-real-resource")
    assert_status(response, 404)
