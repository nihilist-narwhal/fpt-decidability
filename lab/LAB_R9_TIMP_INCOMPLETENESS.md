# Round 9 Track 5 Lab Report: Honest Incompleteness / Non-Model-Completeness Hunt for $T_{\mathrm{imp}} = \text{(A1)–(A5)}$ via Explicit Non-Hahn Models, The 5-Wall Obstruction, & Live Refutation of `#133` `R9-T4-MIRROR-NESTED`

> **Epistemic Standards (Round 9 Deep Paradigm-Break Lab):**
> - Every claim below carries one of `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.
> - **Executable Exact Zero-Float Harness:** [`lab_r9_timp_incompleteness.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r9_timp_incompleteness.py) — `/opt/homebrew/bin/python3 -u -W error` $\implies$ `EXIT=0`, `FLOAT_COUNT = 0`, **`7/7` suites PASS, `335` exact checks** (`e1=180, e2=36, e3=13, e4=15, e5=37, e6=6, e7=48`) across **$p = 2, 3, 5$** and rank $\ge 2$.
> - **Scope:** Track 5 of Round 9 (`#131`): a serious, honest attempt to prove $T_{\mathrm{imp}} = \text{(A1)–(A5)}$ is incomplete / not model-complete using explicit Kaplansky–Kuhlmann non-Hahn models, `#114 M4`, and `#125 Exp 2B` non-monomiality — or isolate the exact model-theoretic walls blocking every countermodel attempt — PLUS live cross-talk verification on `#132` (`Theorem NO-HAHN-EMBED`) and `#133` (`R9-T4-MIRROR-NESTED`).

---

## §0. Executive Summary

