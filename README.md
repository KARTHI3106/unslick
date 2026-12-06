# Unslick

Unslick edits AI-sounding drafts into natural prose. It cuts filler, inflated claims, and formulaic phrasing while keeping your meaning and voice.

[Install](#install) · [Evidence checks](#evidence-checks) · [Voice profile](#voice-profile) · [Test results](#what-the-tests-found) · [Build from source](docs/install.md#build-from-source)

**Before**

> We’re excited to share a meaningful update to the team’s Friday routine. Starting next week, the design review moves to Thursdays at 2 p.m. so people who work a four-day week can join. Add your screenshots to the agenda by noon Thursday. If you’re still exploring an idea, a rough sketch is fine. This change reflects our ongoing commitment to a more inclusive and collaborative design process.

**After**

> Starting next week, design review moves to Thursdays at 2 p.m. so people who work a four-day week can join. Add your screenshots to the agenda by noon Thursday. A rough sketch is fine if you’re still exploring an idea.

## Evidence checks

A smoother sentence can make an overstatement sound more credible. For a wording-only edit, the draft is enough. When accuracy needs a pass too, give Unslick the sources behind the draft and ask for an evidence check. It can correct claims when the evidence supports a correction and flag what it can’t verify. Ask for findings only if you want to review them before changing the draft.

- **Release notes, changelogs, and PR descriptions** — use a Git diff to check what changed and who it affects. Add test results or deployment records for claims about what passed or where the change is live.
- **Research reports and summaries** — use cited passages or tables to check figures, restore missing caveats, and distinguish an observed change from a claim about what caused it.

### Check a release note against a Git diff

Here, 2.7 is the version of a fictional app that changed how it retries failed uploads.

A Git diff shows what changed in the code. Give Unslick the draft release note and the diff for the release you’re describing. It checks the draft’s claims against the code before polishing, then explains any corrections in a short note.

**Draft**

> All failed uploads retry automatically in 2.7.

**Patch for 2.7**

```diff
@@ -9,3 +9,4 @@
 export function automaticRetriesAfterFailure(sizeMB: number): number {
-  return 0;
+  if (sizeMB > 50) return 0;
+  return 2;
 }
```

The line marked `-` is the old rule. The lines marked `+` are the new rule. Before 2.7, the function returned zero automatic retries. In 2.7, the new `if` line keeps that behavior for uploads over 50 MB. In this app, zero automatic retries means the operator retries manually. That exception is why “all failed uploads” is too broad.

**Unslick**

> In 2.7, failed uploads of 50 MB or less retry automatically up to twice. Uploads over 50 MB require a manual retry.

The diff supports the corrected retry limit. The test excerpt shows what should happen at 50 MB and 51 MB. A test result would be needed to say those tests passed, and a rollout record would be needed to say where the change is live. [Full example with test excerpt](examples/upload-retries.md) · [Recorded rewrite and evidence note](evals/comparison/candidate.md#h05)

The same workflow can turn “SMS reminders caused the rate to fall” into a description of what a before-and-after study observed, with the study’s limitations and citations intact. [Worked research example](docs/usage.md#check-research-claims-against-your-sources)

## Install

### Claude Code

Run inside Claude Code.

```text
/plugin marketplace add KARTHI3106/unslick
/plugin install unslick@unslick-skills
```

Start a new session and invoke `/unslick:unslick`. [Claude Code marketplace docs](https://code.claude.com/docs/en/plugins/create-marketplace)

### Codex

Run in your terminal.

```sh
codex plugin marketplace add KARTHI3106/unslick
codex plugin add unslick@unslick-skills
```

Start a new session and select `unslick:unslick`. [Codex marketplace docs](https://learn.chatgpt.com/docs/developer-commands#codex-plugin-marketplace)

### Skills CLI

From the project where you want the standalone skill, run this and select your agent.

```sh
npx skills add KARTHI3106/unslick
```

Add `--global` for a user-wide install. Open a new session and select `unslick`. [Local install and troubleshooting](docs/install.md#install-from-a-local-checkout) · [Manual install and agent paths](docs/install.md#skills-cli-options)

## Quick try

After installation, open a new session in your project.

### Try it in Claude Code

If you installed the plugin, paste this into Claude Code. For a standalone skill install, use `/unslick` in place of `/unslick:unslick`.

```text
/unslick:unslick Make this sound natural and return only the revised text. "Before getting into the details, it's worth noting that exports run at noon."
```

### Try it in Codex

Type `$` to open the skill picker. Select `unslick:unslick` for the plugin or `unslick` for the standalone skill, then add this prompt.

```text
Make this sound natural. Return only the revised text.

Before getting into the details, it's worth noting that exports run at noon.
```

[Recorded plain-edit example](evals/comparison/candidate.md#h10)

## What it fixes

| Pattern | Before | After |
| --- | --- | --- |
| Slow opening | “Before we get into the details, it’s worth noting that exports now include a timestamp.” | “Exports now include a timestamp.” |
| Inflated significance | “The new dashboard marks a major milestone in operational visibility. It shows queue depth by region.” | “The dashboard shows queue depth by region.” |
| Abstract phrasing | “The upload of the report was performed by the support team.” | “The support team uploaded the report.” |
| Repeated rhythm | “We checked the logs. We checked the alerts. We checked the queue.” | “We checked the logs, alerts, and queue.” |
| Chat leftovers | “Happy to help! Your report is ready to download.” | “Your report is ready to download.” |

Unslick makes the smallest edit that helps the reader, then checks the result against the draft. It preserves useful emphasis, exact terms, and deliberate changes in rhythm. The guide covers 28 patterns and shows when to keep the original wording. [Writing pattern guide](skills/unslick/references/writing-patterns.md)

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

## What the tests found

In the first four-way run, Unslick and both comparison skills met the meaning and format requirements on **12/12** synthetic editing tasks. The plain prompt met them on **11/12**, and the graders later disagreed on the remaining case. In the source-check retest, both blinded model graders passed **3/3** tasks. These runs measure task fidelity within one model family. Reader preference and voice fit await human review. [Results, limitations, and reproduction steps](docs/evaluation.md)

[More worked examples and usage](docs/usage.md) · [Optional local checks](docs/usage.md#optional-local-checks) · [Release validation](docs/release-validation.md)

## Sources

The editing cues draw on [Wikipedia's Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), its [markup section](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing#Markup_irregularities), and [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup).

## License

[MIT](LICENSE)
