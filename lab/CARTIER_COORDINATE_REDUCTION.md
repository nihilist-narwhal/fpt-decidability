# Cartier cross-product discovery rule and exact classification of $L_a(D)-(t+t^2)L_a(Z)=-t^{a+1}$

Research note (Round 2), 10 December 2026. Continuing [COUPLED_ADDITIVE_VALUATION.md](COUPLED_ADDITIVE_VALUATION.md) over $R=\mathbb F_3[[t]]$ with $L_a(U)=U^3+t^aU$ and $a\ge4$.

**Main results.**
1. **Exact resolution of the $t+t^3$ case:** Substituting $D=Y+tZ$ yields $L_a(D)-(t+t^3)L_a(Z)=L_a(Y)-tL_{a+2}(Z)$, placing it verbatim under the unequal-drift Forest Theorem (and explaining the flips at $a=12,33$).
2. **Exact all-$a$ classification of the main target $t+t^2$ (and every unit with $[t^1]\mu\ne0$):** For **every** power-series unit $\mu(t)=\mu_0+\mu_1 t+\dots\in\mathbb F_3[[t]]^\times$ with $\mu_0\ne0$ and $\mu_1\ne0$ — in particular $\mu(t)=1+t$, i.e. $L_a(D)-(t+t^2)L_a(Z)=-t^{a+1}$ — writing $a-2=3^r m$ with $3\nmid m$:
   - an integral solution $(D,Z)\in R^2$ exists **if and only if $m=1$, i.e. $a=3^r+2$ ($r\ge1$)** (with explicit single-monomial $Z=(-1)^r t^{(3^r+1)/2}$ for $t+t^2$);
   - when $m\ge2$, the exact first failing precision modulo $t^n$ is $(3a-m)/2+1$ if $m\equiv2\pmod3$ and $(3a-m)/2+2$ if $m\equiv1\pmod3$.
3. **Reusable discovery rule (Cartier cross-product):** Decomposing the cubic coefficients $(A,B)$ over $R^3=\mathbb F_3[[t^3]]$ and killing one Cartier component ($r^*=2$) via a $2\times3$ homogeneous system over $R^3$ automatically produces **both** $D=Y+tZ$ (for $t+t^3$) **and** $(u=1-t;\; U=D+tZ,\ V=D+Z)$ (for $t+t^2$), and in fact diagonalizes the cubic part to $U^3-tV^3$ with strictly lower-triangular matrix below $C=\lceil 3a/2\rceil$ for **every** unit $\mu(t)\in\mathbb F_3[[t]]^\times$.
4. **Spillover-vs-linear crossover ($e\ge1$) and exact $p\ge5$ obstruction:** When $\mu_1(t^3)\ne0$ has valuation $3e\ge3$ (e.g. $\mu=1\pm t^4$, $e=1$), the $u(t)$-spillover and the linear error collide at $m=9e+1$ ($m=10$), giving exact soluble sets $m\in\{1,4,7\}$ for $1+t^4$ and $m\in\{1,4,7,10\}$ for $1-t^4$. At $p=5$ with $m=2$, compressing $D^5-(t+t^2+t^3)Z^5$ into two residue classes modulo $5$ via any nonzero $u\in\mathbb F_5((t))$ and any $M\in\mathrm{GL}_2(\mathbb F_5((t)))$ is **provably impossible** (the general dimension condition is $m(p-m)<p\iff m\in\{1,p-1\}$).

## 1. Exact resolution of the $t+t^3$ case