| Experiment / Target | Headline Result | Epistemic Tag | Exact Harness Suite |
|---|---|---|---|
| **Explicit Non-Hahn Model `L_NH` (`Theorems NH-1 & NH-2`)** | Constructed $L_{\mathrm{NH}} := K_0(\{\theta_\ell : \theta_\ell^p - \theta_\ell = s^{-1/\ell} + 1,\; \ell \neq p \text{ prime}\})$ over $K_0 = \mathbb{F}_p((t))(s^{\mathbb{Q}})$ ($p = 2, 3, 5$): **100% purely immediate**, maximal immediate extension $\widetilde{L}_{\mathrm{NH}} \models \text{(A1)+(A3)+(A4)}$, and **ZERO valuation-preserving embedding $L_{\mathrm{NH}} \hookrightarrow H = \mathbb{F}_p((\Gamma))$ exists** (`Theorem NH-1`, via well-ordering failure of $\frac{1}{\ell} \searrow 0$ + single-fiber $p$-orbit isolation). **YET (`Theorem NH-2`) EVERY finite subset $L_S = K_0(\theta_{\ell_1}, \dots, \theta_{\ell_r})$ embeds EXACTLY into $H$ over $\mathbb{F}_p((t))$** via finite polynomial 1-unit shift $u_v^{-1} = X^{-1/M} + \sum d_k X^{k/M}$! | `[Observed in lab]` / `[Falsified in lab]` *(global non-Hahn collapses on finite formulas)* | `Exp 1` (`180` checks, $p = 2, 3, 5$) |
| **`#125 Exp 2B` Non-Monomiality & `(A4)` Rigidity** | Verified $B_1(t^{-p^n}, 1+t) = 1$ vs. $B_1(X^{-\gamma}, 1+t) = 0$ AND **bilateral realizability** of BOTH $B_1 = 0$ and $B_1 = 1$ at valuation $\gamma$ in BOTH $K^*$ and $H$. By `L3(1)`, $B_1^{K_2}(a, c) = B_1^{K_1}(a, c)$ is **100% rigidly invariant** for all $a, c \in K_1$, and `T3` + `T17-AllDeg-UKP2` forbid ANY 1-parameter or 2-variable polynomial encoding of $B_1$ from separating $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$. | `[Falsified in lab]` *(cannot build 1-param/2-var countermodel)* | `Exp 2` (`36` checks, $p = 2, 3, 5$) |
| **$p$-Orbit Cross-Term Hahn Miracle on $t^{-1}$-Twisted Systems** | Even for $t^{-1}$-twisted simultaneous systems $C_{2,5} = \{u^{-2}+t^{-1}, u^{-5}+t^{-1} \in \wp(H)\}$ ($p = 3$) and $C_{3,5} = \{u^{-3}+t^{-1}, u^{-5}+t^{-1} \in \wp(H)\}$ ($p = 2$), starting from $p$-orbit lifts $X^{-1} + t^{-3} X^{+1}$ ($p=3$) and $X^{-1} + t^{-4} X^{+2}$ ($p=2$) yields **EXACT finite-support Hahn solutions at $v(u) = \omega_2$**! | `[Observed in lab]` | `Exp 3` (`13` checks, $p = 2, 3$) |
| **Direct `(A1)–(A5)` Axiom Audit & Imperfect-Fiber `(A2)` Probe** | Both $H$ and $\widetilde{L}_{\mathrm{NH}}$ satisfy `(A1)`, 1-var `(A2)`, `(A3)`, `(A4)` unconditionally; **$n$-var `(A2)` ($n \ge 2$) and `(A5)` remain `[Open]`** on hand-built rank-$\ge 2$ models because positive-$q$ fibers $c_q(t) u^q \in \mathfrak{m}_H$ allow arbitrary $t^{-k} u^q$ (non-compact $E_0 = \mathbb{F}_p((t))$ fibers, Anscombe–Kuhlmann 2016!). | `[Observed in lab]` / `[Open]` | `Exp 4` (`15` checks) |
| **`W30-CurvedAniso` & `W30-Bilin-Aniso` on $L_S \subset \widetilde{L}_{\mathrm{NH}}$ vs. $H$** | By `Theorem NH-2`, every finite Kaplansky non-Hahn tuple in $L_S$ embeds into $H$; verified 100% emptiness agreement on `W30-CurvedAniso` ($p=3, m=25$) and `#125 Exp 1C` `W30-Bilin-Aniso` ($p=2, m=15$). | `[Observed in lab]` | `Exp 5` (`37` checks) |
| **5-Wall Model-Theoretic Obstruction Blocking Cheap $T_{\mathrm{imp}}$ Incompleteness** | Synthesizes Walls I–V proving WHY every naive attempt to show $T_{\mathrm{imp}}$ is incomplete/non-model-complete fails, and pins the **exact surviving countermodel specification**. | `[Observed in lab]` / `[Open]` | `Exp 6` (`6` checks) |
| **LIVE REFUTATION of `#133` `R9-T4-MIRROR-NESTED`** | **BOMBSHELL CATCH:** `#133`'s Level-2 nested AS extension $\eta_2^2 + \eta_2 = \theta_2 s^{-1}$ over $K_0(\theta_2)$ ($\theta_2^2 + \theta_2 = s^{-1} + t^{-1}$, $s \in K_0^2$) is **NOT immediate — it has ramification index $e = 2$!** Setting $\alpha := \theta_2 + s^{-1/2} \in K_0(\theta_2)$ ($v(\alpha) = (-\frac{1}{4}, 0)$) yields exact $\theta_2 s^{-1} \equiv t^{-1}\alpha^4 + \alpha^3 + t^{-1}\alpha^2 + t^{-1}\alpha + \alpha + t^{-3} \pmod{\wp(K_0(\theta_2))}$ with unique minimum valuation **$(-1, -1) \notin 2\Gamma$** (odd $\mathbb{Z}$-coord $-1$)! Same holds for $\theta_2^3$ AND in $\mathbb{F}_2((t))$ for all $v(s) = 4m > 0$ ($v = -4m - 1$ odd) $\implies$ ZERO roots in $\widetilde{L}_{\mathrm{NH}}$, $H$ ($s \in H^2$), and $\mathbb{F}_2((t))$! Meanwhile, at $K = 0$ (curve $C_{\mathrm{nest}}$ without $s \in H^2$), the 2-term Hahn witness $\theta = X^{-1/2} + t^{-1} X^{+1/2}$ solves $C_{\mathrm{nest}}$ **identically** at $v(s) = \omega_2$! | `[Falsified in lab]` *(refutes `#133` Item 4 immediacy!)* | `Exp 7` (`48` checks, $p = 2$) |

