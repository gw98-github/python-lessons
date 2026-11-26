# M13 — Async endpoints

**Outcome:** Same app serves at least one `async` route and one sync route; you articulate when the event loop helps or hurts.

**Do:**

- One I/O-bound handler uses async style appropriate to your framework.
- Call an external HTTP API or slow I/O without blocking the loop (discover client library).
- Note in KNOWLEDGE.md what still blocks (CPU work, ORM, etc.).

**Interview angle:** "When is async Python web stack a mistake?"

**Done when:** You can point to which routes are async and why.