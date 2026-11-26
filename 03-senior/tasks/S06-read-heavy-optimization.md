# S06 — Read-heavy optimization

**Outcome:** One slow list/report optimized with indexes + query plan reasoning.

**Do:**

- Seed enough rows to see slowness (script or loop).
- Add indexes; capture before/after timing in KNOWLEDGE.md.
- Explain one query plan (tool for your DB).

**Interview angle:** "Denormalize vs cache vs materialized view — what would you pick at 10x data?"

**Done when:** Measurable improvement or written proof index is unused/wrong.