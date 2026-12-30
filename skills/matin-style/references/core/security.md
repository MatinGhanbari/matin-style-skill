# Security

- Never commit secrets (tokens, passwords, keys, connection strings) or print them in chat or command output. Read them only from environment variables or a vault. Why: anything printed or committed can leak and is hard to take back.
- Validate user input on both the client and the server, with a clear message for each invalid field. Client checks never replace server checks. Why: the client gives fast feedback, but anyone can bypass it and call the API directly.
- Rate-limit public and sensitive endpoints (such as login, OTP, sign-up, and password reset). Why: limits brute force, abuse, and runaway costs such as SMS.
- Give every database user, token, and service account the least privilege it needs, and nothing more. Why: a leaked credential then does as little damage as possible.
