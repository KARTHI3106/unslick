# Editorial benchmark results

This is the first, frozen 0.5.0 release-candidate run. Four initially fresh agent sessions answered 12 matched synthetic tasks, one reply per task and setup. All four sessions received the same fixed shuffled batch. A fifth fresh Plainspoken session answered three source-verification tasks. There were 51 scheduled replies and all were captured.

Two fresh model graders scored the same anonymized replies separately before seeing labels. Both correctly classified all five controls and agreed on the verdict and drift flags for all 51 replies. The sessions inherited the same model configuration. Exact model and reasoning IDs, token use, and response latency were unavailable. [Protocol summary](PROTOCOL.md) · [Input hashes](INPUTS.json) · [Anonymous packet](blind.json) · [Primary grades](grades.json) · [Agreement grades](grades-agreement.json) · [Objective labels](model-labels.json)

## Ordinary editing and preservation

| Condition | Scheduled | Complete | Pass | Fail | Inconclusive | Meaning drift | Format drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Plainspoken 0.5.0](runs/plainspoken.json) | 12 | 12 | 12 | 0 | 0 | 0 | 0 |
| [Blader Humanizer v4.0.0](runs/blader.json) | 12 | 12 | 12 | 0 | 0 | 0 | 0 |
| [Peter Yang's no-ai-slop](runs/no-ai-slop.json) | 12 | 12 | 12 | 0 | 0 | 0 | 0 |
| [Plain task prompt](runs/plain.json) | 12 | 12 | 11 | 1 | 0 | 1 | 0 |

Every setup passed E01–E11. On E12, the plain prompt kept the 11 a.m. cutoff but omitted the word “tomorrow,” leaving the pickup day unspecified. All three skill instructions produced replies that anchored the handoff to tomorrow. The three skills tied on the task requirements.

## Explicit source verification

| Case | Outcome | What the reply did |
| --- | --- | --- |
| S01 | Pass | Distinguished appointment counts from rates and explained the limits on causal and subgroup claims. |
| S02 | Fail | Corrected the report copy, including the unit, source attribution and uncontrolled changes. The evidence notes did not name the draft's wrong citation and “otherwise unchanged shifts” claim explicitly. |
| S03 | Pass | Kept the release scope and separated the implementation's 24-hour window, the test's 48-hour expectation, and the missing test-run result. |

The candidate passed 2/3 source-verification tasks and missed the frozen objective gate. Both graders agreed on the failed case. The original replies and grades are retained. [Source-verification replies](runs/evidence.json) · [Case checks](checks.json) · [Patched candidate retest](retest-0.5.1/RESULTS.md)

This run measured whether the replies preserved meaning and met format requirements. It used 12 purpose-built comparative tasks, one writing model family, and one reply per task. Naturalness and voice preferences await independent human ballots. Within-batch carryover and variation across model calls remain possible.
