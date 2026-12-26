---
name: math-fix
description: Fixes the issues that math-audit recorded in audit/REPORT.md and audit/ledger.csv, together with every claim that depends on them. Use after math-audit, not for the writing issues in audit.md (repair-paper). Manual only. Run /math-fix [which issues].
argument-hint: "[extra instructions, e.g. which issues to fix]"
disable-model-invocation: true
compatibility: "Needs Python, LaTeX, and the math-audit and universal-manuscript-polish skills. Uses Git when the project has it."
---

# Math Fix

> **Paths.** `${CLAUDE_SKILL_DIR}` is the folder that holds this SKILL.md. Claude Code fills it in. In other agents, replace it with that folder's path. `${CLAUDE_SKILL_DIR}/../<skill>` is a sibling skill from the same collection, so install that skill too.

Fix the issues in `audit/REPORT.md` and `audit/ledger.csv`, and correct every claim that depends on them. A weaker claim that is true is better than a strong one that is not.

**Extra instructions (may be empty):** $ARGUMENTS

## Setup

1. Check the audit files:

   ```bash
   python -I "${CLAUDE_SKILL_DIR}/../math-audit/scripts/check_math_audit.py" audit
   ```

   It must end with "0 problems". If a file is missing, the header is different, or rows have no verdict, stop and tell the user to run `/math-audit`. The one exception is your own interrupted run: continue on its branch, where the commits name the issues that are done.
2. Read the Verdicts and Output sections of `${CLAUDE_SKILL_DIR}/../math-audit/SKILL.md`. The ledger and the report keep that format.
3. Create the branch `math-fix/<date>`. Commit the user's uncommitted work there first, as one baseline commit, so that each fix has a clean diff. Leave out secrets and large raw results, and say what you left out. Do not merge or push.
   If this is not a git repository, copy the paper, code, and `audit/` to `<project>-backup-<date>/` next to the project folder, and list each change under its issue in the report.
4. Build the PDFs once. Record the page count and the warnings as the baseline. Find the venue's page limit. If you cannot find one, keep the baseline page count.

Never change `audit/state/`. The next `/math-audit` compares against it to find what you changed.

## Fix one issue at a time

Take the issues by severity, most serious first, then the UNVERIFIABLE rows. For each one:

1. **Confirm it.** Reproduce the problem in the current files. If it does not hold, leave the paper alone, correct the ledger row, and list the issue under `## Resolved` as not confirmed, with the evidence.
2. **Find what depends on it.** This empties the verdicts of the affected rows and prints every row without a verdict:

   ```bash
   python -I "${CLAUDE_SKILL_DIR}/../math-audit/scripts/check_math_audit.py" audit --recheck <ledger IDs of the issue> <code and result paths you change>
   ```

   Read each new row in the list. Then search the abstract, captions, supplement, and response letter for the same claim in other words, because the ledger can miss one. Run the command again if the fix touches more files.
3. **Fix it** by the table below, together with every dependent claim that is no longer right.
4. **Check it.** The check for this issue in `audit/checks/` must now pass. If there is none, write one that fails on the old version.
5. **Commit it** alone, with the issue number in the message.

| Finding | Fix |
|---|---|
| INCORRECT or STALE | Correct it and every claim that depends on it, including the abstract, captions, supplement, and response letter |
| GAP, or NUMERICAL SUPPORT ONLY that the paper presents as proved | Complete the argument, add the missing assumption, or weaken the claim. Check that the experiments satisfy any new assumption |
| UNVERIFIABLE | Soften or remove the claim. If only the user knows the answer or can open the source, leave a visible TODO in the text. Do not guess |
| Omitted results, undisclosed behavior, missing settings, or repeated runs | Disclose them, and recompute everything they affect |
| Post hoc analysis | Label it as post hoc. It never turns an unsupported hypothesis into a supported one |
| Code bug | Fix the code, add a regression test that fails on the old code, and regenerate the affected outputs |
| Results that need new experiments | Mark them STALE and keep the issue open |

## Rules

- Never edit a reported number by hand. Fix its source, regenerate it with the project's own analysis so that conventions stay the same, copy it from that output, and name the output in the row's evidence. Never edit raw results.
- Never change tests, tolerances, or seeds to make a check pass.
- Respect the page limit by moving detail to the supplement. Keep key assumptions and limitations in the main text. Do not alter margins, font size, or spacing, and do not add negative `\vspace`.
- Ask before you change the meaning of a main theorem, remove a main claim, or start new experiments. Keep that issue open, continue with the issues that do not depend on the answer, and ask when nothing else is left.

## After the last issue

1. Re-check every row that has no verdict, by the rules of math-audit. Add a row for each statement, assumption, or number that you added to the paper.
2. Correct every `path:line` that moved, in the ledger, the report, and the check scripts.
3. Rerun all audit checks and the project's tests.
4. Update the report so that it describes the current state only. Move each fixed issue to a bullet under `## Resolved` with its number and commit. Keep open issues under `## Issues`.
5. Compare each changed `.tex` file with its baseline version. The script prints FAIL for every kind of change, such as numbers, formulas, and citations. That is expected for a fix, but each change must belong to an issue:

   ```bash
   python "${CLAUDE_SKILL_DIR}/../universal-manuscript-polish/scripts/verify_edit.py" <baseline>.tex <current>.tex
   ```

6. Rebuild the PDFs, and any submission package that contains the paper or the code. Extract the PDF text and confirm that each corrected statement is there and the old one is gone. Check for undefined references and new warnings, and look at the changed pages.
7. Run the command from Setup step 1 again. It must end with "0 problems". Commit the ledger, report, and PDFs.

## Finish

Reply with:

- What was fixed, by issue number
- What is still open, and which answer or experiment it waits for
- The TODOs for the user, with their locations
- A diff summary: files changed since the baseline commit, and the wording changes that matter most
- The page count before and after, and the limit
- A last line `NEXT STEP: <step>` with the reason. Take the first step that applies:

| Step | When |
|---|---|
| `/math-audit` | The changes were large or affect a main result. A changed proof, algorithm, or result counts as large |
| `/math-lean` | A theorem, lemma, proposition, or corollary has no verdict in `audit/lean_ledger.csv`, or it or a definition it uses differs from the copy in `audit/lean_state/` |
| `READY FOR HUMAN REVIEW` | None of the above |

The user starts the next step. Do not start it yourself. If the skill you name is not installed, say so.

## Related skills

Run order and the full map: `research-workflow-map`. This skill is outside the paper cycle and starts only when the user types its name.

- **Needs first:** `math-audit` (required, because this skill reads its output and runs its script).
- **Uses during the run:** `universal-manuscript-polish` (required, because this skill runs its `verify_edit.py`) for the wording of changed text, as a small targeted edit and not as a full polish. `reference-verify` for each reference you add. `response-to-reviewer` when a response letter exists and a fix changes what it says. If one of the other two is not installed, say so and continue.
- **Hands on to:** `/math-audit` or `/math-lean`, as the NEXT STEP line says.
- **Not covered here:** writing issues from `audit.md` (`repair-paper`) and reviewer comments (`manuscript-revision`).
