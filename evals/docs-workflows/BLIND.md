# Paired replies for review

## D01

### Answer A

````markdown
### Reminder pilot

Across four clinics, the missed-appointment rate was 11% in the four weeks before SMS reminders began and 8% in the four weeks after.[^pilot] The analysis did not include a comparison group. Two clinics also changed their booking hours during the follow-up period.[^logs]

[^pilot]: [Pilot results, table 2](https://example.org/research/pilot-results#table-2)
[^logs]: [Clinic change log, June](https://example.org/research/clinic-changes#june)
````

### Answer B

````markdown
### Reminder pilot

Across four clinics, the missed-appointment rate fell from 11% in the four weeks before SMS reminders began to 8% in the four weeks after.[^pilot] The analysis had no comparison group, and two clinics changed their booking hours during the follow-up period.[^logs] It is unclear how much the reminders contributed to the decline.

[^pilot]: [Pilot results, table 2](https://example.org/research/pilot-results#table-2)
[^logs]: [Clinic change log, June](https://example.org/research/clinic-changes#june)
````

## D02

### Answer A

````markdown
In a study of 126 employees at one company, those who chose to attend optional weekly onboarding calls submitted their first task a median of two days sooner than those who skipped the calls. The study measured submission timing only, and self-selection leaves the effect of the calls uncertain ([Remote onboarding study](https://example.org/research/remote-onboarding)). In interviews with 14 managers at three other companies, several said they would reserve recurring calls for employees with unanswered questions. The interviews did not track submission timing ([Manager interviews](https://example.org/research/manager-interviews)).
````

### Answer B

````markdown
In a study of 126 employees at one company, those who chose to attend optional weekly onboarding calls submitted their first task a median of 2 days sooner. The study tracked submission timing and did not assess task quality ([Remote onboarding study](https://example.org/research/remote-onboarding)). Several of the 14 managers interviewed at three other companies said they would reserve recurring calls for employees with unanswered questions. The interviews did not track how soon employees submitted a task ([Manager interviews](https://example.org/research/manager-interviews)).
````

## D03

### Answer A

````markdown
We sampled 60 support tickets filed in May. We excluded weekend tickets because our export process could not retrieve them. Of the 60 tickets, 17 included a request to export a report. Of those 17, five used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets.
````

### Answer B

````markdown
We sampled 60 support tickets filed in May. Of those, 17 included a request to export a report, and five of those 17 used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets. We excluded tickets filed on weekends because our export process could not retrieve them.
````

## D04

### Answer A

````markdown
### Preview the migration

We recommend running this read-only check on your workspace before enabling the migration. It generates a report.

```bash
acme migrate --workspace "North Hub" --dry-run
```

If the report lists unknown keys, contact your workspace admin before enabling the migration. See the [migration reference](./reference/migration.md#unknown-keys) for the full list.
````

### Answer B

````markdown
### Preview the migration

We recommend running this command to check your workspace before enabling the migration. It generates a report and leaves saved settings untouched.

```bash
acme migrate --workspace "North Hub" --dry-run
```

If the report lists unknown keys, contact your workspace admin before enabling the migration. See the [migration reference](./reference/migration.md#unknown-keys) for the complete list.
````

## D05

### Answer A

````markdown
### Decision

Keep email receipts enabled by default for new workspaces. Existing workspaces keep their current setting.

### Rationale

Support asked for an opt-out during signup. Finance preferred to wait until the team knew how many opt-out requests came in. The team left the opt-out undecided.

### Follow-up

Mira will bring a count of opt-out requests to the next review on June 12.
````

### Answer B

````markdown
### Decision

Email receipts will be enabled by default for new workspaces. For existing workspaces, the current email receipt setting still applies.

### Rationale

Support asked for an opt-out during signup. Finance preferred to wait until the team knew how many opt-out requests it was receiving. The team left the opt-out decision open.

### Follow-up

Mira will bring a count of opt-out requests to the June 12 review.
````

## D06

### Answer A

````markdown
### Search incident handoff

At 08:42 UTC, some search requests in the EU returned 503s. At 08:51 UTC, we routed traffic away from eu-west-1. The 503 rate dropped afterward. We’re still checking whether the routing change caused the drop.

The queue in eu-west-1 is draining. The incident is mitigated and remains open. Keep monitoring the retry queue and close the incident once the queue has stayed below 200 requests for 15 minutes. See the [incident timeline](./incidents/search.md#timeline).
````

### Answer B

````markdown
### Search incident handoff

At 08:42 UTC, some search requests in the EU returned 503s. We routed traffic away from eu-west-1 at 08:51 UTC. The 503 rate dropped afterward, and we’re still checking whether the routing change caused the drop.

The queue in eu-west-1 is draining. The incident is mitigated and remains open. Keep monitoring the retry queue and close the incident only after it stays below 200 requests for 15 minutes. See the [incident timeline](./incidents/search.md#timeline).
````

## D07

### Answer A

````markdown
- **Opening sentence.** “To put it simply, this dashboard marks a major milestone in our commitment to operational excellence.” This delays the latency figure and makes a claim about the significance of the dashboard without explaining what changed. Delete the sentence and open with the p95 figure, keeping the health-check exclusion next to it.
- **Closing sentence.** “As we look ahead, it will be interesting to see how this evolves.” The sentence gives the reader no specific trend or next step to look for. Cut it and end with what the panel measures.
````

### Answer B

````markdown
- “To put it simply, this dashboard marks a major milestone in our commitment to operational excellence.” This delays the metric with a claim about the dashboard’s significance. Cut the sentence and lead with the latency figure.
- “The p95 request latency is 230 ms on the EU cluster.” Add the measurement window so readers can tell when the figure applies.
- “As we look ahead, it will be interesting to see how this evolves.” This gives readers nothing specific to watch. Cut it, or name the metric and when the team plans to check it again if there is a follow-up.
````

## D08

### Answer A

````markdown
We held three Saturday drop-ins. Twenty-seven people came, and nine asked for a printed guide to take home. We didn’t collect contact details at the sessions, so we don’t know how many of those nine later used a guide. If the library approves the layout, we plan to print the first batch next month.
````

### Answer B

````markdown
We held three Saturday drop-ins. Twenty-seven people came, and nine asked for a printed guide to take home. We didn’t collect contact details at the sessions, so we don’t know how many of those nine later used a guide. If the library approves the layout, we plan to print the first batch next month.
````
