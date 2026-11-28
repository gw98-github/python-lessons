from fastapi import FastAPI
from routers import tokens, auth

app = FastAPI()

app.include_router(tokens.router)
app.include_router(auth.router)