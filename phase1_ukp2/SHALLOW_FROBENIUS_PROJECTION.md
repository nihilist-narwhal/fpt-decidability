# Transfer by projection onto a Frobenius power

Fix any standard \(q=p^s\), \(s\ge1\), and a positive base precision \(M\). Over the integral base consider
\[
 F(X,W)=P(X,W)^q+H(X),\qquad
 P=W^p+A(X)W-B(X),\qquad H=\sum_{j\in J}c_j^q X^j ,
\]
where \(J\) is finite, \(j\ge1\), \(p\nmid j\), and the displayed coefficients are nonzero. Terms of \(H\) with exponents divisible by \(q\) and coefficients in \(K_1^q\) can first be collected into \(B\) with the appropriate sign. For \(q>p\), exponents divisible by \(p\) but not by \(q\) are outside the stated support. A perturbation vanishing at precision \(M\) throughout the chosen base box may be discarded.

At an integral upper witness with \(x\ne0\) set \(n=v(x)\) and define
\[
 D(n)=\min_{j\in J}\{qv(c_j)+(j-1)n\},\qquad
 L(n)=\min_{i\ge1,\ f=A,B}\{v(f_i)+(i-1)n:f_i\ne0\}.
\]
An empty second minimum is infinity. Suppose the minimum for \(D(n)\) occurs once and
\[
                 q\big[\max(n,M-D(n))+L(n)\big]\ \ge\ M. \tag{1}
\]
Then \(F\equiv0\bmod B_M\) transfers by one application of T15. The result holds at arbitrary ordered-group rank and even when \(n\) is outside the base group. If \(n\notin\Gamma_1\) uniqueness is automatic by purity, since a tie puts a nonzero integer multiple of \(n\) in \(\Gamma_1\). The case \(x=0\), or more generally \(x\in K_2^q\), already lies on the required chart and needs neither hypothesis.

## Why the witness enters the chart

From the common \(q\)-basis write \(x=\sum_{r<q}t^r x_r^q\), set \(x_*=x_0^q\), and write \(z=v(x-x_*)\). Distinct value cosets modulo \(q\Gamma_2\) make \(z\) the largest possible value of \(v(x-y)\) for \(y\in K_2^q\). Assume it is finite. Then \(z\ge n\) and \(z\notin q\Gamma_2\).

For every displayed exponent \(j\),
\[
 v(x^j-x_*^j)=(j-1)n+z\ \notin q\Gamma_2 .
\]
If \(z>n\), the first binomial term has this value because \(p\nmid j\), and all higher terms have strictly greater value. Here \(n=v(x_*)\in q\Gamma_2\). If \(z=n\), the zeroth component has value strictly greater than \(n\); the difference has value \(jn\notin q\Gamma_2\) because \(j\) is coprime to \(q\). Multiplying by \(c_j^q\) preserves the nonzero value coset. Uniqueness of the minimum gives \(v(H(x)-H(x_*))=z+D(n)\notin q\Gamma_2\). Since \(H(x_*)\in K_2^q\), this is the exact distance in valuation to the nearest \(q\)-th power. The upper congruence itself approximates \(H(x)\) by \(-P(x,w)^q\) at precision \(M\), hence \(z+D(n)\ge M\).

For \(f=A,B\), the polynomial difference formula gives \(v(f(x)-f(x_*))\ge z+L(n)\). Integrality of \(w\) and (1) now give \(v(P(x,w)^q-P(x_*,w)^q)\ge M\). Both terms of the original row have therefore been preserved at the required precision while keeping \(w\) fixed.

Substitute \(X=T^q\). The identity on this chart is
\[
 F(T^q,W)=\left(W^p+A(T^q)W-B(T^q)+\sum_j c_j T^j\right)^q .
\]
The integral upper witness is \((T,W)=(x_0,w)\). T15 transfers the displayed monic degree-\(p\) row at the base precision \(\lceil M/q\rceil\). Returning \(X=T^q\) recovers precision \(M\). The proof uses the valuation of the original witness only to enter the chart. The base point obtained by T15 may have another valuation. The chart has a polynomial parameter and the proof has no restart or induction on \(s\).

## A family covering every witness and a boundary check

Take \(H=c_1^q X+\sum_{j>1}c_j^q X^j\) with \(v(c_j)>v(c_1)\), still with \(p\nmid j\). If the nonconstant coefficients of \(A,B\) have value at least \(l\ge0\), then \(D(n)=qv(c_1)\), \(L(n)\ge l\). The base inequality \(q(M-qv(c_1)+l)\ge M\) suffices on the **entire integral box**, for any degrees of \(A,B\) and every \(s\). The other exponents of \(H\) can vary freely under the displayed conditions. More generally (1) is a finite piecewise-linear test in the input order and also handles tame monomials of higher order at a critical residue point.

