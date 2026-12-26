#!/usr/bin/env python3
"""Generate docs/SKILLS_CATALOG.md and the catalog table in README.md from skills/ and the CATALOG table below.

Usage:
  python scripts/generate_catalog.py          # rewrite both files
  python scripts/generate_catalog.py --check  # exit 1 if either file is out of date (used by CI)

Adding a skill: add one CATALOG entry (category, one-line summary based on what the skill actually does) and one GUIDE
entry, then run this script. "Needs" comes from the skill's own `compatibility` field. The script fails if a skill in skills/ has no entry or an entry has no skill.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_skills import parse_frontmatter  # noqa: E402

CATEGORIES = [
    "Workflow and Routing",
    "Research Discovery and Literature",
    "Manuscript Development",
    "Academic Writing Quality",
    "Peer Review and Revision",
    "Research Quality Assurance",
    "Figures, Slides and Explainers",
    "Research Engineering and Repositories",
]

CATALOG = {
    "research-workflow-map": ("Workflow and Routing",
                              "Routes work through the 14-step paper cycle, from a title and abstract to the cover "
                              "letter, and the other-purpose skills: what each skill needs first and which runs next."),
    "finding-gap": ("Research Discovery and Literature",
                    "Evidence-grounded research-gap discovery with logged searches and a verified source ledger. "
                    "Stress-tests a proposed gap and drafts research questions, hypotheses, and methods."),
    "literature-review": ("Research Discovery and Literature",
                          "Read-only, evidence-based review of a manuscript's field written to literature_review.md: "
                          "logged searches, a verified source ledger, gap validation against counterevidence, and a "
                          "novelty assessment, checked by a bundled script. Edits the paper only on later request."),
    "idea-to-paper": ("Manuscript Development",
                      "Generates a complete LaTeX paper project (IEEE conference by default) from an idea, abstract, or "
                      "brief, with TikZ figures, a verified references.bib, and unmeasured results marked as targets."),
    "universal-manuscript-polish": ("Manuscript Development",
                                    "Staged, verified polishing of a LaTeX or Word manuscript for submission, "
                                    "resubmission, or camera-ready, with scan and edit-verification scripts."),
    "paper-format-converter": ("Manuscript Development",
                               "Converts a manuscript to a named journal's or conference's current official template "
                               "and guidelines, with a conversion report and a remaining-issues list. Manual only."),
    "journal-cover-letter": ("Manuscript Development",
                             "Writes a one-page submission cover letter for a named journal, grounded in the "
                             "manuscript and the journal's current author instructions, compiled to LaTeX/PDF and "
                             "checked by a bundled script."),
    "text-humanizer": ("Academic Writing Quality",
                       "Drafts, revises, and critiques academic and professional prose for clarity, specificity, and "
                       "author voice. Also interprets AI-detection and similarity reports."),
    "audit-paper": ("Academic Writing Quality",
                    "Line-by-line forensic writing audit of a manuscript, written to audit.md without editing the "
                    "paper, and checked by a bundled script."),
    "repair-paper": ("Academic Writing Quality",
                     "Revises a manuscript against audit.md and research-auditor's assessment so that every numbered "
                     "issue and finding is repaired or accounted for."),
    "clean-user-facing-text": ("Academic Writing Quality",
                               "Audits suspicious invisible Unicode and revises reader-facing prose while keeping "
                               "facts, meaning, voice, code, citations, and quotations unchanged."),
    "peer-review": ("Peer Review and Revision",
                    "Simulates a three-reviewer Q1 journal peer review with an area-chair meta-review, for whole "
                    "manuscripts or single sections."),
    "manuscript-revision": ("Peer Review and Revision",
                            "Revises a manuscript against every editor and reviewer comment, runs the experiments "
                            "reviewers request, and writes a matching response letter, with a script that keeps the "
                            "run going until each comment is addressed or its blocker is stated."),
    "response-to-reviewer": ("Peer Review and Revision",
                             "Drafts, updates, or verifies a point-by-point response-to-reviewers letter, with scripts "
                             "that check completeness, page and line references, and numbers."),
    "highlighted-pdf-from-reviews": ("Peer Review and Revision",
                                     "Builds a highlighted revised-manuscript PDF from a LaTeX paper and its response "
                                     "letter, with each change tagged by reviewer-comment ID and mapped to pages."),
    "research-auditor": ("Research Quality Assurance",
                         "Independent pre-submission diagnosis of a research project: its real claims, the research gap "
                         "checked against the literature, closest prior work, journal fit, and acceptance blockers."),
    "repo-forensic-audit": ("Research Quality Assurance",
                            "Forensic audit of a research code repository for reproducibility, hard-coded metrics, "
                            "disconnected evaluation pipelines, and other fabrication fingerprints."),
    "reference-verify": ("Research Quality Assurance",
                         "Checks one reference against publisher, DOI, Crossref, arXiv, or issuing-body sources and "
                         "returns a corrected, paste-ready BibTeX entry. Triages a whole .bib file by script "
                         "first, with a Colab notebook front end."),
    "math-audit": ("Research Quality Assurance",
                   "Gives every theorem, equation, reported number, factual claim, and citation in a paper one "
                   "evidence-backed verdict in audit/ledger.csv and audit/REPORT.md, checked by a bundled script. Never "
                   "edits the paper. Manual only."),
    "math-fix": ("Research Quality Assurance",
                 "Fixes the issues that math-audit recorded, one commit per issue on its own branch, and corrects every "
                 "claim that depends on them. Manual only."),
    "math-lean": ("Research Quality Assurance",
                  "Verifies in Lean 4 with Mathlib the theorems of an audited paper that need it, after a pilot you "
                  "approve, and checks the verdicts against the actual Lean output by script. Manual only."),
    "nanobanana-prompt-generator": ("Figures, Slides and Explainers",
                                    "Writes a NanoBanana prompt for every TikZ diagram in a paper, never for results "
                                    "figures, and a step-by-step guide for making reference images in Google Gemini "
                                    "or Flow that figure-rebuild then turns into vector figures."),
    "figure-rebuild": ("Figures, Slides and Explainers",
                       "Rebuilds a raster or AI-generated research figure as LaTeX/TikZ with selectable text and a "
                       "matched style, plus an editable one-slide PowerPoint twin, and audits the figure's claims "
                       "against measured results."),
    "paper-to-pptx": ("Figures, Slides and Explainers",
                      "Turns a LaTeX paper into an editable 15-slide PowerPoint talk deck that stays faithful to the "
                      "paper, with rendered equations and a number-fidelity check."),
    "asd-ste100": ("Figures, Slides and Explainers",
                   "Builds an interactive offline HTML explainer of a paper, method, or codebase, with visible text "
                   "written to ASD-STE100 Issue 9 Simplified Technical English rules. Needs your own authorized copy "
                   "of the specification, which is not included. Manual only."),
    "paper-to-project-report": ("Research Engineering and Repositories",
                                "Converts a paper into an implementation-oriented PROJECT_REPORT.md (engineering spec, "
                                "reproducibility audit, roadmap phases), checked by a bundled script."),
    "project-report-to-github": ("Research Engineering and Repositories",
                                 "Builds a runnable, tested, GitHub-ready research code repository from a "
                                 "PROJECT_REPORT.md and the paper's .tex, checked by a bundled script."),
    "readme-improvement": ("Research Engineering and Repositories",
                           "Refactors a repository README.md to publication quality without changing the project's "
                           "technical meaning, and builds matching animated banners, dividers, and workflow visuals "
                           "in docs/assets/."),
}

# Beginner guide: (use it to, type this, you get, what it changes in the user's files). One line each.
GUIDE = {
    "research-workflow-map": ("Find out which skill to use, and in what order",
        "I have a draft and reviews from a journal. What should I do first?",
        "The next skill to run, and why. Also a check of your setup",
        "Nothing"),
    "finding-gap": ("Find a research gap, or test whether your idea fills one",
        "Here is my title and abstract. Is this a real research gap? <paste it>",
        "A tested gap with research questions. A full run writes `gap_analysis/` with a report and a list of checked sources",
        "Adds new files only"),
    "literature-review": ("Review the literature around a draft paper",
        "Do a literature review for main.tex",
        "`literature_review.md`, and a `literature/` folder with the search log and checked sources",
        "Adds new files. Edits the paper only when you ask it to"),
    "idea-to-paper": ("Write a first draft from an idea",
        "Write a paper from this title and abstract: <paste it>",
        "A LaTeX project with a PDF, `references.bib`, and `PAPER_REPORT.md`. Results you have not measured are marked as targets",
        "Adds a new folder"),
    "universal-manuscript-polish": ("Polish a finished paper before you submit it",
        "Polish main.tex for submission",
        "The edited paper, plus a backup, an audit, and a report in `_polish/`",
        "**Edits your paper**, after a backup"),
    "paper-format-converter": ("Move a paper to another journal's template",
        "/paper-format-converter IEEE Transactions on Smart Grid",
        "A `[Venue] Format/` folder with the converted paper, a report, and a list of remaining issues",
        "Adds a new folder. Your original stays as it is"),
    "journal-cover-letter": ("Write a cover letter for a journal",
        "Write a cover letter to submit main.tex to IEEE Access",
        "A one-page `cover_letter.tex` and `cover_letter.pdf`",
        "Adds new files only"),
    "text-humanizer": ("Make your writing clear, specific, and natural",
        "Revise this abstract so it is clear and specific: <paste it>",
        "The revised text, the changes that affect meaning, and questions for you",
        "**Edits the text** you give it"),
    "audit-paper": ("Find every writing problem without changing the paper",
        "Do a writing audit of main.tex",
        "`audit.md` with numbered issues (I-001, I-002, ...)",
        "Adds one file"),
    "repair-paper": ("Fix the issues that the audits found",
        "Fix every issue in audit.md",
        "The revised paper, and a report that accounts for every issue",
        "**Edits your paper**, after a backup"),
    "clean-user-facing-text": ("Remove hidden characters and tidy finished text",
        "Check final.md for hidden characters and clean it",
        "A cleaned copy, with a count of what was removed",
        "Adds a new copy"),
    "peer-review": ("Get a simulated review before the real one",
        "Review my paper main.tex",
        "Three reviewer reports, an editor's summary, and a list of fixes in order of importance",
        "Nothing"),
    "manuscript-revision": ("Revise a paper after reviews",
        "Address the reviewer comments in reviews.md",
        "The revised paper, `revision_audit.md` with the status of every comment, and a response letter",
        "**Edits your paper**, and may run experiments"),
    "response-to-reviewer": ("Write or check the response letter",
        "Draft the response to reviewers from reviews.md and the revised main.tex",
        "A point-by-point letter with checked page, line, and number references",
        "Adds new files only"),
    "highlighted-pdf-from-reviews": ("Show the editor what changed",
        "Make a highlighted version of my revised paper, tagged by reviewer comment",
        "`<Paper>_Highlighted.pdf` with a map from each comment to its pages",
        "Adds new files only"),
    "research-auditor": ("Find out whether the research is ready to submit",
        "Is this project ready for a Q1 journal?",
        "`MASTER_PAPER_ASSESSMENT.md` with claims, closest prior work, journal fit, and blockers",
        "Adds one file"),
    "repo-forensic-audit": ("Check research code for hidden problems",
        "Audit this repository for reproducibility problems",
        "`REPO_AUDIT.md` with findings linked to files and lines",
        "Adds one file"),
    "reference-verify": ("Check that references are real and correct",
        "Check every reference in references.bib",
        "A report of wrong, retracted, duplicate, and missing entries, and corrected BibTeX",
        "Adds reports. Edits the `.bib` only when you ask it to"),
    "math-audit": ("Check the proofs, equations, and numbers in a paper",
        "/math-audit main.tex",
        "`audit/REPORT.md` and `audit/ledger.csv` with one verdict per item, each with evidence",
        "Writes only to `audit/`"),
    "math-fix": ("Fix the problems that `math-audit` found",
        "/math-fix",
        "The corrected paper, with one commit per issue",
        "**Edits your paper** on a new Git branch. The first commit takes in your uncommitted work"),
    "math-lean": ("Prove key theorems by computer in Lean 4",
        "/math-lean",
        "Lean proofs, and `audit/LEAN_REPORT.md` with a verdict per theorem",
        "Writes to `audit/`. **May fix your paper** on a new Git branch"),
    "nanobanana-prompt-generator": ("Get image prompts for redrawing your diagrams",
        "Write image prompts for my TikZ diagrams",
        "A prompt per diagram, and `figures/nanobanana/GUIDE.md` with the steps",
        "Adds new files only"),
    "figure-rebuild": ("Turn an image into a sharp LaTeX figure",
        "Rebuild figure2.png as TikZ with selectable text",
        "`figures/<name>.tex` and `.pdf`, and an editable PowerPoint copy",
        "Adds new files, and may update the figure in your paper"),
    "paper-to-pptx": ("Make a slide deck from a paper",
        "Make slides from main.tex",
        "`Presentation/Research_Presentation.pptx` with 15 editable slides",
        "Adds a new folder"),
    "asd-ste100": ("Explain a paper or codebase in very simple English",
        "/asd-ste100 Explain main.tex",
        "An interactive web page that works offline, in `explanations/`",
        "Adds a new folder"),
    "paper-to-project-report": ("Turn a paper into a plan for the code",
        "Turn main.tex into an implementation plan",
        "`PROJECT_REPORT.md`",
        "Adds one file"),
    "project-report-to-github": ("Build the code repository from that plan",
        "Build the code repository from PROJECT_REPORT.md",
        "A tested code repository in `Github/`",
        "Adds a new folder"),
    "readme-improvement": ("Rewrite a repository's README",
        "Improve the README of this repository",
        "A plan first. After you approve it, a new README with matching visuals in `docs/assets/`",
        "**Edits `README.md`**, after you approve the plan"),
}

README_START, README_END = "<!-- catalog:start -->", "<!-- catalog:end -->"


def load_skills(root: Path) -> dict[str, dict]:
    skills = {}
    for md in sorted((root / "skills").glob("*/SKILL.md")):
        fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
        skills[md.parent.name] = fm
    return skills


def check_coverage(skills: dict) -> list[str]:
    problems = [f"skills/{n} has no CATALOG entry in scripts/generate_catalog.py" for n in skills if n not in CATALOG]
    problems += [f"CATALOG entry '{n}' has no skills/{n}/SKILL.md" for n in CATALOG if n not in skills]
    problems += [f"'{n}' is in only one of CATALOG and GUIDE" for n in sorted(set(CATALOG) ^ set(GUIDE))]
    problems += [f"CATALOG entry '{n}' uses unknown category '{c}'" for n, (c, _) in CATALOG.items() if c not in CATEGORIES]
    return problems


def needs(meta: dict) -> str:
    text = meta.get("compatibility", "No extra tools needed.").removeprefix("Needs ")
    return text[0].upper() + text[1:]


def render_catalog(skills: dict) -> str:
    out = ["# Skills Catalog", "",
           "<!-- Generated by scripts/generate_catalog.py. Edit the tables there, then rerun the script. -->", "",
           f"All **{len(skills)} skills**, in {len(CATEGORIES)} groups. For each one: what to type, what you get, what it changes "
           "in your files, and what it needs.", "",
           "- **By itself** means the assistant picks the skill when your request matches. To be sure, name the skill.",
           "- **Only when you type its command** means Claude Code never starts it on its own. Other assistants may.",
           "- `<paste it>` is a place for your own text. Replace file names such as `main.tex` with yours.", ""]
    for cat in CATEGORIES:
        names = sorted(n for n, (c, _) in CATALOG.items() if c == cat and n in skills)
        if not names:
            continue
        out += [f"## {cat}", ""]
        for n in names:
            use, say, get, changes = GUIDE[n]
            mode = "Only when you type its command" if skills[n].get("disable-model-invocation") else "By itself, or by name"
            out += [f"### [`{n}`](../skills/{n}/SKILL.md)", "", f"**{use}.** {CATALOG[n][1]}", "",
                    f"- **Type:** `{say}`", f"- **You get:** {get}", f"- **Changes in your files:** {changes}",
                    f"- **Needs:** {needs(skills[n])}", f"- **Starts:** {mode}", ""]
    return "\n".join(out)


def render_readme_table(skills: dict) -> str:
    out = []
    for cat in CATEGORIES:
        out += [f"**{cat}**", "", "| Skill | Use it to | Type this |", "|---|---|---|"]
        for n in sorted(n for n, (c, _) in CATALOG.items() if c == cat and n in skills):
            out.append(f"| [`{n}`](skills/{n}/SKILL.md) | {GUIDE[n][0]} | `{GUIDE[n][1]}` |")
        out.append("")
    return "\n".join(out)


def splice_readme(readme: str, table: str) -> str:
    start, end = readme.find(README_START), readme.find(README_END)
    if start == -1 or end == -1:
        raise SystemExit(f"README.md must contain {README_START} and {README_END}")
    return readme[:start + len(README_START)] + "\n" + table + "\n" + readme[end:]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate the skills catalog.")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--check", action="store_true", help="fail if generated files are out of date; write nothing")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    skills = load_skills(root)
    problems = check_coverage(skills)
    if problems:
        print("\n".join(problems))
        return 1
    targets = {root / "docs" / "SKILLS_CATALOG.md": render_catalog(skills) + "\n"}
    readme = root / "README.md"
    targets[readme] = splice_readme(readme.read_text(encoding="utf-8"), render_readme_table(skills))
    stale = [p for p, text in targets.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
    if args.check:
        for p in stale:
            print(f"out of date: {p.relative_to(root).as_posix()} (run python scripts/generate_catalog.py)")
        return 1 if stale else 0
    for p in stale:
        p.write_text(targets[p], encoding="utf-8", newline="\n")
        print(f"wrote {p.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
