# Databases

- With an ORM, always filter, sort, and page in the database query, and select only the columns you need (for example with a projection). Never load whole tables or entities into memory to filter them in code. Why: moving unneeded data wastes memory, bandwidth, and database time.
  Example: `db.Users.Where(u => u.IsActive).Select(u => new { u.Id, u.Name })`, not `db.Users.ToList().Where(...)`.
- Avoid N+1 queries (load related data in one query or a batch), and index the columns that queries filter, join, or sort on. Why: N+1 queries and missing indexes are the most common causes of slow endpoints.
- Run multi-step database writes that must succeed or fail together in one transaction. Why: a failure halfway must not leave inconsistent data.
- Use optimistic concurrency (a row version or concurrency token) for records that can be edited at the same time. Why: one user's save must not silently overwrite another's.
- Give every table audit fields (`CreatedAt`, `UpdatedAt`, `CreatedBy`), set automatically. Why: you can always tell when and by whom data changed.
- Soft-delete user-facing data (mark it deleted) instead of removing it. Why: mistakes can be undone and history stays intact.
- Store money as a decimal type with a fixed scale, never as a float. Why: floats cannot represent money exactly and cause rounding errors.
- Enforce foreign keys, `NOT NULL`, and check constraints in the database, not only in code. Why: the data stays valid even when a bug or a script bypasses the app.
- Add a unique constraint or unique index for every value that must be unique (for example email or phone number). Why: duplicates are blocked even under concurrent requests.
- Make schema migrations backward compatible with the running version: expand first (add), migrate data, and contract (remove) in a later release. Why: old and new versions can run side by side during a deploy.
- Normalize the schema first, and denormalize only when measurements show a need. Why: duplicated data drifts out of sync.
- Name tables and columns with one consistent convention per database. Why: queries and mappings are predictable.
