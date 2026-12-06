# Unslick release validation

## Current package

Unslick 0.5.6 uses the plugin ID `unslick`, the marketplace ID `unslick-skills`, and the standalone skill name `unslick`. Plugin installations invoke `unslick:unslick`. The editing instructions and references are from 0.5.5, whose benchmarks used the previous skill name. The release remains a candidate while reader review and the longer technical prose regression are open. [Technical editing follow-up](../evals/editorial-pattern-fix/RESULTS.md)

Build from the root of the repo with `python -B scripts/build_plugins.py`. Use `--output-dir` to keep the two packages separate from the checkout. [Current installation and build instructions](install.md) · [Evaluation results](evaluation.md)

The 0.5.5 packages passed clean extraction and scanner and literal-comparison tests. Their local marketplace installation was verified in an isolated profile under the previous invocation name.

For 0.5.6, all 31 unit tests passed, including the license packaging check. Both plugin archives contain the renamed `skills/unslick/SKILL.md`. A clean project scan discovered the standalone `unslick` skill, and a local marketplace install discovered `unslick:unslick`. The replay stager accepted both the historical and current package layouts.

The archived 0.5.1 retest and 0.5.5 technical follow-up inputs still verify against their original manifests after moving them outside the checkout. The product rename does not change those benchmark inputs or results.

## Archived 0.5.1 release candidate

This candidate followed the 0.5.0 benchmark and its evidence-note fix. Both blinded model graders passed all 15 candidate tasks and all five scoring controls. Stable v1.0 awaits two independent human reviews. [First run](../evals/editorial-v1/RESULTS.md) · [Retest results](../evals/editorial-v1/retest-0.5.1/RESULTS.md) · [Reader instructions](../evals/editorial-v1/REVIEWERS.md)

### Changes in 0.5.1

| File | Change |
| --- | --- |
| [SKILL.md](../skills/unslick/SKILL.md) | Shows when to run the local scanner and literal comparison, and how to review the same details manually. |
| [scan_cues.py](../skills/unslick/scripts/scan_cues.py), [scanner tests](../tests/test_scan_cues.py) | Finds three additional chat wrappers. Tests protect quotes, examples and similar wording. |
| [Research evidence instructions](../skills/unslick/references/research-evidence.md) | Makes a brief evidence note identify what the draft got wrong or omitted, what supports the correction, and what changed. |
| [verify_hash.py](../scripts/verify_hash.py), [hash tests](../tests/test_verify_hash.py) | Freezes benchmark inputs and catches changed, missing or added files. |
| [cases.json](../evals/editorial-v1/cases.json), [checks.json](../evals/editorial-v1/checks.json), [controls.json](../evals/editorial-v1/controls.json) | Twelve comparative editing tasks, three source checks, and five objective scoring controls. |
| [prepare_review.py](../evals/editorial-v1/prepare_review.py), [INPUTS.json](../evals/editorial-v1/INPUTS.json) | Provides blinded review materials and pins the exact evaluation inputs. |
| [README](../README.md), [comparison](comparison.md), [review follow-up](review-response.md) | Shows standard editing, editorial presets, reusable voice profiles and optional source checks. Fixes the profile anchor and updates the review record. |
| [.gitattributes](../.gitattributes), [changelog](../CHANGELOG.md) | Sets LF for maintained project text, preserves recorded evaluations and documents changes. |
| [OpenAI manifest](../plugin.json), [Claude Code manifest](../.claude-plugin/plugin.json) | Bumps both plugin packages to the same candidate version. |
| [0.4.0 results](../evals/editorial-v04/RESULTS.md) | Records the unrecovered input snapshot and retains the original report and scores. |

### Local verification of 0.5.1

Run these from the root of the archived 0.5.1 checkout.

```sh
python -B -m unittest discover -s tests -v
python -B scripts/build_plugins.py
python -B scripts/verify_hash.py verify --root ../unslick-local-archive/dist/editorial-v1-retest-inputs --manifest evals/editorial-v1/retest-0.5.1/INPUTS.json
git diff --check
```

The suite passed 30 tests. The Skill Creator validator accepted the skill metadata. The input verifier passed on the staged snapshots and again after extracting their ZIPs. Both 0.5.1 plugin ZIPs contained 15 verified files. Each was extracted into a clean staging directory, and its bundled scanner and literal comparator passed smoke tests. The packaged skill bytes matched the retest snapshot. The archives contained no Git data, Python caches, nested archives, or evaluation files.

The local marketplace CLI installed and enabled 0.5.1. The app server discovered the skill at its installed cache path under the release’s original identifiers. A separate project skills copy appeared in the 0.5.0 app-server test. The benchmark loaded the verified skill files directly into fresh sessions.

Claude Code was unavailable locally, so its ZIP was inspected and tested after extraction. The Skills CLI could not run from the local npm cache. The isolated test profile lacked sign-in for an installed-plugin model invocation. The archived artifacts retain their original package names.
