# Shared torus monomial congruences with polynomial digit probes

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and name $t$. Let $x\in(K^\times)^d$ satisfy a Presburger condition on $v(x)$ with visible parameters. In addition impose finitely many rows
\[
                         x^{M_i}-a_i\in s_iO,
            \qquad M_i\in\mathbb Z^d,\quad a_i,s_i\in K .
\]
The exponent rows are fixed syntax, with arbitrary sharing among the variables. A zero $s_i$ imposes equality. Add finite constant-coefficient tests on Laurent polynomials in $x$ with coefficients rational in independent fixed-box variables $z$. As in the [rational digit theorem](RATIONAL_DIGIT_TESTS_WITH_UNIT_DENOMINATORS.md), there is a common denominator in the $z$ variables with integral coefficients and unit values throughout the fixed box. Coefficients of the numerators can be arbitrary Laurent field parameters.

**Omission has an effective existential definition with all visible parameters free.** The reduction preserves the hypotheses of the rational digit theorem. The [torus valuation theorem](FINITE_DIGITS_ON_MOVING_TORUS_CELLS.md) covers the Laurent-polynomial case without monomial congruences and previously gave the separate-unit-pivot and exact-monomial cases. Here the same torus variables may occur in every row, and every tolerance may have a different unbounded depth.

## Split the rows into multiplicative neighborhoods

A zero exponent row checks $1-a\in sO$ directly. Equality to zero is impossible on the torus. For $s\ne0$ and $a\in sO$, the congruence reduces to the linear valuation condition $M\cdot v(x)\ge v(s)$. Keep it in the Presburger guard. Every remaining nontrivial row has $a\ne0$ and either $s=0$ or $v(a)<v(s)$.

Write $M=g u$ with $g>0$ the gcd of its entries and $u$ primitive. Write $g=q e$ for a $p$-power $q$ and $e$ prime to $p$. Put $y=x^u$ and expand the visible scalar as $a=\sum_{j<q}t^j a_j^q$. Orthogonality of the $q$ value classes shows that the finite row requires
\[
 j+qv(a_j)\ge v(s)\quad(0<j<q),\qquad
 v(y^e-a_0)\ge\lceil v(s)/q\rceil.
\]
For equality the off-zero slots must vanish and $y^e=a_0$. Discard a branch as soon as an off-zero slot fails. On the surviving finite branch $v(a)=qv(a_0)$ by $v(a)<v(s)$. Define the positive relative depth $D=\lceil(v(s)-v(a))/q\rceil$. The remaining condition is $y^e/a_0\in U_D$, where $U_D=1+t^D O$. Use $U_\infty=\{1\}$ in the exact case.

If $a_0$ has no $e$th root, no such $y$ exists: $U_D$ consists of $e$th powers by simple Hensel lifting. Existence of a root is equivalent to $e\mid v(a_0)$ and the leading residue of $a_0$ lying in $(\mathbb F_p^\times)^e$; these tests and their complements are existentially expressible. If $c^e=a_0$, the remaining permitted values are exactly
\[
                     y\in\bigcup_{\zeta\in\mu_e(\mathbb F_p)} c\zeta U_D .
\]
Indeed, a unit whose $e$th power lies in $U_D$ has residue an $e$th root of unity and, after division by that residue, belongs to $U_D$. On $1+tO$ the $e$th power preserves the value of a nonzero displacement from $1$, by the binomial expansion. All field $e$th roots of unity are the displayed constants. The same union works for equality. This step uses no precision-dependent enumeration of roots or residue classes.

## Eliminate a coordinate without changing the shallower rows

Normalize all active rows as above and expand the finite coset choices. On each branch the rows now have the form $x^{u_i}\in c_i U_{D_i}$ with $u_i$ primitive. Select an exact row first if there is one; otherwise select a row of largest **relative depth after normalization**. Complete its primitive exponent to the first row of a unimodular integer matrix. The associated monomial automorphism of the torus makes the selected coordinate $w=x^{u_i}$. Write $x'$ for the other torus coordinates. Replace $w$ by its prescribed constant $c_i$ for equality, and otherwise put
\[
                          w=c_i(1+\delta Z),\qquad Z\in O,
                          \qquad v(\delta)=D_i .
\]
Every value in the selected coset is realized. The original guard on valuations becomes a Presburger guard on $v(x')$, using $v(w)=v(c_i)$.

Another normalized row in the new coordinates has the form $w^j (x')^m\in c_l U_{D_l}$. On a finite selected branch $(1+\delta Z)^j\in U_{D_i}\subseteq U_{D_l}$, even for negative $j$. Thus the row is **exactly** equivalent to $(x')^m\in (c_l/c_i^j) U_{D_l}$ independently of $Z$. On an exact selected branch the same substitution of $c_i$ is immediate, including for other exact rows. This proves equivalence in both directions with a genuinely free new integral variable whenever required.

If $m=0$, check membership of the constant and discard this row. Otherwise its entries may now have a common factor; **renormalize** before the next selection. A finite coset $a'U_D$ with $a'\ne0$ is the additive congruence modulo $a'\delta_D O$ for any visible or witnessed scale of value $D$. Thus the preceding scalar normalization applies at every stage. Each selection reduces the number of torus coordinates by one. With no active rows, use the rational digit theorem on the remaining torus valuation cell and fixed boxes.

Under the substitutions, each old Laurent monomial becomes a Laurent monomial in $x'$ times a visible scalar and an integer power of $1+\delta Z$. Clear negative powers with a fixed common exponent across the probes. The new denominator is the old denominator times a power of $1+\delta Z$. Both are integral and everywhere units on the augmented fixed box. The numerator may retain arbitrary visible coefficients as allowed. Exact substitutions require no new denominator in the box variables.

For a field formula, name the unique Cartier coordinates, pick any witnessed $e$th root after its existence test, and take **all** its finite translates in the branch union. The list of cosets is independent of this choice. Positive finite depths are represented by nonzero scalars of the required valuation, whose Presburger relations have existential field descriptions; every such representative yields exactly the same unit group. Consequently nonexistence is certified by the conjunction of all branch omissions with any valid choices of roots and scales. Failed parameter conditions and their complements were explicit. No universal search over a choice of unknown scale or moving ball center is introduced.
