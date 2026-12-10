# Finite existential certificates for mixed singular cubic surfaces

Research round, 10 December 2026. Over characteristic-three valued fields $K$ with uniformizer $t$ ($v(t)=1$ least positive in a $\mathbb Z$-group $\Gamma_K$) and residue field $\mathbb F_3$, we resolve the integral singular surface family

$$ Z^3 - S^2 Z = tX^3 + t^2Y^3 + t^2 X^2 Y + B \qquad (X,Y,Z,S,B\in\mathcal O_K). \tag{$\Sigma$} $$

**Outcome (Positive — exhaustive finite certificate theorem + closure of the $\lambda=t^2$ open range of [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md)).**
1. **The candidate is genuinely mixed and has insoluble fibers arbitrarily close to $(S,B)=(0,0)$** — across three pairwise disjoint infinite families, including fibers with arbitrarily negative $v(c)=v(B/S^3)$ and fibers on the degenerate locus $S=0$, as well as fibers masked behind arbitrarily many Artin–Schreier reductions.
2. **Automatic integrality (Proposition 1):** For every $(S,B)\in\mathcal O_K^2$, every affine solution $(X,Y,Z)\in K^3$ of $(\Sigma)$ is automatically integral. No solution is ever lost to the integral box $v(x),v(y),v(z)\ge -v(S)$.
3. **Exhaustive 3-certificate theorem (Theorem 2):** Assuming $K$ is henselian with residue $\mathbb F_3$, $\mathbb Z$-group $\Gamma_K$, $v(t)=1$, and 1-variable fine extremality (A2) (allowing arbitrary nonstandard $v(S),v(B)$), an integral pair $(S,B)\in\mathcal O_K^2$ makes $(\Sigma)$ **insoluble** in $\mathcal O_K^3$ if and only if $(S,B)$ satisfies one of **three** explicit, pairwise disjoint, purely existential valued-field certificates (C0), (C1), (C2).
4. **Unconditional upward persistence & transfer (Theorem 3):** Every certificate persists upward and remains sound in **every** valued field extension $E\supseteq K$ whose residue field is $\mathbb F_3$ and in which $v(t)=1$ remains the least positive value (no henselianity, defectlessness, immediacy, or (A2) is needed upstairs). Consequently, bare point existence transfers for every $(S,B)\in\mathcal O_K^2$ and every $c\in K$ on $z^3-z=tx^3+t^2y^3+t^2x^2y+c$; combined with the base-point projection theorem of [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md#projecting-from-any-base-point-a-shorter-route-to-guarded-transfer), all finite quantifier-free valued-field conditions descend on this surface across all $c\in K$, closing the $\lambda=t^2$ difficult range ($v(c)\le -1$).
5. **Transferable mechanism and second families (Theorem 4 & Section 5):** The two-stage engine — (A2)-maximality on a purely additive variable $z$ followed by zero-gap linearized Hensel sweeping on $(x,y)$ — applies verbatim to:
   - the sign-flipped family $Z^3-S^2Z=tX^3+t^2Y^3-t^2X^2Y+B$ (**four** existential certificates: C0, C1, C2$^-$, C3$^-$),
   - the swapped mixed-term family $Z^3-S^2Z=tX^3+t^2Y^3+t^2XY^2+B$ (**two** existential certificates: C0, C2$'$), and
   - any unit coefficient $\lambda_0\in\mathcal O_K^\times$ in front of $t^2X^2Y$ or $t^2XY^2$ (depending only on $\bar\lambda_0\in\mathbb F_3^\times$). We also locate the exact break-point gap where $v(\lambda)\ge3$ ceases to be zero-gap.

## 1. Automatic integrality and the limiting fiber

**Proposition 1 (No box loss).** *Let $E$ be any valued field of characteristic $3$ with residue field $\mathbb F_3$ and $v(t)=1$ least positive in $\Gamma_E$. For every $(S,B)\in\mathcal O_E^2$, every solution $(X,Y,Z)\in E^3$ of $(\Sigma)$ satisfies $X,Y,Z\in\mathcal O_E$. At $(S,B)=(0,0)$, the origin $(0,0,0)$ is the unique solution in $E^3$.*

*Proof.* Set $m=\min(3v(Z),1+3v(X),2+3v(Y))$. Because $0,1,2$ lie in distinct cosets of $3\Gamma_E$, whenever $(X,Y,Z)\ne(0,0,0)$, $m$ is finite and uniquely attained among the three pure cubes. Since $v(X)\ge(m-1)/3$ and $v(Y)\ge(m-2)/3$ in the divisible hull of $\Gamma_E$, the mixed term satisfies
$$ v(t^2X^2Y) = 2 + 2v(X) + v(Y) \ge 2 + \frac{2(m-1)+(m-2)}{3} = m + \frac{2}{3} > m. $$
At $(S,B)=(0,0)$, no term can cancel the unique minimum $m$, forcing $(X,Y,Z)=(0,0,0)$. For general $(S,B)\in\mathcal O_E^2$, if any of $X,Y,Z$ has negative valuation, then $m\le -1<0$; then $v(S^2Z)=2v(S)+v(Z)\ge v(Z)\ge m/3>m$, $v(t^2X^2Y)>m$, and $v(B)\ge0>m$, again contradicting cancellation of $m$. $\blacksquare$

Thus for $S\ne0$, setting $x=X/S, y=Y/S, z=Z/S$ and $c=B/S^3$ (with $v(c)\ge -3v(S)$), integral solubility of $(\Sigma)$ in $\mathcal O_E^3$ is **identical** to affine solubility in $E^3$ of
$$ F(x,y,z) := z^3 - z - tx^3 - t^2y^3 - t^2x^2y = c. \tag{$\Sigma'$} $$
Every solution of $(\Sigma')$ in $E^3$ automatically satisfies $v(x),v(y),v(z)\ge -v(S)$.

## 2. The three existential certificates and exhaustive classification

Write $\wp_S(Z) := Z^3 - S^2Z$ (so $\wp_0(Z)=Z^3$ and $\wp_1(z)=\wp(z)=z^3-z$). Consider the three existential formulas in the valued-field language $\mathcal L_{\mathrm{val}}(t)$ for $(S,B)\in\mathcal O_K^2$:

- **(C0):** $S\ne0 \;\land\; \exists Z_0\in\mathcal O_K:\; v\bigl(B-\wp_S(Z_0)\bigr)=3v(S)$.
- **(C1):** $S\ne0 \;\land\; \exists Z_0,Y_0\in\mathcal O_K:\; v(Y_0)=v(S)-1 \;\land\; v\bigl(B-\wp_S(Z_0)+t^2Y_0^3\bigr)=3v(S)$.
- **(C2):** $\exists Z_0,Y_0\in\mathcal O_K:\; Y_0\ne0 \;\land\; \bigl(S=0 \lor v(Y_0)\le v(S)-2\bigr) \;\land\; v\bigl(B-\wp_S(Z_0)+(t^2+t^4)Y_0^3\bigr)>3v(Y_0)+4$.

Equivalently, for $S\ne0$ in normalized coordinates $c=B/S^3$ (with $z_0=Z_0/S, y_0=Y_0/S$):
- **(C0):** $\exists z_0\in K:\; v(c-\wp(z_0))=0$.
- **(C1):** $\exists z_0,y_0\in K:\; v(y_0)=-1 \;\land\; v(c-\wp(z_0)+t^2y_0^3)=0$.
- **(C2):** $\exists z_0,y_0\in K:\; v(y_0)\le -2 \;\land\; v(c-\wp(z_0)+(t^2+t^4)y_0^3)>3v(y_0)+4$.

**Theorem 2 (Soundness, completeness, and mutual exclusivity).**
1. *(Soundness in every allowed upper field.)* Let $E$ be any valued field of characteristic $3$ with residue field $\mathbb F_3$ and $v(t)=1$ least positive in $\Gamma_E$. If $(S,B)\in\mathcal O_E^2$ satisfies (C0), (C1), or (C2) in $E$, then $(\Sigma)$ has **no** solution in $E^3$. The same holds for $(\Sigma')$ and any $c\in E$ satisfying normalized (C0), (C1), or (C2).
2. *(Completeness over every fine extremal lower field.)* Let $K$ be a henselian valued field of characteristic $3$ with residue field $\mathbb F_3$, value group $\Gamma_K$ a $\mathbb Z$-group with $v(t)=1$, and 1-variable fine extremality (A2). Then for every $(S,B)\in\mathcal O_K^2$ (respectively, every $c\in K$), $(\Sigma)$ fails to have a solution in $\mathcal O_K^3$ (respectively, $(\Sigma')$ fails to have a solution in $K^3$) **if and only if** one of (C0), (C1), (C2) holds in $K$.
3. *(Disjointness and accumulation at the singular origin.)* The sets defined by (C0), (C1), and (C2) are pairwise disjoint, and each contains sequences $(S_n,B_n)\to(0,0)$ in $\mathbb F_3[[t]]^2$ — including (C2) sequences with $v(B_n/S_n^3)\to-\infty$ and sequences on $S=0$.

*Proof of (1) (Soundness).* Suppose $(X,Y,Z)\in E^3$ solves $(\Sigma)$ while (C0), (C1), or (C2) holds with witnesses $(Z_0,Y_0)\in\mathcal O_E^2$.

*Case $S\ne0$:* Divide by $S^3$ to obtain $F(x,y,\tilde z)=c^*:=c-\wp(z_0)$ with $\tilde z=z-z_0\in E$. Let $m=\min(3v(\tilde z),1+3v(x),2+3v(y))$. Recall that whenever $m<0$, $m$ is uniquely attained among the three pure cubes and both $v(\tilde z)\ge m/3>m$ and $v(t^2x^2y)\ge m+2/3>m$, forcing $v(c^*)=m$.
- **Under (C0):** $v(c^*)=0$. If $m<0$, then $v(c^*)=m<0$, contradiction. Hence $m\ge0$, forcing $v(\tilde z),v(x),v(y)\ge0$. Reducing $F(x,y,\tilde z)=c^*$ modulo $\mathfrak m_E$ gives $\bar{\tilde z}^3-\bar{\tilde z}=\bar c^*\in\mathbb F_3^\times$, impossible since $u^3-u=0$ on $\mathbb F_3$.
- **Under (C1):** $v(y_0)=-1$ and $v(c^*+t^2y_0^3)=0$, so $v(c^*)=-1$. Thus $m=-1$, which forces $v(\tilde z)\ge0$, $v(x)\ge0$, and $v(y)=-1$ with $v(t^2y^3+c^*)\ge0$. Comparing with $v(t^2y_0^3+c^*)=0$ gives $v(t^2(y-y_0)^3)\ge0$, hence $v(y-y_0)\ge0$ and $v(t^2y^3-t^2y_0^3)\ge2>0$. Therefore $v(c^*+t^2y^3)=v(c^*+t^2y_0^3)=0$. Yet $F(x,y,\tilde z)+t^2y^3=(\tilde z^3-\tilde z)-tx^3-t^2x^2y$ has every term in $\mathfrak m_E$ (as $v(\tilde z),v(x)\ge0$ and $v(t^2x^2y)=2+2v(x)+v(y)\ge1$), contradiction.
- **Under (C2) with $S\ne0$:** Put $v(y_0)=-(k+1)\le -2$, so $k\in\Gamma_{E,>0}$. The inequality $v(c^*+(t^2+t^4)y_0^3)>3v(y_0)+4=1-3k$ forces $v(c^*)=2+3v(y_0)=-(3k+1)<0$ and $v(c^*+t^2y_0^3)=1-3k$. Hence $m=-(3k+1)$, which (using that $1$ is least positive in $\Gamma_E$) forces $v(\tilde z)\ge -k$, $v(x)\ge -k$, and $v(y)=-(k+1)$. As above, $v(c^*+t^2y^3)>-(3k+1)$ forces $v(y-y_0)>-(k+1)$, so $v(y-y_0)\ge -k$ and $v(t^2y^3-t^2y_0^3)\ge 2-3k>1-3k$. Hence $v(c^*+t^2y^3)=1-3k>-3k$. Since $v(\tilde z)\ge -k>-3k$, $v(tx^3)\ge 1-3k>-3k$, and $v(t^2x^2y)\ge 2-2k-(k+1)=1-3k>-3k$, the equation forces $v(\tilde z^3)>-3k$, hence $v(\tilde z)\ge 1-k$. Because $k\ge1$, both $v(\tilde z^3)\ge 3-3k>1-3k$ and $v(\tilde z)\ge 1-k\ge 2-3k>1-3k$. Writing $x=ty_0u$ ($u\in\mathcal O_E$) and $y=y_0(1+\delta)$ ($v(\delta)\ge1$), we have
  $$ F(x,y,\tilde z)+t^2y^3 \equiv -t^4y_0^3(u^3+u^2) \pmod{t^{2-3k}\mathcal O_E}, \qquad c^*+t^2y^3\equiv -t^4y_0^3\pmod{t^{2-3k}\mathcal O_E}. $$
  Dividing by $-t^4y_0^3$ and reducing modulo $\mathfrak m_E$ gives $\bar u^3+\bar u^2=1$ in $\mathbb F_3$, impossible since $\bar u^3+\bar u^2\in\{0,2\}$ for all $\bar u\in\mathbb F_3$.

*Case $S=0$ under (C2):* Put $k=v(Y_0)\ge0$ and $B^*=B-Z_0^3$, so $v(B^*)=3k+2$ and $B^*+t^2Y_0^3\equiv -t^4Y_0^3\pmod{t^{3k+5}\mathcal O_E}$. Shifting $\tilde Z=Z-Z_0$ gives $\tilde Z^3-tX^3-t^2Y^3-t^2X^2Y=B^*$. The unique-minimum estimate forces $m=3k+2$, hence $v(\tilde Z)\ge k+1$, $v(X)\ge k+1$, $v(Y)=k$, and $v(Y-Y_0)\ge k+1$ (so $v(t^2Y^3-t^2Y_0^3)\ge 3k+5$). Then $v(\tilde Z^3)\ge 3k+4$ forces $v(\tilde Z)\ge k+2$, so $v(\tilde Z^3)\ge 3k+6>3k+4$. Putting $X=tY_0u$ ($u\in\mathcal O_E$) and dividing by $-t^4Y_0^3$ again yields $\bar u^3+\bar u^2=1$ in $\mathbb F_3$, contradiction.

*Proof of (2) (Completeness).* We prove completeness for $(\Sigma')$ with arbitrary $c\in K$ (which by Proposition 1 also handles all $S\ne0$ integral pairs $(S,B)\in\mathcal O_K^2$), and then for $S=0$.

*Case $S\ne0$ (arbitrary $c\in K$):* For any $z\in K$ with $v(z)<\min(0,v(c)/3)$, we have $v(c-\wp(z))=3v(z)<v(c)=v(c-\wp(0))$. Hence $\sup_{z\in K}v(c-\wp(z))$ equals the supremum over a bounded box $v(z)\ge b$ (specifically $b=-v(S)$ when $c=B/S^3$ with $S,B\in\mathcal O_K$). By 1-variable (A2), this supremum is attained at some $z_0\in K$ (with $v(z_0)\ge -v(S)$ when $c=B/S^3$). Set $c^*=c-\wp(z_0)$ and $\gamma=v(c^*)\in\Gamma_K\cup\{\infty\}$.
- **$\gamma=\infty$ or $\gamma>0$:** If $\gamma=\infty$, $F(0,0,z_0)=c$. If $\gamma>0$, Hensel's lemma solves $\wp(\delta)=c^*$ in $\mathfrak m_K$ (derivative $-1$), giving $F(0,0,z_0+\delta)=c$.
- **$\gamma=0$:** Certificate (C0) holds.
- **$\gamma<0$ with $\gamma\equiv0\pmod{3\Gamma_K}$:** Impossible! Writing $\gamma=-3k$ ($k\in\Gamma_{K,>0}$), pick $w\in K$ with $v(w)=-k$ and $v(c^*-w^3)>-3k$. Since $v(w)=-k>-3k$, $v(c^*-\wp(w))>\gamma$, contradicting maximality of $\gamma$.
- **$\gamma<0$ with $\gamma\equiv1\pmod{3\Gamma_K}$:** Write $\gamma=1-3k$ ($k\in\Gamma_{K,>0}$). Pick $x_0\in K^\times$ with $v(x_0)=-k$ and $v(c^*+tx_0^3)\ge 2-3k$. Setting $y=x_0w$ ($w\in\mathcal O_K$) gives
  $$ F(x_0,x_0w,z_0)-c = -t^2x_0^3(w^3+w) - (c^*+tx_0^3). $$
  Since $v(t^2x_0^3)=2-3k\le v(c^*+tx_0^3)$, the quotient $q:=-(c^*+tx_0^3)/(t^2x_0^3)$ lies in $\mathcal O_K$. Over $\mathbb F_3$, $\bar w^3+\bar w=-\bar w$ has the unique simple root $\bar w=-\bar q$ (derivative $1$). Hensel's lemma supplies $w\in\mathcal O_K$ with $w^3+w=q$, so $F(x_0,x_0w,z_0)=c$.
- **$\gamma=-1$:** Pick $y_0\in K^\times$ with $v(y_0)=-1$ and $v(c^*+t^2y_0^3)\ge0$. If $v(c^*+t^2y_0^3)=0$, Certificate (C1) holds. Otherwise $c^*+t^2y_0^3\in\mathfrak m_K$; Hensel solves $\wp(\delta)=c^*+t^2y_0^3$ in $\mathfrak m_K$, giving $F(0,y_0,z_0+\delta)=c$.
- **$\gamma<0$ with $\gamma\equiv2\pmod{3\Gamma_K}$ and $\gamma\le -4$:** Write $\gamma=-(3k+1)$ ($k\in\Gamma_{K,>0}$). Pick $y_0\in K^\times$ with $v(y_0)=-(k+1)\le -2$ and $v(c^*+t^2y_0^3)\ge -3k$. If $v(c^*+t^2y_0^3)=-3k$, pick $z_1\in K^\times$ with $v(z_1)=-k$ and $v(c^*+t^2y_0^3-z_1^3)>-3k$ (else $z_1=0$). Set $z_0'=z_0+z_1$ and $c^{**}=c-\wp(z_0')$. Since $v(z_1)\ge -k>1-3k$, we have $v(c^{**}+t^2y_0^3)\ge 1-3k=3v(y_0)+4$. Put $r:=(c^{**}+t^2y_0^3)/(-t^4y_0^3)\in\mathcal O_K$.
  - If $\bar r=1\in\mathbb F_3$, then $v(c^{**}+(t^2+t^4)y_0^3)>3v(y_0)+4$: Certificate (C2) holds! (When $c=B/S^3$, $\gamma\ge -3v(S)$ forces $k+1\le v(S)$, so $Z_0=Sz_0'\in\mathcal O_K$ and $Y_0=Sy_0\in\mathcal O_K$ with $v(Y_0)\le v(S)-2$.)
  - If $\bar r\in\{0,2\}$, pick a **nonzero** root $\bar u\in\mathbb F_3^\times$ of $\bar u^3+\bar u^2=\bar r$ ($\bar u=2$ for $\bar r=0$, $\bar u=1$ for $\bar r=2$) and set $x_0=\bar u\,ty_0\in K^\times$ ($v(x_0)=-k$). Then $E_0:=c^{**}-F(x_0,y_0,0)=-t^4y_0^3(r-\bar r)$ has $v(E_0)\ge 2-3k=v(t^2x_0^3)$. Putting $y=y_0+x_0w$ ($w\in\mathcal O_K$) adds $-t^2x_0^3(w^3+w)$, which solves $w^3+w=-E_0/(t^2x_0^3)\in\mathcal O_K$ by Hensel's lemma, giving $F(x_0,y_0+x_0w,z_0')=c$.

*Case $S=0$:* Maximize $v(B-Z^3)$ over $Z\in\mathcal O_K$ by (A2) at $Z_0\in\mathcal O_K$, and put $B^*=B-Z_0^3$. If $B^*=0$, take $(0,0,Z_0)$. Maximality forbids $v(B^*)\equiv0\pmod{3\Gamma_K}$. If $v(B^*)=3k+1$, pick $X_0\in\mathcal O_K$ ($v(X_0)=k$) with $v(B^*+tX_0^3)\ge 3k+2$ and solve $-t^2X_0^3(w^3+w)=B^*+tX_0^3$ by Hensel ($Y=X_0w$). If $v(B^*)=3k+2$, pick $Y_0\in\mathcal O_K$ ($v(Y_0)=k$), absorb any $(3k+3)$-term into $Z_0$, and check $\bar r\in\mathbb F_3$ of $(B^{**}+t^2Y_0^3)/(-t^4Y_0^3)$: $\bar r=1$ gives (C2), while $\bar r\in\{0,2\}$ gives $X_0=\bar u\,tY_0\in\mathcal O_K$ and Hensel root $w\in\mathcal O_K$ with $Y=Y_0+X_0w$.

*Proof of (3) (Disjointness and nearby families).* For $S\ne0$, any $z_0$ witnessing (C0), (C1), or (C2) yields $v(c-\wp(z_0))\in\{0,-1,-(3k+1)\}\cap(\Gamma\setminus(-3\Gamma_{>0}))$. Shifting $z_0$ by $w\in K$ either leaves $v(c-\wp(z_0+w))$ unchanged (if $v(w)\ge0$ or $3v(w)>v(c^*)$) or drops it to $3v(w)\in -3\Gamma_{>0}$ (which satisfies none of the three). Thus $v(c^*)$ is an invariant of $c+\wp(K)$ across (C0)/(C1)/(C2), making the three sets pairwise disjoint. Explicit sequences converging to $(0,0)$ in $\mathbb F_3[[t]]^2$:
- **(C0):** $S=t^n,\ B=t^{3n}$ ($n\ge1$);
- **(C1):** $S=t^n,\ B=t^{3n-1}+t^{3n}$ ($n\ge1$);
- **(C2) with $v(c)\to-\infty$:** $S=t^n,\ B=t^{3n-3k-1}+t^{3n-3k+1}$ (e.g. $k=\lfloor n/2\rfloor$, so $v(S)=n\to\infty$, $v(B)\approx\frac32 n\to\infty$, $v(c)=-(3k+1)\to-\infty$);
- **(C2) on $S=0$:** $S=0,\ B=t^{3k+2}+t^{3k+4}$ ($k\ge0$);
- **Artin–Schreier masked:** $S=t^{3^N},\ B=t^{2\cdot 3^N}+t^{3\cdot 3^N}$ ($c=t^{-3^N}+1$, reducing in $N$ steps to $t^{-1}+1$, certified by a single witness $Z_0=\sum_{j=0}^{N-1}t^{3^N-3^j}$ in (C1)). $\blacksquare$

## 3. Immediate transfer and closure of the $\lambda=t^2$ range in `HEIGHT_ONE_ADDITIVE_SURFACES.md`

**Theorem 3 (Unconditional existential transfer).** *Let $K\subseteq E$ be any extension of characteristic-$3$ valued fields such that $K$ is henselian with residue field $\mathbb F_3$, $\mathbb Z$-group $\Gamma_K$, $v(t)=1$, and 1-variable (A2), while $E$ has residue field $\mathbb F_3$ and $v(t)=1$ least positive in $\Gamma_E$.*
1. *For every $(S,B)\in\mathcal O_K^2$, $(\Sigma)$ has a solution in $\mathcal O_E^3$ if and only if it has a solution in $\mathcal O_K^3$.*
2. *For every $c\in K$, the mixed cubic $z^3-z=tx^3+t^2y^3+t^2x^2y+c$ has a point in $E^3$ if and only if it has a point in $K^3$.*
3. *Under the standing fine immediate and lower projective curve hypotheses of [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md), **every** finite quantifier-free valued-field condition on an $E$-point of $z^3-z=tx^3+t^2y^3+t^2x^2y+c$ descends to a $K$-point, for **all** $c\in K$ (including the previously open range $v(c)\le -1$).*

*Proof.* (1) and (2): If no $K$-point exists, Theorem 2(2) supplies a witness in $K$ to one of (C0), (C1), (C2); because these certificates are existential, the same witness persists in $E$, and Theorem 2(1) rules out any $E$-point. For (3), the homogeneous cubic part $z^3-tx^3-t^2y^3-t^2x^2y$ is anisotropic (Proposition 1), so any projective $E$-point is affine; by (2) a $K$-point exists, and the base-point projection theorem of [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md#projecting-from-any-base-point-a-shorter-route-to-guarded-transfer) transfers all additional quantifier-free valued-field conditions from $E$ to $K$. $\blacksquare$

## 4. Recognizing the certificate directly from the input

Over standard input $(S,B)\in\mathbb F_3[[t]]^2$, the following digit description applies. For a nonstandard value of $v(S)$, Theorem 2 uses an attained best approximation; a standard-length digit loop need not reach it.
1. **If $S=0$:** Remove all cube terms $t^{3j}$ from $B$ up to the first exponent $v$ not divisible by $3$ (giving $B^*=B-Z_0^3$). If $B^*=0$ or $v\equiv1\pmod3$, the fiber is soluble. If $v=3k+2$, absorb $[t^{3k+3}]B^*$ into $Z_0^3$ and compare the two single digits $[t^{3k+2}]B^*$ and $[t^{3k+4}]B^*$: equality $\iff$ (C2); otherwise soluble.
2. **If $S\ne0$:** Form $c=B/S^3$ modulo $t$ (equivalently work integrally modulo $t^{3v(S)+1}$). Repeatedly strip the leading negative $3$-multiple exponent $-3k$ of $c$ by subtracting $c_{-3k}(t^{-3k}-t^{-k})$ (adding $c_{-3k}t^{-k}$ to $z_0$) until $v(c^*)\ge0$ or $v(c^*)\not\equiv0\pmod3$ (at most $v(S)$ leading-term cancellations):
   - $v(c^*)>0$ or ($v(c^*)<0$ and $v(c^*)\equiv1\pmod3$): **soluble**;
   - $v(c^*)=0$: **(C0)**;
   - $v(c^*)=-1$: check $[t^0]c^*\ne0\iff$ **(C1)**;
   - $v(c^*)=-(3k+1)\le -4$: check $[t^{1-3k}]c^*=[t^{-(3k+1)}]c^*\iff$ **(C2)** (note that absorbing $[t^{-3k}]c^*$ into $z_0$ adds to exponent $-k>1-3k$, leaving both tested digits unchanged!).

Notice the calibration from the brief: even if a fiber like $S=t^{3^N}, B=t^{2\cdot 3^N}+t^{3\cdot 3^N}$ survives millions of digits or $N$ Artin–Schreier steps before failing, its explanation does **not** get harder — it is still one of the same three fixed one-line existential certificates, with $z_0=\sum_{j=0}^{N-1}t^{-3^j}$ absorbed into a single quantifier $\exists Z_0$.

Sparsity of $B$ alone gives no logarithmic bound on this loop. Take $S=t^{3d}(1-t)$ and $B=t^{6d}$ for ordinary $d\ge1$. Then $c=t^{-3d}/(1-t^3)$ has coefficient one at each negative multiple of three starting at $-3d$. Cancelling any of those exponents adds a term only at an exponent $\ge-d$. Every multiple of three in $[-3d,-d)$ must therefore be cancelled individually. This takes at least $d-\lfloor d/3\rfloor$ iterations even though $S$ has two terms and $B$ has one. The three existential certificates remain the same.

## 5. Transferable mechanism and second families

The two steps of Theorem 2 that transfer to other mixed families are:
1. **Purely additive (A2)-reduction:** isolating a variable $z$ that appears only additively ($z^p-S^{p-1}z$) collapses arbitrarily deep Artin–Schreier cascades — including nonstandard ones — into a single existential quantifier $\exists z_0$ maximizing $v(c-\wp(z))$.
2. **Zero-gap linearized Hensel sweep:** once the leading valuation $v(c^*)$ fixes one of $(x,y)$ at leading order, the mixed cubic monomial becomes linear in the complementary variable, producing a 1-variable additive operator whose break point matches the very next exponent when $v(\lambda)=2$, sweeping the entire tail by Hensel's lemma and leaving at most one finite residue-field polynomial obstruction.

**Theorem 4 (Second families covered by the same engine).** *Under the same hypotheses on $K\subseteq E$:*
1. *(General unit $\lambda_0\in\mathcal O_K^\times$ on $t^2X^2Y$.)* For $Z^3-S^2Z=tX^3+t^2Y^3+\lambda_0 t^2X^2Y+B$:
   - If $\bar\lambda_0=+1$, the **exact same three certificates** {(C0), (C1), (C2)} are sound and complete.
   - If $\bar\lambda_0=-1$ (e.g. $-t^2X^2Y$), **four** pairwise disjoint existential certificates are sound and complete: (C0), (C1),
     - **(C2$^-$):** $\exists Z_0,Y_0\in\mathcal O_K:\; Y_0\ne0\land(S=0\lor v(Y_0)\le v(S)-2)\land v(B-\wp_S(Z_0)+(t^2-t^4)Y_0^3)>3v(Y_0)+4$ (since $\bar u^3-\bar u^2\in\{0,1\}$ misses $2$), and
     - **(C3$^-$):** $\exists Z_0,X_0\in\mathcal O_K:\; X_0\ne0\land(S=0\lor v(X_0)\le v(S)-1)\land v(B-\wp_S(Z_0)+tX_0^3)=3v(X_0)+2$ (since at $v(c^*)=1-3k$, $w^3-w$ misses $\pm1$ at exponent $2-3k$; when $c^*_{2-3k}=0$, $w^3-w=O(t)$ lifts in $\mathfrak m_K$; and at $v(c^*)=-(3k+1)$ when (C2$^-$) fails, shifting $x=x_0(1+\alpha t)$ kills the $(2-3k)$-term linearly via $2\bar\lambda_0 t^3 x_0^2 y_0 \alpha$, pushing the error to $\ge 3-3k$ where $w^3-w=O(t)$ lifts in $\mathfrak m_K$!).
2. *(Swapped mixed cubic $Z^3-S^2Z=tX^3+t^2Y^3+t^2XY^2+B$.)* **Two** pairwise disjoint existential certificates are sound and complete: (C0) and
   - **(C2$'$):** $\exists Z_0,X_0\in\mathcal O_K:\; X_0\ne0\land(S=0\lor v(X_0)\le v(S)-1)\land v(B-\wp_S(Z_0)+(t+t^2)X_0^3)>3v(X_0)+2$.
   *(At $v(c^*)=-(3k+1)$ for all $k\ge0$, fixing $y_0$ makes $-tx^3-t^2xy_0^2$ Hensel-surjective onto all of $t^{1-3k}\mathcal O_K$ for $k\ge1$ and all of $\mathcal O_K$ for $k=0$; at $v(c^*)=1-3k$, (C2$'$) is the $\bar u^3+\bar u^2=1$ obstruction on $y=x_0u$, and when it fails, a nonzero root $y_0=\bar u x_0$ lets $x=x_0+ty_0w$ sweep all of $t^{3-3k}\mathcal O_K$ linearly via $-t^3y_0^3(w+tw^3)$!)*
3. *(Where the zero-gap step hits a wall: $v(\lambda)=\ell\ge3$ — resolved in [ALL_LAMBDA_MIXED_CUBIC_CERTIFICATES.md](ALL_LAMBDA_MIXED_CUBIC_CERTIFICATES.md)).* For $z^3-z=tx^3+t^2y^3+\lambda x^2y+c$ with $v(\lambda)=\ell\ge3$, fixing $x_0$ ($v(x_0)=-k$) gives the 1-variable operator $t^2y^3+\lambda x_0^2y$, whose break point sits at $2-3k+\frac32(\ell-2)$, leaving a gap of width $\frac32(\ell-2)$ above $2-3k$. For $\ell=3$, our brute-force check already finds $12$ missed targets at $v(c)=-2$ (while $v(c)=-5$ has $0$ missed because $z_{-1}$ fills $t^{-3}$). Replacing 1-variable reduction by 3-variable global (A2)-maximality resolves **all** $\ell\ge2$ (including nonstandard values) simultaneously with four existential certificates in [ALL_LAMBDA_MIXED_CUBIC_CERTIFICATES.md](ALL_LAMBDA_MIXED_CUBIC_CERTIFICATES.md).

## 6. Reproducible computational verification

Run from the repository root with standard Python 3 (zero external dependencies):

```sh
python3 lab/mixed_singular_surface_certificates.py
```

The script independently checks:
- **Exhaustive enumeration** of all $2{,}186$ truncated targets $c=\sum_{j=-d}^0 c_jt^j$ ($c_{-d}\ne0$, $d=0,\dots,6$) for each of $+t^2X^2Y$ ($216$ missed: $18$ C0, $36$ C1, $162$ C2), $-t^2X^2Y$ ($1{,}296$ missed: $18$ C0, $36$ C1, $162$ C2$^-$, $1{,}080$ C3$^-$), and $+t^2XY^2$ ($558$ missed: $18$ C0, $540$ C2$'$) — **6,558 / 6,558 exact matches**;
- **Exhaustive $S=0$ fiber check** modulo $t^6$ over all $729$ targets ($54$ missed, matching (C2));
- **Explicit Hensel-lifted power-series solutions** modulo $t^{60}$ for the [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md) test point $c=-(t^{-2}+2t^{-1})$ and $200$ randomized integral pairs $(S,B)\in\mathbb F_3[[t]]^2$;
- **Explicit certificate witnesses** for nearby and Artin–Schreier-masked insoluble fibers approaching $(0,0)$.

**Independent audit.** [Integral image verifier](../lab/check_mixed_surface_integral_image.py) uses NumPy to evaluate the original three-variable equation over $R=\mathbb F_3[t]/(t^7)$, and independently enumerates the existential witness sets of C0, C1 and C2 in that ring. On $S=1,t,t^2,0$ it compares all 2,187 target residues per choice. Respectively 729, 1,701, 1,971 and 2,025 targets are attained. In each case the three visible certificate sets are disjoint and their union equals the full complement. For $S=0$ these are claims at this precision: a target which survives can still have a failing lift at greater precision. The all-depth and nonstandard conclusions use Theorem 2.
