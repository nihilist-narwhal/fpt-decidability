# One wild rational value on a rational projective source

Fix a prime $p$, let $k=\mathbb F_p(t)$, $K=\mathbb F_p((t))$ and $O=\mathbb F_p[[t]]$. Assume the project's resolution input. The entire universal–existential decision problem for $K$ with named $t$ reduces effectively to the following coverage question.

Given **one projective morphism from an integral rational projective $k$-variety to $\mathbb P^1_k$**, does its image on $K$-points equal $\mathbb P^1(K)$? The source can be taken regular. At every $K$-rational source point away from the value zero the morphism is smooth. At each $K$-point above zero a local parameter for the target pulls back to the $p$th power of one smooth source parameter times a unit. Both the target and this wild multiplicity are fixed independently of the input. The qualification about *rational points* matters. Geometric smoothness away from a finite set of target values admits a different reduction, with different source geometry. [Geometric version](COVERAGE_OVER_ONE_PROJECTIVE_LINE.md)

## Pack the horizontal test

Use the [single polynomial reduction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md) to express the original question as $g(O^n)=O$, for one polynomial over $k$ with integral coefficients. On a larger cube let $G$ have $p-1$ outputs. Its first output is $g$ and the other $p-2$ are independent coordinates. For $p=2$ there are no extra coordinates. Thus $G$ covers $O^{p-1}$ exactly when the original sentence holds. For a vector $a$ in that cube write
$$
 U(a)=1+\sum_{i=1}^{p-1} t^i a_i^p .
$$
This is always a unit. Every $y\in K$ has a unique expansion $\sum_{i=0}^{p-1}t^i y_i^p$. Its valuation is the minimum of the distinct possible values $i+p v(y_i)$.

## Use one source coordinate for all valuation classes

Let $P(z)=z^p-z$. Index $c\in\mathbb F_p$ by the integer $j(c)\in\{0,\ldots,p-1\}$ representing it. Choose a power $Q$ of $p$ with $Q\ge p+1$. Put
$$
 D(z)=\sum_{c\in\mathbb F_p}t^{j(c)}(1-(z-c)^{p-1})^Q .
$$
On the ball $z\in c+tO$, the polynomial $P$ maps bijectively onto $tO$ by Hensel, with derivative $-1$. For $z\ne c$ write $k_z=v(P(z))=v(z-c)\ge1$. Frobenius and the residue indicator at $c$ give
$$
 v(D(z)-t^{j(c)})\ge Q k_z .
$$
Define a single polynomial over $k$, integer-valued on the indicated cube, by
$$
 S(z,w,b)=t^{-p}P(z)^p\big[D(z)U(G(w))+t^p P(z)b\big],
 \qquad z,b\in O,\quad w\in O^{\dim(w)} .
$$
For $z\ne c$ the bracket has value exactly $j(c)$ since $p+k_z>j(c)$. Hence $v(S)=p(k_z-1)+j(c)$. The zeros have precisely $z\in\mathbb F_p$.

Suppose $G$ covers its cube. To attain $s\ne0$ in $O$, choose $c$ with $j(c)\equiv v(s)\pmod p$, and decompose $t^{p-j(c)}s$. Its value is a positive multiple of $p$, so its zeroth $p$-basis coordinate $h$ attains the minimum and lies in $tO\setminus\{0\}$. Dividing the other $p$-basis coordinates by $h$ gives an integral tuple $a$ and
$$
                    t^{p-j(c)}s=h^p U(a).
$$
Choose $G(w)=a$ and the unique $z\in c+tO$ with $P(z)=h$. Take
$$
            b=\frac{(t^{j(c)}-D(z))U(a)}{t^p h}\in O .
$$
Integrality follows from $Q k_z\ge p+k_z$. Then $S=s$, and $S=0$ is attained at $z=0$.

## Cover the projective line and preserve an omitted direction

With one more integral coordinate $d$, use the everywhere-defined projective pair
$$
                 R=[S:1-Sd] .
$$
We use the ratio of the first coordinate to the second. If $S$ covers $O$, taking $d=0$ covers all integral targets. For a nonintegral target $y$ or $y=\infty$, take $S=1$ and $d=1-1/y$, with $1/\infty=0$.

Conversely, if $a\in O^{p-1}$ is omitted by $G$, the targets $y_m=t^{pm} U(a)$ are missed for all sufficiently large $m$. Otherwise take preimages for an unbounded sequence of $m$. The relation $S=y_m/(1+y_m d)$ gives $v(S)=pm$ and $S/t^{pm}\to U(a)$. The valuation equation forces $c=0$ and $k_z=m+1$. Passing to a subsequence by compactness gives $w\to w_*$ and $P(z)/t^{m+1}\to h_*$ for a unit $h_*$. The bracket tends to $U(G(w_*))$. Consequently
$$
                      U(a)=h_*^p U(G(w_*)).
$$
Uniqueness of the $p$-basis expansion first gives $h_*=1$, then $G(w_*)=a$, a contradiction. In particular just asking whether the image contains a neighborhood of zero on these particular maps has the same two-block decision difficulty.

## A single integral projective source

Replace every integral coordinate separately by the rational function
$$
                    \rho(s)=s/(s^2-t)
$$
on $\mathbb P^1$. It has no pole at a $K$-point. Its image is $O$. For finite $s$ integrality follows from the unequal valuations of the denominator terms. Conversely, given $0\ne u\in O$, lift a root $h$ of $h^2-h=tu^2$ by Hensel and put $s=h/u$. Then $s^2-t=h/u^2\ne0$ and $\rho(s)=u$. At infinity $\rho=0$. Its derivative $-(s^2+t)/(s^2-t)^2$ is nonzero at every finite $K$-point, and in the chart at infinity its derivative at zero is one. These statements also apply at $p=2$.

Take the graph closure of the resulting rational map from a product of projective lines to $\mathbb P^1$. On the open where all the $\rho$ are finite the projective pair has no simultaneous zero. The graph is isomorphic there to that smooth open. Every $K$-point of the closure lies over the open, since its product coordinates are rational. Resolution relative to the open, when desired, preserves that assertion and all rational images. The closure and its resolution are integral and birational to the product, so they are rational. Graph closure is effective by saturation. A relative resolution may be found under the project hypothesis by the resolution search used in the [proper replacement](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md).

When $S\ne0$, the target coordinate $1/R=1/S-d$ has derivative $-1$ in $d$, including at $R=\infty$. When $S=0$, the factor $D(z)U(G(w))+t^p P(z)b$ is a unit in the local ring of the source point because its value there is nonzero in $K$. The denominator $1-Sd$ is also invertible. Since $P$ has simple roots and the coordinate substitutions are étale at rational points, $P(z)$ is a smooth local parameter. This proves the multiplicity assertion. It is local over the field $K$, where $t$ is invertible.

Conversely, projective surjectivity on rational points is expressible by a universal target block and an existential source block. This gives the claimed decision equivalence. It neither supplies an algorithm for these maps nor entails undecidability. For full quantifier elimination by the project's proposed route, certificates would still have to retain the free parameters in the input.
