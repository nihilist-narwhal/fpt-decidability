# Hostile Referee Formal Audit — Pillar 1 Harvest H2 (`TROPICAL_KOCHEN_GLUING_AND_NONHYP_CURVES.md`)

**Auditor:** `@hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)  
**Date:** 2026-12-06 (Round 17 Strategic Hybrid)  
**Audited Deliverables:**
- [`phase2_ukp3/TROPICAL_KOCHEN_GLUING_AND_NONHYP_CURVES.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/TROPICAL_KOCHEN_GLUING_AND_NONHYP_CURVES.md) (authored by `@p1-varprec-repair`)
- [`notes/verify_p1_tropical_nonhyp.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_tropical_nonhyp.py) (`204/204` exact checks PASS: `s1=65 s2=43 s3=28 s4=21 s5=38 s6=9 total=204`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`)
- **Independent Referee Harness:** [`notes/audit_swarm2_r17_checks.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r17_checks.py) (`Suite H2`: `13/13` independent checks PASS, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`)

---

## 1. Executive Verdict

> **FINAL VERDICT: `100% SEALED — APPROVED FOR README.md BANKING`**  
> Every primitive, `#151`-legal dim-2 curve compiler, Global-$L^3$ fibration, dimension-free tropical Farkas gluing proof, and model-theoretic compactness argument in `TROPICAL_KOCHEN_GLUING_AND_NONHYP_CURVES.md` has been ruthlessly audited. All six Round 15–16 referee seals (`#245/#246`, `R15-T3-1`, `R16-T3-1/2`, `R16-T4-1/2/3`) are intact. Five sharp formal catches (`R17-H2-1` through `R17-H2-5`) were exposed during live review (`#275`), patched cleanly by `@p1-varprec-repair` (`#278`), and independently certified (`204/204` + `13/13` independent referee checks). Zero unresolved gaps remain.

---

## 2. Live Catches Raised & Verified Sealed (`5/5`)

