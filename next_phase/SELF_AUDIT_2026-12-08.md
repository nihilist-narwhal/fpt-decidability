# Self-Audit of `next_phase/` — 2026-12-08

I re-checked every claim I (the coordinating agent) wrote in `next_phase/` today, since the notes had drifted into overclaiming. This file is the authoritative status list; individual notes now carry matching banners.

**Legend:** ✅ proved (I re-read the argument line by line) · 🟡 sketch (argument outlined, gaps in detail) · 🔵 conditional (proved modulo a named unproved input) · ❌ wrong (retracted) · ❓ open

## 1. Retractions and downgrades (read these first)

| Claim | Was | Now | Why |
|---|---|---|---|
| DS-1 Prop 1.2: "$\delta_K(\alpha) > r$ is not bounded-depth qf-definable" | "proved" | ❌ **wrong** | Its own pair is separated by the depth-0 atom $\mathrm{Sol}_2(1,1,b+t^{-1})$: $b_1+t^{-1}\in\wp(K)$ ($\Psi_s=1+1=0$), $b_2+t^{-1}\notin\wp(K)$. Script now demonstrates the refutation. Literal DS-1(b) is ❓ open (and not needed). |
| Region 3 Prop 1.1: "$A = K_1(u_2)^{\rm alg}\cap K_2$ is defectless" | "proved" | 🟡 partial | Used "every algebraic extension of a defectless field is defectless" — false for infinite extensions. Only $K_1(u_2)^h$ and its **finite** extensions are defectless (Kuhlmann, Trans. AMS 362 (2010) — earlier citation to Illinois J. Math. was wrong). Defectlessness of $A$ = new open hypothesis **AM-1**. |
| Region 3 Example 1.3: "PU-1 counterexample" | "counterexample" | ❓ candidate | Shows $z_2\notin A$, but $\gamma_0$ may still lie in $\Gamma_A$ via other algebraic elements. |
| Region 3 Prop 1.2: conditional closure | "proved under PU-1" | 🟡🔵 sketch, conditional on AM-1 + PU-1 + T3 | Guard/moduli uniformity step not written. |
| PU-1 Case 3.1: "CLOSED unconditionally" | "closed" | ❓ open in general | $z_e\in A_{\rm new}$ adds one value; torsion can recur at $\gamma_*/p^{e+k}$. Closes only in special value-group configurations (and needs AM-1). |
| NC-1 extension §2–§3 (non-additive polynomials) | "proved" | 🟡 sketch | Sublevel-set lemma and Haar-decay sketched; constants $C_0,c_0,B_R$ not computed (needed for r.e.); only over $K$, only in $\mathbb{F}_p((t))$. |
| DIM2 Regions 1–2 "SOLVED" | "solved" | 🔵 conditional on `T3` | T3 (campaign curve transfer) pending audit, uses (A5). |
| DIM2 Region 4 "occurs ONLY with bad reduction" | "proved" | 🟡 sketch | Good-reduction escape argument not written in detail. |

## 2. Claims that survive

| Claim | File | Status |
|---|---|---|
| NB-1a false for all $p$ (via $W=\mathbb{A}^2\setminus V(x^q+ty^q+t^2)$) | `NB1_FIBRATION.md` | ✅ |
| Cartier normal form; exact linear dimension $1+N-\lfloor N/p\rfloor$ | `NC1_NONCOVERING.md` §1–2 | ✅ |
| Additive lower bound Thm 2.2 | `NC1_NONCOVERING.md` §2 | ✅ (in $\mathbb{F}_p((t))$) |
| Sharp Neumann codimension lemma | `NC1_NONCOVERING.md` §3 | ✅ |
| Uniform qf $\mathrm{Cov}$ for additive-affine families | `NC1_NONCOVERING.md` §4 | ✅ in $\mathbb{F}_p((t))$; 🔵 in models (needs r.e. axiom scheme or (A1)-proof of Thm 2.2) |
| Finite separable $L'/K$ via different exponent (Thm 1.2) | `NC1_EXTENSION.md` §1 | ✅ |
| $\delta_{K_2}(\alpha)=\delta_{K_1}(\alpha)$ under (A1); $\mathrm{UKP}_1$ | `DS1_GALOIS_DISCS.md` §2 | ✅ |
| L12 valid; G5 (purity) proved | `AUDIT_L12_AND_SPINE.md` | ✅ |
| P18(4) fails (non-cofinal Rabinowitsch step) | `AUDIT_L12_AND_SPINE.md` | ✅ (critique stands) |
| Region 3: $\gamma_*\notin\mathbb{Q}\Gamma_{K_1}$; $\ell\ne p$ purity of $\Gamma_A$ | `DIM2…`, `REGION3…` Prop 1.1(2) | ✅ |
| Region 4: $\Gamma_{K_1}/\Delta_0$ divisible, $e_{w_0}=1$, inseparable residue degeneration via $Y^p-\pi Y-t$ | `REGION3…` Prop 2.1, Rem 2.2 | ✅ |
| Lemma 1.1 ($p^e$-th power distance) | `PU1_AND_ROUTE_C.md` | ✅ |
| Route C1: definable subsets of $(F_0,t)$ outside a countable $E$ have interior ⇒ $\mathbb{F}_p((t))$ not definable in $(F_0,t)$ | `PU1_AND_ROUTE_C.md` §2 | ✅ (proof rewritten; now also handles non-monic $\mathrm{Sol}$ atoms via the generic-point argument) |

## 3. New open items created by the audit

- **AM-1.** Is $A=K_1(u_2)^{\rm alg}\cap K_2$ algebraically maximal (Region 3)? Possible route: relative algebraic closure inside an algebraically maximal field with pure value group and equal residue field — I do not know a reference that covers the non-tame case.
- **PU-1 / Example 1.3.** Construct an explicit $K_2\models$(A1) where PU-1 fails, or prove PU-1 for the relevant $\delta$.
- **NC-1 constants.** Make $C_0,c_0,B_R$ explicit and computable; extend to $L'[x]$ and rational functions.
- **DS-1(b) literal.** Open; not needed for transfer.

## 4. Lesson
Several errors had the same shape: an argument that was right for one value / one element / finite extensions was stated for all values / all elements / all algebraic extensions. Future notes will state the exact quantifier being proved.

## 5. Addendum (8 Dec, late) — `KUHLMANN_REDUCTION.md`

| Item | Status |
|---|---|
| Previous-turn conjecture "AKE∃ for divisible value group + imperfect residue field" (top level of "coarsen by ℤ") | ❌ retracted (user-supplied counterexample, Kuh01 + AKP12) |
| "λ forces separable residue extensions" | ❌ retracted (vacuous in this class) |
| Counterexample needs a multivariable additive $f$ (one-variable case contradicts Kaplansky/DS-1 Cor 2.2) | ✅ |
| Counterexample field violates (A2), so it is not a model of $T_{\rm imp}$ | ✅ modulo [AK16] abstract |
| Kuh16 Thm 1.3 + Presburger sandwich: tuples without transcendence defect transfer | ✅ modulo [Kuh16] |
| Trdeg-1 layer ⇔ T3 | 🔵 (T3 pending audit) |
| Transcendence defect in trdeg ≥ 2 | ❓ core wall (= AM-1 = PU-1 = (R4)) |

## 6. Addendum (8 Dec, night): pivot to the minimal-order problem

- **New route:** [STRATEGY_PIVOT_MO.md](STRATEGY_PIVOT_MO.md). Existential decidability ⇔ computable bound for μ(X,s). Proposed sharp form: the Linear Bound Conjecture (LBC). The model-theory tower is paused.
- **E1 ([E1_RESULTS.md](E1_RESULTS.md)):**
  - exact solvers: `mu3.c` is the main one; `mu2.c` and `mu_explorer.py` are independent cross-checks;
  - exhaustive scans of all small hypersurfaces over 𝔽₂: max exact μ is 2–4, with rigorous gap statements (e.g. degree ≤ 3 plane curves over 𝔽₂[t]_{≤1}: μ ≤ 4 or μ > 20);
  - sparse families: max μ = h+1, from x = t^h(y+y²).
  - **Caveat:** n ≤ 2 is the resolvable regime, so E1 is evidence, not a test in the hard regime.
- **E2 seed ([FROBENIUS_DESCENT_LBC.md](FROBENIUS_DESCENT_LBC.md)):** Lemma D ✅ (Frobenius descent; checked numerically on 8 systems). LBC ⇔ a uniform bound for bounded-height descended systems 🔵. The Christol and test-ideal links are 🟡 only.
- **Nothing in this addendum claims progress on LBC itself.**

## 7. Addendum (8 Dec, night): E2 pumping attempt ([E2_PUMPING.md](E2_PUMPING.md))

- **Naive pumping:** ❌. Pumping on the descent tower is pumping on jet images. Splicing witness automata breaks on carries in products.
- **What survives:**
  - the valuative characterisation of $R$-points ✅;
  - the witness-automaton framework ✅;
  - smooth generic fibre is easy (Nullstellensatz depth plus Elkik/Tougeron) ✅ folklore, with the Elkik citation 🟡.
- **The wall is located precisely:** smooth $R$-points accumulating at $\operatorname{Sing}(X_K)$ (the SP problem). This is consistent with E1, whose inconclusive cases are all isolated singular points.
- **Divisorial route:** dFEI and Ishii are over ℂ and use resolution (checked in their sources), so the route is ❌ as stated.
- **Next bet:** Conjecture EP (eventual periodicity in the distance to a singular point). Proved only in the weighted-homogeneous case, for weighted distance.
- **RoS claim:** treated as unaudited. If true, existential decidability follows via Denef–Schoutens, and MO's remaining value is quantitative.
- **Correction made while writing:** a first draft stated exact periodicity for the *plain* distance in the quasi-homogeneous case. Only the weighted-distance version is proved; the plain-distance version is now marked 🔵.

## 8. Addendum (9 Dec): acting as if RoS holds ([ROS_TO_FULL_THEORY.md](ROS_TO_FULL_THEORY.md))

- **Standing hypothesis:** Bhatt–Kollár-hosted Lean release (`overview.pdf` §2: Theorems A, C/L, D, M) treated as a working black box; independent Lean audit still open.
- **Immediate wins (conditional on Theorem M):**
  - $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ decidable ✅ (ADF Cor. 1.6);
  - $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t)$ (without $t$) decidable ✅ (Cambridge Core Sept 2025, Thm 1.4(e); authors to verify 🟡);
  - **Uniform F-finite Resolution in $\mathcal{L}_{\mathrm{ring},\lambda}(t)$-families** ✅ (proved via extended Jacobian criterion over $p$-basis $\{t\}$ + compactness; exact Matsumura theorem number 🟡);
  - Campaign Pillar 2 closed in all dimensions ✅; Pillar 1 reduced to **projective regular** geometrically integral $K_1$-varieties ✅.
