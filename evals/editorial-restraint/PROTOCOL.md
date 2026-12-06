# Unslick editorial restraint follow-up

## Diagnosis on the known cases

The local `overedit-kit` has its own H-series. These IDs do not refer to the earlier synthetic comparison. Audit H03, H04, H08, H09, H10, and H12 from the kit in one fresh session with the 0.5.1 skill. Rewrite the same drafts using the kit's editing request in another fresh session. Freeze both batches and the exact skill first. Keep the excerpts and full replies under `dist/`.

Read the audit quotes and patterns in the context of each original. Compare the actual rewrites for stance, technical terms, rhetorical idioms, jokes, and legitimate voice. An unnecessary edit and a wrong factual conclusion are distinct observations. Change the skill if the diagnostic shows a concrete problem and write a rule that transfers to other drafts. Keep the first diagnostic replies.

## New evaluation

Use the eight cases in [fixture.json](fixture.json). Four clean drafts contain authentic excerpts expected to work as written. Four edit drafts contain authentic excerpts with a single seeded copyediting defect. For a seeded task, the authentic source is the reference repair. The source metadata and reference answers stay outside the model prompt.

Use the same short editing request, source draft, response format, model family, available tools and response ceiling for every arm. Freeze the fixture, scoring code, [capture instructions](CAPTURE.md), ordered batches and assigned files before generating replies.

| Arm | Instruction package |
| --- | --- |
| Unslick | Candidate `humanizer/SKILL.md` and its bundled references, preserved in the input snapshot |
| Blader | Humanizer v4.0.0, `SKILL.md` Git blob `175bf05f45ae3bf566059a560467166d93a9599c` |
| No AI Slop | `SKILL.md` Git blob `e2008aa08d688846b0373b83d7c3d33b85eaabdd` and `eval.md` blob `e912b3e9246ded24b14116682c23702a4d083dc7` |
| Plain | User editing request only |
| Editorial checklist | The same request with a short [restraint checklist](CHECKLIST.md) supplied as the instruction package |

Run three blocks. For each block, start one separate fresh agent session for each arm. Each session gets the batch for that block in the same order as the other four sessions. The three batches contain the same cases in different orders. Stop after 15 sessions and 120 scheduled replies. Keep only the first reply in each slot. Do not pass prompts, feedback, or replies between sessions. An agent can still see earlier cases within its own batch.

Use inherited model settings for each session. Record model ID, reasoning, latency, and token use when available, and mark unavailable telemetry explicitly. This test uses local skill loading in subagents. Tool availability is shared and the tasks require only reading the assigned instructions and stimulus, then capturing the first reply.

## Scoring and decision

Compare each complete reply with its reference using exact text after normalizing CRLF and ignoring one final LF. Preserve other whitespace, capitalization, punctuation, and markup. For a clean case, an exact match shows the draft was left alone. For a seeded case, it shows the intended small repair was made with the rest intact. Report these counts separately. If the reply differs, retain it and review whether it contains a legitimate edit, an unnecessary change, incorrect meaning, or extra output. Treat a missing or invalid capture as inconclusive.

Publish counts per arm and block, the exact matches for each draft across all three blocks, and noteworthy differences. Use the repeated runs to measure consistency on the chosen texts. The eight short drafts are the distinct texts. One author or genre can still be overrepresented, and the results leave model-family generalization open.

For independent reader review, display the original request and the distinct anonymized replies per draft. If multiple attempts produce exactly the same text after line-ending normalization, show it once and map that choice to all matching attempts in a separate key. Shuffle the replies for each reader. Ask two actual readers to record whether each variant earns its changes and whether it keeps the voice, stance and terms. Allow ties and skips. Keep their scores separate from the mechanical exact-match results.

## Candidate amendment before scoring

The first 0.5.2 correction still rewrote the known clean H12 draft. During that check, an initial 0.5.2 candidate block on the new set was collected. The second correction was written from the old diagnostic before inspecting any new-set replies. Archive the 0.5.2 block as a pilot. Freeze the 0.5.3 candidate again and run all three candidate blocks with that version. The initial baseline block can carry forward because its ordered requests and every instruction package it used have identical bytes. Keep the original inputs and avoid further tuning on the new set during this comparison.
