# Differential rank and fixed fibers of the periodic grid

Use characteristic two, $Q=2^e\ge2$, a nonzero lower constant $s$ of positive value, and indices modulo $n$. For the polynomial map $F:\mathbb A^{n^2}\to\mathbb A^{n^2}$ write
$$
 F_{ij}=(x_{ij}+x_{i+1,j}+x_{i,j+1}+x_{i+1,j+1})^Q+s x_{i+1,j}x_{i,j+1}.
$$
On the torus the ordinary differential always has rank $n^2-n$. For $n\ge3$ the map itself is generically finite. Its generic inseparable degree is $2^n$ for odd $n$ and $Q^n$ for even $n$. There is a corresponding fixed-target descent on an open set. The zero fiber, in contrast, contains affine spaces of unbounded dimension as $n$ increases.

## Ordinary differential on every coordinate stratum

Index the vertices of the antidiagonal $d$ by $x_{d,i}=x_{i,d-i}$ in this section. The mixed edge of the row originally indexed $(i,j)$ is $y_{d,i}=x_{d,i}x_{d,i+1}$ with $d=i+j+1$. Thus the row denoted by $(d,i)$ here is the original $F_{i,d-i-1}$. The other corners occupy positions $(d-1,i)$ and $(d+1,i+1)$. On the torus
$$
       dF_{d,i}/(s y_{d,i})=d\log x_{d,i}+d\log x_{d,i+1}.
$$
Each cycle contributes rank $n-1$ and one logarithmic scaling direction. At a point with zeros the ordinary differential on the **whole ambient space** is still easy to compute. A nonzero edge gives the same incidence relation among its two nonzero endpoints; the rows within each path of nonzero vertices have rank one less than the number of vertices on the path. An edge with exactly one zero endpoint gives only that zero vertex's differential with a nonzero coefficient. An edge with two zero endpoints contributes nothing. Thus on a mixed cycle the rank is the number of nonzero vertices minus the number of their runs, plus the number of zero vertices adjacent to a nonzero one. An all-zero cycle has rank zero. This calculation also covers the two parallel edges for $n=2$.

## Odd side length

Assume $n$ is odd. The $n$ edge products on an antidiagonal generate a rational subfield with independent generators. In fact successive ratios recover all vertices from one anchor $x_{d,0}$ and $n-1$ edge products; the last edge recovers the anchor's square. Equivalently,
$$
          x_{d,i}^2=
          \frac{y_{d,i}y_{d,i+2}\cdots y_{d,i+n-1}}
               {y_{d,i+1}y_{d,i+3}\cdots y_{d,i+n-2}} .
$$
Hence adjoining all the original anchors has purely inseparable degree exactly $2^n$: before taking their squares the anchors and the tree products on all the cycles form a transcendence basis giving the entire rational function field by the displayed recursion. The output is rational over the edge field. There $F_{d,i}=s y_{d,i}$ plus a sum of $(Q/2)$th powers of the indicated rational monomials.

For $Q\ge4$ the edge-coordinate Jacobian is exactly $sI$ everywhere on the torus. For $Q=2$ it is generically invertible: at the point where all edges equal one the determinant of $sI$ plus the corner-term matrix is a monic polynomial in $s$ over $\mathbb F_2$. It cannot vanish because $w(s)>0$ makes $s$ transcendental over $\mathbb F_2$. Thus the edge-field extension over the output function field is finite separable. This proves the odd inseparable degree assertion. For $n=1$ the original map is simply $x\mapsto s x^2$.

## Even side length

For even $n\ge4$ use $n-1$ spanning-path edge products per antidiagonal and set $z_d=x_{d,0}^Q$. The omitted edge is a Laurent monomial in the tree edges since the product of the even edges equals the product of the odd ones. Each vertex is a monomial in tree edges times $x_{d,0}^{\pm1}$. Thus the original rational function field is purely inseparable of degree exactly $Q^n$ over the field of these new independent coordinates. The output is in this field.

