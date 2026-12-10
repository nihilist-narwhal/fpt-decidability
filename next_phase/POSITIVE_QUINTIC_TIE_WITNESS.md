# A Hahn witness on the deep positive quintic tie

> **Later result.** Every witness on the separated positive tie now transfers under the lower curve input. The full calculation also handles the colliding roots below $B/40$. [Current results and remaining cases](QUINTIC_PROGRESS_CHECKPOINT.md)

Take the countable elementary lower field $K$ of the [two-hidden-witness construction](TWO_HIDDEN_QUINTIC_WITNESSES.md), containing $t$ and all $s^q$, in $E=\mathbb F_2((t))((s^{\mathbb Q}))$. Let $w$ be the $s$-valuation. The equation
$$
y^2+y=b(z+U^{16}z^3+z^5)+c
$$
has a witness with $b=s^{-64}$, $c\in\mathbb F_2$, and $w(U)=1$ on the deep tie $w(z-\lambda^8)=12$, where $U=\lambda+1/\lambda$. Both parameters have finite approximation cuts. Freezing the coefficient at the required precision fails, and the normalized derivative on the tie vanishes.

## Parameters and root

In $E_0=\mathbb F_2((s^{\mathbb Q}))$ choose
$$
\tau=s^{1/2}+\sum_{n\ge2}\epsilon_n s^{3/4-1/(16n)},\qquad \lambda=1+\tau.
$$
Use infinitely many nonzero binary digits and choose them so that $w(\tau-a)<3/4$ for every $a$ algebraic over $K$ in a common valued algebraic closure. Each such $a$ excludes at most one sequence, since two distinct sequences differ at an exponent below $3/4$. Finite prefixes approach this cut from below. Now $U=\tau^2/\lambda$ has leading monomial $s$. For every algebraic $a$ over $K$, factor $X^2+aX+1$ over that algebraic closure. The two factors at $\lambda$ each have value below $3/4$, so $w(U-a)<3/2$. The [coefficient freezing criterion](HIDDEN_QUINTIC_UNITS.md) requires $w(U-a)\ge4$ here.

Likewise choose $V_0=1+\sum_{n\ge2}\delta_n s^{1/4-1/(16n)}$ with infinitely many nonzero digits so that $w(V_0-a)<1/4$ for every $a$ algebraic over $K(\lambda)$. Put
$$
z_0'=\lambda^8+s^{12}V_0,\qquad z=z_0'+t s^{100},\qquad V=V_0+t s^{88}.
$$
Thus $V$ has the same approximation cut. The elements $U,z$ are algebraically independent over $K$ by these two choices and the quadratic relation for $\lambda$. Coarse residues reveal neither transcendence degree. Indeed, for any polynomial over the preceding field, factor it over the valued algebraic closure. A sufficiently late prefix is closer to the chosen series than every root is, so substitution of the prefix preserves the leading term. Applying this to numerator and denominator at each stage preserves the coarse residue field. Adjoining an algebraic element can only enlarge it algebraically. Also $z$ is a nonsquare in $E$, since $z_0'$ is a square in the perfect field $E_0$ and $t s^{100}$ is a nonsquare in $E$.

Write $f(Z)=b(Z+U^{16}Z^3+Z^5)$ and take $c$ equal to the constant Hahn coefficient of $f(z_0')$. Then $C=f(z_0')+c$ has zero constant coefficient. Its negative part $C_-$ is the Artin–Schreier image of $\sum_{j\ge1} C_-^{1/2^j}$. This sum is Hahn-summable since below any negative threshold only finitely many scaled supports occur, and each is well ordered. The positive part is the Artin–Schreier image of $\sum_{j\ge0} C_+^{2^j}$. Finally $w(f(z)-f(z_0'))\ge36$ because $U,z,z_0'$ are integral. Hensel's lemma gives a positive-value correction (zero if the difference vanishes), yielding the asserted $y\in E$.

## What stalls

Write $G=U^8$, $h=s^{12}V$, and $d=1+Gz+z^2=h(G+h)$. Then $w(d)=20>16w(U)$. In the [exact translation](HIDDEN_QUINTIC_UNITS.md) the cubic $bG^2h^3$ and linear term $\sqrt b\,G\lambda^4h$ have value $-12$. After division by $s^{-12}$ their residual sum as a polynomial in $\bar V$ is $\bar V^3+\bar V$. Both it and its derivative vanish at $\bar V=1$. The quintic $bh^5$ and the other linear term $b^{1/4}\lambda^2h$ each have value $-4$ and their leading coefficients also cancel. This latter observation concerns those two terms alone.

The identity $\lambda^8=1+U^4+U^6+U^7\lambda$ gives $z=1+U^4+U^6+U^7(1+R)$ with $R=\tau+s^{12}V/U^7$ of value $1/2$. Thus both necessary residue equalities of the [positive-shell analysis](TWO_HIDDEN_POSITIVE_SHELLS.md) hold. This exhibits simultaneous failure of freezing and the simple-root test in this chart. This particular point also has a direct conditional transfer proof independent of elementarity of the ambient embedding. The field $E_0$ is perfect, so take $r\in E_0$ with $r^8=z_0'$. Then $z=r^8+ts^{100}$ is recoverable from r, and its discrepancy in the right side has positive value. The [recoverable perturbation of an exact Frobenius lift](RANK_ZERO_QUINTIC_TWISTS.md) applies. Thus failure of the two displayed projection tests is realized even at a point admitting a third chart. The existence of such a chart for every point at this tie remains open.
