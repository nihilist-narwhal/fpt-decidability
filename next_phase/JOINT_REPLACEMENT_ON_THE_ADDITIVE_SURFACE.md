# Moving a value parameter together with both coordinates on the additive surface

Fix a prime $p$. Let $B\subset E$ be valued fields of characteristic $p$ with final residue $\mathbb F_p$ and fine value groups that are $\mathbb Z$-groups with the same least positive value $v(t)=1$. Assume $B$ henselian. No elementary embedding of fields, extremality, or resolution of singularities is required.

Let $\epsilon_j\in\mathbb F_p$ be a non-eventually-periodic sequence, and suppose $B$ contains $b_j$ of positive fine value satisfying
$$
 b_j=b_{j+1}^p+t\epsilon_j^p \qquad (j\ge0).
$$
Write $b=b_0$. The [square-index coefficient](ONE_VALUE_DIRECTION_EXTREMALITY_COUNTEREXAMPLE.md) in $\mathbb F_p((t))$ is one example. For every $j$, some $\epsilon_\ell$ at or after $j$ is nonzero. Substituting up to the first such index shows that $v(b_j)=p^{\ell-j}$ is a standard integer. At $\epsilon_j\ne0$ the unit $b_j/(t\epsilon_j^p)$ has residue one.

Let $u\in E$ have positive value rationally independent over $vB$ and compatible literal $p^n$-th roots for every standard $n$. One may also mark a root $z$ with $z^D=u$ for any fixed standard $D\ge1$, including smaller coherent roots by taking powers of $z$. Suppose $x,y\in E$ satisfy
$$
 P_u(x,y)=x^p-u^{p-1}x+t y^p-b u^{p-1}=0.
$$

**Joint replacement theorem.** Every finite list of quantifier-free valued-field tests over $B$ on $(z,u,x,y)$ has a realization in $B$ with the same truth values, $z^D=u$, and $P_u(x,y)=0$. The construction first realizes the joint tests in $B(u)^{\rm alg}\cap E$ with a moved parameter, then specializes a single rational parameter into $B$. Coefficients of the tests can have any value in $vB$. In particular the argument covers a new value interleaved with $vB$. The tests can couple all three surface coordinates and impose exact polynomial equalities or inequalities.

## The coarse approximation and its algebraic roots

Let $w$ be the coarsening by the convex subgroup $\mathbb Z v(t)$. Write $\gamma=w(u)>0$. If a nonzero integral multiple of $\gamma$ belonged to $wB$, the corresponding multiple of $v(u)$ would differ from an element of $vB$ by a standard integer, in contradiction to independence. Also $w(b_j)=w(t)=0$, and $\bar t$ is not a $p$-th power in $Ew$ since its residual valuation is $1$ in $\mathbb Z$.

Set $A(X,Y)=X^p-X+tY^p$, $X=x/u$, and $Y=y/u$. Then $A(X,Y)=b/u$. Define
$$
 X_N(T)=\sum_{j=1}^N b_j T^{-1/p^j},\qquad
 S_N(T)=\sum_{j=0}^{N-1}\epsilon_j T^{-1/p^{j+1}}.
$$
These expressions only require roots through $p^N$. Telescoping gives $A(X_N(u),S_N(u))=b/u-b_Nu^{-1/p^N}$. Whenever $\min(w(a),w(d))<0$, the inequality $\bar t\notin(Ew)^p$ gives $w(A(a,d))=p\min(w(a),w(d))$, including the tie. Hence
$$
 w(X-X_N(u)),\ w(Y-S_N(u))\ \ge\ r_N:=-\gamma/p^{N+1}. \tag{1}
$$

**Lemma.** In a valued algebraic closure containing $E$, no element $\alpha$ algebraic over $B(u)$ satisfies $w(\alpha-S_N(u))\ge r_N$ for every $N$. The assertion allows $wB\ne0$ and $\gamma$ in an Archimedean class meeting $wB$.

If such $\alpha$ existed, finite-dimensional linear dependence would give a nonzero relation
$$
 L(\alpha)=\sum_{i=0}^d\sum_{m\ge0} c_{im}u^m\alpha^{p^i}=0,\qquad c_{im}\in B
$$
with finite support. Put $\theta=\min_{c_{im}\ne0}(w(c_{im})+m\gamma)$. All terms attaining $\theta$ have the same exponent $m_0$ by rational independence. Let $c_*$ be one of their coefficients. The approximation hypothesis gives
$$
 w(L(S_N(u)))\ \ge\ \theta-p^{d-N-1}\gamma.
