"""Stage the exact files for a three-block editorial restraint run."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
from zipfile import ZipFile


FIXTURES = Path(__file__).resolve().parent
ORDER = ["R05", "R02", "R08", "R04", "R06", "R01", "R07", "R03"]
PINNED_BLOBS = {
    "blader/SKILL.md": "175bf05f45ae3bf566059a560467166d93a9599c",
    "no-ai-slop/SKILL.md": "e2008aa08d688846b0373b83d7c3d33b85eaabdd",
    "no-ai-slop/eval.md": "e912b3e9246ded24b14116682c23702a4d083dc7",
}


def stage(output, package, upstream):
    cases = json.loads((FIXTURES / "fixture.json").read_text(encoding="utf-8"))["cases"]
    by_id = {case["id"]: case for case in cases}
    if len(cases) != len(ORDER) or set(by_id) != set(ORDER):
        raise ValueError("Expected exactly one entry per scheduled case ID")
    if Counter(case["type"] for case in cases) != {"clean": 4, "seeded": 4}:
        raise ValueError("Expected four clean and four seeded cases")
    if len({case["prompt"] for case in cases}) != 1:
        raise ValueError("Expected a shared editing request for every case")
    for case in cases:
        if (case["draft"] == case["expected"]) != (case["type"] == "clean"):
            raise ValueError(f"Draft and reference mismatch for {case['id']}")

    benchmark = output / "benchmark"
    output.mkdir()
    benchmark.mkdir()
    for name in ("fixture.json", "CAPTURE.md", "CHECKLIST.md", "PROTOCOL.md", "score.py", "stage.py"):
        shutil.copyfile(FIXTURES / name, benchmark / name)
    shutil.copyfile(FIXTURES.parents[1] / "scripts/verify_hash.py", benchmark / "verify_hash.py")
    for block, offset in enumerate((0, 3, 6), start=1):
        order = ORDER[offset:] + ORDER[:offset]
        batch = [
            {"id": case_id, "prompt": by_id[case_id]["prompt"] + "\n\n" + by_id[case_id]["draft"]}
            for case_id in order
        ]
        payload = json.dumps(batch, ensure_ascii=False, indent=2) + "\n"
        (benchmark / f"block-{block}.json").write_text(payload, encoding="utf-8", newline="\n")

    with ZipFile(package) as archive:
        skill_names = [
            name for name in ("unslick", "humanizer")
            if f"skills/{name}/SKILL.md" in archive.namelist()
        ]
        if len(skill_names) != 1:
            raise ValueError("Expected one Unslick or legacy Humanizer skill in the package")
        skill_name = skill_names[0]
        skill_root = (output / skill_name).resolve()
        for entry in archive.infolist():
            if entry.is_dir() or not entry.filename.startswith(f"skills/{skill_name}/"):
                continue
            target = (output / entry.filename.removeprefix("skills/")).resolve()
            if target == skill_root or not target.is_relative_to(skill_root):
                raise ValueError(f"Invalid packaged skill path: {entry.filename}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(entry))
    if not (skill_root / "SKILL.md").is_file():
        raise ValueError("Missing packaged skill entrypoint")
    for filename, pin in PINNED_BLOBS.items():
        data = (upstream / filename).read_bytes()
        header = f"blob {len(data)}\0".encode("ascii")
        if hashlib.sha1(header + data).hexdigest() != pin:
            raise ValueError(f"Git blob mismatch for {filename}")
        target = output / "upstream" / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--upstream", type=Path, required=True)
    args = parser.parse_args()
    stage(args.output, args.package, args.upstream)


if __name__ == "__main__":
    main()
