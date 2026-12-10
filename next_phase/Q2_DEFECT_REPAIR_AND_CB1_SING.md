# Swarm Run 27: Hostile Audit & Repair of `(Q2)` Defectlessness and `C_B1^sing` Walls A/B

**Verification script:** [`scripts/q2_defect_repair_and_cb1_sing.py`](scripts/q2_defect_repair_and_cb1_sing.py) (203 lines, zero floats, `python3 -u -W error`: Suites 1–3 all PASS).
**Status Legend:** ✅ proved · 🟡 exact finite verification / cited theorem · ❌ disproved · ❓ open.

---

## Part 1 — Hostile Audit & Repair of `(Q2)` on $M := K_1(\chi(\Gamma_{E_1}))^{\mathrm{alg}} \cap E_1$

**Setup.** $K_1 \subseteq E_1$ is an embedding of `(A1)`-fields ($\operatorname{char} p$, common $p$-basis $\{t\}$, $k_{K_1}=k_{E_1}=\mathbb{F}_p$, $v(t)=1$ minimal positive in $\Gamma_{K_1}\preceq\Gamma_{E_1}$) with $K_1$ Henselian and defectless (`(A3)`), and compatible cross-section $\chi:\Gamma_{E_1}\to E_1^\times$ ($\chi(1)=t$, $\chi(\Gamma_{K_1})\subseteq K_1^\times$). Put $M_0:=K_1(\chi(\Gamma_{E_1}))$ and $M:=M_0^{\mathrm{alg}}\cap E_1$.

### 1.1 `(Q1)` Survives Intact ✅
Run 26 Thm. 1(2) ($M\models\text{(A1)}$ with $p$-basis $\{t\}$) relies solely on $\chi(p\delta+j)=t^j\chi(\delta)^p\in M_0^p[t]$ and separability of $M/M_0$ ($t^{1/p}\notin E_1$). It never invokes defectlessness of $L_{\mathrm{div}}^h$ and remains **100% airtight ✅**.

### 1.2 Proposition 1A (Refutation of Run 26 Thm. 1(3)'s Proof via $L_{\mathrm{div}}^h$) ❌ / ✅
Take $p=2$, $K_1=\mathbb{F}_2((t))$, $\Gamma_{E_1}=\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}$, $E_1=H:=\mathbb{F}_2((t))((s^{\mathbb{Q}}))$ (Hahn series, $\chi(q,n)=s^q t^n$), $L_n:=K_1(s^{1/n})$, and $L_{\mathrm{div}}^h:=\bigcup_{n\ge 1}L_n^h\subseteq M=K_1(s)^{\mathrm{alg}}\cap H$.
1. **$L_{\mathrm{div}}^h$ is NOT defectless ❌ (🟡 Suite 1):** The well-ordered series $Y:=\sum_{j=1}^\infty s^{-1/2^j}\in H$ satisfies $Y^2+Y=s^{-1}\in L_1$, so $Y\in M$. However, for every $n\ge 1$, $L_n^h\subseteq \mathbb{F}_2((t))((s^{1/n}))$ (which is Henselian for the composite valuation). Writing $n=2^a m$ ($2\nmid m$), any root $X\in\mathbb{F}_2((t))((s^{1/n}))$ of $X^2+X=s^{-1}$ shifts via $Z:=X+\sum_{j=1}^a s^{-1/2^j}$ to $Z^2+Z=s^{-1/2^a}$, forcing a leading term $c s^{k/n}$ with $2k/n=-1/2^a\iff 2k=-m$, impossible. Hence $Y\notin L_{\mathrm{div}}^h$. Since $\Gamma_{L_{\mathrm{div}}^h}=\Gamma_H$ and $k_{L_{\mathrm{div}}^h}=\mathbb{F}_2$, **$L_{\mathrm{div}}^h(Y)/L_{\mathrm{div}}^h$ is a genuine degree-$2$ immediate Artin–Schreier defect extension inside $M$**.
2. **Failure of $F\subseteq L_n^h$ ❌ & Correction on $\Gamma_F/\Gamma_{K_1}$ ✅:** The finitely generated subfield $F:=K_1(s,Y)\subseteq M$ satisfies $F\not\subseteq L_n^h$ for all $n$, directly refuting Run 26 line 23. *(Side-remark correction)*: $\Gamma_{K_1(s,Y)}/\Gamma_{K_1}$ is **not** $\mathbb{Z}[1/2]$; since $s=(Y^2+Y)^{-1}$, $K_1(s,Y)=K_1(Y)$ has $\Gamma_F/\Gamma_{K_1}=\mathbb{Z}\cdot(-\frac{1}{2})\cong\mathbb{Z}$. Indeed, for **every** finitely generated $F\subseteq M$, $\Gamma_F/\Gamma_{K_1}$ is finitely generated free abelian (Lemma below).

