from fastapi import Header, HTTPException
import time
from storage.memory import users
from typing import Optional, NoReturn
import jwt
from utils.get_env import get_jwtsecret

def raise_unauthorized() -> NoReturn:
     raise HTTPException(status_code=401, detail="Unauthorized")

def get_current_user(authorization: Optional[str] = Header(default=None)):
    if authorization is None:
       raise_unauthorized()

    parts = authorization.split()
    if len(parts)!= 2 or parts[0] != "Bearer":
        raise_unauthorized()

    header_token = parts[1]
    # token = tokens.get(header_token)

    try:
        token = jwt.decode(
            header_token,
            get_jwtsecret(),
            algorithms=["HS256"],
            options={"require": ["exp", "sub", "iat"]}
        )
    except jwt.InvalidTokenError:
        raise_unauthorized()


    user_id = token.get("sub")
    if user_id is None:
        raise_unauthorized()

    user = users.get(user_id)
    if user is None:
        raise_unauthorized()

    user_id = user["id"]

    return user_id