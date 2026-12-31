# Synchronization, checkpoints, and recovery

A cursor may be an opaque source-defined continuation token or a locally managed checkpoint. Do not assume every Orbistats endpoint supports cursor pagination, sequence numbers, replay, snapshots, or gap recovery.

## Safe batch algorithm

1. Read the last durably committed checkpoint.
2. Fetch the next batch using the documented contract.
3. Validate each record and derive identity from documented stable fields.
4. Deduplicate using a durable idempotency key.
5. Apply event history and state projection transactionally where possible.
6. Advance the checkpoint only after durable application.
7. On uncertainty, use provider-supported replay/snapshot. If unavailable, use a safe overlapping fetch window only when the endpoint semantics make it valid, then deduplicate.

## Failure cases

- Crash before commit: reprocess the batch safely.
- Duplicate delivery: idempotent consumer prevents duplicate state.
- Out-of-order event: version/sequence rule prevents stale overwrite where source ordering metadata exists.
- Missing event: detect only when the contract provides enough information; otherwise reconcile using supported query methods.
- Invalid payload: quarantine and alert; do not advance a checkpoint past unprocessed required data unless policy explicitly permits it.

The local Python consumer is in-memory and intentionally not production durable.
