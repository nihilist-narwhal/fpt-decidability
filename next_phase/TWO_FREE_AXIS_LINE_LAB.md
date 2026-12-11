# Six fixed lines on a four-variable binary-norm branch

Assume the integral characteristic-two setting of the [singular-contact review](CHAR2_SINGULAR_CONTACT_REVIEW.md), with henselian $K$, residue field $\mathbb F_2$, and a $\mathbb Z$-group with least positive value $v(t)=1$. Write $N(X,Y)=X^2+XY+Y^2$. The original two free axes on a normalized four-variable F3 branch are denoted $Z,W$. We tested the union of the six lines
$$ Z=0,\quad Z=1,\quad W=0,\quad W=1,\quad Z+W=0,\quad Z+W=1. $$
This lets one free coordinate vary arbitrarily after any residue-field linear coordinate change and prime-field shift. The restriction can miss an entire ball. Precision six is the smallest possible precision for this failure in the normalized branch. Coefficient-dependent choices are a different question.

## Exact example

Start with the integral polynomial
$$ P=N(x,y)+tN(z,w)+t^4z+t^3w+t^4x^4+t y^4+t^2z^4+t^3w^4. $$
Its pure top weights are $0,1,2,3$ modulo four. Its mixed terms are multiaffine, and the remaining pure terms are allowable lower additive powers. Its zero fiber modulo $t$ consists of $x=y=0$, with all four choices for $z,w$; every such point is singular. On the origin branch substitute $(x,y,z,w)=t(X,Y,Z,W)$ and divide $P$ by $t^2$. The normalized polynomial is
$$ G=N(X,Y)+t^6X^4+t^3Y^4+\Phi(Z,W),\qquad
\Phi=tN(Z,W)+t^3Z+t^2W+t^4Z^4+t^5W^4. $$
The reduced quadratic is the rank-two anisotropic norm, and its exact critical point in $X,Y$ is zero. The first three terms in $G$ represent exactly zero and all integral elements of even value by the critical-point parity theorem.

Put $z_*=t$, $w_*=t^2$ and $r_*=\Phi(z_*,w_*)=t^3+t^4+t^5+t^8+t^{13}$. Direct translation gives
$$ \Phi(z_*+a,w_*+b)-r_*=tN(a,b)+t^4a^4+t^5b^4. $$
For any nonzero integral pair $(a,b)$ this has value exactly $1+2d$, where $d=\min(v(a),v(b))$. The norm has value $2d$ by anisotropy, and both quartics have strictly greater value after including coefficients. Conversely every integral element of positive odd value $1+2d$ occurs: choose $v(s)=d$ and put $(a,b)=(s,sU)$. After division by $ts^2$ the residue equation for the unit target is $1+U+U^2=1$ with unit derivative. Thus $G$ represents every integral target. For $G=r_*$ specifically, the two blocks cannot cancel since their nonzero values have opposite parity. Its unique integral solution is $(0,0,t,t^2)$.

**Exact image on the six lines.** The restricted union represents $\mathcal O\setminus(r_*+t^6\mathcal O)$. On every line $d\le2$: both $Z=z_*\bmod t^3$ and $W=w_*\bmod t^3$ would force $Z,W,Z+W$ all nonconstant modulo $t^3$. Hence the second block relative to $r_*$ has odd value at most five. Adding any first-block offset retains value at most five, as the finite valuations are distinct. To get a target with $v(r-r_*)=0,2,4$, fix $(Z,W)=(t,0)$. Its second offset has value five, so the required first offset has the specified even value. For $v(r-r_*)=1,3,5$, fix $Z=1$, $Z=0$, or $W=0$, respectively. The deviation on the fixed axis is an element $s$ of value $d=0,1,2$ respectively. Vary the other deviation as $sU$ and use the unit-derivative equation above with $(X,Y)=0$.

The original target is $t^2r_*$ in the original origin box. Restricting to lines in the normalized free variables is part of the tested rule. The proof concerns that branch and leaves other original residue branches unrestricted in the ambient problem.

## Universal lower bound on detection precision

