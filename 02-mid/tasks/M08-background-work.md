# M08 — Background work

**Outcome:** HTTP returns quickly while slow work runs elsewhere (queue, worker process, or framework background tasks — pick one real approach).

**Do:**

- Trigger job from API (e.g. send email, generate export, fake 5-second job).
- Persist job status queryable by id (`pending`, `done`, `failed`).
- Worker can run as second process you start manually.

**Interview angle:** "At-least-once delivery — what duplicates can happen?"

**Done when:** Client can poll job status until terminal state.