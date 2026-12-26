---
name: math-audit
description: Audits a research paper's math, numbers, code, and citations without editing the paper, and records one evidence-backed verdict per theorem, equation, reported number, and cited source in audit/. Use when the user asks to check the proofs, equations, or reported results of a paper. Manual only. Run /math-audit [paper path].
argument-hint: "[extra instructions, e.g. a paper path]"
disable-model-invocation: true
compatibility: "Needs Python, sha256sum (included in Git for Windows), and web access to open cited sources."
---

# Math Audit

> **Paths.** `${CLAUDE_SKILL_DIR}` is the folder that holds this SKILL.md. Claude Code fills it in. In other agents, replace it with that folder's path.

Audit this project's research paper. Every formal statement, equation, reported number, factual claim, and citation gets one verdict, backed by evidence. A wrong VERIFIED is worse than an honest UNVERIFIABLE.

**Extra instructions (may be empty):** $ARGUMENTS

**Audit only.** Do not edit the paper, code, or results. Write only inside `audit/` in the project root. Before you run a project script or a build, check where it writes. If that is outside `audit/`, redirect its output or run it on a copy.

## Setup

1. Find the main paper file, supplement, code, raw results, and bibliography. Ignore `audit/`. State what you found. Ask only if you cannot tell which paper is current.
2. Choose the scope:
   - **Full audit** if `audit/ledger.csv` does not exist, covers another paper, or has a different header from the one under Output. Move an old ledger and report to `audit/old/<date>/` first.
   - **Re-audit** otherwise. Check only what changed, everything that depends on it, and the rows without a verdict. Follow the re-audit steps below.
3. Record what you audit. Hash the paper, code, and raw results. Copy the paper's text files (`.tex`, `.bib`, tables) to `audit/state/` under their relative paths. Note the commit too, but do not rely on it alone, because it does not cover uncommitted files.

```bash
mkdir -p audit/state
find <paper> <code> <results> -type f -print0 | xargs -0 sha256sum > audit/state/hashes.sha256
```

### Re-audit steps

Finish these before you record the new state, so that an interruption loses no change:

1. List the changed files with `sha256sum --check --quiet audit/state/hashes.sha256`.
2. Compare each changed paper file with its copy in `audit/state/`. Add rows for new items, delete the rows of removed items, and correct every `path:line` that moved.
3. Run the existing checks. An item whose check gives a new result has changed too.
4. Empty the verdicts of the affected rows. The script follows the `dependencies` column and prints every row that needs a verdict:

```bash
python -I "${CLAUDE_SKILL_DIR}/scripts/check_math_audit.py" audit --recheck <IDs of changed items> <changed code and result paths>
```

If it says that no row rests on a changed file, read that change yourself and name the items it affects.

## Check

1. **Inventory.** List every theorem, lemma, proposition, corollary, definition, assumption, algorithm, equation, reported number, and factual claim, with an ID and `path:line`. Include appendices, captions, tables, and figures. Do not sample. Find the proofs with a search, note their lines, and skip them while you read. When the inventory is complete, write all rows to the ledger at once with empty verdicts.
2. **Proofs.** Write your own derivation of each result before you read the paper's proof, then compare the two. Check every step, every assumption, and the edge cases (zero, empty, boundary, infinite), and search for counterexamples. For a cited result that a proof uses, check that the source states it and that its conditions hold here.
3. **Equations.** Check algebra, signs, indices, dimensions, and notation. Use symbolic tools where possible.
4. **Code.** Map each equation and algorithm to the lines that implement it. Report mismatches, undisclosed behavior, and missing settings.
5. **Numbers.** Trace each number to the raw results and recompute it with your own code, because the project's analysis script would repeat its own bugs. Check statistics, ties, rounding, and whether repeated runs were counted as independent.
6. **Reporting.** Look for omitted settings, failed cases, post hoc analyses presented as planned, and claims stronger than the evidence.
7. **Citations.** Give every cited source its own row, located at its line in the bibliography. Open each one you can with a web tool, and check that it exists and says what the paper claims. A matching title only shows that it exists. For a VERIFIED source, the evidence holds the URL or the local file that you opened in this run. What you remember about a source is not evidence: if you opened nothing, the verdict is UNVERIFIABLE. List the sources you could not open.
8. **Stale content.** Look for old statements, numbers, figures, and references, and for PDFs older than their source.

Write each verdict to the ledger as soon as you reach it. An empty verdict means "not audited yet". After an interruption or a context compaction, read `${CLAUDE_SKILL_DIR}/SKILL.md` and the ledger again, and continue with the empty rows.

## Verdicts

Give each item exactly one:

