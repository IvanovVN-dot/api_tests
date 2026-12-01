import pytest

from services.users.api import UserApi
from services.users.payloads import generate_user_payload


@pytest.fixture
def user_api():
    return UserApi()


@pytest.fixture
def user_data():
    return generate_user_payload()


@pytest.fixture
def tokens_to_delete(user_api):
    tokens = []
    yield tokens
    for token in tokens:
        user_api.delete_user(token)


@pytest.fixture
def created_user(user_api, user_data, tokens_to_delete):
    response = user_api.create_user(user_data)
    tokens_to_delete.append(response.json()["accessToken"])
    return user_data