For $L_a(D)-(t+t^3)L_a(Z)=-t^{a+1}$, substituting $D=Y+tZ$ (invertible over $R$, $\det=1$) gives the exact identity
$$ L_a(Y+tZ)-(t+t^3)L_a(Z)=(Y^3+t^3Z^3+t^aY+t^{a+1}Z)-(tZ^3+t^3Z^3+t^{a+1}Z+t^{a+3}Z)=L_a(Y)-tL_{a+2}(Z). $$
By Theorem 6 of [COUPLED_ADDITIVE_VALUATION.md](COUPLED_ADDITIVE_VALUATION.md) with $(a_0,a_1)=(a,a+2)$ and shifts $(0,1)$, the conductor is $C=\lceil 3a/2\rceil$ and the forced upward orbit from $v_0=a+1$ satisfies:
- $v\equiv0\pmod3\implies v\mapsto a+v/3$ (i.e. $\Delta=3a-2v\mapsto \Delta/3$);
- $v\equiv1\pmod3\implies v\mapsto a+3+(v-1)/3$ (i.e. $\Delta\mapsto (\Delta-16)/3$);
- $v\equiv2\pmod3\implies$ insoluble with exact first failing precision $v+1$.

In particular, the two observed flips from Round 1 are completely explained:
- $a=12$: $\Delta_0=10\equiv1\pmod3\implies\Delta_1=(10-16)/3=-2\le0$ ($v_0=13\to v_1=19\ge18=C$), **soluble**.
- $a=33$: $\Delta_0=31\equiv1\pmod3\implies\Delta_1=(31-16)/3=5\equiv2\pmod3$ ($v_0=34\to v_1=47<50=C$), **insoluble** with first failing precision $48$.

The soluble set for $t+t^3$ is therefore still a $3$-automatic set (disjoint union of $6$ complete binary trees generated from $\Delta\in\{1,4,7,10,13,16\}$ under $\Delta\mapsto 3\Delta$ and $\Delta\mapsto 3\Delta+16$, box dimension $\log_3 2$). The independent sparse oracle confirms this exact orbit and failing precision on all $a=4,\dots,200$.

## 2. The Cartier cross-product discovery rule

Why do $D=Y+tZ$ (for $t+t^3$) and $(u=1-t;\; U=D+tZ,\ V=D+Z)$ (for $t+t^2$) arise, and how do we read them directly from the coefficients of
$$ A(t)L_a(D)+B(t)L_a(Z)=F(t)\qquad (A\in R^\times,\ v(B)=1)? $$

In raw $(D,Z)$ coordinates, the matrix below $C=\lceil 3a/2\rceil$ is already lower-triangular (pivots $3j$ and $3k+1$), **but** the cubic part $A D^3 + B Z^3$ has off-diagonal spillover into other residue classes modulo $3$ (e.g. $t^{3k+3}$ in $t+t^3$, causing multi-branch cancellations with linear terms). To eliminate all cubic spillover, view $R=\mathbb F_3[[t]]$ as a rank-$3$ free module over $R^3=\mathbb F_3[[t^3]]$ with basis $\{1,t,t^2\}$.

**Algorithm (Cartier cross-product diagonalization).**
1. Decompose $A=A_0+tA_1+t^2A_2$ and $B=B_0+tB_1+t^2B_2$ with $A_r,B_r\in R^3$.
2. Seek a unit $u=u_0+tu_1+t^2u_2\in R^\times$ killing the $r^*=2$ Cartier component of both $uA$ and $uB$. Since $(uf)_2=u_0f_2+u_1f_1+u_2f_0$, this is the $2\times 3$ homogeneous system over the DVR $R^3$:
   $$ \begin{pmatrix} A_2 & A_1 & A_0 \\ B_2 & B_1 & B_0 \end{pmatrix}\begin{pmatrix} u_0 \\ u_1 \\ u_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}. $$
   Its canonical primitive solution is the cross product $(A_1B_0-A_0B_1,\; A_0B_2-A_2B_0,\; A_2B_1-A_1B_2)$ divided by its $R^3$-gcd.
3. Because $(uA)_2=(uB)_2=0$ and every element of $R^3$ is a unique cube in $R$, the cubic part collapses identically to
   $$ u(t)\bigl(A(t)D^3+B(t)Z^3\bigr) = U^3 - tV^3, $$
   where $U=(uA)_0^{1/3}D+(uB)_0^{1/3}Z$ and $V=-(uA)_1^{1/3}D-(uB)_1^{1/3}Z$.

