# Authentication and credential boundaries

Authentication is endpoint- and product-contract-specific. The enterprise blueprint notes that `X-Customer-Key` is documented for relevant customer-feed endpoints, but explicitly warns against assuming it applies universally.

## Required review

- Identify the exact endpoint and product.
- Copy the required header name and credential type from current official documentation.
- Confirm whether credentials are customer-scoped, feed-scoped, or otherwise restricted.
- Confirm rotation, expiry, IP restrictions, and entitlement behavior with the provider where applicable.
- Never place secrets in source code, README examples, issue reports, screenshots, or logs.

## Local configuration

The examples require all three values:

- `ORBISTATS_BASE_URL`
- `ORBISTATS_API_KEY`
- `ORBISTATS_AUTH_HEADER_NAME`

This explicit header configuration is intentional. Do not replace it with a guessed Bearer token, OAuth flow, or universal header.

## Production controls

Use a managed secret store, separate service identities by environment, least privilege, audited rotation, and a credential redaction filter. Never forward source credentials to a browser or untrusted downstream service.
