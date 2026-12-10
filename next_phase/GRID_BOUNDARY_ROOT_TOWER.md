# A fixed boundary can force a tower of roots

Take characteristic two, $Q=2^e\ge4$, $m\ge1$ and $m<2^{v_2(n)}$. In particular when $n$ is a power of two we may take every $m$ from 1 through $n-1$. Write $w(s)=\sigma>0$ and
$$
 b_0=0,\qquad b_j=\sigma\sum_{i=1}^j Q^{-i},\qquad
 e_1=2,\quad e_{j+1}=Q^j+e_j,\qquad M=Q^m/2 .
$$
All scales $s^{b_j/\sigma}$ used below are lower constants. For an actual witness of ordinary transcendence degree $n^2$, use the usual unit guards and the $n^2$ report guards centered at **zero** at common coarse depth $\gamma=\sigma+b_m$. This lies strictly inside the intermediate range. Holding the first row and column fixed forces any finite algebraic replacement over their fine henselization to have degree at least $M$. Degree $M$ suffices. At $n=32,Q=256,m=5$ this gives $2^{39}$. Taking $m=31$ gives the sharp bound $2^{247}$ on the same grid size.

## A lower model and the point

Take a nonprincipal ultrapower of $\mathbb F_2((t))$ and a countable elementary submodel $K$ containing $t,s$ and compatible rational powers of $s$, for example the factorial monomials in the [previous construction](GRID_IMMEDIATE_WITNESS.md#an-actual-source-of-bounded-cuts). Use the canonical coarsening by the standard multiples of $v(t)$. Its ultrapower residue is the Laurent field, with the induced $t$-adic valuation. Write $k=Kw$. Choose diagonal $t$-adic units $A$ and $B_{ij}$, one $B$ for every cell except $(0,0)$, with residues algebraically independent over the countable $k$; put $B_{00}=0$. The field formed by adjoining them to $K$ is coarse Gauss with the same coarse group, and its residue is the indicated rational field over $k$. The induced $t$-adic extension is immediate since its group is $\mathbb Z$ and its residue is $\mathbb F_2$ on both fields. Composition gives fine immediacy, as does passing to the fine henselization inside the ultrapower. This provides the required immediate upper. This example deliberately has residue transcendence. Set $a=A^{Q^m}$. In particular $\bar a$ is transcendental over $k$.

For $1\le j\le m$ put $u_j=s^{b_j/\sigma} a^{e_j/Q^j}$. These are actual elements since $a=A^{Q^m}$. They satisfy $u_1^Q=s a^2$ and $u_{j+1}^Q=s a u_j$. Put $B_r(i)=\binom{i}{r}\bmod 2$. These functions are periodic modulo $n$ for $0\le r<2^{v_2(n)}$, as follows from $(1+T)^n\equiv 1\pmod {T^{2^{v_2(n)}}}$ in characteristic two. A forward difference sends $B_r$ to $B_{r-1}$ for $r>0$ and kills $B_0$. Define binary arrays
$$
   C_j(i,k)=\sum_{h=0}^{j-1}\binom{j-1}{h}B_{1+h}(i)B_{j-h}(k)
                              \pmod 2 .
$$
They vanish on the first row and column. Write $S C(i,k)=C(i+1,k)+C(i,k+1)$. Pascal's identity gives $LC_1=1$ and $LC_{j+1}=S C_j$: taking both forward differences lowers both binomial indices, while $S$ is the sum of the individual differences in characteristic two. Hence for the central board
$$
                 U_{ik}=a+W_{ik},\qquad W=\sum_{j=1}^m u_j C_j ,
$$
all terms of $L(U)^Q+s a^2+s a S W$ cancel except $s a u_m S C_m$. Its value is at least $\sigma+b_m$. The remaining product error $s W_{i+1,k} W_{i,k+1}$ has value at least $\sigma+2b_1>\sigma+b_m$ for $Q\ge4$. This proves the claimed report bounds for all cells, including wrapping ones. Every central entry is an integral polynomial in $a^{1/M}$: the exponent $M e_j/Q^j$ is an integer since $e_j$ is even. The binomial masks permit 31 successive cancellations on a grid of side length 32.

Use the actual array $X_{ij}=U_{ij}+s^2 B_{ij}$. These perturbations preserve the report guards, since their valuations are at least $2\sigma$. The original entries have transcendence degree $n^2$: the central array is algebraic over $K(a)$, $X_{00}=a$, and the other $n^2-1$ perturbation variables are independent over $K(A)$. The boundary field before henselization is $K(a,B_{ij}: i j=0,\ (i,j)\ne(0,0))$ because the central boundary is constantly $a$. Its coarse residue is
$$
                  k_0=k(\bar a,\bar B_{ij}:ij=0,\ (i,j)\ne(0,0)).
$$
The coarse residue of its fine henselization $H$ is separable algebraic over $k_0$ by [composition of henselizations](RESIDUE_CRITERION_FOR_FIXED_COORDINATES.md#from-fine-to-residue-diagrams). With the induced fine valuation, $k$ is dense in the ambient Laurent residue. There is also a version entirely in the original fine language. Use the lower scale $s^{1+(b_{m-1}+b_m)/(2\sigma)}$ for all report lower bounds and require fine units. Its coarse value is strictly between $\sigma+b_{m-1}$ and $\sigma+b_m$. All constructed solutions in this note meet these fine bounds, and the same forced-degree proof applies. The sharp *precision endpoint* below refers to the coarse formulation.

## A forced recurrence for every replacement

Let $Y$ be a unit grid with the original boundary fixed in any valued extension with compatible coarsening and the same report guards. Put $z_j=Y_{1j}+a$ along the next row, and let $D$ be forward difference, $(Dz)_j=z_{j+1}+z_j$. The top boundary differs from $a$ only by terms of value at least $2\sigma$, as does $z_0$ from zero. The top strip of reports gives, modulo terms of value at least $\gamma$,
$$
                   (Dz)_j^Q+s a z_j+s a^2\equiv0 .
$$
Indeed the corner sum differs from $(Dz)_j$ by a sum of deep boundary errors, and the product differs from $a(a+z_j)$ by a unit times such an error. Taking successive differences preserves the error bound. Put $d_j=(D^j z)_0$. The initial relation is $d_1^Q\equiv s a^2$. Subsequent ones are $d_{j+1}^Q\equiv s a d_j$ for $j\ge1$. For every $1\le j\le m$ the depth $\gamma$ is strictly larger than $\sigma+b_{j-1}$. Induction therefore forces $w(d_j)=b_j$ and, setting $r_j=(d_j/s^{b_j/\sigma})w$ for the residue,
$$
                 r_1^Q=\bar a^2,\qquad
                 r_{j+1}^Q=\bar a\,r_j,\qquad
                 r_m^{Q^m}=\bar a^{e_m}.
$$
Here $e_m=2+Q+\cdots+Q^{m-1}$ with the sum after 2 empty when $m=1$. Because $Q\ge4$, $e_m/2$ is odd. The last equation and Bézout's identity force $\bar a^{1/M}$ into the coarse residue field. Its degree over $k_0$ is exactly $M$ since $\bar a$ is an independent variable there. This degree persists over $Hw/k_0$, which is separable algebraic. The fundamental inequality now forces degree at least $M$ for any finite valued extension of $H$ supplying the replacement. In particular $H$ alone cannot realize the report guards with this boundary.

Conversely $H(a^{1/M})$ contains the entire central array. Use it on the interior and put back the original boundary values. The boundary discrepancies are of value at least $2\sigma$, so the resulting array again meets all coarse guards. This extension has degree at most $M$, hence exactly $M$, and it is fine immediate inside the chosen upper. The obstruction is to retaining the boundary in its own henselization and gives a lower bound on any algebraic remedy. It does not rule out an algebraic remedy.

There is a one-anchor formulation with extra **lower-defined input guards**. Keep only the raw cell $Y_{00}=a$ and ask that the other cells on the top row and the first cell on the next row agree with $Y_{00}$ to depth $2\sigma$ (fine bounds using $s^2$ also work at the actual fine-unit perturbations). These affine comparisons hold at the original point. They are exactly the boundary information used by the strip argument. Over $K(a)^h$ the residue $\bar a$ is still an independent variable over $k$ before the separable residue henselization. Thus the same degree $M$ is necessary; the central grid with its constant boundary realizes these tests over the degree-$M$ field. Here the extra input comparisons are part of the finite diagram. With report tests alone the preceding lower bound is for the fixed full boundary.

## A different pair of coordinates avoids the extension

On the **central** array the highest top-strip difference is an exact monomial:
$$
            (D^m z)_0=s^{b_m/\sigma}a^{e_m/Q^m}.
$$
Indeed $C_j(1,k)=B_j(k)$ and $D^m B_j=0$ for $j<m$, while $D^m B_m=1$. This also gives a sharp precision limit for fixed boundaries when $n$ is a power of two and $m=n-1$. At any strictly higher guard depth the forced recurrence would give a nonzero leading term for $D^n z$, whereas $(1+T)^n=1+T^n=0$ on the cyclic row. For arbitrarily high demands it suffices to weaken them to a level strictly between $\sigma+b_{n-1}$ and $2\sigma$ first, or use the original demand itself if already below $2\sigma$. Equivalently, the recurrence only needs its errors of value strictly above $\sigma+b_{n-1}$, which is also true of the boundary perturbations. The constructed board attains the last possible coarse depth for this fixed boundary. On the actual perturbed array the same normalized difference $u=(D^m z)_0/s^{b_m/\sigma}$ differs from $a^{e_m/Q^m}$ by value at least $2\sigma-b_m$. This $u$ is a rational function of the original grid, using $a=X_{00}$.

Choose integers $h,k'$ with $(e_m/2)h+Mk'=1$. The unit $u^h a^{k'}\in K(a,u)$ approximates $a^{1/M}$ to that same accuracy, since integral powers and inversion on units preserve positive accuracy. Evaluate the central polynomials at this approximant. Their integral coefficients preserve the accuracy. Put back $X_{00}=a$ literally and adjust the entry at $(1,m)$ so that the normalized $m$th difference is exactly $u$: its coefficient in the unnormalized difference is one, and $m<n$. This last change also has value at least $2\sigma-b_m$, by comparison with the actual difference on $X$. All inputs approximate $X$ to at least $2\sigma-b_m$. Both $Q(2\sigma-b_m)$ and $\sigma+2\sigma-b_m$ exceed $\gamma$ since $b_m<\sigma/(Q-1)$ and $Q\ge4$. Thus **the two chosen functions can stay fixed and the entire replacement is rational over them** for the stated report demands. If the full boundary is also desired, adjoin $u$ to $H$ and restore its other boundary entries, which alters the indicated difference only through $(1,0)$; restore the difference last.

One may instead keep **one derived function** $v_*=u^h a^{k'}$ while letting the raw $a$ move. Build the central grid using $a'=v_*^M$ and $v_*$ as its chosen $M$th root. Its boundary is exactly $a'$ and its normalized $m$th top difference is $v_*^{e_m/2}$ by the exact monomial identity. Evaluating the *same rational function* on this replacement returns $v_*^{(e_m/2)h+Mk'}=v_*$. Thus all reports and the one-anchor formulation's affine input comparisons hold in the rational field $K(v_*)$, with this function literally fixed. This statement permits $Y_{00}$ to move. Keeping $Y_{00}=a$ instead has the degree cost just proved. Both conclusions concern the specified finite tests.

There is a lower solution to the original report guards without any anchors: perform the same central construction with $a=1$ in $K$. The construction proves neither a failure of joint transfer nor a general two-function theorem for other points. It exhibits unbounded costs for a specific choice of coordinates and a rational alternative for the same family. At fixed $Q$ increasing $m$ and $n$ brings the obstructed depths arbitrarily close to $Q\sigma/(Q-1)$ on the normalized rank-one scale.

## The same obstruction with all canonical coarse directions hidden

There is a second realization with the same sharp algebraic degree and all $n^2$ directions hidden from the project's canonical coarsening $w$. This version uses the fine report guards at the midpoint described above. Take in the ultrapower a slow scale $r=[t^{j!}]$ and a faster scale $s=[t^{(j!)^2}]$, including both and the required rational monomials in the countable elementary $K$. Let $q$ be the coarsening by the convex hull of $v(r)$. Then $q(s)>0$. The completion of $Kq$ for the induced valuation embeds in the ultrapower residue and is uncountable. Indeed the thresholds $Nv(r)$ are cofinal in this convex subgroup, so countable saturation realizes coherent residue approximations along these thresholds, uniquely in the residue. Binary series in positive powers of $rq$ distinguish uncountably many limits. Its coarsening by the standard integers still has residue $Kw$, since a completion element can be approximated from $Kq$ beyond its own value plus $v(r)$. [Alternate-coarsening completion argument](THREE_HIDDEN_SEPTIC_TEST.md#an-actual-laurent-theory-lower-field)

Choose $A,B_{ij}$ as $q$-unit lifts of independent induced-valuation units in that completion over the countable $Kq$. The $q$-Gauss argument now gives fine immediacy and unchanged canonical coarse residue for the generated rational field. The point field therefore has zero canonical coarse residue transcendence degree, also after its fine henselization. The normalized top-strip calculations work with $q$ in place of $w$ because $q(s)>0$ and the new $\bar a$ and perturbation residues have the same independence over $Kq$. The midpoint fine guards imply the forced $q$-depth strictly above $q(s)+b_{m-1}^{q}$, where $b_j^q=q(s)\sum_{i=1}^jQ^{-i}$. Conversely all the constructed solutions meet the fine midpoint guards since they achieve the strictly larger $q$-depth $q(s)+b_m^{q}$. Thus the lower model, full ordinary dimension, fixed-boundary degree obstruction and rational two-function rescue coexist even when the canonical residue detects none of the input dimension. In this version the exact endpoint computation is made at the alternate coarsening.
