# Finite-test transfer across a wild projection

Use the fine immediate pair K ⊂ E and the coarsening w of [the one-missing-direction theorem](ONE_MISSING_DIRECTION.md). Retain m independent coarse residues by their lifts in a tuple a, write H=K(a)ʰ for its fine henselization, and suppose that b is transcendental over H with H(b)w/Hw algebraic. Put L=H(b)ʰʷ. The initial residue field Lw lies in the common discrete completion F_p((t)). Suppose z in E satisfies a relation P(b,z)=0 with P in H[B,Z], and deg_Z P=[L(z):L]=p. This note treats the difficult case in which L(z)/L is immediate for **w**. For the main example P(B,Z)=Zᵖ−Z−f(B). The assertion concerns witnesses described by rational functions of b,z over H, with parameters of the final conclusion over K.

The test below moves b and replaces z simultaneously. It is sufficient for a specified finite diagram. Different diagrams can require different moves. The two conditions to check are radii in a finite Taylor expansion and a factorization over the coarse residue field.

## Protecting a finite diagram

Clear denominators and reduce its polynomials in Z modulo P in H(B)[Z]. Keep the nonzero denominators in B (including those introduced by reduction) among the tests. Preserve the coarse leading terms of all nonzero reduced numerators and denominators; this preserves fine values through the induced t-adic valuation. A polynomial which is zero in the function field remains zero wherever P=0 and the recorded denominators are nonzero. We may thus take a finite list of nonzero G in H[B,Z] of Z-degree <p. If the diagram is given by rational expressions, this same procedure is applied to their differences and to the numerators and denominators entering valuation comparisons.

For each G write G(B+V,Z)=Σ G_k(B,Z)Vᵏ; G_0=G. Each nonzero coefficient has Z-degree <p and is nonzero at (b,z). Choose d in L such that every nonzero G_k(b,d) has the same w-leading term as G_k(b,z). Such d exist on a cofinal tail of the values w(z−L). Here and below, two nonzero elements have the same w-leading term when their ratio has residue 1.

Indeed, for each root u of a nonconstant coefficient test in Z the degree [L(u):L] is <p and the extension is defectless by the henselian degree formula. A valuation basis containing 1 stays valuation-independent over L(z) by immediacy (value cosets and independent residues persist). The coefficient c of 1 in the basis expansion of u satisfies w(z−c)≥w(z−u). Immediacy strictly improves w(z−c) with another L-center, since z is outside L. Taking the best among finitely many centers places d closer to z than every tested root. Factoring yields the claimed preservation. This proof never asks for arbitrarily high precision from L.

Choose a nonzero scale π in H, ρ=w(π), so that for every G and k≥1 with G_k nonzero,

    w(G_k(b,z)) + kρ > w(G(b,z)).                       (1)

Any **integral** correction τ for w then leaves all the G(b+πτ,d) with the same w-leading terms as G(b,d), by the displayed expansion. The scale may be chosen together with d to meet the next test.

## The correction polynomial

Form Q(T)=P(b+πT,d) in L[T]. If Q(0)=0, taking τ=0 already works. Otherwise divide by a scalar of its least coefficient value, so Q has integral coefficients and nonzero reduction. Suppose its reduction has a monic nonconstant irreducible factor h over Lw with these two properties:

1. h occurs with exponent one **over Lw**;
2. h has a root β in F_p((t)) over the given embedding of Lw.

Then there is a solution of P(B,Z)=0 satisfying the original finite diagram in a finite fine-immediate extension of H after specialization. Thus its existential assertion over K descends by the full coarse rank theorem. The factor h can be purely inseparable of degree p; no derivative at its geometric root is assumed.

**Proof.** First lift an integral root τ of Q while retaining precisely its residual degree. If the degree drops on reduction, choose u in O_L with Q̄(ū)≠0, possible since Lw contains F_p(t). Write n=deg Q and substitute T=u+1/S in SⁿQ(u+1/S), dividing by the unit Q(u). This polynomial is monic integral of degree n. In its reduction the finite root corresponding to β is (β−ū)⁻¹≠0. Its irreducible factor still has degree deg h, with exponent one. Roots at infinity in the original reduction now occur at S=0 and do not affect this factor. If the degree was preserved initially, simply make the polynomial monic by a unit. Henselian coprime factorization lifts the selected irreducible factor to a monic factor of the same degree. It is irreducible by reduction. A root generates a field M/L of degree deg h whose residue extension already has that degree, so wM=wL and M/L is defectless. Undoing the change gives τ integral with residue identified with β. Give M the fine valuation obtained using Lw(β) ⊂ F_p((t)). This extends the original fine valuation of L and is fine immediate over H. The case Q(0)=0 uses M=L.

