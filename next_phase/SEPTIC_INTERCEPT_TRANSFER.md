# Deep affine tests on the wild septic slope

Use the fine-immediate henselian fields and the characteristic-two septic in the [slope calculation](WILD_SLOPE_CANCELLATION.md#both-coefficient-values-can-stay-fixed-even-when-independent). Write $H=K(U,V)^h\subseteq E$, $b=B^2$, $v(B)=-N<0$, $T=z-1$, $m=B(1+U^8)$, and $J=y-mT$. Assume $U,V$ integral, $v(m)=-N$, $k=v(c)<0$, $N+2k>0$ and $v(\delta)>k$ for $\delta=b(U+V)^{16}$. The septic is exactly
$$
 F(T)=c+\delta+\wp(J),\quad F(T)=(m+\delta)T+m^2 T^3+b(1+V^{16})(T^4+T^5)+b(T^6+T^7),\quad \wp(J)=J^2+J .
$$

## The chart and its metric

On the disc $2v(T)>N$, including zero, the linear term gives
$$
       v(F(T)-F(T'))=v(T-T')-N .
$$
Indeed the difference of any degree-$i$ term, $i\ge3$, divided by $T-T'$ has value at least $-2N+(i-1)\min(v(T),v(T'))>-N$. The linear coefficient has value $-N$. In any henselian field containing the coefficients, $F$ maps this disc onto $2v(e)>-N$. For nonzero $e$, divide $F(eW/(m+\delta))-e$ by $e$; its reduction is $W-1$ and Hensel lifts. The metric identity gives uniqueness.

Take any $a_0\in H$ with $2v(c+\delta+\wp(a_0))>-N$ and let $T_0\in H$ be the corresponding chart root. In particular $a_0=0$ always works here. On $v(J-a_0)>0$ the possible $T$ form exactly the disc $v(T-T_0)>N$. In one direction use the metric and $v(\wp(u))=v(u)$ for $v(u)>0$. In the other direction invert $\wp(J-a_0)=F(T)-F(T_0)$ uniquely in the positive ideal by Hensel. Differences thus satisfy $v(J-J')=v(T-T')-N$ throughout the disc.

## Finite tests at any precision

For each $\lambda\in H$ of value $>-N$ (including zero), put $P_\lambda=J+\lambda T$. The distance between two $P_\lambda$ values is again the $T$-distance minus $N$. Its image over a henselian field is the entire disc $v(P_\lambda-a_0-\lambda T_0)>0$. For a desired displacement $q$ of positive value solve
$$
 F(T_0+x)-F(T_0)=\wp(q+\lambda x).
$$
The constant has value $v(q)$, the linear coefficient $F'(T_0)+\lambda$ has value $-N$. At the predicted input value $v(x)=N+v(q)$, the additional quadratic term $(\lambda x)^2$ has value greater than $v(q)$. Every nonlinear Taylor term from $F$ also has value greater than $v(q)$: after dividing by $x$ its lower bound is $-2N+(i-1)\min(v(T_0),v(x))>-N$ for each original degree $i\ge3$. Scaling and Hensel give the lift; for $q=0$ use $x=0$.

Consequently every finite list of comparisons involving distances $v(T-d_i)$ and $v(P_{\lambda_j}-h_j)$, with centers in $H$, can be matched **exactly** over $H$ at any upper point of this disc. This includes Boolean combinations, exact zeros, and precisions larger than every standard integer. A center outside its projected image has constant distance throughout that disc. Each center inside it has an $H$-valued inverse by the preceding calculation and its distance is a $T$-distance minus $N$. Include $T_0$ among the resulting centers. If the upper $T$ is not itself a center, choose a nearest one and match the leading term of the difference with an element of $H$ using immediacy. This approximates $T$ strictly beyond all of the finitely many center distances, which suffices; no density is needed. Invert the chart at the resulting $T\in H$. All tests on the unchanged $U,V$ persist. This proves a class-wide arbitrary-depth statement, including tests on slopes different from $m$. The slope restriction and the $H$-centered intercept disc are hypotheses.

Already a **single quadratic test purely on $J$** defeats every simultaneous dimension drop in a compatible immediate field, even on the disc with $a_0=0$. [Construction and one-coefficient repairs](SEPTIC_COMPATIBLE_DIMENSION_OBSTRUCTION.md)

## Moving one coefficient by a measured amount

There is also a quantitative way to keep $V$ and the actual $J$ fixed. Work on the same linear chart, now with $v(J)>0$. Suppose $U'$ is integral with $v(U'-U)\ge\ell>0$ and
$$
                     \mu=\min(16\ell-2N,\ 8\ell+k)>k .
$$
Form $m',\delta',F'$ with $U'$ in place of $U$ (here $F'$ denotes the new polynomial). Then $v(m')=-N$, $v(\delta')>k$, and there is a unique new chart solution with the prescribed $J$. It satisfies
$$
          v(T'-T)\ge N+\mu,\qquad v(y'-y)\ge\mu .
$$
Indeed $v(T)=N+k$. At the old $T$ the residual error of the new equation is
$(\delta'-\delta)(1+T)+(m'-m)T+(m'-m)^2T^3$. The coefficient changes have values at least $16\ell-2N$ and $8\ell-N$ respectively. This bounds the error below by $\mu$, and the metric identity gives the first output estimate. Use $y'=m'T'+J$ for the second. The lift is in $K(U',V,J)^h$. For example, if the tests permit replacing $U$ by a specified $K$-rational function of $(V,J)$ this costs at most two transcendental parameters. Additional tests on the outputs persist if their values are stable at the displayed bounds. The bounds alone do not provide such a rational approximation for every system.
