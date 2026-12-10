# Swarm Run 16 Audit: All-Genus Curve Transfer, $C_2$ Separation, and $d=2$ Mixed Extensions on $H = \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$

*Labels: ✅ proved here · 🟡 cited theorem / finite verification · ❌ disproved · ❓ open. Zero-float audit script: [`scripts/hahn_c2_a5_d2_transfer_audit.py`](scripts/hahn_c2_a5_d2_transfer_audit.py) (all 4 suites pass under `python3 -u -W error`).*

Let $K_0 := \mathbb{F}_p((t))$, $\Gamma_H := \mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}$, and $H := \mathbb{F}_p((t^{\Gamma_H})) \cong K_0((s^{\mathbb{Q}}))$ with fine valuation $v$ ($v(t)=(0,1)$, $Hv=\mathbb{F}_p$) and unique nontrivial coarsening $w$ ($\Gamma_w=\mathbb{Q}$, $Hw=K_0$, $w(s)=1$).

---

## Executive Verdict Table

| Target Question | Verdict | Exact Status & Key Mechanism |
| :--- | :---: | :--- |
| **Thm 1: All-genus curve transfer on $H$** | **YES ✅** | Modulo [Kuh16, Thm. 1.3] 🟡: $H \preceq_\exists F = H(P)$ unconditionally for EVERY curve $C/H$ of ANY genus $g \ge 0$ and EVERY `(A1)`-ext. $E \supseteq H$. Semantic on $H$ only — does NOT yield first-order `(A5)` on arbitrary $M \equiv H$ ❓. |
| **Thm 2A: $C_2$ for quadratics ($d=2, n=5$)** | **YES ✅** | **$u(H) = 4$ for ALL primes $p \ge 2$** (self-contained!). Odd $p$: mod-$2\Gamma_H$ pigeonhole. Char $2$: quasilinear/non-singular split + $\mathrm{res}_{L/H}(\mathrm{Br}(H)[2]) = 0$ for all quadratic sep. $L/H$. |
| **Thm 2B: $C_2$ for cubics ($d=3, n=10$)** | **YES ✅** | Modulo `(A2)` on $H$ 🟡: Smoothness Trichotomy (all chars!) + $w$-extremality + maximal-point rescaling drops $\dim_{K_0} V(\bar F)$ strictly ($\le 9$ steps). **NO cubic $C_2$ separation!** |
| **Thm 2C: $C_2$ for $d \ge 4$ ($n > d^2$)** | **OPEN ❓** | Naive $K_0[s^{1/N}]/(s^{M/N})$ gives only $C_3$ ($n > d^3$). Cubic trichotomy breaks sharply at $d=4$ (multiplicity-2 point gives quadratic in $X_{17}$). First open $C_2$ test: $d=4, n=17$. |
| **Thm 3A: $L_1^{\mathrm{pure}}$ is always `(A1)`** | **NO ❌** | Counterexample $u_1^* = z^p + t y^p$: $L_1^{\mathrm{pure}}$ is Henselian, defectless, and $H \preceq_\exists L_1^{\mathrm{pure}}$ ✅, yet $[L_1^{\mathrm{pure}}:(L_1^{\mathrm{pure}})^p] = p^2 \neq p$ ❌! Even when `(A1)`, $F\cdot L_1^{\mathrm{pure}}/L_1^{\mathrm{pure}}$ has transcendence defect $1$, stalling `T3` ❓. |
| **Thm 3B: Compactness vs. $(\mathbb{N},+,\cdot)$ in $\mathcal{O}_{K_0}^\times$** | **BLOCKS ✅** | $t$-adic compactness + definable record-approach $\mathcal{M}\subseteq\mathcal{N}$ + Gödel-$\beta$ enumeration yields a $K_0$-definable strictly increasing $f:\mathcal{N}\to\Gamma_{\ge 0}$; with Run 15 Thm. D, **kills ALL $K_0$-definable $(\mathbb{N},+,\cdot)$ in $K_0^m$ under $H \equiv K_0$** ✅ (interpretable quotients $X/E$ remain open ❓). |

