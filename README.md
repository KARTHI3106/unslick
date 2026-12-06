# Unslick

Unslick edits AI-sounding drafts into natural prose. It cuts filler, inflated claims, and formulaic phrasing while keeping your meaning and voice.

[Install the skill](#install-with-the-skills-cli) · [Install as a plugin](#install-as-a-plugin) · [Build from source](#build-from-source) · [Voice profile](#voice-profile) · [Evidence checks](#evidence-checks) · [Test results](#what-the-tests-found)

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

Unslick makes the smallest edit that helps the reader, then checks the result against the draft. It preserves useful emphasis, exact terms, and deliberate changes in rhythm. The guide covers 28 patterns and shows when to keep the original wording. [Writing pattern guide](skills/unslick/references/writing-patterns.md)

## Quick try

After installation, open a new session in your project. Select `unslick` for a standalone installation or `unslick:unslick` for a plugin installation. Paste a draft with your request.

```text
$unslick Make this sound natural. Return only the revised text.

Before getting into the details, it's worth noting that exports run at noon.
```

[Recorded plain-edit example](evals/comparison/candidate.md#h10)

## Install with the Skills CLI

Unslick is a portable [Agent Skill](https://agentskills.io/specification) for Claude Code, Codex, and other compatible agents. They load the same [skill folder](skills/unslick/SKILL.md), including its references and editorial presets.

With Node.js 22.20 or later, run this from the project that should receive the skill.

```sh
npx skills add KARTHI3106/unslick
```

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

For a chat tool without skill loading, paste the [standalone Unslick prompt](docs/chat-prompt.md) and add your draft. If you want a voice or evidence check, include the sample or evidence in the same message.

## Worked examples

### Polish technical docs without changing instructions

**Draft**

```markdown
## Queue recovery

It is highly recommended that you run `deployctl status --region eu-west-1` prior to initiating a restart. See the [queue runbook](./runbooks/queue.md#restart) for the restart procedure.
```

**Unslick**

```markdown
## Queue recovery

We strongly recommend running `deployctl status --region eu-west-1` before restarting. Follow the restart procedure in the [queue runbook](./runbooks/queue.md#restart).
```

The edit preserves the recommendation, command, heading, and link destination in the original Markdown. [Original prompt](evals/comparison/PROMPTS.md#h03-markdown-instructions) · [Recorded output](evals/comparison/candidate.md#h03)

### Get an editorial audit

**Draft**

> We are thrilled to announce a pivotal milestone in the history of reports. PDF reports now include page numbers. This changes everything.

**Unslick's findings**

- “We are thrilled to announce a pivotal milestone in the history of reports” delays the news and overstates the change. Open with the sentence about page numbers.
- “This changes everything” makes a broad claim without telling readers what changes for them. End with the concrete update.

Ask for an audit when you want exact quotes and specific fixes for review. [Recorded audit](evals/comparison/candidate.md#h11)

## Voice profile

### Editorial presets

Unslick includes five editorial presets for structure, emphasis, or tone. Below are an AI draft, a standard edit, and two preset variations that keep the same release details.

**Original AI draft**

> We’re excited to announce a major step forward in how teams share their work. Starting April 15, the default expiration for review links in new workspaces will be seven days from creation. Existing workspaces will keep their current settings. Workspace admins can change the default in Settings → Sharing, giving teams more flexibility and control over how they collaborate.

**Humanized**

> Starting April 15, review links in new workspaces expire seven days after you create them. Workspace admins can change that default in Settings → Sharing. Existing workspaces keep their current settings.

**Humanized · Variation 1**

> Say you create a review link on April 16 in a new workspace. With the default settings, it expires on April 23. The seven-day default starts April 15. If you’re a workspace admin, you can change it in Settings → Sharing. Existing workspaces keep their current settings.

**Humanized · Variation 2**

> The default expiration for review links in new workspaces is seven days from creation, effective April 15. Existing workspaces retain their current settings. Workspace admins can override the default in Settings → Sharing.

### Personal voice profiles

Paste a writing sample for a one-off style match. To reuse your voice, supply several samples and ask Unslick to build a Markdown profile of recurring habits, such as how you explain a constraint or finish a paragraph. Set one sample aside to see which traits hold up on fresh material. The profile cites examples for its traits and marks habits that need more evidence. Ask Unslick to save the profile if you want a file you can use again. Apply or update it by request. [Voice matching instructions](skills/unslick/references/voice-profiles.md) · [Recorded profile check](evals/editorial-v03/candidate.md#e07)

## Evidence checks

An ordinary rewrite preserves the claims already in your draft. When you ask for an evidence check, Unslick also compares those claims with the sources you provide and flags any that the sources leave open. If you ask for an edit, it can correct claims the sources resolve.

### Check a release note against a Git diff

A Git diff shows which lines changed in the code. Use this check when a release note, changelog, or PR description makes a claim about what changed. Unslick compares the claim with the patch and flags contradictions or gaps. If you ask for a rewrite, it corrects claims the patch can resolve. That can catch a factual mistake that was already in the draft.

Paste the patch with the draft, or point the agent to the branch or commits to inspect. Name the target version and environment if they matter. Ordinary writing edits work from your draft alone.

```text
$unslick Check the 2.7 draft in examples/upload-retries.md against its patch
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

**Unslick**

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
$unslick Check the draft in examples/reminder-pilot.md against its two sources,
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

**Unslick**

```markdown
Across four clinics, the missed-appointment rate fell from 11% in the four weeks before SMS reminders began to 8% in the four weeks after. The evaluation had no comparison group.[^pilot] Two clinics also changed their booking hours during the follow-up period.[^booking]

[^pilot]: Pilot evaluation, Table 2.
[^booking]: Clinic change log, June.
```

**Evidence notes**

- Replaced “SMS reminders caused” with an observed before-and-after change. The pilot evaluation had no comparison group.
- Added the booking-hours change to the report. The June clinic change log documents it at two clinics during follow-up.

A check-only request returns findings and leaves the draft untouched. [Full source notes](examples/reminder-pilot.md) · [Recorded output and review note](evals/research-evidence/RESULTS.md#r01) · [Citation-only audit](evals/research-evidence/RESULTS.md#r02)

## What the tests found

The reports describe the tasks, scoring rules, and observed results. The input manifests record the exact files used for the runs they cover.

In the first four-way run, Unslick and both other skills met the meaning and format requirements on **12/12** synthetic editing tasks. The plain prompt met them on **11/12**. Its handoff kept the 11 a.m. cutoff but dropped “tomorrow.” Two blinded model graders agreed on all 51 replies, including the three separate source checks. [Protocol, replies, and blind grades](evals/editorial-v1/RESULTS.md)

Unslick met **2/3** source-check requirements in that first run. It corrected a research paragraph while leaving some changes implicit in the evidence notes. After clarifying the instructions, both blinded graders passed the 0.5.1 candidate on **12/12** editing tasks and **3/3** source checks. They disagreed about whether the same plain-prompt handoff should pass. The benchmark checks task fidelity in one model family. Reader preference and voice fit await human review. [Retest results](evals/editorial-v1/retest-0.5.1/RESULTS.md) · [How to reproduce the evaluation](evals/editorial-v1/REPRODUCE.md) · [Local release checks](docs/release-validation.md)

Earlier runs and their limits remain in the evaluation records. [0.4.0 paired results and input provenance](evals/editorial-v04/RESULTS.md) · [0.3.0 results and historical rubric corrections](evals/editorial-v03/RESULTS.md) · [Research and documentation results](evals/docs-workflows/RESULTS.md)

In a separate restraint test on eight public-domain human excerpts, the 0.5.3 candidate left **11/12** clean replies exact and made **12/12** small repairs exactly across three runs. A short editorial checklist matched both counts. The candidate still rewrote a longer, already-clear tutorial in a separate known-case check. [Restraint protocol, replies, and results](evals/editorial-restraint/RESULTS.md)

The 0.5.5 technical-editing follow-up passed **12/12** original editorial tasks and **4/4** new AI draft edits. It made fewer changes on the older technical writing examples and still rewrote the clear tutorial. On fresh longer human excerpts it returned **0/4** verbatim. [Technical editing follow-up](evals/editorial-pattern-fix/RESULTS.md)

## Optional local checks

**Literal comparison** flags changed literals such as numeric values, dates, links, quotations, and code. The same literal can carry a different meaning. “Accounts created before May 4 need to rotate their tokens” and “Accounts need to rotate their tokens by May 4” both contain “May 4.” Review what the date qualifies, what each citation supports, and how the claim is phrased.

**Mechanical cue scan** locates punctuation, formatting, chat wrappers, and selected stock phrases in a draft. The scanner skips Markdown code and explicit blockquotes. Use it to locate passages for review. Context determines whether a cue merits a change, including rhetorical patterns such as repeated endings and forced triads.

```sh
python skills/unslick/scripts/compare_literals.py original.md revised.md
python skills/unslick/scripts/scan_cues.py draft.md
```

## Install as a plugin

Unslick ships two plugin packages from the same skill. The GitHub commands install the version published on the repository's default branch. To try changes in a local checkout, run your host's marketplace command from that checkout and use `.` as the source.

### Codex plugin

```sh
codex plugin marketplace add KARTHI3106/unslick
codex plugin add unslick@unslick-skills
```

To install from your local checkout, run these commands from the repo root.

```sh
codex plugin marketplace add .
codex plugin add unslick@unslick-skills
```

If Codex says the plugin was not found, run `codex plugin marketplace list` to see which source it registered. A checkout or GitHub snapshot from before the rename registers `plainspoken-skills`. Use the local commands above with a checkout that contains the Unslick rename, or add the GitHub source once its default branch contains the rename.

In a new Codex session, select `unslick:unslick` from the skill picker. You can also install Unslick from the **Unslick Skills** marketplace in the desktop app's **Plugins** view. [Marketplace install commands](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)

### Claude Code plugin

Run these commands inside Claude Code.

```text
/plugin marketplace add KARTHI3106/unslick
/plugin install unslick@unslick-skills
```

Start a new session and invoke `/unslick:unslick`. [Claude Code marketplace documentation](https://code.claude.com/docs/en/plugins/create-marketplace)

The GitHub-hosted marketplace is a source users add themselves. Listings in the official plugin directories go through separate submission and review.

Version 0.5.6 names the standalone skill `unslick`. After upgrading an earlier build, open a new session and select `unslick` or the plugin skill `unslick:unslick`.

## Build from source

Use Git and Python 3.12 or later. If you have the repository on disk, start from its root and skip the first two commands. The tests and package builder use the Python standard library.

```sh
git clone https://github.com/KARTHI3106/unslick.git
cd unslick
python -B -m unittest discover -s tests
python -B scripts/build_plugins.py
```

The builder writes `unslick-openai-<version>.zip` and `unslick-claude-<version>.zip` to `dist/` and checks that the archives contain the expected files. Pass `--output-dir` to write the packages elsewhere. [Version history](CHANGELOG.md)

### Submit to a public directory

For OpenAI, upload a skills-only ZIP in the [OpenAI Plugins dashboard](https://platform.openai.com/plugins). Put `plugin.json`, `skills/`, and `assets/` at the archive root. Select your verified developer identity, run the package checks, and submit for review. [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission)

For Claude's official directory, submit the GitHub repo URL for the bundle through the [Anthropic directory portal](https://claude.ai/directory/manage). Check the directory's license and data handling requirements before submission. [Anthropic submission guide](https://code.claude.com/docs/en/plugins/publish#submit-to-anthropics-directory)

## Use it

| Request | Example |
| --- | --- |
| Research notes to report | `$unslick Turn these notes and sources into a Markdown section for my report. Keep the citations and caveats. Return only the section.` |
| Check research evidence | `$unslick Check these claims against the attached sources. Flag mismatched citations and missing caveats. Leave the draft untouched.` |
| Humanize | `$unslick Edit this draft for my teammates. Keep the tone informal.` |
| Request a deeper edit | `$unslick Reorganize this announcement so the action comes first. Add a short summary of your changes.` |
| Generate and humanize | `$unslick Draft a short team update from these notes, then humanize it before returning it.` |
| Edit an earlier reply | `$unslick Humanize your previous reply and keep the technical details.` |
| Audit | `$unslick Audit this draft. Quote any passages that sound formulaic and explain why.` |
| Apply a voice | `$unslick Edit this tutorial in the voice of the writing sample below.` |
| Create a profile | `$unslick Create a reusable voice profile from these writing samples.` |
| Check release claims | `$unslick Check the draft in examples/upload-retries.md against its patch and test excerpt, then polish it.` |

The examples use `$unslick` to invoke the skill. You can also ask for Unslick by name. Paste a draft or give your agent a file path. To match a voice, choose an editorial preset or paste a separate writing sample. For an evidence check, share the sources you want used. For a release note, include the version or environment when you know it. [Presets and sample guidance](skills/unslick/references/voice-profiles.md)

## Sources

The editing cues draw on [Wikipedia's Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), its [markup section](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing#Markup_irregularities), and [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup).
