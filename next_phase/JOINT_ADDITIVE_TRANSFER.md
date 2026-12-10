# Joint transfer for finite systems of additive polynomial equations

Research note, 10 December 2026. Let $K\subset E$ be valued fields of characteristic $p$ with final residue field $\mathbb F_p$ and value groups that are $\mathbb Z$-groups sharing the least positive value $v(t)=1$. Assume $K\equiv(\mathbb F_p((t)),t)$ as a valued field. No elementarity of the inclusion, extremality of $E$, or cofinality of $vK$ in $vE$ is assumed.

**Theorem.** Fix a finite system on a product of closed balls with centers and scales in $K$. Each row is a constant plus an additive polynomial, i.e. a sum of terms $a_{ijk}X_j^{p^k}$ with $a_{ijk}\in K$ and standard $k\ge0$. If one upper tuple solves the system, one lower tuple solves it. The number of rows and variables, the individual Frobenius heights, and the valuations of the coefficients are unrestricted. Different rows can instead have prescribed lower-field precision requirements. The same is true if elementarity of the lower field is replaced by lower extremality, the singleton $p$-basis $t$, and the explicit first-order separation scheme below.

## What a scalar projection can certify

Let $R_N=\mathbb F_p[t]/(t^N)$, $N\ge1$. For every $\mathbb F_p$-linear subspace $S\subset R_N^m$ and every $h\notin S$, some row $u\in R_N^m$ satisfies $u\cdot h\notin u\cdot S$.

Indeed choose an $\mathbb F_p$-linear functional $L$ vanishing on $S$ with $L(h)\ne0$. The pairing $(b,x)\mapsto[t^{N-1}]bx$ on $R_N$ is perfect: the monomials $t^j$ and $t^{N-1-j}$ form dual bases. Coordinate by coordinate, $L(x)=[t^{N-1}](u\cdot x)$ for some single row $u$. Equality of the projected values would contradict the functional. We need only separation of the projected target; the scalar image generally has many nonzero elements.

Write $P(X)=AX^{[p]}+BX$ for $m$ outputs, where $X^{[p]}$ means taking the $p$th power of each coordinate, and allow arbitrary field coefficients in both matrices. For fixed $m,n$ the following implication is one first-order sentence after universally quantifying $A,B,h$:
$$
 \left(\forall u\in\mathcal O^m\ \exists x\in\mathcal O^n:\ u\cdot P(x)=u\cdot h\right)
 \quad\Longrightarrow\quad \exists x\in\mathcal O^n:\ P(x)=h.
$$

To prove it in the standard Laurent field, suppose $h\notin P(\mathcal O^n)$. Scale all coefficients and the target by the same nonzero scalar to make them integral. The image of the integral box is compact, so already in some $R_N^m$ the target misses the reduced image. This image is an $\mathbb F_p$-linear subspace. Lift a separating row to $\mathcal O^m$. It excludes even scalar equality modulo $t^N$, hence excludes exact equality for the original unscaled projection. This proves the scheme in the standard field and therefore in every elementary equivalent lower field, uniformly in all coefficient parameters. Neither the integer $N$ nor a top-coefficient functional occurs in the sentence.

This is a recursively enumerable list of true sentences, indexed only by the two matrix sizes at height one. It can be added explicitly when working with a proposed weaker axiom system. We have not derived it from (A1)+(A2) alone. Adding the scheme establishes the additive block of the transfer argument and does not establish completeness of an augmented theory.

## Why the scalar result now gives a joint solution

Normalize the input balls to integral coordinates. Suppose $P(y)=h$ for $y\in\mathcal O_E^n$. For every lower $u\in\mathcal O_K^m$, the projected equation is a single polynomial of the form $\sum_i(a_i X_i^p+b_iX_i)=u\cdot h$ with a solution upstairs. [Scalar box reflection](ADDITIVE_BOX_TRANSFER_AT_NONSTANDARD_SCALES.md) gives a lower integral solution for this projection. The solution may depend on $u$. The first-order implication supplies one lower tuple solving every row together. No order of coordinate corrections or explicit enumeration of projection rows is needed in this proof.

