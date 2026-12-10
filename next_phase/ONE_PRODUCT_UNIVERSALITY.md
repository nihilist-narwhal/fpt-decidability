# One multiplication with additive side equations already represents arbitrary polynomial systems

For a fixed prime $p$, work in a valued field of characteristic $p$ whose value group is a $\mathbb Z$-group with least positive value $v(t)=1$. The following construction works uniformly in both fields of a Laurent transfer pair. It sharpens the earlier [circuit and grid encodings](ITERATION_FRONTIER.md) for the specific boundary in [joint additive transfer](JOINT_ADDITIVE_TRANSFER.md).

## Encoding and decoding

Write a finite polynomial computation as affine-linear instructions and $g$ ordinary multiplication instructions $z_i=x_i y_i$, indexed $0\le i<g$. A wire may occur in many instructions, including as the output of one and input to another. Keep all the linear instructions and target equations. For $g\ge1$, take a standard power $q=p^e\ge g^2$ with $e\ge1$. Introduce the three additive equations
$$
 U=\sum_{i<g}t^i x_i^q,\qquad V=\sum_{j<g}t^{gj} y_j^q,\qquad
 W=\sum_{i,j<g}t^{i+gj} c_{ij}^{q},
$$
where $c_{ii}$ is the original wire $z_i$ and the off-diagonal $c_{ij}$ are free auxiliary inputs. Impose just **one** ordinary multiplication, $UV=W$.

A source solution extends by $c_{ij}=x_i y_j$. Conversely a solution of the new system gives
$$ \sum_{i,j<g}t^{i+gj}(x_i y_j-c_{ij})^q=0. $$
Each pair has a different exponent between zero and $q-1$. The values of any nonzero summands belong to distinct classes modulo $qvK$, so a least one cannot cancel. Thus $c_{ij}=x_i y_j$ for every pair, including every original multiplication instruction. The proof uses only independence of $1,t,\dots,t^{q-1}$ over $q$th powers. Replacing each $q$th power by a chain of $p$th powers keeps every additive row at height one. For $g=0$ the system is already additive.

For integral source inputs and integral polynomial coefficients, the circuit can evaluate monomials before taking linear combinations, so all wires and all new variables can be integral. For arbitrary coefficients of polynomial equations, first multiply each equation by a lower nonzero scalar to clear its denominators. Lower-centered boxes reduce by substitution. In an immediate or cofinal pair, a given finite unbounded witness can also be scaled into lower-defined boxes. In field language one can first encode a nonvanishing by an inverse and a valuation comparison by an integral quotient, with zero cases handled separately. In the cofinal case the required scales can be chosen after the upper witness is given. This establishes equivalence for the corresponding existential transfer obligation; effective uniform selection of scales for arbitrary unbounded formulas and first-order decidability are separate issues.

The independence argument is for **exact** equations in fields. At a truncation modulo $t^N$ one cannot infer $x_i y_j=c_{ij}\bmod t^N$ from the packed congruence at the same depth. With integral variables, packing modulo $t^{qN}$ does force all products modulo $t^N$ because the distinct residue classes separate all coefficients of degree below $qN$. Conversely products correct modulo $t^N$ pack correctly modulo $t^{qN}$. In the reverse direction other circuit rows need only be tested at their original depth (packing definitions may be imposed exactly on representatives).

## Why freezing an input can hide the whole witness

Append the redundant gates $x\cdot1=x$ for every original variable $x$ before packing. Now $U$ contains all original inputs in separate Frobenius coordinates. If the lower field has singleton $p$-basis $t$ and an upper solution has $U\in K$, expand $U$ in the full basis $1,t,\dots,t^{q-1}$ over $K^q$. Independence upstairs forces every packed left operand to equal its corresponding lower coefficient root. In particular **the original witness itself is lower**. Choosing a different successful witness with lower $U$ would prove exactly the descent one set out to show. Merely counting one remaining parameter or one multiplication does not give a strict decrease.

## Proposed decisive round

Fix the domain of the proposed transfer theorem in advance, including the lower axioms, assumptions on the upper field, and the named uniformizer. For the negative arm, prioritize lower fields elementary equivalent to the Laurent field and upper fields satisfying the project's upper hypotheses. Retain full resolution of singularities as in the program.

* Constructive arm: with a product input fixed, the remaining problem is additive and has scalar separation. Seek an effective certificate covering **all possible input values**, with soundness in every allowed upper extension. A concrete first attempt works modulo a principal ideal. Regard the admissible triples $(U,V,W)$ as an affine additive image or projection and pair the error $UV-W$ against additive characters. On each affine parameter space the character phases are quadratic forms over $\mathbb F_p$. Test whether emptiness is explained by algebraic data on their radicals and constants that admit a field-language, extension-stable certificate. Character sums or enumeration up to the size of a standard quotient alone do not accomplish this.
* Countermodel arm: fix one packed formula and the same lower coefficients on both sides. Try to realize all the pair hypotheses, a missing lower integral solution, and an upper integral solution. A different coefficient of the same value, a lower field failing extremality, a changed residue field, or failures for successively different formulas do not yield such a counterexample. An obstruction only to the specific character method is evidence about that method.
* Audit: test every candidate invariant on arbitrary circuits compiled above, with the dummy gates, and at nonstandard coefficient valuations. Require a genuine decrease or sound certificate independent of already having a lower solution. Distinguish a uniform theorem from success for any fixed list of circuits.

A successful uniform certificate bears on the full corresponding existential transfer obligation. An actual pair with the opposite answers refutes that transfer claim for its stated class. Neither a circuit encoding nor a failure of a particular invariant settles first-order decidability.
