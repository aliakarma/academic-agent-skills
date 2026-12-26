"""Compute the numbers in Table 1 from results/runs.csv."""
import csv
import math
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).parent.parent / "results" / "runs.csv")))
rows = [r for r in rows if r["status"] == "ok"]
for name in ("single", "mean4"):
    x = [float(r[name]) for r in rows]
    rmse = math.sqrt(sum(v * v for v in x) / len(x))
    m = sum(x) / len(x)
    std = math.sqrt(sum((v - m) ** 2 for v in x) / len(x))
    print(f"{name}: RMSE {rmse:.2f}, standard deviation {std:.2f}")
