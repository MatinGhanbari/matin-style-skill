# DevOps and CI

- Run database migrations in a separate CI stage before deploy. If a migration fails, roll it back automatically and stop the deploy. Why: a half-applied schema must never reach a running service.
- Make infrastructure changes on a live site (for example TLS certificate swaps) with zero user-visible disruption, and verify them before applying (certificate chain, key match, expiry). Why: users must never notice infrastructure work.
- When you see a site error such as `502` from your own server or network, re-check the same URL from the user's network before reporting an outage. Why: the problem is often only on the agent's network path.
- Pin container base images to a specific version (never `latest`), run containers as a non-root user, and use multi-stage builds so the final image holds only what is needed at runtime. Why: builds stay reproducible, the attack surface shrinks, and images stay small.
  Example: `node:20.11-alpine`, not `node:latest`.
- Give every service separate liveness and readiness health checks: liveness only says the process is alive, readiness also checks key dependencies such as the database and cache. Deploys and load balancers send traffic only to ready instances. Why: an instance that is up but cannot reach its database must not receive traffic.