The pair (b+πτ,d) in M satisfies the exact equation. By (1) it satisfies the finite tests: in both valued fields their leading terms are the ones already realized in L at (b,d), so the original residue valuations agree even when M is taken outside E. Apply the multiplication-table specialization for M/H(b)ʰʷ from the [one-missing-direction proof](ONE_MISSING_DIRECTION.md#specializing-the-finite-local-extension). This produces a finite fine-immediate extension of H realizing the finite diagram. Its subfield generated over K by the specialized witness and a has full coarse residue rank. [Coarse transfer theorem, §4](LATER_PROOF_STRESS_TEST.md)

For the common smooth case P=Zᵖ−Z−f(B), put f(b+V)=Σ f_k(b)Vᵏ. Suppose f_1(b)≠0 and, in addition to (1),

    w(f_k(b)) + kρ > w(f_1(b)) + ρ      for every nonzero k≥2 term,
    w(f(b)−(dᵖ−d)) ≥ w(f_1(b)) + ρ.

After scaling, Q reduces to an affine linear polynomial of nonzero slope, giving τ already over L by Hensel. For a proper immediate Artin–Schreier extension all w(z−d) are negative: at nonnegative distance one can match the residue by immediacy and get positive distance, where Hensel solves the Artin–Schreier difference in L and all possible roots lie in L. Hence the last left side is exactly p w(z−d). It may have a finite upper cut. A guard that raises the required ρ can prevent this test from succeeding.

## Check on a defective projection of a positive-genus curve

Use the Hahn setup of [the separable bad projection](ONE_MISSING_DIRECTION.md#a-separable-projection-with-genuine-coarse-defect). Let r=Σ ε_n s^(−1/n), with ε₁=1, chosen outside every w-integral ball about Hᵃ, and let r_N be its partial sums. Take m₀>1 prime to p with (p−1)(m₀−1)≥2. Define b by b^m₀=rᵖ−r, choosing the branch with b/s^(−p/m₀) of residue 1. This branch exists by Hensel, since the scaled right side has residue 1; the same choice gives b_N over H using r_N. The curve is the Artin–Schreier cover Zᵖ−Z=B^m₀, of genus (p−1)(m₀−1)/2 by its single pole of order m₀.

The coarse henselizations of H(b) and H(rᵖ−r) agree inside E: the latter already contains the prescribed Hensel root b and the reverse inclusion follows from b^m₀=rᵖ−r. Thus the original projection in B really has local degree p and coarse defect p, as in the Hahn proof.

Consider guards specifying the fine values of both r−r_N and b−b_N for finitely many N (with a nonzero tail). Put δ_N=w(r−r_N)<0. The identity of m₀th powers and the shared normalized residue of b,b_N give

    w(b−b_N) = pδ_N − (m₀−1)w(b),        w(b)=−p/m₀.

Indeed the sum of the m₀ normalized products in the difference of powers reduces to m₀≠0. Choose d=r_M with δ_M greater than all selected δ_N, and put ρ=pδ_M−(m₀−1)w(b). This is the value of an H-scale and it exceeds every selected w(b−b_N), as well as w(b) for M sufficiently large. These inequalities protect the displayed guards and make the linear part of (b+πT)^m₀ dominant. The correction residual has value pδ_M, exactly w(f_1(b))+ρ, so the smooth test gives the required exact point. This explicit check covers the indicated family of coupled guards. The curve also has a separate tame projection; the argument here works with the original wild projection and a finite list of observations.

Existence of a successful d and ρ for every diagram remains open. A repeated residual factor over Lw can prevent this factorization step. A root outside the compatible discrete completion can enlarge the fine residue field or value group. Either situation requires another argument for joint transfer.

## A coupled example where every one-step residual test stalls

Use the notation of the [positive-genus projection example](HOSTILE_WILD_SURFACE.md). Take b=Z=P(r), put J=Y/t, and retain the equation

    B(J)=A(b)+sᴹA(b)^m.

Here w(b)=−p, w(A(b))=−p², M>mp², and A and B are monic additive polynomials of degree p with coarse-unit linear coefficient. Their kernels split over H. The example proves that J generates a proper coarse-immediate degree-p extension over L=H(b)ʰʷ. For every proposed d in L one therefore has η=w(J−d)<0: a nonnegative approximation could be improved to positive distance by immediacy, followed by Hensel for B on the maximal ideal and translation by its split kernel.

Freeze the coarse leading term of the test b in (1), so every permitted scale has ρ>−p. Consider the correction polynomial A(b+πT)+sᴹA(b+πT)^m−B(d). Its constant term has value pη with leading term that of (J−d)ᵖ. For −p<ρ<0, the nonconstant part from A has Gauss value pρ and initial monomial πᵖTᵖ. The terms from the deformation after subtracting its constant have strictly larger value: the term involving A(πT)^k has value at least M−(m−k)p²+kpρ, strictly above pρ since M>mp² and ρ>−p. For ρ≥0 every nonconstant term is integral. Thus when η<ρ or ρ≥0 the normalized reduction is constant. For ρ<η it is a unit times Tᵖ. When ρ=η it is a unit times (T+c)ᵖ for c the residue of (J−d)/π; immediacy gives c in Lw. In every case the one-step factor test lacks a nonconstant irreducible factor of exponent one.

This barrier applies even to the coarse-leading-term requirement for a single native coordinate, with d and π free subject to that requirement. The diagonal chart in the cited example still realizes the witness and transfers its finite tests. Applying a correction in other coordinates, or pursuing a repeated factor into a smaller disk, is a distinct operation.
