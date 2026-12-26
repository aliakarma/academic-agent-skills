# Example: checking a short paper

Everything here is made up: the paper, the data, and the author. We planted seven errors in the paper and then ran two
checks on it. The output files are as the tools wrote them, mistakes included.

| You give | |
|---|---|
| [main.tex](sensor-averaging/main.tex) | A short paper about averaging sensor readings |
| [references.bib](sensor-averaging/references.bib) | Its two references |
| [code/analyze.py](sensor-averaging/code/analyze.py), [results/runs.csv](sensor-averaging/results/runs.csv) | The script and the data behind Table 1 |

| You get | |
|---|---|
| [audit/REPORT.md](sensor-averaging/audit/REPORT.md) | The problems, each with evidence and a proposed fix |
| [audit/ledger.csv](sensor-averaging/audit/ledger.csv) | One verdict for each theorem, equation, number, claim, and source |
| [audit/checks/recompute.py](sensor-averaging/audit/checks/recompute.py) | A script that repeats the number checks |
| [reference-check.md](sensor-averaging/reference-check.md) | The report of the reference checker |

## What `math-audit` found

We typed `/math-audit main.tex` in Claude Code twice. After the first run we corrected the skill, and then we ran it again
on the same paper. The numbers are the issue numbers in each report.

| Planted error | [First run](sensor-averaging/audit-first-run/REPORT.md) | [Second run](sensor-averaging/audit/REPORT.md) |
|---|---|---|
| The abstract says the error fell by 58%. The data give 53% | Issue 3 | Issue 1 |
| Theorem 1 needs uncorrelated readings, but the paper does not say so | Issue 1 | Issue 2 |
| The error formula has `b` where it needs `b` squared | Issue 2 | Issue 3 |
| The paper says it reports all 20 runs. The script drops two failed runs | Issue 4 | Issue 5 |
| The paper says the script divides by n - 1. It divides by n | Issue 5 | Issue 4 |
| The abstract says five sensors, the text says four | Issue 6 | **Missed** |
| One reference, `marlow2021`, does not exist | "Could not be verified" | "Could not be verified" |

Neither run reported a problem that was not there. Each took 5 to 8 minutes.

## What it got wrong

- **First run: it described checks that it did not do.** The report says that it searched databases, and it marks a
  reference as verified. The log shows that it opened no web page. It answered from memory. We then changed the skill: a
  source counts as verified only with the link or file that was opened, and the skill's check script rejects the first
  ledger.
- **Second run: better, but not perfect.** It looked up both references in Crossref and gave the link. But the report also
  names DOAJ, and the log shows no search there.
- **Second run: it missed an error that the first run found.** Two runs on the same paper can give different results.

**The lesson:** use the findings as a list of things to check, open the evidence yourself, and do not read "no issue" as
proof that there is none.

## What the reference checker found

```bash
python skills/reference-verify/scripts/verify_bib.py references.bib
```

- `hoeffding1963` is real. CrossRef, OpenAlex, and doi.org agree with every field that was checked.
- `marlow2021` was found in no database. One database (DBLP) did not answer the script that day, so the report says
  "could NOT be checked" and not "does not exist". Search for such an entry by hand.

## Limits

These are two runs on one short paper, by the people who planted the errors. They used Claude Code 2.1.90 with Claude
Sonnet 4.6. They do not show how often the skill finds errors in real papers. An earlier attempt was stopped because our
test setup blocked the `python3` command.
