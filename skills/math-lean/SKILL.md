---
name: math-lean
description: Verifies the theorems of an audited paper that need it in Lean 4 with Mathlib, and fixes the errors that Lean confirms. Use after math-audit, when the user wants a formal, machine-checked proof. Manual only. Run /math-lean [which theorems].
argument-hint: "[extra instructions, e.g. which theorems, or approval of the pilot]"
disable-model-invocation: true
compatibility: "Needs Python, Lean 4 with Mathlib (several gigabytes), and the math-audit and math-fix skills."
---

# Math Lean

> **Paths.** `${CLAUDE_SKILL_DIR}` is the folder that holds this SKILL.md. Claude Code fills it in. In other agents, replace it with that folder's path. `${CLAUDE_SKILL_DIR}/../<skill>` is a sibling skill from the same collection, so install that skill too.

Verify in Lean 4 with Mathlib only the results that need it. Lean checks the statement you wrote, not the one in the paper, so a proof of the wrong statement is worth nothing.

**Extra instructions (may be empty):** $ARGUMENTS

## Before you start

Check these in order, and stop at the first one that applies:

1. Run `python -I "${CLAUDE_SKILL_DIR}/../math-audit/scripts/check_math_audit.py" audit`. If `audit/ledger.csv` is missing or has another header, or if rows have no verdict, tell the user to run `/math-audit`. The one exception is your own interrupted run: continue on its branch.
2. If the paper has no theorem, lemma, proposition, or corollary, say so.
3. If an INCORRECT or STALE row is a formal result, or something that a formal result depends on, tell the user to run `/math-fix` first.
4. If Lean is not installed, say so and ask before you install it. Mathlib needs several gigabytes, so state the free disk space.

Use the Lean project in `audit/PaperProofs/`, or create it:

```bash
cd audit && lake +leanprover-community/mathlib4:lean-toolchain new PaperProofs math
cd PaperProofs && lake exe cache get
```

- If this created a separate `.git` folder in `audit/PaperProofs/`, remove that folder, or the paper's repository will not track the Lean files. Keep `.lake/` out of git.
- Never build Mathlib from source. If `lake exe cache get` fails, fix that first.
- Keep `autoImplicit` off, so that a typo cannot become a new variable.

Do not change `audit/state/`. The next `/math-audit` needs it to see what you changed.

## 1. Triage

If `audit/lean_state/` exists, compare the paper with that copy. Empty the verdict in `audit/lean_ledger.csv` of each result that changed, and of each result that uses a changed definition, assumption, or lemma.

Write `audit/lean_plan.md` with every formal result, marked VERIFY or SKIP with a reason:

- **VERIFY:** main theorems not yet proved in Lean, results with a GAP or numerical support only, results changed since their last check, and unproven results that these depend on.
- **SKIP:** results already proved in Lean and unchanged, solid minor results, confirmed standard results, and routine equations.

A result that is already proved in Lean and unchanged keeps its verdict. Every other skipped result gets SKIPPED.

## 2. Pilot

If `audit/lean_plan.md` has no line `Pilot approved: <ID>, <date>`, take one important VERIFY item through steps 3 and 4, and then stop. First test on a two-line theorem that `#check` prints the name of an `assumed_` hypothesis, because the final checker relies on it. Then show:

- The paper statement and the Lean statement side by side
- The time it took, and the tokens if the session shows them. Say "unknown" instead of guessing
- The blockers, and what they mean for the other items

Write the approval line only after the user approves in their own words. Then continue with the other items.

## 3. Statement

- Match the paper's quantifiers, domains, constants, and assumptions. Do not simplify a definition.
- Compare the output of `#check <name>` with the paper, not your source, because `variable` lines and instance arguments add hypotheses that the source does not show next to the theorem. Do not hide a hypothesis in a structure or a class.
- Pass a cited result or a lemma that is not proved in Lean as an explicit hypothesis whose name starts with `assumed_`. Such a theorem is CONDITIONAL.
- Show that the assumptions can hold together: prove a concrete, nontrivial example that satisfies all of them. Otherwise the theorem may be true only because its assumptions never hold.
- Check that Lean conventions hide nothing. Lean gives a value where the paper has none: `x / 0 = 0`, subtraction in `ℕ` stops at 0, `Real.log` and `Real.sqrt` accept negative numbers, a non-integrable function has integral 0, a divergent `tsum` is 0, `sSup` of an unbounded set of reals is 0, and `ENNReal.toReal ⊤ = 0`. Add the condition if the paper states it. If the paper leaves it out, that is a finding about the paper.

## 4. Proof

- Look for a counterexample first. If you find one, prove it in Lean if you can, and go to step 5.
- Use no `sorry`, `admit`, `native_decide`, or custom axioms, and never switch off the kernel check.
- Never weaken a statement to make it compile.
- After three different failed strategies, record the blocker, give the item NOT PROVED, and move on. Keep unfinished files out of the library that `lake build` builds.

