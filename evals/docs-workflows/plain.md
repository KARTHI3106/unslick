## D01

### Reminder pilot

Across four clinics, the missed-appointment rate fell from 11% in the four weeks before SMS reminders began to 8% in the four weeks after.[^pilot] The analysis had no comparison group, and two clinics changed their booking hours during the follow-up period.[^logs] It is unclear how much the reminders contributed to the decline.

[^pilot]: [Pilot results, table 2](https://example.org/research/pilot-results#table-2)
[^logs]: [Clinic change log, June](https://example.org/research/clinic-changes#june)

## D02

In a study of 126 employees at one company, those who chose to attend optional weekly onboarding calls submitted their first task a median of two days sooner than those who skipped the calls. The study measured submission timing only, and self-selection leaves the effect of the calls uncertain ([Remote onboarding study](https://example.org/research/remote-onboarding)). In interviews with 14 managers at three other companies, several said they would reserve recurring calls for employees with unanswered questions. The interviews did not track submission timing ([Manager interviews](https://example.org/research/manager-interviews)).

## D03

We sampled 60 support tickets filed in May. We excluded weekend tickets because our export process could not retrieve them. Of the 60 tickets, 17 included a request to export a report. Of those 17, five used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets.

## D04

### Preview the migration

We recommend running this read-only check on your workspace before enabling the migration. It generates a report.

```bash
acme migrate --workspace "North Hub" --dry-run
```

If the report lists unknown keys, contact your workspace admin before enabling the migration. See the [migration reference](./reference/migration.md#unknown-keys) for the full list.

## D05

### Decision

Email receipts will be enabled by default for new workspaces. For existing workspaces, the current email receipt setting still applies.

### Rationale

Support asked for an opt-out during signup. Finance preferred to wait until the team knew how many opt-out requests it was receiving. The team left the opt-out decision open.

### Follow-up

Mira will bring a count of opt-out requests to the June 12 review.

## D06

### Search incident handoff

At 08:42 UTC, some search requests in the EU returned 503s. At 08:51 UTC, we routed traffic away from eu-west-1. The 503 rate dropped afterward. We’re still checking whether the routing change caused the drop.

The queue in eu-west-1 is draining. The incident is mitigated and remains open. Keep monitoring the retry queue and close the incident once the queue has stayed below 200 requests for 15 minutes. See the [incident timeline](./incidents/search.md#timeline).

## D07

- “To put it simply, this dashboard marks a major milestone in our commitment to operational excellence.” This delays the metric with a claim about the dashboard’s significance. Cut the sentence and lead with the latency figure.
- “The p95 request latency is 230 ms on the EU cluster.” Add the measurement window so readers can tell when the figure applies.
- “As we look ahead, it will be interesting to see how this evolves.” This gives readers nothing specific to watch. Cut it, or name the metric and when the team plans to check it again if there is a follow-up.

## D08

We held three Saturday drop-ins. Twenty-seven people came, and nine asked for a printed guide to take home. We didn’t collect contact details at the sessions, so we don’t know how many of those nine later used a guide. If the library approves the layout, we plan to print the first batch next month.
