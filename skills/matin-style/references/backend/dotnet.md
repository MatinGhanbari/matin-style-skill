# .NET

- Create database migrations only with EF Core. Never add hand-written SQL migration files. Why: one migration history, generated from the model, stays consistent.
- Let EF Core generate entity IDs. Do not use `ValueGeneratedNever` or assign IDs to new entities in domain code; logic that needs an ID uses the real one after `SaveChanges`. Why: the database stays the single source of IDs.
