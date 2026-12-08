# Hostile Audit: L12 Endgame Shortcut & Unaudited Core-Spine Theorems

*Status: independent hostile audit, 2026-12-08. Checks the **L12** decidability shortcut from `ROUTE_A_BRIDGE.md`, gap **G5** (relative algebraic closure), and the unaudited campaign results **S1**, **S2**, **HP-3**, **F4**, **T16**, and **P18(4)**.*

---

## 0. Executive Summary

| Item | Source | Verdict | Key Finding |
|---|---|---|---|
| **L12** (MC + ADF $\exists$-dec $\Rightarrow$ full dec) | `ROUTE_A_BRIDGE.md` §3 | **VALID** | Standard, airtight, and **bypasses Kuhlmann Open Problem 6** ($\mathbb{F}_p(t)^h \preceq \mathbb{F}_p((t))$). $\mathcal{O}$ and $\neg\mathcal{O}$ are both $\exists$-definable in $\mathcal{L}_{\mathrm{ring}}\cup\{t\}$ over (A1), so language matches ADF Cor. 1.6. |
| **G5** ($K_1$ rel. alg. closed in $K_2$) | `ROUTE_A_BRIDGE.md` §4 | **PROVED** | $\mathbb{Z}$-group inclusion preserving minimal positive element $1 = v(t)$ is automatically pure; combined with defectlessness, $k = \mathbb{F}_p$, and Lemma L (separability), $[K_1(\alpha):K_1] = ef = 1$. |
| **S1** (Guard elimination) | `SURFACE_TRANSFER_AND_A5_DIM2.md` §1 | **PASS** | Lemma S1.1 and Theorem S1(1)–(3) are completely airtight under (A1). |
| **S2** (Non-cofinal `(R4)` bridge) | `SURFACE_TRANSFER_AND_A5_DIM2.md` §2 | **PASS** (relies on F4) | S2(1)–(3) are airtight, assuming F4 ($E = K_2 w \models \text{(A1)–(A4)}$). Note: `(A5)` is kept on $K_1$ only. |
| **HP-3** (Split & All-$D$ bridge) | `HALF_PREC_T1_AND_ALLN_BRIDGE.md` §3 | **PASS** (README bug confirmed) | Both Part 1 (interior emptiness) and Part 2 ($\mathcal{H}_n^{\mathrm{plain,cof}} + \text{(R4)}_n \Rightarrow \mathrm{UKP}_n$) are airtight. README misstates HP-3 as an equivalence $\mathcal{H}_D^{\mathrm{cof}} \iff \mathrm{UKP}_{D+1}$. |
| **F4** ($E = K_2 w \models \text{(A1)–(A4)}$) | `SOLVABILITY_TRANSFER_FOLLOWUP.md` §4 | **PASS WITH 1 SCOPE FLAG** | (A1), (A2), finite-box (A3), and normalized (A4) are airtight (the trace form on finite étale $L/E$ is non-degenerate over $E$, so Hensel over $\mathcal{O}_w$ works). **Flag:** line 143 proves unbounded-input exact-output (A3) only for **1** exact output ($m = 1$), not general $m \ge 2$ exact outputs. |
| **P18(4)** (Master $\mathrm{UKP}_n$ bridge) | `ADDENDUM_L4_P17_P18.md` §3 | **FAIL — 2 CRITICAL GAPS** | **(1) False resolution-free claim:** Rabinowitsch $z g(\mathbf{x}) = 1$ introduces $z$ of valuation $-v(g(\mathbf{x}))$; for non-cofinal $K_1 \subseteq K_2$ with $v_2(g(\mathbf{x}_2)) > \Gamma_{K_1}$, $(\mathbf{x}_2, z)$ **cannot** be scaled into $\mathcal{O}_{K_2}^n$ over $K_1$! Thus $\forall n\,\mathrm{UKP}_n + \text{(A2)}$ gives only *cofinal* transfer, NOT arbitrary embeddings without `(R4)`. **(2) Unproved completeness:** asserts $\mathbb{F}_p(t)^h \models T_{\mathrm{imp}}$ without proof (would settle Kuhlmann OP 6). **Replace P18(4) with L10 + S2 + L12.** |
| **T16** (Char-2 cubic / deg-4 $\mathrm{UKP}_2$) | `CORE_SPINE_T1_TO_T16.md` §1–2 | **INCOMPLETE / SKIP** | Only Proof Summaries (not full proofs); self-logged unfixed Laurent gap in Subcase 2A ($j_1 < r$); depends on unaudited T7–T15. **Not needed** on the Route A (Pillar 1 + Pillar 2 + L10 + L12) path. |

