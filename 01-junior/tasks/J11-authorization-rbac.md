# J11 — Authorization (RBAC-lite)

**Outcome:** Users have a `role`: `user` or `admin`. Authentication stays the same; **authorization** gates specific routes.

**Background:** Classic mistake: only checking "logged in". Interviews ask for admin-only operations.

**Data:** Extend in-memory users from J08/J10 with `role` (default `user`). One admin seeded or promoted via internal script.

---

## Rules

| Route | Who |
|-------|-----|
| `GET /users` | `admin` only |
| `DELETE /users/{id}` | `admin` only |
| `GET /notes` | any authenticated user (own notes) |
| `POST /auth/register` | public (`role` always `user`) |

**Errors:**

- Not logged in → `401`.
- Logged in but wrong role → `403` with JSON `{ "code", "message" }` (your shape from J05 practice).

---

**Done when:** Admin token lists users; normal user gets `403` on `GET /users`.

**Interview angle:** RBAC vs ABAC — which is this?