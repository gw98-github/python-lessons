# J03 — First JSON HTTP API

**Outcome:** A process listening on a port; `GET /health` returns JSON with status and a timestamp.

**Do:**

- Pick a Python web stack common in job postings (discover yourself).
- Return proper `Content-Type` for JSON.
- Run the server so `curl` or browser shows the JSON.

**Interview angle:** "Walk me through what happens from TCP accept to your handler returning JSON."

**Done when:** Server starts with one command you documented in KNOWLEDGE.md.