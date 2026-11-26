# S09 — Graceful shutdown and health depth

**Outcome:** `/health` shallow; `/ready` checks DB (and cache if used); SIGTERM stops accepting new work and finishes in-flight.

**Do:**

- Implement readiness failing when DB unreachable → orchestrator would not route traffic.
- Shutdown hook: close connections, stop consumer cleanly if applicable.
- Document behavior under load test of 10 parallel requests during shutdown (manual ok).

**Interview angle:** "Kubernetes liveness vs readiness — your endpoints?"

**Done when:** Kill -TERM process; no corrupted partial writes on in-flight idempotent ops.