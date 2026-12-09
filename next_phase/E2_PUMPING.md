# E2: pumping attempt on the Frobenius-descent tower (8 Dec 2026, night)

*User direction: "1 seems best … there's a proof out there (anonymous but checks out on Lean) for full RoS so we keep that in mind. Let's be risky!"*

Labels: ✅ proved here, or standard with a citation · 🟡 plausible, citation or hypothesis not yet checked · 🔵 sketch / reduction · ❌ fails · ❓ open.
Notation as in [STRATEGY_PIVOT_MO.md](STRATEGY_PIVOT_MO.md): $R=\mathbb F_p[[t]]$, $K=\mathbb F_p((t))$, and
$$\mu(X,s)=\min\{\operatorname{ord}_t s(x): x\in X(R),\ s(x)\neq 0\}.$$

## 0. Bottom line

1. **Naive pumping fails, for two concrete reasons.**
   - Pumping on the descent tower $D^L(X)$ is the same thing as pumping on jet images (§3).
   - Splicing witness automata breaks on carries in products (§4).
2. **Three things survived:**
   - the valuative characterisation of $R$-points (§2) ✅;
   - the witness-automaton framework (§4) ✅;
   - **a precise location of the difficulty** (§5). If the generic fibre $X_K$ is smooth, the problem is easy and resolution-free ✅. Everything hard happens where $R$-points accumulate at $\operatorname{Sing}(X_K)$. This matches E1: every case `mu3` could not settle was an isolated singular $R$-point.
3. **The next risky bet** is pumping in the right variable: the distance $k$ to a singular point (§7, Conjecture EP).
   - Quasi-homogeneous singularities give exact periodicity in $k$ through a scaling symmetry ✅.
   - The open case is degenerate Newton polyhedra.
4. **If the RoS claim is right** (§1), existential decidability already follows from Denef–Schoutens. What MO then adds is quantitative: an explicit or linear bound, possibly resolution-free. **The full first-order theory would still be open.**

## 1. What the RoS claim would buy (conditional on an unaudited proof)

- **Existential decidability ✅ given RoS.** Denef–Schoutens (2003) prove it assuming embedded resolution for $\mathbb F_p$-varieties. Anscombe–Dittmann–Fehm need only local uniformization (R4).
  - Existence of resolutions is enough. A candidate resolution (a sequence of blow-ups plus an snc check) is a finite, checkable object, so one can search until one is found. A non-constructive Lean proof therefore still gives an algorithm.
- **Resolution formula for μ 🔵 (standard, DS-style).** Let $\pi:Y\to\mathcal X$ be an embedded resolution of $V(t\cdot s)$. A generic $R$-point lifts uniquely, by properness. Since $\operatorname{ord}t=1$, its closed point $y_0$ lies on exactly one vertical component $E$, with $\operatorname{mult}_E(t)=1$, and near $y_0$ the scheme $Y$ is smooth over $\mathbb F_p[t]$. So
  $$C:=\{\operatorname{ord}s(x)\}=\bigcup_{y_0}\Big(b_E+\sum_{H\ni y_0}b_H\,\mathbb N_{\ge1}\Big)\ \cup\ (\text{non-generic points, by recursion on dimension}),$$
  where $b_E=\operatorname{ord}_E(s)$ and $H$ runs over the horizontal components of $\operatorname{div}(s)$.
  - $C$ is semilinear (Presburger).
  - $\mu$ is the minimum of $b_E$ over components $E$ with $\operatorname{mult}_E t=1$ that have an $\mathbb F_p$-point off the other vertical components, together with the recursive terms.
- **Not covered by RoS:**
  - (i) a *linear* bound (LBC), which would need complexity bounds on the resolution;
  - (ii) a resolution-free argument;
  - (iii) the full theory. arXiv 2211.01775 notes that full decidability seems out of reach even with resolution.
- **Action item:** audit the Lean proof. Which statement does it prove (embedded? any dimension? over $\mathbb F_p$, or for excellent schemes?), and does it use `sorry` or extra axioms?

## 2. Valuative characterisation of $R$-points ✅

Let $\mathcal X=\operatorname{Spec}A$ be integral and flat over $\mathbb F_p[t]$, with $F=\operatorname{Frac}A$. Call $x\in\mathcal X(R)$ **generic** if $x^*:A\to R$ is injective.