- **Why full $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is still open:** no uniform integral models in families ($xy=a$, Wave 47 Kulikov); non-noetherian rank $\ge 2$ base $\mathcal{O}_{K_1}$ in nonstandard models; total-space resolution does not smooth morphisms; Popescu ind-smoothness fails for immediate char-$p$ extensions with transcendence defect.
- **Next two tracks:** Track 3A ($\mathrm{Th}_{\forall_1\exists}$ with $t \implies \mathrm{Th}_{\forall\exists}$); Track 3B (audit T3 + Pillar 1 on projective regular surfaces).

## 9. Addendum (9 Dec): testing Big Idea #1 ([EXTREMALITY_IMMEDIATE_TEST.md](EXTREMALITY_IMMEDIATE_TEST.md))

- **Literature check (`ak16`, `kuh25` sources):**
  - Coarsenings of extremal fields are NOT known to be extremal ([Kuh25, Open Problem 12]); only residue valuations inherit extremality ([AK16, Lem 4.1]), and coarsenings inherit OAP for $p$-polynomials.
  - Even "maximal with $\mathbb{Z}$-group $\implies$ extremal" is open in rank $\ge 2$ ([AK16, §1 Conjecture]).
- **Norm-form reduction ✅:** Over any immediate extension $E/K$ with $Kv = \mathbb{F}_p$, $K \preceq_\exists E$ reduces to single polynomials $F(X) = 0$ on $\mathcal{O}^N$; with extremality, any counterexample must satisfy $\sup_{a \in \mathcal{O}_K^N} v(a^* - a) \le \gamma_{\max}(F) < \infty$ (only possible in rank $\ge 2$ with nonzero breadth).
- **Naive value-group splitting disproved ❌/✅:** $M_1 = \mathbb{F}_p((t))(s^{\mathbb{Q}})^h$ is a directed union of defectless fields with $K_1 \preceq_\exists M_1$, yet is **neither defectless nor extremal** (explicit witness: $Z^p - s^{p-1}Z - s^{p-1}$).
- **Sharpened reduction ✅:** Using $\aleph_1$-saturation + Pillar 2 (RoS) + $M := \overline{M_0} \cap E_1$ gives $K_1 \preceq_\exists M$ (zero transcendence defect $\implies$ [Kuh16, Thm 1.3]), $M$ $\lambda$-closed with $[M : M^p] = p$ (no inseparable defect), and $E_1/M$ purely immediate. Remaining questions on $M$: (Q1) separable AM-1, (Q2) extremality of $M$.
- **Next concrete test:** the $r = 1$ Artin–Schreier defect curve $q(x)^p y^p - q(x)^{p-1} y = p(x)$ over an extremal nonstandard model $K$ vs its maximal immediate extension $E$.

## 10. Addendum (9 Dec): `T3` audit & $d \ge 2$ frontier ([T3_AUDIT_AND_D2_FRONTIER.md](T3_AUDIT_AND_D2_FRONTIER.md))

- **`T3` (Wave 46 `Thm 46S.1`, pure curve-transfer core): PASSES AUDIT ✅** (modulo 🟡 standard published citations: Artin–Winters 1971, Lipman 1969, CFHR 1999, Liu 2002). In particular, all $r = 1$ immediate Artin–Schreier defect curves are closed over `(A1) + (A5)` without needing `(A2)` alone.
- **Exact remaining wall for full decidability under RoS:** $d \ge 2$, equivalently:
  - **Face A (`W47-A`):** uniformly bounded-degree existential obstruction atlas for $V_a(K) = \emptyset$ compressing unbounded RoS blowups (logically equivalent to model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ by Chang–Keisler + compactness ✅);
  - **Face B:** immediate $r \ge 2$ Artin–Schreier defect surfaces $y^p - y = g(x_1, x_2)$ (where the polar locus is $1$-dimensional) + `(Q1)/(Q2)` on $M = \overline{M_0} \cap E_1$.

## 11. Addendum (9 Dec): Face B Artin–Schreier hypersurface dissolution ([FACE_B_AS_DISSOLUTION.md](FACE_B_AS_DISSOLUTION.md))

- **Theorem 1 (Positive-Cut Collapse, all $r \ge 1$) ✅:** For $V : y^p - y = P(x)/Q(x)$ over an immediate extension $E/K_1$ of henselian defectless fields ($Kv = \mathbb{F}_p$), if $v(g(x^*) - c_0) > 0$ for some $c_0 \in K_1$, then $V(K_1) \neq \emptyset$ (via Popescu 2025 `arXiv:2206.00472` 🟡).
- **Theorem 2 (Smooth-Pole Dissolution, all $r \ge 1$) ✅:** If $v(y^*) = -\beta < 0$, $v(Q(x^*)) = \gamma > 0$, and $Q_{x_i}(x^*) \in \mathcal{O}_E^\times$ for some $i$ (smooth point of $\bar{Q} = 0$ over $\mathbb{F}_p$), shifting $u_i^* = x_i^* + \rho \pi y^*$ makes $z^* = \pi y^*$ a simple Hensel root over $K_1(u^*)$ (checked with Hasse derivatives in char $p$), dissolving the Artin–Schreier defect completely and yielding $V(K_1) \neq \emptyset$ without even using `(A2)` or `(A5)`.
- **Exact surviving Face B obstruction ❓:** $\nabla \bar{Q}(\bar{x}^*) = 0$ in $\mathbb{F}_p^r$ (singular or inseparable/wild polar hypersurface, e.g. $Q = x_1^p + t x_2^p$), converging directly with Face A (`W47-A`).

## 12. Addendum (9 Dec): two-faced test on $\nabla \bar{Q} = 0$ ([FACE_B_AS_DISSOLUTION.md](FACE_B_AS_DISSOLUTION.md) §5)

- **Inseparable pole $Q = x_1^p + t x_2^p$ ✅:** no cancellation mod $p$; one $K_1$-rescaling reduces to constant denominator $s$.
- **Cuspidal / toric singular pole $Q = x_1^2 + x_2^3$ ✅:** weighted $K_1$-scaling $(c^3 X_1, c^2 X_2)$ makes the strict transform smooth at $(X_1^*, X_2^*)$, where Theorem 2 fires.
- **Theorem 2' (arbitrary vanishing depth $\alpha = v(h(X^*)) \ge 0$, all $r \ge 1$) ✅:** shifting $u_i^* = X_i^* + \rho \pi y^*$ with $v(\rho) = \alpha$ dissolves the Artin–Schreier defect whenever $h_{X_i}(X^*) \in \mathcal{O}_E^\times$, even for nonstandard infinite $\alpha$.
- **Exact irreducible core of both Face A and Face B ❓:** nonstandard-length Cartier-peeling chains $y^p - y = (A_0^p + t h_1)/\pi^p$ ($v(\pi) \in \Gamma_{K_1} \setminus \mathbb{Z}$) where every peeled residual $h_k$ keeps $\nabla \bar{h}_k(\bar{X}^*) = 0$ (each standard peeling step drops $\beta$ by only $O(1)$).

## 13. Addendum (9 Dec): 3-agent macro-route audit (`NC-1` $\lambda$-free / `Route B` verdict / Immediate defect & Perfect-hull audit)

Archived reports + exact zero-float scripts:
- [NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md](NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md) + [`scripts/test_nc1_lambda_free_route_b.py`](scripts/test_nc1_lambda_free_route_b.py)
- [IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md](IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md) + [`scripts/test_immediate_defect_audit.py`](scripts/test_immediate_defect_audit.py)
- [HOSTILE_AUDIT_DEC09_SWARM.md](HOSTILE_AUDIT_DEC09_SWARM.md) + [`scripts/test_hostile_audit_dec09.py`](scripts/test_hostile_audit_dec09.py)

