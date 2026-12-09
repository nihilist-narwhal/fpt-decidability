# Frobenius descent and the Linear Bound Conjecture (E2 seed)

*Status legend: ✅ proved here (short, self-contained) · 🔵 equivalence/reformulation, proved modulo routine checking · 🟡 plausible, unproved · ❓ open question.*

Context: [STRATEGY_PIVOT_MO.md](STRATEGY_PIVOT_MO.md) reduces existential decidability of
\(\mathrm{Th}(\mathbb F_p((t)),t)\) to computing an upper bound for
$$\mu(X,s)=\min\{\operatorname{ord}_t s(x): x\in X(R),\ s(x)\neq 0\},\qquad R=\mathbb F_p[[t]],$$
and proposes the **Linear Bound Conjecture (LBC)**: \(\mu<\infty \Rightarrow \mu\le C(n,m,d)\,(h+1)\) for systems of
\(m\) equations in \(n\) variables of degree \(\le d\) with coefficients in \(\mathbb F_p[t]\) of \(t\)-degree \(\le h\).
WLOG \(s=x_1\) (add a variable and the equation \(x_0=s\)).

This note records one structural fact specific to characteristic \(p\). It converts **\(t\)-height into Frobenius depth**,
and it is the natural starting point for a resolution-free attack.

---

## 1. Lemma D (Frobenius / Cartier descent) ✅

Let \(X\) be cut out by \(f_1,\dots,f_m\in\mathbb F_p[t][x_1,\dots,x_n]\), \(\deg_x\le d\), \(\deg_t\le h\).
Introduce \(pn\) variables \(x_{i,j}\) (\(1\le i\le n,\ 0\le j<p\)) and substitute
$$x_i=\sum_{j<p} t^j x_{i,j}^{\,p}.$$
Write each coefficient \(c(t)=\sum_{r<p}t^r c_r(t)^p\) (possible because \(\mathbb F_p\) is perfect). Then
\(f_q\big(\sum_j t^jx_{\cdot,j}^p\big)=\sum_{j<p}t^j\,g_{q,j}(x_{\cdot,\cdot})^p\) for unique
\(g_{q,j}\in\mathbb F_p[t][x_{\cdot,\cdot}]\). Let \(D(X)\subset\mathbb A^{pn}_R\) be cut out by the \(pm\) polynomials \(g_{q,j}\).

1. **Points:** \(x\mapsto(x_{i,j})\) is a bijection \(X(R)\to D(X)(R)\).
2. **Size:** \(\deg_x g_{q,j}\le d\) and \(\deg_t g_{q,j}\le \lfloor (h+(p-1)d)/p\rfloor\).
3. **Orders:** \(\displaystyle \mu(X,x_1)=\min_{0\le j<p}\big(p\,\mu(D(X),x_{1,j})+j\big)\), with the convention \(p\cdot\infty+j=\infty\).

**Proof.**
- **(1)** \(R=\bigoplus_{j<p}t^jR^p\), and \(1,t,\dots,t^{p-1}\) are linearly independent over \(K^p\) (\(K=\mathbb F_p((t))\)). Hence \(\sum_j t^j a_j^p=0\) with \(a_j\in K\) forces all \(a_j=0\). So \(f_q(x)=0\iff g_{q,j}(x_{\cdot,\cdot})=0\) for all \(j\), and every \(x_i\in R\) has a unique such decomposition with \(x_{i,j}\in R\).
- **(2)** Expanding \(\prod_i(\sum_j t^jx_{i,j}^p)^{e_i}\) gives terms \(t^J M^p\), where \(J\le(p-1)|e|\le(p-1)d\) and \(M\) is a monomial of degree \(|e|\). Then
  $$c_r^p\,t^{r+J}M^p=t^{(r+J)\bmod p}\big(t^{\lfloor (r+J)/p\rfloor}c_rM\big)^p,$$
  and \(\deg_t\big(t^{\lfloor (r+J)/p\rfloor}c_r\big)\le \frac{h-r}{p}+\frac{r+J}{p}\le\frac{h+(p-1)d}{p}\).
- **(3)** \(\operatorname{ord}\sum_j t^jx_{1,j}^p=\min_j(p\operatorname{ord}x_{1,j}+j)\), because the candidates are pairwise distinct mod \(p\). Minimise over points. ∎

**Numerical check.** [`scripts/frob_descent.py`](scripts/frob_descent.py) builds \(D(X)\) for \(p=2\) and verifies (3) with the exact solver [`scripts/mu3.c`](scripts/mu3.c) on 8 test systems, including a non-hypersurface and a refuted (\(\mu=\infty\)) case. All are consistent.

## 2. Iterating: height becomes Frobenius depth ✅

