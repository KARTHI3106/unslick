# Evaluation results

The reports describe the tasks, scoring rules, and observed results. The input manifests record the exact files used for the runs they cover.

Earlier runs use the former project name Plainspoken and the former skill name `humanizer`. Unslick 0.5.6 uses `unslick` as the skill name. The archived prompts, replies, and manifests retain the names they used at the time.

In the first four-way run, Unslick and both other skills met the meaning and format requirements on **12/12** synthetic editing tasks. The plain prompt met them on **11/12**. Its handoff kept the 11 a.m. cutoff but dropped “tomorrow.” Two blinded model graders agreed on all 51 replies, including the three separate source checks. [Protocol, replies, and blind grades](../evals/editorial-v1/RESULTS.md)

Unslick met **2/3** source-check requirements in that first run. It corrected a research paragraph while leaving some changes implicit in the evidence notes. After clarifying the instructions, both blinded graders passed the 0.5.1 candidate on **12/12** editing tasks and **3/3** source checks. They disagreed about whether the same plain-prompt handoff should pass. The benchmark checks task fidelity in one model family. Reader preference and voice fit await human review. [Retest results](../evals/editorial-v1/retest-0.5.1/RESULTS.md) · [How to reproduce the evaluation](../evals/editorial-v1/REPRODUCE.md) · [Local release checks](release-validation.md)

Earlier runs and their limits remain in the evaluation records. [0.4.0 paired results and input provenance](../evals/editorial-v04/RESULTS.md) · [0.3.0 results and historical rubric corrections](../evals/editorial-v03/RESULTS.md) · [Research and documentation results](../evals/docs-workflows/RESULTS.md)

In a separate restraint test on eight public-domain human excerpts, the 0.5.3 candidate left **11/12** clean replies exact and made **12/12** small repairs exactly across three runs. A short editorial checklist matched both counts. The candidate still rewrote a longer, already-clear tutorial in a separate known-case check. [Restraint protocol, replies, and results](../evals/editorial-restraint/RESULTS.md)

The 0.5.5 technical-editing follow-up passed **12/12** original editorial tasks and **4/4** new AI draft edits. It made fewer changes on the older technical writing examples and still rewrote the clear tutorial. On fresh longer human excerpts it returned **0/4** verbatim. [Technical editing follow-up](../evals/editorial-pattern-fix/RESULTS.md)

The release-diff example comes from H05, a synthetic task with the patch and test excerpt supplied to every setup. Unslick, the comparison skill, and the plain prompt all corrected the cutoff in the recorded run. [H05 and the other cases](../evals/comparison/RESULTS.md#results-by-case)
