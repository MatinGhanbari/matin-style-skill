# .NET

- Create database migrations only with EF Core. Never add hand-written SQL migration files. Why: one migration history, generated from the model, stays consistent.
- Let EF Core generate entity IDs. Do not use `ValueGeneratedNever` or assign IDs to new entities in domain code; logic that needs an ID uses the real one after `SaveChanges`. Why: the database stays the single source of IDs.
- Pass `CancellationToken` through the whole async chain, from endpoint to database call. Never block on async code (`.Result`, `.Wait()`) or enumerate a query synchronously. Why: blocked threads and uncancelled queries slow the whole service under load.
- Use `AsNoTracking()` for read-only EF Core queries, `AsSplitQuery()` when including several collections, and remove unused or duplicate queries. Why: tracking, cartesian joins, and extra round trips were the main cause of slow pages.
- With a transactional outbox (for example MassTransit with EF Core), publish events before `SaveChanges` so they commit in the same transaction. Why: events published after the save are never stored and silently lost.