**Proposition 1 (Universal Cartier diagonalization and strict lower-triangularity over $\mathbb F_3[[t]]$).**
*Normalize to $A=1$ and $B=-t\mu(t)$ with $\mu(t)=\mu_0(t^3)+t\mu_1(t^3)+t^2\mu_2(t^3)\in R^\times$ ($\mu_0\in(R^3)^\times$). Write $\mu_r(t^3)=\tilde\mu_r(t)^3$, $q=\mu_1/\mu_0\in R^3$, and $Q=\tilde\mu_1/\tilde\mu_0\in R$ (so $Q^3=q$).*
1. *The Cartier cross-product gives the explicit unit $u(t)=1-tq(t^3)\in R^\times$ and linear map*
   $$ \begin{pmatrix} U \\ V \end{pmatrix} = M \begin{pmatrix} D \\ Z \end{pmatrix}, \qquad M = \begin{pmatrix} 1 & t(Q\tilde\mu_1-\tilde\mu_2) \\ Q & \tilde\mu_0 - tQ\tilde\mu_2 \end{pmatrix}, \qquad \det M = \tilde\mu_0\cdot u(t)\in R^\times. $$
2. *Because $u(t)$ cancels $\det M$, multiplying $L_a(D)-t\mu(t)L_a(Z)=F(t)$ by $u(t)$ yields*
   $$ \Psi_{a,\mu}(U,V) := U^3 - tV^3 + t^a\bigl(P(t)U + tS(t)V\bigr) = u(t)F(t), $$
   *with $P,S\in R$ (specifically $tS(t) = -t\,\tilde\mu_0^{-1}(Q\tilde\mu_1-\tilde\mu_2+\mu(t))\in tR$).*
3. *For every $n\le C=\lceil 3a/2\rceil$, the matrix of $\Psi_{a,\mu}\bmod t^n$ is **strictly lower-triangular** with pivots at exactly $\{v<n:v\not\equiv2\pmod3\}$: column $U_j$ ($3j<n$) has unique leading term $t^{3j}$, column $V_k$ ($3k+1<n$) has unique leading term $-t^{3k+1}$, and all columns with $3j\ge n$ or $3k+1\ge n$ vanish identically modulo $t^n$.*
4. *Moreover, the $Z=0$ subspace $(U,V)=(t^j,Qt^j)$ satisfies the exact identity*
   $$ \Psi_{a,\mu}(t^j,Qt^j) = u(t)\bigl(t^{3j}+t^{a+j}\bigr). $$

*Proof.* Computing $(1-tq)\cdot 1 = 1-tQ^3$ and $(1-tq)(-t^3\mu_2-t\mu_0-t^2\mu_1)=t^3(q\mu_1-\mu_2)-t(\mu_0-t^3q\mu_2)$ verifies $(uA)_2=(uB)_2=0$ and the formula for $M$. Then $\det M = (\tilde\mu_0-tQ\tilde\mu_2)-tQ(Q\tilde\mu_1-\tilde\mu_2)=\tilde\mu_0-tQ^2\tilde\mu_1=\tilde\mu_0(1-tQ^3)=\tilde\mu_0 u(t)\in R^\times$. Inverting $M$ and multiplying by $u(t)$ cancels $u(t)$ completely: $uD=\tilde\mu_0^{-1}((\tilde\mu_0-tQ\tilde\mu_2)U-t(Q\tilde\mu_1-\tilde\mu_2)V)$ and $uZ=\tilde\mu_0^{-1}(-QU+V)$, whence the coefficient of $V$ in $u(D-t\mu Z)$ lies in $tR$. For (3), $3j<C\iff 2j<a\iff 3j<a+j$ and $3k+1<C\implies 2k<a\iff 3k+1<a+k+1$; conversely, $a+j<n\le C\implies j<a/2\implies 3j<a+j<n$ and $a+k+1<n\le C\implies k<a/2-1\implies 3k+1<a+k+1<n$. (4) is just $\Psi_{a,\mu}(M(t^j,0)^T)=u(t)L_a(t^j)$. $\blacksquare$

