# matin-style

Personal engineering preferences from Matin Ghanbari, packaged as an [Agent Skill](https://agentskills.io).

[![Check](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml/badge.svg)](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## Quick start

Requires [Git](https://git-scm.com/downloads). Run the command for your agent, or [copy a prompt and let your AI agent install it](#prompt-for-ai-agents).

Each command downloads this repository to `~/.matin-style-skill` once and links its `skills/matin-style` folder into your agent's skills directory. The skill lives in that subfolder, so the link makes `SKILL.md` available where the agent expects it. Additional agents reuse the same download. For a project-only installation or for AGENTS.md, run the command from your project's root.

### macOS and Linux (bash)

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

### Windows (PowerShell)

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

### Use it

Include one of these phrases in your request: **"matin style"**, **"matin-style"**, **"do it matin style"**, or **"متین استایل"**.

> Build this page, matin style.

The agent reads [`SKILL.md`](skills/matin-style/SKILL.md), always starts with the core rules, and then automatically loads only the frontend, backend, or DevOps rules that match the task. By default, installing the skill does not apply it to every request; it is used when you mention one of these phrases. To apply it to every task, use the [prompt below](#prompt-for-ai-agents).

### Update

macOS and Linux:

```bash
git -C "$HOME/.matin-style-skill" pull --ff-only
```

Windows (PowerShell):

```powershell
git -C "$HOME\.matin-style-skill" pull --ff-only
```

All linked installations update together.

### Uninstall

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

## Prompt for AI agents

Copy this prompt into your coding agent. It is also available in [INSTALL_PROMPT.md](INSTALL_PROMPT.md).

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

## What it is

matin-style records how I want AI coding agents to communicate, use Git, write and test code, and handle frontend, backend, and DevOps work. The rules are written to apply across projects. The agent reads a small router, [`SKILL.md`](skills/matin-style/SKILL.md), and loads only the rules relevant to the task. The skill also bundles text copies of four public skills for specific workflows.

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

## Usage

You can also ask the agent to add, change, or remove a matin-style rule, for example: "Add to matin style: ..."

When instructions conflict, the router gives priority to what the user asks for right now, then to the conventions of the current project, then to matin-style. If a vendored skill conflicts with matin-style, matin-style wins.

## How it is organized

```text
matin-style-skill/
├── .github/workflows/check.yml
├── scripts/check.py
├── skills/matin-style/
│   ├── SKILL.md
│   ├── references/
│   │   ├── core/
│   │   │   ├── index.md
│   │   │   ├── communication.md
│   │   │   ├── git.md
│   │   │   ├── security.md
│   │   │   ├── testing.md
│   │   │   └── workflow.md
│   │   ├── backend/
│   │   │   ├── index.md
│   │   │   └── dotnet.md
│   │   ├── frontend/
│   │   │   └── index.md
│   │   ├── devops/
│   │   │   └── index.md
│   │   └── meta/
│   │       └── adding-rules.md
│   └── vendor/
│       ├── brag/
│       ├── grill-me/
│       ├── superpowers/
│       └── taste-skill/
├── AGENTS.md
├── INSTALL_PROMPT.md
├── LICENSE
├── README.md
└── THIRD_PARTY_NOTICES.md
```

Every task starts with the core rules. The router then opens only the domains the task needs.

| Domain | File | Applies to |
|---|---|---|
| Core | [`references/core/index.md`](skills/matin-style/references/core/index.md) | Every task; links to communication, Git, testing, security, and workflow rules |
| Frontend | [`references/frontend/index.md`](skills/matin-style/references/frontend/index.md) | UI, components, styling, and browser code |
| Backend | [`references/backend/index.md`](skills/matin-style/references/backend/index.md) | APIs, services, databases, and server code, with [`dotnet.md`](skills/matin-style/references/backend/dotnet.md) for .NET and EF Core |
| DevOps | [`references/devops/index.md`](skills/matin-style/references/devops/index.md) | CI/CD pipelines, deploys, containers, and infrastructure |
| Meta | [`references/meta/adding-rules.md`](skills/matin-style/references/meta/adding-rules.md) | Adding or editing a matin-style rule |

### Rule format

Each rule is an imperative instruction followed by a short reason and, when useful, an example:

```markdown
- <instruction, imperative>. Why: <short reason>.
  Example: <optional, only if the rule is easy to misread>
```

For example, from [`core/git.md`](skills/matin-style/references/core/git.md):

```markdown
- Write commit messages as Conventional Commits: `type(scope): short summary` in English. Why: keeps history scannable and consistent across repos.
  Example: `fix(auth): handle expired refresh token`
```

## Contributing

To add or change a rule, follow [`references/meta/adding-rules.md`](skills/matin-style/references/meta/adding-rules.md). Edit this repository rather than an installed copy. This repository is public, so never add secrets, tokens, or private names.

Before committing, run the checker from the repository root. It requires only Python 3 and verifies the frontmatter, links between skill files, and that every reference file is reachable:

```bash
python scripts/check.py
```

The same check runs in GitHub Actions on every push and pull request.

### Make it yours

Fork the repository, rename the folder and the `name` field in `SKILL.md`, and replace the files in `references/`.

## Third-party skills

Each folder in `vendor/` contains the upstream text, its license, and an `UPSTREAM.md` file recording the source commit and any files that were not copied.

| Skill | Upstream | Pinned commit | License | Used for |
|---|---|---|---|---|
| grill-me | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/grill-me/LICENSE) | Interviewing the user to settle the plan before a complex, multi-step task |
| superpowers | [obra/superpowers](https://github.com/obra/superpowers) | [522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | [MIT](skills/matin-style/vendor/superpowers/LICENSE) | Complex, multi-step tasks that the agent judges highly complex |
| brag | [latent-spaces/brag](https://github.com/latent-spaces/brag) | [51a7c5a](https://github.com/latent-spaces/brag/tree/51a7c5adb8d8dbd766882b12aa35dd167dfa358f) | [MIT](skills/matin-style/vendor/brag/LICENSE) | Promotional or launch videos |
| taste-skill | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | [033b4aa](https://github.com/Leonxlnx/taste-skill/tree/033b4aa63209158a6a8dd90c8a20bc2e782efbca) | [MIT](skills/matin-style/vendor/taste-skill/LICENSE) | Frontend work when no design is provided |

Heavy assets such as images, fonts, videos, and audio were not copied; get them from the upstream repository if needed.

## License

The original content of this repository is licensed under the [MIT License](LICENSE). Vendored skills and other third-party material remain under their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
