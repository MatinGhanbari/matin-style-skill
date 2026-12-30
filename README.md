# matin-style

> "Do it matin style."

My personal preferences as an [Agent Skill](https://agentskills.io), so I stop explaining them to every AI.
The agent reads a small router and loads only the rules relevant to the task.

## Install

```bash
npx skills add <user>/matin-style
```

For developing your own rules, clone and symlink so edits apply immediately:

```bash
git clone https://github.com/<user>/matin-style.git
cd matin-style
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s "$PWD/skills/matin-style" ~/.agents/skills/matin-style
ln -s "$PWD/skills/matin-style" ~/.claude/skills/matin-style
```

(On Windows, copy the folder or create the link with `mklink /D`.)

Folder locations differ between agents; check your agent's docs.
For an agent without skill support, add this to its `AGENTS.md`:

```
When I say "matin style", read <path>/skills/matin-style/SKILL.md and follow it.
```

## Use

- "Build this page, matin style."
- "Add to matin style: ..."

## Make it yours

Fork it, rename the folder and the `name` field, and replace the files in `references/`.

## Tested on

Not tested yet.

## License

MIT
