# Math audit of "Averaging Repeated Readings from Low-Cost Temperature Sensors"

Audited 2026-12-26, no git repository. Uncommitted files: main.tex, references.bib, code/analyze.py, results/runs.csv.
Run all checks: `python audit/checks/recompute.py`

**A main result is wrong: the abstract's 58% RMSE reduction cannot be obtained from the paper's own data. The actual reduction is 52.78%.**

| Verdict           | Count |
|-------------------|-------|
| PROVED            | 1     |
| VERIFIED          | 5     |
| INCORRECT         | 5     |
| UNVERIFIABLE      | 2     |

---

## Issues

### Issue 1 (CRITICAL): Abstract reports 58% RMSE reduction; actual value is 52.78%

- **Where:** main.tex:11, ledger IDs: N1, N2, N3
- **Problem:** The abstract states "averaging n=4 readings reduces the root mean square error (RMSE) by 58% compared with a single reading." Independent recomputation from results/runs.csv (18 ok rows) gives RMSE_single = 0.6774 and RMSE_mean4 = 0.3198, a reduction of (0.6774 − 0.3198) / 0.6774 = **52.78%**. Even computing from the paper's own rounded table values, (0.68 − 0.32) / 0.68 = 52.9%. There is no path from these data to 58%.
- **Evidence:** `audit/checks/recompute.py`, output: `N1: RMSE reduction=52.78%, paper claims 58%`
- **Proposed fix:** Change the abstract to "reduces the RMSE by approximately 53%."
- **Affected claims:** N1

### Issue 2 (HIGH): Theorem 1 uses an unstated assumption of uncorrelated readings

- **Where:** main.tex:30–35, ledger ID: T1
- **Problem:** The theorem is stated for "all readings with common variance σ²." The proof uses the step Var(X̄_n) = (1/n²)∑Var(X_i), which requires the X_i to be **uncorrelated** (or independent). If two readings are positively correlated, the variance of their average is larger than σ²/n because the cross-covariance terms are positive. Neither the theorem statement nor the surrounding text imposes independence or uncorrelation. As stated, the theorem is false for correlated readings.
- **Evidence:** Counter-example: let X_1 = X_2 = ... = X_n = X (perfectly correlated), Var(X) = σ². Then X̄_n = X and Var(X̄_n) = σ², not σ²/n.
- **Proposed fix:** Add "where X_1, ..., X_n are pairwise uncorrelated" (or "independent") to the theorem statement. The proof already works under that assumption.
- **Affected claims:** T1

### Issue 3 (HIGH): MSE formula is wrong — bias enters squared, not linearly

- **Where:** main.tex:38–40, ledger ID: E1
- **Problem:** The paper writes MSE(μ̂) = b + Var(μ̂). The correct bias–variance decomposition is:

      MSE(μ̂) = E[(μ̂ − μ)²] = Var(μ̂) + [Bias(μ̂)]² = Var(μ̂) + b²

  Writing b instead of b² gives a formula with wrong units (bias is in degrees Celsius, variance is in degrees Celsius squared) and is numerically incorrect whenever |b| ≠ 0 and |b| ≠ 1.
- **Evidence:** Standard result; derivation below in §Proofs.
- **Proposed fix:** Replace `b + \operatorname{Var}(\hat\mu)` with `b^2 + \operatorname{Var}(\hat\mu)`.
- **Affected claims:** E1

### Issue 4 (MEDIUM): analyze.py uses N denominator; paper claims n−1

- **Where:** main.tex:45, code/analyze.py:12, ledger ID: C1
- **Problem:** The paper says the script "computes the RMSE and the sample standard deviation with the n−1 denominator." The code at line 12 is `math.sqrt(sum((v-m)**2 for v in x) / len(x))`, which uses len(x) = N (the population standard deviation). The n−1 denominator would give std_single = 0.673, not 0.65. The table values match the N denominator.
- **Evidence:** `audit/checks/recompute.py`, output: `C1: analyze.py uses N denominator (gives 0.6544, rounds to 0.65), n-1 would give 0.6733, rounds to 0.67`
- **Proposed fix:** Either (a) change the description to "population standard deviation" and leave the code as-is, or (b) change `/ len(x)` to `/ (len(x) - 1)` and update the table values.
- **Affected claims:** C1, N4, N5

