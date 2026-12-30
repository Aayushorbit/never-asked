#!/usr/bin/env python3
"""Checks that the skill can be installed and that nothing in the repository is broken.

Run it from anywhere: python3 scripts/check.py
It needs only Python, reads files and changes nothing.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "never-asked"
problems = []


def check(ok, message):
    if not ok:
        problems.append(message)


text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
match = re.match(r"---\n(.*?)\n---\n", text, re.S)
check(match, "SKILL.md must start with a header between two --- lines")
header = match.group(1) if match else ""
name = re.search(r"^name: (.+)$", header, re.M)
description = re.search(r"^description: (.+)$", header, re.M)
check(name and name.group(1) == SKILL.name, "The name in SKILL.md must match its folder")
check(description, "SKILL.md needs a description on one line")
if description:
    size = len(description.group(1))
    check(size <= 1024, f"The description has {size} characters. The limit is 1024")
    check(not re.search(r"[<>]", description.group(1)), "The description cannot contain < or >")
check(len(text.splitlines()) <= 500, "SKILL.md is longer than 500 lines. Move detail to references/")

for page in ROOT.rglob("*.md"):
    if ".git" in page.relative_to(ROOT).parts:
        continue
    content = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)
    links = re.findall(r"\]\(([^)\s]+)\)", content) + re.findall(r'(?:src|href)="([^"]+)"', content)
    for link in links:
        target = link.split("#")[0]
        if target and not re.match(r"[a-z]+:", target):
            check((page.parent / target).exists(), f"{page.relative_to(ROOT)}: broken link to {link}")

for page in (SKILL / "references").glob("*.md"):
    check(f"references/{page.name}" in text, f"SKILL.md never mentions references/{page.name}")

areas = [f"{n}. {title}" for n, title in re.findall(r"^\| (\d+)\. ([^|]+?) \|", text, re.M)]
check(len(areas) == 10, f"SKILL.md lists {len(areas)} areas, not 10")
for page in ("what-to-check.md", "thinking-questions.md"):
    headings = re.findall(r"^## (\d+\. .+)$", (SKILL / "references" / page).read_text(encoding="utf-8"), re.M)
    check(headings == areas, f"The headings in {page} do not match the ten areas in SKILL.md")

check((ROOT / "LICENSE").read_text() == (SKILL / "LICENSE.txt").read_text(), "The two licence files differ")

market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
for plugin in market["plugins"]:
    for path in plugin.get("skills", []):
        check((ROOT / path / "SKILL.md").exists(), f"marketplace.json points to {path}, which has no SKILL.md")

if problems:
    print(f"{len(problems)} to fix:")
    for number, problem in enumerate(problems, 1):
        print(f"{number}. {problem}")
    sys.exit(1)
print("All good.")
