# J07 — Token Verification Service (interview challenge)

**Outcome:** One FastAPI service: issue, verify, and revoke opaque access tokens with TTL — in memory.

**Background:** Token-based access is everywhere. This is a common **take-home / live coding** shape: no database, strict HTTP codes, predictable JSON, time-based expiry.

**Data storage:** In-memory `dict`. No database.

**Constraints:**

- Token IDs: `secrets.token_hex(16)` → **32-character hex** string.
- Timestamps: `time.time()` (UNIX float).
- Appropriate HTTP status codes as below.

---

## Endpoints

### `POST /tokens`

Create a new access token for a user.

**Request (JSON):**

- `username` (string, required) — non-empty after strip.
- `ttl_seconds` (integer, optional, default `3600`) — `>= 0`.

**Response:** `201 Created`

- `token_id`
- `username`
- `created_at`
- `expires_at` (`created_at + ttl_seconds`)

**Errors:** missing/empty `username` → `422`.

---

### `GET /tokens/{token_id}`

Verify whether a token is still active.

**Response:** `200 OK`

- `token_id`
- `username`
- `active` — `true` if not revoked and not expired; else `false`.
- `remaining_seconds` — seconds until expiry if active; else `0`.

**Errors:** unknown `token_id` → `404`.

---

### `DELETE /tokens/{token_id}`

Revoke a token.

**Response:** `200 OK`

- `token_id`
- `revoked` — always `true`.

**Errors:** unknown `token_id` → `404`.

---

**Done when:** You can demo create → verify active → wait or shorten TTL → verify inactive → revoke → verify inactive, with `curl`.

**Interview angle:** Opaque token vs JWT — when is this design enough?

**Workspace:** `workspace/interview-challenges/J07-tokens/` (or continue one app folder).