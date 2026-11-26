# Senior interview self-check

## System design

1. Design URL shortener — storage, redirect latency, collision handling.
2. Design rate limiter for 1M users — centralized vs edge.
3. Eventual consistency — give example from your S05 work.

## Reliability

4. Exactly-once vs at-least-once — where does your system sit?
5. Circuit breaker — where would you add one in S04?
6. Backpressure when consumer is slow.

## Security & compliance

7. OAuth2 vs API keys for B2B integrations.
8. PII in logs — your policy from S01/S07.
9. SSRF risk if your API fetches user-supplied URLs (M10 tie-in).

## Python depth

10. Memory growth in long-running workers — what you would profile.
11. `multiprocessing` vs `asyncio` vs threads for CPU-bound work.
12. Packaging for deploy — wheel, venv in container, your choice.

## Leadership / mid-senior behavioral (technical)

13. Disagreement on monolith split — how you decide.
14. Tech debt you would pay first in the mid capstone.
15. On-call: first three steps for error rate spike on deploy.

**Pass criterion:** Fluent on 12+; system design #1 sketched on paper in 25 minutes.