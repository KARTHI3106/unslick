import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_hash.py"


class VerifyHashTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.root = self.directory / "inputs"
        self.manifest = self.directory / "manifest.json"
        self.root.mkdir()

    def input(self, name, data, *, root=None):
        path = (root or self.root) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def run_hash(self, command, *args, root=None, manifest=None):
        return subprocess.run(
            [
                sys.executable, str(SCRIPT), command, "--root", str(root or self.root),
                "--manifest", str(manifest or self.manifest), *args,
            ],
            capture_output=True,
            text=True,
            check=False,
        )

    def freeze(self, *args, root=None, manifest=None):
        result = self.run_hash("freeze", *args, root=root, manifest=manifest)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads((manifest or self.manifest).read_text(encoding="utf-8"))

    def test_freezes_mixed_input_scopes_reproducibly_across_newlines_and_roots(self):
        selected = ("--tree", "z-candidate", "--tree", "corpus", "--file", "upstream.bundle")
        self.input("z-candidate/SKILL.md", "Café\r\n".encode())
        self.input("upstream.bundle", b"\xff\r\n")
        self.input("corpus/cases.jsonl", b'{"id":"A"}\r\n')
        self.input("report.md", b"mutable result\n")
        data = self.freeze(*selected)

        self.assertEqual(data["trees"], ["corpus", "z-candidate"])
        self.assertEqual(data["explicit_files"], ["upstream.bundle"])
        self.assertEqual(list(data["files"]), ["corpus/cases.jsonl", "upstream.bundle", "z-candidate/SKILL.md"])
        self.assertEqual(data["files"]["z-candidate/SKILL.md"], hashlib.sha256("Café\n".encode()).hexdigest())
        self.assertEqual(data["files"]["upstream.bundle"], hashlib.sha256(b"\xff\r\n").hexdigest())

        other_root = self.directory / "relocated inputs"
        self.input("upstream.bundle", b"\xff\r\n", root=other_root)
        self.input("corpus/cases.jsonl", b'{"id":"A"}\n', root=other_root)
        self.input("z-candidate/SKILL.md", "Café\n".encode(), root=other_root)
        self.input("another-report.md", b"outside the selection\n", root=other_root)
        result = self.run_hash("verify", root=other_root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(data["aggregate_sha256"], result.stdout)

        other_manifest = self.directory / "other.json"
        self.freeze(*selected[2:], *selected[:2], root=other_root, manifest=other_manifest)
        self.assertEqual(self.manifest.read_bytes(), other_manifest.read_bytes())

    def test_reports_changed_missing_and_extra_files_in_selected_tree(self):
        missing = self.input("skill/references/missing.md", b"reference")
        self.input("skill/SKILL.md", b"original instructions")
        self.input("other/bundle.zip", b"exact bytes\r\n")
        self.freeze("--tree", "skill", "--file", "other/bundle.zip")

        missing.unlink()
        self.input("skill/SKILL.md", b"changed instructions")
        self.input("skill/.added", b"new bytes")
        self.input("other/bundle.zip", b"exact bytes\n")
        self.input("other/ignored.md", b"outside the selection")
        result = self.run_hash("verify")

        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr.splitlines(), [
            "Changed file: other/bundle.zip",
            "Changed file: skill/SKILL.md",
            "Extra file: skill/.added",
            "Missing file: skill/references/missing.md",
        ])

    def test_full_snapshot_detects_new_files_at_the_root(self):
        self.input("SKILL.md", b"input instructions")
        self.freeze("--tree", ".")
        self.input("unexpected.md", b"unfrozen input")

        result = self.run_hash("verify")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Extra file: unexpected.md", result.stderr)

    def test_reports_missing_selected_scope_with_original_spelling(self):
        self.input("skill/SKILL.md", b"instructions")
        bundle = self.input("upstream.txt", b"original brief")
        self.freeze("--tree", "skill", "--file", "upstream.txt")
        (self.root / "skill").rename(self.root / "moved-skill")
        renamed = bundle.rename(self.root / "renamed.txt")
        renamed.rename(self.root / "Upstream.txt")

        result = self.run_hash("verify")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing input tree: skill", result.stderr)
        self.assertIn("Missing file: upstream.txt", result.stderr)

    def test_aggregate_covers_selection_and_manifest_file_digests(self):
        self.input("skill/SKILL.md", b"plain text")
        original = self.freeze("--tree", "skill")
        for edit in ({"trees": ["."]}, {"files": {"skill/SKILL.md": "0" * 64}}):
            with self.subTest(edit=edit):
                self.manifest.write_text(json.dumps({**original, **edit}), encoding="utf-8")
                result = self.run_hash("verify")
                self.assertEqual(result.returncode, 1)
                self.assertIn("Manifest aggregate SHA-256 does not match", result.stderr)

    def test_rejects_paths_outside_root_and_manifests_inside_selected_tree(self):
        self.input("skill/SKILL.md", b"input instructions")
        inside = self.root / "skill" / "self.json"
        escaped = self.run_hash("freeze", "--file", "../outside.md")
        recursive = self.run_hash("freeze", "--tree", "skill", manifest=inside)

        self.assertEqual(escaped.returncode, 1)
        self.assertIn("Expected a root-relative path", escaped.stderr)
        self.assertEqual(recursive.returncode, 1)
        self.assertIn("The manifest must be outside the input tree", recursive.stderr)
        self.assertFalse(inside.exists())
        self.assertFalse(self.manifest.exists())

    def test_an_existing_manifest_remains_intact(self):
        self.input("first.md", b"first version")
        self.freeze("--file", "first.md")
        manifest = self.manifest.read_bytes()
        self.input("first.md", b"second version")

        result = self.run_hash("freeze", "--file", "first.md")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(self.manifest.read_bytes(), manifest)


if __name__ == "__main__":
    unittest.main()
