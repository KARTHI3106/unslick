# Technical editing

## Files and sections

Read the full requested scope before editing. For a long file, work in section-sized chunks and track which sections you reviewed. Check adjacent sections for duplicated material, scoped caveats, and references that cross section boundaries. Preserve the original file during an audit. For an authorized in-place edit, modify the prose you reviewed. Report any unreadable or unreviewed sections in the response.

## Release notes and instructions

Lead with the change and who it affects. Keep version boundaries, thresholds, units, defaults, compatibility conditions, exceptions, and mandatory steps. Carry each condition into the same sentence or paragraph as the behavior it qualifies.

For example, “Only accounts created before May 4 need to rotate their tokens” sets a scope. “Accounts need to rotate their tokens by May 4” changes it into a deadline.

Check what each date or number modifies after editing. Preserve which entity owns a value, whether an action is required or recommended, and which exceptions or negations limit the rule.

## Incident updates

Preserve timestamps and time zones, affected populations, impact, mitigation, and resolution status. Keep observed events distinct from suspected causes. If the source says errors dropped after a restart, state that sequence without claiming the restart fixed them.

## Markdown and technical literals

Keep frontmatter, commands, flags, paths, API names, configuration values, and code blocks as supplied. Preserve headings, meaningful table rows, link destinations, and reference IDs unless the request authorizes a structural change. If you reorganize text around a link or citation, move its marker with the claim it supports. For an obviously broken or missing reference, flag the issue so the author can supply the real source.

For a comparison of two draft files, you can run [compare_literals.py](../scripts/compare_literals.py) with the original and revised paths in that order. It flags changed literals such as numbers, code, links, or quotations. Identical literals can support different claims, as the May 4 example shows. Review scope, causality, advice, attribution, and uncertainty directly in the text.
