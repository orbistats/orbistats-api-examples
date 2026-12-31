# Orbistats API Examples — Enterprise Sports Data Engineering

![Orbistats API Examples banner](assets/banner.png)

[![CI](https://github.com/orbistats/orbistats-api-examples/actions/workflows/ci.yml/badge.svg)](https://github.com/orbistats/orbistats-api-examples/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)](https://www.python.org/)
[![Examples](https://img.shields.io/badge/examples-REST%20%7C%20events%20%7C%20architecture-12AFCB)](#repository-map)

**Repository:** `orbistats-api-examples`  
**Website:** https://orbistats.com  
**Documentation:** https://doc.orbistats.com/  
**Positioning:** Sports Data, Powered by Precision.

> This repository is an engineering learning and integration resource. The architecture patterns and local demos are runnable, but no undocumented Orbistats endpoint, method, response field, sports coverage, market, event type, rate limit, latency commitment, replay capability, or SDK is implied. Confirm every production contract in the official documentation and your account's enabled product scope before connecting a live integration.

---

## 1. What this repository is

`orbistats-api-examples` is a practical reference repository for developers building applications and data platforms around sports data APIs. It combines small runnable client examples with enterprise integration patterns: secure configuration, request boundaries, validation, normalization, idempotent event processing, persistence boundaries, observability, recovery design, and test automation.

A sports-data integration is rarely just an HTTP request. Production systems must deal with provider-specific contracts, changing match state, delayed or duplicated messages, source identifiers, customer entitlements, data rights, operational visibility, and downstream consumers. This repository teaches those concerns in a deliberately layered way.

The code is designed to be useful before production credentials or a verified endpoint are available:

- The Python package contains a configurable HTTP client, safe error handling, timeout behavior, and unit tests using a local mock transport.
- Synthetic event examples demonstrate validation, deterministic idempotency keys, and duplicate-safe processing.
- Architecture guides explain ingestion, normalization, synchronization, event distribution, state projection, and observability.
- JavaScript examples show a minimal dependency-free integration boundary.
- CI runs tests and validates the synthetic JSON fixtures.
- Production integration is an explicit configuration step, not a fabricated one-click endpoint.

### What it is not

- It is not an official SDK unless and until Orbistats publishes, versions, supports, and maintains a separately identified SDK package.
- It is not a mirror of Orbistats production internals.
- It does not claim every API product is enabled for every account.
- It does not ship real match feeds, licensed provider payloads, customer records, or API credentials.
- It does not assume that all endpoints share one authentication header or pagination mechanism.

## 2. About Orbistats

[Orbistats](https://orbistats.com/) provides a sports-data platform and related API resources for developers building sports applications, analytics products, and data-driven experiences. The public Orbistats resource set referenced by this repository includes the general [API overview](https://orbistats.com/api/), [Sports Data API](https://orbistats.com/api/sports-data-api.html), and product documentation pages for [Live Scores](https://orbistats.com/api/live-scores-api.html), [Statistics](https://orbistats.com/api/sports-statistics-api.html), [Odds](https://orbistats.com/api/odds-api.html), [Historical Sports Data](https://orbistats.com/api/historical-sports-data-api.html), [WebSocket](https://orbistats.com/api/websocket-api.html), and [Webhooks](https://orbistats.com/api/webhooks-api.html). Product availability, exact contract details, and account permissions must be confirmed in the current official documentation.

This repository's goal is to make the engineering path clearer: understand the contract, configure credentials safely, make a minimal request, validate the returned payload, normalize only what is supported, and operate the integration with measurable reliability.

Useful official destinations:

| Resource | Link |
|---|---|
| Orbistats homepage | https://orbistats.com/ |
| API overview | https://orbistats.com/api/ |
| Sports Data API | https://orbistats.com/api/sports-data-api.html |
| Live Scores API | https://orbistats.com/api/live-scores-api.html |
| Statistics API | https://orbistats.com/api/sports-statistics-api.html |
| Odds API | https://orbistats.com/api/odds-api.html |
| Historical Sports Data API | https://orbistats.com/api/historical-sports-data-api.html |
| WebSocket API | https://orbistats.com/api/websocket-api.html |
| Webhooks API | https://orbistats.com/api/webhooks-api.html |
| Pricing | https://orbistats.com/pricing.html |
| Developer documentation | https://doc.orbistats.com/ |

## 3. Start here

### Prerequisites

- Python 3.11 or newer for the primary runnable example.
- Node.js 20 or newer for the JavaScript example.
- An Orbistats account and authorized credentials only when testing against a real product.
- Access to the relevant current API documentation.

### Run the Python example locally

```bash
git clone https://github.com/orbistats/orbistats-api-examples.git
cd orbistats-api-examples

python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install -e ".[dev]"
pytest
```

The default tests use a deterministic mock HTTP transport. They do not call Orbistats and do not require credentials.

### Configure a real request only after contract review

The client deliberately requires you to configure the base URL and the authentication header name. This prevents the example from assuming that a single authentication scheme applies to every Orbistats endpoint.

```bash
export ORBISTATS_BASE_URL="https://YOUR-VERIFIED-API-HOST"
export ORBISTATS_API_KEY="YOUR_SECRET"
export ORBISTATS_AUTH_HEADER_NAME="X-Customer-Key"
```

`X-Customer-Key` is documented for relevant customer-feed endpoints; verify whether it applies to the exact endpoint you intend to call. Do not copy the placeholder host above. Set the base URL and path from your current authorized API documentation.

```python
import os
from orbistats_examples import SportsDataClient

client = SportsDataClient(
    base_url=os.environ["ORBISTATS_BASE_URL"],
    api_key=os.environ["ORBISTATS_API_KEY"],
    auth_header_name=os.environ["ORBISTATS_AUTH_HEADER_NAME"],
)

# Supply only a route and query parameters copied from the verified API contract.
# Example: client.get_json("/VERIFIED/PATH", params={"verified_param": "value"})
```

No request path or response schema is hard-coded as an Orbistats production contract in this repository.

## 4. Repository map

```text
orbistats-api-examples/
├── README.md
├── pyproject.toml
├── package.json
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── CITATION.cff
├── .gitignore
├── .env.example
├── .github/
│   ├── workflows/ci.yml
│   ├── dependabot.yml
│   ├── ISSUE_TEMPLATE/bug_report.yml
│   ├── ISSUE_TEMPLATE/feature_request.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── src/orbistats_examples/
│   ├── __init__.py
│   ├── client.py
│   ├── errors.py
│   ├── events.py
│   └── config.py
├── tests/
│   ├── test_client.py
│   ├── test_events.py
│   └── test_config.py
├── examples/
│   ├── python/quickstart.py
│   ├── javascript/fetch-example.mjs
│   └── curl/request-template.sh
├── sample-data/
│   ├── README.md
│   └── synthetic-event.json
├── docs/
│   ├── getting-started.md
│   ├── authentication.md
│   ├── api-contract-governance.md
│   ├── architecture.md
│   ├── ingestion-and-normalization.md
│   ├── synchronization-and-recovery.md
│   ├── reliability-patterns.md
│   ├── security-and-data-rights.md
│   ├── observability.md
│   ├── caching-and-performance.md
│   ├── errors-and-troubleshooting.md
│   ├── webhooks-and-websockets.md
│   ├── testing-strategy.md
│   ├── deployment.md
│   ├── glossary.md
│   ├── api-integration-checklist.md
│   └── backlink-and-discovery-plan.md
├── assets/
│   ├── banner.png
│   └── social-preview.png
└── schemas/
    └── synthetic-event.schema.json
```

## 5. Engineering model

The architecture is a reusable target design, not a statement about Orbistats' internal production implementation.

```mermaid
flowchart LR
    A[Authorized API / Feed] --> B[Source Adapter]
    B --> C[Validate & Envelope]
    C --> D[Normalize]
    D --> E[Idempotent Event Processor]
    E --> F[(Durable Event Store)]
    E --> G[Broker / Router]
    G --> H[Consumer Groups]
    F --> I[State Projection]
    I --> J[Application API]
    B --> K[Metrics, Logs & Traces]
    E --> K
    G --> K
    I --> K
```

| Layer | Responsibility | Engineering control |
|---|---|---|
| Source & access | Connect to authorized documented interfaces | Credential isolation, quotas, timeouts |
| Ingestion | Receive, timestamp, validate, envelope | Schema validation, quarantine |
| Normalization | Map provider payloads to internal domain concepts | Versioned mappings, provenance |
| Synchronization | Track supported cursors, offsets, or checkpoints | Commit only after durable processing |
| Event backbone | Distribute accepted events | Explicit ordering and retry semantics |
| State & storage | Current projections and durable history | Transaction boundaries, retention |
| Serving | Deliver to applications | Tenant authorization, rate controls |
| Analytics & AI | Derived metrics and governed tools | Provenance, read-only access by default |
| Operations | Measure correctness and service health | Logs, metrics, traces, audit |

Read [the architecture guide](docs/architecture.md) for service boundaries and a detailed data path.

## 6. Core integration principles

### Contract-first, not guess-first

Before writing a production adapter, record the exact method, route, authentication requirement, required and optional parameters, response fields, nullability, timestamp meaning, pagination behavior, and product entitlement. Keep a version/date reference to the official contract. If a field is not documented, do not parse it as if it were guaranteed.

### Provider boundary

Keep provider-specific paths, headers, response DTOs, and retry rules in an adapter. Downstream business logic should consume a stable internal representation only after validation and mapping. Preserve original source identifiers and provenance.

### Idempotency

Delivery can be repeated in distributed systems. Derive an idempotency key from a documented stable source identifier where one exists. If no stable identifier exists, define a safe strategy with the provider contract owner; do not invent a fake provider event ID. The included event example uses an explicitly synthetic identifier for education only.

### Checkpoint discipline

Persist a checkpoint only after the corresponding batch has been durably processed. A crash before checkpoint commit should cause safe reprocessing, not data loss. Cursor, sequence, replay, snapshot, and overlap semantics are provider-specific; implement them only if the contract supports them.

### Observable correctness

Measure freshness and data quality as well as uptime: event age, processing lag, duplicate rate, sequence gaps, validation failures, reconciliation mismatch, reconnect count, and recovery duration.

## 7. Capabilities and contract status

This repository links to Orbistats public product pages but does not assert undocumented endpoint shapes. Use this matrix as a publication gate:

| Domain | Public resource | Example status in this repo |
|---|---|---|
| General API | [API overview](https://orbistats.com/api/) | Link only; verify route and auth |
| Live scores | [Live Scores API](https://orbistats.com/api/live-scores-api.html) | Conceptual guide; no invented fields |
| Statistics | [Statistics API](https://orbistats.com/api/sports-statistics-api.html) | Conceptual guide; schema pending contract |
| Odds | [Odds API](https://orbistats.com/api/odds-api.html) | Conceptual guide; no fabricated markets/prices |
| Historical data | [Historical Sports Data API](https://orbistats.com/api/historical-sports-data-api.html) | Conceptual guide; access/rights to confirm |
| WebSocket | [WebSocket API](https://orbistats.com/api/websocket-api.html) | Protocol must be verified before client code |
| Webhooks | [Webhooks API](https://orbistats.com/api/webhooks-api.html) | Signature/retry contract must be verified |

A product page existing does not mean that a given customer has access to the product or that all sports, competitions, markets, or historical periods are available.

## 8. Language strategy

The primary tested implementation is Python. JavaScript is included as a small integration example. Additional language implementations should be added only when they include meaningful runnable code, dependency declarations, tests, documentation, and maintenance ownership.

| Language | Intended scope | Status |
|---|---|---|
| Python | HTTP client, configuration, event validation, tests | Runnable example |
| JavaScript | Fetch boundary and secure configuration | Runnable template |
| .NET / C# | HttpClient, typed DTOs, DI | Roadmap |
| TypeScript | Typed client and response validation | Roadmap |
| PHP | cURL and response processing | Roadmap |
| Java | HttpClient and JSON mapping | Roadmap |
| Go | HTTP client and structs | Roadmap |
| Dart / Flutter | HTTP integration and serialization | Roadmap |

These are integration examples, not official Orbistats SDKs.

## 9. Sample data and schemas

`sample-data/synthetic-event.json` is synthetic and must never be mistaken for a real fixture, match, player, market, or Orbistats response. Its schema is a teaching contract for the local event-processing example, not an Orbistats API schema.

Do not publish production payloads unless Orbistats and the relevant rights holders explicitly approve redistribution. Avoid customer identifiers, secrets, private feed content, and personal data.

## 10. Tests and quality gates

Run:

```bash
pytest
python -m json.tool sample-data/synthetic-event.json
node examples/javascript/fetch-example.mjs --help
```

The test suite covers:
- Successful JSON response handling with a mock transport.
- Configured authentication header injection.
- Timeout and HTTP error translation.
- JSON decoding failures.
- Stable event identity for synthetic messages.
- Duplicate event suppression.
- Required configuration validation.

The CI workflow runs Python tests and JSON validation. It does not call live Orbistats endpoints and therefore does not claim production contract verification.

## 11. Security

- Never commit `.env`, API keys, tokens, customer payloads, or private feed samples.
- Use a secret manager in production; environment variables are shown for local development only.
- Configure the exact authentication header per endpoint. Do not assume `X-Customer-Key` applies universally.
- Redact credentials and sensitive query values from logs.
- Apply tenant authorization at the boundary and scope caches, queries, subscriptions, and audit events by tenant.
- Use least-privilege service identities.
- Define retention and deletion policies from contractual and legal obligations.
- Review dependencies and license obligations before release.

See [SECURITY.md](SECURITY.md) and [security and data rights](docs/security-and-data-rights.md).

## 12. External developer discovery and contextual backlinks

This repository is intended to earn useful referrals by solving real developer problems. Links are contextual, descriptive, and relevant—not repeated keyword stuffing.

Recommended placement:
1. GitHub About website: `https://orbistats.com`
2. README introduction: homepage and developer docs.
3. API-contract guide: general API overview.
4. Live score guide: Live Scores API documentation.
5. Odds guide: Odds API documentation.
6. Streaming guide: WebSocket and Webhooks documentation.
7. Postman collection description: only after a verified collection exists.

External discovery plan:
- **Postman Public API Network:** publish only requests built from verified routes, methods, auth, and response examples.
- **npm / PyPI / NuGet / Maven Central / Go modules:** publish packages only when they are functional, versioned, tested, documented, and maintained. Do not publish placeholder SDKs.
- **APIs.guru:** consider submission only if a complete, valid, authorized OpenAPI description is available.
- **Product Hunt / AlternativeTo:** submit a useful public developer resource or working product, not a thin SEO listing.
- **Hugging Face:** publish MCP/AI artifacts only after a working, safe, tested implementation exists.
- **Technical articles:** publish original tutorials with code, diagrams, limitations, and links to exact official docs.
- **Community participation:** answer relevant developer questions transparently; do not spam comments or manufacture backlinks.

A GitHub backlink does not guarantee ranking gains. Prioritize useful documentation, genuine referrals, citations, contributions, and API adoption. Avoid fake stars, automated profiles, link farms, mass directory submissions, and repetitive exact-match anchors.

See [the discovery plan](docs/backlink-and-discovery-plan.md).

## 13. Contributing

Contributions should improve correctness, reproducibility, security, or learning value. Every production-facing API example must cite the exact official contract and must not guess route or schema details. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## 14. License and data rights

The source code is released under the MIT License. Synthetic fixtures are educational. The MIT license does not grant rights to Orbistats trademarks, third-party sports data, league/team marks, provider feeds, or customer information. Refer to applicable data and product terms before redistribution.

## 16. First contribution ideas

- Add a verified endpoint example with method, auth, request, response, and contract reference.
- Add contract tests using an approved sanitized fixture.
- Add a typed TypeScript adapter with tests.
- Add a WebSocket consumer after documenting the actual connection and subscription protocol.
- Add webhook signature verification after confirming the official signature scheme.
- Add an OpenTelemetry example for event freshness and processing lag.
- Add a Docker Compose demo for a local broker and database.
- Add a failure-injection test for duplicate, delayed, and out-of-order synthetic events.

---

**Build fewer, deeper integrations. Preserve provenance. Validate contracts. Make reliability measurable.**
