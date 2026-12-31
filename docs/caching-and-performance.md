# Caching and performance

Cache only when product terms, freshness requirements, and correctness constraints permit it.

## Cache design
- Define the cache key with tenant and all query dimensions.
- Define explicit TTL and invalidation behavior.
- Avoid caching authorization decisions across tenants.
- Treat cache failure as a defined degraded mode.
- Do not infer provider freshness from cache TTL.

## Performance measurement
Benchmark realistic payload sizes and concurrency. Report environment, dataset, warm-up, duration, p50/p95/p99, throughput, and resource usage. Do not publish performance claims without reproducible measurements.

## Backpressure
Bound in-memory queues and worker concurrency. When downstream consumers slow down, apply controlled backpressure or durable buffering rather than allowing unbounded memory growth.
