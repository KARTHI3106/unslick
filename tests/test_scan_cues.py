import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "unslick"
    / "scripts"
    / "scan_cues.py"
)


class ScanCuesTests(unittest.TestCase):
    def run_scan(self, path):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )

    def assert_scan(self, draft):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample draft.md"
            original = draft.encode("utf-8")
            path.write_bytes(original)
            result = self.run_scan(path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(path.read_bytes(), original)
            return json.loads(result.stdout)

    def test_reports_exact_matches_in_source_order(self):
        report = self.assert_scan(
            "\ufeff  hAppy to help! **Draft** — “Ready”\r\n"
            "In today’s fast-paced world, ‘don’t’ overdo __file_name__.\r\n"
        )

        self.assertEqual(
            report["counts"],
            {
                "em_dash": 1,
                "curly_quote": 3,
                "inline_bold": 2,
                "chat_wrapper": 1,
                "stock_phrase": 1,
            },
        )
        self.assertEqual(
            [
                (item["cue"], item["line"], item["column"], item["match"])
                for item in report["matches"]
            ],
            [
                ("chat_wrapper", 1, 3, "hAppy to help!"),
                ("inline_bold", 1, 18, "**Draft**"),
                ("em_dash", 1, 28, "—"),
                ("curly_quote", 1, 30, "“"),
                ("curly_quote", 1, 36, "”"),
                ("stock_phrase", 2, 1, "In today’s fast-paced world"),
                ("curly_quote", 2, 30, "‘don’t’"),
                ("inline_bold", 2, 45, "__file_name__"),
            ],
        )

    def test_skips_markdown_code_and_explicit_blockquotes(self):
        report = self.assert_scan(
            "  > Here’s a revised draft. — “Quote” **bold**\n"
            "````text\n"
            "Happy to help! — “code” **bold**\n"
            "```\n"
            "still — fenced\n"
            "`````\n"
            "~~~text\n"
            "a testament to the power of this — example\n"
            "~~~\n"
            "Use ``printf('`') — “inline” **bold**`` — then run.\n"
            "Write `line one —\n"
            "line two —` and save — done.\n"
            "An unmatched ` stays visible — here.\n"
        )
        self.assertEqual(
            [(item["cue"], item["line"], item["match"]) for item in report["matches"]],
            [("em_dash", 10, "—"), ("em_dash", 12, "—"), ("em_dash", 13, "—")],
        )

    def test_reports_chat_wrappers_at_sentence_boundaries(self):
        report = self.assert_scan(
            "  Great question! Here is a revised version. I hope this helps!\n"
            "Certainly! Sure!\n"
            "Here’s a revised post:\n"
            "\tHere is the revised paragraph.\n"
            "Here is a polished draft\n"
            "Here's a rewritten version:\n"
            "Happy to help! The report is attached. Let me know if you'd like anything else.\n"
            "I hope this helps! Let me know if you would like me to explain.\n"
        )

        self.assertEqual(report["counts"]["chat_wrapper"], 13)
        self.assertEqual(
            [
                (item["line"], item["column"], item["match"])
                for item in report["matches"]
                if item["cue"] == "chat_wrapper"
            ],
            [
                (1, 3, "Great question!"),
                (1, 19, "Here is a revised version"),
                (1, 46, "I hope this helps!"),
                (2, 1, "Certainly!"),
                (2, 12, "Sure!"),
                (3, 1, "Here’s a revised post"),
                (4, 2, "Here is the revised paragraph"),
                (5, 1, "Here is a polished draft"),
                (6, 1, "Here's a rewritten version"),
                (7, 1, "Happy to help!"),
                (7, 40, "Let me know if you'd like anything else."),
                (8, 1, "I hope this helps!"),
                (8, 20, "Let me know if you would like me to"),
            ],
        )

    def test_ignores_quoted_intros_and_contextual_rhetoric(self):
        report = self.assert_scan(
            'She replied "Great question! Here is a revised draft. I hope this helps!"\n'
            "“Certainly! Sure!”\n"
            "She replied ‘Certainly! Here is a revised post.’\n"
            "She replied 'Great question! Here is a revised paragraph.'\n"
            "The transcript has Certainly! twice. So what? Great teams don’t ship features. "
            "They ship trust.\n"
            "Surely! Here is a revised postage estimate. Here is a revised paragraphing guide.\n"
            "Here is a revised paragraph-level estimate.\n"
            "Sure!ly and Certainly!ty are malformed words.\n"
            "Use `Great question! Here is a revised version.` here.\n"
            "> Certainly! Sure!\n"
            "```\nGreat question! I hope this helps!\n```\n"
        )

        self.assertEqual(report["counts"]["chat_wrapper"], 0)

    def test_reports_exact_release_candidate_wrappers(self):
        report = self.assert_scan(
            "  Absolutely! Here's the updated README:\n"
            "\tHERE’S THE UPDATED README.\n"
            "The file is attached. Let me know if you need anything else.\n"
            "aBSoLUTELY!\n"
            "Here’s the updated README\t\n"
        )

        self.assertEqual(report["counts"]["chat_wrapper"], 6)
        self.assertEqual(
            [
                (item["line"], item["column"], item["match"])
                for item in report["matches"]
                if item["cue"] == "chat_wrapper"
            ],
            [
                (1, 3, "Absolutely!"),
                (1, 15, "Here's the updated README"),
                (2, 2, "HERE’S THE UPDATED README"),
                (3, 23, "Let me know if you need anything else."),
                (4, 1, "aBSoLUTELY!"),
                (5, 1, "Here’s the updated README"),
            ],
        )

    def test_ignores_wrapper_lookalikes_and_literals(self):
        report = self.assert_scan(
            "Absolutely!ly is a typo. I said absolutely! during the interview.\n"
            "Here's the updated README generator.\n"
            "Here’s the updated README.md file.\n"
            "Let me know if you need anything else from the archive.\n"
            'She said "Absolutely! Here’s the updated README:\n'
            'Let me know if you need anything else."\n'
            "`Absolutely! Here's the updated README: Let me know if you need anything else.`\n"
            "> Absolutely! Here’s the updated README. Let me know if you need anything else.\n"
            "```md\n"
            "Absolutely! Here's the updated README. Let me know if you need anything else.\n"
            "```\n"
        )

        self.assertEqual(report["counts"]["chat_wrapper"], 0)

    def test_skips_chat_wrappers_in_multiline_dialogue_but_preserves_other_cues(self):
        report = self.assert_scan(
            'She replied "I will review it — after lunch.\n'
            'Great question! Here is a revised draft.\n'
            'I hope this helps!"\n'
        )

        self.assertEqual(report["counts"]["chat_wrapper"], 0)
        self.assertEqual(
            report["matches"], [{"cue": "em_dash", "line": 1, "column": 31, "match": "—"}]
        )

    def test_recognizes_a_chat_wrapper_after_a_quoted_sentence(self):
        report = self.assert_scan("She said, “We spoke.” I hope this helps!\n")

        self.assertEqual(
            [(item["cue"], item["column"], item["match"]) for item in report["matches"]],
            [
                ("curly_quote", 11, "“"),
                ("curly_quote", 21, "”"),
                ("chat_wrapper", 23, "I hope this helps!"),
            ],
        )

    def test_escaped_inner_quotes_do_not_end_dialogue(self):
        report = self.assert_scan(r'She replied "Do not say \"Obvious. Great question!\" here."')

        self.assertEqual(report["counts"]["chat_wrapper"], 0)

    def test_ordinary_apostrophes_and_other_punctuation_stay_clear(self):
        report = self.assert_scan(
            "The doctors’ reports don’t mention O’Connor or the ’90s.\n"
            'Keep (this), "straight quotes", and the 2022–2024 range.\n'
            "We tested Windows, Linux, and macOS. The release notes help.\n"
            "Use ** surrounded asterisks ** and foo__bar__baz as written.\n"
        )
        self.assertFalse(report["matches"])
        self.assertFalse(any(report["counts"].values()))

    def test_finds_double_quotes_inside_a_single_quoted_span(self):
        report = self.assert_scan("She said ‘the word “ready” is ambiguous’.\n")
        self.assertEqual(
            [item["match"] for item in report["matches"]],
            ["‘the word “ready” is ambiguous’", "“", "”"],
        )

    def test_errors_are_reported_on_stderr(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.md"
            missing = self.run_scan(path)
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("missing.md", missing.stderr)
            self.assertEqual(missing.stdout, "")

            path.write_bytes(b"\xff")
            unreadable = self.run_scan(path)
            self.assertNotEqual(unreadable.returncode, 0)
            self.assertIn("expected a UTF-8 text file", unreadable.stderr)
            self.assertEqual(unreadable.stdout, "")


if __name__ == "__main__":
    unittest.main()
