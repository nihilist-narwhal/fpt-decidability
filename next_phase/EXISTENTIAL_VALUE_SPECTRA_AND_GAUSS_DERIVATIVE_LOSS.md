# Effective value spectra and unary Gauss derivative loss

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$ and $v(t)=1$. For nonzero $z$, let $\operatorname{ac}(z)\in\mathbb F_p^\times$ be its leading coefficient. Assume the standing embedded resolution with **strict simple normal crossings over $\mathbb F_p$**, as in the [existential truncation-spectrum theorem](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md). The statements below are for the standard Laurent field. The fixed data have finite descriptions over $k=\mathbb F_p(t)$.

**Theorem.** For any fixed existential polynomial system over $k$, the joint values and leading coefficients of any finite list of rational expressions at its permitted solutions have an effectively computable Presburger description. Split zero entries and poles into their specified finite cases. For each choice of nonzero leading coefficients, the result is an effective semilinear subset of the relevant integer lattice. The system may have any number of field witnesses, exact equations, inequations, domain constraints, and Presburger comparisons or leading-coefficient conditions on additional rational expressions. One may keep external integer variables and quantify over them in any Presburger order. In particular an outer value-group quantifier prefix over Boolean combinations of separately computed relations of this kind is effective.

This concerns the **image** that retains the indicated integer and finite-residue data. It does not eliminate field quantifiers uniformly with arbitrary Laurent coefficients retained as field variables. Evaluating a fixed rational function of retained field parameters at $T=t$ is different from fixing an unspecified infinite series coefficient.

## Compact charts and exact equations

Distribute Boolean field tests into finitely many cases before the existential projection. For each field variable use its integral chart, or write it as the reciprocal of a nonzero element of $tO$. Clear rational denominators, retaining their nonvanishing and recording their finite values and leading coefficients as extra coordinates. Polynomial coefficients in $k$ can likewise be cleared using their known denominators. Rational valuations are recovered by subtraction and leading coefficients by division. The nonzero requirement on a reciprocal chart is important for the compactness step below.

It suffices to consider a finite list of polynomials $F_i(T,X)\in\mathbb F_p[T,X_1,\ldots,X_n]$ evaluated at $T=t$ and $X\in O^n$. Fix a zero pattern $I$ and write $J$ for its complement. For $j\in J$ prescribe $(m_j,\lambda_j)\in\mathbb Z_{\ge0}\times\mathbb F_p^\times$. Deal with identically zero polynomials by substitution. The remaining field constraints reduce to Presburger and finite-residue conditions on the recorded coordinates. Quantify the extra value coordinates only after forming the following joint relation.

Exact realization of this data is equivalent to the assertion that for every positive integer $N$ some $X\in O^n$ satisfies
\[
 v(F_i(t,X))\ge N\quad(i\in I),\qquad
 v(F_j(t,X))=m_j,\quad \operatorname{ac}(F_j(t,X))=\lambda_j\quad(j\in J).
\]
For fixed finite $(m_j,\lambda_j)$ the latter constraints are clopen, since each is a single residue class modulo $t^{m_j+1}$ in the value of $F_j$. The full witness sets are closed, nested in $N$, and contained in a fixed compact box. Nonemptiness at every $N$ therefore gives a common witness and exact zeros. This also protects all denominators from converging to zero when the original field variables were unbounded. The order of quantifiers here is essential: a finite value for each protected denominator is fixed across all $N$.

## One resolution for all precisions and all output values

At fixed $N$ all displayed conditions are open as well as closed. Any solution can be perturbed inside its box so that every nonidentically zero $F_i(t,X)$ is nonzero. A nonzero polynomial over an infinite field cannot vanish on an open box, and substituting the transcendental series $t$ for $T$ preserves every nonzero polynomial in $\mathbb F_p[T,X]$. Thus at finite precision it suffices to consider sections with generic point off the divisor of $T\prod_i F_i$.

Choose a proper embedded strict log resolution of this divisor on affine $(n+1)$-space over $\mathbb F_p$, isomorphic off the divisor. Each such section lifts by properness and has an $\mathbb F_p$-rational center on the resolved fiber $T=0$. There are finitely many rational centers. At one of them $T$ and the pullbacks of all the $F_i$ are units times monomials in local strict normal-crossing parameters. A lifted section with $T=t$ must encounter exactly one component of the divisor of $T$, of multiplicity one, since all encountered component orders are positive and $v(t)=1$. All other centers can be omitted. At a permissible center, $T$ itself replaces the single vertical parameter in an étale coordinate system. Write $Z_1,\ldots,Z_h$ for the encountered horizontal divisor parameters. Locally
\[
 F_i=u_i\,T^{b_i}\prod_{j=1}^h Z_j^{e_{ij}},
\]
where $u_i$ is a unit with known nonzero value $\bar u_i$ at the rational center. These formulas include the change from the old vertical parameter to $T$.

