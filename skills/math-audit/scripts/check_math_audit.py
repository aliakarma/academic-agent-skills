#!/usr/bin/env python3
"""Check a math-audit ledger and report, or reopen rows for a re-audit.

Usage: python -I check_math_audit.py <audit dir>
       python -I check_math_audit.py <audit dir> --recheck [ID or path ...]
       python -I check_math_audit.py --selftest

Check: prints each kind of problem with the rows it affects, the count per verdict, and "N problems".
Exit code 1 if there is any problem.
Recheck: empties the verdict of the named rows, of the rows located in or resting on the named paths (a folder counts
for everything in it), and of everything that depends on those. Then it prints every row without a verdict.
Paths are relative to the project root, which is the parent of <audit dir>.
"""
import csv
import io
import re
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

COLUMNS = ["ID", "location", "statement", "verdict", "severity", "evidence", "dependencies"]
VERDICTS = ["PROVED", "VERIFIED", "NUMERICAL SUPPORT ONLY", "GAP", "INCORRECT", "STALE", "UNVERIFIABLE"]
SEVERITIES = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]


def load(path):
    if not path.is_file():
        sys.exit(f"{path} is missing")
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        if header != COLUMNS:
            sys.exit(f"{path.name} has the columns {header}, expected {COLUMNS}")
        for cells in reader:
            if cells and len(cells) != len(COLUMNS):
                sys.exit(f"{path.name} line {reader.line_num}: {len(cells)} cells, expected {len(COLUMNS)}. "
                         "Quote every cell that contains a comma.")
            if cells:
                rows.append(dict(zip(COLUMNS, map(str.strip, cells))))
    return rows


