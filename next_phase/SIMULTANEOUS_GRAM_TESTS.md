# Shared witnesses for several quadratic forms over finite Laurent quotients

Fix an odd prime $p$, put $O=\mathbb F_p[[t]]$ and $R_N=O/t^NO$ for $N\ge1$. For symmetric matrices $A_i$ of size $m$ and $C_i$ of size $r$, a common Gram representation is a single matrix $Y$ over $R_N$ satisfying $Y^tA_iY=C_i$ for every $i$. When $r=1$, each target is a scalar. The following statements allow all source and target coefficients to vary. The [one-form criterion](ODD_QUADRATIC_REPRESENTATION_ALL_RANKS.md) gives a separate test for arbitrary rectangular targets when there is only one unimodular source form.

## Square representations with one unimodular target

Suppose $r=m$ and $A_1,C_1$ are invertible. For each $i\ge2$ set $T_i=A_1^{-1}A_i$ and $U_i=C_1^{-1}C_i$. Bars denote reduction modulo $t$.

**Criterion.** Enumerate the matrices $X_0$ over $\mathbb F_p$ satisfying $X_0^t\bar A_1 X_0=\bar C_1$. There is a common Gram representation if and only if one of these matrices lifts to a solution of the linear system
\[
                         T_iX=XU_i\qquad(i\ge2).
\]

A common representation $X$ is invertible by its first Gram equation, and substitution gives each intertwining relation. Conversely, a lift of a listed residue matrix is invertible. Put $E=C_1^{-1}X^t A_1X$. This operator is self-adjoint for $C_1$ and reduces to the identity. Each $T_i$ is self-adjoint for $A_1$, and each $U_i$ is self-adjoint for $C_1$. Thus
\[
     X^t A_1 X U_i=X^t A_1 T_iX=U_i^t X^t A_1 X,
\]
so $E$ commutes with every $U_i$. Take a power $p^b\ge N$. In characteristic $p$, $E^{p^b}=I+(E-I)^{p^b}=I$. Therefore $P=E^{(p^b-1)/2}$ satisfies $EP^2=I$, is self-adjoint for $C_1$, and commutes with each $U_i$. The corrected witness $Y=XP$ has first Gram matrix $C_1$ and still intertwines every pair of operators. Its $i$th Gram matrix is $C_1 U_i=C_i$.

This gives complementary existential tests in the named standard Laurent field, uniformly in a free modulus $z\in tO\setminus\{0\}$ and the input matrices for each fixed list of sizes. The positive test guesses $Y$. For the negative test enumerate all residue matrices over the fixed finite field. For each one, either its residue Gram test fails or its linear system with $X=X_0+tZ$ is insoluble modulo $z$. Smith reduction over the valuation ring certifies the latter existentially. Explicitly, include $zI$ as extra columns to turn a congruence into an integral linear equation and guess invertible row and column operations yielding a diagonal matrix. At least one transformed right-hand entry must fail divisibility by its corresponding diagonal entry. For a zero row it must be nonzero. These tests are existential in the project's valued-field language. Extra witnesses for the inverses defining $T_i,U_i$ can be taken modulo $z$. All residue cases form a finite conjunction. The variable exponent in the proof of $EP^2=I$ is absent from the test. This proves the decision consequence for the standard field at all standard depths under the standing existential-decision hypothesis. Rectangular embeddings need separate treatment because the Gram equations then determine compressions, and in general do not imply intertwining.

## A rank condition for every rectangular target

Let $k$ be the number of forms and $r\ge1$. For $0\ne\lambda\in\mathbb F_p^k$ consider the rank of $A_\lambda=\sum_i\lambda_i\bar A_i$.

**Theorem.** If each such rank is at least $h=2kr+1$, every $k$-tuple of symmetric $r\times r$ targets is simultaneously represented at every depth. The residue witness can be chosen with surjective Gram differential. In particular every failure forces an explicit residue pencil member of rank at most $2kr$.

