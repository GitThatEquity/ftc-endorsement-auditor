#!/usr/bin/env python3
"""Rebuild reference/16-cfr-255.md from the untouched eCFR XML beside it.

No words of the regulation are edited. The script only adds a heading with the
full provision number above each paragraph (so "§ 255.5(b)(3)(ii)" can be
searched for) and writes footnote numbers as [n].

  python3 tools/build_reference.py           rewrite the Markdown
  python3 tools/build_reference.py --check   confirm it still matches the XML
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "reference"
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]
LETTERS = "abcdefghijklmnopqrstuvwxyz"
# CFR paragraph levels: (a) (1) (i) (A) (1)
LEVELS = [
    list(LETTERS),
    [str(n) for n in range(1, 40)],
    ROMAN,
    list(LETTERS.upper()),
    [str(n) for n in range(1, 40)],
]
MARKERS = re.compile(r"^((?:\(\w+\))+)(?: Example \d+\.(?: ((?:\(\w+\))+))?)?")


def text(el):
    out = el.text or ""
    for child in el:
        inner = text(child)
        out += f"[{inner.strip()}]" if child.tag == "SU" else inner
        out += child.tail or ""
    return out


def clean(el):
    return re.sub(r"\s+", " ", text(el)).strip()


def follows(level, current, marker):
    seq = LEVELS[level]
    return current in seq[:-1] and seq[seq.index(current) + 1] == marker


def advance(path, marker):
    """Return the paragraph path after meeting `marker`."""
    depth = len(path)
    if depth and follows(depth - 1, path[-1], marker):
        return path[:-1] + [marker]
    if depth < len(LEVELS) and LEVELS[depth][0] == marker:
        return path + [marker]
    for level in range(depth - 2, -1, -1):
        if follows(level, path[level], marker):
            return path[:level] + [marker]
    raise ValueError(f"cannot place ({marker}) after {path}")


def render():
    root = ET.parse(REF / "ecfr-title16-part255.xml").getroot()
    lines = [f"# {clean(root.find('HEAD'))}", ""]
    for tag in ("AUTH", "SOURCE"):
        lines += [clean(root.find(tag)).replace(":", ": ", 1), ""]
    for sec in root.iter("DIV8"):
        path = []
        for el in sec:
            body = clean(el)
            if not body:
                continue
            if el.tag == "HEAD":
                lines += [f"## {body}", ""]
                continue
            note = re.match(r"^\[(\d+)\]", body)
            found = MARKERS.match(body)
            if note:
                label = f"§ {sec.get('N')} footnote {note.group(1)}"
            else:
                if found:
                    for marker in re.findall(r"\((\w+)\)", "".join(g or "" for g in found.groups())):
                        path = advance(path, marker)
                label = f"§ {sec.get('N')}" + "".join(f"({p})" for p in path)
            lines += [f"### {label}", "", body, ""]
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    target = REF / "16-cfr-255.md"
    if "--check" in sys.argv:
        same = target.read_text(encoding="utf-8") == render()
        print("reference matches the eCFR XML" if same else "reference DIFFERS from the eCFR XML")
        sys.exit(0 if same else 1)
    target.write_text(render(), encoding="utf-8")
    print(f"wrote {target}")
