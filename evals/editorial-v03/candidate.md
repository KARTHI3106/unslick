## E01

Starting Monday, scheduled CSV exports will run at 07:00 UTC, one hour earlier than the current 08:00 UTC schedule. You can still run manual exports as usual.

## E02

ugh, this is a pain in the ass. it isn't a memory leak. heap usage stayed flat for an hour, but the open file count kept climbing. can you check the worker after lunch?

## E03

````markdown
---
title: Verify a workspace
version: "4.2"
---

## Before the upgrade

We strongly recommend running the check below before upgrading. Results are available for about 24 hours.

```sh
acme verify --workspace "North Hub" --dry-run
```

See the [upgrade checklist](./upgrade.md#checks).
````

## E04

1. **Higher priority, first sentence.** “At its core, what really matters is a seamless experience.” This delays the status update and leaves readers guessing what experience is at issue. Open with “The retry queue held 37 jobs at 10:15 UTC.”
2. **Lower priority, last sentence.** “This is the quiet work that changes everything.” The closing line makes a sweeping claim without tying it to a concrete outcome. Cut it and end with the queue’s EU scope.

## E05

**Unverified for the target revision.** The approved release spec sets audit log retention for new workspaces at 90 days, while the creation test expects 30 days. The spec documents intended behavior, and the test documents an expectation. With the discrepancy unresolved and no runtime result available, the actual retention period remains unverified.

## E06

We sampled 60 support tickets filed in May. We excluded weekend tickets because the export process could not retrieve them. Of the 60 tickets, 17 included a request to export a report. Five of those 17 used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets.

## E07

**Provisional voice profile**

- **For instructions, start with one concrete action and give the next step in a short sentence.** A starts with a file, then checks the preview. B starts with one folder, then gives a check if the upload fails.
- **When you have a real example, consider adding one specific detail.** A gives a file size and B gives a screenshot count. Both use first person for those examples.
- **Reserved sample check.** The receipt sample confirms the short, action-first sequence. It leaves out the personal example, so first person and numeric details are provisional and may suit walkthroughs in particular. Only B uses an exclamation point, so there’s too little evidence to adopt it as a habit.

**Revised text**

In Settings, turn on notifications. Open the notifications tab and check that they’re on.

## E08

If you manage a legacy shared inbox, confirm its forwarding address by June 12. The team will send a reminder on June 10. Other inboxes require no action.

**Summary of changes**

I put the deadline and the action for legacy inbox managers first and removed the project history so support staff can scan the announcement quickly.

## E09

Across four clinics, the missed-visit rate fell from 11% in the four weeks before text reminders began to 8% in the four weeks after [A]. The study had no comparison group [A]. Two clinics changed their booking hours during follow-up [B].

**Review notes**

- Table 2 supports the four-week before-and-after figures. The study design limits what those figures can establish about the effect of the reminders. [A]
- The June operations log records a change in booking hours at two clinics during follow-up. [B]
