# Counting the inputs that have witnesses

Fix $R_N=\mathbb F_p[t]/(t^N)$ and a quantifier-free ring formula $W(x,y)$ with named $t$, where $x$ has $d$ coordinates. Put $I_N=\{x:\exists y\,W(x,y)\}$. The all-depth decision asks whether $|I_N|=p^{dN}$ for every $N\ge1$. The prior resolution argument computes sequences counting quantifier-free tuples, including the moments of the ordinary witness counts. The projection from tuples to distinct inputs is the extra operation. An effective rational generating series for $|I_N|$ would suffice, since equality with $p^dT/(1-p^dT)$ is decidable by polynomial arithmetic. The following narrower test avoids any need to establish rationality of a quotient of counting sequences. [Counting input and bounded-diversity theorem](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md) · [Prior-work audit](PRIOR_WORK_ON_EMPTY_FIBERS_AND_DECIDABILITY.md)

## A sufficient condition via finite group actions

Suppose a fixed quantifier-free family presents a nonempty finite group $G_N$ at every depth, and a fixed quantifier-free relation describes when $g$ fixes $y$ in an action on each witness fiber $W_{N,x}$. The action may depend on $x$; the **group and its order are independent of $x$**. The group elements must have unique codes in a fixed number of ring variables, or a separately justified counting correction. The group and action hypotheses require a proof.

If each nonempty fiber is one orbit, the orbit-counting lemma gives
$$
 |G_N|\,|I_N|=\#\{(x,y,g): W(x,y),\ g\in G_N,\ gy=y\}.
$$
The right side and $|G_N|$ count quantifier-free sets. Under the standing resolution input their sequences admit the effective progression-wise polynomial-exponential descriptions in the earlier counting theorem. Subtract $|G_N|p^{dN}$ on the right and compute its zero set. This decides the coupled $\forall x\exists y$ sentence at every depth. Stabilizers and ordinary fiber sizes may vary arbitrarily. This yields a sentence spectrum; a description retaining free parameters for a further projection requires additional work.

There is also a bounded-diversity variant. Write $o_N(x)$ for the number of orbits in the fiber. Its $j$th moment is the quantifier-free count of $j$ independent fixed witness/group-element pairs sharing $x$, divided by $|G_N|^j$. This follows by multiplying the orbit-count identities **at the same input**. The two Hankel rank tests in the earlier note therefore apply to orbit counts. Denominators can be cleared before computing the zero sets of minors, as the group is nonempty. This recognizes a bound on the number of *distinct positive orbit counts* across inputs and depths whenever such a bound exists. It includes the former witness-counting test by using the trivial group. It establishes a useful extension only on families where one can also exhibit what the former test misses.

## Failure of the first symmetry on a product

For $ab=t^k$ in $R_N$, $0\le k<N$, try the action $(a,b)\mapsto(ga,g^{-1}b)$ of $G_N=R_N^\times$. The orbit count is exactly
$$
 o(k)=\sum_{i=0}^{k}p^{\min(i,k-i)}.
$$
At $v(a)=i$ there are $(p-1)p^{N-i-1}$ choices of $a$, and each admits $p^i$ choices of $b$. Thus that stratum has $|G_N|$ pairs. The stabilizer has $p^{\min(i,k-i)}$ elements, since both $(g-1)a$ and $(g-1)b$ must vanish. Orbit-stabilizer gives the formula, strictly increasing with $k$. Consequently even the positive orbit-count diversity for this natural action grows without bound. Exhaustive orbit enumeration checked all $k<N$ for $p=2,3$ and $N=2,3,4$. The product still has an elementary support test. This example rejects the proposed action as a uniform compression, not the possibility of computing support.

## Proposed experiment

Use representation of quadratic forms as a test with interacting witnesses: the input is the full coefficient tuple of a quadratic form $B$, and the witnesses are the entries of a matrix $Y$ with $Q(Yv)=B(v)$ as a polynomial identity in $v$, modulo $t^N$, for a fixed integral quadratic form $Q$. Use the coefficient equations, including in characteristic two. The isometry group of $Q$ acts on the witnesses. Singular representations and all depths matter. Existing single-equation quadratic decision and representation results are baselines. Check the local-density literature for this precise finite-quotient output before claiming novelty. [Quadratic finite-ring baseline](ALLDIM_QUAD_AND_R3_PC_CEILING.md)

The main positive target is an effectively specified class with unbounded ordinary diversity where one can uniformly count the represented targets, or decide surjectivity, using fixed-format quantifier-free counts. For the quadratic test, supply the action or strata and a proof covering the singular locus. A proposed subdivision must remain effectively countable as $N$ varies. A negative target is a proof that the proposed invariant or subdivision loses support information on a fixed formula at arbitrarily large depths. A failure of the isometry action alone does not refute projected counting. Treat finite data as a falsification aid and stop before extending any case catalogue without a general rule.

**Experiment result.** For nonsingular binary sources the distinct-target count and the parameter-sensitive support test are explicit at every depth, even though the full isometry-group orbit bound fails for the split plane. [Counts, criterion and exhaustive checks](BINARY_QUADRATIC_REPRESENTATION_SUPPORT.md)
