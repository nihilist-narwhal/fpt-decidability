# Two consecutive Frobenius coefficients in a characteristic-two quintic

Let K be the henselian defectless lower field of the [quintic test](RANK_ZERO_QUINTIC_TWISTS.md), E a henselian fine immediate extension, and w the indicated coarsening. Put Q=2ᵐ with m≥1. Assume the required monomials and their compatible dyadic roots lie in K. For the affine equation
$$
\wp(y)=b(z+U^Qz^3+z^5)+c,\qquad \wp(y)=y^2+y,\quad B=-w(b)>0,\quad c\in K,
$$
**every point with w(U) ≥ 4B/(7Q) lies in the fine henselization of a field on at most two scalars over K**. The same conclusion holds at any point with Qw(U)+3w(z+1) ≥ B. Infinite value is allowed at zero. The [lower curve-transfer input](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) then transfers all finite coupled tests. The proof uses neither visibility nor algebraic independence of the parameters.

## Algebraic reduction

First consider the exact equation in three scalars
$$
\wp(Y)=bH^5+(dU^Q+eU^{Q/2}+f)H+aU+c. \tag{1}
$$
Here b,d,e are nonzero, and a,b,d,e,f belong to a perfect subfield of K. In the application the subfield generated over the prime field by all dyadic roots of b suffices. There is no restriction on c beyond c∈K. Every transformation below is rationally invertible over K. Replacing a square term M² on the right by M translates the ordinate by M.

For Q≥32 put $C=((dU^Q+eU^{Q/2}+f)/b)^{1/4}$. This is a polynomial in U. Writing H=S+C, the quintic and linear terms combine to bS⁵+bCS⁴. Every exponent in C is divisible by four, so two square removals replace bCS⁴ by
$$
 (bC)^{1/4}S=b^{1/4}
 \big[(d/b)^{1/16}U^{Q/16}+(e/b)^{1/16}U^{Q/32}+(f/b)^{1/16}\big]S .
$$
This has the form (1) with Q divided by 16, the same b,a,c, and updated d,e,f. The two higher coefficients stay nonzero. Iteration reaches one of Q=2,4,8,16.

* **Q=8 or Q=16.** Make the same change H=S+C, which needs only that Q/2 is divisible by four. For Q=8 write C=c₂U²+c₁U+c₀. Reducing the three terms of bCS⁴ separately gives
  $$
  \wp(Y')=bS^5+(bc_0)^{1/4}S+
  [(bc_2)^{1/2}S^2+bc_1 S^4+a]U+c.
  $$
  For Q=16 write C=c₄U⁴+c₂U²+c₀. The corresponding coefficient of U is
  $$
    (bc_4)^{1/4}S+(bc_2)^{1/2}S^2+a
  $$
  and the pure S-terms are the same. Both displayed coefficients of U are nonzero polynomials in S.
* **Q=4.** Set A=(d/b)¹ᐟ⁴U, E₁=e(b/d)¹ᐟ², a₁=a(b/d)¹ᐟ⁴, and H=S+A. The right side becomes
  $$
  (S+A)(bS^4+E_1A^2)+fS+(a_1+f)A+c.
  $$
  Put V=√b S²+√E₁ A, so A=(V+√b S²)/√E₁. Write g=a₁+f and η=√b/√E₁. After this substitution the quadratic coefficient in S is η(V²+g), with square root √η(V+√g). One square removal gives
  $$
  \wp(Y')=[V^2+f+\sqrt\eta(V+\sqrt g)]S+
     (V^3+gV)/\sqrt{E_1}+c.
  $$
  The coefficient of S is monic of degree two.
* **Q=2.** Put A=√d U, j=e/√d, g=a/√d, n=√b and m₁=√(jn). The right side is bH⁵+HA²+(jH+g)A+fH+c. Substitute A=T+nH²+m₁H. The H⁵ terms cancel since n²=b, and the H³ terms cancel since m₁²=jn. The sole pure quadratic term is (jm₁+gn)H². Removing its square leaves
  $$
  \wp(Y')=[T^2+jT+f+gm_1+\sqrt{jm_1+gn}]H+gT+c.
  $$
  The coefficient of H is again monic of degree two.

Thus each terminal equation has form wp(Y′)=P(T)S+G(T)+c with P a nonzero polynomial. When P(T)≠0, retaining T,Y′ recovers S by division and the inverse transformations recover the original point. When P(T)=0, T is algebraic over K and so is Y′. Both lie in K: a henselian defectless field admits no proper finite immediate extension, and each subextension inside the fine immediate E is immediate. Only S is needed. These algebraic conclusions require no valuation bound on U,H,Y.

## Applying the reduction

Write h=z+1. First expand the original equation and remove the square terms bh⁴, $bU^Q h^2$ and $bU^Q$ as many times as their displayed exponents permit. Precisely, the pure fourth power in h peels twice, the mixed square once, and the pure Qth power in U peels m times. This gives the exact formula
$$
\wp(Y)=bh^5+bU^Q h^3+
       (bU^Q+\sqrt b U^{Q/2}+b^{1/4})h+b^{1/Q}U+c. \tag{2}
$$
The formula works also for m=1. Put u=w(U), v=w(h). If Qu+3v≥B, the mixed cubic $R=bU^Qh^3$ is coarse integral. Choose c₀ in the lower field matching its nonpositive t-adic residue digits, so R−c₀ is zero or fine positive. The unique zero or fine-positive solution of wp(ε)=R−c₀ lies in K(U,h)ʰ for the fine valuation. Apply (1) to the witness with ordinate Y+ε and c replaced by c+c₀. The field on at most two terminal scalars contains U,h in its fine henselization, hence also the specified ε and the original y. This includes R=0.

Otherwise Qu+3v<B. Suppose now Qu≥4B/7. The variables here are nonzero. The inequalities
$$
 4v<4(B-Qu)/3\le Qu,\qquad
 4v<3B/4,\qquad 4v<(B+Qu)/2,\qquad 2v<Qu
$$
follow from the displayed bounds on Qu and v. In (2) move the pure U-term and c to the known side. The inequalities say that bh⁵ is strictly below each other h-dependent term, respectively the three linear terms (in the order $bU^Q$, $b^{1/4}$, $\sqrt b U^{Q/2}$) and the cubic. Normalize h by its lower-field value monomial and the equation by the value scale of bh⁵. The residual equation in the normalized h has a nonzero fifth-power derivative at the unit witness. The [two-stage simple-root observation](HIDDEN_QUINTIC_UNITS.md) recovers h in the fine henselization of K(U,Y), and the first shifts recover y,z. This proves the closed bound, including points at equality.

For Q=16, the more detailed [transition-rectangle analysis](QUINTIC_TRANSITION_RECTANGLE.md) gives the lower uniform threshold 15B/544. The pointwise integral-cubic criterion here is independent of that threshold. The argument gives no general conclusion where Qu<4B/7 and Qu+3v<B.
