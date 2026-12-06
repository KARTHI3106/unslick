# Technical editing follow-up

Compare Unslick 0.5.3 and 0.5.4 after the [restraint benchmark](../editorial-restraint/RESULTS.md). The candidate changes the pattern reference's treatment of setup, explanatory links, and precise terminology. Use the packaged skill files and preserve every captured first reply.

| Set | What it measures | How it is scored |
| --- | --- | --- |
| Six known over-edit cases | Whether the patched skill alters existing explanatory prose unnecessarily | Compare the same drafts and requests with the archived 0.5.3 run. Report exact matches and token changes. Require an exact match on H12 to call that specific regression fixed. |
| Four fresh long examples | Restraint across previously unseen 100–150-word human-written technical explanations | Use the same editing request in both arms. Record exact no-change matches. Describe changed passages and check whether each change fixes a concrete issue. |
| Four fresh AI drafts | Cleanup on stock phrasing and verbose drafting | Save the actual model-authored drafts, generated from controlled briefs. Ask for a light edit that preserves material claims and returns only the draft. A pass removes the flagged filler or replaces it with useful wording, preserves the brief's material facts and requested format, and adds no unsupported claim. |
| Original 12-task suite | Whether editing, format and voice-related tasks still satisfy their earlier checks | Use the original ordered batch and untouched checks. Compare 0.5.3 and 0.5.4 with a blind objective grader and the five original controls. |

The six known drafts remain a regression set. The fresh long examples are authentic published text and the new AI drafts are from a model using synthetic briefing facts. Preserve source attribution, the AI-generation briefs, and the exact input bytes in the local snapshot. Source excerpts and full old-kit replies stay in local `dist/` artifacts. Take one response per case per condition in a fresh agent session for each suite and condition. The paired long-human and AI requests share an eight-case batch per condition. Apply identical prompts, case order, and capture format within a comparison. Diagnostic repetition is a separate run. Use inherited model settings and record unavailable runtime telemetry explicitly.

The original suite's five controls cover a correct no-op, a swapped fact, an invalid output format, a correct but unpolished reply, and a missing capture. Hide condition labels and control answers from the grader. For new AI drafts, include a known-good edit and a known-bad edit with a critical scope change. Preserve the raw grades, report failed controls, and keep any subjective reader preference pending.

Score before considering additional changes. Assess restraint on the clean long explanations together with ordinary editing. Require an exact H12 reply for that specific regression. A single successful reply is one observation on that input. Stable release still requires human review.

## Candidate amendment before the new paired runs

The 0.5.4 pattern-guide change still rewrote the known H12 draft. Archive its diagnosis and original editing replies. The 0.5.5 candidate adds a specific procedure for light technical rewrites: identify the exact spans with material issues first and apply only those changes to a copy. The fresher corpus and its criteria stay fixed. Compare 0.5.3 against 0.5.5 and retain 0.5.4 as a diagnostic. The second patch was made before either setup generated replies on the fresh corpus.