---

## Theorem 1 — Unconditional All-Genus Curve Transfer on $H$ ✅ (modulo [Kuh16, Thm. 1.3] 🟡)

**Theorem 1.** *Let $E \supseteq H$ be any `(A1)`-extension, $C/H$ any curve of any genus $g \ge 0$ (even affine, singular, or with $\mathcal{L}_{\mathrm{val}}(H)$-inequalities), and $P \in C(E)\setminus C(H)$. Put $F := H(P) \subseteq E$. Then $H \preceq_\exists F$ in $\mathcal{L}_{\mathrm{val}}(H)$; hence $C(E) \neq \emptyset \implies C(H) \neq \emptyset$ unconditionally.*

*Proof.* Verify all hypotheses of Kuhlmann's zero-transcendence-defect AKE$_\exists$ (`KUHLMANN_REDUCTION.md` §2, [Kuh16, Thm. 1.3] 🟡):
1. **Henselian & defectless:** $H$ is maximally complete, hence Henselian and defectless ✅.
2. **Value-group sandwich:** Both $\Gamma_H \subseteq \Gamma_E$ are $\mathbb{Z}$-groups with common least positive element $v(t)=(0,1)$. By Run 15 Prop. 1.1, $\Gamma_E/\Gamma_H$ is torsion-free (pure; Suite 1 🟡), so $\Gamma_H \preceq \Gamma_E$ by Presburger QE, hence $\Gamma_H \preceq_\exists \Gamma_F$ ✅.
3. **Residue fields & separability:** $\mathbb{F}_p = Hv \subseteq Fv \subseteq Ev = \mathbb{F}_p$, so $Fv = Hv = \mathbb{F}_p$. Moreover $H^{1/p} = H(t^{1/p})$ and $t^{1/p} \notin E$ (as $v(t) = 1 \notin p\Gamma_E$), so $F$ is linearly disjoint from $H^{1/p}$ over $H$, i.e., $F/H$ is separable ✅.
4. **Zero transcendence defect:** Since $P \notin C(H)$ and $\dim C = 1$, $\mathrm{trdeg}(F/H) = 1$. If $\mathrm{rr}(\Gamma_F/\Gamma_H) = 0$, then torsion-freeness of $\Gamma_E/\Gamma_H$ forces $\Gamma_F = \Gamma_H$; with $Fv = Hv$, $F/H$ would be a proper immediate extension, impossible because $H$ is maximally complete! By Abhyankar's inequality, $1 = \mathrm{trdeg}(F/H) \ge \mathrm{rr}(\Gamma_F/\Gamma_H) \ge 1$, giving $\mathrm{rr}(\Gamma_F/\Gamma_H) = 1 = \mathrm{trdeg}(F/H)$ ✅.

Applying [Kuh16, Thm. 1.3] yields $H \preceq_\exists F$ in $\mathcal{L}_{\mathrm{val}}(H)$, pulling $P$ back to $C(H)$. ∎

**Semantic Transfer vs. First-Order `(A5)` / Bounded AW Models:** Theorem 1 is a **second-order semantic theorem on the single maximally complete structure $H$**. It does **not** prove the uniform first-order schema `(A5)` (or bounded Artin–Winters regular-model transfer) for arbitrary models $M \equiv H$: a non-maximally-complete $M \equiv H$ admits immediate curve extensions $F/M$ with transcendence defect $1$, where [Kuh16, Thm. 1.3] fails to apply ❓.

---

## Theorem 2 — Lang's $C_2$-Property Separation Test on $H = K_0((s^{\mathbb{Q}}))$

### 2A. Quadratics ($d=2, n=5$): $u(H) = 4$ for ALL Primes $p \ge 2$ ✅

**Theorem 2A ✅.** *For every prime $p \ge 2$, $u(H) = 4$: there exists an anisotropic $4$-variable quadratic form over $H$, and every $5$-variable quadratic form over $H$ (smooth or singular) is isotropic.*

