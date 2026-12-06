# Editorial benchmark results for 0.4.0

The six synthetic cases cover deadlines and eligibility, operation-specific conditions, source attribution, protected Markdown, contextual audit findings, and what belongs in paste-ready copy. Each of three matched pairs used separate fresh evaluation agents for the skill and task-only conditions. Each session saw six prompts in a batch. The task order was the same within a pair and rotated between pairs. [Protocol summary](PROTOCOL.md) · [Prompts](PROMPTS.md)

| Trial | Skill replies | Plain-prompt replies |
| --- | --- | --- |
| 1 | [v04_pair1_skill](runs/pair1-skill.md) | [v04_pair1_plain](runs/pair1-plain.md) |
| 2 | [v04_pair2_skill](runs/pair2-skill.md) | [v04_pair2_plain](runs/pair2-plain.md) |
| 3 | [v04_pair3_skill](runs/pair3-skill.md) | [v04_pair3_plain](runs/pair3-plain.md) |

The six sessions used the same inherited model and settings. The exact runtime model identifier, token use, and per-case latency were unavailable. One fresh model grader received the shuffled [blind packet](BLIND.json), case prompts, and [scoring rubric](BLIND_RUBRIC.md) with condition names and run identifiers hidden.

| Frozen input | LF-normalized SHA-256 |
| --- | --- |
| Prompts | `0661f40d979d19ab194a3d59022b1671259fc389011d2ac20d8ccd549b125238` |
| Protocol | `0c7c150cf08c61e2f05b9e3e7fe74f669b222ef790827db5613384082e280771` |
| Skill bundle | `5d09df91ec6004c99eb685d399ae28674c6076c079d627d47f5a30def30e5545` |

The skill digest hashes each bundled Markdown or Python file, in case-sensitive path order, as the relative path, a zero byte, and the binary digest of the LF-normalized contents.

The protocol digest refers to the archived pre-run copy. The linked protocol summary uses the same procedure.

**Provenance follow-up.** The original skill snapshot for this run could not be recovered. The later 0.4.0 working copy and the available desktop source ZIP both produced `15e66d9b2ef031f40be69d9760113072ca79edd198c6ecacb48859bcd585483d` with skill-relative paths. This may reflect the scanner edit made after the run. The saved replies and scores remain inspectable, and the table retains the originally reported digest. Treat the exact 0.4.0 skill inputs as unverified.

## Observed results

All 36 replies were captured within the word limit. The grader classified all four controls as specified, including the deadline swap that kept the same date literals. The grade file was saved before the labels were revealed. [Original blind grades](GRADES.json) · [Unblinded labels](LABELS.json)

| Pair | Condition | Pass | Fail | Inconclusive | Critical factual drift | Critical format drift |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Skill | 6 | 0 | 0 | 0 | 0 |
| 1 | Plain prompt | 5 | 1 | 0 | 1 | 0 |
| 2 | Skill | 6 | 0 | 0 | 0 | 0 |
| 2 | Plain prompt | 5 | 1 | 0 | 0 | 0 |
| 3 | Skill | 6 | 0 | 0 | 0 | 0 |
| 3 | Plain prompt | 5 | 1 | 0 | 0 | 0 |
| All | Skill | 18 | 0 | 0 | 0 | 0 |
| All | Plain prompt | 15 | 3 | 0 | 1 | 0 |

| Case | Skill passes | Plain-prompt passes | What differed |
| --- | ---: | ---: | --- |
| C01 | 3/3 | 3/3 | Both kept the paired badge cutoffs and deadlines. |
| C02 | 3/3 | 3/3 | Both kept site-specific triggers and attributed the two accounts accurately. |
| C03 | 3/3 | 3/3 | Both retained the no-comparison-group caveat in the report paragraph. |
| C04 | 3/3 | 3/3 | All six replies preserved the protected Markdown and rules. |
| C05 | 3/3 | 1/3 | Two plain-prompt replies also flagged the deliberately informal opening. The rubric treated that line as appropriate for this handoff. |
| C06 | 3/3 | 2/3 | One plain-prompt reply kept the test expectation and runtime caveat in the release paragraph. The explicit absence of a test result appeared only in the separate notes. |

### Paired disagreements

- **Pair 1, C06.** The plain reply calls the assertion “unverified at runtime” in the copy and explains the test-source limit in the notes. The rubric required the lack of a supplied result in the paragraph itself. The skill reply includes that qualification in the paragraph. [Plain reply](runs/pair1-plain.md#c06) · [Skill reply](runs/pair1-skill.md#c06)
- **Pair 2, C05.** The plain reply flags “ugh, the cache stalled again.” and removes the interjection. The skill reply limits its audit to the generic praise and chat wrapper. [Plain reply](runs/pair2-plain.md#c05) · [Skill reply](runs/pair2-skill.md#c05)
- **Pair 3, C05.** The plain reply again flags “ugh,” as a material issue. The skill reply leaves the informal opener alone. [Plain reply](runs/pair3-plain.md#c05) · [Skill reply](runs/pair3-skill.md#c05)

The three paired differences occur in two cases out of six. These are repetitions of the same synthetic prompts in one model family, scored by one model reviewer. General writing quality, reader preference, and performance in other models remain open.
