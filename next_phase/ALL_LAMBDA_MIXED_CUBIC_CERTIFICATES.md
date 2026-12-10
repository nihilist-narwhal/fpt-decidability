# Uniform four-certificate theorem across all gap widths $v(\lambda)\ge2$

Research round, 10 December 2026. Continuing [MIXED_SINGULAR_SURFACE_CERTIFICATES.md](MIXED_SINGULAR_SURFACE_CERTIFICATES.md) and closing the entire mixed cubic family of [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md).

In characteristic three, consider the mixed cubic surface family with **arbitrary** $\lambda\in K^\times$ of valuation $\ell=v(\lambda)\ge2$ (including nonstandard $\ell\in\Gamma_K$) and arbitrary $c\in K$:

$$ F_\lambda(x,y,z) := z^3 - z - tx^3 - t^2y^3 - \lambda x^2y = c, \tag{$\Sigma_\lambda$} $$

together with its integral singular specialization $Z^3-S^2Z=tX^3+t^2Y^3+\lambda X^2Y+B$ ($X,Y,Z,S,B,\lambda\in\mathcal O_K$, $v(\lambda)\ge2$).

**Answer: YES — one single list of FOUR purely existential valued-field certificates {(G0), (G1), (G2), (G3)} (and only THREE when $-\lambda$ is not a square in the henselian lower field) is sound in every fine upper field and exhaustive over every fine extremal lower field, uniformly across EVERY $\lambda$ with $v(\lambda)\ge2$, including nonstandard values.**

## 1. Why the new invariant crosses all gap widths at once

In [MIXED_SINGULAR_SURFACE_CERTIFICATES.md](MIXED_SINGULAR_SURFACE_CERTIFICATES.md), maximizing $v(c-\wp(z))$ over the **single variable** $z$ sufficed at $\ell=2$ because fixing $x_0$ produced $-t^2y^3-\lambda x_0^2y$ with zero break-point gap. At $\ell\ge3$, the break point sits $\frac32(\ell-2)$ above $2-3k$, creating an arbitrarily wide (even nonstandard) gap in which multi-digit convolutions of $x$ and $y$ propagate to $t^0$.

**The replacement invariant:** Maximize the residual valuation **jointly over all three variables** $(x,y,z)\in K^3$ via 3-variable fine extremality (A2):
$$ \gamma^* := \max_{(x,y,z)\in K^3} v\bigl(c - F_\lambda(x,y,z)\bigr). $$
Because every $(x,y,z)$ outside the bounded box $\min(3v(z),1+3v(x),2+3v(y))\ge\min(0,v(c))$ gives a strictly worse value than $(0,0,0)$, 3-variable (A2) guarantees that $\gamma^*$ is attained at some global maximizer $(x_0,y_0,z_0)\in K^3$ — crossing the entire gap of width $\frac32(\ell-2)$ inside a single existential witness $\exists(x_0,y_0,z_0)$.

At a global maximizer $(x_0,y_0,z_0)$ with finite residual $r:=c-F_\lambda(x_0,y_0,z_0)$ ($\gamma=v(r)\le0$), the exact characteristic-$3$ Taylor expansion
$$ \Delta F(\Delta x,\Delta y,\Delta z) = (\Delta z^3-\Delta z) - t\Delta x^3 - t^2\Delta y^3 - \lambda x_0^2\Delta y + \lambda x_0y_0\Delta x - \lambda y_0\Delta x^2 + \lambda x_0\Delta x\Delta y - \lambda\Delta x^2\Delta y $$
restricts along each coordinate axis to a 1-variable polynomial whose Newton polygon has **only four rigid obstruction vertices** (plus a global Shape II Hensel jump in $\Delta x$ that eliminates the entire interval between the quadratic and linear slopes). Crucially, the unique-minimum property of the three pure cubes forces the cross-terms $\lambda x_0\Delta x\Delta y$ and $\lambda\Delta x^2\Delta y$ to have strictly higher valuation than the active vertex at **all four** vertices whenever $\ell\ge2$, making every one of the four 1-variable obstructions unconditionally sound against simultaneous 3-variable perturbations in any fine upper field $E$.

