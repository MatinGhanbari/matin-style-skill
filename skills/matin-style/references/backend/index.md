# Backend

Backends can be in different languages. Read the file for the stack in use.

| Stack | Read |
|---|---|
| .NET, EF Core | `dotnet.md` |

## All stacks

- Never log secrets: tokens, `Authorization` headers, passwords, connection strings. Identify users in logs only by user ID and a masked phone number. Why: logs are widely readable and must not leak credentials or personal data.
  Example: `555***4567`, never the raw phone or name.
- Read every config value with a safe default when it is empty or missing, so the service never crashes on config. Why: a single empty or missing value must never take a whole service down.
- Create heavy clients (database, cache, HTTP) once and reuse them as singletons or through a factory. Never create one per request. Why: per-request clients waste connections and slow every call.
- Return every API error in one consistent shape (problem details, RFC 7807). Never send stack traces or internal details to clients. Why: clients handle all errors the same way and internals do not leak.
- Create a new API version only for breaking changes. Additive, backward-compatible changes (such as a new optional field) stay in the current version. Why: existing clients must not break without notice.
- Write structured logs (separate fields, not concatenated strings), and give every request a request or correlation ID that is passed between all services and included in every log line for that request. Why: one request can then be traced across every service quickly when something fails.
- Make requests that require it (such as retried calls, duplicate submissions, or state-changing operations) idempotent. Why: retries and repeated requests must not duplicate records or side effects.
- Store and transfer times in UTC, and convert to the user's time zone only for display. Why: mixed time zones cause silent off-by-hours bugs.
- Give every outbound call (HTTP, database, queue) a timeout, and retry transient failures with exponential backoff, only for idempotent operations. Why: one slow dependency must not hang the service, and retries must not duplicate side effects.
- Never swallow errors: handle each one, or log it with context and rethrow. Empty `catch` blocks are not allowed. Why: silent failures hide bugs until they become outages.
- With an ORM, always filter, sort, and page in the database query, and select only the columns you need (for example with a projection). Never load whole tables or entities into memory to filter them in code. Why: moving unneeded data wastes memory, bandwidth, and database time.
  Example: `db.Users.Where(u => u.IsActive).Select(u => new { u.Id, u.Name })`, not `db.Users.ToList().Where(...)`.
- Avoid N+1 queries (load related data in one query or a batch), and index the columns that queries filter, join, or sort on. Why: N+1 queries and missing indexes are the most common causes of slow endpoints.
- Shut services down gracefully: on `SIGTERM`, stop accepting new work, finish in-flight requests and jobs, then exit. Why: deploys and restarts must not drop requests or leave half-done work.
- Send correct HTTP cache headers (`Cache-Control`, `ETag`), and give every server-side cache entry a clear key and explicit invalidation when the data changes. Why: users get fast responses without seeing stale data.
- Run multi-step database writes that must succeed or fail together in one transaction. Why: a failure halfway must not leave inconsistent data.
- Validate every request at the API boundary, and return validation errors per field. Why: bad input never reaches business logic, and clients can show each error next to its field.
- Run slow work (email, SMS, file processing, third-party calls) in background jobs, not inside the request. Why: requests stay fast and failures can be retried.
- Use optimistic concurrency (a row version or concurrency token) for records that can be edited at the same time. Why: one user's save must not silently overwrite another's.
- Give every table audit fields (`CreatedAt`, `UpdatedAt`, `CreatedBy`), set automatically. Why: you can always tell when and by whom data changed.
- Generate API docs automatically with OpenAPI from the code, so they stay current. Why: hand-written docs drift from the real API.
- Inject dependencies through DI, and never keep mutable static state. Why: code stays testable and thread-safe.
- Keep controllers and endpoints thin; put business logic in the domain or service layer. Why: logic stays testable and reusable outside HTTP.
- Return correct HTTP status codes (for example `201 Created` with a `Location` header after creating a resource, `404` when it does not exist). Why: clients and tools can rely on standard semantics.
- Keep async code async all the way through. Never block on async work (for example `.Result` or `.Wait()` in .NET). Why: blocking wastes threads and can deadlock under load.
- When a scheduled job can run on several instances, guard it with a distributed lock. Why: the job must not run twice at the same time.
- Sign outgoing webhooks, and verify the signature of every incoming webhook before trusting it. Why: nobody can forge webhook calls.
- Soft-delete user-facing data (mark it deleted) instead of removing it. Why: mistakes can be undone and history stays intact.
