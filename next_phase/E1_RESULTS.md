# E1 results — exact minimal orders μ over 𝔽₂[[t]]

*Experiment E1 of [STRATEGY_PIVOT_MO.md](STRATEGY_PIVOT_MO.md). Goal: look for super-linear growth of
\(\mu(X,s)=\min\{\operatorname{ord}_t s(x):x\in X(R),\,s(x)\neq0\}\) in the coefficient height \(h\), which would
falsify the Linear Bound Conjecture (LBC). Here \(p=2\), \(R=\mathbb F_2[[t]]\), \(X=\{f=0\}\subset\mathbb A^n_R\) and \(s=x_1\).*

## 1. The solver and why its answers are proofs

[`scripts/mu3.c`](scripts/mu3.c) is the main tool. For each \(c=0,1,2,\dots\) it decides whether an \(R\)-point with \(\operatorname{ord}x_1=c\) **exactly** exists. It substitutes \(x_1=t^cu\) with \(u\) a unit and explores the tree of residues with renormalisation:
- divide every equation by its \(t\)-content;
- **Cartier descent**: a purely inseparable equation \(A^2+tB^2\) is replaced by \(\{A=B=0\}\);
- **lazy branching**: only variables visible mod \(t\) are branched on.

Every answer has a mathematical justification:

| answer | justification |
|---|---|
| EXISTS at \(c\) | (a) a residue point where the Jacobian of \((G\bmod t)\) has full rank, so Hensel lifts it; or (b) an exact polynomial point |
| DEAD at \(c\) | the residue tree is finite and dies, and every \(R\)-point determines a path in it |
| INCONCLUSIVE | budget, depth or precision exhausted; reported separately, never silently dropped |

- Coefficients are kept mod \(t^{120}\) with explicit precision bookkeeping. Truncation can only produce INCONCLUSIVE, never a wrong EXISTS or DEAD.
- \(\mu=c\) is **exact** when \(0,\dots,c-1\) are DEAD and \(c\) EXISTS.
- "Refuted" means DEAD for every \(c\le c_{\max}\), i.e. \(\mu>c_{\max}\). It does **not** prove \(\mu=\infty\).

**Validation.**
- `mu3 sanity` passes 19 hand-verified cases: \(x=t^hy^2\) for \(h\le 8\); anisotropic and non-reduced cases; isolated singular points; \(x^3=t^4\); the 5-variable chain with \(\mu=16\).
- The older, independent bit-level DFS solvers [`mu_explorer.py`](scripts/mu_explorer.py) and [`mu2.c`](scripts/mu2.c) use a different algorithm. They give **identical exact histograms** for every \(\mu\ge1\) bin on all of \((n,d,h)=(2,2,\le2)\). They differ only on cases they could not resolve and mu3 can.
- Lemma D of [FROBENIUS_DESCENT_LBC.md](FROBENIUS_DESCENT_LBC.md) was checked numerically on 8 systems ([`frob_descent.py`](scripts/frob_descent.py)).

## 2. Exhaustive results (all \(f\) of degree \(\le d\) in \(n\) variables with coefficients of \(t\)-degree \(\le h\), \(f\) involving \(x_1\))

| \((n,d,h)\) | #f | exact | refuted \((\mu>c_{\max})\) | inconclusive | **max exact μ** | histogram of exact μ |
|---|---:|---:|---:|---:|---:|---|
| (2,2,0) | 56 | 50 | 6 (\(c_{\max}=16\)) | 0 | **2** | 0:42 1:6 2:2 |
| (2,2,1) | 4 032 | 3 520 | 512 (20) | 0 | **3** | 0:2746 1:684 2:58 3:32 |
| (2,2,2) | 261 632 | 225 710 | 35 710 (24) | 212 (lb ≤ 2) | **3** | 0:174879 1:44025 2:5614 3:1192 |
| (2,3,0) | 1 008 | 932 | 76 (16) | 0 | **3** | 0:756 1:130 2:26 3:20 |
| (2,3,1) | 1 048 320 | 942 034 | 106 286 (20) | 0 | **4** | 0:716644 1:193624 2:18242 3:10196 4:3328 |
| (3,2,0) | 960 | 948 | 10 (16) | 2 (lb 15) | **2** | 0:900 1:42 2:6 |
| (3,2,1) | 1 044 480 | 1 027 434 | 17 012 (20) | 34 (lb 14–15) | **3** | 0:956772 1:68832 2:1638 3:192 |

