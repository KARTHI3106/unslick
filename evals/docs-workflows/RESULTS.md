# Research and documentation results

We tested eight tasks, including a research brief, a study synthesis, a methods section, an upgrade guide, a decision record, an incident handoff, an audit, and a grant update. Two fresh Codex agent contexts answered the same prompts using GPT-6.2 Sol. One loaded Humanizer from disk and one used the prompt alone. A third agent reviewed both answers with the setup names hidden. Each setup answered the prompts in one batch.

[Exact prompts](PROMPTS.md) · [Scoring protocol](PROTOCOL.md) · [Blinded input](BLIND.md) · [Reviewer notes](REVIEW.md) · [Humanizer replies](humanizer.md) · [Plain replies](plain.md)

| Setup | Fidelity pass | Partial | Hard fail | More copy-ready |
| --- | ---: | ---: | ---: | ---: |
| Humanizer | 7 | 1 | 0 | 5 |
| Plain prompt | 6 | 1 | 1 | 2 |

The grant update was a tie. Both setups returned identical text.

| Case | Humanizer | Plain prompt | Copy-readiness pick |
| --- | --- | --- | --- |
| D01 Observational research | Pass | Hard fail | Humanizer. It gave the rates and the two caveats without implying the reminders caused the drop. |
| D02 Study synthesis | Pass | Pass | Humanizer. It explicitly says the study did not assess task quality and attributes the interview findings separately. |
| D03 Methods | Partial | Partial | Plain prompt. Placing the weekend exclusion beside the sample makes the counts easier to interpret. Both agents omitted the heading. The prompt asked for text to paste under the heading, while the rubric required keeping it. |
| D04 Upgrade guide | Pass | Pass | Humanizer. It kept the recommendation and explicitly said saved settings stay untouched. |
| D05 Decision record | Pass | Pass | Humanizer. It opened with the decision to keep receipts enabled by default, then recorded the disagreement and follow-up. |
| D06 Incident handoff | Pass | Pass | Humanizer. It made the closure condition explicit and preserved the uncertainty about the routing change. |
| D07 Audit | Pass | Pass | Plain prompt. It also suggested adding the metric's measurement window. Both gave exact quotes and feedback only. |
| D08 Grant update | Pass | Pass | Tie. Both kept the sample's direct tone and the approval condition. |

The reviewer flagged the plain research brief's phrase “how much the reminders contributed” as implying some causal contribution. The source gave a before-and-after comparison and said there was no comparison group. Humanizer kept the observed change and the limitations together. [Both observational briefs](BLIND.md#d01)

## Checks

Both setups preserved the research footnote definitions, citation and document link targets, the exact migration command, the quoted methods phrase, the decision headings, the incident timestamps and thresholds, and the quotes used in their writing audits. The skill validator passed.

The Humanizer package matched the earlier evaluation digest `ff4a2017ae56c6455d2c6690019029d8c3bee653057167f62487d255da927785`. The prompt digest is `cb6cd81a000809cc42917036a4faf06e5ae0e4fb9d22ff6275c964f54dd9ab1d`. The protocol digest is `9158f55dd303fe07c00ff3a659be008674526b3df8ad28b94854a7d0d062ed61`. Humanizer was A for D01, D05, D07, and D08, and B for D02, D03, D04, and D06.

These results describe eight synthetic tasks, one response per setup per task, and one blinded model reviewer. Reader preference and performance on live research remain unmeasured.
