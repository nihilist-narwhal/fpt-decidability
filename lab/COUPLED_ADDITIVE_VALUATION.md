# Exact ternary automaton and forest theorem for coupled additive equations

Research note, 10 December 2026. Over $R=\mathbb F_3[[t]]$, for $a\ge4$ and $L_a(U)=U^3+t^aU$, we classify integral joint solubility of the coupled affine system

$$ L_a(Z)=tX-t^2,\qquad L_a(W)=t^2X. $$

**Main answer.** Joint solubility is decided by an exact structural rule read directly from the base-3 expansion of $a$, taking at most $\lfloor\log_3(a-2)\rfloor+1$ steps with two states (avoiding the conductor cutoff $\lceil 3a/2\rceil$, which is exponential in the bit-length of $a$). However, **no bounded congruence test suffices**: arbitrarily many base-3 digits of $a$ matter. The soluble set is an infinite $3$-automatic set of density zero (box dimension $\log_3 2$), is neither eventually periodic nor Presburger-definable, and has full worst-case digit sensitivity $\lfloor\log_3 a\rfloor+1$ matching the automaton's step count.

## 1. Independent reproduction and small-$a$ table

Our sparse linear algebra oracle over $\mathbb F_3$ independently confirms all five preliminary numbers: for $a=8,12,17,20,21$, the first failing precisions modulo $t^n$ are respectively $12,18,24,30,30$.

On $a=4,5,6,7$ we also checked the uneliminated two-equation system by direct brute-force enumeration of $(X,Z,W)\bmod t^n$; on $a=4,\dots,30$ we checked the uneliminated two-equation linear system against the eliminated map $\Phi_a(D,Z)=L_a(D)-tL_a(Z)$ across every precision $1\le n\le \lceil 3a/2\rceil+1$; and on $a=4,\dots,200$ we verified exact agreement across the sparse oracle, the orbit recurrence, the two-state automaton, and the base-3 regular expression (plus explicit power-series solutions mod $t^{120+}$ and explicit dual obstructions for $a=4,\dots,80$).

| $a$ | $a$ in base 3 | $\Delta=a-2$ in base 3 | Conductor $C$ | Soluble | First failing precision $n_{\mathrm{fail}}$ | Upward orbit $v_0,v_1,\dots$ |
|---:|---:|---:|---:|:---:|---:|:---|
| 4 | `11` | `2` | 6 | No | 6 | $5$ |
| 5 | `12` | `10` | 8 | Yes | — | $6\to 7\to 8$ |
| 6 | `20` | `11` | 9 | Yes | — | $7\to 9$ |
| 7 | `21` | `12` | 11 | No | 9 | $8$ |
| 8 | `22` | `20` | 12 | No | **12** | $9\to 11$ |
| 9 | `100` | `21` | 14 | Yes | — | $10\to 13\to 14$ |
| 10 | `101` | `22` | 15 | No | 12 | $11$ |
| 11 | `102` | `100` | 17 | Yes | — | $12\to 15\to 16\to 17$ |
| 12 | `110` | `101` | 18 | No | **18** | $13\to 17$ |
| 13 | `111` | `102` | 20 | No | 15 | $14$ |
| 14 | `112` | `110` | 21 | Yes | — | $15\to 19\to 21$ |
| 15 | `120` | `111` | 23 | Yes | — | $16\to 21\to 22\to 23$ |
| 16 | `121` | `112` | 24 | No | 18 | $17$ |
| 17 | `122` | `120` | 26 | No | **24** | $18\to 23$ |
| 18 | `200` | `121` | 27 | Yes | — | $19\to 25\to 27$ |
| 19 | `201` | `122` | 29 | No | 21 | $20$ |
| 20 | `202` | `200` | 30 | No | **30** | $21\to 27\to 29$ |
| 21 | `210` | `201` | 32 | No | **30** | $22\to 29$ |
| 22 | `211` | `202` | 33 | No | 24 | $23$ |
| 23 | `212` | `210` | 35 | Yes | — | $24\to 31\to 34\to 35$ |
| 24 | `220` | `211` | 36 | No | 36 | $25\to 33\to 35$ |
| 27 | `1000` | `221` | 41 | Yes | — | $28\to 37\to 40\to 41$ |

## 2. Exact elimination and self-contained stopping criterion

**Proposition 1 (Exact elimination at every precision).** *Let $a\ge4$ and $\Phi_a(D,Z)=L_a(D)-tL_a(Z)$. For every $n\ge1$, the system $L_a(Z)\equiv tX-t^2,\ L_a(W)\equiv t^2X\pmod{t^n}$ has a solution $(X,Z,W)\in R^3$ if and only if $\Phi_a(D,Z)\equiv -t^{a+1}\pmod{t^n}$ has a solution $(D,Z)\in R^2$. The same equivalence holds over $R$ (without truncation).*

