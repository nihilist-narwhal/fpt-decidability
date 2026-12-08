# Route B — Perfectness ledger for porting the perfect-hull paper to $(\mathbb F_p((t)),t)$

Source audited: `paper-revised.tex` (1050 lines), *model-completeness and decidability of $(\mathbb F_p((t))^{1/p^\infty},t)$*. In this note it is called "the paper". Line numbers refer to `\label` lines.
Target: $K=\mathbb F_p((t))$ with the constant $t$. $K$ is imperfect of $p$-degree 1, with $p$-basis $\{t\}$. Its value group is $\mathbb Z$, so the theory has value group a $\mathbb Z$-group. $K$ is not deeply ramified.
Status labels used below: **proved** = argued in full in this note; **conjecture** = open, no proof claimed here; **to check** = sketch only.

---

## 0. Verdict

The paper is built in two layers. The *skeleton* consists of:
- the Robinson-style reduction to (RMC$_d$);
- the Frattini/Galois bookkeeping;
- moduli of stable curves and moving charts;
- Cartier/Artin–Schreier certificates and the "locked" criterion;
- Cramer-type bounded certificates;
- the final case split A/B/C.

Most of the skeleton ports to $\mathbb F_p((t))$ verbatim or with a mechanical modification. What makes a skeleton step port is that the relevant extensions $K_2/K_1$ of models are automatically separable: with constant $t$, $\lambda$-functions are definable (Lemma L below).

The *engine* that turns certificates into $K$-points does not port. This means the analytic non-covering theorem (§5), almost purity, the descent theorem, and the base-fibration trick $K'_B\leadsto K_B'^{1/p^e}$ in §6. Each of these uses perfectness, density or $p$-divisibility of $\mathbb Z[1/p]$, or perfectoid almost purity in an essential way. I give explicit counterexamples, all over $\mathbb F_p((t))$ itself:
- `thm:noncover` is false;
- the verbatim configuration axiom $\Psi_{\rm disc}$ is false;
- `lem:infinite` is false;
- `lem:almostpurity` is false;
- `thm:descent`(1) is false;
- $\Psi_{\rm ann}$ is false.

**Counts over 62 ledger rows:**

| Class | Count | Notes |
|---|---|---|
| V — ports verbatim | 17 | |
| M — ports with a stated modification | 28 | |
| N — needs a new idea | 17 | 13 genuine; 4 are N only because they invoke an N item (`thm:main`, `thm:disc`, `prop:caseA`, `thm:mc`) |

The new ideas reduce to eight lemmas (§4). In ranked order:
1. **NB-1**, an elementary-fibration / base-change lemma over an imperfect base. I suspect it may be false as stated for $p\ge3$.
2. **NC-1**, a corrected and uniformly definable non-covering principle.
3. **DS-1**, $K$-points in $G$-stable discs together with their transfer from the base.
4. Smaller items: IP-1, PU-1, RS-1, AX-1, PM-1.

Any successful completion would in particular give $\mathbb F_p(t)^h\preceq\mathbb F_p((t))$. That is an open problem listed by F.-V. Kuhlmann (§4, PM-1). So Route B should be seen as at least as hard as that problem. It is not a routine port.

---

## 1. Conventions and the language point (item iii)

**Coordinates.** Every $x\in F$, for $F$ a field of characteristic $p$ with $p$-basis $\{t\}$, has a unique expansion
$$x=\sum_{i=0}^{p-1}\lambda_i(x)^p\,t^i .$$

