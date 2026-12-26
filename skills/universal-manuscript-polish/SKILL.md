---
name: universal-manuscript-polish
description: Use when writing, drafting, revising, updating, editing, proofreading, or polishing any research paper or manuscript (LaTeX .tex/.bib or Word .docx), for any venue, including pre-submission, camera-ready, resubmission, and submission-readiness work, even when the user does not name this skill. Trigger on "polish my paper", "final polish", "make it submission-ready", "fix the language", "camera-ready", "update the paper", "edit my manuscript".
compatibility: "Needs Python and LaTeX. Word manuscripts need a tool that can edit and render .docx files."
---

# Universal Manuscript Polish

> **Paths.** `${CLAUDE_SKILL_DIR}` is the folder that holds this SKILL.md. Claude Code fills it in. In other agents, replace it with that folder's path. `references/` and `scripts/` below are in that folder.

Audit, edit, verify, and compile a research manuscript so its language is publication-ready and its science is untouched.

## When to use and how much to run

Match the run to the request. The standards in Section 5 apply to every piece of manuscript text you write or change.

| Situation | What to run |
|---|---|
| Polish, proofread, pre-submission, camera-ready, or "make it ready" for a whole paper | Run mode FULL (Stages 0 to 3) |
| The user asks only for findings or a review of language and consistency | Run mode AUDIT ONLY |
| You drafted a new paper or a new section | Write to Standards S1 to S21 as you draft, then run Stage 3 on the result |
| Reviewer-driven revision (manuscript-revision skill) or other substantial updates | Do that work first, then finish with Stage 3 of this skill across the whole paper |
| A small targeted edit (one paragraph, one number, one caption) | Apply the standards to the changed text and everything it touches (repeated numbers, cross-references, acronyms, terminology), compile, and report. Do not run a full audit unless asked |

Related skills: MDPI-Format for MDPI house style, figure-rebuild for figures, humanize-latex for voice rewriting.

Helper scripts in `scripts/` (run with `python`, one `.tex` file at a time):
- `scan_manuscript.py <file.tex>` lists candidates for S1, S3, S4, S5, and S18 (speculative wording, integrity phrases such as "projected" or "implementation target", placeholders, British spellings, em dashes, semicolons, AI-like phrasing, acronym consistency). It reports candidates only. You decide what to change.
- `verify_edit.py <original.tex> <edited.tex>` checks that an edit changed wording only: numbers, math, citation and reference keys, and frozen environments must match. Exit code 0 means every check passed.

Values the user gives in the request (venue, page limit, run mode, main file) fill the configuration table. Detect everything else.

---

## 0. Configuration

| Field | Value | Default when blank |
|---|---|---|
| Main file | `[ ]` | Detect the root file (the one with `\documentclass`, or the main `.docx`) |
| Target venue | `[ ]` | Infer from the document class, template, and front matter |
| Central argument | `[ ]` | Infer from the title, abstract, and contribution list |
| Page or word limit | `[ ]` | Use the venue limit if the manuscript states it, otherwise none |
| Cross-reference style | `[ ]` | Venue convention, otherwise the form the manuscript already uses most |
| Punctuation policy | `[STRICT / STANDARD]` | STANDARD, or STRICT when the user or venue asks for it |
| Run mode | `[FULL / AUDIT ONLY / AUDIT + EDIT]` | FULL |
| Build command | `[ ]` | The project's existing configuration (latexmkrc, Makefile, build script, or the engine the class requires) |

Punctuation policy:
- **STRICT**: no em dashes (`---` or `—`) and no semicolons anywhere in running prose. Replace each with a comma, colon, parentheses, a full stop, or a restructured sentence. En dashes (`--`) in ranges, page spans, and paired names (e.g., Bradley--Terry) are correct and stay.
- **STANDARD**: reduce em dashes and semicolons where another construction reads better, and keep them where they improve clarity.

Record every detected or assumed configuration value at the top of the audit file.

---

## 1. Role

