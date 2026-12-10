# Choosing a slope from the coefficients on a wild branch

A single oblique line can supply a lower point even when neither axis through the chosen center does. This gives a way to select a slope without first locating a lower solution. The precise input is a cancellable higher Taylor coefficient and a strict value inequality on the remaining terms.

## The general local calculation

Work over a henselian valued field of characteristic $p$. Substitute $Z=z_0+T$, $Y=y_0+mT$ into an equation $Y^p-Y=G(Z)$ over the field. With $G_i$ denoting the coefficient of $T^i$ in $G(z_0+T)$, the new polynomial has constant $e=y_0^p-y_0-G_0$, linear coefficient $L=-m-G_1$, coefficient $m^p-G_p$ in degree $p$, and coefficients $-G_i$ at all other degrees $i\ge2$. A missing coefficient is zero. Write these higher coefficients as $C_i$. If $e,L\ne0$ and for every nonzero $C_i$
$$
                   v(C_i)+(i-1)v(e)>i\,v(L),
$$
there is a simple local lift with $T/(-e/L)$ of residue one. Indeed substitute $T=(-e/L)W$ and divide by $e$. The reduced polynomial is $1-W$, so Hensel lifts at $W=1$. This works over the henselization of the coefficient and slope field. If $e=0$ the center itself solves the equation. Setting $m^p=G_p$ when such a root is available kills the indicated term. The inequality also covers an approximate root.

For an all-prime family take $G(Z)=B^p Z^p(1+Z^\ell H(Z))+c$, $\ell\ge1$, with $H$ integral of any degree, $v(B)=-N<0$, and $v(c)<0$ outside $p vK$. At $(0,0)$, neither axis supplies a solution with $v(Z)>0$ (allowing $Z=0$). At fixed $Z=0$ a negative Artin–Schreier value must lie in $p vK$. At fixed $Y=0$, $1+Z^\ell H(Z)$ is a unit and the nonzero product has value in $p vK$. Along $Y=BZ$ the degree-$p$ terms cancel. If $(p+\ell-1)v(c)>-\ell N$, the test above holds: the predicted $v(Z)=N+v(c)$ is positive, and already the term of degree $p+\ell$ is negligible. All higher terms are smaller still. This constructs a solution over $K$ without an upper witness. The axis exclusions also hold in every immediate extension.

## The actual characteristic-two septic

Use the [three-hidden-parameter septic](THREE_HIDDEN_SEPTIC_TEST.md)
$$
 y^2+y=b(z+U^{16}z^3+V^{16}z^5+z^7)+c,\qquad b=B^2,\quad v(B)=-N<0.
$$
Choose any lower integral $r$ with $v(1+r^8)=0$. On the slice $U=V=r$ translate $z=1+T$ and set
$$
                      m_0=B(1+r^8).
$$
The unscaled constant and first-degree terms of the right side other than $c$ both vanish. Its coefficients after multiplying by $b$ in degrees two through seven are respectively $m_0^2,m_0^2,m_0^2,m_0^2,b,b$. Therefore substitution of $y=mT$ gives the exact equation
$$
  0=c+mT+(m^2+m_0^2)T^2+m_0^2(T^3+T^4+T^5)+b(T^6+T^7).
$$
The choice $m=m_0$ cancels its quadratic term. For any nonzero lower $c$ with $N+2v(c)>0$, there is a root with
$$
                  v(T)=N+v(c)>0,\qquad m_0T/c\equiv1
                  \quad\text{in the residue field}.
$$
Indeed at that value the cubic has strictly larger value than $c$ exactly when $N+2v(c)>0$. Each succeeding term has still larger value. This comparison is valid for nonstandard $N$. It remains valid for a slope $m$ of value $-N$ if
$$
                    2\big(v(m-m_0)+N\big)+v(c)>0 .
$$
This extra condition makes the quadratic term negligible. For $m=m_0$ take the error value to be infinity.

For example take coarse-negative $b$, $c=t^{-1}$ and $2v(t)<N$. The constant $c$ is integral for the canonical coarsening as required by the septic setup. There is no solution at $z=1$ on this slice: $v(c)=-1$ is outside $2vK$. There is also no solution at $y=0$ with $v(z-1)>0$: at nonzero $T$ in this ball the quadratic term $m_0^2T^2$ has strictly least value, again in $2vK$. These exclusions hold throughout fine-immediate extensions of the given Laurent base. The oblique branch above supplies a point over the lower field, even for nonzero $r$, for instance $r=t$. This demonstrates a joint move in a concrete region; it does not transfer arbitrary tests on the two coefficients.