Any orders $s_j\in\mathbb Z_{>0}$ and leading residues $\theta_j\in\mathbb F_p^\times$ for the horizontal parameters occur. Assign $T=t$, $Z_j=\theta_j t^{s_j}$, and zero to the remaining centered étale coordinates. Henselian lifting at the rational point gives an $O$-section on the chart with precisely these data. Conversely every section in the generic complement has some such data. For the pulled-back polynomials the valuations and leading coefficients are therefore exactly
\[
 b_i+\sum_j e_{ij}s_j,\qquad \bar u_i\prod_j\theta_j^{e_{ij}}.
\]
This computation does not assert that exact upper or lower points lying on a divisor lift through this chart. Only the finite-precision test uses generic points in its complement.

Enumerate the finite center and leading-residue choices and quantify the $s_j$ in Presburger arithmetic. The resulting single formula describes the full relation in $(N,m_j,\lambda_j)$, including simultaneous outputs rather than separate projections. Eliminate the universal positive integer $N$ from the compactness test and the additional integer variables introduced during chart reduction. Presburger quantifier elimination and the equivalence with effective semilinear descriptions finish the computation. When values range over all $\mathbb Z$, one can equivalently split their coordinate signs and use semilinear sets in $\mathbb N^r$.

The effectiveness requirement is the one in the [resolution calculation for depth spectra](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md). Over the computable finite ground field the finite resolution and its local data may be searched for under the existence hypothesis, checking proper blowup presentations, the isomorphism off the divisor, the finite-type affine charts, the étale Jacobian tests and the unit-times-monomial identities at the finitely many rational centers. None of these searches takes a potentially undecidable Laurent-field sentence as an oracle.

## Entire spectra for derivative loss

Let $f(X)=\sum_{j=0}^{D}b_jX^j$ vary in a fixed degree format. At a disk center $c$ put
\[
 a_i=\sum_{j=i}^D {j\choose i}b_jc^{j-i},\qquad
 f(c+Z)-f(c)=\sum_{i=1}^D a_i Z^i .
\]
These are Hasse coefficients, including in small characteristic. For the disk $v(X-c)\ge\gamma$ and a nonconstant polynomial, put
\[
 \mu=\min_{i\ge1,\ a_i\ne0}\big(v(a_i)+i\gamma\big),\qquad
 \nu=\min_{i\ge1,\ p\nmid i,\ a_i\ne0}\big(v(a_i)+i\gamma\big).
\]
Then $\nu-\gamma$ is the Gauss valuation of $f'$ on the disk. The **Gauss derivative loss** is $\delta=\nu-\mu\ge0$. An empty second minimum means the derivative vanishes identically and $\delta=\infty$. If the whole polynomial is constant, both minima are empty and the difference is undefined; report that case separately. For a nonzero derivative one can also record the loss at a particular point $x$ in the disk,
\[
 \delta_x=v(f'(x))+\gamma-\mu .
\]
It is at least the Gauss loss, with infinity if $f'(x)=0$. This distinction matters if cancellation occurs in a residue phase. On the nearest-root phases of the [unary image calculation](TAME_PHASES_AND_UNBOUNDED_CENTERS.md), attainment of the derivative Gauss value makes the two agree.

Suppose the admissible coefficients, centers and optional evaluation points are specified by one existential field predicate with fixed coefficients in $k$. Allow any prescribed Presburger restrictions on $\gamma$ and observed values, and finite leading-residue conditions; for a shell or a phase include $v(x-c)=\gamma$ and, where required, $\operatorname{ac}(x-c)=\lambda$. A finite supplied center list can enter through its field coordinates and suitable comparisons. A property defined using further alternating field quantifiers requires its own reduction before use here.

Record each finite $v(a_i)$ jointly, and $v(f'(x))$ when needed. The theorem applies to these polynomial observations. On the finite cases specifying which indices attain the minima, $\delta$ and $\delta_x$ are affine expressions in those values and $\gamma$. Consequently the algorithm computes the **whole joint spectrum** in $(\gamma,\delta)$ or $(\gamma,\delta,\delta_x)$, with occurrence of infinity and the constant case tracked separately. The degree, number of parameters and radii need no universal bound over all inputs; the algorithm takes one finite format at a time.

Projection and integer optimization on this Presburger set decide whether the finite losses are empty, bounded or unbounded. In the bounded nonempty case their exact supremum is their maximum and is computable. Unbounded finite losses and an actual infinite loss can be distinguished. One can keep any further observed integer coordinates as labels and compute which labels allow each of these outcomes, or the graph of the bounded maximum, by further Presburger quantifiers. These conclusions apply over every admitted radius simultaneously.

For example take $f(X)=X^p+bX$ with $b\in O\setminus\{0\}$ and $\gamma\ge0$. It is additive, and at every center
\[
 \delta=\max\{0,v(b)-(p-1)\gamma\}.
\]
For prescribed $n=v(b)$ the maximal loss is $n$. Projecting over all such coefficients gives unbounded finite losses, yet no admitted derivative is identically zero. Adding $b=0$ creates an actual infinite loss. The example also shows why retaining parameter **valuations** and fixing the original coefficient series are different requests. The theorem computes spectra after existentially varying any allowed field parameters; a prescribed tuple from $k$ can instead be substituted as input. It does not give one uniform field-parameter description of every section for arbitrary series supplied by value/leading data or digit oracles.