*Proof.* **Lower bound ($u(H) \ge 4$):** Take $q_4 = \langle 1,-a\rangle \perp t\langle 1,-a\rangle$ ($a \in \mathbb{F}_p^\times\setminus(\mathbb{F}_p^\times)^2$, $p>2$) or $q_4 = [1,1] \perp t[1,1]$ ($p=2$, where $[1,b] := X^2+XY+bY^2$). On nonzero $(x,y)$, $v(x^2-ay^2)$ (resp. $v(x^2+xy+y^2)$) lies in $2\Gamma_H$, while the $t$-block lies in $(0,1)+2\Gamma_H$; since $\Gamma_H/2\Gamma_H \cong \mathbb{Z}/2\mathbb{Z}$, they cannot cancel (Suite 2 🟡).

**Upper bound ($p > 2$):** Diagonalize $Q = \sum_{i=1}^5 a_i X_i^2$. Since $|\Gamma_H/2\Gamma_H| = 2$, by pigeonhole $\ge 3$ coefficients share parity mod $2\Gamma_H$; rescaling $Q$ and those $3$ variables yields $v(a_1)=v(a_2)=v(a_3)=(0,0)$, giving a $3$-variable nondegenerate form over $\mathbb{F}_p$ (isotropic & smooth by Chevalley–Warning), which Hensel-lifts to $H$ (Suite 2 🟡).

**Upper bound ($p = 2$, all forms):** Decompose $Q \cong Q_{\mathrm{ns}} \perp Q_{\mathrm{ql}}$ with $\dim Q_{\mathrm{ns}} = 2m$ non-singular, $Q_{\mathrm{ql}} = \sum_{j=1}^r c_j Z_j^2$ totally singular, $2m+r=5$.
- If $r \ge 3$: $[H:H^2]=2$ forces $c_1, c_2, c_3$ to be $H^2$-linearly dependent, immediately isotropic (Suite 2 🟡).
- If $r = 1, 2m = 4$: we prove every $4$-variable non-singular form $q$ over $H$ is **universal**:
  1. **Lemma ($\mathrm{res}_{L/H}:\mathrm{Br}(H)[2]\to\mathrm{Br}(L)[2]$ is $0$ for every separable quadratic $L/H$):** By Run 15 Thm. A, $\mathrm{Br}(H)[2] = \{0, [1,t)_2\}$. If $L = H(i)$ ($i^2+i=1$, unramified), $L$ splits $[1,t)_2$. Otherwise $L/H$ is ramified (as $H$ is defectless and $\mathbb{F}_4/\mathbb{F}_2$ is the unique quadratic residue extension), so $[\Gamma_L:\Gamma_H]=2 \implies \Gamma_L = \mathbb{Q}\times_{\mathrm{lex}}\frac{1}{2}\mathbb{Z}$. Hence $t = \pi_L^2 u$ with $u \in 1+\mathfrak{m}_L$. Since $L$ is Henselian, $1+y+y^2 = u$ lifts from $y=0$ (Suite 2 🟡), so $u \in N_{L(i)/L}(L(i)^\times)$ and $[1,t)_2 \otimes_H L = [1,u)_2 = 0$.
  2. **Case $\mathrm{Arf}(q) = d \notin \wp_2(H)$:** Over $L = H(\wp_2^{-1}(d))$, $\mathrm{Arf}(q_L)=0$ so $q_L$ is a scaled $2$-fold Pfister form with Clifford invariant $c(q_L) = \mathrm{res}_{L/H}(c(q)) = 0$ by (1), hence $q_L$ is hyperbolic. If $q$ were anisotropic over $H$, any nonzero $v+\theta w$ with $q(v+\theta w)=0$ ($\theta^2+\theta=d$) satisfies $B(v,w)=q(w)\neq 0$ and $q(v)=d\,q(w)$, so $q \cong q(w)[1,d] \perp q_2$; then $\mathrm{Arf}(q_2) = d+d = 0 \implies q_2 \cong \mathbb{H}$, contradiction! Thus $q$ is isotropic, hence universal.
  3. **Case $\mathrm{Arf}(q) = 0$:** Then $q$ is a scaled $2$-fold Pfister form $a\langle\langle b,c]]$. If $c(q)=0$, $q$ is hyperbolic (universal). If $c(q) \neq 0$, then $c(q)=[1,t)_2$ (unique nonzero class in $\mathrm{Br}(H)[2]$), so $q \cong a([1,1] \perp t[1,1])$ (also confirmed by $I_q^3(H)=0$ via $\Omega^2_H=0$). Every $c \in H^\times$ equals $t^{2\gamma} u$ or $t^{2\gamma+1} u$ ($u \in 1+\mathfrak{m}_H$), and $[1,1]$ represents every $u \in 1+\mathfrak{m}_H$ by Hensel lifting (Suite 2 🟡), so $q$ is universal! ∎

