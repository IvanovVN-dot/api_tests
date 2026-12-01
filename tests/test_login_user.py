from services.users.models.model_user import ErrorResponse, LoginSuccessResponse


def test_login_success(user_api, created_user):
    payload = {"email": created_user["email"], "password": created_user["password"]}

    response = user_api.login_user(payload)

    assert response.status_code == 200
    body = LoginSuccessResponse.model_validate(response.json())
    assert body.success is True
    assert body.accessToken.startswith("Bearer ")
    assert body.user.email == created_user["email"]


def test_login_with_wrong_email_returns_error(user_api, created_user):
    payload = {"email": "wrong_" + created_user["email"], "password": created_user["password"]}

    response = user_api.login_user(payload)

    assert response.status_code == 401
    body = ErrorResponse.model_validate(response.json())
    assert body.success is False
    assert body.message == "email or password are incorrect"


def test_login_with_wrong_password_returns_error(user_api, created_user):
    payload = {"email": created_user["email"], "password": created_user["password"] + "_wrong"}

    response = user_api.login_user(payload)

    assert response.status_code == 401
    body = ErrorResponse.model_validate(response.json())
    assert body.success is False
    assert body.message == "email or password are incorrect"
