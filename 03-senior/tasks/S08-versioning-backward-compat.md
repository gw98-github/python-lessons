# S08 — Versioning and backward compatibility

**Outcome:** `/v1` and `/v2` (or header versioning) coexist; old clients keep working for one breaking change.

**Do:**

- Introduce one breaking field rename or semantics change in v2.
- v1 unchanged behavior.
- Deprecation note in docs or response header.

**Interview angle:** "How long do you support v1?"

**Done when:** Same client payload works on v1; new behavior only on v2.