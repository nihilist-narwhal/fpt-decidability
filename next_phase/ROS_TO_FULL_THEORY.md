# Acting as if Resolution of Singularities holds: path to $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (8 Dec 2026)

*User direction: "3. Let's act as if resolution of singularities holds" (linking to the Bhatt–Kollár-hosted Lean release at `https://www.math.ias.edu/~bhatt/resolutions/index.html`, posted 6 Dec 2026).*

Labels: ✅ proved here, or standard with citation · 🟡 citation or detail to verify · 🔵 sketch / reduction · ❓ open.
**Standing hypothesis (RoS):** Throughout this note we treat the main theorems of the Bhatt–Kollár Lean release (`overview.pdf` §2) as an available black box, while keeping in mind that the Lean proof has not yet been independently audited by us.

---

## 1. Black-box inputs from the Lean release (`overview.pdf` §2)

- **Theorem A (`strictLogResolutionTheorem`):** Every reduced Noetherian quasi-excellent scheme $X$ with closed boundary $B \supseteq \operatorname{Sing} X$ whose positive-residue-characteristic points have F-finite residue fields admits a single blowup $\pi : W \to X$ centred in $B$ with $W$ regular and $\pi^{-1}(B)$ snc.
- **Theorem C / L:** Same for Noetherian F-finite schemes of characteristic $p$ (and finite-type schemes over $\mathbb{F}_p[t]$, $\mathbb{F}_p[[t]]$, etc.).
- **Theorem D:** Semistable reduction over **every** discrete valuation ring $\mathcal{O}$ (after a finite extension and localization at one maximal ideal).
- **Theorem M (`logResolutionOfFiniteFrobenius`):** Every integral separated finite-type scheme $X$ over an **F-finite** field $k$ of characteristic $p$ admits a single blowup $\pi : W \to X$ with $W$ regular and $\pi^{-1}(D \cup \operatorname{Sing} X)$ snc.

*(Note: Every model $K \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ has $[K : K^p] = p$ with $p$-basis $\{t\}$, hence is F-finite.)*

---

## 2. Immediate ("Day 1") consequences of RoS

1. **Existential decidability ✅ (given Theorem M).**
   Theorem M implies ADF's (R4) restricted to large fields of $p$-degree $\le 1$, which by ADF Cor. 1.6 makes $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ (and $\mathrm{Th}_\exists(\mathbb{F}_p((t)), \mathbb{F}_p(t))$) decidable. See [ROUTE_A_BRIDGE.md](ROUTE_A_BRIDGE.md) L1–L5.
2. **$\forall_1\exists$-decidability without $t$ ✅ (given Theorem M).**
   By *Universal-existential theories of fields* (Proc. Edinburgh Math. Soc. / Cambridge Core, Sept 2025; authors to verify 🟡), Theorem 1.4(e), for finite $k$, decidability of $\mathrm{Th}_\exists(k((t)), v_t, t)$ implies decidability of $\mathrm{Th}_{\forall_1\exists}(k((t)), v_t)$.
