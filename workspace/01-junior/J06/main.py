from fastapi import FastAPI, status
from utils.json_reader import read_json, write_to_json
from pydantic import BaseModel

from utils.get_user import get_user_index
from uuid import uuid4



app = FastAPI()

file_path = "./data/data.json"

class UpdateUser(BaseModel):
    name: str

class NewUser(BaseModel):
    name: str


@app.get("/users")
def get_users():
    data = read_json(file_path)
    return data["users"]

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id:str):
    data = read_json(file_path)

    user_index = get_user_index(data, user_id)

    data["users"].pop(user_index)
    write_to_json(file_path, data)

    return data["users"]


@app.patch("/users/{user_id}")
def update_user(user_id:str, new_user: UpdateUser):
    data = read_json(file_path)

    user_index = get_user_index(data, user_id)

    data["users"][user_index].update(new_user)
    write_to_json(file_path, data)

    return data["users"][user_index]


@app.post("/users", status_code=status.HTTP_201_CREATED)
def post_user(new_user_data: NewUser):
    data = read_json(file_path)

    new_index = str(uuid4())
    new_user = {
        "id": new_index,
        "name": new_user_data.name,
    }
    data["users"].append(new_user)
    write_to_json(file_path, data)

    return data["users"]