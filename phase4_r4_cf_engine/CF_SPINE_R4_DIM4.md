# The Cartier–Frobenius spine: (R4) for 4-folds over $\mathbb F_p((t))$, rebuilt from scratch

**As of 5 December 2026.** This one file replaces the scattered status lines on the dimension-4 (R4) programme. Every result was re-derived by an independent worker, with its own exact-arithmetic tests, and then checked against the others. No earlier status label was trusted.

**Labels.** Every claim carries exactly one.

| Label | Meaning |
|---|---|
| **[Proved here]** | A complete proof is written in this file and survived an adversarial pass. Not refereed. |
| **[Verified on examples]** | Exact computations support it; there is no complete proof. |
| **[Cited]** | A published result, with the source and theorem number. Each part says whether the page was opened. |
| **[Claimed in folder]** | Stated in a project file and not re-checked here (used only in Part I and for the T1 thread). |
| **[Gap]** | Stated as proved in a source, but incomplete as written. The missing step is named, and a repair is given when one exists. |
| **[False]** | Refuted, with a counterexample. |
| **[Overclaim]** | Stated more strongly than any proof supports, but not refuted. |
| **[Open]** / **[Conjectural]** | Neither proved nor refuted. |

**Conventions.** These follow the launchpad ([`../AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md`](../AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md) §1 and the graveyard §5). Nothing divides by $p$. Derivatives are Hasse–Schmidt. The value group $\Gamma_w$ is arbitrary unless a statement says "rank 1". $p=2$ is checked separately everywhere.

**Standing setting.** $K_1=\mathbb F_p((t))$ with the trivial valuation. $(K_2,w)$ is Henselian, $w$ is trivial on $K_1$, and the residue map sends $K_1$ identically onto $K_2w$. (An abstract isomorphism $K_2w\cong K_1$ is not enough; see Part II, §1.) $W/K_1$ is a smooth geometrically integral 4-fold. The target is

$$W(K_2)\neq\emptyset\ \Longrightarrow\ W(K_1)\neq\emptyset,$$

which is (R4) for 4-folds over the single field $K_1$, written $(\mathrm{R4}_5)$ in Anscombe–Fehm's numbering (Part I).

---

## 0. Bottom line

**Nothing here proves (R4) in dimension 4.** What is now solid is the machinery around the termination problem. The slicing lemma S1+, both exits, the bridge from 3-folds, the engine's soundness, unit pruning (3′), the coset law and one-step stripping (in rank 1) are all **[Proved here]**, with a few corrected hypotheses. The bridge is the step that turns a smooth $K_2$-point on a 3-fold slice into $W(K_1)\neq\emptyset$; it rests on the known 3-dimensional case $(\mathrm{R4}_4)$, so dimension 4 is not assumed. Exact tests back all of these: 5 scripts, 37 322 checks, 0 failures. A separate referee reran all five scripts from a clean copy and got the same tallies.

Termination itself is open. Two open steps remain, T1 (bounded codimension) and T2 (descent). The third candidate, stabilisation of Ops 1–5 before each blowup, is now proved for a fixed two-phase strategy (Part IV, §6). Arbitrary orderings are still open; soundness does not need them, and the engine can simply fix the two-phase order.

The re-check found **nine statements in the earlier files that are false**, two overclaims, and several gaps; §0.2 lists them. Two findings matter most:

- **The (5′) "pure-p stall" counterexample is not established.** Under the natural centre rule the (5′) engine leaves that very witness through Exit 1 after three blowups [Verified on examples], and a legal shear gives an exit even sooner (Part V).
- **"$J_n\ge J_0-\tfrac73$" is false.** One blowup can lower $w_{\min J}$ by $m\,v_c$, not $(m-1)v_c$ (Part III).

### 0.1 Ledger of the spine

