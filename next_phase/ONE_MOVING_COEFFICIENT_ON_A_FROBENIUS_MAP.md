# A fixed isometry whose affine sections encode arbitrary polynomial systems

Let $O=\mathbb F_p[[t]]$. A linear constraint over $R=O^Q$, for $Q$ a specified power of $p$, means an ordinary affine equation on the $Q$ coordinates of an integral series in the basis $1,t,\ldots,t^{Q-1}$ over $R$. The coefficients may be parameters. A nonempty simultaneous solution set of such equations in $O$ is an affine $R$-submodule. The exponent $Q$ may increase with the input format.

**Theorem.** There is a single explicitly defined bijective isometry $F:O\to O$ and a single compact additive subgroup $D\subset O$, both depending only on $p$, for which the following problem represents arbitrary integral polynomial feasibility with free coefficients: does $F(D)$ meet a set specified by ordinary affine equations over $O^Q$? All input-specific equations can be imposed on the output alone. The reduction does not use resolution.

The map uses the fixed projection $P(x)$ onto the zero slot over $K^p$. Thus if $x=\sum_{i<p}t^i x_i^p$ then $P(x)=x_0^p$. Put
$$
 F(x)=x+t^2\bigl(x^p+P(x)x\bigr).
$$
The map $P$ is additive and $v(P(x))\ge v(x)$ by distinct slot valuations. On $O$, both terms inside parentheses are 1-Lipschitz. Consequently $F$ preserves distances exactly. For each target $y\in O$ the iteration $x\mapsto y-(F(x)-x)$ is a strict contraction with Lipschitz constant at most $|t|^2$. Completeness gives a unique preimage.

Choose once and for all a $p$-power $q_0>p+2$ and set $D=O^{q_0}+tO^{q_0}$. Write $x=A+tB$ with $A,B\in O^{q_0}$. Then $P(x)=A$ and
$$
 F(x)= A+tB+t^2(A^p+A^2)+t^3AB+t^{p+2}B^p.
$$
The five indices are distinct and below $q_0$. Thus the output separately contains $A,B,AB,B^p$, with their coefficients available to ordinary linear equations over every finer $R=O^Q$, $q_0\mid Q$. The target equations do not inspect index 2. In characteristic two it vanishes.

## Why those four coordinates suffice

Start with any finite polynomial system over $O$. The [one-product encoding](ONE_PRODUCT_UNIVERSALITY.md) writes it as affine equations, $p$th-power operations, and one ordinary product $hb=c$. Explicitly, number the original product instructions, pack all left operands into the single scalar $h$ using distinct uniformizer weights and a common Frobenius power, pack the right operands into $b$, and compare $hb$ to the packed products. Distinct pairs have distinct weight slots. Any power used in packing can be implemented by a chain of $p$th powers. New integral witnesses handle a requested congruence by a linear slack term with its named scale. This also permits exact precision.

Choose a list $u_1,\ldots,u_s$ of every wire, including $b,c$, any inputs and any auxiliaries. The scalar $h$ may occur in this list, in which case impose equality with its named copy. The resulting constraints are affine in $h$, the wires, their $p$th powers and $h$ times individual wires. The numbers of wires and operations depend only on the input format. Apply the Frobenius isomorphism $O\longrightarrow R$ to this entire system, taking each coefficient to its $Q$th power and $t$ to $t^Q$. This gives the same graph over $R$, with the same number of wires.

Here is the choice of $Q$. Write $\tau=t^{q_0}$, choose $M>s+1$, distinct $i_j\in[M,2M)$ for the wires, and a $p$-power $J>2pM$. Set $Q=q_0J$. In the output slots for $A$ and $B$ impose
$$
 A=h\in R,\qquad B=\sum_j \tau^{i_j}u_j,\qquad u_j\in R .
$$
These are coordinate restrictions, since $1,\tau,\ldots,\tau^{J-1}$ form an integral basis over $R$ for $O^{q_0}$. Read $h u_j$ from position $i_j$ in $AB$ and $u_j^p$ from position $pi_j$ in $B^p$. There is no overlap within either list and the two blocks occupy different outer slots. Impose the circuit equations on these coordinates. These are ordinary affine equations in the output coordinates. Every solution of the circuit yields the stated output, and conversely the output recovers every wire and every required operation. This proves the theorem.

Equivalently one can use the fixed polynomial parametrization $A=X^{q_0}, B=Y^{q_0}$ of the displayed image, with two unrestricted integral inputs. In this presentation the polynomial and both input domains are independent of the system being represented. The changing target module carries the circuit instructions. This result does not address intersections with ordinary balls alone.

## Parameters can enter only through a translation

