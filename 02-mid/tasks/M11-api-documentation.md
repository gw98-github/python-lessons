# M11 — API documentation exposed from code

**Outcome:** Interactive or static API docs reachable in dev; describes auth and main resources.

**Do:**

- Document auth scheme on protected routes.
- Examples match real request bodies from M05.
- Hide or strip docs in production if you deem appropriate (policy in KNOWLEDGE.md).

**Interview angle:** "Who maintains the OpenAPI — codegen or hand?"

**Done when:** New teammate could try endpoints from docs alone.