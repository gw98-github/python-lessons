# J04 — Routing and status codes

**Outcome:** Same app exposes at least four routes with **correct** HTTP status codes, including at least one `404` and one `201`.

**Do:**

- `GET` something that exists → `200`.
- `GET` something that does not → `404` with a JSON error body.
- `POST` that creates a resource → `201` and a body with an identifier you invent.
- `DELETE` that removes something → `204` or `404` depending on existence (pick one rule and stay consistent).

**Interview angle:** When is `404` vs `400` vs `422`? Write your rule in KNOWLEDGE.md.

**Done when:** You can demo all four with curl and explain each status code choice.