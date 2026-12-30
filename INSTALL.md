# Installing matin-style

Requires [Git](https://git-scm.com/downloads). Run the command for your agent, or [copy a prompt and let your AI agent install it](INSTALL_PROMPT.md).

Each command downloads this repository to `~/.matin-style-skill` once and links its `skills/matin-style` folder into your agent's skills directory. The skill lives in that subfolder, so the link makes `SKILL.md` available where the agent expects it. Additional agents reuse the same download. For a project-only installation or for AGENTS.md, run the command from your project's root.

## macOS and Linux (bash)

**Claude Code — personal**

```bash
{ [ -d "$HOME/.matin-style-skill/.git" ] || git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git "$HOME/.matin-style-skill"; } && mkdir -p "$HOME/.claude/skills" && ln -s "$HOME/.matin-style-skill/skills/matin-style" "$HOME/.claude/skills/matin-style"
```

**Claude Code — current project**

```bash
{ [ -d "$HOME/.matin-style-skill/.git" ] || git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git "$HOME/.matin-style-skill"; } && mkdir -p ".claude/skills" && ln -s "$HOME/.matin-style-skill/skills/matin-style" ".claude/skills/matin-style"
```

**Cursor — personal**

```bash
{ [ -d "$HOME/.matin-style-skill/.git" ] || git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git "$HOME/.matin-style-skill"; } && mkdir -p "$HOME/.cursor/skills" && ln -s "$HOME/.matin-style-skill/skills/matin-style" "$HOME/.cursor/skills/matin-style"
```

**Codex — personal**

```bash
{ [ -d "$HOME/.matin-style-skill/.git" ] || git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git "$HOME/.matin-style-skill"; } && mkdir -p "$HOME/.agents/skills" && ln -s "$HOME/.matin-style-skill/skills/matin-style" "$HOME/.agents/skills/matin-style"
```

**Codex or another agent via AGENTS.md** — run once; preserves existing content and appends an instruction:

```bash
{ [ -d "$HOME/.matin-style-skill/.git" ] || git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git "$HOME/.matin-style-skill"; } && printf '\nWhen I say "matin style", read "%s" and follow it.\n' "$HOME/.matin-style-skill/skills/matin-style/SKILL.md" >> AGENTS.md
```

## Windows (PowerShell)

Windows uses directory junctions, which do not require administrator rights.

**Claude Code — personal**

```powershell
& { $d = "$HOME\.matin-style-skill"; $t = "$HOME\.claude\skills"; $ErrorActionPreference = 'Stop'; if (-not (Test-Path "$d\.git")) { git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git $d; if ($LASTEXITCODE -ne 0) { throw 'Clone failed' } }; New-Item -ItemType Directory -Force -Path $t | Out-Null; New-Item -ItemType Junction -Path "$t\matin-style" -Target "$d\skills\matin-style" | Out-Null }
```

**Claude Code — current project**

```powershell
& { $d = "$HOME\.matin-style-skill"; $t = ".claude\skills"; $ErrorActionPreference = 'Stop'; if (-not (Test-Path "$d\.git")) { git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git $d; if ($LASTEXITCODE -ne 0) { throw 'Clone failed' } }; New-Item -ItemType Directory -Force -Path $t | Out-Null; New-Item -ItemType Junction -Path "$t\matin-style" -Target "$d\skills\matin-style" | Out-Null }
```

**Cursor — personal**

```powershell
& { $d = "$HOME\.matin-style-skill"; $t = "$HOME\.cursor\skills"; $ErrorActionPreference = 'Stop'; if (-not (Test-Path "$d\.git")) { git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git $d; if ($LASTEXITCODE -ne 0) { throw 'Clone failed' } }; New-Item -ItemType Directory -Force -Path $t | Out-Null; New-Item -ItemType Junction -Path "$t\matin-style" -Target "$d\skills\matin-style" | Out-Null }
```

**Codex — personal**

```powershell
& { $d = "$HOME\.matin-style-skill"; $t = "$HOME\.agents\skills"; $ErrorActionPreference = 'Stop'; if (-not (Test-Path "$d\.git")) { git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git $d; if ($LASTEXITCODE -ne 0) { throw 'Clone failed' } }; New-Item -ItemType Directory -Force -Path $t | Out-Null; New-Item -ItemType Junction -Path "$t\matin-style" -Target "$d\skills\matin-style" | Out-Null }
```

**Codex or another agent via AGENTS.md** — run once; preserves existing content and appends an instruction:

```powershell
& { $d = "$HOME\.matin-style-skill"; $ErrorActionPreference = 'Stop'; if (-not (Test-Path "$d\.git")) { git clone --depth 1 https://github.com/MatinGhanbari/matin-style-skill.git $d; if ($LASTEXITCODE -ne 0) { throw 'Clone failed' } }; [IO.File]::AppendAllText((Join-Path (Get-Location).Path 'AGENTS.md'), ([Environment]::NewLine + 'When I say "matin style", read "' + "$d\skills\matin-style\SKILL.md" + '" and follow it.' + [Environment]::NewLine), (New-Object Text.UTF8Encoding($false))) }
```

Project-only links point to the download on your computer. Do not commit these links to your project; copy the skill folder into the project instead if you want to share it with others.

Start a new agent session after installing. The installed `SKILL.md` should be directly inside the destination `matin-style` folder.

## Update

macOS and Linux:

```bash
git -C "$HOME/.matin-style-skill" pull --ff-only
```

Windows (PowerShell):

```powershell
git -C "$HOME\.matin-style-skill" pull --ff-only
```

All linked installations update together.

## Uninstall

Remove the link for each agent you installed, and only then remove the downloaded repository. The examples below remove the personal Claude Code link. For another agent or a project-only installation, replace the link path with the path you used.

macOS and Linux:

```bash
rm "$HOME/.claude/skills/matin-style"
rm -rf "$HOME/.matin-style-skill"
```

Windows (PowerShell):

```powershell
[IO.Directory]::Delete("$HOME\.claude\skills\matin-style")
Remove-Item -Recurse -Force "$HOME\.matin-style-skill"
```

If you added an instruction to `AGENTS.md`, `CLAUDE.md`, or another agent instructions file, delete that instruction manually.

## Other installation options

### Skills CLI

```bash
npx skills add MatinGhanbari/matin-style-skill
```

### Manual installation

Clone the repository:

```bash
git clone https://github.com/MatinGhanbari/matin-style-skill.git
cd matin-style-skill
```

Copy or symlink the whole `skills/matin-style` folder, including `references/` and `vendor/`, into the directory your agent reads:

| Agent | Personal (all projects) | Project only |
|---|---|---|
| Claude Code | `~/.claude/skills/matin-style` | `.claude/skills/matin-style` |
| Cursor | `~/.cursor/skills/matin-style` | `.cursor/skills/matin-style` |
| Codex and agents that use the shared skills directory | `~/.agents/skills/matin-style` | `.agents/skills/matin-style` |

For developing your own rules, symlink the folder so edits apply immediately. From the root of the cloned repository on macOS or Linux:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s "$PWD/skills/matin-style" ~/.agents/skills/matin-style
ln -s "$PWD/skills/matin-style" ~/.claude/skills/matin-style
```

On Windows, copy the folder or create the link with `mklink /D`. Folder locations differ between agents; check your agent's docs.

### Codex and other agents via AGENTS.md

For Codex or any other agent that reads `AGENTS.md`, add this to your project's `AGENTS.md`, replacing the path with the location of the skill:

```text
When I say "matin style", read <path>/skills/matin-style/SKILL.md and follow it.
```
