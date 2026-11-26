# S03 — Rate limiting and abuse handling

**Outcome:** Global and per-user (or per-IP) limits on sensitive routes; `429` with retry guidance.

**Do:**

- Login and one write endpoint limited differently.
- Sliding window or token bucket — name what you built.
- Optional: captcha hook as TODO comment only (no integration required).

**Interview angle:** "Distributed rate limiting — what breaks with in-memory only?"

**Done when:** Burst of requests triggers 429 with consistent JSON body.