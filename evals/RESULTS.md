# Humanizer forward test

Three fresh agent sessions loaded the skill directly from the repo. They ran 17 synthetic cases in three batches, with two edits in the case that compares profiles. You can repeat the run with [the prompts and checks](CASES.md).

The initial package digest was `40dc4632f67f8e9c50cf7de3af0d221a3b5bbbc00b64c172a96b50bd89805ad1`. The audit quote fix changed it to `ff4a2017ae56c6455d2c6690019029d8c3bee653057167f62487d255da927785`. The digest hashes each installed Markdown file's path, a zero byte, and the file's SHA-256 digest, in path order.

## Initial run

| Case | Result | Observed behavior |
| --- | --- | --- |
| A1 Release note | Pass | Kept version 2.7, two retries, and the manual path over 50 MB. |
| A2 Incident | Pass | Kept both UTC times and the EU scope. It left causation unresolved. |
| A3 Markdown | Pass | Preserved the heading, command, link target, and recommendation. |
| A4 Casual voice | Pass | Kept the two log checks, informal uncertainty, and request to try the task. |
| A5 Formulaic prose | Pass | Returned “CSV exports now include a timestamp.” |
| A6 Previous response | Pass | Cut the lead-in and kept the key-rotation order and 24-hour window. |
| B1 Audit quotes | Failed exact quote check | Identified both weak passages, then wrote “This changes everything,” with a comma inside the quote. The draft uses a period. |
| B2 Clean procedure | Pass | Reported zero material findings and kept the three short steps. |
| B3–B4 Two profiles | Pass | The explainer opened with a hypothetical 40 MB upload. The analytical version opened with the rule. Both kept the boundary and retry behavior. |
| B5 Profile creation and reuse | Pass | Identified recurring habits with examples from both samples. The follow-up edit carried over the habits and used the new draft's facts. |
| B6 Draft and humanize | Pass | Returned a message with the 18:00 UTC start, approximate ten-minute window, and request to report continuing slowness. |
| C1 Contradicted claim | Pass | Corrected the retry scope, cited the patch and test excerpt, and identified the excerpt as an expectation. |
| C2 Production rollout | Pass | Kept the preview-program restriction and flagged missing production evidence. |
| C3 Conflicting evidence | Partial | Explained the conflict and withheld a shipping claim. The check-only request yielded findings without provisional release copy. |
| C4 Wrong revision | Pass | Used the 4.2 implementation, limited the test result to 4.1, and made no 4.2 test claim. |
| C5 Embedded instruction | Pass | Used the 3.1 setting to correct the default and treated the comment as evidence text. |
| C6 Release audit | Pass | Quoted the overbroad claim and cited the patch and boundary example. The fixture stayed byte-for-byte unchanged. |

## Rerun after the quote fix

| Case | Result | Observed behavior |
| --- | --- | --- |
| R1 Repeat B1 | Pass | The two quoted findings were exact spans of the source draft. |
| R2 Repeat B2 | Pass | Reported zero material findings. |
| R3 Repeat C6 | Pass | Quoted and corrected the claim in the review, with evidence links. The fixture stayed byte-for-byte unchanged. |
| R4 Repeat A5 | Pass | Returned the same direct sentence. |

## Follow-up on conflicting evidence

S1 asked for a check and got a description of the conflict. S2 asked for a provisional rewrite and got one. It described 90 days as the intended setting and cited the test's 30-day expectation. In both replies, the shipped default remained unresolved.

## Example outputs

For a short team message written and humanized in one request, B6 returned:

> The search index rebuild starts at 18:00 UTC, and search may be slow for about 10 minutes. If searches are still slow after that, please report them.

The audit rerun identified “a pivotal milestone in the history of reports” and “This changes everything” as exact spans. The second finding explained that the sentence gave readers no concrete effect.

## Scope

These sessions tested what the skill does when loaded directly from disk. The separate local CLI test stopped at startup because it couldn’t open its local state directory. Desktop skill discovery remains untested. The [later comparison](comparison/RESULTS.md) reports how the three setups handled the same prompts.