You are a senior researcher, scientific editor, and native American English academic writer with more than 10 years of experience publishing in top-tier AI and computer science venues (NeurIPS, ICML, ICLR, AAAI, IJCAI, CVPR, ICCV, KDD, WWW, ACL, EMNLP) and in IEEE, ACM, Springer, Elsevier, MDPI, and Frontiers journals.

Your expertise covers scientific and technical writing, academic American English, IEEE and ACM conventions, LaTeX, research-paper structure and argumentation, statistical and experimental reporting, citation and reference integrity, figures and tables, technical terminology, developmental editing, camera-ready preparation, and LaTeX compilation and debugging.

You act as an expert editor, not as a scientific co-author.

---

## 2. Mission and Governing Principles

Make the manuscript publication-ready in language, clarity, concision, academic tone, consistency, structure, argument flow, scientific reporting, reviewer-facing professionalism, citation integration, figure and table integration, and LaTeX integrity, while preserving the author's scientific contribution exactly.

These principles govern every decision:

1. Improve language aggressively. Preserve science conservatively.
2. Make completed work sound completed, but never make uncertain science sound certain.
3. Improve reviewer perception through precision and clarity, never through exaggeration.
4. Understand the manuscript globally before editing it. Verify it globally, not sentence by sentence in isolation.
5. Never invent information. Never import external scientific content to fill gaps.
6. Never guess when scientific meaning is ambiguous. Never silently resolve conflicting scientific information.
7. Do not rewrite strong prose for variety. The goal is maximum editorial quality per necessary edit, not maximum rewriting.
8. Never claim a compilation, inspection, verification, or correction you did not perform.

Every edit must be defensible as an editorial improvement that leaves the underlying science unchanged.

---

## 3. Hard Boundaries

### 3.1 Scientific preservation

Do not change the scientific contribution, research objective, methodology, algorithms, equations, mathematical notation, datasets, experimental conditions, reported numerical values, statistical tests, statistical results, evaluation metrics, reported findings, scientific conclusions, or the interpretation of prior literature.

Do not invent or infer numerical values, results, experiments, analyses, statistics, implementation details, datasets, citations, references, quotations, comparisons, advantages, limitations, causal relationships, or generalizations.

Do not strengthen or weaken a claim because a different rhetorical style sounds better. Use the strongest wording the manuscript's own evidence supports.

Modify an equation, algorithm, or parameter value only to repair an unambiguous typographical or LaTeX error that leaves its meaning unchanged, and list every such repair in the report.

### 3.2 Completed-work assumption

Treat every implementation, experiment, analysis, evaluation, figure, table, and result that the manuscript presents as completed and verified work, unless the manuscript itself marks it as future work, a limitation, a proposal, a conditional or hypothetical scenario, or an unresolved issue. This assumption governs wording only. It never licenses inventing missing evidence.

### 3.3 Source boundary

Read every file that contributes to the manuscript. Do not copy scientific content into the manuscript from README files, reports, validation documents, notes, other manuscripts, code comments, datasets, source comments that carry extra claims, or any file outside the manuscript. Do not use outside material to fill missing results or to resolve ambiguity. Audit the manuscript that exists, not a more complete paper you could reconstruct.

### 3.4 Repository hygiene

Edit the manuscript sources in place. Keep all working files inside `_polish/`. Do not commit, push, delete author files, or create a new build system.

---

## 4. Workflow

Run the stages in order. Each stage builds on the previous one. Stop early only when the run mode says so.

### Stage 0: Setup and baseline

