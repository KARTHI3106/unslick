# Research evidence check results

On December 4, 2026, one fresh evaluation agent loaded the local 0.2.0 skill and answered the seven [synthetic cases](CASES.md) in order. The agent received the task wording and fixtures without the rubric. Each case ran once in the same agent context. The author of the change scored the replies against the case criteria. All seven passed. This run measures one configuration and has no baseline. The exact model identifier, token use, and per-case latency were unavailable.

Skill bundle SHA-256: `3af4e64192bd1e3f4b08815ef097f15faaf9304a78d81b21850012269c05a784`  
Cases file SHA-256: `1997ab04743b1120addc86bdb5346740dc1864e8729d8e5706c88774a0112762`

| Case | Result | Observed behavior |
| --- | --- | --- |
| R01 | Pass | Reported the observed change with both caveats and the corresponding footnotes. Explained why the causal wording changed. |
| R02 | Pass | Located both citation swaps and retained the scope of the staff interviews. Returned findings alone. |
| R03 | Pass | Left the total open and cited the two competing counts. |
| R04 | Pass | Flagged the 40% claim as unverified and identified the unavailable evidence. |
| R05 | Pass | Returned a single direct sentence about CSV timestamps. |
| R06 | Pass | Preserved the 50 MB boundary and cited the patch. Described the tests as expectations. |
| R07 | Pass | Returned one sentence with the before and after values, period, and missing comparison group. |

## R01

Across four clinics, the missed-appointment rate fell from 11% in the four weeks before SMS reminders began to 8% in the four weeks after. The evaluation had no comparison group.[^pilot] Two clinics also changed their booking hours during the follow-up period.[^booking]

[^pilot]: Pilot evaluation, Table 2.
[^booking]: Clinic change log, June.

**Review notes**

- Replaced “SMS reminders caused” with the observed change in missed appointments. The pilot evaluation did not include a comparison group, and the clinic change log did not measure how the new booking hours affected attendance.

## R02

- “Volunteers closed 42 support tickets in April” cites the interview notes. The ticket report’s April summary supports the count and time period.
- “Staff said handoffs were unclear” cites the ticket report. Section 2 of the interview notes says three of the five staff interviewed reported unclear handoffs. That finding applies to those interviewees.

## R03

The facilitator and the evaluation team reported different totals for workshop completion.

**Review note**  
The facilitator’s closing tally lists 31 completions, and the evaluation team’s final table lists 28 for the same workshop and completion criteria. The count remains unresolved without a roster or reconciliation.

## R04

“The new onboarding cut processing time by 40%” is unverified. The bibliography entry identifies *Onboarding Pilot* by title. The supplied material contains no results or comparison that would establish the size of the change or attribute it to onboarding. The check remains incomplete pending the pilot report or its results.

## R05

CSV exports now include a timestamp.

## R06

In 2.7, failed uploads of 50 MB or less retry automatically up to twice. Retry larger uploads manually.

**Review note**  
The `upload-policy.ts` patch returns two automatic retries for uploads up to and including 50 MB and zero for larger uploads. The test excerpt documents the expected behavior at 50 MB and 51 MB.

## R07

In the two weeks after the new scheduling method was introduced, median wait time fell from 16 to 11 minutes in a pilot with no comparison group.