Let \(h_0=h\) and \(h_{k+1}=\lfloor(h_k+(p-1)d)/p\rfloor\). Then \(h_k< h/p^k+d\,p/(p-1)\le h/p^k+2d\).
- With \(k=\lceil\log_p(h+1)\rceil\), the system \(D^k(X)\) has height \(\le 2d\) (independent of \(h\)), degree \(\le d\), \(p^kn\le p(h+1)n\) variables and \(p^km\) equations.
- The map \(D\) **preserves** the class "height \(\le 2d\)", because \((2d+(p-1)d)/p\le 2d\).

By (3) iterated,
$$\mu(X,x_1)=\min_{0\le J<p^k}\big(p^k\,\mu(D^kX,\,x_{1,J})+J\big),\tag{$\ast$}$$
where \(x_{1,J}\) is the \(J\)-th Frobenius coordinate: \(x_1=\sum_{J<p^k}t^J x_{1,J}^{p^k}\).

## 3. Reformulation of LBC 🔵

Define \(A_k(X):=\min_J \mu(D^kX,x_{1,J})\).
- From \((\ast)\): \(p^kA_k(X)\le\mu(X)<p^k(A_k(X)+1)\).
- So, with \(p^k\approx h\), **LBC for \(X\) is equivalent to \(A_{k}(X)\le C'(n,m,d)\) with \(k=\lceil\log_p(h+1)\rceil\).**

In words: *LBC ⇔ Frobenius-structured systems of bounded height (\(\le 2d\)) have uniformly bounded \(\mu\), no matter how many Frobenius generations deep they are (equivalently: no matter how many variables, \(p^kn\), they have, provided they arise by descent).*

**Why this might be the right formulation.**
- The obstacle in the resolution approach is that blow-ups in characteristic \(p\) do not control invariants (no maximal contact, wild ramification).
- Here the only operation is the \(R^p\)-module structure of \(R\), i.e. the λ-functions / Cartier operators. These are exactly the char-\(p\) tools that **do** behave well without resolution:
  - Cartier-operator algorithms for test ideals and \(F\)-thresholds (Blickle–Mustață–Smith; Katzman);
  - Christol's theorem: algebraic power series are exactly those with a finite \(p\)-kernel.

## 4. Two links worth pursuing 🟡

1. **Christol / finite \(p\)-kernel.**
   - By Artin approximation (\(\mathbb F_p(t)^h\preceq_\exists K\)), a witness with \(\operatorname{ord}x_1=\mu\) may be taken algebraic over \(\mathbb F_p(t)\).
   - For algebraic \(x\), the Frobenius coordinates \(x_{i,J}\) at all depths range over the finite \(p\)-kernel \(\mathcal K(x)\) (Christol). So the tower \(D^k(x)\) is *eventually periodic in a finite state space*.
   - \(\mu=\) index of the first nonzero coefficient of \(x_1\le p^{|\mathcal K(x_1)|}\) (shortest accepted word of the automaton).
   - So LBC-type bounds follow from bounds on the *kernel size of some witness*, which are bounded by degree and height of the witness (Bridy-type bounds). That is an effective, degree-bounded Artin approximation. ❓ Can the \(D\)-tower be used to **construct** a small-kernel witness directly, e.g. by a pumping argument on repeated states of \(D^k\)?
2. **Jets.**
   - Modulo \(t\), the Frobenius coordinates satisfy \(x_i\equiv\sum_{J<p^k}t^J x_{i,J}(0)\pmod{t^{p^k}}\). So the "constant part" of \(D^k(X)\) is the jet scheme \(\mathcal L_{p^k-1}\) of \(\mathcal X/\mathbb F_p[t]\), and \(D^k\) is a Frobenius-twisted lift of the jet tower.
   - LBC then asks for a uniform bound on the *first nonvanishing jet coordinate* of \(x_1\) along jets that lift to arcs. In char 0 this is governed by log-discrepancies via resolution. ❓ Is there a test-ideal / \(F\)-threshold analogue computed by Cartier operators (which need no resolution)?

## 5. Honest assessment

- Lemma D is elementary and certainly folklore (it is the λ-function structure applied to points). The reformulation in §3 is the new part, and it is only a reformulation: it does **not** prove LBC.
- Its value is that it moves the problem from "control singularities under blow-up" (where char \(p\) fails) to "uniformity of a Frobenius tower of bounded height" (where char \(p\) has finiteness theorems: Christol, Hartshorne–Speiser–Lyubeznik–Gabber, rationality/discreteness of \(F\)-jumping numbers).
- Whether any of those finiteness theorems applies to *rational points* of the tower (rather than to ideals or modules) is the crux. ❓