---

## 1. Verification of the L12 Shortcut & Gap G5

### Theorem (L12 — Valid)
Let $\mathcal{L} = \mathcal{L}_{\mathrm{val}} \cup \{t\}$. Suppose $T$ is an r.e. $\mathcal{L}$-theory such that:
1. $(\mathbb{F}_p((t)), t) \models T$;
2. $T$ is model complete;
3. $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ is decidable in $\mathcal{L}_{\mathrm{ring}} \cup \{t\}$ (e.g., via ADF Cor. 1.6 conditional on F-finite resolution).

Then $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **decidable** (without assuming completeness of $T$ or $\mathbb{F}_p(t)^h \models T$).

*Proof.*
- **Language translation ($\mathcal{L}_{\mathrm{val}} \to \mathcal{L}_{\mathrm{ring}}$):** Fix $\ell = 2$ if $p \ge 3$, $\ell = 3$ if $p = 2$. By `Theorem S1(1)` (verified below), in every model of (A1):
  $$x \in \mathcal{O} \;\Longleftrightarrow\; \exists y\,(y^\ell = 1 + t x^\ell), \qquad x \notin \mathcal{O} \;\Longleftrightarrow\; \exists y, z\,(t x z = 1 \wedge y^\ell = 1 + t z^\ell).$$
  Hence both $\mathcal{O}$ and $\neg\mathcal{O}$ are existentially definable in $\mathcal{L}_{\mathrm{ring}} \cup \{t\}$, so every existential $\mathcal{L}$-sentence $\psi$ effectively translates to an equivalent existential $\mathcal{L}_{\mathrm{ring}} \cup \{t\}$-sentence $\psi_{\mathrm{ring}}$.
- **Decision procedure:** Given any $\mathcal{L}$-sentence $\varphi$, enumerate all first-order proofs from $T$ (possible since $T$ is r.e.) until a proof of $\varphi \leftrightarrow \psi$ is found with $\psi$ existential. By model completeness of $T$ and Gödel's completeness theorem, this search always terminates. Since $(\mathbb{F}_p((t)), t) \models T$, $\varphi$ holds in $(\mathbb{F}_p((t)), t)$ iff $\psi_{\mathrm{ring}}$ holds, which is decided by (3). $\blacksquare$

### Lemma (G5 — Relative algebraic closure under (A1))
Let $K_1 \subseteq K_2$ be models of `(A1)` (henselian, defectless, residue field $\mathbb{F}_p$, $\mathbb{Z}$-group value group with minimal positive element $v(t) = 1$, $p$-basis $\{t\}$). Then $K_1$ is relatively algebraically closed in $K_2$.

*Proof.* First, $\Gamma_1$ is pure in $\Gamma_2$: let $\gamma \in \Gamma_1$ and $\gamma = n\gamma_2$ ($\gamma_2 \in \Gamma_2$, $n \ge 1$). In the $\mathbb{Z}$-group $\Gamma_1$, write $\gamma = n\delta + r \cdot 1$ with $\delta \in \Gamma_1$ and $0 \le r < n$. Then $n(\gamma_2 - \delta) = r \cdot 1$. If $r > 0$, then $\gamma_2 - \delta > 0$, so $\gamma_2 - \delta \ge 1$ (since $1 = v(t)$ is minimal positive in $\Gamma_2$), giving $n(\gamma_2 - \delta) \ge n > r$, contradiction. Thus $r = 0$ and $\gamma = n\delta \in n\Gamma_1$.