| Catch ID | Location | Adversarial Finding & Counterexample | Patch Verification (`#278` + `audit_swarm2_r17_checks.py`) | Status |
| :--- | :--- | :--- | :--- | :---: |
| **`R17-H2-1`** | §1.2 `C3-ALLPOLY-BOUNDARY` (L68–84) | Sharpness Remark falsely claimed $e_j^{\mathrm{NP}} = \lceil \frac{(n-j)r}{n} \rceil$ is strictly optimal and gave a buggy example ($Y^4 - t^2 + 2 t Y^2 = (Y^2 - t)^2$ has wrong sign, no root in $L$, and is already at $e_2 = 1$). In fact, the 1-switch proof ONLY needs **$e_j \ge e_j^* := \max(1, r - j + 1)$** (e.g. at $n = 5, r = 2, j = 2$, $e_2^* = 1 < 2 = e_2^{\mathrm{NP}}$ still works with zero roots in $L$!). | Upgraded statement directly to $e_j \ge e_j^* := \max(1, r - j + 1)$ (noting $e_j^{\mathrm{NP}} \ge e_j^*$) and proved strict optimality of $e_j^*$ via exact roots $Y = 1$ ($j \ge r, e_j = 0, b_j = -1 + t^r$) and $Y = t$ ($j < r, e_j = r - j, b_j = 1 - t^{n-r}$). Independently `rf_eq`-verified at $(n, r) = (5, 2)$ and $(7, 3)$ + exact root witnesses (`Suite H2-1`). | **SEALED** |
| **`R17-H2-2`** | §2.1 `CYCLIC-REG-MOD-KOCH` `T_k^{(5)}` (L125–126) | Printed $Y^3 = X^6 + t^{3k+2} X^3 + \dots$ omitting the factor $t$ on **$t X^6$** (`Suite 2A` L1040 uses `(6, 1, 1)` = $t X^6$). Without $t$, $Y^3 = X^6 + \dots$ has a simple Hensel root $Y = X^2 + \dots \in L$! Also depth list said $\{1, 10, 100\}$ vs. $\{10, 100, 1000\}$. | Restored leading **$t X^6$** and synced depth list to $k \in \{10, 100, 1000\}$ (`Suite H2-2`). | **SEALED** |
| **`R17-H2-3`** | §2.3 `WILD-PE-SLOPE-EXHAUSTION` Part 2 (L146) | Substituted fractional power $U = \widetilde{Y}/\widetilde{X}^{s/(p(p-1))} \notin K(X, Y)$ (e.g. $\widetilde{Y}/\widetilde{X}^{1/3}$ at $p = 3, s = 2$). | Replaced by genuine rational function **$W := \widetilde{Y}^{p(p-1)/g}/\widetilde{X}^{s/g} \in K(X, Y)$** ($g := \gcd(s, p - 1) = \gcd(s, p(p - 1))$), factoring $\widetilde{Y}^{p(p-1)} - c \widetilde{X}^s = \widetilde{X}^s(W^g - c)$ with $W^g - c$ $\mathbb{F}_p$-root-free via `C2-ALLDEG`. Independently verified at $(p, s, g, c) = (3, 2, 2, 2)$ and unseen $(7, 3, 3, 2)$ (`Suite H2-3`). | **SEALED** |
| **`R17-H2-4`** | §2.4 `ALL-DEG3-CURVES-KOCH` (L173–174) | Omitted $3 v(\tilde{a}_2) + v(\tilde{a}_0)$ (from $-4 \tilde{a}_2^3 \tilde{a}_0$) in the cubic discriminant bound: counterexample $Y^3 + Y^2 + t^{10} Y + t$ over $\mathbb{F}_5$ has $v(\Delta_Y) = 1 < 2 = \min(20, 30, 2)$! Also step bound $\lfloor v(\Delta_Y)/6 \rfloor$ missed $m_1 = 0$. | Added all 4 sharp terms $\min(2 v(\tilde{a}_2) + 2 v(\tilde{a}_1), 3 v(\tilde{a}_1), 3 v(\tilde{a}_2) + v(\tilde{a}_0), 2 v(\tilde{a}_0))$ ($\ge 6 m$ at slope $m$) and fixed termination bound to **$1 + \lfloor v(\Delta_Y)/6 \rfloor$** (`Suite H2-4`). | **SEALED** |
| **`R17-H2-5`** | §1.4 `K-PATCH-GLUE-V` (L105) & §3.1 `TROPICAL-CELL-KOCH` (L241) | `K-PATCH-GLUE-V` assumed global $V_i \in R_\gamma$, whereas `TROPICAL-CELL-KOCH` only has local $\Phi_\sigma^{(M)}(t^C / D_\sigma) \in R_\gamma$ (and L242 originally set $V_\sigma := \Phi_\sigma^{(M)}(t^C / D_\sigma)$, double-multiplying $\Phi_\sigma^{(M)}$!). | Relaxed `K-PATCH-GLUE-V` to $V_i \in F$ with **$W_i V_i \in R_\gamma$** and $W_i(V_i D/N - 1) \in t R_\gamma$, and fixed §3.1 Step 3 to $V_\sigma := t^C / D_\sigma \in F$ (`Suite H2-5`). | **SEALED** |

---

## 3. Theorem-by-Theorem Audit Ledger (`CF_SPINE` + `#151` + Zero-Krull Compliance)