## 2. The four uniform existential certificates

For $(x_0,y_0,z_0)\in K^3$, write $\alpha=v(x_0),\ \beta=v(y_0)\in\Gamma_K\cup\{\infty\}$, $\alpha'=\min(0,\alpha)$, $\beta'=\min(0,\beta)$, $\ell=v(\lambda)\ge2$, and $r=c-F_\lambda(x_0,y_0,z_0)$.

- **(G0) (Constant-term / residue obstruction — swallows the entire convolution gap):**
  $$ \exists x_0,y_0,z_0\in K:\quad v(r)=0 \;\land\; \ell+2\alpha'\ge1 \;\land\; \ell+\alpha'+\beta'\ge1. $$
- **(G1) ($\Delta x$ cube–linear Artin–Schreier obstruction, Shape I):**
  $$ \exists x_0,y_0,\pi_L\in K^\times,\ z_0\in K:\quad v(\lambda x_0y_0 - t\pi_L^2)>2v(\pi_L)+1 \;\land\; v(r)=1+3v(\pi_L)<0 \;\land\; \alpha<\ell+\beta-1 \;\land\; \beta<\alpha. $$
- **(G2) ($\Delta x$ cube–quadratic obstruction $\bar u^3-\bar u^2=2$, Shape II):**
  $$ \exists x_0,y_0,z_0\in K:\quad y_0\ne0 \;\land\; \ell+\beta\le0 \;\land\; \alpha>\ell+\beta-1 \;\land\; v\bigl(r + t^{-2}\lambda^3y_0^3\bigr)>3\ell+3\beta-2. $$
- **(G3) ($\Delta y$ cube–linear Artin–Schreier obstruction — requires the leading term of $-\lambda$ to be a square):**
  $$ \exists x_0,\pi_Y\in K^\times,\ y_0,z_0\in K:\quad v(\lambda x_0^2 + t^2\pi_Y^2)>2v(\pi_Y)+2 \;\land\; v(r)=2+3v(\pi_Y)<0 \;\land\; \beta\ge\alpha. $$

All four formulas are purely existential in $\mathcal L_{\mathrm{val}}(t)$ in the parameters $(\lambda,c)$ (with no cross-section, residue symbol, or dependence on $\ell$).

## 3. Main Theorem: Uniform soundness, completeness, and total transfer

**Theorem 1 (All-$\lambda$ four-certificate theorem).**
1. *(Unconditional upward soundness.)* Let $E$ be **any** valued field of characteristic $3$ with residue field $\mathbb F_3$ and $v(t)=1$ least positive in $\Gamma_E$. For any $\lambda\in E^\times$ with $v(\lambda)\ge2$ and any $c\in E$, if $(\lambda,c)$ satisfies (G0), (G1), (G2), or (G3) in $E$, then $F_\lambda(x,y,z)=c$ has **no** solution in $E^3$.
2. *(Completeness over every fine extremal lower field.)* Let $K$ be a henselian valued field of characteristic $3$ with residue field $\mathbb F_3$, value group $\Gamma_K$ a $\mathbb Z$-group with $v(t)=1$, and 3-variable fine extremality (A2). Then for **every** $\lambda\in K^\times$ with $v(\lambda)\ge2$ (standard or nonstandard) and **every** $c\in K$, $F_\lambda(x,y,z)=c$ fails to have a solution in $K^3$ **if and only if** $(\lambda,c)$ satisfies (G0), (G1), (G2), or (G3) in $K$.
3. *(Complete closure of `HEIGHT_ONE_ADDITIVE_SURFACES.md`.)* Let $K\subseteq E$ be any extension where $K$ satisfies the hypotheses of (2) and $E$ satisfies the hypotheses of (1). Then for **every** $(\lambda,c)\in K^2$ (including $\lambda=0$, $v(\lambda)\le1$, and all $v(\lambda)\ge2$, standard or nonstandard), $z^3-z=tx^3+t^2y^3+\lambda x^2y+c$ has an $E$-point if and only if it has a $K$-point. Under the fine immediate and lower projective curve hypotheses of [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md), **all** finite quantifier-free valued-field conditions on $(x,y,z)$ descend from $E$ to $K$ across **every** $(\lambda,c)\in K^2$.

