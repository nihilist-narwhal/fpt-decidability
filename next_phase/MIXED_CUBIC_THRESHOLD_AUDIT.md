# Independent check of the all-width mixed cubic theorem

We checked the [four-certificate argument](ALL_LAMBDA_MIXED_CUBIC_CERTIFICATES.md) by treating the original integral equation directly. This also gives the missing details for $S=0$ and the swapped monomial, without iterating in the value group. As a corollary, both mixed monomials may appear simultaneously.

Write
$$ P=z^3-S^2 z-Ax^3-By^3-\lambda x^2y,\qquad (a,b)=(v(A),v(B))\in\{(1,2),(2,1)\},\qquad \ell=v(\lambda)\ge2. $$
Initially $\lambda\ne0$. The pure coefficients can have arbitrary unit parts. Use the lower and upper field hypotheses of the four-certificate theorem, in particular lower **three-variable** extremality and henselianity. We allow $S=0$ and use $v(0)=\infty$. For integral parameters and target $c$ the original box is integral. Indeed if any input value is negative, the smallest of $3v(z),a+3v(x),b+3v(y)$ is negative and unique. Both other terms have greater value when $S$ is integral, since $\ell>(2a+b)/3$. The same estimate bounds all possible improvements on the zero tuple for an arbitrary target and $S=1$. After scaling a sufficiently large box by lower constants, extremality therefore supplies a global maximizer over the field. For integral data one may take the maximizer integral since the zero tuple already has integral error.

## The four candidate values

At a center $(x_0,y_0,z_0)$ write $\alpha=v(x_0)$, $\beta=v(y_0)$, $r=c-P(x_0,y_0,z_0)$ and $\gamma=v(r)$. In the divisible hull of the value group form
$$ D=3v(S),\quad Y=\frac{3(\ell+2\alpha)-b}{2},\quad
 L=\frac{3(\ell+\alpha+\beta)-a}{2},\quad Q=3(\ell+\beta)-2a,qquad H=\min(D,Y,L,Q). $$
An infinite threshold means that term is absent. A certificate consists of a center with finite $\gamma=H$, a **unique** minimizing threshold, and its indicated condition:

| Minimum | Condition |
|---|---|
| $D$ | No further condition. |
| $Y$ | There is $\pi\ne0$ with $b+3v(\pi)=H$ and $v(\lambda x_0^2+B\pi^2)>b+2v(\pi)$. |
| $L$ | There is $\pi\ne0$ with $a+3v(\pi)=H$ and $v(\lambda x_0y_0-A\pi^2)>a+2v(\pi)$. |
| $Q$ | $v(r+\lambda^3 y_0^3/A^2)>H$. |

These are four fixed existential valued-field conditions. The fractions are only notation for comparisons after clearing positive integer denominators. No $t$ raised to a nonstandard group element is used.

**Soundness against simultaneous changes.** For increments $d,e,f$ in $x,y,z$ put $m=\min(a+3v(d),b+3v(e),3v(f))$. When finite, the minimum is unique. In the Taylor difference the three linear terms in $f,e,d$ have respective lower bounds $(m+2D)/3$, $(m+2Y)/3$, $(m+2L)/3$. The quadratic term $-\lambda y_0d^2$ has bound $(2m+Q)/3$. The second quadratic term $\lambda x_0de$ has bound $(2m+M)/3$, with
$$ M=3\ell+3\alpha-a-b,\qquad M-Y=(3\ell-2a-b)/2>0 $$
when $x_0\ne0$; otherwise this term is absent. The last term $-\lambda d^2 e$ has value at least $m+\ell-(2a+b)/3>m$.

If $m<H$ only one cube has lowest value, so the difference cannot have value $H$. If $m>H$ every term has value greater than $H$. At $m=H$ the class modulo three selects the active cube: $D$ has class zero, an attained $Y$ has class $b$, and an attained $L$ or $Q$ has class $a$. The unique minimizing threshold singles out the only possible competing term. At $D$ the reduced difference on writing $f=Su$ is proportional to $u^3-u$. At $Y$ or $L$ the displayed condition on $\pi$ gives the same residue map after scaling by $\pi$. This map vanishes on $\mathbb F_3$ while the target has nonzero residue. At $Q$ write $d=-(\lambda y_0/A)u$; dividing by $\lambda^3 y_0^3/A^2$ yields $u^3-u^2=2$, impossible in $\mathbb F_3$. These computations need only the upper residue field and the distinct classes of $0,1,2$ modulo three. They also explain why the mixed increment $de$ cannot repair the obstruction.

