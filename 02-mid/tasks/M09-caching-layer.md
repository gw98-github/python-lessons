# M09 — Caching layer

**Outcome:** Expensive read path cached in Redis or in-memory with TTL; cache invalidation on write.

**Do:**

- One read endpoint measurably faster or obviously hits cache (log cache hit/miss yourself).
- Define TTL and what happens on stale data.
- App still works if cache is down (degrade policy — document it).

**Interview angle:** "Cache-aside vs read-through — which did you implement?"

**Done when:** Write updates visible after invalidation; TTL behavior observable.