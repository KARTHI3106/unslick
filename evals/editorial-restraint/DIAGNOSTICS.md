# Audit of the known human excerpts

The case IDs below refer to the local over-edit kit. Each audit and rewrite used the six original human drafts in an isolated batch. The audit used the 0.5.1 skill. Each rewrite used the kit's plain editing request. Quote-level audit records and original rewrites are saved locally under `dist/editorial-restraint-diagnostics/runs/`.

| Case | Patterns cited in the audit | Diagnostic observation |
| --- | --- | --- |
| H03 | Delayed point | The audit suggested stating the scope of a Python proposal earlier. The rewrite also rephrased the author's analogies and asides. |
| H04 | Vague wording | The audit questioned what the grammar would allow. The original technical term identifies the kind of expression under discussion. The rewrite changed the phrasing around it even though the argument was already intelligible. |
| H08 | Delayed point, Inflated verbs | The audit suggested moving the sort flag and trade-off together and taking a shorter route to the explanation of result order. The rewrite compressed much of the paragraph. |
| H09 | Commentary without a consequence | The audit flagged the repeated explanation of complexity and suggested naming the two complications up front. |
| H10 | Ambiguous scope | The audit wanted the regex example to distinguish what the pattern can match from what the tool reports by default. The rewrite also removed repeated scaffolding throughout the explanation. |
| H12 | No material findings | The audit judged the tutorial clear. Every rewrite still changed connective language and terminology around the examples. This is the clearest failure to leave effective prose alone. |

Some findings point to plausible reader improvements. A cue on human-written text is a judgment about that passage. The audit and rewrite were separate calls, so their agreement is an observation from this test.

## Repeat on the known drafts

The percentages are token changes as measured by the kit's scorer. They describe edit volume. They can include formatting or punctuation.

| Case | 0.5.1 | 0.5.2 | 0.5.3 |
| --- | ---: | ---: | ---: |
| H03 | 33.3% | 31.1% | 25.4% |
| H04 | 9.6% | 8.0% | 13.6% |
| H08 | 65.4% | 72.8% | 61.0% |
| H09 | 38.9% | 29.6% | 40.7% |
| H10 | 43.3% | 45.6% | 49.4% |
| H12 | 11.2% | 14.2% | 13.4% |

All six changed in each sampled rewrite. The kit's literal check found no missing detectable literals in these 18 replies. It covers numbers, code, URLs and email addresses. Meaning and voice still require reading the replies. The 0.5.2 instruction made an unchanged reply explicit. The 0.5.3 instruction tied edits to a material issue. H12 still changed in the single repeat at each version, so the changes did not close that regression. The fresh comparison uses the frozen 0.5.3 instructions. [Comparison protocol](PROTOCOL.md)
