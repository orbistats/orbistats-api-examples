# Deployment guidance

Start with a reproducible single-process deployment. Add infrastructure only when workload and operational needs justify it.

## Production readiness
- Separate dev/staging/prod credentials.
- Store secrets in a managed secret service.
- Add health/readiness checks that distinguish process health from data freshness.
- Configure bounded connection pools and timeouts.
- Set CPU/memory requests and limits.
- Use structured logs and OpenTelemetry traces.
- Define retention, backup, and restore procedures.
- Run dependency and container scans.
- Roll out schema/mapping changes compatibly.
- Document rollback and incident ownership.

Kafka/RabbitMQ, PostgreSQL, Redis, Docker, Kubernetes, Prometheus, Grafana, and OpenTelemetry are candidate building blocks, not mandatory requirements for every deployment.
