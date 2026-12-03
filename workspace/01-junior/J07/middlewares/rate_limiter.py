from storage.memory import request_attempts
from fastapi import Request
from fastapi.responses import JSONResponse
import time

basic_rate_limit = 100
time_limit = 60

async def basic_rate_limiter(request: Request, call_next):
    if request.client is None:
        return JSONResponse(
            status_code=400,
            content={"detail": "Unable to identify client"}
        )

    now = time.time()
    client_ip = request.client.host
    clients_attempts = request_attempts.get(client_ip) or []
    # last_attempts = list(filter(lambda x: x >= (now - time_limit), clients_attempts))
    last_attempts = [
        timestamp for timestamp in clients_attempts
        if timestamp >= (now - time_limit)
    ]

    if len(last_attempts) >= basic_rate_limit:
        return JSONResponse(
            status_code=429,
            content={"detail": "Too many requests"}
        )

    last_attempts.append(now)
    request_attempts[client_ip] = last_attempts
    response = await call_next(request)
    return response