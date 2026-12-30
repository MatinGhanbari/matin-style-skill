# Code

- Use clear, descriptive names and avoid abbreviations. Why: code reads without guesswork.
- Give every `TODO` a reason and an owner. Why: TODOs without context are never done.
  Example: `// TODO(matin): remove after v2 clients migrate`
- Never use magic numbers or strings; give them named constants. Why: the meaning is clear and the value changes in one place.
  Example: `const MaxLoginAttempts = 5`, not a bare `5`.
- Turn on strict type checking (for example TypeScript `strict`, C# nullable reference types) and fix warnings instead of suppressing them. Why: whole classes of null and type bugs are caught at build time.
