# M06 — Relationships and joins

**Outcome:** Two related entities (e.g. user owns many tasks); APIs can fetch related data without N+1 in the naive worst case.

**Do:**

- Foreign key in database.
- Endpoint that returns parent with children OR children with parent id — pick useful shape for clients.
- Measure or reason about query count for list of 20 parents (note in KNOWLEDGE.md).

**Interview angle:** "What is N+1 and how did you avoid or accept it here?"

**Done when:** Relationship rules enforced (cannot attach task to missing user).