Check the two concrete specializations of Proposition 1:
- **$\mu=1+t^2$ ($t+t^3$):** $\tilde\mu_0=1,\tilde\mu_1=0,\tilde\mu_2=1\implies Q=0,\ u=1,\ U=D-tZ,\ V=Z$ (i.e. $D=U+tZ$, recovering $L_a(U)-tL_{a+2}(V)$).
- **$\mu=1+t$ ($t+t^2$):** $\tilde\mu_0=1,\tilde\mu_1=1,\tilde\mu_2=0\implies Q=1,\ u=1-t,\ U=D+tZ,\ V=D+Z$, with $P=1+t+t^2,\ tS=t(1-t)$ (recovering the exact foothold from the prompt).

## 3. Exact all-$a$ classification of $t+t^2$ and all units with $[t^1]\mu\ne0$

**Theorem 2 (Main Target & Universal $[t^1]\mu\ne0$ Classification).**
*Let $\mu(t)=\mu_0+\mu_1t+\dots\in\mathbb F_3[[t]]^\times$ be **any** power-series unit with $\mu_0\ne0$ and $\mu_1\ne0$ (in particular $\mu(t)=1+t$). For $a\ge4$, write $a-2=3^r m$ with $r=v_3(a-2)\ge0$ and $3\nmid m$.*
1. *The equation $L_a(D)-t\mu(t)L_a(Z)=-t^{a+1}$ has an integral solution $(D,Z)\in R^2$ **if and only if $m=1$**, i.e.,*
   $$ a = 3^r + 2 \qquad (r\ge1). $$
2. *When $m\ge2$ (insoluble), the **exact first failing precision** modulo $t^n$ is*
   $$ n_{\mathrm{fail}}(a) = \begin{cases} \dfrac{3a-m}{2}+1 & \text{if } m\equiv2\pmod3,\\[8pt] \dfrac{3a-m}{2}+2 & \text{if } m\equiv1\pmod3. \end{cases} $$

*Proof.* Set $C=\lceil 3a/2\rceil$. Since $u\in R^\times$ and $M\in\mathrm{GL}_2(R)$, the equation is equivalent (both in $R$ and modulo $t^n$ for every $n\ge1$) to $\Psi_{a,\mu}(U,V)=-u(t)t^{a+1}$, and $t^CR=u(t)t^CR\subseteq u(t)L_a(R)\subseteq \operatorname{Im}(\Psi_{a,\mu})$. Here $q(0)=\mu_1/\mu_0=:c\in\mathbb F_3^\times$, so $u(t)=1-ct+O(t^4)$.

Define $v_0=a+1$ and $v_{i+1}=a+v_i/3$ for $0\le i<r$. Since $3a-2v_i=(a-2)/3^i=3^{r-i}m\equiv 0\pmod3$ for $i<r$, every $v_i$ ($i<r$) is divisible by $3$ and $<C$. Subtracting $\sum_{i=0}^{r-1}(-1)^{i+1}\Psi_{a,\mu}(t^{v_i/3},Qt^{v_i/3})$ (Proposition 1(4)) is an exact shift in $\operatorname{Im}(\Psi_{a,\mu})$ that replaces the right-hand side $-u(t)t^{a+1}$ by
$$ \sigma u(t)t^{v_r},\qquad \sigma=(-1)^{r+1},\quad v_r=\frac{3a-m}{2}<C,\quad v_r\equiv m\pmod3. $$

