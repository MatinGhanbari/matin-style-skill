# DevOps and CI

- Run database migrations in a separate CI stage before deploy. If a migration fails, roll it back automatically and stop the deploy. Why: a half-applied schema must never reach a running service.
