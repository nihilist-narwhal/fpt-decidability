# The shallow quintic collision for $B/44<u<B/40$

Work in the [collision chart](QUINTIC_COLLISION_CHART.md) with $B/44<u<B/40$, $\rho=B/8-5u$, $0<2\rho<u$. Write $k=b^{-1/8}U^{-5}$, $F=1+k$, $Q=b^{1/4}U^{10}D$, $G=1+U(1+R)$ and $T=(Q+G)/F$. On the surviving chart $w(R)=\rho$ and $R/k$ reduces to one. Every witness in this interval transfers its finite fine-valued tests, assuming the project’s two-scalar transfer input. We first reduce to $w(T)\ge u-2\rho$, then resolve that entire range, including equality and $T=0$. The fine/coarse lifting principle is the same as in the linked note.

## Newton support after removing the leading term of $R$

Put $E_1=R+k$. Its value exceeds $\rho$. In the two-variable Laurent expansion in the linked note substitute $R=E_1+k$, then replace every monomial $b^aU^i E_1^h$ with even $i,h$ by its square root repeatedly via AS shifts. The exact resulting support is listed below. A row gives $(i,h)$ for each coefficient $b^a$.

| $a$ | $(i,h)$ |
|---|---|
| $1$ | $(35,4),(35,5),(37,0),(37,1),(37,2),(37,3)$ |
| $3/4$ | $(27,0),(27,1)$ |
| $1/2$ | $(17,0),(17,1),(17,2),(18,1)$ |
| $7/16$ | $(15,2),(16,1)$ |
| $3/8$ | $(13,0)$ |
| $5/16$ | $(11,0)$ |
| $1/4$ | $(7,0),(7,1),(8,1),(9,0)$ |
| $1/8,3/32$ | $(3,0)$ in each case |
| $1/16,7/256$ | $(1,0)$ in each case |

For direct verification, an input monomial $(a,i,n)$ contributes $(a-(n-h)/8,i-5(n-h),h)$ whenever $\binom nh$ is odd. Divide all entries by two while the last two are even, and cancel equal triples in pairs. The [exact support checker](scripts/quintic_shallow_support.py) verifies these steps and the following vertex comparisons.

Write $x=\rho/u\in(0,1/2)$ and $y=w(E_1)/u>x$. A table entry has value $i-a(40+8x)+hy$ in units of $u$. For $y<1/2$, subtract the value of $(1,35,4)$. Every difference for the other triples is nonnegative at the three vertices $(0,0),(0,1/2),(1/2,1/2)$ and strictly positive at at least one, so $(1,35,4)$ is strictly lowest in the open triangle. On $y=1/2$, precisely $(1,35,4)$ and $(1,37,0)$ are lowest for $0<x<1/2$, by the same affine comparison at the endpoints. For $y>1/2$, the unique minimum is $(1,37,0)$, since all $h$ are nonnegative. The same holds for $E_1=0$.

Both competing $U$-exponents are odd. Retain $E_1$ and the shifted ordinate. The normalized equation therefore recovers $U$ by a simple root except when $w(E_1)=u/2$ and $E_1^2/U$ reduces to one. On this sole surviving branch the $P$ identity below, with $P=E_1/F$, implies $w(T)>u-2\rho$: in $k^2T/F=P^2+UF(1+P)$ the two leading terms cancel.

## Exact chart

From the cubic in the preceding note one gets $\wp(Y)=A(Q^3+M Q)+c$, where $A=b^{1/4}U^4$, $M=G^2+U^2D$, and $D=k^2 Q$. Thus $A U^2D Q=U^{-4}Q^2$; shift its square root to leave $U^{-2}Q$. Put $H=Q+G=F^2Q+(1+R)^2$, using $G=(1+R)^2+D$. The identity $Q^3+G^2Q=H^3+GH^2$, together with $G=(1+R)^2+D$, gives $G=((1+R)/F)^2 +k^2H/F^2$. Substitution $H=FT$ and one more square shift by $\sqrt A(1+R)T$ leave
$$
 \wp(Y')=A F T^3+\left[\sqrt A(1+R)+U^{-2}/F\right]T+
 U^{-1}(1+R)/F+c .
$$
Here the last constant comes from an additional shift of the square $U^{-2}(1+R)^2/F^2$ in $U^{-2}Q$.

Set $P=(R+k)/F$. Since $R^2+U(1+R)=k^2Q$ and $Q=(FT+(1+R)^2)/F^2$, direct multiplication gives
$$
 P^2=UF(1+P)+ k^2 T/F,\qquad 1+R=F(1+P).
$$
These identities are valid throughout the shallow chart. Write $U=s^u X$, $j=B/16-u=3u/2+\rho/2$ and $\alpha=u/2$.

## From the threshold to the first balance

Let $t=w(T)\ge u-2\rho$. The displayed equation gives $w(P)\ge\alpha$, so write $P=s^\alpha V$. If $t$ is finite let $T=s^t J$. The auxiliary equation for $X$ reduces to $\bar X=\bar V^2$ when $t>u-2\rho$, and at equality to $\bar X=\bar V^2+\bar X^{-10}\bar J$. Both equations have unit $X$-derivative; $V$ need not be a unit at equality. Here $k=s^\rho X^{-5}$. For $t<j$, the unique lowest term is $A F T^3$, of pole weight $4j-3t>j>u$. The main linear term has weight $2j-t$, the extra linear term has weight $2u-t$, and the constant has weight at most $u$. Retain $V,Y'$ and recover $X,J$ by the two normalized equations. The cubic has reduction $\bar X^4\bar J^3$ with zero $X$-derivative and nonzero $J$-derivative, including at the threshold equality.

## At and beyond the balance

Suppose $t\ge j$, allowing infinity. Since $j>u-2\rho$, $V$ is a unit. Set $T=s^j X^{-1}(1+H)$, so $H$ is integral. The combined cubic and main linear term is exactly
$$
 s^{-j}XF\,[H^3+H^2+P(1+H)] .
$$
The other linear term has pole weight at most $2u-j$ and the constant at most $u$. Both lie strictly below $C=j-\alpha=u+\rho/2$. From the auxiliary equation,
$$
 XF-V^2=XF P+s^{-u} k^2 T/F .
$$
The right side is divisible by $s^\alpha$ on the entire integral chart, since $2\rho+j-u>\alpha$. Shift the ordinate by $s^{-j/2} V H$. This replaces $s^{-j}V^2H^2$ by its square root of pole weight at most $j/2<C$. The remaining quadratic has weight at most $C-2w(H)$. The pure term $s^{-j}XF P$ has weight $C$ and normalized reduction $\bar V^3$, using $\bar X=\bar V^2$ and $\bar F=1$.

If $H$ is a unit, only the cubic leads, and its normalized derivative in $H$ is nonzero. If $w(H)>0$, the quadratic and the mixed $P H$ term are strictly below $C$. The only possible leaders are now the cubic of weight $j-3w(H)$ and the pure odd term at $C$. When the cubic leads or ties, retain $V$ and the last ordinate and recover the scaled $H$ by its simple cubic derivative. When the pure term strictly leads, retain $H$ and the last ordinate and recover $V$ by its nonzero derivative after using the auxiliary $X$-pivot. This also handles $H=0$. All reductions are regular in the normalized variables since $X,F$ are units and the auxiliary equation gives the stated quadratic divisibility as a rational identity. Reversing the shifts gives the original point.
