# A decreasing order of contact on an Artin–Schreier branch

Work over the visible coefficient curve $C/k$ of the [coefficient-curve theorem](VISIBLE_COEFFICIENT_CURVE.md), with $k=\mathbb F_p(t)$. In particular C is a separably generated one-variable function field inside the upper field, its coarse valuation w is trivial, and reduction embeds it in the upper coarse residue field inside $\mathbb F_p((t))$. The fine-immediate henselian pair, monomial scales and lower curve hypothesis are as in that theorem. A finite separable enlargement of C selected by a simple residue root is allowed. Write P for a generating tuple of the current coefficient point. It is recoverable in the fine henselization of a single separating parameter over K. All scales used below lie in a multiplicative monomial section of the divisible coarse group. Allow a sign on b.

Consider a witness of
$$
 y^p-y=b f(P,h)+c,\qquad w(b)<0,\quad c\in K,\quad w(c)\ge0,\quad w(h)>0 ,
$$
with $b$ a signed monomial, and the exact rational expansion
$$
 f(P,h)=h^n\bigl(u+v h+h^2 T(P,h)\bigr),\qquad u,v\in C^\times.
$$
Here T is rational and regular at $h=0$ over C. The order n is an integer, positive at a zero and negative at a pole. If $h=0$ is in the domain and $n>0$, recover y from $y^p-y=c$. In a diagram obtained through previous chart changes retain the previous coordinates by the inverse changes specified below. The following reasoning treats nonzero h.

**Claim.** Every branch in this presentation transfers its finite mixed tests under the lower curve hypothesis. For $n>0$, each new centered problem has strictly smaller contact order n. The only comparison that can preserve n exits to the already terminating prime-power coefficient descent. Poles require at most one Artin–Schreier shift.

## Recovering the coefficient point or the local variable

We use two facts about C. If $d_C g\ne0$ in $\Omega_{C/k}$, then g is a separating parameter, and C is finite separable over k(g). A one-variable equation with integral rational coefficients on the coefficient curve, with nonzero differential on the residue curve at the actual point, recovers the point over the field of retained scalars. To see this, choose a separating parameter and a primitive element with separable relation, localizing away from its denominators and derivative. Add the given equation. The two residue equations have invertible Jacobian, hence the residue tuple is an isolated separable point over the retained coarse residue field. That field is t-adically henselian and dense in $\mathbb F_p((t))$. Approximation and Hensel uniqueness put the particular residue tuple in it. Coarse Hensel then recovers the original tuple in the fine henselization. The same argument works for a square system with more retained or recovered coordinates. All functions on the diagonal curve carry their actual generic residue, so nonzero curve functions stay units. Second, if $d_C g=0$ and the evaluated residue of g is a pth power, then $g\in C^p$ by the $t$-basis argument of the linked theorem.

In a chart retaining P and a single additional scalar, a separating parameter for P plus that scalar suffices. In charts retaining two other scalars, the lifting above recovers P as well. In either case one can invoke the [existing finite-test result](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) after reconstruction. If a terminal chart has a one-variable algebraic function field over K, the lower curve argument applies directly. Throughout, affine roots of rational equations are lifted after clearing denominators that are units at the selected residue.

## Removing a leading power

If $p\nmid n$, retain P,y and scale h to a unit by writing $h=eX$ with e its monomial scale. After dividing $(y^p-y-c)/b$ and f by $e^n$, reduction in X is a unit times $X^n$. The derivative is nonzero. This also works for negative n. For $n=0$ use the nonzero linear coefficient v to solve for h by its simple root at zero.

Now $p\mid n$, $n\ne0$. Start with $s=1$, $u_1=u$ and $y_1=y$. At a power $s=p^i$ dividing n let $m=n/s$ and $u_s^s=u$. The exact equation at that stage is
$$
 y_s^p-y_s = L u_s X^m + H\bigl(v X^{n+1}+e X^{n+2} T(P,eX)\bigr)+c,\qquad
 L=b^{1/s} e^m,\quad H=b e^{n+1}.
$$
These scales include b and can have negative value. Their ratio at equal value belongs to the prime field by the monomial convention.

* If both scales are integral, retain P,h and recover $y_s$ by its simple monic equation.
* If H uniquely dominates at negative value, divide by H and retain P,$y_s$. The reduced exponent $n+1$ is nonzero modulo p, giving the actual X.
* If L uniquely dominates at negative value and $p\nmid m$, use the corresponding simple equation of exponent m.
* If L uniquely dominates at negative value and $p\mid m$, then $L^{1/p}\in K$. The residue of $y_s/L^{1/p}$ to the pth power equals $\bar u_s\bar X^m$, so $\bar u_s$ is a pth power. If $d_C u_s\ne0$, retain h,$y_s$ and divide by L. The residual equation in P has nonzero differential $\bar X^m d_Cu_s$, giving recovery. Otherwise $u_s=u_{ps}^p$ in C. Set
$$
 y_{ps}=y_s-b^{1/(ps)}u_{ps} h^{n/(ps)} .
$$
Its Artin–Schreier difference gives the same displayed equation with s replaced by ps. Each shift is invertible after P,h are recovered. This loop takes at most $v_p(|n|)$ shifts.

For a pole $n\le-p$, the initial L dominates at negative value. Immediately after the first shift the value of H minus that of L is
$$
 (1-1/p)w(b)+\bigl(1+n(1-1/p)\bigr)w(h)<0 .