*Proof.* For $n=1$ both hold trivially with zeros since $a+1\ge5$. Let $n\ge2$. Given $(X,Z,W)$ solving the two congruences modulo $t^n$, multiply the first by $t$ to obtain $tL_a(Z)\equiv t^2X-t^3\pmod{t^n}$ and subtract from the second: $L_a(W)-tL_a(Z)\equiv t^3\pmod{t^n}$. Setting $D=W-t$ and using $L_a(t)=t^3+t^{a+1}$ gives $\Phi_a(D,Z)\equiv -t^{a+1}\pmod{t^n}$.

Conversely, given $\Phi_a(D,Z)\equiv -t^{a+1}\pmod{t^n}$ with $n\ge2$, all terms $t^aD,t^{a+1}Z,t^{a+1}$ lie in $t^4R$. Reducing modulo $t$ forces $D(0)^3=0$, so $D\in tR$ and $D^3\in t^3R$. Reducing modulo $t^2$ then forces $-tZ(0)^3\equiv0\pmod{t^2}$, so $Z\in tR$. Hence $L_a(Z)\in t^3R\subseteq tR$, so $X:=t+L_a(Z)/t\in tR\subseteq R$ and $W:=D+t\in R$ satisfy $L_a(Z)=tX-t^2$ identically in $R$ and $L_a(W)-t^2X=\Phi_a(D,Z)+t^{a+1}\equiv0\pmod{t^n}$. Replacing $\equiv\pmod{t^n}$ by $=$ gives the integral equivalence. $\blacksquare$

**Lemma 2 (Explicit conductor inclusion).** *For $C=\lceil 3a/2\rceil$, $t^C R\subseteq L_a(R)\subseteq \operatorname{Im}(\Phi_a)$.*

*Proof.* For $a=2d$ even and $v=3d=C$, $L_a(-t^d)=-t^{3d}-t^{3d}=t^{3d}$ in $\mathbb F_3[[t]]$. For any integer $v>3a/2$, define $w_0=v$ and $w_{s+1}=3(w_s-a)$. By induction $w_s>3a/2$, so $w_{s+1}-w_s=2w_s-3a\ge1$ and $w_s-a\ge v-a>a/2$. The series
$$ U_v:=\sum_{s=0}^{\infty}(-1)^s t^{w_s-a}\in t^{v-a}R $$
converges $t$-adically and telescopes under $L_a$:
$$ L_a(U_v)=\sum_{s=0}^\infty(-1)^s\bigl(t^{3(w_s-a)}+t^{w_s}\bigr)=\sum_{s=0}^\infty(-1)^s\bigl(t^{w_{s+1}}+t^{w_s}\bigr)=t^v. $$
Since $v(U_v)\ge v-a\to\infty$, any $h=\sum_{v\ge C}h_vt^v\in t^CR$ equals $L_a(\sum_{v\ge C}h_v U_v)$. $\blacksquare$

Hence $\Phi_a(D,Z)=-t^{a+1}$ is soluble in $R$ if and only if it is soluble modulo $t^C$.

## 3. Why the next exponent is forced: the Forest / Orbit Theorem

Because $c^3=c$ for all $c\in\mathbb F_3$, $\Phi_a$ is $\mathbb F_3$-linear with column generators
$$ \Phi_a(t^j,0)=t^{3j}+t^{a+j}\quad(j\ge0),\qquad \Phi_a(0,-t^k)=t^{3k+1}+t^{a+1+k}\quad(k\ge0). $$
Every column connects at most two exponents. Below $C=\lceil 3a/2\rceil$:
- **Unique upward move.** A vertex $v<C$ satisfies $2v<3a$. From the cube side, $v=3j$ connects upward to $a+j>3j$, and $v=3k+1$ connects upward to $a+k+1>3k+1$. Because $0\not\equiv1\pmod3$, at most one cube-side move applies, sending $v\not\equiv2\pmod3$ to
  $$ f(v):=a+\left\lceil\frac{v}{3}\right\rceil > v. $$
  When $v\equiv2\pmod3$, no upward edge exists.
- **What happens when orders coincide.** From the linear side, $v=a+j$ connects to $3j$, and $v=a+1+k$ connects to $3k+1$. For $v<C$, $j=v-a<a/2$ and $k=v-a-1<a/2$, so both linear-side neighbors are *strictly smaller* than $v$. Coinciding linear orders across $D$ and $Z$ (at every $v\ge a+1$) only give $v$ two *downward* children ($3(v-a)$ and $3(v-a)-2$); they never create a second upward edge. Within $L_a(D)$, the cube and linear orders coincide at $3j=a+j\iff v=3a/2=C$ (even $a$): over $\mathbb F_3$ with $+t^aU$, the two terms add to $2t^{3a/2}=-t^{3a/2}\ne0$, giving a self-loop that terminates the orbit with an exact solution $D=-t^{a/2}$. (In contrast, when $1+\lambda=0$ — e.g. $U^3-t^aU$ or $p=2$ — the two coinciding terms cancel to $0$, turning $B_0$ into a dead root; see Section 6.)

