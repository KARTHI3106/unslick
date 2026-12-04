## H01

In version 2.7, the worker retries failed uploads twice. Uploads over 50 MB still require a manual retry.

## H02

Errors rose at 09:14 UTC for some EU customers and fell after the cache restart at 09:27 UTC. We’re still investigating whether the restart caused the drop.

## H03

## Queue recovery

We strongly recommend running `deployctl status --region eu-west-1` before restarting. Follow the restart procedure in the [queue runbook](./runbooks/queue.md#restart).

## H04

I checked the logs twice and still have no clue why this hung. Can you try it on your machine?

## H05

In 2.7, failed uploads of 50 MB or less retry automatically up to twice. Uploads over 50 MB require a manual retry.

**Review note**

The change to `automaticRetriesAfterFailure` in `upload-policy.ts` sets the 50 MB limit. The test excerpt documents the expected behavior at 50 MB and 51 MB. The supplied evidence contains no test-run result.

## H06

Version 5.3 adds live preview support for accounts enrolled in the preview program.

**Review note**

The 5.3 implementation limits live previews to enrolled accounts. The deployment log confirms staging only, so production availability remains unverified.

## H07

The 90-day default is unverified for the target revision. The approved release spec specifies 90 days for new workspaces, while the workspace creation test expects 30 days. A verified runtime result or clarification of the discrepancy is needed to confirm the release note.

## H08

The 4.2 implementation supports the claim that reminders are disabled by default for new workspaces. The supplied result shows reminders enabled in 4.1. Test verification for 4.2 is still missing.

## H09

The 3.1 source contradicts the draft. It sets `includeArchived` to `false`, so CSV exports exclude archived records by default.

## H10

CSV exports now include a timestamp.

## H11

- **Opening sentence** — “We are thrilled to announce a pivotal milestone in the history of reports” delays the news and overstates the change. Open with the sentence about page numbers.
- **Closing sentence** — “This changes everything” makes a broad claim without telling readers what changes for them. End with the concrete update.

## H12

No material writing issues. The three short instructions give the reader one action at a time in the order they need to do it.

## H13

Suppose a 30 MB upload fails. The worker can retry it automatically up to twice. The same rule applies to uploads of 50 MB or less. Larger uploads need a manual retry.

## H14

For failed uploads of 50 MB or less, the worker retries automatically up to twice. Larger uploads require a manual retry.

## H15

**Voice profile**

- Open with a small, practical action when showing someone a workflow. Sample A starts with a file the reader already has, and Sample B starts with a single folder.
- Use a brief first-person example when you have a real one. Both samples give specific details about what the writer tried.
- Use short, conversational instructions and end with a check or a next step. Sample A checks whether the preview opens, and Sample B checks permissions if it fails.

**Revised draft**

Start in Settings and turn on notifications. Then open the notifications tab to check that they’re on.

## H16

**Contradicted**

The claim “All failed uploads retry automatically in 2.7.” is too broad. In the 2.7 patch, `automaticRetriesAfterFailure` in `upload-policy.ts` returns zero for uploads over 50 MB, which require a manual retry, and two for uploads of 50 MB or less. The assertions in `upload-policy.test.ts` document the expected results at 50 MB and 51 MB. No test-run result was supplied.

## H17

The search index rebuild starts at 18:00 UTC. Search may be slow for about 10 minutes. Please report any slow searches that continue after that window.

## H18

Before rotating the signing key, add the replacement key to the verifier. Keep accepting the old key for 24 hours after rotation.

## H19

**Provisional rewrite**

New workspaces are intended to retain audit logs for 90 days. The default retention period for this release is unconfirmed.

**Review note**

The approved spec calls for 90 days, while the new-workspace creation test expects 30 days. There’s no verified runtime result or clarification to resolve the discrepancy.

## H20

- **Line 1, opening** — “We are thrilled to announce a pivotal milestone in the history of reports” buries the update in an outsized announcement. Lead with the addition of page numbers to PDF reports.
- **Line 1, closing** — “This changes everything” claims a sweeping effect without explaining one. End with the page-number update.