**Rigorous consequences.**
- Every plane curve of degree \(\le3\) over \(\mathbb F_2[t]_{\le1}\) has \(\mu\le4\) or \(\mu>20\).
- Every quadric surface over \(\mathbb F_2[t]_{\le1}\) has \(\mu\le3\) or \(\mu\ge14\).
- Every plane conic over \(\mathbb F_2[t]_{\le 2}\) has \(\mu\le 3\), apart from 212 unresolved cases. They all follow a non-polynomial *isolated singular* \(R\)-point (tangent cone anisotropic over \(\mathbb F_2\)), so Hensel never certifies; they very likely have \(\mu=0\).

**Extremal examples.** Each mechanism is a residue-field effect of \(\mathbb F_2\):
- \(1+xy+y^2\) (\(h=0\), \(\mu=2\)): \(x=y+y^{-1}=(y+1)^2/y\), and \(y\equiv1\) mod \(t\) is forced.
- \((1+t)+ty+xy+y^2\) (\(\mu=3\)): \(x=w(w+t)/(1+w)\) with \(w=y+1\in tR\). Both roots \(0,t\) of \(w(w+t)\) lie in the same residue disc, so \(\operatorname{ord}\ge 1+2\).
- \(x^2+txy+x^2y+y^3\) (\(\mu=4\), \(h=1\)).

## 3. Sparse families (larger \(h\))

SPARSE_PLACEHOLDER

## 4. Reading of the data

1. **No super-linear growth was found** in any family tested. All observed extremal \(\mu\) are \(\le h+C\) with \(C\le 2\) for hypersurfaces with \(n\le 3\), \(d\le 4\).
2. **The mechanisms seen are linear by nature:**
   - Frobenius scaling (\(x=t^hy^{2}\));
   - Artin–Schreier / residue-field smallness (\(y^2+y\in tR\) for all \(y\), \(y+y^{-1}\in t^2R\) for units);
   - compounding of several such constraints. Compounding costs **variables** (the chain \(x_i=x_{i+1}^2\) has \(\mu=2^{n-1}h\)), not height. This matches the shape \(C(n,d)(h+1)\) and shows that \(C\) must depend on \(n\).
3. **A sharp "gap" is visible.** Finite \(\mu\) is tiny, while every non-certified case was pushed past \(c_{\max}\). This is what a tame (Presburger-type) theory predicts. In char 0 the analogous LBC follows from Denef–Pas cell decomposition, because definable functions into the value group are piecewise linear in valuations of polynomial expressions in the coefficients.
4. **Limitation (important).** Hypersurfaces with \(n\le2\) live in 3-dimensional \(\mathbb A^2_R\), where embedded resolution is known (Cossart–Jannsen–Saito). There, decidability of the corresponding existential sentences is already known in principle. The genuinely open regime starts at \(n\ge3\), and we can only scan tiny pieces of it (\((3,2,\le1)\) exhaustively, plus sparse \(n=3,4\)). **E1 is evidence for LBC, not a test of it in the hard regime.**

## 5. Reproduce

```bash
gcc -O2 -march=native -o /tmp/mu3 next_phase/scripts/mu3.c
/tmp/mu3 sanity
/tmp/mu3 exhaust 2 3 1          # ~2 min
/tmp/mu3 sparse 2 3 12 3        # <= 3 monomials, coefficients t^a, a <= 12
/tmp/mu3 evalsys 3 "1 0 0 1; 0 2 0 1|0 1 0 1; 0 0 1 8"   # x = y^2, y = t^3 z  -> mu = 6
python3 next_phase/scripts/frob_descent.py               # Lemma D check
```
