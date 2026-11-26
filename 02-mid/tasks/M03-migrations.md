# M03 — Migrations

**Outcome:** Schema changes are versioned; you can upgrade an existing database without dropping it.

**Do:**

- Add a migration tool common in Python backends (discover yourself).
- Create initial migration from models, then a second migration that adds a non-null column with a sensible default strategy.
- Document upgrade command in KNOWLEDGE.md.

**Interview angle:** "What happens if two developers create conflicting migrations?"

**Done when:** Old data survives second migration; fresh install works too.