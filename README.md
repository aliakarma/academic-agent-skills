<div align="center">
  <img src="docs/assets/hero-banner.svg" alt="Academic Agent Skills — Step-by-step research skills for AI coding assistants" width="100%" />

  <br /><br />

  <!-- Primary Badges -->
  <a href="https://github.com/aliakarma/academic-agent-skills/actions/workflows/validate.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/aliakarma/academic-agent-skills/validate.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=Validate%20CI" alt="Validate CI Status" />
  </a>
  <a href="CHANGELOG.md">
    <img src="https://img.shields.io/badge/Version-1.2.0-22D3EE?style=for-the-badge&logo=semanticrelease&logoColor=white" alt="Version 1.2.0" />
  </a>
  <a href="docs/SKILLS_CATALOG.md">
    <img src="https://img.shields.io/badge/Skills-28%20across%208%20categories-10B981?style=for-the-badge&logo=bookstack&logoColor=white" alt="28 Skills across 8 categories" />
  </a>
  <a href="https://agentskills.io/specification">
    <img src="https://img.shields.io/badge/Format-Agent%20Skills-38BDF8?style=for-the-badge&logo=markdown&logoColor=white" alt="Agent Skills Format" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-A78BFA?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT License" />
  </a>

  <br /><br />

  <!-- Tech Stack Strip -->
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Node.js-18%2B-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js 18+" />
  <img src="https://img.shields.io/badge/LaTeX-TikZ%20%26%20BibTeX-008080?style=flat-square&logo=latex&logoColor=white" alt="LaTeX, TikZ, and BibTeX" />
  <img src="https://img.shields.io/badge/PyYAML-6.0%2B-CB171E?style=flat-square&logo=yaml&logoColor=white" alt="PyYAML" />
  <img src="https://img.shields.io/badge/PyMuPDF-fitz-0F172A?style=flat-square&logo=adobeacrobatreader&logoColor=white" alt="PyMuPDF" />
  <img src="https://img.shields.io/badge/Pillow-Imaging-1E293B?style=flat-square&logo=python&logoColor=white" alt="Pillow" />
  <img src="https://img.shields.io/badge/Google%20Colab-BibTeX%20Verifier-F9AB00?style=flat-square&logo=googlecolab&logoColor=white" alt="Google Colab BibTeX Verifier" />

  <br /><br />

  <!-- Single-Line Quick Navigation Bar -->
  <p>
    <a href="#overview">🧭 Overview</a> •
    <a href="#workflow">🔄 Paper Cycle</a> •
    <a href="#other-skills">🧰 Other Skills</a> •
    <a href="#anatomy">🧩 Skill Anatomy</a> •
    <a href="#installation">⚙️ Installation</a> •
    <a href="#usage">🚀 Quick Start</a> •
    <a href="#catalog">📚 Catalog</a> •
    <a href="#architecture">🏗️ Architecture</a> •
    <a href="#development">🧪 Testing</a> •
    <a href="#contributing">🤝 Contributing</a>
  </p>
</div>

<details>
<summary><b>📑 Full Table of Contents</b></summary>

