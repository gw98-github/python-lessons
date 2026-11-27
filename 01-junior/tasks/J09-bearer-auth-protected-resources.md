# J09 — Bearer auth on protected resources

**Outcome:** Some routes are public; others require `Authorization: Bearer <token>` using tokens from **J07 or J08**.

**Background:** **Authentication** (who are you?) vs **authorization** (what may you do?) — interviews separate these. This task is authentication at the boundary.

**Build on:** Reuse J07 token store **or** login tokens from J08 in the same app.

---

## Requirements

### Public

- `GET /health` — no auth.

### Protected

- `POST /notes` — create a note `{ "text": string }` for the authenticated user.
- `GET /notes` — list only **that user's** notes.
- `DELETE /notes/{note_id}` — only if note belongs to token user.

**Storage:** In-memory notes keyed by id; each note has `owner` (username or user id).

**Auth header:** `Authorization: Bearer <token_id>` (or JWT if you already use J10 early — stay consistent).

**Errors:**

- Missing/invalid/expired/revoked token → `401`.
- Valid token but note not owned → `403` (define rule in KNOWLEDGE.md).

---

**Done when:** User A cannot delete User B's note; anonymous `POST /notes` → `401`.

**Interview angle:** Where do you validate the token — middleware, dependency, decorator?