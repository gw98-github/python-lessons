# J08 — Registration and login with password hashing

**Outcome:** Users register with username + password; passwords never stored in plain text; login returns a token or session id you design.

**Background:** Interviewers ask **hashing vs encryption**, **salt**, and **timing attacks**. Build the smallest API that shows you understand storage and verification.

**Data storage:** In-memory `dict` of users. No database required.

**Constraints:**

- Use a **standard password hashing library** (discover: `bcrypt`, `argon2`, or `passlib` — pick one, document choice in KNOWLEDGE.md).
- Never log or return the password.
- Duplicate `username` on register → `409`.
- Wrong password on login → `401` with a **generic** message (avoid user enumeration if you can).
- Successful login → `200` with `{ "access_token": "..." }` or `{ "token_id": "..." }` — your choice, document contract.

---

## Endpoints

### `POST /auth/register`

**Body:** `username` (non-empty string), `password` (string, min length 8 — you enforce).

**Response:** `201` with `username` and `id` (your user id format).

---

### `POST /auth/login`

**Body:** `username`, `password`.

**Response:** `200` with token field(s) you documented.

---

### `GET /auth/me` (optional bonus)

Requires valid token from login (header or query — you choose and document).

**Response:** `200` with `username` only (no hash).

**Errors:** `401` if missing/invalid token.

---

**Done when:** Inspect in-memory storage — only hashes present; `curl` register → login → `/auth/me`.

**Interview angle:** What happens if you store `sha256(password)` without a salt?