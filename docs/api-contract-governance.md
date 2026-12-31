# API contract governance

Treat the official API documentation and approved provider communication as the source of truth.

## Contract record

For each endpoint, maintain a small record containing:

| Field | Record |
|---|---|
| Product / entitlement | Confirmed account scope |
| HTTP method | Exact documented method |
| Route | Exact documented route |
| Authentication | Exact header or mechanism |
| Required parameters | Names, types, constraints |
| Optional parameters | Names, defaults, constraints |
| Response root | Object, array, envelope, etc. |
| Fields | Type, nullability, semantics |
| Time semantics | Timezone, epoch/ISO format, event vs receive time |
| Pagination | Only documented mechanism |
| Errors | Documented status/error body |
| Limits | Only published or contractually confirmed values |
| Version / reviewed date | Evidence trail |

## Change management

1. Review a contract change.
2. Update the adapter and fixtures.
3. Add compatibility tests for old and new behavior where required.
4. Update mapping version and migration notes.
5. Deploy behind a controlled rollout.
6. Monitor validation failures and data freshness.

Do not create JSON Schema files from guessed response fields. The included schema is explicitly for a local synthetic event, not an Orbistats endpoint.
