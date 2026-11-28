import time, secrets

def create_access_token(username: str, ttl_seconds: int = 3600):
    current_time = time.time()

    token_id = secrets.token_hex(16)

    new_token = {
        "token_id": token_id,
        "username": username,
        "created_at": current_time,
        "expires_at": current_time + ttl_seconds,
        "revoked": False,
    }
    return new_token