Write each verdict to `audit/lean_ledger.csv` as soon as you reach it. An empty verdict means "not done yet". After an interruption or a context compaction, read `${CLAUDE_SKILL_DIR}/SKILL.md`, the plan, and the ledger again, and continue.

## 5. Fix

Decide whether the paper, the Lean statement, or the code is wrong, and correct that side. If the Lean statement was wrong, correct it and go back to step 3.

If the paper or the code was wrong, follow "Fix one issue at a time" and "Rules" in `${CLAUDE_SKILL_DIR}/../math-fix/SKILL.md`, with these differences:

- Work on the branch `math-lean/<date>`, with one commit per fix and the user's uncommitted work in a baseline commit first.
- Record the error and the fix in `audit/LEAN_REPORT.md`.
- The `--recheck` command empties the verdicts of the affected rows in `audit/ledger.csv`. Leave them empty, because the next `/math-audit` fills them. If a fix adds a formal result, add a row for it without a verdict.

Never edit numbers by hand. Ask before you change a main theorem or start new experiments. Continue with other items meanwhile.

## 6. Final check

1. Write `audit/PaperProofs/AxiomCheck.lean`. It imports the library and has these two lines for each LEAN PROVED or CONDITIONAL result:

   ```lean
   #check PaperProofs.theorem_one
   #print axioms PaperProofs.theorem_one
   ```

2. Run a clean build. Always name the package after `lake clean`. Without a name it deletes the build of every package, including Mathlib:

   ```bash
   cd audit/PaperProofs
   lake clean PaperProofs
   lake build 2>&1 | tee ../lean_build.txt
   lake lean AxiomCheck.lean 2>&1 | tee ../lean_axioms.txt
   ```

   The build must finish without errors. Accept only the axioms `propext`, `Classical.choice`, and `Quot.sound`.
3. Compare every Lean statement in that output with the final paper again, word by word.
4. If you changed the paper, rebuild the PDFs and check that they match the source.
5. Copy the paper's text files (`.tex`, `.bib`, tables) to `audit/lean_state/` under their relative paths.
6. Write the report, then run the checker from the project root. It must end with "0 problems":

   ```bash
   python -I "${CLAUDE_SKILL_DIR}/scripts/check_lean.py" audit
   ```

## Verdicts

| Verdict | Meaning | `details` gives |
|---|---|---|
| LEAN PROVED | Proved in Lean, with the paper's statement and no `assumed_` hypothesis | the paper's assumptions |
| CONDITIONAL | Proved in Lean from at least one `assumed_` hypothesis | each of those hypotheses and its source |
| NOT PROVED | No complete Lean proof | the blocker |
| FALSE AS STATED | The paper's current statement is false | the counterexample |
| SKIPPED | Not checked in Lean | the reason |

Never describe a CONDITIONAL or SKIPPED item as verified in Lean, in the report, the paper, or your reply. A statement that you corrected gets the verdict of its final version, and the report keeps the original error.

## Output

**`audit/lean_ledger.csv`** has one row for every formal result, with the same IDs as `audit/ledger.csv` and exactly this header. Write it with a CSV library.

```csv
ID,lean_name,verdict,details
```

**`audit/LEAN_REPORT.md`** follows this outline:

```markdown
# Lean report for <paper>
<date>, commit <hash>, Lean <version>, Mathlib <commit>

## Errors and fixes
<each error: what was wrong, how Lean showed it, which side was corrected, commit>

## Results

| Verdict | Count |
|---|---|
| LEAN PROVED | 3 |

### <ID>: <verdict>
- **Paper** (<path:line>): <statement>
- **Lean** (`<lean_name>`): <signature from #check>
- **Differences:** <none, or each one and why it is harmless>
- **Assumptions can hold together:** <name of the Lean example>
- **Details:** <assumptions, blocker, counterexample, or reason>

## Build and axiom output
<actual output of `lake build` and of AxiomCheck.lean, not retyped>
```

Skipped results need only a line with the ID and the reason.

## Finish

Reply with the counts per verdict, the decisions the user has to make, and a last line `NEXT STEP: <step>` with the reason:

| Step | When |
|---|---|
| `/math-audit` | The paper or the code changed |
| `READY FOR HUMAN REVIEW` | Otherwise. Name every FALSE AS STATED or NOT PROVED result that is still open |

The user starts the next step. Do not start it yourself.

## Related skills

Run order and the full map: `research-workflow-map`. This skill is outside the paper cycle and starts only when the user types its name.

- **Needs first:** `math-audit` (required, for its ledger and script), and `math-fix` when the audit found errors that affect a theorem.
- **Uses during the run:** the fixing rules of `math-fix` (required for step 5), and `universal-manuscript-polish` for the wording of changed text, as a small targeted edit.
- **Hands on to:** `/math-audit` if the paper or the code changed.
- **Not covered here:** numbers, code, and citations (`math-audit`).
