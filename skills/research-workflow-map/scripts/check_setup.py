#!/usr/bin/env python3
"""Show which tools the academic skills can use on this computer. Reads only: it installs and changes nothing.

Usage: python check_setup.py              # every skill of the collection that is installed next to this one
       python check_setup.py --selftest
"""
import importlib.util
import shutil
import sys
from pathlib import Path

# tool: (how to find it, what to do when it is missing)
TOOLS = {
    "LaTeX": (("cmd", "latexmk", "pdflatex"), "install TeX Live (tug.org/texlive), MiKTeX (miktex.org), or MacTeX (tug.org/mactex)"),
    "Poppler": (("cmd", "pdftotext", "pdftoppm"), "Linux: apt install poppler-utils. macOS: brew install poppler. Windows: included in TeX Live"),
    "Node.js": (("cmd", "node"), "install it from nodejs.org, then: npm install -g pptxgenjs"),
    "Lean 4": (("cmd", "lake"), "follow lean-lang.org/install. Mathlib needs several gigabytes"),
    "PyMuPDF": (("py", "pymupdf", "fitz"), "python -m pip install pymupdf"),
    "Pillow": (("py", "PIL"), "python -m pip install pillow"),
    "python-pptx": (("py", "pptx"), "python -m pip install python-pptx"),
    "bibtexparser": (("py", "bibtexparser"), 'python -m pip install "bibtexparser<2"'),
    "requests": (("py", "requests"), "python -m pip install requests"),
}
# What each skill needs beyond Python. "A|B" means one of them is enough. Skills with an empty list need nothing more.
NEEDS = {
    "asd-ste100": ["PyMuPDF"], "audit-paper": [], "clean-user-facing-text": [],
    "figure-rebuild": ["LaTeX", "PyMuPDF", "Pillow", "Node.js"], "finding-gap": ["LaTeX"],
    "highlighted-pdf-from-reviews": ["LaTeX", "Poppler"], "idea-to-paper": ["LaTeX", "Poppler"],
    "journal-cover-letter": ["LaTeX"], "literature-review": [], "manuscript-revision": ["LaTeX"], "math-audit": [],
    "math-fix": ["LaTeX"], "math-lean": ["Lean 4"], "nanobanana-prompt-generator": [],
    "paper-format-converter": ["LaTeX", "Poppler"],
    "paper-to-pptx": ["LaTeX", "Poppler", "Node.js", "python-pptx", "Pillow"], "paper-to-project-report": [],
    "peer-review": [], "project-report-to-github": [], "readme-improvement": ["Pillow"],
    "reference-verify": ["bibtexparser", "requests"], "repair-paper": ["LaTeX"], "repo-forensic-audit": [],
    "research-auditor": [], "research-workflow-map": [], "response-to-reviewer": ["LaTeX", "PyMuPDF|Poppler"],
    "text-humanizer": [], "universal-manuscript-polish": ["LaTeX"],
}
# Skills that run files from another skill's folder.
SIBLINGS = {
    "idea-to-paper": ["literature-review", "universal-manuscript-polish"], "journal-cover-letter": ["text-humanizer"],
    "manuscript-revision": ["response-to-reviewer", "reference-verify", "universal-manuscript-polish", "text-humanizer"],
    "math-fix": ["math-audit", "universal-manuscript-polish"], "math-lean": ["math-audit", "math-fix"],
    "repair-paper": ["universal-manuscript-polish"],
}
NOTES = {
    "asd-ste100": "also needs your own ASD-STE100 PDF", "paper-to-pptx": "also needs pptxgenjs and Anthropic's pptx skill",
    "figure-rebuild": "the PowerPoint copy also needs pptxgenjs",
}


def found(how):
    kind, *names = how
    return any((shutil.which(n) if kind == "cmd" else importlib.util.find_spec(n)) for n in names)


def missing_for(skill, have, installed):
    tools = [need.replace("|", " or ") for need in NEEDS[skill] if not any(t in have for t in need.split("|"))]
    return tools + [f"the {s} skill" for s in SIBLINGS.get(skill, []) if s not in installed]


def main():
    have = {t for t, (how, _) in TOOLS.items() if found(how)}
    folder = Path(__file__).resolve().parents[2]
    installed = {s for s in NEEDS if (folder / s / "SKILL.md").is_file()}
    old = sys.version_info < (3, 10)
    print(f"Python {sys.version.split()[0]}: " + ("too old, the skills need 3.10 or later" if old else "ok"))
    for tool, (_, fix) in TOOLS.items():
        print(f"  {'found  ' if tool in have else 'MISSING'}  {tool}" + ("" if tool in have else f": {fix}"))
    ready = 0
    print(f"\nSkills in {folder.name}/:")
    for s in sorted(installed):
        gaps = missing_for(s, have, installed)
        ready += not gaps
        note = f" ({NOTES[s]})" if s in NOTES else ""
        print(f"  {'ready  ' if not gaps else 'limited'}  {s}{note}" + (f": missing {', '.join(gaps)}" if gaps else ""))
    print(f"\n{ready} of {len(installed)} skills have every tool. A limited skill still runs, but some steps will not work.")
    return 1 if old else 0


def selftest():
    assert set(SIBLINGS) <= set(NEEDS) and {t for n in NEEDS.values() for x in n for t in x.split("|")} <= set(TOOLS)
    everything = set(NEEDS)
    assert missing_for("peer-review", set(), everything) == []
    assert missing_for("response-to-reviewer", {"LaTeX", "Poppler"}, everything) == []
    assert missing_for("response-to-reviewer", {"LaTeX"}, everything) == ["PyMuPDF or Poppler"]
    assert missing_for("math-lean", {"Lean 4"}, {"math-lean", "math-audit"}) == ["the math-fix skill"]
    assert found(("py", "json")) and not found(("py", "no_such_module_xyz")) and not found(("cmd", "no-such-command-xyz"))
    print("selftest ok")
    return 0


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["--selftest"] else main())
