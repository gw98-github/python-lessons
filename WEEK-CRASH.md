# One-week crash (full days)

**Profile:** 8+ years dev, Node + frontend, **&lt; 7 days**, can study **~10–12 h/day**.

**Goal:** Not “finished curriculum” — **one demoable API** + **oral interview readiness** for Python backend **junior → lower-mid** roles (some mid topics touched).

**One codebase:** Build everything in  
`workspace/crash-week/main-api/`  
(and a second tiny folder only on Day 7 if you attempt S04-lite — optional).

---

## What you will skip (do after the week)

Mark as `[—]` deferred in `PROGRESS.md` with note “post-week”:

| IDs | Why defer |
|-----|-----------|
| J06 | File/JSON persistence — you go **straight to SQL** (J08) |
| M08, M09, M10 | Jobs, Redis, uploads — rarely live-coded in 45 min |
| M13 | Async deep dive — **know trade-offs verbally** |
| S02–S09 | Hands-on senior — **read tasks**, implement only if Day 7 has spare time |
| All three full capstones | Replace with **single “interview API”** below |

**Never skip (compressed into the week):** env/venv, REST + status codes, SQL + params, auth, errors, **layers**, **ORM**, **migrations**, **one transaction**, **OpenAPI**, **Docker**, **system design doc**, **self-check oral**.

---

## The single deliverable (interview API)

By end of Day 6, you have:

- Users: register, login, JWT/session (your choice).
- **Tasks** (or notes) owned by user — full CRUD, protected.
- PostgreSQL or SQLite via **ORM**.
- **Alembic** (or equivalent) with ≥2 migrations.
- **Service layer** — routes thin.
- List endpoint: **pagination** + one filter.
- **One transactional** operation (e.g. “complete task + write activity row”).
- **Uniform JSON errors**.
- **`.env`** + fail-fast config.
- **`/health`** (+ optional `/ready` with DB ping).
- **OpenAPI** browsable in dev.
- **`Dockerfile`** (+ `compose` with DB) — `docker compose up` works.

Day 7: polish README for the repo, rehearse demo, system design + drills — **no new features**.

---

## Daily schedule

Assume **10:00–13:00**, **14:00–18:00**, **19:00–22:00** (breaks included). Adjust times; keep block structure.

### Day 1 — Python + HTTP shell

**Tasks:** J01, J02, J03, J04 (one app).

| Block | Focus |
|-------|--------|
| Morning | J01+J02: venv, deps file, module import, entrypoint |
| Afternoon | J03: listen on port, `GET /health` JSON |
| Evening | J04: 200/201/404/204 routes; curl cheatsheet in KNOWLEDGE.md |

**Exit criteria:** Explain `__name__`, activate venv, four status codes demoed.

**If behind:** Drop J01 split files — one `main` file is OK for today only; refactor Day 4.

---

### Day 2 — REST + DB

**Tasks:** J05, J07, J08 (skip J06).

| Block | Focus |
|-------|--------|
| Morning | J05: POST/PATCH manual validation + error shape (reuse all week) |
| Afternoon | J07: REST resource design (tasks) — route table on paper |
| Evening | J08: ORM-less **parameterized** SQL or start ORM early if you already found it — **data must survive restart** |

**Exit criteria:** CRUD on tasks in DB; invalid body returns your error JSON.

**If behind:** SQLite file DB is fine; skip PATCH, only PUT.

---

### Day 3 — Config, errors, auth

**Tasks:** J09, J10, J11, J12.

| Block | Focus |
|-------|--------|
| Morning | J09: env vars, `.env.example`, prod vs dev error detail |
| Afternoon | J10: global handler; map not found / validation / conflict |
| Evening | J11+J12: register, login, hash; protect task writes |

**Exit criteria:** Anonymous `POST /tasks` → 401; happy path with token works.

**Interview prep (30 min):** `01-junior/interview-self-check.md` questions 6–12 out loud.

---

### Day 4 — Structure + ORM + migrations

**Tasks:** M01, M02, M03 (+ refactor Day 2 SQL into layers).

| Block | Focus |
|-------|--------|
| Morning | M01: routers / services / repositories (names yours) — **no SQL in routes** |
| Afternoon | M02: models for user + task; uniqueness on email |
| Evening | M03: initial + second migration (add column) |

**Exit criteria:** Trace one `create task` through three layers; migrate without wiping data.

**If behind:** One migration only; second migration fake “add nullable column” next morning.

---

### Day 5 — API product shape

**Tasks:** M04, M05, M06, M07.

| Block | Focus |
|-------|--------|
| Morning | M04: `limit` + `offset` + filter; response metadata |
| Afternoon | M05: validation library on DTOs (replace manual J05 on main endpoints) |
| Evening | M06: user→tasks FK; M07: one atomic multi-table operation + rollback demo |

**Exit criteria:** Paginated list; one failed mid-transaction leaves DB consistent.

---

### Day 6 — Ship it like mid-level

**Tasks:** M11, M12 (+ S01 logging if time).

| Block | Focus |
|-------|--------|
| Morning | M11: docs + auth scheme visible |
| Afternoon | M12: Dockerfile, compose, document commands |
| Evening | S01 (optional): request id + JSON logs; **write ARCHITECTURE.md** (1 page) in `main-api/` |

**Exit criteria:** New machine: clone → compose up → create user → CRUD in &lt; 15 min.

---

### Day 7 — Interview, not code

**Tasks:** S10, J-INT, M-INT, `INTERVIEW-DRILLS` (pick 4).

| Block | Focus |
|-------|--------|
| Morning | S10: fill `03-senior/system-design-template.md` for **your task API at 100k users** |
| Afternoon | Junior + mid self-checks — record gaps; fix **only misunderstanding**, not new features |
| Evening | Drills **#2, #3, #9, #10** (30–45 min each); rehearse **5 min live demo** of API |

**Exit criteria:** 5 min demo without IDE; 12+ confident self-check answers; one system design on paper in 25 min.

**Optional stretch:** S03 rate limit on login — only if everything else is green.

---

## Hour budget (realistic)

| Day | Coding | Oral / design |
|-----|--------|----------------|
| 1 | 8 h | 1 h Python vs JS notes |
| 2 | 9 h | 1 h REST |
| 3 | 8 h | 2 h auth theory |
| 4 | 9 h | 1 h layers |
| 5 | 9 h | 1 h N+1, transactions |
| 6 | 7 h | 2 h Docker + arch doc |
| 7 | 2 h fix | 8 h design + drills + demo |

---

## PROGRESS.md for this week

Use this mini-tracker at top of PROGRESS or copy to KNOWLEDGE:

```
Week crash D1: J01-J04
D2: J05,J07,J08
D3: J09-J12
D4: M01-M03
D5: M04-M07
D6: M11,M12,(S01)
D7: S10, interviews, drills
Deferred: J06, M08-M10, M13, S02-S09 hands-on, J13 separate capstone
```

---

## What to say in interviews after this week

**Honest framing:** “Production Python for roughly one intensive week; one full stack API with auth, ORM, migrations, Docker; strongest in API design and Node, deepening Python daily.”

**Strong:** HTTP semantics, auth flow, layering, migrations, transactions, container run, OpenAPI.

**Weak until later:** Celery/Redis, multi-service, broker, heavy async, test pyramid — **say you skipped on purpose for the deadline**.

---

## When you ask for help

Reference **day + task ID** (e.g. “Day 3 J11 — password hashing”). Hints only unless you ask for review.