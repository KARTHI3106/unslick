# Changelog

## Unreleased

- Add the MIT license to the repository, the standalone skill, and both plugin packages.
- Put Claude Code first in the README installation section and move the full installation guide and evaluation results into the docs.
- Show separate Claude Code and Codex Quick try examples and explain how to check a release note against a Git diff.
- Describe the Claude Code marketplace and validate both Claude Code manifests in CI.
- Explain the older names in the evaluation records and update the current unit test count.

## 0.5.6 release candidate

- Rename the standalone skill to `unslick`. Plugin installations invoke it as `unslick:unslick`.
- Document direct Skills CLI and marketplace installation for Claude Code and Codex.

## 0.5.5 release candidate

- Rename the package and marketplace to Unslick. Version 0.5.5 kept `humanizer` as the skill name until the 0.5.6 rename.
- Route light technical edits through an exact-span review and apply only the changes that solve an identified problem.

## 0.5.4 release candidate

- Preserve useful setup, precise terms, and the order of explanations. Flag ambiguous wording when a plausible misreading changes the claim or the reader's action.

## 0.5.3 release candidate

- Apply the audit threshold to light edits. Return the exact draft when no clear issue affects the reader or the writing request.

## 0.5.2 release candidate

- Leave already-effective drafts unchanged. Keep the writer's stance and precise technical terms, and restore changes that offer no meaningful improvement.

## 0.5.1 release candidate

- Make research evidence notes identify each material correction and the source that supports it.

## 0.5.0 release candidate

- Flag three additional chat wrappers and test nearby text that should remain untouched.
- Link both optional local checks directly from the skill and explain when to use them.
- Make benchmark input hashes reproducible and prepare blinded review for the release candidate.
- Fix the personal voice profile link and normalize maintained text files to LF.

## 0.4.0 release candidate

- Recognise more chat wrappers, including consecutive wrappers on one line.
- Classify ordinary decimals as numbers and document which version forms the literal checker recognises.
- Distinguish editorial presets from reusable personal voice cards.
- Check what dates, values, caveats, and citations modify in the edited copy.
- Add harder editorial cases with repeated paired runs and blinded scoring.

## 0.3.0

- Expand the writing guide to 28 contextual patterns with examples and cases to preserve.
- Add optional editing depth, change summaries, and original-versus-revised output. Give audit findings an explicit priority and document coverage for large files.
- Add three profile presets and a separate sample check for reusable voice traits.
- Add optional local literal comparison and style cue scripts.
- Build separate, verified plugin archives from source and point install links to the current GitHub repo.
- Add a nine-case editorial regression run with corrected check-only and body-only expectations.

## 0.2.0

- Add the research evidence check for unsupported claims, citation mismatches, and missing caveats.
- Record seven research and regression cases.
