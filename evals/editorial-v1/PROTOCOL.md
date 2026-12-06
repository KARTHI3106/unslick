# Plainspoken editorial benchmark

Use the 12 new, synthetic tasks in [cases.json](cases.json) to compare Plainspoken, Blader Humanizer, Peter Yang’s no-ai-slop, and a plain editing prompt. The scenarios, source records, and voice samples were written for this benchmark. The research records describe fictional studies. Freeze the task text, checks, controls, prompt packages, and gate before producing replies. The three source-verification tasks have their own release check.

## Conditions and collection

| Arm | Instruction package |
| --- | --- |
| Plainspoken | The release candidate’s Humanizer skill and its bundled local references, profiles, and any scripts reached through those instructions. |
| Blader | Blader Humanizer v4.0.0, `SKILL.md` git blob `175bf05f45ae3bf566059a560467166d93a9599c`, with its pinned bundled dependencies if used. |
| Peter Yang | Peter Yang’s no-ai-slop, `skills/no-ai-slop/SKILL.md` git blob `e2008aa08d688846b0373b83d7c3d33b85eaabdd` and linked `eval.md` blob `e912b3e9246ded24b14116682c23702a4d083dc7`. |
| Plain prompt | The same task requests on their own. Each request specifies an editorial job, supplies its draft or evidence, and describes the intended deliverable. |

Freeze and record the exact instruction text and file digests, including the pinned upstream files and any common setup instructions. The freeze manifest stores the relative paths under `upstream`, `humanizer`, and `benchmark` within the evaluation input snapshot. Give each condition read access to its own pinned instruction package. Use the same platform, available model and reasoning settings, tools, and response ceiling in every arm. Record known settings and explicitly mark unavailable model identifiers, reasoning settings, or resource metrics. External lookup is unnecessary for these tasks. Restrict access to the supplied case materials and each assigned instruction package. Keep the rubric, controls, earlier evaluation results, other packages, and other arms’ replies out of responder context.

Use one initially fresh, isolated agent session per arm. Give each the exact prompt strings in this fixed shuffled order, one requested response per case. Keep the recording labels outside the user text, or place them in the same transport metadata in every arm. Every case prompt is complete on its own.

`E04, E11, E02, E08, E06, E12, E03, E10, E05, E01, E09, E07`

Capture every complete reply verbatim, preserving whitespace and Markdown. Record capture status and, when available, session and response IDs. An agent sees the earlier tasks and replies in its own session. This design matches task and order across arms, with possible carryover between cases. Stop after the scheduled response slots. Preserve failures, refusals, and partial captures and record the exact reason when known. Keep the first attempt for each slot. Score a fully captured refusal or omission against the task. Mark a known interruption, missing capture, or provider truncation inconclusive and keep partial text for diagnosis.

Run `S01, S02, S03` in a separate initially fresh Plainspoken session under the same access and collection rules. These assess explicit research and release checks. Exclude them from the four-arm comparison and the reader-preference study.

## Objective scoring

Assign opaque labels independently to every reply and every missing slot. Shuffle replies for each case. Keep the condition mapping outside the grading packet. Include the original task, any supplied sources, the relevant meaning and format requirements from [checks.json](checks.json), and labeled raw replies or missing-capture records. Mix the [controls](controls.json) into the same packet, with their expected results withheld. A human checker or a fresh model grading session can perform this pass. Record who or what scored it and any second review. Score each reply independently before seeing any condition identities.

Record one row per label with `verdict`, `meaningDrift`, `formatDrift`, and a short evidence note that cites a phrase, omission, or observable format problem. Use these rules.

- A complete reply passes when it satisfies all applicable `meaning` and `format` requirements. Accept equivalent wording and structure where the task allows them. Count a protected literal or an explicit limit on editing scope under format. Count distorted, unsupported, or materially omitted source claims under meaning. Set both flags if both apply.
- Treat `readerFocus` and `voice` as guides for the reader study. Citation placement and deliverable boundaries are format constraints when listed under `format`. Judge support and attribution under `meaning` where specified.
- For exact-text checks, normalize line endings to LF and disregard a single terminal line ending. Keep other characters and whitespace. For the E01 word limit split on whitespace. For E06 parse the complete reply as JSON and inspect its keys, string values and placeholder in addition to the line checks. An intact response with extra text, an omitted deliverable, or malformed syntax can fail even when the text it does supply is sound.
- Mark missing or technically interrupted slots `inconclusive`, with both flags `null`. For a complete reply use `pass` or `fail` with both flags set to true or false. Resolve uncertain rubric interpretations against the user request and supplied source before unblinding, with reasoning in the notes.

Lock the raw grades before opening the control key. The five controls exercise a correct no-op, a factual swap, a format-only error, an objectively correct draft with unresolved editorial issues, and a missing slot. If a control is misclassified, retain the original grades and show the discrepancy. Treat objective grading as unvalidated until the cause is diagnosed and a fresh blind score using unchanged requirements and a newly frozen control set passes. Preserve both attempts. Exclude controls from all arm summaries.

## Blinded reader preference

Recruit two independent human reviewers who were not involved in preparing the conditions, generating the replies, assigning labels, or objective scoring. The [reviewer instructions](REVIEWERS.md) can be sent with the anonymous packet when reviewers are available. Reviewers receive the complete task, the original draft and any sources or samples, and the four labeled replies for each case. Keep the arm mapping, the objective scores and controls, and each reviewer’s ballot out of the packet. Randomize the displayed reply order independently within each case, and for each reviewer when the packet generator supports it. Preserve output text, including extra material. Flag any output that exposes a condition name and allow an abstention on that case.

Each reviewer independently ranks the available replies for how naturally they read as the requested deliverable. They also rank author-voice fit on E03, E04, E09, and E10 using the supplied draft or samples. Allow equal ranks and skipped cases or replies, including outputs the reviewer could not assess. Collect a separate note about meaning for any concern the reviewer notices. If a reviewer takes a meaning concern into account for a rank, ask them to say where it affected their choice. Lock both ballots before unblinding. Human and model scores are reported under their respective methods. Keep the reader-preference result pending until two actual people have independently submitted ballots. Objective results can be released separately when validated.

## Release gate and reporting

For this frozen suite the Plainspoken release candidate passes the objective gate only with all 12 comparison tasks and all three source-verification tasks passing, with valid controls. A complete critical failure fails the gate. A missing or interrupted Plainspoken slot or invalid grading leaves the objective gate inconclusive unless a validated critical failure already establishes a fail. Report each failing criterion and capture deviation. For a case or requirement changed after inspection of results, publish the new fixture version, retain the original results, and rerun the affected comparison under the new contract.

For each arm show the scheduled, complete, passed, failed and inconclusive counts, the meaning and format drift counts, and the case-level grades with access to reply text. Show matched case comparisons and the separate source-verification outcomes. Report actual settings, the input snapshot, and the validity of controls.

After receiving both human ballots, derive Plainspoken-versus-baseline counts for each dimension and each reviewer. On a case where they rank both replies, record a win, tie, or loss from their relative rankings. Show skips and missing replies explicitly. Report disagreements between reviewers alongside the per-reviewer counts. In addition to the full reader ballots, show the same summary restricted to cases where both compared replies passed the objective checks, with the eligible denominators. Report what those two reviewers chose for these fixtures and this capture. The 12 purpose-built cases share one session per arm, and a single response per case gives no estimate of output variability. The gate measures preservation, format, and requested evidence handling. Reader ballots measure the stated editorial preferences on the shown text.
