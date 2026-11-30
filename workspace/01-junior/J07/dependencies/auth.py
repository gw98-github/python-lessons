from fastapi import Header, HTTPException
import time
from storage.memory import tokens, users
from typing import Optional, NoReturn

def raise_unauthorized() -> NoReturn:
     raise HTTPException(status_code=401, detail="Unauthorized")

def get_current_user(authorization: Optional[str] = Header(default=None)):
    if authorization is None:
       raise_unauthorized()

    parts = authorization.split()
    if len(parts)!= 2 or parts[0] != "Bearer":
        raise_unauthorized()

    header_token = parts[1]
    token = tokens.get(header_token)

    if token is None or token["revoked"] or token["expires_at"] < time.time():
        raise_unauthorized()

    user_id = token.get("user_id")
    if user_id is None:
        user = next(
            (u for u in users.values() if u["username"] == token.get("username")),
            None,
        )
        if user is None:
            raise_unauthorized()
        user_id = user["id"]
    elif users.get(user_id) is None:
        raise_unauthorized()

    return user_id