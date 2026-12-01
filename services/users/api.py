import requests

from config.stages import BASE_URL
from services.users.endpoints import UserEndpoints


class UserApi:
    def create_user(self, payload):
        return requests.post(f"{BASE_URL}{UserEndpoints.REGISTER}", json=payload)

    def login_user(self, payload):
        return requests.post(f"{BASE_URL}{UserEndpoints.LOGIN}", json=payload)

    def delete_user(self, access_token):
        return requests.delete(
            f"{BASE_URL}{UserEndpoints.USER}",
            headers={"Authorization": access_token},
        )
