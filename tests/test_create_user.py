import pytest

from services.users.models.model_user import ErrorResponse, RegisterSuccessResponse


def test_create_user_success(user_api, user_data, tokens_to_delete):
    response = user_api.create_user(user_data)

    assert response.status_code == 200
    body = RegisterSuccessResponse.model_validate(response.json())
    tokens_to_delete.append(body.accessToken)
    assert body.success is True
    assert body.user.email == user_data["email"]
    assert body.user.name == user_data["name"]


def test_create_existing_user_returns_error(user_api, created_user):
    response = user_api.create_user(created_user)

    assert response.status_code == 403
    body = ErrorResponse.model_validate(response.json())
    assert body.success is False
    assert body.message == "User already exists"


@pytest.mark.parametrize("missing_field", ["email", "password", "name"])
def test_create_user_without_required_field_returns_error(user_api, user_data, missing_field):
    user_data.pop(missing_field)

    response = user_api.create_user(user_data)

    assert response.status_code == 403
    body = ErrorResponse.model_validate(response.json())
    assert body.success is False
    assert body.message == "Email, password and name are required fields"
