# Senior capstone — Production-shaped slice

**Duration:** ~3–4 weeks.

**Story:** Extend mid capstone OR new domain into something you could **demo as "how I'd run it in prod"** for 15 minutes.

**Must include (from senior tasks):**

- S01 logging + request id everywhere
- S02 idempotent payment-like or invite-like action
- S03 rate limits
- S04–S05 second service + broker path for at least one event type
- S06 optimized read path with evidence
- S07 security checklist addressed
- S08 API v1/v2
- S09 health/ready + graceful shutdown
- S10 design doc refreshed to match what you built (honest drift section if needed)

**Nice:**

- Runbook.md: deploy, rollback, "DB migration failed", "queue backlog"

**Workspace:** `workspace/capstone/senior-production-slice/`.

**Interview:** Prepare 5 slides max (markdown slides ok) — problem, architecture, hardest trade-off, failure story, metrics you'd watch.