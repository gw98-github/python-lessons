import os
from dotenv import load_dotenv

load_dotenv()



def get_jwtsecret():
    jwt_secret = os.getenv("SECRET_JWT")

    if not jwt_secret:
        raise RuntimeError("SECRET_JWT is not configured")

    return jwt_secret