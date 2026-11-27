# J10 — JWT (or signed) access tokens

**Outcome:** Login issues a **signed** token; verification does not need a server-side token lookup for **validity** (signature + expiry), but you may still keep a revocation list as bonus.

**Background:** Many teams use JWT for stateless APIs. Interview questions: what's inside a JWT, what not to put in it, expiry, refresh.

**Constraints:**

- Use a **secret key** from environment variable (fail fast if missing).
- Access token payload at least: `sub` (username or user id), `exp`, `iat`.
- Verify on protected routes; reject expired or bad signature → `401`.
- Algorithm: discover (`HS256` common in exercises).

---

## Endpoints

### `POST /auth/login`

Same as J08 login, but response includes `access_token` (JWT string).

### Protected resource

Reuse one protected route from J09 (e.g. `GET /auth/me` or `GET /notes`).

---

**Optional bonus:**

- `POST /auth/refresh` with refresh token (separate secret or rotation).
- In-memory **blocklist** of `jti` or token id for logout.

---

**Done when:** Decode token at expiry boundary; show signature failure returns `401`.

**Interview angle:** Stateless JWT vs opaque token from J07 — trade-offs?