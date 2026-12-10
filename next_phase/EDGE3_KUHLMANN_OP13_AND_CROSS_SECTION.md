# Edge 3 Audit: Cross-Section Reduction `(Q1)`/`(Q2)` & Pure `(A1)+(A2)` on Boundary-1 (`C_B1`)

**Verification script:** [`scripts/edge3_kuhlmann_op13_and_cross_section.py`](scripts/edge3_kuhlmann_op13_and_cross_section.py) (181 lines, zero floats, `python3 -u -W error`: Suites 1–3 all PASS).
**Status Legend:** ✅ proved · 🟡 exact finite verification · ❌ disproved · ❓ open.

---

## Part 1 — Cross-Section Reduction `(Q1)`/`(Q2)` on $M := K_1(\chi(\Gamma_{E_1}))^{\mathrm{alg}} \cap E_1$

**Setup.** Let $K_1 \subseteq E_1$ be an embedding of `(A1)`-fields ($\operatorname{char} p$, $[K_1:K_1^p]=[E_1:E_1^p]=p$ with common $p$-basis $\{t\}$, $k_{K_1}=k_{E_1}=\mathbb{F}_p$, $\Gamma_{K_1}\subseteq\Gamma_{E_1}$ $\mathbb{Z}$-groups with minimal positive $v(t)=1$). Since $1$ is shared, $\Gamma_{K_1}\preceq\Gamma_{E_1}$ and $\Gamma_{E_1}/\Gamma_{K_1}$ is torsion-free.
*Existence of compatible cross-section ✅:* Passing to an $\aleph_1$-saturated elementary extension $(E_1^*,K_1^*)\succeq(E_1,K_1)$, the exact sequences $1\to\mathcal{O}^\times\to K^\times\xrightarrow{v}\Gamma\to 0$ are pure ($y^n\in\mathcal{O}^\times\implies y\in\mathcal{O}^\times$) and $\mathcal{O}^\times$ is pure-injective. Since $\mathbb{Z}\subseteq\Gamma_{K_1^*}\subseteq\Gamma_{E_1^*}$ are pure subgroups, pure-injectivity yields a multiplicative cross-section $\chi:\Gamma_{E_1^*}\to(E_1^*)^\times$ with $\chi(1)=t$ and $\chi(\Gamma_{K_1^*})\subseteq(K_1^*)^\times$. Set $M_0:=K_1(\chi(\Gamma_{E_1}))$ and $M:=M_0^{\mathrm{alg}}\cap E_1$.

### Theorem 1 (Unconditional `(Q1)`/`(Q2)` Closure & Exact `(A2)` Caveat) ✅ / ❓
Assume $K_1$ is Henselian and defectless (`(A1)+(A3)`), with compatible cross-section $\chi$ on $E_1\supseteq K_1$. Then:

1. **Immediacy & Henselianity ✅:** $\Gamma_M=\Gamma_{E_1}$ (via $\chi(\Gamma_{E_1})\subseteq M_0^\times$), $k_M=\mathbb{F}_p$, so **$E_1/M$ is purely immediate**, and $M$ is Henselian (relatively algebraically closed in Henselian $E_1$).
2. **`(Q1)` holds unconditionally — $M\models\text{(A1)}$ with $p$-basis $\{t\}$ ✅ (🟡 Suite 1):**
   - Every $\gamma\in\Gamma_{E_1}$ writes uniquely as $\gamma=p\delta+j\cdot 1$ ($0\le j<p$, $\delta\in\Gamma_{E_1}$), so $\chi(\gamma)=\chi(p\delta+j)=t^j\chi(\delta)^p\in M_0^p[t]$. Since $t^p\in M_0^p$, $M_0^p[t]$ is a finite-dimensional $M_0^p$-algebra inside the field $M_0$, hence a subfield containing $K_1=K_1^p[t]$ and $\chi(\Gamma_{E_1})$. Thus $M_0=M_0^p[t]$ and $[M_0:M_0^p]=p$ (linear independence of $1,\dots,t^{p-1}$ over $M_0^p\subseteq E_1^p$).
   - *Contrast with Run 16 Thm. 3A:* In $L_1^{\mathrm{pure}}=K_1(u_1^*)^{\mathrm{alg}}\cap E_1$ for $u_1^*=z^p+ty^p$, the $\lambda$-coordinates $z,y$ escape $L_1^{\mathrm{pure}}$, forcing $[L_1^{\mathrm{pure}}:(L_1^{\mathrm{pure}})^p]\ge p^2$. By contrast, $\chi(\Gamma_{E_1})$ is **automatically $\lambda$-closed**: $\lambda_j(\chi(p\delta+j))=\chi(\delta)\in M_0$, $\lambda_i=0$ ($i\neq j$).
   - *Passage to $M=M_0^{\mathrm{alg}}\cap E_1$:* $M/M_0$ is **separable algebraic**—any $\alpha\in M\setminus M_0$ with $\alpha^p\in M_0$ lies in $M_0^{1/p}=M_0(t^{1/p})$, forcing $t^{1/p}\in M_0(\alpha)\subseteq E_1$, contradicting $1/p\notin\Gamma_{E_1}$. Hence every $x\in M$ satisfies $M_0(x)=M_0(x^p)$, giving $M=M_0\cdot M^p=M^p[t]$ and $[M:M^p]=p$.
