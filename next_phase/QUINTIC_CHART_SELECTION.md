# A two-chart rule for a repeated face with a transverse unit coefficient

The most difficult [transition endpoint](QUINTIC_TRANSITION_ENDPOINT_RAY.md) contains a repeated factor whose residue gives no simple-root lift. The rule here chooses charts from the exponents and the coefficient of this factor. On the class below its integer measure goes from $qk$ to $1$ to $0$, regardless of how precisely a witness follows the repeated root. The measure counts the order of the constant term in the coefficient variable of the repeated factor; zero denotes a completed chart. This is a local theorem about a specified shape of equation.

## Recognizing the shape

Work in the same characteristic-two fine-immediate Hahn setup, with lower monomials $s^a$ and the project's conditional two-scalar transfer input. Set $a=s^{-M}$ and $b=s^{-N}$, where $M=N+L$ and $N\ge2L>0$. Let $r,q\ge2$ be powers of two, $r\mid q$, $m\ge1$ with $m\equiv1\pmod r$, and $k\ge2$ even. Let $H,C$ be rational functions over a perfect coefficient field of trivial coarse valuation, both regular and nonzero at zero. Consider
$$
 \wp(Y)=aA^m\left[A^{qk}+(1+A)(H(A)V)^q\right]^r+b C(A)V+c+R,\qquad w(A),w(V)>0 . \tag{1}
$$
Here $c$ is lower and integral. First take $R=0$. For a nonzero remainder the two explicit comparisons below suffice. Given a repeated face $A^{qk}+B(A)V^q$ with unit $B$, the test is whether $B/(1+A)$ has the indicated rational $q$th root regular at zero. Over an effective perfect coefficient field this is a polynomial factorization or Frobenius test. The integers and the relative pole scales in (1) can be read off the presentation. Finding such a presentation from an arbitrary Artin–Schreier surface is a separate problem.

The [endpoint ray](QUINTIC_TRANSITION_ENDPOINT_RAY.md) is the instance
$$
 (m,k,q,r)=(1,4,2,2),\quad (M,N,L)=(90,85,5),\quad
 H=(1+A)^3,\quad C=(1+A)^{-4}.
$$
Its reduction to (1) includes a controlled nonzero $R$. For the exact family $R=0$, the theorem allows unbounded $q,r,k,m$ subject to the displayed divisibilities.

## Which chart to take

Write $t=w(A)$, $v=w(V)$, and $d=m+qkr$. In a projection, scale each nonzero unknown by its lower monomial to a unit. A simple derivative in the resulting residue equation recovers the original variable by coarse Hensel and the induced residue-field lifting argument. Retain the other variable and the current ordinate. The product of a normalized unit variable with a unit regular function of $A$ reduces using the value of that function at zero, since $t>0$.

1. **Compare three monomials.** Their valuations are $-M+dt$, $-M+mt+qr v$, and $-N+v$. If the lower-scale term $bC(A)V$ leads or ties, use the $V$ derivative; the competing terms have zero derivative in $V$. If exactly one of the first two leads, use the $A$ derivative; its exponent $d$ or $m$ is odd. A failed test forces $v=kt$, $(d-k)t<L$, and $H(A)V/A^k$ of residue one. Indeed the derivative at the tie is the sum of the two unit terms divided by normalized $A$, up to the common nonzero odd exponent in the residue field. The residue field has unique roots of powers of two.
2. **Divide at the predicted contact.** Put $G=1+H(A)V/A^k$. The main term becomes exactly $a A^d[A+(1+A)G^q]^r$. The constant term in the repeated bracket has changed from $A^{qk}$ to $A$. This strict decrease uses the first-order factor $1+A$. It does not depend on the next value $g=w(G)>0$. If $G=0$ retain $A,Y$ and invert the coordinate change. Otherwise the next chart is prescribed by comparing $qg$ with $t$ as below.
3. **At $qg=t$, take the bracket as coordinate.** Set $D=A+(1+A)G^q$, so $A=(D+G^q)/(1+G^q)$. Its denominator is a unit and $w(D)\ge t$. An exact AS shift given below changes the power $D^r$ into a term with simple fiber exponent $r+1$ plus a strictly smaller term. This chart terminates. At $qg\ne t$ one of the simpler projections below already terminates.

The rule requires no choice of approximating sequence and no search for a sufficiently close lower point. At a failure of the residue test it specifies a rational chart from the displayed coefficients, not from extra digits of the unknowns.

## Proof of the exits

Write $h=C/H=h_0^2+A h_1^2$. This decomposition follows from the basis $1,A$ over squares of the rational function field of a perfect coefficient field. Both $h_i$ are regular at zero: the two summands have different parities of $A$-order, so negative orders could not cancel. Moreover $h_0(0)\ne0$; $h_1$ may vanish. After the first change $bC(A)V=b A^k h(A)(1+G)$. Peel its square $b A^k h_0^2$ by an ordinate shift, leaving
$$
 a A^{d+r}+a A^d(1+A)^r G^{qr}
   +b A^{k+1}h_1^2+b A^k h G.
 \tag{2}
$$
The peeled square root is an additional term of valuation strictly above $-N+(k+1)t$. More generally every peeled $r$th power below whose unscaled root factors are integral has resulting valuation at least $-M/r\ge-M/2>-N+(k+1)t$. Indeed $d-k\ge1+3k$ and $(d-k)t<L$, so $(k+1)t<L/2\le(N-L)/2$. Replacing an $r$th power $Q^r$ by $Q$ is exact via the telescoping AS shift. These estimates also allow the integral constant $c$.

