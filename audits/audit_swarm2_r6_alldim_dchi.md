# Hostile Audit Report R6-4: `ALLDIM_DEFECTLESS_AND_DCHI.md` (`#91` — Round 6 Track 2)

- **Target Document:** [`phase4_r4_cf_engine/ALLDIM_DEFECTLESS_AND_DCHI.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/ALLDIM_DEFECTLESS_AND_DCHI.md)
- **Worker Verifier:** [`notes/verify_p2_alldim_dchi.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_alldim_dchi.py) — independently run under `/opt/homebrew/bin/python3 -u -W error`: `S1=24 S2=21 S3=13 S4=14, TOTAL PASS 72 FAIL 0`, **`EXIT=0`**, **`STRICT_AST8=0/0/0/0/0/0/0/0`**.
- **Hostile Verifier:** `Suite R6-4` in [`notes/audit_swarm2_r6_checks.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r6_checks.py) (`STRICT_AST8=0/0/0/0/0/0/0/0`, `EXIT=0`).

---

## Executive Verdict Table (`CF_SPINE` Standard)

| Claim | Location | Verdict | Uniformity | Summary |
|---|---|---|---|---|
| **`Lemma 5.0`** (Regularity/Separability + Sharp $E_0^{1/p}((s))$) | §1 (L38–47) | **`[Proved]`** | `(U-pbasis)` | Completely airtight in arbitrary rank, zero Henselianity needed. |
| **`Theorem 5.1+(a)–(b)`** (Zero-CP Bridge B(ii) & All-Dim Lift) | §1 (L49–62) | **`[Proved]`** | `(U-pbasis)` | Completely airtight in arbitrary rank for `(a)` and all $d \ge 2$ for `(b)`. |
| **`Lemma 2.3A`** (Ball-Constancy & Lipschitz on $B(x_2, > w(x_2))$) | §2 (L69–78) | **`[Proved]`** | `(U-large)` | Completely airtight in arbitrary rank. |
| **`Lemma 2.3B`** (Hensel-Analytic $\mathrm{ev}_\xi$, Lipschitz & Derivation) | §2 (L80–96) | **`[Gap]`** | `(U-large)` | **`Catch 2-0` (1-line hypothesis fix):** Proof via Stacks `00UE`/`04GG` in arbitrary rank is airtight, **but** L81 inherits non-Henselian $(K_2, w)$ from `Lemma 2.3A`; must state **$(K_2, w)$ Henselian** so $M_d^h \subseteq K_2$ and $\mathrm{ev}_\xi(z) - z \in K_2$ is well-defined! |
| **`Theorem 2.3+(A1)` & `(B)`** (Rank-1 Multi-Branch Swap & Closure) | §2 (L98–143) | **`[Proved]`** | `(U-large)` | Completely airtight (removes unibranch & $\gcd(r,e)=1$, handles $r < 0$, arbitrary $f_{\mathrm{sep}} \ge 1$, bad complementary branches; tiny note on trivial $\xi_0 = x_2$ case). |
| **`Theorem 2.3+(A2)`** (Arbitrary-Rank Single-Step `MJ-0` Swap) | §2 (L108, L132) | **`[Gap]`** | `(U-large)` | **`Catch 2-1` (genuine proof gap):** Statement is **TRUE**, **but** L132's generic justification (`automatic since w(\widehat{G}) <= w(\det \widehat{J}) + \delta_0 or directly via Taylor expansion!`) is **FALSE** for general polynomial systems (`Suite R6-4A` char-3 cubic falsifier $\widehat{G}(u) = \pi_M u + \pi_{\delta_0} u^2 + u^3$ where `MJ-0` holds yet converges to the WRONG root!). Sealed in 3 lines using exact $w(G_{\xi_0}(y_{d+1})) = w(y_{d+1}^e) + \delta_0$ AND applying $\mathrm{ev}_{\xi_0}$ to $D_0 c_j = A_j$ to prove $w(\det \widehat{J}(1, z_0/z_s)) = C_0 + w(\partial_{\hat Z}\widehat{P}(1, z_0/z_s)) \ge C_0$! |
| **`Proposition 2.3C` & `Corollary 2.3D`** | §2 (L145–153) | **`[Proved]`** | `(U-pbasis)` / `(U-large)` | Airtight (tiny clarity nit on `Prop. 2.3C`: explicitly specify $B w = E_0$, e.g. $B = E_0$). |
| **`Theorem 3.1+(a)–(b)`** ($N$-Monomial Torus-Jacobian & $D_\chi$) | §3 (L159–187) | **`[Proved]`** | `(U-large)` | Completely airtight across arbitrary rank, all $p \ge 2$, all $d \ge 1$, non-monic multi-branch faces, with exact sharpness! |
| **`Theorem 4.1+`** (Exact Cartier Slot-Valuation Identity) | §4 (L193–210) | **`[Proved]`** | `(U-pbasis)` | Completely airtight in arbitrary rank, all $p \ge 2$, all $d \ge 1$. |
| **`Proposition 4.2+(1)`** (`R3W-1` & `R3W-1b` Slot-Descent Closure) | §4 (L214, L220–222) | **`[Proved]`** | `(U-pbasis)` | Exact irreducible polynomials $F_{\mathrm{poly},1}, F_{\mathrm{poly},1b}$ & $\mathbf{c}=(0,0,0,1,0)$ closure completely airtight (incl. cancelling $\tilde{v}_2 + \tilde{v}_3$ 4-monomial case verified in `Suite R6-4C`; tiny parenthetical nit on L222). |
| **`Proposition 4.2+(2)–(5)`** (`R3W-2, 3, 4, 5, 5p3`) | §4 (L215–218, L222) | **`[Gap]`** | `(U-pbasis)` | **`Catch 2-2`:** Claimed `[Proved here]`, yet the defining equations ($A_s, B_s$ in (2); $u_A, u_B, u_C$ in (3); witness valuations in (2)–(5); 4-fold equations for `R3W-5` and `R3W-5p3` in (5)) and explicit $\mathrm{GL}_5(\mathbb{Z})$ / $\mathbf{c}$ exits are omitted from the text (present only in `verify_p2_alldim_dchi.py` Suite 4c–4d). Write them out cleanly in `Prop. 4.2+` to seal 100%! |
| **Residual `(Res-CoreB-Zeno)`** | §5 (L226–230) | **`[Open]`** | — | Honestly isolated; zero overclaim. |

---

## Detailed Findings & Exact Surgical Repairs

### 1. `Catch 2-0` (`Lemma 2.3B`, L81 — 1-line `[Gap]`)
- **Defect:** `Lemma 2.3B` says "In the setting of Lemma 2.3A", where $(K_2, w)$ is NOT assumed Henselian. Without $(K_2, w)$ Henselian, $M_d^h$ does not embed canonically into $K_2$, so $w(\mathrm{ev}_\xi(z) - z)$ in Part (2) is not even defined in a common valued field.
- **1-line fix:** State in `Lemma 2.3B`: *"In the setting of Lemma 2.3A, assume $(K_2, w)$ is **Henselian** (so $M_d^h \subseteq K_2$)"*.

### 2. `Catch 2-1` (`Theorem 2.3+(A2)`, L132 — genuine `[Gap]` with explicit falsifier of generic claim)
- **Defect:** L132 only proves the inequality $w(\widetilde{G}(\xi_0, z_0)) \ge w(D_0(x_2)) + w(y_{d+1}^e) + \delta_0$, and then claims that $w(x_2/\xi_0 - 1) = \delta_0 > w(\det \widehat{J}(1, z_0/z_s))$ is *"automatic since $w(\widehat{G}) \le w(\det \widehat{J}) + \delta_0$ or directly via Taylor expansion!"*.
- **Zero-float falsifier of the generic claim (`Suite R6-4A`):** Over char $p = 3$, take the univariate polynomial $\widehat{G}(u) := \pi_M u + \pi_{\delta_0} u^2 + u^3 \in \mathcal{O}_K[u]$ with $M = 100\delta_0 > 0$, exact root $u = 0$, and approximation $u_0 = -\pi_{\delta_0}$ ($w(u_0 - 0) = \delta_0$). Then:
  - $w(\widehat{G}(u_0)) = w(-\pi_{101\delta_0} + \pi_{3\delta_0} - \pi_{3\delta_0}) = 101\delta_0$,
  - $w(\widehat{G}'(u_0)) = w(\pi_{100\delta_0} - 2\pi_{2\delta_0}) = 2\delta_0$,
  - `MJ-0` holds ($101\delta_0 > 4\delta_0 = 2 w(\widehat{G}'(u_0))$!), **YET** $101\delta_0 \not\le 2\delta_0 + \delta_0$, $\delta_0 < 2\delta_0 = w(\widehat{G}'(u_0))$, and `MJ-0` converges to the **wrong** root $u' = -\pi_{\delta_0} + \pi_{99\delta_0} + \dots \neq 0$!
- **3-line airtight repair (using the special structure of $(P, \widetilde{G})$ via $\mathrm{ev}_{\xi_0}$; verified in `Suite R6-4B`):**
  1. By the exact calculation in L134–135 ($p \nmid r$, $\gamma_\varepsilon > 0$, $\gamma_{\mathrm{gap}} > 0$), $w(G_{\xi_0}(y_{d+1})) = w(y_{d+1}^e) + \delta_0$ **with equality**, hence $w(\widehat{G}(1, z_0/z_s)) = C_0 + \delta_0$ where $C_0 := w(c_G) + w(D_0(x_2)) + w(y_{d+1}^e)$ ($c_G$ = the scaling factor defining $\widehat{G}$). *(Also note the trivial case $\xi_0 = x_2$, $\delta_0 = +\infty$: then $x_2 \in K$ immediately!)*
  2. Apply the valuation-preserving $B_1$-homomorphism $\mathrm{ev}_{\xi_0} : B_1(x_2)^h \hookrightarrow K$ to the differentiated identities $\mathcal{D}(D_0) c_j + D_0 \mathcal{D}(c_j) = (\partial_{X_2} A_j) + (\partial_Z A_j)\mathcal{D}(z)$ and $(\partial_Z P)\mathcal{D}(z) = -(\partial_{X_2} P)$: this gives
     $$\det J(P, \widetilde{G})(\xi_0, z_0) \;=\; -(\partial_Z P)(\xi_0, z_0) \cdot \Bigl(\mathrm{ev}_{\xi_0}(\mathcal{D}(D_0)) G_{\xi_0}(y_{d+1}) \;+\; D_0(\xi_0) \sum_{j=0}^{e-1} \mathrm{ev}_{\xi_0}(\mathcal{D}(c_j)) y_{d+1}^j\Bigr).$$
     Since $w(\mathrm{ev}_{\xi_0}(\mathcal{D}(D_0)) G_{\xi_0}(y_{d+1})) \ge w(D_0(x_2)) + w(y_{d+1}^e) - w(x_2) + \delta_0$ is strictly dominated by $w(D_0(\xi_0)\,\mathrm{ev}_{\xi_0}(\mathcal{D}(c_0))) = w(D_0(x_2)) + w(y_{d+1}^e) - w(x_2)$ (and every $j \ge 1$ has extra margin $\gamma_{\mathrm{gap}} > 0$), rescaling yields **$w(\det \widehat{J}(1, z_0/z_s)) = C_0 + w((\partial_{\hat Z} \widehat{P})(1, z_0/z_s)) \ge C_0$** (since $\widehat{P} \in \mathcal{O}_K[\hat X_2, \hat Z]$ and $(1, z_0/z_s) \in \mathcal{O}_K^2$).
  3. Therefore $w(\widehat{G}(1, z_0/z_s)) = C_0 + \delta_0 \le w(\det \widehat{J}(1, z_0/z_s)) + \delta_0$ genuinely holds for $(P, \widetilde{G})$, so $w(\widehat{G}) > 2 w(\det \widehat{J})$ forces $\delta_0 > w(\det \widehat{J}(1, z_0/z_s))$, and `Lemma 2.3B(2)` simultaneously gives $w((z - z_0)/z_s) \ge \delta_0 > w(\det \widehat{J}(1, z_0/z_s))$ (or $+\infty$ if $z = 0$), placing $(x_2/\xi_0, z/z_s)$ inside the `MJ-0` uniqueness ball!

### 3. `Catch 2-2` (`Proposition 4.2+(2)–(5)`, L215–218 & L222 — `[Gap]`)
- **Defect:** Parts (2)–(5) are labeled `[Proved here]`, yet the text omits the actual defining equations of $A_s, B_s$ (`R3W-2`), $u_A, u_B, u_C$ (`R3W-3`), the witness valuations for `R3W-2, 3, 4, 5, 5p3`, the actual 4-fold equations for `R3W-5` and `R3W-5p3`, and their explicit $\mathbf{c}$-exit vectors (leaving them only in `verify_p2_alldim_dchi.py` Suite 4c–4d).
- **Fix:** Write out the exact defining equations, witness valuations, coordinate changes/translations, and $\mathbf{c}$-vectors for `R3W-2`, `R3W-3`, `R3W-4`, `R3W-5`, and `R3W-5p3` directly in `Proposition 4.2+` (matching `Suite 4c–4d` cleanly, and noting the unit rescaling sign on `R3W-5p3`).

### 4. Tiny Non-Blocking Nits
1. **`Prop. 2.3C` (L146):** State explicitly $B w = E_0$ (e.g. $B = E_0$) so $t^{1/p} \notin B$ and $[F' : M_d] = p^2$ via $y_{d+1}^{p^2} = t x_2^p$.
2. **`Prop. 4.2+(1)` (L222):** In the parenthetical "(2-monomial when $w(\bar{B}) > \frac{1}{2} + \frac{\sqrt{2}}{4}$, up to 4-monomial when $w(\bar{B}) = \frac{1}{2} + \frac{\sqrt{2}}{4}$)", replace the first condition by "2-monomial when $\min(w(\tilde{v}_2), w(\tilde{v}_3)) > \frac{1}{2} + \frac{\sqrt{2}}{4}$" (if $w(\tilde{v}_2) = w(\tilde{v}_3) = \frac{1}{2} + \frac{\sqrt{2}}{4}$ with cancelling $\tilde{v}_2 + \tilde{v}_3$, then $w(\bar{B}) > \frac{1}{2} + \frac{\sqrt{2}}{4}$ yet $S_{\mathrm{sq}} = w_A^2 + t\tilde{v}_2^2 + t\tilde{v}_3^2$ is still 4-monomial — verified in `Suite R6-4C`, and $\mathbf{c} = (0,0,0,1,0)$ still gives nonzero residue identically!).
3. **`Prop. 4.2+(1)` (L222):** Explicitly note taking $\mathbf{e}_0$ to be the exponent of $z_1 z_2^{r+1}$ (or saying "nonzero residue $\operatorname{res}(z_1 z_2^{r+1}/\mathbf{u}(P)^{\mathbf{e}_0}) \in E_0^\times$").


---

## Final Re-Audit Addendum (`#101` Patch — 100% `[Proved]` Sign-Off)

- **Patch verified (`phase4_r4_cf_engine/ALLDIM_DEFECTLESS_AND_DCHI.md`, L81, L132–139, L152, L219–250):**
  1. **`Catch 2-0` SEALED (`Lemma 2.3B`, L81):** Explicitly assumes $(K_2, w)$ is Henselian (so $M_d^h \subseteq K_2$ and $\mathrm{ev}_\xi(z) - z \in K_2$ is well-defined).
  2. **`Catch 2-1` SEALED (`Theorem 2.3+(A2)`, L132–139):** Handled trivial $\xi_0 = x_2$ ($\delta_0 = +\infty$) cleanly in both `(A1)` and `(A2)`, and replaced the generic Taylor remark with the exact 3-step $\mathrm{ev}_{\xi_0}$ proof: (1) exact $w(\widehat{G}(1, z_0/z_s)) = C_0 + \delta_0$; (2) applying valuation-preserving $\mathrm{ev}_{\xi_0}$ to $D_0 c_j = A_j$ & $P(x_2, z) = 0$ yields $w(\det \widehat{J}(1, z_0/z_s)) = C_0 + w((\partial_{\hat Z}\widehat{P})(1, z_0/z_s)) \ge C_0$; (3) `MJ-0` forces $\delta_0 > w(\det \widehat{J})$ and `Lemma 2.3B(2)` gives $w((z - z_0)/z_s) \ge \delta_0 > w(\det \widehat{J})$, placing $(x_2/\xi_0, z/z_s)$ strictly inside the `MJ-0` uniqueness ball!
  3. **`Catch 2-2` SEALED (`Proposition 4.2+(2)–(5)`, L219–250):** Complete defining equations, geometric irreducibility proofs (Artin–Schreier odd-pole order $29$, non-multiple-of-$3$ pole order $40$, linearity, odd-order quadratic discriminant in char $3$), witness valuations, birational transforms, and explicit $(\mathbf{c}, \mathbf{e}_0)$ exit residues written out and independently verified for all five families `R3W-2`, `R3W-3`, `R3W-4`, `R3W-5`, and `R3W-5p3`.
  4. **All 3 tiny nits SEALED** (`Prop. 2.3C` L152 $B w = E_0$; `Prop. 4.2+(1)` L231 $\min(w(\tilde{v}_2), w(\tilde{v}_3))$ + explicit $\mathbf{e}_0 = (0, 0, 0, 1, r+1)$).
  5. **Verification gate independently re-verified:** `/opt/homebrew/bin/python3 -u -W error notes/verify_p2_alldim_dchi.py` $\implies$ `S1=24 S2=21 S3=13 S4=14, TOTAL PASS 72 FAIL 0`, `EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`.
- **Final Track 2 Verdict:** **100% `[Proved]` Signed Off** (all formal theorems `Lemma 5.0`, `Thm. 5.1+(a)–(b)`, `Lemmas 2.3A–2.3B`, `Thm. 2.3+(A1)–(A2)&(B)`, `Prop. 2.3C`, `Cor. 2.3D`, `Thm. 3.1+(a)–(b)`, `Thm. 4.1+`, `Prop. 4.2+(1)–(5)`; residual Core-B Zeno frontier `(Res-CoreB-Zeno)` honestly `[Open]`).
