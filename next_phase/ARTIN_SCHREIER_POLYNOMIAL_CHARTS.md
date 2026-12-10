# Rational Artin–Schreier charts over a visible coefficient curve

> **Higher-dimensional version.** The entry proof below is presented on a coefficient curve. A separate residue-rank argument extends every terminal case to a fully visible coefficient field of any finite dimension. [General theorem](FULLY_VISIBLE_COEFFICIENTS.md)

Let $k=\mathbb F_p(t)$ and use the field, monomial and lower curve-transfer hypotheses of [visible coefficient curves](VISIBLE_COEFFICIENT_CURVE.md) and [prepared contact descent](PREPARED_CONTACT_DESCENT.md). In particular the coarse Hahn valuation is $w$, the fine valuation is $v$, and the coarse residue embeds in $\mathbb F_p((t))$. The required rational powers of the value monomials belong to $K$. Let $C/k$ be a finitely generated separably generated coefficient field of transcendence degree one embedded with **trivial** coarse valuation and with injective residue map $\iota:C\hookrightarrow Ew$. A separating parameter $U$ has residue transcendental over $Kw$. A coefficient point $P$ denotes the images of a finite set of generators of $C$. Write $\wp(y)=y^p-y$.

Take a nonzero rational function $L(W)\in C(W)$, an integer $j$ prime to $p$, a negative-value signed monomial $b\in K$, and $c\in K$ with $w(c)\ge0$. On the affine domain of the rational function consider
$$
 \wp(y)=bF(P,z)+c,\qquad F(P,Z)=Z^jL(Z^p). \tag{1}
$$
Under the stated lower curve-transfer hypothesis, **every finite fine-valued diagram over $K$ of an upper witness $P,z,y$ transfers to $K$**. The conclusion also holds for tuples in the fine henselization of its generated field. There is no degree or pole-count bound. The rational function has one fixed exponent class modulo $p$ after extraction of a rational function of $z^p$. The base has one visible coefficient direction. This is a theorem for the stated valued pairs and affine witnesses, without a general surface induction.