Before the one-product compilation, promote every integral coefficient parameter, including a variable precision scale, to a circuit input wire constrained to equal the supplied value. Perform its multiplications in the circuit. The affine equations for wiring now have coefficients independent of the parameter values. Only their right hand sides vary, including the equations that read a specified coefficient from its wire. The integral coordinates of an output consequently satisfy a system $Cz=b(c)$ with a fixed matrix $C$ over $H=K^Q$. Its domain is $R^Q$. If this linear system has no integral solution, that branch is decided by ordinary linear algebra. Otherwise Smith reduction gives a particular solution $z_0(c)$ and the fixed direction module $L=\ker C\cap R^Q$. This kernel is a direct summand: the quotient embeds in an $H$-vector space and is finitely generated and torsion-free over the DVR $R$. Identify $R^Q$ with $O$ via the $t$-basis. For each input formula the remaining question is membership of $z_0(c)$ in the single compact set $F(D)+L$. The choice of $L$ depends on the formula, and constructing the appropriate $L$ is effective.

Even open neighborhoods suffice for the omission implication. The target $z_0(c)+L$ is disjoint from $F(D)$ exactly when $z_0(c)+L+aO$ is disjoint for some nonzero $a\in R$ of positive valuation. Indeed $F(D)+L$ is compact, so a point outside it has positive distance from it. Every quotient $O/(L+aO)$ is a direct sum of copies of $R/aR$, by the direct-summand property. Thus a uniform existential disjointness test only for these translates of open submodules, with one common finite precision and fixed directions for each syntax, would already give existential omission for arbitrary integral polynomial systems. This uses the freedom to witness the precision. It supplies no computable advance bound on the required precision. The project's [proper replacement and logical reduction](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md) explain where the standing resolution assumption enters the full decision problem.

## One scalar difference in characteristic two

There is a direct version with a joint affine $R$-lattice of inputs and outputs. Consider the single equation
$$
 W=U^p+(1+\epsilon h)U,\qquad h\in R ,
$$
where $0\ne\epsilon\in t^Q R$ is fixed on the instance, for example $t^Q$. Set $U=\sum t^{i_j}u_j$ with wire indices in $[M,2M)$ as above, now choosing $Q>2pM$. Read $u_j^p$ at index $pi_j$ of $W-U$ and $\epsilon h u_j$ at index $i_j$. The two lists are disjoint. Multiplying a decoding equation by $\epsilon$ keeps it affine and exact. The same circuit follows. For each fixed $h$, this map of $U$ is an additive bijective isometry on $tO$ by the simple-root Hensel lemma and the valuation of a difference.

In characteristic two this is one ordinary product $UV=W$, where $V-U=1+\epsilon h$ ranges over an affine $R$-line of principal units. With a given constant difference, $U\mapsto U^2+(V-U)U$ is additive and the additive omission theorem applies. One freely varying scalar difference already represents the full problem. A rank test on an operand and a rank test on the *difference* of the operands therefore have different consequences. The argument allows arbitrarily small variation in the coefficient. It uses exact affine constraints and a Frobenius height that grows with the circuit. It yields no hardness conclusion at a single fixed height.

## Where an argument using smoothness would need more information

For a fixed projected polynomial map on an integral box with computable coefficients, one positive test is that every attained target has a regular preimage, where regular means full differential rank in the output coordinates. Enumerate ordinary Hensel balls around integral polynomial approximations to regular inputs. Every target with a regular preimage lies in an enumerated ball: keep the source sufficiently close to the preimage to preserve a nonzero Jacobian minor and hit its Hensel precision. Conversely the ball is filled by regular images using the same minor. To test whether finitely many enumerated output balls cover the entire image, look for an integral input whose output avoids all of them. This is an existential decision using the standing input. Compactness ensures that the search succeeds if each attained value has such a preimage. The resulting finite union of balls tests membership at all parameters. This is the same Hensel mechanism used for [quadratic images](SURJECTIVITY_OF_QUADRATIC_POLYNOMIALS.md). Here one can apply it to each fixed projection of $F(D)$ after expanding the two outer inputs in an integral basis over $R$.

The exceptional set in a general polynomial map can retain arbitrary polynomial images. For any integral scalar polynomial $P(X)$, take
$$
 G(X,y)=P(X)^p+t y^p(1+t y).
$$
Its derivative in $y$ is $t^2 y^p$. All derivatives in $X$ vanish. For nonzero integral $y$, the second summand has valuation $1+p v(y)$, so it cannot be a $p$th power. Hence an attained $p$th-power value has only critical preimages, all with $y=0$. Every other attained value has only regular preimages. The attained values with only critical preimages are **exactly** $P(O^n)^p$. For $P(X)=X$ this exceptional set has empty interior and is Zariski dense in the target line. The test on regular images can therefore terminate on its successful class while leaving a set that reproduces arbitrary integral polynomial incidence. This last construction concerns general projected polynomial maps. It does not assert the same critical-value description for every projection of the specific isometry.
