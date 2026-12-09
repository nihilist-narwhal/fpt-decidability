# AM-1 Note — What Region 3 Actually Needs from the Small Field $A$

*Status: exploratory note, 2026-12-08, written after the self-audit ([`SELF_AUDIT_2026-12-08.md`](SELF_AUDIT_2026-12-08.md)). Labels: ✅ proved here · ❓ open.*

**Setup.** As in `REGION3_REGION4_ANALYSIS.md` §1: $K_1 \subseteq K_2 \models$ (A1), $u_2 \in K_2$ with $v(u_2) = \gamma_* \notin \mathbb{Q}\Gamma_{K_1}$, and $A := K_1(u_2)^{\rm alg} \cap K_2$.

## 1. The right hypothesis is algebraic maximality, not defectlessness ✅

**Lemma 1.1.** Suppose $A \subseteq K_2$ satisfies:
- (a) $A$ is algebraically maximal;
- (b) $k_A = k_{K_2}$;
- (c) the relevant value $\delta$ is "pure" in the sense of `PU1_AND_ROUTE_C.md` §1.

Then $\delta_A(\alpha) = \delta_{K_2}(\alpha)$ for algebraic $\alpha$, by the proof of `DS-1` Thm 2.1.

*Proof of the only step that used defectlessness.* We need the supremum $\sup_{x \in A} v(x - \alpha)$ to be attained.
1. Suppose it is not. Then a cofinal sequence $(x_\nu)$ is pseudo-Cauchy with the algebraic pseudo-limit $\alpha$.
2. By Kaplansky, a pc-sequence of transcendental type has only transcendental pseudo-limits, so $(x_\nu)$ has algebraic type.
3. Since $A$ is algebraically maximal, $(x_\nu)$ has a limit $y \in A$. Then $v(y - \alpha) \ge \gamma_{\nu+1} > \gamma_\nu$ for all $\nu$, a contradiction. $\blacksquare$

*Remark.* The two notions really differ. Let $A'$ be the relative algebraic closure of $\mathbb{F}_p(t, s)$ in $\mathbb{F}_p((t))$, with $s$ transcendental. Then $A'$ is algebraically maximal, because immediate algebraic extensions of a discrete rank-1 field live in its completion. But $A'$ is **not** defectless, because $\mathbb{F}_p((t))/A'$ is inseparable. So **AM-1 should be read as "algebraically maximal"**.

## 2. The inseparable half of AM-1 reduces to $\lambda$-closure ✅

**Proposition 2.1.** Suppose $A$ is closed under the $\lambda$-functions of $K_2$; equivalently, $\{t\}$ is a $p$-basis of $A$, i.e. $K_2/A$ is separable. Then $A$ has **no immediate purely inseparable extension of degree $p$**.

*Proof.*
1. Let $c \in A \setminus A^p$ and write $c = \sum_{i<p} t^i \mu_i^p$ with $\mu_i = \lambda_i(c) \in A$. Some $\mu_i$ with $i \ge 1$ is nonzero.
2. For $a \in A$, $v(a^p - c) = \min\bigl(p\,v(\mu_0 - a),\ \min_{i \ge 1}(i + p\,v(\mu_i))\bigr)$. The terms have pairwise distinct valuations, by the $\mathbb{Z}$-group argument of `PU1_AND_ROUTE_C.md` Lemma 1.1.
3. So the maximum over $a$ is attained at $a = \mu_0$, with value $\varepsilon = i + p\gamma$ for some $1 \le i < p$. This value is not in $p\Gamma_{K_2}$.
4. Hence $v\bigl(c^{1/p} - \mu_0\bigr) = \varepsilon/p \notin \Gamma_A$, so $e(A(c^{1/p})/A) = p$ and the extension is not immediate. $\blacksquare$

**But $A$ need not be $\lambda$-closed.**
- $K_1(u_2)$ has imperfection degree $2$: $\{t, u_2\}$ is $p$-independent. So $A$ has imperfection degree $\le 2$.
- $A$ is $\lambda$-closed only if every $\lambda_i(u_2)$, computed in $K_2$, is algebraic over $K_1(u_2)$. In general it is not.
- When it is not, $c = u_2$ is exactly the candidate for an immediate inseparable extension $A(u_2^{1/p})/A$. Its existence is again governed by whether $\gamma_*/p \in \Gamma_A$. So **AM-1 and PU-1 are the same phenomenon** seen from two sides.

## 3. The structural tension (observation)

- To make $A$ behave like an (A1)-field ($\lambda$-closed, hence free of inseparable defect), we would replace $A$ by its **$\lambda$-closure** inside $K_2$.
- But the $\lambda$-closure of $K_1(u_2)$ can have **transcendence degree > 1** over $K_1$: $u_2, \lambda_1(u_2), \lambda_1\lambda_1(u_2), \dots$ may be algebraically independent.
- That destroys the reduction to curves, i.e. to `T3`.

This is the same **λ-rank vs. dimension** tension that Route B meets as NB-1b. Both routes hit it at $d = 2$:
- you can keep trdeg $1$, and then you lose the (A1)-structure of the small field;
- or you can keep the (A1)-structure, and then you lose trdeg $1$.

## 4. Open items

- ❓ **AM-1 (separable half).** Can a $\lambda$-closed, relatively algebraically closed $A \subseteq K_2$ still have an immediate Artin–Schreier extension? The obvious attempt iterates the Cartier peel $c \mapsto \lambda_0(c)$, which stays in $A$. But in a nonstandard model it may need nonstandard-length iteration.
- ❓ Is there a trdeg-1 subfield between $K_1(u_2)$ and its $\lambda$-closure that is algebraically maximal and has pure value group? This is the precise form of the Region 3 question.
