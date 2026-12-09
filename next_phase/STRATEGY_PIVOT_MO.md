# Strategy pivot (8 Dec 2026, late)

*User direction: "if someone knew how to solve it, they would have by now", so look for routes that do not repeat the known human approaches.*

## 1. What every route must pass through

1. Decidability of ${\rm Th}(\mathbb{F}_p((t)),t)$ implies decidability of its **existential** part. That part is open: Denef–Schoutens and Anscombe–Dittmann–Fehm (ADF) only prove it conditionally, on resolution of singularities or on the weaker local-uniformization statement (R4).
2. The existential part reduces to one clean question, proved in §2.
3. The campaign archive notes that model completeness of $T_{\rm imp}$ implies (R4) (`archive/transcript_proof_status_assessment.md`, Thm M1; not re-audited by me). So **model-completeness routes cannot avoid local uniformization.** The Kuhlmann reduction (`KUHLMANN_REDUCTION.md`) lands on the same wall from the valuation-theory side.

**Conclusion.** Pushing harder on the model-theory tower (AKE, defect, Kuhlmann, Robinson) repeats the known human approach. The new attack has to target the existential core directly, with tools that do not go through resolution.

## 2. The core question: the minimal-order problem (MO) ✅ (reduction)

Write $R=\mathbb{F}_p[[t]]$ and $K=\mathbb{F}_p((t))$.

**Step 1: existential $\mathcal{L}_{\rm val}(t)$ = positive-existential $\mathcal{L}_{\rm ring}(t)$ over $K$.**
- Inequations are positive: $a\neq0 \iff \exists b\ (ab=1)$.
- The valuation ring is positive-existentially definable:
  - for $p$ odd: $x\in R\iff\exists y\ (y^2=1+tx^2)$;
  - for $p=2$: $x\in R\iff\exists y\ (y^2+y=tx^2)$.

  (Proof: Hensel's lemma for $v(x)\ge0$. For $v(x)<0$ the right-hand side has odd negative valuation, which a square, or $y^2+y$, cannot have.)

**Step 2: clear denominators.** A system $f(x)=0$ with $x\in K^n$ becomes $F(y,s)=s^Df(y/s)=0$ with $(y,s)\in R^{n+1}$ and $s\neq0$. This is the "$R$-points of an open subset" formulation of Denef–Schoutens.

**Step 3: positive-existential sentences over the ring are already decidable.** By ADF Lemma 3.2 (effective Greenberg), positive-existential $\mathcal{L}_{\rm ring}(t)$-sentences about $R$ are decidable.

**So the only obstruction is the single open condition $s\neq0$.** Define
$$\mu(X,s)=\min\{\operatorname{ord}_t s(x) : x\in X(R),\ s(x)\neq0\}\in\mathbb{N}\cup\{\infty\}.$$

- For each fixed $c$, "$\mu\le c$" is a positive-existential sentence over $R$, hence decidable.
- **(MO): compute an upper bound $B(X,s)$ with $\mu<\infty\Rightarrow\mu\le B$.**

(MO) is equivalent to existential decidability.

**The arc picture.** $X(R)$ is the set of arcs on the $\mathbb{F}_p$-variety $\mathcal{X}=\operatorname{Spec}\mathbb{F}_p[t,x]/(f)$ with $\operatorname{ord}_\gamma(t)=1$, after reparametrization. So (MO) asks about the contact set $\{(\operatorname{ord}_\gamma t,\operatorname{ord}_\gamma s)\}$ of a pair of functions on a variety over the **perfect** field $\mathbb{F}_p$. Arc spaces, Frobenius and F-singularity tools all work there without resolution.

## 3. Linear Bound Conjecture (LBC): a sharp, testable intermediate statement

**LBC.** There is a computable $C(d,n)$ such that for $f$, $s$ of total degree $\le d$ in $n$ variables with coefficients in $\mathbb{F}_p[t]$ of $t$-degree $\le h$:
$$\mu(X,s)<\infty\ \Rightarrow\ \mu(X,s)\le C(d,n)\,(h+1).$$

- **LBC implies (MO), hence existential decidability.**
- **Why LBC is the right guess.** If the theory is tame in the usual sense, then "definable functions to the value group are piecewise linear in valuations of polynomial expressions in the parameters" (as for Presburger arithmetic). For parameters of height $\le h$ that gives a bound linear in $h$. Conversely, superlinear growth of $\mu$ in $h$ at fixed $(d,n)$ would be evidence of genuinely wild behaviour. Either outcome is informative.
- **The constant must depend on $n$.** The chain $x_i=x_{i+1}^2$, $x_n=t$ (so $d=2$, $h=1$) gives $\mu=2^{n-1}$.
- **Curves:** LBC is expected to follow from regular models plus Artin–Winters finiteness (to be written up as the T3-lite note).

## 4. Resolution-free tools specific to characteristic $p$ (the "new" toolkit)

- **λ / Cartier descent.** Write $x=\sum_{r<p}t^r x_r^p$. A system $\Sigma$ in $n$ variables of degree $d$ and height $h$ becomes $\Sigma^\lambda$ in $pn$ variables, degree $d$, height about $h/p$, with $\mu(\Sigma)\approx p\,\mu(\Sigma^\lambda)$.
- **Christol automata.** Algebraic power series over $\mathbb{F}_p$ are exactly the $p$-automatic ones, and their Cartier kernel is finite. Algebraic solutions suffice, by Artin approximation. So every solvable system has a **self-similar finite-state solution**. (MO) becomes a bound on the automaton size of a minimal solution, which suggests pumping-lemma or minimisation arguments.
- **F-thresholds and test ideals** (Blickle–Mustață–Smith) give rationality and discreteness results without resolution. Whether they control contact sets with $\operatorname{ord}t=1$ is unexplored as far as I know.

## 5. Plan (semi-autonomous)

1. **E1, experiments (now).** Compute $\mu$ exactly (certified upper bound by Hensel, rigorous lower bound by exhausting the approximation tree) for families of surfaces over $\mathbb{F}_2$. Measure $\max\mu$ against $h$ at fixed $(d,n)$, and look for superlinear families. Script: `scripts/mu_explorer.py`. **Done (first pass):** see [E1_RESULTS.md](E1_RESULTS.md) (main solver `scripts/mu3.c`). No superlinear growth was found; the small-$n$ regime is the resolvable one.
2. **E2.** Depending on E1, either look for a proof mechanism for LBC (λ-descent plus automata) or analyse the counterexample family. **Started:** [FROBENIUS_DESCENT_LBC.md](FROBENIUS_DESCENT_LBC.md). Lemma D ✅ turns height into Frobenius depth, and LBC ⇔ uniform μ-bound for bounded-height descended systems 🔵.
3. **T3-lite note** (low cost): the curve case through uniform models, giving LBC for $\dim 1$.
4. The model-theory tower (AKE, defect) is **paused**. It is downstream of (MO) anyway.
