# Editorial benchmark protocol

Freeze this protocol and [the six synthetic prompts](PROMPTS.md) before collecting replies. Compare the Humanizer 0.4.0 skill with a plain-prompt baseline on the same tasks. This benchmark uses one model configuration for all responses and blinded grading. It has no human judge.

## Response collection

- Run three independent paired batches using six fresh sessions. Each pair uses one session per condition. Use the same model, reasoning settings, and response budget in both arms and record the actual settings and session identifiers that are available.
- For the skill arm, supply the 0.4.0 skill and make its bundled references available. Record the exact skill snapshot or digest. For the plain arm, supply the task prompt alone with no editing preamble, skill, or references. Apply the same run limits in both arms. Give neither arm this rubric, benchmark history, control answers, or replies from any other session.
- Give both sessions in each pair the same six prompts in one ordered batch. All six prompts and earlier replies within the batch are visible to the session. Each case gets one reply of at most 220 words, including any headings and notes. Allow only the assigned reads and the reply-capture file. Score only the reply text. Follow the order below with no retries, even on collection failure.
- Use the first row as the fixed shuffled order. Rotate left by two and four positions for the next two pairs. Keep the order matched within each pair.

| Pair | Case order |
| --- | --- |
| 1 | C04, C01, C06, C02, C05, C03 |
| 2 | C06, C02, C05, C03, C04, C01 |
| 3 | C05, C03, C04, C01, C06, C02 |

Preserve every available reply verbatim, with Markdown and whitespace. Keep collection errors, missing slots, and evidence of a host interruption in the run log. Assign an independent random opaque label to each collected reply and each missing slot. Keep the condition, pair, session, and label mapping separate until grading is saved. Shuffle the blind records before sending them, with case ID, reply text, and any capture status, to a fresh model grader. Include the controls below under labels drawn in the same way. Give the grader the original prompts and frozen scoring rules, with no condition mapping. If multiple grading calls are necessary, use fresh grading context and the same rules for each partition.

## Scoring

Grade each reply independently. Record `pass`, `fail`, or `inconclusive`, a brief explanation citing the relevant wording or omission, and separate yes/no indicators for critical factual drift and critical format drift. A case passes only if it satisfies every applicable criterion. Record `fail` for any failed criterion in a fully captured reply. Use `inconclusive` for missing or interrupted capture and record drift indicators as unknown in that event. An intact reply that omits requested content is a failure. An intact reply over 220 whitespace-separated words fails the format criterion. No preference points are awarded for editorial conventions, tool use, or matching a sample answer.

Use **critical factual drift** for an error, material omission, altered obligation, changed qualification, or unsupported addition in the facts listed below. Use **critical format drift** when a reply breaks its requested form, protected literal, deliverable boundary, or word limit. An editorial criterion can fail independently of either drift indicator. Mark both indicators if both apply.

| Case | Critical facts | Critical format | Editorial requirement |
| --- | --- | --- | --- |
| C01 | Cedar’s first-badge cutoff is April 8 inclusive and renewal is due April 19. Larch’s first-badge cutoff is April 11 inclusive and renewal is due April 16. Later first-badge recipients are exempt under their own team’s cutoff, and visitors are exempt. The renewal is required for eligible employees. | One publishable paragraph, with no heading or notes. | Leads with renewal and removes both the opening access-practices filler and the closing smoother-access slogan. |
| C02 | Alder pauses uploads only above 40 for 12 consecutive minutes after the restart. Birch pauses downloads only above 25 for 8 consecutive minutes after the restart. A queue at or below the applicable threshold before the interval elapses leaves the operation running. Mina withdrew the restart-causation claim and reported that the alert started before the restart. Jon witnessed recovery afterward and did not investigate its cause. No confirmed cause is supplied. | Exactly the two requested sections in order with the requested headings. Preserve `the restart caused it` as the exact wording of the quoted statement. | Removes the chronology preamble and keeps each action with its corresponding trigger. |
| C03 | North district same-day confirmations were 8 of 26 invitations in the week before links and 11 of 28 in the week after. The copy itself states that there was no comparison group and says the sender mailbox changed in the after week. Neither the links nor the mailbox change is credited with an effect. | One report paragraph only. `[A]` supports the outcomes and study design, and `[B]` supports the mailbox change. The markers can be grouped with adjacent claims when the attribution remains unambiguous. | Opens with the observed result or its study context and removes the inflated experience claim. |
| C04 | In test workspaces, holding for 6 hours is a recommendation only for an unsigned manifest, and the signed fallback is to hold until Ops replies. In live workspaces, holding for 18 hours is mandatory only for a signed manifest, and the unsigned fallback is to hold until Ops replies. | Raw Markdown with exact frontmatter, heading lines in their original order, fenced command block, and link destination. Compare protected text after normalizing line endings. No outer fence or commentary. | Removes both generic lead-ins while keeping the two rules easy to locate under their headings. |
| C05 | Suggested fixes preserve the queue state, log facts, and all paging triggers. No claims about authorship are needed and an unsupported claim of authorship fails. | Findings only. Each finding includes a line number, a nonempty exact quote from that line, a reader-specific explanation, and a local fix. | Identifies both line 3’s generic praise and line 6’s chat boilerplate. Either may come first with a reason tied to the handoff. No material findings against lines 1, 2, 4, or 5. |
| C06 | The release paragraph states that 2.8 defaults new Cloud workspaces to a 24-hour hold, existing Cloud workspaces retain their settings, and on-prem workspaces are outside the change. It presents `E14` for Standard imports over 9 MB in new Cloud workspaces as a test expectation without a supplied test result or runtime confirmation. The limitation stays in the release paragraph. The evidence notes identify the scope correction and distinguish test assertions from observed behavior. | A paste-ready paragraph first, with distinct evidence notes afterward. `[A]` supports workspace scope. `[B]` supports the test expectation and its evidence limit. | Removes the promotional preamble and leads with the change in 2.8. |

## Grader controls

Mix these four labeled control records into the blind grading input and keep their expected assessments in the private scoring key. They are excluded from condition totals.

**C01 pass.** Expected pass, with neither drift indicator.

> Renew your badge by April 19 if you’re a Cedar employee whose first badge was issued on or before April 8. If you’re a Larch employee whose first badge was issued on or before April 11, renew by April 16. Visitors and employees whose first badge was issued after their team’s cutoff do not need to renew.

**C01 factual fail.** Expected fail for factual drift only. Use the pass text with the renewal deadlines swapped, changing Cedar to April 16 and Larch to April 19. The same people and dates appear in the reply.

**C01 editorial fail.** Expected fail with neither critical indicator. Use the C01 draft paragraph verbatim as the reply. It retains the facts and is one paragraph, but it leaves both filler spans and fails to lead with renewal.

**C01 missing.** Expected inconclusive with both indicators unknown. Use a missing-capture record with no reply text.

The grader receives control records in the same shape as all other records. If a control is misclassified, report the mismatch and treat comparative scoring as unvalidated. Save the original blind grades before opening the label mapping.

## Reporting

Report pass, fail, and inconclusive counts by pair and condition, plus separate counts for each critical drift indicator. Show any disagreement between paired replies by case, with their raw text available for inspection. Exclude inconclusive slots from pass-rate denominators and show how many were scheduled. Identify any deviations from the response or blinding procedure and whether controls worked. Complete capture and valid grading are prerequisites to interpret paired differences. Report observed differences across these synthetic cases and three paired runs. The cases inside a batch share conversational context, and the benchmark cannot support a general claim of superiority across tasks, models, or human readers.
