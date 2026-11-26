# J05 — Request body and validation (by hand first)

**Outcome:** `POST` and `PATCH` accept JSON bodies; invalid payloads get a consistent error response **without** using a validation library yet.

**Do:**

- Define a resource with at least three fields (one optional).
- Reject wrong types, missing required fields, and empty strings if you deem them invalid.
- Return one JSON error shape: machine-readable code + human message (design the shape yourself).

**Interview angle:** "How do you validate input on the boundary vs in the domain?"

**Done when:** Five invalid examples each return the same error structure with different codes/messages.