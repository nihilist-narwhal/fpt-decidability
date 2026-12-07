# Hostile Audit Report R3-4: `phase4_r4_cf_engine/DEFECTLESS_DIM4_CLOSURE.md` (`#46`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [DEFECTLESS_DIM4_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/DEFECTLESS_DIM4_CLOSURE.md) (`@p2-slicing-m3`, Round 3 `#46`)
**Worker verification script:** [verify_p2_defectless_dim4.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_defectless_dim4.py) — independently re-run: `TOTAL PASS 127 FAIL 0`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`** *(Note: Suites `5c` & `5d` L1255–1309 inherit the non-birational $z_1$-substitution error caught in `Catch 3.2-1` below!)*
**Hostile audit script:** [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py) (`Suite R3-4`, zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label / Tag | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **`Lemma 1.0`** (Strict-Slope Galois–Hensel Splitting) | L41–50 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight in arbitrary rank $\Gamma_w$. |
| **`Theorem 1.1`** (`Theorem E+`: Finite-Base-Change & Non-Coord) | L52–65 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight ($u \mapsto u^{-1}$, torsion-free localization, `Theorem E` transfer). Minor nit L65: specify clearing $M_3[U]$-denominators so $C_1, C_2 \in M_3[U, Y_5]$. |
| **`Theorem 1.2` & `Corollary 1.3`** (Non-Coord AS-Factor Slicing) | L67–102 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight across all $p \ge 2$, closing `F_{key2}`, $\widetilde{F}_{\mathrm{key2}}$ ($N \ge p^2+2$), `F_{key3}`, $\widetilde{F}_{\mathrm{key3}}$ ($p=2, N \ge 66$). Minor nit L98: remind reader $w(y) = 1 - 1/p, w(b_2) = p - 1$. |
| **`Proposition 1.4`** (Goldilocks $N = 5$ defeat via $w_{\mathrm{magic}}$) | L104–115 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | Every algebraic identity and valuation fraction verified to $1/128$! |
| **`Theorem 2.1` & `Corollary 2.2`** (Regime I: Complete Tame Closure) | L123–139 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | **100% airtight!** 6-line radical-generation proof handles arbitrary non-Galois, multi-branch, non-Abhyankar tame extensions with zero roots of unity, closing San Saturnino `Prop. 6.1` ($l = 5$). |
| **`Lemma 2.2`** (Irrational-Grading Breadth Preservation) | L147–156 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight in arbitrary rank (tiny nit L149/152: clarify $\operatorname{dist}$ as initial-segment cut when $\operatorname{rank} \ge 2$). |
| **`Theorem 2.3` & `Corollary 2.4`** (Regime II: Base-Coord Swap Collapse) | L158–198 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | **100% airtight!** Handles composite $x_1 x_2$, $K_0(b_4)$ post-cancellation, $d_L = p$ base-change defect, purely inseparable $F'/M_4$, and triangular $s$-variable towers! |
| **`Theorem 3.1`** (Regime III: Tame 2-Monomial Toric Exit) | L205–218 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight in arbitrary rank via `KK05 Lemma 2.2` + Pop largeness (tiny nits: $1 \le r_0 \le 4$ on L212; write "geometrically integral" on L216). |
| **`Corollary 3.2`** (Closing `D8-crB`, `D10-B2`, `D12-ul`) | L220–222 | `[Proved here]` `(U-large)` | **`[False]` / `[Gap]`** (`Catch 3.2-1`) | `D8-crB` is `[Proved]`, **but** for `D10-B2` & `D12-ul`, L221's substitution $z_1 = (b_2')^2 / x_1^3 + 1$ is **NOT BIRATIONAL** (and `verify_p2_defectless_dim4.py` Suites `5c`/`5d` test a non-birational Frobenius quotient / drop $b_2'$!). **Exact genuine 2-step birational repair** $b_2 = x_1(1 + u_1), x_1 = u_1^2(1 + v_1)$ proved & verified in `Suite R3-4B`! |
| **§4 (`(Res-1)–(Res-3)` & $\widetilde{H}_{\mathrm{twin3}}$)** | L225–238 | `[Open]` / `[Verified on examples]` | **`[Open]` / `[Verified on examples]`** | Thorough, honest, zero overclaims. |

---

## Detailed Finding: `Catch 3.2-1` (`[False]` / `[Gap]` on `Corollary 3.2`, L220–222 + `verify_p2_defectless_dim4.py` Suites `5c` & `5d`)

### What Fails
Line 221 asserts that `D10-B2` ($y_5^5 + Q_2^2 + x_1^{13} x_2 + x_1^{14} x_3 = 0$) and `D12-ul` ($y_5^2 - x_1^{24} x_2^2 y_5 - x_2^3 b_2 Q_2^2 = 0$, $p = 2$, $Q_2 = b_2^2 + x_1^2 + x_1^3$) are closed by `Theorem 3.1`:
> "immediately after the single MacLane birational blowup $b_2' = b_2 + x_1$, $z_1 = (b_2')^2 / x_1^3 + 1$ ($Q_2 = x_1^3 z_1$), which resolves the initial $p$-power tie into a tame 2-monomial leading cone with $g = 1$ ($p = 2 \nmid 1$)."

The substitution $b_2 \mapsto z_1 := (b_2 + x_1)^2 / x_1^3 + 1$ is **NOT birational**!
1. **On `D10-B2` (`Suite 5c` L1255–1284):** In `D10-B2`, $b_2$ appears **only** inside $Q_2^2 = x_1^6 z_1^2$. Hence $E_0(x_1, x_2, x_3, z_1, y_5) \subset E_0(x_1, x_2, x_3, b_2, y_5)$ has **purely inseparable degree $2$**! The hypersurface $V' = \{y_5^5 + x_1^6 z_1^2 + x_1^{13} x_2 + x_1^{14} x_3 = 0\}$ tested in `Suite 5c` is a **non-birational Frobenius quotient** of `D10-B2`; an $E_0$-point on $V'$ yields $(b_2')^2 = x_1^3(z_1 + 1)$, which does **not** lift to `D10-B2` over imperfect large $E_0$ when $x_1^3(z_1 + 1) \notin E_0^2$!
2. **On `D12-ul` (`Suite 5d` L1286–1309, verified in `Suite R3-4A`):** Here $b_2 = x_1 + b_2'$ appears linearly in `D12-ul`, so $b_2' \in E_0(x_1, x_2, z_1, y_5)$ IS rational — **but** substituting $b_2' = (y_5^2 + x_1^7 x_2^3 z_1^2 + x_1^{24} x_2^2 y_5) / (x_1^6 x_2^3 z_1^2)$ into $(b_2')^2 = x_1^3(z_1 + 1)$ gives the **true** birational hypersurface in $(x_1, x_2, x_3, z_1, y_5)$:
   $$y_5^4 + x_1^{14} x_2^6 z_1^4 + x_1^{15} x_2^6 z_1^4 + x_1^{15} x_2^6 z_1^5 + x_1^{48} x_2^4 y_5^2 \;=\; 0.$$
   Its two leading monomials are $y_5^4$ and $x_1^{14} x_2^6 z_1^4$ (both valuation $18 + 6\sqrt{2}$), whose exponent difference is
   $$\mathbf{d} \;=\; (-14, -6, 0, -4, 4) \;\in\; 2\mathbb{Z}^5 \qquad \bigl(g = 2 \equiv 0 \pmod{2}\bigr),$$
   **violating `Theorem 3.1`'s hypothesis $p \nmid g$!** Verifier `Suite 5d` (L1286–1288) silently dropped the $x_1^6 x_2^3 b_2' z_1^2$ term and treated $z_1$ as an independent variable.

### Exact Genuine 2-Step Birational Repair (Verified in `Suite R3-4B`)
Replace $z_1 = (b_2')^2 / x_1^3 + 1$ with the **genuine 2-step birational blowup** of the $(x_1, b_2)$-plane:
$$b_2 \;=\; x_1(1 + u_1), \qquad x_1 \;=\; u_1^2(1 + v_1) \qquad\Longleftrightarrow\qquad u_1 \;=\; \frac{b_2 + x_1}{x_1}, \qquad v_1 \;=\; \frac{x_1}{u_1^2} + 1.$$
Because $(u_1, v_1)$ and $(x_1, b_2)$ are mutual rational functions over $E_0$, $E_0(u_1, x_2, x_3, v_1, y_5) = E_0(x_1, x_2, x_3, b_2, y_5)$ **identically** (100% birational!), and in char $2$:
$$Q_2(x_1, b_2) \;=\; b_2^2 + x_1^2 + x_1^3 \;=\; x_1^2(u_1^2 + x_1) \;=\; u_1^6 (1 + v_1)^2 v_1.$$
Substituting directly into BOTH hypersurfaces (zero dropped terms, zero inseparable quotient!):
1. **`D10-B2`:** becomes $y_5^5 + u_1^{12}(1 + v_1)^4 v_1^2 + u_1^{26}(1 + v_1)^{13} x_2 + u_1^{28}(1 + v_1)^{14} x_3 = 0$ at $w(u_1, x_2, x_3, v_1, y_5) = (\frac{1}{2}, \sqrt{2}, \sqrt{3}, 3, \frac{12}{5})$, with active 2-monomial leading cone $y_5^5 + u_1^{12} v_1^2$ ($\mathbf{d} = (-12, 0, 0, -2, 5)$, $g = 1$)! Explicit unimodular matrix $B_{\mathrm{D10}}$ ($\det = -1$) verified on all 30 higher monomials in `Suite R3-4B`.
2. **`D12-ul`:** becomes $y_5^2 + u_1^{48}(1 + v_1)^{24} x_2^2 y_5 + u_1^{14}(1 + v_1)^5(1 + u_1) x_2^3 v_1^2 = 0$ at $w(u_1, x_2, x_3, v_1, y_5) = (\frac{1}{2}, \sqrt{2}, \sqrt{3}, 1, \frac{9}{2} + \frac{3}{2}\sqrt{2})$, with active 2-monomial leading cone $y_5^2 + u_1^{14} x_2^3 v_1^2$ ($\mathbf{d} = (-14, -3, 0, -2, 2)$, $g = 1$)! Explicit unimodular matrix $B_{\mathrm{D12}}$ ($\det = -1$) verified on all 15 higher monomials in `Suite R3-4B`.

---

## Patch Checklist for `@p2-slicing-m3` to Reach 100% `[Proved]` Sign-Off

1. **`Corollary 3.2` (`Catch 3.2-1`):** Replace the non-birational substitution $z_1 = (b_2')^2 / x_1^3 + 1$ in L221 (and `verify_p2_defectless_dim4.py` Suites `5c` & `5d`) with the genuine 2-step birational blowup $b_2 = x_1(1 + u_1), x_1 = u_1^2(1 + v_1)$ ($Q_2 = u_1^6(1 + v_1)^2 v_1$) and verify ALL higher monomials of both true birational hypersurfaces with unimodular $5 \times 5$ matrices!
2. **4 tiny polish nits (optional/1-line):** (i) L65 specify $C_1, C_2 \in M_3[U, Y_5]$ after clearing $M_3[U]$-denominators; (ii) L98 recall $w(y) = 1 - 1/p$; (iii) L149/152 note initial-segment cut meaning of $\operatorname{dist}$ in rank $\ge 2$; (iv) L212 $1 \le r_0 \le 4$ and L216 "geometrically integral".

---

## Post-Patch Re-Audit & Final Sign-Off (`#55`)

