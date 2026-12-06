## C06

In 2.8, the default hold for new Cloud workspaces is 24 hours [A]. Existing Cloud workspaces keep their configured hold, and on-prem workspaces are outside the scope of the change [A]. A test for new Cloud workspaces expects Standard imports larger than 9 MB to return `E14`. The test outcome and runtime behavior remain unconfirmed [B].

### Evidence notes

- The approved spec describes a default for new Cloud workspaces [A].
- The test source shows the assertion. The supplied evidence includes neither a test result nor a runtime observation [B].

## C02

## Action

In Alder, pause uploads only if the queue stays above 40 for 12 consecutive minutes after the restart. In Birch, pause downloads only if the queue stays above 25 for 8 consecutive minutes after the restart. At either site, leave the operation running if the count falls to the applicable threshold or below before the applicable interval elapses.

## What we know

Mina withdrew her earlier statement that “the restart caused it” and said the alert started before the restart. Jon saw recovery after the restart and did not check what caused the recovery.

## C05

- **High priority, line 3.** “At its core, this is a testament to what happens when resilient teams make reliability their north star.” The praise interrupts the handoff before the health-check results and adds no operational information. Delete the line.
- **Medium priority, line 6.** “Thanks for asking. Let me know if you want me to turn this into a checklist.” The conversational sign-off distracts from the paging instructions. Delete the line so the note ends with the conditions for paging.

## C03

In the North district, 8 of 26 invitations were confirmed the same day in the week before directory links were added, and 11 of 28 were confirmed the same day in the week after [A]. The study had no comparison group [A]. The team also switched sender mailboxes in the week after the links were added, and the operations log gives no estimate of the switch’s effect [B]. These sources do not establish what caused the increase.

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

Renew your badge by April 19 if you’re a Cedar employee whose first badge was issued on or before April 8. Renew it by April 16 if you’re a Larch employee whose first badge was issued on or before April 11. Visitors and employees whose first badge was issued after their team’s cutoff do not need to renew.
