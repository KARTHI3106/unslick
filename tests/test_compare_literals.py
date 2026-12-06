import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "unslick" / "scripts" / "compare_literals.py"


class CompareLiteralsTest(unittest.TestCase):
    def run_comparison(self, original, revised):
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory) / name for name in ("original.md", "revised.md")]
            for path, content in zip(paths, (original, revised)):
                if isinstance(content, str):
                    path.write_text(content, encoding="utf-8", newline="\n")
                elif content is not None:
                    path.write_bytes(content)
            return subprocess.run(
                [sys.executable, str(SCRIPT), *map(str, paths)],
                capture_output=True,
                text=True,
                check=False,
            )

    def compare(self, original, revised):
        result = self.run_comparison(original, revised)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        return json.loads(result.stdout)

    def values(self, result, change):
        return [(item["kind"], item["literal"]) for item in result[change]]

    def test_reviewed_examples(self):
        original = "All failed uploads retry automatically in 2.7."
        revised = "In 2.7, uploads of 50 MB or less retry up to 2 times."
        result = self.compare(original, revised)
        self.assertEqual(result["removed"], [])
        self.assertEqual(self.values(result, "added"), [("number", "50 MB"), ("number", "2")])

        original = (ROOT / "examples" / "reminder-pilot.md").read_text(encoding="utf-8")
        revised = original.replace("to 8% across", "to 9% across", 1).replace(
            "clinics.[^pilot]", "clinics.[^booking]", 1
        )
        result = self.compare(original, revised)
        self.assertCountEqual(self.values(result, "removed"), [("number", "8%"), ("footnote_reference", "pilot")])
        self.assertEqual(self.values(result, "added"), [("number", "9%"), ("footnote_reference", "booking")])

    def test_movement_and_wrapper_changes(self):
        original = (
            '"Open the menu", then run `deployctl status` on May 4.[^source]\n'
            '[Notes](<./release_(old).md>) and [manual][ref].\n'
            "[ref]: https://example.test/help\n"
            "[^source]: See https://example.test/wiki/A_(B).\n\n"
            "```shell\n  deployctl restart\n\n```\n"
        )
        revised = (
            "  ~~~~powershell\n    deployctl restart\n\n  ~~~~~\n\n"
            "[manual][ref] and [Release notes](./release_(old).md).\n"
            "On May 4, run `` deployctl status `` after you hear “Open the menu”.[^source]\n"
            "[^source]: See <https://example.test/wiki/A_(B)>\n"
            "[ref]: <https://example.test/help>\n"
        )
        self.assertEqual(self.compare(original, revised), {"removed": [], "added": []})

    def test_duplicate_occurrences_and_source_locations(self):
        original = "Limit 20.\nUse 20 at peak.\nThen check [the manual](./help.md).\n"
        revised = "See [the manual](./new.md).\nLimit 20."
        result = self.compare(original, revised)
        self.assertEqual(result, {
            "removed": [
                {"side": "original", "kind": "number", "literal": "20", "line": 2, "column": 5},
                {"side": "original", "kind": "link_destination", "literal": "./help.md", "line": 3, "column": 25},
            ],
            "added": [
                {"side": "revised", "kind": "link_destination", "literal": "./new.md", "line": 1, "column": 18},
            ],
        })
        reversed_result = self.compare(revised, original)
        self.assertEqual(self.values(reversed_result, "added"), self.values(result, "removed"))

    def test_code_whitespace_and_longer_fences(self):
        original = "Run `a  b`.\n````text\n  cmd  \n```\n\n````\n"
        revised = "Run `a b`.\n````text\n cmd  \n```\n````\n"
        result = self.compare(original, revised)
        self.assertEqual(self.values(result, "removed"), [
            ("inline_code", "a  b"), ("code_block", "  cmd  \n```\n\n"),
        ])
        self.assertEqual(self.values(result, "added"), [
            ("inline_code", "a b"), ("code_block", " cmd  \n```\n"),
        ])
        self.assertEqual(result["removed"][1]["line"], 2)
        self.assertEqual(result["removed"][1]["column"], 1)

    def test_versions_dates_units_and_quotes(self):
        original = (
            'In v2.7.1-rc.2+build.7, “Ready” meant 99.9%, 10ms, or 50 MB.\n'
            "The change was planned for December 5, 2026 and landed 2026-12-06."
        )
        revised = (
            'In v2.7.1-rc.3+build.7, "Pending" meant 99.8%, 1.0ms, or 50 MiB.\n'
            "The change was planned for December 4, 2026 and landed 2026-12-07."
        )
        result = self.compare(original, revised)
        self.assertEqual(self.values(result, "removed"), [
            ("version", "v2.7.1-rc.2+build.7"), ("quote", "Ready"),
            ("number", "99.9%"), ("number", "10ms"), ("number", "50 MB"),
            ("date", "December 5, 2026"), ("date", "2026-12-06"),
        ])
        self.assertEqual(self.values(result, "added")[-2:], [
            ("date", "December 4, 2026"), ("date", "2026-12-07"),
        ])

    def test_unlabelled_decimals_and_measurements(self):
        original = "The ratio was 12.5. Values were 0.5, (1.25), and 3.5! The limit was 12.5 ms."
        revised = "The ratio was 13.5. Values were 0.6, (1.75), and 4.5! The limit was 13.5 ms."
        result = self.compare(original, revised)
        self.assertEqual(self.values(result, "removed"), [
            ("number", "12.5"), ("number", "0.5"), ("number", "1.25"),
            ("number", "3.5"), ("number", "12.5 ms"),
        ])
        self.assertEqual(self.values(result, "added"), [
            ("number", "13.5"), ("number", "0.6"), ("number", "1.75"),
            ("number", "4.5"), ("number", "13.5 ms"),
        ])

    def test_explicit_version_labels_prefixes_and_three_part_versions(self):
        original = "Version 2.7. Release:3.1-rc.1. Requires v4.8 or 5.0.1-rc.2+build.7."
        revised = "version 2.8. release:3.2-rc.2. Requires V4.9 or 5.0.1-rc.3+build.7."
        result = self.compare(original, revised)
        self.assertEqual(self.values(result, "removed"), [
            ("version", "2.7"), ("version", "3.1-rc.1"), ("version", "v4.8"),
            ("version", "5.0.1-rc.2+build.7"),
        ])
        self.assertEqual(self.values(result, "added"), [
            ("version", "2.8"), ("version", "3.2-rc.2"), ("version", "V4.9"),
            ("version", "5.0.1-rc.3+build.7"),
        ])
        self.assertEqual(result["removed"][0]["column"], 9)
        measurement = self.compare("Release 12.5 kg.", "Release 13.5 kg.")
        self.assertEqual(self.values(measurement, "removed"), [("number", "12.5 kg")])
        self.assertEqual(self.values(measurement, "added"), [("number", "13.5 kg")])

    def test_reference_definitions_and_labels(self):
        original = "[guide][] and [the guide][other].\n[guide]: /help\n[other]: /elsewhere\n"
        revised = "[the guide][guide] and [manual][new].\n[guide]: /help\n[new]: /new\n"
        result = self.compare(original, revised)
        self.assertEqual(self.values(result, "removed"), [
            ("link_reference", "other"), ("link_definition", "other"), ("link_destination", "/elsewhere"),
        ])
        self.assertEqual(self.values(result, "added"), [
            ("link_reference", "new"), ("link_definition", "new"), ("link_destination", "/new"),
        ])

    def test_formatting_and_known_scope_limits(self):
        original = b"\xef\xbb\xbf1. We aren't far from the five targets.\r\n"
        revised = "We’re close to the six targets.\n"
        self.assertEqual(self.compare(original, revised), {"removed": [], "added": []})
        result = self.compare("In 'provisional' status.", "In 'complete' status.")
        self.assertEqual(result, {"removed": [], "added": []})

    def test_same_date_tokens_do_not_capture_meaning_changes(self):
        original = "Only accounts created before May 4 rotate tokens."
        self.assertEqual(
            self.compare(original, "Accounts rotate tokens by May 4."),
            {"removed": [], "added": []},
        )
        date_change = self.compare(original, "Accounts rotate tokens by May 5.")
        self.assertEqual(self.values(date_change, "removed"), [("date", "May 4")])
        self.assertEqual(self.values(date_change, "added"), [("date", "May 5")])

    def test_missing_and_invalid_utf8_inputs(self):
        cases = [(None, "Valid", "original.md"), ("Valid", b"\xff", "revised.md")]
        for original, revised, filename in cases:
            with self.subTest(filename=filename):
                result = self.run_comparison(original, revised)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn(filename, result.stderr)


if __name__ == "__main__":
    unittest.main()
