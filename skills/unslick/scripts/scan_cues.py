"""Locate countable editorial cues in a UTF-8 text or Markdown draft."""

import argparse
import json
import re
from pathlib import Path


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
BLOCK_QUOTE = re.compile(r"^ {0,3}>")
INLINE_CODE = re.compile(
    r"(?<![\\`])(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)", re.DOTALL
)
QUOTED_DIALOGUE = re.compile(
    r'(?<![\w\\])"(?:[^"\\]|\\.)*"(?!\w)|“[^”]*”|'
    r"(?<![\w\\])'(?:[^'\\]|\\.|'(?=\w))*'(?!\w)|‘.*?’(?!\w)",
    re.DOTALL,
)
MASK = "\0"

CUES = {
    "em_dash": re.compile("—"),
    "curly_quote": re.compile(r"(?=(?P<cue>[“”]|‘[^\0‘]*?’(?!\w)))"),
    "inline_bold": re.compile(
        r"(?<![\\*])\*\*(?![\s*])[^\0*]+?(?<!\s)\*\*(?!\*)"
        r"|(?<![\\\w])__(?![\s_])(?:(?!__)[^\0])+?(?<!\s)__(?!\w)"
    ),
    "chat_wrapper": re.compile(
        r"""(?:^[ \t]*|(?:(?<=[.!?])|(?<=[.!?]["'”’]))[ \t]+)"""
        r"(?P<cue>(?:Happy to help|Certainly|Sure|Great question)!(?!\w)"
        r"|Absolutely!(?=[ \t]|$)"
        r"|Here(?:['’]s| is) (?:a |the )?(?:revised|polished|rewritten) "
        r"(?:draft|version|post|paragraph)\b(?!-\w)"
        r"|Here['’]s the updated README(?=[ \t]*(?:[.!:](?=[ \t]|$)|$))"
        r"|I hope this helps(?:[.!](?!\w)|(?=[ \t]*$))"
        r"|Let me know if you need anything else\.(?=[ \t]|$)"
        r"|Let me know if you(?:['’]d| would) like (?:anything else|me to)\b[.!]?)",
        re.IGNORECASE,
    ),
    "stock_phrase": re.compile(
        r"\b(?:in today['’]s (?:fast-paced|ever-changing) world"
        r"|delve into the intricacies of"
        r"|a testament to the power of)\b",
        re.IGNORECASE,
    ),
}


def mask_text(text):
    """Keep the original width of each line for source positions."""
    return "".join("\n" if char == "\n" else MASK for char in text)


def mask_dialogue(match):
    quoted = match[0]
    # Keep the sentence ending visible to the wrapper matcher.
    if quoted[-2] in ".!?":
        return mask_text(quoted[:-2]) + quoted[-2:]
    return mask_text(quoted)


def masked_paragraph(lines):
    prose = INLINE_CODE.sub(lambda match: mask_text(match[0]), "\n".join(lines))
    wrapper_prose = QUOTED_DIALOGUE.sub(mask_dialogue, prose)
    return zip(prose.split("\n"), wrapper_prose.split("\n"))


def prose_lines(lines):
    """Yield numbered lines masked for general cues and for chat wrappers."""
    paragraph = []
    start_line = 1
    fence = None

    for number, line in enumerate(lines, 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue

        opens_fence = marker and (marker[1][0] == "~" or "`" not in marker[2])
        if opens_fence or BLOCK_QUOTE.match(line) or not line.strip():
            if paragraph:
                yield from enumerate(masked_paragraph(paragraph), start_line)
                paragraph.clear()
            if opens_fence:
                fence = marker[1]
            continue

        if not paragraph:
            start_line = number
        paragraph.append(line)

    if paragraph:
        yield from enumerate(masked_paragraph(paragraph), start_line)


def scan(draft):
    lines = draft.splitlines()
    counts = dict.fromkeys(CUES, 0)
    matches = []
    for number, (line, wrapper_line) in prose_lines(lines):
        for cue, pattern in CUES.items():
            cue_line = wrapper_line if cue == "chat_wrapper" else line
            for match in pattern.finditer(cue_line):
                start, end = match.span(match.lastgroup or 0)
                counts[cue] += 1
                matches.append(
                    {
                        "cue": cue,
                        "line": number,
                        "column": start + 1,
                        "match": lines[number - 1][start:end],
                    }
                )

    matches.sort(key=lambda match: (match["line"], match["column"], match["cue"]))
    return {"counts": counts, "matches": matches}


def main():
    parser = argparse.ArgumentParser(
        description="Locate editorial cues to review in the context of a draft."
    )
    parser.add_argument("draft", type=Path, help="UTF-8 text or Markdown file")
    args = parser.parse_args()
    try:
        draft = args.draft.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        parser.exit(1, f"scan_cues: {args.draft}: expected a UTF-8 text file\n")
    except OSError as error:
        parser.exit(1, f"scan_cues: {error}\n")
    print(json.dumps(scan(draft), indent=2))


if __name__ == "__main__":
    main()
