# S05 — Message broker producer/consumer

**Outcome:** Replace or augment direct HTTP between services with a broker (Redis stream, RabbitMQ, Kafka — pick one you can run locally).

**Do:**

- Producer publishes domain event with schema you document.
- Consumer idempotent on `event_id`.
- Poison message handling: after N failures, park in dead-letter or failed table.

**Interview angle:** "Ordering guarantees — what does your broker give you?"

**Done when:** Kill consumer mid-processing; restart without corrupt state.