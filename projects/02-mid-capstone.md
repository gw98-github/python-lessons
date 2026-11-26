# Mid capstone — Team workspace API

**Duration:** ~2–3 weeks part-time.

**Story:** Small B2B API: **organizations**, **members**, **projects** (or equivalent three-entity domain).

**Must have:**

- Layered architecture (M01).
- ORM + migrations (M02–M03).
- Paginated list with filters (M04).
- Validation library on inputs (M05).
- Parent/child relationships (M06).
- One transactional operation spanning tables (M07).
- Background job: e.g. nightly "stats rollup" or export (M08).
- Redis cache on one hot read (M09).
- File attach to project or member avatar (M10).
- OpenAPI/docs (M11).
- Docker compose: API + DB + Redis (+ worker if separate) (M12).

**Auth:** Organization-scoped — user A cannot read org B's data.

**Deliverable:** ARCHITECTURE.md you write yourself in the capstone folder (max 1 page): diagram ascii ok, components, data flow, trade-offs.

**Workspace:** `workspace/capstone/mid-workspace-api/`.