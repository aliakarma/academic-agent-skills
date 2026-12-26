# The paper cycle

Fourteen steps take you from an idea to a submitted paper. You can start at any step and stop at any step. Each skill
tells you which one comes next. If you are not sure where to start, ask: *"I have a draft and no code. What should I do
next?"* The [`research-workflow-map`](../skills/research-workflow-map/SKILL.md) skill answers.

![The 14 steps of the paper cycle in four phases, with the skill for each step](images/paper-cycle.png)

## Where to start

| You have | Start at |
|---|---|
| An idea, or a title and abstract | Step 1 |
| A finished draft | Step 6 for a simulated review, or step 9 for a full audit |
| Real reviewer comments | Step 7 |
| A list of references to check | Step 13 |

## The steps

| Step | Skill(s) | You Provide | Delivered Artifacts |
|:---:|---|---|---|
| **1** | [`finding-gap`](../skills/finding-gap/SKILL.md) | Title and abstract, plus optional RQs, methods, or datasets | Stress-tested research gap, RQs, `gap_analysis.tex`/`.pdf`, `source_ledger.csv` |
| **2** | [`idea-to-paper`](../skills/idea-to-paper/SKILL.md) | Idea brief and validated gap from Step 1 | Complete LaTeX project, TikZ diagrams, `references.bib`, PDF, `PAPER_REPORT.md` |
| **3** | [`literature-review`](../skills/literature-review/SKILL.md) | Draft manuscript (and gap) | `literature_review.md` with search log and verified ledger; optional paper integration |
| **4** | [`paper-to-project-report`](../skills/paper-to-project-report/SKILL.md) | Manuscript with integrated literature | `PROJECT_REPORT.md` (engineering specification, reproducibility audit, roadmap) |
| **5** | [`project-report-to-github`](../skills/project-report-to-github/SKILL.md) | `PROJECT_REPORT.md` and paper `.tex` | Runnable, tested research code repository |
| **6** | [`peer-review`](../skills/peer-review/SKILL.md) | Manuscript and code repository | Three simulated Q1 reviewer reports, area-chair meta-review, revision plan |
| **7** | [`manuscript-revision`](../skills/manuscript-revision/SKILL.md) | Paper and review reports | Revised manuscript, requested experiments, `revision_audit.md` |
| **8** | [`nanobanana-prompt-generator`](../skills/nanobanana-prompt-generator/SKILL.md) → Google Flow → [`figure-rebuild`](../skills/figure-rebuild/SKILL.md) | Non-results TikZ diagrams in the manuscript | Vector TikZ figures with selectable text + editable one-slide PowerPoint twins |
| **9** | [`audit-paper`](../skills/audit-paper/SKILL.md) + [`research-auditor`](../skills/research-auditor/SKILL.md) | Revised paper and project folder | `audit.md` (`I-001`+ writing issues) and `MASTER_PAPER_ASSESSMENT.md` (`R-001`+ research findings) |
| **10** | [`repair-paper`](../skills/repair-paper/SKILL.md) | Both Step 9 audit reports | Repaired manuscript + `REPAIR_REPORT.md` accounting for every ID |
| **11** | [`universal-manuscript-polish`](../skills/universal-manuscript-polish/SKILL.md) | Repaired LaTeX or Word manuscript | Language-polished manuscript with verified edits (science unchanged) |
| **12** | [`text-humanizer`](../skills/text-humanizer/SKILL.md) + [`clean-user-facing-text`](../skills/clean-user-facing-text/SKILL.md) | Polished manuscript | Clear, specific prose without stock phrases or hidden characters |
| **13** | [`reference-verify`](../skills/reference-verify/SKILL.md) | Final `references.bib` | Field-by-field verification report and corrected, paste-ready BibTeX entries |
| **14** | [`journal-cover-letter`](../skills/journal-cover-letter/SKILL.md) | Final manuscript and target journal name | Policy-compliant, script-checked 1-page `cover_letter.tex` and `cover_letter.pdf` |

`→` means one after the other. `+` means together.

## Step 8 needs you

This is the only step you do partly outside the assistant:

1. `nanobanana-prompt-generator` writes a prompt for each TikZ diagram, and a `GUIDE.md`. It skips results plots.
2. You make the images in Google Flow or Google Gemini and save them under the names in the guide.
3. `figure-rebuild` turns each image into a LaTeX figure with selectable text, plus an editable PowerPoint copy.

![Step 8: the first skill writes prompts, you make the images, and figure-rebuild turns them into vector figures](images/figures-step.png)

## Ten skills for other jobs

You can use these at any time. The [skills catalog](SKILLS_CATALOG.md) says what to type for each one.

![The ten skills outside the paper cycle](images/other-purpose-skills.png)

## The steps as a graph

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
