# Upstream source

- Repository: https://github.com/anthropics/skills
- Commit: [719bc4d770751e89b8937629f83a2f87bcdef070](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070)
- Date vendored: 2026-12-31
- Path copied: [skills/xlsx/](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/xlsx), preserving the upstream relative paths. This skill covers Excel spreadsheets (.xlsx).
- License: Apache-2.0, see [LICENSE](LICENSE), from upstream [skills/xlsx/LICENSE.txt](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/xlsx/LICENSE.txt).
- Requirements: Python openpyxl and pandas, and LibreOffice (soffice) for recalculation.

## Copied

All text files in the selected directory, including the skill's helper scripts and schemas, because SKILL.md calls them. `LICENSE` is a copy of the upstream `LICENSE.txt`.

## Excluded

Nothing from the selected directory was excluded. The text schema `scripts/office/schemas/ISO-IEC29500-4_2016/sml.xsd` (about 242 KB) was kept because `scripts/office/validate.py` uses the schemas to validate files. Other upstream files outside the selected directory were not copied, including `doc-coauthoring` and the other skills.

The original LICENSE.txt is retained because SKILL.md refers to it; LICENSE contains the same text.

Copied files are unchanged from upstream apart from line-ending normalization to LF without a BOM.