Tree-edge derivatives of the corner terms vanish there, while
$d(x_{d,i}^Q)=x_{d,i}^Q\,d\log z_d$: the signs $\pm1$ agree in characteristic two. The edge-product part of the Jacobian has full column rank on the $n-1$ tree edges per antidiagonal. Its one left relation on each cycle is summation after division by $y_{d,i}$, by logarithmic differentiation of the even/odd product equality. Applying these relations to the full differential leaves a cyclic $n\times n$ matrix on $d\log z_d$. Its row $d$ has entries
$$
 \begin{array}{c|ccc}
 &d-1&d&d+1\\ \hline
 d &\displaystyle\sum_i\frac{x_{d-1,i}^{Q}}{y_{d,i}}&
    \displaystyle\sum_i\frac{x_{d,i}^{Q}+x_{d,i+1}^{Q}}{y_{d,i}}&
    \displaystyle\sum_i\frac{x_{d+1,i+1}^{Q}}{y_{d,i}} .
 \end{array}                                                     \tag{1}
$$
Nonvanishing of its determinant is necessary and sufficient for the whole quotient Jacobian to be invertible at a torus point.

To see that the determinant is not the zero Laurent polynomial, put $i_d=-d\pmod n$. Select the diagonal contribution $x_{d,i_d}^Q/y_{d,i_d}$ in every row. In any competing term its vector of Laurent exponents modulo $Q$ would identify the two endpoints of the selected denominator edge on each cycle. For $n\ge3$ those endpoints specify the edge uniquely. After the denominators have been fixed, the numerators must select the same vertices. Row $d$ cannot supply the desired numerator on cycle $d-1$, since its index $i_d$ differs from $i_{d-1}$. It cannot supply the desired numerator on $d+1$, since $i_d+1\ne i_{d+1}$ for $n>2$. The diagonal choice was therefore unique. The quotient map is generically separable and dominant, proving the claimed generic degree of inseparability. At $n=2$ all four plaquette sums coincide and the edge products occur in equal pairs; there are only two distinct outputs, so generic finiteness fails.

## Exact transfer statements

For a prescribed output in $K^{n^2}$, suppose a torus upper witness is at an invertible point of the quotient Jacobian. Its quotient coordinates define an isolated point with finite separable residue extension over $K$ (equivalently use the Jacobian criterion for a zero-dimensional étale fiber). Each original coordinate is then algebraic over $K$. In a fine-immediate pair with henselian defectless lower field $K$ is relatively algebraically closed in the upper field, so the original witness itself is in $K$. Thus every additional guard on this point is preserved. For odd $n$ and $Q\ge4$ this proves the assertion on **the whole torus** at every fixed lower target. For even $n\ge4$, (1) gives the pointwise test. Generic finiteness also gives a nonempty open target set with finite fibers on the entire affine source by localization of the finite-type coordinate algebra.

There is an independent arbitrary-size sufficient condition for tests of output *values*. Write $L_{ij}$ for the four-corner sum. If the two summands of every tested output have unequal values, or tie without cancellation of their leading terms, preserving the leading terms of the vertices and all $L_{ij}$ preserves the leading terms of the tested outputs. The case where both summands vanish is included by preserving exact zeros. Since these are finite lists of affine forms, the [simultaneous affine elimination](FROBENIUS_BLOCK_SELECTION.md#arbitrary-arity-with-separated-frobenius-blocks-in-the-guards) supplies a single lower tuple. One may add any affine leading-term guards or tests on products of the quantities preserved. This uses the fine valuation in a fine-immediate pair. A coarse-value comparison also certifies a fine strict inequality when the coarse values differ. If only coarse leading residues are compared, any surviving fine-level tie still needs the stated check.

Finally, let $I$ be an independent set in the cyclic row graph, with $|I|=\lfloor n/2\rfloor$ for $n\ge2$. Put $x_{ij}=a_i$ for all $j$ when $i\in I$ and $x_{ij}=0$ otherwise. Every corner sum is zero and every mixed product is zero, so these points form a lower-defined linear copy of $\mathbb A^{|I|}$ in $F^{-1}(0)$. Pull any finite valued-field diagram in $|I|$ scalars back to these coordinates, requiring the displayed row identities as guards. Upper realizability and lower realizability are exactly the corresponding notions for the original diagram. Consequently a uniform theorem for **arbitrary additional guards on every zero-fiber point, for all $n$**, is equivalent to full finite existential transfer for the pair. The rank computation cannot by itself provide that theorem. This equivalence does not apply to a fixed restricted list of output-value tests.

The [exact combinatorial checker](scripts/grid_differential_checks.py) verifies cycle ranks on all supports for small sizes and the uniqueness calculation for even side lengths through 32.
