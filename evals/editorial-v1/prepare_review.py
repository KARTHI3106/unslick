"""Prepare anonymous model and human review materials from captured replies."""

import argparse
import json
from pathlib import Path
import random
import re


CONDITIONS = ("plainspoken", "blader", "no-ai-slop", "plain")
VOICE_CASES = {"E03", "E04", "E09", "E10"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path, content):
    path.write_text(content, encoding="utf-8", newline="\n")


def write_json(path, data):
    write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def read_replies(raw, filename, tasks):
    path = raw / filename
    replies = read_json(path)
    case_ids = {task["id"] for task in tasks}
    if set(replies) != case_ids or any(
        reply is not None and (not isinstance(reply, str) or not reply.strip())
        for reply in replies.values()
    ):
        raise ValueError(f"{path} must map each listed case to one reply string or null")
    return replies


def capture_row(case_id, reply):
    return {"caseId": case_id, "capture": "missing" if reply is None else "complete", "reply": reply}


def fenced_text(content):
    runs = re.findall(r"`+", content)
    fence = "`" * max(3, max(map(len, runs), default=0) + 1)
    return f"{fence}\n{content}\n{fence}"


def write_human_packet(output, reviewer, tasks, entries, rng):
    instructions = """# Plainspoken writing study

Review each request and the anonymous replies independently. The request includes the draft and any voice sample. Use the given audience and purpose.

- Rank how naturally the replies read for this audience. Ties are allowed. A ranking might be `A = C > B` with `D skipped (missing reply)`.
- On cases with a voice field, give a separate ranking for fit with the author's voice. Consider rhythm, formality, phrasing, and emphasis.
- Write down any changed fact, lost caveat, misleading wording, or broken format separately. Point to the relevant part of the request and reply, and say if the issue affected a ranking.
- Add a short reason for your ranking, or mark a whole case as skipped with a reason. A good original may already be the best version. Missing replies can be skipped.

Return this file with ratings filled in. Complete the review before discussing replies with another reviewer.
"""
    sections = [instructions.rstrip()]
    for task in tasks:
        case_id = task["id"]
        candidates = entries[case_id].copy()
        rng.shuffle(candidates)
        sections.extend([f"## {case_id}", fenced_text(task["prompt"])])
        for label, entry in zip("ABCD", candidates, strict=True):
            reviewer["responses"][case_id + "-" + label] = entry["id"]
            reply = entry["reply"]
            sections.extend([f"### Reply {label}", fenced_text(reply) if reply is not None else "Reply missing."])
        sections.append("Naturalness ranking")
        if case_id in VOICE_CASES:
            sections.append("Voice ranking")
        sections.extend([
            "Changes to facts, caveats, or format",
            "Reason or skip note",
        ])
    write_text(output, "\n\n".join(sections) + "\n")


def prepare(fixtures, raw, output, seed):
    rng = random.Random(seed)
    cases = read_json(fixtures / "cases.json")
    checks = read_json(fixtures / "checks.json")
    controls = read_json(fixtures / "controls.json")["controls"]
    tasks = cases["comparison"]
    evidence = cases["sourceVerification"]
    rows = []
    for condition in CONDITIONS:
        for case_id, reply in read_replies(raw, f"{condition}.json", tasks).items():
            rows.append((capture_row(case_id, reply), {"condition": condition, "set": "comparison"}))
    for case_id, reply in read_replies(raw, "evidence.json", evidence).items():
        rows.append((capture_row(case_id, reply), {"condition": "plainspoken", "set": "evidence"}))
    for control in controls:
        record = capture_row(control["caseId"], control["reply"])
        if record["capture"] != control["capture"]:
            raise ValueError(f"Inconsistent capture state for {control['caseId']} control")
        rows.append((record, {"expected": control["expected"], "set": "control"}))

    rng.shuffle(rows)
    key, entries, anonymous = {}, {task["id"]: [] for task in tasks}, []
    for index, (record, label) in enumerate(rows, start=1):
        reply_id = f"R{index:02d}"
        entry = {"id": reply_id, **record}
        key[reply_id] = {"caseId": record["caseId"], **label}
        anonymous.append(entry)
        if label["set"] == "comparison":
            entries[record["caseId"]].append(entry)

    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "blind.json", {"tasks": cases, "checks": checks, "replies": anonymous})
    human_key = {}
    for reviewer_id in ("reviewer-1", "reviewer-2"):
        reviewer = {"responses": {}}
        human_key[reviewer_id] = reviewer
        write_human_packet(output / f"{reviewer_id}.md", reviewer, tasks, entries, rng)
    write_json(output / "private-key.json", {"seed": seed, "model": key, "human": human_key})
    print(f"Prepared {len(anonymous)} anonymous model entries and 2 human packets")


def tally(grade_file, private_key_file):
    grades = read_json(grade_file)
    key = read_json(private_key_file)["model"]
    if set(grades) != set(key):
        raise ValueError("Grade and prepared reply IDs differ")
    results = {condition: {} for condition in (*CONDITIONS, "evidence")}
    controls = {}
    for reply_id, label in key.items():
        grade = grades[reply_id]
        verdict = grade["verdict"]
        if verdict not in {"pass", "fail", "inconclusive"} or any(
            type(grade[field]) is not (type(None) if verdict == "inconclusive" else bool)
            for field in ("meaningDrift", "formatDrift")
        ):
            raise ValueError(f"Invalid grade for {reply_id}")
        if label["set"] == "control":
            controls[reply_id] = all(grade[field] == expected for field, expected in label["expected"].items())
        else:
            group = "evidence" if label["set"] == "evidence" else label["condition"]
            results[group][label["caseId"]] = {"replyId": reply_id, **grade}
    print(json.dumps({"controls": controls, "results": results}, ensure_ascii=False, indent=2))
    if not all(controls.values()):
        raise ValueError("Blind scoring controls did not all pass. Preserve the grades and qualify the results.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_args = commands.add_parser("prepare")
    prepare_args.add_argument("--fixtures", type=Path, default=Path(__file__).resolve().parent)
    prepare_args.add_argument("--raw", type=Path, required=True)
    prepare_args.add_argument("--output", type=Path, required=True)
    prepare_args.add_argument("--seed", type=int, default=None)
    tally_args = commands.add_parser("tally")
    tally_args.add_argument("grades", type=Path)
    tally_args.add_argument("private_key", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            seed = random.SystemRandom().getrandbits(64) if args.seed is None else args.seed
            prepare(args.fixtures, args.raw, args.output, seed)
        else:
            tally(args.grades, args.private_key)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Review preparation failed: {error}\n")


if __name__ == "__main__":
    main()
