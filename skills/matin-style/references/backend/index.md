# Backend

Backends can be in different languages. Read the file for the stack in use.

| Stack | Read |
|---|---|
| .NET, EF Core | `dotnet.md` |

## All stacks

- Never log secrets: tokens, `Authorization` headers, passwords, connection strings. Identify users in logs only by user ID and a masked phone number. Why: logs are widely readable and must not leak credentials or personal data.
  Example: `0912***4567`, never the raw phone or name.
- Read every config value with a safe default when it is empty or missing, so the service never crashes on config. Why: one empty value once took a whole service down at startup.
- Create heavy clients (database, cache, HTTP) once and reuse them as singletons or through a factory. Never create one per request. Why: per-request clients waste connections and slow every call.
- Return every API error in one consistent shape (problem details, RFC 7807). Never send stack traces or internal details to clients. Why: clients handle all errors the same way and internals do not leak.
