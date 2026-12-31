# Webhooks and WebSockets: integration checklist

Orbistats has public documentation destinations for [WebSocket](https://orbistats.com/api/websocket-api.html) and [Webhooks](https://orbistats.com/api/webhooks-api.html). This guide is intentionally protocol-neutral: exact connection URLs, handshake headers, subscription messages, event names, signature algorithms, retry rules, and acknowledgement semantics must be taken from the current product contract.

## WebSocket checklist
- Confirm connection URL and transport security.
- Confirm authentication and credential renewal.
- Confirm subscription/unsubscription message format.
- Confirm heartbeat and idle timeout behavior.
- Confirm message envelope and versioning.
- Confirm ordering, sequence, replay, and snapshot semantics if any.
- Implement bounded reconnect with jitter.
- Detect duplicate messages and handle unknown event types.
- Test disconnects and partial processing.

## Webhook checklist
- Confirm delivery method and content type.
- Confirm signature algorithm and exact bytes used for verification.
- Verify timestamp/replay protection if documented.
- Acknowledge only after the required durable acceptance boundary.
- Make handlers idempotent.
- Confirm provider retry schedule and terminal failure behavior.
- Store secrets securely and rotate according to policy.

Do not invent a webhook signature implementation or pretend a generic HMAC example is Orbistats-compatible.
