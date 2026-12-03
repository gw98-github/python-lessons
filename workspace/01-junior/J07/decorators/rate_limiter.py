from storage.memory import request_attempts
from fastapi import Request
from fastapi.responses import JSONResponse
import time
import inspect
from functools import wraps

def rate_limit(max_requests, window_seconds):

    def decorator(func):
        if inspect.iscoroutinefunction(func):
            @wraps(func)
            async def async_wrapper(*args, **kwargs):
                response = check_rate_limit(args, window_seconds, max_requests)

                if response is not None:
                    return response

                return await func(*args, **kwargs)
            wrapper = async_wrapper
        else:
            @wraps(func)
            def sync_wrapper(*args, **kwargs):
                response = check_rate_limit(args, window_seconds, max_requests)

                if response is not None:
                    return response

                return func(*args, **kwargs)
            wrapper = sync_wrapper

        return wrapper

    return decorator

def check_rate_limit(args, window_seconds, max_requests):
        request = next(
            (arg for arg in args if isinstance(arg, Request)),
            None
        )

        if request is None or request.client is None:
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
            if timestamp >= (now - window_seconds)
        ]

        if len(last_attempts) >= max_requests:
            return JSONResponse(
                status_code=429,
                content={"detail": "Too many requests"}
            )

        last_attempts.append(now)
        request_attempts[client_ip] = last_attempts