def save(path, rows):
    out = io.StringIO()  # build the whole file first, so that an error cannot leave half a ledger
    writer = csv.DictWriter(out, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(out.getvalue())


def dependencies(row):
    return [d.strip() for d in row["dependencies"].split(";") if d.strip() not in ("", "none")]


def norm(token, ids):
    """Keep an ID. Strip './', a line number, and a final slash from a path."""
    return token if token in ids else re.sub(r"^\./|:\d+(-\d+)?$|/$", "", token.replace("\\", "/"))


def overlaps(paths):
    """Return a test: is p one of paths, inside one of them, or a folder that holds one of them?"""
    def above(p):
        return {str(q) for q in PurePosixPath(p).parents}
    holders = set().union(*map(above, paths))
    return lambda p: p in paths or p in holders or bool(above(p) & paths)


def recheck(rows, tokens):
    """Empty the verdict of every affected row. Return the tokens that no row refers to."""
    ids = {r["ID"] for r in rows}
    refs = {r["ID"]: {norm(t, ids) for t in [r["location"], *dependencies(r)]} for r in rows}
    named = {norm(t, ids) for t in tokens}
    touched = overlaps(named)
    hit = {i for i in ids if i in named or any(map(touched, refs[i]))}
    while more := {i for i in ids - hit if refs[i] & hit}:
        hit |= more
    for r in rows:
        if r["ID"] in hit:
            r["verdict"] = ""
    known = overlaps(ids.union(*refs.values()))
    return sorted(t for t in named if not known(t))


def check(rows, report, root):
    """Map each kind of problem to the IDs of the rows that have it."""
    problems = defaultdict(list)
    ids = Counter(r["ID"] for r in rows)
    issues, cited, line_count = set(re.findall(r"^#+ *Issue (\d+)\b", report, re.M)), set(), {}
    if not rows:
        problems["the ledger has no rows"] = []
    for r in rows:
        def bad(kind):
            problems[kind].append(r["ID"])
        verdict = r["verdict"]
        if not r["ID"] or ids[r["ID"]] > 1:
            bad("ID is missing or used twice")
        place = re.fullmatch(r"(.+?):(\d+)(?:-\d+)?", r["location"])
        if not place:
            bad("location is not path:line")
        else:
            file = root / place[1]
            if file not in line_count:
                line_count[file] = file.read_bytes().count(b"\n") + 1 if file.is_file() else 0
            if int(place[2]) > line_count[file]:
                bad("location points at no existing line")
        if not r["dependencies"]:
            bad("dependencies are empty (write none if the verdict rests on nothing else)")
        for d in dependencies(r):
            if d not in ids and not (root / norm(d, ids)).exists():
                bad(f"dependency '{d}' is neither an ID nor a path")
        if not verdict:
            bad("no verdict yet")
            continue
        if verdict not in VERDICTS:
            bad(f"unknown verdict '{verdict}'")
        elif r["severity"] not in ([""] if verdict in ("PROVED", "VERIFIED") else SEVERITIES):
            bad(f"{verdict} with severity '{r['severity']}'")
        if not r["evidence"]:
            bad("no evidence")
        # A source in the bibliography is VERIFIED only by opening it. Memory is not evidence.
        if verdict == "VERIFIED" and place and place[1].endswith(".bib") and not re.search(r"https?://", r["evidence"]) \
                and not any((root / t.strip("`'\"(),;")).is_file() for t in r["evidence"].split()):
            bad("VERIFIED source without the URL or file that was opened")
        if verdict in ("GAP", "INCORRECT", "STALE"):
            named = set(re.findall(r"\bIssue (\d+)\b", r["evidence"], re.I))
            cited |= named
            if not named & issues:
                bad("evidence names no Issue number from the report")
    for n in sorted(issues - cited, key=int):
        problems[f"Issue {n} is in the report, but no GAP, INCORRECT, or STALE row names it"] = []
    count = Counter(r["verdict"] for r in rows)
    for v in VERDICTS:
        stated = re.search(rf"^\| *{v} *\|(?:.*\|)? *(\d[\d,]*) *\|\s*$", report, re.M)
        stated = int(stated[1].replace(",", "")) if stated else 0
        if stated != count[v]:
            problems[f"the report counts {stated} {v}, the ledger {count[v]}"] = []
    return problems


def main(args):
    sys.stdout.reconfigure(errors="backslashreplace")  # a Windows console may lack a character
    if args == ["--selftest"]:
        return selftest()
    if not args or args[0].startswith("-") or args[1:2] not in ([], ["--recheck"]):
        sys.exit(__doc__)
    audit = Path(args[0]).resolve()
    rows = load(audit / "ledger.csv")
    if args[1:]:
        unused = recheck(rows, args[2:])
        if args[2:]:
            save(audit / "ledger.csv", rows)
        todo = [r["ID"] for r in rows if not r["verdict"]]
        print(" ".join(todo))
        for t in unused:
            print(f"no row rests on {t}")
        print(f"{len(todo)} of {len(rows)} rows need a verdict")
        return 0
    report = audit / "REPORT.md"
    if not report.is_file():
        sys.exit(f"{report} is missing")
    problems = check(rows, report.read_text(encoding="utf-8-sig"), audit.parent)
    for kind, who in problems.items():
        print(kind + (f": {len(who)} rows, starting with {' '.join(who[:8])}" if who else ""))
    count = Counter(r["verdict"] for r in rows)
    print(", ".join(f"{count[v]} {v}" for v in VERDICTS))
    total = sum(max(1, len(who)) for who in problems.values())
    print(f"{len(rows)} rows, {total} problems")
    return 1 if total else 0


def selftest():
    good = ('ID,location,statement,verdict,severity,evidence,dependencies\n'
            'D1,paper.tex:1,Definition of harm,VERIFIED,,used the same way everywhere,none\n'
            'T1,paper.tex:2,"Theorem 1, the bound",PROVED,,REPORT.md Proofs,D1\n'
            'E1,paper.tex:3-4,Equation 1,INCORRECT,HIGH,Issue 1: sign error,D1; src/gate.py:2\n'
            'N1,paper.tex:4,Mean delay 3.2,VERIFIED,,checks/n1.py prints 3.2,results/run1\n'
            'C1,paper.tex:5,Our gate is faster,VERIFIED,,follows from N1,N1\n'
            'S1,refs.bib:1,Smith 2020,VERIFIED,,opened https://doi.org/10.1/x and read Theorem 2,none\n')
    report = ("| Verdict | Main | Total |\n|---|---|---|\n| PROVED | 1 | 1 |\n| VERIFIED | 0 | 4 |\n"
              "| INCORRECT | 1 | 1 |\n\n### Issue 1 (HIGH): Sign error\n")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        ledger = root / "ledger.csv"
        for name, text in {"paper.tex": "a\nb\nc\nd\ne\n", "refs.bib": "x\n", "src/gate.py": "x\ny\n", "results/run1/a.csv": "1\n"}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")

        def rows(old="", new=""):
            assert old in good, old
            ledger.write_text(good.replace(old, new) if old else good, encoding="utf-8")
            return load(ledger)

        assert not check(rows(), report, root), check(rows(), report, root)
        assert not check(rows("https://doi.org/10.1/x", "refs.bib"), report, root)   # a local file counts too
        for old, new, expected in [
            ("paper.tex:5", "Table 3 row 2", "location is not path:line"),
            ("paper.tex:5", "paper.tex:500", "no existing line"),
            ("paper.tex:5", "gone.tex:5", "no existing line"),
            ("faster,VERIFIED", "faster,", "no verdict yet"),
            ("faster,VERIFIED", "faster,TRUE", "unknown verdict 'TRUE'"),
            ("INCORRECT,HIGH", "INCORRECT,", "INCORRECT with severity ''"),
            ("bound\",PROVED,", "bound\",PROVED,LOW", "PROVED with severity 'LOW'"),
            ("\nC1,", "\nN1,", "used twice"),
            ("follows from N1,N1", ",N1", "no evidence"),
            ("follows from N1,N1", "follows from N1,N9", "dependency 'N9'"),
            ("everywhere,none", "everywhere,", "dependencies are empty"),
            ("opened https://doi.org/10.1/x and read Theorem 2", "well-known paper", "VERIFIED source without"),
            ("Issue 1:", "Issue 7:", "names no Issue number"),
            ("Issue 1:", "Issue 7:", "Issue 1 is in the report, but no"),
            ("bound\",PROVED", "bound\",VERIFIED", "the report counts 4 VERIFIED, the ledger 5"),
        ]:
            found = check(rows(old, new), report, root)
            assert any(expected in kind for kind in found), (expected, dict(found))
        for text, expected in [(good.replace(",dependencies", ""), "expected"), (good + "X,a,b\n", "Quote every cell")]:
            ledger.write_text(text, encoding="utf-8")
            try:
                load(ledger)
            except SystemExit as e:
                assert expected in str(e), e
            else:
                raise AssertionError(f"accepted a ledger that should fail with '{expected}'")

        for tokens, reopened, unused in [
            (["results/run1/a.csv"], "N1 C1", []),           # a file in a folder that a number rests on
            (["D1"], "D1 T1 E1", []),                        # an ID and what builds on it
            (["src"], "E1", []),                             # a folder that holds a dependency
            ([".\\src\\gate.py"], "E1", []),                 # a Windows path
            (["paper.tex"], "D1 T1 E1 N1 C1", []),           # a path reopens the rows located in it
            (["src/new.py", "C1"], "C1", ["src/new.py"]),    # a sibling of a dependency is not a match
            ([], "", []),
        ]:
            r = rows()
            assert recheck(r, tokens) == unused, tokens
            assert " ".join(x["ID"] for x in r if not x["verdict"]) == reopened, (tokens, r)
            save(ledger, r)
            assert load(ledger) == r, "the ledger changed on a round trip"
    print("selftest ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
