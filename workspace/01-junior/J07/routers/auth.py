from fastapi import APIRouter, status, HTTPException, Header
from pydantic import BaseModel, Field, ConfigDict
from uuid import uuid4
from argon2 import PasswordHasher
from services.tokens import create_access_token
from storage.memory import tokens, users
from argon2.exceptions import VerifyMismatchError
from utils.get_env import get_jwtsecret
import jwt
import time

ph = PasswordHasher()

router = APIRouter(prefix="/auth", tags=["auth"])

jwt_ttl = 3600
jwt_secret = get_jwtsecret()

def find_user_by_username(username: str):
    needle = username.casefold()
    return next(
        (u for u in users.values() if u["username"].casefold() == needle),
        None,
    )

class User(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    username: str = Field(min_length=1)
    password: str = Field(min_length=8)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user_data: User):
    user_id = str(uuid4())

    duplicated_user = find_user_by_username(user_data.username)

    if duplicated_user is not None:
        raise HTTPException(
            status_code= 409,
            detail="Username is already used"
        )

    new_user = {
        "id": user_id,
        "username": user_data.username,
        "hashed_password": ph.hash(user_data.password),
    }

    users[user_id] = new_user
    return {"id": user_id, "username": user_data.username}

@router.post("/login")
def login_user(user_data: User):
    user = find_user_by_username(user_data.username)

    if user is None:
        raise HTTPException(
            status_code= 401,
            detail="Unauthorized"
        )

    try:
        ph.verify(user["hashed_password"], user_data.password)
    except VerifyMismatchError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized"
        )

    now = int(time.time())
    encoded = jwt.encode(
        {"sub": user["id"], "iat": now, "exp": now + jwt_ttl},
        jwt_secret,
        algorithm="HS256"
    )


    return {"access_token": encoded}



# @router.get("/me")
# def get_me(authorization: str = Header()):
#     if not authorization or not authorization.startswith("Bearer "):
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Unauthorized",
#         )

#     _, token_id = authorization.split(" ", 1)

#     user_token = next(
#         (token for token in tokens.values() if token["token_id"] == token_id),
#         None
#     )

#     if user_token is None:
#         raise HTTPException(
#             status_code= 401,
#             detail="Unauthorized"
#         )

#     user = next(
#         (user for user in users.values() if user["username"] == user_token["username"]),
#         None
#     )

#     if user is None:
#         raise HTTPException(
#             status_code= 401,
#             detail="Unauthorized"
#         )

#     return {"username": user["username"]}