# Skills Audit

Audit of the skill collection prepared for release 1.0.0, dated 2026-11-07. It records what was checked, what was
changed to make the skills portable and publishable, and what is still open. The metadata checks were refreshed for release 1.3.0 on 2026-12-26.

Method: a full file inventory, YAML parsing of every `SKILL.md`, a reading of each `SKILL.md` and of the reference
files relevant to each finding, pattern scans of every public file (paths, secrets, personal data, tool names,
imports, risky calls), `scripts/validate_skills.py`, `claude plugin validate`, and discovery and install tests with
the Vercel Skills CLI. The specifications were checked against their official pages on the same date:
[Agent Skills](https://agentskills.io/specification), [Vercel Skills CLI](https://github.com/vercel-labs/skills),
and [Claude Code plugins](https://code.claude.com/docs/en/plugins).

Depth: every `SKILL.md` frontmatter was parsed and every body was scanned. Long reference prompts (for example
`audit-paper/references/prompt.md`, 40 KB) were scanned for the patterns above, not proofread line by line.

## 1. Inventory

The [skills catalog](SKILLS_CATALOG.md) lists every skill, its purpose, and its requirements. It is generated from
`skills/`, so it is always current. Generated cache folders (`__pycache__`, `.mypy_cache`, `.ruff_cache`) are excluded by
`.gitignore`.

## 2. Original structure

All skills first sat directly in the repository root (`<skill>/SKILL.md`). There was no README, license, manifest,
test, or CI file. Each skill folder followed the Agent Skills layout (`SKILL.md` plus `scripts/`, `references/`,
`templates/`, `assets/`, `examples/`, `evals/`, `tests/`).

## 3. Metadata validation

| Skill | Finding | Rule | Status |
|---|---|---|---|
| literature-review | `name: Literature-Review` was not lowercase and did not match the folder | name format, name = folder | Fixed |
| figure-rebuild | Description was 1,248 characters | description at most 1,024 | Fixed. Trigger list moved to the body |
| 10 skills | Hard-coded `~/.claude/skills/...` paths | repository portability rule | Fixed (Section 4) |
| asd-ste100, idea-to-paper, journal-cover-letter, math-audit, math-fix, math-lean, paper-format-converter | Claude Code fields `argument-hint`, `disable-model-invocation`, `user-invocable` | `skills-ref` rejects unexpected fields | Kept on purpose. Reported as warnings |

Other checks passed: every skill folder has a `SKILL.md`, all frontmatter parses as YAML, all 28 names are unique and
match their folders, every description is between 40 and 1,024 characters, no `SKILL.md` exceeds 500 lines, no file
or folder is empty, and every resource that a `SKILL.md` names exists.

## 4. Portability findings

1. **Hard-coded install paths (fixed).** Ten skills called their scripts through `~/.claude/skills/<name>/scripts/`,
   which is wrong for a plugin install, for Codex, and for every project install. They now use
   `${CLAUDE_SKILL_DIR}/scripts/` and say how other agents should read it.
2. **Wrong-case sibling path (fixed).** `idea-to-paper` pointed at `Literature-Review/scripts`. The folder is
   `literature-review`.
3. **Cross-skill dependencies.** `idea-to-paper` needs `literature-review` and `universal-manuscript-polish`.
   `repair-paper` needs `universal-manuscript-polish`. `math-fix` needs `math-audit` and
   `universal-manuscript-polish`. `math-lean` needs `math-audit` and `math-fix`.
   `audit-paper` optionally reads `text-humanizer`. Documented in
   INSTALLATION.md.
4. **External skill dependency.** `paper-to-pptx` requires Anthropic's `pptx` skill (`PPTX_SKILL_DIR`), which is not
   part of this repository.
5. **Claude connector tools.** `finding-gap` prefers the Consensus and Scholar Gateway MCP connectors and falls back
   to web search.
6. **Windows-only step.** `paper-to-pptx` exports PDF through PowerPoint (`export_pdf.ps1`). It needs adaptation on
   macOS and Linux.
7. **Claude-only substitutions.** `$ARGUMENTS` in asd-ste100, idea-to-paper, journal-cover-letter, math-audit, math-fix, math-lean, and
   paper-format-converter.
8. **User-supplied standard.** `asd-ste100` reads the ASD-STE100 specification from a copy the user supplies (a
   path in the skill folder, `ASD_STE100_PDF`, or `--pdf`). See [skills/asd-ste100/REFERENCES.md](../skills/asd-ste100/REFERENCES.md).
9. **Style defaults (fixed).** Several skills applied one author's punctuation rules (no em dashes, no semicolons)
   to every user. They now apply such rules only when the user supplies them. `universal-manuscript-polish` defaults
   to the STANDARD punctuation policy. The `paper-to-project-report` and `project-report-to-github` checkers run the
   punctuation check only with `--style`. `idea-to-paper`'s checker still reports em dashes and semicolons in
   generated papers (E14, E15) as its own house style.
10. **Line endings (fixed).** `.gitattributes` stores every text file with LF.

Per-agent status is in [PLATFORM_COMPATIBILITY.md](PLATFORM_COMPATIBILITY.md).

## 5. Overlapping triggers

| Request | Skills | Status |
|---|---|---|
| "audit my paper" | audit-paper, research-auditor | Fixed. `audit-paper` covers the writing, `research-auditor` the research substance (claims, gap, prior work, journal fit). Each description names the other as the alternative, and neither lists the bare phrase as its own trigger |
| "check my paper's math", "fix the audit issues" | math-audit, math-fix, audit-paper, repair-paper | Separated. The math skills are manual only and work in `audit/`. `audit-paper` and `repair-paper` cover the writing and use `audit.md` |
| Rebuttal or reviewer response letter | peer-review, response-to-reviewer | Fixed. `response-to-reviewer` writes every letter. `peer-review` only analyses the comments and hands the letter over |
| Reviewer-driven revision | manuscript-revision, response-to-reviewer | Separated. `manuscript-revision` edits the paper and calls `response-to-reviewer` for the letter. `response-to-reviewer` never edits the manuscript |
| Research gap analysis, gap matrix | finding-gap, literature-review | Fixed. `finding-gap` works before a draft exists, `literature-review` tests the claims of a drafted manuscript |
| Prose humanizing | text-humanizer, clean-user-facing-text | Fixed. `text-humanizer` drafts and revises, `clean-user-facing-text` is the final pass on settled text and hidden Unicode |

**Skills named but not included.** Descriptions route to `bibtex-validator`, `humanize-latex`, `MDPI-Format`,
and `anthropic-skills:pptx`, which are not in this repository. Only `paper-to-pptx` depends on one.
The others are "use X instead" hints.

## 6. Changes made to skill content

None of these changes alters what a skill does, except where the Reason column says so.

| File | Change | Reason |
|---|---|---|
| all skill folders | Moved from the root to `skills/<name>/` | Canonical layout for both installers |
| literature-review/SKILL.md | `name: Literature-Review` → `literature-review` | Spec name rule |
| figure-rebuild/SKILL.md | Description shortened. The full trigger list moved, unchanged, to a `## Trigger phrases` section | Spec 1,024-character limit |
| ten SKILL.md files and one reference file | `~/.claude/skills/...` → `${CLAUDE_SKILL_DIR}/...`, plus a short "Paths" note | Portability |
| asd-ste100/SKILL.md, scripts/ste_tool.py, new REFERENCES.md | The specification is user-supplied, with a configurable location (`ASD_STE100_PDF`, `--pdf`). The optional reference guide has fallbacks. The example names in the text and the self-test are neutral | Licensing, portability |
| finding-gap/SKILL.md, references/search-protocol.md | A fixed personal portfolio URL → "the portfolio or profile URL they give you" | Correctness: the skill fetched one person's site for every user |
| response-to-reviewer, text-humanizer | Personal file paths → placeholders | Privacy |
| audit-paper, paper-to-project-report, project-report-to-github, reference-verify, repair-paper, response-to-reviewer, universal-manuscript-polish | One author's punctuation rules → rules the user supplies, STANDARD by default. The two report checkers gained `--style` | Not imposing one person's style |
| audit-paper, research-auditor descriptions | Triggers separated (Section 5) | Fewer accidental double activations |
| highlighted-pdf-from-reviews/examples | The worked example from a real manuscript was replaced by `example_build.py` and a synthetic `examples/demo/` project | Privacy (see [PUBLIC_RELEASE_PRIVACY_AUDIT.md](PUBLIC_RELEASE_PRIVACY_AUDIT.md)) |
| paper-to-project-report/evals, project-report-to-github/evals | Private project names → Evaluation Case A to D | Privacy |
| clean-user-facing-text/scripts/common.py | Docstring names its own skill | Stale reference |
| repo-forensic-audit, finding-gap | Output paths under `/mnt/user-data/` → the user's working folder | Those folders exist in one hosted environment only |
| figure-rebuild, highlighted-pdf-from-reviews, finding-gap, text-humanizer, response-to-reviewer, universal-manuscript-polish | `python scripts/...` → `python "${CLAUDE_SKILL_DIR}/scripts/..."`, plus the "Paths" note | The short form works only from the skill's own folder |
| universal-manuscript-polish | Standards S1 to S21 and the report templates moved, unchanged, to `references/` | Less text loaded on every run |
| clean-user-facing-text | Detector and watermark guidance removed. The scorer is described as a wording check | The skill is for clean, readable text, not for hiding AI use |
| all SKILL.md files | `compatibility` field added | Users see what a skill needs. The catalog is generated from it |

## 7. Security, privacy, and licensing

| Finding | Location | Status |
|---|---|---|
| Secret scan (API keys, tokens, private keys, passwords) | all public files | None found. One pattern hit in `text-humanizer/references/bibliography.md` is a URL slug, not a credential |
| ASD-STE100 specification and a reference guide made from it | `skills/asd-ste100/references/` | Not distributed. Both paths are in `.gitignore`. Users supply an authorized copy |
| Skill adapted from an MIT-licensed project, with pattern lists from two more, without the upstream notices | `skills/clean-user-facing-text/` | Fixed. Notices in its `THIRD_PARTY_NOTICES.md`, credited in LICENSE_AND_ATTRIBUTION.md |
| `-ExecutionPolicy Bypass` in a usage line | `paper-to-pptx` | Documented. It runs the bundled script only |
| No `shell=True`, `os.system`, `eval`, `exec`, or unpickling in any bundled script | all scripts | None |
| Downloaded archives are extracted only through `scripts/safe_extract.py` | paper-format-converter | Good practice |
| Project license | root | MIT in [LICENSE](../LICENSE) (CC BY 4.0 until release 1.0.0) |

## 8. Recommendations

1. Decide whether to drop the Claude Code fields from the seven affected skills for strict `skills-ref` compliance,
   accepting that the manual-only skills would then trigger automatically in Claude Code.
2. Run each skill once end to end in every supported assistant, and record the results in PLATFORM_COMPATIBILITY.md.
   Only `math-audit` has been run so far, in Claude Code.
