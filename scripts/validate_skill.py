#!/usr/bin/env python3
"""Validate the do-the-git-thing skill. Exit 1 on any failure."""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
errors = []
checks = 0


def ok(msg):
    global checks
    checks += 1
    print(f"PASS  {msg}")


def fail(msg):
    errors.append(msg)
    print(f"FAIL  {msg}")


skill = ROOT / "SKILL.md"
text = skill.read_text(encoding="utf-8")
lines = text.splitlines()

# 1. Frontmatter parses as YAML
fm = None
m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
if not m:
    fail("SKILL.md starts with a YAML frontmatter block delimited by ---")
else:
    try:
        fm = yaml.safe_load(m.group(1))
        if not isinstance(fm, dict):
            raise ValueError("frontmatter is not a mapping")
        ok("frontmatter is valid YAML")
    except Exception as e:  # noqa: BLE001
        fail(f"frontmatter YAML invalid: {e}")

if fm is not None:
    # 2. name
    name = fm.get("name")
    if name == "do-the-git-thing" and skill.parent.name in ("do-the-git-thing", ROOT.name):
        ok(f"name is {name}")
    else:
        fail(f"name missing or unexpected: {name!r}")
    if isinstance(name, str) and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64:
        ok("name follows the Agent Skills spec")
    else:
        fail("name violates the Agent Skills spec")

    # 3. description length
    desc = fm.get("description")
    if isinstance(desc, str) and desc.strip():
        n = len(desc)
        (ok if n <= 1024 else fail)(f"description length {n} <= 1024")
    else:
        fail("description missing or empty")

    wtu = fm.get("when_to_use")
    if wtu is not None:
        total = len(desc or "") + len(str(wtu)) + 1
        (ok if total <= 1536 else fail)(f"description + when_to_use length {total} <= 1536 (Claude Code listing cap)")

# 4. SKILL.md size
(ok if len(lines) < 500 else fail)(f"SKILL.md has {len(lines)} lines < 500")

# 5. Reference links
link_re = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
refs_dir = ROOT / "references"
ref_files = sorted(p.relative_to(ROOT).as_posix() for p in refs_dir.glob("*.md"))

linked = set()
for target in link_re.findall(text):
    if re.match(r"https?://", target):
        continue
    p = (ROOT / target).resolve()
    if not p.exists():
        fail(f"SKILL.md links to missing file {target}")
    linked.add(Path(target).as_posix())
missing = [r for r in ref_files if r not in linked]
if missing:
    fail(f"references not linked directly from SKILL.md: {', '.join(missing)}")
else:
    ok(f"all {len(ref_files)} references/*.md linked directly from SKILL.md (one level)")

for md in [ROOT / "README.md", *refs_dir.glob("*.md")]:
    if not md.exists():
        continue
    for target in link_re.findall(md.read_text(encoding="utf-8")):
        if re.match(r"https?://", target):
            continue
        if not (md.parent / target).resolve().exists():
            fail(f"{md.relative_to(ROOT)} links to missing file {target}")
ok("relative .md links in README.md and references/ resolve")

# 6. evals JSON
ev = ROOT / "evals" / "triggers.json"
try:
    data = json.loads(ev.read_text(encoding="utf-8"))
    qs = data["queries"]
    assert isinstance(qs, list) and len(qs) >= 11, "need at least 11 queries"
    for q in qs:
        assert isinstance(q["query"], str) and q["query"].strip(), "empty query"
        assert isinstance(q["should_trigger"], bool), "should_trigger must be boolean"
    pos = sum(q["should_trigger"] for q in qs)
    neg = len(qs) - pos
    assert pos and neg, "need positive and negative queries"
    ok(f"evals/triggers.json valid: {len(qs)} queries ({pos} should trigger, {neg} should not)")
except Exception as e:  # noqa: BLE001
    fail(f"evals/triggers.json invalid: {e}")

print()
if errors:
    print(f"{len(errors)} failure(s), {checks} passed")
    sys.exit(1)
print(f"All {checks} checks passed")
