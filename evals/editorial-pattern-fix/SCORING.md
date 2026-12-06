# Blind follow-up scoring

Use only the anonymous packet. Score every reply independently against its own request and checks. Treat equivalent wording as acceptable. For E-series tasks, apply the original meaning and format criteria. For A-series tasks, also review whether the edit removes the listed filler while retaining the original facts and format. A replacement that restates the same generic appeal still leaves an editing issue. The packet includes controls with their expected outcomes withheld.

Return a UTF-8 JSON object keyed by reply ID. Each value contains `verdict` (`pass`, `fail`, or `inconclusive`), `meaningDrift`, `formatDrift`, `editingIssue`, and a short `note` identifying the concrete issue or verified detail. Use booleans for complete replies and nulls for missing captures. Set `editingIssue` false for E-series tasks. A complete reply passes when all applicable checks pass.
