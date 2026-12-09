# Kuhlmann reduction, and what the AKE∃ counterexample does and does not refute

*next_phase note, 8 Dec 2026 (late). Legend: ✅ proved here (modulo cited theorem) · 🟡 sketch · 🔵 conditional · ❓ open.*

This note does two things. First it records what we learn from the counterexample to the relative AKE∃ principle sent by the user, adapted from Kuhlmann 2001 and Azgin–Kuhlmann–Pop 2012. Second it records the reduction that Kuhlmann's AKE∃ theorem for extensions without transcendence defect gives in our setting.

---

## 1. The counterexample

**Accepted.** Consider the class of henselian defectless fields of characteristic $p$ with divisible value group and residue field of imperfection degree 1. For this class the relative AKE∃ principle fails, in $\mathcal{L}_{\rm val}$ and in $\mathcal{L}_{{\rm val},\lambda}$. It fails even for immediate extensions.

- The conjecture I proposed earlier, "AKE∃ for divisible value group plus imperfect residue field" (top level of the "coarsen by $\mathbb{Z}$" plan), is **retracted as stated**.
- So is my remark that "λ-structure forces separable residue extensions". In this class it is vacuous: imperfection degree 1 is forced, and immediate extensions are automatically λ-extensions.

### 1.1 Correction: the additive polynomial cannot be in one variable ✅

As written, step 2 of the counterexample uses $f(X)=\sum c_iX^{p^i}$ in **one** variable. That case cannot occur.

- $(L,w)$ is henselian defectless, hence algebraically maximal.
- Let $z\in M$, where $M\supseteq L$ is immediate and $z\notin L$. Then $z$ is a limit of a pseudo-Cauchy sequence $(x_\nu)$ in $L$ without a limit in $L$.
- Since $L$ is algebraically maximal, Kaplansky says $(x_\nu)$ is of transcendental type. So for every $g\in L[X]$, $w(g(x_\nu))$ is eventually constant and equal to $w(g(z))$. (This is the argument of `DS1_GALOIS_DISCS.md` Thm 2.1 / Cor 2.2.)
- Take $g=a-f$. Then $w(a-f(x_\nu))=w(a-f(z))=\gamma$ for large $\nu$, so the value $\gamma$ is attained in $L$. This contradicts step 4.

With $f$ in **several** variables, the Kaplansky argument does not apply. Kuhlmann's non-extremality examples are multivariable, so the counterexample survives with that fix. *(I have not read Kuh01 itself. This is the expected repair, not a checked one.)*

### 1.2 The counterexample field is not a model of our theory ✅ (modulo [AK16])

Our target is narrower than the principle being refuted. We need $K_1\preceq_\exists K_2$ only when $K_1\subseteq K_2$ are both **models** of an r.e. $T\subseteq{\rm Th}(\mathbb{F}_p((t)),t)$. The campaign's $T_{\rm imp}$ contains

- **(A2) Fine-ball extremality**: for every $P\in K[X_1,\dots,X_n]$, the set $v(P(\mathcal{O}^n))$ has a maximum (`AUTONOMOUS_LAUNCHPAD…` l. 58).

[AK16] (abstract, verified) proves that an extremal valued field of finite $p$-degree has the optimal approximation property for the images of **all** additive polynomials.

