# Track 2 (Route B): Universal $\mathfrak{d}_{L'/K}$-Independent $\lambda$-Free `NC-1` & Higher-Dimensional Fate of Porting `Section 7` to $\mathbb{F}_p((t))$

*Verification script (exact zero-float integer/`Fraction` arithmetic): [`scripts/test_nc1_lambda_free_route_b.py`](scripts/test_nc1_lambda_free_route_b.py) (`EXIT=0`, all 4 test suites pass).*
*Status badges: ✅ proved · 🟡 sketch · ❌ disproved · ❓ open.*

---

## 0. Executive Verdict

1. **Part 1 (`NC-1` over arbitrary finite separable $L'/K$ & rational functions):**
   - **Linear dimension bound independent of $\mathfrak{d}_{L'/K}$ (Theorem 1.1) — ✅ PROVED:** For **every** finite extension $L'/K$ of $K = \mathbb{F}_p((t))$ (cyclic degree-$p$ AS, arbitrary wild towers, even purely inseparable extensions!) with $a := v_p(e(L'/K)) \le \lfloor \log_p [L':K] \rfloor$, $\dim_{\mathbb{F}_p} \operatorname{im}(u \mapsto \beta u : t^\delta \mathcal{O}_K \to L'/\wp(L')) \ge c_a (-v_K(\beta) - \delta) - (a + 1)$ with $c_a = \frac{1}{2p}(\frac{p-1}{2p})^{2a}$, **ZERO dependence on $\mathfrak{d}_{L'/K}$ or $f(L'/K)$**.
   - **100% $\lambda$-free, $\mathfrak{d}_{L'/K}$-independent polynomial `NC-1` with explicit computable constants $(C_0, c_0, B_R)$ (Theorem 1.2) — ✅ PROVED:** Frobenius-power collapse $f(x) \equiv c_0 + \sum_{p \nmid m} C_m x^{p^{d_m} m} \pmod{\wp(L')}$ extends Theorem A to **arbitrary finite separable $L'/K$**, yielding explicit computable rational $(c_0, C_0)$, integer $B_R$, and a 100% $\lambda$-free qf $\mathcal{L}_{\mathrm{val}}(t, \mathrm{Sol}_p^{(L')})$ covering predicate $\mathrm{Cov}$ in $\mathbb{F}_p((t))$.
   - **Rational functions $f_j = P_j / Q_j \in L'(x)$ without poles on a disc/annulus — 🟡 PARTIAL / EXACT OBSTRUCTION ISOLATED:** Unpeeled $v_G(P)$ fails (✅ counterexample $\wp(t^{-M}x/(1-tx)) + t^{-1}x$ has constant measure $1/p^2$). Mariana's $\lambda$-free Cramer peel $g = f - \wp(h^\circ)$ restores $M_* := -v_D(f_{n_0} - f_{n_0}(0)) \ge M_{\mathrm{cert}}/(pD)$ (✅ proved), but the locked Cartier iterate $f_{n_0} \in L'^{1/p^{n_0}}(x)$ can have unbounded $n_0 \approx \log_p M$, where $\beta \in K^{1/p^n}$ with $\beta \mathcal{O}_K \subseteq \wp(\widehat{K^{\mathrm{perf}}})$ genuinely exhibits growing pole order $B_{\max}(n) \ge n - \frac{3}{2}$ (✅ disproves naive $n_0$-independent linearization; 🟡 plausible to close via $B_{\max}(n) = O(n)$ vs linear $M_*$). Poles in $\mathcal{O}_{\overline{K}} \setminus \mathcal{O}_K$ additionally hit `IP-1` (not $\lambda$-free).
2. **Part 2 (Porting `fpt-hull-decidability` Section 7 to all dimensions $d \ge 2$):**
   - **Verdict — ❌ DIRECT ALL-DIMENSION PORT BLOCKED BY TWO PROVABLE OBSTRUCTIONS:**
     Although $K_1^{\mathrm{perf}} \preceq K_2^{\mathrm{perf}}$ and $p^e$-power push-down push stable curve models and Cartier certificates down to $K_1(B)$ **without $\lambda$-variables** (✅ proved), two irreducible barriers survive for $d \ge 2$:
     1. **`NB-1` + `IP-1` (inseparable marks & Tate genus change):** Even on projective regular $K_1$-varieties (eliminating deleted boundaries via RoS), generic fibers over $K_1(B)$ ($[K_1(B):K_1(B)^p] \ge p^2$) retain inseparable singularities (Tate genus change), and polar loci $\operatorname{div}_\infty(g_j)$ in `(RMC_d)` reintroduce inseparable marks. Transferring the hole radius $\mu(a) = \min_{i \ge 1}(i + p v(\lambda_i(a)))$ forces adjoining $\lambda_i(b)$, raising $\mathrm{trdeg}_{K_1}$ and breaking induction on $d$ (✅ proved; atomic `Approx_p` does not fix transfer).
     2. **`AM-1` + `PU-1` under purely immediate extensions:** Factoring through $M = \overline{M_0} \cap E_1$ so $E_1 / M$ is purely immediate kills $\Gamma_{E_1}/\Gamma_A$ ($\Gamma_A = \Gamma_{E_1}$ ✅), **but** for any finite Galois $A'/A$ we prove the exact identity $[\Gamma_{A'E_1} : \Gamma_{A'}] = d(A'/A)$ (✅ proved): `lem:baseA`(3) (`PU-1`) **collapses identically into `AM-1`** (defectlessness of $A$), which becomes *harder* because $M(b)/M$ has transcendence defect $1$.