Orienting every edge from smaller to larger exponent makes the incidence graph on $[0,C)$ a **directed forest** (out-degree $\le1$, hence zero cycles). Define the deterministic orbit starting at $v_0=a+1$: while $v_i<C$ and $v_i\not\equiv2\pmod3$, set $v_{i+1}=f(v_i)$.

**Theorem 3 (Exact orbit criterion, completeness, and sharp failing precision).** *The orbit $v_0<v_1<\dots$ terminates in finitely many steps:*
1. *If it reaches some $v_r\ge C$, the system has an explicit integral solution $(X,Z,W)\in R^3$.*
2. *If it stops at $v_k<C$ with $v_k\equiv2\pmod3$, no choice of coefficients in $(D,Z)\in R^2$ can solve $\Phi_a(D,Z)\equiv -t^{a+1}\pmod{t^{v_k+1}}$, while a solution exists modulo $t^n$ for all $n\le v_k$. Thus the first failing precision is exactly $n_{\mathrm{fail}}(a)=v_k+1$.*

*Proof.* For each $i$ before termination, write $g_i=\Phi_a(t^{v_i/3},0)$ if $3\mid v_i$ and $g_i=\Phi_a(0,-t^{(v_i-1)/3})$ if $v_i\equiv1\pmod3$, so $g_i=t^{v_i}+t^{v_{i+1}}$. The telescoping sum gives
$$ \sum_{i=0}^{r-1}(-1)^{i+1}g_i = -t^{a+1}+(-1)^r t^{v_r}\in\operatorname{Im}(\Phi_a). $$
In case (1), subtracting $(-1)^r L_a(U_{v_r})=(-1)^r t^{v_r}$ (Lemma 2) produces an exact integral solution $(D,Z)$ and hence $(X,Z,W)$ by Proposition 1.

In case (2), for any $n\le v_k$: if $n\le a+1$, take $D=Z=0$; if $a+1<n\le v_k$, choose the least $r\le k$ with $v_r\ge n$, so the telescoping sum above solves $\Phi_a(D,Z)\equiv -t^{a+1}\pmod{t^n}$.