**Proposition.** Generic $R$-points correspond bijectively to discrete valuations $v$ on $F$ such that:
- $v(t)=1$ and $vF=\mathbb Z$;
- the residue field is $\mathbb F_p$;
- $v\ge0$ on $A$.

The correspondence sends $x$ to $v=\operatorname{ord}_t\circ x^*$.

*Proof.*
- **From $x$ to $v$.** Restrict $\operatorname{ord}_t$ to $x^*(F)\subseteq K$. The value group is $\mathbb Z$ because $v(t)=1$. The residue field sits between $\mathbb F_p$ and $\mathbb F_p$.
- **From $v$ to $x$.** The completion $\widehat{(F,v)}$ is a complete DVF with residue field $\mathbb F_p$ and uniformiser $t$.
  - By Cohen, it equals $\mathbb F_p((t))$.
  - The coefficient field is unique because $\mathbb F_p$ is perfect: it is the set of $(p-1)$-th roots of unity together with $0$.
  - So $F\hookrightarrow \widehat F=K$, with $t\mapsto t$, and $A$ lands in $R$.
- The two maps are mutually inverse. ∎

Non-generic points are generic points of $V(P)$ for primes $P\not\ni t$.

**Consequence.** $R$-points are exactly the immediate valuations of **maximal transcendence defect** (residue transcendence degree $0$, rational rank $1$).
- So MO is the Kuhlmann transcendence-defect wall seen from geometry. This links to [KUHLMANN_REDUCTION.md](KUHLMANN_REDUCTION.md).
- Abhyankar valuations do admit local uniformization in every characteristic (Knaf–Kuhlmann 2005). $R$-points are the opposite extreme, which is why that result does not apply.

## 3. Negative finding: the descent tower is the jet tower ❌ (for pumping)

Iterate Lemma D ([FROBENIUS_DESCENT_LBC.md](FROBENIUS_DESCENT_LBC.md)) $L$ times. The level-$L$ variables are $x_{i,J}$ with $x_i=\sum_{J<p^L}t^J x_{i,J}^{p^L}$.

- **Mod $t$, the values $x_{i,J}(0)$ are exactly the $(p^L-1)$-jet coefficients of $x_i$.** So the condition "$\operatorname{ord}x_1=c$" becomes: $D^L(X)$ has a point with $x_{1,J}\in tR$ for $J<c$ and $x_{1,c}$ a unit.
- Pumping on the tower is therefore pumping on Greenberg jet images $\pi_N(X(R))\subseteq X(R/t^N)$.
  - Uniform finiteness of that family is a rationality/constructibility statement. In characteristic $p$ it is open without resolution.
  - The syntactic state space is infinite: the number of variables grows like $p^L$. After adding $x_1=T\cdot u$, the dependence on $c$ is only a "rotation with carry" of digit blocks. That is not a finite-state symmetry.

## 4. Witness automata (Christol) ✅, and the splicing obstruction ❌

- **Witnesses can be taken algebraic ✅.** Artin approximation preserves $\operatorname{ord}s$ once the approximation is fine enough.
- **Algebraic ⇔ finite $p$-kernel $\mathcal K$ (Christol) ✅.** A witness is the same as a finite Mahler system
  $$\kappa_a=\sum_{j<p}t^j\kappa_{\sigma(a,j)}^p,$$
  together with $f(\kappa)=0$. It is determined by the map $\sigma$ and the constant terms. So $\mu\le p^{|\mathcal K(x_1)|}$ (shortest word reaching a nonzero output).
- **Splicing fails ❌.** A product $z=xy$ descends to digit convolutions with carries,
  $$z_K=\sum_{I+J\equiv K}t^{[I+J\ge p^L]}x_Iy_J.$$
  - These constraints are not local in the tree, so replacing one sub-automaton by a shorter one breaks them.
  - Splicing does work for additive ($p$-polynomial) systems 🟡. That fragment is probably covered by Kuhlmann's work on additive polynomials and extremality of $\mathbb F_p((t))$ (to check).
- **A Hensel-based bound on $|\mathcal K|$ is circular.** The degree and height of the witness grow with $\mu$.
- **Conjecture AWB (🔵, testable).** The minimal witness kernel satisfies $K_{\min}\le A\log(h+2)+B$. This would imply a polynomial bound on μ.