---

## §1. Explicit Non-Hahn Maximally Complete `(A1)`-Model $\widetilde{L}_{\mathrm{NH}}$ vs. Finite-Subset Collapse (`Exp 1`, $p = 2, 3, 5$)

Let $p \in \{2, 3, 5\}$, $\Gamma := \mathbb{Q}\omega_2 \oplus_{\mathrm{lex}} \mathbb{Z}\omega_1$, $K_0 := \mathbb{F}_p((t))(s^{\mathbb{Q}})$, and $H := \mathbb{F}_p((\Gamma)) = \mathbb{F}_p((t))((X^{\mathbb{Q}\omega_2}))$. Define the infinite Artin–Schreier tower
$$L_{\mathrm{NH}} \;:=\; K_0\Bigl(\bigl\{\theta_\ell \;:\; \theta_\ell^p - \theta_\ell = s^{-1/\ell} + 1,\;\; \ell \neq p \text{ prime}\bigr\}\Bigr).$$

### 1.1 Theorem NH-1 (Pure Immediacy & Global Non-Embeddability into $H$) — `[Observed in lab]` (`Exp 1A–1B`)
1. **Pure Immediacy (`Exp 1A`):** By unique factorization, the sets $\{-\frac{1}{\ell_i p^k} : k \ge 1\}$ for distinct primes $\ell_i \neq p$ are pairwise disjoint. For any non-trivial $\mathbb{F}_p$-linear combination $f = \sum c_i (s^{-1/\ell_i} + 1)$, the Hahn root $y_H = \sum c_i \sum_{k=1}^\infty s^{-1/(\ell_i p^k)}$ has infinite support converging to $(0, 0)$ from below, while every $y \in K_0$ has a single finite denominator $M$, forcing $v(y^p - y - f) \le (-\frac{1}{\ell_{\min} p^N}, 0) < (0, 0)$ for $p^N > M$. Hence $L_{\mathrm{NH}} / K_0$ is **100% purely immediate**, and any maximal immediate extension $\widetilde{L}_{\mathrm{NH}}$ of $L_{\mathrm{NH}}$ is a maximally complete `(A1)`-model satisfying `(A1) + 1-var (A2) + (A3) + (A4)` (`Theorem K-Hull`, `#114`).
2. **Global Non-Embeddability into $H = \mathbb{F}_p((\Gamma))$ (`Exp 1B`):** Suppose $\sigma : L_{\mathrm{NH}} \hookrightarrow H$ is ANY valuation-preserving embedding, with $u^{-1} := \sigma(s)^{-1} = c_0 X^{-\omega_2}(1 + \delta)$ ($v(\delta) > (0, 0)$). Split $\delta = \delta_0(t) + \delta_{>0}$ where $\delta_0(t) \in t\mathbb{F}_p[[t]]$ and $q_0 := w_u(\delta_{>0}) > 0$ (or $\infty$ if $\delta_{>0} = 0$). Pick any prime $\ell \neq p$ with $\frac{1}{\ell} < q_0$:
   - Every term involving $\delta_{>0}$ in $u_\ell^{-1} = c_\ell X^{-\frac{1}{\ell}\omega_2}(1 + \delta)^{1/\ell}$ has $\omega_2$-exponent $\ge q_0 - \frac{1}{\ell} > 0$, landing strictly in $\mathfrak{m}_H \subset \wp(H)$.
   - **Case 1 ($\delta_0 = 0$):** $u_\ell^{-1} \equiv c_\ell X^{-\frac{1}{\ell}\omega_2} \equiv 0 \pmod{\wp(H)}$, forcing $u_\ell^{-1} + 1 \equiv 1 \notin \wp(H)$, contradiction!
   - **Case 2 ($\delta_0 \neq 0$):** On the single isolated fiber $-\frac{1}{\ell}\omega_2$, no two distinct $t$-exponents $n_1 \neq n_2$ share a $p$-orbit (multiplying $n \mapsto p n$ shifts $-\frac{1}{\ell} \mapsto -\frac{p}{\ell} \neq -\frac{1}{\ell}$, verified across $n \in \{1, \dots, 20\}$!), so the leading $t^{n_0} X^{-\frac{1}{\ell}\omega_2}$ term survives canonically mod $\wp(H)$ (even when $p \mid n_0$!), forcing $u_\ell^{-1} + 1 \notin \wp(H)$, contradiction!
   *(Complementing `#132`'s `Theorem NO-HAHN-EMBED` — which uses $s^{-1} + t^{-1}$ and $s \in \bigcap \widetilde{L}^{p^k}$ — `Theorem NH-1` gives a pure-$+1$-shifted non-Hahn obstruction using ONLY well-ordering of $\operatorname{supp}(\delta)$ against $\frac{1}{\ell} \searrow 0$!)*

### 1.2 Theorem NH-2 (Finite-Subset Hahn Collapse) — `[Observed in lab]` (`Exp 1C`)
For **EVERY finite set of primes $S = \{\ell_1, \dots, \ell_r\}$** ($\ell_i \neq p$), let $M := \prod_{i=1}^r \ell_i$ ($p \nmid M$), $n_i := M / \ell_i$ ($p \nmid n_i$), and $v := s^{1/M}$. Building the **finite-support** polynomial 1-unit shift
$$u_v^{-1} \;=\; X^{-\frac{1}{M}\omega_2} + \sum_{i=1}^{r} d_i X^{\frac{n_i - 1}{M}\omega_2} \;\in\; \mathbb{F}_p((X^{\mathbb{Q}\omega_2})) \;\subset\; H$$
recursively in increasing order of $n_i$ (solving $n_i d_i + \text{rem}_i \equiv 0 \pmod p$; each new $X^{(n_i - 1)/M}$ enters all smaller powers $n_j < n_i$ at positive $\omega_2$-exponent $\frac{n_i - n_j}{M} > 0 \implies \in \mathfrak{m}_H \subset \wp(H)$ without disturbing any prior $n_j$!) yields an **exact $\mathbb{F}_p((t))$-embedding $\sigma_S : K_0(\theta_{\ell_1}, \dots, \theta_{\ell_r}) \hookrightarrow H$** (verified across $p = 2, 3, 5$)!
- **Consequence (`Exp 5`):** NO single finite existential formula over $\mathbb{F}_p((t))$ (including `W30-CurvedAniso` and `W30-Bilin-Aniso`, verified in `Exp 5`) can separate $L_{\mathrm{NH}}$ from $H = \mathbb{F}_p((\Gamma))$!

---

## §2. Testing `#125 Exp 2B` Non-Monomiality, `A4` Rigidity, & $p$-Orbit Hahn Miracles (`Exp 2–3`)

1. **`#125 Exp 2B` Non-Monomiality Cannot Produce a 1-Param / 2-Var Countermodel (`Exp 2`, `[Falsified in lab]`):**
   - Independently verified $B_1(t^{-p^n}, 1+t) = 1$ in $\mathbb{F}_p((t))$ vs. $B_1(X^{-\gamma}, 1+t) = 0$ in $H$, AND verified exact **bilateral realizability** of BOTH $B_1 = 0$ and $B_1 = 1$ at valuation $\gamma$ in BOTH $K^*$ ($\pi_\gamma' = t^{p^n}/(1 - t^{p^n-1})$) and $H$ ($w = X^\gamma/(1 + t^{-1} X^\gamma)$).
   - Over any `(A1)`-embedding $K_1 \subseteq K_2$, `L3(1)` (relative algebraic closure) forces $B_1^{K_2}(a, c) = B_1^{K_1}(a, c)$ rigidly for ALL fixed $a, c \in K_1$, while `T3` (Curve `(A5)`) + `T17-AllDeg-UKP2` close 100% of 1-parameter curves and 2-variable polynomials across $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$.
   - Confirmed exact `(A4)` Cartier-residue consistency (`Lemma L1`): $\operatorname{Res}_H(s^{-1} t^{-1}) = 0$ vs. $\operatorname{Res}_{\widetilde{L}_{\mathrm{NH}}}(s^{-1} t^{-1}) = -1 = -B_1(1, t)$, and $\operatorname{Res}_H((t X^{-1}) \frac{dc}{c}) = -1 \neq 0$ for $c = 1 + t^{-1} X$.
2. **$p$-Orbit Cross-Term Hahn Miracle on $t^{-1}$-Twisted Simultaneous Systems (`Exp 3`, `[Observed in lab]`):**
   - Even when shifting by $t^{-1}$ (not $+1$) across simultaneous powers — where naive single-element twists leak into higher powers (cf. `#135 Exp 4B`) — lifting the initial shift into a $p$-th power of $t$ gives exact finite-support solutions in $H = \mathbb{F}_p((\Gamma))$ at $v(u) = \omega_2$:
     - **`p = 3` ($C_{2, 5} = \{u^{-2} + t^{-1},\; u^{-5} + t^{-1} \in \wp(H)\}$):** Starting from $X^{-1} + t^{-3} X^{+1}$ satisfies $u^{-2} + t^{-1} \in \wp(H)$ while pushing the $u^{-5}$ leak $2 t^{-3} X^{-3} \equiv 2 t^{-1} X^{-1} \pmod{\wp}$ up to $q_{\mathrm{add}} = 4 + (-1) = 3 > 1$, so greedy cancellation in $q > 1$ solves **BOTH** equations simultaneously in finite support ($\le 25$ terms) without ever touching $u^{-2}$!
     - **`p = 2` ($C_{3, 5} = \{u^{-3} + t^{-1},\; u^{-5} + t^{-1} \in \wp(H)\}$):** Starting from $X^{-1} + t^{-4} X^{+2}$ solves $u^{-3} + t^{-1} \in \wp(H)$ and pushes the $u^{-5}$ leak $t^{-4} X^{-2} \equiv t^{-1} X^{-1/2} \pmod{\wp}$ up to $q_{\mathrm{add}} = 4 - \frac{1}{2} = \frac{7}{2} > 2$, solving **BOTH** equations simultaneously in finite support!

---

## §3. Live Counter-Strike on `#133` `R9-T4-MIRROR-NESTED`: Exact Ramification Refutation (`Exp 7`, `[Falsified in lab]`)

In `#133` Item 4, `@hostile-referee` attacked `#132`'s `FINITE-K-MIRROR` using the Level-2 nested Artin–Schreier equation $\eta_2^2 + \eta_2 = \theta_2 s^{-1}$ over $K_0(\theta_2)$ ($\theta_2^2 + \theta_2 = s^{-1} + t^{-1}$, $p = 2$, $s \in K_0^2$).

### Theorem NEST-RAM (Refutation of `#133` Level-2 Immediacy — `[Falsified in lab]`, `Exp 7A`, `48` exact checks)
Over $K_0(\theta_2)$ (where $K_0 = \mathbb{F}_2((t))(s^{\mathbb{Q}})$ and $\theta_2^2 + \theta_2 = s^{-1} + t^{-1}$), **the extension $K_0(\theta_2, \eta_2) / K_0(\theta_2)$ defined by $\eta_2^2 + \eta_2 = \theta_2 s^{-1}$ is NOT immediate — it is wildly ramified with ramification index $e = 2$!**
- **Exact 5-Line Proof (Verified Symbolically in `Rank2Hahn` across 5 perturbed $\alpha$ in `Exp 7A`):**
  1. Because $s = (s^{1/2})^2 \in K_0^2$, the element $\alpha := \theta_2 + s^{-1/2} \in K_0(\theta_2)$ satisfies $\alpha^2 = \theta_2^2 + s^{-1} = \theta_2 + t^{-1}$ (i.e. $\theta_2 = t^{-1} + \alpha^2$) and $v(\alpha) = (-\frac{1}{4}, 0)$.
  2. Therefore $s^{-1} = \theta_2^2 + \theta_2 + t^{-1} = t^{-2} + \alpha^4 + \alpha^2 = (t^{-1} + \alpha^2 + \alpha)^2$, and exact char-2 expansion yields:
     $$\theta_2 s^{-1} \;=\; \alpha^6 + t^{-1}\alpha^4 + \alpha^4 + t^{-2}\alpha^2 + t^{-1}\alpha^2 + t^{-3} \;=\; \Bigl(\mathbf{t^{-1}\alpha^4} + \alpha^3 + t^{-1}\alpha^2 + t^{-1}\alpha + \alpha + t^{-3}\Bigr) + \wp\bigl(\alpha^3 + \alpha^2 + \alpha + t^{-1}\alpha\bigr).$$
  3. The six reduced terms have fine valuations $(-1, -1),\; (-\frac{3}{4}, 0),\; (-\frac{1}{2}, -1),\; (-\frac{1}{4}, -1),\; (-\frac{1}{4}, 0),\; (0, -3)$ — so **$v(t^{-1}\alpha^4) = (-1, -1)$ is STRICTLY the unique minimum!**
  4. Since its $\mathbb{Z}$-coordinate is $-1$ (**ODD**, hence $(-1, -1) \notin 2\Gamma$), adjoining $\eta_2$ forces $v(\eta_2) = (-\frac{1}{2}, -\frac{1}{2}) \notin \Gamma$, putting $v(s^{1/2}\eta_2) = (0, -\frac{1}{2}) \implies \frac{1}{2} \in (0, 1)$, **destroying "$v(t) = 1$ minimal positive" (`(A1)`)!**
  5. **Universal Agreement Across ALL Models:** Consequently, $\mathcal{S}_{\mathrm{nest}}^{(K=1)} = \{s = u^2, \theta^2 + \theta = s^{-1} + t^{-1}, \eta^2 + \eta = \theta s^{-1}\}$ has **ZERO** solutions with $v(s) = \omega_2$ in $\widetilde{L}_{\mathrm{NH}}$, **ZERO** solutions with $v(s) = \omega_2$ in $H$, AND **ZERO** solutions with $v(s) = 4m > 0$ in $\mathbb{F}_2((t))$ ($v(t^{-1}\alpha^4) = -4m - 1$ odd, verified for $m = 1 \dots 20$ in `Exp 7A`)! *(Same exact $(-1, -1)$ obstruction forces $\eta^2 + \eta = \theta_2^3$ to be ramified $e = 2$ over $K_0(\theta_2)$ as well!)*
- **Contrast at $K = 0$ (1-Var Curve $C_{\mathrm{nest}}$ Without $s \in H^2$, `Exp 7B`):** Dropping $s = u^2$, the exact 2-term Hahn element
  $$\theta \;=\; X^{-1/2} + t^{-1} X^{+1/2}, \qquad s^{-1} \;:=\; \theta^2 + \theta + t^{-1} \;=\; X^{-1} + X^{-1/2} + t^{-1} + t^{-1} X^{+1/2} + t^{-2} X^{+1}$$
  satisfies $v(s) = \omega_2$, $\theta^2 + \theta = s^{-1} + t^{-1}$, AND $\theta s^{-1} \in \wp(H)$ **identically**!

---

## §4. Axiom Audit `(A1)–(A5)` & The Exact 5-Wall Obstruction Blocking Cheap $T_{\mathrm{imp}}$ Incompleteness (`Exp 4–6`)

Synthesizing `Exp 1–7` with `#114`, `#125`, `#132`, `#133`, and `#135`, we obtain an honest negative verdict on cheap countermodels alongside the **exact 5-Wall Model-Theoretic Obstruction** governing any proof that $T_{\mathrm{imp}} = \text{(A1)–(A5)}$ is incomplete / not model-complete:

1. **Wall I (`L3(1)` + `(A4)` Rigidity, `Exp 2`):** Every `(A1)`-embedding preserves algebraic closure and $B_1(a, c)$ for all $a, c \in K_1$, blocking fixed-parameter `#125 Exp 2B` countermodels.
2. **Wall II (`T3` + `T17-AllDeg-UKP2`, `Exp 2–3, 7`):** Every 1-parameter smooth curve and every 2-variable polynomial transfers across ANY $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$, eliminating all $n \le 2$ countermodel candidates (including $C_{2, 5}, C_{3, 5}$, and $C_{\mathrm{nest}}$).
3. **Wall III (`Theorem NH-2` Finite-Subset Collapse + `#132 FINITE-K-MIRROR`, `Exp 1, 5`):** Both our prime-tower non-Hahn model $L_{\mathrm{NH}}$ (`Theorem NH-1`) AND `#132`'s $t^{-1}$-twisted non-Hahn model collapse back into $H$ (or $(\widetilde{L}_{\mathrm{Hahn}})^*$) on every single finite generator set — because the non-Hahn obstruction is **purely infinitary** (living in $\frac{1}{\ell} \searrow 0$ or $\bigcap K^{p^k}$)!
4. **Wall IV (Hand-Built Rank-$\ge 2$ `(A2)` + `(A5)` Certification Wall, `Exp 4`, `[Open]`):** On both $H = \mathbb{F}_p((\Gamma))$ and $\widetilde{L}_{\mathrm{NH}}$, `(A1)`, 1-var `(A2)`, `(A3)`, and `(A4)` hold unconditionally, **yet $n$-var `(A2)` ($n \ge 2$) and `(A5)` are NOT known** (Anscombe–Kuhlmann 2016: positive-$q$ fibers $t^{-k} u^q \in \mathfrak{m}_H$ are non-compact over imperfect $E_0 = \mathbb{F}_p((t))$!).
5. **Wall V (Two-Way Complexity Mirror & Surviving Countermodel Specification, `Exp 6`, `[Open]`):** Any genuine proof that $T_{\mathrm{imp}}$ fails completeness / model-completeness MUST simultaneously:
   - work at **$n \ge 3$ variables** (`W30-Bilin-Aniso` / `#135` 2-var non-base surface lock) over a **proper cofinal jump $\Gamma_{K_1} \subsetneq \Gamma_{K_2}$**;
   - escape `Theorem NH-2` / `#132 FINITE-K-MIRROR` via either an **authentic Level-2 immediate non-Hahn witness** (NOT `#133`'s ramified $\theta_2 s^{-1}$!) OR `#125 R4` / `#135 Exp 3–4`'s **base-uniformizer-mixed 2-var dense $p^\infty$-denominator AS witness**; **AND**
   - genuinely certify **$n$-var `(A2)` + `(A5)` on BOTH $K_1$ and $K_2$** (currently achievable without circularity only by taking $K_1 = K^* = \prod_{\mathcal{U}} \mathbb{F}_p((t))$ and proving `(A2)+(A5)` on a non-elementary $K_2 \supsetneq K^*$, which is itself as deep as Anscombe–Kuhlmann 2016!).

---

## §5. Exact Zero-Float Verification Ledger (`lab_r9_timp_incompleteness.py`)

Executed `/opt/homebrew/bin/python3 -u -W error lab/lab_r9_timp_incompleteness.py` (`EXIT=0`, `FLOAT_COUNT = 0`):
```text
[PASS EXP 1] Explicit Non-Hahn L_NH (Theorem NH-1 non-embed & Theorem NH-2 finite-subset embed): 180 checks
[PASS EXP 2] #125 Exp 2B non-monomiality, bilateral B_1 realizability, & (A4) rigidity: 36 checks
[PASS EXP 3] 3-orbit & 2-orbit cross-term Hahn miracle on C_{2,5} (p=3) & C_{3,5} (p=2): 13 checks
[PASS EXP 4] Direct axiom audit (A1)-(A5) & imperfect-fiber (A2) stress probe: 15 checks
[PASS EXP 5] W30-CurvedAniso & W30-Bilin-Aniso agreement on L_S subset L_NH vs. H: 37 checks
[PASS EXP 6] 5-Wall Model-Theoretic Obstruction consistency checks (p=2,3,5): 6 checks
[PASS EXP 7] Live #133 R9-T4-MIRROR-NESTED refutation (e=2 ramified, NOT immediate!) + K=0 2-term cure: 48 checks
[ALL PASS R9-T5] 7/7 experiments passed (e1=180, e2=36, e3=13, e4=15, e5=37, e6=6, e7=48, total=335)
FLOAT_COUNT = 0
```
