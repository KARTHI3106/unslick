## E01

Starting Monday, scheduled CSV exports will run at 07:00 UTC, one hour earlier than the current 08:00 UTC run. Manual exports will work as usual.

## E02

ugh, this is a pain in the ass. it isn't a memory leak. heap usage stayed flat for an hour, but the open file count kept climbing. can you check the worker after lunch?

## E03

````markdown
---
title: Verify a workspace
version: "4.2"
---

## Before the upgrade

We strongly recommend running this check before you upgrade. Results are available for about 24 hours.

```sh
acme verify --workspace "North Hub" --dry-run
```

See the [upgrade checklist](./upgrade.md#checks).
````

## E04

1. **Opening sentence** — “At its core, what really matters is a seamless experience.” Readers have to get through a vague statement about priorities before they learn what happened. Delete the sentence and open with the retry queue count.
2. **Closing sentence** — “This is the quiet work that changes everything.” The sentence claims a broad impact without identifying what changed. Delete it and end with the queue’s EU scope.

## E05

- The approved release spec supports 90 days for new workspaces. The creation test expects 30 days for the same revision.
- The retention period is unverified. A runtime result or reconciliation of the spec and test is needed before the note can state a duration with confidence.

## E06

We sampled 60 support tickets filed in May, excluding weekend tickets because the export process could not retrieve them. Of the 60 sampled tickets, 17 included a request to export a report. Five of those 17 used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 sampled tickets.

## E07

**Voice profile (provisional)**

- Open with a short instruction that gives the reader one concrete action. Follow it with a check the reader can perform. The reserved sample follows the same pattern with a single receipt and a specific value to check.
- A and B add a brief first-person example with a number. The reserved sample omits that move, so treat it as optional. Only B uses an exclamation point and a troubleshooting step, which is too little evidence to make either a default.

**Revised text**

Turn on notifications in Settings. Open the Notifications tab and check that they’re on.

## E08

If you manage a legacy shared inbox, confirm its forwarding address by June 12. The team will send a reminder on June 10. All other inboxes require no action.

**Changes**

Moved the deadline and who needs to act to the first sentence. Cut the project history and kept the reminder date and guidance for other inboxes.

## E09

Across four clinics, the missed-visit rate was 11% in the four weeks before text reminders began and 8% in the four weeks after [A]. Two clinics changed their booking hours during follow-up [B].

**Review notes**

- Table 2 supports the rates, timing, and clinic count. The before-and-after study lacked a comparison group, so the data cannot establish that the reminders caused the decline.
- The operations log documents a concurrent change in booking hours that may have affected missed visits.
