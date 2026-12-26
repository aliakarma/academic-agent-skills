"""
Runnable check: recomputes all table numbers and the 58% claim.
Fails (non-zero exit) while any problem is open.
Run from the project root: python audit/checks/recompute.py
"""
import csv, math, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
rows_all = list(csv.DictReader(open(ROOT / "results" / "runs.csv")))
ok = [r for r in rows_all if r["status"] == "ok"]
N_ok = len(ok)
N_all = len(rows_all)

problems = []

# Check 1: failed runs disclosure (C2)
if N_ok != N_all:
    n_failed = N_all - N_ok
    problems.append(
        f"C2: {n_failed} run(s) have status=failed and are excluded from analysis, "
        f"but paper says 'report all of them' (20 runs). "
        f"Failed run IDs: {[r['run'] for r in rows_all if r['status'] != 'ok']}"
    )

# Independent RMSE recompute
single = [float(r["single"]) for r in ok]
mean4  = [float(r["mean4"])  for r in ok]

rmse_s = math.sqrt(sum(v**2 for v in single) / N_ok)
rmse_m = math.sqrt(sum(v**2 for v in mean4)  / N_ok)

# Check 2: RMSE values match table (N2, N3)
if round(rmse_s, 2) != 0.68:
    problems.append(f"N2: single RMSE recomputed={rmse_s:.4f}, paper=0.68")
if round(rmse_m, 2) != 0.32:
    problems.append(f"N3: mean4 RMSE recomputed={rmse_m:.4f}, paper=0.32")

# Check 3: 58% reduction claim (N1)
reduction = (rmse_s - rmse_m) / rmse_s
if abs(reduction - 0.58) < 0.001:
    pass  # would be fine
else:
    problems.append(
        f"N1: RMSE reduction={reduction*100:.2f}%, paper claims 58%. "
        f"RMSE_single={rmse_s:.4f}, RMSE_mean4={rmse_m:.4f}. "
        f"This is an INCORRECT claim in the abstract."
    )

# Check 4: std denominator (C1)
# The script uses N; paper says N-1
# If the code were fixed to N-1, the reported value 0.65 would be wrong (would become 0.67)
mu_s = sum(single) / N_ok
std_N   = math.sqrt(sum((v - mu_s)**2 for v in single) / N_ok)
std_N1  = math.sqrt(sum((v - mu_s)**2 for v in single) / (N_ok - 1))
if abs(std_N - 0.65) < 0.005:
    problems.append(
        f"C1: analyze.py uses N denominator (gives {std_N:.4f}, rounds to 0.65), "
        f"but paper claims n-1 denominator. n-1 would give {std_N1:.4f}, rounds to 0.67, not 0.65."
    )

# Check 5: MSE formula (E1) — static check, always fails while open
problems.append(
    "E1: MSE equation at main.tex:38 reads 'b + Var' but correct formula is b^2 + Var. "
    "This is INCORRECT as written."
)

# Check 6: Theorem 1 missing assumption (T1) — static check
problems.append(
    "T1: Theorem 1 proof uses Var(sum X_i) = sum Var(X_i) without stating "
    "independence or uncorrelation of X_i. Assumption is missing from the theorem statement."
)

if problems:
    print(f"{len(problems)} problem(s) found:")
    for i, p in enumerate(problems, 1):
        print(f"  [{i}] {p}")
    sys.exit(1)
else:
    print("0 problems")
    sys.exit(0)