$$
H itself has negative value. This completes the pole case, including $p=2,n=-2$.

## A tie gives an exact two-term equation

Suppose $n>0$ and $w(H)=w(L)<0$. This requires $s\ge p$. Put $N=n+1-m>0$, so $w(e)=-(1-1/s)w(b)/N$. The omitted term has scale $b e^{n+2}$, of nonnegative value because
$$
 (n+2)(1-1/s)\ge n+1-n/s \quad\Longleftrightarrow\quad s\ge2 .
$$
This includes the important equality $s=p=2$. A coarse-integral remainder R in a function of P,X can be removed at the actual witness. Choose a finite Laurent polynomial $c_0\in\mathbb F_p[t,t^{-1}]$ matching the nonpositive t-adic digits of its coarse residue (use zero if R is coarse positive). Then $R-c_0$ is fine positive or zero. Solve $\eta^p-\eta=R-c_0$ for its unique fine-small root in $K(P,X)^{h_v}$ and replace $y_s$ by $Y=y_s-\eta$. After recovering P,X, the same root recovers the original coordinate. This step does not approximate the original equation or discard guards.

The exact resulting equation is
$$
 Y^p-Y=b_1\bigl(\beta X^m+\gamma X^{n+1}\bigr)+c_1,qquad
 b_1=H,\quad \beta=(L/H)u_s,\quad \gamma=v,\quad c_1=c+c_0 .
$$
The new b is a signed monomial of negative value, $\beta,\gamma$ are nonzero curve functions, and X is a unit.

* For $m=1$, $n=s$ is a power of p. Replacing X by $\beta X$ gives exactly the [prime-power equation on C](VISIBLE_COEFFICIENT_CURVE.md) with $q=n$, whose separate degree invariant terminates.
* For $m\equiv0\pmod p$, the higher term has nonzero X-derivative and the lower term has zero derivative. Retain P,Y.
* For $m\not\equiv0,1\pmod p$, a vanishing first derivative implies nonzero second derivative $m(m-1)\beta\bar X^{m-2}$. The higher term contributes zero to the second derivative. This case requires odd p. The normalized residual polynomial in X has geometric multiplicity at most two at the witnessed root, strictly below p. Its residue is therefore separably algebraic over the retained coarse residue field and belongs to it by the completion argument above. The normalized polynomial has unit leading coefficient. Coarse Hensel factorization isolates the chosen linear residue factor with its multiplicity. The actual X generates an extension of degree at most two over the fine henselization retaining P,Y. Every such finite subextension of the fine-immediate upper field has p-power degree by the henselian degree formula. Thus X already belongs to the retained field.

## A repeated unit root lowers the contact order

The remaining case has $m>1$ and $m\equiv1\pmod p$. Write $N=n+1-m=p^j k_0$, $p\nmid k_0$, $j\ge1$. Set $R=-\beta/\gamma$. The binomial is $\gamma X^m(X^N-R)$. Retaining P,Y recovers X unless $\bar X^N=\bar R$, because its derivative away from zero there is $m\gamma X^{m-1}(X^N-R)$. Suppose equality holds.

For $0\le i<j$, write $R=R_i^{p^i}$, initially $R_0=R$, and put $D=X^{N/p^i}-R_i$. Its residue is zero. If $D=0$, the clean equation gives $Y^p-Y=c_1$ and X is algebraic over K(P). The witness and earlier inverse changes lie in a henselian extension of transcendence degree at most one over K. This terminal case allows a purely inseparable X. If $D\ne0$, the two scalars Y,D give the exact integral unit
$$
 (Y^p-Y-c_1)/(b_1 D^{p^i})=\gamma(P) X^m .
$$
If $d_C R_i\ne0$, use $R_i$ as separating parameter. The first equation $X^{N/p^i}=R_i(P)+D$ has zero X-derivative, while the last equation has X-derivative $m\gamma X^{m-1}\ne0$. Together with a separable presentation for C these give a full-rank residual Jacobian, recovering P and X. Otherwise the residue $\bar R_i=\bar X^{N/p^i}$ is a pth power, so the curve reflection criterion gives $R_i=R_{i+1}^p$. This costs at most j root tests.

When $i=j$, the polynomial $T^{k_0}-R_j$ has a simple root at $\bar X$. Recover the exact root a of the same residue in $K(P)^{h_v}$. Enlarge the visible field to $C(a)$, a finite separable extension with faithful residue embedding. The binomial at $X=a+h'$ is exactly
$$
 \gamma(a+h')^m\bigl((a+h')^{k_0}-a^{k_0}\bigr)^{p^j}.
$$
At $h'=0$ it vanishes. Otherwise $w(h')>0$. Its contact order is $n'=p^j$. Its next coefficient is its leading coefficient multiplied by $m/a$, nonzero, because the pth power factor has no adjacent degree. This is precisely the initial presentation with
$$
 0<n'=p^j\le N=n+1-m<n .
$$
Induction on positive n proves termination. Each step has finitely many internal tests, works on the actual branch, and either recovers all its input coordinates or records inverses in their fine henselization. Finite tests can therefore be transferred after the descent. No bound on the valuation distance traveled or on the genus of C is used.

The consecutive nonzero coefficients in the hypothesis matter. Without the term of degree $n+1$, the tied polynomial and the tail estimate can both change. An application where both coefficients are forced, at arbitrary multiplicity, is the [rational Artin–Schreier family](ARTIN_SCHREIER_POLYNOMIAL_CHARTS.md).