### 1.3 Theorem 1B (Unconditional Repair of $K_1 \preceq_\exists M$, Bypassing $L_{\mathrm{div}}^h$) ✅
Under the Setup above (assuming only $K_1\models\text{(A1)+(A3)}$ and $E_1$ Henselian `(A1)`), **$K_1\preceq_\exists M$ holds unconditionally** (without needing $L_{\mathrm{div}}^h$ or $M\models\text{(A3)}$).

*Proof.* Let $F\subseteq M$ be finitely generated over $K_1$.
1. **Zero transcendence defect & free value quotient ✅:** By Run 26 line 22 (Abhyankar's inequality on $K_1\subseteq F\subseteq F(\chi(\delta_1),\dots,\chi(\delta_s))$), $r:=\operatorname{trdeg}(F/K_1)=\operatorname{rr}(\Gamma_F/\Gamma_{K_1})$. Picking $y_1,\dots,y_r\in F^\times$ with $v(y_i)$ $\mathbb{Q}$-linearly independent mod $\Gamma_{K_1}$, $[F:K_1(y_1,\dots,y_r)]=d<\infty$, so $[\Gamma_F:\Gamma_{K_1}\oplus\bigoplus_{i=1}^r\mathbb{Z}v(y_i)]\le d<\infty$. As $\Gamma_{E_1}/\Gamma_{K_1}$ is torsion-free, $\Gamma_F/\Gamma_{K_1}\cong\mathbb{Z}^r$ is **free abelian of rank $r$**.
2. **Direct embedding into a finitely generated defectless Henselization ✅:** Choose $x_1,\dots,x_r\in F^\times$ whose valuations form a $\mathbb{Z}$-basis of $\Gamma_F/\Gamma_{K_1}$, and put $L:=K_1(x_1,\dots,x_r)\subseteq F$. Since $v(x_1),\dots,v(x_r)$ are $\mathbb{Q}$-independent mod $\Gamma_{K_1}$, every nonzero $P\in K_1[x_1,\dots,x_r]$ has distinct monomial valuations, giving $\Gamma_L=\Gamma_{K_1}\oplus\bigoplus\mathbb{Z}v(x_i)=\Gamma_F$ and $k_L=k_{K_1}=\mathbb{F}_p=k_F$. Because $K_1$ is defectless, **Ohm–Kuhlmann Stability (`[Kuh10, Thm. 1.1]` 🟡)** implies $L$ is defectless, hence its Henselization $L^h\subseteq M$ is Henselian and **defectless**. Since $L\subseteq F\subseteq M$ and $M$ is Henselian, $L^h\subseteq F\cdot L^h\subseteq F^h\subseteq M$. As $F^h/F$ is immediate, $\Gamma_{F\cdot L^h}=\Gamma_F=\Gamma_{L^h}$ and $k_{F\cdot L^h}=\mathbb{F}_p=k_{L^h}$; thus $F\cdot L^h/L^h$ is a **finite immediate** extension (separable or inseparable!) of the Henselian defectless field $L^h$, forcing $[F\cdot L^h:L^h]=1$ and **$F\subseteq L^h=K_1(x_1,\dots,x_r)^h$**.
3. **Existential embedding ✅:** Since $\Gamma_{K_1}\preceq\Gamma_{E_1}$, let $K_1^*\succeq K_1$ be $|K_1|^+$-saturated and pick $x_1^*,\dots,x_r^*\in(K_1^*)^\times$ realizing the quantifier-free order type of $(v(x_1),\dots,v(x_r))$ over $\Gamma_{K_1}$. Then $x_i\mapsto x_i^*$ defines a valued field embedding $L\hookrightarrow K_1^*$ over $K_1$, which extends uniquely to $F\subseteq L^h\hookrightarrow K_1^*$ by Henselianity of $K_1^*$. Hence $K_1\preceq_\exists M$. ∎

*Non-rational genus-$1$ verification (🟡 Suite 1):* For $F:=K_1(s,Y,U)\subseteq M$ with $Y^2+Y=s^{-1}$, $U^2+U=s^{-3}$, we have $F\not\subseteq L_{\mathrm{div}}^h$ and $U+Y^3$ has valuation $-5/4$; setting $x_1:=(U+Y^3)/Y^2\in F^\times$ gives $v(x_1)=-1/4$ (basis of $\Gamma_F/\Gamma_{K_1}$), cubic relation $Y^3+(1+x_1^2)Y^2+x_1=0$, and $Y=x_1^2(1+\varepsilon)$ with $\varepsilon+x_1^{-2}+x_1^{-5}+x_1^{-2}\varepsilon^2+\varepsilon^3=0$ (Hensel unit derivative $1$), placing $F\subseteq K_1(x_1)^h$ explicitly!

### 1.4 True Status of $M \models \text{(A3)}$ (Defectlessness of $M$) ❓
Because Run 26's proof via $L_{\mathrm{div}}^h$ is ❌ disproved and neither directed unions nor existential extensions preserve defectlessness (e.g., $K_1\preceq_\exists L_{\mathrm{div}}^h$ yet $L_{\mathrm{div}}^h$ has defect), **$M\models\text{(A3)}$ is downgraded from ✅ to ❓ OPEN** for general non-discrete $\Gamma_{E_1}/\Gamma_{K_1}$. Partial unconditional obstructions ruled out ✅:
- **No purely inseparable defect ✅:** Since $M\models\text{(A1)}$ with $p$-basis $\{t\}$ and $v(t)=1$ minimal positive, $M^{1/p}=M(t^{1/p})$ is ramified.
- **Composite reduction & $q=0$ Artin–Schreier elimination on $M=K_1(s)^{\mathrm{alg}}\cap H$ ✅:** For $v=w\circ v_t$ ($w$ the $\mathbb{Q}$-coarsening with residue $K_1=\mathbb{F}_2((t))$), transitivity of defectlessness gives $(M,v)\models\text{(A3)}\iff(M,w)\models\text{(A3)}$. Any Artin–Schreier $Z^2+Z=a\in M$ that is unramified or $w$-val-$0$ ramified over $H$ satisfies $a-(y^2+y)=P(t^{-1})+c+u$ ($P(t^{-1})+c\in K_1\subseteq M$, $u\in\mathfrak{m}_H=\wp_2(\mathfrak{m}_H)$), forcing $y+\varepsilon\in M^{\mathrm{alg}}\cap H=M$; thus any potential degree-$2$ defect of $M$ must have $w(a-(y^2+y))=q<0$ with non-square leading coefficient $c_q\in K_1\setminus K_1^2$ (inseparable residue extension over $(H,w)$) and infinite $y$-tail $y_{<q/2}\notin M$.

---

## Part 2 — Attacking Wall B & Wall A of $C_{\mathrm{B1}}^{\mathrm{sing}}$ under Pure `(A1)+(A2)`

Recall $C_{\mathrm{B1}}^{\mathrm{sing}}: F_{\mathrm{sing}}(x,Z):=Z^2+\pi Z+\pi(x^2+x^3)+c_0=0$ on $\mathfrak{m}\times\mathcal{O}$ over char-$2$ $K_1\models\text{(A1)+(A2)}$ with $v(\pi)=m>0$, immediate $E\supseteq K_1$, and 2-variable `(A2)` maximizer $(x_0,Z_0)$ with $v(r_0)=v_{\max}\le 2m$, $\alpha=v(x_0)>0$.

### 2.1 Theorem 2C (Cartier-Peeling Closure of Wall B Sub-Regimes & Emptiness Witnesses) ✅ / 🟡 / ❓
Assume $v_{\max}=2m$, $4\mid m$, $\alpha=m/4$. By `(A1)` with $2$-basis $\{t\}$, write uniquely $\pi=\sigma^2+t\tau^2$ ($\sigma,\tau\in K_1$); since $2\mid m$ while $v(t\tau^2)$ is odd, $v(\sigma)=m/2$ and $v(t\tau^2)=:m+2\beta+1$ ($\beta\ge 0$, or $\infty$ if $\tau=0$). Set $s_0:=v(\sigma+x_0^2)>m/2$ (as $k_{K_1}=\mathbb{F}_2$). Applying the **exact 2-variable shift** $(x,Z)=(x_0+\delta, Z_0+\sigma\delta)$ ($\delta\in\mathfrak{m}_{K_1}$, $\lambda:=v(\delta)>0$) cancels $\pi\delta^2$ via $\sigma^2\delta^2$ even when $\pi\notin K_1^2$:
$$F_{\mathrm{sing}}(x_0+\delta,Z_0+\sigma\delta)=r_0+\underbrace{\pi(\sigma+x_0^2)\delta}_{m+s_0+\lambda}+\underbrace{t\tau^2\delta^2}_{m+2\beta+1+2\lambda}+\underbrace{\pi x_0\delta^2}_{\frac{5}{4}m+2\lambda}+\underbrace{\pi\delta^3}_{m+3\lambda}.$$
This **unconditionally closes** two large Wall-B regimes via 2-variable `(A2)` alone (producing $v(F_{\mathrm{sing}})>2m$, hence a 1-variable Hensel root in $Z$ over $K_1$):
1. **Regime B1 ✅ ($8\mid m$, $2\beta+1>m/4$, $s_0>\frac{5}{8}m$):** Take $\lambda=\frac{3}{8}m$. Then $v(\pi x_0\delta^2)=2m$ cancels $r_0$ (as $k_{K_1}=\mathbb{F}_2$), while $v(\pi(\sigma+x_0^2)\delta)=\frac{11}{8}m+s_0>2m$, $v(t\tau^2\delta^2)=\frac{7}{4}m+2\beta+1>2m$, and $v(\pi\delta^3)=\frac{17}{8}m>2m$.
2. **Regime B2 ✅ ($4\mid m$, $s_0<\min(\frac{5}{8}m,\,\frac{m}{2}+\beta+\frac{1}{2})$):** Take $\lambda=m-s_0>0$. Then $v(\pi(\sigma+x_0^2)\delta)=2m$ cancels $r_0$, while $v(t\tau^2\delta^2)=3m+2\beta+1-2s_0>2m$, $v(\pi x_0\delta^2)=\frac{13}{4}m-2s_0>2m$, and $v(\pi\delta^3)=4m-3s_0>2m$ (since $\frac{5}{8}<\frac{2}{3}$).
3. **Wall B genuine emptiness at $2\beta+1\le m/4$ ✅ / 🟡 (Suite 2):** Exhaustive exact search over 13 Wall-B instances ($m\in\{4,8,12\}$) yields 9 Hensel roots and **4 genuinely EMPTY curves** over $\mathbb{F}_2((t))$ — all with $\beta=0$ ($m=4,8,12$; $\pi=t^m+t^{m+1}$, $x_0=t^{m/4}$, $r_0=t^{2m}$). For $m=4,\pi=t^4+t^5,x_0=t$, setting $e=\sigma d+\tilde{e}$ cancels $t^5 d^2+\pi t d^2=t^6 d^2$, leaving $r_0=\tilde{e}^2+\pi\tilde{e}+t^6 d^2+(t^4+t^5)d^3$: $\lambda=1$ leaves odd $v(\pi d^3)=7<8$ unmatched; $\lambda\ge 2$ forces $(\tilde{e}/\pi)^2+(\tilde{e}/\pi)\equiv 1\pmod{\mathfrak{m}_E}$ — **proving emptiness over EVERY immediate $E\supseteq K_1$ ✅**!
4. **Residual Wall B ❓:** Narrowed to $2\beta+1\le m/4$ (general $m$), $m\equiv 4\pmod 8$ with $s_0\ge\frac{5}{8}m$, and $8\mid m$ with $s_0=\frac{5}{8}m$.

### 2.2 Wall A Audit: Finite Witness Is Genuinely Empty (Not an `(A2)` Failure!) ✅ / 🟡
Run 26 Suite 3 flagged $m=4, \pi=t^4, c_0=t^2$ ($v_{\max}=5<8$) as a finite Wall-A stall. In fact, substituting $Z=t+Z_1$ gives $Z_1^2+t^4 Z_1+t^4(x^2+x^3)+t^5=0$: $v(Z_1^2)$ is even and $v(t^4 Z_1), v(t^4 x^2), v(t^4 x^3)\ge 6$, leaving $t^5$ completely unmatched! Hence **$C_{\mathrm{B1}}^{\mathrm{sing}}(\mathfrak{m}_E\times\mathcal{O}_E)=\emptyset$ over EVERY immediate $E\supseteq K_1$ ✅**. Suite 3 verifies all 19 finite Wall-A cases ($m\in\{4,6\}$) have odd $v_{\max}<2m$ and are genuinely empty over $\mathbb{F}_2((t))$ 🟡; true Wall-A `(A2)`-stalls remain restricted to **nonstandard** $m>\mathbb{N}$ peeling towers ❓.

---

## Summary Verdict (Run 27 Audit Table)

| Claim | Run 26 | Run 27 Audit | Sharp Verdict |
|---|---|---|---|
| `(Q1)` $M\models\text{(A1)}$ ($p$-basis $\{t\}$) | ✅ | **✅ CONFIRMED** | Airtight; independent of $L_{\mathrm{div}}^h$. |
| Run 26 proof via $L_{\mathrm{div}}^h$ defectless | ✅ | **❌ REFUTED** | $Y=\sum s^{-1/2^j}\in M\setminus L_{\mathrm{div}}^h$ gives deg-$2$ Artin–Schreier defect; $K_1(s,Y)\not\subseteq L_n^h$. |
| `(Q2a)` $K_1\preceq_\exists M$ | ✅ | **✅ REPAIRED** | Direct $\mathbb{Z}$-basis $x_1,\dots,x_r$ of $\Gamma_F/\Gamma_{K_1}\cong\mathbb{Z}^r$ + `[Kuh10, Thm. 1.1]` $\implies F\subseteq K_1(\bar x)^h$. |
| `(Q2b)` $M\models\text{(A3)}$ (defectless) | ✅ | **❓ DOWNGRADED** | Open for non-discrete $\Gamma_{E_1}/\Gamma_{K_1}$; purely insep. & $q=0$ AS ruled out ✅. |
| Wall B ($4\mid m, \alpha=m/4, v_{\max}=2m$) | ❓ | **✅/❓ NARROWED** | Regimes B1 & B2 closed ✅ via $(x_0+\delta, Z_0+\sigma\delta)$; $\beta=0$ hits genuine empty curves 🟡. |
| Wall A ($v_{\max}<2m$) finite witnesses | ❓ | **✅ EMPTY** | $m=4,\pi=t^4,c_0=t^2$ ($v_{\max}=5$) is empty over ALL imm. $E$ ✅; stalls nonstandard-only ❓. |
