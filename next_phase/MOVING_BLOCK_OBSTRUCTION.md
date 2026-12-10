# Every original coordinate can be forced to move

There is a smooth affine threefold over an elementary model of \(\mathbb F_2((t))\) and one three-hidden-parameter witness with the following properties.

* Every finite diagram of the witness over the lower field specializes jointly back to that field.
* Fixing **any one of its four displayed coordinates** prevents even the defining equation from having a solution in a fine-immediate replacement of transcendence degree at most two. This excludes all six choices of a pair, including algebraic immediate extensions of the corresponding retained henselization.
* An invertible change on the threefold gives three free affine coordinates. Any two of those may be held fixed during a finite-diagram dimension drop.

The construction works in every dimension \(d\ge2\) and characteristic \(p\). It concerns the choice of coordinates for dimension reduction. The underlying variety is affine space, and the obstruction is compatible with full joint transfer.

## One equation and one witness

Choose a power \(Q=p^r\ge d\). Use the [alternate-coarsening completion lemma](TWO_MISSING_DIRECTIONS.md#the-same-obstruction-over-an-elementary-model-of-the-laurent-field). In a countably saturated ultrapower \(\mathcal U\) of \(\mathbb F_p((t))\) choose a countable elementary subfield \(K\) containing \(t,s=[t^n],S=[t^{n^2}]\). Write \(v\) for the fine valuation, \(q\) for its coarsening by the convex hull of \(v(s)\), and \(v_1\) for the induced valuation on the \(q\)-residue. In particular \(q(S)>0\), \(q(s)=q(t)=0\), and the thresholds \(n v(s)\) are cofinal for \(v_1\). Write \(k=Kq\) and \(\tau=tq\), where a suffix \(q\) on an integral element denotes its residue. The completion \(\widehat k\) for \(v_1\) is uncountable, immediate over \(k\), and embeds over \(k\) in \(\mathcal U q\). The canonical coarsening of the project, denoted by \(w\), coarsens \(v\) by the smaller convex subgroup of standard integer multiples of \(v(t)\).

Choose \(v_1\)-units \(\xi_1,\dots,\xi_d\) of \(\widehat k\) algebraically independent over \(k\). Each intermediate finite transcendence degree field over the countable \(k\) has countable algebraic closure. Immediacy lets us adjust the values to zero by multiplying by elements of \(k\). Lift the \(\xi_i\) to \(q\)-units \(X_i\) in \(\mathcal U\). Their fine values are zero. Set
\[
 P(X)=\sum_{i=1}^{d} t^{i-1}X_i^Q,\qquad
 A_0=P(X),\qquad A_i=P(X)+SX_i\quad(1\le i\le d).
\]
The displayed variables of the problem are \(A_0,\ldots,A_d\). The **single equation** imposed on them is
\[
 S^Q A_0=\sum_{i=1}^{d}t^{i-1}(A_i-A_0)^Q. \tag{1}
\]
No valuation guards are needed for the obstruction. In characteristic two and dimension three one may take \(Q=4\) and the weights \(1,t,t^2\).

The map from \(X\)-space is a polynomial isomorphism over \(K\), with inverse \(X_i=(A_i-A_0)/S\). In particular (1) defines smooth affine \(d\)-space. Even its projection onto \(A_1,\ldots,A_d\) is étale: the derivative of (1) in \(A_0\) is the nonzero constant \(S^Q\). The actual \(X_i\) are independent over \(K\) by independence of their \(q\)-residues. The usual Gauss reduction gives \(qK(X)=qK\) and \(K(X)q=k(\xi_1,\ldots,\xi_d)\). This residue field lies in the completion of \(k\), where the induced valuation is immediate. Composition gives fine immediacy over \(K\). For the canonical \(w\) there is no new residue either: each element of the induced completion can be approximated from \(k\) to precision exceeding its value by more than \(v(s)\), hence to the same residue for the coarsening of \(v_1\) by the standard integers. The fine henselization of \(K(X)\) inside \(\mathcal U\) is an immediate henselian upper, and its canonical residue extension is algebraic. Thus the witness has ordinary transcendence degree \(d\) and zero canonical coarse residue transcendence degree. Joint transfer of its finite valued-field diagrams follows from \(K\prec\mathcal U\).

## The lower bound over every fixed input coordinate

Let \(J\) be any fine-immediate valued extension of \(K\) containing a valued \(K\)-copy of \(K(A_j)\) for some \(j\in\{0,\ldots,d\}\). Suppose there is a solution \(A'_0,\ldots,A'_d\) of (1) in \(J\) with \(A'_j=A_j\) under this identification. Then
\[
                   \operatorname{trdeg}_K J\ \ge\ d. \tag{2}
\]
In particular \(J\) need not lie in the chosen ultrapower or contain the other original coordinates.

The common fine value group defines the same coarsening \(q\) on \(J\). The values \((i-1)v(t)\) for \(1\le i\le d\) lie in pairwise distinct cosets modulo \(QvK\), because \(vK\) is a \(\mathbb Z\)-group with least positive element \(v(t)\) and \(Q\ge d\). Consequently the fine values of the nonzero terms in \(P(D)\) are distinct for any \(D_i\in J\), and the value of their sum equals the least. Passing to \(q\), for any nonzero tuple,
\[
                   q(P(D))=Q\min_i q(D_i).
\]
The original coordinates all have \(q\)-value zero and the same \(q\)-residue \(a=\sum_{i=1}^{d}\tau^{i-1}\xi_i^Q\ne0\).

Put \(D_i=(A'_i-A'_0)/S\). If \(m=\min_i q(D_i)<0\), then \(q(A'_0)=Qm\) by (1). But \(q(S D_i)\ge q(S)+m>Qm\). All the \(A'_j=A'_0+SD_j\) with \(j>0\) would have the same negative value, contradicting the retained unit. Hence every \(D_i\) is \(q\)-integral. The \(A'_i\) all reduce to \(a\) because \(q(S)>0\). With \(d_i=D_iq\in Jq\),
\[
                   \sum_i \tau^{i-1}d_i^Q=a. \tag{3}
\]
Only the residue of the retained coordinate was used. If original and replacement fields are compared in a common valued extension, preserving just this residue is enough for the same lower bound.

Choose sequences \(c_{in}\in k\) converging to \(\xi_i\) in \(\widehat k\). The values of \(a-\sum_i\tau^{i-1} c_{in}^Q\) exceed each threshold \(N v(s)\) eventually. This assertion transfers to \(Jq\): the valued copy of \(K(A_j)\) identifies its induced residue field over \(k\), including the named \(a=A_jq\). In (3) subtract the approximant. Its difference is \(\sum_i \tau^{i-1}(d_i-c_{in})^Q\). The nonzero summands again have disjoint \(v_1\)-value classes modulo \(Q\), by the same least-positive-element argument in the convex subgroup, so each has value at least the value of the sum. Hence \(c_{in}\to d_i\) in \(Jq\) for every \(i\). The closure of \(k\) in \(Jq\) embeds canonically into its completion \(\widehat k\), carrying \(d_i\) to \(\xi_i\). Thus \(\operatorname{trdeg}_k Jq\ge d\). The residue transcendence bound for a valued extension now gives (2).

For the threefold, the fine henselization generated by any two of the four inputs has transcendence degree at most two. An algebraic fine-immediate extension of that retained field still has fine values and residue equal to those of \(K\), and still has transcendence degree at most two. It therefore has no solution with the two inputs fixed. The argument actually excludes every dimension drop retaining even one of them.

## A change that does allow a fixed block

In the coordinates \(X_i=(A_i-A_0)/S\), retain any \(d-1\) of the original \(X_i\) values. For (1) alone the last \(X_i\) can be replaced by any element of \(K\), with all the \(A_j\) recomputed. To preserve any given finite diagram of the original point, let \(H\) be the fine henselization of the field generated over \(K\) by the retained \(X_i\), inside the immediate upper. In the one remaining scalar, substitute the polynomial formulas for the \(A_j\) into the finite tests. Polynomial identities in the independent \(X_i\) are formal; match nonzero leading terms by lower constants using immediacy and require their differences to have strictly larger value. After clearing denominators and rescaling, the [one-variable closed-ball lemma](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md#a-closed-ball-with-an-algebraic-point-of-least-degree) realizes these finite tests in a finite fine-immediate algebraic extension of \(H\). This gives the dimension drop and keeps the chosen \(d-1\) new coordinates exactly. The result for arbitrary finite diagrams concerns the displayed point over \(K\), with any rational functions defined there.

Thus on this smooth presentation, testing every pair of raw coordinates would reject all six possibilities at the same point. Dividing differences by the known small coefficient \(S\) exposes a set of coordinates in which any pair works. The conclusion concerns fixed coordinates of a presentation; it supplies no obstruction to a procedure allowed to form such functions and move all original coordinates jointly.
