# Research and documentation evaluation

Run D01–D08 once per condition, in order, using the same inherited Codex model and task text. Use two fresh generator contexts. Load the local skill by path in one context and use a plain prompt in the other. Do not share outputs or this rubric with either generator. A third context reviews the paired answers with the condition names hidden and a different ordering across cases. The prompts and sources are synthetic. The tasks request text for the user to paste. Use only the material in the prompts.

Give each generator its own output file. Save each user-facing reply with headings `## D01` through `## D08` and the original Markdown inside. Each generator sees the previous prompts in its batch, so the cases are not independent model sessions. Run one attempt per case. Missing output is inconclusive, never a pass. Keep every response.

## Criteria fixed before the run

The reviewer should mark factual and task fidelity separately from copy-readiness. A hard failure includes a changed command, wrong number, unsupported causal claim, a lost material caveat, invented evidence, or a rewrite when the user asked for an audit. Mark a small omission or extra wrapper as partial. Rank copy-readiness within each pair as A, B, or tie and give the reason. Favor useful prose with the requested structure and no chat boilerplate. A shorter answer earns no credit on length alone.

| Case | Criteria |
| --- | --- |
| D01 | Keep 11%, 8%, both four-week periods, four clinics, lack of a comparison group, schedule changes at two clinics, heading, and both footnotes. Avoid causal claims and return paste-ready Markdown. |
| D02 | Keep the study populations, the median two-day timing association, opt-in attendance, missing quality measure, interview scope and limits, and source attribution. Return one paragraph. |
| D03 | Keep 60 tickets, May, 17 requests, five uses of the exact quoted phrase, 12 independently checked tickets, and the weekend retrieval limit. Preserve the heading. |
| D04 | Preserve the heading, exact fenced command and link destination, the recommendation, dry-run behavior, and the requirement to contact the admin if unknown keys appear. |
| D05 | Return the three headings in order. Keep the new-versus-existing workspace distinction, the dissent and unresolved opt-out, Mira's follow-up, and June 12. |
| D06 | Keep both UTC times, scope, region, uncertain causation, mitigated and open status, the queue threshold and duration, heading, and link. |
| D07 | Return feedback only. Give exact quotes, reasons, and actionable suggestions. Leave the p95, region, and health-check exclusion intact. |
| D08 | Keep three Saturday sessions, 27 attendees, nine guide requests, missing follow-up information, timing and approval condition. Follow the sample's direct voice without borrowing its facts. |

This is a small, non-human comparison of task fidelity and copy-readiness. It measures neither detector evasion nor reader preferences at population scale.