**Exhaustion at a best lower approximation.** If the optimal residual is finite and $\gamma<H$, use the unique pure-cube axis matching $\gamma$ modulo three. Match its leading term to $r$ using the lower group and residue field. All the other terms on that axis have greater value, improving the center. If $H=\infty$ this already precludes any finite maximum.

If $\gamma>H$ there is again an improvement. At $D$ or $Y$, use the linear term on the corresponding axis to match $r$; the cubic term has higher value. When the minimum is $L<Q$, use $d=r/(\lambda x_0y_0)$: the cube and quadratic have strictly greater value since $\gamma>L$ and $(\ell+\alpha+\beta-a)/2<\ell+\beta-a$. If $H=Q\le L$, put $d_0=-\lambda y_0/A$, $\eta=x_0/d_0$, $\rho=r/(\lambda^3 y_0^3/A^2)$. Then $v(\eta)\ge0$ and $v(\rho)>0$. The pure $x$ correction $d=d_0u$ is exact when $u^3-u^2+\eta u=\rho$. There is a simple residue root: take $1$ when $\eta$ has zero residue, and $0$ otherwise. Hensel solves it.

It follows that $\gamma=H$ must be attained in the lower group. Different active cube classes cannot tie, leaving only $L=Q$ as a possible tie. Here $v(x_0)=v(\lambda y_0/A)$. Replacing $x_0$ by zero changes $P$ by terms of value at least $Q$. The residual must still have value $Q$ by global maximality. The new center has $L=Y=\infty$ and a unique threshold $Q$. At a unique threshold the corresponding scaled cube can match any leading residue it represents. At $Y$ and $L$ the reduced cube-plus-linear map on $\mathbb F_3$ is either zero or bijective; finite maximality forces the zero map and hence the indicated congruence. At $Q$ only residue 2 is missed. This proves the table is exhaustive, including at $S=0$ when $D$ is absent. At $Y,L$ an appropriate lower scale $\pi$ exists: $\gamma\in\Gamma_K$ and the doubled threshold identities imply $\gamma\equiv b,a\bmod 3\Gamma_K$, respectively.

## Adding the second mixed monomial

Start with pure coefficients $A,B$ of values $1,2$, and mixed terms $\lambda x^2y+\mu xy^2$ on the same side with $v(\lambda),v(\mu)\ge2$. A zero mixed coefficient reduces to the one-term case (or the additive equation). Otherwise:
- If $v(\lambda)\ge v(\mu)$, put $y=y'+kx$ with $k=\lambda/\mu\in\mathcal O_K$. The $x^2y'$ coefficient vanishes since $\lambda+2\mu k=0$. The new $x^3$ coefficient is $A+Bk^3+\lambda k+\mu k^2$ and still has value 1. The $y'^3$ coefficient retains value 2.
- If $v(\mu)>v(\lambda)$, put $x=x'+ky$ with $k=\mu/\lambda$ of positive value. The $x'y^2$ coefficient vanishes. The new $y^3$ coefficient is $B+Ak^3+\lambda k^2+\mu k$ and still has value 2. The $x'^3$ coefficient retains value 1.

Both shears have integral inverses. Reorder the inputs so the squared variable occurs first and apply the table. This gives a finite list after the two input-dependent cases, uniformly for the integral singular and normalized families. It uses the two distinct pure-coefficient values and characteristic three.

[Direct quotient check](../lab/check_cubic_thresholds.py) compares the table with direct evaluation modulo $t^8$ in 48 cases, including both orders of $(a,b)$, nonmonomial unit parts, both signs, $\ell=2,3,4,7$, and $S=0,t^2,t^3$. Across 314,928 target residues there were 71,496 misses, exactly the targets covered by the threshold tests at that precision. These are finite checks of the one-mixed-term table. The two-term result uses the exact shears above.
