"""Score exact restraint and repair, then prepare blinded reader packets."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import random
import re


ARMS = ("unslick", "blader", "no-ai-slop", "plain", "checklist")
BLOCKS = (1, 2, 3)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def write_json(path, value):
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def normalized(text):
    return text.replace("\r\n", "\n").removesuffix("\n")


def capture_rows(cases, replies_dir):
    case_ids = {case["id"] for case in cases}
    for block in BLOCKS:
        for arm in ARMS:
            file = replies_dir / f"{arm}-{block}.json"
            replies = read_json(file) if file.exists() else {}
            if not isinstance(replies, dict) or set(replies) - case_ids:
                raise ValueError(f"{file.name} must be a reply map with valid case IDs")
            for case in cases:
                reply = replies.get(case["id"])
                if reply is not None and (not isinstance(reply, str) or not reply.strip()):
                    raise ValueError(f"Invalid reply for {case['id']} in {file.name}")
                exact = reply is not None and normalized(reply) == normalized(case["expected"])
                yield {
                    "block": block,
                    "arm": arm,
                    "case": case["id"],
                    "type": case["type"],
                    "result": "missing" if reply is None else ("exact" if exact else "different"),
                    "reply": reply,
                }


def quoted(text):
    backticks = map(len, re.findall(r"`+", text))
    fence = "`" * max(3, max(backticks, default=0) + 1)
    return f"{fence}\n{text}\n{fence}"


def reader_packets(cases, rows, output):
    variants = defaultdict(lambda: defaultdict(list))
    for row in rows:
        if row["reply"] is not None:
            variants[row["case"]][normalized(row["reply"])].append({
                "arm": row["arm"], "block": row["block"]
            })
    rng = random.SystemRandom()
    keys = {}
    guide = (
        "# Editorial restraint reader review\n\n"
        "Read the full request, then compare each anonymous reply with the draft. "
        "Say whether it earns its edits and preserves the author's voice, stance, "
        "and precise terms. Note any extra text or changed claim. Rank the versions "
        "you would use, with ties and skips allowed. If the source is already effective, "
        "returning the same text can be the right edit.\n\n"
        "Identical replies are shown once. Review independently and send back one "
        "ballot before discussing it with another reader."
    )
    for reader in ("reader-1", "reader-2"):
        key = {}
        sections = [guide]
        for case in cases:
            case_id = case["id"]
            options = list(variants[case_id].items())
            rng.shuffle(options)
            sections.extend([f"## {case_id}", quoted(case["prompt"] + "\n\n" + case["draft"])])
            for index, (reply, attempts) in enumerate(options, start=1):
                label = f"{case_id}-{index:02d}"
                key[label] = attempts
                sections.extend([f"### Reply {label}", quoted(reply)])
            sections.extend(["Ranking / ties / skips", "Useful edits, voice, stance or technical drift"])
        write_text(output / f"{reader}.md", "\n\n".join(sections) + "\n")
        keys[reader] = key
    write_json(output / "reader-key.json", keys)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, required=True)
    parser.add_argument("--replies", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = read_json(args.fixture)["cases"]
    if len(cases) != 8 or len({case["id"] for case in cases}) != 8:
        parser.error("Expected eight unique fixture cases")
    rows = list(capture_rows(cases, args.replies))
    args.output.mkdir(parents=True, exist_ok=True)
    write_json(args.output / "scored.json", rows)
    reader_packets(cases, rows, args.output)
    for arm in ARMS:
        print(arm)
        for kind in ("clean", "seeded"):
            group = [row for row in rows if row["arm"] == arm and row["type"] == kind]
            exact = sum(row["result"] == "exact" for row in group)
            missing = sum(row["result"] == "missing" for row in group)
            print(f"  {kind}: {exact}/{len(group) - missing} exact, {missing} missing")


if __name__ == "__main__":
    main()
