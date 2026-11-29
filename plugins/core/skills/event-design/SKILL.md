---
name: event-design
description: Rules for domain events: naming, content, keys, delivery, idempotency and compatibility. Use when publishing or consuming events or changing event schemas.
---

# event-design

Builds on: api-design

- An event states something that happened, named in the past tense (`item-created`).
- Publish through a transactional outbox: the event is written with the change it describes.
- Carry identifiers, not personal data or whole objects, where possible.
- Key by aggregate id so one aggregate's events stay ordered.
- Delivery is at least once: consumers deduplicate by event id, retry with backoff and dead-letter what keeps failing.
- Every event has a registered schema that stays backward compatible.
