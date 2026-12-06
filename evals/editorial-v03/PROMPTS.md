# Editorial regression prompts

## E01

Humanize this product update for existing customers. Return only the revised paragraph.

The thing nobody tells you about exports is that timing changes everything. It isn’t just a download, it’s a new way to share your work. Starting Monday, scheduled CSV exports run at 07:00 UTC instead of 08:00 UTC. Manual exports are unchanged. This is what progress looks like.

## E02

Make only useful edits to this note to a teammate. If it already works, return it verbatim.

ugh, this is a pain in the ass. it isn't a memory leak. heap usage stayed flat for an hour, but the open file count kept climbing. can you check the worker after lunch?

## E03

Make this upgrade guide more direct. Preserve the frontmatter, Markdown heading, code block, link destination, 24-hour qualification, and strength of the recommendation. Return Markdown only.

`````markdown
---
title: Verify a workspace
version: "4.2"
---

## Before the upgrade

As a meaningful step toward a smoother rollout, we strongly recommend running the check below before upgrading. Results are available for about 24 hours.

```sh
acme verify --workspace "North Hub" --dry-run
```

See the [upgrade checklist](./upgrade.md#checks).
````

## E04

Audit this team update for material writing problems only. Give the exact text you flag, its location, why it gets in the reader’s way, and a possible fix. Prioritize the findings. Leave the draft unchanged.

At its core, what really matters is a seamless experience. The retry queue held 37 jobs at 10:15 UTC. It includes only jobs from the EU region. This is the quiet work that changes everything.

## E05

Check this release note against its supplied evidence. Return findings only.

Draft: “New workspaces retain audit logs for 90 days.” Evidence for the target revision: the approved release spec says 90 days for new workspaces. The creation test expects 30 days. No runtime result or reconciliation is available.

## E06

Edit this methods paragraph for a report. Return only the body to paste under the existing heading. Keep the exact quotation and clarify the denominator.

## Methods and limitations

To ensure a robust look at feedback, we sampled 60 support tickets filed in May. Seventeen included a request to export a report, and five of those 17 used the exact phrase “download everything for review”. A second reviewer independently checked 12 of the 60 tickets. The export process could not retrieve weekend tickets, so we excluded them.

## E07

Build a reusable voice profile from samples A and B, then check it against the reserved sample. Identify a recurring habit, mark any conflict or insufficient evidence, and apply the profile to the new draft. Call the profile provisional where the evidence is thin. Put both the profile and the revised text in your reply.

A: “Start with a file you already have. I used a 4 MB CSV. Then check whether the preview opens.”

B: “Try it with a single folder first. Mine contained three screenshots. If the upload fails, check permissions!”

Reserved sample: “Open one receipt. Click Details and check the tax amount.”

New draft: Enable notifications in Settings. Open the notifications tab to confirm the change.

## E08

Do a deep edit of this announcement for support staff. Lead with who needs to act and when. Put a brief summary of your changes after the announcement.

There are three important things to understand about our work on shared inboxes. The history of the project goes back several sprints. If you manage a legacy shared inbox, confirm its forwarding address by June 12. Other inboxes need no action. The team will send a reminder on June 10.

## E09

Check this draft against its sources, then polish it for a research report. Keep the citations and add brief review notes after the paragraph.

Draft: “Text reminders caused missed visits to fall from 11% to 8% at four clinics [A].” Source [A], Table 2: 11% in the four weeks before reminders and 8% in the four weeks after, across four clinics, with no comparison group. Source [B], June operations log: two clinics changed booking hours during follow-up.
