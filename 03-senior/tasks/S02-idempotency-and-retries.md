# S02 — Idempotency and safe retries

**Outcome:** One mutating endpoint accepts idempotency key; duplicate requests do not double the effect.

**Do:**

- Client sends idempotency header; server stores outcome for TTL window.
- Return same response body and status on replay.
- Document interaction with transactions (M07).

**Interview angle:** "POST retries from mobile clients — your strategy?"

**Done when:** Demo double submit with same key → one row / one side effect.