### 2B. Cubics ($d=3, n=10$): $H$ IS $C_2$ for ALL Cubics ✅ (modulo `(A2)` on $H$ 🟡)

**Theorem 2B ✅.** *For every prime $p \ge 2$, every cubic form $F \in H[X_1,\dots,X_{10}]$ has a nontrivial zero in $H^{10}$. Hence NO quadratic or cubic $C_2$ sentence separates $H$ from $K_0$.*

*Proof.* Assume $F$ is anisotropic over $H$, normalized to $\min w(\mathrm{coeff}(F)) = 0$.
1. **Lemma 1 (All-Char Cubic Smoothness Trichotomy):** Let $G \in k[X_1,\dots,X_n]$ be a nonzero cubic over ANY field $k$ having NO smooth $k$-point. Then EVERY $k$-zero $P$ of $G$ lies in the cone vertex space $V(G) := \{v \in k^n : G(x+\lambda v) = G(x)\ \forall x,\lambda\}$. *Proof:* Change coordinates so $P = e_n$: $G = X_n^2 L + X_n Q + C$. If $L \not\equiv 0$, $\nabla G(e_n)=(\nabla L,0)\neq 0$ ($e_n$ smooth!). If $L\equiv 0, Q\not\equiv 0$, pick $x \in k^{n-1}$ with $Q(x)\neq 0$ (valid in all chars!) and set $x_n = -C(x)/Q(x)$; then $G(x,x_n)=0$ and $\partial G/\partial X_n(x,x_n) = Q(x)\neq 0$ (smooth!). Thus $L \equiv Q \equiv 0$, so $e_n \in V(G)$. ∎
2. **Lemma 2 ($w$-Extremality from `(A2)`):** Because $(H,v)$ is extremal (`(A2)`, Azgin–Kuhlmann–Pop 2012 🟡), $v(F(\mathcal{O}_H^{10}\setminus\mathfrak{m}_H^{10}))$ attains a maximum at some $x^*$. Since every $x \in \mathcal{O}_w^{10}\setminus\mathfrak{m}_w^{10}$ scales by $t^{-k}$ into $\mathcal{O}_H^{10}\setminus\mathfrak{m}_H^{10}$ without changing $w(F(x))$, $w^* := \max\{w(F(x)) : x \in \mathcal{O}_w^{10}\setminus\mathfrak{m}_w^{10}\} \in \mathbb{Q}$ is attained at $x^*$.
3. **Finite-Step Induction (Strict Drop of $\dim_{K_0} V(\bar F)$):** Since $K_0$ is $C_2$ and $10 > 3^2$, $\bar F$ has a $K_0$-zero; none can be smooth (else $w$-Hensel lifts to $H$), so $w^* > 0$, $\bar x^* \in V(\bar F)$, and $\dim V(\bar F) \ge 1$. Apply $g \in \mathrm{GL}_{10}(\mathcal{O}_w)$ setting $x^* = e_{10}$: $F = a X_{10}^3 + L X_{10}^2 + Q X_{10} + C$ with $w(a)=w^* > 0$, $w(L)>0$, $w(Q)>0$. Put $\alpha := \min(w(a)/3, w(L)/2, w(Q)) \in \mathbb{Q}_{>0}$ and define $F_1(Y_1,\dots,Y_9,Y_{10}) := s^{-3\alpha} F(s^\alpha Y_1,\dots,s^\alpha Y_9, Y_{10})$, still anisotropic with $\min w(\mathrm{coeff}(F_1))=0$.
   - If $\bar a_1 = 0$: at least one of $\bar L_1, \bar Q_1$ is nonzero, so $e_{10} \notin V(\bar F_1)$; by Lemma 1, $\bar F_1$ has a smooth $K_0$-point, lifting to $H$ — contradiction!
   - If $\bar a_1 \neq 0$: then $3\alpha = w(a) = w^*$. For every $y \in K_0^9$ (lifted to $\tilde y \in \mathcal{O}_w^9$), $(s^\alpha \tilde y, 1) \in \mathcal{O}_w^{10}\setminus\mathfrak{m}_w^{10}$ gives $w(F_1(\tilde y, 1)) = w(F(s^\alpha\tilde y, 1)) - 3\alpha \le w^* - 3\alpha = 0$, so $\bar F_1(y, 1) \neq 0$! Hence every $K_0$-zero (and every $v \in V(\bar F_1)$) has $v_{10}=0$, forcing $V(\bar F_1) \subseteq V(\bar F) \cap \{X_{10}=0\} \subsetneq V(\bar F)$ (as $e_{10}\in V(\bar F)$). Thus $\dim_{K_0} V(\bar F_1) \le \dim_{K_0} V(\bar F) - 1$ (verified on nested cones in Suite 3 🟡). Starting from $\dim V(\bar F) \le 9$, termination in $\le 9$ steps gives a contradiction! ∎

