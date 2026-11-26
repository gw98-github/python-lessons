# J09 — Configuration and environments

**Outcome:** Database URL, port, and secret key come from environment variables; app fails fast if required vars are missing.

**Do:**

- Support at least `development` and `production` behavior difference (e.g. debug detail in errors only in dev — define policy yourself).
- Never commit real secrets; add a sample env file with fake values only.

**Interview angle:** "12-factor config — how does your app follow it?"

**Done when:** Running without required env var exits with clear message (not a traceback swamp).