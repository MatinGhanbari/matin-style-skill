# Upstream source

- Repository: https://github.com/AgriciDaniel/claude-ads
- Commit: [c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8](https://github.com/AgriciDaniel/claude-ads/tree/c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8)
- Date vendored: 2026-12-31
- License: MIT, Copyright (c) 2026 Daniel Agrici (AgriciDaniel), see [LICENSE](LICENSE). The upstream [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) is retained.
- Requirements: the copied guidance can be read without extra tools. The upstream deterministic scoring and rendering use the `claude-ads-core` Python package and scripts, which were not copied.

## Copied

87 text files under the selected paths, plus the root `LICENSE` and `THIRD_PARTY_NOTICES.md`: everything under [plugins/paid-ads/skills/](https://github.com/AgriciDaniel/claude-ads/tree/c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8/plugins/paid-ads/skills) and [plugins/paid-ads/agents/](https://github.com/AgriciDaniel/claude-ads/tree/c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8/plugins/paid-ads/agents), preserving the upstream relative paths. The hub skill is `plugins/paid-ads/skills/ads/SKILL.md`.

## Excluded

Nothing from the selected paths was excluded. Not copied: the Python core (`plugins/paid-ads/claude_ads_core/`), scripts, control-plane manifests and schemas, `requirements.lock`, the plugin icon, tests, evals, docs, installers, mods, and repository metadata.

Fetch them from the [upstream repository at this commit](https://github.com/AgriciDaniel/claude-ads/tree/c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8) if needed.

Copied files are unchanged from upstream apart from line-ending normalization to LF without a BOM.
