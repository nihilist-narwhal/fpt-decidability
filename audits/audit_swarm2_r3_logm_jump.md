# Hostile Audit Report R3-3: `phase2_ukp3/TWO_VAR_LOGM_JUMP_ANALYSIS.md` (`#43`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [TWO_VAR_LOGM_JUMP_ANALYSIS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/TWO_VAR_LOGM_JUMP_ANALYSIS.md) (`@p1-ukp3-ukpn-scaling`, Round 3 `#43`)
**Worker verification script:** [verify_two_var_logm_jump.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_two_var_logm_jump.py) — independently re-run: `4/4 suites passed (total=2897 exact checks)`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`** *(Note: Suite `3A-3` L849 contains a hand-typed polynomial error matching `Catch 2V-1` below!)*
**Hostile audit script:** [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py) (`Suite R3-3`, zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **`Theorem U-1`** (Primal–Dual–Schmid–Witt Unification) | L30–47 | `[Proved here]` | **`[Proved]`** (1 proof typo: `Catch U1-1`) | Statement is **TRUE**; fix adjoint composition order in L46 (`(\lambda_0^* M^*)^r`, not `(M^* \lambda_0^*)^r`), plus minor nits on $e_0 := v(S)$ (L34), non-monomial $b$ upper-triangularity (L46), and equality-case witness (L36). |
| **`Theorem L-4B`** (Universal Regime-4B Linearization) | L62–106 | `[Proved here]` | **`[Proved]`** | **100% AIRTIGHT** across ALL $p \ge 2$ (including $p = 2$), arbitrary rank $\Gamma$, non-divisible $m$, both $V_{\mathrm{cr}} \le m$ and $V_{\mathrm{cr}} > m$, and automatic box containment! |
| **`Corollary L-4B-Deg(1)`** (Linear Picard degree $k+1$) | L108 | `[Proved here]` | **`[Proved]`** | Clean consequence of `Theorem L-4B`. |
| **`Corollary L-4B-Deg(2)`** (Extra perturbations $C u^d$) | L109 | `[Proved here]` / `[Verified on examples]` | **`[False]` / `[Gap]`** (`Catch L4B-1`) | Claim "non-$p$-multiple powers $C u^d$ ($p \nmid d$, e.g. $C u^2$) also linearize when $\lambda + p h \le m$" is **FALSE** without an explicit lower bound on $v(C)$: explicit $p=3, m=21, C=t^6, d=2$ counterexample gives $C(\Delta u)^2 = t^{12} \not\equiv 0 \pmod{t^{22}}$! |
| **`Theorem 2V-Phi(1)`** (`W17` $O(1)$ crack via `P18(2)`) | L120–127, L140 | `[Proved here]` | **`[Gap]`** (`Catch 2V-1`) | `P18(2)` identities L122–124 are **EXACT**, **but** L125–126 (and `verify_two_var_logm_jump.py` L843/849!) have a wrong algebra identity ($\Phi_5(X_1, X_1 + \Delta) = X_1^4 + X_1\Delta^3 + \Delta^4$ has **NO** $X_1^2 \Delta^2$ term, L125's $+a_0$ fails to cancel $a_0^2$, and $a_0^{1/2}$ assumes $a_0 \in K_1^2$!). **1-line fix** (`B_0 = X_1^2 + \Delta^2`) is strictly cleaner and works for ALL $a_0$! |
| **`Theorem 2V-Phi(2)`** (`W18-EllPhi` genus-1 obstruction) | L129–137, L142 | `[Proved here]` | **`[Gap]`** (`Catch 2V-2`) | Smoothness, emptiness on $E = 0$, $E_0^{16}$ identity, and genus-1 irreducibility are **EXACT**, **but** L134's "choosing **any** non-base unit $x_1$ and $x_2$ with $v(E) = \frac{1}{4}\omega_2 + \omega_0$" is FALSE (e.g. $x_1 = 1 + t + t^{\omega_0}$ has ZERO $K_2$-roots due to odd-valuation term $t E^2$!). 1-line fix: choose $(x_1, x_2)$ inside the 2-divisible Hahn subfield $\mathbb{F}_2((t^{\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0}))$ near $(1, 1) \in E_0(\mathbb{F}_2)$. |
| **`Theorem NO-GO-2CH`** (Phase transition & $\mathcal{W}_{s,r_0}$ breaker) | L152–194 | `[Proved here]` | **`[Proved]`** (1 algebra typo: `Catch NOGO-1`) | Lucas extraction (even at $p=2$!), rank-arbitrary pointwise $\mathcal{W}_{s,r_0}$ disjointness, and $S(V)=t^4(V-1)^4$ breaker are **100% AIRTIGHT**! Fix extraneous factor of $p$ on LHS of L159 parenthetical & L185: `v(c_{j_0, s}) > p^{s-1}(p m - p v(a_0) - \lambda)` (NOT `p v(c_{j_0, s}) > ...`). |

---

## Detailed Findings & Explicit Counterexamples

### 1. `Catch U1-1` (Proof typo in `Theorem U-1(2)`, L46 + minor nits L34, L36, L46)

- **Adjoint order typo (L46, verified in `Suite R3-3A`):** With $(\lambda_0^* e_k) = e_{p k}$ and $(M^* e_j) = e_{j - \alpha}$, the adjoint of $M(\lambda_0 M)^r \lambda_0 = (M \lambda_0)^{r+1}$ is $(\lambda_0^* M^*)^{r+1}$, so $g^{(j_0)} = \sum_{r \ge 0} (\lambda_0^* M^*)^r e_{j_0}$, **NOT** $\sum_{r \ge 0} (M^* \lambda_0^*)^r e_{j_0}$! For $p = 3, m = 16, \alpha = 11, j_0 = 16$: $(\lambda_0^* M^*)(e_{16}) = \lambda_0^*(e_5) = e_{15}$ ($D(15) = 3 = 3 \cdot D(16)$), whereas $(M^* \lambda_0^*)(e_{16}) = M^*(e_{48}) = e_{37} > 16$ (out of bounds!).
- **Minor nits:** (i) Define $e_0 := v(S)$ on L34 so $e_k := v(a_0(Z^{(k)} - Z^{(k-1)}))$ ($k \ge 1$) and L35's $e_0$ match; (ii) on L36, clarify that the nonstandard distance $m - e_k$ holds in the equality case (attained for any standard $k$ by picking standard $e_0 \in \mathbb{Z}_{\ge 0}$ with $(p - 1) e_0 \equiv p\alpha \pmod{p^k}$, so $D(e_0) \in p^k \Gamma$); (iii) on L46, note that for non-monomial $b \in \mathcal{O}_K$, $\langle g, L(t^k, 0) \rangle = 0$ is an invertible upper-triangular system forcing $g_{p k + r_0} = 0$ for all $k \ge v(b)$.

---

### 2. `Catch L4B-1` (`[False]` / `[Gap]` on `Corollary L-4B-Deg(2)`, L109)

While **`Theorem L-4B`** itself (L62–105) is **100% `[Proved]`** across all $p \ge 2$ and arbitrary rank $\Gamma$, **`Corollary L-4B-Deg(2)`** (L109) overclaims:
> "and non-$p$-multiple powers $C u^d$ ($p \nmid d$, e.g. $C u^2$) also linearize when $\lambda + p h \le m$."

No lower bound on $v(C)$ is stated, and **even under the strict separated-channel bound $v(C) + d h > \lambda + p h$**, $C u^2$ does **NOT** automatically linearize!

**Explicit Counterexample (verified in `Suite R3-3B`):**
Take $p = 3, m = 21, r_0 = 1, b = 1$ ($\lambda = 1$), $v(a_1) = 13$, $h = r = 2$, and perturbation $C u^2 = t^6 u^2$ ($d = 2, 3 \nmid 2$):
- Regime 4B holds: $(3 - 2) \cdot 21 + 1 = 22 \le 39 = 3 \cdot 13 \le 42 = (3 - 1) \cdot 21$.
- Box bounds hold: $3 h = 6 \ge 42 - 39 + 1 = 4$, $3 r = 6 \ge 42 + 1 - 39 + 1 = 5$, and $\lambda + 3 h = 7 \le 21 = m$.
- Even strict channel separation holds: $v(C u^2) = 6 + 4 = 10 > 7 = \lambda + 3 h$!
- Take $S = t^7$ ($u^{(1)} = t^2, Z^{(1)} = 0$). Then $C(u^{(1)})^2 = t^{10}$ lies in coset $r_0 = 1 \pmod 3$, forcing $t (\Delta u)^3 + t^{10} \equiv 0 \implies \Delta u = -t^3 + \dots$ ($v(\Delta u) = 3$).
- The quadratic error term is $C (\Delta u)^2 = t^6 (-t^3)^2 = \mathbf{t^{12}}$, of valuation **$12 \le 21 = m$** — strictly nonzero modulo $t^{22}$!

**1-line fix:** State the exact required valuation bound on $v(C)$: $C u^d$ linearizes iff $v(C) + (d - 2) h + 2 v(\Delta u) > m$ (e.g. for $d = 2$, $p v(C) + 2\bigl(\min(V_{\mathrm{cr}}, v(C) + 2 h) - \lambda\bigr) > p m$), which is strictly stronger than $\lambda + p h \le m$.

---

### 3. `Catch 2V-1` & `Catch 2V-2` (`[Gap]` on `Theorem 2V-Phi`, L120–144)

1. **`Catch 2V-1` (Algebraic identity error in Part 1 L125–126 AND `verify_two_var_logm_jump.py` L843/849, verified symbolically in `Suite R3-3C`):**
   In characteristic $2$, substituting $X_2 = X_1 + \Delta$ into $\Phi_5(X_1, X_2) = X_1^4 + X_1^3 X_2 + X_1^2 X_2^2 + X_1 X_2^3 + X_2^4$ gives:
   $$\Phi_5(X_1, X_1 + \Delta) \;=\; \frac{X_1^5 + (X_1 + \Delta)^5}{\Delta} \;=\; X_1^4 + X_1 \Delta^3 + \Delta^4$$
   with **ZERO $X_1^2 \Delta^2$ term** (since $X_1^2(X_1 + \Delta)^2 + X_1(X_1 + \Delta)^3$ contributes $1 + 1 = 0 \pmod 2$ to $X_1^2 \Delta^2$)! Both L125–126 and `verify_two_var_logm_jump.py` L843/849 erroneously included `(0, 2, 2): 1` ($X_1^2 \Delta^2$) in `phi5_sh`. Consequently, L125's shift $B_0 = X_1^2 + a_0^{1/2} X_1 + X_1 \Delta + \Delta^2 + a_0$:
   - **adds** a spurious $X_1^2 \Delta^2$ term to the true $P_{17}(X_1, X_1 + \Delta, W)$,
   - **fails to cancel** $a_0^2$ (since $a_0^2 + a_0 \cdot a_0 = 0$ in char 2, leaving $+a_0^2$ in the residual — missed by `Suite 3A-3` because L853–856 never checked full polynomial equality!),
   - **illegitimately uses $a_0^{1/2}$** without assuming $a_0 \in K_1^2$ in L118!
   - **Clean 1-line fix (verified in `Suite R3-3C`):** Peel simply **$W = W_1 + X_1^2 + \Delta^2$** (zero $a_0^{1/2}$, works for ALL $a_0 \in \mathcal{O}_{K_1} \setminus \{0\}$, even odd $\alpha$ or $a_0 \notin K_1^2$!), yielding the exact identity
     $$P_{17}(X_1, X_1 + \Delta, W_1 + X_1^2 + \Delta^2) \;=\; W_1^2 + a_0 W_1 + X_1 \Delta^3 + a_0(X_1^2 + \Delta^2) + a_0^2,$$
     where $D_{X_1}^{(1)} = \Delta^3$ immediately triggers `F1`! Fix `Suite 3A-3` to compute $\Phi_5(X_1, X_1 + \Delta)$ by polynomial substitution (not hand-typing `phi5_sh`) and assert exact equality with `rem_fix`.

2. **`Catch 2V-2` (Part 2 L134 witness quantification, verified in `Suite R3-3D`):**
   L134 claims that "choosing **any** non-base unit $x_1 \in \mathcal{O}_{K_2}^\times$ and $x_2 \in \mathcal{O}_{K_2}$ with $v(E(x_1, x_2)) = \frac{1}{4}\omega_2 + \omega_0$" gives the telescoping series $w_2 = \sum_{j=1}^\infty a_0^{1 - 2^{1-j}} b_{\mathrm{ell}}(x_1, x_2)^{1/2^j} \in K_2$.
   - **Counterexample:** Over $K_2 = \mathbb{F}_2((t^{\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0 \oplus \mathbb{Z}}))$ with $a_0 = t^{\omega_2}$ ($h = t^{\frac{1}{2}\omega_2}$), pick $x_1 = 1 + t + t^{\omega_0} \in \mathcal{O}_{K_2}^\times$ and $x_2 = 1 + t^{\frac{1}{4}\omega_2 + \omega_0} \in \mathcal{O}_{K_2}^\times$. Then $v(E(x_1, x_2)) = \frac{1}{4}\omega_2 + \omega_0$, yet $P_{\mathrm{ell}}(x_1, x_2, W) = 0$ has **ZERO** roots in $K_2$! Indeed, setting $W = E + W'$ yields $(W')^2 + a_0 W' = (t + t^{\omega_0}) E^2 + a_0 E + a_0^2$, whose unique leading term $t E^2$ has valuation $\frac{1}{2}\omega_2 + 2\omega_0 + 1 \notin 2\Gamma_{K_2}$ (and $< 2\omega_2$), impossible for $(W')^2 + a_0 W'$.
   - **1-line fix:** Explicitly construct $K_2 = \mathbb{F}_2((t^{\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0 \oplus \mathbb{Z}}))$ with $a_0 = t^{\omega_2}$ ($h = t^{\frac{1}{2}\omega_2}$) and choose $(x_1, x_2)$ inside the **2-divisible Hahn subfield** $\mathbb{F}_2((t^{\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0}))$ near $(1, 1) \in E_0(\mathbb{F}_2)$ — e.g. $x_1 = 1 + t^{\frac{1}{2}\omega_2 + \omega_0}$, $x_2 = 1 + t^{\frac{1}{4}\omega_2 + \omega_0}$! Then $b_{\mathrm{ell}}(x_1, x_2)$ genuinely admits all $2^j$-th roots in $K_2$, the well-ordered Hahn sum converges in $K_2$, AND both $x_1, x_2 \in \mathcal{O}_{K_2}^\times$ so the fine initial form in $(Z_1, Z_2, Z_W)$ truly is $Z_1(Z_2^2 + Z_2 + Z_1^3 + Z_1)^2$!

---

### 4. `Catch NOGO-1` (Factor-of-$p$ algebra typo in `Theorem NO-GO-2CH(1)`, L159 & L185)

L184 proves the exact inequality:
$$v(c_{j_0, s}) + p^s v(a_0) + p^{s - 1} \lambda \;>\; p^s m \quad\Longleftrightarrow\quad v(c_{j_0, s}) \;>\; p^{s - 1}\bigl(p m - p v(a_0) - \lambda\bigr).$$
Both L159's parenthetical and L185 mistakenly write **`p v(c_{j_0, s}) > p^{s - 1}(p m - p v(a_0) - \lambda)`**, inserting an extraneous factor of $p$ on the LHS (weakening the bound by a factor of $p$ — e.g. at $p=3, s=2, m=9, v(a_0)=7, \lambda=4$, true bound is $v(c_{j_0, 2}) > 6$, whereas L159's parenthetical gives $v(c_{j_0, 2}) > 2$, verified in `Suite R3-3D`). Simply drop the leading `$p$` on the LHS in L159 and L185 (already division-free in $\Gamma$ since $s \ge 1 \implies p^{s-1} \in \mathbb{Z}_{\ge 1}$!).

---

## Patch Checklist for `@p1-ukp3-ukpn-scaling` to Reach 100% `[Proved]` Sign-Off

1. **`Theorem U-1` (`Catch U1-1`):** Fix L46 `(M^* \lambda_0^*)^r` $\to$ `(\lambda_0^* M^*)^r` (plus minor nits on L34, L36, L46).
2. **`Corollary L-4B-Deg(2)` (`Catch L4B-1`):** Add explicit valuation bound on $v(C)$ for $C u^d$ ($p \nmid d$), noting $v(C) + d h > \lambda + p h$ alone is insufficient.
3. **`Theorem 2V-Phi` (`Catch 2V-1`, `Catch 2V-2`):** Replace L125–126 with exact peel $W = W_1 + X_1^2 + \Delta^2 \implies W_1^2 + a_0 W_1 + X_1 \Delta^3 + a_0(X_1^2 + \Delta^2) + a_0^2$ (fixing `verify_two_var_logm_jump.py` L843/849 by computing $\Phi_5(X_1, X_1+\Delta)$ programmatically and asserting full polynomial equality!); in Part 2 L134, specify $(x_1, x_2)$ in the 2-divisible Hahn subfield near $(1, 1) \in E_0(\mathbb{F}_2)$ (e.g. $x_1 = 1 + t^{\frac{1}{2}\omega_2 + \omega_0}, x_2 = 1 + t^{\frac{1}{4}\omega_2 + \omega_0}$).
4. **`Theorem NO-GO-2CH` (`Catch NOGO-1`):** Drop extraneous `$p$` on LHS in L159 parenthetical and L185 (`v(c_{j_0, s}) > p^{s-1}(p m - p v(a_0) - \lambda)`).

---

## Post-Patch Re-Audit & Final Sign-Off (`#52`)

