# Extra interview challenges (reproduce yourself)

Same rules as tasks: **no solutions in this repo**. Each challenge is a spec you implement in `workspace/interview-challenges/<slug>/`.

## API / auth (backend)

| Slug | Summary |
|------|---------|
| `webhook-hmac` | `POST /webhooks` — verify `X-Signature: HMAC-SHA256(body, secret)`; reject if skew > 5 min |
| `api-key-service` | Issue API keys; `X-Api-Key` header; revoke list; keys are `secrets.token_urlsafe` |
| `otp-login` | `POST /otp/request` + `POST /otp/verify`; code 6 digits; TTL 5 min; max 3 attempts |
| `refresh-rotation` | Access + refresh tokens; refresh once → old refresh invalid (reuse detection → 401) |
| `idempotency-post` | `Idempotency-Key` header on `POST /payments`; replay same key → same response body |
| `session-cookie` | Login sets `HttpOnly` cookie (even if local HTTP); logout clears; CSRF note in KNOWLEDGE |

## Python + algorithms (stdlib only — no API required unless noted)

| Slug | Summary |
|------|---------|
| `lru-cache` | Class `LRUCache` — `get`/`put` O(1) average; optional: expose `GET /cache/{key}` |
| `sliding-window-ratelimit` | Class or function: `allow(key, limit, window_sec)` |
| `merge-intervals` | Function + tests by hand: merge overlapping intervals |
| `top-k-frequent` | From stream of words, return k most frequent (heap or Counter) |
| `parse-log-aggregate` | Read JSONL file; aggregate counts by status code |
| `decorator-retry` | Decorator: retry with exponential backoff on `requests` failures |
| `thread-safe-counter` | In-memory counter with `threading.Lock`; discuss GIL briefly |

## Patterns (small services)

| Slug | Summary |
|------|---------|
| `repository-pattern` | Same CRUD; swap in-memory dict vs SQLite without changing route handlers |
| `factory-notifications` | `NotificationSender` — email/sms implementations chosen by config |
| `unit-of-work` | Two in-memory repos commit together or roll back on error |

## After J07–J12

Pick **one API auth** + **one algorithm** + **one pattern** per week for interview depth.