Now let $\alpha \in K_2$ be algebraic over $K_1$. Since $K_2/K_1$ is separable (Lemma L, $p$-basis $\{t\}$), $\alpha$ is separable over $K_1$. Because $K_1$ is henselian and defectless, $[K_1(\alpha):K_1] = e \cdot f$. Both residue fields are $\mathbb{F}_p$, so $f = 1$. Since $\Gamma_2/\Gamma_1$ is torsion-free, $e = 1$. Hence $[K_1(\alpha):K_1] = 1$, i.e. $\alpha \in K_1$. $\blacksquare$

---

## 2. Detailed Audit of S1, S2, HP-3, F4, P18(4), T16

### 2.1 Theorem S1 (`SURFACE_TRANSFER_AND_A5_DIM2.md` §1) — PASS
- **Lemma S1.1:** Smooth $Y/K_1$ $\implies$ connected component $C \ni y_2$ is smooth, normal, integral. Algebraic closure $L$ of $K_1$ in $K_1(C)$ is integral over $K_1$, hence $L \subseteq \mathcal{O}_{C, x}$ for all $x \in C$, so $y_2$ gives $L \hookrightarrow K_2$, hence $L = K_1$ by G5. Smoothness gives $K_1(C)/K_1$ separable, hence $C$ geometrically integral. **Airtight.**
- **Theorem S1(1)–(3):** Pointwise equivalence $v(f) \ge 0 \iff \exists T\,(T^\ell = 1 + t f^\ell)$ holds in all `(A1)` models ($\Leftarrow$ uses only $\mathbb{Z}$-group minimal positive element $1$ and $\ell \ge 2$; $\Rightarrow$ uses Hensel and $p \nmid \ell$). Excising polar loci, $\{h_r = 0\}$, and $\{1 + t f_s^\ell = 0\}$ preserves $p_2 \in Z^{\circ\circ}(K_2)$ and makes $Z_{\mathrm{guard}} \to Z^{\circ\circ}$ finite étale (diagonal Jacobian $\ell T_s^{\ell - 1} \neq 0$). Applying Lemma S1.1 to the connected component $C_{\mathrm{guard}} \ni (p_2, \mathbf{T}_2)$ gives $\mathcal{H}_D^{\mathrm{guarded}} \iff \mathcal{H}_D^{\mathrm{plain}}$. **Airtight.**

### 2.2 Theorem S2 (`SURFACE_TRANSFER_AND_A5_DIM2.md` §2) — PASS (conditional on F4)
- **S2(1):** $E/K_1$ separable via F4 ($p$-basis $\{t\}$); relative algebraic closure of $K_1$ in $E$ via Hensel for the coarsening $w$ (coarsening of henselian is henselian) + G5. **Airtight.**
- **S2(2):** Applies S1 to get $C_{\mathrm{guard}}$, then `(R4)_D` to get $C_{\mathrm{guard}}(E) \neq \emptyset$, then S1(1)($\Leftarrow$) in $(E, v_E)$ (using $E \models \text{(A1)}$ from F4) to recover all fine guards even when $w(h_r(p_2)) > 0$ or $w(B_i(p_2)) > 0$. **Airtight**, noting that the equivalence $\mathcal{H}_D^{\mathrm{guarded,gen}}(T_{\mathrm{imp}}^{(1\text{–}4)}) \iff \mathcal{H}_D^{\mathrm{plain,cof}}(T_{\mathrm{imp}}^{(1\text{–}4)})$ depends on F4 for $E \models \text{(A1)–(A4)}$.
- **S2(3):** Cofinal vacuum ($w$ trivial, $E = K_2$). **Airtight.**