**Theory.** Write $T'_0$ for the proposed base theory. It modifies `def:T0` (l.160) as follows:
- **(G1')** "perfect" is replaced by
  $t\notin K^p\ \wedge\ \forall x\,\exists y_0,\dots,y_{p-1}\ x=\sum y_i^pt^i$.
- **(G2')** add $\ell=p$ to (G2), so $\Gamma$ is a $\mathbb Z$-group. Also add "$v(t)$ is the least positive element".
- **AX-1** (§4) is added.

**Lemma L (proved).** Let $F_1\subseteq F_2$ be fields of characteristic $p$, each with $p$-basis $\{t\}$. Then:
- (a) $\lambda_i^{F_2}|_{F_1}=\lambda_i^{F_1}$;
- (b) $F_2/F_1$ is separable.

*Proof.* (a) The $F_1$-expansion of $x\in F_1$ is also an $F_2$-expansion, and $F_2$-expansions are unique.
(b) $F_1^{1/p}=F_1(t^{1/p})$ has degree $p$ over $F_1$. Since $t\notin F_2^p$, the polynomial $X^p-t$ has no root in $F_2$, so it is irreducible over $F_2$. Hence $F_1^{1/p}$ and $F_2$ are linearly disjoint over $F_1$, which is MacLane's criterion for separability. ∎

**Definability.** $y=\lambda_i(x)$ is defined by an $\exists$-formula
$\exists \bar y\,(x=\sum y_j^pt^j\wedge y=y_i)$
and also by a $\forall$-formula. So in $\mathcal L_{\rm val}\cup\{t\}$:
- every $\mathcal L$-embedding of models of $T'_0$ is separable;
- $\lambda$ is preserved by such embeddings.

**Consequence for item (iii).** No new predicates are needed to make the embeddings in (RMC$_d$) separable. Neither $\lambda$-function symbols nor a $p$-independence predicate is required. $\lambda$-terms are needed only to write normal forms and the hypotheses of configuration axioms. There the witnesses $\lambda_i(x)$ are in general transcendental over $K_1(x)$: the only relation is $\lambda_0^p=x-\sum_{i\ge1}\lambda_i^pt^i$. So passing to $\lambda$-closures raises transcendence degree. That is harmless for Robinson's test but fatal for a naive induction on $d$ (see C8).

**Sol.** If one wants quantifier-free hypotheses, the paper's $\mathrm{Sol}_d$ predicates should be kept and supplemented by $\lambda$-function symbols. I recommend this only for the *statement* of (G4'), not for the embedding notion.

**Notation.** $\widehat{K^{\rm perf}}$ denotes the completed perfect hull of $K$. For $K=\mathbb F_p((t))$ this is the paper's $\hat F$, also written $\hat F_0$. "Splits analytically" has the paper's meaning: $f=\wp(y)$ with $y$ analytic on the disc.

Codes for the "use" column of the table:

| Code | Use |
|---|---|
| **P** | perfectness of base / $K_1,K_2$ |
| **D** | $p$-divisibility or density of $\mathbb Z[1/p]$ |
| **C** | completeness of $\hat F$ / almost purity / perfectoid |
| **PI** | `lem:purelyinsep` |
| **R** | passing to $K_B'^{1/p^e}$ |
| **LD** | relative algebraic closedness / linear disjointness relying on perfectness |
| **S** | separability assumed for free |
| — | no such use |

---

## 2. Full ledger

| # | Label | Line | Uses | Class | Modification / new lemma |
|---|---|---|---|---|---|
| 1 | `thm:main` | 83 | P, D, C (through §5–6) | N (inherited) | Target statement: an r.e. $T'$ with (1) MC, (2) $\mathbb F_p(t)^h\models T'$ embeds in every model, (3) $T'$ complete, $\mathbb F_p(t)^h\preceq\mathbb F_p((t))$. It depends on NB-1, NC-1, DS-1. |
| 2 | `cor:decidable` | 92 | — (formal consequence) | M | Keep only (1) for $\mathbb F_p((t))$, conditional on MC and PM-1. This needs (G4') to be r.e., not merely true. Drop (2): $\mathbb F_p[t]/(t)=\mathbb F_p$ is trivial. Drop (3): there is no tilting analogue, since $\mathbb Q_p$ is not deeply ramified (AKE already handles it). |
| 3 | (H1)/(H2) | 115–121 | — | V | Standard facts about henselian fields, characteristic-free. |
| 4 | `lem:fields` | 123 | P, D, LD | M | Replace by: $\mathbb F_p(t)^h\subseteq\mathbb F_p((t))$ are henselian with residue field $\mathbb F_p$, value group $\mathbb Z$, $p$-basis $\{t\}$, and $\mathbb F_p(t)^h$ is dense and relatively algebraically closed in $\mathbb F_p((t))$. *Separable* algebraic elements lie in $\mathbb F_p(t)^h$ by (H2)/Krasner. *Purely inseparable* ones are excluded by $\lambda$-uniqueness: if $a\in\mathbb F_p((t))$ with $a^{p}\in\mathbb F_p(t)^h$, then $a=\lambda_0(a^p)$ lies in $\mathbb F_p(t)^h$ by Lemma L(a). |
| 5 | `lem:Odef` | 133 | — | V | Definition of $\mathcal O$ for henselian, residue $\mathbb F_p$; perfectness is not used. |
| 6 | `lem:ASbasic` | 145 | — | V | AS basics over henselian $F$ with finite residue field. |
| 7 | `def:T0` | 160 | P, D | M | (G1'), (G2'), AX-1 as in §1. The paper's remark after (G2) ("$\Gamma$ is $p$-divisible since the field is perfect … dense") is replaced by "$\Gamma$ is a $\mathbb Z$-group". |
| 8 | `prop:C1` | 170 | P, D, LD, S | M | (i) The torsion-freeness of $\Gamma_{K_2}/\Gamma_{K_1}$ follows from Presburger. Write $\delta=r\cdot v(t)+n\delta'$ with $\delta\in n\Gamma_{K_2}\cap\Gamma_{K_1}$; then $r=0$. (ii) Separability of $K_2/K_1$ is Lemma L. (iii) Linear disjointness: use $K_1^{\rm sep}$ in place of $\overline{K_1}$. |
| 9 | `lem:tame` | 184 | — | V | Tame extensions lie in $K_2\cdot\overline{\mathbb F_p(t)}$. The argument is via Kummer theory with $\Gamma/e\Gamma$ cyclic and works for $\mathbb Z$-groups. |
| 10 | `def:RMC` | 195 | P, S | M | Formulate (RMC$_d$) with $\wp(K_1^{\rm sep}K_2)$, i.e. $L=K_2\cdot K_1^{\rm sep}$. By Lemma L, $K_1(W)\subseteq K_2$ is automatically a separable extension. |
| 11 | `prop:frattini` | 203 | P, S | M | Where the paper extracts $p^e$-th roots freely: $\tilde R(Y^{p^e})$ has a root in $K$ iff $\tilde R$ has a root in $K^{p^e}$. The condition "$z\in K^{p^e}$" or its negation needs $\lambda$-witnesses, which are transcendental over $K_1(c)$. So the reduction raises td by a bounded amount. That is fine for `cor:robinson`, but the paper's td-preserving induction must be re-indexed, e.g. by (td, number of $\lambda$-conditions) lexicographically. **To check.** |
| 12 | `cor:robinson` | 235 | — | V | Robinson's test is formal. |
| 13 | `lem:RMC0` | 243 | (S) | V | With $K_1^{\rm sep}$; $d=0$ is algebraic and separable. |
| 14 | `thm:moduli` | 256 | — | V | $\overline{\mathcal M}_{g,n}$ facts over $\mathbb Z$ / finite fields. |
| 15 | `lem:Galoisfamily` | 268 | — | V | Scheme-theoretic. |
| 16 | `lem:charts` | 279 | — | V | Chart structure of stable models. |
| 17 | `prop:coeff` | 301 | P, C | M | The paper takes $A_{k,n}=a_n(h_k)^{p^E}$ regular and then takes $p^E$-th roots freely in perfect fields. Over $\mathbb F_p((t))$ the root $a_n(h_k)(P)$ lies in $K$ for two reasons: Laurent coefficients computed in the complete field $K$; and in $\mathbb F_p(t)^h$ separable-algebraic coefficients lie in the henselization. In general models this has to be **axiomatized** (AX-1). |
| 18 | `rem:half` | 330 | P | M | As `prop:coeff` (AX-1). |
| 19 | `lem:degred` | 356 | — | V | Reduction-degree inequality. |
| 20 | `lem:window` | 364 | — | V | Pole-degree window. |
| 21 | `def:window` | 376 | P | M | "Any perfect henselian valued field" is replaced by "any henselian $F$ of char $p$ satisfying AX-1". |
| 22 | `prop:transfer` | 387 | P | M | The ACVF/pure-valued-field transfer argument is unchanged. The hypothesis "perfect" is replaced by "henselian + AX-1", needed so the window coefficients are field elements. |
| 23 | `lem:formal` | 399 | — | V | Formal identity over any ring of char $p$. |
| 24 | Cartier set-up §4.2 | 412 | **P** (explicit: "Let $K$ be a perfect field") | M | Over imperfect $K$, $[K(C):K(C)^p]=p^2$, so $1,x,\dots,x^{p-1}$ is not a $p$-basis. **Modification:** run §4.2–4.3 over $\hat L:=\widehat{L^{\rm perf}}$, which is $\hat F$ when $L=K=\mathbb F_p((t))$, and pull back only the yes/no conclusion. *Rationality of certificate data:* $h^\circ=\mathcal P_\Lambda(Y_n)$ is cut out by Cramer linear algebra, polynomial in the coefficients. The candidate $z=-\sum_k g^{p^k}$ is rational in the data. *Pull-back:* if $\wp(c)=f(w_0)$, then $c$ is separable over $L'$. $L'$ is separably closed in $\widehat{L'^{\rm perf}}$ (henselian + Krasner, plus purely inseparable over the dense subfield). Hence "$f$ splits over $L'\hat L$" iff "$f$ splits over $L'$". **To check:** $\mathcal P_0(a^ph)=a\mathcal P_0(h)$ introduces $p$-th roots of constants; the claim is that only the splitting verdict, not the certificate itself, needs to be $L'$-rational. |
| 25 | `lem:Pi` | 417 | P | M | Over $\hat L(C)$ (row 24). Over $K$ one would use the $p$-basis $\{t,x\}$ with $p^2$ components $\mathcal P_{ij}$. Either works; the $\hat L$ route keeps the paper's formulas. |
| 26 | `lem:recursion` | 425 | P | M | Over $\hat L(C)$. |
| 27 | `lem:P0inv` | 433 | P | M | Over $\hat L(C)$; $\mathrm{div}(dx)$ unchanged. |
| 28 | `lem:nocancel` | 448 | P | M | Over $\hat L(C)$. The valuations of $g_i^px^i$ are distinct by the paper's argument. |
| 29 | `def:locked` | 456 | P | M | Over $\hat L(C)$. |
| 30 | `lem:dichotomy` | 462 | P | M | Over $\hat L(C)$. |
| 31 | `lem:locknosplit` | 481 | P | M | Over $\hat L(C)$. Non-splitting over $L'\hat L$ implies non-splitting over $L'$, trivially. |
| 32 | `def:adapted` | 491 | — | V | |
| 33 | `thm:cert` | 497 | P, C | M | Bounded certificate over $\hat L$, with conclusion transported to $L'$ as in row 24. The bound $N$ depends only on discrete data, so it is unchanged. |
| 34 | `lem:cramer` | 525 | — | V | Linear algebra over any valued field. |
| 35 | `cor:circle` | 533 | — | V | Certificates on circles (statement is per circle). |
| 36 | `rem:punctured` | 541 | — | V | |
| 37 | `lem:xexists` | 545 | — | V | Choice of $x$ on stable model; uses $k$-rational points on components, $|k_1|\ge3$. |
| 38 | `lem:extstructure` | 564 | D | M | Over $\mathbb F_q((s))$: $x=\sum_{r\in\mathbb Z} c_rs^r$, classical. |
| 39 | `lem:Psi` | 578 | D | M | Classical AS criterion over $\mathbb F_q((s))$: $\Psi_n$ for $n<0$ prime to $p$ plus $\Psi_0$. Sums over $k\ge0$ only. |
| 40 | `lem:infinite` | 592 | **D**, C | **N** | **False** for $\mathbb F_p((t))$ (C2): the image is finite. Replacement: the quantitative count NC-1(b). |
| 41 | `thm:noncover` | 624 | **D**, C | **N** | **False** (C1). Replacement: NC-1. |
| 42 | `lem:almostpurity` | 652 | **C** | **N** | **False** (C3): $\mathrm{Tr}(\mathcal O_{K''})$ can be $\mathfrak m_K^p$. No replacement is needed if NC-1/DS-1 are proved by other means. A different-exponent bound (classical) is the natural substitute. |
| 43 | `thm:descent` | 660 | **C**, D | **N** | **(1) false** (C4): a $G$-stable disc may have no $K$-points. New lemma DS-1. (2) [Galois descent + implicit function] is M: tame Step 1 with $\alpha=\pi_1^m$ works for discrete $\Gamma$. |
| 44 | `thm:disc` | 693 | via 41, 43 | N (inherited) | Disc theorem = noncover + descent. Over $\mathbb F_p((t))$ it needs NC-1 + DS-1. |
| 45 | `thm:circle` | 701 | **D** | **N** | Finding a radius $\gamma\in(\alpha,\beta)$: M via RS-1 (the interval has nonstandard length in the relevant case). Producing $K$-points on the circle: needs DS-1 (and NC-1 for annuli). |
| 46 | `thm:pole` | 709 | D, C | **N** | Near a marked point the expansion can contain *unpeelable* terms $s^ib^px^{pm}$ that cannot be removed by $\wp$ over discrete $\Gamma$. `lem:infinite` is used and fails. For $L'=K$ a direct valuation argument works; for wild $L'$ it does not. Needs NC-1(d). |
| 47 | configurations §6 | 724 | S, P | M | Configuration data over $K'$, $L'$ separable (automatic); window coefficients by AX-1. |
| 48 | `def:Tmc` (G3) | 751 | — | M | (G3) is fine as stated (with $K_1^{\rm sep}$). |
| 49 | `def:Tmc` (G4) | 751 | D, C | **N** | Verbatim $\Psi_{\rm disc}$ is **false** in $\mathbb F_p((t))$ (C1): hypotheses hold, conclusion fails. $\Psi_{\rm ann}$ is **false** (C5). Needs a corrected (G4') = NC-1(c) + DS-1, stated with quantifier-free hypotheses (possibly with $\lambda$-terms). |
| 50 | `prop:recursive` | 770 | — | M | Holds provided (G4') is r.e. (its hypotheses must be decidable syntactic data). |
| 51 | `thm:truth` | 787 | D, C | **N** | Truth of (G4') in $\mathbb F_p((t))$ is NC-1/DS-1. Transfer of truth to $\mathbb F_p(t)^h$ is M (density + (H2) + openness, as in the paper), provided hypotheses are quantifier-free/algebraic (PM-1). |
| 52 | `lem:prime` | 805 | P, LD | M | $\mathbb F_p(t)^h$ embeds uniquely into every model of $T'_0$, and the image is an $\mathcal L$-substructure (Lemma L). **MC would then imply $\mathbb F_p(t)^h\preceq\mathbb F_p((t))$** (PM-1). |
| 53 | `lem:baseA` | 819 | P, LD, D | **N** | $A$ (relative algebraic closure in $K_2$) is henselian with residue field $\mathbb F_p$. But it is **imperfect** and may have $p$-degree $\ge2$ (C7). Parts (1), (2), (4) hold with $A^{\rm sep}$ in place of $\overline A$. **(3)** ($p$-part of torsion-freeness of $\Gamma_{A'K_2}/\Gamma_{A'}$) is open: PU-1. |
| 54 | `lem:purelyinsep` | 836 | **PI**, P | **N** | Only **injectivity** survives over imperfect $F'$; surjectivity fails (C6: Frobenius). |
| 55 | Fibration ¶ | 844 | **R**, P, LD | **N** | $K_B'^{1/p^e}\not\subseteq K_2$ in general, and $K_2/K_1(b)$ is never separable for $d\ge2$ (C7). New lemma NB-1. |
| 56 | Base point ¶ | 846 | S, LD | M | Use $A^{\rm sep}$, separable $M_1$. Galois-theoretic steps hold since all extensions used are separable once NB-1 provides a separable base. |
| 57 | `lem:baseconditions` | 857 | D, S | M | Ports as stated for the paper's conditions, given NB-1. New $\lambda$-conditions, which would be needed for IP-1/DS-1, add transcendental witnesses and break the td bookkeeping (C8). |
| 58 | `lem:lock` | 880 | P | M | U1–U3 via the modified `prop:transfer` (row 22) and row 24. |
| 59 | `prop:caseA` | 918 | via 44 | N (inherited) | Smooth point: needs only the disc theorem, i.e. NC-1 + DS-1. |
| 60 | `prop:caseB` | 930 | D, C | **N** | Marked point: unpeelable polar terms (row 46), PU-1, and possibly *inseparable marks* (IP-1) if NB-1 is replaced by NB-1c. |
| 61 | `prop:caseC` | 944 | D, C | **N** | Node: the $p^E$ trick survives (AX-1). (ii) needs PU-1. (iii) needs RS-1 + a corrected $\Psi'_{\rm ann}$. |
| 62 | `thm:mc` | 973 | all | N (inherited) | |
| — | proof of `thm:main` | 983 | — | M (counted in row 1's dependencies) | Formal, given the rest; part (3) yields $\mathbb F_p(t)^h\preceq\mathbb F_p((t))$. |

(The final row is not counted separately. The 28 M rows are rows 2, 4, 7, 8, 10, 11, 17, 18, 21, 22, 24–31, 33, 38, 39, 47, 48, 50, 52, 56, 57, 58.)

Count check:

| Class | Rows | Total |
|---|---|---|
| V | 3, 5, 6, 9, 12–16, 19, 20, 23, 32, 34–37 | 17 |
| M | as listed above | 28 |
| N | 1, 40–46, 49, 51, 53, 54, 55, 59–62 | 17 |

---

## 3. Counterexamples and computations (all over $K=\mathbb F_p((t))$, $v(t)=1$)

### C1 — `thm:noncover` and verbatim $\Psi_{\rm disc}$ are false
Take $f_c(x)=t^{-1}(x^p-x)+c$ for $c\in\mathbb F_p$, on the disc $D=\{v(x)>0\}$.

**The $f_c$ cover $D(K)$.** For $x=a_1t+O(t^2)$ we get $f_c(x)\in\mathcal O$ with residue $c-a_1$. So $f_{a_1}(x)\in\mathfrak m\subseteq\wp(K)$.

**No $f_c$ splits analytically on $D$**, over $K$ or over any finite $L'$. A solution of $\wp(y)=f_c$ is unique up to $\mathbb F_p$. The candidate $y=-\sum_k F^{p^k}$ (with $F=f_c-c$, and $c$ handled by a constant root) has $x^{p^k}$-coefficient of valuation $-p^k$. So it converges only on $v(x)>1$, not on $v(x)>0$.

**The paper's certificate hypothesis holds.** Take $C=\mathbb P^1$, $D_x=\infty$, $H=p\infty$, $V^\circ=\langle x,\dots,x^p\rangle$, $\Lambda=\{1,\dots,p\}$. The recursion gives $Y_1=t^{-1}$, $Y_p=t^{-p}-t^{-1}$, and $g=-(t^{-p}-t^{-1})^px^{p^2}$ with $v_D(g)=-p^2<0$. So $N=2p^2$ suffices and $f_c$ is locked/certified. The marks can be taken to be $\infty$, $1$, and one further point outside $D$ (e.g. $1+t$ for $p=2$). So the hypothesis of $\Psi_{\rm disc}$ holds while its conclusion fails.

**Why it works over $\hat F$.** There the point $x=t^{1/p}$ (with $v(x)\in(0,1)$) escapes. The failure is due to discreteness of $\Gamma$, not to wild ramification of $L'$.

**Structure of the cover.** The cover is a partition into the subdiscs $x=at+t^2z$, and on each of them $f_a\in\mathfrak m\langle z\rangle$ splits. This is the model for NC-1(a).

### C2 — `lem:infinite` is false
Take $\beta=t^{-M}$ and $\delta\ge0$. Consider the map $\{v(u)\ge\delta\}\to K/\wp(K)$, $u\mapsto\beta u$. Since $\wp(K)\supseteq\mathfrak m$, it factors through a finite-dimensional $\mathbb F_p$-space. Its image has dimension $\approx(1-1/p)(M-\delta)$: count the exponents $-n$ with $p\nmid n$ in $[-M+\delta,-1]$. In particular the image is finite.

### C3 — `lem:almostpurity` is false
Let $K'=K(y)$ with $y^p-y=t^{-m}$, $p\nmid m$. Classically $\mathrm{Tr}_{K'/K}(\mathcal O_{K'})=\mathfrak m_K^{\lfloor (m+1)(p-1)/p\rfloor}$ (different exponent $(m+1)(p-1)$). For $m=p+1$ this is $\mathfrak m_K^{p}\not\supseteq\mathfrak m_K$.

### C4 — `thm:descent`(1) is false
Let $K'=K(y)$ with $y^p-y=t^{-(p+1)}$, so $v(y)=-(p+1)/p$. Let $G=\langle\sigma\rangle$ with $\sigma y=y+1$.

Put $\alpha=t^2y$. Then $v(\alpha)=(p-1)/p$ and $\sigma\alpha-\alpha=t^2$.

Let $D=\{v(X-\alpha)>1\}$, written $X=\alpha+tZ$ with $v(Z)>0$. The semilinear action is $G_{\sigma^i}(Z)=Z-it$, and the cocycle condition is checked directly. So $D$ is a $G$-stable residue disc at the $G$-fixed type II point $\eta_{\alpha,1}$.

**No $K$-points.** For $x\in K$ we have $v(x-\alpha)\le(p-1)/p<1$. Indeed $\alpha\notin K$, and $v(x-\alpha)\in\Gamma_{K'}=\frac1p\mathbb Z$. The best approximation is $x=0$, because $v(\alpha)\notin\mathbb Z$. So $D(K)=\emptyset$.

### C5 — $\Psi_{\rm ann}$ is false
Take the zero functions, a $K$-rational puncture, and the interval $(1/3,2/3)$ of radii. No $K$-point has $v(x)\in(1/3,2/3)$ because $\Gamma=\mathbb Z$. (Trivial, but it shows every circle/annulus axiom must quantify radii over $\Gamma_K$; compare RS-1.)

### C6 — `lem:purelyinsep` fails
Frobenius $\mathbb A^1\to\mathbb A^1$ is finite, surjective and purely inseparable, but $x\mapsto x^p$ is not surjective on $K$-points: $t\notin K^p$. Injectivity does survive.

### C7 — fibration obstructions over an imperfect base
- **(a)** For $b=(b_1,\dots,b_{d-1})$ algebraically independent over $K_1$, $K_1(b)$ has $p$-basis $\{t,b_1,\dots,b_{d-1}\}$, while $K_2$ has $p$-degree 1. So $K_2/K_1(b)$ is **never** separable for $d\ge2$. In particular $K_B'^{1/p^e}\not\subseteq K_2$ in general. The paper's trick of replacing $K'_B$ by $K_B'^{1/p^e}$ (l.844) has no analogue.
- **(b)** Let $A$ be the relative algebraic closure in $K_2$. Then $K_2/A$ is separable iff $A$ has $p$-basis $\{t\}$. This can fail. Example: $b=c_0^p+c_1^pt\in K_2$ with $c_1$ transcendental over $\mathbb F_p(t,b)^{\rm alg}$; then $A\ni b$ but $\lambda_1(b)=c_1\notin A$.
- **(c)** Fibres can be non-normal. Example ($p$ odd): $W=\{y^2=z^p-x_1\}$ over $x_1=a^p$ has a cusp-like non-normal fibre at $z=a$, which is non-smooth over the imperfect residue field of the generic point. This is Tate's genus change, and also "Obstruction 0" in the campaign notes.
- **(d)** Interior non-smooth fibre points can be avoided by a general linear projection (codimension-2 count). Points at infinity cannot.
- **(e)** $d=1$: $W=\mathbb A^1\smallsetminus\{x^p=t\}$ has an inseparable boundary point in every compactification. So no "elementary fibration over a point" with étale boundary exists.

### C8 — $\lambda$-iterates and transcendence degree
For $x$ transcendental over $K_1$, the elements $\lambda_i(x)$, $\lambda_j(\lambda_i(x)),\dots$ can be algebraically independent over $K_1(x)$. For a generic $x$ in $\mathbb F_p((t))$, $K_1(x)^{\lambda}$ can have infinite td. This is the imperfect analogue of the campaign's "infinite unfolding" stall in $\mathbb Z[1/p]$-towers (§5).

---

## 4. New lemmas needed (ranked by difficulty, hardest first)

Throughout, $K$, $K_1$, $K_2$ are models of $T'_0$ (§1), with $K_1\subseteq_{\mathcal L}K_2$.

### NB-1 — fibration over an imperfect base (item i). *Hardest.*

**NB-1a (conjecture).** Let $k$ be a field of characteristic $p$ with $[k:k^p]=p$ (e.g. $k=K_1$). Let $W/k$ be smooth, geometrically integral, affine, of dimension $d\ge2$. Then there exist:
- a dense open $W^\circ\subseteq W$;
- a smooth geometrically integral $X/k$ of dimension $d-1$;
- a factorization $W^\circ=\bar C\smallsetminus Z\to X$

such that $\bar C\to X$ is smooth projective with geometrically integral 1-dimensional fibres and $Z\to X$ is finite étale surjective. This is an Artin elementary fibration [SGA 4, XI, Déf. 3.1].

If NB-1a holds:
- $K_1(X)\to K_2$ makes the base a field $A$ over which everything is separable;
- the $K_B'^{1/p^e}$ trick is unnecessary;
- `lem:baseconditions` ports;
- inseparability is pushed entirely into (RMC$_1$) over $A$.

**Status / doubt.**
- Artin's theorem [SGA 4, XI, Prop. 3.3] is for algebraically closed fields. Extensions to infinite perfect fields are standard.
- I found no imperfect-field version. A MathOverflow remark asserting it over all infinite fields should not be relied upon: C7(e) already shows the $d=1$ form fails.
- A geometrically non-reduced boundary component $Z_0$ cannot be finite étale over a smooth $X$. So it must be **vertical**.
- *For $p=2$:* $Z_0=\{G_0^2+tG_1^2=0\}\subseteq\mathbb A^2$ becomes vertical for $\pi=G_1/G_0$, since $Z_0=\{\pi^2=1/t\}$ off $\{G_0=G_1=0\}$. The same works for $Z_0=\{y^p=tx^p\}$ with $\pi=y/x$.
- *For $p\ge3$:* take $W=\mathbb A^2\smallsetminus Z_0$ with $Z_0=\{\sum_{k<p}t^kG_k^p=0\}$ and three or more independent $G_k$. Every pencil making $Z_0$ vertical has base points on $Z_0$. But the separable points of $Z_0$ are only $\{G_0=\dots=G_{p-1}=0\}$ (by $\lambda$-uniqueness). **NB-1a may be false for $p\ge3$**; this should be checked first.

**NB-1b (fallback, conjecture).** A $\lambda$-enriched induction. Replace (RMC$_d$) by (RMC$_{d,r}$), where $r$ bounds the number of $\lambda$-conditions, and show the reductions decrease $(d,r)$ in a well-founded order. C8 shows naive $\lambda$-closure does not terminate, so a rank controlling $\lambda$-iterates is needed. This is hard.

**NB-1c (alternative).** Accept horizontal inseparable boundary points ("inseparable marks") and treat them via IP-1 in (RMC$_1$).

**Literature.**
- Temkin's inseparable local uniformization: every valuation on a function field is uniformized after a purely inseparable alteration (Temkin 2013). This is *not* directly usable, because $K_2$ has $p$-degree 1 and cannot absorb purely inseparable extensions of $K_1(W)$ of transcendental type.
- Temkin's $p$-alterations (Temkin 2017): the bottom is purely inseparable, the top separable.
- de Jong's alterations (de Jong 1996). Generically étale alterations exist over perfect fields; for imperfect $k$ one must hedge.

These are tools, not solutions.

### NC-1 — non-covering in $\mathbb F_p((t))$ and its uniform version (item ii)

Setting: $r\in\Gamma_K$, $D=\{v(x)>r\}$, $L'/K$ finite separable, and $f_1,\dots,f_N$ rational functions over $L'$ without poles on $D$.

**NC-1(a) partition principle — proved for $K=\mathbb F_p((t))$.** If $D(K)\subseteq\bigcup_jf_j^{-1}(\wp(L'))$, then there are finitely many $K$-rational closed discs $B_i$ (centres in $K$, radii in $\Gamma_K$) partitioning $D(K)$ such that on each $B_i$ some $f_j$ splits analytically over $L'$.

*Proof.*
1. $\wp(L')\supseteq\mathfrak m_{L'}$ is open, so each covered point has a ball on which the same $f_j$ takes values in $\wp(L')$.
2. Shrinking that ball, $f_j-f_j(x_i)\in\mathfrak m_{L'}\langle z\rangle$, which splits by $y=-\sum g^{p^k}$.
3. $D(K)$ is compact ($K$ locally compact, residue field finite), so finitely many balls suffice.
4. Discs in a non-archimedean field are nested or disjoint, so the cover can be refined to a partition. ∎

So in $\mathbb F_p((t))$ itself, "non-covering" is equivalent to "no finite partition into split balls". C1 is the simplest instance. The content of NC-1 is **uniformity**.

**NC-1(b) quantitative count (conjecture, likely provable).** For $\beta\in L'^\times$ and $\delta\in\Gamma_K$ with $v(\beta)+\delta<0$, the $\mathbb F_p$-dimension of the image of $\{u\in K:v(u)\ge\delta\}\to L'/\wp(L')$, $u\mapsto\beta u$, is
$$\ \ge c_1(-v(\beta)-\delta)-c_2(L'/K)$$
with $c_1=1-1/p$ for $L'=K$. Combined with Haar measure (B. H. Neumann-style), this would give: if $\sum_j 1/m_j<1$, where $m_j$ is the index of the relevant subgroup, then the $f_j$ do not cover.

**NC-1(c) definability (conjecture — the real target).** There is a quantifier-free $\mathcal L$-formula $\mathrm{Cov}(\text{data})$, possibly with $\lambda$-terms and $\mathrm{Sol}_d$, that decides "the $f_j$ cover $D(K)$" uniformly in all models $K\models T'_0$, and is true in $\mathbb F_p((t))$ exactly when they cover. This is needed because (G4') must have quantifier-free hypotheses. The paper notes (around l.802) that $\forall$- and $\exists x$-hypotheses do not transfer from $p_A$ to $p_K$.

*Difficulty.* Already in C1 the partition depth is governed by $-v(\beta)$. In a nonstandard model this depth is nonstandard, so $\mathrm{Cov}$ cannot be a finite disjunction over digit choices.

*Heuristic route.* When $f_j$ are affine in additive polynomials, $f_j^{-1}(\wp)$ restricted to a disc is an affine $\mathbb F_p$-subspace. Coverage of an $\mathbb F_p$-space by finitely many affine subspaces depends only on the intersection lattice (C1 = $p$ parallel hyperplanes). So it should be quantifier-free expressible in rank data. General $f_j$ would reduce to this by linearization on small discs. Unproved.

**NC-1(d) unpeelable terms (conjecture).** Terms $s^ib^px^{pm}$ with $v$-data that cannot be removed by $\wp$ over discrete $\Gamma$ (the `thm:pole`/W1 situation). Proposal: treat $u\mapsto a(cu)^p$ as a semilinear perturbation of the linear map in (c), and show the intersection lattice is still computable.

### DS-1 — $K$-points of $G$-stable discs, and transfer (item ii, continued)

Setting: $K'/K$ finite Galois with group $G$, $\alpha\in K'$, $r\in\mathbb Q\Gamma_K$, $D=\{v(X-\alpha)>r\}$ a $G$-stable disc. Put $\delta_K(\alpha):=\sup_{x\in K}v(x-\alpha)$.

**DS-1(a) (proved modulo a reference check).** If $K$ is algebraically maximal, the sup is a maximum, and $D(K)\neq\emptyset\iff\delta_K(\alpha)>r$. Models of $\mathrm{Th}(\mathbb F_p((t)))$ are algebraically maximal, for three reasons:
- $\mathbb F_p((t))$ is extremal (Azgin–Kuhlmann–Pop 2012);
- extremality is elementary;
- extremal fields are algebraically maximal (AKP; I have not rechecked whether their statement gives full defectlessness, see (b)).

*Example.* For $\alpha=\sum_{i<p}c_iy^i$ in an AS extension $K(y)$, $y^p-y=a$ with $v(a)<0$ and $p\nmid v(a)$:
$$\delta_K(\alpha)=\min_{i\ge1}\big(v(c_i)+i\,v(y)\big).$$
These are the valuations of the $K$-linear valuation basis $1,y,\dots,y^{p-1}$. In C4, $\delta_K(t^2y)=(p-1)/p<1$.

**DS-1(b) (conjecture).** $\delta_K(\alpha)$ is given, uniformly in models, by a quantifier-free expression in the coefficients of the minimal polynomial of $\alpha$ over $K$. Consequently, in `lem:baseconditions` the condition "$D(K)\neq\emptyset$" transfers from $p_A$ (base field $A$) to $p_K$ with algebraic witnesses.

*Route.* Use valuation bases, which exist if finite extensions of models are defectless. The relevant criterion is Kuhlmann's: henselian defectless $\iff$ separable-algebraically maximal + inseparably defectless (Kuhlmann 2010, Thm 1.2, as recalled in the 2019 correction). Inseparable defectlessness is plausible because $K(t^{1/p^n})/K$ is totally ramified of degree $p^n$ in every model. *Hedge:* I have not proved every model of $T'$ is defectless.

### IP-1 — distance to inseparable points (item i, "can $K$-points approach inseparable points?")

**IP-1(a) (proved).** For $a\in K\smallsetminus K^p$ and $x\in K$:
$$v(x^p-a)\le\mu(a):=\min_{1\le i\le p-1}\big(p\,v(\lambda_i(a))+i\big),$$
with equality at $x=\lambda_0(a)$.

*Proof.* $x^p-a=(x-\lambda_0(a))^p-\sum_{i\ge1}\lambda_i(a)^pt^i$. The $p$ summands have valuations in the pairwise distinct cosets $p\Gamma+i$, using the $\mathbb Z$-group axiom. So the valuation is their minimum, which is $\le\mu(a)$, with equality when $x=\lambda_0(a)$. ∎

So $K$-points stay at distance $v(x-a^{1/p})\le\mu(a)/p$ from the inseparable point $a^{1/p}$: **the inseparable point is a "hole" of $\lambda$-definable radius.** This is how $\lambda$-coordinates, i.e. the $p$-basis $\{t\}$, enter the geometry.

**IP-1(b) (conjecture).** For a smooth curve $C/K$ and a closed point $P$ with $\kappa(P)/K$ inseparable:
- $\sup_{x\in C(K)}v(T_P(x))<\infty$, where $T_P$ is a local equation;
- the bound is given by $\lambda$-terms in the coefficients, uniformly in models.

In $\mathbb F_p((t))$, finiteness holds: $C(K)$ is closed in $C(\hat F)$, which follows from completeness. Uniformity is the issue.

**IP-1(c) (proposal).** Add a configuration type "holed disc" (a disc minus a $\lambda$-definable neighbourhood of an inseparable point) to §6, with its own (G4')-axiom. In families the $\lambda$-data is transcendental over the base, which is where it interacts with NB-1b/C8. For $d=1$ there is no family and this is fine.

### PU-1 — $p$-part of `lem:baseA`(3) (conjecture / to check)
Let $A$ and $A'$ be as in `lem:baseA`. The analogue to prove is: $\Gamma_{A'K_2}/\Gamma_{A'}$ is torsion-free.

*Bypass (to check).* Suppose $\gamma_*\in\Gamma_{K_2}$ with $p\gamma_*=v(a)$, $a\in A'$. Then a root of $Y^p-sY-a$ with $v(s)>(p-1)\gamma_*$ has valuation $\gamma_*$ (Newton polygon), and the polynomial is separable. So $\gamma_*$ can be realized by a separable extension of $A'$. Whether the root can be chosen inside $K_2$ (as the argument needs) is open.

### RS-1 — radius selection in $\mathbb Z$-groups (proved)
Let $A'\subseteq K_2$ with $t\in A'$. Let $\gamma_*\in\Gamma_{K_2}\smallsetminus\mathbb Q\Gamma_{A'}$ lie in $(\alpha,\beta)$, with $\alpha,\beta\in\mathbb Q\Gamma_{A'}$ (in the divisible hull). Then $\beta-\alpha>n\cdot v(t)$ for every standard $n$.

*Proof.* Suppose $\beta-\alpha<n$ and $m\alpha\in\Gamma_{A'}$. Then $m\gamma_*\in(m\alpha,m\alpha+mn)$. In the $\mathbb Z$-group $\Gamma_{K_2}$ this forces $m\gamma_*=m\alpha+k\cdot v(t)$ with $0<k<mn$. Hence $m\gamma_*\in\Gamma_{A'}$, a contradiction. ∎

So add "$\beta-\alpha>c$", for a standard $c$ read off from the configuration, to the hypotheses $\Theta$ of `lem:baseconditions`. Then an admissible radius $\gamma\in\Gamma_K\cap(\alpha,\beta)$ exists. This replaces the density used in `thm:circle`.

### AX-1 — root-extraction axiom (routine)
For each chart datum of `prop:coeff`/`rem:half` (with $E$, $\tau$, $\tilde A$, $m_0$ as there), add the axiom
$$\forall P\in\mathcal V'_r(K)\ \exists y\ \ \tau(P)^{m_0p^E}y^{p^E}=\tilde A(P).$$
The exact shape should be copied from the conclusion of `prop:coeff`.
- It is true in $\mathbb F_p((t))$: Laurent coefficients are computed in the complete field.
- It is true in $\mathbb F_p(t)^h$: the coefficients are separable algebraic over $\mathrm{Frac}(A)$ and lie in the completion, hence in the henselization by (H2).
- It is also needed for finite extensions; state it relative to $K'$.

### PM-1 — prime model and Kuhlmann's problem (item iv)
**(a) (to check).** $\mathbb F_p(t)^h\models T'$. For $T'_0$, AX-1 and (G3) this holds by the arguments above. For (G4') it requires the hypotheses to be algebraic/quantifier-free, so that the paper's density + Krasner + openness transfer applies.

**(b) (proved).** $\mathbb F_p(t)^h$ embeds uniquely into every $K\models T'_0$, as an $\mathcal L$-substructure (Lemma L).

**Consequence.** If $T'$ is model-complete and (a) holds, then $\mathbb F_p(t)^h\preceq\mathbb F_p((t))$. Kuhlmann's 2025 Singapore talk lists this as **Open Problem 6**, recording that existential closedness of $\mathbb F_p(t)^h$ in $\mathbb F_p((t))$ is known. The same talk notes that "henselian, defectless, $\mathbb Z$-group, residue field $\mathbb F_p$" does **not** give a complete theory. This is consistent with C1: something like (G4') is genuinely needed.

A claim attributed to a Rideau-Kikuchi–Scanlon seminar talk, mentioned in comments on MathOverflow 351986, is unpublished as far as I could verify. It should not be cited as a result.

---

## 5. Campaign walls → ledger lemmas

| Wall (repo location) | Ledger lemma / counterexample | Comment |
|---|---|---|
| W1 wild-on-wild, Obs-3: unbounded $p^k$ towers (`phase2_ukp3/UNCONDITIONAL_PHI2_2P_SMALLP_AND_WILD_FRONTIER.md` L195–198) | NC-1(b), NC-1(d) | Unbounded towers are the nonstandard-depth phenomenon of C1/C2. |
| W1 Obs-2: shallow $v(c)$ / dynamic $\beta_k$ (same file) | NC-1(c), low-weight regime | C1 is exactly a low-weight covering. |
| W1 Obs-1: sheet-varying coupling (same file) | DS-1 | $G$-stable discs whose $K$-points depend on sheet data (C4). |
| W1(e) branch locus / non-monic $Q_2^p$ (`ROUND33_CLOUD_HANDOFF.md` L47) | IP-1, NB-1a | Inseparable branch points are the holes of IP-1(a). |
| $\mathbb Z[1/p]$ infinite-unfolding stall (`phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md` §5 ~L269; README ~L113) | C8, NC-1(c) | In the perfect hull, `thm:disc` bypassed unfolding via density/almost purity. Over $\mathbb F_p((t))$ that bypass is gone. "ADF nonzero-slot / Cartier $p$-basis descent" corresponds to AX-1 + $\lambda$-normal forms. |
| (O1) imperfect-base profile (`notes/dreamer_wave10.md:191`; `lab/LAB_R34_ZR_SUBABHYANKAR_O1_O2_ASSAULT.md`) | NB-1a, row 54 (`lem:purelyinsep`) | (O1) is the failure of $K_B'^{1/p^e}\subseteq K_2$ (C7a). |
| (O2) torsion profile (same lab file) | PU-1 | |
| Obstruction 0: Tate genus change (`notes/dreamer_wave1.md:32`) | C7(c), NB-1a | Non-normal fibres over imperfect generic points. |
| $t\cdot C_{0,1}(y)^2$ term (`audits/audit_swarm2_initial.md`) | NC-1(d) | Unpeelable term. |
| wave43 $\lambda$-preservation claim (`notes/fpt_fusion_imperfect_frattini_bertini_wave43.md`) | Lemma L | Agrees, with the caveat that td grows (row 11, C8). |
| Pillar 2: transcendental pseudo-limits | DS-1(b), NC-1 | $w_2$ immediate over $A'$. In the perfect hull this is absorbed by `thm:disc`. Here it requires DS-1(b) (defectlessness / valuation bases). |

(Paths are as found in the campaign repo during reading. Line numbers are approximate where marked "~".)

---

## 6. Notes on the paper (respectful; the paper has been expertly reviewed)

1. **l.844, notational slip.** After replacing $K'_B$ by $K_B'^{1/p^e}$, the relevant function field should be written $K_1(W)\,K_B'^{1/p^e}$ rather than $K_1(W)$. This is harmless in the perfect setting, since $\phi$ is purely inseparable and `lem:purelyinsep` identifies points.
2. **`lem:baseA`(3).** It is correct in the perfect case. It might be dispensable via a separable auxiliary element as in PU-1, which would make the §6 argument more portable. This is a suggestion, not a correction.
3. **§5 dependence.** §5 depends essentially on almost purity and on density/$p$-divisibility of $\mathbb Z[1/p]$, and the paper says so correctly. C1–C4 show this dependence is sharp: each of `lem:infinite`, `thm:noncover`, `lem:almostpurity`, `thm:descent`(1) fails over $\mathbb F_p((t))$.
4. **No errors found.** I found no genuine mathematical errors in §2 (Frattini), §3 (`prop:coeff`, `prop:transfer`), §5 or §6, as read for this ledger. This is not a full referee check.

---

## 7. References (verified by search during this audit; consult originals for exact statements)

- M. Artin, Exp. XI in SGA 4, t. 3, LNM 305 (1973): elementary fibrations, Déf. 3.1, Prop. 3.3.
- M. Temkin, *Inseparable local uniformization*, J. Algebra 373 (2013) 65–119; arXiv:0804.1554.
- M. Temkin, *Tame distillation and desingularization by $p$-alterations*, Ann. of Math. 186 (2017); arXiv:1508.06255.
- L. Illusie, M. Temkin, Exp. X in *Travaux de Gabber sur l'uniformisation locale…*, Astérisque 363–364 (2014).
- A. J. de Jong, *Smoothness, semi-stability and alterations*, Publ. Math. IHÉS 83 (1996).
- F.-V. Kuhlmann, *Valuation theoretic and model theoretic aspects of local uniformization*, JSL (2001); arXiv:math/9807186. (Cited for background on the model theory of $\mathbb F_p((t))$; consult for exact scope.)
- F.-V. Kuhlmann, *A classification of Artin–Schreier defect extensions and characterizations of defectless fields*, Illinois J. Math. 54 (2010) 397–448; arXiv:1003.5639; correction in Illinois J. Math. 63(3) (2019), recalling Thm 1.2.
- F.-V. Kuhlmann, *The algebra and model theory of tame valued fields*, J. reine angew. Math. 719 (2016); arXiv:1304.0194 (Thm 5.9).
- F.-V. Kuhlmann, talk slides, Singapore, June 2025 (fvkuhlmann.de/TalkSingapore2025Jun20nopause.pdf): Open Problem 6.
- F.-V. Kuhlmann, A. Rzepka, *The valuation theory of deeply ramified fields and its connection with defect extensions*, Trans. AMS; arXiv:1811.04396.
- S. Azgin, F.-V. Kuhlmann, F. Pop, *Characterization of extremal valued fields*, Proc. AMS 140 (2012) 1535–1547.
- S. Anscombe, F.-V. Kuhlmann, *Notes on extremal and tame valued fields*, arXiv:1407.3759.
- S. Anscombe, A. Fehm, *The existential theory of equicharacteristic henselian valued fields*, Algebra & Number Theory 10 (2016).
- S. Anscombe, P. Dittmann, A. Fehm, *Denseness results in the theory of algebraic fields* / axiomatizing the existential theory of $\mathbb F_q((t))$, Algebra & Number Theory 17 (2023). (Check exact title before citing.)
- J. Denef, H. Schoutens, *On the decidability of the existential theory of $\mathbb F_p[[t]]$*, Fields Inst. Commun. 33 (2003).
- MathOverflow question 351986 (comments mentioning an unpublished Rideau-Kikuchi–Scanlon claim). *Not a citable result.*

*Deliberately not cited* (could not verify): uniform Greenberg-type bounds as used in some campaign notes; a uniformity claim attributed to BDLvdD; the strategy memo's "Kuhlmann et al. 2026"; an IAS preprint attributed to Bhatt.