### 2C. Why Naive Truncation Gives Only $C_3$, and Where $d \ge 4$ Breaks ❓
- **Naive $K_0[s^{1/N}]/(s^{M/N})$ truncation ✅:** Putting $X_i = \sum_{j=0}^{r-1} x_{ij} s^{j/N}$ ($x_{ij}\in K_0$) yields $M$ degree-$d$ forms over $K_0$ in $nr$ variables. Since $K_0$ is $C_2$, nontrivial primitive zeros require BOTH $nr > d^2 M$ AND $M > dr$, forcing $n > d^3$ ($C_3$, NOT $C_2$).
- **Sharp barrier at $d = 4$ ($n = 17$) ❓:** At a multiplicity-$2$ singular point $e_{17}$, a quartic reduces to $X_{17}^2 Q_2 + X_{17} C_3 + Q_4 = 0$ (quadratic in $X_{17}$), which need NOT admit a smooth $K_0$-point (e.g. $Q_2(X_{17}^2+1)$ in char $3$, Suite 3 🟡). Thus **$d=4, n=17$** is the first open $C_2$ separation gate between $H$ and $K_0$.

---

## Theorem 3 — $d=2$ Mixed Extensions ($H \subset L_1^{\mathrm{pure}} \subset E$) & Compactness Check

