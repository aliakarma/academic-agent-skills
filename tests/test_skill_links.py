"""Cross-skill links: every 'Related skills' section names real skills, and research-workflow-map covers them all."""
from __future__ import annotations

import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = {p.parent.name: p.read_text(encoding="utf-8") for p in (ROOT / "skills").glob("*/SKILL.md")}
MAP = "research-workflow-map"
# Named on purpose but not part of this collection (see each section's own wording).
EXTERNAL = {"pptx", "bibtex-validator", "sop-skill"}


def related_section(text: str) -> str:
    m = re.search(r"^## Related skills\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def named(text: str) -> set[str]:
    return set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+|pptx)`", text))


def test_every_skill_links_to_the_map():
    missing = [n for n, t in SKILLS.items() if n != MAP and MAP not in related_section(t)]
    assert missing == []


def test_related_sections_name_only_real_skills():
    bad = {n: sorted(named(related_section(t)) - set(SKILLS) - EXTERNAL) for n, t in SKILLS.items() if n != MAP}
    assert {n: b for n, b in bad.items() if b} == {}


# Skills with similar triggers. Each description must name the other one, so an agent can tell them apart.
OVERLAPS = [("audit-paper", "research-auditor"), ("peer-review", "response-to-reviewer"),
            ("manuscript-revision", "response-to-reviewer"), ("finding-gap", "literature-review"),
            ("text-humanizer", "clean-user-facing-text")]


def test_overlapping_skills_name_each_other_in_their_descriptions():
    description = {n: re.search(r"^description: (.*)$", t, re.M).group(1) for n, t in SKILLS.items()}
    missing = [f"{a} should name {b}" for x, y in OVERLAPS for a, b in ((x, y), (y, x)) if b not in description[a]]
    assert missing == []


def test_map_covers_every_skill_and_names_no_unknown_one():
    text = SKILLS[MAP]
    rows = set(re.findall(r"^\| ([a-z0-9-]+) \|", text, re.M))
    assert rows == set(SKILLS) - {MAP}
    assert named(text) - set(SKILLS) - EXTERNAL == set()


def test_required_links_in_the_map_appear_in_the_skill():
    # A dependency the map marks "(required)" must also be named in that skill's own Related skills section.
    for name, uses in re.findall(r"^\| ([a-z0-9-]+) \| [^|]* \| ([^|]*) \|", SKILLS[MAP], re.M):
        for dep in re.findall(r"([a-z0-9-]+)(?: scripts)? \(required", uses):
            assert dep in related_section(SKILLS[name]), f"{name} should name required {dep}"


def test_setup_checker_agrees_with_the_skills():
    checker = runpy.run_path(str(ROOT / "skills" / MAP / "scripts" / "check_setup.py"))
    assert set(checker["NEEDS"]) == set(SKILLS)
    # Every tool and sibling skill in the checker is also in the skill's own `compatibility` line, which users read.
    for skill, needs in checker["NEEDS"].items():
        line = re.search(r'^compatibility: "(.*)"$', SKILLS[skill], re.M).group(1).lower()
        wanted = [t for need in needs for t in need.split("|")] + checker["SIBLINGS"].get(skill, [])
        assert [w for w in wanted if w.lower() not in line] == [], skill


def test_install_commands_name_real_skills_and_include_what_they_need():
    siblings = runpy.run_path(str(ROOT / "skills" / MAP / "scripts" / "check_setup.py"))["SIBLINGS"]
    commands = re.findall(r"^npx skills add .*--skill [a-z].*$", (ROOT / "README.md").read_text(encoding="utf-8"), re.M)
    assert len(commands) >= 5
    for command in commands:
        chosen = set(re.findall(r"--skill ([a-z0-9-]+)", command))
        assert chosen <= set(SKILLS)
        assert {s for c in chosen for s in siblings.get(c, [])} <= chosen, command