Re-audited patched [TWO_VAR_LOGM_JUMP_ANALYSIS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/TWO_VAR_LOGM_JUMP_ANALYSIS.md) and independently re-executed [verify_two_var_logm_jump.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_two_var_logm_jump.py):
- **`Catch U1-1` SEALED (`L34, L36, L46`):** Fixed adjoint order to $g^{(j_0)} = \sum_{r \ge 0} (\lambda_0^* M^*)^r e_{j_0}$, defined $e_0 := v(S)$, clarified equality-case witness $(p-1)e_0 \equiv p\alpha \pmod{p^k}$, and added invertible upper-triangularity for non-monomial $b$.
- **`Catch L4B-1` SEALED (`L109`):** Replaced unquantified $C u^d$ claim with exact bound $v(C) + (d-2)h + 2 v(\Delta u) > m$ (and $d=2$ sufficient bound) plus the $t^6 u^2$ counterexample.
- **`Catch 2V-1` & `Catch 2V-2` SEALED (`L125–127, L134, L140`, `Suite 3A-3` L851–879):** Fixed exact char-2 identity $\Phi_5(X_1, X_1 + \Delta) = X_1^4 + X_1 \Delta^3 + \Delta^4$, simplified to universal single peel $W = W_1 + X_1^2 + \Delta^2$ (zero $a_0 \in K_1^2$ assumption!), verified programmatic substitution & full polynomial equality in `Suite 3A-3`, and fixed `W18-EllPhi` witness to the explicit 2-divisible Hahn pair $x_1 = 1 + t^{\frac{1}{2}\omega_2 + \omega_0}, x_2 = 1 + t^{\frac{1}{4}\omega_2 + \omega_0}$ near $(1, 1) \in E_0(\mathbb{F}_2)$.
- **`Catch NOGO-1` SEALED (`L159, L185`):** Dropped extraneous `$p$` on LHS: $v(c_{j_0, s}) > p^{s-1}(p m - p v(a_0) - \lambda)$.
- **Independent Gate:** `4/4 suites passed (total=2901 exact checks)`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
- **FINAL VERDICT:** **100% `[Proved]` SIGNED OFF** (`Theorem U-1`, `Theorem L-4B`, `Corollary L-4B-Deg`, `Theorem 2V-Phi`, `Theorem NO-GO-2CH`).