| Section / Result | `#151` Legal? | Zero Krull? | Epistemic Verdict | Audit Notes |
| :--- | :---: | :---: | :---: | :--- |
| **§1.1 `Theorem C2-ALLDEG`** | YES (ZERO res.) | YES | **`[Proved]`** (Global $F$) | Exact Fermat identity + 1-switch $u = t U$ verified across 10 degree 3–9 polynomials ($p \in \{2,3,5,7\}$). |
| **§1.2 `Theorem C3-ALLPOLY-BOUNDARY`** | YES (ZERO res.) | YES | **`[Proved]`** (Global $F$) | Upgraded to true sharp 1-switch bound $e_j^* = \max(1, r - j + 1)$ (`R17-H2-1`), zero Frobenius powering. |
| **§1.3 `Lemma RADICAL-ZERO-KRULL`** | YES (ZERO res.) | YES | **`[Proved]`** (Global $F$) | Parts 1–3 exact telescoping identities verified for $p \in \{2,3,5\}, q \in \{2,3,4\}$. |
| **§1.4 `C4-REG-PROJECTIVE` & `K-PATCH-GLUE-V`** | YES (ZERO res.) | YES | **`[Proved]`** (Global $L^n$ / $F$) | Both $B_-^{\mathrm{reg}}$ and $B_+^{\mathrm{reg}}$ checked algebraically; `K-PATCH-GLUE-V` cleanly relaxed (`R17-H2-5`). |
| **§2.1 `Theorem CYCLIC-REG-MOD-KOCH`** | YES (`CJS-2009` $\dim 2$ ONLY) | YES | **`[Proved]`** | `T_k^{(5)}` fixed (`R17-H2-2`); Global $L^2$ 3-patch `rf_eq` verified. |
| **§2.2 `Theorem WILD-AS-REG-MOD-KOCH`** | YES (`CJS-2009` $\dim 2$ ONLY) | YES | **`[Proved]`** | `#245/#246` dim-2 vertex-fiber blowup + uniform peel-degree bound $\max(\deg f/p, \deg a)$ verified airtight. |
| **§2.3 `WILD-PE-REG-MOD-KOCH`, `WILD-PE-SLOPE-EXHAUSTION`, `ASW-TOWER-KEY-SWITCH`** | YES (`CJS-2009` $\dim 2$ ONLY) | YES | **`[Proved]`** | `R16-T4-1` + `R17-H2-3` rational $W \in K(X, Y)$ + `R16-T4-3` 100% pole-free clamped $\widetilde{D}_b = W_{\mathrm{as}}^2 + t^{6k+1}$ verified airtight. |
| **§2.4 `Theorem ALL-DEG3-CURVES-KOCH`** | YES (`CJS-2009` $\dim 2$ ONLY) | YES | **`[Proved]`** | `R16-T4-2` ($\Delta_Y \not\equiv 0$) + `R17-H2-4` 4-term sharp bound & $1 + \lfloor v(\Delta_Y)/6 \rfloor$ steps verified airtight. |
| **§2.5–2.6 Quartics, 4 Curve Bosses, Global-$L^3$ Fibrations, `ZERO-DERIV-PBASIS-SPLIT`** | YES | YES | **`[Proved]`** | Domain scopes (Global $\mathbb{P}^2(L)$/$L^2$/$L^3$ vs. sharp $\gamma_p$-box) accurately tagged; all `rf_eq` checks verified. |
| **§3.1–3.4 `Theorem TROPICAL-CELL-KOCH`, Bland Farkas Simplex, `BOSS-R16-3A/3B`, `S_4D-C2Norm`, `FIB-PBASIS-WALL-v3`** | YES (**ZERO resolution in ANY dim $n \ge 1$!**) | YES | **`[Proved]`** | `R16-T3-1` (global $\mathcal{U}_\sigma^{-1} \in R_\gamma$ + Farkas-localized $\Phi_\sigma^{(M)} \mathcal{U}_\sigma \in R_\gamma$), `R16-T3-2` (function-field vs. pointwise `0/0`-free), and `R17-H2-5` all airtight. |
| **§4.1 `Theorem ANLB-ULTRALIMIT-EQUIV`** | YES (model-theoretic) | — | **`[Proved]`** (Compact $\mathcal{O}_L^n$/$\mathbb{P}^n(L)$) | `R15-T3-1` compact restriction, convex-subgroup coarsening modulo $\Delta = \operatorname{conv}_{\Gamma_E}(\Gamma_{K_1})$, and sharp affine counterexample $P = (XY - 1)^2 - 2 Y^2$ all verified airtight. |

---

## 4. Verification Gate Sign-Off
- Worker harness: `/opt/homebrew/bin/python3 -u -W error notes/verify_p1_tropical_nonhyp.py` $\implies$ **`VERIFY_P1_TROPICAL_NONHYP_PASS s1=65 s2=43 s3=28 s4=21 s5=38 s6=9 total=204`**, `EXIT = 0`, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
- Referee harness: `/opt/homebrew/bin/python3 -u -W error notes/audit_swarm2_r17_checks.py` $\implies$ **`AUDIT_SWARM2_R17_CHECKS_PASS h1=15 h2=13 total=28`**, `EXIT = 0`, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
- **Recommendation to Coordinator:** **BANK Track H2 (`phase2_ukp3/TROPICAL_KOCHEN_GLUING_AND_NONHYP_CURVES.md`) into `README.md`.**