- [🧭 Overview & Core Guarantees](#overview)
- [🔄 Research Workflow: The 14-Step Paper Cycle](#workflow)
  - [Step 8: Human-in-the-Loop Figure Generation](#step-8-figures)
- [🧰 Standalone & Specialized Skills (Outside the Cycle)](#other-skills)
- [🧩 Anatomy of a Skill](#anatomy)
- [⚙️ Installation & Platform Setup](#installation)
  - [Runtime & Sibling Skill Dependencies](#sibling-dependencies)
  - [Updating & Uninstalling](#updating-uninstalling)
- [🚀 Quick Start & Reproducible Examples](#usage)
- [📚 Full Skills Catalog](#catalog)
- [📦 User-Supplied Materials & External Tools](#prerequisites-user)
- [🏗️ Repository Layout & Architecture](#architecture)
- [🧪 Development, Validation & Testing](#development)
- [🛠️ Troubleshooting & Glossary](#troubleshooting)
- [🤝 Contributing, Security, License & Acknowledgments](#contributing)

</details>

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="overview"></a>
## 🧭 Overview & Core Guarantees

AI coding assistants such as **Claude Code**, **OpenAI Codex**, **Google Antigravity**, and **Cursor** can read and edit local files directly inside a research workspace. A **skill** is a self-contained folder containing a `SKILL.md` instruction specification—plus optional helper `scripts/`, `references/`, and `templates/`—that loads on demand when your request matches a task.

This repository provides **28 skills** organized across **8 categories** for researchers, students, and research engineers working in LaTeX or Word. Following the open [Agent Skills specification](https://agentskills.io/specification), every skill runs from a single canonical source in [`skills/`](skills/).

| | Core Guarantee | What It Enforces in Practice |
|---|---|---|
| 🔍 | **Honest output** | Never fabricates citations, datasets, metrics, or test outcomes. Skills explicitly report what could not be verified and mark unmeasured metrics as targets rather than results. |
| ✅ | **Deterministic checks** | Wherever claims, references, line numbers, page limits, or completion states can be checked programmatically, a bundled Python or JavaScript script verifies them before reporting back. |
| 📦 | **Single canonical source** | Every skill lives once under [`skills/`](skills/). The same files serve the Vercel Skills CLI, the native Claude Code plugin/marketplace, and manual installation. |

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="workflow"></a>
## 🔄 Research Workflow: The 14-Step Paper Cycle

Bring an initial idea as a **title and abstract**—optionally accompanied by research questions, methods, datasets, or experimental results. The [`research-workflow-map`](skills/research-workflow-map/SKILL.md) skill coordinates a **14-step paper cycle** across four sequential phases from gap validation through final journal cover letter.

<div align="center">
  <img src="docs/assets/paper-cycle-pipeline.gif" alt="Animated 4-phase, 14-step academic paper cycle pipeline with verification gates" width="100%" />
</div>

<details>
<summary><b>🗺️ Inspectable Workflow Graph (Mermaid) & Phase Diagram</b></summary>

```mermaid
flowchart LR
  subgraph P1["Phase 1: Gap & Draft (Steps 1–3)"]
    S1["1. finding-gap"] --> S2["2. idea-to-paper"]
    S2 --> S3["3. literature-review"]
  end
  subgraph P2["Phase 2: Code & Review (Steps 4–7)"]
    S4["4. paper-to-project-report"] --> S5["5. project-report-to-github"]
    S5 --> S6["6. peer-review"]
    S6 --> S7["7. manuscript-revision"]
  end
  subgraph P3["Phase 3: Figures & Audit (Steps 8–10)"]
    S8["8. nanobanana → Flow → figure-rebuild"] --> S9["9. audit-paper + research-auditor"]
    S9 --> S10["10. repair-paper"]
  end
  subgraph P4["Phase 4: Finish & Submit (Steps 11–14)"]
    S11["11. universal-manuscript-polish"] --> S12["12. text-humanizer + clean-user-facing-text"]
    S12 --> S13["13. reference-verify"]
    S13 --> S14["14. journal-cover-letter"]
  end
  S3 --> S4
  S7 --> S8
```

<p align="center">
  <img src="docs/images/paper-cycle.png" alt="The 14-step paper cycle: find the gap, draft, literature, project report, code repository, simulated review, revision, figures, deep audit, repair, polish, remove AI patterns, verify references, cover letter" width="900" />
</p>

</details>

### Four-Phase Summary

| Phase | Steps | Scope & Verification Gate |
|---|---|---|
| ![Phase 1](https://img.shields.io/badge/Phase%201-Gap%20%26%20Draft-22D3EE?style=flat-square) | **1 – 3** | Stress-test the research gap against published work, write the initial LaTeX draft inside that gap, and integrate checked literature (`source_ledger.csv`, `literature_review.md`). |
| ![Phase 2](https://img.shields.io/badge/Phase%202-Code%20%26%20Review-8B5CF6?style=flat-square) | **4 – 7** | Convert the paper into an engineering spec (`PROJECT_REPORT.md`), build a tested codebase, run a simulated 3-reviewer evaluation, and resolve every comment (`revision_audit.md`). |
| ![Phase 3](https://img.shields.io/badge/Phase%203-Figures%20%26%20Audit-F59E0B?style=flat-square) | **8 – 10** | Rebuild non-results diagrams as vector TikZ + PowerPoint twins, run dual writing/substance audits (`audit.md`, `MASTER_PAPER_ASSESSMENT.md`), and repair every `I-` and `R-` finding. |
| ![Phase 4](https://img.shields.io/badge/Phase%204-Finish%20%26%20Submit-10B981?style=flat-square) | **11 – 14** | Polish manuscript prose, strip AI-writing markers and invisible Unicode, verify every `.bib` entry against publisher/DOI registries, and compile a 1-page journal cover letter. |

### Step-by-Step Input & Output Matrix

| Step | Skill(s) | You Provide | Delivered Artifacts |
|:---:|---|---|---|
| **1** | [`finding-gap`](skills/finding-gap/SKILL.md) | Title and abstract, plus optional RQs, methods, or datasets | Stress-tested research gap, RQs, `gap_analysis.tex`/`.pdf`, `source_ledger.csv` |
| **2** | [`idea-to-paper`](skills/idea-to-paper/SKILL.md) | Idea brief and validated gap from Step 1 | Complete LaTeX project, TikZ diagrams, `references.bib`, PDF, `PAPER_REPORT.md` |
| **3** | [`literature-review`](skills/literature-review/SKILL.md) | Draft manuscript (and gap) | `literature_review.md` with search log and verified ledger; optional paper integration |
| **4** | [`paper-to-project-report`](skills/paper-to-project-report/SKILL.md) | Manuscript with integrated literature | `PROJECT_REPORT.md` (engineering specification, reproducibility audit, roadmap) |
| **5** | [`project-report-to-github`](skills/project-report-to-github/SKILL.md) | `PROJECT_REPORT.md` and paper `.tex` | Runnable, tested research code repository |
| **6** | [`peer-review`](skills/peer-review/SKILL.md) | Manuscript and code repository | Three simulated Q1 reviewer reports, area-chair meta-review, revision plan |
| **7** | [`manuscript-revision`](skills/manuscript-revision/SKILL.md) | Paper and review reports | Revised manuscript, requested experiments, `revision_audit.md` |
| **8** | [`nanobanana-prompt-generator`](skills/nanobanana-prompt-generator/SKILL.md) → Google Flow → [`figure-rebuild`](skills/figure-rebuild/SKILL.md) | Non-results TikZ diagrams in the manuscript | Vector TikZ figures with selectable text + editable one-slide PowerPoint twins |
| **9** | [`audit-paper`](skills/audit-paper/SKILL.md) + [`research-auditor`](skills/research-auditor/SKILL.md) | Revised paper and project folder | `audit.md` (`I-001`+ writing issues) and `MASTER_PAPER_ASSESSMENT.md` (`R-001`+ research findings) |
| **10** | [`repair-paper`](skills/repair-paper/SKILL.md) | Both Step 9 audit reports | Repaired manuscript + `REPAIR_REPORT.md` accounting for every ID |
| **11** | [`universal-manuscript-polish`](skills/universal-manuscript-polish/SKILL.md) | Repaired LaTeX or Word manuscript | Language-polished manuscript with verified edits (science unchanged) |
| **12** | [`text-humanizer`](skills/text-humanizer/SKILL.md) + [`clean-user-facing-text`](skills/clean-user-facing-text/SKILL.md) | Polished manuscript | Natural, specific prose free of inflated phrasing and suspicious invisible Unicode |
| **13** | [`reference-verify`](skills/reference-verify/SKILL.md) | Final `references.bib` | Field-by-field verification report and corrected, paste-ready BibTeX entries |
| **14** | [`journal-cover-letter`](skills/journal-cover-letter/SKILL.md) | Final manuscript and target journal name | Policy-compliant, script-checked 1-page `cover_letter.tex` and `cover_letter.pdf` |

*(In the table above, `→` denotes sequential hand-off and `+` denotes skills run together.)*

> [!TIP]
> **Partial-Cycle Entry:** You do not have to begin at Step 1. With an existing draft, enter at **Step 6** (`peer-review`) or **Step 9** (`audit-paper` + `research-auditor`). To verify only a bibliography, jump directly to **Step 13** (`reference-verify`). Ask [`research-workflow-map`](skills/research-workflow-map/SKILL.md) anytime to determine the right entry point or next step.

<a id="step-8-figures"></a>
### Step 8: Human-in-the-Loop Figure Generation

Step 8 is the only stage where you work briefly outside the assistant. [`nanobanana-prompt-generator`](skills/nanobanana-prompt-generator/SKILL.md) scans non-results TikZ diagrams (`scripts/find_tikz.py` excludes plot code) and writes prompts plus a `GUIDE.md`. You generate reference images in **Google Flow** (or Google Gemini), save them under the instructed filenames, and [`figure-rebuild`](skills/figure-rebuild/SKILL.md) reconstructs each diagram as clean LaTeX/TikZ with selectable text and a PowerPoint twin.

<p align="center">
  <img src="docs/images/figures-step.png" alt="Step 8: nanobanana-prompt-generator writes prompts, you generate images in Google Flow, figure-rebuild rebuilds them as vector figures" width="800" />
</p>

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="other-skills"></a>
## 🧰 Standalone & Specialized Skills (Outside the Cycle)

Ten skills sit outside the linear 14-step paper cycle and can be invoked independently whenever needed:

<p align="center">
  <img src="docs/images/other-purpose-skills.png" alt="The ten other-purpose skills" width="800" />
</p>

| Skill | When to Use It | Invocation & Notes |
|---|---|---|
| [`repo-forensic-audit`](skills/repo-forensic-audit/SKILL.md) | Audit any research repository (or right after Step 5) for reproducibility, hard-coded metrics, or disconnected evaluation pipelines | ![Auto](https://img.shields.io/badge/Auto%20%2F%20Slash-10B981?style=flat-square) |
| [`response-to-reviewer`](skills/response-to-reviewer/SKILL.md) | Draft or verify a point-by-point response letter to real journal or conference reviewer comments with script-checked page/line/number references | ![Auto](https://img.shields.io/badge/Auto%20%2F%20Slash-10B981?style=flat-square) |
| [`highlighted-pdf-from-reviews`](skills/highlighted-pdf-from-reviews/SKILL.md) | Produce a highlighted revised PDF tagged by reviewer-comment ID once edits and the response letter are complete | ![Auto](https://img.shields.io/badge/Auto%20%2F%20Slash-10B981?style=flat-square) Requires `latexmk` & Poppler |
| [`paper-to-pptx`](skills/paper-to-pptx/SKILL.md) | Turn a LaTeX paper or report into a 15-slide editable PowerPoint talk deck with rendered equations and a number-fidelity check | ![Adapt](https://img.shields.io/badge/Adapt-F59E0B?style=flat-square) Needs external `pptx` skill |
| [`paper-format-converter`](skills/paper-format-converter/SKILL.md) | Convert a manuscript to another journal's or conference's current official template and formatting rules | ![Manual](https://img.shields.io/badge/Manual%20Only-6366F1?style=flat-square) `disable-model-invocation` |
| [`readme-improvement`](skills/readme-improvement/SKILL.md) | Refactor a repository `README.md` to publication quality without altering technical meaning, with matching animated visuals in `docs/assets/` | ![Auto](https://img.shields.io/badge/Auto%20%2F%20Slash-10B981?style=flat-square) |
| [`math-audit`](skills/math-audit/SKILL.md) | Check every theorem, equation, reported number, code mapping, and citation in a paper, with one evidence-backed verdict each, without editing the paper | ![Manual](https://img.shields.io/badge/Manual%20Only-6366F1?style=flat-square) Writes only to `audit/` |
| [`math-fix`](skills/math-fix/SKILL.md) | Fix the issues `math-audit` recorded and every claim that depends on them | ![Manual](https://img.shields.io/badge/Manual%20Only-6366F1?style=flat-square) Commits to a new `math-fix/<date>` branch, never pushes |
| [`math-lean`](skills/math-lean/SKILL.md) | Prove the main or doubtful theorems of an audited paper in Lean 4 with Mathlib | ![Manual + Adapt](https://img.shields.io/badge/Manual%20%2B%20Adapt-F59E0B?style=flat-square) Needs Lean 4 |
| [`asd-ste100`](skills/asd-ste100/SKILL.md) | Build an interactive offline HTML explainer of a paper or codebase in ASD-STE100 Issue 9 Simplified Technical English | ![Manual + Adapt](https://img.shields.io/badge/Manual%20%2B%20Adapt-F59E0B?style=flat-square) Needs user's ASD PDF |

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="anatomy"></a>
## 🧩 Anatomy of a Skill

Every skill folder follows a uniform contract: **you supply** specified inputs, **the skill executes** a documented protocol backed by helper scripts, and **you receive** named output files plus explicit hand-off guidance (`Related skills`).

<p align="center">
  <img src="docs/images/skill-slide-example.png" alt="Example: finding-gap. You give a title and abstract, it maps the literature and stress-tests the gap, you get a gap analysis, a reference list, and a source ledger" width="800" />
</p>

Each folder in `skills/<name>/` contains a human- and agent-readable `SKILL.md` (YAML frontmatter + workflow instructions) alongside optional `scripts/`, `references/`, `templates/`, `assets/`, `examples/`, and `evals/` directories. Skills reference their own files via `${CLAUDE_SKILL_DIR}/...` (never hard-coded `~/.claude/skills/...` paths) and document fallback resolution for non-Claude agents.

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="installation"></a>
## ⚙️ Installation & Platform Setup

Choose one of three installation methods. All three distribute the exact same files from [`skills/`](skills/). See [docs/INSTALLATION.md](docs/INSTALLATION.md) for full details and [docs/PLATFORM_COMPATIBILITY.md](docs/PLATFORM_COMPATIBILITY.md) for per-skill compatibility status.

### Prerequisites

| Tool | Required For |
|---|---|
| **Node.js 18+** (`npx`) | Installing or managing skills via the Vercel Skills CLI |
| **Claude Code** | Installing as a native Claude Code plugin/marketplace |
| **Python 3.10+** | Running bundled verification, audit, and BibTeX scripts across skills |
| **LaTeX (`latexmk`, `pdflatex`) & Poppler** | Manuscript drafting, figure rebuilding, cover letters, and highlighted-PDF skills |
| **Optional Python/Node libraries** | `PyMuPDF`, `Pillow`, `python-pptx`, `PyYAML`, `bibtexparser`, `requests`, `pptxgenjs` (skill-specific; see [PLATFORM_COMPATIBILITY.md](docs/PLATFORM_COMPATIBILITY.md#runtime-dependencies)) |

<details open>
<summary><b>Option A — Vercel Skills CLI (Claude Code, Codex, Antigravity, Cursor & more)</b></summary>

Preview available skills without installing, then install globally or per project:

```bash
# 1. Inspect available skills in this repository
npx skills add aliakarma/academic-agent-skills --list

# 2. Install all 28 skills globally for Claude Code
npx skills add aliakarma/academic-agent-skills --skill '*' --agent claude-code --global --yes

# 3. Or install selected skills for Codex
npx skills add aliakarma/academic-agent-skills --skill literature-review --skill reference-verify --agent codex --global --yes

# 4. Or install into the current project only (omit --global)
npx skills add aliakarma/academic-agent-skills --skill '*' --agent codex --yes
```

- Change `--agent` to `claude-code`, `codex`, `antigravity`, `cursor`, `gemini-cli`, `github-copilot`, or `opencode` (or repeat `--agent` to target multiple assistants).
- **Windows symlink note:** If symlinks fail on Windows, append `--copy` or enable Windows Developer Mode.

> [!NOTE]
> **Antigravity & Cursor global installs:** Vercel Skills CLI treats both agents as universal and writes global installs only to `~/.agents/skills/`. Until you verify your agent reads `~/.agents/skills/`, prefer a project-local install (omit `--global`, which writes `.agents/skills/`) or copy folders manually as described in [docs/INSTALLATION.md](docs/INSTALLATION.md#antigravity-and-cursor-global-installs).

</details>

<details>
<summary><b>Option B — Native Claude Code Plugin & Marketplace</b></summary>

The repository root serves as both a Claude Code plugin (`.claude-plugin/plugin.json`) and marketplace (`.claude-plugin/marketplace.json`):

```bash
# Register marketplace and install user-wide
claude plugin marketplace add aliakarma/academic-agent-skills
claude plugin install academic-agent-skills@academic-agent-skills --scope user

# Or test locally from a clone without modifying settings
git clone https://github.com/aliakarma/academic-agent-skills.git
claude --plugin-dir ./academic-agent-skills
```

Plugin skills are namespaced as `/academic-agent-skills:<skill-name>` (e.g., `/academic-agent-skills:reference-verify`). Manual-only skills (`asd-ste100`, `math-audit`, `math-fix`, `math-lean`, `paper-format-converter`) are invoked explicitly via their slash command.

</details>

<details>
<summary><b>Option C — Manual Installation (Copy by Hand)</b></summary>

Clone the repository and copy the **entire** skill folder (including `scripts/`, `references/`, and `templates/`) into your assistant's skills directory:

```bash
git clone https://github.com/aliakarma/academic-agent-skills.git

# Linux / macOS examples
cp -r academic-agent-skills/skills/reference-verify ~/.claude/skills/   # Claude Code
cp -r academic-agent-skills/skills/reference-verify ~/.agents/skills/   # Codex
```

```powershell
# Windows PowerShell examples
Copy-Item -Recurse academic-agent-skills\skills\reference-verify "$env:USERPROFILE\.claude\skills\"
Copy-Item -Recurse academic-agent-skills\skills\reference-verify "$env:USERPROFILE\.agents\skills\"
```

</details>

<a id="sibling-dependencies"></a>
### Runtime & Sibling Skill Dependencies

Several workflow skills invoke helper scripts from sibling skills via `${CLAUDE_SKILL_DIR}/../<skill>/`. If you install selectively rather than all **28 skills**, install these co-dependencies together:

| Skill | Required Sibling / External Dependencies |
|---|---|
| `idea-to-paper` | `literature-review`, `universal-manuscript-polish` |
| `repair-paper` | `universal-manuscript-polish` (plus `audit.md` from `audit-paper`) |
| `manuscript-revision` | `response-to-reviewer`, `reference-verify`, `universal-manuscript-polish`, `text-humanizer` |
| `journal-cover-letter` | `text-humanizer` |
| `math-fix` | `math-audit`, `universal-manuscript-polish` |
| `math-lean` | `math-audit`, `math-fix` |
| `audit-paper` | `text-humanizer` *(optional, for pattern IDs)* |
| `paper-to-pptx` | External Anthropic `pptx` skill (`PPTX_SKILL_DIR`, not included in this repository) |

<a id="updating-uninstalling"></a>
### Updating & Uninstalling

<details>
<summary><b>🔄 Update and uninstall commands (Vercel CLI & Claude Code Plugin)</b></summary>

```bash
# Update
npx skills check                                                   # check for updates without installing
npx skills update --global --yes                                   # update Vercel Skills CLI installs
claude plugin marketplace update academic-agent-skills             # refresh Claude Code catalog
claude plugin update academic-agent-skills@academic-agent-skills   # update plugin (restart Claude Code)

# Uninstall
npx skills remove aliakarma/academic-agent-skills --global --yes   # removes only this collection's skills
claude plugin uninstall academic-agent-skills@academic-agent-skills
claude plugin marketplace remove academic-agent-skills
```

> [!WARNING]
> Do **not** run `npx skills remove --skill '*'` to uninstall this collection—it removes **every** installed skill on your machine, including skills from other repositories.

</details>

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="usage"></a>
## 🚀 Quick Start & Reproducible Examples

Open your AI assistant in your project folder and describe your research task in plain language, or invoke a skill explicitly by name (e.g., `/finding-gap` in Claude Code):

```text
Here is my paper idea: <title + abstract>. Find the research gap in this domain.
```

### Example Prompts & Expected Outputs

| What You Ask | Skill(s) Triggered | Delivered Output |
|---|---|---|
| *"Here is my title and abstract, write the paper."* | `research-workflow-map` → `finding-gap` | Enters the 14-step cycle at Step 1 and hands off step by step |
| *"Check every reference in `references.bib`."* | `reference-verify` | Field-by-field audit (wrong, disputed, retracted, duplicate, unfound) + corrected BibTeX ([Colab notebook](notebook/BibTeX_DOI_Verifier.ipynb) also available) |
| *"Do a literature review for `main.tex`, then cite the verified works."* | `literature-review` | `literature_review.md` with logged queries and source ledger, followed by requested paper integration |
| *"Rebuild this figure as TikZ with selectable text."* | `figure-rebuild` | Vector TikZ figure (`figures/<name>.tex`/`.pdf`) + editable 1-slide PowerPoint twin |
| *"Draft the response to reviewers."* (with review file + revised `.tex`) | `response-to-reviewer` | Point-by-point response letter with script-checked page, line, and number citations |
| *"Write a cover letter for submitting `main.tex` to IEEE Access."* | `journal-cover-letter` | Policy-checked 1-page `cover_letter.tex` and `cover_letter.pdf` |
| `/math-audit main.tex` | `math-audit` | `audit/ledger.csv` and `audit/REPORT.md` with one verdict per item, runnable checks, and the next step (`/math-fix` or `/math-lean`) |
| `/paper-format-converter IEEE Transactions on Smart Grid` | `paper-format-converter` | `[Venue] Format/` folder with official template, converted manuscript, and conversion report |

### Standalone BibTeX Verification (No Assistant Required)

[`reference-verify`](skills/reference-verify/SKILL.md) includes a standalone Python CLI ([`skills/reference-verify/scripts/verify_bib.py`](skills/reference-verify/scripts/verify_bib.py)) and a [Google Colab notebook](notebook/BibTeX_DOI_Verifier.ipynb) that audit `.bib` entries against CrossRef, DataCite, OpenAlex, Europe PMC, DBLP, OpenLibrary, arXiv, and publisher pages:

```bash
pip install bibtexparser requests
python skills/reference-verify/scripts/verify_bib.py references.bib
```

*(Report-only by default; pass `--apply` only when you want confirmed fixes written back with a `.orig.bak` backup.)*

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="catalog"></a>
## 📚 Full Skills Catalog

This collection contains **28 skills** across 8 categories. See [docs/SKILLS_CATALOG.md](docs/SKILLS_CATALOG.md) for category-grouped tables and invocation modes (`Automatic or by name` vs. `Manual only`).

<details>
<summary><b>📋 Show all 28 skills</b></summary>

<!-- catalog:start -->
| Skill | Description | Category |
|---|---|---|
| [`research-workflow-map`](skills/research-workflow-map/SKILL.md) | Routes work through the 14-step paper cycle, from a title and abstract to the cover letter, and the other-purpose skills: what each skill needs first and which runs next. | Workflow and Routing |
| [`finding-gap`](skills/finding-gap/SKILL.md) | Evidence-grounded research-gap discovery with logged searches and a verified source ledger. Stress-tests a proposed gap and drafts research questions, hypotheses, and methods. | Research Discovery and Literature |
| [`literature-review`](skills/literature-review/SKILL.md) | Read-only, evidence-based review of a manuscript's field written to literature_review.md: logged searches, a verified source ledger, gap validation against counterevidence, and a novelty assessment, checked by a bundled script. Edits the paper only on later request. | Research Discovery and Literature |
| [`idea-to-paper`](skills/idea-to-paper/SKILL.md) | Generates a complete LaTeX paper project (IEEE conference by default) from an idea, abstract, or brief, with TikZ figures, a verified references.bib, and unmeasured results marked as targets. | Manuscript Development |
| [`journal-cover-letter`](skills/journal-cover-letter/SKILL.md) | Writes a one-page submission cover letter for a named journal, grounded in the manuscript and the journal's current author instructions, compiled to LaTeX/PDF and checked by a bundled script. | Manuscript Development |
| [`paper-format-converter`](skills/paper-format-converter/SKILL.md) | Converts a manuscript to a named journal's or conference's current official template and guidelines, with a conversion report and a remaining-issues list. Manual only. | Manuscript Development |
| [`universal-manuscript-polish`](skills/universal-manuscript-polish/SKILL.md) | Staged, verified polishing of a LaTeX or Word manuscript for submission, resubmission, or camera-ready, with scan and edit-verification scripts. | Manuscript Development |
| [`audit-paper`](skills/audit-paper/SKILL.md) | Line-by-line forensic writing audit of a manuscript, written to audit.md without editing the paper, and checked by a bundled script. | Academic Writing Quality |
| [`clean-user-facing-text`](skills/clean-user-facing-text/SKILL.md) | Audits suspicious invisible Unicode and revises reader-facing prose while keeping facts, meaning, voice, code, citations, and quotations unchanged. | Academic Writing Quality |
| [`repair-paper`](skills/repair-paper/SKILL.md) | Revises a manuscript against audit.md and research-auditor's assessment so that every numbered issue and finding is repaired or accounted for. | Academic Writing Quality |
| [`text-humanizer`](skills/text-humanizer/SKILL.md) | Drafts, revises, and critiques academic and professional prose for clarity, specificity, and author voice. Also interprets AI-detection and similarity reports. | Academic Writing Quality |
| [`highlighted-pdf-from-reviews`](skills/highlighted-pdf-from-reviews/SKILL.md) | Builds a highlighted revised-manuscript PDF from a LaTeX paper and its response letter, with each change tagged by reviewer-comment ID and mapped to pages. | Peer Review and Revision |
| [`manuscript-revision`](skills/manuscript-revision/SKILL.md) | Revises a manuscript against every editor and reviewer comment, runs the experiments reviewers request, and writes a matching response letter, with a script that keeps the run going until each comment is addressed or its blocker is stated. | Peer Review and Revision |
| [`peer-review`](skills/peer-review/SKILL.md) | Simulates a three-reviewer Q1 journal peer review with an area-chair meta-review, for whole manuscripts or single sections. | Peer Review and Revision |
| [`response-to-reviewer`](skills/response-to-reviewer/SKILL.md) | Drafts, updates, or verifies a point-by-point response-to-reviewers letter, with scripts that check completeness, page and line references, and numbers. | Peer Review and Revision |
| [`math-audit`](skills/math-audit/SKILL.md) | Gives every theorem, equation, reported number, factual claim, and citation in a paper one evidence-backed verdict in audit/ledger.csv and audit/REPORT.md, checked by a bundled script. Never edits the paper. Manual only. | Research Quality Assurance |
| [`math-fix`](skills/math-fix/SKILL.md) | Fixes the issues that math-audit recorded, one commit per issue on its own branch, and corrects every claim that depends on them. Manual only. | Research Quality Assurance |
| [`math-lean`](skills/math-lean/SKILL.md) | Verifies in Lean 4 with Mathlib the theorems of an audited paper that need it, after a pilot you approve, and checks the verdicts against the actual Lean output by script. Manual only. | Research Quality Assurance |
| [`reference-verify`](skills/reference-verify/SKILL.md) | Checks one reference against publisher, DOI, Crossref, arXiv, or issuing-body sources and returns a corrected, paste-ready BibTeX entry. Triages a whole .bib file by script first, with a Colab notebook front end. | Research Quality Assurance |
| [`repo-forensic-audit`](skills/repo-forensic-audit/SKILL.md) | Forensic audit of a research code repository for reproducibility, hard-coded metrics, disconnected evaluation pipelines, and other fabrication fingerprints. | Research Quality Assurance |
| [`research-auditor`](skills/research-auditor/SKILL.md) | Independent pre-submission diagnosis of a research project: its real claims, the research gap checked against the literature, closest prior work, journal fit, and acceptance blockers. | Research Quality Assurance |
| [`asd-ste100`](skills/asd-ste100/SKILL.md) | Builds an interactive offline HTML explainer of a paper, method, or codebase, with visible text written to ASD-STE100 Issue 9 Simplified Technical English rules. Needs your own authorized copy of the specification, which is not included. Manual only. | Figures, Slides and Explainers |
| [`figure-rebuild`](skills/figure-rebuild/SKILL.md) | Rebuilds a raster or AI-generated research figure as LaTeX/TikZ with selectable text and a matched style, plus an editable one-slide PowerPoint twin, and audits the figure's claims against measured results. | Figures, Slides and Explainers |
| [`nanobanana-prompt-generator`](skills/nanobanana-prompt-generator/SKILL.md) | Writes a NanoBanana prompt for every TikZ diagram in a paper, never for results figures, and a step-by-step guide for making reference images in Google Gemini or Flow that figure-rebuild then turns into vector figures. | Figures, Slides and Explainers |
| [`paper-to-pptx`](skills/paper-to-pptx/SKILL.md) | Turns a LaTeX paper into an editable 15-slide PowerPoint talk deck that stays faithful to the paper, with rendered equations and a number-fidelity check. | Figures, Slides and Explainers |
| [`paper-to-project-report`](skills/paper-to-project-report/SKILL.md) | Converts a paper into an implementation-oriented PROJECT_REPORT.md (engineering spec, reproducibility audit, roadmap phases), checked by a bundled script. | Research Engineering and Repositories |
| [`project-report-to-github`](skills/project-report-to-github/SKILL.md) | Builds a runnable, tested, GitHub-ready research code repository from a PROJECT_REPORT.md and the paper's .tex, checked by a bundled script. | Research Engineering and Repositories |
| [`readme-improvement`](skills/readme-improvement/SKILL.md) | Refactors a repository README.md to publication quality without changing the project's technical meaning, and builds matching animated banners, dividers, and workflow visuals in docs/assets/. | Research Engineering and Repositories |
<!-- catalog:end -->

</details>

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="prerequisites-user"></a>
## 📦 User-Supplied Materials & External Tools

Certain skills rely on copyrighted standards, external skills, or external generation tools that are **not** bundled in this repository:

| Skill | What You Supply | Details |
|---|---|---|
| `asd-ste100` | Your own authorized copy of the **ASD-STE100 Issue 9** specification PDF | Not distributed due to copyright. Download from the official ASD website and supply via `ASD_STE100_PDF`, `--pdf`, or `skills/asd-ste100/references/` (see [skills/asd-ste100/REFERENCES.md](skills/asd-ste100/REFERENCES.md)). |
| `paper-to-pptx` | Anthropic's external `pptx` skill | Set `PPTX_SKILL_DIR` to your installed `pptx` skill folder. |
| `math-lean` | **Lean 4** with **Mathlib** (several gigabytes) | The skill asks before it installs anything. |
| `nanobanana-prompt-generator` | Access to **Google Flow** or **Google Gemini** | You generate the reference images outside the assistant before running `figure-rebuild`. |

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="architecture"></a>
## 🏗️ Repository Layout & Architecture

The repository root doubles as a Claude Code plugin/marketplace root and a Vercel Skills CLI source, ensuring zero duplication across assistants (see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)):

```text
academic-agent-skills/
├── skills/           Canonical source of all 28 skills (SKILL.md + scripts/, references/, templates/)
├── docs/             Installation, compatibility matrix, catalog, architecture, privacy audit, and visuals
│   ├── assets/       Animated SVG banners, dividers, and pipeline GIF
│   └── images/       Workflow and skill overview diagrams
├── scripts/          Repository tooling: validate_skills.py and generate_catalog.py
├── tests/            Pytest suite (covering structure, links, BibTeX verifier, and privacy rules)
├── notebook/         Google Colab & Jupyter front end (BibTeX_DOI_Verifier.ipynb)
├── .claude-plugin/   Claude Code plugin.json and marketplace.json manifests
└── .github/          CI validation workflow (validate.yml) and issue templates
```

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="development"></a>
## 🧪 Development, Validation & Testing

Every push and pull request runs two automated CI jobs defined in [`.github/workflows/validate.yml`](.github/workflows/validate.yml): Python validation + tests (Python 3.10 and 3.12) and Vercel Skills CLI discovery (Node 22).

To run the full validation suite locally:

```bash
pip install -r requirements-dev.txt
python scripts/validate_skills.py          # spec compliance, manifests, doc links, privacy rules
python scripts/generate_catalog.py --check # verifies README.md & docs/SKILLS_CATALOG.md are current
python -m pytest tests -v -rs              # runs the full automated test suite
```

Optional CLI checks when Node.js or Claude Code are installed:

```bash
claude plugin validate .
npx skills add . --list
```

| Check | What It Enforces | Source |
|---|---|---|
| `validate_skills.py` | Agent Skills frontmatter rules, `${CLAUDE_SKILL_DIR}` portability, relative links, privacy rules (personal paths, emails, undeclared binaries) | [scripts/validate_skills.py](scripts/validate_skills.py) |
| `generate_catalog.py --check` | Ensures `skills/`, `docs/SKILLS_CATALOG.md`, and the `README.md` catalog table stay synchronized | [scripts/generate_catalog.py](scripts/generate_catalog.py) |
| `pytest tests` | Validates structure, cross-skill routing links, `verify_bib.py` rules, `find_tikz.py`, `check_audit.py`, the self-tests of the bundled scripts, and release-file exclusions | [tests/](tests/) |

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="troubleshooting"></a>
## 🛠️ Troubleshooting & Glossary

| Symptom | Resolution |
|---|---|
| Skill installed, but the assistant does not detect it | Restart the assistant and verify `SKILL.md` sits directly inside the skill folder (e.g., `~/.agents/skills/reference-verify/SKILL.md`). |
| Symlink errors during Windows install | Rerun `npx skills add ... --copy` or enable Windows Developer Mode. |
| Global install reports `"Agents: not linked"` for Antigravity/Cursor | Expected behavior in Skills CLI 1.7.6 for universal agents; use a project install (omit `--global`) or see [docs/INSTALLATION.md](docs/INSTALLATION.md#antigravity-and-cursor-global-installs). |
| Script fails with `"No such file"` outside Claude Code | Resolve `${CLAUDE_SKILL_DIR}` to the folder containing that skill's `SKILL.md`. |
| Skills appear twice in Claude Code | You have both the plugin and a manual copy in `~/.claude/skills/`; keep only one. |
| `asd-ste100` exits with `"PDF not found"` | Supply your own authorized ASD-STE100 Issue 9 PDF via `ASD_STE100_PDF` or `skills/asd-ste100/references/` ([REFERENCES.md](skills/asd-ste100/REFERENCES.md)). |

<details>
<summary><b>📖 Research & Tooling Glossary</b></summary>

| Term | Meaning |
|---|---|
| **Assistant** (or agent) | An AI tool that reads and edits workspace files, such as Claude Code, Codex, Antigravity, or Cursor. |
| **Skill** | A folder containing `SKILL.md` instructions plus helper scripts/references loaded when a request matches. |
| **LaTeX** (`.tex`) | A scientific typesetting system widely used for journal and conference manuscripts. |
| **BibTeX** (`.bib`) | The structured bibliography database paired with a LaTeX manuscript. |
| **TikZ** | A LaTeX vector graphics language ensuring diagram labels remain selectable, searchable text. |

</details>

<img src="docs/assets/divider.svg" alt="" width="100%" />

<a id="contributing"></a>
## 🤝 Contributing, Security, License & Acknowledgments

- **Contributing:** New skills, bug fixes, and agent compatibility reports are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/PUBLIC_RELEASE_PRIVACY_AUDIT.md](docs/PUBLIC_RELEASE_PRIVACY_AUDIT.md) before opening a pull request.
- **Security & Privacy:** Skills execute with the permissions of the host assistant. Inspect `SKILL.md` and bundled scripts before installing—especially skills that use the network (`finding-gap`, `literature-review`, `reference-verify`, `research-auditor`, `math-audit`, `math-lean`, `paper-format-converter`). Report vulnerabilities privately via GitHub Security Advisories as described in [SECURITY.md](SECURITY.md).
- **License:** Released under the [MIT License](LICENSE) (since v1.1.0; v1.0.0 releases remain under CC BY 4.0). Third-party materials retain their respective licenses, and the ASD-STE100 specification is not included. See [docs/LICENSE_AND_ATTRIBUTION.md](docs/LICENSE_AND_ATTRIBUTION.md) for scope and attribution guidance.
- **Citation:** If these skills support your research, please cite the repository. GitHub's **"Cite this repository"** button (from [CITATION.cff](CITATION.cff)) gives APA and BibTeX; the BibTeX entry is:

  ```bibtex
  @software{akarma_academic_agent_skills,
    author  = {Akarma, Ali},
    title   = {Academic Agent Skills},
    version = {1.2.0},
    year    = {2026},
    license = {MIT},
    url     = {https://github.com/aliakarma/academic-agent-skills}
  }
  ```
- **Acknowledgments:** Built on the [Agent Skills specification](https://agentskills.io/specification), distributed via the [Vercel Skills CLI](https://github.com/vercel-labs/skills), and packaged for [Claude Code plugins](https://code.claude.com/docs/en/plugins).

<div align="center">
  <br />
  <img src="docs/assets/footer-banner.svg" alt="Academic Agent Skills — 28 research skills under the MIT License" width="100%" />
</div>