On every normalized F3 branch with two free variables, the critical function in the original edge coordinates has the shape $c+t f(Z,W)$, where $f$ is rational integral with a denominator reducing formally to one. Indeed the derivatives in the two norm coordinates determine rational critical coordinates with denominator reducing to one. Substitution in the reduced quadratic gives a constant polynomial: translation to the stationary point eliminates the symplectic pair, and both the radical quadratic and radical linear restrictions vanish in F3. This is polynomial vanishing, since the quadratic restricted to the radical is a sum of squares of individual coordinates and its vanishing as a function forces each coefficient to vanish. We use $X,Y$ unrestricted on the normalized branch, so first-block offsets are all even integral values and zero.

For a free tuple $(z,w)$, if either partial of $f$ is a unit there, fix the other free coordinate exactly to its residue $0$ or $1$. The original residue of the varying coordinate is a simple root of the equation preserving the value of $f$, hence Hensel preserves the exact critical value on this line. Otherwise both derivatives vanish modulo $t$. Among $z,w,z+w$, some has zero coefficient of $t$ modulo $t^2$, since the two first digits lie in $\mathbb F_2$. Set that form to its residue with a change of coordinates in $t^2\mathcal O^2$. Taylor expansion (or clearing the unit denominator) gives a change in $f$ of value at least three. The change in $\Phi$ therefore has value at least four. Modulo $t^5$, a previous first-block offset at depth zero or two retains its even value. Any other required offset is zero or of valuation four in the quotient and is likewise represented. Thus the full and restricted images always agree modulo $t^5$. This also applies to quotient tuples by taking arbitrary lifts to the valuation ring.

The [exhaustive image checker](../lab/check_two_free_axis_lines.py) uses direct polynomial evaluation on the two binary blocks and takes all pairwise output sums. It counts every unrestricted free pair and every free pair lying on at least one fixed line. The sizes for the example are:

| Precision $N$ | All targets represented | Represented on six lines |
|---:|---:|---:|
| 3 | 8 | 8 |
| 4 | 16 | 16 |
| 5 | 32 | 32 |
| 6 | 64 | 63 |
| 7 | 128 | 126 |
| 8 | 256 | 252 |

## Four-variable criterion from two successive norm computations

More generally suppose a normalized F3 branch has the unrestricted integral first-block offsets above, and its rational critical function admits, after an integral affine automorphism of the free variables, the expression
$$ \Phi=c+aH(Z,W)/D(Z,W),\qquad 0\ne a\in\mathcal O,\quad \ell=v(a),\quad H,D\in\mathcal O[Z,W],\quad
\bar D=1,\quad \bar H=c_0+N(Z,W) $$
as formal polynomials. Then the total integral image relative to a single center $C$ defined by two Hensel equations consists exactly of zero, elements of nonnegative even value, and all elements of value at least $\ell$. To specify $C$, set $F=H/D$ and solve the two numerator equations of its gradient with $(Z^*,W^*)\equiv(0,0)$. They reduce to $W,Z$ with invertible Jacobian, giving a unique lower critical point in that residue class. Put $C=c+aF(Z^*,W^*)$.

The polynomial $H-F(Z^*,W^*)D$ after critical translation has no constant or linear terms and its reduced quadratic is $N$. Division by the unit $D$ preserves values. At a nonzero displacement of minimum value $d\ge0$ the change in $F$ has value $2d$: for $d>0$ higher terms are strictly deeper, and for $d=0$ the whole reduced polynomial is $N$. Conversely every target offset $v(\rho)=2d$ is realized by scaling by $s$ of value $d$ and Hensel lifting at $(1,0)$ after clearing $D$. Thus the second offsets are exactly zero and the elements of values $\ell+2\Gamma_{\ge0}$.

The first norm permits every even-valued integral offset and zero. For odd $v(r-C)<\ell$ there is no representation. For odd $v(r-C)\ge\ell$ with $\ell$ odd, the second block already represents the offset. When $\ell$ is even choose a second offset of value $\ell$; the remaining difference has that even value and is attained by the first block. This includes nonstandard scales using a single critical system. It closes this family of two-variable rational critical values, while leaving the choice of a successful transformation and higher-order fully singular reductions open.
