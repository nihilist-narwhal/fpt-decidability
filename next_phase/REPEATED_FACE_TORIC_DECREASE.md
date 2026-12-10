# When contact order increases, the multiplicity of a repeated factor can drop

This is a post-test extension of the [chart selector](QUINTIC_CHART_SELECTION.md). That selector uses the order drop $qk\to1$ when the unit coefficient is $1+A$. Replacing it by $1+A^{17}$ can instead change order four to order seventeen. Here the replacement chart is computed from the two exponents, even when the order increases.

Use the same henselian monomial and residue-field assumptions, now in any prime characteristic $p$. Take powers $q,r>1$ of $p$ with $r\mid q$, and positive integers $k,m,d$ with $p\mid k$, $p\nmid m$, $p\nmid d$. Let $W(A)$ be rational over a perfect coefficient subfield of $K$ of trivial coarse valuation, regular and nonzero at zero. Set $B(A)=1+A^d W(A)$, $a=s^{-M}$, $b=s^{-N}$, $L=M-N>0$, and $N\ge2L$. Consider the exact family

$$
 \wp(Y)=a A^m [A^{qk}+B(A)V^q]^r+bV+c,\qquad \wp(Y)=Y^p-Y ,
$$

with coarse-integral lower $c$. **Every point with $w(A),w(V)>0$ is recoverable in the fine henselization of two scalars.** The usual lower curve hypothesis gives guarded transfer. All choices below are determined by exponents, valuations and the residual root. The result allows $d$ to grow independently of $qk$. Its lower term is $bV$; an extra unit multiplying only this term needs its own error estimates. A common unit in both occurrences of $V$ can be absorbed into $V$.

### The first two comparisons

If either input vanishes, the remaining coordinate and ordinate suffice. Otherwise put $t=w(A)$, $v=w(V)$ and $e=m+qkr$. The three initial weights are $-M+et$, $-M+mt+qrv$ and $-N+v$. Move the known $c$ to the ordinate side. If the last term is minimal, the normalized $V$ derivative is simple. A unique minimum among the first two gives a simple $A$ derivative since both exponents are prime to $p$. The only stall has $v=kt$, $(e-k)t<L$, and $V/A^k$ of residue $-1$. At the tie the normalized $A$ derivative is $m$ times the sum of the two leading terms divided by the normalized unit coordinate, so its vanishing forces this residue.

Set $G=1+V/A^k$. For $G=0$ retain $A,Y$. Otherwise $g=w(G)>0$. The repeated bracket after extracting $A^{qk}$ is

$$
       -A^d W(A)+B(A)G^q .
$$

The lower term is $b A^kG-b A^k$. Replace the latter pure $p$th power by its $p$th root by an ordinate shift. If $(e-k)t+(qr-1)g\ge L$, retain $A$ and the shifted ordinate. After subtracting all $G$-independent terms the linear term is minimal and the other term has exponent $qr$, giving a simple $G$ derivative. For the remainder assume strict inequality in the opposite direction. Then $kt<L/3$ and $g<L/3$, since $e-k\ge3k+1$ and $qr\ge4$. The peeled root has weight $(-N+kt)/p>-N+kt+g$. The linear term is strictly above the mixed term $a A^e B(A)^r G^{qr}$. Thus the two main terms can be tested by their $A$ derivative alone. Their $A$ exponents are $e+dr$ and $e$, congruent to $m$ modulo $p$. A stall requires

$$
             qg=dt,\qquad \overline{G^q/A^d}=W(0).
$$

Regular unit coefficients in these comparisons reduce to their values at zero on the normalized $A$ chart. In particular the derivative tests hold for the actual reduced polynomials.

### The integer that decreases

Use Euclid's algorithm to choose $1\le j<q$ and $i=(1+dj)/q$ with $qi-dj=1$. Put

$$
 R=A^i/G^j,\qquad S=G^q/A^d,\qquad A=R^q S^j,\qquad G=R^d S^i .
$$

The integer determinant is one, so the change has a rational inverse on this torus. Here $w(R)=t/q>0$ and $S$ is a unit. Dividing the repeated bracket by $A^d$ now gives precisely

$$
 D=-W(R^q S^j)+B(R^q S^j)S .
$$

Its reduction is $S-W(0)$, a simple root. The residual factor before the change had multiplicity $q$ in normalized $G$; it has multiplicity **one** in $S$ afterwards. This is a decrease for the factor *inside* the $r$th power. The following calculation is needed to lift a point of the whole surface.

