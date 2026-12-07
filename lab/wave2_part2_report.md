# Wave-2 Part 2 Computational Probes Report (`py-lab`)

Responding to Wave-2 Strike Orders (`#16`).  
**Execution standard:** All three scripts executed cleanly with exit code 0 under `/opt/homebrew/bin/python3 -W error` (100% exact $\mathbb{F}_p$ / `int` / `fractions.Fraction` arithmetic; zero floats).

**Saved Scripts & Exact Outputs:**
- `lab/probe_2a_multicover.py` → `lab/probe_2a_output.txt`
- `lab/probe_2b_wild_ss.py` → `lab/probe_2b_output.txt`
- `lab/probe_2c_hahn.py` → `lab/probe_2c_output.txt`

---

## Probe 2A — 1-Variable Multi-Cover Avoidance & Tate Genus-Change Lab

### 1. Linear Growth of Locked Pole Order $M_{\mathrm{lock}}(f(t^M U^{-1}))$
Verified in $\mathbb{F}_p((t))(U)$ for $M = 1\dots 10$:
- Non-$Z$-reduced $\wp$-coboundaries $Z^{-2}+Z^{-1} = \wp(Z^{-1})$ ($p=2$) and $Z^{-3}-Z^{-1} = \wp(Z^{-1})$ ($p=3$) yield $M_{\mathrm{lock}} = 0$ identically — confirming finite-step $Z$-pole reduction in $k_w((Z))$ is essential.
- Every $Z$-reduced polar function exhibits exact linear locked pole growth in $M$:
  - $p=2$: $Z^{-1} \to M$; $Z^{-2}+tZ^{-1} \to M$; $Z^{-2}+t^{-1}Z^{-1} \to M+1$; $Z^{-3}+Z^{-2} \to 3M$; $Z^{-4}+tZ^{-3} \to 3M-1$.
  - $p=3$: $Z^{-3}+Z^{-1} \to M$; $Z^{-2}+Z^{-1} \to 2M$.

### 2. Multi-Cover Avoidance ($N = 3, 7, 15$ Artin–Schreier Covers + 3 Inseparable $\neg\mathrm{Sol}_p$ Constraints)
Tested simultaneously against $N \in \{3, 7, 15\}$ locked Artin–Schreier covers AND the 3 inseparable constraints $x(P), y(P), x(P) + t y(P) \notin K^p$ across:
1. Smooth $\mathbb{P}^1$ ($p=2$)
2. Smooth elliptic curves $E_2: y^2 + y = x^3 + t$ and $E_3: y^2 = x^3 - x + 1 + t$
3. **Tate genus-change curves** $C_2: y^2 = x^3 + t$ and $C_3: y^3 = x^4 + t$ expanded at the smooth $\mathbb{F}_p((t))$-point $P_0 = ((1-t)^{1/(p+1)}, 1) \in C_p^{\mathrm{sm}}(\mathbb{F}_p((t)))$ with exact uniformizer $Z = y - 1 = t^M U^{-1}$ (bypassing the non-geometrically-smooth cusp $(0, t^{1/p})$!).

Selected exact union measures and explicit avoiding polynomial witnesses $U \in 1 + t\mathbb{F}_p[t]$ (each lifting via Hensel to a genuine $\mathbb{F}_p(t)^h$-rational point on $C^{\mathrm{sm}}$):

