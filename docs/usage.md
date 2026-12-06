# Using Unslick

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

The edit preserves the recommendation, command, heading, and link destination in the original Markdown. [Original prompt](../evals/comparison/PROMPTS.md#h03-markdown-instructions) · [Recorded output](../evals/comparison/candidate.md#h03)

### Get an editorial audit

**Draft**

> We are thrilled to announce a pivotal milestone in the history of reports. PDF reports now include page numbers. This changes everything.

**Unslick's findings**

- “We are thrilled to announce a pivotal milestone in the history of reports” delays the news and overstates the change. Open with the sentence about page numbers.
- “This changes everything” makes a broad claim without telling readers what changes for them. End with the concrete update.

Ask for an audit when you want exact quotes and specific fixes for review. [Recorded audit](../evals/comparison/candidate.md#h11)

## Check research claims against your sources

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

A check-only request returns findings and leaves the draft untouched. [Full source notes](../examples/reminder-pilot.md) · [Recorded output and review note](../evals/research-evidence/RESULTS.md#r01) · [Citation-only audit](../evals/research-evidence/RESULTS.md#r02)

## Optional local checks

**Literal comparison** flags changed literals such as numeric values, dates, links, quotations, and code. The same literal can carry a different meaning. “Accounts created before May 4 need to rotate their tokens” and “Accounts need to rotate their tokens by May 4” both contain “May 4.” Review what the date qualifies, what each citation supports, and how the claim is phrased.

**Mechanical cue scan** locates punctuation, formatting, chat wrappers, and selected stock phrases in a draft. The scanner skips Markdown code and explicit blockquotes. Use it to locate passages for review. Context determines whether a cue merits a change, including rhetorical patterns such as repeated endings and forced triads.

```sh
python skills/unslick/scripts/compare_literals.py original.md revised.md
python skills/unslick/scripts/scan_cues.py draft.md
```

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

The examples use `$unslick` to invoke the skill. You can also ask for Unslick by name. Paste a draft or give your agent a file path. To match a voice, choose an editorial preset or paste a separate writing sample. For an evidence check, share the sources you want used. For a release note, include the version or environment when you know it. [Presets and sample guidance](../skills/unslick/references/voice-profiles.md)
