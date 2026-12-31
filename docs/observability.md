# Observability: freshness, correctness, and service health

Uptime alone is insufficient for sports-data systems. A process can be healthy while its data is stale or incomplete.

| Signal | Example measurement |
|---|---|
| Freshness | Age of latest received and latest successfully processed event |
| Processing lag | Consumer lag, queue depth, oldest unprocessed message age |
| Correctness | Duplicate rate, sequence gaps, validation failures, reconciliation mismatch |
| Availability | Connection availability, request success, dependency health |
| Recovery | Reconnect count, recovery duration, replay volume, unresolved gaps |
| Performance | Throughput, p50/p95/p99 processing duration, resource utilization |

## Trace conventions

Propagate a correlation/trace identifier across ingestion, validation, normalization, persistence, and downstream delivery. Avoid placing secrets, personal data, or full licensed payloads in span attributes.

## Alert design

Alert on actionable conditions: sustained freshness breach, growing oldest-message age, repeated authentication failure, elevated schema validation failures, exhausted retry budgets, or unresolved data gaps. Set thresholds from workload baselines and contractual requirements, not invented service-level guarantees.