There is a genuine endpoint for the selected slope. Allow a lower intercept $y_0$, use $y=y_0+m_0T$ and replace the residual constant by $e=c+y_0^2+y_0$. If $2v(e)=-N$ and the fine residue is $\mathbb F_2$, the line has **no** solution with $v(T)>0$. When $2v(T)<N$ the cubic has strictly least value among the nonconstant terms and its value is below $v(e)$. When $2v(T)>N$ the linear term has strictly least value above $v(e)$. At equality the linear and cubic terms have the same value as $e$ and cancel each other's leading terms over $\mathbb F_2$, while the remaining terms have larger value. This also occurs with a coarsely integral $c$: take $B=S^{-4},y_0=S^{-1},c=1$ for any lower $S$ of positive coarse value. The endpoint excludes this line in this neighborhood; it does not exclude other slopes.

## Both coefficient values can stay fixed, even when independent

There is an open condition on two **upper** coefficient values under which the same joint correction takes place in $H=K(U,V)^h\subset E$. Assume $U,V$ are integral, $v(1+U^8)=0$, $k=v(c)<0$, $N+2k>0$, and
$$
                    \delta=b(U+V)^{16},\qquad v(\delta)>k .
$$
Set $m=B(1+U^8)$ without choosing any lower approximation to $U$ or $V$. In the equation at $z=1+T,y=mT$, the constant and linear coefficients become $e=c+\delta$ and $L=m+\delta$. The quadratic vanishes. The cubic is $m^2$, the quartic and quintic are $b(1+V^{16})$, and both remaining coefficients are $b$. Thus $v(e)=k$, $v(L)=-N$, and the normalized cubic error has value exactly $N+2k>0$ at $T_0=e/L$. All subsequent terms have greater normalized value. Hensel gives an exact solution in $H$ satisfying
$$
      v(T-T_0)\ge v(T_0)+N+2k,\qquad v(y-mT_0)\ge k+N+2k .
$$
Indeed after setting $T=T_0W$ the root has residue one and $W-1$ is a sum of terms of value at least $N+2k$. This preserves **all** tests on $U,V$, and guarantees the displayed output precision. Any additional test that is constant with the required truth value throughout this box holds at the lift as well. If $k\notin2vK$ both axes again fail in the specified ball. The constant has value $k$, the unsloped linear contribution $\delta T$ has value greater than $k$, and among the remaining nonconstant terms the quadratic has strictly lowest value in $2vK$.

The condition permits algebraically independent coefficients. For instance in the immediate pair constructed in the [degree-bound example](UNBOUNDED_POLYNOMIAL_ANCHOR_DEGREE.md) take $B=S^{-1}$, $c=t^{-1}$, $U=tX_1$ and $V=U+S X_2$ with the independent $X_i$ used there. Then $v(1+U^8)=0$ and $v(\delta)=14v(S)>-1$. The lift lives over the two retained coefficients at a genuinely nonstandard scale. This provides a two-parameter witness for compatible tests in this branch; converting arbitrary such two-parameter diagrams to a lower solution would use a separate transfer input.

## Keeping upper slope information

Suppose an upper point supplies $m=y/(z-1)$ in the indicated slope ball. Taking $U=V=r$ and applying the explicit lift over $K(m)^h$ retains that upper slope exactly. It preserves every specified lower test depending only on $m$, as well as the defining equation, the slice at the replacement and the just-proved output values. In a fine-immediate extension over a henselian defectless base, the [one-generator transfer argument](NONDENSE_LINEAR_FRACTIONAL_ANCHORS.md#from-a-lower-center-to-the-slope) brings this diagram back to $K$. The slope center $m_0$ was computed at $(r,r,1,0)$, which is **not** a solution for $c\ne0$.

For a generic witness, tests coupling $U,V,z,y$ can demand finer precision than the box above, and the two coefficients can lie outside the cancellation range. The open issue is to achieve cancellation and satisfy arbitrary coupled tests at the same time. The strict endpoint and the failure of both axis choices give ways to check proposed extensions.
