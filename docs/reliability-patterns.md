# Reliability and delivery semantics

| Concern | Pattern | Acceptance evidence |
|---|---|---|
| Duplicate delivery | Idempotent consumer and durable event key | Replay does not duplicate state |
| Out-of-order events | Version/sequence checks | Older state cannot overwrite newer valid state |
| Transient failure | Bounded exponential backoff with jitter | Retry budget and terminal failure observable |
| Poison message | Dead-letter queue | Bad payload does not block unrelated traffic |
| Connection loss | Bounded reconnect and resubscribe | Forced disconnect recovery test |
| Data gap | Contract-supported gap detection and replay | Repaired or escalated explicitly |
| Broker outage | Durable buffering and backpressure | Queue/memory growth bounded |

## Retry guidance

Retry only failures that are plausibly transient. Do not retry invalid requests indefinitely. Respect documented provider limits and retry guidance. Add jitter to avoid synchronized retry storms. Keep retry budgets bounded.

## Delivery semantics

At-least-once delivery is common in distributed systems; consumers should be idempotent. Do not claim exactly-once end-to-end processing merely because a broker or database offers a transaction feature. Document the actual boundary and failure model.