In the launchpad's polynomial-section obstruction, \(p=q=2\), \(A=t^{2K}\), \(B=X\), \(c_1=t^{2K}\), \(c_3=t^{6K}\), \(M=20K\), in its notation for compatible base scales. Thus \(D=4K\), \(L=0\), and \(2(M-4K)=32K\ge M\). **Every** upper witness transfers by the chart. The obstruction to a polynomial \(W=A_0(X)\) at the original input still holds. This transfer moves the input and solves the resulting bivariate row, which is exactly what bounded existential transfer permits.

Condition (1) controls a real loss. In characteristic two take \(F=(W^2-X+t^3)^2+t^4X\), \(M=7\), \(x=t^3\), \(w=0\). The upper residual has value 7, but its projected input is zero and the residual there has value 6 at the same \(w\). This refutes automatic preservation of precision by projection outside the bound.

## Ties in degree below the characteristic

There is a second whole-box result where several mixed terms may tie and even the ordinary derivative may vanish at the residue point. Let \(H\in K_1^q[X]\) be integral of degree \(1\le d<p\) with leading coefficient \(c_d^q\). Take the same lower bound \(l\) for nonconstant coefficients of \(A,B\). It suffices that
\[
                 q\big(M-qv(c_d)+d l\big)\ge d M .
\]
In particular a unit leading coefficient suffices at every precision. Expand at the actual projection \(x_*\), with increment \(u=x-x_*\). The Hasse coefficients \(H^{[i]}(x_*)\) are all in \(K_2^q\). The nonzero terms for \(1\le i\le d\) have distinct nonzero value classes \(i z\bmod q\Gamma_2\), since the order of the nonzero class of \(z\) in this group is a power of \(p\) and is at least \(p\). Thus each term has value at least \(M\) at any witness, including the top term of value \(qv(c_d)+dz\). It follows that \(q(z+l)\ge M\), giving the same transfer as above. This argument also works witnesswise when \(d\) is strictly less than the order of the class of \(z\), even for \(d\ge p\). The unit-leading version handles every polynomial of degree below \(p\) over the subfield of powers, with unrestricted integral \(A,B\).

## Next obstruction

At a tie, the leading differences of two mixed powers can cancel. For example in characteristic three take \(q=3\), \(H=X+X^2\), \(x=1+t\). The zeroth projection is 1 and the difference has value 2, whereas the individual terms have value 1. The degree-below-characteristic theorem handles this example. For larger degrees the next target is a residue-polynomial criterion for the first nonvanishing Hasse term that determines both the distance to a power and the cost of moving the input. A separate obstruction at \(s>1\) is a mixed exponent divisible by \(p\), for which the leading difference can itself have value in \(q\Gamma\). General additive rows may also contain lower powers of \(W\) outside the displayed outer Frobenius.

The [exact polynomial verifier](../notes/verify_shallow_frobenius_projection.py) constructs 720 witnesses over three primes at six prime powers, checks the projected row and its exact chart identity, and reproduces the cutoff-7 failure.

## Transfer once an affine power chart is reached, with arbitrary target coefficients

Suppose a witness of the original row can be placed at full precision on \(X=c+uT^q\) for integral base \(c,u\) and integral \(T,W\). Here \(H\) may be any integral base polynomial. This hypothesis also holds if the witness is within \(B_M\) of such an input, since all original coefficients are integral. Expand \(H(c+uT^q)=\sum_{r=0}^{q-1}t^r h_r(T)^q\) over the common base power basis. The \(h_r\) are integral base polynomials: the exponents of \(T\) are divisible by \(q\), and an integral scalar has integral components by the distinct value cosets and discreteness. For finite positive \(M\) the exact predicate on this chart is
\[
 v\big(P(c+uT^q,W)+h_0(T)\big)\ge \lceil M/q\rceil,\qquad
 v(h_r(T))\ge\lceil(M-r)/q\rceil\quad(1\le r<q).
\]
Omit automatic guards. Use the joint univariate base disk pin (L2/L3) on the guard polynomials, so every input on that disk still satisfies them. Substituting its affine parameter into the first row keeps it monic of degree \(p\) with only a linear perturbation in \(W\). Apply T15, undo both substitutions and use the displayed coset identity to recover the original precision. This proves transfer on any reached translated or twisted chart, even if some nonzero slots survive as guards. The remaining geometric question is whether a suitable base chart contains a sufficiently accurate witness.
