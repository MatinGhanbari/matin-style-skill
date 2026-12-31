# Adding a rule

Edit the source repository, not an installed copy, or the change is lost on reinstall.
If you cannot tell which one you are in, ask.

1. Pick the narrowest file that fits. Search first and update an existing rule instead of adding a near-duplicate.
2. Only add what the user actually said. Do not pad it with general best practices.
3. Skip anything a capable agent already does without being told.
4. Write it in this shape:

   ```
   - <instruction, imperative>. Why: <short reason>.
     Example: <optional, only if the rule is easy to misread>
   ```

5. Delete the "No rules yet." line when a file gets its first rule.
6. New topic: create the file and add a row to the nearest `index.md`.
   New domain: create `references/<domain>/index.md` and add a row to `SKILL.md`.
7. Keep each file short (about 100 lines). Split it if it grows.
8. Never add secrets, tokens, or private names: this repository is public.
9. Routes to vendored skills go in `vendor/index.md` or its linked area indexes, one row per skill in its area table, not in `SKILL.md`. A new vendored skill also needs a LICENSE file and an UPSTREAM file in its folder, and an entry in the third-party notices at the repository root.
10. Run `python scripts/check.py` from the repository root. It also runs the routing tests in `tests/routing.json`, and checks the 100-line limit, vendored license and upstream files, `vendor/index.md` rows, links, BOM, and CRLF.
11. Show the user the diff.

## Releasing no-ai-tells

Make changes in [no-ai-tells-skill](https://github.com/MatinGhanbari/no-ai-tells-skill). Bump its VERSION file and CHANGELOG.md, commit, push, create and push a matching `vX.Y.Z` tag, and publish a GitHub release. Then copy the released skill folder and LICENSE into `vendor/no-ai-tells/`, update its UPSTREAM.md, the README table, and the third-party notices, and run the checks.
