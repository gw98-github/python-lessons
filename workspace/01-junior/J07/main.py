from fastapi import FastAPI
from routers import tokens, auth, notes
from middlewares.rate_limiter import basic_rate_limiter


app = FastAPI()

app.middleware("http")(basic_rate_limiter)

@app.get('/health')
def get_health():
    return {"health": True}

app.include_router(tokens.router)
app.include_router(auth.router)
app.include_router(notes.router)