We use two consequences of visibility from the [coefficient-curve lemma](VISIBLE_COEFFICIENT_CURVE.md). First, $C\subseteq K(U)^{h_v}$ inside $E$. A simple coarse residue root in $Ew$ of a polynomial defined over a fine henselian intermediate field already lies in its coarse residue, by $t$-adic density and Hensel's lemma. Coarse Hensel then recovers the actual lift. Second, for any finite separable visible coefficient-curve extension $C'/C$, choose a nonzero relative derivation $\partial$ over $k$. If $\partial a=0$ and $\iota(a)\in(Ew)^p$, then $a\in(C')^p$. The $p$-basis $t,U$ gives this implication, including when the constants are imperfect. If $\partial a\ne0$, then $C'/k(a)$ is finite separable.

## Ordinary points

At $z=0$ write $L(W)=W^mL_0(W)$ with $L_0(0)$ a nonzero, finite coefficient. The order of $F$ there is $j+pm\ne0$. If negative, the point is outside its domain. If positive, $F(P,0)=0$ and the actual $y$ is recovered from its simple integral equation. Here the affine domain refers to the reduced rational function; an additional nonzero-denominator guard in a given presentation is retained as part of the diagram.

For nonzero $z$ with $w(z)\ne0$, choose a base monomial $\pi$ of value $w(z)$ and write $z=\pi Z$ with $Z$ a unit. At $w(z)>0$ use the same order $j+p\operatorname{ord}_0L$. At $w(z)<0$ use the exponent $j+p(\deg N-\deg D)$ for a reduced expression $L=N/D$. In each chart call the exponent $m_0$. On dividing $(\wp(y)-c)/b$ by $\pi^{m_0}$, the rational equation for $Z$ reduces to a nonzero constant times $\bar Z^{m_0}$, and its denominators are units at the point. The exponent is nonzero modulo $p$, hence the derivative is nonzero also for negative exponents. Retain $U,y$ and recover $z$.

Now assume $w(z)=0$. If $\bar z^p$ is neither a zero nor a pole of $\iota(L)$, then the reduction of (1) after dividing by $b$ and removing $c$ has $z$-derivative $j\bar z^{j-1}\iota(L)(\bar z^p)\ne0$. Again retain $U,y$. This concludes the ordinary branches, including constant nonzero $L$. If $L$ is identically zero, $y$ satisfies the simple constant equation and $z$ is free.

## Isolating the exceptional factor

In the remaining case let $H(W)$ be the monic irreducible factor of the numerator or denominator at $\bar z^p$, viewed through $\iota$. It is unique since the polynomials are coprime. Let $m\in\mathbb Z\setminus\{0\}$ be its multiplicity in the rational function, negative for a pole. Write
$$
 H(W)=M(W^{p^r}),\qquad e=r+1,
$$
with $r\ge0$ maximal. Then $M$ is irreducible and separable. The element $\bar z^{p^e}$ is an actual root of $\iota(M)$ in $Ew$. Take its simple lift $a\in K(U)^{h_v}$. The finite separable field $C'=C(a)$ is again a visible coefficient curve. Indeed the reduction of the irreducible polynomial $M$ stays irreducible over $\iota(C)$, so reduction identifies $C'$ with $\iota(C)(\bar z^{p^e})$. In particular the extended valuation is trivial and the residue map injective on $C'$.

Over $C'$ factor off the selected root to obtain
$$
 F(P,z)=z^j E_0(P,z^p)(z^{p^e}-a)^m. \tag{2}
$$
Here $E_0(P,W)\in C'(W)$ is defined and nonzero at the residual $W=\bar z^p$. Separability of $M$ gives multiplicity one for its selected root in $M$ itself. All other factors, including all remaining factors from $M$, thus contribute units at the point. Formula (2) holds for positive and negative $m$.

## Recovering a point before the last root

Start with $a_0=a$. Suppose $a=a_i^{p^i}$ in $C'$ after $0\le i<e$ root extractions. Set
$$
 d=z^{p^{e-i}}-a_i .
$$
Its coarse residue is zero by injectivity of Frobenius. If $d=0$ and $m>0$, the original equation has $F=0$ and the simple equation for $y$ recovers it over $K(U,z)^{h_v}$. If $m<0$, $d=0$ is a pole and is excluded. Otherwise retain $y,d$. The known element
$$
 R=\frac{\wp(y)-c}{b\,d^{m p^i}}=z^j E_0(P,z^p) \tag{3}
$$
is a coarse unit.

If $\partial a_i\ne0$, use $S=a_i$ as separating parameter of $C'/k$. Choose a separable primitive presentation $C'=k(S,\Theta)$ with minimal polynomial $Q(S,\Theta)$ and $Q_\Theta\ne0$ at its generic point. Express $E_0$ in this presentation. Substitute $S=Z^{p^{e-i}}-d$ in the two equations
$$
 Q(S,\Theta)=0,\qquad Z^j E_0(S,\Theta,Z^p)=R .
$$
All denominators in the coefficient presentation specialize to units at the actual coarse residue because that residue restricted to $C'$ is the given field embedding and $E_0$ is regular and nonzero at the selected point. Clearing unit denominators preserves nonsingularity there. With columns $\Theta,Z$, the reduced Jacobian has upper-right entry zero and unit diagonal entries $Q_\Theta$ and $j\bar z^{j-1}\overline{E_0}$. Indeed $p\mid p^{e-i}$, so differentiation of the substituted $S$ in $Z$ gives zero. The explicit $Z^p$ also contributes zero to that derivative. Thus the actual residual solution is an étale point of a square system and its coordinates generate a finite separable residue extension of the retained field. They already lie in its residue by the density observation. Multivariate Hensel there recovers the actual $z,\Theta$, and hence $S$ and the entire coefficient point. The two retained scalars therefore suffice at arbitrary finite fine precision.

If $\partial a_i=0$, then $\iota(a_i)=\bar z^{p^{e-i}}$ is a $p$th power in $Ew$. The coefficient-curve lemma gives $a_i=a_{i+1}^p$ in $C'$. Repeat. After at most $e$ extractions either a preceding chart applies or $a=\alpha^{p^e}$ for a coarse unit $\alpha\in C'$ with $\iota(\alpha)=\bar z$.

## The prepared contact

Write $h=z-\alpha$, of positive coarse value, and $n=m p^e$. The case $h=0$ has already been handled or is a pole. Formula (2) now has the exact form
$$
 F(P,\alpha+h)=h^n\bigl(u+vh+h^2 R_2(P,h)\bigr),\qquad
 u=\alpha^j E_0(P,\alpha^p),\quad
 v=j\alpha^{j-1}E_0(P,\alpha^p).
$$
Here $R_2\in C'(h)$ is regular at $h=0$ with unit denominator there, and both $u,v$ are nonzero coarse units. The coefficient of $h$ comes entirely from $(\alpha+h)^j$ because $(\alpha+h)^p=\alpha^p+h^p$. The calculation also applies to negative $j$ since $\alpha$ is a unit. For $m<0$ the signed contact order is $n\le-p$.

The [prepared-contact descent theorem](PREPARED_CONTACT_DESCENT.md) applies with coefficient curve $C'$, scale $b$, coordinate $h$, and the same $c$. It covers positive and negative contact orders with these two nonzero coefficients. In the negative case the strict valuation comparison after the first root subtraction uses
$$
 (1-1/p)w(b)+\bigl(1+n(1-1/p)\bigr)w(h)<0,
$$
since $n\le-p$, $w(b)<0$ and $w(h)>0$. The theorem transfers the point with the generators of $C'$ retained in its diagram. Reconstruct $z=\alpha+h$ and the original coefficient generators. Any recovery chart using at most two scalars invokes the project's [two-scalar and lower-curve reduction](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md). Finite-diagram transfer extends to the fine henselization by embedding the generated field over $K$ into a henselian elementary extension of $K$ and extending that embedding.

A recoverable integral correction can also be included. If an added term $r$ belongs to $K(C,z)^{h_v}$ at the witness and $w(r)\ge0$, choose a finite Laurent polynomial $c_0\in k$ matching its coarse residue up through $t^0$, so $v(r-c_0)>0$. The unique positive fine root of $\wp(\epsilon)=r-c_0$ lies in the same henselization. Replace $y$ by $y-\epsilon$ and use $c+c_0$ in (1). Once the coefficient point and $z$ are recovered, so are $r,\epsilon$ and the original $y$. If a particular rational formula for $r$ or an extra equation is part of the original finite diagram, its denominators and equations are included.

## Examples with varying moduli

- In characteristic two, take $j=1$ and $L(W)=1+A(U)W+W^2$. This recovers the quintic $z+A(U)z^3+z^5$ for every nonzero rational $A$, with no degree bound. The cubic coefficient gives genuine variation for nonconstant $A$ by uniqueness of the genus-two map and comparison of its cubic coefficient under affine changes of $z$. The [direct critical-point translation](QUINTIC_CRITICAL_TRANSLATION.md) supplies a shorter proof for this example.
- At any prime $p$, let $j=1$ and take $L(W)=\prod_{a\in\{0,1,t,U\}}(W-a)^{-m}$ with any integer $m\ge2$ on the rational coefficient base. Over algebraically closed constants the four distinct pole locations have $z^p=0,1,t,U$. Each reduced pole order of the Artin–Schreier cover is $pm-1$. At a nonzero pole, subtracting a coboundary removes the order-$pm$ term and introduces at worst order $m<pm-1$. The order-$pm-1$ coefficient is nonzero because of the numerator $z$, while the other factors vary in powers of the local coordinate to the $p$th power. At zero the leading order already equals $pm-1$. There are no other poles. The different formula gives genus $(p-1)(2pm-1)>(p-1)^2$. Accordingly the degree-$p$ map to the line is unique up to a projective linear transformation: two distinct degree-$p$ subfields would generate the entire curve field by primality, and the Castelnuovo–Severi inequality would give genus at most $(p-1)^2$. The cross ratio of the four pole positions varies with $U$, even allowing the finite permutations. Thus this family varies in geometric moduli and has unbounded genus even at fixed $p$.

The theorem treats the indicated exponent class and a one-dimensional visible base. In particular it supplies no reduction for a general sum of two different exponent classes or for a coefficient base with an additional independent direction.

## Adding independent visible parameters in any ambient dimension

There is a direct higher-dimensional consequence. Write $H=K(P,z,y)^{h_v}$ for the field of a covered witness. Adjoin any finite list of coarse units $Q_1,\ldots,Q_d$ **whose residues are algebraically independent over $Hw$**, and any coordinates in $H(Q_1,\ldots,Q_d)^{h_v}$. Then finite K-tests on the entire tuple transfer too, including polynomial equations and valuation comparisons coupling the two groups of coordinates.

Indeed a finite list of rational expressions in Q over H has well-defined leading terms at their Gauss residues. For each nonzero polynomial in the list, scale by an H-element so its minimum coefficient value is zero. Such scaling is possible, and residue independence makes the resulting residue polynomial nonzero at the actual tuple. Approximate the actual residues in the t-adic topology by elements of $Hw$ to preserve their finitely many nonzero polynomial values up to the same t-adic orders. Lift these approximants to H. The specialized rational expressions have the same fine values, with nonzero denominators. Polynomial identities in independent variables over H are identities of rational functions and are preserved. Thus every finite diagram of $H(Q)$ specializes over H. Compactness embeds that field over H into an elementary extension of H, and henselianity extends the embedding over its fine henselization. The extra coordinates can therefore be specialized into H. The theorem above transfers the resulting finite K-diagram from H to K.

This also allows changes of coordinates that can be inverted in the indicated henselization. For example take coefficient $A=U_1+U_2U_3$ in the quintic, use A as the visible curve parameter, and suppose $\bar U_2,\bar U_3$ are independent over $K(A,z,y)^{h_v}w$. Apply the result to A and those two extra units, then recover $U_1=A-U_2U_3$. This consequence allows arbitrary ambient dimension, but its coefficient dependence reduces to one curve and the added residues must stay independent over the whole solved field. Two independent parameters affecting two separate coefficients need not admit such a presentation. [General visible-direction specialization](DECREASE_TRANSCENDENCE.md)
