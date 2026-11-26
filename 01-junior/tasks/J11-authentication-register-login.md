# J11 — Authentication (register + login)

**Outcome:** Users can register with email/username + password and log in; password is not stored in plain text.

**Do:**

- Registration rejects duplicate identities.
- Login returns a token or session identifier your stack uses (discover hashing libraries yourself).
- Store only a password hash.

**Interview angle:** "Salting and hashing — what library did you use and why?"

**Done when:** Database shows hashes, not passwords; login fails with generic message on bad credentials (no user enumeration if you can).