## 5. Where the difficulty actually is

### 5a. Smooth generic fibre is easy ✅ (folklore; resolution-free)

Let $X=V(f)\subseteq\mathbb A^n_{\mathbb F_p[t]}$ with $\operatorname{Spec}K[x]/(f)$ smooth of pure dimension $r$, and let $J$ be the ideal of $(n-r)$-minors of the Jacobian.

1. **Nullstellensatz depth.**
   - The Jacobian criterion and the Nullstellensatz give $1\in(f,J)K[x]$.
   - So there is $q(t)\neq0$ with $q\in(f,J)\mathbb F_p[t][x]$. Write $e=\operatorname{ord}_tq$; it is computable by a Gröbner basis.
   - For every $x\in X(R)$: $\min\operatorname{ord}J(x)\le e$.
2. **Lifting.** By Tougeron/Elkik, approximate solutions mod $t^{2e+1}$ with $\operatorname{ord}J\le e$ lift to true solutions 🟡 (exact form of Elkik's lemma for non-complete-intersections to be cited). So $X(R)$ is a computable finite union of Hensel balls.
3. **Density.** Each ball is an $r$-dimensional $K$-analytic manifold of smooth points, so it is Zariski dense in its component of $X_K$.
   - Hence $\mu(X,s)<\infty$ iff $s\not\equiv0$ on some component that meets $X(R)$.
   - This is decidable by primary decomposition over $\mathbb F_p(t)$, which is effective because $\mathbb F_p(t)$ has an explicit $p$-basis.
4. **Equivalent picture.** In this case Néron smoothening (Bosch–Lütkebohmert–Raynaud, Ch. 3, which needs $X_K$ smooth; hypotheses 🟡) writes $X(R)$ as a finite union of polydiscs $(tR)^r$ on which $s$ is a power series. This is the resolution-free "cell decomposition".

**LBC for smooth generic fibre 🔵.**
- An arithmetic Nullstellensatz over $\mathbb F_p[t]$ (Krick–Pardo–Sombra type, height linear in $h$; 🟡 that their function-field version applies) gives $e\le c(n,d)(h+1)$.
- A Liouville bound for algebraic points, followed by cutting down with low-height linear sections, should give $\mu\le C(n,d)(h+1)$.
- This is worth writing properly: it would prove LBC on the "easy" stratum.

### 5b. The wall: smooth points near $\operatorname{Sing}(X_K)$

- **SP problem.** Decide whether $X(R)\cap X_K^{\rm sm}\neq\emptyset$, i.e. whether $\mu(X,J)<\infty$. MO for $(X,s)$ reduces to §5a plus SP (with recursion on the singular locus) 🔵.
- **Why it is hard.** $R$-points of the smooth locus can approach $\operatorname{Sing}(X_K)$, and then $\operatorname{ord}J$ is unbounded.
  - Dilatations do not change $X_K$, so Néron's process cannot remove singularities of the generic fibre.
  - This is exactly the place where Denef–Schoutens use resolution.
- **E1 agrees.** Every case `mu3` left inconclusive is an isolated singular $R$-point with no polynomial certificate.
- **Igusa link 🔵.** Let $Z(T)=\sum_m \operatorname{vol}\{x:\operatorname{ord}s(x)=m\}\,T^m$, with Serre–Oesterlé measure, taken per component. Then μ is the lowest exponent of $Z$.
  - So an effective rationality theorem with numerator degree $\le B$ gives $\mu\le B$.
  - Rationality of Igusa zeta functions in characteristic $p$ is itself open. It is known for curves and for Newton-non-degenerate $f$ (Zúñiga-Galindo).
  - This is a known human route, recorded only as a calibration.

## 6. Status of the divisorial route ❌ as stated

- de Fernex–Ein–Ishii (math/0701867) and Ishii (math/0612185) work over $\mathbb C$ and use resolution (checked in the TeX sources).
- de Fernex–Wang (2508.12423) is only about rational double points.
- So "μ = min $\operatorname{ord}_E s$ over divisors $E$ with $\operatorname{ord}_E t=1$ and good rational points" has no resolution-free proof in characteristic $p$.
- The easy direction holds trivially. Given such an $E$ on a normal model $Y\to\mathcal X$, Hensel at a regular $\mathbb F_p$-point of $E$ that avoids the other components of $\operatorname{div}(ts)$ produces $R$-points with $\operatorname{ord}s=\operatorname{ord}_E s$. No properness is needed.

## 7. Next risky bet: pumping in the distance to a singular point

Let $P\in X(R)$ be an **isolated** point of $\operatorname{Sing}(X_K)$ (the E1-inconclusive type). Define
$$S_P=\{k\ge1:\ \exists x\in X(R)\cap X_K^{\rm sm},\ \operatorname{ord}(x-P)=k\}.$$

**Conjecture EP (eventual periodicity).** $S_P$ is eventually periodic, with preperiod and period computable from $f$ (linear in $h$, for LBC).

- **Given RoS.** EP holds, since $S_P$ is semilinear by §1 🔵.
- **Why this is pumping.** Rescale $x=P+t^ky$. Then $f(P+t^ky)=t^{km}\big(\mathrm{in}_m f(y)+t^k(\dots)\big)$. As $k$ grows, the problem at distance $k$ becomes a perturbation of the tangent cone by a term of order $t^k$. The state is (initial form, perturbation order), and the question is whether it eventually repeats.
- **Quasi-homogeneous case ✅ (for weighted distance).** Take $P=0$ and suppose $f$ is weighted homogeneous in $y$ with integer weights $w$: $f(t^{w}y)=t^{D}f(y)$, where the coefficients may be any elements of $R$.
  - Define the weighted distance $\operatorname{ord}_w(x)=\max\{k: x\in t^{kw}R^n\}$, where $t^{kw}R^n=\prod_i t^{kw_i}R$.
  - The $K$-automorphism $y\mapsto t^wy$ preserves $X$ and $X_K^{\rm sm}$. It maps points with $\operatorname{ord}_w=k$ bijectively onto points with $\operatorname{ord}_w=k+1$; the inverse is $t^{-w}$.
  - So the weighted set $S^w_P$ is either empty or all of $\mathbb N$: exact periodicity with period 1.
  - For the plain distance $\operatorname{ord}(x-P)$, eventual periodicity (period dividing $\operatorname{lcm}(w)$) is expected but not yet checked 🔵.
- **Newton-non-degenerate case 🔵.** The toric (weighted) blow-up charts each reduce to the quasi-homogeneous case. Expected to give EP with explicit bounds.
- **Open case ❓.** Degenerate Newton polyhedra, including wild ones like $z^p-x^ay^b+\dots$ and germs whose initial forms are inseparable over $K$. This is the genuine risk. If EP fails here, the failure is itself a concrete obstruction worth showing Sylvy and Mariana.
- **Finite determinacy.** Isolated singularities over $K$ are finitely determined up to $K$-analytic change of coordinates. Such a change moves $\operatorname{ord}(x-P)$ by a bounded amount, controlled by the elementary divisors of its linear part. So EP for jets implies EP for germs 🟡 (lattice bookkeeping still to check).
- **Recursion.** EP for isolated points, plus a version for positive-dimensional $\operatorname{Sing}(X_K)$ uniform along $\operatorname{Sing}(X_K)(R)$, together with §5a, would give MO. The uniform version is clearly harder ❓.

**Experiment E3 (planned).**
- Extend `mu3` with the substitution $x=P+t^ky$ (one coordinate of $y$ a unit) and the side condition $J\neq0$.
- Compute $S_P\cap[1,40]$ for the 212 + 34 E1-inconclusive cases and for hand-built degenerate germs ($p=2$: $z^2+xyz+x^3+y^5$-type, Artin–Schreier-type $z^2+z\,x^ay^b+\dots$).
- Look for non-periodic behaviour, or for preperiods that grow faster than linearly in $h$.

## 8. Questions for Sylvy and Mariana (plain language)

1. Is a bound of the form "if a polynomial takes a nonzero value on solutions in $\mathbb F_p[[t]]$, then it takes one of order at most (constant)·(degree of the coefficients in $t$)" known, or known to be false?
2. Is the existential theory restricted to additive ($p$-polynomial) systems known to be decidable without resolution?
3. Which Lean RoS proof is meant? We would like to audit its exact statement.
4. Given RoS, which axioms beyond the existential layer do they expect to be needed for the full theory of $(\mathbb F_p((t)),t)$?
