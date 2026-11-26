# M10 — File upload and storage

**Outcome:** Authenticated upload endpoint; file stored on disk or object storage interface you fake locally.

**Do:**

- Limit file size and allowed content types.
- Store metadata in DB (name, size, owner, storage key).
- Download or serve file only to owner.

**Interview angle:** "Path traversal and MIME sniffing — what did you guard?"

**Done when:** Wrong user cannot fetch another user's file id.