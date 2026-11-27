# Junior capstone — Auth API (interview portfolio)

**Duration:** ~3–5 evenings.

**Story:** One FastAPI service that combines **J07–J12** into a demo you can walk through in an interview.

**Must have:**

- Token issue / verify / revoke **or** JWT login (clear which).
- Register + password hash + login.
- At least one **protected** resource (notes or todos).
- `401` vs `403` used consistently.
- Rate limit on login (J12).
- In-memory storage is OK; optional SQLite bonus.

**Must not:**

- Copy a tutorial repo wholesale.
- Return passwords or raw hashes in API responses.

**Demo script (curl, ~5 minutes):**

1. Register two users.
2. Login → get token.
3. Create and list owned resource.
4. Prove second user cannot access first user's resource (`403` or empty scope).
5. Revoke token or wait for expiry → `401`.
6. Trigger rate limit on login → `429`.

**Interview packaging:** One paragraph in KNOWLEDGE.md + link to GitHub folder.

**Workspace:** `workspace/capstone/auth-api/` (single folder — stop copying J04/J06 per task).