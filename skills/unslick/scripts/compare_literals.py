"""Report literal changes for manual review without executing either input."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import NamedTuple


FENCE = re.compile(r"^( {0,3})(`{3,}(?!`)(?=[^`]*$)|~{3,})")
# Simple destinations can contain one level of balanced parentheses.
DESTINATION = r"<[^<>\s]+>|(?:[^<>\s()]|\([^()\s]*\))+"
LINK_DEFINITION = re.compile(
    rf"^ {{0,3}}\[([^\[\]^\r\n]+)\]:[ \t]*(?P<destination>{DESTINATION})"
)
MONTH = (
    r"(?i:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
)
DATE = (
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,4}/[0-9]{1,2}/[0-9]{2,4}|"
    rf"{MONTH} [0-9]{{1,2}}(?:, [0-9]{{4}})?"
)
DOTTED = r"[0-9]+(?:\.[0-9]+)+"
VERSION_SUFFIX = (
    r"(?:-[0-9A-Za-z]+(?:[.-][0-9A-Za-z]+)*)?"
    r"(?:\+[0-9A-Za-z]+(?:[.-][0-9A-Za-z]+)*)?"
)
VERSION = rf"(?:[vV]{DOTTED}|[0-9]+\.{DOTTED}){VERSION_SUFFIX}"
VERSION_LABEL = r"(?i:\b(?:version|release))(?:[ \t]*[:=][ \t]*|[ \t]+)"
UNITS = r"(?:KiB|MiB|GiB|KB|MB|GB|TB|ms|µs|ns|Hz|kHz|MHz|GHz|[kMGT]bps|bps|kg|mg|km|cm|mm|°[CF])"
NUMBER = (
    r"[+-]?(?:(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+)"
    r"(?:[eE][+-]?[0-9]+)?"
)
MEASUREMENT = rf"{NUMBER}(?:%|[ \t]?{UNITS})"
NUMERIC_END = r"(?!\w|\.[0-9])"
TOKENS = re.compile(
    r"(?<![\\`])(?P<ticks>`+)(?!`)(?P<inline_code>.+?)(?<!`)(?P=ticks)(?!`)"
    rf"|(?<=\]\()(?P<link_destination>{DESTINATION})(?=[ \t)]|$)"
    r"|^ {0,3}\[\^(?P<footnote_definition>[^\[\]\s]+)\]:"
    r"|(?<!\\)\[\^(?P<footnote_reference>[^\[\]\s]+)\]"
    r"|(?<!\\)\[(?P<collapsed_link_reference>[^\[\]\r\n]+)\](?=\[\])"
    r"|(?<=\])\[(?P<link_reference>[^\[\]\r\n]+)\]"
    r"|(?P<url>(?i:https?)://(?:[^\s<>\[\]()\"“”‘’`]|\([^()\s]*\))+)"
    # Paired double quotes and curly single quotes avoid guessing at straight apostrophes.
    r'|(?<![\w\\])"(?P<straight_quote>(?:[^"\\\r\n]|\\.)+)"(?!\w)'
    r"|“(?P<curly_quote>[^”\r\n]+)”"
    r"|(?<!\w)‘(?P<single_quote>.+?)’(?!\w)"
    # An explicit label can identify a two-part version. Measurements take priority.
    rf"|{VERSION_LABEL}(?!{MEASUREMENT}{NUMERIC_END})(?P<labelled_version>{DOTTED}{VERSION_SUFFIX}){NUMERIC_END}"
    rf"|(?<!\w)(?:(?P<date>{DATE})|(?P<measurement>{MEASUREMENT})|"
    rf"(?P<version>{VERSION})|(?P<number>{NUMBER})){NUMERIC_END}"
)
ORDERED_MARKER = re.compile(r"^ {0,3}[0-9]{1,9}[.)](?:[ \t]+|$)")


class Literal(NamedTuple):
    kind: str
    literal: str
    line: int
    column: int


def occurrences(content):
    lines = iter(enumerate(content.splitlines(keepends=True), 1))
    for line_number, line in lines:
        fence = FENCE.match(line)
        if fence:
            indent, marker = fence.groups()
            closing = re.compile(rf"^ {{0,3}}{marker[0]}{{{len(marker)},}}[ \t]*$")
            body = []
            for _, code_line in lines:
                if closing.match(code_line):
                    break
                # The opening fence's indentation belongs to the Markdown wrapper.
                padding = len(code_line) - len(code_line.lstrip(" "))
                body.append(code_line[min(len(indent), padding):])
            yield Literal("code_block", "".join(body), line_number, len(indent) + 1)
            continue

        definition = LINK_DEFINITION.match(line)
        if definition:
            yield Literal("link_definition", definition[1], line_number, definition.start(1) + 1)
            destination = definition["destination"]
            column = definition.start("destination") + 1 + destination.startswith("<")
            yield Literal("link_destination", destination.strip("<>"), line_number, column)
            continue

        marker = ORDERED_MARKER.match(line)
        for match in TOKENS.finditer(line, marker.end() if marker else 0):
            # The tick delimiter is also a group, so it can be used as a backreference.
            kind = "inline_code" if match["inline_code"] is not None else match.lastgroup
            value = match[kind]
            column = match.start(kind) + 1
            if kind == "inline_code" and value.startswith(" ") and value.endswith(" ") and value.strip(" "):
                value = value[1:-1]
                column += 1
            elif kind == "link_destination" and value.startswith("<"):
                value = value[1:-1]
                column += 1
            elif kind == "url":
                value = value.rstrip(".,;:!?")
            elif kind in {"straight_quote", "curly_quote", "single_quote"}:
                kind = "quote"
            elif kind == "collapsed_link_reference":
                kind = "link_reference"
            elif kind == "measurement":
                kind = "number"
            elif kind == "labelled_version":
                kind = "version"
            yield Literal(kind, value, line_number, column)


def unmatched(source, other, side):
    available = Counter((item.kind, item.literal) for item in other)
    for item in source:
        key = (item.kind, item.literal)
        if available[key]:
            available[key] -= 1
        else:
            yield {"side": side, **item._asdict()}


def main():
    parser = argparse.ArgumentParser(
        description="Compare UTF-8 text or Markdown and report literal changes as advisory JSON.",
        epilog=(
            "Checks numerals with common technical units, dotted versions, numeric and "
            "English month-first dates, HTTP(S) URLs, simple explicit Markdown links and "
            "footnotes, single-line code spans and double or curly quotes, and top-level fenced code. "
            "Two-part decimals count as numbers unless they start with v or follow a version or release label. "
            "One-based locations point to the literal or opening fence. Matching ignores location "
            "and pairs duplicates in source order. Review shortcut links, nested Markdown, multiline "
            "spans, and spelled-out quantities manually. Identical literals can have different meanings "
            "or attributions in context. "
            "Exit 0 for a completed comparison, including findings, or 2 for an input error."
        ),
    )
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    args = parser.parse_args()

    inputs = []
    for path in (args.original, args.revised):
        try:
            inputs.append(list(occurrences(path.read_text(encoding="utf-8-sig"))))
        except (OSError, UnicodeError) as error:
            parser.error(f"{path}: {error}")

    original, revised = inputs
    print(json.dumps({
        "removed": list(unmatched(original, revised, "original")),
        "added": list(unmatched(revised, original, "revised")),
    }, indent=2))


if __name__ == "__main__":
    main()
