# Prompt for AI agents

Copy the following prompt into your coding agent to install matin-style.

```text
Install the matin-style agent skill from https://github.com/MatinGhanbari/matin-style-skill.

1. Detect which coding agent you are running in and install the entire skills/matin-style folder (including references/ and vendor/) into the skills folder that you read:
   - Claude Code: ~/.claude/skills/matin-style
   - Cursor: ~/.cursor/skills/matin-style
   - Codex: ~/.agents/skills/matin-style
   Use a personal installation unless I asked for a project-only one. The installed folder must contain SKILL.md directly. Prefer cloning the repository to ~/.matin-style-skill (reuse it if it is already there) and linking that clone's skills/matin-style folder, so git pull updates it. On Windows, use a directory junction or copy the folder.
   If you cannot identify yourself or you do not support skills, keep the clone in ~/.matin-style-skill and add a reference to its skills/matin-style/SKILL.md to the current project's AGENTS.md.

2. Do not overwrite or delete existing files or discard local changes. If the skill is already installed, verify and reuse it.

3. Verify the installation by reading the installed SKILL.md and checking that references/core/index.md and the vendor/ folder exist beside it.

4. Add a short instruction to the persistent instructions file you read for this project (for example CLAUDE.md for Claude Code, AGENTS.md for Codex and other agents, or AGENTS.md or a project rule for Cursor) telling you to follow this skill on every task. Create the file if needed, preserve its existing content, and do not add a duplicate instruction.

5. From now on, follow the skill on every task: read its references/core/index.md first, then use SKILL.md to route to only the additional domains the task needs (frontend, backend, DevOps, or adding rules), and apply those rules. If a vendored skill conflicts with matin-style, matin-style wins.

6. Tell me where the skill was installed and which files you changed. Do not commit or push anything.
```
