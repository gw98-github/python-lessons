# J10 — Errors and API error shape

**Outcome:** One global pattern for errors: validation, not found, conflict, unauthorized (even if auth comes later).

**Do:**

- Map exceptions or error types in your code to HTTP status + JSON body.
- Log server-side details; client sees safe messages in production mode (from J09).
- Trigger each error type on purpose and capture example responses in KNOWLEDGE.md (paste JSON).

**Interview angle:** "Difference between 400, 422, and 409 with examples."

**Done when:** All handlers use the pattern; no raw tracebacks to client in prod mode.