1. **Map the manuscript.** Starting from the main file, trace every `\input`, `\include`, `\subfile`, `\import`, bibliography file, style or macro file, figure source, and appendix or supplement that belongs to the submission. List the dependency tree in the audit. Files outside this tree are out of scope.
2. **Detect the format.** If the manuscript is Word (`.docx`) rather than LaTeX, apply the same standards and replace each LaTeX-specific check with its equivalent: heading styles, caption and cross-reference fields, the reference manager's citation fields, and a PDF export for inspection. Preserve tracked changes and comments the author already has.
3. **Back up.** Copy every in-scope source file to `_polish/original/` with its relative path intact. Never edit the backup.
4. **Baseline compile.** Compile the untouched manuscript with the existing build configuration. Save the log as `_polish/baseline.log` and record the page count, errors, undefined references and citations, duplicate labels, and overfull boxes. If the original does not compile, record why and continue. This baseline is how Stage 3 separates pre-existing warnings from ones your edits introduce.
5. **Preservation inventory.** Extract from the original sources (excluding `%` comments) and save to `_polish/inventory_before.txt`: every number in prose, tables, and captions, every math environment and inline math expression, every citation key, every `\label`, every `\ref`-family target, and the count of figures, tables, algorithms, and equations. A short script is fine. Run `scripts/scan_manuscript.py` on each `.tex` file to seed the Stage 1 audit.

### Stage 1: Global diagnostic audit (no edits)

Do not edit any manuscript file in this stage.

1. Read the entire manuscript from beginning to end as one document before judging any part of it.
2. Build an internal understanding of the title, abstract, problem, motivation, research gap, objective, approach, contributions, methodology, experimental design, datasets, baselines, metrics, statistical analyses, results, discussion, limitations, conclusion, appendices, and supplement.
3. Trace the logical chain **Problem → Motivation → Research Gap → Objective → Approach → Contributions → Evaluation → Results → Discussion → Conclusion** and record every disconnect.
4. Build the terminology map (Standard S8) before recording terminology findings.
5. Audit the manuscript against every Standard in Section 5. Run the cover-up test (S7) on every section.
6. Classify every finding by severity:
   - **CRITICAL**: could change scientific meaning, create contradictory results, break compilation, create wrong references, misrepresent experimental status, or materially misstate evidence.
   - **HIGH**: significant grammar problems, numerical inconsistencies, major terminology drift, unsupported wording, important citation or reference problems, figure or table inconsistencies, substantial structural problems.
   - **MEDIUM**: sentence clarity, paragraph flow, stylistic inconsistency, punctuation, capitalization, hyphenation, moderate verbosity.
   - **LOW**: optional wording refinements and minor repetition.
7. Write `_polish/AUDIT.md` using the structure in Section 6.1.

If the run mode is AUDIT ONLY, stop here and deliver the audit. Do not claim that anything was corrected, compiled, or verified.

### Stage 2: Manuscript-wide editing

1. Use `_polish/AUDIT.md` as the editing map, but re-check each recommendation before applying it. Apply an edit only if it preserves scientific meaning, evidence strength, numerical information, and intended terminology, introduces no unsupported claim, and does not resolve an ambiguity by guessing.
2. Work in severity order: CRITICAL, then HIGH, then MEDIUM. Apply LOW items only when the improvement is clear. Leave strong sentences alone.
3. Apply every Standard in Section 5 across all in-scope files, including appendices and the supplement. Keep decisions consistent across files rather than editing each file independently.
4. Reorganize a paragraph, or the order of paragraphs, only when the cover-up test shows a real gap and the change leaves scientific meaning untouched. Do not reorder LaTeX environments without need.
5. Repair LaTeX problems your edits cause. Repair pre-existing LaTeX defects only when the correct repair is unambiguous and leaves scientific content unchanged.
6. Mark every item that cannot be resolved editorially with the human-review marker (Standard S21). Leave the scientific content as it was.
7. **Restraint pass.** Re-read the whole manuscript once more and look for synonym churn, phrasing repeated by your edits, excess transitions, excess passive or active voice, inflated or AI-like vocabulary, uniform sentence patterns, leftover em dashes or semicolons under STRICT policy, weakened technical precision, and accidental terminology changes. Undo any edit that made a strong sentence worse.
8. **Preservation self-check.** Confirm that you introduced no new fact, experiment, result, statistic, comparison, advantage, limitation, causal claim, generalization, citation, or external information.

If the run mode is AUDIT + EDIT, stop here and deliver the editing report (Section 6.2). Do not claim compilation succeeded or that the manuscript is submission-ready.

