# Installation and builds

For the shortest install on Claude Code, Codex, or the Skills CLI, start with the [README](../README.md#install).

## Install from a local checkout

Inside Claude Code, run these from the checkout root.

```text
/plugin marketplace add .
/plugin install unslick@unslick-skills
```

In a terminal, run these from the checkout root for Codex.

```sh
codex plugin marketplace add .
codex plugin add unslick@unslick-skills
```

If Codex cannot find the plugin, use `codex plugin marketplace list` to see which source it registered. Snapshots from before the rename list `plainspoken-skills`. A checkout containing the rename registers `unslick-skills`. You can also browse that marketplace in the Codex desktop app’s Plugins view. [Codex marketplace commands](https://learn.chatgpt.com/docs/developer-commands#codex-plugin-marketplace)

## Skills CLI options

The installer lets you select agents. Add `--agent` followed by one or more IDs to select them directly.

| Agent | Installer ID | Project skills directory |
| --- | --- | --- |
| Claude Code | `claude-code` | `.claude/skills` |
| Codex | `codex` | `.agents/skills` |
| Antigravity | `antigravity` | `.agents/skills` |
| Antigravity CLI | `antigravity-cli` | `.agents/skills` |
| Gemini CLI | `gemini-cli` | `.agents/skills` |
| OpenCode | `opencode` | `.agents/skills` |
| Shared Agent Skills directory | `universal` | `.agents/skills` |

Add `--global` to install for your user account. From the checkout root, `npx skills add . --global` installs your local copy and lets you select an agent.

To test your local checkout in Codex, run this from the checkout root. The skill installs for that project.

```sh
npx skills add . --agent codex
```

[Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) · [Agent IDs and paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

### Manual install

Copy the whole `skills/unslick` folder into the project skills directory shown above. Keep `SKILL.md`, `references/`, `profiles/`, and `scripts/` together. If the destination already has a `unslick` folder, move the old copy outside the skills directory first. For a user-wide install, use the global path listed for your agent in the [agent directory reference](https://github.com/vercel-labs/skills/blob/main/docs/agents.md#supported-agents).

For a user-wide install on an agent that reads `.agents/skills`, run the command for your operating system from the checkout.

**Windows PowerShell**

```powershell
$skillsDir = Join-Path $env:USERPROFILE '.agents/skills'
New-Item -ItemType Directory -Path $skillsDir -Force | Out-Null
Copy-Item -LiteralPath './skills/unslick' -Destination $skillsDir -Recurse -ErrorAction Stop
```

**macOS or Linux**

```sh
skills_dir="$HOME/.agents/skills"
mkdir -p "$skills_dir"
cp -R ./skills/unslick "$skills_dir/"
```

Start a new session and select `unslick` from your agent's skill picker or ask for Unslick by name.

### Use in a regular chat

For a chat tool without skill loading, paste the [standalone Unslick prompt](chat-prompt.md) and add your draft. If you want a voice or evidence check, include the sample or evidence in the same message.

## Build from source

Use Git and Python 3.12 or later. If you have the repository on disk, start from its root and skip the first two commands. The tests and package builder use the Python standard library.

```sh
git clone https://github.com/KARTHI3106/unslick.git
cd unslick
python -B -m unittest discover -s tests
python -B scripts/build_plugins.py
```

The builder writes `unslick-openai-<version>.zip` and `unslick-claude-<version>.zip` to `dist/` and verifies each archive after building it. Both packages include the MIT license. Pass `--output-dir` to write the packages elsewhere. [Version history](../CHANGELOG.md)

### Submit to a public directory

For OpenAI, upload a skills-only ZIP in the [OpenAI Plugins dashboard](https://platform.openai.com/plugins). Use the OpenAI ZIP produced by the builder. Select your verified developer identity, run the package checks, and submit for review. [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission)

For Claude's official directory, submit the GitHub repo URL for the bundle through the [Anthropic directory portal](https://claude.ai/directory/manage). Check the directory's license and data handling requirements before submission. [Anthropic submission guide](https://code.claude.com/docs/en/plugins/publish#submit-to-anthropics-directory)
