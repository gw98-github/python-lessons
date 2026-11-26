# J12 — Protecting routes

**Outcome:** Some routes require authentication; others stay public.

**Do:**

- Protect create/update/delete (or equivalent) on your main resource.
- Return `401` vs `403` consistently (define rule in KNOWLEDGE.md).
- Optional: refresh or logout if your token design allows — only if natural for your approach.

**Interview angle:** "Where do you validate the token — middleware, dependency, decorator?"

**Done when:** Anonymous call to protected route fails; valid token succeeds.