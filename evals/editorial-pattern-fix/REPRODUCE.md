# Reproduce the technical editing follow-up

The local `dist/editorial-pattern-fix/benchmark-inputs-0.5.5.zip` includes all 41 benchmark inputs, the two exact skill packages and the [input manifest](INPUTS.json). It includes the known over-edit kit excerpts for local use. From an empty directory where the archive has been extracted, use Python 3.12 or later to verify the snapshot.

The maintainer's original `dist/` artifacts are archived beside the checkout in `unslick-local-archive/dist/`. The commands below use `dist/` as a staging directory for a fresh run.

```sh
python -B benchmark/verify_hash.py verify --root . --manifest INPUTS.json
```

The expected aggregate SHA-256 is `c0a9daa4736be03e7f69194dbd3cc1cb2662b4378c4a41e51c840cbd9f659f90`. The `benchmark` folder holds the original and fresh ordered batches, provenance for the longer human-written examples, AI generation briefs, and the exact checks and scoring code. See the [protocol](PROTOCOL.md) and [scoring instructions](SCORING.md).

Run each ordered batch in a fresh session with only the matching skill and supporting files. Keep complete original replies by case ID. For the baseline and patch, the capture names are `original-0.5.3.json`, `original-0.5.5.json`, `fresh-0.5.3.json`, and `fresh-0.5.5.json`. The known-case retests and the 0.5.4 audit are archived locally beside them.

From the repo root prepare an anonymous comparison with the following command. Use a fresh output directory to avoid mixing score runs.

```sh
python -B evals/editorial-pattern-fix/review.py prepare dist/editorial-pattern-fix/final-inputs/benchmark dist/editorial-pattern-fix dist/editorial-pattern-fix/new-blind-review 0.5.3 0.5.5
```

Give each grader only `blind.json`, the scoring instructions, and the [scoring clarification](SCORING-CLARIFICATION.md). After the scores are locked, check the concealed controls and tally each grade file. The unblinding key is saved separately. The initial, invalid grading pass is retained under `blind-review` and the freshly shuffled pass under `blind-review-clarified`.

```sh
python -X utf8 -B evals/editorial-pattern-fix/review.py tally dist/editorial-pattern-fix/blind-review-clarified dist/editorial-pattern-fix/blind-review-clarified/grades-primary.json
```