$$
For fixed $j\ge0$ and $N>j+d$ the coefficient of $u^{m_0-1/p^{j+1}}$ in the finite sum $L(S_N(u))$ equals $\sum_i c_{i,m_0}\epsilon_{j+i}$. Indeed $m-p^h=m_0-1/p^{j+1}$ for integral $m,h$ forces $m=m_0$ and $h=-j-1$: an integral $p^h$ cannot yield the required fraction, and for $h<0$ the two fractional exponents lie strictly between zero and one in absolute value. Distinct exponents with nonzero $B$-coefficients have distinct $w$-values. If the displayed coefficient had value $w(c_*)$, its term would have value $\theta-\gamma/p^{j+1}$, strictly below the lower bound. Thus
$$
 \sum_i\overline{c_{i,m_0}/c_*}\,\epsilon_{j+i}=0 \qquad(j\ge0).
$$
Some coefficient is nonzero in $Bw$. Applying an $\mathbb F_p$-linear functional nonzero on one coefficient gives a nonzero constant-coefficient recurrence over $\mathbb F_p$. Its highest nonzero coefficient makes the next digit a function of a finite state, contradicting non-eventual periodicity. This proves the lemma.

## Removing the finite fiber from the tests

Conjoin the given tests or their negations according to their truth at the upper tuple. Substitute $u=z^D$, $x=uX$ and $y=uY$. For fixed $(z,Y)$ ask whether some $X$ satisfies the conjunction and $A(X,Y)=b/z^D$. Interpret this one existential question in an algebraically closed valued extension of $E$. Valued-field quantifier elimination for ACVF, in the language with valuation divisibility, produces a quantifier-free formula $\Psi(z,Y)$ over $B$. It holds at the original $(z,Y)$. At any replacement where the fiber polynomial has one root in the field in use, all its roots belong to that field: they are exactly its $\mathbb F_p$-translates. Thus a true projected formula there supplies an original witness there. This use of ACVF does not assume quantifier elimination or model completeness for Laurent fields.

Normalize the finitely many atoms of $\Psi$ to polynomial equalities and comparisons of polynomial values. For each nonzero polynomial $f(z,T)$ in this list, consider it as a polynomial in $T$. It stays nonzero because $z$ is transcendental over $B$. Each of its roots $\alpha$ is algebraic over $B(u)$. By the lemma there is an $N$ with $w(S_N(u)-\alpha)<r_N$, and the same holds for all later $N$: the added summands have values at least $r_N$. Thus one $N$ works for all roots in the finite list, and we may increase it with $\epsilon_N\ne0$ and $N\ge v_p(D)$. By (1), evaluation at the true $Y$ and at $S_N(u)$ then gives the same **fine** value for every $f$. The ratios on the linear factors have $w$-residue one.

The robustness of this test is itself a finite calculation. For each nonzero $f$ and every $j\ge1$ up to its degree, its Hasse derivative $f^{[j]}$ in $T$ satisfies
$$
 w\!\left(f^{[j]}(z,S_N(u))\right)+j r_N
       > w\!\left(f(z,S_N(u))\right). \tag{2}
$$
Indeed after dividing by $f(z,S_N(u))$, the derivative is a sum of products of $j$ reciprocals of root differences, each of value strictly greater than $-r_N$. This includes repeated roots. Conversely (2) guarantees that every change of $S_N(u)$ of value at least $r_N$ preserves the fine value of $f$, by Taylor expansion. Constant and identically zero polynomials need no root checks.

## Moving and specializing the whole point

Set $c=b_N/(t\epsilon_N^p)$, a fine unit of residue one, and $u'=c^{p^N}u$. Write $D=d p^a$ with $p\nmid d$. Hensel gives a unit $e\in B$ with $e^d=c$. Let $H_0=\operatorname{lcm}(D,p^N)=d p^N$. Choose $h_0$ in $E$ with $h_0^{H_0/D}=z$. It exists as the unique required $p$-power root of $z$, since $u=z^D$ has the required $p$-power roots and $d$ is prime to $p$. More explicitly, for $\ell\ge a$ put $U_\ell=u^{1/p^\ell}$, choose integers $A,B'$ with $d A+p^{\ell-a}B'=1$, and take $U_\ell^A z^{B'}$ at $\ell=N$. Then its $p^{N-a}$-th power is $z$ and its $d$-th power is $U_N$. Use $e h_0$ for the new common root. It gives $z'=(e h_0)^{H_0/D}$, $z'^D=u'$, and the required powers of $u'$ through depth $N$.