3. **Uniform F-finite Resolution in $\mathcal{L}_{\mathrm{ring},\lambda}(t)$-families ✅ (given Theorem M).**
   *Proposition.* Let $\mathcal{F} \to \mathbb{A}^m_{\mathbb{F}_p(t)}$ be an algebraic family of varieties. Assuming Theorem M, there is a finite partition of $K^m$ (uniform across all fields $K$ of char $p$ with $p$-basis $\{t\}$) into quantifier-free $\mathcal{L}_{\mathrm{ring},\lambda}(t)$-definable pieces $C_1, \dots, C_N$, and on each $C_i$ an explicit finite-presentation blowup $\pi_i : \mathcal{W}_i \to \mathcal{F}|_{C_i}$ (coefficients rational $\lambda$-functions of $a$), such that for every $a \in C_i(K)$, $\pi_{i,a} : \mathcal{W}_{i,a} \to (\mathcal{F}_a)_{\mathrm{red}}$ is a proper birational resolution with $\mathcal{W}_{i,a}$ regular over $K$ and snc exceptional divisor.

   *Proof.*
   - Let $K$ be any field of char $p$ with $p$-basis $\{t\}$ and $a \in K^m$. Set $L = \mathbb{F}_p(t)\langle a \rangle_\lambda \subseteq K$. Then $L$ has $p$-basis $\{t\}$ (so $L$ is F-finite) and $K/L$ is separable (same $p$-basis $\{t\}$).
   - Apply Theorem M to $(\mathcal{F}_a)_{\mathrm{red}}$ over $L$ to get $\pi_L : W_L \to (\mathcal{F}_a)_{\mathrm{red}}$ regular over $L$.
   - Over any field of char $p$ with $p$-basis $\{t\}$, regularity of a finite-type algebra is equivalent to the extended Jacobian matrix $(\partial f/\partial x \mid \partial f/\partial t)$ having full rank at every prime (Jacobian criterion over imperfect fields, e.g. Matsumura, *Commutative Ring Theory*, §30 🟡 exact theorem number).
   - The derivation $D_t = \partial/\partial t$ acts on $\lambda$-coordinates by $D_t(a) = \sum_{j=1}^{p-1} j t^{j-1} \lambda_j(a)^p$, which is a $\lambda$-polynomial and commutes with specialization to any field with $p$-basis $\{t\}$.
   - Thus the Nullstellensatz certificate for regularity of $W_L$ (plus blowup and snc structure) is a quantifier-free $\mathcal{L}_{\mathrm{ring},\lambda}(t)$-formula $\theta_a(a)$ that remains valid after base change to $K$ (and at every $b$ satisfying $\theta_a(b)$).
   - Compactness of the quantifier-free Stone space $S_m$ for the theory of char-$p$ fields with $p$-basis $\{t\}$ yields a finite subcover $C_1, \dots, C_N$. ∎

   *(Why ordinary Zariski stratification fails without $\lambda$: the family $y^p = a_1 x^p + a_2$ is regular over $\mathbb{F}_p(t, a_1, a_2)$ because $a_1, a_2$ are $p$-independent there, yet singular at every specialization in $\mathbb{F}_p((t))^2$ because $p$-degree drops to $1$. Passing to $\lambda$-coordinates restores the true $p$-basis $\{t\}$.)*