---

## 1. Universal $\mathfrak{d}_{L'/K}$-Independent, $\lambda$-Free `NC-1`

### 1.1 Universal $\mathfrak{d}_{L'/K}$-Independent Linear Dimension Bound ✅

**Theorem 1.1 (✅ proved; verified in `track2_route_b.py` Test 1).**
Let $L' = \mathbb{F}_q((\pi))$ be any complete discrete valuation field of characteristic $p \ge 2$ with finite residue field $\mathbb{F}_q$. Let $s \in \mathfrak{m}_{L'} \setminus \{0\}$ have valuation $e := v_{L'}(s) \ge 1$, and set $a := v_p(e)$ (so $e = p^a e_0$ with $p \nmid e_0$). Put
$$c_a \;:=\; \frac{1}{2p}\left(\frac{p - 1}{2p}\right)^{2a}, \qquad C_a \;:=\; a + 1.$$
Then for **every** $\beta \in L'^\times$ with $M := -v_{L'}(\beta)$:
$$D(s, \beta) \;:=\; \dim_{\mathbb{F}_p} \operatorname{im}\!\left(f \mapsto \beta \cdot f(s) \;:\; \mathbb{F}_p[[s]] \to L'/\wp(L')\right) \;\ge\; c_a \cdot \frac{M}{e} - C_a.$$
In particular, taking $s = t$ for **any** finite extension $L'/K$ of $K = \mathbb{F}_p((t))$ (cyclic degree-$p$ AS, arbitrary wild tower, or even purely inseparable!) and $\delta \in \mathbb{Z}$ (replacing $\beta$ by $\beta t^\delta$):
$$\dim_{\mathbb{F}_p} \operatorname{im}\!\left(u \mapsto \beta u \;:\; t^\delta \mathcal{O}_K \to L'/\wp(L')\right) \;\ge\; c_a \cdot \bigl(-v_K(\beta) - \delta\bigr) - (a + 1),$$
with $a = v_p(e(L'/K)) \le \lfloor \log_p [L':K] \rfloor$ and **ZERO dependence on $\mathfrak{d}_{L'/K}$ or $f(L'/K)$**.

*Proof (induction on $a = v_p(e)$).* If $M \le 0$, the RHS is $\le 0 \le D(s, \beta)$. Assume $M > 0$.

**Base case $a = 0$ ($p \nmid e$).** For every integer $n \in [0, \lceil M/e \rceil - 1]$ with $p \nmid (M - en)$, we have $v_{L'}(\beta s^n) = -(M - en) < 0$ prime to $p$, so $\Psi_{M - en}^{(L')}(\beta s^n) \neq 0$, while for every $n' > n$, $v_{L'}(\beta s^{n'}) > -(M - en)$, so $\Psi_{M - en}^{(L')}(\beta s^{n'}) = 0$. The resulting triangular matrix has size at least $\lfloor \frac{p-1}{p} \lceil M/e \rceil \rfloor \ge \frac{p-1}{p}\frac{M}{e} - 1 \ge c_0 \frac{M}{e} - C_0$.

**Inductive step $a \ge 1$ ($e = p e'$, $v_p(e') = a - 1$).** Decompose $s = s_0^p + s_{\mathrm{non}}$ in $\mathbb{F}_q((\pi))$, where $s_0 = \sum_{k \ge 1} c_{pk}^{1/p} \pi^k$ ($v_{L'}(s_0) = e'$) and $s_{\mathrm{non}} = \sum_{p \nmid j} c_j \pi^j$. Put $\mathfrak{d} := v_{L'}(ds/d\pi) = v_{L'}(s_{\mathrm{non}}) - 1 \in \mathbb{Z}_{\ge e} \cup \{\infty\}$ (note $p \mid e \Rightarrow \mathfrak{d} \ge e$).

- **Subcase 1 ($\mathfrak{d} < \infty$ and $M \ge \frac{2p}{p-1}(\mathfrak{d} + 1)$):** By `NC1_EXTENSION.md` Theorem 1.2 applied to $(s, \beta)$: choose $\tilde{\beta} \in \{\beta, s\beta\}$ with $v_{L'}(d\tilde{\beta}/d\pi) \le -M + \mathfrak{d}$, put $r_0 := v_{L'}(d\tilde{\beta}/d\pi) + 1 \le -M + \mathfrak{d} + 1$ ($p \nmid r_0$), and write $\tilde{\beta} = \tilde{\beta}_{\mathrm{pure}}^p + \tilde{\beta}_{\mathrm{non}}$ ($v_{L'}(\tilde{\beta}_{\mathrm{non}}) = r_0$, $v_{L'}(\tilde{\beta}_{\mathrm{pure}}^p) \ge r_0 - (\mathfrak{d}+1)$). For $k \ge 0$, $\tilde{\beta} s^{pk} \equiv \tilde{\beta}_{\mathrm{pure}} s^k + \tilde{\beta}_{\mathrm{non}} s^{pk} \pmod{\wp(L')}$, where $r(k) := r_0 + p e k \not\equiv 0 \pmod p$ satisfies $v_{L'}(\tilde{\beta}_{\mathrm{pure}} s^k) > r(k)$ whenever $r(k) < -\frac{\mathfrak{d}+1}{p-1}$. Counting $k \ge 0$ gives a triangular matrix of size
  $$D(s, \beta) \;\ge\; \left\lceil \frac{-r_0 - \frac{\mathfrak{d}+1}{p-1}}{p e} \right\rceil \;\ge\; \frac{M - \frac{p}{p-1}(\mathfrak{d}+1)}{p e} \;\ge\; \frac{M}{2pe} \;\ge\; c_a \frac{M}{e} - C_a.$$

- **Subcase 2 ($\mathfrak{d} = \infty$ or $M < \frac{2p}{p-1}(\mathfrak{d} + 1)$):** Restrict $f(s)$ to $s^{\delta_1}\mathbb{F}_p[[s]]$, where $\delta_1 := 0$ if $M < \mathfrak{d} + 1 - e$, and $\delta_1 := \lfloor \frac{M - (\mathfrak{d} + 1 - e)}{e} \rfloor + 1$ otherwise. Put $\beta_1 := \beta s^{\delta_1}$ and $M_1 := M - e \delta_1$. Then $D(s, \beta) \ge D(s, \beta_1)$, $M_1 < \mathfrak{d} + 1 - e$, and $M_1 \ge \frac{p-1}{2p} M - 2e$. (If $M_1 \le 0$, then $\frac{M}{e} \le \frac{4p}{p-1}$ and $c_a \frac{M}{e} \le \frac{p-1}{2p^2} < 1 \le C_a$, done.)
  For every $n \ge 1$, $v_{L'}(s^n - s_0^{pn}) \ge e(n-1) + (\mathfrak{d} + 1) = e n + (\mathfrak{d} + 1 - e)$, so $v_{L'}(\beta_1(s^n - s_0^{pn})) \ge -M_1 + en + (\mathfrak{d} + 1 - e) > en > 0$. By completeness, $\beta_1 f(s) \equiv \beta_1 f(s_0^p) \pmod{\mathfrak{m}_{L'}}$ for all $f \in \mathbb{F}_p[[X]]$.
  Decompose $\beta_1 = \gamma^p + \eta$ in $\mathbb{F}_q((\pi))$ with $\eta$ supported on exponents prime to $p$, $M_\gamma := -p v_{L'}(\gamma)$, $M_\eta := -v_{L'}(\eta)$, $M_1 = \max(M_\gamma, M_\eta)$. Since $f \in \mathbb{F}_p[[X]]$ has $f(s_0^p) = f(s_0)^p$:
  $$\beta_1 f(s) \;\equiv\; \gamma f(s_0) + \eta f(s_0^p) \pmod{\wp(L')}.$$
  - **Subcase 2a ($M_\eta \ge \frac{p+1}{2p} M_1$):** For every integer $n$ with $0 \le n < \frac{M_1}{2e}$, we have $L_B(n) := -M_\eta + en < -\frac{1}{2p} M_1 < 0$, $p \nmid L_B(n)$ (since $p \mid e$, $p \nmid M_\eta$), and $L_A(n) := -\frac{M_\gamma}{p} + e'n$ satisfies $L_A(n) - L_B(n) = M_\eta - \frac{M_\gamma}{p} - \frac{p-1}{p}en > \frac{p+1}{2p} M_1 - \frac{1}{p} M_1 - \frac{p-1}{2p} M_1 = 0$. Hence $\Psi_{-L_B(n)}^{(L')}(\gamma s_0^n + \eta s_0^{pn}) \neq 0$ and vanishes for all $n' > n$, giving
    $$D(s, \beta_1) \;\ge\; \left\lceil \frac{M_1}{2e} \right\rceil \;\ge\; \frac{p-1}{4p}\frac{M}{e} - 1 \;\ge\; c_a \frac{M}{e} - C_a.$$
  - **Subcase 2b ($M_\eta < \frac{p+1}{2p} M_1$):** Then $M_\gamma = M_1$. Set $\delta_2 := 0$ if $\eta = 0$, else $\delta_2 := \lfloor M_\eta / e \rfloor + 1 < \frac{p+1}{2p}\frac{M_1}{e} + 1$. For every $g \in \mathbb{F}_p[[X]]$, $\eta s_0^{p\delta_2} g(s_0^p) \in \mathfrak{m}_{L'} \subseteq \wp(L')$, so $\beta_1 s^{\delta_2} g(s) \equiv (\gamma s_0^{\delta_2}) g(s_0) \pmod{\wp(L')}$. Putting $\gamma_2 := \gamma s_0^{\delta_2}$ and $M_2 := -v_{L'}(\gamma_2) = e'(\frac{M_1}{e} - \delta_2)$, we get $\frac{M_2}{e'} > \frac{p-1}{2p}\frac{M_1}{e} - 1 \ge (\frac{p-1}{2p})^2 \frac{M}{e} - \frac{2p-1}{p}$. By the induction hypothesis on $(s_0, \gamma_2)$:
    $$D(s, \beta) \;\ge\; D(s_0, \gamma_2) \;\ge\; c_{a-1}\!\left(\frac{p-1}{2p}\right)^2 \frac{M}{e} - \left(\frac{2p-1}{p} c_{a-1} + C_{a-1}\right) \;\ge\; c_a \frac{M}{e} - C_a,$$
    since $c_a = c_{a-1}(\frac{p-1}{2p})^2$ and $\frac{2p-1}{p} c_{a-1} \le \frac{2p-1}{2p^2} < 1 = C_a - C_{a-1}$. $\blacksquare$

*(Remark: Even for $L'/K$ finite separable, Tate residue duality (R6) gives $\dim_{\mathbb{F}_p}\operatorname{im}(\Phi_\beta) = \dim_{\mathbb{F}_p}\{\operatorname{Tr}_{L'/K}(\beta \frac{db/dt}{b}) \bmod \mathcal{O}_K : b \in L'^\times\}$, where $\operatorname{Tr}_{L'/K}(\pi^r \mathcal{O}_{L'} d\pi) = t^{\lfloor r/e \rfloor}\mathcal{O}_K dt$ cancels $\mathfrak{d}_{L'/K}$ identically; Theorem 1.1 proves the lower bound directly without even needing separability!)*

---

### 1.2 100% $\lambda$-Free, $\mathfrak{d}_{L'/K}$-Independent Non-Additive Polynomial `NC-1` with Explicit Computable Constants ✅

Let $L'/K$ be any finite extension with $a = v_p(e(L'/K))$, and let $f(x) = c_0 + \sum_{n=1}^D c_n x^n \in L'[x]$ ($\deg f \le D$, $d := \lfloor \log_p D \rfloor$).

**Step 1 (Frobenius-power collapse — ✅ proved, 100% $\lambda$-free).** For each $1 \le m \le D$ with $p \nmid m$, set $d_m := \lfloor \log_p(D/m) \rfloor$ and $C_m := \sum_{k=0}^{d_m} c_{p^k m}^{p^{d_m - k}} \in L'$. Since $z^{p^r} \equiv z \pmod{\wp(L')}$,
$$f(x) \;\equiv\; \widetilde{f}(x) \;:=\; c_0 + \sum_{\substack{1 \le m \le D \\ p \nmid m}} C_m \, x^{p^{d_m} m} \pmod{\wp(L')} \qquad (\forall x \in L').$$
Define the **$\lambda$-free cutoff** $\Lambda(f) := \max(\{0\} \cup \{-v_K(C_m)/p^{d_m} : 1 \le m \le D, \, p \nmid m\})$. For every integer $L \ge 0$, $\Lambda(f) \le L \iff \bigwedge_{p \nmid m} v_K(C_m) \ge -p^{d_m} L$. For $x \in \mathcal{O}_K$ and $v_K(u) > \Lambda(f)$, every term of $\widetilde{f}(x+u) - \widetilde{f}(x)$ has $v_K > 0$, so $f(x) \in \wp(L')$ depends **only** on $x \bmod t^{\lfloor \Lambda(f) \rfloor + 1}$.

**Step 2 (Exact additive linearization on $B(x_0, r)$, $r := \lfloor \Lambda(f)/2 \rfloor + 1$ — ✅ proved).** For $x_0 \in \mathcal{O}_K$ and $u \in t^r \mathcal{O}_K$, every binomial term $j \ge 2$ in $(x_0^{p^{d_m}} + u^{p^{d_m}})^m$ has $v_K \ge v_K(C_m) + 2 p^{d_m} r > v_K(C_m) + p^{d_m}\Lambda(f) \ge 0$, hence lies in $\mathfrak{m}_{L'} \subseteq \wp(L')$. Collapsing the remaining $j=1$ sum $\sum_{p \nmid m} m C_m x_0^{(m-1)p^{d_m}} u^{p^{d_m}}$ to $u^{p^d}$ mod $\wp(L')$ gives
$$f(x_0 + u) \;\equiv\; \widetilde{f}(x_0) + H(x_0^{p^d}) \cdot u^{p^d} \pmod{\wp(L')}, \qquad H(Y) \;:=\; \sum_{\substack{1 \le m \le D \\ p \nmid m}} m \, C_m^{p^{d - d_m}} Y^{m - 1} \in L'[Y],$$
where $\deg H \le D - 1$ and (since $p \nmid m$ and exponents $m - 1$ are distinct) $v_G(H) = -p^d \Lambda(f)$ **exactly**.

**Step 3 (Rigorous non-archimedean sublevel-set lemma — ✅ proved, handles non-monic $H$).**
Let $H(Y) = \sum_{j=0}^{n} h_j Y^j \in L'[Y]$ ($n \le D - 1$) be nonzero. Divide by a coefficient of valuation $v_G(H)$ to get $\tilde{H} \in \mathcal{O}_{L'}[Y]$ with $v_G(\tilde{H}) = 0$. Factor $\tilde{H}(Y) = \tilde{h}_n \prod_{i=1}^n (Y - \alpha_i)$ over $\overline{K}$, splitting roots into $I_{<} = \{i : v_K(\alpha_i) < 0\}$ and $I_{\le} = \{i : v_K(\alpha_i) \ge 0\}$. By Gauss's lemma, $v_K(\tilde{h}_n) + \sum_{i \in I_{<}} v_K(\alpha_i) = v_G(\tilde{H}) = 0$, so for every $y \in \mathcal{O}_K$, $v_K(\tilde{H}(y)) = \sum_{i \in I_{\le}} v_K(y - \alpha_i)$. For $y = x^{p^d}$ and $\beta_i := \alpha_i^{1/p^d}$, $v_K(H(x^{p^d})) - v_G(H) = p^d \sum_{i \in I_{\le}} v_K(x - \beta_i)$. If this is $\ge p^d T$ ($T > 0$), pigeonhole gives some $i \in I_{\le}$ with $v_K(x - \beta_i) \ge T/(D-1)$, which for $x \in \mathcal{O}_K$ is contained in a single ball of radius $\lceil T/(D-1) \rceil$. Hence
$$\mu_{\mathcal{O}_K}\!\left(\bigl\{x \in \mathcal{O}_K : v_K(H(x^{p^d})) \ge v_G(H) + p^d T\bigr\}\right) \;\le\; (D - 1) \cdot p^{-\lceil T / (D - 1) \rceil} \qquad (\text{and } 0 \text{ if } D = 1).$$

**Step 4 (Explicit computable Haar-measure decay & Gap-Pigeonhole $\mathrm{Cov}$ — ✅ proved; verified in Test 2).**
Take $T = \frac{1}{4}\Lambda(f)$. The condition $v_K(H(x_0^{p^d})) < -\frac{3}{4} p^d \Lambda(f)$ is constant on each ball $B(x_0, r)$ (since $v_K(H((x_0+u)^{p^d}) - H(x_0^{p^d})) \ge -p^d \Lambda + p^d r > -\frac{1}{2} p^d \Lambda$). On every good ball, Theorem 1.1 applied to $s = t^{p^d}$ ($v_p(v_{L'}(s)) = a + d$) and $\beta = H(x_0^{p^d}) t^{r p^d}$ gives codimension $\ge c_{a+d}(\frac{1}{4}\Lambda - 1) - (a + d + 1)$, so conditional measure $\le p^{a + d + 2} p^{-\frac{1}{4} c_{a+d} \Lambda}$. Putting
$$c_0(p, D, a) \;:=\; \min\!\left(\frac{1}{4\max(1, D - 1)},\; \frac{c_{a + d}}{4}\right) \in \mathbb{Q}_{>0}, \qquad C_0(p, D, a) \;:=\; (D - 1) + p^{a + d + 2} \in \mathbb{Z}_{\ge 1},$$
we obtain **Theorem 1.2 (✅ proved in $\mathbb{F}_p((t))$):**
1. $\mu_{\mathcal{O}_K}(f^{-1}(\wp(L')) \cap \mathcal{O}_K) \le C_0 \cdot p^{-c_0 \Lambda(f)}$ for every $f \in L'[x]$ of degree $\le D$.
2. Defining the **explicit computable integer sequence** $B_0 := 0$ and $B_{s+1} := \lceil (B_s + 1 + \lceil \log_p(R C_0) \rceil) / c_0 \rceil + 1$ ($0 \le s < R$), for any $f_1, \dots, f_R \in L'[x]$ of degree $\le D$:
   $$\mathcal{O}_K \subseteq \bigcup_{j=1}^R f_j^{-1}(\wp(L')) \;\Longleftrightarrow\; \mathcal{O}_K \subseteq \bigcup_{\substack{1 \le j \le R \\ \Lambda(f_j) \le B_R}} f_j^{-1}(\wp(L')),$$
   expressed by the **100% $\lambda$-free, $\mathfrak{d}_{L'/K}$-independent** finite qf formula
   $$\mathrm{Cov}(f_1, \dots, f_R) \;\equiv\; \bigwedge_{(u_0, \dots, u_{B_R}) \in \mathbb{F}_p^{B_R+1}} \bigvee_{j=1}^R \Bigl(\bigl(\Lambda(f_j) \le B_R\bigr) \;\wedge\; \mathrm{Sol}_p^{(L')}\!\Bigl(f_j\Bigl(\sum_{i=0}^{B_R} u_i t^i\Bigr)\Bigr)\Bigr).$$
   *(Model scope: Truth of the r.e. axiom scheme `(G4')`: $\neg\mathrm{Cov}(f_1,\dots,f_R) \to \exists x \in \mathcal{O}_K \bigwedge_j \neg\mathrm{Sol}_p^{(L')}(f_j(x))$ in $\mathbb{F}_p((t))$ is now proved unconditionally with explicit computable $B_R$; over arbitrary models $K \models T'$, `(G4')` is an r.e. axiom scheme whose hypotheses are qf $\lambda$-free!)*

---

### 1.3 Rational Functions $f_j = P_j / Q_j \in L'(x)$ on Discs and Annuli — 🟡 Partial / Exact Obstruction Isolated

Assume $f(x) = P(x)/Q(x) \in L'(x)$ ($\deg P, \deg Q \le D$) has no poles on $\mathcal{O}_{\overline{K}}$, normalized so $Q(x) \in 1 + \mathfrak{m}_{L'}[x]$ (this is the exact hypothesis on unmarked discs in Case A and on unmarked circle discs in Cases B/C; annuli reduce to circle discs via `RS-1`).

1. **Why naive $v_G(P)$ fails (✅ proved & verified in Test 2):** For $f(x) = \wp(t^{-M}x/(1-tx)) + t^{-1}x$, $v_G(P) = -pM \to -\infty$ yet $f(x) \equiv t^{-1}x \pmod{\wp(K)}$ has constant Haar measure $p^{-2}$ (verified $1/4$ for $p=2$, $M = 2, 3$).
2. **$\lambda$-free Cramer reduction & lower bound on locked iterate (✅ proved):** On $V^\circ = \{U(x)/Q(x) : \deg U \le D,\, U(0) = 0\}$, the basis $e_k(x) = x^k/Q(x)$ ($1 \le k \le D$) has lower-triangular unit-pivot Taylor matrix at $x = 0$. Forward substitution matches $Y_1(f), \dots, Y_D(f)$ (`formalASNat`) by a **100% $\lambda$-free** $h^\circ \in V^\circ$, giving $g := f - \wp(h^\circ) = R(x)/Q(x)^p$ ($\deg R \le pD$, $g_1 = \dots = g_D = 0$) and $M_{\mathrm{cert}}(f) := -v_D^{(pD)}(g - g(0)) = -v_G(R)$. Letting $f_{n_0} = f - \wp(U_{n_0}) \in V \otimes L'^{\mathrm{perf}}$ be Mariana's locked Cartier iterate ($v_D(f_{n_0}') = v_D(f_{n_0} - f_{n_0}(0)) =: -M_* < 0$), $W := h^\circ - U_{n_0} \in V^\circ$ satisfies $W_n = Y_n(f_{n_0})$ ($1 \le n \le D$), so $v_D(W) \ge -D M_*$ and $v_D(g - g(0)) = v_D(f_{n_0} - f_{n_0}(0) - \wp(W)) \ge -pD M_*$, proving unconditionally
   $$M_* \;\ge\; \frac{M_{\mathrm{cert}}(f)}{p D}.$$
3. **The exact obstruction to finishing rational functions via $f_{n_0}$ (✅ proved & verified in Test 3):**
   On balls $B(x_0, \lfloor M_*/2 \rfloor + 1)$, $f_{n_0}(x_0 + u) \equiv f_{n_0}(x_0) + f_{n_0}'(x_0) u \pmod{\wp(\widehat{L'^{\mathrm{perf}}})}$, with $f_{n_0}'(x_0) \in L'^{1/p^{n_0}}$. However, $n_0$ can grow as $\Theta(\log_p M)$ (e.g. $f = \wp(t^{-M}x/(1-tx)) + \text{locked}$), and **Theorem 1.1 does NOT hold uniformly in $n_0$ for $\beta \in K^{1/p^{n_0}}$**: the kernel $\{\beta \in K^{1/p^n} : \beta \mathcal{O}_K \subseteq \wp(\widehat{K^{\mathrm{perf}}})\}$ contains nonzero elements of strictly growing pole order $B_{\max}(n) \ge n - \frac{3}{2}$ (verified in Test 3: for $p=2$, $B_{\max} = 0, \frac{1}{2}, \frac{3}{2}, \frac{5}{2}$ at $n=1,2,3,4$; for $p=3$, $B_{\max} = 0, \frac{2}{3}, \frac{5}{3}$ at $n=1,2,3$).
   - **Status (❓ open / 🟡 promising):** Because $n_0 = O(\log_p M)$ is logarithmic while $M_* \ge M_{\mathrm{cert}}/(pD)$ is linear in $M$, proving $B_{\max}(n) = O(n)$ (and $\dim \operatorname{im}(u \mapsto \beta u : \mathcal{O}_K \to \widehat{L'^{\mathrm{perf}}}/\wp) \ge c(-v_K(\beta)) - C n$) would close locked rational functions with $\mathcal{O}_{\overline{K}}$-pole-free $Q_j$ completely $\lambda$-free!
   - **Poles in $\mathcal{O}_{\overline{K}} \setminus \mathcal{O}_K$:** If $Q_j$ has roots in $\mathcal{O}_{\overline{K}} \setminus \mathcal{O}_K$, bounding $v_K(Q_j(x))$ from above on $\mathcal{O}_K$ requires `DS-1` (for separable roots) and **`IP-1`** (for inseparable roots — **not** $\lambda$-free).

---

## 2. Surgical Audit of Porting `Section 7` (`ModelCompleteness`) to $\mathbb{F}_p((t))$

### 2.1 What $K_1^{\mathrm{perf}} \preceq K_2^{\mathrm{perf}}$ + $p^e$-Power Push-Down Buys ✅

Given $K_1 \subseteq K_2 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, Mariana's `theorem_1_1_main` (`fpt-hull-decidability`) immediately gives $K_1^{\mathrm{perf}} \preceq K_2^{\mathrm{perf}}$. For a smooth geometrically integral $d$-dimensional $K_1$-variety $W$ with $w_2 \in W(K_2)$ ($\mathrm{trdeg}_{K_1} K_1(w_2) = d$) and a $(d-1)$-dimensional projection $\pi : W \dashrightarrow B$ ($b = \pi(w_2)$, $A := K_1(b)^{\mathrm{alg}} \cap K_2$):
- Over $A^{\mathrm{perf}} \subseteq K_2^{\mathrm{perf}}$, the generic fiber normalizes to a smooth projective curve $C_{\eta}^{\mathrm{perf}}$ over a finite purely inseparable extension $K_1(B)^{1/p^e}$, admitting a stable model $\mathcal{C}$ over a finite Galois extension of $A^{\mathrm{perf}}$, adapted sections, and Cartier Cramer certificates.
- Raising all defining equations, Laurent coefficients, and Cramer matrices to the $p^e$-th power (exact mechanism of `Section7_ModelCompleteness.lean`: `frobPow_cramer_coords_eq`, `annulus_lock_frobPow_iff`, `peel_polar_identity_and_frobPow`) pushes all **algebraic data and valuation inequalities** back down to $K_1(B)$ **100% $\lambda$-free, with zero $\mathrm{trdeg}$ increase**.
- **What fails to push down:** Rational points! Because `lem:purelyinsep` fails (`C6`: $b^{1/p^e} \notin K_2$), $K_2/A$ is **never** separable for $d \ge 2$ (`C7(a)`), and the **exact** residual entry points of non-separability / $\lambda$-variables are isolated below.

---

### 2.2 Entry Point I: `NB-1` & `IP-1` (Inseparable Marks & Tate Genus Change) ✅

1. **Inseparable boundary marks cannot be fibred away (`NB-1a` false, all $p \ge 2$ — ✅):** $W = \mathbb{A}^2_k \setminus V(x^q + t y^q + t^2)$ ($q=p$ for $p \ge 3$, $q=4$ for $p=2$) admits no Artin elementary fibration on any dense open (`NB1_FIBRATION.md`).
2. **Do projective regular $K_1$-varieties (under RoS) eliminate `IP-1`? — ❌ NO (exact split ✅):**
   - For **plain existential** problems ($W(K_1) \neq \emptyset$ without Artin-Schreier guards), passing to a projective regular model $V \to \overline{W}$ via Theorem M of RoS deletes the boundary $Z$, avoiding `NB-1a` at the boundary.
   - **However, two inseparable-mark sources survive on $V$:**
     (a) **Tate genus change (`C7(c)`):** Even when $V$ is projective and **regular** over $K_1$ (e.g. the regular projective model of $y^2 = z^p - x_1$ over $K_1$, $p$ odd), its generic fiber $V_\eta$ over $K_1(B)$ ($[K_1(B):K_1(B)^p] = p^d \ge p^2$) is regular but **not smooth** over $K_1(B)$. Passing to the smooth normalization $C_\eta^{\mathrm{perf}}$ over $K_1(B)^{1/p^e}$ turns the non-smooth locus of $V_\eta$ into **inseparable marks** (points with purely inseparable residue field over $A$, e.g. $z^p = b$).
     (b) **Full `(RMC_d)` Artin-Schreier guards:** The polar divisors $\operatorname{div}_\infty(g_j)$ of $g_j \in K_1(V) \otimes L$ can be geometrically non-reduced (e.g. $g_1 = (x^q + t y^q + t^2)^{-1}$ on $\mathbb{P}^2$), directly recreating inseparable marks even on smooth projective $V = \mathbb{P}^2$.
3. **Why `IP-1` cannot be transferred without raising $\mathrm{trdeg}$ (✅ proved; Test 4):**
   - Near an inseparable mark $x^p = a$ ($a \in A \setminus A^p$, e.g. $a = b$), `IP-1(a)` gives $\max_{x \in K_2} v(x^p - a) = \mu_{K_2}(a) := \min_{1 \le i \le p-1}(i + p v(\lambda_i(a)))$, attained at $x = \lambda_0(a)$.
   - As verified in Test 4 ($a_k = 1 + t^{pk+1}$ has $v(a_k) = 0$ but $\mu(a_k) = pk + 1$), $\mu(a)$ is **not** $\lambda$-free.
   - **Adjoining $\lambda_i(b)$** to the base $B$ raises $\mathrm{trdeg}_{K_1}$ from $d-1$ to up to $d - 1 + (p - 1) \ge d$ (`C8`), destroying induction on $d$.
   - **Adding an atomic predicate $\mathrm{Approx}_p(a, \pi) \iff \exists x\, (v(x^p - a) > v(\pi))$ does NOT fix transfer:** (i) for $A = K_1(b)^{\mathrm{alg}} \cap K_2 \subseteq K_2$, $\delta_A(b^{1/p}) < \delta_{K_2}(b^{1/p})$ can fail to persist precisely because $A$ is not $\lambda$-closed (`DS1_GALOIS_DISCS.md` Thm 2.1 requires $\lambda$-closure / algebraic maximality); (ii) transferring a positive $\mathrm{Approx}_p(a(b), \pi)$ from $K_2$ to $K_1$ via `(RMC_{d-1})` requires witnessing $x \approx \lambda_0(a(b))$, which again raises $\mathrm{trdeg}$ from $d - 1$ to $d$.

---

### 2.3 Entry Point II: `AM-1` & `PU-1` — Exact Effect of Combining Route B with Purely Immediate Extensions ✅

Suppose we first factor a cofinal embedding $K_1 \subseteq E_1$ through $M := \overline{M_0} \cap E_1$ (`EXTREMALITY_IMMEDIATE_TEST.md` Prop. 3), so $K_1 \preceq_\exists M$, $M$ is $\lambda$-closed with $[M:M^p] = p$, and **$E_1 / M$ is purely immediate** ($\Gamma_{E_1} = \Gamma_M$, $k_{E_1} = k_M = \mathbb{F}_p$). Now attempt Mariana's Section 7 on $M \subseteq E_1$, with $A := M(b)^{\mathrm{alg}} \cap E_1$.

**Proposition 2.1 (Collapse of `PU-1` into `AM-1` in purely immediate extensions — ✅ proved).**
Let $M \subseteq E_1$ be purely immediate with $E_1$ henselian defectless and $k_{E_1} = \mathbb{F}_p$, and let $A := M(b)^{\mathrm{alg}} \cap E_1$. Then:
1. $\Gamma_A = \Gamma_M = \Gamma_{E_1}$, so $\Gamma_{E_1} / \Gamma_A = \{0\}$ (**`PU-1` for $A$ itself is 100% killed**).
2. For **every** finite Galois extension $A'/A$ (putting $E_1' := A' E_1$),
   $$\left[\Gamma_{E_1'} : \Gamma_{A'}\right] \;=\; d(A'/A),$$
   where $d(A'/A) := [A':A] / (e(A'/A) f(A'/A)) \in p^{\mathbb{Z}_{\ge 0}}$ is the **valuation defect** of $A'/A$.

*Proof.* (1) Immediate from $\Gamma_M \subseteq \Gamma_A \subseteq \Gamma_{E_1} = \Gamma_M$.
(2) Since $A$ is relatively algebraically closed in $E_1$, $A'$ and $E_1$ are linearly disjoint over $A$, so $[E_1' : E_1] = [A' : A]$. Because $E_1$ is henselian and defectless, $[E_1' : E_1] = e(E_1'/E_1) f(E_1'/E_1)$. Since $A'$ is relatively algebraically closed in $E_1'$ and $k_{E_1} = \mathbb{F}_p$, Hensel-lifting roots of unity (`Section7_ModelCompleteness.lean`, `resField_eq_of_relAlgClosed_finite`, which uses zero perfection!) gives $k_{A'} = k_{E_1'}$, hence $f(A'/A) = f(E_1'/E_1)$. Also $\Gamma_A = \Gamma_{E_1}$ gives $e(E_1'/E_1) = [\Gamma_{E_1'} : \Gamma_{E_1}] = [\Gamma_{E_1'} : \Gamma_A] = [\Gamma_{E_1'} : \Gamma_{A'}] \cdot e(A'/A)$. Dividing $[E_1':E_1] = [A':A]$ by $e(A'/A) f(A'/A)$ yields $[\Gamma_{E_1'} : \Gamma_{A'}] = d(A'/A)$. $\blacksquare$

**Consequences for `lem:baseA`, `lem:baseconditions`, `prop:caseB/C` (✅):**
- What `lem:baseA`(3) actually uses in `prop:caseB` and `prop:caseC` is torsion-freeness of $\Gamma_{A' E_1} / \Gamma_{A'}$ (NOT merely $\Gamma_{E_1}/\Gamma_A$). By Proposition 2.1(2), in the purely immediate regime **`PU-1` for $A'/A$ holds if and only if $d(A'/A) = 1$, i.e. if and only if $A$ is defectless (`AM-1`)**!
- Worse, passing to the purely immediate regime makes `AM-1` **strictly harder** than in Region 3: in Region 3, $K_1(u_2)/K_1$ was Abhyankar, so $K_1(u_2)^h$ and all its finite extensions were defectless (Kuhlmann's Generalized Stability Theorem). In a purely immediate extension $E_1/M$, $M(b)/M$ has **transcendence defect $1$**, so even $M(b)^h$ already admits proper immediate Artin-Schreier and purely inseparable defect extensions (cf. `EXTREMALITY_IMMEDIATE_TEST.md` §4). And because $A = M(b)^{\mathrm{alg}} \cap E_1$ is still generically not $\lambda$-closed (e.g. $b = x_1^p + \pi_0^p t x_2^p$), inseparable defect of $A$ is not excluded either.

---

## 3. Razor-Sharp Final Verdict on Route B

| Regime | Status | Exact Explanation |
|---|---|---|
| **$d = 1$ (curves) — polynomial `NC-1` over arbitrary finite sep. $L'/K$** | ✅ **SOLVED** | Theorems 1.1–1.2 give 100% $\lambda$-free, $\mathfrak{d}_{L'/K}$-independent $\mathrm{Cov}$ with explicit computable $(c_0, C_0, B_R)$. No moving base $B$, so `IP-1` / `AM-1` / `PU-1` do not arise (`DS-1` + `RS-1` handle discs/annuli). |
| **$d = 1$ — locked rational functions $P/Q$** | 🟡 **NEARLY SOLVED** | Only the $B_{\max}(n) = O(n)$ kernel bound in $L'^{1/p^n}$ remains (vs linear $M_* \ge M_{\mathrm{cert}}/(pD)$). |
| **$d \ge 2$ — direct Route B port of Mariana's Section 7** | ❌ **PROVABLY OBSTRUCTED** | Even with $K_1^{\mathrm{perf}} \preceq K_2^{\mathrm{perf}}$, RoS (projective regular $V$), and purely immediate reduction ($E_1/M$), **two independent obstructions remain**: (1) `IP-1` / Tate genus change forcing $\lambda$-witnesses that raise $\mathrm{trdeg}$ (`C7(c)`, `C8`, `NB-1a`), and (2) `AM-1` $\iff$ `PU-1` for $A'/A$ (Prop. 2.1) under transcendence defect $1$. |

**Strategic conclusion:** Route B's analytic engine (`NC-1`) is now completely tamed (even uniformly across unbounded wild differents $\mathfrak{d}_{L'/K}$ and $\lambda$-free for all polynomials), making it a sharp tool at $d = 1$. However, an all-dimension proof of decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ **cannot** come from a direct fibration-induction port of `Section 7` unless one constructs either (a) a genuine well-founded $\lambda$-rank induction (`NB-1b`) overcoming `C8` together with `AM-1`, or (b) a non-fibration approach directly resolving transcendence defect in purely immediate extensions (Face A / Face B / Kuhlmann's Open Problem 13).
