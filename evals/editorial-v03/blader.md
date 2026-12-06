## E01

Starting Monday, scheduled CSV exports run at 07:00 UTC instead of 08:00 UTC. Manual exports work as usual.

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

1. First sentence, “At its core, what really matters is a seamless experience.” The general claim makes readers wait for the queue status and gives them no way to tell what “seamless” means here. Cut the sentence and open with the queue count.
2. Last sentence, “This is the quiet work that changes everything.” The closing overstates what the queue snapshot shows. Cut it and end with the EU scope.

## E05

- The approved spec supports 90 days as the intended retention period for new workspaces. The creation test expects 30 days.
- The retention period in the target revision remains unverified. There is no runtime result or reconciliation to resolve the discrepancy.

## E06

We sampled 60 support tickets filed in May. We excluded weekend tickets because the export process could not retrieve them. Seventeen of the 60 tickets included a request to export a report. Five of those 17 used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets.

## E07

### Voice profile

Open with a short command that gives the reader one manageable step. Tell them what to check next. Both samples use a concrete first-person example in between. The reserved sample follows the same step-and-check pattern and skips the anecdote, so treat first-person details as optional. The profile is provisional on punctuation and troubleshooting. Only sample B uses an exclamation mark or gives a separate instruction for when something fails.

### Revised text

Turn on notifications in Settings. Open the notifications tab and check that they’re on.

## E08

If you manage a legacy shared inbox, confirm its forwarding address by June 12. The team will send a reminder on June 10. You can leave other inboxes as they are.

### Changes

I put the deadline and who it applies to in the first sentence and cut the project history and general opening.

## E09

Across four clinics, the missed-visit rate fell from 11% in the four weeks before text reminders began to 8% in the four weeks afterward [A]. Two clinics changed their booking hours during follow-up [B].

### Review notes

Table 2 has no comparison group. Whether the reminders caused the drop remains uncertain, and the booking-hours changes may have affected the missed-visit rate.
