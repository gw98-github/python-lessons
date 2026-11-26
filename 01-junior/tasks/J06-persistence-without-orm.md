# J06 — Persistence without an ORM

**Outcome:** Resources survive server restart using a file or embedded store you choose (not an ORM).

**Do:**

- Implement create, read, update, delete for one resource type.
- Handle concurrent writes at least at "last write wins" level; note limitations in KNOWLEDGE.md.
- On startup, load existing data or create empty store.

**Interview angle:** "Trade-offs of JSON file vs SQLite for a small service?"

**Done when:** Restart server → data still there; delete works on disk/db.