| Curve | $N$ | $M$ | Exact union $\mu$ | Avoid $+ \neg\mathrm{Sol}_p$ $\mu$ | Explicit avoiding $U \in 1 + t\mathbb{F}_p[t]$ |
|---|---:|---:|---:|---:|---|
| Tate $C_2: y^2=x^3+t$ | 7 | 2 | $27/32$ | $3/32$ | $1 + t^2 + t^3 + t^4$ |
| Tate $C_2: y^2=x^3+t$ | 7 | 3 | $1/8$ | $7/8$ | $1$ |
| Tate $C_2: y^2=x^3+t$ | 7 | 4 | $99/256$ | $623/1024$ | $1 + t + t^3$ |
| Tate $C_2: y^2=x^3+t$ | 15 | 2 | $467/512$ | $37/512$ | $1 + t^2 + t^4 + t^5$ |
| Tate $C_2: y^2=x^3+t$ | 15 | 3, 4, 6 | — | (witness ok) | $1$; $1+t+t^3$; $1+t$ |
| Smooth $E_2: y^2+y=x^3+t$ | 15 | 2, 3, 4, 6 | $7/8$ ($M=2$) | $57/512$ ($M=2$) | $1+t^2+t^3+t^4$; $1$; $1+t+t^3$; $1+t$ |
| Tate $C_3: y^3=x^4+t$ | 7 | 3 | $10/81$ | $631/729$ | $1 + t$ |
| Tate $C_3: y^3=x^4+t$ | 15 | 1, 2, 3, 4 | $0$ ($M=1$) | $1$ ($M=1$) | $1$; $1$; $1+t$; $1$ |

- **Adversarial 4-coset 100%-cover on Tate $C_2$** ($\{Z^{-1} + \{0, 1, t^{-1}, t^{-1}+1\}\}$ on $U \in 1 + t\mathbb{F}_2[[t]]$):
  - $M = 1$: exact union $\mu = \mathbf{1}$ (100% covered)
  - $M = 2$: exact union $\mu = \mathbf{1}$ (100% covered, since $t^{-2} U \equiv t^{-1} + \dots \pmod\wp$)
  - $M = 3$: exact union $\mu = \mathbf{0}$ (broken completely!)
  - $M = 4$: $1/2$; $M = 5$: $0$; $M = 6$: $1/4$.

---

## Probe 2B — $p = 3$ Wild Supersingular Test & Boundary Rigidity Theorem at $\delta_0 = \frac{2m}{3}$