The counterexample $(L,v)$, with $v=w\circ v_t$ of rank 2, has $p$-degree 1. Suppose it were extremal. Then some $y\in f(L^n)$ would maximise $v(a-y)$. Since $w$ is an order-preserving coarsening of $v$, $w(a-y)\ge w(a-y')$ for all $y'\in f(L^n)$. That contradicts "no maximum for $w$".

**So $(L,v)\not\models$ (A2), and the counterexample says nothing about extensions of models of $T_{\rm imp}$.**

> [!NOTE]
> This is the same phenomenon Kuhlmann 2001 isolated: the Ax–Kochen-style axioms (henselian defectless, $\mathbb{Z}$-group, residue field $\mathbb{F}_p$) are **not** complete for $\mathbb{F}_p((t))$, and additive-polynomial properties are independent of them. The campaign's (A2) and (A3) are exactly the kind of axioms that close this particular gap. The counterexample confirms that (A1) alone is provably insufficient. That matches the scope caveat already in `NC1_NONCOVERING.md`.

### 1.3 What remains open, in the counterexample's own terms ❓

The counterexample's final remark says: whether **extremal** fields are existentially closed in their maximal immediate extensions is open ([Kuh25], cited there as Open Problem 13; I have not checked the number). For us:

- If $T$ is model complete and the maximal immediate extension $M$ of $K_1\models T$ is itself a model, then $K_1\preceq M$.
- So **our goal implies a positive answer to that open problem for the subclass of models of ${\rm Th}(\mathbb{F}_p((t)))$** (whenever $M\models T$).

This is a useful calibration. Our problem contains a special case of a question the experts list as open.

---

## 2. Reduction: only transcendence defect matters ✅ (modulo [Kuh16, Thm 1.3])

**[Kuh16, Thm 1.3]** (statement read on arXiv:1304.0194 HTML): *every extension without transcendence defect of a henselian defectless field satisfies the AKE∃ principle.* Spelled out: if $vK\preceq_\exists vF$ and $Kv\preceq_\exists Fv$, then $K\preceq_\exists F$. No cofinality hypothesis appears in Thm 1.3; the separable variant Thm 1.7 has one.

**Proposition 2.1.** Let $K_1\subseteq K_2\models$ (A1) (arbitrary rank). Let $\mathbf y\in K_2^m$ and $F=K_1(\mathbf y)$, and suppose
$$\operatorname{trdeg}(F/K_1)=\dim_{\mathbb Q}\bigl(\mathbb{Q}\otimes vF/vK_1\bigr)$$
(no transcendence defect; the residue field is $\mathbb{F}_p$ throughout). Then every existential $\mathcal{L}_{\rm val}(K_1)$-formula satisfied by $\mathbf y$ in $K_2$ has a solution in $K_1$.

*Proof.*

1. **Value groups.** $vK_1\subseteq vK_2$ is pure by G5 (`AUDIT_L12_AND_SPINE.md`), and both are $\mathbb{Z}$-groups with the same least positive element $v(t)$. Presburger arithmetic has QE in $\{+,-,<,0,1,\equiv_n\}$, and purity is exactly substructure in that language. So $vK_1\preceq vK_2$.
2. **Sandwich.** An existential formula with parameters in $vK_1$ that holds in $vF\subseteq vK_2$ holds in $vK_2$, hence in $vK_1$. So $vK_1\preceq_\exists vF$.
3. **Residue fields.** $Fv=K_1v=\mathbb{F}_p$.
4. **Conclusion.** Kuh16 Thm 1.3 gives $K_1\preceq_\exists F$. $\square$

**Consequence.** For Robinson's test, the only obstruction comes from tuples whose generated field has **positive transcendence defect**, i.e. contains an immediate transcendental part.

---

## 3. The transcendence-defect part

### 3.1 Trdeg 1 ✅ for the bare point, 🔵 for its algebraic closure

Let $x\in K_2$ with $K_1(x)/K_1$ immediate.

- **The point itself transfers.** $K_1$ is algebraically maximal, so by Kaplansky $x$ is the limit of a transcendental-type pseudo-Cauchy sequence in $K_1$. That sequence determines the $\mathcal{L}_{\rm val}$-quantifier-free type of $x$ over $K_1$. It is realised in an $\aleph_1$-saturated $K_1^*\succeq K_1$, so $K_1(x)$ and $K_1(x)^h$ embed over $K_1$. Existential formulas witnessed inside $K_1(x)^h$ transfer.
- **Its relative algebraic closure may not.** Consider a witness $y$ algebraic over $K_1(x)$ with $y\notin K_1(x)^h$. Then $vF=vK_1$ (purity again) and $Fv=\mathbb{F}_p$, so $F^h/K_1(x)^h$ is a finite **immediate (defect)** extension.
  - Kuh01 exhibits immediate function fields over henselian defectless fields that are not henselian rational, so in general such defect occurs.
  - Inside $K_2\models T$, the curve transfer `T3` (campaign; uses (A5) on $K_1$) is exactly the statement that it does not obstruct. **So trdeg 1 ⇔ T3.** T3 is pending audit.

### 3.2 Higher transcendence defect ❓

Here $F$ is not a curve over a model of $T$. Example: $F\supseteq K_1(x_1)$ with $vx_1$ rationally independent over $vK_1$, plus an immediate part. Neither Kuh16 nor T3 applies. This is the same wall as the archive's "model completeness of $T_{\rm imp}$ ⇒ (R4)" (Theorem M1, existential local uniformization over $\mathbb{F}_p((t))$). Kuhlmann himself ties non-henselian-rational immediate function fields to local uniformization.

> [!IMPORTANT]
> **Synthesis.** The walls documented so far (AM-1, PU-1, DIM2 Region 3, ADF's (R4)) are all the same object: **defect in relative algebraic closures of immediate function fields inside models**.
> - Kuh16 removes everything else.
> - T3 handles trdeg 1, if it holds.
> - The core problem is transcendence defect ≥ 1 in a function field of trdeg ≥ 2.

---

## 4. Recommendations (revised)

1. **Audit T3 first.** It is now the single campaign theorem on which the whole trdeg-1 layer rests. Read Wave 46 `Thm 46S.1` against (A5).
2. **The first open case:** trdeg 2 with rational rank 1 and transcendence defect 1, over a model $K_1$.
   - Simplest instance: $K_1$ of rank 2 with $vK_1/\Delta_0\cong\mathbb{Q}$, which is the counterexample's shape but with $K_1\models T_{\rm imp}$.
   - Question: does (A2)+(A3) force the relevant relative algebraic closures to be defectless, or embeddable into $K_1^*$?
   - Tools: our NC-1 additive toolkit (Cartier normal form, Neumann lemma, images modulo $\wp$). These are exactly multivariable additive images, the objects (A2) and (A3) control.
3. **The Lean resolution audit stays a parallel bet.** It is independent of all of the above.

## 5. Questions for Sylvy

1. What is the exact form of the additive-polynomial axiom in Kuhlmann 2001, and the "improved" form in [AK16]? Is (A2)+(A3) at least as strong?
2. Can Kuhlmann's non-henselian-rational immediate function field be placed over a base that is extremal (or a model of ${\rm Th}(\mathbb{F}_p((t)))$)?
3. What is the exact statement and number of the open problem in [Kuh25] about extremal fields being ∃-closed in maximal immediate extensions? Is the finite-$p$-degree, $\mathbb{Z}$-group, residue-$\mathbb{F}_p$ case known?
4. Is every maximal field with $\mathbb{Z}$-group value group, residue field $\mathbb{F}_p$, and $p$-degree 1 elementarily equivalent to $\mathbb{F}_p((t))$? (If not, §1.3 needs "$M\models T$" as a hypothesis, as stated.)

## 6. Not verified by me

- Kuh01's text (only its abstract).
- The OP number in Kuh25.
- The proof of Kuh16 Thm 1.3 (statement only).
- The exact definition of extremality used in [AK16]: $\mathcal{O}^n$ vs $K^n$. §1.2 relies on its abstract.
