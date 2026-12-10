# From an exceptional quintic point to descent in arbitrary coefficient dimension

> **Subsequent test.** The two-hidden quintic has an actual obstruction to keeping its coefficient fixed, and joint charts settle substantial ranges. [Two-hidden checkpoint](TWO_HIDDEN_CHECKPOINT.md)

Research proof drafts, 10 December 2026. Under the project's lower curve-transfer and valued-field hypotheses, the previously exceptional quintic surface now transfers for **every** diagonal rational coefficient. The resulting method covers all primes, arbitrarily many fully visible coefficient parameters, and rational functions of unbounded degree in one fiber parameter.

## The test that led to the theorem

For the characteristic-two equation $y^2+y=b(z+A(U)z^3+z^5)+c$, the earlier calculations left a balanced branch with $A=U^{16}$. An explicit Hahn witness realizes that branch and a second failed derivative test. Its field has two independent parameters over K but only one independent coarse residue. Thus the exceptional conditions are compatible, even with a genuinely hidden direction. [Exact witness](QUINTIC_EXCEPTIONAL_WITNESS.md)

Translating z to the exact critical point replaces the quintic on its balanced scale by a cubic. The discarded terms have integral coarse value. Subtracting a Laurent digit approximation and taking a small Artin–Schreier root preserves the exact original point in the reconstructed henselization. At other scales one variable has a simple recovery. This settles all powers of U and all other rational A in the stated family. The change is local at the valued witness. The original quintic curves still vary in moduli, as required by the earlier geometric obstruction. [Direct quintic proof](QUINTIC_CRITICAL_TRANSLATION.md)

## What repeats

For an arbitrary prime p write the Artin–Schreier equation as
$$
 y^p-y=b\,z^j L(P,z^p)+c,\qquad p\nmid j .
$$
Here L is rational in its last argument, with coefficients in a finitely generated separably generated field C over $\mathbb F_p(t)$. The point P denotes its coefficient generators. The coefficient field is coarse-trivially valued and has as many independent coarse residues over Kw as its transcendence degree over $\mathbb F_p(t)$. The hypotheses also require the specified monomial scales, $w(b)<0$, $c\in K$ coarse integral, and the stated henselian fine-immediate setting. The theorem transfers every finite mixed fine-valued test on an affine witness, including coordinates recoverable in its fine henselization.

At a zero or pole the first step isolates one factor, even when it is inseparable or repeated. The remaining problem has local expansion $h^n(u+vh+\cdots)$ with **both** coefficients nonzero. The order n counts how many powers of the displacement h divide the equation at that point. At a pole a single subtraction suffices. At a positive multiple root, each continuing change of center strictly reduces n. The sole equal-order possibility reduces to the previously established prime-power equation, where the degree of a coefficient function decreases instead. The intermediate root tests between these changes are finite. [Entry at arbitrary zeros and poles](ARTIN_SCHREIER_POLYNOMIAL_CHARTS.md) · [Contact-order induction](PREPARED_CONTACT_DESCENT.md) · [Coefficient degree on a curve](VISIBLE_COEFFICIENT_CURVE.md)

The dimension argument tracks which residues the terminal equations actually use. When two scalars are retained along with all but one of the coefficient parameters, their **separate** residue fields together see the missing parameter. At least one of the two blocks must then have full residue rank. The other scalar can be specialized over it. This proves the result even when many coefficients vary independently. The examples include genuinely varying geometric moduli and unbounded fiber genus at each fixed prime. [Full dimension proof and chart-by-chart check](FULLY_VISIBLE_COEFFICIENTS.md)

For a different extension, an independently visible coefficient that occurs linearly in its own monomial can supply the missing residue direction directly. In the two-term family $A(P)z^n+V z^j$ this handles all nonzero integer n and all integers j under the stated scales, even across different exponent classes. The proof lowers the p-adic order of n. It uses the full-rank theorem and one-scalar specialization without the separate lower curve hypothesis. [Independent coefficient projection](INDEPENDENT_COEFFICIENT_PROJECTION.md)

## Where the induction stops

- On the same visible coefficient space, a general sum of different exponent classes can lack the nonzero coefficient immediately after its first term. In characteristic three a witnessed change of chart raises the contact order from six to nine. That example itself transfers on the next chart. It rules out counting the contact order alone for arbitrary mixtures. [Exact jump and valuation comparison](MIXED_EXPONENT_CONTACT_JUMP.md)
- Every result above has one fiber direction beyond the visible coefficient space. A general witness can lose several independent residue directions, have coefficients varying at different scales, or lie in an embedding outside the immediate case. Full resolution of singularities remains the standing assumption for the decision project. No step here supplies a reduction of all embeddings to this equation class.
- A concrete next local test has $p=3$ and leading exponents $6,11,12$ with visible coefficients. After the first cubic-root shift and the tie used in the contact-jump example, the third term can still have negative valuation. The proof now needs to control three surviving terms at consecutive changes of chart, or use a coordinate projection that bypasses them. For the all-dimension route, the sharper test is to keep the same quintic and choose the coefficient parameter U and the fiber parameter together so that their joint field has transcendence degree two but no new coarse residue transcendence. The full-visibility argument then has no first parameter to retain. A joint specialization there would say more about the global obstruction than another increase in the degree bound.

Two independent reviews checked the higher-dimensional residue argument and the local descent. The scripts check exact identities and finite instances of the valuation comparisons. The valued-field specialization steps are mathematical proofs in the notes. [New checks](scripts/prepared_contact_checks.py) · [Earlier prime-power checks](scripts/proof_decrease_checks.py)