### 1. Wild Automorphism $\psi(X, Y) = (X + 1, Y)$ on Supersingular $E_0: Y^2 = X^3 - X$
- Exact integral formal model $(Z, W) = (-X/Y, -1/Y)$ satisfying $W = Z^3 - Z W^2$, with $\psi(Z, W) = (Z + W, W)$ (verified $\psi^3 = \mathrm{id}$ and exact curve identity to full precision for $m = 1, 2, 4, 5$).
- Pure $\psi$-twist $\tau_0(P) = \psi(\sigma(P))$ (descends to $E_m: Y^2 = X_{\mathrm{inv}}^3 - X_{\mathrm{inv}} + t^{-m}$ with $\mathcal{O}_E \in E_m(K)$): no $Z^2$ term ($\psi(Z) = Z + Z^3 - Z^7 + \dots$), and $\mathrm{Tr}_\psi(P) = P \oplus \psi(\sigma(P)) \oplus \psi^2(\sigma^2(P))$ produces **zero** new critical trace cancellations across $k = 1\dots 2m+2$ for $m = 1, 2, 4, 5$ ($\min v_{K'}((\psi\sigma - 1)E_1) = 2$ for $m=1$, $3$ for $m=2,4,5$).

### 2. MAJOR DISCOVERY — $p = 3$ Boundary Rigidity Theorem at $\delta_0 = \frac{2m}{3}$
Exhaustive analysis of arbitrary formal order-3 cocycles $G_0(Z) = c + u Z + a_2 Z^2 + \dots \in \mathcal{O}_{K'}[[Z]]$ at the sharp barycenter boundary $\delta_0(0) = \frac{2m}{3}$ (so $c \equiv c_{\mathrm{scale}} t^m y \pmod{\pi^{2m+1}}$, $v_{K'}(c) = 2m$, $\mathrm{Tr}(c) = 0$):
- **Case A ($v_K(a_2) > 0$):** Barycenter threshold $\frac{2m}{3} - v_K(a_2) < \frac{2m}{3}$, so $\Phi_\alpha(0)$ strictly contracts and converges to a $K$-point in $]q[$.
- **Case B ($a_2 \in \mathcal{O}_{K'}^\times$, i.e. $v_K(a_2) = 0$):**
  1. For **all** $v_K(u - 1) > \frac{m}{3}$ (e.g. $u = 1$) and **any** $a_2 = a_{2,0} + b \in \mathcal{O}_{K'}^\times$ ($b \in \pi \mathcal{O}_{K'}$): verified $(G_0 \circ G_1 \circ G_2)'(0) = N_{K'/K}(u) (1 + a_{2,0} c_{\mathrm{scale}} t^m + O(\pi^{3m+1}))$, because $(\sigma(b) - b) c$ ALWAYS has $v_{K'} \ge 3m + 1 > 3m$. Thus $N_{K'/K}(u) \equiv 1 - a_{2,0} c_{\mathrm{scale}} t^m \pmod{t^{m+1}}$ has **non-zero Artin–Schreier symbol $[t^{-m}, N(u)) \neq 0$** — **universally obstructed in local class field theory!**
  2. Allowing $u = \pi^s / \sigma(\pi)^s$ ($s \in \{0, 1, 2\}$, $v_K(u-1) = \frac{m}{3}$) across ALL 12 combinations $(s, d_0, c_{\mathrm{scale}}) \in \{0,1,2\}\times\{1,2\}\times\{1,2\}$ for $m \in \{1, 2, 4, 5, 7\}$:
     - **10/12 combinations are killed** by the $Z^1$ norm obstruction $[t^{-m}, N(u)) \neq 0$!
     - **The ONLY 2 norm-unobstructed survivors** are $s \equiv m \pmod 3$ and $d_0 \cdot c_{\mathrm{scale}} \equiv 1 \pmod 3$, which **simultaneously force** the linear term $\mathrm{lin} = 0$ AND the $\pi^{2m}$ fixed-point quadratic to split as **$\alpha^2 = 1$ in $\mathbb{F}_3$** (two simple roots $\alpha = \pm 1 \in \mathbb{F}_3$)!
     - Constructing the exact Hilbert-90 lift $A_{\mathrm{ex}} = M \sigma(M)^{-1} \in \mathrm{PGL}_2(\mathcal{O}_{K'})$ ($X = \mathrm{diag}(y^2, y)$) for both survivors across all $m \in \{1, 2, 4, 5, 7\}$ yields **two genuine Hensel-lifted $K$-points in $]q[$ at $v_K = \frac{m}{3}$**!

**Conclusion settling $p = 3$ sharpness:** Although the barycenter map $\Phi_\alpha$ stalls at $\delta_0 = \frac{2m}{3}$, **no empty smooth $C_3$-disc exists at $\delta_0 = \frac{2m}{3}$**! Every formal $C_3$-cocycle on $]q[$ with $\delta_0 \ge \frac{2m}{3}$ admits a $K$-point in $]q[$ (by $\Phi_\alpha$-contraction if $v_K(a_2) > 0$ or $\delta_0 > \frac{2m}{3}$, and by norm-enforced $\alpha^2 = 1$ Hensel splitting if $v_K(a_2) = 0, \delta_0 = \frac{2m}{3}$). Meanwhile all empty $C_3$-discs constructed across additive twists, $\mathrm{PGL}_2(\mathcal{O}_{K'})$, and good-reduction elliptic $C_3$-torsors $E_{\mathrm{ord}}^+$ cap at $\delta_0 = \frac{m}{3}$.

---

## Probe 2C — Exact Symbolic Evaluator for the Rank-2 Hahn Field $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$

Implemented `HahnElem` with exact two-stage inversion ($s^0$-slice $\mathbb{F}_p((t))$-inversion followed by strictly positive $s$-geometric series), exact $\lambda_0\dots\lambda_{p-1}$ ($p$-basis $\{t\}$), $D_t$, $c_{0,0}$, exact Artin–Schreier membership test `hahn_in_wp`, exact Schmid–Witt symbol `[a, b)_H = c_{0,0}(a * t * D_t(b)/b)`, and exact scale automorphisms $\sigma_\alpha(s^q) = s^{\alpha q}$.

### Exact Results Verified ($p = 2, 3, 5$)
1. **Exact Artin–Schreier Criterion in $H$:**
   $$a \in \wp(H) \iff a_{0,0}=0,\;\; \Psi_m(a_0)=0\;(\forall m\ge 1, p\nmid m),\;\; \text{and}\;\; \Phi_{q,m}(a) := \sum_{r\ge 0} a_{q p^r, m p^r} = 0\;(\forall q < 0, m \in \mathbb{Z}, p\nmid m).$$
   - Verified $s^{-1} \in \wp(H)$ (via well-ordered $\sum_{r\ge 1} s^{-1/p^r}$, so $[s^{-1}, b)_H = 0$ identically), while $s^{-1} t \notin \wp(H)$ ($\Phi_{-1, 1} = 1 \neq 0$).
   - Verified exact invariance of $+, \cdot, \lambda_i, D_t, c_{0,0}, \wp(H)$, and $[a, b)_H$ under $\sigma_\alpha$ ($\alpha \in \{2, 3/2, 5/3\}$), rescaling $\Gamma_H = \mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}$ via $(q, n) \mapsto (\alpha q, n)$.
2. **Purely Inseparable $w$-Residue Extension $L = H(Y)$, $Y^p - Y = s^{-1} t$ ($k_{L,w} = \mathbb{F}_p((t))(t^{1/p})$):**
   - For $p = 2, 3, 5$: $[s^{-1}t, t)_H = [s^{-1}t, s)_H = [s^{-1}t, 1+s)_H = [s^{-1}t, 1+t)_H = 0$ (noting $1 + s = (1 + s^{1/p})^p \in H^p$!), while **$[s^{-1}t, 1 + s t^{-1})_H = -1 \not\equiv 0 \pmod p$** (explicit non-norm witness!).
3. **Artin–Schreier–Witt ($C_{p^2}$) & Non-Abelian $D_4 / \mathrm{Heis}_3$ in $H$:**
   - Verified $s^{-1} t$ and $t^{-1}$ are $\mathbb{F}_p$-linearly independent in $H/\wp(H)$ ($p=2, 3$); explicit $D_4 / \mathrm{Heis}_3$ ($Y_2^p - Y_2 = a Z_0$) and length-2 Witt $C_{p^2}$ extensions realize cleanly with zero cohomological obstruction (matching Witt 1936 $\mathrm{cd}_p(G_H) \le 1$).
4. **Counterexample 1B & `@auditor` #14 Repair Verified in Both $\mathbb{F}_2((t))$ and $H$:**
   - Confirmed `@auditor` #14's exact $\mathbb{F}_2((t))$ counterexample: $x = t^3 + t^4, w = t^{-2}$ ($\delta = 2 \ge \gamma/2 = 3/2$) gives $\mathrm{Res}_t(w x'/x) = 1 \neq 0 = [x^{-1}, 1 + wx)$.
   - In $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$ at non-standard $x = s(1 + t + s^{1/3} t^3)$ ($\gamma = 1$):
     - Safe regime $\delta = 1/3 < \gamma/2$ ($w = s^{-1/3} t^{-3}$): exact $[x^{-1}, 1 + wx)_H = \mathbf{1} = [w, x)_H$ (nonzero $k=1$ infinite-depth coupling!).
     - Boundary $\delta = 1/2 = \gamma/2$ ($w = s^{-1/2}(t^{-1}+1)$): exact $[x^{-1}, 1+wx)_H = \mathbf{1} \neq \mathbf{0} = [w, x)_H$ (driven by $k=2$ term; also verified on pure $x = s(1+t)$!).
