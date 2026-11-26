# S04 — Multi-service boundaries (two small APIs)

**Outcome:** Two Python processes: **core API** and **notification** (or billing, search) service communicating over HTTP or queue.

**Do:**

- Core emits event or calls notification when something happens.
- Notification service has its own DB or table namespace — no shared mutable tables without justification.
- Handle notification service down: timeout, retry, or degrade (document).

**Interview angle:** "Monolith vs two services — why split here?"

**Done when:** End-to-end flow works with both processes running separately.