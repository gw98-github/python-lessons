from fastapi import HTTPException

def get_user_index(data, user_id: int):
    user_index = next(
        (index for (index, user) in enumerate(data["users"]) if user["id"]==user_id),
        None
    )

    if user_index is None:
        raise HTTPException(status_code=404, detail="User not found.")

    return user_index
