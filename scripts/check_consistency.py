#!/usr/bin/env python3
"""Check that the Markdown does not contradict itself or a known-wrong statement.

Rules live in consistency.json:
  forbid  a regex that must match nowhere (a statement found wrong against primary sources);
  values  a regex whose first group is a documented default; every match, in every file, must
          be one of the allowed values, so two files cannot quote different defaults.

  python3 scripts/check_consistency.py
Exit status is 1 on any violation. A rule that matches nothing is reported as a note, because a
reworded sentence silently disarms the rule.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def markdown_files(root):
    return [root / "SKILL.md", *sorted((root / "references").glob("*.md")), *sorted((root / "addons").glob("*.md"))]


def check(rules, files):
    problems, notes = [], []
    texts = {f: " ".join(f.read_text().split()) for f in files}
    for rule in rules.get("forbid", []):
        rx = re.compile(rule["pattern"])
        for f, text in texts.items():
            if rx.search(text):
                problems.append(f"{rule['id']}: {f.name}: {rule['why']}")
    for rule in rules.get("values", []):
        rx = re.compile(rule["pattern"])
        seen = 0
        for f, text in texts.items():
            for m in rx.finditer(text):
                seen += 1
                if m.group(1) not in rule["allowed"]:
                    problems.append(f"{rule['id']}: {f.name}: {m.group(1)!r} not in {rule['allowed']}")
        if not seen:
            notes.append(f"{rule['id']}: matches nothing; reworded or removed?")
    return problems, notes


def main():
    rules = json.loads((ROOT / "consistency.json").read_text())
    problems, notes = check(rules, markdown_files(ROOT))
    for n in notes:
        print("NOTE", n)
    for p in problems:
        print("FAIL", p)
    print(f"{len(problems)} problems, {len(notes)} notes")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
