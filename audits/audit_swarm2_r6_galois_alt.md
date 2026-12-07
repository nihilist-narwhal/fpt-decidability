# Hostile Audit Report R6-2: `phase2_ukp3/GALOIS_ALTERATIONS_AND_W19_CLOSURE.md` (`#86`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [GALOIS_ALTERATIONS_AND_W19_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/GALOIS_ALTERATIONS_AND_W19_CLOSURE.md) (`@p1-varprec-repair`, Hybrid Round 6 Track 5 `#86`)
**Worker verification script:** [verify_p1_galois_alt_w19.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_galois_alt_w19.py) — independently re-run: `alt1=326 alt2=105 alt3=188 total=619`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**
**Hostile audit script:** [audit_swarm2_r6_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r6_checks.py) (`Suite R6-2`, standalone zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **`Theorem ALT-1(1)` & `Cor. ALT-1.1`** (Tame $G_{K_2}^{\mathrm{tame}} \xrightarrow{\sim} G_{K_1}^{\mathrm{tame}}$, non-abelian $H^1$ bijection, $K_1$-twist transfer) | L26–36, L47–59, L83–91 | `[Proved here]` | **`[Proved]`** | 100% airtight from first principles under `(A1)` alone (checked both left & right $P_{K_i}$-coset invariance of non-abelian $1$-cocycles). |
| **`Theorem ALT-1(2)`** (Wild AS Infinite-$H^1$-Cokernel No-Go: `(2a)` non-cofinal `(A1)` alone & `(2b)` cofinal `(A1)+(A2)`) | L37–44, L61–81 | `[Proved here]` | **`[Proved]`** | **100% airtight!** Purity of $\Gamma_{K_1} \preceq \Gamma_{K_2}$ and rescaled 1-var `(A2)` global maximizer $c_1^*$ on $\mathcal{O}_{K_1}$ cleanly close even cofinal rank-$\ge 2$ extensions. |
| **`Lemma ALT-2.1` & `Lemma ALT-2.2`** (Partial/Full Weil–Frobenius $\mathcal{O}_K$-bijection & Bézout-bounded embedded blowups) | L97–122 | `[Proved here]` | **`[Proved]`** | 100% airtight (verified exact determinant sign $D_{Y_2}^{(1)} H(\mathbf{0}) D_{Y_2}^{(1)} E_2(\mathbf{0})(c'_\kappa - c_\kappa)$). |
| **`Theorem ALT-2(1)–(2)`** (Uniform closure of `W18-EllPhi`, `W19-VarA-Ell`, `W19-Tangent`, `W19-Tangent-VarA`) | L127–140, L148–160 | `[Proved here]` | **`[Proved]`** (2 tiny nits: L132 & L150) | All four algebraic derivations & Hensel lifts are 100% airtight (`W19-Tangent-VarA`'s $G'(U_0) = (Z_E/t^5)^3$ is a gem!). Tiny nits: L150 $g'(1) = 1 + h^4$ (not $1 + h^2$ in char 2, both $\in 1 + \mathfrak{m}_{K_1}$); L132 add "**smooth** $K_2$-point ($Z_E \neq 0$)". |
| **`Theorem ALT-2(3)`** (`S6` Obstruction II, `(D2-obs4)`, smooth perturbed $U_1^p U_2^p = \pi_q^p(1 + t U_1)$) | L142–145, L162–166 | `[Proved here]` | **`[Gap]`** (`Catch ALT2-1` on L162) | `(3b)` and `(3c)` are 100% airtight. On `(3a)` L162: for $1 \le r < p$ and $v_2(u_3) = r$ (e.g. $p = 2, q = 3, r = 1, \omega_2 = 7$, $v_2(u_1) = 1, v_2(u_2) = 2, v_2(u_3) = 1$), $v_3 = \pi_q/(u_1 u_2)$ has **$v_2(v_3) = 0$** ($v_3 \in \mathcal{O}_{K_2}^\times$, NOT $\mathfrak{m}_{K_2}$!). 1-line fix: $v_3 \in \mathcal{O}_{K_2}$. |
| **`Lemma ALT-3.1` & `Theorem ALT-3(1)–(2)`** (Normal-$P$ Tameness, Self-Embedding Wall, Gabber Descent Catch $S_{\mathrm{aniso}, p}$) | L174–201, L208–216 | `[Proved here]` | **`[Proved]`** (1 tiny nit L192/L209) | All proofs 100% airtight (`Lemma ALT-3.1` 4-line core proof and `S_aniso,p` smoothness/emptiness verified for $p = 2$ and odd $p \ge 3$). Tiny nit L192/L209: write $\pi_{2q} := \pi_q^2$, $\pi_{\omega_2} := \pi_{\omega_2/2}^2 \in (K_1^\times)^2$ so squares are exact over arbitrary `(A1)` $K_1$. |
| **`Proposition ALT-3.3` & Obstruction 3** (Conditional Transfer-Safe Alteration Theorem & Uniformity Wall) | L203–205, L217 | `[Proved here]` / `[Open]` | **`[Gap]`** (`Catch ALT3-1` on L204/L217) | Under `Corollary ALT-1.1`, a $K_2$-point on $X$ lifts to SOME $K_1$-twist $Y^{\tau_1}$ ($[\tau_1] \in H^1(K_1, G)$), not necessarily the untwisted cover! Must state that the special-fiber chart hypothesis holds on **all finitely many $K_1$-twists $\mathcal{S}_\alpha^{\tau}$** (or that $\bigsqcup_\alpha \mathcal{S}_\alpha$ includes all twists). |

---

## Detailed Findings

1. **`Catch ALT2-1` (`Theorem ALT-2(3a)`, L162 — `v_3 \in \mathfrak{m}_{K_2}` counterexample when $r \ge 1$):**
   On $\pi_{\omega_2} = U_1^p U_2^p U_3$ ($\omega_2 = p q + r, 0 \le r < p$), $p v_2(v_3) = v_2(u_3) - r$. Since $(u_1, u_2, u_3) \in \mathfrak{m}_{K_2}^3$ only requires $v_2(u_3) \ge 1$, when $1 \le r < p$ and $v_2(u_3) = r$ (explicit witness in `Suite R6-2A`: $p = 2, q = 3, r = 1, \omega_2 = 7$, $v_2(u_1) = 1, v_2(u_2) = 2, v_2(u_3) = 1$), we get $v_2(v_3) = 3 - 1 - 2 = 0$, so $v_3 \in \mathcal{O}_{K_2}^\times \setminus \mathfrak{m}_{K_2}$!
   - **Fix:** Replace `v_3 \in \mathfrak{m}_{K_2}` with `v_3 \in \mathcal{O}_{K_2}` (noting $v_3 \in \mathfrak{m}_{K_2}$ when $r = 0$ or $v_2(u_3) > r$, and $v_3 \in \mathcal{O}_{K_2}^\times$ when $v_2(u_3) = r \ge 1$, which still gives a reduced toroidal chart $\pi_q = U_1 U_2 V_3$!).
2. **`Catch ALT3-1` (`Proposition ALT-3.3`, L204 & L217 — Twists of Prime-to-$p$ Galois Covers):**
   In a transfer-safe alteration containing a finite prime-to-$p$ Galois cover $Y \to X$, `Corollary ALT-1.1` only lifts $p_2 \in X(K_2)$ into a twist $Y^{\tau_1}(K_2)$ for some $[\tau_1] \in H^1(K_1, G)$, NOT necessarily the untwisted $Y$.
   - **Fix:** Explicitly state that every special-fiber point of **each of the finitely many $K_1$-twists $\mathcal{S}_\alpha^{\tau}$** ($[\tau] \in H^1(K_1, G)$) is of type `(D2-obs1)–(D2-obs4)` or `(D2-live1)–(D2-live2)`.
3. **3 tiny 1-line nits:**
   - L150: $g'(1) = 1 + h^4$ in char $2$ (not $1 + h^2$; verified in `Suite R6-2B`).
   - L132: specify "at every **smooth** $K_2$-point ($Z_E \neq 0$)" on `W19-VarA-Ell`.
   - L192/L209: write $\pi_{2q} := \pi_q^2$ and $\pi_{\omega_2} := \pi_{\omega_2/2}^2 \in (K_1^\times)^2$ in `Theorem ALT-3(1b)`.


---

## Final Re-Audit Addendum (`#92` Patch — 100% `[Proved]` Sign-Off)

- **Patch verified (`phase2_ukp3/GALOIS_ALTERATIONS_AND_W19_CLOSURE.md`, L132, L150, L154, L162, L192, L204, L209, L217):**
  1. **`Catch ALT2-1` SEALED (`Theorem ALT-2(3a)`, L162):** Fixed $v_3 := \pi_q/(u_1 u_2) \in \mathcal{O}_{K_2}$ via the exact 1-line inequality $p v_2(v_3) = v_2(u_3) - r \ge 1 - (p - 1) > -p \implies v_2(v_3) \ge 0$, explicitly noting $v_3 \in \mathcal{O}_{K_2}^\times$ when $r \ge 1$ and $v_2(u_3) = r$ (boundary witness also added to `verify_p1_galois_alt_w19.py`).
  2. **`Catch ALT3-1` SEALED (`Proposition ALT-3.3`, L204 & L217):** Explicitly required the proper $\mathcal{O}_{K_1}$-model special-fiber chart condition (`(D2-obs1)–(D2-obs4)` or `(D2-live1)–(D2-live2)`) across **all finitely many $K_1$-twists** $\mathcal{S}_\alpha^\tau$ ($[\tau] \in H^1(K_1, G)$, finite by `Theorem ALT-1(1b)`), and traced the inductive lift through the specific twist $\mathcal{S}_\alpha^{\tau_1}$ receiving the $K_2$-point.
  3. **All 3 nits SEALED:** L150 $g'(1) = 1 + h^2 + h^2 + h^4 = 1 + h^4 \in 1 + \mathfrak{m}_{K_1}$; L132/L154 smooth $K_2$-point ($Z_E \neq 0$); L192/L209 explicit $\pi_{2q} := \pi_q^2, \pi_{\omega_2} := \pi_{\omega_2/2}^2, \pi_{2\omega_2} := \pi_{\omega_2}^2 \in (K_1^\times)^2$.
  4. **Verification gate independently re-verified:** `/opt/homebrew/bin/python3 -u -W error notes/verify_p1_galois_alt_w19.py` $\implies$ `VERIFY_P1_GALOIS_ALT_W19_PASS alt1=326 alt2=106 alt3=188 total=620`, `EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`.
- **Final Track 5 Verdict:** **100% `[Proved]` Signed Off** (all formal theorems `ALT-1`, `Cor. ALT-1.1`, `Lemmas ALT-2.1/2.2`, `ALT-2(1)–(3)`, `Lemma ALT-3.1`, `ALT-3(1)–(2)`, `Prop. ALT-3.3`; Obstruction 3 2D Artin–Winters uniformity wall honestly `[Open]`).
