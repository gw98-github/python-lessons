from fastapi import FastAPI
from routers import tokens, auth, notes


app = FastAPI()

@app.get('/health')
def get_health():
    return {"health": True}

app.include_router(tokens.router)
app.include_router(auth.router)
app.include_router(notes.router)