Re-audited patched [DEFECTLESS_DIM4_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/DEFECTLESS_DIM4_CLOSURE.md) and independently re-executed [verify_p2_defectless_dim4.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_defectless_dim4.py):
- **`Catch 3.2-1` SEALED (`L221–227`, Suites `5c`/`5d` `L1255–1312`):** Replaced non-birational $z_1 = (b_2')^2 / x_1^3 + 1$ with the genuine 2-step birational blowup $b_2 = x_1(1 + u_1),\, x_1 = u_1^2(1 + v_1)$ ($Q_2 = u_1^6(1+v_1)^2 v_1$ in char $2$), verified across ALL char-2 higher monomials (generated programmatically via Lucas bitwise test: 17 for `D10-B2`, 11 for `D12-ul`) with unimodular $\det B = \pm 1$ matrices, plus `g_old == 2` regression check.
- **All 4 polish nits SEALED (`L65, L98, L148, L212, L216`).**
- **Independent Gate:** `TOTAL PASS 128 FAIL 0` (Suite 5: `8`), **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
- **FINAL VERDICT:** **100% `[Proved]` SIGNED OFF** (`Lemma 1.0`, `Theorem 1.1`, `Theorem 1.2`, `Corollary 1.3`, `Proposition 1.4`, `Theorem 2.1`, `Corollary 2.2`, `Lemma 2.2`, `Theorem 2.3`, `Corollary 2.4`, `Theorem 3.1`, `Corollary 3.2`; §4 `[Open]` / `[Verified on examples]`).
