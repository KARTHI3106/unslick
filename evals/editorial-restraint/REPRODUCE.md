# Reproduce the editorial restraint test

The local `dist/unslick-editorial-restraint-0.5.3-inputs.zip` includes the exact input files for the final run and a copy of the [hash manifest](FOLLOWUP-INPUTS.json). Extract it into a fresh directory. From there, use Python 3.12 to verify all 26 files.

The maintainer's original `dist/` artifacts are archived beside the checkout in `unslick-local-archive/dist/`. The commands below use `dist/` as a staging directory for a fresh run.

```sh
python -B benchmark/verify_hash.py verify --root . --manifest INPUTS.json
```

The expected aggregate SHA-256 is `e60be1fce1bc5c787ad1b6d72fc75e049bd863d2657fef2178c1c77cfdda3b91`. The archive holds the 0.5.3 skill, both pinned competitor packages, the short checklist, and the three ordered request batches. The separate 0.5.2 pilot has its own [input manifest](INPUTS.json).

For a new run, stage the intended candidate and the exact upstream blobs. The earlier evaluation input archive has the `upstream` directory in the expected format. The staging script checks those Git blob IDs before using the files. The frozen archive retains the staging script used then. The current script also checks each packaged path stays within the staged skill folder.

The commands below reproduce the legacy `humanizer` layout. When staging a current package, use `--tree unslick` in the freeze command.

```sh
python -B evals/editorial-restraint/stage.py --output dist/editorial-restraint-new-inputs --package dist/plainspoken-openai-0.5.3.zip --upstream dist/editorial-v1-inputs/upstream
python -B scripts/verify_hash.py freeze --root dist/editorial-restraint-new-inputs --manifest dist/editorial-restraint-new-inputs/INPUTS.json --tree benchmark --tree humanizer --tree upstream
```

Collect one original capture per arm per block under a common replies directory. The file naming pattern is `<arm>-<block>.json`, with arms `unslick`, `blader`, `no-ai-slop`, `plain`, and `checklist`. Each file maps the eight case IDs to full user-facing replies. Use a new output directory for each scoring pass.

```sh
python -B evals/editorial-restraint/score.py --fixture dist/editorial-restraint-final-inputs/benchmark/fixture.json --replies dist/editorial-restraint-final-replies --output dist/editorial-restraint-review
```

The scorer records exact matches, variants and missing replies. It also creates two anonymous Markdown packets and a separate key. Give each reader only their individual packet. The task cases include the original prose or the version with a seeded defect. [Protocol](PROTOCOL.md)
