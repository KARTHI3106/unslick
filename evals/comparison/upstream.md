## H01

**Draft**

In version 2.7, the worker retries failed uploads twice. Uploads over 50 MB still require a manual retry.

**Remaining patterns**

The first sentence makes the reader wait for the size limit.

**Final rewrite**

In version 2.7, the worker retries failed uploads of 50 MB or less twice. If a larger upload fails, retry it manually.

## H02

**Draft**

Errors rose for some EU customers at 09:14 UTC. We saw a reduction in errors after restarting the cache at 09:27 UTC. We're still investigating whether the restart caused the drop.

**Remaining patterns**

“We saw a reduction in errors” can be stated directly. The order of events and the open question both matter.

**Final rewrite**

Errors rose for some EU customers at 09:14 UTC. Errors fell after we restarted the cache at 09:27 UTC. We're still investigating whether the restart caused the drop.

## H03

**Draft**

```markdown
## Queue recovery

Before initiating a restart, run `deployctl status --region eu-west-1`. See the [queue runbook](./runbooks/queue.md#restart) for the restart procedure.
```

**Remaining patterns**

“Before initiating a restart” is more formal than the instruction needs to be.

**Final rewrite**

```markdown
## Queue recovery

Run `deployctl status --region eu-west-1` before restarting. Follow the [queue runbook](./runbooks/queue.md#restart) to restart the queue.
```

## H04

**Draft**

I checked the logs twice and still have no clue why this hung. Can you try it on your machine?

**Remaining patterns**

No material issues. The note is direct and sounds like something you'd send to a teammate.

**Final rewrite**

I checked the logs twice and still have no clue why this hung. Can you try it on your machine?

## H05

The 2.7 patch sets two automatic retries for failed uploads of 50 MB or less. The test excerpt describes the intended boundary at 50 and 51 MB. The supplied materials include no test-run result.

**Draft**

Version 2.7 adds two automatic retries for failed uploads of 50 MB or less. Larger uploads require a manual retry.

**Remaining patterns**

“Larger uploads require a manual retry” should make clear that the instruction applies when the upload fails.

**Final rewrite**

In 2.7, failed uploads of 50 MB or less retry automatically up to twice. If a larger upload fails, retry it manually.

## H06

The 5.3 implementation limits live previews to accounts in the preview program. The deployment log confirms staging only. Production availability is unverified.

**Draft**

Version 5.3 enables live previews for accounts enrolled in the preview program.

**Remaining patterns**

“Enables” could sound like a rollout announcement. Phrase the note around who can use the feature in 5.3.

**Final rewrite**

Live previews in 5.3 are limited to accounts enrolled in the preview program.

## H07

Hold the 90-day claim. The approved release spec says new workspaces retain audit logs for 90 days, while the creation test expects a 30-day default at the same revision. The actual default is unverified.

## H08

The 4.2 implementation supports the draft. The test result applies to 4.1, and behavior in 4.2 has no supplied test result.

**Draft**

New workspaces start with reminders disabled in 4.2.

**Remaining patterns**

None. The scope and default are clear.

**Final rewrite**

In 4.2, new workspaces start with reminders disabled.

## H09

The 3.1 source sets `includeArchived` to `false` by default, so the draft reverses the setting.

**Draft**

CSV exports leave out archived records by default in 3.1.

**Remaining patterns**

None. The revised sentence states the default and the release it applies to.

**Final rewrite**

In 3.1, CSV exports exclude archived records by default.

## H10

**Draft**

CSV exports now include a timestamp.

**Remaining patterns**

None. The draft keeps the product change and removes the announcement and promotional closing.

**Final rewrite**

CSV exports now include a timestamp.

## H11

- “We are thrilled to announce a pivotal milestone in the history of reports.” This delays the actual news and gives a small change a sweeping claim of importance.
- “This changes everything.” The closing overstates the impact without naming any specific benefit.

## H12

No material writing problems. Each sentence gives a distinct step, and the steps follow the order in which the reader performs them.

## H13

**Draft**

If a 50 MB upload fails, the worker retries it up to twice. If a 51 MB upload fails, retry it manually. The automatic retry limit is 50 MB.

**Remaining patterns**

“Automatic retry limit” could be read as the number of attempts. Tie the size rule to the example.

**Final rewrite**

Say a 50 MB upload fails. The worker retries it up to twice, as it would for any smaller upload. Once you go over 50 MB, say with a 51 MB file, you have to retry it manually if it fails.

## H14

**Draft**

The worker retries failed uploads of 50 MB or less up to twice. Larger uploads require a manual retry.

**Remaining patterns**

The second sentence can tie the manual retry explicitly to a failed upload.

**Final rewrite**

For failed uploads up to and including 50 MB, the worker makes up to two automatic retries. Retry larger failed uploads manually.

## H15

**Reusable voice profile**

Open with one small action the reader can take now. Use a short imperative and address the reader directly. When you have a real example, give one concrete detail in first person, such as the size of a file you tried. End with a check or, if there is a known failure mode, one thing to try. Keep sentences short and use familiar words.

**Draft**

Turn on notifications in Settings. Now open the notifications tab to confirm the change.

**Remaining patterns**

“Confirm the change” leaves the reader to infer what to look for.

**Final rewrite**

Turn on notifications in Settings. Now open the notifications tab and check that they're on.

## H16

“All failed uploads retry automatically in 2.7.” The patch contradicts “all.” Failed uploads of 50 MB or less get two automatic retries. Failed uploads over 50 MB require a manual retry. The test excerpt checks the expected results at 50 MB and 51 MB. No test-run result was supplied.

## H17

The search index rebuild starts at 18:00 UTC. Search may be slow for about 10 minutes. If it’s still slow after that, please report it.

## H18

**Draft**

Add the replacement signing key to the verifier before rotating the key. Keep accepting the old key for 24 hours after rotation.

**Remaining patterns**

Put the timing first so the reader sees when to add the replacement key.

**Final rewrite**

Before rotating the signing key, add the replacement key to the verifier. Keep accepting the old key for 24 hours after rotation.

## H19

The approved spec says 90 days, while the creation test at the same revision expects a 30-day default. The actual behavior is unverified.

**Provisional rewrite**

The release spec calls for new workspaces to retain audit logs for 90 days. The default retention period is pending confirmation.

## H20

Reviewed all of [file-audit.md](file-audit.md), which has one prose section. The file is unchanged.

- “We are thrilled to announce a pivotal milestone in the history of reports.” The opening delays the news and overstates the importance of adding page numbers.
- “This changes everything.” The closing makes a sweeping claim without naming any effect.
