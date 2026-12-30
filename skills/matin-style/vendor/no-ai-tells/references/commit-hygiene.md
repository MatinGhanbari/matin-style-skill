# Git Commit and MR Hygiene

Use this reference whenever creating git commits, amending messages, or drafting PR/MR descriptions.

## 1. Zero AI Attribution

- **No co-author trailers for AI:** Never append `Co-Authored-By:` lines referencing any AI assistant, model, bot, or tool (such as Claude, Codex, Gemini, Copilot, Cursor, or OpenBot).
- **No generator footers or links:** Never include lines like `Generated with ...`, `Assisted by AI`, `Created by ... agent`, or session/chat URLs in commit messages, tags, or PR/MR bodies.
- **No bot branch noise:** Use clean, descriptive human branch names matching the repo's convention (e.g., `fix/upload-timeout` or `feat/dealer-filter`) without AI tool prefixes.
- **Verify config if needed:** If the runtime or tool automatically injects a commit co-author trailer, remove or disable it for the commit (with owner awareness) and verify with `git log -1 --format=fuller` that no AI trailer slipped in.

## 2. Natural Human Commit Style

- **Match repo conventions first:** Run `git log -n 10 --oneline` to mirror the repository's tense, prefix style (`feat:`, `fix:`, plain imperative, etc.), and language.
- **Keep the subject short and concrete:** Say what changed and where, usually under 72 characters.
  - Good: `Fix null ref when dealer logo is missing`
  - Good: `fix(ads): handle empty image list on upload`
  - Bad: `feat: seamlessly enhance robust image handling architecture`
- **Write a body only when it adds context:** Explain *why* a non-obvious decision was made, any constraint, or a breaking change. Do not dump a bulleted essay repeating the diff line by line.
- **Avoid AI writing tells in commit text:** No buzzwords (`seamless`, `robust`, `comprehensive`, `pivotal`), no emojis (unless the repo already uses gitmoji), no marketing phrasing, and no exaggerated claims about scope or quality.

## 3. Verification Before Finishing

- Inspect `git log -1 --format=fuller` to confirm:
  - Author/committer match the intended human identity.
  - No `Co-Authored-By:` or `Generated with` AI lines exist.
  - Subject and optional body match the actual staged diff and repo style.
