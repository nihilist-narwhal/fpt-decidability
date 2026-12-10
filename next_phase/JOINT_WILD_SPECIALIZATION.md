# Joint specialization on the wild Artin–Schreier surface

On the [surface with adverse prime-field projections](HOSTILE_WILD_SURFACE.md), two successive finite truncations give a lower-field witness for **every finite set of coupled conditions** on the upper point. The first truncation moves both wild coordinates simultaneously. A calculation below also determines exactly when the branch above the prescribed Hahn parameter exists as the perturbation crosses its critical valuation. One subcritical case requires a large correction involving both parameters.

## The shared example

Work in the coarse Hahn field $E=\mathbb F_p((t))((s^{\mathbb Q}))$, with $w(s)=1$ and the fine valuation $v$ composed with the $t$-adic valuation of its residue field. Use the countable elementary $K\subset E$ of the linked example containing $t$ and all $s^q$. Choose a constant $x\in\mathbb F_p((t))$ transcendental over $Kw$, and let $H=K(x)^{h_v}$ inside $E$. The Hahn series
$$
 r=\sum_{j\ge1}\epsilon_j s^{-1/j},\qquad \epsilon_j\in\{0,1\},\quad\epsilon_1=1
$$
has infinite support and satisfies $w(r-u)<0$ for every $u$ algebraic over $H$ in a common valued algebraic closure. Such a choice exists by the countable-ball argument in the linked construction. Write $r_n$ for its sum through $j=n$, which lies in $K$.

Put $d=1-t^{p-1}$ and use the additive polynomials
$$
 P(R)=R^p-R,\quad Q(R)=R^p-t^{p-1}R,\quad
 B(J)=J^p-d^{p-1}J,\quad A(Z)=Z^p-(t^p-t)^{p-1}Z.
$$
Then $U(R)=A(P(R))=B(Q(R))$. For $m>1$ prime to $p$ and $M\in\mathbb Z$, the surface is $B(Y/t)=A(Z)+s^M A(Z)^m$ with free coordinate $X$. Over the prescribed $r$, take
$$
 (X,Z,Y)=(x,P(r),t(Q(r)+\delta)),\qquad B(\delta)=s^M U(r)^m .
$$
The hostile projection theorem concerns $M>p^2m$. The other values of $M$ below test this same branch and equation. They carry no assertion that the projection theorem also holds there.

## Why arbitrary guards survive two truncations

First suppose there is an explicit $J(R)\in K(R)$, defined at $r$, such that $w(s^M U(r)^m-B(J(r)))>0$. The root $\delta$ congruent to $J(r)$ in the coarse residue sense is unique by Hensel's lemma, since $B'(0)=-d^{p-1}$ is a coarse unit. Any other root differs by a member of $d\mathbb F_p$, so can be covered by changing $J$. For all sufficiently large $n$ the same residue inequality holds at $r_n$. Let $\delta_n\in K$ be the exact root in the corresponding ball about $J(r_n)$.

For **each fixed finite list** of quantifier-free valued-field tests over $H$, the tuples $(P(r_n),t(Q(r_n)+\delta_n))$ eventually agree with the original tuple on all tests. This permits tests with arbitrary $H$-coefficients and arbitrary finite precision, including equalities. Indeed, for every nonzero $g\in H(R)$, factor its numerator and denominator in the common algebraic closure. Eventually $w(r-r_n)$ exceeds every distance from $r$ to a root in this list. Hence $g(r_n)/g(r)$ has coarse residue 1. Actual identities are preserved by evaluation.

To include the algebraic correction, use any nonprincipal ultrafilter on $n$. Substitution $r\mapsto[r_n]$ embeds $H(r)$ into an ultrapower of $H$ preserving both valuations. The coarse residue of an element of value zero is carried diagonally because $H(r)w=Hw$ by the preceding factorization. The coarse henselization embeds in the same ultrapower. Its coarse residue field remains $Hw$, so the embedding respects the fine valuation as well. By uniqueness of the branch, the image of $\delta$ equals $[\delta_n]$. Every fixed test therefore holds on an ultrafilter-large set whenever it held at the original point. Since the argument works with every nonprincipal ultrafilter, all sufficiently large $n$ work for any given finite list. No cofinality beyond the bounded cut $w(r-r_n)<0$ is used.

Now take tests over $K$ on the three original coordinates and fix such an $n$. Only $x$ remains outside $K$. Replace $x$ by a sufficiently long Laurent polynomial truncation $x_j\in\mathbb F_p[t,t^{-1}]$. For each nonzero polynomial $g(X)\in K[X]$ occurring in the specialized tests, normalize its coefficients to minimum coarse value zero. Its nonzero reduction cannot vanish at the transcendental $x$ over $Kw$. For large $j$ the reduced values at $x_j$ and $x$ have the same $t$-adic leading term by continuity. Thus $g(x_j)$ and $g(x)$ have the same fine value and leading term after undoing the normalization. This also protects denominators, and zero polynomial identities persist. The resulting tuple
$$
 (x_j,P(r_n),t(Q(r_n)+\delta_n))\in K^3
$$
satisfies the exact surface equation and the entire original finite list. The required truncation of $x$ can depend on $n$. This constructs witnesses directly in this example without appealing to elementary equivalence or to a curve certificate.

## Exactly which branches exist

The following statements refer to the fixed $r$ above, with coarse leading monomial $s^{-1}$. When a branch exists it admits the truncation proof just given. Set $D=p^2m-M$.

