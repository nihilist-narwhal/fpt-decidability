# Two coupled packings simulate arbitrary integral incidence

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and $q=p^h\ge2$. For two independent blocks $Y,Z\in O^q$, consider
$$
 P_q^{(2)}(Y,Z)+A(Y,Z)+t^q J(Y^{[q]},Z^{[q]}),
 \qquad P_q(Y)=\sum_{i=0}^{q-1}t^i Y_i^q .
$$
Here the bracket exponent means coordinatewise $q$th powers. The parameter-preserving omission problem for this class already includes arbitrary integral polynomial incidence. Two rows suffice when $q$ can increase. The constant matrix $A$ can have just one nonzero entry, equal to $1$.

## Copy a nonlinear term through the second block

Given a scalar map $f(Y)=P_q(Y)+t^{q-1}H(Y)$ with arbitrary integral $H$, put $D(Y)=t^{q-1}H(Y)$. Use the two outputs
$$
                P_q(Y)+Z_0,\qquad P_q(Z)-D(Y)^q.
$$
These have the required form: in the second row use $J_2=-t^{q(q-2)}H^{[q]}$, where $H^{[q]}$ raises its coefficients to $q$ and keeps its monomial exponents. Then $t^q J_2(Y^{[q]})=-D(Y)^q$. The sole linear entry reads $Z_0$ into the first block. For exact target $(b,0)$ the second row forces $Z_0=D(Y)$ and $Z_i=0$ for $i>0$ by uniqueness of Cartier coordinates. The first row is exactly $f(Y)=b$.

For any nonzero integral scalar modulus $a$, the same target at the **common modulus $a^qO$ in both rows** is feasible precisely when $f(Y)\equiv b\bmod aO$ is feasible. Given a scalar witness, set $Z_0=b-P_q(Y)$ and the other coordinates to zero. The first output then equals $b$, and the second is $(b-f(Y))^q$. Conversely the second congruence forces $Z_0-D(Y)\in aO$: its $q$th power occupies the zero slot, whereas the other summands have distinct nonzero value classes modulo $q$. The first congruence yields $f(Y)-b\in aO$.

Apply the [fixed-scale scalar reduction](UNIVERSALITY_AT_FIXED_PACKING_SCALE.md). With $q/p\ge n$ it embeds arbitrary scalar polynomials in $n$ independent integral witnesses, preserving visible coefficients, exact targets and moving precision. A further Frobenius packing combines general finite systems into a scalar source. Thus a uniform effective existential omission formula here would give one for arbitrary integral systems, and would decide the full named Laurent theory under the project's [resolution input](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md). This result concerns targets with parameters; it does not decide surjectivity of individual maps.

## Full row rank and exact target hardness

For common modulus $a^qO$ one can add $a^q Z_1$ to the second row. This is invisible at the requested precision, and $A$ now has a diagonal two-column minor with entries $1,a^q$. The derivative of the whole polynomial map is exactly $A$ everywhere.

There is also an **exact-target** reduction in this full-rank class. Start with an arbitrary source congruence at nonzero precision $s\in tO$. Use the [smooth scalar compiler](UNIVERSALITY_AT_FIXED_PACKING_SCALE.md#exact-targets-of-everywhere-smooth-scalar-maps) to produce a scalar $f_*=P_q+t^{q-1}H_*$, target $b'$, and nonzero integral depth $a=t^{q-1+qD}s^q$. Every successful source tuple lifts to $f_*=b'$ exactly; conversely even $f_*=b'\bmod aO$ forces a source witness. For the latter implication the low slots force the reserved coordinate $V$ of that compiler to lie in $tO$, so the extra term $(a/t)V$ disappears modulo $aO$.

Copy $D=t^{q-1}H_*$ as above, with the additional second-row term $a^q Z_1$, and ask for **exact** target $(b',0)$. An exact scalar solution sets $Z_0=D$ and $Z_1=\cdots=Z_{q-1}=0$, so both equations hold. Conversely, any exact vector solution passes the common-modulus test modulo $a^qO$, which supplies the required scalar congruence and hence a source witness. Thus full row rank throughout the source and a unit first invariant factor do not give a general omission criterion when the second invariant factor can be arbitrarily small. This implication is for finite-precision source incidence encoded as exact vector incidence.

For a fixed height, including $q=p$, the [several-block version of the scalar compiler](UNIVERSALITY_AT_FIXED_PACKING_SCALE.md#fixed-height-with-several-blocks) works at increasing block count. Introduce one new copying block per compiled output, use its zeroth coordinate in that output, and set the copied terms simultaneously by the new rows with zero targets. Exact source rows stay exact, and scalar moduli in each row pair can be replaced by their $q$th powers as above. The two-block proof uses increasing height, and the fixed-height proof uses increasing block count. Neither yields the same reduction while both are bounded.
