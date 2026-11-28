from fastapi import APIRouter, status, HTTPException
import time
from pydantic import BaseModel, Field, field_validator
from services.tokens import create_access_token
from storage.memory import tokens

router = APIRouter()

class CreateToken(BaseModel):
    username: str
    ttl_seconds: int = Field(default=3600, ge=0)

    @field_validator("username")
    @classmethod
    def validate_username(cls,value):
        if not value.strip():
            raise ValueError("Username is empty")
        return value


@router.post("/tokens", status_code = status.HTTP_201_CREATED)
def post_token(token_data: CreateToken):
    new_token = create_access_token(token_data.username, token_data.ttl_seconds)

    tokens[new_token["token_id"]] = new_token
    return new_token


@router.get("/tokens/{token_id}")
def get_token(token_id):
    token = tokens.get(token_id)

    if token is None:
        raise HTTPException(
            status_code= 404,
            detail="Token not found"
        )

    now = time.time()
    is_active = now < token["expires_at"] and not token["revoked"]
    remaining_seconds = int(token["expires_at"] - now) if is_active else 0

    result = {
        "token_id": token_id,
        "username": token["username"],
        "active": is_active,
        "remaining_seconds": remaining_seconds,
        "revoked": token["revoked"]
    }

    return result

@router.delete("/tokens/{token_id}")
def delete_token(token_id):
    token = tokens.get(token_id)

    if token is None:
        raise HTTPException(
            status_code= 404,
            detail="Token not found"
        )

    token.update({"revoked": True})

    return {
        "token_id": token_id,
        "revoked": True,
    }


@router.get("/tokens")
def get_tokens():
    return tokens