### Proof of (1) (Soundness)

Suppose $(x_0+\Delta x,y_0+\Delta y,z_0+\Delta z)\in E^3$ solves $F_\lambda=c$, so $\Delta F(\Delta x,\Delta y,\Delta z)=r$ with $\gamma=v(r)\le0$. Set $m:=\min(3v(\Delta z),1+3v(\Delta x),2+3v(\Delta y))$. Whenever $m$ is finite, $m$ is uniquely attained among the three pure cubes, and $v(\Delta z)\ge m/3$, $v(\Delta x)\ge(m-1)/3$, $v(\Delta y)\ge(m-2)/3$, $v(\lambda\Delta x^2\Delta y)\ge m+\ell-4/3\ge m+2/3>m$.

- **Under (G0) ($\gamma=0$, $\ell+2\alpha'\ge1$, $\ell+\alpha'+\beta'\ge1$):** Note $\ell+\alpha'\ge1$ and $\ell+\beta'\ge1$.
  - If $m<0$ ($m\le -1$): $v(\Delta z)\ge m/3>m$, $v(\lambda x_0^2\Delta y)\ge (\ell+2\alpha')+(m-2)/3\ge(m+1)/3>m$, $v(\lambda x_0y_0\Delta x)\ge(\ell+\alpha'+\beta')+(m-1)/3\ge(m+2)/3>m$, $v(\lambda x_0\Delta x\Delta y)\ge(\ell+\alpha')+(2m-3)/3\ge 2m/3>m$, $v(\lambda y_0\Delta x^2)\ge(\ell+\beta')+(2m-2)/3\ge(2m+1)/3>m$, and $v(r)=0>m$. Every non-cubic term exceeds $m$, impossible.
  - If $m\ge0$: $v(\Delta z),v(\Delta x),v(\Delta y)\ge0$. Every mixed term has valuation $\ge\min(\ell+2\alpha',\ell+\alpha'+\beta',\ell+\alpha',\ell+\beta',\ell)\ge1$, while $v(t\Delta x^3)\ge1$, $v(t^2\Delta y^3)\ge2$, and $\Delta z^3-\Delta z\in\mathfrak m_E$. Thus $v(\Delta F)\ge1$, contradicting $v(r)=0$.

- **Under (G1) ($\gamma=\gamma_L=1+3v_L<0$, $2v_L+1=\ell+\alpha+\beta$, $v_L<v_Q=\ell+\beta-1$, $\beta<\alpha$):** Note $v_L\le -1$, $\alpha-\beta\ge1$, and $\gamma_Y:=\frac32\ell+3\alpha-1>\gamma_L$ (since $2(\gamma_Y-\gamma_L)=3(\alpha-\beta)-1\ge2$).
  - If $m<\gamma_L$: $v(\Delta z)\ge m/3>m$; $v(\lambda x_0y_0\Delta x)\ge(2v_L+1)+(m-1)/3=(2\gamma_L+m)/3>m$; $v(\lambda y_0\Delta x^2)\ge(v_Q+1)+(2m-2)/3>(\gamma_L+2m)/3>m$; $v(\lambda x_0^2\Delta y)\ge(2\gamma_Y+m)/3>(2\gamma_L+m)/3>m$; and $v(\lambda x_0\Delta x\Delta y)\ge\ell+\alpha+(2m-3)/3>(\gamma_L+2m)/3>m$ since $2(3\ell+3\alpha-3)-(3\ell+3\alpha+3\beta-1)=3\ell+3(\alpha-\beta)-5\ge4>0$. Impossible.
  - Hence $m\ge\gamma_L=1+3v_L$, forcing $v(\Delta z)\ge v_L+1$ (so $3v(\Delta z)\ge 3v_L+3>\gamma_L$ and $v(\Delta z)\ge v_L+1>1+3v_L=\gamma_L$ as $v_L\le -1$), $v(\Delta y)\ge v_L$ (so $2+3v(\Delta y)\ge\gamma_L+1$), and $v(\Delta x)\ge v_L$. All other mixed terms exceed $\gamma_L$: $v(\lambda y_0\Delta x^2)\ge v_Q+1+2v_L>\gamma_L$; $v(\lambda x_0^2\Delta y)\ge\ell+2\alpha+v_L=\gamma_L+(\alpha-\beta)>\gamma_L$; $v(\lambda x_0\Delta x\Delta y)\ge\ell+\alpha+2v_L=\gamma_L+(\ell+\alpha-\beta-1)/2\ge\gamma_L+1$; and $v(\lambda\Delta x^2\Delta y)\ge\gamma_L+\ell-1>\gamma_L$. Putting $\Delta x=\pi_Lu$ ($u\in\mathcal O_E$), dividing $\Delta F=r$ by $-t\pi_L^3$, and reducing modulo $\mathfrak m_E$ gives $\bar u^3-\bar u=\overline{-r/(t\pi_L^3)}\in\mathbb F_3^\times$, impossible.

- **Under (G2) ($\gamma=\gamma_Q=3\ell+3\beta-2<0$, $\ell+\beta\le0$, $\alpha\ge\ell+\beta$, $v(r+t^{-2}\lambda^3y_0^3)>\gamma_Q$):** Put $v_Q=\ell+\beta-1\le -1$.
  - If $m<\gamma_Q$: $v(\Delta z)\ge m/3>m$; $v(\lambda y_0\Delta x^2)\ge(\gamma_Q+2m)/3>m$; $v(\lambda x_0y_0\Delta x)\ge(2\gamma_Q+3+m)/3>m$; $v(\lambda x_0^2\Delta y)\ge(9\ell+6\beta-2+m)/3>(2\gamma_Q+m)/3>m$; and $v(\lambda x_0\Delta x\Delta y)\ge(6\ell+3\beta-3+2m)/3>(\gamma_Q+2m)/3>m$ (as $3\ell-1\ge5$). Impossible.
  - Hence $m\ge\gamma_Q=3(\ell+\beta)-2$, forcing $v(\Delta z)\ge\ell+\beta$ (so both $3v(\Delta z)>\gamma_Q$ and $v(\Delta z)>\gamma_Q$ since $\ell+\beta\le0$), $v(\Delta y)\ge v_Q$ (so $2+3v(\Delta y)\ge\gamma_Q+1$), and $v(\Delta x)\ge v_Q$. Every remaining mixed term exceeds $\gamma_Q$: $v(\lambda x_0^2\Delta y)\ge\gamma_Q+\ell+1$, $v(\lambda x_0y_0\Delta x)\ge\gamma_Q+1$, $v(\lambda x_0\Delta x\Delta y)\ge\gamma_Q+\ell$, $v(\lambda\Delta x^2\Delta y)\ge\gamma_Q+\ell-1$. Putting $\Delta x=(-t^{-1}\lambda y_0)u$ ($u\in\mathcal O_E$), dividing by $t^{-2}\lambda^3y_0^3$, and reducing modulo $\mathfrak m_E$ gives $\bar u^3-\bar u^2=-1=2$ in $\mathbb F_3$, impossible.

- **Under (G3) ($\gamma=\gamma_Y=2+3v_Y<0$, $2v_Y+2=\ell+2\alpha$, $\beta\ge\alpha$, $v(\lambda x_0^2+t^2\pi_Y^2)>2v_Y+2$):** Note $v_Y\le -1$.
  - If $m<\gamma_Y$: $v(\Delta z)\ge m/3>m$; $v(\lambda x_0^2\Delta y)\ge(2\gamma_Y+m)/3>m$; $v(\lambda x_0y_0\Delta x)\ge\ell+2\alpha+(m-1)/3>(2\gamma_Y+m)/3>m$; $v(\lambda y_0\Delta x^2)\ge\ell+\alpha+(2m-2)/3=(\gamma_Y+\frac32\ell-1+2m)/3>(\gamma_Y+2m)/3>m$; and $v(\lambda x_0\Delta x\Delta y)\ge(\gamma_Y+\frac32\ell-2+2m)/3>(\gamma_Y+2m)/3>m$. Impossible.
  - Hence $m\ge\gamma_Y=2+3v_Y$, forcing $v(\Delta z)\ge v_Y+1$ (so $3v(\Delta z),v(\Delta z)>\gamma_Y$), $v(\Delta x)\ge v_Y+1$ (so $1+3v(\Delta x)\ge\gamma_Y+2$), and $v(\Delta y)\ge v_Y$. Every remaining mixed term exceeds $\gamma_Y$: $v(\lambda x_0y_0\Delta x)\ge\gamma_Y+(\beta-\alpha+1)\ge\gamma_Y+1$, $v(\lambda y_0\Delta x^2)\ge\gamma_Y+\frac\ell2+(\beta-\alpha)+1>\gamma_Y$, $v(\lambda x_0\Delta x\Delta y)\ge\gamma_Y+\frac\ell2>\gamma_Y$, $v(\lambda\Delta x^2\Delta y)\ge\gamma_Y+\ell>\gamma_Y$. Putting $\Delta y=\pi_Yw$ ($w\in\mathcal O_E$) and dividing by $-t^2\pi_Y^3$ gives $\bar w^3-\bar w=\overline{-r/(t^2\pi_Y^3)}\in\mathbb F_3^\times$, impossible.

### Proof of (2) (Completeness)

By the bounded-box argument of Section 1 and 3-variable (A2), $v(c-F_\lambda(x,y,z))$ attains its global maximum $\gamma\in\Gamma_K\cup\{\infty\}$ at some $(x_0,y_0,z_0)\in K^3$. If $\gamma=\infty$, done; if $\gamma>0$, Hensel solves $\Delta z^3-\Delta z=r$ in $\mathfrak m_K$, contradicting $\gamma<\infty$. Thus $\gamma\le0$.

1. **Pure $\Delta z$:** If $\gamma<0$ and $\gamma\equiv0\pmod{3\Gamma_K}$, picking $\Delta z$ with $3v(\Delta z)=\gamma$ matching $r$ gives $v(\Delta z)=\gamma/3>\gamma$ and improves $\gamma$, contradiction. Thus $\gamma=0$ or ($\gamma<0,\ \gamma\not\equiv0\pmod{3\Gamma_K}$).
2. **Pure $\Delta y$:** Set $\gamma_Y=\frac32\ell+3\alpha-1$ ($\infty$ if $x_0=0$). If $\gamma>\gamma_Y$, $\Delta y=-r/(\lambda x_0^2)$ satisfies $2+3v(\Delta y)-\gamma=2(\gamma-\gamma_Y)>0$ and improves $\gamma$. If $\gamma<\gamma_Y$ and $\gamma\equiv2\pmod{3\Gamma_K}$, $-t^2\Delta y^3$ matches $r$ with strictly higher linear term. If $\gamma=\gamma_Y$ (forcing $\ell\in2\Gamma_K$, $\gamma_Y\le -1$), putting $\Delta y=\pi_Yw$ gives $-t^2\pi_Y^3(w^3+\mu_Yw)$; maximality forces $\bar\mu_Y=-1$, i.e. $v(\lambda x_0^2+t^2\pi_Y^2)>2v(\pi_Y)+2$. Hence one of three cases holds: **(B-Y)** $\gamma=\gamma_Y<0$; **(B-0)** $\gamma=0<\gamma_Y$ (so $\ell+2\alpha\ge1$); or **(B-1)** $\gamma<0$, $\gamma<\gamma_Y$, $\gamma\equiv1\pmod{3\Gamma_K}$.
3. **Pure $\Delta x$:** If $y_0=0$, $-t\Delta x^3$ kills (B-1), while (B-0) gives (G0) and (B-Y) gives (G3). Assume $y_0\ne0$, and put $v_Q=\ell+\beta-1$, $\gamma_Q=3\ell+3\beta-2$, $v_L=(\ell+\alpha+\beta-1)/2$, $\gamma_L=(3(\ell+\alpha+\beta)-1)/2$.
   - *Shape I ($\alpha<v_Q$, so $x_0\ne0$ and $\alpha<v_L<v_Q$):* If $\gamma>\gamma_L$, $\Delta x=r/(\lambda x_0y_0)$ has both cube and quadratic valuations strictly above $\gamma$, contradiction; thus $\gamma\le\gamma_L$. If $\gamma<\gamma_L$ in (B-1), $-t\Delta x^3$ dominates both lower terms and improves $\gamma$. Hence:
     - (B-Y): forces $\gamma_Y\le\gamma_L\iff\beta\ge\alpha$, giving **(G3)**;
     - (B-0): $\gamma=0\le\gamma_L$ gives $\ell+\alpha+\beta\ge1$, and checking signs of $\alpha,\beta$ with $\ell+2\alpha\ge1$ and $\alpha<\ell+\beta-1$ yields $\ell+2\alpha'\ge1$ and $\ell+\alpha'+\beta'\ge1$, giving **(G0)**;
     - (B-1): $\gamma=\gamma_L<\gamma_Y$ forces $\beta<\alpha$ and $\ell+\alpha+\beta-1\in2\Gamma_K$; taking $\pi_L$ with $v(\pi_L)=v_L$, $\Delta F(\pi_Lu,0,0)\equiv -t\pi_L^3(u^3-\mu_Lu)\pmod{t^{\gamma_L+1}}$, so maximality forces $\bar\mu_L=+1$, giving **(G1)**.
   - *Shape II ($\alpha\ge v_Q$, allowing $x_0=0$):* Put $\Delta x_0=-t^{-1}\lambda y_0$, $\eta=x_0/\Delta x_0\in\mathcal O_K$, $\rho=r/(t^{-2}\lambda^3y_0^3)$. If $\gamma>\gamma_Q$ (so $\rho\in\mathfrak m_K$), setting $\Delta x=\Delta x_0w$ reduces $\Delta F(\Delta x,0,0)=r$ to $g(w):=w^3-w^2+\eta w-\rho=0$: if $v(\eta)>0$ then $g(1)\in\mathfrak m_K, g'(1)\equiv1\pmod{\mathfrak m_K}$; if $v(\eta)=0$ then $g(0)\in\mathfrak m_K, g'(0)=\eta\in\mathcal O_K^\times$. In both cases Hensel supplies an exact root $w\in\mathcal O_K$, contradicting $\gamma<\infty$! Thus $\gamma\le\gamma_Q$. Since $\gamma_Y-\gamma_Q=3(\alpha-v_Q)+\frac32\ell-2\ge1>0$, (B-Y) is impossible. In (B-1), $\gamma<\gamma_Q$ is improved by $-t\Delta x^3$. Hence:
     - (B-0): $\gamma=0\le\gamma_Q$ gives $\ell+\beta\ge1$ and $\alpha\ge0$, giving **(G0)**;
     - (B-1): $\gamma=\gamma_Q<0$ ($\ell+\beta\le0$). If $\alpha>v_Q$, maximality of $\bar u^3-\bar u^2=\bar\rho$ forces $\bar\rho=2$, giving **(G2)**. If $\alpha=v_Q$ ($\bar\eta\in\mathbb F_3^\times$), shifting $x_0'=x_0-\bar\eta\Delta x_0$ gives $v(x_0')>v_Q$ and $\bar\rho'=2$ for both $\bar\eta\in\{1,2\}$, giving **(G2)** at $(x_0',y_0,z_0)$.

### Proof of (3)

For $\lambda=0$ use the same bounded-box maximum. Any negative optimal residual can be improved by its matching pure-cube axis. A positive residual lifts by Artin–Schreier, and a unit residual at a center is impossible to match upstairs by the unique-minimum and residue argument of (G0). For $v(\lambda)\le1$, the simple point at infinity from [HEIGHT_ONE_ADDITIVE_SURFACES.md](HEIGHT_ONE_ADDITIVE_SURFACES.md) also gives an affine lower point directly: take $z=0$, choose $x\ne0$ with $v(c/(t x^3))>0$, and put $y=-(t/\lambda)xu$. The equation becomes $1-u-(t^4/\lambda^3)u^3+c/(tx^3)=0$, with simple residue root $1$. For $v(\lambda)\ge2$, bare point existence transfers by parts (1) and (2) since (G0)–(G3) are existential; because the homogeneous cubic part at infinity is anisotropic, any projective $E$-point is affine, supplies an affine $K$-point, and transfers all finite quantifier-free tests by base-point projection. $\blacksquare$

## 4. Integral singular surface $Z^3-S^2Z=tX^3+t^2Y^3+\lambda X^2Y+B$ and swapped family

Clearing $S^3$ (and verifying $S=0$ directly, where $s=\infty$ and (IG0) drops out while the $-\Delta z$ term disappears) gives four uniform existential certificates on $\mathcal O_K^3$ for all $(S,B,\lambda)\in\mathcal O_K^3$ with $v(\lambda)\ge2$: writing $R_0=B-(Z_0^3-S^2Z_0-tX_0^3-t^2Y_0^3-\lambda X_0^2Y_0)$, $a_0=v(X_0)$, $b_0=v(Y_0)$, $s=v(S)$:
- **(IG0):** $S\ne0\land\exists X_0,Y_0,Z_0\in\mathcal O_K:\; v(R_0)=3s\land \ell+2\min(s,a_0)\ge 2s+1\land \ell+\min(s,a_0)+\min(s,b_0)\ge 2s+1$.
- **(IG1):** $\exists X_0,Y_0,Z_0,\Pi_L\in\mathcal O_K:\; X_0Y_0\Pi_L\ne0\land v(\lambda X_0Y_0-t\Pi_L^2)>2v(\Pi_L)+1\land v(R_0)=1+3v(\Pi_L)<3s\land a_0<\ell+b_0-1\land b_0<a_0$.
- **(IG2):** $\exists X_0,Y_0,Z_0\in\mathcal O_K:\; Y_0\ne0\land 3\ell+3b_0-2<3s\land a_0>\ell+b_0-1\land v(t^2R_0+\lambda^3Y_0^3)>3\ell+3b_0$.
- **(IG3):** $\exists X_0,Y_0,Z_0,\Pi_Y\in\mathcal O_K:\; X_0\Pi_Y\ne0\land v(\lambda X_0^2+t^2\Pi_Y^2)>2v(\Pi_Y)+2\land v(R_0)=2+3v(\Pi_Y)<3s\land b_0\ge a_0$.

By symmetry of $1\leftrightarrow2\pmod3$, the exact same 3-variable maximizer proof gives four uniform existential certificates for the swapped family $z^3-z=tx^3+t^2y^3+\lambda xy^2+c$ across all $v(\lambda)\ge2$ (with the $\Delta x$ cube–linear Artin–Schreier vertex occurring at odd $\ell$).

The [independent threshold proof](MIXED_CUBIC_THRESHOLD_AUDIT.md) supplies all four tests for both orders of the pure-coefficient values and proves the $S=0$ case directly. It also treats both mixed monomials together. In the calculations above any modulus written as a power of $t$ with group-valued exponent means the corresponding valuation inequality. No cross-section is assumed.

## 5. Reproducible verification

Run from the repository root with standard Python 3:

```sh
python3 lab/all_lambda_mixed_cubic_certificates.py
```

The script verifies:
- **65,600 / 65,600** exhaustive targets across all $\ell\in\{2,3,4,5,6\}$, both signs $\pm t^\ell$, and all valuations $d\in\{0,\dots,7\}$: **100% sound and 100% complete**, confirming the appearance of `(G1)` at $\ell=4,d=7$ (972 targets), `(G2)` at $\ell=3,d=7$ (486 targets), and `(G3)` at $\lambda=-t^4,d=5,6$.
- **5 named wide-gap stress tests** ($\ell\in\{10,11,15\}$, $d\in\{14..34\}$) exercising `(G0)`, `(G1)`, `(G2)`, `(G3)`, and the Shape II Hensel jump (`SOL_HENSEL_X`).
- **300 / 300** randomized wide-gap instances ($\ell\in[2,25]$, $d\in[0,40]$, general non-monomial units $\lambda$ and arbitrary $c$), constructively finding either an exact Laurent solution verified modulo $t^{25}$ or an independently verified certificate witness (`SOL`: 191, `SOL_HENSEL_X`: 17, `G0`: 71, `G1`: 5, `G2`: 3, `G3`: 13).