| # | Statement | Label | Part |
|---|---|---|---|
| 1 | Decidability of $\mathrm{Th}(\mathbb F_p((t)),t)$ | [Open] | I |
| 2 | This programme targets $(\mathrm{R4}_5)$ for the one field $\mathbb F_p((t))$; ADF/AF need (R4) for every large field that arises | [Proved here] (the reduction) / [Cited] (ADF, AF) | I |
| 3 | $(\mathrm{R4}_4)$: (R4) in dimension $\le 3$, from Cossart–Piltant | [Cited] AF 2026 Thm 7.1, Prop 7.3, Cor 7.4 (opened) | I, II |
| 4 | BQ-w $\Leftrightarrow$ (R4) ("logically equivalent", folder) | [Overclaim]; at best necessity for one base field, and Theorem M1 has an (A2) citation gap | I |
| 5 | Bridge B: a $K_2$-point whose coordinates have transcendence degree $\le 3$ in a constructible set gives a $K_1$-point | [Proved here] (inputs CP and largeness, [Cited]) | II §1 |
| 6 | Manuscript Lemma 1.1, proof as written | [Gap], four defects, all repaired | II §1 |
| 7 | Reduction to a hypersurface in $\mathbb A^5$ with an integral **generic** point | [Proved here] | II §2 |
| 8 | Lemma S1+ (slice threshold $w_{\min J}$ instead of $2w_{\min J}$) | [Proved here]; both thresholds sharp | II §3 |
| 9 | Exit 1 (unit $k\times k$ minor ⇒ $W(K_1)\ne\emptyset$) | [Proved here]; largeness is the right reason | II §4 |
| 10 | Exit 2 (Hensel slice in $\mathbb A^{4+k}$), and the sharpened E2+ | [Proved here] under the added hypothesis (H0) ($r=k$ equations, or the minor's rows generate); "Pop largeness" justification [Gap], repaired; "$3+k$ coordinates" issue resolved | II §5 |
| 11 | Weighted chain rule; $J'\le J-(m-1)v_c$ for all $p$ | [Proved here] ("Euler identity" justification wrong but unneeded) | III §1–2 |
| 12 | $J_n\ge J_0-\tfrac73$ along the Zeno run | [False]; correct bound $J_0-\sum m_kv_{c_k}$ | III §2 |
| 13 | Discrete $\Gamma_w$: point blowups terminate | [Proved here] (new) | III §2 |
| 14 | Exceptional-divisor slicing criterion, S1+ version | [False]; repaired version and S1 version [Proved here] | III §3 |
| 15 | Zeno centre pattern $1,(\tfrac14)^{\times4},(\tfrac1{16})^{\times4},\dots$, sum $\tfrac73$ | [Proved here] for the valuation (Abhyankar 1956 [Cited]); inverse limit in $K_1((s^{\mathbb Q}))$ [Gap]; finite-depth delay [Verified on examples] | III §4 |
| 16 | Manuscript Thm 3.1 (B16 4-fold): coupled extraction + one weighted blowup gives Exit 1 | [Proved here]; the delay half is conditional (bound $\tfrac43$, not $\tfrac{11}{3}$; S1+ non-firing for the full 4-fold [Open]) | III §5 |
| 17 | Engine definitions, corrected Def. 2.1, Prop A (all ops preserve validity) | [Proved here] | IV §1–2 |
| 18 | Lemma C (exceptional clearance), one-step stripping | [Proved here] in rank 1; [False] for non-archimedean $\Gamma$ | IV §3, §7 |
| 19 | (3′) unit pruning: permanence, exact Schur-complement Jacobian, $w_{\min J}$ preserved | [Proved here] | IV §4 |
| 20 | Coset law (framework Thm 3.1(2)) | [Proved here]; needs only the one coset; cross-coset cancellation is forced | IV §5 |
| 21 | Framework Thm 3.1(1) "$\lceil\log_p\deg\rceil$ rounds" with Op 3 | [False]; two-phase strategy terminates [Proved here]; arbitrary interleavings [Open] | IV §6 |
| 22 | "Wrapper gets a unit pivot the instant $y_c$ exits" | [False] | IV §7 |
| 23 | (5″) block count $\le\lfloor\lvert\mathrm{supp}\rvert/2\rfloor$ | [False]; $\le\lfloor p\lvert\mathrm{supp}\rvert/2\rfloor$ [Proved here] | IV §5, V §6 |
| 24 | (5′) infinite stall on $X_1(Y^2+X_3X_4)^2+tX_2^2+X_3^{21}+X_4^{21}Y$ | [Gap]: not established. Under centre rule R1 it exits at step 3 [Verified on examples, depth 2 and 3]; a legal shear exits at step 1; other rules [Open] | V §3 |
| 25 | "(5″) reaches SMOOTH in 1 blowup" on that witness | [False] | V §6 |
| 26 | T1, F-independent form $\sup_nk_n\le K_{\max}(p)$ | [Claimed in folder] to be false (T1 thread: nested family, $k\equiv1+4^d$); not re-checked here | VI |
| 27 | T1 with $K_{\max}(F)$; T2 | [Open] | VI |
| 28 | (R4) in dimension $\le d-1$ + termination in dimension $d$ ⇒ (R4) in dimension $d$ over $K_1$; hence termination in all $d$ ⇒ (R4) in all dimensions | [Proved here] (conditional statement) | VII |
| 29 | 25/25 benchmarks (framework and manuscript) | Evidence only; the scripts are not in the folder, so [Verified on examples] cannot be given | VI §4 |

### 0.2 What the re-check changed

Statements in earlier files that are **false** (each with a counterexample in the Part named):

1. $J_n\ge J_0-\tfrac73$ (Part III §2).
2. The S1+ version of the exceptional-divisor slicing criterion (Part III §3).
3. Lemma C and one-step stripping for non-archimedean value groups (Part IV §3, §7).
4. The $\lceil\log_p\deg\rceil$ round bound of framework Thm 3.1(1) once Op 3 is allowed (Part IV §6).
5. The wrapper's immediate unit pivot (Part IV §7).
6. The (5″) block count $\lfloor|\mathrm{supp}\,E_r|/2\rfloor$ (Part IV §5).
7. "$\mathrm{mult}_0=5$" in the (5′) example; it is 2 (Part V §1).
8. "$m_n\le5$" along the (5′) run (Part V §3).
9. "(5″) reaches SMOOTH in 1 blowup" (Part V §6).

**Overclaims** (unproved as stated, not refuted):
- "BQ-w is logically equivalent to (R4)" (Part I).
- "Pure-p graphing (5′) stalls forever on its witness" (Part V §3). Under rule R1 it exits; for other rules it is open.

**Gaps repaired here:**
- Manuscript Lemma 1.1's proof (Part II §1).
- "Pop largeness" as the reason for the 3-fold step (Part II).
- The B16 stall bound $J_n>\tfrac{11}{3}$, weakened to $\tfrac43$ (Part III §5).
- Def. 2.1 must require $w(y_e(P))<\infty$ (Part II §4, Part IV §1.3).
- Exit 2 needs (H0) when saturation adds equations (Part II §5), and the reduction to a hypersurface must also invert the primitive element (Part II §2).

**Gaps still open:**
- The Zeno inverse limit in $K_1((s^{\mathbb Q}))$ (Part III §4).
- The "S1+ margin cannot increase" corollary (Part III §3).
- S1+ exit for a reducible $F$ (Part II §3; never needed, since Prop. H gives irreducible $F$).
- The (5′) stall argument itself (Part V §3, Claim 3.2).
- The audit note's "solvable if the coefficients are in $\mathbb F_2$" (Part V §2).
- Theorem M1's (A2) step and Cor. M1.1 (1)⇒(2) (Part I §3).

---

## Part I. Where dimension-4 (R4) sits: the decidability chain and the literature

**Summary.** The dimension-4 Cartier–Frobenius (CF) engine targets one statement: (R4) in Anscombe–Fehm's grading $(\mathrm{R4}_5)$, for the single large field $F=\mathbb F_p((t))$. Proposition 1 proves that this target is exactly equivalent to the engine's "smooth 4-fold" formulation. Both Anscombe–Dittmann–Fehm (ADF) and Anscombe–Fehm (AF) apply (R4) to residue fields of coarsenings of elementary extensions, so single-field $(\mathrm{R4}_5)$ does not decide anything by itself without uniformity in the base field.

### 1. Key literature references
- **Anscombe–Dittmann–Fehm (2023), arXiv:2205.05438:** §2 (R4), Prop. 2.3 ((R0)⇒…⇒(R3)⇔(R4)), Thm. 1.5, Cor. 1.6, Rem. 4.18.
- **Anscombe–Fehm (2026), arXiv:2601.17395:** Thm. 1.4 ($(\mathrm{R4}_n)$), Prop. 4.1, Thm. 4.8, Lemma 5.1, Lemma 7.2, Thm. 7.1 (Cossart–Piltant), Prop. 7.3 (resolution ≤ $n$ ⇒ $(\mathrm{R4}_{n+1})$), Cor. 7.4 ($(\mathrm{R4}_4)$), Cor. 7.5.
- **Knaf–Kuhlmann (2026), arXiv:2606.01310:** Thm. 2 (e.c. after finite purely inseparable constant extension), Thm. 5 ($K\prec_\exists F \iff$ some rational place admits LU), Thm. 6, Cor. 10.
- **Kuhlmann (2025), arXiv:2512.06386:** Open Problems 3, 6, 8–10, 13–15; Thms. 11–22.
- **Azgin–Kuhlmann–Pop (2012), arXiv:1005.5523:** Thm. 1.2 (converse only for perfect $K$), Thm. 1.3 (counterexample: non-extremal algebraically complete imperfect field with $\mathbb Z$-group), Thm. 4.1 (value group $\mathbb Z$).

### 2. Audit of Theorem M1 (`BQ_W_HIGH_DIM_ANALYSIS.md` §2)
- **Steps 1–3:** Proved.
- **Step 4 value group:** Repaired without assuming $\mathrm{Ext}(\mathbb Q,\mathbb Z)$ splits: $0\to\mathbb Z\to\Gamma_{v_2}\to\Gamma_w\to0$ with $\Gamma_w$ divisible torsion-free gives $\Gamma_{v_2}/n\cong\mathbb Z/n$ and convex $\mathbb Z$, so $\Gamma_{v_2}$ is a $\mathbb Z$-group with least positive element $v(t)$.
- **Step 4 `(A2)`:** **[Gap]** — AKP Thm. 1.3 is a counterexample theorem (non-extremal algebraically complete imperfect field), not a proof that spherically complete imperfect $(K_2,v_2)$ is extremal. Not refuted (AKP's example is not shown spherically complete), but proving multivariable extremality on spherically complete imperfect $(K_2,v_2)$ remains open.
- **Cor. M1.1 `(1)⇒(2)`:** **[Gap, fixable]** — smooth locus of $\overline{\{P_2\}}$ via Prop. 1 argument.
- **Scope:** Single-field $(\mathrm{R4})$ over $\mathbb F_p((t))$ only (not full ADF `(R4)` over all large fields).

---

## Part II. The exit bridge, hypersurface reduction, Lemma S1+, Exit 1 and Exit 2

- **Lemma B(i):** $K_1$ is relatively algebraically closed in $K_2$ (requires $\mathrm{res}(K_1)=K_2w$, not abstract isomorphism $K_2w\cong K_1$). **[Proved here]**
- **Lemma B(ii) & Cor. B(iii) (Bridge):** Any constructible $C\subset\mathbb A^N_{K_1}$ with $Q\in C(K_2)$ of $\operatorname{trdeg}_{K_1}K_1(Q)\le3$ has $C(K_1)\neq\emptyset$ (Route A via CP19 + largeness; Route B via AF Cor. 7.4 + 4-generator translation). Resolves the "$3+k$ coordinates" issue. **[Proved here]**
- **Prop. H (Hypersurface reduction):** Either $W(K_1)\neq\emptyset$ by B(ii), or $W$ is birational to an irreducible hypersurface $V=\{F=0\}\subset\mathbb A^5$ with integral generic point $P\in V_0(K_2)\cap\mathcal O_w^5$ (inverting $u_i$ whenever $w(u_i(P))<0$, including $u_0$) and $\partial_0F(P)\neq0$. **[Proved here]**
- **Lemma N1 & Lemma N$_k$:** Arbitrary-rank Newton–Hensel via Stacks 04GG(2),(7)–(8). Refined N$_k$: if $w(\operatorname{adj}(A)G(a))>2\mu$ ($\mu=w(\det A)<\infty$), unique $b$ with $G(b)=0$, $w(b-a)\ge w(\operatorname{adj}(A)G(a))-\mu>\mu$, $w(\det J_G(b))=\mu$. **[Proved here]**
- **Theorem S1+:** $\mu=\min_k w(\partial_k F(P))=w(\partial_{k_*}F(P))<\infty$, $w(F(P))>2\mu$, $j\neq k_*$, $w(a_j-\bar a_j)>\mu$ ⇒ unique $a'_{k_*}$ with $F(P')=0$, $w(\partial_{k_*}F(P'))=\mu$, $w(a'_{k_*}-a_{k_*})=w(F(P_1))-\mu\ge w(a_j-\bar a_j)$. Both thresholds ($>2\mu$ and $>\mu$) are sharp. **[Proved here]**
- **Prop. E1 (Exit 1):** Unit $k\times k$ minor ($w(\Delta(P))=0$) and $P\in\widetilde W(K_2)$ ⇒ $\bar P\in\widetilde W^{\rm sm}(K_1)$ ⇒ $W(K_1)\neq\emptyset$ by largeness. **[Proved here]**
- **Prop. E2 & Remark E2+ (Exit 2):** Under **(H0)** ($r=k$ or the $k$ rows $I$ generate $(\mathbf E)$ on $D(\Delta_J)\cap U_{\rm open}$), **(H1)** $w(y_m-\bar y_m)>2\mu$, **(H2)** $w(y_m-\bar y_m)-\mu>\max_{e\in\mathcal E_{\rm exc}}w(y_e(P))$ ⇒ $W(K_1)\neq\emptyset$ via N$_k$ + Cor. B(iii). Sharpened **E2+**: if $\Delta_J$ attains global min $w_{\min J_k}$, (H1) weakens to $w(y_m-\bar y_m)>\mu$ and (H2) to $w(y_m-\bar y_m)>\max_e w(y_e(P))$ by Cramer's rule. **[Proved here]**

---

## Part III. Weighted Jacobian law, point blowups and Zeno cascade

- **Lemma 1.1 & Theorem 2.1:** Under weighted chart $\varphi$: $\partial_k F' = x_c'^{w_k-m}(\partial_k F)\circ\varphi$ ($k\neq c$), $\partial_c F' = x_c'^{-m-1}(E_w F - m F)\circ\varphi$. For all $p$ (including $p\mid m$): (1) if some minimiser $k_*\neq c$, $J'\le J-(m-w_{k_*})v_c$; (2) if $c$ is the unique minimiser, $J'=J-mv_c$; (3) always $J'\ge J-mv_c$. **[Proved here]**
- **Cor. 2.2–2.3:** $\sum (m_n-1)v_{c_n}\le J(P_0)$; discrete $\Gamma_w$ terminates in $\le J(P_0)/\delta$ standard blowups. **[Proved here]**
- **Refutations:** $J_n\ge J_0-\frac{7}{3}$ is **[False]** (correct: $J_0-\sum m_k v_{c_k}$); S1+ exceptional-divisor slicing criterion is **[False]** (S1 $\frac{1}{2}$ version & repaired criterion with $w(\partial_c F')+v_c>2a_k$ are **[Proved here]**).
- **Zeno-7/3 & B16:** Valuation exists via Abhyankar 1956 (value group $\mathbb Z[\frac{1}{2}]$); inverse limit in $K_1((s^{\mathbb Q}))$ diverges (error stays at $17/16$). B16 exits SMOOTH in 1 weighted blowup after two (5″) + (3′) moves **[Proved here]**; delay bound is $J_n>\frac{4}{3}$ (not $\frac{11}{3}$).

---

## Part IV. The Cartier–Frobenius graph engine

- **Lemma 1.1 (Unique $p$-basis expansion):** $E = \sum_{\alpha\in\{0..p-1\}^N}\sum_{s=0}^{p-1} t^s y^\alpha C_{\alpha,s}(y)^p$, $\deg C_{\alpha,s}\le\lfloor(\deg E-|\alpha|)/p\rfloor$. **[Proved here]**
- **Def. 1.2 (Corrected valid CF-state):** (V1) $\mathbf E(P)=0$; (V2) $0<v_e<\infty$ ($e\in\mathcal E_{\rm exc}$), $w(U(P))=0$ ($U\in\mathcal U_{\rm tr}$); (V3) $X_{\rm naive}\cap U_{\rm open}\cong$ nonempty open of $W$ as schemes ($r\ge k$ allowed; departed exceptional coordinates move into $\mathcal U_{\rm tr}$). **[Proved here]**
- **Prop. A:** Ops 1, 2, 3, (3′), 4, (5″), 6 (with admissible weights & optional $y_c$-saturation) preserve validity. **[Proved here]**
- **Lemma C & Prop. 7.2 (Exceptional clearance & stripping):** **[Proved here]** with floor weights in rank 1; **[False]** in non-archimedean rank $\ge 2$.
- **Unit pruning (3′) — Lemmas 4.1–4.2 & Prop. 4.3:** Permanence of $\mathcal U_{\rm tr}$, exact Schur-complement Jacobian $\partial_j E'_s(P') = U(P)^{d_s}(J_{sj} - J_{sv} J_{rj}/J_{rv})$, and exact minor preservation $w_{\min J_{k-1}}(\mathcal S') = w_{\min J_k}(\mathcal S)$ (also for slice-avoiding minors, $r\ge k$ via Laplace expansion). **[Proved here]**
- **Slot Lemma 5.1 & Block Law Thm. 5.2:** $w(\sum_{s<p} t^s b_s^p) = p\min_s w(b_s)$, and $w(B_\alpha(P)) = \langle\alpha,v\rangle + p\min_s w(C_{\alpha,s}(P)) \ge \min_{\beta\equiv\alpha}\langle\beta,v\rangle$ (equality when $\Delta_{\rm canc}=0$). Repaired (5″) block bound: $\le\lfloor p|\mathrm{supp}\,E_r|/2\rfloor$. **[Proved here]**
- **Stabilisation (Prop. 6.1):** Phase I (Ops 1, 2, 3/(3′) first) followed by Phase II (Op 5 rounds only) terminates in $\le\lfloor\log_p D_I\rfloor$ rounds **[Proved here]** (arbitrary interleavings **[Open]**; $\lceil\log_p D_0\rceil$ with Op 3 **[False]**).

---

## Part V–VIII. Pure-$p$ (5′) vs Full-Coset (5″), Termination, All-Dimension Lift, & Open Problems

- **Part V:** The claimed (5′) infinite stall on $F = X_1(Y^2+X_3X_4)^2 + tX_2^2 + X_3^{21} + X_4^{21}Y$ is **[False]** under rule R1 (exits SMOOTH at step 3) and **[Open]** under rule R2. "(5″) reaches SMOOTH in 1 blowup" is **[False]**.
- **Part VI:** T1 ($F$-independent) is refuted for (5″) ($k\equiv 1+4^d$); T1 ($K_{\max}(F)$) and T2 remain **[Open]**. Note that for `(R4)` only existential termination `T2^exists` is needed (`P_toric_and_T2exists.md`).
- **Part VII (Theorem VII.1 — All-dimension lift):** For $d\ge 4$, $\mathrm{IH}(d-1) + \mathrm{Term}(d) \implies \mathrm{IH}(d)$ over $K_1=\mathbb F_p((t))$ **[Proved here]** (caveats: proof of $\mathrm{Term}(4)$ must be dimension-free, uniformity over arbitrary residue fields $E=K_2w$ is **[Open]**).
- **Part VIII (Open problems in order of leverage):**
  1. Fix the engine choices (centre rule, two-phase order, graphing rule, floor weights).
  2. Settle (5′) termination on a single witness (or prove a fixed centre rule terminates).
  3. Make ideal-level graphing precise.
  4. **Find a scale-free T2 invariant surviving weight changes** (the local-uniformisation / AS-defect core).
  5. Check uniformity in the base field & re-check `F4` ($E\models T_{\mathrm{imp}}$).
  6. Repair Theorem M1's `(A2)` step (extremality on spherically complete imperfect $(K_2,v_2)$).
  7. Realise the Zeno pair in $K_1((s^{\mathbb Q}))$ (optional).
