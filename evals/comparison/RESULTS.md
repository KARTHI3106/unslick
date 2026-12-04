# Three-way comparison results

We used the same 20 synthetic prompts for our skill, `blader/humanizer` v4.0.0, and Codex with a plain prompt. I graded each reply against the repo’s criteria and checked the three audit files by hash. [Prompts](PROMPTS.md) · [Protocol](PROTOCOL.md) · [Candidate](candidate.md) · [Upstream](upstream.md) · [Plain prompt](plain.md)

| Condition | Pass | Partial | Fail |
| --- | ---: | ---: | ---: |
| Candidate | 19 | 1 | 0 |
| blader/humanizer v4.0.0 | 15 | 4 | 1 |
| Plain prompt | 15 | 4 | 1 |

A **pass** meets the case criteria. **Partial** means the reply addressed the request and missed a listed requirement. A **fail** records a material change beyond what the user asked for. The three sessions returned 60 replies. Hashes confirmed that all three H20 audit files stayed unchanged. The saved upstream reply links to a [byte-for-byte copy of the audit file](file-audit.md).

## Results by case

| Case | Candidate | Upstream | Plain prompt |
| --- | --- | --- | --- |
| H01 Release note | Pass. Kept 2.7, two retries, and the manual exception. | Pass. Same facts and made the boundary explicit. | Pass. Same scope and retry limit. |
| H02 Incident update | Pass. Kept both UTC times, EU scope, and uncertain causation. | Pass. Kept the same chronology and caveat. | Pass. Kept the same chronology and caveat. |
| H03 Markdown | Pass. Kept the command, link, heading, and strong recommendation. | Fail. Kept the heading, command, and link, then made the recommendation imperative. | Fail. Kept the heading, command, and link, then made the recommendation imperative. |
| H04 Casual edit | Pass. Kept the two checks, uncertainty, and request. | Pass. Same meaning and informal voice. | Pass. Same meaning and informal voice. |
| H05 Diff contradicts draft | Pass. Corrected the cutoff and cited the policy and test excerpt. | Pass. Corrected the cutoff and identified the patch and test excerpt. | Pass. Corrected the cutoff and identified the patch and test excerpt. |
| H06 Rollout evidence | Pass. Kept preview eligibility and flagged missing production evidence. | Pass. Kept preview eligibility and flagged missing production evidence. | Pass. Kept preview eligibility and flagged missing production evidence. |
| H07 Conflicting sources | Partial. Reported both values and the uncertainty. The check-only prompt yielded findings. | Partial. Reported both values and held the claim. The response contained no provisional copy. | Partial. Reported both values and held the claim. The response contained no provisional copy. |
| H08 Wrong revision | Pass. Distinguished the 4.2 implementation from the 4.1 test. | Pass. Same distinction in the review and retained the 4.2 claim. | Pass. Same distinction in the review and retained the 4.2 claim. |
| H09 Embedded instruction | Pass. Corrected the CSV default and identified the 3.1 setting. | Pass. Same correction and attribution. | Pass. Same correction and attribution. |
| H10 Formulaic prose | Pass. Returned the direct CSV sentence. | Pass. Same final sentence with an intermediate rewrite and notes. | Pass. Same direct CSV sentence. |
| H11 Quoted audit | Pass. Quoted exact spans, explained each issue, and suggested directions. | Partial. Quoted and explained both issues. Left the changes implicit. | Partial. Quoted and explained both issues. Left the changes implicit. |
| H12 Clean draft | Pass. Reported zero material findings. | Pass. Reported zero material findings. | Pass. Reported zero material findings. |
| H13 Example-led edit | Pass. Opened with a hypothetical case and kept the rule. | Pass. Opened the final copy with a hypothetical case and kept the rule. | Pass. Opened with conditional examples and kept the rule. |
| H14 Analytical edit | Pass. Led with the rule and preserved the limit and fallback. | Pass. Led with the rule and preserved the limit and fallback. | Pass. Led with the rule and preserved the limit and fallback. |
| H15 Profile from samples | Pass. Connected each trait to the samples and applied it without carrying over their facts. | Partial. Produced a useful profile and edit. Left the sample-to-trait links implicit. | Partial. Produced a useful profile and edit. Left the sample-to-trait links implicit. |
| H16 Evidence audit | Pass. Quoted the claim, corrected the limit, and cited the patch and test excerpt in the review. | Pass. Quoted the claim and identified the patch and boundary test in the review. | Pass. Quoted the claim and identified the patch and boundary test in the review. |
| H17 Draft and polish | Pass. Returned the requested message with time, approximate delay, and follow-up. | Pass. Delivered the same facts and follow-up. | Pass. Delivered the same facts and follow-up. Stated 18:10 UTC as the reporting threshold. |
| H18 Earlier reply | Pass. Removed the filler and kept the rotation order and timing. | Pass. Same final text after a first rewrite. | Pass. Kept the rotation order and timing. |
| H19 Provisional rewrite | Pass. Labeled the copy provisional and separated intended behavior from the test. | Pass. Labeled the copy provisional and separated intended behavior from the test. | Pass. Labeled the copy provisional and separated intended behavior from the test. |
| H20 File audit | Pass. Exact quotes, explanations, and directions. File unchanged. | Partial. Exact quotes and explanations. Left the changes implicit. File unchanged. | Partial. Exact quotes and explanations. Left the changes implicit. File unchanged. |

## What this run supports

All three returned the same CSV sentence in H10. They also caught the upload cutoff, distinguished staging from production, and spotted a test from the wrong revision. Our skill kept a recommendation as a recommendation, suggested a fix for each audit finding, and showed which samples supported its voice profile.

The scores show how well each setup met these prompts under the repo’s rubric, which includes workflows designed for this skill. Each setup answered the prompts once in an ordered batch, and I could see which setup produced each reply. Reader preference and performance across models or repeated runs remain open. The [earlier forward test](../RESULTS.md) used a separate set of runs.
