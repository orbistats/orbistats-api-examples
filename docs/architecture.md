# Enterprise reference architecture

This guide describes a generic target architecture for sports-data systems. It is not a diagram of Orbistats production internals.

## Logical layers

1. **Source and access:** authorized REST or streaming clients, provider adapters, credentials, quotas.
2. **Ingestion:** receive, timestamp, validate, envelope, and attach source metadata.
3. **Normalization:** map source payloads into canonical concepts only where the source contract supports them.
4. **Synchronization:** manage documented cursors, offsets, snapshots, sequence numbers, or local checkpoints.
5. **Event backbone:** route accepted events to independent consumers.
6. **State and storage:** maintain current projections and durable history.
7. **Serving:** expose data through authorized application interfaces.
8. **Analytics and AI:** create derived data with lineage and controlled access.
9. **Operations and governance:** measure freshness, correctness, security, and retention.

## Service boundaries

| Service | Owns | Design rule |
|---|---|---|
| Source adapter | Provider protocol and parsing | Keep provider-specific details outside domain |
| Normalizer | Mapping and identity resolution | Version mappings; preserve source IDs |
| Sync coordinator | Checkpoints and replay state | Commit after durable processing |
| Event processor | Validation, deduplication, transitions | Idempotent handlers |
| Broker/router | Consumer delivery | Define ordering, retry, dead-letter behavior |
| State projector | Current match/entity state | Rebuild from durable events where feasible |
| API gateway | External auth, quotas, routing | Never expose internal credentials |
| Observability plane | Metrics, logs, traces, alerts | Measure freshness and correctness |

## End-to-end flow

Acquire → validate → normalize → synchronize → publish → persist → serve → observe.

A message should carry source identity, receive timestamp, schema/mapping version, and correlation metadata. Invalid or unknown payloads should be quarantined with safe diagnostics rather than silently discarded.

## Storage choices

PostgreSQL can hold transactional state and durable checkpoints. Redis can support short-lived cache or coordination when correctness permits. Object storage can retain immutable raw payloads only when rights and retention rules permit. An analytical warehouse/lakehouse can support historical aggregates.

These are candidate technologies, not mandatory components. Start with the smallest architecture that meets the workload.