3. **`(Q2)` holds unconditionally — Zero transcendence defect, $M\models\text{(A3)}$, and $K_1\preceq_\exists M$ ✅:**
   - Every finitely generated subextension $F/K_1$ in $M$ is algebraic over some $K_1(\chi(\delta_1),\dots,\chi(\delta_s))$ ($\delta_j$ $\mathbb{Q}$-lin. indep. mod $\Gamma_{K_1}$, since $n_i\gamma_i=\sum a_{ij}\delta_j+\alpha_i\implies\chi(\gamma_i)^{n_i}\in K_1(\chi(\delta_1),\dots,\chi(\delta_s))$). Additivity of $\mathrm{trdeg}$ and $\mathrm{rr}$ plus Abhyankar's inequality force $\mathrm{trdeg}(F/K_1)=\mathrm{rr}(\Gamma_F/\Gamma_{K_1})$ (zero transcendence defect).
   - **Self-contained proof of $M\models\text{(A3)}$ and $K_1\preceq_\exists M$ (no tameness needed):** Given finitely generated $F=K_1(\bar a)\subseteq M$, $\bar a$ is separable algebraic over $K_1(\chi(\gamma_1),\dots,\chi(\gamma_r))$. Let $\Delta$ be the pure hull of $\Gamma_{K_1}+\sum\mathbb{Z}\gamma_i$ in $\Gamma_{E_1}$ (finite rational rank $s'$). Then $L_{\mathrm{div}}:=K_1(\chi(\Delta))=\bigcup_n L_n$ is a directed union of pure value-transcendental extensions $L_n=K_1(\chi(\eta_1^{(n)}),\dots,\chi(\eta_{s'}^{(n)}))$ (each defectless by Ohm–Kuhlmann Stability `[Kuh10, Thm. 1.1]`), so $L_{\mathrm{div}}^h=\bigcup_n L_n^h$ is Henselian and **defectless** (and taking the union over all finite-rank $\Delta$ proves $M\models\text{(A3)}$). Since $\Delta$ is pure in $\Gamma_{E_1}$, $\Gamma_{F\cdot L_{\mathrm{div}}^h}=\Delta=\Gamma_{L_{\mathrm{div}}^h}$ and $k_{F\cdot L_{\mathrm{div}}^h}=\mathbb{F}_p$, making $F\cdot L_{\mathrm{div}}^h/L_{\mathrm{div}}^h$ a finite immediate extension of a Henselian defectless field, hence trivial: $F\subseteq L_n^h$ for some $n$. Because $\Gamma_{K_1}\preceq\Gamma_{E_1}$, the quantifier-free order type of $(\eta_1^{(n)},\dots,\eta_{s'}^{(n)})$ over $\Gamma_{K_1}$ is realized in an $\aleph_1$-saturated $K_1^*\succeq K_1$, giving an isometric embedding $L_n\hookrightarrow K_1^*$ over $K_1$, which extends uniquely to $F\subseteq L_n^h\hookrightarrow K_1^*$ by Henselianity. Hence **$K_1\preceq_\exists M$** ✅.
4. **Exact Limitation / `(A2)` Caveat ✅ / ❓:**
   - Theorem 1 unconditionally reduces arbitrary embeddings $K_1\subseteq E_1$ of `(A1)+(A3)`-fields (after $\aleph_1$-saturation) to **purely immediate extensions $E_1/M$** of `(A1)+(A3)`-fields.
   - **Warning against a false disproof of $M\models\text{(A2)}$ ✅:** Although $M$ is NOT $w$-complete for the $\mathbb{Z}$-coarsening $w$ (e.g., $\sum_{n\ge 1}s^{n!}\notin M$ for $K_1=\mathbb{F}_p((t))$, $s=\chi(\gamma)$), **$w$-incompleteness does NOT refute `(A2)`**: for $\Gamma_{E_1}=\mathbb{Z}\oplus_{\mathrm{lex}}\mathbb{Z}\gamma$, $M=\mathbb{F}_p((t))(s)^h$ IS extremal `(A2)`! *Proof:* $R=\mathbb{F}_p((t))[s]^h$ is an excellent Henselian DVR with completion $\widehat{R}=\mathbb{F}_p((t))[[s]]$; Popescu's Approximation (`[Pop86]`) gives $R\preceq_\exists\widehat{R}$ in $\mathcal{L}_{\mathrm{ring}}(t)$, and $\mathcal{O}_v$ is positively existentially $\mathcal{L}_{\mathrm{ring}}(t)$-definable via $x\in\mathcal{O}_v\iff\exists y\,(y^\ell=1+tx^\ell)$ ($\ell=3$ for $p=2$, $\ell=2$ for $p>2$; 🟡 Suite 1). Thus $(M,v)\preceq_\exists(\mathbb{F}_p((t))((s)),v)$, and maximal completeness of $\mathbb{F}_p((t))((s))$ (`[AKP12]`) transfers `(A2)` down to $M$. ∎
   - **Open caveat ❓:** For general non-discrete $\Gamma_{E_1}/\Gamma_{K_1}$ (e.g. $\mathbb{Q}\gamma$ or $\aleph_1$-saturated $\Gamma_{E_1}$), $M$ is algebraically maximal (1-variable extremal), but **multi-variable `(A2)` (and `(A5)` / $M\equiv K_1$) is NOT guaranteed by `(Q1)+(Q2)`** and remains ❓ open.

---

## Part 2 — Pure `(A1)+(A2)` (NO `(A5)`) on Boundary-1: $C_{\mathrm{B1}}$ vs. $C_{\mathrm{B1}}^{\mathrm{sing}}$

Let $K_1\subseteq E$ be an **immediate** extension of char-$2$ `(A1)`-fields, $\pi\in\mathfrak{m}_{K_1}\setminus\{0\}$ ($v(\pi)=m>0$, standard or nonstandard), $c_0\in\mathcal{O}_{K_1}$, and consider the Run-1 Boundary-1 curve (`IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md` line 62):
$$C_{\mathrm{B1}} \;:\; F(u,Z) := Z^2 + \pi Z + \pi(u^2+u^3) + c_0 = 0 \qquad \big((u,Z)\in\mathcal{O}^2\big).$$

### Theorem 2A (Unconditional Closure of Literal $C_{\mathrm{B1}}$ from `(A1)` + 1-Variable `(A2)` Alone!) ✅
If $K_1$ is Henselian and 1-variable extremal (e.g., $K_1\models\text{(A1)+(A2)}$ or $\text{(A1)+(A3)}$; **NO 2-variable `(A2)` and NO `(A5)` needed!**), then for EVERY immediate extension $E\supseteq K_1$:
$$C_{\mathrm{B1}}(\mathcal{O}_E^2)\neq\emptyset \;\iff\; C_{\mathrm{B1}}(\mathcal{O}_{K_1}^2)\neq\emptyset.$$

*Proof (complete, 8 lines — 🟡 verified on 30 cases in Suite 2).*
Let $(u^*,Z^*)\in\mathcal{O}_E^2$ satisfy $F(u^*,Z^*)=0$, and set $g(Z):=Z^2+\pi Z+c_0\in\mathcal{O}_{K_1}[Z]$.
1. Since $k_E=\mathbb{F}_2$, either $v(u^*)>0$ or $v(1+u^*)>0$; in both cases $v(u^{*2}+u^{*3})=v(u^{*2}(1+u^*))>0$, so $v(g(Z^*))=v(\pi(u^{*2}+u^{*3}))>m=v(\pi)$.
2. By 1-variable `(A2)` (or algebraic maximality), $v_g:=\max_{Z\in\mathcal{O}_{K_1}}v(g(Z))\in\Gamma_{K_1}\cup\{\infty\}$ is attained at some $Z_0\in\mathcal{O}_{K_1}$. Suppose for contradiction $v_g\le m$. Put $e:=Z^*-Z_0\in\mathcal{O}_E$, $\mu:=v(e)\ge 0$. In char $2$, $g(Z^*)=g(Z_0)+e^2+\pi e$, so $v(g(Z^*))>m\ge v_g$ forces $v(e^2+\pi e)=v_g\le m$. Since $m+\mu\le v_g\le m$ would force $\mu=0$ and $2\mu=0<m=v_g$ (impossible), and $2\mu=m+\mu$ forces $\mu=m\implies 2\mu=2m>m\ge v_g$ (impossible), we must have $2\mu=v_g\le m<m+\mu$.
3. By immediacy of $E/K_1$, pick $e_1\in\mathcal{O}_{K_1}$ with $v(e_1)=\mu$ and $v(e-e_1)>\mu$. Then $g(Z_0+e_1)=g(Z^*)+(e-e_1)^2+\pi(e-e_1)$ has valuation $\ge\min(v(g(Z^*)),\,2v(e-e_1),\,m+v(e-e_1))>v_g$, contradicting maximality of $v_g$. Hence $v(g(Z_0))>m$.
4. Set $y:=g(Z_0)/\pi\in\mathfrak{m}_{K_1}$ ($v(y)>0$) and substitute $u=1+w$ into $F(u,Z_0)=0$: in char $2$, $(1+w)^2+(1+w)^3=(1+w^2)w=w+w^3$, so $F(1+w,Z_0)=\pi(w+w^3+y)$. Since $P(w):=w+w^3+y\in\mathcal{O}_{K_1}[w]$ has $v(P(0))=v(y)>0$ and $P'(0)=1\in\mathcal{O}_{K_1}^\times$, 1-variable Hensel's Lemma yields $w_0\in\mathfrak{m}_{K_1}$ with $P(w_0)=0$, giving $(1+w_0,Z_0)\in C_{\mathrm{B1}}(\mathcal{O}_{K_1}^2)$. ∎

*Diagnosis of Run-1 stall:* `IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md` lines 61–65 restricted attention to the singular branch $u\in\mathfrak{m}$, overlooking the smooth residue branch $u\in 1+\mathfrak{m}$ where $u^2+u^3=w+w^3$ has unit derivative $1$.

### Theorem 2B (Singularized Boundary-1 $C_{\mathrm{B1}}^{\mathrm{sing}}$: Partial Closure & Exact Residual Wall) ✅ / ❓
To eliminate the smooth branch $u\equiv 1$, restrict $C_{\mathrm{B1}}$ to $x\in\mathfrak{m}$ (equivalently, replace $u$ by $x:=u(1+u)\in\mathfrak{m}$, making **both** residue branches singular):
$$C_{\mathrm{B1}}^{\mathrm{sing}} \;:\; F_{\mathrm{sing}}(x,Z):=Z^2+\pi Z+\pi(x^2+x^3)+c_0=0 \qquad \big((x,Z)\in\mathfrak{m}\times\mathcal{O}\big).$$
Assume $K_1\models\text{(A1)+(A2)}$, $E/K_1$ immediate, $C_{\mathrm{B1}}^{\mathrm{sing}}(\mathfrak{m}_{K_1}\times\mathcal{O}_{K_1})=\emptyset$, and $(x^*,Z^*)\in C_{\mathrm{B1}}^{\mathrm{sing}}(\mathfrak{m}_E\times\mathcal{O}_E)$. By 2-variable `(A2)`, let $(x_0,Z_0)\in\mathfrak{m}_{K_1}\times\mathcal{O}_{K_1}$ maximize $v(F_{\mathrm{sing}})$ at $v_{\max}=v(r_0)$, and write $x^*=x_0+d$, $Z^*=Z_0+e$ ($\alpha=v(x_0)>0$, $\lambda=v(d)>0$, $\mu=v(e)\ge 0$):
$$r_0 = \underbrace{e^2}_{T_1:\,2\mu} + \underbrace{\pi e}_{T_2:\,m+\mu} + \underbrace{\pi x_0^2 d}_{T_3:\,m+2\alpha+\lambda} + \underbrace{\pi(1+x_0)d^2}_{T_4:\,m+2\lambda} + \underbrace{\pi d^3}_{T_5:\,m+3\lambda}. \qquad (\star)$$

1. **Universal Bounds & Monomial Elimination ✅ (🟡 Suite 3):**
   - $v_{\max}\le 2m$ (1-variable Hensel in $Z$, since $\partial_Z F_{\mathrm{sing}}=\pi$).
   - Let $M_0:=\min(2\mu,m+\mu,m+2\alpha+\lambda,m+2\lambda,m+3\lambda)$. Choosing immediate approximations $(d_1,e_1)\in\mathfrak{m}_{K_1}\times\mathcal{O}_{K_1}$ with $v(d-d_1)>\lambda$, $v(e-e_1)>\mu$ strictly raises all 5 monomials in $F_{\mathrm{sing}}(x_0+d_1,Z_0+e_1)$, forcing **$M_0<v_{\max}\le 2m$**.
   - Hence $T_2$ ($m+\mu$) never attains $M_0$ (if $m+\mu<2m$ then $\mu<m\implies 2\mu<m+\mu$), and $T_5$ ($m+3\lambda>m+2\lambda$) never attains $M_0$. Moreover, a pure $(T_3,T_4)$-tie ($\lambda=2\alpha$, $2\mu>M_0$) is eliminated by replacing $x_0\mapsto x_0+d_1$ using the unique Hensel root $d_1\in\mathfrak{m}_{K_1}$ ($v(d_1)=2\alpha$) of $x_0^2+(1+x_0)d_1+d_1^2=0$, which preserves $F_{\mathrm{sing}}(x_0+d_1,Z_0)=r_0$ and strictly increases $v(x^*-(x_0+d_1))$. Therefore **$T_1=e^2$ ($2\mu$, even!) MUST attain $M_0$**, tying with $T_3$ and/or $T_4$.
2. **Exact Closure of the Supersingular Threshold $v_{\max}=2m$ (except $4\mid m$, $\alpha=m/4$) ✅ (🟡 Suite 3):**
   - $0<\alpha<m/4$: $\delta x=\pi x_0^{-2}\in\mathfrak{m}_{K_1}$, $\delta Z=0$ cancels $r_0$ at $2m$ while $v(\pi(1+x_0)(\delta x)^2)=3m-4\alpha>2m$, $v(\pi(\delta x)^3)=4m-6\alpha>2m$ $\implies$ Hensel root in $K_1$.
   - $\alpha>m/4$ and $2\mid m$: $\delta x=\sigma$ ($v(\sigma)=m/2$), $\delta Z=0$ cancels $r_0$ at $2m$ while $v(\pi x_0^2\sigma)=\frac{3}{2}m+2\alpha>2m$, $v(\pi\sigma^3)=\frac{5}{2}m>2m$ $\implies$ Hensel root in $K_1$.
   - $\alpha>m/4$ and $2\nmid m$ (odd $m$): for $0<\lambda\le(m-1)/2$, $m+2\lambda<2m$ is **odd**, cannot tie $2\mu$ (even), $m+2\alpha+\lambda$ (needs $\lambda=2\alpha>m/2$), or $m+3\lambda$, while $\lambda\ge(m+1)/2$ leaves $(e/\pi)^2+(e/\pi)\equiv 1\pmod{\mathfrak{m}_E}$ (impossible over $\mathbb{F}_2$). Thus **no solution exists in $E$ at all**.
   - Exact square $\pi=\sigma^2$ (as in Run-1 $\pi\in\bigcap K_1^{2^n}$): $Z=\tilde{Z}+\sigma x$ gives $G(x,\tilde{Z})=\tilde{Z}^2+\pi\tilde{Z}+\pi(\sigma x+x^3)+c_0$; whenever $v(G(0,\tilde{Z}_0))=2m$, evaluating at $x=\sigma$ hits $v(G(\sigma,\tilde{Z}_0))=\frac{5}{2}m>2m\implies$ Hensel root in $K_1$.
3. **Exact Residual Wall of Pure `(A1)+(A2)` (NO `(A5)`) ❓:**
   Neither `(A1)+(A2)` closes all of $C_{\mathrm{B1}}^{\mathrm{sing}}$ nor does $C_{\mathrm{B1}}^{\mathrm{sing}}$ yield a counterexample ❌ to `(A1)+(A2)\implies(A5)`. Pure 2-variable `(A2)` stalls at exactly two remaining loci:
   - **(Wall A, $v_{\max}<2m$, $2\mu=M_0<v_{\max}$):** Nonstandard peeling towers ($h_n\to\frac{2}{3}$, $d_n\to\frac{1}{3}$; 🟡 Suite 3) where $e^2$ ($2\mu$) cancels $\pi(1+x_0)d^2$ ($m+2\lambda$) and/or $\pi x_0^2 d$ ($m+2\alpha+\lambda$) below $v_{\max}<2m$ (matching Suite 3's odd-$v_{\max}<2m$ finite stalls for even $m$).
   - **(Wall B, $v_{\max}=2m$, $4\mid m$, $\alpha=m/4$):** Non-square $\pi=\sigma^2+t\tau^2$ or $v(\sigma+x_0^2)\in[\frac{5}{8}m,\frac{3}{4}m)$ with an odd-valuation negative pole in $x_0(\sigma+x_0^2)/\pi$ obstructing the Artin–Schreier shift to $x=0$.

---

## Summary Verdict for Edge 3 (`README.md` §0)

| Question | Verdict | Sharp Result |
|---|---|---|
| `(Q1)` $[M:M^p]=p$ on $M=K_1(\chi(\Gamma_{E_1}))^{\mathrm{alg}}\cap E_1$ | **✅ YES** | Unconditional: $\chi(p\delta+j)=t^j\chi(\delta)^p\implies M_0=M_0^p[t]$ and $M/M_0$ separable. |
| `(Q2)` $M\models\text{(A3)}$ and $K_1\preceq_\exists M$ | **✅ YES** | Self-contained proof via pure-hull saturation $F\subseteq L_n^h$; $E_1/M$ purely immediate. |
| Does $M$ satisfy `(A2)`? | **✅/❓ Split** | True for $\Gamma_{E_1}=\mathbb{Z}\oplus\mathbb{Z}\gamma$ (Popescu + ring-def. $\mathcal{O}_v$), **❓ open** for general $\Gamma_{E_1}$. |
| Pure `(A1)+(A2)` on literal $C_{\mathrm{B1}}$ | **✅ CLOSED** | Unconditional from `(A1)` + 1-var `(A2)` via smooth branch $u=1+w$ ($w+w^3$). |
| Pure `(A1)+(A2)` on $C_{\mathrm{B1}}^{\mathrm{sing}}$ ($x\in\mathfrak{m}$) | **✅/❓ Partial** | Closes all $v_{\max}=2m$ ($4\nmid m$ or $\alpha\neq m/4$); stalls ❓ at Wall A ($v_{\max}<2m$) & Wall B ($4\mid m,\alpha=\frac{m}{4}$). |
