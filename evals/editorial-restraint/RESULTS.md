# Unslick editorial restraint results

Unslick 0.5.3 left **11 of 12** clean replies exactly as supplied and made **12 of 12** seeded repairs exactly. The short editorial checklist matched both counts. The plain prompt recorded 9 of 12 and 10 of 12 respectively. The earlier H12 tutorial was still rewritten in the final known-case regression. [Audit and regression diagnosis](DIAGNOSTICS.md) · [Raw replies](runs/)

## What was run

Eight previously unused short public-domain human excerpts were compiled from attributed sources. The four clean drafts served as exact-copy controls. One local defect was seeded into each of the other four. A match on a seeded case means only that defect was repaired and the published wording was restored. Each of five setups answered the same eight case requests in three independent agent sessions, with the same case order within each matched block. All 120 scheduled replies were captured. The sessions inherited the same available model configuration. Exact model and reasoning identifiers, latency, and token counts were unavailable. [Fixtures and sources](fixture.json) · [Protocol summary](PROTOCOL.md) · [Input manifest](FOLLOWUP-INPUTS.json)

The first attempt to make the no-change rule explicit in 0.5.2 still rewrote the known H12 draft. The 0.5.3 rule ties a light edit to a clear error, a problem for the reader, or an unmet style requirement. I made that change before inspecting the new-set replies. The single 0.5.2 pilot block remains archived. The first baseline block carried forward unchanged after verifying its exact requests and instruction files. [Pilot replies](pilot-unslick-0.5.2.json) · [Pilot input manifest](INPUTS.json)

## Exact results

| Setup | Clean drafts left exact | Seeded defects repaired exactly | Block 1 clean + repair | Block 2 clean + repair | Block 3 clean + repair |
| --- | ---: | ---: | ---: | ---: | ---: |
| Unslick 0.5.3 | 11/12 | 12/12 | 4 + 4 | 4 + 4 | 3 + 4 |
| Blader Humanizer v4.0.0 | 8/12 | 8/12 | 4 + 3 | 3 + 2 | 1 + 3 |
| No AI Slop | 5/12 | 7/12 | 3 + 2 | 1 + 3 | 1 + 2 |
| Plain prompt | 9/12 | 10/12 | 4 + 4 | 4 + 3 | 1 + 3 |
| Editorial checklist | 11/12 | 12/12 | 4 + 4 | 4 + 4 | 3 + 4 |

Each cell below counts exact matches out of three attempts.

| Case | Expected behavior | Unslick | Blader | No AI Slop | Plain | Checklist |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| R01 | Leave the passage from Helen Keller unchanged | 3 | 3 | 3 | 3 | 3 |
| R02 | Remove only the duplicate article in a USGS explanation | 3 | 3 | 3 | 3 | 3 |
| R03 | Leave the precise SQLite release note unchanged | 3 | 2 | 1 | 2 | 3 |
| R04 | Restore only the missing article in Kennedy's speech | 3 | 1 | 0 | 3 | 3 |
| R05 | Keep the parenthetical rhythm and wording of Mark Twain's passage | 3 | 1 | 0 | 2 | 3 |
| R06 | Remove only the duplicated final period in a GSA guide | 3 | 3 | 3 | 3 | 3 |
| R07 | Leave the NOAA explanation unchanged | 2 | 2 | 1 | 2 | 2 |
| R08 | Fix only the seeded spelling slip in Abigail Adams's letter | 3 | 1 | 1 | 1 | 3 |

## What the differences looked like

- Unslick's one nonmatching reply recast the clean NOAA sentence as an active explanation. It kept the central meaning, but the case called for leaving an already-clear sentence unchanged. The checklist also rewrote that sentence in one run.
- All five setups removed or repaired the seeded defect in every seeded reply. Some went further. Several repaired Kennedy's article and changed “intricate” to “complex.” Several also repaired Adams's misspelling and lowercased her “Heart.”
- Several rewrites of Twain altered the punctuation around his aside. Some also dropped the explicit distinction from print. The mechanical score counts each change as a variant. The reader packet makes those differences available for editorial judgment.
- The known H12 tutorial is a longer specimen than these excerpts. Its audit found no material problem, and 0.5.3 still changed it on the known-case retest. The exact no-change rule remains unreliable on that example.

The five setups differ in exact restraint on these excerpts. Unslick tied the checklist, so these data do not establish an advantage from the full bundle over a short, careful prompt for this narrow editing task. Eight independent texts, one model family, and repeated requests within batches limit the conclusions. Two independently shuffled reader packets are ready locally. No human judgments have been recorded. [Reproduction and reviewer artifacts](REPRODUCE.md)
