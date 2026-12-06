# Blind objective scoring

Read the objective scoring rules in the protocol. Read the tasks, checks, and anonymous replies from the prepared blind JSON packet. Score each reply against its own complete request and the corresponding `meaning` and `format` checks. The packet includes controls. Their IDs and expected outcomes are withheld.

Return and save one JSON object keyed by reply ID. For each, give `verdict` (`pass`, `fail`, or `inconclusive`), `meaningDrift`, `formatDrift`, and `note`. For a completed reply use booleans for both drift flags. For a missing or interrupted slot use `inconclusive` and null for both. In `note`, name the concrete protected detail, correct choice, or exact failure. Judge preservation and output requirements. Leave naturalness and voice preference to the reader study.
