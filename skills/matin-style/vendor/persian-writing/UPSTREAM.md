# Upstream

- Repository: https://github.com/ali2000hos/persian-writing
- Version: 2.1.1 (from the `SKILL.md` metadata; tag [v2.1.1](https://github.com/ali2000hos/persian-writing/tree/v2.1.1))
- Vendored: 2026-12-31
- License: MIT (see `LICENSE`); bundled fonts upstream are under SIL OFL. The upstream `THIRD_PARTY_NOTICES.md` is retained.
- Copied: all text files (`SKILL.md`, `AGENTS.md`, `README.md`, `THIRD_PARTY_NOTICES.md`, `references/`, `scripts/`, `universal/`, `integrations/`, `portable/`, and text files under `assets/`: READMEs and the RTL output rule).
- Not copied: fonts (`assets/fonts/*.ttf`), `docs/banner.png`, and `assets/persian_words.txt` (about 7 MB). Get them from upstream; `scripts/download_fonts.py` fetches the fonts.
- Also not copied: plugin manifests (`.claude-plugin/`, `plugin.json`), `CONTRIBUTING.md`, `evals/`, `tests/`, and the symlink aliases under `skills/persian-writing/`.
