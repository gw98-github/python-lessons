# M12 — Containerize the API

**Outcome:** Dockerfile runs API; compose file (optional) brings up API + DB + cache you use.

**Do:**

- Multi-stage or slim image — justify size choice briefly.
- Config still from env at runtime.
- Document build and run commands.

**Interview angle:** "What runs as PID 1 and how do you handle signals?"

**Done when:** `docker build` + `docker run` (or compose) → health endpoint OK.