First solve over $\mathbb F_p$. Having chosen $j<r$ columns $v_a$, keep the $d=kj$ covectors $\bar A_i v_a$ independent. The pairings of the next column with the previous ones cut out an affine space $L$ of dimension $m-d$. On $L$ one has $k$ diagonal target equations in a vector $v$. On its direction space every nonzero pencil member has rank at least $h-2d$, since restricting a bilinear form by codimension $d$ loses at most $2d$ in rank. Completing squares or squaring the character sum gives an upper bound $p^{m-d-(h-2d)/2}$ for the magnitude of each nontrivial quadratic character sum on $L$, with arbitrary linear and constant terms. Fourier inversion bounds the number of solutions below by
\[
             p^{m-d-k}\big(1-p^{k-(h-2d)/2}\big).
\]
Independence can fail only when $A_\lambda v$ lies in the previous covector span for some $[\lambda]\in\mathbb P^{k-1}(\mathbb F_p)$. For each such $[\lambda]$ this holds for at most $p^{m-h+d}$ vectors in the whole ambient space. Dividing both error bounds by $p^{m-d-k}$ and using $h-2d\ge2k+1$ gives a total less than or equal to
\[
       p^{-1/2}+\frac{p^k-1}{p-1}p^{-k-1}<1 .
\]
This supplies the next vector preserving independence. The process starts with the empty list.

At the completed witness the pairings of each column variation with all $kr$ covectors can be prescribed independently. Their symmetrizations give arbitrary differentials in all $k$ symmetric Gram matrices because $2$ is invertible. Lifting one digit at a time corrects each discrepancy by this same surjective linear map. This reaches all prescribed targets at any $N$. The argument extends the [residual scalar-equation rank estimate](TANGENT_QUADRATIC_TRANSFER.md) by maintaining the covectors for later columns. For two forms the sufficient bound is $4r+1$. Pencils containing a low-rank member may still represent all targets.

## Two barriers to encoding arbitrary systems by two scalar targets

**Polynomial-time reductions at fixed residue field.** At $N=1$, feasibility of any fixed number $s$ of scalar quadratic equations over $\mathbb F_p$ is in deterministic polynomial time in the number of variables and the explicit input length. Fourier inversion expresses the solution count as a sum over $p^s$ multipliers. Each summand is the exponential sum of one quadratic polynomial and can be computed exactly in polynomial time. Diagonalize its quadratic part, apply a linear shift on the nondegenerate coordinates, test whether the linear part vanishes on the radical, and multiply the resulting one-dimensional Gauss sums. For fixed $p$, arithmetic in $\mathbb Q(\zeta_p)$ has fixed degree and the integers involved have polynomial bit length. This also applies to any fixed $N$ by expanding the variables in $N$ digits and taking the $sN$ coefficient equations over $\mathbb F_p$.

Arbitrary polynomial circuit feasibility over the fixed field at depth one is NP-complete. Boolean variables satisfy $x^2=x$, and a three-literal clause is enforced by setting the product of the three falsity indicators to zero. Consequently a polynomial-time translation of arbitrary systems to just two scalar Gram equations at the same depth would imply $\mathrm P=\mathrm{NP}$. The same conclusion holds for two matrix targets of bounded column count, whose total scalar equation count is bounded. It leaves open reductions with unbounded column count or unrestricted computation time. This concerns the cost of a proposed translation and gives no lower bound for decidability of the Laurent field.

**Gadgets required to commute with finite residue extensions.** At depth one no translation to two scalar quadratic equations can preserve existence simultaneously over all finite extensions of the input residue field. Apply a putative translation to an irreducible quintic over $\mathbb F_p$. The translated variety is nonempty over the algebraic closure. Its geometric irreducible components have total degree at most four. Indeed start in affine space and intersect with each quadric in turn. A component contained in the hypersurface retains its degree, and a component meeting it properly gives components of total degree at most twice its degree by Bézout. Passing to the distinct maximal components can only reduce the bound. Thus a geometric component has a Frobenius orbit of length $d\le4$ and descends to a geometrically irreducible variety over $\mathbb F_{p^d}$. If its dimension is positive, Lang–Weil gives a point over $\mathbb F_{p^{dn}}$ for every sufficiently large $n$. A zero-dimensional component already gives a point over $\mathbb F_{p^d}$. Taking $n$ prime to five contradicts the fact that the input has points only in extension degrees divisible by five. This also applies to a fixed number $s$ of scalar quadratic equations by using an irreducible polynomial of prime degree greater than $2^s$. The extension requirement is an additional condition beyond the project's fixed-residue-field setting.
