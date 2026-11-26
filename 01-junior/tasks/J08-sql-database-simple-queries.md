# J08 — SQL database + simple queries

**Outcome:** Same or new small API persists in a real SQL database (PostgreSQL or SQLite — your choice).

**Do:**

- Create schema with at least one table matching your resource.
- Use parameterized queries (no string concatenation for user input).
- Implement list with a simple filter (e.g. by status or name prefix).

**Interview angle:** "SQL injection — how does Python code stay safe?"

**Done when:** Filter returns correct subset; explain your connection lifecycle (open/close/pool if any).