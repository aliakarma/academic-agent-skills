#!/usr/bin/env python3
"""Check the result of a math-lean run against the actual Lean output.

Usage: python -I check_lean.py <audit dir>
       python -I check_lean.py --selftest

Reads lean_ledger.csv, ledger.csv, LEAN_REPORT.md, and lean_axioms.txt in <audit dir>. lean_axioms.txt is the output of a
Lean file that has "#check <name>" followed by "#print axioms <name>" for every finished theorem.
Prints one line per problem, the count per verdict, and "N problems". Exit code 1 if there is any problem.
"""
import csv
import os
import re
import sys
from collections import Counter
from pathlib import Path

COLUMNS = ["ID", "lean_name", "verdict", "details"]
VERDICTS = ["LEAN PROVED", "CONDITIONAL", "NOT PROVED", "FALSE AS STATED", "SKIPPED"]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
AXIOMS = re.compile(r"'(\S+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)")


def parse(output):
    """Map each theorem name to its axioms and to the text before them, which holds the #check signature."""
    proofs, start = {}, 0
    for m in AXIOMS.finditer(output):
        proofs[m[1]] = ({a.strip() for a in (m[2] or "").split(",")} - {""}, output[start:m.start()])
        start = m.end()
    return proofs


def check(rows, audit_ids, output, report):
    problems, proofs = [], parse(output)
    ids = Counter(r["ID"] for r in rows)
    if not rows:
        problems.append("the Lean ledger has no rows")
    for r in rows:
        i, name, verdict = r["ID"], r["lean_name"], r["verdict"]
        if ids[i] > 1:
            problems.append(f"{i}: ID is used twice")
        if i not in audit_ids:
            problems.append(f"{i}: ID is not in ledger.csv")
        if not verdict:
            problems.append(f"{i}: no verdict yet")
            continue
        if verdict not in VERDICTS:
            problems.append(f"{i}: unknown verdict '{verdict}'")
        if not r["details"]:
            problems.append(f"{i}: no details (assumptions, blocker, counterexample, or reason)")
        if verdict not in ("LEAN PROVED", "CONDITIONAL"):
            continue
        if name not in proofs:
            problems.append(f"{i}: {verdict}, but lean_axioms.txt has no axiom line for '{name}'")
            continue
        axioms, signature = proofs[name]
        if axioms - ALLOWED:
            problems.append(f"{i}: {name} uses {', '.join(sorted(axioms - ALLOWED))}")
        if name not in signature:
            problems.append(f"{i}: lean_axioms.txt has no #check output before the axioms of {name}")
        elif ("assumed_" in signature) != (verdict == "CONDITIONAL"):
            problems.append(f"{i}: {verdict}, but the signature of {name} has "
                            + ("an assumed_ hypothesis" if "assumed_" in signature else "no assumed_ hypothesis"))
    count = Counter(r["verdict"] for r in rows)
    for v in VERDICTS:
        stated = re.search(rf"^\| *{v} *\| *(\d+) *\|\s*$", report, re.M)
        if int(stated[1] if stated else 0) != count[v]:
            problems.append(f"the report counts {stated[1] if stated else 0} {v}, the ledger {count[v]}")
    return problems


def table(path, columns=None):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if columns and reader.fieldnames != columns:
            sys.exit(f"{path.name} has the columns {reader.fieldnames}, expected {columns}")
    if any(None in r or None in r.values() for r in rows):
        sys.exit(f"{path.name}: a row has too many or too few cells. Quote every cell that contains a comma.")
    return [{k: v.strip() for k, v in r.items()} for r in rows]


def main(args):
    sys.stdout.reconfigure(errors="backslashreplace")  # a Windows console may lack a character
    if args == ["--selftest"]:
        return selftest()
    if len(args) != 1 or args[0].startswith("-"):
        sys.exit(__doc__)
    audit = Path(args[0])
    files = [audit / n for n in ("lean_ledger.csv", "ledger.csv", "LEAN_REPORT.md", "lean_axioms.txt")]
    for f in files:
        if not f.is_file():
            sys.exit(f"{f} is missing")
    ledger, audit_ledger, report, axioms = files
    rows = table(ledger, COLUMNS)
    problems = check(rows, {r["ID"] for r in table(audit_ledger)},
                     axioms.read_text(encoding="utf-8-sig", errors="replace"), report.read_text(encoding="utf-8-sig"))
    for folder, subfolders, names in os.walk(audit):
        subfolders[:] = [s for s in subfolders if s != ".lake"]  # Mathlib and build output
        for n in names:
            if n.endswith(".lean") and os.path.getmtime(os.path.join(folder, n)) > axioms.stat().st_mtime:
                problems.append(f"{n} is newer than lean_axioms.txt, so build and print the axioms again")
    for p in problems:
        print(p)
    count = Counter(r["verdict"] for r in rows)
    print(", ".join(f"{count[v]} {v}" for v in VERDICTS))
    print(f"{len(rows)} rows, {len(problems)} problems")
    return 1 if problems else 0


def selftest():
    # Output formats from the Lean reference manual, section Axioms, with the file prefix that Lean adds.
    output = ("AxiomCheck.lean:2:0: info: P.T1 (x : ℝ) (hx : 0 < x) : 0 < x / 2\n"
              "AxiomCheck.lean:3:0: info: 'P.T1' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n"
              "P.T2' (assumed_ville : 1 ≤ 2) : 1 ≤ 3\n'P.T2'' does not depend on any axioms\n")
    report = "| LEAN PROVED | 1 |\n| CONDITIONAL | 1 |\n| SKIPPED | 1 |\n"

    def rows(**changes):
        base = {"T1": ("P.T1", "LEAN PROVED", "none beyond the paper"), "T2": ("P.T2'", "CONDITIONAL", "Ville"),
                "L1": ("", "SKIPPED", "routine")}
        return [dict(zip(COLUMNS, (i, *v))) for i, v in {**base, **changes}.items()]

    ids = {"T1", "T2", "L1"}
    assert not check(rows(), ids, output, report), check(rows(), ids, output, report)
    proved = ("P.T1", "LEAN PROVED", "x")
    for changed, text, expected in [
        (rows(), output.replace("propext", "sorryAx"), "uses sorryAx"),
        (rows(), output.replace("propext", "P.T1._native.native_decide.ax_1"), "native_decide"),
        (rows(), output.replace("propext", "P.my_axiom"), "uses P.my_axiom"),
        (rows(T1=("P.T9", "LEAN PROVED", "x")), output, "no axiom line for 'P.T9'"),
        (rows(T1=("", "LEAN PROVED", "x")), output, "no axiom line for ''"),
        (rows(T2=("P.T2'", "LEAN PROVED", "x")), output, "has an assumed_ hypothesis"),
        (rows(T1=("P.T1", "CONDITIONAL", "x")), output, "has no assumed_ hypothesis"),
        (rows(), output.split("\n", 1)[1], "no #check output before the axioms of P.T1"),
        (rows(L1=("", "SKIPPED", "")), output, "L1: no details"),
        (rows(L1=("", "", "")), output, "L1: no verdict yet"),
        (rows(L1=("", "PROVED", "x")), output, "unknown verdict 'PROVED'"),
        (rows(X9=proved), output, "X9: ID is not in ledger.csv"),
        (rows(X9=proved), output, "the report counts 1 LEAN PROVED, the ledger 2"),
        (rows() + rows()[:1], output, "used twice"),
        ([], output, "no rows"),
    ]:
        found = check(changed, ids, text, report)
        assert any(expected in p for p in found), (expected, found)
    print("selftest ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
