import pytest
from utils.assertions import assert_status, assert_json_content_type


@pytest.mark.smoke
def test_users_endpoint_returns_user_collection(api_client):
    response = api_client.get("/users")
    assert_status(response, 200)
    assert_json_content_type(response)
    users = response.json()
    assert len(users) == 10
    assert all({"id", "name", "username", "email"}.issubset(user) for user in users)


@pytest.mark.regression
@pytest.mark.parametrize("user_id", [1, 5, 10])
def test_user_details_include_contact_information(api_client, user_id):
    response = api_client.get(f"/users/{user_id}")
    assert_status(response, 200)
    user = response.json()
    assert user["id"] == user_id
    assert "@" in user["email"]
    assert user["address"]["city"]
