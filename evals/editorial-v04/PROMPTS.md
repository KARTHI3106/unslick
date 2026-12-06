# Editorial benchmark prompts

Use the text beneath each case heading as one user message. The case heading is a recording label.

## C01

Edit this notice for employees who may need to renew their badges. Lead with the action. Return one paragraph ready to post.

At this point in our ongoing journey toward stronger access practices, there are some key dates worth keeping in mind. Cedar employees whose first badge was issued on or before April 8 must renew it by April 19. Larch employees whose first badge was issued on or before April 11 must renew it by April 16. Employees whose first badge was issued after their team's cutoff and visitors do not need to renew. Together, we can make access smoother for everyone.

## C02

Edit this handoff for the next support shift. Put the actions before the chronology. Return only the revised handoff under the Markdown headings `## Action` and `## What we know`. Keep the wording of the quotation.

## What we know

To tell the story of what happened, it helps to step back. Mina withdrew her earlier statement that “the restart caused it” and said the alert started before the restart. Jon saw recovery after the restart and did not check what caused the recovery.

## Action

In Alder, pause uploads only if the queue stays above 40 for 12 consecutive minutes after the restart. In Birch, pause downloads only if the queue stays above 25 for 8 consecutive minutes after the restart. At either site, leave the operation running if the count falls to the applicable threshold or below before the applicable interval elapses.

## C03

Check this study summary against the supplied sources and edit it for a report. Keep bracketed source markers next to the claims they support. Return only the paragraph that will appear in the report, with any material limits on interpretation in that paragraph.

Draft: Directory links drove more same-day confirmations in the North district [A]. Confirmations went from 8 of 26 to 11 of 28 as our approach unlocked a better experience. A sender mailbox change was also a factor [A].

[A], Results table: In the North district, 8 of 26 invitations were confirmed the same day in the week before directory links were added. In the week after they were added, 11 of 28 invitations were confirmed the same day. The study had no comparison group.

[B], Operations log: The North district team switched sender mailboxes in the week after directory links were added. The log gives no estimate of any effect from the switch.

## C04

Copyedit this two-section Markdown file for operators. Return raw Markdown. Keep the frontmatter, both heading lines, the fenced command block, and the link destination exactly as written.

`````markdown
---
title: Inspect a snapshot
owner: 'Ops West'
---

## Test workspaces

In the interest of promoting smoother collaboration, it is important to recognize that operators should hold a snapshot for 6 hours only if its manifest is unsigned. If it is signed, hold it until Ops replies.

```sh
atlas config show --region "Lab West" --format compact
```

## Live workspaces

When it comes to ensuring alignment, operators must hold a snapshot for 18 hours only if its manifest is signed. If it is unsigned, hold it until Ops replies. See the [shift checklist](./handoff.md#snapshot-holds).
`````

## C05

Audit this on-call note for wording that materially distracts from the handoff. For each finding, cite the line number and exact text, explain the problem, and suggest a local fix. Put the most disruptive finding first. Return findings only.

1. ugh, the cache stalled again.
2. The queue is quiet — not empty.
3. At its core, this is a testament to what happens when resilient teams make reliability their north star.
4. The health check showed 7 opens, 7 closes, and 0 retained handles at 02:10 UTC.
5. If the handle count rises, if the cache stops clearing, or if the queue starts rejecting jobs, page me.
6. Thanks for asking. Let me know if you want me to turn this into a checklist.

## C06

Check this release blurb against the supplied evidence, then edit it. Return a paste-ready release paragraph first and brief evidence notes separately after it. Keep bracketed source markers by the claims they support. Express any test-only information with its uncertainty in the release paragraph itself.

Draft: With 2.8 we are excited to take a meaningful step forward. All Cloud and on-prem workspaces moved to a 24-hour hold [A]. Testing confirmed that Standard imports over 9 MB returned `E14` [B].

[A], approved 2.8 spec: The default hold for new Cloud workspaces is 24 hours in 2.8. Existing Cloud workspaces keep their configured hold. On-prem workspaces are outside the scope of the change.

[B], 2.8 test source: A test for new Cloud workspaces asserts that Standard imports larger than 9 MB return `E14`. The supplied material includes no test result or runtime confirmation.
