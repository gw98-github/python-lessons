# M07 — Transactions and consistency

**Outcome:** One operation updates multiple rows atomically; partial failure rolls back.

**Do:**

- Invent a realistic multi-step write (e.g. transfer, order + inventory, user + default settings).
- Use database transaction; demonstrate failure mid-way leaves DB consistent.
- Return `409` or your conflict code when business rule blocks the operation.

**Interview angle:** "Isolation levels — what default does your DB use and do you care?"

**Done when:** You can show before/after DB state for success and failure runs.