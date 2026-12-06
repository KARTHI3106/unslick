# Reply capture

Each condition gets a separate fresh agent session with the same ordered prompts. Use only the assigned condition material and the task prompts. Treat the tasks as separate requests. The plain-prompt condition receives only this common session instruction and the task prompts.

Capture each full user-facing reply, including any extra material the condition produced, in a UTF-8 JSON object that maps the case ID to the reply string. The JSON object stores the replies and sits outside the user-facing format requirements of each task. Use the case IDs exactly as given. A missing reply may be recorded as null. Keep the first reply for each case. Do not trim output wrappers or repair replies during capture.

For the three source-verification tasks, use another fresh session with the Plainspoken candidate and the source tasks alone.
