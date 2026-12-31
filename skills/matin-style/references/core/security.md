# Security

- Never commit secrets (tokens, passwords, keys, connection strings) or print them in chat or command output. Read them only from environment variables or a vault. Why: anything printed or committed can leak and is hard to take back.
- Validate user input on both the client and the server, with a clear message for each invalid field. Client checks never replace server checks. Why: the client gives fast feedback, but anyone can bypass it and call the API directly.
- Rate-limit public and sensitive endpoints (such as login, OTP, sign-up, and password reset). Why: limits brute force, abuse, and runaway costs such as SMS.
- Give every database user, token, and service account the least privilege it needs, and nothing more. Why: a leaked credential then does as little damage as possible.
- Send security headers on every response: `Content-Security-Policy`, `Strict-Transport-Security`, and `X-Content-Type-Options: nosniff`. Why: they block whole classes of attacks such as XSS and protocol downgrade.
- Set session cookies with `HttpOnly`, `Secure`, and `SameSite`. Why: scripts cannot read them, and they are not sent over plain HTTP or cross-site.
- Use parameterized queries only. Never build SQL by concatenating strings. Why: prevents SQL injection.
- For file uploads, limit type and size, rename files on the server, and store them outside the web root. Why: uploaded files must never run as code or overwrite other files.
- Hash passwords with Argon2 or bcrypt. Never store them plain or with a fast hash. Why: a leaked database must not reveal passwords.
- Configure CORS with an explicit allowlist of origins. Never use `*` for authenticated APIs. Why: only trusted sites can call the API with user credentials.
- Check authorization on every resource access, not only on the route, so changing an ID never exposes someone else's data (IDOR). Why: authentication alone does not stop users from reading or editing others' records.
- Write sensitive actions (login, failed login, role or permission changes, data exports) to an audit log. Why: security incidents can be traced and investigated.
- Keep access tokens short-lived, and rotate refresh tokens on every use. Why: a stolen token is useful only briefly, and reuse can be detected.
- Protect cookie-authenticated forms and state-changing requests against CSRF. Why: other sites must not trigger actions with the user's session.
- When the user wants security testing (pentest, vulnerability scan, security audit), suggest Strix and use it only on apps the user owns or is authorized to test. Why: it validates findings with working proofs of concept instead of guesses.
