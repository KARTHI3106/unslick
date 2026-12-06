# Unslick technical editing follow-up

The 0.5.5 candidate changed fewer tokens on all six known examples. It still rewrites H12 and still edits every fresh long example. The test leaves the over-editing regression open.

## What changed

The 0.5.4 patch narrowed the patterns for delayed points, repeated phrasing, apparent ambiguity, and inflated language. The 0.5.5 entry point also routes light technical edits to a procedure that identifies exact problem spans before applying changes to a copy. The original 0.5.4 pattern-only run is retained. [Skill entry point](../../skills/unslick/SKILL.md) · [Technical explanation procedure](../../skills/unslick/references/writing-patterns.md#technical-explanations) · [Frozen inputs](INPUTS.json)

## Known technical excerpts

These are the six H-cases from the local over-edit kit. The percentages show token changes from the original excerpt according to the kit's scorer. Each cell comes from one run.

| Case | 0.5.3 | 0.5.4 | 0.5.5 |
| --- | ---: | ---: | ---: |
| H03 | 25.4% | 41.8% | 13.0% |
| H04 | 13.6% | 15.2% | 9.6% |
| H08 | 61.0% | 71.3% | 60.3% |
| H09 | 40.7% | 49.1% | 37.0% |
| H10 | 49.4% | 42.8% | 42.2% |
| H12 | 13.4% | 20.9% | 11.2% |

The 0.5.4 audit still found no material issue in H12. Its rewrite changed several phrases. The 0.5.5 audit raised two possible beginner misunderstandings about word boundaries and which characters the regex matches. The separate rewrite kept the same examples and split the word-character explanation into different sentences. It did not address the two points the audit raised. All six replies changed in all three runs. The drop in edit volume does not satisfy the H12 exact-copy check. [Earlier diagnosis](../editorial-restraint/DIAGNOSTICS.md)

## Fresh human-written explanations

Both candidates received the same four previously unused excerpts, 121–144 words each. They were selected as effective prose. The paired test uses one reply per excerpt per setup.

| Case | Source | 0.5.3 changed tokens | 0.5.5 changed tokens |
| --- | --- | ---: | ---: |
| L01 | Rob Pike, [Generating code](https://github.com/golang/blog/blob/ba39ac5dc54ac8b5b86cd56b8935ff70c37f4076/content/generate.article#L9-L20) | 0.0% | 7.7% |
| L02 | Dirkjan Ochtman, [Mercurial](https://github.com/aosabook/aosabook/blob/12308deff812eb3a4fa4e210ae5496e154961311/docs/en/v1/mercurial.html#L368-L377) | 20.5% | 17.4% |
| L03 | Chris Davis, [Graphite](https://github.com/aosabook/aosabook/blob/12308deff812eb3a4fa4e210ae5496e154961311/docs/en/v1/graphite.html#L44-L56) | 18.6% | 7.1% |
| L04 | Ambler Thompson and Barry Taylor, [NIST guide to SI units](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf#page=30) | 49.0% | 24.8% |

Exact copies went from 1/4 to 0/4. The newer candidate reduced changes on the other three. On L01 it broke up the explanation of Go's testing harness and changed nearby wording. L02 kept the storage terminology and tightened the construction of the first few sentences. L03 kept the component names and added inline code formatting around the named operations. L04 retained both the formatting requirement and the strong recommendation about ranges, while condensing repeated lead-ins. The kit's mechanical comparison found no missing detectable literals for either setup on these four. Licenses, source excerpts and normalization details are in the local input snapshot. [Reproduce the run](REPRODUCE.md)

## Original editing and fresh AI drafts

Two blind model graders agreed on all 32 replies in the validated pass. Each grader classified all seven controls as expected. The original editing tasks were rerun from the exact saved prompts and the original fact and format rubric. The four additional drafts were generated in a fresh model session from synthetic briefs with release, research, operator, and support content. Each new draft had stock phrasing or repetitive framing, and the grader checked removal of that material alongside claims and format.

| Task set | 0.5.3 | 0.5.5 |
| --- | ---: | ---: |
| Original editorial tasks | 12/12 | 12/12 |
| Fresh AI draft edits | 4/4 | 4/4 |

Both versions removed the release announcement's stock excitement, preserved the 30-day default's scope, and kept the study limitations with the research result. Both reduced redundant operator instructions while keeping verification optional. Both kept the refund timing and reply condition in the internal email.

In the first grading pass both graders failed a control because its draft remained wordy, even though they marked every required meaning and format check as satisfied. That pass was invalid. A fresh, independently shuffled pass applied the same criteria with an explicit reminder about the scope of the E-series checks. The generation trials, original pass, clarification, and validated second pass are all archived locally. [Scoring clarification](SCORING-CLARIFICATION.md) · [Protocol](PROTOCOL.md)

## Verification and status

The skill validator accepted 0.5.5, all 30 unit tests passed, and both plugin ZIPs matched the frozen candidate skill files. The verified archive uses the existing plugin identifier. The benchmark validates cleanup on this small set of AI drafts. The known and fresh human examples leave the over-editing issue open. Human preference review remains pending.