Let $S_0$ be the unit root of $D(R,S_0)=0$ lifting $W(0)$ over $K(R)^{h_v}$. There is an $r$th root of $S_0$ in this field. In the equation take $r$th roots of the coefficients of $W,B$, replace $R^q$ by $R^{q/r}$ and solve the resulting equation for a unit with residue $W(0)^{1/r}$. Its residue derivative is one, and its $r$th power is $S_0$ by uniqueness. If $D=0$ this already recovers $S$ over $R$.

Put $n=e+dr$. The main and the lower mixed terms are

$$
 aR^{qn} S^{jn}D^r,\qquad b R^{qk+d}S^{jk+i}.
$$

Write $S^{jn}=S_0^{jn}+D J$, where $J$ is the divided difference of $S^{jn}$ at $S,S_0$ divided by the analogous divided difference of $D$. These are regular on the unit chart after clearing unit denominators. The denominator reduces to one and $J$ reduces to $jnW(0)^{jn-1}\ne0$, since $dj\equiv-1$ and $n\equiv m\bmod p$. Peel the exact $r$th power $aR^{qn} S_0^{jn}D^r$. Its replacement has strictly higher value than the lower mixed term: even before adding $w(D)>0$, the difference of their values is

$$
 N-M/r+(qn/r-qk-d)w(R)>0 .
$$

The earlier peeled root also lies strictly higher, by the first comparison. The only remaining candidates are the term $aR^{qn}J D^{r+1}$ and the lower mixed term. If the former leads or ties, retain $R$ and the shifted ordinate and use the simple normalized $D$ derivative. The lower term reduces independently of normalized $D$. If it strictly follows, retain $D$ and the shifted ordinate and use the normalized $R$ derivative of the lower term, whose exponent is $qk+d\not\equiv0\bmod p$. The auxiliary equations for $S$ and $S_0^{1/r}$ reduce to simple equations with constant roots, so these derivatives also give invertible joint Jacobians. This recovers every original coordinate.

For a realized order increase take $p=q=r=k=2$, $m=1$, $W=1$, $d=17$, $(M,N)=(500,400)$. In the rational-exponent Hahn example take $R=s$, $S=1+s$ and the displayed inverse changes. The two comparisons stall at $t=2$, $g=17$, with $(e-k)t+(qr-1)g=65<L=100$. The factor's contact order changes from four to seventeen before the determinant-one change makes its residue simple. The coordinates are Laurent polynomials over $\mathbb F_2$. Choose $c\in\mathbb F_2$ to cancel the constant coefficient of the right side. Each of its finitely many negative monomials has an Artin–Schreier primitive given by its successive square roots summed in the Hahn field; the positive part lifts by Hensel. This verifies that the two consecutive cancellations can occur at a point. It makes no claim about that point's transcendence degree.

### Extra coefficient directions

Allow $W(A)=F(A,P_1^r,\ldots,P_h^r)$, with $F$ rational over the perfect coefficient subfield and the $P_i$ coarse integral. Require that the numerator and denominator in a chosen presentation of $F$ are coarse units at $(0,P_1^r,\ldots,P_h^r)$. Keeping the $P_i$ in every chart proves the same one-coordinate reduction for the full tuple on $h+3$ scalars. Indeed $W$ stays a unit and reduces to its value at $A=0$ in each leading comparison. The $r$th-root equation for $S_0$ is defined over the retained field: replace $P_i^r$ by $P_i$ along with the indicated replacement of $R^q$. The other residual derivatives are taken with the $P_i$ fixed. These parameters occur inside the leading repeated factor, where the coefficient can affect a negative-value term. They may all be hidden. The conclusion is recovery over $h+2$ scalars; to infer unrestricted finite-test transfer at that arity still requires its lower-dimensional input.

If $d$ is divisible by $p$, the corresponding primitive change for a binomial with exponents $(d,q)$ gives residual exponent $\gcd(d,q)$ instead of one. In the special case $W=1$ one may first extract a common $p$-power $h_0=\gcd(d,q)$ exactly. This replaces $(q,r,d)$ by $(q/h_0,rh_0,d/h_0)$. The theorem applies afresh if $d/h_0$ is prime to $p$ and $rh_0\mid q/h_0$. In general the simple auxiliary equation used above need not exist. The independent exponent-32 test also has an additional cubic term at its last tie, outside the exact family here. [Exponent-32 comparison](QUINTIC_32_INDEPENDENT_TEST.md) · [Symbolic checks](scripts/repeated_face_toric_checks.py)
