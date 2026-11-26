# S01 — Structured logging and request tracing

**Outcome:** Every request has a correlation id in logs; logs are JSON or key=value parseable.

**Do:**

- Generate or propagate `X-Request-ID`.
- Log at info: method, path, status, duration_ms, user id if any.
- Log at error: exception type, message, request id — no secrets.

**Interview angle:** "How do you debug a 500 in prod without shell on the box?"

**Done when:** Two concurrent requests' logs are separable by id in one grep.