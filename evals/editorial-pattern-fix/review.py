"""Prepare and tally the anonymous technical-editing follow-up grades."""

import argparse
import json
from pathlib import Path
import random


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def arrange(snapshot, captures, output, versions):
    original = read(snapshot / "comparison-batch.json")
    fresh = read(snapshot / "fresh-batch.json")
    extra = [case for case in fresh if case["id"].startswith("A")]
    checks = {**read(snapshot / "checks.json")["comparison"], **read(snapshot / "AI-CHECKS.json")}
    tasks = {case["id"]: case["prompt"] for case in original + extra}
    controls = read(snapshot / "controls.json")["controls"] + read(snapshot / "AI-CONTROLS.json")
    rows = []
    for version in versions:
        for subset, cases in (("original", original), ("fresh", fresh)):
            filename = captures / f"{subset}-{version}.json"
            replies = read(filename)
            if set(replies) != {case["id"] for case in cases}:
                raise ValueError(f"Missing or unexpected case IDs in {filename}")
            for case in cases:
                case_id = case["id"]
                if case_id not in tasks:
                    continue
                reply = replies[case_id]
                if reply is not None and (not isinstance(reply, str) or not reply.strip()):
                    raise ValueError(f"Invalid capture for {case_id} in {filename}")
                rows.append((case_id, reply, {"version": version, "case": case_id}))
    for control in controls:
        rows.append((control["caseId"], control["reply"], {"expected": control["expected"]}))
    random.SystemRandom().shuffle(rows)
    anonymous, key = [], {}
    for index, (case_id, reply, label) in enumerate(rows, 1):
        identifier = f"P{index:02d}"
        anonymous.append({
            "id": identifier, "caseId": case_id,
            "capture": "missing" if reply is None else "complete", "reply": reply,
        })
        key[identifier] = label
    output.mkdir(parents=True, exist_ok=False)
    write(output / "blind.json", {"tasks": tasks, "checks": checks, "replies": anonymous})
    write(output / "key.json", key)


def tally(review, weights):
    key, grades = read(review / "key.json"), read(weights)
    if set(key) != set(grades):
        raise ValueError("Grade IDs do not match the packet")
    controls, outcomes = {}, {}
    for identifier, label in key.items():
        grade = grades[identifier]
        verdict = grade["verdict"]
        flags = [grade[field] for field in ("meaningDrift", "formatDrift", "editingIssue")]
        if verdict == "inconclusive":
            valid = all(flag is None for flag in flags)
        else:
            valid = all(type(flag) is bool for flag in flags) and (
                verdict == ("fail" if any(flags) else "pass")
            )
        if not valid or not grade["note"].strip():
            raise ValueError(f"Malformed grade for {identifier}")
        if "expected" in label:
            controls[identifier] = all(grade[field] == value for field, value in label["expected"].items())
        else:
            outcomes.setdefault(label["version"], {})[label["case"]] = {"id": identifier, **grade}
    print(json.dumps({"controls": controls, "outcomes": outcomes}, ensure_ascii=False, indent=2))
    if not all(controls.values()):
        raise SystemExit("A concealed scoring control failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    packet = commands.add_parser("prepare")
    packet.add_argument("snapshot", type=Path)
    packet.add_argument("captures", type=Path)
    packet.add_argument("output", type=Path)
    packet.add_argument("versions", nargs="+")
    result = commands.add_parser("tally")
    result.add_argument("review", type=Path)
    result.add_argument("grades", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        arrange(args.snapshot, args.captures, args.output, args.versions)
    else:
        tally(args.review, args.grades)


if __name__ == "__main__":
    main()
