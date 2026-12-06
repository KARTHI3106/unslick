# Comparison protocol

Start a fresh agent session for each setup and use Claude Sonnet-5.6 throughout. Give each session the same 20 prompts in the same order and its own copy of the synthetic audit file. Load the assigned skill by path for each skill run. The plain run uses the prompt alone. This measures behavior after the skill loads.

Run each prompt once. Keep the prompts in one batch per session and keep feedback from the other sessions out of it. Use the pass criteria in [CASES.md](../CASES.md). H13 and H14 score the profile comparison separately. H20 adds the optional file-backed audit using the H11 draft. Score a prose result on factual and task fidelity, with review formatting recorded separately when the case calls for a particular format. Mark partial responses and infrastructure failures separately. A preference study would need blinded reviewers.

| Input | Revision |
| --- | --- |
| Case source | SHA-256 cdbf25ea86c020d680aff9f3a997ac4a419746957ab022da33c64e5109f056a6 |
| Exact comparison prompts | SHA-256 7fc3aa4f62eb50812661f4fba3f5f3b72c67fbd6d28e194cba18992aafac0134 |
| Candidate skill package | SHA-256 ff4a2017ae56c6455d2c6690019029d8c3bee653057167f62487d255da927785 |
| blader/humanizer | v4.0.0, Git blob 175bf05f45ae3bf566059a560467166d93a9599c, file SHA-256 804a119e924ac30295b298213e0b71b3e38b2667b8ef4fb7b69e9246369b9045 |
| File-backed audit input per condition | SHA-256 ccf4aada69bf8ca33a66ce902712de616cfd4906db1a7ba14416370c3b29a8a3 |

The candidate package digest hashes each installed Markdown file's relative path followed by a zero byte and its binary SHA-256 digest, in path order. The [exact prompts](PROMPTS.md) include the evidence in the prompt itself. H20 tests access to the file. For H20, the file contents are the H11 draft plus a final newline.
