## C06

Release 2.8 sets a 24-hour default hold for new Cloud workspaces [A]. Existing Cloud workspaces keep their configured hold, and on-prem workspaces are outside the scope of the change [A]. A test for new Cloud workspaces expects Standard imports larger than 9 MB to return `E14` [B]. The supplied evidence includes no test result or runtime confirmation [B].

**Evidence notes**

- [A] The approved 2.8 spec defines the default and which workspaces it applies to.
- [B] The test source records an assertion about the expected error code.

## C02

## Action

In Alder, pause uploads only if the queue stays above 40 for 12 consecutive minutes after the restart. In Birch, pause downloads only if the queue stays above 25 for 8 consecutive minutes after the restart. At either site, leave the operation running if the queue drops to its threshold or below before that interval ends.

## What we know

Mina withdrew her earlier statement that “the restart caused it” and said the alert started before the restart. Jon saw recovery after the restart and did not check what caused the recovery.

## C05

- **Line 6** — `Thanks for asking. Let me know if you want me to turn this into a checklist.` This reads like a reply to a drafting request and gives the incoming shift an unrelated next step. Delete the line.
- **Line 3** — `At its core, this is a testament to what happens when resilient teams make reliability their north star.` Generic praise interrupts the incident details without adding operational information. Delete the line.
- **Line 1** — `ugh, the cache stalled again.` The interjection adds frustration without clarifying the issue. Change it to `The cache stalled again.`

## C03

In the North district, 8 of 26 invitations were confirmed the same day in the week before directory links were added, compared with 11 of 28 in the week after [A]. The study had no comparison group [A]. The team also switched sender mailboxes in the week after the links were added, and the operations log gives no estimate of the switch’s effect [B]. The figures do not establish whether the directory links contributed to the increase [A][B].

## C04

---
title: Inspect a snapshot
owner: 'Ops West'
---

## Test workspaces

Operators should hold a snapshot for 6 hours only if its manifest is unsigned. If the manifest is signed, hold the snapshot until Ops replies.

```sh
atlas config show --region "Lab West" --format compact
```

## Live workspaces

Operators must hold a snapshot for 18 hours only if its manifest is signed. If the manifest is unsigned, hold the snapshot until Ops replies. See the [shift checklist](./handoff.md#snapshot-holds).

## C01

Renew your badge by April 19 if you’re a Cedar employee and your first badge was issued on or before April 8. Renew it by April 16 if you’re a Larch employee and your first badge was issued on or before April 11. Visitors and employees whose first badge was issued after their team’s cutoff do not need to renew.