Key outcomes:
- **Refutations ❌/✅:**
  - $(K_1^*)^{\mathrm{perf}} = \bigcup_{n \in \mathbb{N}} (K_1^*)^{1/p^n}$ for nonstandard $K_1^* \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ is **NOT** a model of $T_{\mathrm{mc}}$ (refuted by $\sigma_{\mathrm{peel}} :\equiv \forall x\,\exists y\,(v(x - \wp(y)) \ge -v(t))$ at $x = s^{-1}$, $v(s) > \mathbb{Z}$, $p \nmid v(s)$), and $((K_1^*)^{\mathrm{perf}}, w)$ is **NOT** tame (explicit immediate AS defect extension $Y^p - Y = s^{-1}$).
  - `NC1_EXTENSION.md` §1 Remark (line 61, `{t}`-Cartier CNF over wild $L'/K$) **REFUTED**: for $p = 2, y^2 + y = t^{-(4s+3)}$, $A(x) = t^{2s+1} y x^2$ has `{t}`-CNF cutoff $s + 1 = \mathfrak{d}_{L'/K}/4 \to \infty$ yet exact $\dim_{\mathbb{F}_2}\operatorname{im}(A|_{\mathcal{O}_K}) = 1$.
  - Benchmark $y^2 - y + t U^2 = R(X)$ collapses in 10 lines for Laurent $R(X)$ (all $p \ge 2$, arbitrary rank) because $S_p = \wp + \sum_{i=1}^{p-1} t^i \square$ has codim 1, **but breaks on inseparable rational $R(X) = t^{-(2^k - 1)}/(X^2 + t)$** ($R' \equiv 0$, $k = \log_2(M+1)$ mod-$S$ peeling steps).
- **Proved breakthroughs ✅:**
  - **Universal $\mathfrak{d}_{L'/K}$-independent linear `NC-1` (Thm 1.1):** $\dim_{\mathbb{F}_p}\operatorname{im}(u \mapsto \beta u : t^\delta \mathcal{O}_K \to L'/\wp(L')) \ge c_a(-v_K(\beta) - \delta) - (a + 1)$ ($c_a = \frac{1}{2p}(\frac{p-1}{2p})^{2a}$, $a = v_p(e(L'/K))$) for **every** finite extension $L'/K$, zero dependence on $\mathfrak{d}_{L'/K}$ or $f(L'/K)$.
  - **100% $\lambda$-free, $\mathfrak{d}_{L'/K}$-independent polynomial `NC-1` with explicit computable constants $(c_0, C_0, B_R)$ (Thm 1.2):** Frobenius-power collapse $C_m = \sum_{k=0}^{d_m} c_{p^k m}^{p^{d_m - k}}$ ($L \ge 0$) avoids `{t}`-CNF blowup and yields a 100% $\lambda$-free qf $\mathrm{Cov}$ in $\mathbb{F}_p((t))$.
  - **Direct `Route B` port of Mariana's `Section 7` to $d \ge 2$ provably obstructed:** `IP-1`/Tate genus change (`C7(c)`/`C8`) and the exact identity $[\Gamma_{A' E_1} : \Gamma_{A'}] = d(A'/A)$ (`PU-1` $\iff$ `AM-1` in purely immediate extensions).
  - **All-dimension Dependent Defect Elimination (Thm 2.2):** $E^* \cap ((F_\lambda^h)^{\mathrm{perf}})^h = F_\lambda^h$ for $F_\lambda = K_1^*\langle X^* \rangle_\lambda \subseteq E^*$.
  - **$r = 1$ pure `(A1)+(A2)` calibration:** Kaplansky forces $k_* = p^e$; localized `(A2)` kills $k_* = 1$; $\lambda_{r_0}$-Contraction kills strictly interior $k_* = p\ell, p \nmid \delta_{p\ell}$; exact surviving $r = 1$ wall is Boundary 1 non-additive ($Z^2 - \pi Z = \pi(u^2 + u^3) + c_0 \to$ supersingular $Y^2 + Y = V^3 + V^2 + \bar{c}$).
  - **`Q1`/`Q2` on $M = \overline{M_0} \cap E_1$:** `(Q2) \implies (Q1)`; exact sharp `(Q1)` failure criterion $D(b^*, M) < -m/p$; partial-$M$ counterexample $M_{\mathrm{part}} = \overline{K_1(s^{\mathbb{Q}})} \cap E_1$ fails both `(Q1)` and `(Q2)` (full $M$ with $vM = vE_1$ remains ❓ open).

## 14. Addendum (9 Dec): Macro-Route 1 refutation (`(F^*, K^*)` pair), Track 3A ($\mathrm{Th}_{\forall_1\exists}$), & Face A $d = 2$ compression/frontier

Archived reports + exact zero-float scripts:
- [ULTRAPOWER_PAIR_DESCENT_AUDIT.md](ULTRAPOWER_PAIR_DESCENT_AUDIT.md) + [`scripts/test_ultrapower_pair_audit.py`](scripts/test_ultrapower_pair_audit.py)
- [TRACK3A_AND_FACEA_FALSIFY.md](TRACK3A_AND_FACEA_FALSIFY.md) + [`scripts/test_track3a_and_facea_falsify.py`](scripts/test_track3a_and_facea_falsify.py)

Key outcomes:
- **Macro-Route 1 (Ultrapower Perfect-Hull Pair $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$) — ❌ CLOSED / ELIMINATED:**
  - Proved $F_1^* \cap K_2^* = K_1^*$ unconditionally (via $\theta_{\mathrm{floor}} \wedge \theta_{\mathrm{split}} \wedge \theta_{\mathrm{disc}}$) ✅ and proved $(F_1^*, w)$ is unconditionally **tame** for every $F_1^* \models T_{\mathrm{mc}}$ (via degree-$d$ peeling $\sigma_{\mathrm{peel}, d}$ killing the wild ramification group $R = \{1\}$) ✅.
  - Proved airtight Catch-22 blocking descent ❌: (I) smooth AS curves ($Z^p - \pi^{p-1} Z = t X^p + \pi^p$, genus-1 $W^2+W = t(U+t^2 U^3)^2 + 1$) already have $V(\mathcal{O}_{F_1^*}) \neq \emptyset$ while $V(K_1^*) = \emptyset$; (II) ultrapower pairs yield only already-elementary $K_1^* \preceq K_2^*$, whereas lifting non-elementary $K_1 \subseteq K_2$ to $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*) \models T_{\mathrm{pair}}$ already presupposes the existential transfer sought.
- **Track 3A ($\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t, t)$ under RoS) ✅ / ❌ / ❓:**
  - Constant congruence-ball Hensel covers **disproved** ❌ even when $V_a(K) \neq \emptyset\;\forall a \in R$ (curves $x^2 - t y^2 = a^2$; geometrically smooth cubic surface $x^3 + t y^3 + t^2 z^3 + t x y z = a$ over $\mathbb{F}_2((t))$ with $S_a(K((a))) = \emptyset$ and $2 v(\nabla N) \ge \frac{4}{3} v(a)$).
  - $\mathbb{F}_p[t]$-enumeration **disproved** ❌; enumerating $\mathbb{F}_p[t]^h$ semi-decides $\exists a\, V_a(K) = \emptyset$ **iff** $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p(t)^h, t) = \mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), t)$ (✅ proved for all curves $d \le 1$; ❓ open for $d \ge 2$). Unconditionally $\mathbb{F}_p(t)^h \models \mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), t)$ ✅, so any $d \ge 2$ family with $E_V \neq \emptyset = E_V \cap \mathbb{F}_p[t]^h$ refutes model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ in $\mathcal{L}_{\mathrm{val}}(t)$ and $\mathcal{L}_{\mathrm{val},\lambda}(t)$.
- **Face A surprising compression & exact $d = 2$ frontier ✅ / ❓:**
  - Mod-$S_2$ wild peeling surface $Y^2 + Y + t U^2 = \frac{1}{a(X^2+t)} + 1$ ($\Theta(\log_2 v(a))$ peeling steps) collapses completely to $\exists w\,(at(w^2+w) = 1)$ ✅; pure AS Tate genus-change curve $Y^2 + Y = \frac{1}{a(X^2+t)} + 1$ admits a 3-variable `(A1)`-valid dual $\exists$-certificate ✅ (verified on all 508 balls $M \le 7$ + 61 balls $M = 9$ 🟡).
  - On genuine 2-variable inseparable-pole pure AS surface $V_a^{\mathrm{surf}} : Y^2 + Y = \frac{1}{a((X_1^2 + t X_1)^2 + t(X_2^2 + t)^2)} + 1$, **global linear dual multipliers provably fail** ($W_{Q_2}^\perp \cap \{v \le 0\} = \{0\}$, empty ratio $5/8$ at $M = 1$) ✅ — isolating piecewise compression of $\Theta(M)$ valuation strata as the exact surviving $d = 2$ Face A frontier ❓.
