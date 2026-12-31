# Security, tenancy, and data rights

## Secrets
Inject credentials from a managed secret store. Never commit API keys, tokens, customer data, or private feed samples. Redact secrets from logs and exception reports.

## Tenant isolation
Enforce tenant identity at the authorization boundary. Scope queries, cache keys, subscriptions, and audit records by tenant. Test cross-tenant access explicitly.

## Least privilege
Separate source credentials, internal service identities, and customer-facing credentials. Use read-only access for analytics and AI workflows unless a documented write use case requires more.

## Data rights
Publish synthetic or explicitly approved sanitized samples only. Confirm redistribution rights before committing real feed payloads. Data access does not automatically grant redistribution rights.

## Audit and retention
Record administrative access, credential changes, exports, and sensitive configuration changes without logging secrets. Define retention, deletion, and backup expiry from contractual and legal obligations.
