# Reproduce the release-candidate evaluation

The benchmark used the 0.5.0 skill as built into the OpenAI ZIP. The separate evaluation input snapshot holds every packaged skill file, the exact competitor files, the ordered batches, the collection instructions, and the scoring materials. The two plugin ZIPs omit evaluation inputs and replies.

The maintainer's original local `dist/` artifacts are archived beside the checkout in `unslick-local-archive/dist/`. The commands below use `dist/` as a staging directory for a fresh run.

## Verify the original inputs

Extract the local `dist/plainspoken-editorial-v1-inputs.zip` into an empty directory. From that directory, run the bundled verifier with Python 3.12 or later against the repository's [input manifest](INPUTS.json) or the copy in the archive.

```sh
python -B benchmark/verify_hash.py verify --root . --manifest INPUTS.json
```

The original snapshot covers 27 files. It has aggregate SHA-256 `ed2ec35e9bde0c23ad762c621c50aefe632296f07504ff75348d2d0c0a95baa2`. The archive contains full competitor instructions for local verification. The repository records the exact Git blob IDs in the [protocol](PROTOCOL.md). The archive and checkout can both be used to verify the parts they contain.

For a fresh run, stage your chosen files in a new snapshot, freeze the manifest before collecting replies, and verify it again after collection. Keep the manifest beside the input trees. The command refuses to replace an earlier manifest.

```sh
python -B scripts/verify_hash.py freeze --root dist/editorial-v1-inputs --manifest evals/editorial-v1/INPUTS.json --tree benchmark --tree humanizer --tree upstream
python -B scripts/verify_hash.py verify --root dist/editorial-v1-inputs --manifest evals/editorial-v1/INPUTS.json
```

Paths in the manifest are relative to the snapshot root, separated by slashes, and sorted case-sensitively. The verifier hashes UTF-8 CSV, JSON, JSONL, Markdown, Python, TOML, TSV, TXT, YAML, and YML files after converting CRLF to LF. It hashes other file types byte for byte. The aggregate is the SHA-256 of the manifest before adding its own digest, serialized as ASCII JSON with sorted keys and no separator whitespace. Verification recomputes the aggregate and checks the file list, tree boundaries, and individual file hashes.

## Collect and score

Run each of the four conditions in its own session using the ordered comparison batch. Run the three source-verification tasks in a fifth candidate-only session. Save the raw reply maps as `plainspoken.json`, `blader.json`, `no-ai-slop.json`, `plain.json`, and `evidence.json` under `dist/editorial-v1-replies/`. Then prepare the blind review materials. [Reply capture instructions](SESSION.md)

```sh
python -B evals/editorial-v1/prepare_review.py prepare --fixtures dist/editorial-v1-inputs/benchmark --raw dist/editorial-v1-replies --output dist/editorial-v1-review
```

Give the objective grader `blind.json` and the [scoring instructions](SCORING.md). Keep the condition key and control answers separate. Give each human reviewer only their own Markdown packet. It has the full requests and independently shuffled replies. Once the objective grades have been captured, check the controls and tally the results.

```sh
python -X utf8 -B evals/editorial-v1/prepare_review.py tally dist/editorial-v1-review/grades.json dist/editorial-v1-review/private-key.json
```

Collect and lock both human ballots before revealing their labels. Follow the [protocol](PROTOCOL.md) for reporting ties, abstentions, and separate voice and meaning results.

## Verify the patched candidate

The 0.5.1 retest snapshot includes the unchanged task inputs, the patched skill, three frozen baseline reply files, and the retest plan. Its 31 inputs hash to `cc9a8ff08022bbbdfd1aec9a4ada7625bdbcf381f619e23a61865c4ac99b9f4e`. Use the same verification command from the extracted `dist/plainspoken-editorial-retest-0.5.1-inputs.zip` archive. [Retest manifest](retest-0.5.1/INPUTS.json) · [Retest plan](RETEST.md)
