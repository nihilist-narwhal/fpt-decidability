# A projective coverage condition supported at one parameter

Let \(K=\mathbb F_p((t))\). Choose an odd integer \(\ell>1\) prime to \(p\), and write \(D=(K^\times)^\ell\). This subgroup has finite index: valuations contribute the quotient \(\mathbb Z/\ell\mathbb Z\), the residue units form a finite group, and Hensel's lemma makes every principal unit an \(\ell\)-th power. Choose representatives \(c\in\mathbb F_p(t)^\times\) of its nonidentity cosets (constant units times powers of \(t\) suffice). Oddness gives \(-1\in D\).

Over the parameter line with coordinate \(a\), consider the following finite collection of morphisms from the projective line to itself:

\[
 u\longmapsto c u^\ell\quad(cD\ne D),\qquad u\longmapsto u^\ell+a.
\]

Every domain and the common target are products \(\mathbb P^1\times\mathbb A^1\) over the parameter. Each displayed map is finite flat of degree \(\ell\) over the target, has tame ramification, and sends \(\infty\) to \(\infty\). For the last map its homogeneous expression is \([U:V]\mapsto[U^\ell+aV^\ell:V^\ell]\), a power map followed by a projective automorphism. Write \(C(a)\) for the assertion that the union of these maps covers \(\mathbb P^1(K)\) at parameter \(a\).

**Claim.** \(C(a)\) holds exactly when \(a=0\).

At \(a=0\) the components cover all power classes, \(0\), and \(\infty\). If \(a\ne0\) and \(a\notin D\), take \(x=t^{\ell j}\) of value greater than \(v(a)\). Its class is \(D\) and \(x-a=-a(1-x/a)\notin D\). If \(a\in D\), take \(x=a(1+t)\). Its class is \(D\), whereas \(x-a=at\notin D\) because \(v(t)=1\). In both cases all unchanged maps miss \(x\), and the translated map misses it as well.

Thus arbitrarily small perturbations of a surjective projective family may destroy coverage even when the source, target, degree and ramification indices of all maps stay fixed. In particular the restriction to \(\mathbb A^1\setminus\{0\}\) contains no parameter with coverage, whereas its extension across \(0\) contains one. The family extends over \(\mathbb P^1\) by taking its projective graph closure; this leaves the entire displayed family unchanged on \(\mathbb A^1\), including \(0\). When compactifying the input in a [universal coverage test](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md), density and closedness let universal coverage extend to the boundary. Applying the same operation to an outer *existential* parameter of a coverage test can create a spurious witness at the boundary.

There is a second obstruction at the successful parameter itself. Regard the finitely many source components as a disjoint union. There is no continuous local right inverse near \(0\): continuity would keep its image in the one open-and-closed component selected at \(0\) throughout a neighborhood. That component covers only valuations in a single residue class modulo \(\ell\) on the punctured neighborhood. Every neighborhood of \(0\) has elements of every such class. Changing the target by a homeomorphism preserves this obstruction, as does passing to a source modification when a right inverse there would compose to one here. Coverage in this example instead has an exact finite certificate by power classes. The example distinguishes this certificate from a cover by neighborhoods with local sections. It does not rule out a coverage algorithm which treats moving branch values explicitly.
