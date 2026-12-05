# Plainspoken

Plainspoken edits AI-sounding drafts into natural prose. It cuts filler, inflated claims, and formulaic phrasing while keeping your meaning and voice.

[Install the skill](#install-with-the-skills-cli) · [Voice profile](#voice-profile) · [Evidence checks](#evidence-checks) · [Test results](#what-the-tests-found) · [Install as a plugin](#install-as-a-plugin)

**Before**

> We’re excited to share a meaningful update to the team’s Friday routine. Starting next week, the design review moves to Thursdays at 2 p.m. so people who work a four-day week can join. Add your screenshots to the agenda by noon Thursday. If you’re still exploring an idea, a rough sketch is fine. This change reflects our ongoing commitment to a more inclusive and collaborative design process.

**After**

> Starting next week, design review moves to Thursdays at 2 p.m. so people who work a four-day week can join. Add your screenshots to the agenda by noon Thursday. A rough sketch is fine if you’re still exploring an idea.

## What it fixes

| Pattern | Before | After |
| --- | --- | --- |
| Slow opening | “Before we get into the details, it’s worth noting that exports now include a timestamp.” | “Exports now include a timestamp.” |
| Inflated significance | “The new dashboard marks a major milestone in operational visibility. It shows queue depth by region.” | “The dashboard shows queue depth by region.” |
| Abstract phrasing | “The upload of the report was performed by the support team.” | “The support team uploaded the report.” |
| Repeated rhythm | “We checked the logs. We checked the alerts. We checked the queue.” | “We checked the logs, alerts, and queue.” |
| Chat leftovers | “Happy to help! Your report is ready to download.” | “Your report is ready to download.” |

Plainspoken makes the smallest edit that helps the reader, then checks the result against the draft. It preserves useful emphasis, exact terms, and deliberate changes in rhythm. [Writing pattern guide](skills/humanizer/references/writing-patterns.md)

## Quick try

Once installed, invoke the skill and paste your draft.

```text
$humanizer Make this sound natural. Return only the revised text.
```

[Recorded plain-edit example](evals/comparison/candidate.md#h10)

## Install with the Skills CLI

Humanizer is a portable [Agent Skill](https://agentskills.io/specification). All agents use the same [skill folder](skills/humanizer/SKILL.md), including its references and voice profiles.

With Node.js 22.20 or later, run this from the project that should receive the skill once the GitHub repo is public.

```sh
npx skills add KARTHI3106/plainspoken --skill humanizer
```

The installer lets you select agents. Add `--agent` followed by one or more IDs to select them directly.

| Agent | Installer ID | Project skills directory |
| --- | --- | --- |
| Codex | `codex` | `.agents/skills` |
| Claude Code | `claude-code` | `.claude/skills` |
| Antigravity | `antigravity` | `.agents/skills` |
| Antigravity CLI | `antigravity-cli` | `.agents/skills` |
| Gemini CLI | `gemini-cli` | `.agents/skills` |
| OpenCode | `opencode` | `.agents/skills` |
| Shared Agent Skills directory | `universal` | `.agents/skills` |

For example, install for Codex and Claude Code in the same project.

```sh
npx skills add KARTHI3106/plainspoken --skill humanizer --agent codex claude-code
```

Add `--global` to install for your user account. If you already have the repo on disk, you can use its local path in place of `KARTHI3106/plainspoken`. For example, from this repo's root, `npx skills add . --skill humanizer --agent codex --global` installs your local copy for Codex.

[Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) · [Agent IDs and paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

### Manual install

Copy the whole `skills/humanizer` folder into the project skills directory shown above. Keep `SKILL.md`, `references/`, and `profiles/` together. If the destination already has a `humanizer` folder, move the old copy outside the skills directory first. For a user-wide install, use the global path listed for your agent in the [agent directory reference](https://github.com/vercel-labs/skills/blob/main/docs/agents.md#supported-agents).

For a user-wide **Codex** install, run these commands from the checkout.

**Windows PowerShell**

```powershell
$skillsDir = Join-Path $env:USERPROFILE '.agents/skills'
New-Item -ItemType Directory -Path $skillsDir -Force | Out-Null
Copy-Item -LiteralPath './skills/humanizer' -Destination $skillsDir -Recurse -ErrorAction Stop
```

**macOS or Linux**

```sh
skills_dir="$HOME/.agents/skills"
mkdir -p "$skills_dir"
cp -R ./skills/humanizer "$skills_dir/"
```

Start a new agent session and ask it to use the Humanizer skill. In Codex you can type `$` and select `humanizer`. Restart Codex if the picker needs to refresh.

### Use in a regular chat

For a chat tool without skill loading, paste the [standalone Humanizer prompt](docs/chat-prompt.md) and add your draft. If you want a voice or evidence check, include the sample or evidence in the same message.

## Worked examples

### Polish technical docs without changing instructions

**Draft**

```markdown
## Queue recovery

It is highly recommended that you run `deployctl status --region eu-west-1` prior to initiating a restart. See the [queue runbook](./runbooks/queue.md#restart) for the restart procedure.
```

**Humanizer**

```markdown
## Queue recovery

We strongly recommend running `deployctl status --region eu-west-1` before restarting. Follow the restart procedure in the [queue runbook](./runbooks/queue.md#restart).
```

The edit preserves the recommendation, command, heading, and link destination in the original Markdown. [Original prompt](evals/comparison/PROMPTS.md#h03-markdown-instructions) · [Recorded output](evals/comparison/candidate.md#h03)

### Get an editorial audit

**Draft**

> We are thrilled to announce a pivotal milestone in the history of reports. PDF reports now include page numbers. This changes everything.

**Humanizer's findings**

- “We are thrilled to announce a pivotal milestone in the history of reports” delays the news and overstates the change. Open with the sentence about page numbers.
- “This changes everything” makes a broad claim without telling readers what changes for them. End with the concrete update.

Ask for an audit when you want exact quotes and specific fixes for review. [Recorded audit](evals/comparison/candidate.md#h11)

## Voice profile

One AI draft, three illustrative edits. Each keeps the same release details.

**Original AI draft**

> We’re excited to announce a major step forward in how teams share their work. Starting April 15, the default expiration for review links in new workspaces will be seven days from creation. Existing workspaces will keep their current settings. Workspace admins can change the default in Settings → Sharing, giving teams more flexibility and control over how they collaborate.

**Humanized**

> Starting April 15, review links in new workspaces expire seven days after you create them. Workspace admins can change that default in Settings → Sharing. Existing workspaces keep their current settings.

**Humanized · Voice 1**

> Say you create a review link on April 16 in a new workspace. With the default settings, it expires on April 23. The seven-day default starts April 15. If you’re a workspace admin, you can change it in Settings → Sharing. Existing workspaces keep their current settings.

**Humanized · Voice 2**

> The default expiration for review links in new workspaces is seven days from creation, effective April 15. Existing workspaces retain their current settings. Workspace admins can override the default in Settings → Sharing.

Paste a writing sample to match your voice for one edit, or give Plainspoken several samples to build a profile you can reuse. [Voice matching instructions](skills/humanizer/references/voice-profiles.md) · [Recorded tests](evals/comparison/RESULTS.md#results-by-case)

## Evidence checks

### Check a release note against a Git diff

A Git diff shows which lines changed in the code. Use this check when a release note, changelog, or PR description makes a claim about what changed. Plainspoken compares the claim with the patch and flags contradictions or gaps. If you ask for a rewrite, it corrects claims the patch can resolve. That can catch a factual mistake that was already in the draft.

Paste the patch with the draft, or point the agent to the branch or commits to inspect. Name the target version and environment if they matter. Ordinary writing edits work from your draft alone.

```text
$humanizer Check the 2.7 draft in examples/upload-retries.md against its patch
and test excerpt, then polish it. Put the evidence notes after the revised copy.
```

**Draft**

> All failed uploads retry automatically in 2.7.

**Evidence from `upload-policy.ts`**

```diff
@@ -9,3 +9,4 @@
 export function automaticRetriesAfterFailure(sizeMB: number): number {
-  return 0;
+  if (sizeMB > 50) return 0;
+  return 2;
 }
```

The test excerpt expects two automatic retries at 50 MB and zero at 51 MB. Zero automatic retries means the operator retries manually.

**Humanizer**

> In 2.7, failed uploads of 50 MB or less retry automatically up to twice. Uploads over 50 MB require a manual retry.
>
> **Review note**
>
> The change to `automaticRetriesAfterFailure` in `upload-policy.ts` sets the 50 MB limit. The test excerpt documents the expected behavior at 50 MB and 51 MB. The supplied evidence contains no test-run result.

[Full example with patch and test excerpt](examples/upload-retries.md) · [Recorded output](evals/comparison/candidate.md#h05)

A patch can show the behavior at that revision. A test excerpt shows what it expects. A recorded test run or deployment log can support claims about a specific run or environment. In a separate case, the implementation limited live previews to enrolled accounts, and the deployment log covered staging. The revision kept the preview restriction and marked production availability as unverified. [Staging example and output](evals/comparison/candidate.md#h06)

### Check research claims against your sources

Ask for an evidence check when the draft makes claims you want to verify before pasting it into a report. Paste the relevant excerpts or identify the sources the agent should read.

```text
$humanizer Check the draft in examples/reminder-pilot.md against its two sources,
then humanize it for a report. Keep the footnotes and add brief review notes.
```

**Draft**

```markdown
The pilot represents a pivotal milestone in reducing missed appointments. SMS reminders caused the missed-appointment rate to fall from 11% to 8% across four clinics.[^pilot]

[^pilot]: Pilot evaluation, Table 2.
```

**Evidence**

- The pilot evaluation reports 11% in the four weeks before reminders began and 8% in the four weeks after. It used no comparison group.
- The June clinic change log records that two clinics changed their booking hours during follow-up.

**Humanizer**

```markdown
Across four clinics, the missed-appointment rate fell from 11% in the four weeks before SMS reminders began to 8% in the four weeks after. The evaluation had no comparison group.[^pilot] Two clinics also changed their booking hours during the follow-up period.[^booking]

[^pilot]: Pilot evaluation, Table 2.
[^booking]: Clinic change log, June.
```

The review note explains why the copy reports an observed drop and leaves causation open. A check-only request returns the findings without rewriting the text. [Full source notes](examples/reminder-pilot.md) · [Recorded output and review note](evals/research-evidence/RESULTS.md#r01) · [Citation-only audit](evals/research-evidence/RESULTS.md#r02)

## What the tests found

The 0.2.0 skill passed all seven research evidence and regression cases in one fresh Codex agent run. The cases cover causal wording, swapped citations, conflicting counts, missing sources, copy-only output, plain humanizing, and the release-note check. [Prompts, rubric, and recorded replies](evals/research-evidence/RESULTS.md)

Before adding the research evidence check, we gave each setup the same 20 synthetic prompts and scored one reply per prompt against the repo’s rubric.

| Setup | Passed | Partial | Failed |
| --- | ---: | ---: | ---: |
| This Humanizer | 19 | 1 | 0 |
| Upstream editing skill v4.0.0 | 15 | 4 | 1 |
| Plain Codex prompt | 15 | 4 | 1 |

All three produced the same final sentence in the basic CSV rewrite and found the same gaps in the supplied release evidence. This skill kept a Markdown recommendation as a recommendation, gave specific fixes in its audits, and linked each proposed voice habit to the samples that supported it. [Case-by-case results and outputs](evals/comparison/RESULTS.md)

In a separate eight-case test of research briefs and documentation, one blinded model reviewer found this skill's copy easier to paste on **5 cases**, preferred the plain prompt on **2**, and called **1** a tie. In the research brief, this skill kept the 11% and 8% rates beside the caveats about the missing comparison group and changed booking hours. [Research and documentation results](evals/docs-workflows/RESULTS.md)

These tests use synthetic tasks and a single response per setup per task. The 20-case comparison was scored with the setup names visible. The voice cases show examples of profile use and creation. They leave voice fidelity across writers and models unmeasured. [Manual cases](evals/CASES.md) · [Earlier forward test](evals/RESULTS.md)

## Install as a plugin

Plainspoken uses the same Humanizer skill in Codex and Claude Code. Run the GitHub commands below once the repo is public. To try a local checkout, open a terminal at the repo root and use `.` in place of `KARTHI3106/plainspoken`.

### Codex plugin

```sh
codex plugin marketplace add KARTHI3106/plainspoken
codex plugin add plainspoken@plainspoken-skills
```

In the desktop app, open **Plugins**, select the **Plainspoken Skills** marketplace, and install **Plainspoken**. In a new chat, select the Humanizer skill from the `$` picker. [Codex marketplace documentation](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)

### Claude Code plugin

```sh
claude plugin marketplace add KARTHI3106/plainspoken
claude plugin install plainspoken@plainspoken-skills
```

Start a Claude Code session and invoke `/plainspoken:humanizer`. You can also use `/plugin marketplace add KARTHI3106/plainspoken` inside Claude Code and install the plugin from the **Discover** tab. [Claude Code marketplace documentation](https://code.claude.com/docs/en/plugins/create-marketplace)

The GitHub-hosted marketplace is a source users add themselves. Listings in the official plugin directories go through separate submission and review.

### Submit to a public directory

For OpenAI, upload a skills-only ZIP in the [OpenAI Plugins dashboard](https://platform.openai.com/plugins). Put `plugin.json`, `skills/`, and `assets/` at the archive root. Select your verified developer identity, run the package checks, and submit for review. [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission)

For Claude, start at the [Anthropic directory portal](https://claude.ai/directory/manage). The Claude package uses `.claude-plugin/plugin.json`, `skills/`, and `assets/` at its root. Follow the portal's upload or source instructions for your account. [Anthropic submission guidance](https://github.com/anthropics/claude-plugins-official#third-party-plugins)

## Use it

| Request | Example |
| --- | --- |
| Research notes to report | `$humanizer Turn these notes and sources into a Markdown section for my report. Keep the citations and caveats. Return only the section.` |
| Check research evidence | `$humanizer Check these claims against the attached sources. Flag mismatched citations and missing caveats. Leave the draft untouched.` |
| Humanize | `$humanizer Edit this draft for my teammates. Keep the tone informal.` |
| Generate and humanize | `$humanizer Draft a short team update from these notes, then humanize it before returning it.` |
| Edit an earlier reply | `$humanizer Humanize your previous reply and keep the technical details.` |
| Audit | `$humanizer Audit this draft. Quote any passages that sound formulaic and explain why.` |
| Apply a voice | `$humanizer Edit this tutorial in the voice of the writing sample below.` |
| Create a profile | `$humanizer Create a reusable voice profile from these writing samples.` |
| Check release claims | `$humanizer Check the draft in examples/upload-retries.md against its patch and test excerpt, then polish it.` |

The examples use the Codex `$` picker. In other agents, ask for Humanizer by name. Paste a draft or give your agent a file path. To match a voice, choose a [built-in profile](skills/humanizer/references/voice-profiles.md) or paste a separate writing sample. For an evidence check, share the sources you want used. For a release note, include the version or environment when you know it.

## Sources

The editing cues draw on [Wikipedia's Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), its [markup section](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing#Markup_irregularities), and [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup).
