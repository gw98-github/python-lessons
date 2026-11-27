# J12 — Rate limiting on sensitive routes

**Outcome:** Brute-force hardening on `POST /auth/login` (and optional `POST /tokens`).

**Background:** Security rounds often mention **rate limits**, **lockouts**, or **sliding windows** — even an in-memory version shows the idea.

**Constraints:**

- Track attempts per **IP** or per **username** (pick one, document).
- Example rule: max **5** failed logins per minute → `429 Too Many Requests` with `Retry-After` header (seconds) or JSON hint.
- Successful login resets or does not increment failure counter (your policy — document).

**Storage:** In-memory counters with timestamps (no Redis required).

---

**Done when:** Sixth bad password in a window → `429`; good password after failures still works per your rules.

**Interview angle:** Why in-memory limiter fails with multiple app instances?