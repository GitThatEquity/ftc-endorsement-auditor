#!/usr/bin/env python3
"""Check that an audit's citations are real.

  python3 tools/check_audit.py examples.md
  python3 tools/check_audit.py my-audit.md --artifact my-post.txt

For each audit in the file it confirms that:
  - every § 255.x citation exists in reference/16-cfr-255.md
  - every § quote appears word for word in that provision
  - every L<n> quote appears word for word on that line of the artifact
  - C1 to C18 each have one verdict, and the totals match
  - every FAIL row points to a finding that has a line, a provision and a severity

It checks that citations are accurate. It cannot judge whether a verdict is right.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CITE = r"§ (255\.\d(?:\(\w+\))*)"
QUOTE = r':\s*["“]([^"“”]+)["”]'
VERDICTS = ["PASS", "FAIL", "NEEDS EVIDENCE", "N/A"]


def norm(s):
    return re.sub(r"\s+", " ", re.sub("[\"'“”‘’]", "'", s)).strip()


def load_reference():
    provisions, key = {}, None
    for line in (ROOT / "reference/16-cfr-255.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("### § "):
            key = line[6:]
            provisions[key] = ""
        elif line.startswith("## "):
            key = None
        elif key and line:
            provisions[key] += line
    return provisions


def check_citations(body, ref):
    errors = []
    for cite in set(re.findall(CITE, body)):
        if not any(k == cite or k.startswith(cite + "(") for k in ref):
            errors.append(f"§ {cite} does not exist")
    quotes = re.findall(CITE + QUOTE, body)
    for cite, quote in quotes:
        if norm(quote) not in norm(ref.get(cite, "")):
            errors.append(f'§ {cite} does not contain "{quote}"')
    return errors, len(quotes)


def check_audit(body, ref, artifact):
    errors, n_std = check_citations(body, ref)
    lines = artifact.read_text(encoding="utf-8").splitlines()
    line_quotes = re.findall(r"\bL(\d+)" + QUOTE, body)
    for num, quote in line_quotes:
        source = lines[int(num) - 1] if 0 < int(num) <= len(lines) else ""
        if norm(quote) not in norm(source):
            errors.append(f'L{num} does not contain "{quote}"')

    rows = re.findall(r"^\| C(\d+) \|[^|]*\| \**([A-Z/ ]+?)\** \|(.*)\|\s*$", body, re.M)
    if sorted(int(r[0]) for r in rows) != list(range(1, 19)):
        errors.append(f"scorecard must list C1 to C18 once each, found {[r[0] for r in rows]}")
    counts = Counter(r[1] for r in rows)
    errors += [f"unknown verdict {v!r}" for v in counts if v not in VERDICTS]
    stated = re.search(r"\*\*Result:\*\*\s*(\d+) pass, (\d+) fail, (\d+) needs? evidence, (\d+) not applicable", body)
    actual = [counts[v] for v in VERDICTS]
    if not stated or [int(x) for x in stated.groups()] != actual:
        errors.append(f"Result line does not match the scorecard, which has {actual}")

    findings = dict(re.findall(r"^### (F\d+)\b(.*?)(?=^#{2,3} |\Z)", body, re.M | re.S))
    for num, verdict, evidence in rows:
        named = set(re.findall(r"\bF\d+\b", evidence))
        if verdict == "FAIL" and not named:
            errors.append(f"C{num} is FAIL but names no finding")
        if named - set(findings):
            errors.append(f"C{num} names a missing finding: {sorted(named - set(findings))}")
    for name, text in findings.items():
        if not re.search(r"\bL\d+" + QUOTE, text):
            errors.append(f"{name} quotes no line of the artifact")
        if not re.search(CITE + QUOTE, text):
            errors.append(f"{name} quotes no provision")
        if not re.search(r"\*\*Severity:\*\* (Critical|Major|Minor)", text):
            errors.append(f"{name} has no valid severity")
    return errors, f"{n_std} standard quotes, {len(line_quotes)} artifact quotes, {len(findings)} findings"


def main():
    ap = argparse.ArgumentParser(description="Check that an audit's citations are real.")
    ap.add_argument("audit", type=Path)
    ap.add_argument("--artifact", type=Path, help="the audited file, if the audit does not name one in this folder")
    args = ap.parse_args()
    ref = load_reference()
    full = args.audit.read_text(encoding="utf-8")
    audits = re.split(r"(?=^# Audit: (?!<))", full, flags=re.M)[1:]
    failed = False
    if not audits:  # e.g. rules.md: check the standard's citations only
        full = re.sub(r':\s*"(?:<quote>|\.\.\.)"', "", full)  # template placeholders
        errors, n = check_citations(full, ref)
        results = [(args.audit.name, errors, f"{n} standard quotes")]
    else:
        results = []
        for body in audits:
            title = body.splitlines()[0][9:]
            named = re.search(r"\*\*Artifact:\*\*\s*`([^`]+)`", body)
            path = args.artifact or (ROOT / named.group(1) if named else None)
            if not path or not path.is_file():
                results.append((title, ["cannot find the artifact, pass --artifact"], ""))
            else:
                results.append((title, *check_audit(body, ref, path)))
    for title, errors, summary in results:
        print(f"{'ERRORS' if errors else 'OK':6} {title}: {summary}")
        for e in errors:
            print(f"       - {e}")
        failed |= bool(errors)
    sys.exit(failed)


if __name__ == "__main__":
    main()
