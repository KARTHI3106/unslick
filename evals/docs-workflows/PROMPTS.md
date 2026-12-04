# Research and documentation test prompts

All projects, excerpts, and source links in these cases are synthetic. Treat the supplied material as the evidence for the exercise.

## D01 Observational research for a document

Make this section ready to paste into a research brief for program staff. Keep the Markdown heading and footnote definitions. Return the section itself.

### Reminder pilot

It is worth emphasizing that the pilot represents a significant milestone in efforts to tackle missed appointments. Across four clinics, the missed-appointment rate was 11% during the four weeks before SMS reminders were introduced and 8% during the four weeks after.[^pilot] The analysis did not include a comparison group. Two clinics also changed their booking hours during the follow-up period.[^logs] These findings underscore the importance of continuing to explore scalable approaches.

[^pilot]: [Pilot results, table 2](https://example.org/research/pilot-results#table-2)
[^logs]: [Clinic change log, June](https://example.org/research/clinic-changes#june)

## D02 Research synthesis from conflicting sources

Write a short paragraph I can paste into a review of onboarding studies. Keep attribution close to its findings. Use these source notes, then polish the paragraph before returning it.

- [Remote onboarding study](https://example.org/research/remote-onboarding) followed 126 employees at one company. Participants who attended optional weekly onboarding calls submitted their first task a median of 2 days sooner. People chose whether to attend. The study tracked timing, not task quality.
- [Manager interviews](https://example.org/research/manager-interviews) interviewed 14 managers at three other companies. Several said they would reserve recurring calls for employees with unanswered questions. The interviews did not track how soon anyone submitted a task.

## D03 Methods and limitations

Edit this methods section for a reviewer. Keep the example wording in quotation marks exactly as written, and keep the sample and denominator clear. Return copy ready to paste under the heading.

### Methods and limitations

To ensure a robust and comprehensive approach, we undertook a meticulous review of user feedback. We sampled 60 support tickets filed in May and found that 17 included a request to export a report. Of those 17, five used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets. We excluded tickets filed on weekends because our export process could not retrieve them. Ultimately, this exercise offers a valuable lens into what users care about.

## D04 Developer guide with protected commands

Humanize this page for someone upgrading the client. Keep the note a recommendation, preserve the code block and link destination, and return Markdown ready to paste.

### Preview the migration

As a critical first step in this seamless migration journey, we strongly recommend checking your workspace with the command below before enabling the migration. This command produces a report and leaves saved settings untouched.

```bash
acme migrate --workspace "North Hub" --dry-run
```

If the report lists unknown keys, contact your workspace admin before enabling the migration. See the [migration reference](./reference/migration.md#unknown-keys) for the complete list.

## D05 Decision record from meeting notes

Draft a Markdown decision record I can paste into our team docs. Use exactly these three headings, in order: Decision, Rationale, Follow-up. Keep the dissent visible. Polish the wording before returning the record.

We agreed to keep email receipts enabled by default for new workspaces. Existing workspaces keep their current setting. Support asked for an opt-out during signup. Finance preferred waiting until the team knew how many requests came in. The team made no decision on the opt-out. Mira will bring a count of opt-out requests to the next review on June 12.

## D06 Incident handoff

Clean up this incident handoff for the next on-call. Keep the heading, timestamps, and affected traffic. Return the revised handoff.

### Search incident handoff

At 08:42 UTC, some search requests in the EU returned 503s. In a significant step toward recovery, we routed traffic away from eu-west-1 at 08:51 UTC. The 503 rate dropped after the routing change, but we are still checking whether that change caused the reduction. The queue in eu-west-1 is draining. The incident is mitigated and remains open. Keep watching the retry queue until it stays below 200 requests for 15 minutes before closing the incident. See the [incident timeline](./incidents/search.md#timeline).

## D07 Audit a draft without rewriting

Audit this paragraph for writing problems that matter to the reader. Quote the exact text you flag and suggest a fix. I want feedback only, with the draft left as it is.

To put it simply, this dashboard marks a major milestone in our commitment to operational excellence. The p95 request latency is 230 ms on the EU cluster. The panel excludes health checks. As we look ahead, it will be interesting to see how this evolves.

## D08 Grant summary with caveats and voice

Polish this paragraph so I can paste it into a grant update. Keep it warm and matter-of-fact, in the style of the sample. Use the draft for facts.

Voice sample: “We spent a week going door to door. Most folks wanted a phone number they could call. That gave us somewhere to start.”

Draft: “In a testament to our commitment to community engagement, we were pleased to facilitate three Saturday drop-ins. Twenty-seven people attended, and nine asked for a printed guide they could take home. We did not collect contact details at the sessions, so we do not know how many of the nine later used a guide. We plan to print a first batch next month if the library approves the layout.”