Every evaluation in (2) is a Laurent polynomial in $h_0$ with coefficients in $B$. Its nonzero terms have distinct fine values because $v(h_0)$ is rationally independent over $vB$. Replacing $h_0$ by $e h_0$ therefore preserves its fine value, including zero evaluations after collecting equal exponents. In particular (2) holds for $(z',S_N(u'))$ with the same $r_N$.

Define
$$
 X'=X_N(u'),\qquad
 Y'=S_N(u')+\epsilon_N u^{-1/p^{N+1}} .
$$
The outstanding term $b_N(u')^{-1/p^N}=t\epsilon_N^p u^{-1/p^N}$ is absorbed exactly by this last summand. Thus $A(X',Y')=b/u'$, and $w(Y'-S_N(u'))=r_N$. Equation (2) gives every projected guard polynomial the same fine value as at $(z,Y)$. It follows that $\Psi(z',Y')$ holds. All roots of the $X$-equation are $X'+i$, $i\in\mathbb F_p$; testing these finitely many choices gives a branch satisfying the full conjunction with $x'=u'(X'+i)$ and $y'=u'Y'$. This takes place in $B(u)^{\rm alg}\cap E$.

All of these coordinates are explicit rational expressions in one compatible $\operatorname{lcm}(D,p^{N+1})$-th root $h$ of $u$ over $B$, obtained by the same coprime calculation as for $h_0$. In each polynomial in the original tests after substitution, collect like powers of $h$. For nonzero Laurent polynomials record the strict linear inequalities selecting the least term (unique by value independence) and the required comparisons of the resulting values. Identically zero polynomials remain zero. Include $v(h)>0$. The finite system is realized in $vE$ and hence in $vB$, by Presburger quantifier elimination for the two $\mathbb Z$-groups with the common $1$. Substituting any $h_B\in B$ of such a value realizes the same original tests and the exact surface equation in $B$. For positive instances one can search for the resulting certificate without computing the coarsening or factoring guard polynomials. Try $N$ in increasing order subject to the displayed digit and divisibility conditions, choose the residue-one $d$-th root of $c$ by Hensel, and try the $p$ translates. After substituting their rational expressions in $h$, enumerate the choices of a unique least term for each nonzero tested polynomial. The resulting branch consists of the algebraic identities already verified and finitely many Presburger inequalities over $vB$. A feasible choice supplies a point. The proof above guarantees a feasible choice for some $N$ under the hypotheses. This gives an effective positive search when the coefficient data, digit stream, field operations, indicated Hensel roots, and ordered-group operations and value representatives are effective. General presentations of $B$ need not provide those operations, and the theorem gives no uniform bound on $N$.

## A guard with cancellation between both solution coordinates

For a square index $n\ge4$ in the original coefficient, set $R=X-X_n(u)$ and $T=Y-S_n(u)$. Here $\epsilon_n=1$ and $\epsilon_{n+1}=0$. Formula (1) at $n+1$ gives $w(T)=-\gamma/p^{n+1}$. In $R-b_{n+1}T$ the entire term of that value cancels. At the next exponent the $X$-term has nonzero coefficient $b_{n+2}$ and the $Y$-term has zero coefficient. Applying (1) at $n+2$ proves
$$
 v\!\left(T(R-b_{n+1}T)\right)
     = v(b_{n+2})-\frac{v(u)}{p^{n+1}}-\frac{v(u)}{p^{n+2}}.
$$
This yields a guard on the three original coordinates alone. The expression
$$
 H_n(u,x,y)=u^{\,2p^n}\left[T(R-b_{n+1}T)\right]^{p^n}
$$
is a polynomial over $B$ after substituting $X=x/u$, $Y=y/u$. Its required fine value is expressed by
$$
 v(H_n^{p^2})=v\!\left(b_{n+2}^{p^{n+2}}u^{\,2p^{n+2}-p-1}\right).
$$
Thus finite tests can distinguish arbitrarily late cancellations in a mixed product even without naming a single fractional root. The theorem handles finite conjunctions of these with other polynomial conditions. It gives no replacement preserving the entire infinite diagram or the value-independent element $u$ as a fixed coefficient. The argument also uses literal $p$-power roots, the digit recurrence, and the completely split fiber after the explicit correction. Other coefficient streams or inseparable finite fibers require their own argument.
