# One grid law at one relative precision encodes arbitrary polynomial systems

Work in characteristic two. Let $K\subset E$ be a valued extension and fix nonzero lower elements $a,t$ of positive fine value. Write $R,S$ for the valuation rings. Fix **any** power $Q=2^e\ge2$, once for all input sizes, and put
$$
 b=t^2a,\qquad h=b^Q,\qquad s=h^Q .
$$
Use zero-centered reports on every square of an even periodic unit grid:
$$
 F_{ij}=L_{ij}(X)^Q+sX_{i+1,j}X_{i,j+1}\equiv0\pmod{sh},
 \qquad L_{ij}=X_{ij}+X_{i+1,j}+X_{i,j+1}+X_{i+1,j+1}.
$$
Congruence modulo $c$ means a difference of value at least $v(c)$. All reports have the **same** precision $v(sh)=(1+1/Q)v(s)$, strictly between $v(s)$ and $Qv(s)/(Q-1)$. The only other tests will be affine lower-field congruences on cells in columns zero and one, together with unit input requirements. There are no side conditions multiplying unknowns. The side length can grow. The scalar $s$ varies with the source precision $a$.

**Reduction.** For every finite polynomial equation system over $R/aR$ there is an explicit grid and list of these affine conditions whose existence in $K$ is equivalent to solubility of the source in $R/aR$, and whose existence in $E$ is equivalent to solubility in $S/aS$. The same construction works over every valued extension of $K$. The reduction needs no transfer assumption, resolution or henselianity.

## Normalize a circuit to unit wires

Evaluate the source polynomials by an arithmetic circuit, introducing a wire $x$ for each input, intermediate gate, and constant, with the usual output-zero conditions. All wires are integral, and gate identities need only hold modulo $a$. Encode a wire by $u_x=1+t x$. Conversely impose $u_x-1\in tR$ and decode $x=(u_x-1)/t$ (use $S$ over the upper field). Every encoded wire is a unit. Constants and output-zero conditions become affine congruences modulo $ta$. An addition gate $x+y=z$ becomes
$$
               u_x+u_y+u_z+1\equiv0\pmod{ta}.
$$
For a multiplication gate introduce one more unit wire $w$. Impose
$$
        w\equiv u_xu_y\pmod b,\qquad
        w+u_x+u_y+1+t(u_z+1)\equiv0\pmod b .
$$
This is the expansion of $(u_x-1)(u_y-1)-t(u_z-1)\equiv0\pmod{t^2a}$. One may also require $w-1\in tR$. In the forward direction choose $w=u_xu_y$. Thus apart from affine tests we have only unit multiplication gates at the one depth $v(b)$.

## Read a multiplication from the first two columns

Let $B_i=X_{i0}$ and impose $X_{i1}-B_i\in hR$. The reading
$$
                D_i=L_{i0}(X)/h
$$
is integral and is a lower linear expression in four cells. Reducing the report in square $(i,0)$ after division by $s$ gives
$$
                 D_i^Q\equiv B_i B_{i+1}\pmod h,                   \tag{1}
$$
since the actual product is $B_{i+1}X_{i1}$ with $B_{i+1}$ a unit. We use fresh consecutive row pairs for the following operations, without any overlap between pairs.

* For each encoded wire, including each auxiliary $w$, reserve a pair of rows $(i,i+1)$. Require $B_i\equiv1\pmod h$, let $V_u=B_{i+1}$, and use $U_u=D_i$ as the decoded unit wire. Equation (1) gives $V_u\equiv U_u^Q\pmod h$. All the affine circuit tests from the previous paragraph are now affine tests on the $U_u$.
* For each required unit multiplication $u v\equiv w\pmod b$ reserve a further pair $(j,j+1)$. Copy by affine comparisons $B_j\equiv V_u$, $B_{j+1}\equiv V_v\pmod h$, and $D_j\equiv U_w\pmod b$. Then (1) implies $U_w^Q\equiv U_u^QU_v^Q\pmod h$. In a valued field $v(z^Q)=Qv(z)$, and $h=b^Q$, so $U_w\equiv U_u U_v\pmod b$.

This proves decoding from **any** solution of the grid and its specified affine tests. The $D_i$ and the copied wires are abbreviations for affine expressions in the board; the grid construction does not add auxiliary field unknowns outside the board. If desired all finite affine comparisons can be scaled to the single modulus $sh$ by multiplying each form by the lower ratio of moduli. This changes only lower coefficients.

## Fill the entire board from a circuit solution

In a first row block list the disjoint calibration and multiplication pairs. Give them labels $(1,u)$ and $(u,v)$ respectively, using the actual unit wire values. Repeat that entire block once, producing a cyclic even list $l_0,\ldots,l_{n-1}$. A trivial unused wire can be included for an empty circuit. In the grid impose the pair and circuit conditions described above in the first block; the second block needs no additional wiring for the reverse direction.

Set $B_i=l_i^Q$. With $H_0=0$ solve $H_i+H_{i+1}=l_i l_{i+1}$ around the row cycle. The sum of the consecutive products is zero because the list, including its joining edge, occurs twice in characteristic two. All $H_i$ are integral. Now take
$$
                     X_{ij}=B_i+h(j\bmod 2)H_i .
$$
Every cell is a unit, including the ones outside the encoding strip. On every square $L_{ij}/h=l_i l_{i+1}$ because $n$ is even. The actual product is congruent to $B_iB_{i+1}=(l_i l_{i+1})^Q$ modulo $h$. Every report therefore vanishes modulo $sh$, on the wrapping squares as well. Calibration recovers the chosen wire exactly and the product reading satisfies the imposed comparison. This gives a grid over the **same** field as the circuit solution, without taking roots. There are linearly many rows in the circuit size. The encoding also works on the rectangular torus with only two columns; repeating those columns gives the square version.

## Consequence for the proof strategy

For the project's characteristic-two henselian fine-immediate pairs with shared $p$-basis $t$ and the stated Laurent value-group hypotheses, transfer of all these affinely constrained grids is equivalent to existential transfer for the pair. In one direction use the reduction for every positive $a$ and the [equivalence of truncated-ring and existential transfer](NONSTANDARD_PRECISION_AND_BILINEAR_TRANSFER.md#what-would-suffice-and-what-already-contains-the-full-problem). In the other direction the grid demands themselves are existential valued-field conditions over $K$. The Laurent hypotheses are needed for the cited bridge to the field problem; the circuit encoding works independently. This is a semantic equivalence, not an undecidability assertion or a decision algorithm.

Dropping the circuit wiring makes these specific zero-target reports soluble over the lower field for every even side: use the displayed construction with all labels one. The affine tests hold information through their coupling with the reports. Thus a method that always eliminates coordinates while accommodating arbitrary affine wiring of this kind must handle the entire existential transfer problem. A class with a prescribed number of cells, local wiring of bounded range, or reports without these auxiliary affine conditions has a different scope. A positive result for such a class still needs its own proof.
