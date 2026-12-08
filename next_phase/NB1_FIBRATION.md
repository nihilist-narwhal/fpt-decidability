# NB-1 — Artin Elementary Fibrations Over Imperfect Fields

*Status: working note, 2026-12-08. Resolves **NB-1a** from `ROUTE_B_PERFECTNESS_LEDGER.md` §4 in the negative for **all** primes $p \ge 2$ (stronger than the ledger's $p \ge 3$ suspicion). Verified algebraically and by [`scripts/test_nb1.py`](scripts/test_nb1.py).*

---

## 0. Verdict

**NB-1a is FALSE for every prime $p \ge 2$ and every imperfect field $k$ of characteristic $p$** (including $k = \mathbb{F}_p(t)$ and $k = \mathbb{F}_p((t))$, which have $[k:k^p] = p$).

Specifically, pick $t \in k \setminus k^p$ and set $q = p$ if $p \ge 3$, or $q = 4$ ($= p^2$) if $p = 2$. Then the smooth geometrically integral affine surface
$$W \;=\; \mathbb{A}^2_k \setminus V\bigl(x^q + t y^q + t^2\bigr)$$
admits **no** Artin elementary fibration $W^\circ = \bar{C} \setminus Z \to X$ on **any** nonempty Zariski-open $W^\circ \subseteq W$ (with $X/k$ smooth geometrically integral of dimension $1$, $\bar{C} \to X$ smooth projective with geometrically integral $1$-dimensional fibres, and $Z \to X$ finite étale surjective).

**Consequences:**
1. The MathOverflow folk claim that Artin elementary fibrations exist over all infinite fields is **false** over every imperfect field.
2. Route B **cannot** bypass inseparability in higher dimension via NB-1a. To run the perfect-hull induction over $\mathbb{F}_p((t))$, one must either:
   - adopt **NB-1c** (allow horizontal inseparable boundary points in $Z \to X$ and handle them via **IP-1**, plus confront Tate genus change / non-smooth compactifications at infinity), or
   - adopt **NB-1b** ($\lambda$-enriched induction with a well-founded rank controlling C8).

---

## 1. Proof of the Counterexample (All $p \ge 2$)

Let $k$ be any imperfect field of characteristic $p \ge 2$, and pick $t \in k \setminus k^p$. Set:
$$q \;:=\; \begin{cases} p & \text{if } p \ge 3, \\ 4 & \text{if } p = 2. \end{cases}$$
In both cases, $q \ge 3$ is a power of $p$ and $[k(t^{1/q}) : k] = q$ (for $p = 2$: if $t^{1/4} \in k(t^{1/2})$, squaring gives $t^{1/2} \in k^2(t) \subseteq k$, contradiction). Equivalently, $1, t, t^2 \in k$ are linearly independent over $k^q$.

Let
$$F(X, Y, Z) \;:=\; X^q + t Y^q + t^2 Z^q \;\in\; k[X, Y, Z], \qquad \bar{Z}_0 := V(F) \subset \mathbb{P}^2_k,$$
and let $Z_0 = \bar{Z}_0 \cap \mathbb{A}^2_k = V(x^q + t y^q + t^2)$, $W := \mathbb{A}^2_k \setminus Z_0$. Clearly $W$ is smooth, geometrically integral, affine, and of dimension $2$ over $k$.

### Step 1: $F$ is irreducible over $k$
Over $\bar{k}$, $F(X, Y, Z) = (X + t^{1/q} Y + t^{2/q} Z)^q$. Any monic factor of $F$ of degree $m$ ($1 \le m < q$) in $k[X, Y, Z]$ must equal $(X + t^{1/q} Y + t^{2/q} Z)^m$, whose $X^{m-r} Y^r$-coefficient is $\binom{m}{r} t^{r/q}$. Writing $m$ in base $p$, its least nonzero digit $a_s p^s$ ($1 \le p^s \le m < q$) gives $\binom{m}{p^s} \equiv a_s \not\equiv 0 \pmod{p}$ by Lucas's theorem, forcing $t^{p^s/q} \in k$, contradicting $[k(t^{1/q}) : k] = q$. Hence $\bar{Z}_0 \subset \mathbb{P}^2_k$ is an integral projective curve of degree $q$.

### Step 2: $\bar{Z}_0$ has NO point with separable residue field over $k$
Let $P \in \bar{Z}_0$ be any point (closed or generic), with residue field $\kappa(P)$ and homogeneous coordinates $[a:b:c]$ ($a, b, c \in \kappa(P)$, not all $0$). Then $a^q + t b^q + t^2 c^q = 0$ in $\kappa(P)$.

If $\kappa(P)/k$ were separable, then $\kappa(P)$ would be linearly disjoint from the purely inseparable extension $k^{1/q}/k$ over $k$ (MacLane's criterion), equivalently $\kappa(P)^q$ and $k$ would be linearly disjoint over $k^q$. Since $1, t, t^2 \in k$ are linearly independent over $k^q$, they would remain linearly independent over $\kappa(P)^q$, contradicting $a^q + t b^q + t^2 c^q = 0$. Therefore $\kappa(P)/k$ is **inseparable** for every $P \in \bar{Z}_0$.

### Step 3: No Artin elementary fibration exists on any dense open $W^\circ \subseteq W$
Suppose for contradiction that there exist a nonempty open $W^\circ \subseteq W$, a smooth geometrically integral curve $X/k$, and a smooth projective morphism $\bar{C} \to X$ with geometrically integral $1$-dimensional fibres such that $W^\circ = \bar{C} \setminus Z$ with $Z \to X$ finite étale surjective.

Let $\bar{X}$ be the normal projective curve over $k$ with function field $k(X)$ (containing $X$ as a dense open), and let $\pi : \mathbb{P}^2_k \dashrightarrow \bar{X}$ be the dominant rational map induced by $W^\circ \to X$. Let $\Gamma \subset \mathbb{P}^2_k \times_k \bar{X}$ be the Zariski closure of the graph of $\pi$, and let $\tilde{\Gamma} \to \Gamma$ be its normalization (finite birational, since $\mathbb{P}^2_k \times_k \bar{X}$ is of finite type over a field, hence Nagata/excellent). Write $f_1 : \tilde{\Gamma} \to \mathbb{P}^2_k$ (proper birational) and $f_2 : \tilde{\Gamma} \to \bar{X}$ (proper surjective).

Let $\xi \in \bar{Z}_0$ be the generic point of $\bar{Z}_0$, with DVR $v_{Z_0} = \mathcal{O}_{\mathbb{P}^2, \xi}$ of $k(x, y) = k(\bar{C})$. By the valuative criterion of properness, $v_{Z_0}$ has a unique center $\tilde{\xi} \in \tilde{\Gamma}$ (the generic point of the strict transform $\tilde{Z}_0$ of $\bar{Z}_0$). Let $C_\eta$ be the generic fibre of $\bar{C} \to X$ over $\eta = \operatorname{Spec} k(X)$, with $W^\circ_\eta = C_\eta \setminus Z_\eta$. There are two exhaustive cases:

- **Case A: $f_2(\tilde{\xi}) = \eta$ ($\bar{Z}_0$ is horizontal).**
  Then $v_{Z_0}$ is trivial on $k(X)$, so it has a unique center $Q \in C_\eta$, with $\mathcal{O}_{C_\eta, Q} = \mathcal{O}_{v_{Z_0}} = \mathcal{O}_{\mathbb{P}^2, \xi}$ (both are DVRs of $k(x, y)$). If $Q \in W^\circ_\eta$, the open immersion $W^\circ \hookrightarrow \mathbb{P}^2_k$ would send $Q$ to $\xi \in \bar{Z}_0$, contradicting $W^\circ \subseteq \mathbb{A}^2_k \setminus Z_0$. Thus $Q \in Z_\eta$. Since $Z \to X$ is étale and $X/k$ is smooth, $\kappa(Q)/k(X)$ and $k(X)/k$ are both separable, hence $\kappa(Q)/k$ is separable. But $\kappa(Q) = \kappa(v_{Z_0}) = \kappa(\xi)$ is inseparable over $k$ by Step 2 — **contradiction**.

- **Case B: $f_2(\tilde{\xi}) = q_0 \in \bar{X}$ is a closed point ($\bar{Z}_0$ is vertical).**
  Pick any closed point $q_1 \in \bar{X} \setminus \{q_0\}$, and let $D_1 = \overline{\pi^{-1}(q_1)} \subset \mathbb{P}^2_k$ be the closure of the nonempty fibre over $q_1$ (an effective divisor of degree $\ge 1$). By Bézout's theorem in $\mathbb{P}^2_{\bar{k}}$, $\bar{Z}_0 \cap D_1 \neq \emptyset$. Any closed point $P \in \bar{Z}_0 \cap D_1$ must lie in the indeterminacy locus of $\pi$ (on the domain of $\pi$, $\bar{Z}_0$ maps to $q_0$ and $D_1$ maps to $q_1 \neq q_0$).

  Consider the fibre $f_1^{-1}(P) \subset \tilde{\Gamma}$. Because $\mathbb{P}^2_k$ is normal and $f_1 : \tilde{\Gamma} \to \mathbb{P}^2_k$ is proper birational, Zariski's Main Theorem gives that $f_1^{-1}(P)$ is connected, and $f_2(f_1^{-1}(P))$ cannot be a single closed point of $\bar{X}$ (otherwise the fibre of $\Gamma \to \mathbb{P}^2_k$ over $P$ would be finite, so $\Gamma \to \mathbb{P}^2_k$ would be an isomorphism over a neighborhood of $P$, contradicting that $P$ is an indeterminacy point of $\pi$). Since $\bar{X}$ is an irreducible curve, $f_2(f_1^{-1}(P)) = \bar{X}$, so there exists an irreducible component $E \subseteq f_1^{-1}(P)$ mapping dominantly to $\bar{X}$.

  Because $\dim \tilde{\Gamma} = 2$ and $\dim E = 1$ with $\tilde{\Gamma}$ normal, $\mathcal{O}_{\tilde{\Gamma}, E}$ is a DVR $v_E$ of $k(x, y)$ trivial on $k(X)$. Hence $v_E$ has a center $Q \in C_\eta$ with $\mathcal{O}_{C_\eta, Q} = \mathcal{O}_{v_E}$. Again $Q \notin W^\circ_\eta$ (the center of $v_E$ on $\mathbb{P}^2_k$ is $f_1(E) = \{P\} \subset \bar{Z}_0$, outside $W^\circ$), so $Q \in Z_\eta$. Since $f_1(E) = \{P\}$, we have a $k$-embedding $\kappa(P) \hookrightarrow k(E) = \kappa(Q)$. By Step 2, $\kappa(P)/k$ is inseparable, so $\kappa(Q)/k$ is inseparable. Yet $Z \to X$ is étale and $X/k$ is smooth, forcing $\kappa(Q)/k$ to be separable — **contradiction**. $\blacksquare$

---

## 2. Why $p = 2$ Degree-$2$ Curves Escape, While Degree-$4$ Fails

For $p = 2$ and $Z_0 = V(G_0^2 + t G_1^2) \subset \mathbb{A}^2_k$ (e.g. $x^2 + t(y+1)^2 = 0$), Step 2 fails because $\{G_0 = G_1 = 0\}$ is nonempty in $\mathbb{P}^2$ and generically consists of separable (or $k$-rational) points. Taking $\pi = G_1/G_0 : \mathbb{P}^2 \dashrightarrow \mathbb{P}^1_k$ makes $Z_0$ vertical ($\pi^2 = 1/t$) while all base points lie in $\{G_0 = G_1 = 0\}$ and yield étale horizontal boundary components.

Passing to $q = p^2 = 4$ restores $1, t, t^2$ being linearly independent over $k^4$, eliminating all separable points on $\bar{Z}_0 = V(X^4 + t Y^4 + t^2 Z^4)$ and closing $p = 2$ by the identical proof.

---

## 3. Remarks on NB-1c and Higher Dimensions

- **Higher dimensions ($d \ge 2$):** For $p > d$, $W = \mathbb{A}^d_k \setminus V(x_1^p + t x_2^p + \dots + t^d)$ has no separable points on its projective closure; for general $(p, d)$, taking $q = p^e > d$ gives $W = \mathbb{A}^d_k \setminus V(x_1^q + t x_2^q + \dots + t^d)$ with the same obstruction.
- **NB-1c (allowing finite flat / inseparable boundary $Z \to X$):** On our counterexample $W = \mathbb{A}^2_k \setminus V(x^q + t y^q + t^2)$, the coordinate projection $(x, y) \mapsto x$ gives $\bar{C} = \mathbb{P}^1 \times \mathbb{A}^1 \to \mathbb{A}^1$ smooth projective with $Z = \{\infty\} \cup \{y^q = -(x^q + t^2)/t\}$ finite flat over $\mathbb{A}^1$, having one inseparable mark. Whether NB-1c holds for *arbitrary* smooth $W/k$ still faces C7(c) (Tate genus change: a regular projective curve over the imperfect function field $k(X)$ need not be smooth over $k(X)$).
