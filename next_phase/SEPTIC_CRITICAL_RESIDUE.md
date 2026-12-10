# Two affine tests at the critical slope can force a quadratic extension

This is a second obstruction on the same septic. The [strict-chart theorem](SEPTIC_INTERCEPT_TRANSFER.md) assumes $2v(T)>N$ and a positive intercept disc about an accessible center. At the critical scale there are two affine tests in $(z,y)$ over the retained coefficients which cannot be realized in their henselization. This example needs only the canonical coarsening.

Use the same countable lower field, coarse valuation $w$, positive coarse scale $S$, and a shared-$2$-basis upper with three diagonal fine units $\theta,\phi,\chi$ of independent residues over $k=Kw$, as in the [strict-branch construction](SEPTIC_COMPATIBLE_DIMENSION_OBSTRUCTION.md#the-point-and-the-test). Here set
$$
 U=S\theta^2,\quad V=S\phi,\quad h=U/S,\quad B=S^{-4},\quad b=B^2,\quad c=0,\quad m=B(1+U^8).
$$
Impose the septic and the two lower-field guards
$$
 v(T-S^2)\ge 3v(S),\qquad v(y-mT-h)\ge v(S),\qquad T=z-1 .
$$
These are affine in $z,y$ when $U,V$ are fixed. Write $T=S^2(1+S D)$ and $Y=y-mT$. The guards make $D$ finely integral and give $Yw=hw$. In the notation of the [chart polynomial](SEPTIC_INTERCEPT_TRANSFER.md#the-chart-and-its-metric), $\wp(Y)=F(T)+\delta$. After substitution this right side has coarse residue $\bar D^2+1$. Indeed $mT+m^2T^3$ with leading coefficients $S^{-4},S^{-8}$ contributes $D^2+SD^3$. The quartic term contributes 1, and the terms involving higher powers of $T$, the coefficient corrections involving $U,V$, and $\delta$ have positive coarse value. Thus
$$
                  \bar D^2=\bar h^2+\bar h+1,qquad
                  \bar D=\bar\theta^2+\bar\theta+1 .
$$
For $H=K(U,V)^h$, $Hw$ is separable algebraic over $k(\bar\theta^2,\bar\phi)$, by coarse Gauss valuation and composition of henselizations. It cannot contain $\bar\theta$. Therefore *no* point of $H$ meets the two tests, independently of the slope used in an attempted construction.

For an upper witness take $D=h+\theta+1+S^2\chi$ and prescribe $T=S^2(1+SD)$. In the substitution above the difference $F(T)+\delta-\wp(h)$ has fine value at least $v(S)$: all discarded terms are integral multiples of $S$ when $h,\theta,\phi,\chi$ are fine units. Hensel solves for $Y-h$ of at least that fine value. This is a witness of transcendence degree three because $U,V,D$ recover $\theta,\phi,\chi$ up to a finite algebraic extension. Omitting $S^2\chi$ gives the same guards in $H(\theta)$, a purely inseparable quadratic inside the original upper, necessarily fine-immediate. Thus two is the exact minimum algebraic degree for these two guards. By comparison the [quadratic test on the strict chart](SEPTIC_COMPATIBLE_DIMENSION_OBSTRUCTION.md) excludes every algebraic repair compatible with the upper, and gives lower-field solutions after some retained data are released.
