# The lower coalescing ray at B/40

In the characteristic-two positive quintic chart at \(u=B/40\), every point with \(\bar X=1\) and \(0<r=\nu(X+1)<1/4\) lies in a fine henselization on at most two scalars over the lower field. Here \(\nu(D)=-1\). The only ray left by the first projected derivatives has \(\nu(J)=1/2+3r/2\). The two possible leading terms in the \(R=X+1\) derivative there are the derivatives of \(D^5 R J^4\) and \(D^3 R^7\). The argument below treats their cancellation. [Initial envelopes](QUINTIC_B40_RESIDUE.md)

## The first cusp coordinate

Write
\[
 B_0=1+X^5,\quad K=D^{1/2}J,\quad A=K/B_0,\quad S=B_0^3/K^2,\quad Z=S+1.
\]
Then \(B_0=A^2 S,\ K=A^3 S\), and \(l=\nu(A)=r/2\) lies in \((0,1/8)\). The residue of \(B_0/R\) is one. Cancellation of the preceding derivative gives \(\overline{K^4/B_0^6}=1\), so \(\bar S=1\). The auxiliary equation \(X^5=1+A^2S\) has a simple root at \(\bar X=1\).

Put \(G=1+A^5S^2\) and define
\[
 C=D^3 X^2 A^{14}S^4,\qquad Q=D^{5/2} A^{15}S^5,\qquad L=D^2X^{-2}A^6S^2G^2.
\]
Up to an explicit Artin–Schreier translation, the J-column becomes
\[
 C Z^3 + Q Z^2 + L Z
 +D^{3/2}(X^{16}A^9 S^3+X A^7 S^2)
 +D\,[B_0 X^{-1}(B_0+A^5S^2)+A^3S(G/X+X^9)]
 +D^{1/4}X. \tag{1}
\]
For example the entire scale-\(D^3\) packet before translations is \(D^3X^7 A^{12}S^4 Z^2\). Expanding \(X^7=X^2(1+A^2 S)\) and \(S=1+Z\) leaves the cubic and a square with root \(D^{3/2}XA^6 S^2 Z(1+A)\). The complete shifts from the published J-column, and the identities below, have been checked in the rational function field \(\mathbb F_2(D^{1/32},X,A)\), eliminating \(S=(1+X^5)/A^2\). [Exact identity check](scripts/quintic_b40_lower_ray.py)

Write \(z=\nu(Z)>0\), allowing infinity. Only the following weights can lead in (1):
\[
 -3+14l+3z,\qquad -2+6l+z,\qquad -3/2+7l .
\]
The quadratic lies strictly above the lower of the cubic and linear weights. At their crossover \(z_0=1/2-4l\) the gap is \(5l\), and its slope is intermediate. The D-packet has weight at least \(-1+3l\), strictly above \(-3/2+7l\). The first, second and third weights lead successively, with the last crossover at \(z_1=1/2+l\).

For a strict cubic or linear minimum use the normalized Z-derivative. At \(z_1\) use that linear derivative again. For \(z>z_1\) use the normalized A-derivative of the unique initial term \(D^{3/2} X A^7S^2\). The auxiliary X-equation reduces to \(X^5=1\) through these scalings. All units in the leading coefficients reduce to one and have zero derivative along the normalized input coordinates after the auxiliary variables are recovered. This gives the required simple system, retaining the other coordinate and the shifted ordinate. At \(z=z_0\) the cubic and linear terms tie strictly below the pure term. Their Z-derivative is nonzero unless \(H=Z+E\) has \(\nu(H)>z_0\), where
\[
 e_0=D^{-1/2}A^{-4},\qquad E=e_0X^{-2}G/S,\qquad CE^2=L .
\]

## The second center

The identity \(CZ^3+LZ=C(H^3+EH^2)\) combines with the quadratic in (1). Two exact cancellations are needed:
\[
 CE+Q=D^{5/2}A^{10}S^3,\qquad
 QE^2+D^{3/2}(X^{16}A^9S^3+XA^7 S^2)=D^{3/2}X^{-4}A^7S^2Z .
\]
The coefficient of \(H^2\) can now be simplified with the auxiliary relation
\[
 S=S^2+SH+e_0 X^{-2}+e_0X^{-2}A^5S^2 ,
\]
which follows by multiplying \(S=1+H+E\) by \(S\). Set
\[
 M=D^{5/4}A^5 S(S+D^{-1/4}A^{-2}/X)H .
\]
Adding \(M^2+M\) to (1) leaves
\[
\begin{aligned}
 &(C+D^{5/2}A^{10}S^3)H^3+D^2 A^{11}S^4X^{-2}H^2
 +D^{3/2}X^{-4}A^7S^2H+M\\
 &\quad+D\,[A^3SX^9+B_0 X^{-1}(B_0+A^5S^2)+A^3S G B_0 X^{-6}]+D^{1/4}X . \tag{2}
\end{aligned}
\]
For \(h=\nu(H)>z_0\), the only possible leading terms in (2) are \(CH^3\) and \(D A^3S X^9\). Their weights \(-3+14l+3h\) and \(-1+3l\) meet at \(h_*=(2-11l)/3>z_0\). The other cubic coefficient is higher by \(1/2-4l\). The quadratic and linear weights at \(h_*\) exceed the common weight by \(1/3+2l/3\) and \(1/6+l/3\), respectively. Their slopes 2 and 1 place them above the lower envelope throughout. The coefficient of \(H\) in \(M\) has still higher weight, by at least \(1/4-2l>0\) relative to the displayed linear coefficient. Each remaining pure term has weight strictly above \(-1+3l\).

For \(h\le h_*\) recover H with its cubic derivative. At equality the pure term has zero derivative in that coordinate. For \(h>h_*\), including \(H=0\), recover A with the derivative of its odd power 3. In either case use the two auxiliary equations \(X^5=1+A^2S\) and \(S=1+H+E\). After substituting value monomials for the chosen input coordinates, they reduce to \(X^5=1\) and \(S=1\) since \(\nu(E)=z_0>0\). Their Jacobian in \((X,S)\) is invertible and the derivatives of these reduced equations in the normalized input coordinate vanish. The surface derivative thus gives a simple system even if the leading terms of the surface equation cancel in value. The two-stage Hensel argument recovers the original coordinates using the inverse substitutions and ordinate shifts. [Hensel argument](TWO_HIDDEN_POSITIVE_SHELLS.md)