| Verdict | Meaning |
|---|---|
| PROVED | The paper's proof is complete, and you checked every step and assumption |
| VERIFIED | Confirmed by derivation, by recomputation, in the code, or in the opened source |
| NUMERICAL SUPPORT ONLY | Tests pass, but that is not a proof |
| GAP | May be true, but the paper's argument or description is incomplete |
| INCORRECT | Wrong as stated. Give a counterexample, a corrected derivation, or the right value |
| STALE | Left over from an earlier version of the paper, code, or results |
| UNVERIFIABLE | Could not be checked. State what is missing |

- Numerical tests never justify PROVED.
- A result that needs an unstated assumption is INCORRECT if it fails without that assumption, and GAP if you cannot tell. It is never PROVED.
- A definition or assumption is VERIFIED if it is well formed and used consistently. Note any assumption that is unrealistic or that the experiments violate.
- Give evidence for every verdict: `path:line`, a script with its actual output, or the source you opened.
- Never invent results, sources, or proof steps. Never write that you searched a database, opened a page, or ran a tool unless you did so in this run. Never change a test, tolerance, or seed to make a check pass.
- Before an expensive rerun, give the command and its estimated cost, and ask.

Give a severity to every verdict except PROVED and VERIFIED:

| Severity | Meaning |
|---|---|
| CRITICAL | A main result is wrong. Main results are those that the abstract or the contribution list states |
| HIGH | A claim in the main text is wrong, overstated, or cannot be reproduced as described, but the main results stand |
| MEDIUM | A wrong or missing detail that changes no conclusion |
| LOW | Rounding, wording, or labels |

## Output

**`audit/ledger.csv`** has one row per item and exactly this header. Write it with a CSV library, because statements contain commas.

```csv
ID,location,statement,verdict,severity,evidence,dependencies
```

- `ID` is permanent. Never renumber or reuse one.
- `location` is `path:line` from the project root, also for table cells. For a PDF it is `path:page`.
- `evidence` of a GAP, INCORRECT, or STALE row names its `Issue N` in the report.
- `dependencies` lists the IDs and paths that the verdict rests on, separated by `;`, or `none`. A theorem lists its definitions, assumptions, and lemmas. A number lists its raw result files and the code that produced them. An equation or algorithm lists the code that implements it. Every re-audit relies on this column.

**`audit/REPORT.md`** follows this outline, with the issues sorted by severity:

```markdown
# Math audit of <paper>
Audited <date>, commit <hash>, uncommitted files: <list or none>. Run all checks: `<command>`

<One sentence: is a main result wrong?>

| Verdict | Count |
|---|---|
| PROVED | 8 |

## Issues
### Issue 1 (HIGH): <title>
- **Where:** <path:line and ledger IDs>
- **Problem:** <what is wrong>
- **Evidence:** <what shows it>
- **Proposed fix:** <the change to make>
- **Affected claims:** <ledger IDs>

## Proofs
<your own derivations>

## Not verified
<every UNVERIFIABLE item, including the sources you could not open, with the reason>

## Limits
<what was not checked, and whether you also wrote the paper or the code>
```

In a re-audit, keep the issue numbers, move fixed issues to a `## Resolved` list, and remove statements that no longer hold.

**`audit/checks/`** holds runnable checks, with one command that runs them all. A check fails while its problem is open, so running it again confirms a fix.

## Finish

1. Re-check from scratch every INCORRECT and PROVED verdict that you gave in this run.
2. Resolve contradictions within the report, and between the report and the ledger.
3. Run both commands. The first must end with "0 problems". The second must print nothing. If it lists a file, find out what changed it and do the re-audit steps for that file.

   ```bash
   python -I "${CLAUDE_SKILL_DIR}/scripts/check_math_audit.py" audit
   sha256sum --check --quiet audit/state/hashes.sha256
   ```

4. Reply with the counts per verdict, the most serious problems, the questions only the user can answer, and a last line `NEXT STEP: <step>` with the reason. Take the first step that applies:

| Step | When |
|---|---|
| `STOP` | A main result is wrong |
| `/math-fix` | Any item is GAP, INCORRECT, or STALE |
| `/math-lean` | A theorem, lemma, proposition, or corollary has no verdict in `audit/lean_ledger.csv`, or it or a definition it uses differs from the copy in `audit/lean_state/` |
| `READY FOR HUMAN REVIEW` | None of the above |

The user starts the next step. Do not start it yourself. If the skill you name is not installed, say so.

## Related skills

Run order and the full map: `research-workflow-map`. This skill is outside the paper cycle and starts only when the user types its name.

If one of these is not installed, say so and continue with this skill's own steps.

- **Needs first:** a paper with its code and raw results.
- **Uses during the run:** `reference-verify` for step 7. Its `verify_bib.py` finds entries that do not exist or have wrong metadata. Run it from inside `audit/`, because it writes to the current folder, and never with `--apply`, because that edits the `.bib`.
- **Hands on to:** `/math-fix` or `/math-lean`, as the NEXT STEP line says.
- **Not covered here:** writing quality (`audit-paper`), novelty and journal fit (`research-auditor`), and the code repository as a whole (`repo-forensic-audit`).