### 2.3 Theorem HP-3 (`HALF_PREC_T1_AND_ALLN_BRIDGE.md` §3) — PASS
- **Part 1:** Both odd-$p$ ($Z^p - a_0 Z + t^{r_0} w^p - \pi_\gamma$) and char-$2$ ($Z^2 - a_0 Z + \pi_\gamma(w^2 + w + 1)$) families are smooth geometrically integral $D$-folds; lift at critical floor $\gamma = M_*$ via S4(1); and are globally empty in all `(A1)` models for interior Regime 4 ($m+1 \le \gamma < M_*$). Checked every valuation step: **airtight.**
- **Part 2:** On $Z_{\mathrm{amb}} = Z \times \mathbb{A}^1_W$ (dim $n$), the target inequality $v(Q F^N / \pi_{\widetilde{M}}) \ge 0$ is a valid rational valuation guard for S1 (even if $F(z_2, w_2) = 0$, since $f = 0$ has $v(f) = \infty \ge 0$ and $1 + t f^\ell = 1 \neq 0$). Applying S1 + S2(2) + $\mathcal{H}_n^{\mathrm{plain,cof}}$ closes All-Degree Guarded $\mathrm{UKP}_n$. **Airtight.**
- **README discrepancy confirmed:** The campaign README paraphrases HP-3 as $\mathcal{H}_D^{\mathrm{cof}} \iff \mathrm{UKP}_{D+1}$; in reality HP-3(2) is a one-way implication at the **same** index $n$, and HP-3(1) disproves the naive hypersurface reduction.

### 2.4 Fact F4 (`SOLVABILITY_TRANSFER_FOLLOWUP.md` §4) — PASS WITH 1 SCOPE FLAG
- **(A1) on $E = K_2 w$:** $\Delta = \operatorname{conv}_{\Gamma_2}(\Gamma_1)$ is a $\mathbb{Z}$-group; $v_E$ is henselian with residue $\mathbb{F}_p$; $p$-basis $\{t\}$ descends because terms $t^r a_r^p$ lie in distinct cosets mod $p\Gamma_2$ (no cancellation across cosets); defectlessness descends by lifting minimal polynomials of simple finite extensions over $\mathcal{O}_w$ and applying the fundamental inequality ($e_w = 1$). **Airtight.**
- **(A2) on $E$:** Lift coefficients to $\mathcal{O}_w$, maximize over $\mathcal{O}_{K_2}^n$; reduction preserves fine values in $\Delta$ and kills $> \Delta$. **Airtight.**
- **(A3) on $E$:** Finite-input-bound + finite-tolerance case is **airtight**. Unbounded-input + finite-tolerance case (line 141, via A2 on fixed box as $\delta \to \infty$ in $\Delta$) and finite-input + exact-output case (line 142) are **airtight**.
  - **SCOPE FLAG (line 143):** The mixed unbounded-input + exact-output case is proved **only for one exact output ($m = 1$)** ("For one exact output with both bounded and unbounded input coordinates"). If `(A3)` includes $m \times n$ systems with $m \ge 2$ exact outputs and unbounded inputs, F4 does not cover them.
- **Normalized (A4) on $E$ (line 145):** Checked carefully! For a finite étale $E$-algebra $L$ (Artin–Schreier–Witt) and unit $x \in L^\times$ with $N_{L/E}(x) = u$, the directional derivative of the norm at $x$ is $dN_x(h) = N_{L/E}(x)\operatorname{Tr}_{L/E}(x^{-1} h)$. Since $L/E$ is finite étale (hence separable), $\operatorname{Tr}_{L/E}$ is non-degenerate over $E$, so there exists $h \in L$ with $dN_x(h) = u \in E^\times$. Lifting to $\mathcal{O}_w$ and applying Hensel for $w$ gives an exact $w$-unit norm lift. **Airtight.**