- **Case $m=1$ ($a=3^r+2$):** Then $v_r=(3a-1)/2=C-1\equiv1\pmod3$. Putting $U'=0$ and $V'=-\sigma t^{(C-2)/3}$ gives $-t(V')^3=\sigma t^{C-1}\equiv \sigma u(t)t^{C-1}\pmod{t^C}$, while its linear term $t^{a+1}S(t)V'$ has valuation $\ge a+1+(C-2)/3=C$. Hence $\sigma u(t)t^{v_r}\in\operatorname{Im}(\Psi_{a,\mu})+t^CR=\operatorname{Im}(\Psi_{a,\mu})$ (soluble). *(For $\mu=1+t$, even more simply, $Z=(-1)^r t^{(3^r+1)/2}$ and $D=\sum_{i=0}^{r-1}(-1)^{i+1}t^{v_i/3}+(-1)^{r+1}U_C+(-1)^r U_{C+1}$ is an explicit solution with single-monomial $Z$.)*
- **Case $m\equiv2\pmod3$ ($m\ge2$):** Here $v_r+1=(3a-m)/2+1\le C$ and $v_r\equiv2\pmod3$. Modulo $t^{v_r}$, $\sigma u(t)t^{v_r}\equiv0$ (soluble). Modulo $t^{v_r+1}$, $\sigma u(t)t^{v_r}\equiv \sigma t^{v_r}\ne0$; by Proposition 1(3), $\Psi_{a,\mu}\bmod t^{v_r+1}$ is strictly lower-triangular with no pivot at $v_r\equiv2\pmod3$, so no solution exists modulo $t^{v_r+1}$. Thus $n_{\mathrm{fail}}(a)=v_r+1$.
- **Case $m\equiv1\pmod3$ ($m\ge4$):** Since $m\ge4$ (and $m\ge7$ if $a$ is odd because $m\equiv a\pmod2$), we have $v_r+2=(3a-m)/2+2\le C$, so $v_r+1<C$ with $v_r+1\equiv2\pmod3$. Modulo $t^{v_r+1}$, $(0,-\sigma t^{(v_r-1)/3})$ solves $\Psi_{a,\mu}(U',V')\equiv \sigma t^{v_r}\equiv \sigma u(t)t^{v_r}\pmod{t^{v_r+1}}$ because its linear error has valuation
  $$ a+1+\frac{v_r-1}{3}=\frac{3a+v_r+2}{3}=\frac{(2v_r+m)+v_r+2}{3}=v_r+\frac{m+2}{3}\ge v_r+2. $$
  Modulo $t^{v_r+2}$, strict lower-triangularity (Proposition 1(3)) uniquely forces all $u'_j$ ($3j<v_r$) and $v'_k$ ($3k+1<v_r$) to vanish and uniquely forces $v'_{(v_r-1)/3}=-\sigma$. Because the linear error starts at $\ge v_r+2$, the remainder modulo $t^{v_r+2}$ is
  $$ \sigma u(t)t^{v_r}-\sigma t^{v_r} \equiv -\sigma c\, t^{v_r+1}\pmod{t^{v_r+2}}, $$
  which is nonzero at $v_r+1\equiv2\pmod3$, where $\Psi_{a,\mu}\bmod t^{v_r+2}$ has no pivot. Thus $n_{\mathrm{fail}}(a)=v_r+2$. $\blacksquare$

## 4. What happens when $[t^1]\mu=0$: the $e\ge1$ spillover–linear collision

When $\mu_1(t^3)\ne0$ has $v(\mu_1/\mu_0)=3e\ge3$, the spillover term $-\sigma c\,t^{v_r+3e+1}$ competes with the $V$-linear error starting at $v_r+(m+2)/3$. They **collide** at the exact crossover $m=9e+1$.

**Proposition 3 (Exact classification for $\mu(t)=1+ct^4$, $c\in\{\pm1\}$, $e=1$).**
*Write $a-2=3^r m$ ($3\nmid m$). For $L_a(D)-t(1+ct^4)L_a(Z)=-t^{a+1}$ over $\mathbb F_3[[t]]$:*
- *if $c=+1$ ($\mu=1+t^4$), an integral solution exists iff $m\in\{1,4,7\}$;*
- *if $c=-1$ ($\mu=1-t^4$), an integral solution exists iff $m\in\{1,4,7,10\}$.*

*Proof.* Proposition 1 gives $u=1-ct^4$, $Q=ct$, $U=D+t^3Z$, $V=ctD+Z$, and $tS(t)=-t(1+t^2+ct^4)$. After the $r$ exact $D$-only shifts, the RHS is $\sigma(1-ct^4)t^{v_r}$. If $m\equiv2\pmod3$ it fails at $v_r+1$. If $m\equiv1\pmod3$, cancelling $\sigma t^{v_r}$ with $V'=-\sigma t^{(v_r-1)/3}$ leaves remainder
$$ -\sigma c\,t^{v_r+4} - \sigma(1+t^2+ct^4)\,t^{v_r+(m+2)/3}. $$
- $m=1$: $v_r=C-1$, all remainder terms are $\ge C$ (soluble).
- $m=4$: $v_r=C-2$, $v_r+4=C+2$ and $v_r+2=C$ (soluble).
- $m=7$: $v_r=C-4$, $v_r+4=C$ and $v_r+3=C-1\equiv1\pmod3$, cancelled in one more step to $C$ (soluble).
- $m=10$: $v_r=C-5$, so **both** terms hit $C-1\equiv2\pmod3$ with combined coefficient $-\sigma(c+1)$. For $c=1$ this is $\sigma\ne0$ (insoluble at $C$); for $c=-1$ it **cancels to $0$**, and the next term is at $v_r+6=C+1>C$ (soluble).
- $m\ge13$: $v_r+4\le(3a-5)/2<C$ while $v_r+(m+2)/3\ge v_r+5>v_r+4$, so $-\sigma c\,t^{v_r+4}\ne0$ fails at $v_r+5$. $\blacksquare$

## 5. Sharp obstruction to cubic compression at $p\ge5$

Why did the Cartier cross-product work unconditionally for $m=2$ variables at $p=3$? Compressing $m$ additive variables into $m$ residue classes modulo $p$ via a single multiplier $u\in R^\times$ requires killing $p-m$ Cartier components of each of the $m$ coefficients: that is $m(p-m)$ homogeneous linear equations in $p$ unknowns $(u_0,\dots,u_{p-1})\in (R^p)^p$. This system is underdetermined precisely when
$$ m(p-m) < p \iff m \in \{1,\; p-1\}. $$
For $m=2$ at $p=5$, we have $2(5-2)=6>5$, and compression is genuinely obstructed.

**Proposition 4 (Obstruction to 2-residue compression over $\mathbb F_5((t))$).**
*For $A(t)=1$ and $B(t)=-(t+t^2+t^3)$ over $K=\mathbb F_5((t))$, there exist **no** nonzero multiplier $u\in K^\times$ and **no** invertible matrix $M\in\mathrm{GL}_2(K)$ such that $u(A D^5 + B Z^5)$ involves only two residue classes of exponents modulo $5$.*

*Proof.* Any $M\in\mathrm{GL}_2(K)$ preserves the $K^5$-span $\operatorname{Span}_{K^5}(u,uB)\subset K=\bigoplus_{r=0}^4 t^r K^5$. Thus compression into a 2-element subset $\{r_1,r_2\}\subset\mathbb Z/5\mathbb Z$ exists iff there is $u\in K^\times$ with both $u$ and $uB$ supported on $\{r_1,r_2\}\pmod5$. Multiplying $u$ by a power of $t$ shifts $\{r_1,r_2\}$ cyclically, leaving only two orbits:
- *Adjacent $\{0,1\}$:* $u=u_0+tu_1$ ($u_i\in K^5$). Requiring $(uB)_4=(uB)_2=0$ gives $-u_1=0$ and $-(u_0+u_1)=0$, hence $u=0$.
- *Distance-2 $\{0,2\}$:* $u=u_0+t^2u_2$. Requiring $(uB)_1=(uB)_4=0$ gives $-u_0=0$ and $-u_2=0$, hence $u=0$. $\blacksquare$

## 6. Proved results vs. open directions

| Item | Status | Summary / Verification |
|:---|:---|:---|
| Resolution of $t+t^3$ via $D=Y+tZ\leadsto L_a(Y)-tL_{a+2}(Z)$ | **Proved** | Exact identity + Round 1 Theorem 6; oracle checked $a=4,\dots,200$; flips at $a=12,33$ explained. |
| Cartier cross-product diagonalization & strict lower-triangularity for all $\mu\in\mathbb F_3[[t]]^\times$ | **Proved** | Proposition 1; identities ($\det M=\tilde\mu_0 u$, $v(tS)\ge1$) verified symbolically mod $t^{45}$ on 24 units. |
| Main target $t+t^2$ & universal $[t^1]\mu\ne0$ theorem ($a=3^r+2$, exact $n_{\mathrm{fail}}$) | **Proved** | Theorem 2; checked on $a=4,\dots,260$ ($t+t^2$), transformed $(U,V)$ oracle ($a\le120$), explicit monomial-$Z$ solutions ($r=1..4$), and 3 arbitrary $[t^1]\mu\ne0$ units ($a\le99$). |
| Spillover–linear collision for $\mu=1\pm t^4$ ($m\in\{1,4,7\}$ vs $\{1,4,7,10\}$) | **Proved** | Proposition 3; oracle checked for all $a=4,\dots,249$. |
| Obstruction to 2-residue compression of $D^5-(t+t^2+t^3)Z^5$ over $\mathbb F_5((t))$ | **Proved** | Proposition 4; all 10 pairs also checked by exact $2\times2$ minors over $\mathbb F_5[t^5]$. |
| General $\mu$ with $\mu_1(t^3)=0$ and non-constant $\tilde\mu_0$ (e.g. $\mu=1+t^3$) | **Observed / Open** | Proposition 1 still gives strict lower-triangularity, but $S(t)$ has $\ge3$ terms (multi-term linear branching); observed soluble set for $1+t^3$ in $a\le89$ is finite-seed $m\in\{1,4,7,13,22\}$ — exact all-$a$ characterization of arbitrary $\mu_1=0$ units remains open. |
| Multi-residue elimination at $p\ge5, m=2$ beyond single-unit compression | **Open** | Proposition 4 rules out $(u,M)$ compression to 2 residue classes; what replaces Cartier diagonalization when $2\le m\le p-2$ is open. |

## 7. Takeaway for the discovery rule

The reusable mechanism behind both $D=Y+tZ$ and $(1-t;\; D+tZ, D+Z)$ is **Cartier-basis linear algebra over $R^p$**:
- Before touching the lower-order linear terms $t^a U$, inspect the $p$-th power coefficients in the $R^p$-basis $\{1,t,\dots,t^{p-1}\}$.
- Whenever $m=p-1$ (here $m=2, p=3$), the $(p-1)\times p$ Cartier kernel canonically yields a unit multiplier $u(t)$ and an $R$-invertible Frobenius change of variables $M$ (with $\det M=\tilde\mu_0 u$) that diagonalizes the $p$-th power part with **zero spillover** and puts the entire map in strictly lower-triangular form below $C$.
- Once cubic spillover is gone, the coupling collapses into a deterministic $O(\log a)$ reduction whose fate is read directly from the valuation $v_3(a-2)$ (for $[t^1]\mu\ne0$, collapsing the $O(N^{\log_3 2})$ ternary automaton of Round 1 all the way down to the logarithmic set $\{3^r+2\}$!). When $2\le m\le p-2$ ($p\ge5$), Proposition 4 proves this exact compression hits a genuine rank obstruction.

## Reproduction

Run from the repository root with standard Python 3:

```sh
python3 lab/cartier_coordinate_reduction.py
```
