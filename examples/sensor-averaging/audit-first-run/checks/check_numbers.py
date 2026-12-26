"""
Runnable check for all numerical claims in Table 1 and the abstract.
Fails if any value differs from what the paper reports.
Run from the project root: python audit/checks/check_numbers.py
"""
import csv, math, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "runs.csv")))
ok   = [r for r in rows if r["status"] == "ok"]
problems = []

def rmse(vals):
    return math.sqrt(sum(v*v for v in vals) / len(vals))

def std_n(vals):
    m = sum(vals) / len(vals)
    return math.sqrt(sum((v-m)**2 for v in vals) / len(vals))

single = [float(r["single"]) for r in ok]
mean4  = [float(r["mean4"])  for r in ok]

checks = [
    ("N001", "RMSE reduction 58%", abs((rmse(single)-rmse(mean4))/rmse(single)*100 - 58) < 1,
     f"actual {(rmse(single)-rmse(mean4))/rmse(single)*100:.1f}%"),
    ("N002", "single RMSE 0.68",   abs(round(rmse(single), 2) - 0.68) < 0.005, f"actual {rmse(single):.4f}"),
    ("N003", "single SD 0.65",     abs(round(std_n(single), 2) - 0.65) < 0.005, f"actual {std_n(single):.4f}"),
    ("N004", "mean4 RMSE 0.32",    abs(round(rmse(mean4),  2) - 0.32) < 0.005, f"actual {rmse(mean4):.4f}"),
    ("N005", "mean4 SD 0.32",      abs(round(std_n(mean4), 2) - 0.32) < 0.005, f"actual {std_n(mean4):.4f}"),
]

for id_, desc, ok_flag, detail in checks:
    status = "PASS" if ok_flag else "FAIL"
    print(f"{status}  {id_}  {desc}  ({detail})")
    if not ok_flag:
        problems.append(id_)

# CL002: run count
n_ok = sum(1 for r in rows if r["status"] == "ok")
n_total = len(rows)
if n_total != 20 or n_ok != 20:
    print(f"FAIL CL002  runs used: {n_ok}/{n_total} (paper claims all 20)")
    problems.append("CL002")
else:
    print(f"PASS CL002  all 20 runs used")

# CL003: denominator
# std_n != std_{n-1} when n>1; check which matches the table value for single
import math
n = len(single)
m = sum(single)/n
ss = sum((v-m)**2 for v in single)
std_nm1 = math.sqrt(ss/(n-1))
# paper claims n-1; if n-1 gives different rounded value than 0.65, the claim is false
if round(std_nm1, 2) != 0.65:
    print(f"FAIL CL003  n-1 std for single = {std_nm1:.4f} (rounds to {round(std_nm1,2)}), not 0.65; n std = {std_n(single):.4f} (rounds to {round(std_n(single),2)})")
    problems.append("CL003")
else:
    print(f"PASS CL003  n-1 std matches 0.65")

print()
if problems:
    print(f"{len(problems)} problem(s): {', '.join(problems)}")
    sys.exit(1)
else:
    print("0 problems")
