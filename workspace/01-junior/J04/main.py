from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException, Response, status
from uuid import uuid4
from schemas import UserCreate, UserUpdate

from utils.user_key import get_user_key

app = FastAPI()

users = {
    "1":{
        "id": "1",
        "name": "John",
        "last_name": "Nowak",
        "email": "abc@wp.pl"
    }
}


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: str):
    user_key = get_user_key(users, user_id)

    if user_key is None:
        raise HTTPException(
            status_code=404,
            detail="No user with this id was found"
        )

    return users[user_key]


@app.post("/users", status_code=status.HTTP_201_CREATED)
def post_user(user_data: UserCreate):
    existing_email = next(
        (user for user in users.values() if user["email"]==user_data.email),
        None
    )

    if existing_email:
        raise HTTPException(
            status_code=409,
            detail={
                "code": "EMAIL_ALREADY_EXISTS",
                "message": "User with this email already exists."
            }
    )

    user_id = str(uuid4())

    new_user = {
        "id": user_id,
        "name": user_data.name,
        "last_name": user_data.last_name,
        "email": user_data.email,
        "gender": user_data.gender,
    }

    users[user_id] = new_user

    return {"id": user_id}


@app.patch("/users/{user_id}")
def patch_user(user_id: str, user_data: UserUpdate):
    user_key = get_user_key(users, user_id)

    if user_key is None:
        raise HTTPException(
            status_code=404,
            detail="No user with this id was found"
        )

    new_user = {
        "id": user_id,
        "name": user_data.name,
        "last_name": user_data.last_name,
        "email": user_data.email,
        "gender": user_data.gender,
    }

    users[user_key].update(user_data)

    return {"id": user_id}

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: str):
    user_key = get_user_key(users, user_id)

    if user_key is None:
        raise HTTPException(
            status_code=404,
            detail="No user with this id was found"
        )

    del users[user_key]

    return Response(status_code = status.HTTP_204_NO_CONTENT)


@app.get("/error")
def trigger_not_found():
    raise HTTPException(
            status_code=404,
            detail="User not found"
        )





# if __name__ == "__main__":
    # data = read_json("./data/data.json")
    # print(data["menu"]["id"])