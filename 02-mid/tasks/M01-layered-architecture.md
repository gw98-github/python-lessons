# M01 — Layered architecture

**Outcome:** Same behavior as before, but code split so HTTP layer does not contain SQL and business rules are not duplicated in every route.

**Do:**

- Three layers minimum: HTTP handlers, application/service, data access.
- One use case end-to-end (e.g. "create task") traced through all layers on paper first, then in code.
- No layer skipping (handler calling raw SQL directly).

**Interview angle:** "Service layer vs fat controllers — where do you draw the line?"

**Done when:** You can delete the HTTP layer in your head and still describe what the service does.