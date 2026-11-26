# Mid interview self-check

## Architecture & patterns

1. Explain your three layers with one real request flow.
2. Repository pattern — did you use it? Why or why not?
3. DTO vs domain model — one example from your code.
4. Idempotency keys — when would you add them (even if not implemented)?

## Data

5. How migrations are applied in CI vs locally.
6. N+1 — show how you detected or prevented it.
7. Transaction boundary — where does yours start and end?
8. Optimistic vs pessimistic locking — when would you use each?

## Operations

9. What is in your Docker image vs mounted at runtime?
10. Health vs readiness — what would you add for Kubernetes?
11. Cache invalidation strategy you implemented.
12. Background job failure — retry or dead letter?

## Python ecosystem

13. GIL — does it matter for your API design?
14. Type hints — where do they help in backend code?
15. Why your framework vs the other popular one (honest comparison).

**Pass criterion:** 13+ with references to concrete tasks M01–M13.