For arbitrary Frobenius heights, after normalizing the box introduce integral variables $Y_{j,k}$ for the successive powers of each used input, starting with $Y_{j,0}=X_j$. Append the equations
$$ Y_{j,k}^p-Y_{j,k+1}=0. $$
Every original row is now linear in the expanded tuple. Exact chain equations force the intended powers in both fields, and every power of an integral element is integral. This reduces any finite mixed-height system to the single scheme at height one. To require the $i$th error to lie in $c_i\mathcal O$ for $c_i\in K^\times$, use one fresh integral variable and the linear slack term $c_iW_i$. Other rows and all power chains remain exact. Translating and scaling the original coordinates is valid by additivity, with the output translation absorbed into $h$.

There is also equality of the best *joint* approximation value $\min_i v(h_i-P_i(x))$ on the two boxes. A best value exists downstairs: in the standard model this follows from compactness, and attainment is a first-order scheme. Under lower extremality alone apply it to $\sum_{i=0}^{m-1} t^i(h_i-P_i(x))^Q$ for a $p$th power exponent $Q=p^e\ge m$. Its valuation is the minimum of the $Qv(h_i-P_i(x))+i$, so maximizing it maximizes the unweighted minimum first (the value groups have least positive element $1$). If the lower maximum $r$ is finite, any strict upper improvement gives a solution to all lower-scale congruences of depth $r+1$. Choose $c\in K$ of value $r+1$ and apply the simultaneous precision result. The resulting lower improvement contradicts maximality.

## Two limits of simpler projection rules

**The coefficients of the row matter at full precision.** In $R_{M+1}$ take $p\nmid M$, $M\ge1$, $d\in R_{M+1}$, the map $(X,Y)\mapsto(X^p+dY,Y)$, and $h=(t^M,0)$. A joint solution would require $Y=0$ and $X^p=t^M$, which is impossible. A projection $(a,b)$ with $a$ a nonunit sends the target to zero, already in the image. Otherwise normalize to $(1,\beta)$. The projected equation is $X^p+(d+\beta)Y=t^M$. Every nonzero principal ideal contains $t^M$, so $\beta=-d$ is the unique separating normalized slope. With $d=t^M$ the last digit changes a successful scalar test into the unique obstruction. A fixed list of residue-field directions misses it.

**One mixed product defeats the implication for arbitrary polynomial images.** Over $\mathbb F_p[[t]]$ the map $(X,Y)\mapsto (X,XY-1)$ misses $(0,0)$ even modulo $t$. Yet every integral scalar projection of this target has an exact integral preimage. For a row $(a,b)$ with $b=0$ take $X=0$. If $b\ne0$ and $v(a)\le v(b)$, take $X=b/a$, $Y=0$. If $v(a)>v(b)$, take $X=1$, $Y=1-a/b$. Thus the separation implication itself breaks already in degree two. The joint system here is easy to decide by substitution. The example isolates the specific proof step lost when the output image is nonlinear.

## Why elementarity is used at a nonstandard depth

For clarity, finite-ring duality does not assert separation of every *external* additive subgroup of a nonstandard quotient. For instance take a countable nonstandard elementary Laurent model, $s\in K$ of positive infinite valuation, and $R=\mathcal O_K/s\mathcal O_K$. This countably infinite $\mathbb F_p$-space has an element $z=s/t\bmod s$ killed by every nonunit. Choose linear functionals $\lambda,\mu:R\to\mathbb F_p$ both taking value one on $z$, with $\mu$ outside the countable set $R\lambda$ (multipliers act by precomposition). There are continuum many choices. Also $\lambda\notin R\mu$, since a multiplier expressing $\lambda$ would have to be a unit by its value on $z$.

The hyperplane $S=\ker[(x,y)\mapsto\lambda(x)+\mu(y)]$ misses $(z,0)$. If a row $\pi=(u,v)$ separated them, $\ker\pi$ would be contained in $S$: otherwise $S+\ker\pi=R^2$. The defining functional would factor through $\pi$, implying that $\lambda$ and $\mu$ are multiples of a common functional by $u,v$ (extend the functional on the image to $R$ as an $\mathbb F_p$-space). The two coefficients are comparable by divisibility in this valuation-ring quotient. This would make one functional a multiple of the other. This external subgroup therefore has no separating row. The first-order argument above is specifically for the definable polynomial images in the scheme; the example does not show independence of that scheme from the proposed lower axioms.

[Finite verification script](../lab/check_joint_additive_separation.py). Running it with Python checks every subspace and target in $R_2^2$ for $p=2,3$ (18,244 comparisons total) and the unique separating direction at three sample precisions. The nonstandard and all-height conclusions use the proofs above.
