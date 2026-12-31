# Testing strategy

## Unit tests
Test parsing, configuration, normalization, identity mapping, and idempotency with deterministic fixtures.

## Contract tests
Use approved sanitized fixtures and compare adapter behavior to a versioned contract record. Contract tests should fail visibly when required fields change.

## Integration tests
Use a controlled test environment when the provider offers one. Never point tests at production by default. Keep live tests opt-in and protect credentials.

## Failure and recovery tests
Cover timeout, 401/403, 429, 5xx, duplicate delivery, out-of-order data, malformed payload, reconnect, checkpoint crash windows, and dead-letter handling as applicable.

## Performance tests
Use representative payloads and disclose test conditions. Do not confuse synthetic load tests with provider capacity or SLA evidence.
