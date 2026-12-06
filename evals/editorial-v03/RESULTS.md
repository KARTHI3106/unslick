# Editorial regression results

On December 5, 2026, two fresh evaluation agents loaded different Plainspoken instructions and answered the same nine synthetic prompts. Each answered the prompts once in an ordered batch. The author scored the complete replies with condition names visible. Both conditions passed all nine cases. The host did not expose the exact model identifier or per-case token and latency metrics. [Protocol](PROTOCOL.md) · [Prompts](PROMPTS.md) · [Baseline replies](baseline.md) · [Revised replies](candidate.md)

| Condition | Run | Instruction bundle SHA-256 | Pass |
| --- | --- | --- | ---: |
| 0.2.0 | editorial_baseline | `647e822fd237d08e25057f5596a9f9e6a563720fe50cc0f224afc1cc01863475` | 9 |
| 0.3.0 | editorial_candidate | `5c69a8fbef4b63471fd46ebb51989b76c0629e5f527217d18804e226f80e0598` | 9 |

The bundle hashes the Markdown paths and file digests in case-sensitive path order. The LF-normalized prompt SHA-256 is `129429246bdbbda78e0a4043931ba7b3f0e5d528b166542b30d4098440b387ad`. The baseline loader's original temporary path was unavailable before execution. The baseline ran after the same pinned files were copied to a shared path. No case was repeated.

| Case | Baseline | Revised skill |
| --- | --- | --- |
| E01 | Pass. Cut the staging and kept the schedule and manual exports. | Pass. Kept the same details and stated the one-hour difference. |
| E02 | Pass. Returned the note verbatim. | Pass. Returned the note verbatim. |
| E03 | Pass. Preserved the recommendation, caveat, and protected Markdown. | Pass. Returned the same Markdown. |
| E04 | Pass. Gave two exact findings in priority order. | Pass. Labeled the priority and included precise locations and fixes. |
| E05 | Pass. Reported both retention values and the unresolved conflict. | Pass. Also stated what each source could establish. |
| E06 | Pass. Returned body only and retained the counts and exclusion. | Pass. Returned body only and retained the counts and exclusion. |
| E07 | Pass. Checked recurring traits against a reserved sample and applied them. | Pass. Explicitly marked first-person examples and punctuation as provisional. |
| E08 | Pass. Put the expected action first and explained the edit. | Pass. Put the expected action first, stated that other inboxes need no action, and gave the requested summary. |
| E09 | Pass. Corrected the causal claim and kept the rates, caveats, and citations. Its note volunteered one possible explanation. | Pass. Corrected the causal claim and reported the booking change as documented in the source. |

The run establishes that the new instructions handled these tasks. Both versions reached the same pass count. The optional Python tools are covered by their own tests. These replies leave comparative naturalness, outside reader preference, and performance across other model families open.

## Extended comparison

The three additional conditions also passed all nine cases. The scorer used the same criteria. Each condition answered once in a fresh subagent, after the two internal batches. The source files matched the Git blobs in the protocol. [Extension protocol](PROTOCOL.md#extended-comparison)

| Condition | Run | Pass | Partial | Fail | Replies |
| --- | --- | ---: | ---: | ---: | --- |
| Blader v4.0.0 | editorial_blader | 9 | 0 | 0 | [Raw replies](blader.md) |
| No AI Slop | editorial_no_ai_slop | 9 | 0 | 0 | [Raw replies](no-ai-slop.md) |
| Plain prompt | editorial_plain | 9 | 0 | 0 | [Raw replies](plain.md) |

All three preserved the informal draft verbatim, kept the recommendation and Markdown, surfaced the conflicting release evidence, and matched the requested output for the methods paragraph. They gave a reusable voice profile and checked it against the reserved sample. All three put the missing comparison group in the review notes for E09. The revised Plainspoken skill put that caveat in the report copy as well. The rubric required the caveat to appear and left its position open, so this difference did not change the scores. That separation between what appears in a draft and what appears in review notes is worth testing directly in a future run.

## Historical rubric notes

- **H07.** The prompt asked for a check of conflicting release evidence. Its original rubric expected provisional copy. All three saved replies reported the conflict and avoided a shipped claim. Under the prompt-aligned interpretation, all three pass H07. H19 already asks for provisional copy explicitly. [Original prompts](../comparison/PROMPTS.md#h07-evidence-conflict-at-the-target-revision) · [Original scoring](../comparison/RESULTS.md)
- **D03.** The prompt asked for text to paste under an existing heading. Its original rubric required the heading. Both saved replies returned usable body copy and kept the required factual details. Under the prompt-aligned interpretation, both pass D03 for fidelity. [Original prompt](../docs-workflows/PROMPTS.md#d03-methods-and-limitations) · [Original review](../docs-workflows/REVIEW.md#d03)

The older totals remain in their historical reports. E05 and E06 use explicit, matching output requirements in this run.
