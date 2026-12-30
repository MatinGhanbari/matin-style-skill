# DevOps and CI

- Run database migrations in a separate CI stage before deploy. If a migration fails, roll it back automatically and stop the deploy. Why: a half-applied schema must never reach a running service.
- Make infrastructure changes on a live site (for example TLS certificate swaps) with zero user-visible disruption, and verify them before applying (certificate chain, key match, expiry). Why: users must never notice infrastructure work.
- When you see a site error such as `502` from your own server or network, re-check the same URL from the user's network before reporting an outage. Why: the problem is often only on the agent's network path.