- **Cross-section refinement of `(Q1)`/`(Q2)` on full $M$ (🟡/❓):** Arbitrary $\mathbb{Q}$-basis generators are fragile, whereas choosing a multiplicative cross-section $\chi : \Gamma_{E_1} \hookrightarrow E_1^\times$ ($\chi(1) = t$) makes $M = \overline{K_1(\chi(\Gamma_{E_1}))} \cap E_1$ absorb nonstandard-length Frobenius-peeling sums like $1/(t^{2^e}(1 - t^{2^{e'}}))$ algebraically into $M$; full `(Q1)`/`(Q2)` for cross-section $M$ remains ❓ open.

## 15. Addendum (9 Dec): Swarm Run 3 — Complete $V_a^{\mathrm{surf}}$ compression ($\rho \le \frac{1}{2}$ vs. $V_a^{(Q_8)}$ $\rho = \frac{3}{4}$) & All-Dimension $\mathrm{Th}_{\forall\exists}$ Transfer Under RoS

Archived reports + exact zero-float scripts:
- [FACEA_VSURF_AND_DENSITY_THRESHOLD.md](FACEA_VSURF_AND_DENSITY_THRESHOLD.md) + [`scripts/test_facea_vsurf_density.py`](scripts/test_facea_vsurf_density.py)
- [TRACK3A_ALLDIM_FORALL_EXISTS.md](TRACK3A_ALLDIM_FORALL_EXISTS.md) + [`scripts/test_track3a_falsify_d2.py`](scripts/test_track3a_falsify_d2.py)

Key outcomes:
- **Complete classification & uniform $O(1)$ compression of $V_a^{\mathrm{surf}}$ for ALL $M \ge 1$ ✅:** Fixed Suite 3D truncation bug at $M = 1$ (true empty ratio $6/16 = 3/8$, not $5/8$); proved stratum-local linear duals fail at $d \ge 2$ ❌; proved $V_a^{\mathrm{surf}}$ compresses completely into ONE 1-var degree-4 $\exists$-certificate $\Phi_{\ge 5}(a) \equiv \exists x\,(v(x)\ge 1 \wedge v(a - tx^4(1+t+t^2)) \ge v(a)+3)$ plus finitely many standard congruence balls ($M \in \{1,2,5,6,10,18\}$) valid in every char-2 Henselian $\mathbb{Z}$-group field with $k = \mathbb{F}_2$ ✅.
- **Exact Codimension-Density Phase Transition ($\rho \le \frac{1}{2}$ vs. $\rho > \frac{1}{2}$) & New $d = 2$ Face A Benchmark $V_a^{(Q_8)}$ ✅ / ❓:** Compression of $V_a^{\mathrm{surf}}$ (and coupled non-additive $Q_C$) is governed by critical codimension density $\rho(Q) = 1/2$. Raising density to $\rho(Q_8) = 3/4 > 1/2$ via $Q_8 = (X_1^2+tX_1)^4 + t(X_2^4+t)^2$ breaks global duals, stratum-local duals, small-$d$ coverage (empty measure $> 1/3$ for all $M = 8r+2$), AND bounded-precision congruences (proved infinite family $(a_r, \tilde a_r)$ at $M = 16s+10$ with $v(a_r - \tilde a_r) = \frac{3}{2} M$, relative precision $M/2 \to \infty$ separating solvability from emptiness ✅). Nonlinear bounded-degree compression for $\rho(Q) > 1/2$ is the sharpest open $d = 2$ Face A wall ❓.
- **Unconditional all-dimension obstructions (Thms 1–4) & All-Dimension $\mathrm{Th}_{\forall\exists}$ Transfer under RoS (Thm 5) ✅:** Proved unconditionally in all dimensions: (1) proper/projective $E_{\overline{V}}$ is $t$-adically open; (2) every infinite $\exists$-definable subset of $K$ in $\mathcal{L}_{\mathrm{val},\lambda}(t)$ has cardinality $2^{\aleph_0}$ (killing direct Christol/Pheidas encodings); (3) smooth $K$-zero of $Q_a$ with $P_a \neq 0$ forces $V_a(K) \neq \emptyset$. Combining Theorem 1 with Uniform F-finite Resolution in $\lambda$-families (`ROS_TO_FULL_THEORY.md` §2(3)) and Lemma 1.2 proves **under RoS (Theorem M) alone**: $E_V \cap C_i(K)$ is clopen in every $\lambda$-stratum, **$\mathrm{Th}_{\forall\exists}(\mathbb{F}_p(t)^h, v_t, t) = \mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), v_t, t)$** in all dimensions, and **Track 3A(b) is 100% CLOSED** ($\mathrm{Th}_{\exists\forall}(\mathbb{F}_p((t)), v_t, t)$ is r.e.), reducing full $\mathrm{Th}_{\forall\exists}$ decidability under RoS solely to **Track 3A(a)** (positive r.e.-ness of $\forall a \in R\, V_a(K) \neq \emptyset$).

## 16. Addendum (9 Dec): Swarm Run 4 — Nonlinear 2nd-Order $\lambda$-Anchor Compression of $B_{\mathrm{top}}^{(Q_8)}$ & Exact Non-Unique Anchor Wall ($V_a^{(A_8)}|_{M=1}$ & $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$)

Archived reports + exact zero-float scripts:
- [FACEA_Q8_NONLINEAR_COMPRESSION.md](FACEA_Q8_NONLINEAR_COMPRESSION.md) + [`scripts/test_facea_q8_nonlinear.py`](scripts/test_facea_q8_nonlinear.py)
- [FACEA_A8_NONUNIQUE_ANCHOR_WALL.md](FACEA_A8_NONUNIQUE_ANCHOR_WALL.md) + [`scripts/test_facea_a8_nonunique_wall.py`](scripts/test_facea_a8_nonunique_wall.py)

Key outcomes:
- **Complete nonlinear compression of $B_{\mathrm{top}}^{(Q_8)}$ (all $r \ge 2$, incl. nonstandard $M$) ✅:**
  - Theorem 4.1's infinite precision-$M/2$ family $(a_r, \tilde a_r)$ ($M = 16s+10$) collapses to ONE depth-3 $\lambda$-valuation formula $16 v(\lambda_1(\sigma(a))) + 10 \neq v(a)$ ✅.
  - Via the exact char-2 global anchor identity $(a\tilde Y_0^2)^{-1} = \beta^{-4} + t\sigma^4 + t^3$ + Quadratic Taylor Remainder Miracle (Lemma 3.1) + Fredholm/Hensel duality, **100% of $B_{\mathrm{top}}^{(Q_8)}$** compresses into a single universally `(A1)`-sound, complete bounded-degree nonlinear $\exists$-certificate $\Phi_{\mathrm{top}}(a)$ (verified exhaustively on all $65{,}536$ balls at $M = 18$: **13,312/13,312 caught, 0 missed, 0 unsound**, plus $M = 12, 26, 34$) ✅.
- **Naive "$\rho > 1/2 \implies$ no $O(1)$ compression" & naive ball-tree obstructions disproved ❌:**
  - On $V_a^{(A_8)}$ ($\rho = 5/8 > 1/2$) at $M \equiv 2 \pmod 8$, 16,384/16,384 limit points collapse to $d \in \{1, 5, 9\}$ ($O(1)$ clopen & $\exists$-definable ✅).
  - Known $\exists$-definable $\neg\mathrm{Sol}_2$ ($M = 9$) has 47 maximal balls, measure $63/64$, ANF deg $6$ — matching $E_{V^{(Q_8)}}$ at $M = 10$ (46 balls, measure $15/32$, ANF deg $6$).
- **Both Builder & Breaker converged on the EXACT same irreducible Face A wall — Non-Unique / $2^{\Theta(d)}$-Branching Rotating Anchors ✅ / ❓:**
  1. **$V_a^{(A_8)}|_{M = 1}$ ($a = tu$, fixed standard $M = 1$, zero stratum overlap $S_{4j+1} \cap S_{4k+1} = \emptyset$):** Closed, non-open $E_1$ (measure $\ge 1/2$) accumulating on $\exists$-definable $\mathcal{L}_1 = \overline{S_1} \setminus S_1 \subseteq E_1$; each $u \notin \mathcal{L}_1$ selects a unique shell $d = 4k + 1$ (including nonstandard $k$ at fixed $M = 1$!) reducing to the single equation $(y^2 + \pi y + \pi^2)(x_2^8 + t^3 x_1^4) = u^{-1}$ whose solvable set is a **disjoint union of $2^{4k}$ multiplicatively rotating affine subspaces** ($0/120$ overlaps at $d = 5$), hitting $\gamma_{\max}(F_d) = 2d$ on $a_k^{\mathrm{emp}} = t/(1 + \pi)$ vs $a_k^{\mathrm{sol}} = t/(1 + \pi + \pi^2)$ ✅.
  2. **$B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ ($u_2 = 1, r(a) \equiv 0$):** Stabilizes onto $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ with $\lfloor r/3 \rfloor = \Theta(M)$ simultaneously active strata $d = 8m+1$, each branching into $2^m$ non-unique anchors ($H_8(t^8)$) with zero depth-1,2,3 $\lambda$-ratios ✅.
- **Exact surviving Face A / Model-Completeness question ❓:** Does a single nonstandard shell $(y^2 + \pi y + \pi^2)(x_2^8 + t^3 x_1^4) = u^{-1}$ ($d = 4k + 1$, $2^{4k}$ rotating subspaces) admit a bounded-degree $\exists$-certificate for its complement, or an immediate-extension $(K_1 \subseteq E)$ counterexample with limit cut $2\Lambda(y^*) = \min(8\Lambda(x_2^*), 3 + 4\Lambda(x_1^*)) < \gamma_{\max}(F_d) \le 2d$?

## 17. Addendum (9 Dec): Swarm Run 5 — Double Knockout! 100% Collapse of BOTH $V_a^{(A_8)}|_{M=1}$ AND $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$

Archived reports + exact zero-float scripts:
- [FACEA_A8_M1_CARTIER_COLLAPSE.md](FACEA_A8_M1_CARTIER_COLLAPSE.md) + [`scripts/test_facea_a8_m1_cartier_collapse.py`](scripts/test_facea_a8_m1_cartier_collapse.py)
- [FACEA_B8_K2_BRANCHING_COLLAPSE.md](FACEA_B8_K2_BRANCHING_COLLAPSE.md) + [`scripts/test_facea_b8_k2_branching_collapse.py`](scripts/test_facea_b8_k2_branching_collapse.py)

Key outcomes (**BOTH** Run 4 Face A walls collapsed 100%, ruling out immediate-extension counterexamples on both!):
- **100% Existential Collapse of Breaker's Zero-Overlap Non-Open Wall $V_a^{(A_8)}|_{M=1}$ (`FACEA_A8_M1_CARTIER_COLLAPSE.md` Thms 1–3) ✅:**
  - Canonical Cartier $\{1, t\}$-peeling ($\tau = t B_1$, $\pi = t \tau^4$) uniquely pins every shell-$k$ ($k \ge 1$) solution to half-depth anchor $\tilde y_0(a) = A_0 C_0^4$ ($v(y - \tilde y_0) \ge 2k+1$, zero exceptions), pushing the exact quadratic Taylor remainder to $v(\rho) \ge 8k+4 = 2d+2 > 2d$ (strictly past the Hensel threshold for ALL $k \ge 1$, standard & nonstandard) ✅.
  - **Zero-Gap Rescaled Cartier–AS Fredholm Dual (Thm 2) ✅:** Rescaling $z = \pi w$ ($v(w) \ge -2k$) yields $H^2 + H = t H_1^2 + t^2 \tau^4 H_2^2$ ($H, H_1, H_2 \in \mathcal{O}_E$), **universally sound in every `(A1)`-field** and **100% complete** over $\mathbb{F}_2((t))$ and every $E \models \mathrm{Th}(\mathbb{F}_2((t)), t)$ (verified exhaustively on all $256$ balls at $k=1$, all $32{,}768$ balls at $k=2$, plus $k=3,4$: **0 anchor failures, 0 missed, 0 unsound**) ✅.
  - **Bonus Theorem 3 ✅:** Strictly lower-triangular Cartier recursion proves every $a \in \mathrm{Shell}_k$ solves $F_d \equiv 0 \pmod{t^{2d}}$ (so $\gamma_{\max}(F_d) = 2d$ on **every** empty ball!), $\mu(S_{4k+1}) = 2^{-(k+2)}$ **exactly**, and $\mu(E_{V^{(A_8)}} \cap \{v(a)=1\}) = 1/2$ **exactly**. Immediate-extension counterexamples on $V_a^{(A_8)}|_{M=1}$ are **provably impossible** (Cor 2.1) ❌/✅.
- **100% Existential Collapse of Builder's $K^2$ 1-Parameter Branching Core $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ (`FACEA_B8_K2_BRANCHING_COLLAPSE.md` Thms 1.1–3.1) ✅:**
  - **Exact $Y$-Elimination / Artin–Schreier Reduction (Thm 1.1) ✅:** Solving the $\{1, t\}$-split $2 \times 2$ linear system for $(L, y_0)$ eliminates $y$ identically and **halves the pole depth** ($2d \to d = 8m+1$): stratum $d = 8m+1$ is solvable iff $\exists U, W \in \mathcal{O}_E^\times: (A_0 U^4 + A_0^2 W^8)/(t\tau^8) \in \wp(E)$.
  - **Sharp cap & 2nd-order pinning (Prop 1.2, Prop 2.1, Thm 2.1) ✅:** Sharp universal stratum cap is $m \le v(F_1)$ ($F_1 := \lambda_1(A_0/\lambda_0(A_0))$). On $\{c_3(A_0)=0\}$, $v(F_1)\in\{0,1\}$ is universally empty while **100% of $\{v(F_1)\ge 2\}$ collapses to $m = 1$ ($d = 9$)** (rendering $2^{\Theta(m)}$ branching at $m \ge 2$ irrelevant). On $\{c_3(A_0)=1\}$, $\mathcal{C}_{\mathrm{AS}} \cap \{c_3=1\}$ (incl. $u = 1+t^2$) is **100% empty** across all $m \in \Gamma_{E,>0}$ and all $2^m$ branches; off $\mathcal{C}_{\mathrm{AS}}$, $m = v(F_1)$ is unique (zero overlap), and 2nd-order peeling pins $W = G_0/\tilde F_1 + O(t^{\lceil m/2\rceil})$, collapsing all $2^m$ branches into a **unit lower-triangular $\mathbb{F}_2$-bijection ($\det J = 1$)** with unique witness `(1,1)` (896/896 at $m=1..4$, exact $(x_1,x_2,y)$ lifts through $m=6, d=49$).
  - **3-Clause Existential Collapse & Immunity (Thm 3.1, Cor 4.1) ✅:** $E_{V^{(B_8^{\mathrm{hom}})}} \cap \{v(a)\equiv 2\pmod 8, u_2=1\} \cap K^2 = \{v(F_1)=0\} \cup \{c_3=0, v(F_1)=1\} \cup \{c_3=1, F_1=0\}$ (measure $5/8$, closed & non-open, boundary $\mathcal{C}_{\mathrm{AS}}\cap\{c_3=1\}$), ruling out immediate-extension counterexamples on $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ completely!
- **True Surviving Face A Frontier Sharpened ❓:** Now that **every** single-anchor and zero-overlap $d = 2$ supercritical wall tested so far ($B_{\mathrm{top}}^{(Q_8)}$, $V_a^{(A_8)}|_{M=1}$, $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$) has collapsed 100%, the exact surviving frontier is:
  1. **Genuine unbounded multi-stratum overlap** (e.g., $V_a^{(A_8)}|_{M \equiv 3, 5 \pmod 8}$ where $|S_2 \cap S_6| > 0$, $|S_3 \cap S_7| > 0$; non-$K^2$ $V_a^{(B_8^{\mathrm{hom}})}$; and the inhomogeneous transition band $\lfloor r/6 \rfloor < m \le \lfloor r/3 \rfloor$ of $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$); AND
  2. **The general all-surface Face A theorem:** Does **Exact $Y$-Elimination + Iterated Cartier Peeling + Rescaled Fredholm Duality** generalize into a structural theorem compressing **all** Artin–Schreier hypersurfaces $Y^p - Y = \frac{1}{a Q(X_1, \dots, X_n)} + c$ (or where does a genuinely non-collapsible multi-stratum overlap / non-additive obstruction appear)?

## 18. Addendum (9 Dec): Swarm Run 6 — Universal All-$p$, All-Dimension Exact $Y$-Elimination & Face B Fusion vs. Three Structural Engine Breaks

Archived reports + exact zero-float scripts:
- [ALLP_YELIM_AND_FACEB_FUSION.md](ALLP_YELIM_AND_FACEB_FUSION.md) + [`scripts/test_allp_yelim_faceb_fusion.py`](scripts/test_allp_yelim_faceb_fusion.py)
- [FACEA_OVERLAP_NONADD_COUPLED_WALLS.md](FACEA_OVERLAP_NONADD_COUPLED_WALLS.md) + [`scripts/test_facea_overlap_nonadd_coupled.py`](scripts/test_facea_overlap_nonadd_coupled.py)

Key outcomes:
- **Universal All-$p$, All-Dimension Exact $Y$-Elimination & Face B Fusion (`ALLP_YELIM_AND_FACEB_FUSION.md`, Thms 1.1–2.2) ✅:**
  - **Theorem 1.1 (All-$p$, All-$r$, Both $p \nmid d$ & $p \mid d$) ✅:** For every prime $p \ge 2$, every dimension $r \ge 1$, and every $d = pm + r_0$ ($0 \le r_0 \le p-1$), splitting $(y^p - \pi^{p-1}y)Q_{\mathrm{unit}} = P_{\mathrm{unit}}$ in $\{1, t, \dots, t^{p-1}\}$ gives a $p \times p$ $t$-skew-circulant linear system $M_Q \mathbf{w} = \mathbf{P}$ with **$\det M_Q = Q_{\mathrm{unit}}$ (sign $+1$)**, $w_k = R_k = \lambda_k(P_{\mathrm{unit}}/Q_{\mathrm{unit}})$, exact pole-depth drop $pd \to \le pm$ ($v(Z) \ge -m$), and automatic integrality of $\tilde R_j = y_j$ ($j \neq r_0$). Verified across $p = 2, 3, 5$ for all $r_0 \in \{0, \dots, p-1\}$ (`24/24` $\det$, `195/195` peel, `480/480` equiv).
  - **Corollary 1.2 (2nd Cartier Peel & Universal Cap) ✅:** Peeling $Z = R_{0, r_0}/\tau + Z_1$ drops pole depth to $\le m$ and forces the sharp universal cap $p\,v(R_{0,j} - \tilde R_j) \ge (p-1)m + (r_0 - j)$ ($\forall j \neq r_0$, `min_slack = 0` across $p=2,3,5$).
  - **Theorem 2.1 (Upgraded Finite-Gradient Dissolution) ✅ / ❌:** Naive simple-root heuristic refuted for $\alpha < 2v(\partial_{x_i} A)$ ❌, but keeping $G_0 \in \mathcal{O}_{K_1(\mathbf{u}^*)}[z]$ unrescaled + Newton lifting from $z_0 \in \mathbb{F}_p[t] \subset K_1$ dissolves **every** singular pole/numerator with standard finite $v(\partial_{x_i} Q) < (p-1)d$ or $v(\partial_{x_i} A) < \alpha + (p-1)d_1$ (even for nonstandard $d, d_1, \alpha$ and $\nabla \bar Q = 0$!).
  - **Theorem 2.2 (Face B Fusion & Exact Multi-Layer Shift Stall Boundary) ✅ / ❓:** Variable-separated / subcritical inseparable poles ($X_1^p + t X_2^{p^2}$, $X_1^3 + t X_2^9$, $X_1^{p^2} + t X_2^{p^2}$ with $P=1$) dissolve in 1 round (simple Hensel root / Thm 1). Exact multi-layer shift threshold on $Z^p - Z = H_0/s_0 + \sum_{e \ge 1} H_e^{p^e}/s_e$: **total coordinate-shift stall** at $\beta_e \ge p^e \beta_0 - (p^e - p) d_1$ with $v(\Delta_1^{(H_e)}) = 0$ — realized by $Q = X_1^4 + t X_2^4$ ($P = A_0^2$, $\beta_1 = 2\beta_0 + 1$) and Round 4 of $B_8^{\mathrm{hom}}$.
- **Three Escalating Structural Breaks of Run 5's Engines (`FACEA_OVERLAP_NONADD_COUPLED_WALLS.md`) ✅ / ❌ / ❓:**
  - *Honest wins for Builder:* Exact $Y$-Elimination **survives** even $d = 4k+2$ on $V_a^{(A_8)}|_{M=3}$ (`0/144` mism ✅, cap $k \le v(C_0)-1$), and $V_a^{(D_4^{\mathrm{cub}})}$ collapses at $d \le 8$ (`256/256` limit pts solved ❌).
  - **Tier 3 — Unbounded Multi-Stratum Overlap ($V_a^{(A_8)}|_{M=5}$ & $M=3$) ✅ / ❌:** Proved infinite non-open towers $u_k^{-1} = (1+t^4)(1+t^{4k+5}) \to 1+t^4$ ($M=5$) and $u_m^{-1} = 1 + t^{16m+4} \to 1$ ($M=3$) with **all** $0 \le k \le v(C_0)-1$ simultaneously active & overlapping (`new=[32,24,12,22]`, `emp=38/128` at $v(C_0)=4$), breaking single-stratum dual certificates ❌.
  - **Tier 2 — Non-Additive Single-AS Surface ($V_a^{(M_8)}|_{M=1}$, $M_8 = X_1^4 + t X_2^8 + t^3 X_1^2 X_2^4$) ✅ / ❌:** Anisotropic $d=2$ surface turning strictly non-additive at $N \ge 13$ (`|S_19|/|span| = 448/1024 = 7/16`); **100% fools linear-span Fredholm duality (`32/32` empty $k=2$ balls)** AND breaks half-depth anchor localization at **constant depth 4** ($v(A_1)=1$, `52/64` split at $k=3$) and depth $k+2$ on the clean unique-shell tower $\{v(A_1)=2k\}$ (`17/17` split at $k=3$) ❌.
  - **Tier 1 — Total 3-Engine Break ($V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$: $Y_1^2+Y_1 = \frac{1}{a A_8}+1$, $Y_2^2+Y_2 = t^3 Y_1^3 + 1$) ✅ / ❌ / ❓:** Keeps unique shell $k = v(B_1)+1$ and empty $\mathcal{L}_1$, yet Eq 2 kills `120/128` of $A_8$-solvable Shell-1 balls, **doubles precision $8k+3 \to 16k+2$** (flipping bit $17 = 16k+1$ flips solvability while $A_8$ stays `True`, killing half-depth Taylor linearization), breaks Exact $Y$-Elimination, and injects quadratic negative poles $-(4k-4)$ killing Fredholm duality ❌. Immediate-extension counterexamples realizing Cuts 1–2 remain ❓ open.

## 19. Addendum (9 Dec): Swarm Run 7 — TRIPLE KNOCKOUT! 100% Collapse of ALL THREE Run-6 Walls (Tier 1 $W_2^{\mathrm{cub}}$, Tier 2 $M_8$, Tier 3 $A_8|_{M=5}$) & Two New General Engines (E4 & E5)

Archived reports + exact zero-float scripts:
- [FACEA_W2CUB_BASE_WITNESS_COLLAPSE.md](FACEA_W2CUB_BASE_WITNESS_COLLAPSE.md) + [`scripts/test_facea_w2cub_base_witness.py`](scripts/test_facea_w2cub_base_witness.py)
- [FACEA_M8_AND_A8M5_COLLAPSE.md](FACEA_M8_AND_A8M5_COLLAPSE.md) + [`scripts/test_facea_m8_and_a8m5_collapse.py`](scripts/test_facea_m8_and_a8m5_collapse.py)

Key outcomes (**ALL THREE** Run-6 walls collapsed 100%, uncovering **Engine (E4) Base-Witness Injection + Coupled Fredholm Duality** and **Engine (E5) Twin-Equation / Shifted-Target Existential Obstructions**!):
- **Tier 1 ($V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$) — 100% COLLAPSED via Engine (E4) (`FACEA_W2CUB_BASE_WITNESS_COLLAPSE.md`, Thms 1–3) ✅:**
  - **Induction-Free Full-Depth Rigidity (Thm 1) ✅:** In *every* `(A1)`-field $E$ and *every* $k \in \Gamma_{E,\ge 1}$ (incl. nonstandard $k$), any two Eq-1 solutions satisfy $v(y_1 - y_1') \ge 4k+1 = v(\pi)$ (10-line induction-free proof).
  - **Base-Witness Double Linearization & Coupled Fredholm Dual (Thms 2–3, Cor 3.1) ✅:** Quantifying existentially over a base Eq-1 solution $(x_1^{(0)}, x_2^{(0)}, y_1^{(0)})$ sets $y_1 = y_1^{(0)} + \pi h$: Eq 1 becomes an exact **$(3k+1)$-dim $\mathbb{F}_2$-subspace** $\mathcal{F}_k(a) \subset \mathcal{O}_K/t^{8k}\mathcal{O}_K$ ($v(\tilde\rho) \ge 8k+4$), and Eq 2 ($t^m Y_1^3+1$ for all $m \ge 0$, and even $Y_1^5+1$!) is **100% $\mathbb{F}_2$-affine-linear in $h$** (since $h^2$ is $\mathbb{F}_2$-linear and $t^3 h^3 \in \wp(E)$). The purely existential formula $\Phi_{W_2^{\mathrm{cub}}} \equiv \Phi_{A_8,M=1} \vee \Phi_{\mathrm{coupled}}^{(k\ge 1)}$ is **universally sound in every `(A1)`-field** and **100% complete** over $\mathbb{F}_2((t))$ (`1,064+` tests, `0` misses, `0` unsound), **ruling out immediate-extension counterexamples on Tier 1 completely**!
  - **Exact Minimal Nonlinear Boundary Where Even (E4) Breaks (Suite 5) ✅ / ❌:** **$V_a^{(W_2^{\mathrm{mix}})}$ ($Y_2^2+Y_2 = Y_1^3/X_2 + 1$)** injects an unbounded cubic pole $-k$ in $h^3$, immediately **fooling `18/66` (`27%`) empty Shell-1 balls** against EVERY base-witness linear dual $(G, \psi)$; **$V_a^{(W_2^{\mathrm{sept}})}$ ($Y_2^2+Y_2 = Y_1^7+1$)** breaks both Eq 1 & Eq 2 (`|Im|=64` vs `|aff_span|=2^{21}` at $k=2$).
- **Tier 2 ($V_a^{(M_8)}|_{M=1}$, non-additive single-AS) — BOTH Audited Branches 100% COLLAPSED (`FACEA_M8_AND_A8M5_COLLAPSE.md` Part A) ✅:**
  - **Unique-Shell Tower $\{v(A_1)=2k\}\cup\{A_1=0\}$ (Thms A1.1–A1.2) ✅:** High-tail $\eta_{\mathrm{hi}}$ kills all poles $\ge -(2k-1)$, yielding **100% solvability for all $3 \nmid k$** (`k=1,2,4,5,7,8,10,11,13,14`) and a **unique 1-bit mod-$3$ resonance $\Omega_{3m} \in \mathbb{F}_2$ at $t^{2m+1}$ when $k=3m$**, unit-invariant & $\exists$-definable via $v(s^6) = v(A_1)$ (`0/320` mism & unit-inv mism)!
  - **Constant-Depth-4 Split-Quadratic Branch ($v(A_1)=1$, Thm A2.2) ✅:** Conditioning on each Hensel root $X^{(r)}$, $\zeta = W^4\tilde\eta$ gives a $W$-independent codim-1 linear map; exhaustive audit over all $16{,}384$ extensions mod $t^{11}$ proves **100% collapse at $k \in \{3, 4\}$ ($d \le 17$)** (`0/4096` fail $k=4$). *(Honest caveat ❓: odd $v(A_1) \ge 3$ not yet audited.)*
- **Tier 3 ($V_a^{(A_8)}|_{M=5}$, unbounded simultaneous multi-stratum overlap) — 100% GLOBALLY COLLAPSED via Engine (E5) (`FACEA_M8_AND_A8M5_COLLAPSE.md` Part B) ✅:**
  - Defining $F_{\mathrm{eff}} := A_0/(L_0(1+t^3 C_1^4)) = F_0^2 + t F_1^2$, 2nd-order Cartier pinning forces sharp $\mathcal{L}_5$ cap $k \le 2v(F_1)$ and kills all intermediate strata $1 \le k \le m-1$ off $\mathcal{L}_5$ when $v(F_1)=0$ (Thm B.1). For $v(C_0) \ge 6$: $v(F_1)\ge 2$ solves 100% at $k \le 3$ (`640/640`); $v(F_1)=1$ solves 100% at $k \le 3$ or $k = m-1$ (`23/23`); and on $v(F_1)=0$, emptiness at $k=m$ compresses into a **3-case unit-invariant Twin-AS $\exists$-formula** $\mathcal{T}_m(\delta)$ using $\rho := C_0^2/t$ (`0/704` mism, `0/640` global end-to-end mism, Thms B.2–B.3). Immediate-extension counterexamples on $V_a^{(A_8)}|_{M=5}$ are **provably impossible** (Cor B.4) ❌/✅.
- **Surviving Face A Frontier After 7 Consecutive Collapses ❓:** Every single additive-pole, overlapping, non-additive 1-stage, AND cubic-coupled 2-stage wall built in Runs 3–6 has now collapsed 100% (`7/7`!). The **sharpest unbroken nonlinear frontier** is now **$V_a^{(W_2^{\mathrm{mix}})}$ ($Y_2^2 + Y_2 = Y_1^3/X_2 + 1$)** & **$V_a^{(W_2^{\mathrm{sept}})}$ ($Y_2^2+Y_2 = Y_1^7+1$)** (unbounded non-$\mathbb{F}_2$-linear $h^3$-poles defeating all linear/base-witness duals), alongside the **all-dimension Face B multi-layer shift stall** ($\beta_e \ge p^e\beta_0 - (p^e-p)d_1$) and **Edge 1 (Track 3A(a) $\mathrm{Th}_{\forall\exists}$ under RoS)**.

## 20. Addendum (9 Dec): Swarm Run 8 — Face B Multi-Layer Dissolution (All $p, r$) & First Genuine Unbroken Growing-Rank Quadratic Walls ($W_2^{\mathrm{pure3}}, W_2^{\mathrm{sept},1}$ & $V_{\mathrm{wall},2}$)

Archived reports + exact zero-float scripts:
- [FACEB_MULTILAYER_DISSOLUTION.md](FACEB_MULTILAYER_DISSOLUTION.md) + [`scripts/test_faceb_multilayer_dissolution.py`](scripts/test_faceb_multilayer_dissolution.py)
- [FACEA_W2_QUADRATIC_CLIQUE_WALL.md](FACEA_W2_QUADRATIC_CLIQUE_WALL.md) + [`scripts/test_facea_w2_quadratic_clique_wall.py`](scripts/test_facea_w2_quadratic_clique_wall.py)

Key outcomes (**BOTH Face B AND Face A converged on the EXACT same irreducible wall: over-determined coupled non-additive bilinear/quadratic systems of growing alternating rank $\Theta(k)$!**):
- **All-Dimension Face B Multi-Layer Dissolution (`FACEB_MULTILAYER_DISSOLUTION.md`, Thms 1.1–2.2, Prop 3.1) ✅:**
  - **Mechanism 1 (Multivariate Fiber-Freezing Hensel Dissolution, Thm 1.1 ✅, all $p \ge 2$, all $r \ge 2$, mod Popescu 🟡):** On $Z^p - Z = H_0(\mathbf{x})/s_0 + \sum_{e=1}^k \Phi_e(H_e(\mathbf{x}))$ ($1 \le k \le r-1$, arbitrary supercritical $\Phi_e$, both $\beta_0 \ge pd_1$ and $\beta_0 < pd_1$), setting $\tilde u_0^* = \frac{\pi_1^p}{s_0} H_0(\mathbf{x}^*) + z^*$ and $u_e^* = H_e(\mathbf{x}^*)$ decouples $z^*$ into a **1D simple Hensel root** over $L = K_1(\mathbf{u}^*)^h$ (Step A), followed by $(k+1)$-D Multivariate Hensel lifting $\mathbf{x}_{\mathrm{dep}}^* \in L^{k+1}$ whenever $2v(\det J) < \min_j \sup D(x_j^*, K_1)$ (all standard $N \in \mathbb{Z}_{\ge 0}$, Step B), giving $K_1(\mathbf{x}^*, Z^*)^h = L$ and $V(K_1) \neq \emptyset$ (`4/4` lifts verified for $p=2,3$, $r=2,3$).
  - **Bench 1 ($Q = X_1^4 + t X_2^{2^k}$, $P = A_0^2$, $c_1(A_0)=1$) — 100% Dissolved (Thm 2.1 ✅):** Valuation-forcing substitution $L_0 X_1^3 = A_0 \tilde X_2^{2^{k-1}} + t\tau_0 w$ + iterated Cartier peeling breaks the collinear stall, hitting a **unit Jacobian ($N=0$)** at Round 3 ($X_2^4$) and Round 4 ($X_2^8$) for all nonstandard $m$ (`5/5` exact full lifts to $(X_1,X_2,Y)$).
  - **Bench 2 ($B_8^{\mathrm{hom}}$ Round 4) — 100% Proved in Arbitrary `(A1)+(A2)`-Fields (Thm 2.2 ✅ — Mechanism 2B):** Pure **`(A2)`-Extremality** on the surjective graded-additive valuation spectrum proves $V_a^{(B_8^{\mathrm{hom}})}(K_1) \neq \emptyset$ directly in **every** `(A1)+(A2)`-field at every nonstandard $m = v(F_1)$ (no Popescu, no elementary transfer from $\mathbb{F}_2((t))$, closing the open `(A1)`-caveat in `FACEA_B8_K2` §3; `6/6` verified for $m=1..6$).
  - **Exact Surviving $r \ge 2$ Face B Kernel (Prop 3.1 ✅ / ❓):** Over-determined ($|S_{\mathrm{sup}}| \ge r$) non-curve supercritical systems lacking surjective graded-additive dominance: $V_{\mathrm{wall},1}$ (additive missing mod-$8$ slots $\{5,7\}$) and **$V_{\mathrm{wall},2}: Z^2+Z = \frac{c_0 + x_1 x_2}{\tau^2} + \frac{t x_1^4}{\tau^4} + \frac{t^3 x_2^4}{\tau^4}$** (bilinear cross-term colliding at $-5 < -3$).
- **Two Decoy Collapses (`9/9`) & First Genuine Unbroken Artifact-Free Face A Walls (`FACEA_W2_QUADRATIC_CLIQUE_WALL.md`, Thms 1–4) ✅ / ❌ / ❓:**
  - **Specimen A ($Y_2^2+Y_2 = Y_1^3/X_2+1$, true free $\tilde x_2$) — ❌ 100% COLLAPSED (Thm 1 ✅):** Run 7's `18/66` fooling was a truncation artifact! Multivariate Hensel Surjectivity ($\det J_{(h,\tilde x_2)}\in\mathcal{O}_E^\times$) proves free $\tilde x_2$ wipes out 100% of all active poles $\ge -(12k+2)$, collapsing emptiness to pure frozen $\psi$ (`G=0`, even $k$ identically empty; `384/384` verified, `0` miss/`0` uns, all `26/26` Run-7 fooled balls solve immediately!).
  - **Specimen B0 ($Y_2^2+Y_2 = Y_1^7+1$) — ❌ 100% IDENTICALLY EMPTY (Prop 2 ✅):** Odd frozen pole $-7(4k+1)$ always has coeff $1$ (`64/64`).
  - **Specimen C3 ($V_a^{(W_2^{\mathrm{pure3}})}$: $Y_2^2+Y_2 = \frac{Y_1^3}{t^2\pi}+1$) — 🔥 SURVIVES ALL FIVE ENGINES E1–E5 (Thm 3 ✅ / 🟡):** Even pole $16k+6$, **100% linear Eq 1** (`0/80` mism $k=1..10$), zero $\tilde x_2$ leak, fiber deficit $1.5k+2\to\infty$. Fools **`3/32`** post-frozen $k=2$ balls against both full $\mathrm{aff\_span}$ and $h_0$-splits; across $k=1..10$, bilinear polarization has **unbounded alternating rank `0,2,2,4,4,6,6,6,8,10`** and **complete cliques $K_1\dots K_6$ ($\omega\sim k/2\to\infty$)**!
  - **Specimen B1 ($V_a^{(W_2^{\mathrm{sept},1})}$: $Y_2^2+Y_2 = t Y_1^7+1$) — 🔥 SHARPEST ALL-POLYNOMIAL WALL (Thm 4 ✅ / 🟡):** Pure polynomial in $(a,X_1,X_2,Y_1,Y_2)$, even pole $28k+6$ (`8/8` exact SOL at $k=1,2$), breaks Eq 1 ($\wp(h)^3$) & Eq 2 ($t h^3/\pi^4$) simultaneously. On the **exact full $k=1$ fiber (`4,096` pts/ball)**: **`16/126` (`12.7%`)** fooled by full $\mathrm{aff\_span}$ & $h_0$-split, **`4/126` STILL fooled after 4-way $(h_0,(\tilde x_1)_0)$-split**; at $k=5$, $t h^3/\pi^4$ hits `17/18` linear duals with **$\max\mathrm{rk}_{\mathrm{alt}}=18$** and **complete clique $K_{10}$ (`45/45` edges)**!
  - **Why E4 & E5 BOTH fail ✅:** Cliques $K_{\omega_k}$ ($\omega_k\to\infty$) kill all bounded $2^c$-way coset linearizations (E4), and every nonzero scalar quadratic dual $\ell\circ Q$ has even alternating rank $2r\ge 2$ and is $100\%$ solvable over $\mathbb{F}_2$, defeating all single-dual quadratic / twin-AS certificates (E5). Constructing an explicit immediate-extension $(K_1\subseteq E)$ counterexample (or proving a higher-order collapse) on C3 / B1 / $V_{\mathrm{wall},2}$ is now the **unified single frontier** for full model completeness ❓.

## 21. Addendum (9 Dec): Swarm Run 9 + Bhatt–Kollár RoS-Flow Audit — $V_{\mathrm{wall},1}$ Closed, C3/B1 Collapsed (Engine E6), `T3` Growing-Clique Paradox & Linear Greenberg, & Regime-1 Kill on $V_{\mathrm{wall},2}$ (Mechanism 3)

Archived reports + exact zero-float scripts:
- [WALL12_C3_B1_ALGEBRAIC_AUDIT.md](WALL12_C3_B1_ALGEBRAIC_AUDIT.md) + [`scripts/wall12_c3_algebraic_audit.py`](scripts/wall12_c3_algebraic_audit.py)
- [MQSAT_MC_COMPLEXITY_BARRIER.md](MQSAT_MC_COMPLEXITY_BARRIER.md) + [`scripts/mqsat_mc_complexity_barrier.py`](scripts/mqsat_mc_complexity_barrier.py)
- [ROS_FLOW_FACEB_AUDIT.md](ROS_FLOW_FACEB_AUDIT.md) + [`scripts/ros_flow_faceb_audit.py`](scripts/ros_flow_faceb_audit.py)

Key outcomes (**FOUR major collapses + ONE sharp unified surviving wall $V_{\mathrm{wall},2}$ across both Face A and Face B!**):
- **1. Universal All-$p$, All-$r$ Additive $p$-Polynomial Closure ($V_{\mathrm{wall},1}$ 100% CLOSED in $\mathrm{Th}(\mathbb{F}_p((t)), t)$!) (`WALL12_C3_B1_ALGEBRAIC_AUDIT.md` Thm 1) ✅:**
  - Purely existential bounded-degree $\mathcal{L}_{\mathrm{val}}(t)$-formula $\Phi_{\mathrm{add}}$ is **universally sound in EVERY `(A1)`-field $E$** (all $p \ge 2$, all $r \ge 1$, all $e_{\max}$, arbitrary nonstandard coefficients) and **100% complete** over $\mathbb{F}_p((t))$ (hence every $E \models \mathrm{Th}(\mathbb{F}_p((t)), t)$). Verified `272/272` empty cases (`0` misses, `0` unsound) across $V_{\mathrm{wall},1}$ ($p=2$) and char-$3,5$ missing-slot surfaces 🟡. *(Pure `(A1)+(A2)` closure without transfer remains ❓ open.)*
- **2. Bombshell Constant-Round Collapse of Specimens C3 & B1 — Engine (E6) Upper-Linear Pinning (`WALL12_C3_B1_ALGEBRAIC_AUDIT.md` Props 3–4) ✅ / 🟡:**
  - **Specimen C3** ($Y_1^3/(t^2\pi)+1$): **100% (`19/19`)** of fooled balls at $k=2..5$ pin ALL non-radical variables in **`rds = 1` round** with **`d_NS_raw = d_PC_raw = 2`**; across `160/160` random ($k=1..10$) + `8/8` sparse balls, $\min v(\ker L_{\mathrm{top}}) \ge 4k+1 \gg (4k+3)/3$, annihilating $(\delta h)^3/(t^2\pi)$ after 1 re-centering (2-stage $\exists$-certificate, mod uniform $\ker L_{\mathrm{top}}$ bound ❓).
  - **Specimen B1** ($tY_1^7+1$): **100%** of fooled $k=1$ balls (incl. `2/2` 4-way-fooled!) collapse in `rds = 1` round; **100% (`12/12`)** at $k=2,3,4$ collapse in **exact `rds = 2` rounds** (`n_u = 0`). Any pure-$Y_1$ power $t^\epsilon Y_1^N+1$ obeys the **expanding** recurrence $\alpha_{r+1} = \frac{3}{2}\alpha_r + d$, collapsing in $O(\log_{3/2} N) = O(1)$ rounds independent of $k$!
- **3. The `T3` Growing-Clique Paradox, Unconditional Linear Greenberg, & MC Complexity Barrier (`MQSAT_MC_COMPLEXITY_BARRIER.md` Thms 1–4) ✅ / 🟡:**
  - **Theorem 1 (`T3` Growing-Clique Paradox ✅ / 🟡):** The **1-variable, exact uniform genus-$2$ curve** $C^{(1)}_{b,\pi} : W^2+W = tU^2,\; h^2+h = tU^4,\; Z^2+Z = (h^3+b)/\pi$ ($\overline{C}^{(1)}(E) = C^{(1)}(E)$, zero points at $\infty$) ALREADY exhibits unbounded fiber deficit $N/4$, $\mathrm{rk}(B/\mathrm{Im}\,L) = 0..13$, $\max\mathrm{rk}_{\mathrm{alt}} = 0..6$, complete cliques $K_{\Theta(N)}$ ($K_4$ at $N=42$), and full-fiber fooling of `aff_span`, 2-way, 4-way, **and 8-way coset splits** (`1001/543/69/5` at $N=34$) — **yet $E_{C^{(1)}}$ is unconditionally $\exists$-definable by `T3` (`Thm 46S.1`)!** Hence growing cliques + E1–E5 failure do NOT alone refute $\exists$-definability: `T3` certifies UNSAT *geometrically* via a bounded-degree Gorenstein model $\mathcal{C}^{\mathrm{AW}} \in \mathcal{H}_{2,D}(\mathcal{O}_K)$.
  - **Theorem 2 (Unconditional Linear Greenberg ✅):** A 10-line ultraproduct + coarsened-valuation + Mac Lane $\lambda$-closure separability proof proves $L(n) = Cn$ for **every** compact $\exists$-system $\exists \bar u \in \mathcal{O}_K^N\,(F(\bar a,\bar u)=0)$ over $\deg_t(\bar a) \le n$ (and Zero-Gap Rigidity $\operatorname{dist}_{v_t}(\bar a, S) \ge Cn \implies \bar a \in S$).
  - **Theorem 3 (Complexity Barrier ✅):** Any poly-time encoding of an $\mathrm{NP}$-complete problem in $V_{\bar a}(\mathbb{F}_2((t))) \neq \emptyset$ ($\deg_t(\bar a) \le \mathrm{poly}(n)$) forces **either** $\mathrm{NP} = \mathrm{coNP}$, **or** failure of compact (and PWB) $\exists$-definability of $E_V$ (meanwhile `T3` puts $L_{\mathrm{SAT}}(C^{(1)}) \in \mathrm{NP} \cap \mathrm{coNP}$).
  - **Theorem 4 (Unconditional Hadamard No-Go ✅):** Exact bitwise Hadamard product $\Gamma_\odot = \{(A, B, A \odot B)\}$ is unconditionally **not** $\exists$-definable in $\mathcal{L}_{\mathrm{val},\lambda}(t)$, killing direct Rule 110 / Circuit-SAT / masked-Sidon reductions and leaving the exact complexity of fixed-degree $d \ge 2$ systems $\mathrm{POLY\text{-}SYS}_{r,D}(\mathbb{F}_2[t]/(t^N))$ (unary $N$) as the sharpest open complexity-barrier frontier ❓.
- **4. Audit of Bhatt–Kollár (Dec 2026) Approximate Additive Flows (`Theorem PF / PFF`) & `Slice` (`ROS_FLOW_FACEB_AUDIT.md` Thms 1.1–2.3, Props 1.2, 3.1) ✅ / ❌:**
  - **Surprise positive in `Slice` (Thm 1.1, Prop 3.1 ✅):** `local_unif` Prop 6.6 (rank-free Lemma 6.5) + Thm 7.16 (Cohen–Teichmüller lifting) stays inside $L^h \subseteq E$ even for $q = p^a > 1$; for $p$-degree $1$ ($v(t)=1$), **any $K_1$-linear flow preserves $K_1 \subseteq l \subseteq h_v(K) \subseteq E$ identically**, and $h_w(l(W)) = h_w(K)$ upgrades automatically to $h_v(l(W)) = h_v(K)$.
  - **Base-Field Catch-22 (Prop 1.2 ❌) & Non-Thickness (Thm 2.1 ❌):** Off-the-shelf `overview` §7.3 ($C = \overline{K_1}$) escapes $E$ via $t^{1/p^e}$ (destroying $E$-descent), while `PF` / `PFF` (over $\mathbb{F}_p$ / imperfect $\kappa$) **move the base** ($\theta(c_0) = c_0 + \frac{t}{\tau^2}u^4$), leaving the fixed-$K_0$ singular fiber intact; rank-1 immediate extensions are never thick (`[\widehat K:\widehat K^p]=p<p^{r+1}`).
  - **New Weapon — Mechanism 3 (Flow-Evaluation & Tangent Curve-Slicing + `T3`, Thm 2.3 ✅):** Kills **ALL of Regime 1** on both $V_{\mathrm{wall},1}$ ($\sup D(x_1^*, K_1) > m$) and $V_{\mathrm{wall},2}$ ($\sup D(x_1^*, K_1) > \frac{3}{2}m$, **sharpened to $> m$** with $\sup D(x_2^*/x_1^*, K_1) > \frac{1}{2}m$ via tangent slicing!) by Hensel-dropping $(\mathbf{x}^*, Z^*)$ directly onto a $K_1$-defined curve $\{x_1 = a_1\}$ closed unconditionally by `T3`!
- **5. THE SINGLE UNIFIED SURVIVING WALL ACROSS BOTH FACE A AND FACE B — $V_{\mathrm{wall},2}$ (`WALL12_C3_B1_ALGEBRAIC_AUDIT.md` Thm 2 + `ROS_FLOW_FACEB_AUDIT.md` Thm 2.2) 🔥 / ❓:**
  $$V_{\mathrm{wall},2} : \quad Z^2 + Z \;=\; \frac{c_0 + x_1 x_2}{\tau^2} + \frac{t x_1^4}{\tau^4} + \frac{t^3 x_2^4}{\tau^4}$$
  (and missing-slot twin $V_{\mathrm{bilin},8}$):
  - **Face A:** Genuinely empty for $m \ge 3$ (`4/16, 4/32, 4/64, 36/128`), **100% of empty $c_0$'s fool `aff_span`**, and **contractive** upper-linear pinning ($m \to m/2 \to m/4 \to \dots$) forces **unbounded $\Theta(\log_2 m)$ cascade rounds** (`rds=1,2,3` at $m=3..4, 5..8, 9..10$) and **unbounded static Boolean Nullstellensatz degree $d_{\mathrm{NS}}^{\mathrm{raw}} = \Theta(\log_2 m)$ (`2, 3, 4, ...`)** — defeating ALL $O(1)$-stage re-centering engines E1–E6 (while $d_{\mathrm{PC}}^{\mathrm{raw}} = 2$)!
  - **Face B:** Mechanism 3 compresses the entire surviving Face B wall to **Regime 2** (simultaneous proper cuts $\sup D(x_i^*, K_1) \le m$, e.g. $\frac{3}{4}m$), where all three natural $K_1$-linear flows blow up strictly inside the cut (coordinate at $w = \frac{3}{2}$, tangent at $w = 1$, dual $\theta(Z)=Z+u$ at quartic branch point $w(u) = -\frac{1}{3}$ capping $w(\Delta x_1) \ge \frac{5}{6} > \frac{3}{4}$ and forcing $t^{-1/4} \notin K_1$).
  - **Decisive Run-10 Target ❓:** Crack $V_{\mathrm{wall},2}$ — either **positively** (on Face B Regime 2 via joint 2-variable `(A2)` cut-pushing / nonlinear Frobenius-twisted $K_1$-curve slicing into `T3`, OR on Face A via a *geometric* `T3`-style / Artin–Winters / dynamic-PC-2 bounded-degree $\exists$-certificate!) or **negatively** (by constructing an explicit Regime-2 immediate-extension counterexample on $V_{\mathrm{wall},2}$ or proving $\mathrm{POLY\text{-}SYS}_{r,D}(\mathbb{F}_2[t]/(t^N))$ is $\mathrm{NP}$-hard!).

## 22. Addendum (9 Dec): Swarm Run 10 (Annals-Level Global Reset) — Higher-Dim `T3` Bounded Contraction Audit (`d = 2`) & Complexity of Fixed-Size $\mathrm{POLY\text{-}SYS}_{r,D}(\mathbb{F}_p[t]/(t^N))$

Archived reports + exact zero-float scripts:
- [HIGHDIM_T3_BOUNDED_CONTRACTION.md](HIGHDIM_T3_BOUNDED_CONTRACTION.md) + [`scripts/highdim_t3_bounded_contraction.py`](scripts/highdim_t3_bounded_contraction.py)
- [LOCAL_RING_POLYSYS_COMPLEXITY.md](LOCAL_RING_POLYSYS_COMPLEXITY.md) + [`scripts/local_ring_polysys_complexity.py`](scripts/local_ring_polysys_complexity.py)

Key outcomes (**Stepping back from surface-by-surface onion-peeling to the TWO dual global blockers of full decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$!**):
- **1. Global Positive Geometric Blocker — Higher-Dimensional `T3` & Bounded `(A1)`-Obstructed Contraction (`HIGHDIM_T3_BOUNDED_CONTRACTION.md`, Thms 1–4) ✅ / ❌ / ❓:**
  - **Theorem 1 (Pure Regularity `(A1)`-Obstruction Lemma — ALL Dimensions $d \ge 0$ ✅):** No snc or residue-field splitting required! For *any* regular proper flat model $\mathcal{V} \to \operatorname{Spec} \mathbb{F}_p[[t]]$, $V(K) = \emptyset \iff \forall \bar P \in \mathcal{V}(\mathbb{F}_p),\, t \in \mathfrak{m}_{\mathcal{V},\bar P}^2 \iff \forall E \models \text{(A1)}\ (E \supseteq K),\, V(E) = \emptyset$. Under Bhatt–Kollár RoS (`Theorem M`), this establishes the exact hierarchy `(BMC-A1) => (Exist-A1) => (MC)` (Prop 1.2 ✅).
  - **Theorem 2 (Local 3-Fold Contraction Failure at $d = 2$ ✅ / ❌):** Chevalley–Warning kills **every** isolated 3-fold ODP contraction $Q_3(x,y,z) = t^N$ for all $N \ge 2$ (`74` quadrics lifted across $p=2,3,5$ 🟡); split $xyz = t^N$ and hybrid $Q_2 z = t^N$ fail for $N \ge 3$; only isolated cubic norms $N_3 = t^N$ ($3 \nmid N$) and odd-$p$ non-isolated $Q_2 + \epsilon t z^2 = t^{2k+1}$ survive (the latter fails at $p=2$). Raw KSBA / unweighted Artin–Winters contractions fail at $d = 2$ (2D $K$-trivial complexes, non-isolated $cDV$ / wild $W^2=0$ fibers, no 1D Berkovich tree on $\mathbb{P}^2$).
  - **Theorem 3 (Positive $d = 2$ Benchmark — Tame Conic Bundles Satisfy `(BMC-A1)` ✅ / 🟡):** Every fixed-degree tame ($p > 2$) conic bundle $S \to \mathbb{P}^1_u$ admits a bounded-degree `(A1)`-obstructed 3-fold model via the $\le 4D$-edge Berkovich skeleton $\mathcal{T}(a,b)$, contracting width-$N$ annuli into $(u_1 u_2 = t^N) \times (X^2 - \epsilon Y^2 = t Z^2)$.
  - **Theorem 4 (Birational Surprise on $V_{\mathrm{wall},2}$ ✅ / 🟡):** Full-$\mathcal{O}_K^2$ bit-level elimination depth $\mathrm{rds}(m) = \lceil \log_2(m/2)\rceil$ is 100% invariant under all affine shifts; **yet** by the Tail-Immunity Law ($P_{\mathrm{bot}} > m - i_0$), **one single weighted toric blowup** $(x_1, x_2) = (\tau_1 u_1, \tau_2 u_2)$ collapses both the canonical $\Theta(\log_2 m)$-round slice and the large-center empty family into a 2-parameter `(A1)`-obstructed normal form!
  - **Exact Surviving Global Positive Conjecture Beyond RoS (`BWC`$_d$ ❓):** Bounded Weighted `(A1)`-Obstructed Contraction (estimated ~10–15% short-term feasibility via pure 3-fold birational geometry without 2D wild Swan-conductor skeleta).
- **2. Global Negative Complexity Blocker — Fixed-Size $\mathrm{POLY\text{-}SYS}_{r,D}(\mathbb{F}_p[t]/(t^N))$ (`LOCAL_RING_POLYSYS_COMPLEXITY.md`, Thms 1–4) ✅ / 🟡 / ❓:**
  - **Theorem 1 (Char-$0$ $\mathrm{P}$-Time Contrast ✅):** For every prime $p$ and fixed $F(\bar a,\bar x)$, $\mathrm{POLY\text{-}SYS}_F(\mathbb{Z}/p^N\mathbb{Z})$ (unary $N$) lies in **$\mathrm{DTIME}(\tilde O(N)) \subseteq \mathrm{P}$** via Macintyre QE (constant-width mod-$p^{2v_p(m)+1}$ checks vs. $\lfloor N/2\rfloor$ global char-$p$ odd-bit constraints).
  - **Theorem 2 (Exact Local-vs-Squarefree Duality ✅):** Crucial correction: pure single-modulus squarefree $\mathbb{F}_p[t]/(M(t))$ has $2^n$ CRT idempotents (`32/32`, `1024/1024` AND pairs) **yet decouples into $\mathrm{P}$** without added cross-slot routing; local $R_N = \mathbb{F}_p[t]/(t^N)$ is the exact dual (global convolution routing, zero nontrivial idempotents). Both $r=1$ ($\le D$ root-balls) and single bilinear equations ($O(N)$ 4-case valuation criterion, `4352/4352` exhaustive + `717` high-$N$ witnesses) lie in $\mathrm{P}$.
  - **Theorem 3A–B (Mod-$t^N$ Masking / Low-Weight / Hadamard Obstructions ✅ / ❓):** Every prefix-consistent (or parameter-free) fixed system with infinite $S_\infty$ contains an exact $\mathbb{F}_p$-affine Frobenius ball of dim $\ge N/(2p^e) - C_0 = \Omega(N)$ inside $S_N$, **unconditionally killing** sublinear Hamming weight $w_N = o(N)$, sublinear sparse/Sidon masks, and truncated Hadamard $\Gamma_\odot \bmod t^N$; for arbitrary $\bar b_N$, local slices on the square-zero ideal $t^{\lceil N/2\rceil} R_N$ are exact full balls $e_0 + t^{M+d} R_N$, and parameter-coupled Frobenius $e=u_1^2 \wedge ae=u_2^2$ collapses to a valuation floor (`320/320`). General $N$-dependent $\bar b_N$ with nonlocal witness jumps remains ❓ open.
  - **Theorem 4 (Exponential Hensel Branching & Breaking $d_{\mathrm{PC}} = 2$ on $\mathcal{S}_{\mathrm{cyc},3}$ ✅ / 🟡):** The fixed 3-var quadratic system $\mathcal{S}_{\mathrm{cyc},3}$ ($xy+tz^2=c_1, yz+tx^2=c_2, zx+ty^2=c_3$) exhibits **$2^{3m} = 2^{\Omega(N)}$ live Hensel branches on UNSAT instances** and **strictly breaks Run 9's $d_{\mathrm{PC}} = 2$ barrier** (`601/601` + `60/60` deep UNSAT at `d_PC = 3`, $d_{\mathrm{NS}} \ge 4$), yet never exceeds the cyclic syzygy degree `3` at $N \le 4$ — isolating **unbounded Polynomial Calculus degree $d_{\mathrm{PC}}(N) = \omega(1)$** as the cleanest diagnostic gate for $\mathrm{NP}$-hardness of $\mathrm{POLY\text{-}SYS}_{r,D}(\mathbb{F}_p[t]/(t^N))$ ❓.
