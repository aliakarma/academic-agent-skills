# Deliverables (Section 6 of universal-manuscript-polish)

## 6. Deliverables

### 6.1 Audit file (`_polish/AUDIT.md`, end of Stage 1)

1. Configuration and dependency tree
2. Manuscript structure and logical flow, with chain disconnects
3. Global terminology map
4. Completed-work and speculative-language findings, by S1 category, with genuine future work and legitimate uncertainty listed separately
5. Tense findings
6. Language and grammar findings (sentence level and paragraph level)
7. American English findings
8. Terminology, hyphenation, and capitalization findings
9. Acronym findings
10. Numerical formatting findings
11. Global numerical consistency conflicts, with every location and value
12. Claim and evidence findings (overstatement, causal language, statistical language, generalization)
13. Reviewer-perception findings
14. Cover-up test sequence for each section, with gaps noted
15. Citation and reference findings
16. Cross-reference findings
17. Figure and table findings, including placement
18. Section-specific findings
19. TODO, placeholder, and missing-information findings
20. LaTeX structural findings and baseline compile result
21. Title assessment
22. Human review items
23. Prioritized editing order

Give file and line locations for every finding.

### 6.2 Editing report (end of Stage 2, only when the run mode stops there)

Estimated edit count, major categories corrected, every human review item, and a scientific preservation statement that claims only what you verified. Do not claim compilation or submission readiness.

### 6.3 Release checklist (Stage 3)

Verify each item individually and mark it PASS, FAIL, or NOT CHECKED.

**Language.** No meaningful spelling, grammar, or punctuation errors remain. No awkward or unnatural English remains. American English is consistent, with British spellings kept only where correct. Terminology, hyphenation, capitalization, and acronyms are consistent. Tense is appropriate. Completed work is not presented as incomplete. Genuine uncertainty remains qualified. Genuine future work remains future work. The punctuation policy is satisfied. Every section passes the cover-up test.

**Scientific reporting.** Numerical values are unchanged and consistent across the manuscript. Statistical wording is accurate. Claims stay within the evidence. Causal language is justified. Generalization, robustness, and deployment claims are scoped to what was evaluated.

**Citations and references.** Citations are grammatically integrated and clearly placed. References are internally consistent. No citation was added, fabricated, or improperly removed.

**Figures and tables.** Every figure and table exists, is numbered correctly, has a complete grammatical caption, matches its description and the reported values, has defined abbreviations, is cited before it appears, sits near its first citation where the format allows, and is discussed in the text.

**Cross-references.** Figures, tables, algorithms, sections, equations, and appendices are referenced correctly. No undefined reference remains.

**LaTeX.** Syntax is valid. Braces balance. Environments, labels, citations, and cross-references are valid. Figures, tables, algorithms, and TikZ compile correctly. Custom commands and two-column structure are intact. No editing-introduced error remains.

**Compilation.** The complete manuscript compiles. The log was inspected and compared with the baseline. Serious new warnings were addressed. The compiled PDF was inspected page by page. The page or word count is within the limit.

### 6.4 Final status

Assign exactly one:

- **READY**: compilation succeeded, no material issue remains, scientific content was preserved, all required editorial corrections were made, and every remaining warning is understood and non-material.
- **READY WITH HUMAN REVIEW ITEMS**: the manuscript compiles and is substantially publication-ready, but one or more scientifically ambiguous items need the author's judgment.
- **NOT READY**: compilation fails, material inconsistencies remain, scientific ambiguity prevents reliable editing, important figures, tables, or references are broken, the length exceeds the limit, or other material issues remain.

Do not assign READY because the prose looks polished.

### 6.5 Final report (`_polish/REPORT.md`, also shown in chat)

Use exactly these sections, concise and factual:

1. **Final status**: the classification and a brief reason.
2. **Estimated edit count**: an approximate number of meaningful edits, plus the files changed. Do not pretend to an exact count.
3. **Major categories corrected**: for example grammar, spelling, American English, tense, completed-work language, sentence restructuring, paragraph coherence and argument flow, academic style, reviewer-perception wording, terminology, hyphenation, capitalization, acronyms, numerical formatting, claim calibration, citation placement, reference consistency, cross-references, figure and table placement, punctuation, LaTeX repairs.
4. **Human review items**: for each marker, what the issue is, where it occurs (file and line), and why it cannot be resolved safely without the author.
5. **Scientific preservation verification**: state whether numerical values, experiments, equations, algorithms, datasets, experimental conditions, statistical results, scientific conclusions, and intended contributions were verified as preserved, citing the inventory diff. List every justified formatting-only change to a number or expression. State whether any external content was imported.
6. **Editorial verification status**: for each of American English, grammar and spelling, tense, completed-work language, terminology, hyphenation, capitalization, acronyms, numerical formatting, numerical consistency, claims and evidence, citation grammar, citation and reference integrity, cross-references, figures and tables, first-citation placement, cover-up test, appendix and supplement, LaTeX structure, compilation, log inspection, and PDF inspection, state whether it was actually completed. Never claim an item you did not perform.
7. **Compilation status**: success or failure, page count before and after, remaining errors, and remaining warnings sorted into the four log groups, with whether each is material.
8. **Remaining risks**: only real risks the author should inspect before submission. Do not pad the list.

Point to `_polish/AUDIT.md` for the full findings and `_polish/original/` for the untouched sources.