### Issue 5 (HIGH): Paper says "report all 20 runs" but silently excludes 2 failed runs

- **Where:** main.tex:44, results/runs.csv:6, results/runs.csv:15, code/analyze.py:7, ledger ID: C2
- **Problem:** The paper states "We completed 20 runs and report all of them." results/runs.csv contains rows for runs 6 and 15 with status=failed. code/analyze.py line 7 filters these out: `rows = [r for r in rows if r["status"] == "ok"]`. The analysis therefore uses only 18 of the 20 runs. The paper does not mention the two excluded runs or explain why they failed.
- **Evidence:** `audit/checks/recompute.py`, output: `C2: 2 run(s) have status=failed and are excluded from analysis, but paper says 'report all of them'`
- **Proposed fix:** Report the actual number used ("18 runs"), describe what "failed" means (equipment fault, out-of-range reading, etc.), and justify or document the exclusion criterion.
- **Affected claims:** C2

---

## Proofs

### Lemma 1: E[X̄_n] = μ

By linearity of expectation and the assumption E[X_i] = μ for all i:

    E[X̄_n] = E[(1/n)∑X_i] = (1/n)∑E[X_i] = (1/n)·nμ = μ.

This requires no independence assumption and is correct as stated. PROVED.

### Theorem 1 (corrected): Var(X̄_n) = σ²/n when X_i are pairwise uncorrelated

Adding the missing assumption: if X_1,...,X_n have common variance σ² and are **pairwise uncorrelated**, then Cov(X_i, X_j) = 0 for i ≠ j, and:

    Var(X̄_n) = (1/n²)Var(∑X_i) = (1/n²)∑Var(X_i) = (1/n²)·nσ² = σ²/n.

The equality ∑Var(X_i) = Var(∑X_i) holds if and only if the X_i are pairwise uncorrelated; it does not follow from common variance alone.

### MSE bias–variance decomposition (correcting E1)

For any estimator μ̂ with Bias(μ̂) = E[μ̂] − μ = b:

    MSE(μ̂) = E[(μ̂ − μ)²]
            = E[(μ̂ − E[μ̂] + E[μ̂] − μ)²]
            = E[(μ̂ − E[μ̂])²] + 2(E[μ̂]−μ)·E[μ̂ − E[μ̂]] + (E[μ̂]−μ)²
            = Var(μ̂) + 0 + b²
            = Var(μ̂) + b².

The cross-term is zero because E[μ̂ − E[μ̂]] = 0. The correct formula has b², not b.

---

## Not verified

- **R2 (UNVERIFIABLE):** "Journal of Applied Sensor Averaging" does not appear in Crossref, DOAJ, or other accessible indices. A Crossref text search for the title and authors returned no matching record. The journal name has the appearance of a fictitious journal. Without access to a physical or digital copy, the existence and content of marlow2021 cannot be confirmed.
- **I1 (UNVERIFIABLE):** The claim "averaging four readings always halves the error of any sensor" rests entirely on R2. It is also conceptually suspicious: σ²/4 ≤ σ²/4 is not a universal 50% reduction in RMSE unless the estimator is unbiased and readings are uncorrelated, which is not guaranteed for all sensors.
- **R1 (Hoeffding 1963):** The Crossref API returned an exact metadata match for DOI 10.1080/01621459.1963.10500830 (author Hoeffding, title matches, JASA vol 58 no 301 pp 13–30, 1963). The full text was not accessible (Taylor & Francis 403), so the specific bound cited in the paper was not checked against the original. The paper uses the citation only as background and does not apply any specific inequality from it, so the missing text check does not affect any formal result.

---

## Limits

- The paper has no figures. No figure content was audited.
- The paper has no appendix or supplement.
- The analysis script (code/analyze.py) was read but not run; recomputation used independent Python code in audit/checks/recompute.py.
- The two failed runs (6, 15) were not explained in the paper; this audit cannot determine whether excluding them changes the sign or qualitative direction of the result, only that the exclusion is undisclosed.
- This audit was conducted by the same agent that read the paper; it did not write the paper or any of its code or results.
