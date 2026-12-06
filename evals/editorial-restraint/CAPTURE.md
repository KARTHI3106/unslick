# Capture editorial replies

Apply only the assigned instruction package to the ordered request batch. Each request is a separate editing task. Use just the supplied draft and requested output. Keep the exact first reply to each request, including any wrapper or editing notes that appeared in it.

Write a UTF-8 JSON object with the case IDs as keys and the full reply strings as values. This object is a capture format. Each reply inside it follows the user's format request. Preserve line breaks and Markdown. Use null for a missing reply, and record the reason separately. Do not revise a captured reply.
