from typing import Literal, Optional
from pydantic import BaseModel, field_validator

class UserCreate(BaseModel):
    name: str
    last_name: str
    email: str
    gender: Optional[Literal["male", "female"]] = None

    @field_validator("name", "last_name", "email")
    @classmethod
    def validate_not_empty(cls, value):
        if not value.strip():
            raise ValueError("Field cannot be empty")
        return value

    @field_validator("name", "last_name", "email", mode="before")
    @classmethod
    def validate_string_type(cls, value):
        if not isinstance(value, str):
            raise ValueError("Field must be a string")
        return value

class UserUpdate(BaseModel):
    name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    gender: Optional[Literal["male", "female"]] = None