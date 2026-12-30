# APIs

- Return every API error in one consistent shape (problem details, RFC 7807). Never send stack traces or internal details to clients. Why: clients handle all errors the same way and internals do not leak.
- Create a new API version only for breaking changes. Additive, backward-compatible changes (such as a new optional field) stay in the current version. Why: existing clients must not break without notice.
- Make requests that require it (such as retried calls, duplicate submissions, or state-changing operations) idempotent. Why: retries and repeated requests must not duplicate records or side effects.
- Send correct HTTP cache headers (`Cache-Control`, `ETag`), and give every server-side cache entry a clear key and explicit invalidation when the data changes. Why: users get fast responses without seeing stale data.
- Validate every request at the API boundary, and return validation errors per field. Why: bad input never reaches business logic, and clients can show each error next to its field.
- Generate API docs automatically with OpenAPI from the code, so they stay current. Why: hand-written docs drift from the real API.
- Return correct HTTP status codes (for example `201 Created` with a `Location` header after creating a resource, `404` when it does not exist). Why: clients and tools can rely on standard semantics.
- Sign outgoing webhooks, and verify the signature of every incoming webhook before trusting it. Why: nobody can forge webhook calls.
- Write dates in JSON as ISO 8601 with a time zone. Why: every client parses them the same way.
  Example: `2026-12-30T18:20:00Z`
- Name routes and fields consistently: plural nouns for collections (`/users/{id}`) and one casing style for all fields. Why: the API is predictable without reading the docs.
- Use the same query parameter names for filtering, sorting, and paging on every endpoint. Why: clients reuse one pattern everywhere.
  Example: `?status=active&sort=-createdAt`
- Accept an `Idempotency-Key` header on payment and other must-not-repeat `POST` requests, and return the original result when a key repeats. Why: a retried payment must never charge twice.
