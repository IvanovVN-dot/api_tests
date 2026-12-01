import uuid


def generate_user_payload():
    suffix = uuid.uuid4().hex[:10]
    return {
        "email": f"test_{suffix}@example.com",
        "password": f"Pwd_{suffix}",
        "name": f"user_{suffix}",
    }