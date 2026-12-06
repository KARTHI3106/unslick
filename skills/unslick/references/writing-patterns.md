# Writing patterns

Use the same cues for edits and audits. A clear **strong** signal can warrant a change on its own. For a **contextual** signal, show how the surrounding text or a repeated pattern gets in the reader's way. Treat **weak** signals as supporting clues. Read the draft in context before acting on any cue. Preserve intent, deliberate style, and facts.

## Openings and commentary

| Pattern | Signal | Example edit | Keep when |
| --- | --- | --- | --- |
| Delayed point | Strong when removable setup delays the point | “Before getting into the details, it's worth noting that exports run at noon.” → “Exports run at noon.” | The setup defines a term, establishes scope, or explains a prerequisite. A procedure can introduce the problem before giving the command that solves it. |
| Staged contrast | Strong | “It's more than a status page. It shows which regions are down.” → “The status page shows which regions are down.” | The contrast corrects a real misunderstanding or explains a trade-off. |
| Faux insight | Strong | “What nobody tells you about reports is that you can schedule them.” → “You can schedule reports.” | The author has evidence that the finding surprised readers or contradicted expectations. |
| Artificial reveal | Contextual | “The result? A weekly email with failed jobs.” → “A weekly email lists failed jobs.” | A question introduces a genuine answer or a colon introduces useful details. |
| Rhetorical setup | Contextual | “Ever wonder how to mute a channel? Open its settings.” → “To mute a channel, open its settings.” | The question is genuinely useful, such as a search-friendly FAQ heading. |
| Imagined objection | Strong | “You might think exports need a paid plan. They're available on every plan.” → “Exports are available on every plan.” | Readers have encountered that restriction or confusion. |
| Commentary without a consequence | Strong | “The queue cleared by noon. This shows what steady execution can achieve.” → “The queue cleared by noon.” | The commentary explains a mechanism, introduces a trade-off, or takes the reader from a rule to its practical consequence. |

## Endings

| Pattern | Signal | Example edit | Keep when |
| --- | --- | --- | --- |
| Fake-profound closer | Strong | “The app now opens offline. Some changes speak for themselves.” → “The app now opens offline.” | The closer is an intentional joke, opinion, or meaningful last line. |
| Summary recap | Contextual | “The server restarted at 09:27. To summarize, a restart took place at 09:27.” → “The server restarted at 09:27.” | A long report needs a summary or the ending synthesizes several findings. |
| Repeated echo endings | Strong | After sections on retries and backups, cut “Reliability starts here” and “This is what readiness looks like.” | The line adds a fact, consequence, or next step. Inspect endings across sections. |

## Rhythm and punctuation

| Pattern | Signal | Example edit | Keep when |
| --- | --- | --- | --- |
| Forced triads | Contextual | “We're focusing on quality, excellence, and high standards. We now check every invoice before sending it.” → “We now check every invoice before sending it.” | There are three distinct items or the rhythm is intentional. |
| Dramatic fragments | Contextual | “No download. No installer. Open this in your browser.” → “Open it in your browser without downloading or installing anything.” | Fragments make steps easier to follow or convey the writer's feeling. |
| Repeated sentence openings | Contextual | “I checked the logs. I checked the alerts. I checked the queue.” → “I checked the logs, alerts, and queue.” | The repeated phrasing keeps actions scannable, links successive steps of an explanation, or preserves deliberate emphasis. |
| Dashes and punctuation clusters | Contextual | “The sync runs at noon — every weekday — for all workspaces.” → “Sync runs at noon every weekday for all workspaces.” | The punctuation suits the writer's sample or marks a useful interruption. |
| Stacked qualifiers | Weak | “A restart might potentially help in some cases.” → “A restart might help in some cases.” | Distinct qualifiers limit different claims. Keep scope, probability, and exceptions. |

## Inflation and vagueness

