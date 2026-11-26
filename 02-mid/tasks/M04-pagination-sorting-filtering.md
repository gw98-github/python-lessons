# M04 — Pagination, sorting, filtering

**Outcome:** List endpoint supports `limit`, `offset` or cursor (pick one), sort field whitelist, and at least two filters.

**Do:**

- Reject unknown sort fields.
- Return metadata: total count or `has_more` (your choice — document contract).
- Avoid loading entire table into memory for pagination.

**Interview angle:** "Offset vs cursor pagination — when which?"

**Done when:** Contract written in KNOWLEDGE.md matches behavior for edge cases (empty page, last page).