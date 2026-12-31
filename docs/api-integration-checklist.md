# Production API integration checklist

- [ ] Current official documentation reviewed.
- [ ] Account entitlement and product access confirmed.
- [ ] Exact host, method, route, and version recorded.
- [ ] Authentication header/mechanism verified for this endpoint.
- [ ] Required/optional parameters and constraints recorded.
- [ ] Response fields, nullability, timestamps, and enums verified.
- [ ] Pagination and ordering behavior verified; no assumptions.
- [ ] Error codes and retry guidance documented.
- [ ] Rate limits and data freshness claims sourced, not guessed.
- [ ] Data retention and redistribution rights reviewed.
- [ ] Secrets stored outside source control.
- [ ] Sanitized fixtures approved.
- [ ] Unit, contract, integration, and failure tests added.
- [ ] Metrics, logs, traces, alerts, and runbook prepared.
- [ ] Rollback and schema evolution plan documented.
