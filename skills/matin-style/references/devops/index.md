# DevOps and CI

- Before executing any action on any server, get the user's explicit approval for that action. Why: server actions can change or expose live systems, so the user decides each one.
- Run database migrations in a separate CI stage before deploy. If a migration fails, roll it back automatically and stop the deploy. Why: a half-applied schema must never reach a running service.
- Make infrastructure changes on a live site (for example TLS certificate swaps) with zero user-visible disruption, and verify them before applying (certificate chain, key match, expiry). Why: users must never notice infrastructure work.
- When you see a site error such as `502` from your own server or network, re-check the same URL from the user's network before reporting an outage. Why: the problem is often only on the agent's network path.
- Pin container base images to a specific version (never `latest`), run containers as a non-root user, and use multi-stage builds so the final image holds only what is needed at runtime. Why: builds stay reproducible, the attack surface shrinks, and images stay small.
  Example: `node:20.11-alpine`, not `node:latest`.
- Give every service separate liveness and readiness health checks: liveness only says the process is alive, readiness also checks key dependencies such as the database and cache. Deploys and load balancers send traffic only to ready instances. Why: an instance that is up but cannot reach its database must not receive traffic.
- Scan dependencies and container images for known vulnerabilities in CI, with the scan job set to allow failure so findings are reported without blocking the pipeline. Why: vulnerable packages are surfaced early without stopping delivery.
  Example: `allow_failure: true` (GitLab CI) or `continue-on-error: true` (GitHub Actions).
- Build each image once and promote the same image through every environment, with configuration from environment variables. Why: what was tested is exactly what runs in production.
- Have a rollback plan for every deploy, and keep the previous image available. Why: a bad release can be undone in minutes.
- Monitor error rate and latency, and alert when they cross thresholds. Why: problems are noticed before users report them.
- Back up data automatically, and test restoring from backups regularly. Why: an untested backup may not work when it is needed.
- Centralize logs and set a clear retention period. Why: logs from every service can be searched in one place without growing forever.
- Set CPU and memory limits for every container. Why: one service cannot starve the others.
- Define infrastructure as code (for example Compose, Terraform, or Ansible) and keep it in the repo. Why: environments are reproducible and changes are reviewed.
- Deploy without downtime (rolling or blue-green) and switch traffic only after health checks pass. Why: users never see a deploy.
- Keep staging as close to production as possible (same images, versions, and configuration shape). Why: bugs show up in staging, not in production.
- Use TLS everywhere, and renew certificates automatically or alert well before they expire. Why: an expired certificate takes the whole site down.
- Automate dependency update pull requests (for example Renovate or Dependabot). Why: updates stay small and security fixes arrive quickly.
- Monitor uptime from outside your own network. Why: internal checks can pass while users cannot reach the site.
