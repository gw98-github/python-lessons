# M05 — Schema validation library integration

**Outcome:** Request/response shapes defined with a validation library typical in modern Python APIs (discover — often paired with your framework).

**Do:**

- Replace hand validation from J05 for at least two endpoints.
- Separate "HTTP DTO" from "domain model" if your design needs it — explain choice in KNOWLEDGE.md.
- Invalid body → same error envelope as J10.

**Interview angle:** "Validation at the edge vs in the domain — duplication risk?"

**Done when:** OpenAPI or equivalent is generated or obviously derivable from schemas (note how).