4. **Campaign Pillar 2 closed, Pillar 1 sharpened ✅ (given Theorem M).**
   - Pillar 2 ($\text{(R4)}_D = \text{BQ-}w$) holds in all dimensions $D$ ([ROUTE_A_BRIDGE.md](ROUTE_A_BRIDGE.md), L4a/L4b).
   - By L12 (`ROUTE_A_BRIDGE.md`), decidability of the **full** theory $\mathrm{Th}(\mathbb{F}_p((t)), t)$ follows from **model completeness** of *any* r.e. subtheory $T \subseteq \mathrm{Th}(\mathbb{F}_p((t)), t)$ (no need for completeness of $T$ or Kuhlmann's Open Problem 6).
   - With Pillar 2 closed, Robinson's test reduces model completeness of $T$ to **Pillar 1**: $K_1 \preceq_\exists E$ for cofinal extensions $K_1 \subseteq E$ ($K_1 \models T$, $E \models \text{(A1)–(A4)}$).
   - **Projective regular reduction ✅:** Given any smooth geometrically integral $K_1$-variety $W$, take a projective closure $\overline{W}$ and apply Theorem M with $D = \overline{W} \setminus W$ to obtain a projective regular birational model $V \to \overline{W}$ over $K_1$, isomorphic over $W$. Every $K_1$-point of $V$ is smooth over $K_1$; by largeness of $K_1$ and $E$, $W(K_1) \neq \emptyset \iff V(K_1) \neq \emptyset$ and $W(E) \neq \emptyset \iff V(E) \neq \emptyset$. Hence Pillar 1 reduces to **projective regular geometrically integral $K_1$-varieties $V$**.

---

## 3. Why full $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is still open even given RoS

Over the standard DVR $R = \mathbb{F}_p[[t]]$, **Theorem A** resolves every fixed flat proper model $\mathcal{V} \to \operatorname{Spec} R$ to a regular model $\widetilde{\mathcal{V}}$ with snc special fibre. Every $R$-point then lands in the smooth locus of a multiplicity-$1$ component of $\widetilde{\mathcal{V}}_0$ (since $1 = v_t(t) = \sum e_i v_t(x_i)$ forces $r = 1, e_1 = 1$).

Four concrete walls separate this from full decidability:
1. **No uniform integral models in families.** Even in characteristic $0$, $xy = a$ needs $v(a)/2$ blowups over $R$, so blowup complexity is unbounded as $a \to 0$. Naive Artin–Winters minimal-model finiteness already fails at $d = 2$ (campaign Wave 47 `Thm 47A.3`: Kulikov Type III degenerations).
2. **Non-noetherian base in nonstandard models.** For nonstandard $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, $\mathcal{O}_{K_1}$ has rank $\ge 2$ and is non-noetherian, so Theorems A and D do not apply to $\operatorname{Spec}\mathcal{O}_{K_1}$.
3. **Total-space resolution does not smooth morphisms.** Descending to a f.g. $\mathbb{F}_p$-subalgebra $A_0 \subseteq \mathcal{O}_{K_1}$ and applying Theorem A + Raynaud–Gruson flattening yields a morphism $\widetilde{\mathcal{X}} \to \widetilde{S}$ between regular $\mathbb{F}_p$-varieties (to which the $\mathcal{O}_{K_1}$- and $\mathcal{O}_E$-points lift by properness), but the morphism itself can remain wildly ramified / non-toroidal.
4. **Valuation-theoretic view.** Popescu's ind-smoothness fails for immediate extensions in char $p$ because transcendence defect generates intermediate Artin–Schreier defect (see [KUHLMANN_REDUCTION.md](KUHLMANN_REDUCTION.md)).

---

## 4. Two concrete tracks forward (under RoS)

### Track 3A: Climb one quantifier — $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t, t) \implies \mathrm{Th}_{\forall\exists}$

By Theorem 1.4(f) of the 2025 Cambridge Core paper, **deciding $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t, t)$ (a single universal quantifier, with $t$) implies decidability of the entire $\forall\exists$ theory $\mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), v_t, t)$.**

- **New leverage from §2(3) ✅:** On $\mathbb{F}_p((t))$, every $\lambda$-function is $t$-adically continuous ($v(\lambda_j(a) - \lambda_j(b)) \ge \lfloor(v(a-b)-j)/p\rfloor$). Therefore, on any compact closed stratum where the uniform resolution $V_a$ of §2(3) is regular, the set $\{a : V_a(\mathbb{F}_p((t))) \neq \emptyset\}$ is **$t$-adically open** (by IFT, since every $\mathbb{F}_p((t))$-point of a regular variety is smooth). By compactness of $\mathbb{F}_p[[t]]$, "$\forall a \in \mathbb{F}_p[[t]],\ V_a(\mathbb{F}_p((t))) \neq \emptyset$" is **r.e.** (witnessed by a finite congruence-ball Hensel cover).
- **Two remaining sub-problems for Track 3A ❓:**
  1. Control the boundary where $a$ in an open $\lambda$-stratum approaches a closed $\lambda$-stratum $h(a) = 0$ (where the Hensel radius can shrink to $0$).
  2. Semi-decidability of the negation $\exists a \in \mathbb{F}_p((t))\ \forall x\ \neg\phi(a, x)$ (i.e. $\forall_1\exists$-completeness of an r.e. axiom scheme).

### Track 3B: Full model completeness via Pillar 1 on projective regular varieties

With Pillar 2 closed by Theorem M and Pillar 1 reduced to projective regular $K_1$-varieties $V$:
1. **Audit campaign T3 ($D = 1$, curves, Wave 46 `Thm 46S.1`):** this is the entire $D = 1$ base case of Pillar 1.
2. **Attack $D = 2$ (projective regular surfaces over $K_1$):** test whether §2(3) (Uniform F-finite Resolution in $\lambda$-families) + Theorem D (semistable reduction over DVRs) simplifies the two $D = 2$ walls from [REGION3_REGION4_ANALYSIS.md](REGION3_REGION4_ANALYSIS.md) (**AM-1 / PU-1** in Region 3, and **inseparable residue degeneration over $O_{w_0}$** in Region 4).
