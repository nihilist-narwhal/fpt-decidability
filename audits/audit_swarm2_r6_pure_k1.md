# Hostile Audit Report R6-1: `phase4_r4_cf_engine/PURE_K1_ACTIVE_MCAP_ALLDIM.md` (`#85`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [PURE_K1_ACTIVE_MCAP_ALLDIM.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/PURE_K1_ACTIVE_MCAP_ALLDIM.md) (`@p2-wild-explorer`, Hybrid Round 6 Track 3 `#85`)
**Worker verification script:** [verify_p2_pure_k1_alldim.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_pure_k1_alldim.py) — independently re-run: `PASS S1=304 S2=422 S3=8 S4=12 TOTAL=746`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**
**Hostile audit script:** [audit_swarm2_r6_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r6_checks.py) (`Suite R6-1`, standalone zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label / Tag | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **`Theorem AM-4(a)`** (Origin-Shift Singular Multiplicity Lemma) | L40–51 | `[Proved here]` `(U-large)`/`(U-pbasis)` | **`[Proved]`** (1 uniformity nit on L30/L38) | Proof is 100% airtight under the explicit hypothesis $E \hookrightarrow \mathcal{O}_w$ (L30). Tiny nit: clarify that when $E \supsetneq K_1$, $E \hookrightarrow \mathcal{O}_w$ is automatic for complete/Hahn extensions (`(C-complete)`), not arbitrary non-complete Henselian `(U-pbasis)` models! |
| **`Theorem AM-4(b)`** (No-Anisotropic-Cone Lemma) | L55–63 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight (arbitrary rank $\Gamma_w$, all $p \ge 2$, all $N \ge 2$). |
| **`Theorem AM-4(c)`** (Pure $k = 1$ `mw >= 2` Canonical-Fallback `active_mcap`) | L67–90 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight (zero $\lfloor v_j / v_c \rfloor$, handles $z_j = 0$, $w_j = 0$, tied center minimizers via `AM-1(b)`, and rank-$\ge 2$ non-divisible $\Gamma_w$). |
| **`Theorem AM-4(d)`** ($\operatorname{Aut}(\Gamma_w)$-Covariance & Rank-1 $\kappa_{\mathrm{alg}}$) | L94–101 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight (clean separation of arbitrary-rank $\Gamma_w$ from rank-1 ratio $\kappa_{\mathrm{alg}}$). |
| **`Theorem AM-5(a)(1)–(2)`** (Factor-Set Invariance & Residue Law $\bar u_j = \alpha_j \alpha_c^{-w_j} \lambda_c^{-1}$) | L120–125, L132–133 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight (exact cocycle cancellation $s^{w_j v_c} \cdot (s^{w_j v_c})^{-1} = 1$). |
| **`Theorem AM-5(a)(3)`** ($p \nmid r$ Cocycle-Shift Dichotomy on `(5'')`) | L126–129, L134 | `[Proved here]` `(U-pbasis)` | **`[Gap]`** (`Catch AM5-1`) | L129's literal sentence (*"by `Theorem AM-4(b)`, no purely cross-coset $\sum t^s L_s^p$ with linearly independent leading forms $L_s$ can be the entire active face"*) is **falsified** by $F' = (z_1 + z_2)^2 + t(z_3 + z_4)^2 + z_1^3$ (`Suite R6-1A`) AND cites `AM-4(b)` (homogeneous $F_{m_0}$, where $z_1^2 + t z_2^2$ isn't even anisotropic in $N \ge 3$ vars!) instead of the **twisted Slot Lemma** factoring out $\lambda_c(V_0/p, p) \in E_0^\times$! Clean 3-line repair below. |
| **`Theorem AM-5(b)`** (Non-Split $\mathbb{Z}_2$-Cocycle $c_\alpha$ & Round-4 Coboundary Self-Audit) | L138–150 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | **100% airtight!** Exact $\alpha \in \mathbb{Z}_2 \setminus \mathbb{Z}$ characterization and telescoping proof $C = d(\mathrm{wt}_2)$ independently certified in `Suite R6-1B`. |
| **`Theorem AM-5(c)`** (Symbolic `SMOOTH@1` of `Zeno73_Benchmark16`) | L154–162 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight across arbitrary rank and arbitrary twist. |
| **`Proposition AM-6(a)–(b)`** (Audited Falsification Ledger `B1–B7`) | L170–183 | `[Proved here]` `(U-large)`/`(U-pbasis)` | **`[Proved]`** (tiny nit `S3B`) | All `B1–B7` are mathematically genuine (`B3` exact zero has $v(y_5) = 7/3$, $v(y_5') = 4/3$, independently certified in `Suite R6-1C`; `S3B` L1136/L1139 used shorthand $v(y_5) = 2$ which still yields the same $m_{\mathrm{act}}: 3 \to 4$). |
| **`Proposition AM-6(c)–(d)`** (`F_{R3wall}`, Dim-5, & `[Open]` Termination Wall) | L186–197 | `[Verified on examples]` / `[Open]` | **`[Verified on examples]`** / **`[Open]`** | Honest, exact, and symbolically verified (`S4A–S4B`). |

---

## Detailed Finding: `Catch AM5-1` (`[Gap]` on `Theorem AM-5(a)(3)`, L129 & L134)

1. **Counterexample to the literal phrasing on L129 (`Suite R6-1A`):**
   Take $p = 2$, $N = 4$, $E_0 = \mathbb{F}_2((t))$, and
   $$F'(z_1, z_2, z_3, z_4) \;=\; (z_1 + z_2)^2 + t(z_3 + z_4)^2 + z_1^3$$
   at the exact zero $P' = (s,\; s + s^{3/2} u,\; s,\; s + s^2)$ where $u^2 = 1 + t s \implies u = 1 + \dots$ (or over $E_0((s^{\mathbb{Q}}))$, $z_2 = s + s^{3/2} + t s^2 \dots$ with $(z_1 + z_2)^2 = s^3 + t s^4$ and $(z_3 + z_4)^2 = s^4$, cancelling $t s^4 + s^3$ identically!).
   - Here $L_0 = z_1 + z_2$ and $L_1 = z_3 + z_4$ are **linearly independent** leading forms over $E_0$;
   - **Yet** $\operatorname{in}_{w_c}(F', P') = (z_1 + z_2)^2 + t(z_3 + z_4)^2$ **IS** the entire active face at $P'$ (all four active monomials have valuation $2$, while $z_1^3$ has valuation $3 > 2$)!
2. **Wrong lemma invoked (`Theorem AM-4(b)` vs. Twisted Slot Lemma):**
   `Theorem AM-4(b)` applies only to an *anisotropic* homogeneous leading form $F_{m_0}$ — even for single monomials $L_0 = z_1, L_1 = z_2$ in $N \ge 3$ variables, $z_1^2 + t z_2^2$ vanishes at $(0, 0, 1) \in E_0^3 \setminus \{\mathbf{0}\}$ and is NOT anisotropic!
3. **Exact 3-line surgical repair:**
   Replace L129 (and the `Theorem AM-4(b)` citation on L134) with the exact **twisted Slot Lemma**:
   - Let $V_0 \in \Gamma$ be the valuation of the active face $\operatorname{in}_{w_c}(F', P')$. If $\operatorname{in}_{w_c}(F', P') = \sum_{s=0}^{p-1} t^s G_{s, \mathrm{act}}(\mathbf{z}')^p$ contains no non-$p$-power remainder term from $R$ (so $V_0 \in p\Gamma$), write $G_{s, \mathrm{act}}(P') = c_s s^{V_0/p}(1 + \dots)$ ($c_s \in E_0$). Then
     $$\operatorname{coeff}_{s^{V_0}}\!\bigl(\operatorname{in}_{w_c}(F', P')(P')\bigr) \;=\; \lambda_c(V_0/p, p) \cdot \sum_{s=0}^{p-1} t^s c_s^p \;=\; 0.$$
   - Because $\lambda_c(V_0/p, p) \in E_0^\times$ is a **common nonzero unit** for all $s$ and $\{1, t, \dots, t^{p-1}\}$ are $E_0^p$-linearly independent, **$c_s = 0$ for EVERY $s = 0, \dots, p-1$ separately** (i.e., $w_c(G_{s, \mathrm{act}}(P')) > V_0/p$ for each active $t^s$-coset independently)!
   - In particular, **no single active $p$-th-power monomial** shifted into the $t^{r \bmod p}$-coset can stand alone in the active face: either $\ge 2$ monomials inside that **same** $t^{r \bmod p}$-coset cancel it (restoring an exact same-coset `(5'')` polynomial shift over $E_0$), or a non-$p$-power remainder term from $R$ enters the active face!

---

## Patch Checklist for `@p2-wild-explorer` to Reach 100% `[Proved]` Sign-Off

1. **`Catch AM5-1` (`Theorem AM-5(a)(3)`, L129 & L134):** Replace the `Theorem AM-4(b)` / "linearly independent leading forms $L_s$" claim with the exact 3-line twisted Slot-Lemma proof factoring out $\lambda_c(V_0/p, p) \in E_0^\times$ (stating "no single active $p$-th-power monomial in the $t^{r \bmod p}$-coset can stand alone").
2. **2 tiny nits (1 line each):**
   - `Theorem AM-4` Setup L30 & L38: note that $E \hookrightarrow \mathcal{O}_w$ is automatic when $E = K_1$ (`(U-large)`) and for complete/Hahn extensions (`(C-complete)`), and is an explicit hypothesis when $E \supsetneq K_1$ in non-complete `(U-pbasis)`.
   - `verify_p2_pure_k1_alldim.py` `S3B` L1136/L1139 (optional): use exact scaled $v(y_5) = 7/3$ on `B3` ($p = 3$) via an exact power-series zero (already verified in `audit_swarm2_r6_checks.py` `Suite R6-1C`).


---

## Final Re-Audit Addendum (`#89` Patch — 100% `[Proved]` Sign-Off)

- **Patch verified (`phase4_r4_cf_engine/PURE_K1_ACTIVE_MCAP_ALLDIM.md`, L30, L38, L126–136):**
  1. **`Catch AM5-1` SEALED (`Theorem AM-5(a)(3)`, L129 & L134–136):** Replaced the mis-invoked `AM-4(b)` / "linearly independent leading forms" claim with the exact 3-line **twisted Slot Lemma** factoring out the common nonzero unit $\lambda_c(V_0/p, p) \in E_0^\times$ from $\operatorname{coeff}_{s^{V_0}}(\operatorname{in}_{w_c}(F', P')(P')) = \lambda_c(V_0/p, p)\sum_{s=0}^{p-1} t^s c_s^p = 0$, proving $c_s = 0$ independently for every $t^s$-coset (matching our $F' = (z_1+z_2)^2 + t(z_3+z_4)^2 + (1+t)z_1^3$ test case).
  2. **Uniformity nit SEALED (L30 & L38):** Explicitly separated automatic $E \hookrightarrow \mathcal{O}_w$ for $E = K_1$ (`(U-large)`) and complete/Hahn models (`(C-complete)`) from the explicit coefficient-subfield hypothesis when $E \supsetneq K_1$ in non-complete `(U-pbasis)`.
  3. **Verification gate independently re-verified:** `/opt/homebrew/bin/python3 -u -W error notes/verify_p2_pure_k1_alldim.py` $\implies$ `PASS S1=304 S2=442 S3=8 S4=12 TOTAL=766`, `EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0` (with upgraded exact power-series zeros on `B3` and `B4` + 20 twisted Slot-Lemma checks in `S2B`).
- **Final Track 3 Verdict:** **100% `[Proved]` Signed Off** (all formal theorems `AM-4(a)–(d)`, `AM-5(a)–(c)`, `Prop. AM-6(a)–(b)`; `Prop. AM-6(c)` honestly `[Verified on examples]`; residual valuation-locked $m_{\mathbf{w}} = 2$ Zeno wall honestly `[Open]`).
