# M02 — ORM and models

**Outcome:** Database tables represented as model classes; CRUD goes through the ORM.

**Do:**

- Replace hand-written SQL from junior level for at least two entities (e.g. user + task).
- Express one uniqueness constraint in the schema.
- List query uses ORM filtering, not raw strings.

**Interview angle:** "When would you still use raw SQL with an ORM?"

**Done when:** Schema matches models; one intentional constraint violation returns your API error shape.