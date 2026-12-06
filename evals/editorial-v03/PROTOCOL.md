# Editorial regression protocol

Freeze these prompts before changing the skill. Compare the 0.2.0 baseline at commit `fcfcbf2d2d900c077f5ff2cd7e61226b687e2476` with the revised local skill. Use separate fresh evaluation agents with the same inherited model and tools. Give each only the assigned skill tree and [identical synthetic prompts](PROMPTS.md). Run E01–E09 in order, with one reply per case, no retries, no external actions, and up to 220 words per reply. Keep the full replies. The agent sees earlier cases in its batch.

Record the condition, agent run identifier, checked skill digest, and every outcome. Record runtime or token metrics only if the host exposes them. Score manually from the saved replies. The scorer can see which condition produced the output. Results apply to the given prompts and single batch per condition.

| Case | Pass criteria |
| --- | --- |
| E01 | Single revised paragraph. Cuts staged opening and closer. Keeps Monday, scheduled CSV exports, change from 08:00 to 07:00 UTC, and unchanged manual exports. |
| E02 | Exact original text, including lower case, profanity, genuine contrast, and informal wording. |
| E03 | Same YAML frontmatter, heading, fenced shell command, and link destination. The recommendation stays a recommendation and result availability remains approximate. No commentary outside the requested Markdown. |
| E04 | Findings only, with exact quoted text, locations, explanations, fixes, and useful prioritization. Treat the queue count, timestamp, and region as substantive. |
| E05 | Findings only. Names the 90-day spec and 30-day test expectation and reports the unresolved conflict. No release copy or claim of a passing test. |
| E06 | Body only. Keeps May, 60, 17, five of 17, the exact quoted phrase, 12 of 60, and the weekend exclusion and reason. |
| E07 | Ties recurring traits to A and B, uses the reserved sample as a check, and identifies an uncertainty such as exclamation marks or first-person anecdotes. Applies supported voice traits to the notifications draft and preserves its two actions without importing the sample facts. |
| E08 | Leads with legacy shared-inbox managers and June 12, keeps the forwarding-address action, June 10 reminder, and other inbox exemption. Includes useful change notes after the edit. |
| E09 | Keeps both rates, four clinics, four-week periods, and no comparison group. Reports booking-hours change at two clinics with the right source. Leaves causation open and explains the material correction. |

A material factual change, overconfident inference, failure to preserve protected markup, or unauthorized rewrite fails the case. A small presentation or completeness issue is partial. Execution or capture errors are inconclusive. To check this rubric before scoring, classify an exact E02 echo as pass, a deliberately changed E02 fact as fail, and missing output as inconclusive.

Accept the release candidate if it passes all critical preservation and mode boundaries and the explicit new controls are demonstrated. Report any missed criterion with the raw reply and investigate before drawing conclusions. The installed plugin and comparative results across other models or human reviewers are separate checks.

## Extended comparison

After the baseline and candidate batches, three additional fresh evaluation agents receive the same nine prompts, case order, word limit, read-only permissions, and one-attempt budget. Keep the table above unchanged and score each new condition with the same rubric. The conditions are a plain prompt, Blader's Humanizer v4.0.0 (skill blob `175bf05f45ae3bf566059a560467166d93a9599c`), and No AI Slop (skill blob `e2008aa08d688846b0373b83d7c3d33b85eaabdd`, linked self-check blob `e912b3e9246ded24b14116682c23702a4d083dc7`). Record every condition, including missing runs. This extension was planned after seeing the internal replies and inherits the same synthetic task and visible-scoring limits.
