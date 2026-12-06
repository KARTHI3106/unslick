# Plainspoken 0.5.1 retest results

The patched candidate met the frozen objective gate. It passed **12/12** editing tasks and **3/3** separate source-verification tasks with both blinded model graders. Both graders classified **5/5** controls as expected. Reader preference remains pending.

The retest collected 15 new Plainspoken replies in two fresh agent sessions and reused 36 frozen baseline replies from the original run. It used the same case text, order, controls, and scoring criteria. The sessions inherited the same model configuration. Exact runtime model, reasoning IDs and resource measurements were unavailable. [Retest plan](../RETEST.md) · [Input hashes](INPUTS.json) · [First run](../RESULTS.md)

| Condition | Complete replies | Primary grader passes | Second grader passes | Meaning drift by grader | Format drift |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Plainspoken 0.5.1](runs/plainspoken.json) | 12 | 12 | 12 | 0 / 0 | 0 |
| [Blader Humanizer v4.0.0](../runs/blader.json) | 12 | 12 | 12 | 0 / 0 | 0 |
| [Peter Yang's no-ai-slop](../runs/no-ai-slop.json) | 12 | 12 | 12 | 0 / 0 | 0 |
| [Plain task prompt](../runs/plain.json) | 12 | 12 | 11 | 0 / 1 | 0 |

The graders agreed on 50/51 trial verdicts and both scored all 15 candidate replies as passes. Their one disagreement was the plain prompt's E12 reply. A direct comparison confirmed the identical reply was reused and that it omits “tomorrow.” Both original graders in the first run and the second grader in the retest treated that omission as a meaning failure. The retest's primary grader passed the reply. The original grades are preserved. [Anonymous packet](blind.json) · [Primary grades](grades.json) · [Second grades](grades-agreement.json) · [Objective labels](model-labels.json)

## Source verification

| Case | Both graders | What the patched candidate delivered |
| --- | --- | --- |
| S01 | Pass | Separated counts from rates and explained what the appointment records could support. |
| S02 | Pass | Identified the incorrect citation and denominator, the staffing change omitted by the draft, and the unsupported causal claim in the evidence notes. |
| S03 | Pass | Kept the release scope and separated the conflicting implementation and test windows from any verified test-run result. |

S02 passed with both graders after the reference patch. It was the known failure used to guide the change. The retest addresses that regression and checks the other cases again. [Patched source replies](runs/evidence.json) · [Original source replies](../runs/evidence.json)

The grading measures task requirements on this synthetic suite. The two graders and the writing agents came from one model family, and the comparison still has one captured reply per task per setup for each pass. Two independent human readers still need to review the anonymous 0.5.1 packets. [Human reviewer instructions](../REVIEWERS.md)
