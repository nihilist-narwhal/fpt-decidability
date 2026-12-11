# One reciprocal between independent additive images of deep principal units

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, with $t$ named. Given a polynomial circuit over $O/aO$ at any nonzero precision $a\in tO$, its consistency reduces to
\[
                 A(C)\,B(X)=1,\qquad C\in O^m,\quad X\in O^n .
\]
The two tuples are independent. Each scalar map is a constant plus an $O$-linear combination of individual $Q$th powers of its own input variables, for a single $p$-power $Q$ computed from circuit size. In particular each input variable occurs only once after collecting that sum. Both images lie in $1+(a^p)^QO$ before the equality is imposed. The coefficients are explicit polynomials in $t,a$ and the visible integral coefficient parameters. Exactly one scalar inversion supplies the interaction. The prior single-product construction allows a varying product output and additive side conditions relating the two factors. [Earlier one-product encoding](ONE_PRODUCT_UNIVERSALITY.md) · [Fixed polynomial gate encoding](FIXED_POLYNOMIAL_GATE.md)

## Circuit rows visible in a geometric series

Use integral wires, affine instructions, and product instructions $x_i x_j=z$. Set $\tau=a^p$. For each right input wire needed in a multiplication, introduce a **fresh formal variable** $T_j$, distinct from every original wire. Replace the product instruction by
\[
                T_j-x_j^p=0,\qquad x_i^p T_j-z^p=0
                         \pmod{\tau O}.
\]
Raise each old affine instruction to the $p$th power and test it at $\tau O$. These rows are equivalent to the original ones at $aO$. Forward, take $T_j=x_j^p$. Conversely $x_i^pT_j$ can be replaced by $x_i^p x_j^p$ modulo $\tau O$ by integrality, and a $p$th power lies in $a^pO$ exactly when its base lies in $aO$. This also treats $x_i=x_j$ and repeated occurrences of a wire: $T_j$ remains a different formal variable in the polynomial expansion. Final equalities and targets are affine instructions.

Write all variables as $X_1,\ldots,X_n$ and the new rows as $F_i(X)=\sum_\alpha f_{i\alpha}X^\alpha$, collecting equal monomials. For each nonconstant monomial with nonzero coefficient its degree $d_\alpha=|\alpha|$ is at most $D=p+1$, and its multinomial coefficient $\kappa_\alpha=\binom{|\alpha|}{\alpha}$ is nonzero in $\mathbb F_p$. Indeed the possibilities are single-variable first or $p$th powers or exponents $p,1$ in two distinct variables, whose coefficient is $p+1$. Unused possible slots may be retained uniformly if a coefficient specializes to zero.

Take weights $e_s=(D+1)^{s-1}$ and let $j(\alpha)=\sum_s e_s\alpha_s$. The tags are distinct for all $|\alpha|\le D$, including $\alpha=0$. Choose $Q=p^h$ larger than $D\sum_s e_s$ plus the number of tested rows. Thus all the tags through degree $D$ lie below $Q$ and there is space for one unused tag $J_i$ per row above all of them. Define
\[
          S(X)=\sum_s t^{e_s}X_s^Q,\qquad B(X)=1-\tau^Q S(X).
\]
For any integral $X$, $B(X)$ and its inverse lie in $1+\tau^Q O$. The finite expansion
\[
          B(X)^{-1}=\sum_{k=0}^{D}\tau^{Qk}S(X)^k
                        \pmod{\tau^{Q(D+1)}O}
\]
holds because the denominator is a unit. Write $B(X)^{-1}=\sum_{j<Q}t^j b_j^Q$. Distinct tags in the displayed finite sum and independence of $1,\ldots,t^{Q-1}$ over $K^Q$ give
\[
          b_{j(\alpha)}\equiv \tau^{d_\alpha}\kappa_\alpha X^\alpha
                                   \pmod{\tau^{D+1}O}.
\]
In fact an error in $\tau^{Q(D+1)}O$ has every coordinate in $\tau^{D+1}O$: divide it by the $Q$th power $(\tau^{D+1})^Q$ and unpack an integral element. Thus the unit part of the parameter $a$ can be arbitrary. Each $b_{J_i}\in\tau^{D+1}O$. Also $b_0\in1+\tau O$ and every $b_j$ for $j>0$ is in $\tau O$.

## Two independent maps, without side restrictions

Define the first scalar map as $A=\sum_{j<Q} t^j b_j^Q$ with the following expressions for its slots. Every variable introduced in this paragraph ranges freely over $O$ and is independent of $X$.

* At a nonconstant data tag set $b_{j(\alpha)}=\tau^{d_\alpha}\kappa_\alpha C_\alpha$, with one variable for each required monomial.
* In the spare tag of row $i$ set
  \[
           b_{J_i}=\tau^D\left(f_{i0}+\sum_{\alpha\ne0}f_{i\alpha} C_\alpha\right)
                      +\tau^{D+1}E_i .
  \]
  There is a separate free slack $E_i$ for each spare tag.
* Put $b_0=1+\tau E_0'$ and set every other unused positive tag to $\tau E_j'$ with independent variables.

Every slot is affine-linear in these variables. Raising the slots to $Q$th powers and collecting gives the claimed one affine $Q$-power map. Its image is contained in $1+\tau^QO$.

If $AB=1$, the true reciprocal digits at the data tags give $C_\alpha\equiv X^\alpha\bmod\tau O$ since $d_\alpha\le D$ and $\kappa_\alpha$ is a unit. The true spare digits are multiples of $\tau^{D+1}$, so each affine combination in parentheses vanishes modulo $\tau$. This recovers $F_i(X)\in\tau O$ for all $i$.

Conversely take any $X$ satisfying these congruences. Read its actual reciprocal digits and choose the $C_\alpha$ by division at the data tags. These are integral and have the required residues. At every spare tag the actual digit and the $\tau^D$ term both lie in $\tau^{D+1}O$, so an integral $E_i$ realizes the actual digit exactly. All other digits have the allowed form. This gives exact equality $AB=1$. In particular the spare slacks permit exact reconstruction in the presence of the high-degree geometric-series remainder. If only $AB\equiv1\bmod\tau^{Q(D+1)}O$ is requested, the same implication to the old congruences still holds and the spare slacks may be set to zero.

## Decision consequences and scope

The construction works for arbitrary many circuit gates at arbitrary finite precision and does not use resolution. A family of all-depth universal–existential truncated-ring tests can first be reduced to scalar integral polynomial surjectivity. For an integral polynomial $g$, exact coverage of $O$ is equivalent to solvability of $g(W)\equiv c\bmod aO$ at every $c\in O$ and every nonzero $a\in tO$, by compactness. Compile the latter computation into the two maps above. This gives one uniform incidence question with universal visible inputs and two independent existential tuples. Conversely that question is a named-field two-block sentence. Under the standing field-to-truncation reduction it therefore carries the full two-block decision difficulty. [Scalar surjectivity reduction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md) · [Field-to-truncation equivalence](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md)

An effective existential omission formula for this incidence family with the parameters still free would also certify emptiness of compact exact polynomial charts by guessing a failed precision. Under the standing guarded projective replacement this yields complements for arbitrary existential field predicates. The reciprocal construction simulates the circuit at its specified finite precision; it does not give a single-precision equivalence for arbitrary exact equations in the original wires.
