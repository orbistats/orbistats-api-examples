# Errors and troubleshooting

The Python client maps HTTP failures to `ApiRequestError`, transport timeouts to a 408-style local error, other transport failures to a 503-style local error, and malformed JSON to `InvalidResponseError`. These are local library conventions, not Orbistats error response definitions.

| Symptom | First checks |
|---|---|
| 401 / 403 | Exact auth header, credential scope, entitlement, environment |
| 404 | Correct base URL and documented route/version |
| 429 | Published rate policy and retry guidance; reduce concurrency |
| 5xx | Correlation ID, retry budget, provider status/support |
| Invalid JSON | Proxy/gateway response, content type, payload truncation |
| Stale data | Source timestamp semantics, ingestion lag, consumer lag |
| Duplicate state | Idempotency key, transaction boundary, replay behavior |

Do not log the API key or full private payload while troubleshooting. Capture sanitized request metadata and correlation IDs.