To prove no $(D,Z)$ can evade the obstruction modulo $t^{v_k+1}$, define $\chi:\{0,\dots,v_k\}\to\mathbb F_3$ by downward recursion: set $\chi(v_k)=1$; for $v=v_k-1,\dots,0$, set $\chi(v)=-\chi(f(v))$ if $v\not\equiv2\pmod3$ and $f(v)\le v_k$ (valid since $v<v_k<C\implies f(v)>v$), and $\chi(v)=0$ otherwise. Define the $\mathbb F_3$-linear functional $\Lambda(\sum_{v=0}^{v_k} c_vt^v)=\sum_{v=0}^{v_k}\chi(v)c_v$.
- On $t^{3j}+t^{a+j}\bmod t^{v_k+1}$: if $3j\le v_k$, then $f(3j)=a+j>3j$; if $a+j\le v_k$ then $\chi(3j)+\chi(a+j)=0$, while if $a+j>v_k$ then $t^{a+j}\equiv0\pmod{t^{v_k+1}}$ and $\chi(3j)=0$. If $3j>v_k$, then also $a+j>v_k$ (otherwise $a+j\le v_k<3a/2\implies j<a/2\implies 3j<a+j\le v_k$, contradiction).
- On $t^{3k'+1}+t^{a+1+k'}\bmod t^{v_k+1}$: identically, if $3k'+1\le v_k$ then $f(3k'+1)=a+1+k'>3k'+1$ gives cancellation (when $\le v_k$) or $\chi(3k'+1)=0$ (when $>v_k$), while $3k'+1>v_k$ forces $a+1+k'>v_k$.

Thus $\Lambda$ vanishes identically on $\operatorname{Im}(\Phi_a)\bmod t^{v_k+1}$. Along the orbit $v_0<\dots<v_k$, $v_{i+1}=f(v_i)\le v_k$ gives $\chi(v_0)=(-1)^k\chi(v_k)=(-1)^k$, so $\Lambda(-t^{a+1})=(-1)^{k+1}\ne0$. $\blacksquare$

## 4. Exact ternary rule, 2-state automaton, and counting formula

Set $\Delta_i:=3a-2v_i$. Then $v_i<C\iff \Delta_i>0$, $\Delta_0=a-2\ge2$, and $\Delta_i\equiv v_i\pmod3$. The orbit becomes a pure arithmetic recurrence on $\Delta_i>0$:
$$ \Delta_{i+1}=\begin{cases} \Delta_i/3 & \text{if }\Delta_i\equiv0\pmod3,\\ (\Delta_i-4)/3 & \text{if }\Delta_i\equiv1\pmod3,\\ \text{FAIL} & \text{if }\Delta_i\equiv2\pmod3. \end{cases} $$

**Theorem 4 (Exact base-3 automaton and density).** *Write $\Delta=a-2=\sum_{j=0}^m c_j 3^j$ in base $3$ ($c_j\in\{0,1,2\}$, $c_m\ne0$, $m=\lfloor\log_3(a-2)\rfloor$), and define the alternating prefix sums from least to most significant digit:*
$$ \epsilon_{-1}=0,\qquad \epsilon_i=c_i-\epsilon_{i-1}=\sum_{j=0}^{i}(-1)^{i-j}c_j\qquad(0\le i\le m). $$
1. *The system is soluble over $R$ if and only if $\epsilon_i\in\{0,1\}$ for every $0\le i\le m$. Equivalently, reading $\Delta=a-2$ LSB-to-MSB, it is accepted by the 2-state DFA with states $\epsilon\in\{0,1\}$, start state $0$, and transitions:*
   - *from state $0$: `0` $\to0$, `1` $\to1$, `2` $\to\text{reject}$;*
   - *from state $1$: `0` $\to\text{reject}$, `1` $\to0$, `2` $\to1$.*
2. *If $i\in\{0,\dots,m\}$ is the first index with $\epsilon_i\notin\{0,1\}$, then $\Delta_i=\lfloor(a-2)/3^i\rfloor-\epsilon_{i-1}$ and the exact first failing precision is*
   $$ n_{\mathrm{fail}}(a)=\frac{3a-\lfloor(a-2)/3^i\rfloor+\epsilon_{i-1}}{2}+1. $$
3. *Directly in the standard (MSB-to-LSB) base-3 expansion of $a\ge4$, $a$ is soluble if and only if it matches the regular expression*
   $$\texttt{\^(10+|(2*10*)?(12*10*)*20*)\$}$$
   *(equivalently, LSB-to-MSB by a 3-state DFA).*
4. *For every $k\ge1$, exactly $3\cdot 2^{k-1}$ soluble values of $a$ have $a-2\in[3^k,3^{k+1})$. Hence*
   $$ \#\{a\in[4,3^K+2): a\text{ soluble}\} = 3(2^{K-1}-1) = \Theta\!\left((3^K)^{\log_3 2}\right). $$
5. *The orbit takes $m$ steps if $a$ is soluble and even, $m+1$ steps if $a$ is soluble and odd, and $i\le m$ steps if $a$ fails at index $i$ — always at most $\lfloor\log_3(a-2)\rfloor+1$ steps.*

*Proof.* Put $q_i=\lfloor\Delta/3^i\rfloor=3q_{i+1}+c_i$. We show by induction that as long as $\epsilon_0,\dots,\epsilon_{i-1}\in\{0,1\}$, $\Delta_i=q_i-\epsilon_{i-1}=3q_{i+1}+\epsilon_i$. For $i=0$, $\Delta_0=q_0-0=3q_1+c_0$. For $i<m$, $q_i\ge3^{m-i}\ge3$, so $\Delta_i\ge2>0$: if $\epsilon_i=0$ then $\Delta_{i+1}=\Delta_i/3=q_{i+1}$; if $\epsilon_i=1$ then $\Delta_{i+1}=(3q_{i+1}-3)/3=q_{i+1}-1$; if $\epsilon_i\in\{-1,2\}$ then $\Delta_i\equiv2\pmod3$ and the orbit fails at step $i$ with $n_{\mathrm{fail}}=(3a-\Delta_i)/2+1$. At $i=m$, $q_{m+1}=0$ and $\Delta_m=c_m-\epsilon_{m-1}=\epsilon_m\in\{0,1,2\}$ (since $c_m\ge1,\epsilon_{m-1}\le1$): $\epsilon_m=0$ gives $\Delta_m=0\le0$ (soluble in $m$ steps, $a$ even); $\epsilon_m=1$ gives $\Delta_m=1$ and $\Delta_{m+1}=-1\le0$ (soluble in $m+1$ steps, $a$ odd); $\epsilon_m=2$ fails at step $m$ ($n_{\mathrm{fail}}=C$). This proves (1), (2), and (5).

For (3), write $a=3^r(3q+d_r)$ with $r=v_3(a)$ and $d_r\in\{1,2\}$. If $q=0$ and $d_r=1$ ($a=3^r$, matching `10+`), then $a-2=1+2\sum_{j=1}^{r-1}3^j$ has $\epsilon_j=1$ for all $j<r$ (soluble). If $q\ge1$ and $d_r=1$, then $a-2$ has digits $(1,2,\dots,2,0,\dots)$ with $0$ at position $r$, giving $\epsilon_{r-1}=1,\epsilon_r=-1$ (insoluble). If $d_r=2$, subtracting $2$ leaves $\epsilon_r=0$ and leaves all higher digits $d_{r+1},\dots,d_m$ unchanged, so $a$ is soluble iff $d_{r+1},\dots,d_m$ is accepted from state $0$ of the 2-state DFA, whose reversal (MSB-to-LSB) is `(2*10*)?(12*10*)*20*`.

For (4), let $A_m,B_m$ be the counts of length-$m$ surviving strings in states $0$ and $1$. Starting from $(A_0,B_0)=(1,0)$, we have $A_m=B_m=2^{m-1}$ for $m\ge1$. At the nonzero top digit $c_m$, state $0$ allows only $c_m=1$ while state $1$ allows $c_m\in\{1,2\}$, giving $A_m+2B_m=3\cdot 2^{m-1}$ soluble values in $[3^m,3^{m+1})$. Summing $m=1,\dots,K-1$ gives $3(2^{K-1}-1)$. $\blacksquare$

## 5. Algorithm steps vs. unconditional lower bounds

Theorem 4 gives an **upper bound**: our deterministic rule decides $a$ in at most $\lfloor\log_3(a-2)\rfloor+1$ steps and $O(1)$ memory. We now prove matching **lower bounds** on what *any* correct rule must inspect.

**Theorem 5 (Unconditional lower bounds).**
1. *(No fixed modulus / not eventually periodic.)* For every integer $M\ge1$, write $M=3^r u$ with $\gcd(3,u)=1$ and $d=\varphi(u)$ ($d=1$ if $u=1$). The integers
   $$ a_+ = 3^{r+d}+2,\qquad a_- = 2\cdot 3^{r+2d}-3^{r+d}+2 $$
   satisfy $a_+,a_-\ge5$ and $a_-\equiv a_+\pmod M$, yet $a_+$ is soluble and $a_-$ is insoluble. Moreover, the soluble set has asymptotic density $0$ while being infinite, so no eventually periodic set agrees with it on any cofinite subset.
2. *(Full ternary digit sensitivity.)* For every $m\ge1$, let $a=3^m+2$ (base-3 digits $d_m=1,d_{m-1}=\dots=d_1=0,d_0=2$). Then $a$ is soluble, and modifying any single base-3 digit of $a$ ($d_0:2\to1$, $d_j:0\to2$ for $1\le j<m$, or $d_m:1\to2$) yields an insoluble integer. Hence **every** deterministic decision tree querying base-3 digits of $a$ in any adaptive order must inspect at least $\lfloor\log_3 a\rfloor+1$ digits in the worst case. Similarly, for every $K\ge1$, $3^{2K+2}+2$ (soluble) and $3^{2K+2}+2\cdot 3^{K+1}+2$ (insoluble) agree on both their bottom $K+1$ and top $K+1$ base-3 digits.
3. *(Non-Presburger and Cobham non-automaticity.)* Because the soluble set is $3$-automatic and not eventually periodic, it is not definable in Presburger arithmetic $(\mathbb N,+)$, and by Cobham's theorem (1969) it is not $b$-automatic for any base $b\ge2$ that is not a power of $3$ (in particular, not $2$-automatic in binary).

*Proof.* (1) $a_--a_+=2\cdot 3^{r+d}(3^d-1)$ is divisible by $3^r$ and by $u$ (Euler's theorem), hence by $M$. Now $\Delta_+=3^{r+d}$ has base-3 digits $0,\dots,0,1$, so $\epsilon=(0,\dots,0,1)$ (soluble); $\Delta_-=3^{r+2d}+2\sum_{j=r+d}^{r+2d-1}3^j$ has first nonzero digit $c_{r+d}=2$, giving $\epsilon_{r+d}=2$ (insoluble). (2) Flipping $d_0$ gives $3^m+1\equiv1\pmod3$ (insoluble); flipping $d_j$ ($1\le j<m$) gives $\Delta'=3^m+2\cdot 3^j$ with $\epsilon_j=2$ (insoluble); flipping $d_m$ gives $\Delta'=2\cdot 3^m$ with $\epsilon_m=2$ (insoluble). If a decision tree omits any digit $d_j$ on input $3^m+2$, the adversary flips $d_j$ to produce an insoluble input on the same leaf. (3) Standard consequences of Theorem 4(1),(4) and Cobham's theorem. $\blacksquare$

## 6. Largest natural family covered by the same argument, and sharp boundaries

The forest proof depends on two exact structural conditions: each column of the eliminated map has at most two nonzero entries (constant coupling multipliers in $\mathbb F_p^\times$), and below the minimum conductor $C$ every vertex has out-degree at most $1$ (pairwise distinct shifts modulo $p$).

**Theorem 6 (General Coupled-Affine Forest Theorem).** *Let $p$ be any prime, $R=\mathbb F_p[[t]]$, and consider*
$$ \Phi(Z_0,\dots,Z_{m-1}) = \sum_{\ell=0}^{m-1} \beta_\ell t^{s_\ell}\bigl(Z_\ell^p + \lambda_\ell t^{a_\ell} Z_\ell\bigr) = F(t), $$
*with $\beta_\ell,\lambda_\ell\in\mathbb F_p^\times$, $a_\ell\ge1$, $s_\ell\ge0$ **pairwise distinct modulo $p$** (so $m\le p$), and $F(t)=\sum_{v\ge0}\gamma_v t^v\in R$. Set $B_\ell=\frac{pa_\ell}{p-1}+s_\ell$, let $C_\ell=B_\ell$ if $(p-1)\mid a_\ell$ and $1+\lambda_\ell\not\equiv0\pmod p$ and $C_\ell=\lfloor B_\ell\rfloor+1$ otherwise, and set $C=\min_\ell C_\ell$.*
1. *$t^C R\subseteq \operatorname{Im}(\Phi)$.*
2. *Every vertex $v<C$ has at most one upward neighbor ($f_\ell(v)=a_\ell+s_\ell+(v-s_\ell)/p>v$, existing iff $v\equiv s_\ell\pmod p$, $v\ge s_\ell$, and $v<B_\ell$). Hence the incidence graph on $[0,C)$ is a directed forest.*
3. *Pushing each $v<C$ along its unique upward path while multiplying by $-\lambda_\ell$ at each step lands either in $[C,\infty)$ or at a unique dead root $r(v)<C$ with weight $w(v)\in\mathbb F_p^\times$. Then $F\in\operatorname{Im}(\Phi)$ if and only if $\Lambda_r(F):=\sum_{v<C,\,r(v)=r}w(v)\gamma_v\equiv0\pmod p$ for every dead root $r<C$, and the first failing precision is $\min\{r<C:\Lambda_r(F)\ne0\}+1$.*

*Exact two-row coupled realization.* Consider **any** two-row coupled affine system over $\mathbb F_p[[t]]$,
$$ L_{a_1,\lambda_1}(Z)=\alpha_1 t^{r_1}X+h_1(t),\qquad L_{a_2,\lambda_2}(W)=\alpha_2 t^{r_2}X+h_2(t), $$
with $\alpha_i,\lambda_i\in\mathbb F_p^\times$, $1\le r_1<r_2$, $p\nmid(r_2-r_1)$, $a_1\ge\max(r_1,(p-1)\lceil r_1/p\rceil+1)$, $a_2\ge1$, and arbitrary $h_1,h_2\in R$. Row 1 is soluble modulo $t^{r_1}$ iff $h_1\bmod t^{r_1}\in\mathbb F_p[t^p]/(t^{r_1})$; setting $Z_0=\sum_{pj<r_1}([t^{pj}]h_1)t^j$ and $k_0=\lceil r_1/p\rceil$, integrality of $X$ holds iff $Z=Z_0+t^{k_0}\hat Z$ ($\hat Z\in R$ free). Eliminating $X$ yields
$$ L_{a_2,\lambda_2}(W)-\mu t^{r_2-r_1+pk_0}L_{a_1-(p-1)k_0,\lambda_1}(\hat Z)=h_2-\mu t^{r_2-r_1}\bigl(h_1-L_{a_1,\lambda_1}(Z_0)\bigr), $$
where $\mu=\alpha_2\alpha_1^{-1}$, which satisfies Theorem 6 verbatim (shifts $0$ and $r_2-r_1+pk_0$ are distinct mod $p$). The same applies to any rank-$(m-1)$ system of $m\le p$ additive equations coupled by $m-1$ shared linear parameters whose eliminated shifts are distinct mod $p$.

**Theorem 7 (Equal-drift $p$-automatic family across primes).** *For $L_{a,\lambda}(U)=U^p+\lambda t^aU$ and $L_{a,\lambda}(D)-tL_{a,\lambda}(Z)=-t^{a+1}$ over $\mathbb F_p[[t]]$ ($a\ge p$):*
- *At $p=2$ ($\lambda=1$): **insoluble for every $a\ge2$**, with exact first failing precision $2a+1$ (since $1+1=0$ makes $B_0=2a$ a dead root absorbing every orbit from below).*
- *At odd $p\ge3$ with $\lambda=+1$: putting $\Delta_0=a-(p-1)$, the orbit is $\Delta\mapsto\Delta/p$ ($\Delta\equiv0\pmod p$), $\Delta\mapsto(\Delta-(p-1)^2)/p$ ($\Delta\equiv1\pmod p$), accept if $\Delta\le0$, fail otherwise. The soluble set is $p$-automatic (borrow state in $\{0,\dots,p-1\}$), is a disjoint union of $p-1$ complete binary trees, has exact count $p\cdot 2^{k-1}$ on $\Delta\in[p^k,p^{k+1})$ ($k\ge1$) and $p\cdot 2^{K-1}-(p-1)$ on $[1,p^K)$ (density $0$, box dimension $\log_p 2$), has full base-$p$ sensitivity $\lfloor\log_p a\rfloor+1$ at $a=p^m+p-1$, and admits no fixed modulus.*
- *At odd $p\ge3$ with $\lambda=-1$: identical on $(p-1)\nmid a$, and **always insoluble** on $(p-1)\mid a$ (since any surviving orbit lands on $B_0$, which is a dead root when $1+\lambda=0$).*
- *With $2\le m\le p-1$ pairwise distinct shifts $s_0=0,s_1,\dots,s_{m-1}\bmod p$: still $p$-automatic (borrow state in $\{0,\dots,(p-1)\max s_\ell\}$) with density $0$ and box dimension $\log_p m$.*

### Sharpness boundaries (verified computationally)

Each hypothesis of Theorem 6 is sharp:
1. **Congruent shifts ($p\mid(r_2-r_1)$):** Taking $p=3$, $s_0=0,s_1=3$, cancelling $t^{3j}$ between rows yields the pure shift-difference $t^{a+j+2}-t^{a+j}$, bridging every $v\ge a+1$ upward to $C$. All $a\ge4$ become soluble.
2. **Non-constant unit multiplier ($\mu(t)\in R^\times\setminus\mathbb F_p^\times$):** Taking $p=3$ and $L_a(D)-t(1+t^2)L_a(Z)=-t^{a+1}$ turns the forest into a branching DAG. At $a=12$ (insoluble for $\mu=1$ at dead root $17$), two branches collide and cancel the obstruction:
   $$ L_{12}(t^5) + t(1+t^2)L_{12}(-t^4) = (t^{15}+t^{17}) - (t^{13}+t^{15}+t^{17}+t^{19}) = -t^{13}-t^{19}, $$
   where $19\ge C=18$, flipping $a=12$ from insoluble to **soluble**. Conversely, at $a=33$, the extra branch flips $a=33$ from soluble to **insoluble**.
3. **Integrality constraint at $r_1\ge2$:** For $p=3,a_1=a_2=5,r_1=4,r_2=5,h_1=0,h_2=t^4$, the naive eliminated equation $L_5(W)-tL_5(Z)=t^4$ is **soluble** (via $Z=-t$, sending $t^4\to t^6\to t^7\to t^8=C$), whereas the coupled system $L_5(Z)=t^4X,L_5(W)=t^5X+t^4$ is **insoluble** (fails at $n=5$) because $L_5(Z)\equiv0\pmod{t^4}$ forces $Z\in t^2R$ ($k_0=2,s_1=7>4$).
4. **Non-prime residue field ($\mathbb F_q[[t]]$, $q>p$):** Over $\mathbb F_9[[t]]$ at $a=6$, $-1=i^2$ makes $c\mapsto c^3+c$ non-surjective with image $\mathbb F_3\subsetneq\mathbb F_9$. Thus $L_6(D)-tL_6(Z)=\gamma t^7$ is soluble for $\gamma=1\in\mathbb F_3$ but **insoluble** for $\gamma=i\in\mathbb F_9\setminus\mathbb F_3$.

## 7. Summary: proved results vs. observed patterns

| Item | Status | Statement / Evidence |
|:---|:---|:---|
| Seed elimination equivalence ($\star_n\iff\dagger_n$) & conductor $C=\lceil 3a/2\rceil$ | **Proved** | Proposition 1, Lemma 2; checked against brute-force ($a\le7$) and uneliminated linear oracle ($a\le30$). |
| Exact orbit criterion, completeness (dual $\Lambda$), & $n_{\mathrm{fail}}=v_k+1$ | **Proved** | Theorem 3; reproduces $a=8,12,17,20,21\mapsto 12,18,24,30,30$ and matches oracle on $a=4,\dots,200$. |
| 2-state DFA on $a-2$, base-3 regex on $a$, exact count $3(2^{K-1}-1)$ | **Proved** | Theorem 4; checked up to $a=200$ (oracle) and $k=8$ ($a<3^9+2$). |
| No fixed modulus, full sensitivity $\lfloor\log_3 a\rfloor+1$, non-Presburger / Cobham | **Proved** | Theorem 5; explicit congruence witnesses checked for $M=1,\dots,60$ and sensitivity for $m=1,\dots,10$. |
| General Forest Theorem (arbitrary $p$, distinct shifts mod $p$, unequal drifts, exact $r_1\ge1$ two-row reduction) | **Proved** | Theorem 6; verified on 60 randomized systems over $p\in\{3,5,7\}$. |
| Equal-drift $p$-automaticity ($p=2$ always insoluble; odd $p$ count $p\cdot 2^{k-1}$; $\lambda=-1$ kills $(p-1)\mid a$) | **Proved** | Theorem 7; verified for $p=2,3,5,7$. |
| Sharp boundary counterexamples (congruent shifts, $\mu=1+t^2$, $r_1=4$, $\mathbb F_9$) | **Proved & verified** | Explicit algebraic witnesses + exact sparse linear checks in script. |
| Exact count $98\cdot 3^{k-3}$ for $p=5,m=3,s=(0,1,2)$ on $\Delta\in[5^k,5^{k+1})$ ($k\ge3$) | **Observed** | Computed for $k=1,\dots,5$ ($10,32,98,294,882$); follows from finite-automaton transfer matrix (not written out here). |
| Branching-DAG regime ($\mu(t)\in R^\times\setminus\mathbb F_p^\times$) | **Resolved for $t+t^3$, $t+t^2$, $[t^1]\mu\ne0$, $1\pm t^4$** | In [CARTIER_COORDINATE_REDUCTION.md](CARTIER_COORDINATE_REDUCTION.md): $D=Y+tZ$ resolves $t+t^3$ to $L_a(Y)-tL_{a+2}(Z)$ (explaining $a=12,33$); Cartier cross-product diagonalizes all $\mu\in\mathbb F_3[[t]]^\times$, proving $t+t^2$ (and every $[t^1]\mu\ne0$) is soluble iff $a=3^r+2$. General $\mu_1=0$ units with non-constant $\tilde\mu_0$ remain open. |
| Multi-row rank-1 coupling ($\ge3$ rows sharing one $X$) & independently varying $(a_1,a_2)$ | **Open** | Single-row Forest Theorem covers fixed $a_1,a_2$ in $O(\log\max a_i)$ steps, but 2-variable automaticity and simultaneous multi-forest coupling remain open. |

## 8. Significance for choosing a simplifying move and transfer

For the broader transfer and decidability problem, this experiment draws a sharp three-way distinction:

1. **Enumeration up to the conductor vs. structural rules.** In `SINGULAR_BRANCH_CENSUS.md`, deciding coupled rows by intersecting acceptable $X$-prefixes required precision up to the conductor $C=\lceil 3a/2\rceil$, which grows linearly in $a$ — i.e., *exponentially* in the description length $\log a$ of the coefficient valuation. Here, eliminating the shared parameter $X$ (together with the exact integrality shift $Z=Z_0+t^{k_0}\hat Z$) compresses the $C\times 2C$ system into a single deterministic orbit of at most $\lfloor\log_3(a-2)\rfloor+1$ steps, and in the equal-drift family into a 2-state transducer reading $a$ directly.
2. **Bounded congruences / Presburger arithmetic are strictly too weak.** Even for the simplest linear coupling ($tX-t^2$ and $t^2X$) with a single valuation parameter $a$, joint solubility is *not* governed by any fixed modulus on $a$ and is not definable in Presburger arithmetic $(\mathbb N,+)$. The Frobenius term $U^p$ interacts with the shift $t^a U$ across *every* base-$p$ scale of $a$, producing a $p$-automatic ($p$-Büchi) predicate of density zero. Any transfer or quantifier-elimination strategy that only tracks bounded congruences on coefficient valuations cannot separate $a_+=3^{r+d}+2$ from $a_-=2\cdot 3^{r+2d}-3^{r+d}+2$.
3. **Why the right simplifying move depends on the residue-class geometry.** Choosing a simplifying move when equations share $X$ is not a local digit choice: you first eliminate $X$ (recording its integrality constraint $Z\equiv Z_0\pmod{t^{\lceil r_1/p\rceil}}$), then check whether the resulting shifts $s_\ell\bmod p$ collide and whether the coupling ratios lie in $\mathbb F_p^\times$. Distinct shifts with constant multipliers give a cycle-free forest with an exact $O(\log C)$ deterministic reduction; congruent shifts collapse by shift-difference bridges; non-constant unit multipliers introduce multi-branch cancellations ($a=12$ for $\mu=1+t^2$) that a single-path lowest-order greedy rule cannot see.

## Reproduction

Run from the repository root with standard Python 3 (no external packages required):

```sh
python3 lab/coupled_additive_valuation.py
```