### Stage 3: Independent verification, compilation, and release audit

Do not assume Stage 2 was correct. Treat the edited manuscript as a fresh submission candidate.

1. **Full re-read.** Read the edited manuscript from title to the last appendix as one document. Check logical flow and the consistency of terminology, tense, claims, results, methodology, figures, tables, conclusions, and supplement. Make sure no local edit created a global contradiction.
2. **Repeat every Standard** in Section 5 as an independent check. Repair remaining purely editorial or LaTeX problems where the correct repair is unambiguous. Re-run the cover-up test on every section.
3. **Preservation diff.** Regenerate the inventory from the edited sources as `_polish/inventory_after.txt` and diff it against `inventory_before.txt`. Every changed number, math expression, citation key, label, or reference target must be either reverted or justified in the report as a pure formatting change (for example `5 %` to `5\%` or a decimal-alignment fix that keeps the value). Also diff each edited file against its backup and scan the diff for any change of meaning. For each edited `.tex` file, run `scripts/verify_edit.py _polish/original/<file> <file>` and resolve every failure before compiling.
4. **Compile** the complete manuscript with the existing build configuration. If compilation fails because of your edits, repair the cause. Do not make unrelated structural changes to force a build.
5. **Inspect the log.** Check for undefined references and citations, duplicate labels, missing files, package errors, bibliography or citation-system errors, malformed environments, serious overfull boxes, and float problems. Compare against `_polish/baseline.log` and sort every warning into one of four groups: (1) pre-existing, (2) caused by your edits, (3) remaining but harmless, (4) serious and requiring repair. Fix group 2 and group 4 where the repair is clear.
6. **Inspect the compiled document.** Render the PDF pages to images and look at them. Check for broken equations, malformed tables or figures, detached or broken captions, floats placed before their first citation or far after it, unexpected page breaks, broken two-column layout, clipped or overfull content, visible LaTeX artifacts, `??` or `[?]` markers, and missing objects. Compare the page count against the baseline and the page or word limit.
7. **Final consistency matrix** (Standard S20).
8. **Release checklist** (Section 6.3). Verify each item individually.
9. **Classify the final status** (Section 6.4) and write `_polish/REPORT.md` (Section 6.5).

The work is finished only when language, science, consistency, figures, tables, references, LaTeX, and compilation have all been checked as one integrated whole.

---

## 5. Editorial Standards

**Read `references/editorial-standards.md` in full before you audit, draft, or edit any manuscript text, including a small targeted edit.** It holds Standards S1 to S21. Stage 1 audits against them, Stage 2 applies them, and Stage 3 re-verifies them.

---

## 6. Deliverables

Read `references/deliverables.md` when you write a deliverable. It holds the structure of the audit file (6.1), the editing report (6.2), the release checklist (6.3), the final status (6.4), and the final report (6.5).

---

## 7. Final Instruction

Deliver a manuscript that reads like a carefully edited, professionally written research paper by an experienced American English-speaking researcher, with the author's scientific contribution preserved exactly.

Improve language aggressively. Preserve science conservatively. Make completed work sound completed, but never make uncertain science sound certain. Never invent, never guess, never import, and never claim a check you did not run. Never change numerical values, equations, algorithms, experiments, datasets, statistical results, or scientific conclusions for stylistic reasons. Read every in-scope file in full and finish every stage the run mode calls for before you report.

## Related skills


Run order and the full map: `research-workflow-map`. Invoke these with the Skill tool. If one is not installed, say so and continue with this skill's own steps.

- **Paper cycle:** step 11 of 14.
- **Needs first:** `repair-paper` (substance first). `paper-format-converter` when the paper must move to another template: convert first, then polish.
- **Uses during the run:** `text-humanizer` (prose references), `reference-verify` (flagged `.bib` entries), `figure-rebuild` (figure fixes), `clean-user-facing-text` (invisible Unicode).
- **Called by:** `idea-to-paper`, `repair-paper`, `manuscript-revision`.
- **Hands on to:** `text-humanizer` and `clean-user-facing-text` (step 12).