### 2.5 Proposition P18(4) (`ADDENDUM_L4_P17_P18.md` §3) — FAIL (2 CRITICAL GAPS)
The proof of P18(4) (lines 80–81) has **two critical gaps**:
1. **Critical Gap 1 (Non-cofinal Rabinowitsch failure — refutes the "without char-$p$ resolution in dim $\ge 4$" claim):**
   P18(4) claims: *"Rabinowitsch + Eisenstein norm-form packing (`T6(1)`) reduces any $\exists$-formula to $\exists \mathbf{x} \in \mathcal{O}^n (P(\mathbf{x}) = 0)$."*
   This is **FALSE for non-cofinal embeddings $K_1 \subseteq K_2$**! An arbitrary existential formula contains inequations $g(\mathbf{x}) \neq 0$ (and denominators when clearing negative-valuation coordinates). Rabinowitsch replaces $g(\mathbf{x}) \neq 0$ by $\exists z\,(z g(\mathbf{x}) - 1 = 0)$, where $v_2(z) = -v_2(g(\mathbf{x}_2))$. When $v_2(g(\mathbf{x}_2)) > \Gamma_{K_1}$ (i.e., $w(g(\mathbf{x}_2)) > 0$), $v_2(z) < \Gamma_{K_1}$, so **no $K_1$-scaling can bring $(\mathbf{x}_2, z)$ into $\mathcal{O}_{K_2}^n$**! (Indeed, `SOLVABILITY_TRANSFER_FOLLOWUP.md` §4 line 147 explicitly flags this exact failure.) Thus $\forall n\,\mathrm{UKP}_n + \text{(A2)}$ yields existential transfer only for **cofinal** embeddings, NOT for arbitrary embeddings; the non-cofinal step still requires `(R4)` / Pillar 2!
2. **Critical Gap 2 (Unproved completeness / Open Problem 6):**
   P18(4) deduces completeness of $T_{\mathrm{imp}}$ from the embedding $\mathbb{F}_p(t)^h \hookrightarrow K$ without proving $\mathbb{F}_p(t)^h \models T_{\mathrm{imp}}$ (in particular `(A2)–(A5)`). If both model completeness of $T_{\mathrm{imp}}$ and $\mathbb{F}_p(t)^h \models T_{\mathrm{imp}}$ held, that would immediately settle Kuhlmann's Open Problem 6 ($\mathbb{F}_p(t)^h \preceq \mathbb{F}_p((t))$).
3. **Minor Gap 3 ($\mathcal{L}_{\mathrm{val}}$ vs $\mathcal{L}_{\mathrm{ring}}$):** Easily patched via S1(1).

**Recommendation:** Retire P18(4) and replace it with the clean endgame **Pillar 1 ($\forall D\,\mathcal{H}_D^{\mathrm{plain,cof}}$) + Pillar 2 ($\forall D\,\text{(R4)}_D$) $\xrightarrow{\text{S2}}$ $\forall D\,\mathcal{H}_D^{\mathrm{plain,gen}}$ $\xrightarrow{\text{L10, G5}}$ MC of $T_{\mathrm{imp}}$ $\xrightarrow{\text{L12 + ADF}}$ Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$**.

### 2.6 Theorem T16 (`CORE_SPINE_T1_TO_T16.md` §1–2) — INCOMPLETE / NOT NEEDED FOR ENDGAME
- Only Proof Summaries are written in `CORE_SPINE_T1_TO_T16.md`; full proofs are absent from the document.
- Self-logged unfixed gap in `T16(1)` Subcase 2A ($j_1 < r$ produces a Laurent monomial $W^{(j_1-r)/2} \notin K_1[W]$; patch sketched only in one sentence).
- Relies on `T7–T15`, which are themselves pending independent audit.
- **Strategic note:** Neither `T16` nor any fixed-degree $\mathrm{UKP}_2$ theorem is needed on the Route A endgame above.
