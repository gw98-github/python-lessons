# Junior interview self-check

Answer out loud without code. If stuck, revisit the linked task — do not memorize answers from blogs.

## Python language

1. Mutable vs immutable — examples that bite backend devs.
2. `list` vs `tuple` vs `dict` vs `set` — when to use which for API code.
3. What is `None` vs missing key in a dict?
4. Exception handling — when to catch, when to let bubble to the framework.
5. `with` statement — what problem does it solve (files, connections)?

## HTTP & REST

6. Safe vs idempotent methods — PUT vs PATCH vs POST.
7. Status codes you must know: 200, 201, 204, 400, 401, 403, 404, 409, 422, 500.
8. What belongs in headers vs body vs query string?
9. Content negotiation — when JSON and when not.

## Data & security

10. Why hash passwords — what goes wrong with SHA256 alone?
11. Opaque token (J07) vs JWT (J10) — trade-offs.
12. Authentication vs authorization — your J09 vs J11 example.
13. TTL and `expires_at` — how do you check “active” on GET /tokens?
14. What does `401` vs `403` mean on your API?
15. Rate limit in memory — what breaks with two server processes?

## Practical

16. How do you run your app locally from a clean clone?
17. Debug one failing request — what tools (curl, logs, db client)?
18. Demo J07 or capstone in under 5 minutes with curl.

**Pass criterion:** 14+ confident answers with a real example from J07–J12 or capstone.