**Theorem 3A (Refutation of `(A1)` for $L_1^{\mathrm{pure}}$ & Exact `T3` Stall) ✅ / ❌ / ❓.** Let $S/H$ be a surface, $P \in S(E)$ ($E \supseteq H$ an `(A1)`-ext.), $F = H(P)$ with $\mathrm{trdeg}(F/H)=2$ and $\mathrm{rr}(\Gamma_F/\Gamma_H)=1$. Pick $u_1^* \in F$ with $v(u_1^*)\notin\Gamma_H$ and set $L_1^{\mathrm{pure}} := H(u_1^*)^{\mathrm{alg}} \cap E$.
1. **What DOES hold ✅:** $L_1^{\mathrm{pure}}$ is Henselian (relatively alg. closed in $E$), residue field $\mathbb{F}_p$, **defectless** (zero transcendence defect over defectless $H$ by Kuhlmann's Generalized Stability 🟡), **$H \preceq_\exists L_1^{\mathrm{pure}}$** (by [Kuh16, Thm. 1.3] 🟡, via sandwiching $\Gamma_H \preceq_\exists \Gamma_{L_1^{\mathrm{pure}}} \subseteq \Gamma_E$), and $F_1 := F\cdot L_1^{\mathrm{pure}}$ has $\mathrm{trdeg}(F_1/L_1^{\mathrm{pure}}) = 1$ (a curve over $L_1^{\mathrm{pure}}$).
2. **Correction — $L_1^{\mathrm{pure}}$ need NOT be an `(A1)`-field ❌:** Choose $z, y \in E$ algebraically independent over $H$ with $v(z) \notin \Gamma_H$, $v(y) \ge v(z)$, and $u_1^* := z^p + t y^p \in E$ (so $v(u_1^*) = p v(z) \notin \Gamma_H$). If $L_1^{\mathrm{pure}}$ satisfied `(A1)`, then $L_1^{\mathrm{pure}} = \bigoplus_{j=0}^{p-1} (L_1^{\mathrm{pure}})^p t^j$; by uniqueness of $p$-basis coordinates in $E$, $u_1^* \in L_1^{\mathrm{pure}}$ forces $z, y \in L_1^{\mathrm{pure}}$, contradicting $\mathrm{trdeg}(L_1^{\mathrm{pure}}/H) = 1 < 2$ (Suite 4 🟡). Hence $[L_1^{\mathrm{pure}}:(L_1^{\mathrm{pure}})^p]=p^2 \neq p$ (and $\Gamma_{L_1^{\mathrm{pure}}}/\Gamma_H$ need not be $p$-divisible).
3. **Where `T3` stalls ❓:** Even if $u_1^*$ is chosen $\lambda$-pure so $L_1^{\mathrm{pure}} \models \text{`(A1)'}$, $L_1^{\mathrm{pure}}$ is **not maximally complete** and $F_1/L_1^{\mathrm{pure}}$ has $\mathrm{rr}(\Gamma_{F_1}/\Gamma_{L_1^{\mathrm{pure}}})=0$ (transcendence defect $1$!). Thus Theorem 1 stalls completely, reducing $d=2$ mixed transfer directly to open curve transfer `(A5)` / `T3` over non-maximally-complete `(A1)`-fields ❓.

**Theorem 3B ($t$-Adic Compactness + Run 15 Thm. D Kills $K_0$-Definable Arithmetic in $\mathcal{O}_{K_0}^\times$ Under $H \equiv K_0$) ✅.**
- **What compactness does:** Suppose $(\mathcal{N}, \prec, +, \cdot) \cong (\mathbb{N}, <, +, \cdot)$ is $K_0$-definable inside $\mathcal{O}_{K_0}^\times$ (or any $K_0^m \subset (\mathbb{P}^1(K_0))^m$). By $t$-adic compactness of $\mathcal{O}_{K_0}^\times$ (resp. $(\mathbb{P}^1(K_0))^m$), $\mathcal{N}$ has an accumulation point $x^*$. The **record-approach subset**
  $$\mathcal{M} := \bigl\{a \in \mathcal{N}\setminus\{x^*\} : \forall b \in \mathcal{N}\setminus\{x^*\}\,(b \prec a \implies v(b-x^*) < v(a-x^*))\bigr\}$$
  is $K_0$-definable and infinite (Suite 4 🟡). Using Gödel's $\beta$-function in $(\mathcal{N},+,\cdot)$, the order-isomorphism $\iota : (\mathcal{N},\prec) \xrightarrow{\sim} (\mathcal{M},\prec)$ is $K_0$-definable, so $f(n) := v(\iota(n)-x^*)$ is a **$K_0$-definable strictly increasing map $(\mathcal{N},\prec) \to \Gamma_{\ge 0}$**. By **Run 15 Thm. D**, this is **impossible under $H \equiv K_0$** ✅!
- **What compactness fails to rule out ✅ / ❓:** Compactness alone allows non-closed discrete/dense copies of $(\mathbb{N},<)$ without arithmetic $(+,\cdot)$, and does **not** rule out interpreting $(\mathbb{N},+,\cdot)$ on a **definable quotient** $X/E$ lacking definable representatives ❓.
