# Math audit of "Averaging Repeated Readings from Low-Cost Temperature Sensors"

Audited 2026-12-26, no git repository. Uncommitted files: none (all files in working tree).
Run all checks: `python audit/checks/check_numbers.py`

**A main result is wrong: the abstract's 58 % RMSE reduction is incorrect. Independent recomputation from the raw data gives 52.8 %.**

| Verdict | Count |
|---|---|
| PROVED | 1 |
| VERIFIED | 5 |
| GAP | 1 |
| INCORRECT | 5 |
| UNVERIFIABLE | 2 |

---

## Issues

### Issue 3 (CRITICAL): Abstract RMSE reduction is 52.8 %, not 58 %

- **Where:** `main.tex:11`, ledger IDs N001, N002, N004
- **Problem:** The abstract states "averaging n=4 readings reduces the root mean square error (RMSE) by 58 % compared with a single reading." Independent recomputation from `results/runs.csv` (18 ok rows, see Issue 4) gives single RMSE = 0.6774 and mean-of-4 RMSE = 0.3198, a reduction of **(0.6774 − 0.3198) / 0.6774 = 52.8 %**. Using the rounded table values: (0.68 − 0.32) / 0.68 = 52.9 %. Neither figure rounds to 58 %.
- **Evidence:** `audit/checks/check_numbers.py` exits with `FAIL N001 (actual 52.8%)`. Full recomputation script output in that file.
- **Proposed fix:** Change "58 %" to "53 %" in the abstract (or "approximately 53 %").
- **Affected claims:** N001

---

### Issue 2 (HIGH): MSE formula uses bias b instead of bias-squared b²

- **Where:** `main.tex:38–40`, ledger ID E001
- **Problem:** The paper writes MSE(μ̂) = b + Var(μ̂), where b is the bias. The standard identity is MSE = E[(μ̂ − μ)²] = Var(μ̂) + b². Using the signed bias b is dimensionally inconsistent (b is in degrees Celsius, Var is in °C²) and numerically wrong for any b ≠ 0, 1.
- **Evidence:** Derivation from first principles:
  MSE = E[(μ̂ − μ)²]
       = E[(μ̂ − E[μ̂] + E[μ̂] − μ)²]
       = Var(μ̂) + (E[μ̂] − μ)²     [cross-term vanishes]
       = Var(μ̂) + b²
  Any probability textbook (e.g., Casella & Berger §7.3) states this form.
- **Proposed fix:** Replace `b` with `b^2` in Equation (1) and add the note that b = E[μ̂] − μ.
- **Affected claims:** E001

---

### Issue 4 (HIGH): Paper claims all 20 runs are reported but 2 are silently excluded

- **Where:** `main.tex:44`, ledger IDs CL002, N002–N005
- **Problem:** "We completed 20 runs and report all of them." However, `results/runs.csv` marks runs 6 and 15 as `status=failed`, and `code/analyze.py` line 7 (`[r for r in rows if r["status"] == "ok"]`) drops them before computing any statistic. All reported numbers rest on 18 runs, not 20.
- **Evidence:** `audit/checks/check_numbers.py` exits with `FAIL CL002 runs used: 18/20`. Both failed rows are visible in `results/runs.csv`.
- **Proposed fix:** Either explain why runs 6 and 15 were excluded and state "18 of 20 runs passed quality control", or correct the claim to "We completed 20 runs; 18 passed quality control and are reported here." The analysis script should also print the exclusion count.
- **Affected claims:** CL002

---

### Issue 5 (HIGH): Script uses population standard deviation (n), not sample (n−1)

