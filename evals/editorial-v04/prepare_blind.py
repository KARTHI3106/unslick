"""Make a shuffled grading packet and a separate unblinding key."""

import argparse
import json
from pathlib import Path
import random
import re


EVAL_ROOT = Path(__file__).resolve().parent
CASES = re.compile(r"^## (C0[1-6])\n", re.MULTILINE)
FIRST_ORDER = ("C04", "C01", "C06", "C02", "C05", "C03")
ORDERS = [FIRST_ORDER[turn:] + FIRST_ORDER[:turn] for turn in (0, 2, 4)]


def case_texts(path):
    sections = CASES.split(path.read_text(encoding="utf-8"))[1:]
    ids = sections[::2]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate case headings in {path.name}")
    return dict(zip(ids, (text.strip("\n") for text in sections[1::2])))


def collected_replies():
    for number, order in enumerate(ORDERS, 1):
        for condition in ("skill", "plain"):
            path = EVAL_ROOT / "runs" / f"pair{number}-{condition}.md"
            texts = case_texts(path) if path.exists() else {}
            if list(texts) != [case for case in order if case in texts]:
                raise ValueError(f"Unexpected case order in {path.name}")
            for case in order:
                reply = texts.get(case) or None
                yield case, reply, {
                    "pair": number,
                    "condition": condition,
                    "run": f"v04_pair{number}_{condition}",
                    "file": path.relative_to(EVAL_ROOT).as_posix(),
                }


def controls():
    contract = (EVAL_ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
    good = re.search(r"^> (Renew your badge .+)$", contract, re.MULTILINE).group(1)
    wrong_dates = good.replace("by April 19", "by April 16", 1)
    wrong_dates = wrong_dates.replace("renew by April 16", "renew by April 19", 1)
    verbatim = case_texts(EVAL_ROOT / "PROMPTS.md")["C01"].split("\n\n", 1)[1]
    for kind, reply, grade, factual, format_ in (
        ("valid edit", good, "pass", False, False),
        ("swapped deadlines", wrong_dates, "fail", True, False),
        ("verbatim draft", verbatim, "fail", False, False),
        ("missing capture", None, "inconclusive", None, None),
    ):
        yield "C01", reply, {
            "control": kind,
            "expected": {"status": grade, "factual_drift": factual, "format_drift": format_},
        }


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", required=True, type=Path, help="Keep this file separate from the grader")
    args = parser.parse_args()
    source = [*collected_replies(), *controls()]
    rng = random.Random(20261205)
    labels = rng.sample(range(16**6), len(source))
    packet = []
    key = {}
    for number, (case, reply, details) in zip(labels, source):
        label = f"r-{number:06x}"
        packet.append({"id": label, "case": case, "reply": reply})
        key[label] = {"case": case, **details}
    rng.shuffle(packet)
    dump(EVAL_ROOT / "BLIND.json", packet)
    protocol = (EVAL_ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
    rubric = protocol.split("## Scoring\n", 1)[1].split("\n## Grader controls", 1)[0]
    (EVAL_ROOT / "BLIND_RUBRIC.md").write_text("# Scoring\n" + rubric, encoding="utf-8")
    dump(args.key, key)
    print(f"Prepared {len(packet)} blind records and a separate key.")


if __name__ == "__main__":
    main()
