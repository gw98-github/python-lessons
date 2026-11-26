def get_user_key(users: dict,user_id: str):
    user_key = next(
        (key for key, u in users.items() if u["id"]==user_id),
        None
    )

    return user_key
