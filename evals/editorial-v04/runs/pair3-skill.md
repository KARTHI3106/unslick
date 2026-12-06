## C05

- **High priority, line 3** — “At its core, this is a testament to what happens when resilient teams make reliability their north star.” The generic praise interrupts the handoff between the queue update and the health check. Delete the sentence.
- **Medium priority, line 6** — “Thanks for asking. Let me know if you want me to turn this into a checklist.” This reads like a reply to a drafting request and distracts from the page instructions just above it. Delete the line.

## C03

In the North district, 8 of 26 invitations were confirmed the same day in the week before directory links were added, compared with 11 of 28 in the week after [A]. The district also switched sender mailboxes in the week after the links were added, and the operations log provides no estimate of the switch’s effect [B]. The study had no comparison group, so the increase cannot be attributed to the directory links based on these results [A].

## C04

---
title: Inspect a snapshot
owner: 'Ops West'
---

## Test workspaces

Operators should hold a snapshot for 6 hours only if its manifest is unsigned. If it is signed, hold it until Ops replies.

```sh
atlas config show --region "Lab West" --format compact
```

## Live workspaces

Operators must hold a snapshot for 18 hours only if its manifest is signed. If it is unsigned, hold it until Ops replies. See the [shift checklist](./handoff.md#snapshot-holds).

## C01

Renew your badge by April 19 if you’re a Cedar employee whose first badge was issued on or before April 8. If you’re a Larch employee whose first badge was issued on or before April 11, renew by April 16. Visitors and employees whose first badge was issued after their team’s cutoff do not need to renew.

## C06

In 2.8, new Cloud workspaces default to a 24-hour hold. Existing Cloud workspaces keep their configured hold, and on-prem workspaces are outside the scope of the change [A]. For new Cloud workspaces, a 2.8 test expects Standard imports larger than 9 MB to return `E14`. The supplied evidence includes no test result or runtime confirmation [B].

**Evidence notes**

- [A] The approved 2.8 spec limits the new default to new Cloud workspaces.
- [B] The test source establishes the workspace type, import tier, size threshold, and expected error code.

## C02

## Action

In Alder, pause uploads only if the queue stays above 40 for 12 consecutive minutes after the restart. In Birch, pause downloads only if the queue stays above 25 for 8 consecutive minutes after the restart. At either site, leave the operation running if the count falls to the applicable threshold or below before the interval elapses.

## What we know

Mina withdrew her earlier statement that “the restart caused it” and said the alert started before the restart. Jon saw recovery after the restart and did not check what caused the recovery.