- If $qg<t$, only $a A^d(1+A)^rG^{qr}$ and $b A^k hG$ can lead. The first has simple normalized $A$ derivative. At a tie the second has simple $G$ derivative while the first has zero $G$ derivative.
- If $qg>t$ and $(d-k)t+(qr-1)g\ge L$, retain $A$ and move all terms independent of $G$ to the known side. Of the remaining terms the linear $G$ term leads or ties the term of degree $qr$, hence its derivative succeeds. If the inequality fails, then $(d-k+r-1)t<L$ because $g>t/q$ and $r-1/q>r-1$. Thus $aA^{d+r}$ is strictly below the pure term $bA^{k+1}h_1^2$ in valuation and below the $G^{qr}$ term. Only the pure $A^{d+r}$ term and the term linear in $G$ can lead. Their derivatives in $A$ and $G$, respectively, give the exits, taking $G$ as the unknown at equality.
- If $qg=t$, write the main term as
  $$
   a\frac{A^{d-1}D^{r+1}}{1+G^q}+
   a\frac{A^{d-1}G^qD^r}{1+G^q}.
  $$
  The second summand is a displayed $r$th power because $r\mid(d-1),q$. Its AS shift leaves a term above the bound just proved. Among the two lower terms only $bA^khG$ can lead, since $g=t/q<t$. At $D=0$ retain $G$ and the shifted ordinate. Otherwise the first summand has nonzero normalized $D$ derivative when it leads or ties: $d-1$ is even and $A/s^t$ is a unit at the actual point, even when $w(D)=t$. In this projection the competing term has zero $D$ derivative on reduction since $k$ is even and $h$ reduces to $h(0)$. If the linear $G$ term strictly leads, instead retain $D$. The rational expression for $A$ has zero derivative in $G$, and the factor $G$ gives a simple root.

The finitely many changes are invertible at the points where used; the specified terminal scalars therefore recover every original coordinate in their fine henselization. This gives the conditional finite-test transfer.

## Checking a perturbation and the limits of the rule

An acceptable $R$ must satisfy two tests, as regular congruences on the actual normalized chart, so that vanishing also holds for reduced derivatives.

- Before the first change it must have valuation strictly above the minimum of the three comparison terms, uniformly in the normalized unit variables near the residue being tested.
- On a failed first test substitute $V=A^k(1+G)/H$. For polynomial dependence on $G$, require every coefficient in the resulting $R$ to have valuation strictly above $-N+(k+1)t$ uniformly after normalizing $A$. Unit denominators in normalized $A$ are allowed. After the last substitution use $A/s^t=(D/s^t+G^q/s^t)/(1+G^q)$, integral and a unit at the actual point. This preserves that congruence. When all pure-$A$ terms are moved to the known side, each remaining error has an extra factor $G$, hence lies strictly above $bA^k hG$ even at large $g$.

For a specified finite Laurent-polynomial expansion with monomial scales, termwise inequalities in each of these tests can be decided by linear comparisons, subdividing valuation regions if needed. The [endpoint error analysis](QUINTIC_TRANSITION_ENDPOINT_RAY.md) verifies both conditions there. A gap between the values of two evaluated functions alone is insufficient for this purpose.

The hypothesis on $B$ cannot simply be replaced by “$B$ is a nonconstant separable unit.” For $B=1+A^j$ with $j$ odd and $j>qk$, the same division gives the bracket $A^j+(1+A^j)G^q$. Its constant-term order has strictly **increased**, even though $B'\ne0$. Taking $A=s^t$ and $G=s^{jt/q}$ realizes simultaneous leading cancellation on both charts for small positive rational $t$ satisfying $(d-k)t<L$. In the perfect subfield $\mathbb F_2((s^{\mathbb Q}))$ a choice of lower constant $c\in\mathbb F_2$ cancels the constant Hahn coefficient of the right side and realizes an AS witness: sum successive inverse Frobenius powers of its negative part, and successive Frobenius powers of its positive part. These sums are Hahn-summable by their strictly receding extrema away from the respective fixed cutoffs. This tests failure of the proposed order comparison; another chart may still transfer the point.

### Frozen cross-tests

The class above was specified before its two independent comparison examples were disclosed. The $U^{32}$ separated example with $B=128,u=1$ starts from a cubic/linear balance in a normalized unit variable. That displayed balance does not supply (1)'s positive $A,V$ and transverse repeated factor. A later residual equation has derivative $V^2(1+VJ)^2$ in $V$, which still vanishes at $VJ=1$. A further coefficient expansion settles the chosen slope. The frozen rule did not predict those earlier changes. [Completed independent test](QUINTIC_32_INDEPENDENT_TEST.md) The characteristic-three example $\wp(y)=s^{-27}(-U^{27}h^6+h^{11}+C h^{12})$ fails the characteristic-two hypothesis for both $C=0$ and $C=t$. Neither comparison establishes completeness of this selector beyond its stated class.

After the independent tests, a different change of variables resolved the increasing-order examples in a specified exact family at every prime. [Multiplicity decrease via the Euclidean algorithm](REPEATED_FACE_TORIC_DECREASE.md)