| Pattern | Signal | Example edit | Keep when |
| --- | --- | --- | --- |
| Inflated significance | Strong | “This milestone transforms scheduling. Managers can schedule reports.” → “Managers can schedule reports.” | The author's evaluation adds a supported assessment. |
| Empty trailing clause | Contextual | “Reports open offline, reflecting our dedication to accessibility.” → “Reports open offline.” | The clause explains a real mechanism, cause, or result. |
| Vague attribution | Strong | “Experts say calls fell by 8%.” → Flag the source gap, or name the study identified elsewhere in the draft. | The attribution is precise in the surrounding paragraph. |
| Unsupported hype | Contextual | “The seamless upgrade keeps your settings.” → “The upgrade keeps your settings.” | The adjective has a concrete, supported meaning the reader needs. |
| Synonym cycling | Contextual | “The worker reads the queue. The processor sends the jobs.” → “The worker reads the queue and sends the jobs.” after confirming both terms denote the same component. | The terms name different components or roles. |
| Inflated verbs | Contextual | “The dashboard serves as the place where you view invoices.” → “The dashboard shows invoices.” | The wording names a precise role, state, operation, or relationship. Keep the term the reader needs to recognize in the product or its documentation. |
| Buried actor | Contextual | “Approval for a rollback was given by the on-call engineer.” → “The on-call engineer approved the rollback.” | The actor is unknown, unimportant, or deliberately omitted by the genre. |
| Interchangeable filler | Strong | “We're committed to serving our customers. Support now answers tickets on Saturdays.” → “Support now answers tickets on Saturdays.” | The line is required boilerplate or expresses a real position the author means to keep. |

## Formatting and draft artifacts

| Pattern | Signal | Example edit | Keep when |
| --- | --- | --- | --- |
| Decorative structure | Contextual | “**Status** The build passed. **Next Steps** Deploy Thursday.” → “The build passed. Deploy Thursday.” if the update is short and the structure serves no other purpose. | Headings, bullets, emphasis, and tables support navigation or instructions. |
| Chatbot wrapper | Strong | “Happy to help! The report is attached. Let me know if you'd like anything else.” → “The report is attached.” | The lines belong to a quoted chat or are part of the intended conversational tone. |
| Generic disclaimer | Contextual | “It's worth noting that results may vary. The pilot did not track overnight traffic.” → “The pilot did not track overnight traffic.” when this is the uncertainty being expressed. | A limitation affects the reader's interpretation or action. |
| Unresolved placeholders | Strong | “The trial ends [insert date].” → Flag the missing date for the author. | The placeholder belongs to a template. Preserve real citations and quoted markup. |
| Unneeded signposting | Contextual | “This section explains how to export the logs. In Reports, select Export logs.” → “In Reports, select Export logs.” | A signpost helps readers navigate a longer document or explains what's in scope. |

Terms such as “robust,” “seamless,” and “leverage” are weak clues. Edit them if they obscure a concrete point or cluster with other material problems. Use the meaning to choose a replacement. Punctuation and vocabulary alone establish neither bad writing nor authorship.

## Preservation checks

- Keep a real correction such as “It isn't a memory leak. The heap is stable, but the handle count keeps growing.”
- Preserve deliberate short steps such as “Open the logs. Find the request. Copy its ID.” Keep intentional fragments, humour, bluntness, profanity, dialect, repetition, and asides that belong to the writer.
- Keep “The data suggest a link, but the study did not establish causation” when that is the author's conclusion. Remove only wrappers that add nothing.
- Use concrete replacements from the draft or supplied evidence. If a better sentence needs information you do not have, leave the claim narrow or flag the gap.

## Technical explanations

Read the whole explanation before judging a sentence. Keep definitions before their examples, causes before their consequences when that order helps, and qualifiers with the claims they limit. Keep names for commands, fields, and precise concepts even when a broader term sounds smoother.

For an unclear term or scope, use the nearby sentences to resolve it first. Raise a finding when you can name a plausible misreading and show how it changes the claim or the reader's action.

For a light edit, start with a copy of the original. Before editing, make a private list of the exact spans to change and the concrete issue each change solves. Include clear errors, material ambiguity, and removable filler that adds no information. Apply only those replacements to the copy. Preserve connectors that guide the reader from a rule to an example and wording that already conveys the right idea. If the list is empty, return the copy verbatim.

For an audit, quote the shortest exact span that shows the problem. Use a line number when available or identify the section or paragraph. Lead with issues that change the meaning or action, then those that obscure the point. Group repeated findings and explain why any proposed edit helps the intended reader.

For a file-based audit, [scan_cues.py](../scripts/scan_cues.py) can locate mechanical cues such as dashes, bold spans, and stock phrases. Inspect each hit in context. Read the draft for structural issues such as staged contrasts, forced triads, and repeated endings, which require editorial judgment. Use the same judgment with pasted text or without Python.
