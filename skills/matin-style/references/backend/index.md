# Backend

Read this file for any backend task, then only the topic files the task needs.

| Task involves | Read |
|---|---|
| HTTP APIs: endpoints, requests, responses, webhooks | `api.md` |
| Database schema, queries, ORMs, migrations | `database.md` |
| .NET, EF Core | `dotnet.md` |
| Building an MCP server | `../../vendor/index.md` |

## All backends

- Never log secrets: tokens, `Authorization` headers, passwords, connection strings. Identify users in logs only by user ID and a masked phone number. Why: logs are widely readable and must not leak credentials or personal data.
  Example: `555***4567`, never the raw phone or name.
- Read every config value with a safe default when it is empty or missing, so the service never crashes on config. Why: a single empty or missing value must never take a whole service down.
- Create heavy clients (database, cache, HTTP) once and reuse them as singletons or through a factory. Never create one per request. Why: per-request clients waste connections and slow every call.
- Write structured logs (separate fields, not concatenated strings), and give every request a request or correlation ID that is passed between all services and included in every log line for that request. Why: one request can then be traced across every service quickly when something fails.
- Store and transfer times in UTC, and convert to the user's time zone only for display. Why: mixed time zones cause silent off-by-hours bugs.
- Give every outbound call (HTTP, database, queue) a timeout, and retry transient failures with exponential backoff, only for idempotent operations. Why: one slow dependency must not hang the service, and retries must not duplicate side effects.
- Never swallow errors: handle each one, or log it with context and rethrow. Empty `catch` blocks are not allowed. Why: silent failures hide bugs until they become outages.
- Shut services down gracefully: on `SIGTERM`, stop accepting new work, finish in-flight requests and jobs, then exit. Why: deploys and restarts must not drop requests or leave half-done work.
- Run slow work (email, SMS, file processing, third-party calls) in background jobs, not inside the request. Why: requests stay fast and failures can be retried.
- Inject dependencies through DI, and never keep mutable static state. Why: code stays testable and thread-safe.
- Keep controllers and endpoints thin; put business logic in the domain or service layer. Why: logic stays testable and reusable outside HTTP.
- Keep async code async all the way through. Never block on async work (for example `.Result` or `.Wait()` in .NET). Why: blocking wastes threads and can deadlock under load.
- When a scheduled job can run on several instances, guard it with a distributed lock. Why: the job must not run twice at the same time.