| Range | Roots of $B(\delta)=s^M U(r)^m$ in $E$ |
|---|---|
| $D<0$ | Exist. Take $J=0$ for the positive root. |
| $D=0$ | None. |
| $D>0$, $D\ne p^2$ | None. |
| $D=p^2$, $m\not\equiv1\pmod p$ | None. |
| $D=p^2$, $m=1+ph$, $p\ge3$ | Exist. A large correction gives a simple Hensel branch. |
| $D=p^2$, $p=2$, $m=1+2h$ | Exist exactly when $h(\epsilon_2+1)=0$ in $\mathbb F_2$. |

For $D=0$ the right side has coarse residue 1. Any root is coarse integral. Its residue divided by $d$ would solve $a^p-a=1/d^p$ in $\mathbb F_p((t))$. The target has constant coefficient 1, whereas every $a^p-a$ has zero constant coefficient.

For $D>0$ write $U=R^{p^2}+u_1R^p+u_0R$. Expansion gives
$$
 u_1=-(1+t^{p-1}d^{p-1})=-d^{p-1}-t^{p(p-1)} .
$$
Put $J_0=s^{M/p}r^{pm}$. Subtract $B(J_0)$ from the target. The remaining candidate leading terms have coarse values and normalized residues
$$
 (-D+p^2-p,\ m u_1),\qquad (-D/p,\ d^{p-1}).
$$
Here normalized residue means the coefficient of the first Hahn monomial, since $sr$ has residue 1. The first pair comes from choosing one $u_1r^p$ among the $m$ factors of $U$. All remaining terms after the top two have strictly larger coarse value. The second comes from the linear term of $B(J_0)$. For $D<p^2$ the second is strictly smaller. For $D>p^2$ the first is strictly smaller. In both cases the least value is negative and its coefficient is **not** a $p$th power in $\mathbb F_p((t))$. Indeed $d^{p-1}$ has a nonzero term at exponent $p-1$, and the displayed identity yields the same obstruction for $mu_1$. At a negative value, $B(\delta-J_0)$ must have a $p$th-power leading coefficient. This excludes these ranges. At $D=p^2$ the two leading coefficients sum to $(1-m)d^{p-1}-m t^{p(p-1)}$, giving the same exclusion when $m\not\equiv1\pmod p$.

In the remaining case put $m=1+ph$, $C=(s^{p^2}U(r))^h$ and $J_1=CQ(r)$. The target is $C^p U(r)$. Using $U=B(Q(r))$ gives the exact residual error
$$
 s^M U(r)^m-B(J_1)=d^{p-1}(C-C^p)Q(r).
$$
Since $w(sr-1)\ge1/2$, expansion of $s^{p^2}U(r)$ gives $w(s^{p^2}U(r)-1)\ge\min(p^2/2,p^2-p)$. For $p\ge3$ this exceeds $p$, whereas $w(Q(r))=-p$. The error is therefore positive and $J_1$ is the asserted center. At $p=2$ the error is integral. The coefficient of $s^2$ in $s^4U(r)-1$ is $\epsilon_2+u_1$, with $u_1=1+t+t^2$. The coefficient of $s^2$ in $C-C^2$ is consequently $h(\epsilon_2+u_1)$. Dividing the residue equation for the remaining correction by $d^2$ gives
$$
 a^2-a=h(\epsilon_2+1+t+t^2)/(1+t).
$$
This right side is $t$-integral. Its constant coefficient is $h(\epsilon_2+1)$. Nonzero constant coefficient rules out a solution, and zero constant coefficient gives one by $t$-adic Hensel at zero. In the latter case take a root in $Kw$, which is henselian for its induced $t$-adic valuation and contains $\mathbb F_2(t)$. Lift $da$ to $k\in\mathcal O_{K,w}$. The center $J_1+k$ now has positive residual error, as the truncation proof requires.

## What beyond this surface uses the same mechanism

The first truncation works for any henselian intermediate $H$ and scalar $r$ admitting $r_n\in H$ eventually closer to $r$ than any prescribed finite list of roots over $H$. Rational reparametrizations and finitely many simple Hensel corrections, including coupled corrections with an invertible reduced Jacobian, can depend on elements of $H$. Unique lifting in the ultrapower proves that all finite fine-valued tests survive. If the normalized correction requires a separable algebraic residue tuple over $Hw$ present in $Ew$, one may first take a finite extension $H'/H$ inside $E$ carrying that residue tuple. Lift a separable minimal residue polynomial and use coarse Hensel in $E$, choosing a primitive element for the finite separable residue extension. The original approximation property persists since every root algebraic over $H'$ is algebraic over $H$. The resulting $H'$ remains fine immediate over $K$.

For a nonconstant family this step can leave a finite diagram over a field of transcendence degree one over $K$. A visible independent coarse residue gives the project's [full coarse rank transfer](LATER_PROOF_STRESS_TEST.md#4-a-positive-result-in-every-dimension-when-the-coarse-residue-sees-all-parameters). Otherwise the [lower curve input](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) is needed for that final descent. The method requires a joint parameter and a liftable correction in its field, possibly after the permitted change of base. Constructing such a parameter for an arbitrary wild surface, or transferring a remaining defective correction without one, stays open.

[Exact coefficient checks](scripts/joint_wild_specialization.py) cover 50 negative-value comparisons and six resonant choices at primes 2, 3 and 5, using three explicit Hahn monomials as input. The proof handles every permitted tail.