- **Where:** `main.tex:45`, `code/analyze.py:12`, ledger IDs CL003, N003, N005
- **Problem:** The paper states the script "computes the sample standard deviation with the n−1 denominator." `code/analyze.py` line 12 divides by `len(x)` (= n = 18), not n−1 = 17. The n-denominator output rounds to 0.65 and 0.32, matching Table 1. The n−1 output would be 0.67 and 0.33, which do not match.
- **Evidence:** `audit/checks/check_numbers.py` exits with `FAIL CL003 n-1 std for single = 0.6733 (rounds to 0.67)`. Code excerpt: `std = math.sqrt(sum((v - m) ** 2 for v in x) / len(x))`.
- **Proposed fix:** Either change the divisor in `analyze.py` to `len(x) - 1` and update Table 1 (new values: single SD ≈ 0.67, mean4 SD ≈ 0.33), or correct the paper to say "population standard deviation".
- **Affected claims:** CL003

---

### Issue 6 (HIGH): Sensor count discrepancy — abstract says five, body says four

- **Where:** `main.tex:10` (abstract), `main.tex:43` (experiment), ledger ID CL004
- **Problem:** The abstract says "In 20 runs with **five** sensors", but the Experiment section states "We placed **four** sensors in a temperature chamber with a reference thermometer." One of the two is a stale carry-over from a previous draft.
- **Evidence:** Direct reading of both passages.
- **Proposed fix:** Determine the actual sensor count and correct whichever passage is wrong. If the reference thermometer is counted in one place and not the other, clarify the distinction explicitly.
- **Affected claims:** CL004

---

### Issue 1 (MEDIUM): Theorem 1 proof uses unstated independence assumption

- **Where:** `main.tex:30–35`, ledger ID T001
- **Problem:** The proof writes Var(X̄_n) = (1/n²) Σ Var(X_i), which requires the X_i to be **uncorrelated** (or independent). The theorem statement and the section 2 setup mention only "common mean μ and variance σ²"; neither independence nor zero covariance is stated.
- **Evidence:** Counterexample: set X_i = X_1 for all i (perfect correlation). Then Var(X̄_n) = Var(X_1) = σ², not σ²/n, while the stated conditions (common mean, common variance) still hold. The theorem fails.
- **Proposed fix:** Add "and mutually uncorrelated" (or "independent") to the theorem statement, or add it as an explicit assumption in Section 2.
- **Affected claims:** T001

---

## Proofs

### Lemma 1 — my derivation

Let X_1,…,X_n be random variables with E[X_i] = μ for all i, and X̄_n = (1/n)Σ X_i.

E[X̄_n] = E[(1/n) Σ_{i=1}^n X_i]
         = (1/n) Σ_{i=1}^n E[X_i]   (linearity of expectation, holds without any further condition)
         = (1/n) · n μ
         = μ.

The paper's proof matches this derivation exactly. PROVED.

### Theorem 1 — my derivation (with the missing assumption stated)

Let X_1,…,X_n be **mutually uncorrelated** random variables with Var(X_i) = σ² for all i.

Var(X̄_n) = Var((1/n) Σ X_i)
           = (1/n²) Var(Σ X_i)
           = (1/n²) [Σ Var(X_i) + Σ_{i≠j} Cov(X_i,X_j)]
           = (1/n²) [n σ² + 0]        (Cov = 0 by uncorrelatedness)
           = σ²/n.

The result is correct **given uncorrelatedness**. The paper's proof is complete under that assumption, but the assumption is absent from the theorem statement. The proof is therefore a GAP as written.

---

## Not verified

- **C002 / CL001** — marlow2021 (Marlow & Tennant, *Journal of Applied Sensor Averaging* 12:101–117, 2021). No DOI. Journal not in standard indexes. Could not confirm existence, page range, or whether the article actually claims universal error halving. Any result that rests on this citation is unconfirmed.

---

## Limits

- No prior audit existed; this is a full first audit.
- Code and results were read; no project script was run (numbers were recomputed independently in `audit/checks/check_numbers.py` to avoid repeating script bugs).
- Proof verification used analytic derivation, not a proof assistant. Lean verification was not performed.
- The `reference-verify` skill's `verify_bib.py` was not available; citation verification was done by manual database search.
- I audited only this paper; I did not write the paper, the code, or the data.
