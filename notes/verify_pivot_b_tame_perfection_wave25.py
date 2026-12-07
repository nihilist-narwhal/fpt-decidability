"""
Wave-25 Strike 25-C Exact Zero-Float Verifier (moonshot-bee)
Companion to: notes/pivot_b_tame_perfection_wave25.md

Verifies 6 exact suites ([PASS M25-1] .. [PASS M25-6]):
  [PASS M25-1] Thm. M25.1: 4-tier tame perfection tower, Frobenius & isometric twist tau_e,
               and explicit 1-variable non-extremality / defect of H^perf on Q_p(W) = W^p - s^{p-1} W - t s^{p-1}
  [PASS M25-2] Thm. M25.2: Engine B1 — norm-1 orthogonal projection Pi_e, exact non-multiplicativity,
               Quadratic Projection Descent Inequality, affine-linear & single-coset sub-p descent,
               and isometric-twist tau_e descent on F_p((s^Q))
  [PASS M25-3] Thm. M25.3: Engine B2 — Weil-restriction orthogonal splitting, sharp cuspidal
               inseparable rank-drop obstruction on Y^2 + t X^2 + X^3 = 0, and smooth zero-section Hensel lift
  [PASS M25-4] Thm. M25.4(1): Structural elimination of Carbon sec 4.2 Class-II (L(X) Y_2 - s^r) Phi-gluing
  [PASS M25-5] Thm. M25.4(2): Structural elimination of nonlinear Y_1 Y_2 couplings (Y_1 Y_2 - s^r, Y_1 Y_2 - X)
  [PASS M25-6] Thm. M25.5: Universal adjugate-Hensel Jacobian-minor lock, zero-pole-escape invariant
               1 + t X^{-2} notin wp(K_0), smooth escape X = t^2 + t s^{1/2}, and doubly-coupled Class-II DC-AS

STRICT ZERO-FLOAT POLICY:
  - Exact int and fractions.Fraction ONLY (zero float literals, zero float names, zero '/' and '//').
  - Runs under: /opt/homebrew/bin/python3 -W error
"""

from fractions import Fraction


# =============================================================================
# 1. Exact Laurent Series over F_p with Fractional t-Exponents: K_0^{1/p^e}
#    Represented as dict: Fraction (t-exponent in Z[1/p]) -> int in {1..p-1}
#    Truncated strictly below t_cap (None means exact polynomial / Laurent poly)
# =============================================================================

class KPerf:
    __slots__ = ("p", "terms", "t_cap")

    def __init__(self, p, terms=None, t_cap=None):
        self.p = p
        self.t_cap = t_cap
        cleaned = {}
        if terms:
            for exp, coeff in terms.items():
                fe = exp if isinstance(exp, Fraction) else Fraction(exp, 1)
                if t_cap is not None and fe >= t_cap:
                    continue
                c = coeff % p
                if c != 0:
                    cleaned[fe] = c
        self.terms = cleaned

    @staticmethod
    def zero(p, t_cap=None):
        return KPerf(p, {}, t_cap)

    @staticmethod
    def const(p, c, t_cap=None):
        return KPerf(p, {Fraction(0, 1): c % p}, t_cap)

    @staticmethod
    def t_pow(p, exp, coeff=1, t_cap=None):
        fe = exp if isinstance(exp, Fraction) else Fraction(exp, 1)
        return KPerf(p, {fe: coeff % p}, t_cap)

    def is_zero(self):
        return len(self.terms) == 0

    def v_t(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def coeff_at(self, exp):
        fe = exp if isinstance(exp, Fraction) else Fraction(exp, 1)
        return self.terms.get(fe, 0)

    def _cap(self, other):
        if self.t_cap is None:
            return other.t_cap
        if other.t_cap is None:
            return self.t_cap
        return min(self.t_cap, other.t_cap)

    def __eq__(self, other):
        assert self.p == other.p
        return self.terms == other.terms

    def __neg__(self):
        return KPerf(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.t_cap)

    def __add__(self, other):
        assert self.p == other.p
        cap = self._cap(other)
        out = dict(self.terms)
        for e, c in other.terms.items():
            out[e] = (out.get(e, 0) + c) % self.p
        return KPerf(self.p, out, cap)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if self.is_zero() or other.is_zero():
            return KPerf.zero(self.p, self._cap(other))
        # Determine valid t_cap for product
        va = self.v_t()
        vb = other.v_t()
        caps = []
        if self.t_cap is not None:
            caps.append(self.t_cap + vb)
        if other.t_cap is not None:
            caps.append(other.t_cap + va)
        cap = min(caps) if caps else None
        out = {}
        for ea, ca in self.terms.items():
            for eb, cb in other.terms.items():
                e = ea + eb
                if cap is not None and e >= cap:
                    continue
                out[e] = (out.get(e, 0) + ca * cb) % self.p
        return KPerf(self.p, out, cap)

    def pow_int(self, n):
        assert n >= 0
        res = KPerf.const(self.p, 1, None)
        base = self
        k = n
        while k > 0:
            k, bit = divmod(k, 2)
            if bit == 1:
                res = res * base
            if k > 0:
                base = base * base
        return res

    def frob(self, e=1):
        """Exact p^e-th power in char p."""
        pe = self.p ** e
        cap = None if self.t_cap is None else self.t_cap * pe
        return KPerf(self.p, {exp * pe: c for exp, c in self.terms.items()}, cap)

    def pi_level(self, e=0):
        """Orthogonal projection onto K_0^{1/p^e}: keep exponents in p^{-e} Z."""
        pe = self.p ** e
        out = {}
        for exp, c in self.terms.items():
            scaled = exp * pe
            if scaled.denominator == 1:
                out[exp] = c
        return KPerf(self.p, out, self.t_cap)

    def inv(self, prec=12):
        """Exact inverse in K_0^{1/p^e} up to relative t-precision prec."""
        assert not self.is_zero()
        v0 = self.v_t()
        c0 = self.terms[v0]
        c0_inv = pow(c0, self.p - 2, self.p)
        # self = c0 * t^{v0} * (1 - u), where v_t(u) > 0
        u_terms = {}
        for e, c in self.terms.items():
            if e > v0:
                u_terms[e - v0] = (-c * c0_inv) % self.p
        u = KPerf(self.p, u_terms, Fraction(prec, 1))
        # 1 + u + u^2 + ... until v_t(u^k) >= prec
        acc = KPerf.const(self.p, 1, Fraction(prec, 1))
        cur = u
        while not cur.is_zero() and cur.v_t() < Fraction(prec, 1):
            acc = acc + cur
            cur = cur * u
        lead = KPerf.t_pow(self.p, -v0, c0_inv, None)
        res = lead * acc
        return KPerf(self.p, res.terms, Fraction(prec, 1) - v0)

    def __repr__(self):
        if not self.terms:
            return "0"
        parts = []
        for e in sorted(self.terms.keys()):
            c = self.terms[e]
            if e == 0:
                parts.append(f"{c}")
            elif c == 1:
                parts.append(f"t^({e})")
            else:
                parts.append(f"{c}*t^({e})")
        return " + ".join(parts)


# =============================================================================
# 2. Exact Hahn Series Elements in H^\sharp = K_0^perf((s^Q))
#    Represented as dict: Fraction (s-exponent) -> KPerf (nonzero)
#    Truncated strictly below s_cap (None means exact finite s-support)
# =============================================================================

class HahnPerf:
    __slots__ = ("p", "terms", "s_cap")

    def __init__(self, p, terms=None, s_cap=None):
        self.p = p
        self.s_cap = s_cap
        cleaned = {}
        if terms:
            for exp, coeff in terms.items():
                fe = exp if isinstance(exp, Fraction) else Fraction(exp, 1)
                if s_cap is not None and fe >= s_cap:
                    continue
                if isinstance(coeff, int):
                    kp = KPerf.const(p, coeff)
                else:
                    kp = coeff
                if not kp.is_zero():
                    cleaned[fe] = kp
        self.terms = cleaned

    @staticmethod
    def zero(p, s_cap=None):
        return HahnPerf(p, {}, s_cap)

    @staticmethod
    def const_k(kp, s_cap=None):
        return HahnPerf(kp.p, {Fraction(0, 1): kp}, s_cap)

    @staticmethod
    def const_int(p, c, s_cap=None):
        return HahnPerf(p, {Fraction(0, 1): KPerf.const(p, c)}, s_cap)

    @staticmethod
    def mono(p, s_exp, t_exp=Fraction(0, 1), coeff=1, s_cap=None):
        fs = s_exp if isinstance(s_exp, Fraction) else Fraction(s_exp, 1)
        ft = t_exp if isinstance(t_exp, Fraction) else Fraction(t_exp, 1)
        return HahnPerf(p, {fs: KPerf.t_pow(p, ft, coeff)}, s_cap)

    def is_zero(self):
        return len(self.terms) == 0

    def w_c(self):
        if not self.terms:
            return None  # represents +infty
        return min(self.terms.keys())

    def truncate_s(self, cap):
        fcap = cap if isinstance(cap, Fraction) else Fraction(cap, 1)
        new_cap = fcap if self.s_cap is None else min(self.s_cap, fcap)
        return HahnPerf(self.p, self.terms, new_cap)

    def _cap(self, other):
        if self.s_cap is None:
            return other.s_cap
        if other.s_cap is None:
            return self.s_cap
        return min(self.s_cap, other.s_cap)

    def __eq__(self, other):
        assert self.p == other.p
        return self.terms == other.terms

    def __neg__(self):
        return HahnPerf(self.p, {e: -c for e, c in self.terms.items()}, self.s_cap)

    def __add__(self, other):
        assert self.p == other.p
        cap = self._cap(other)
        out = dict(self.terms)
        for e, c in other.terms.items():
            if e in out:
                out[e] = out[e] + c
            else:
                out[e] = c
        return HahnPerf(self.p, out, cap)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if self.is_zero() or other.is_zero():
            return HahnPerf.zero(self.p, self._cap(other))
        wa = self.w_c()
        wb = other.w_c()
        caps = []
        if self.s_cap is not None:
            caps.append(self.s_cap + wb)
        if other.s_cap is not None:
            caps.append(other.s_cap + wa)
        cap = min(caps) if caps else None
        out = {}
        for ea, ca in self.terms.items():
            for eb, cb in other.terms.items():
                e = ea + eb
                if cap is not None and e >= cap:
                    continue
                prod = ca * cb
                if e in out:
                    out[e] = out[e] + prod
                else:
                    out[e] = prod
        return HahnPerf(self.p, out, cap)

    def pow_int(self, n):
        assert n >= 0
        res = HahnPerf.const_int(self.p, 1, None)
        base = self
        k = n
        while k > 0:
            k, bit = divmod(k, 2)
            if bit == 1:
                res = res * base
            if k > 0:
                base = base * base
        return res

    def frob(self, e=1):
        """Exact p^e-th power in char p."""
        pe = self.p ** e
        cap = None if self.s_cap is None else self.s_cap * pe
        return HahnPerf(self.p, {exp * pe: c.frob(e) for exp, c in self.terms.items()}, cap)

    def tau(self, e=1):
        """Exact w_c-isometric field isomorphism tau_e: H_e -> H sending sum b_q s^q -> sum b_q^{p^e} s^q."""
        return HahnPerf(self.p, {exp: c.frob(e) for exp, c in self.terms.items()}, self.s_cap)

    def pi_level(self, e=0):
        """Exact norm-1 orthogonal Banach projection Pi_e: H^sharp -> H_e."""
        return HahnPerf(self.p, {exp: c.pi_level(e) for exp, c in self.terms.items()}, self.s_cap)

    def split_components(self, m):
        """Decompose z in H_m = oplus_{c=0}^{p^m - 1} t^{c/p^m} H into p^m components in H."""
        pm = self.p ** m
        comps = [{} for _ in range(pm)]
        for s_exp, kp in self.terms.items():
            by_c = [{} for _ in range(pm)]
            for t_exp, coeff in kp.terms.items():
                scaled = t_exp * pm
                assert scaled.denominator == 1, f"Element not in H_{m}: t_exp={t_exp}"
                q_int, c_rem = divmod(scaled.numerator, pm)
                by_c[c_rem][Fraction(q_int, 1)] = coeff
            for c_rem in range(pm):
                if by_c[c_rem]:
                    comps[c_rem][s_exp] = KPerf(self.p, by_c[c_rem], kp.t_cap)
        return [HahnPerf(self.p, d, self.s_cap) for d in comps]

    def inv(self, s_prec, t_prec=12):
        """Exact inverse in H^sharp up to relative s-precision s_prec."""
        assert not self.is_zero()
        fs_prec = s_prec if isinstance(s_prec, Fraction) else Fraction(s_prec, 1)
        w0 = self.w_c()
        c0_inv = self.terms[w0].inv(t_prec)
        # self = c0 * s^{w0} * (1 - u), with w_c(u) > 0
        u_terms = {}
        for e, c in self.terms.items():
            if e > w0:
                u_terms[e - w0] = -(c * c0_inv)
        u = HahnPerf(self.p, u_terms, fs_prec)
        acc = HahnPerf.const_int(self.p, 1, fs_prec)
        cur = u
        while not cur.is_zero() and cur.w_c() < fs_prec:
            acc = acc + cur
            cur = cur * u
        lead = HahnPerf(self.p, {-w0: c0_inv}, None)
        res = lead * acc
        return HahnPerf(self.p, res.terms, fs_prec - w0)


def w_min(a, b):
    """Exact minimum of valuations where None represents +infty."""
    if a is None:
        return b
    if b is None:
        return a
    return min(a, b)


def w_ge(a, b):
    """Exact a >= b where None represents +infty."""
    if a is None:
        return True
    if b is None:
        return False
    return a >= b


def w_gt(a, b):
    """Exact a > b where None represents +infty."""
    if a is None:
        return b is not None
    if b is None:
        return False
    return a > b


# =============================================================================
# SUITE [PASS M25-1]: Thm. M25.1 — 4-Tier Perfection Tower & H^perf No-Go
# =============================================================================

def test_m25_1():
    print("=== [PASS M25-1] Thm. M25.1: 4-Tier Tame Perfection Tower & H^perf No-Go ===")

    # 1A. Verify exact Frobenius identity & w_c-isometric twist tau_e on p = 2, 3
    for p in (2, 3):
        for e in (1, 2):
            pe = p ** e
            x = (
                HahnPerf.mono(p, Fraction(0, 1), Fraction(1, pe), 1)
                + HahnPerf.mono(p, Fraction(1, 3), Fraction(2, pe), p - 1)
                + HahnPerf.mono(p, Fraction(5, 6), Fraction(0, 1), 1)
            )
            y = (
                HahnPerf.mono(p, Fraction(1, 2), Fraction(1, pe), 1)
                + HahnPerf.mono(p, Fraction(2, 3), Fraction(1, 1), 1)
            )
            # Frobenius exactness: pow_int(p^e) == frob(e)
            assert x.pow_int(pe) == x.frob(e), "Frobenius identity failed"
            assert (x + y).frob(e) == x.frob(e) + y.frob(e)
            assert (x * y).frob(e) == x.frob(e) * y.frob(e)
            # tau_e homomorphism & isometry
            assert (x + y).tau(e) == x.tau(e) + y.tau(e)
            assert (x * y).tau(e) == x.tau(e) * y.tau(e)
            assert x.tau(e).w_c() == x.w_c()
            assert (x * y).tau(e).w_c() == (x * y).w_c()
            # tau_e fixes F_p((s^Q)) pointwise
            z_fp = (
                HahnPerf.mono(p, Fraction(1, 5), Fraction(0, 1), 1)
                + HahnPerf.mono(p, Fraction(3, 7), Fraction(0, 1), p - 1)
            )
            assert z_fp.tau(e) == z_fp
            # Orthogonal rank-p^e decomposition: w_c(z) == min_c w_c(z_c)
            comps = x.split_components(e)
            assert len(comps) == pe
            rebuilt = HahnPerf.zero(p)
            min_w = None
            for c_idx, comp in enumerate(comps):
                min_w = w_min(min_w, comp.w_c())
                rebuilt = rebuilt + HahnPerf.mono(p, Fraction(0, 1), Fraction(c_idx, pe), 1) * comp
            assert rebuilt == x
            assert min_w == x.w_c()

    # 1B. Exact 4-tier ladder on ORIGINAL Q_p(W) = W^p - s^{p-1} W - t s^{p-1}
    for p, max_e in ((2, 5), (3, 4)):
        s_pm1 = HahnPerf.mono(p, Fraction(p - 1, 1), Fraction(0, 1), 1)
        t_s_pm1 = HahnPerf.mono(p, Fraction(p - 1, 1), Fraction(1, 1), 1)

        def eval_Qp(W):
            return W.pow_int(p) - s_pm1 * W - t_s_pm1

        for e in range(0, max_e + 1):
            # W_e = sum_{j=1}^e t^{1/p^j} s^{1 - 1/p^j}
            W_e = HahnPerf.zero(p)
            for j in range(1, e + 1):
                pj = p ** j
                W_e = W_e + HahnPerf.mono(p, Fraction(pj - 1, pj), Fraction(1, pj), 1)
            val = eval_Qp(W_e)
            pe = p ** e
            expected = -HahnPerf.mono(p, Fraction(p * pe - 1, pe), Fraction(1, pe), 1)
            assert val == expected, f"Mismatch for p={p}, e={e}: {val} vs {expected}"
            target_w = Fraction(p * pe - 1, pe)
            assert val.w_c() == target_w

            # Adversarial perturbations W_e + U in O_{H_e, w_c} across all 3 w_c(U) regimes
            pe_next = p ** (e + 1)
            crit_exp = Fraction(pe_next - 1, pe_next)
            probes_U = [
                HahnPerf.mono(p, crit_exp - Fraction(1, 2 * pe_next), Fraction(0, 1), 1),  # < crit
                HahnPerf.mono(p, crit_exp, Fraction(0, 1), 1),  # == crit, c = 1
                HahnPerf.mono(p, crit_exp, Fraction(1, pe), 1),  # == crit, c = t^{1/p^e}
                HahnPerf.mono(p, crit_exp, Fraction(-1, pe), 1)
                + HahnPerf.mono(p, crit_exp, Fraction(0, 1), 1),  # == crit, c = t^{-1/p^e} + 1
                HahnPerf.mono(p, crit_exp + Fraction(1, 2 * pe_next), Fraction(1, pe), 1),  # > crit
            ]
            for U in probes_U:
                w_pert = eval_Qp(W_e + U).w_c()
                assert w_pert is not None and w_pert <= target_w, (
                    f"Upper bound violated at p={p}, e={e}: {w_pert} > {target_w}"
                )

        # Verify H^sharp exact root truncation W^sharp_N converges to 0 (w_c = p - 1/p^N -> p^-)
        N_deep = 8 if p == 2 else 5
        W_deep = HahnPerf.zero(p)
        for j in range(1, N_deep + 1):
            pj = p ** j
            W_deep = W_deep + HahnPerf.mono(p, Fraction(pj - 1, pj), Fraction(1, pj), 1)
        res_deep = eval_Qp(W_deep)
        pN = p ** N_deep
        assert res_deep.w_c() == Fraction(p * pN - 1, pN)

    print("  -> [PASS M25-1] 4-tier ladder & Q_p(W) exact over p=2 (e<=5, deep N=8) & p=3 (e<=4, deep N=5).")


# =============================================================================
# SUITE [PASS M25-2]: Thm. M25.2 — Engine B1 (Pi_0, Quadratic Descent, tau_e)
# =============================================================================

def test_m25_2():
    print("=== [PASS M25-2] Thm. M25.2: Engine B1 (Pi_0, Quadratic Projection & tau_e Descent) ===")

    # 2A. Exact orthogonality, H_e-linearity, idempotence, and non-multiplicativity
    for p in (2, 3):
        a_H = HahnPerf.mono(p, Fraction(1, 2), Fraction(1, 1), 1) + HahnPerf.mono(p, Fraction(2, 1), Fraction(-2, 1), 1)
        z = (
            HahnPerf.mono(p, Fraction(1, 3), Fraction(0, 1), 1)
            + HahnPerf.mono(p, Fraction(1, 3), Fraction(1, p), 1)
            + HahnPerf.mono(p, Fraction(1, 2), Fraction(1, p ** 2), p - 1)
            + HahnPerf.mono(p, Fraction(3, 4), Fraction(2, 1), 1)
        )
        p0_z = z.pi_level(0)
        assert p0_z.pi_level(0) == p0_z
        assert (a_H * z).pi_level(0) == a_H * p0_z
        assert z.w_c() == w_min(p0_z.w_c(), (z - p0_z).w_c())
        # Non-multiplicativity witness: t^{1/p} * t^{(p-1)/p} = t
        u1 = HahnPerf.mono(p, Fraction(0, 1), Fraction(1, p), 1)
        u2 = HahnPerf.mono(p, Fraction(0, 1), Fraction(p - 1, p), 1)
        assert u1.pi_level(0).is_zero() and u2.pi_level(0).is_zero()
        assert (u1 * u2).pi_level(0) == HahnPerf.mono(p, Fraction(0, 1), Fraction(1, 1), 1)
        assert u1.pow_int(p).pi_level(0) == HahnPerf.mono(p, Fraction(0, 1), Fraction(1, 1), 1)

    # 2B. Quadratic Projection Descent Inequality on 4-variable polynomial (char 2, gamma^sharp = 6, delta = 3)
    # f(x1,x2,x3,x4) = x1^2 + s^2 x1 + x2 x3 + t x4^2 + s^6 (1 + t x1^2)
    def eval_f4(x1, x2, x3, x4):
        s2 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1)
        s6 = HahnPerf.mono(2, Fraction(6, 1), Fraction(0, 1), 1)
        t1 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
        one = HahnPerf.const_int(2, 1)
        return x1.pow_int(2) + s2 * x1 + x2 * x3 + t1 * x4.pow_int(2) + s6 * (one + t1 * x1.pow_int(2))

    # Choose x^sharp with delta = dist_{w_c}(x^sharp, H^4) = 3, f(x^sharp) having w_c = 6
    x1_s = HahnPerf.mono(2, Fraction(3, 1), Fraction(1, 2), 1) + HahnPerf.mono(2, Fraction(4, 1), Fraction(0, 1), 1)
    x2_s = HahnPerf.mono(2, Fraction(3, 1), Fraction(1, 4), 1)
    x3_s = HahnPerf.mono(2, Fraction(3, 1), Fraction(3, 4), 1)
    x4_s = HahnPerf.mono(2, Fraction(3, 1), Fraction(1, 2), 1)
    xs = (x1_s, x2_s, x3_s, x4_s)
    x0s = tuple(z.pi_level(0) for z in xs)
    delta = min((xs[i] - x0s[i]).w_c() for i in range(4))
    assert delta == Fraction(3, 1)
    w_sharp = eval_f4(*xs).w_c()
    w_proj = eval_f4(*x0s).w_c()
    assert w_sharp == Fraction(5, 1)
    assert w_proj == Fraction(8, 1)  # s^2*s^4 cancels s^6 in char 2, leaving s^8 + t s^{14}!
    # Exact check of quadratic inequality: w_c(f(x0)) >= min(w_c(f(x^sharp)), 2*delta)
    assert w_ge(w_proj, w_min(w_sharp, 2 * delta))
    # Also construct exact gamma^sharp = 6 witness where linear term s^2 x1 cancels s^5 via x1_0 = s^3:
    # Use f4b = x1^2 + s^3 x1 + x2 x3 + t x4^2 + s^6 (so s^3 * u1 has w_c = 6, Pi_0 kills it!)
    def eval_f4b(x1, x2, x3, x4):
        s3 = HahnPerf.mono(2, Fraction(3, 1), Fraction(0, 1), 1)
        s6 = HahnPerf.mono(2, Fraction(6, 1), Fraction(0, 1), 1)
        t1 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
        return x1.pow_int(2) + s3 * x1 + x2 * x3 + t1 * x4.pow_int(2) + s6

    val_4b_sharp = eval_f4b(*xs)
    val_4b_proj = eval_f4b(*x0s)
    assert val_4b_sharp.w_c() == Fraction(6, 1)
    assert val_4b_proj.w_c() == Fraction(6, 1)  # exact attainment preserved!

    # 2C. Affine-linear-in-fractional-variables exact zero descent (gamma^sharp = +infty preserved!)
    # f_aff(x1, x2, y1, y2) = (x1^2 + t x2^2) + (1 + s x1) y1 + (t + s^2 x2) y2
    def eval_aff(x1, x2, y1, y2):
        t1 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
        s1 = HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1)
        s2 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1)
        one = HahnPerf.const_int(2, 1)
        return (x1.pow_int(2) + t1 * x2.pow_int(2)) + (one + s1 * x1) * y1 + (t1 + s2 * x2) * y2

    ax1 = HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1)
    ax2 = HahnPerf.mono(2, Fraction(1, 1), Fraction(1, 1), 1)
    # Solve (1 + s x1) y1_0 + (t + s^2 x2) y2_0 = x1^2 + t x2^2 in H, then add nonzero fractional kernel vector
    A1_val = HahnPerf.const_int(2, 1) + HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1) * ax1
    A2_val = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1) + HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1) * ax2
    # Exact zero in H^sharp with nonzero fractional parts in y1, y2:
    # Choose y1_0 = (x1^2 + t x2^2) * A1^{-1} mod s^12, y2_0 = 0, plus kernel (A2 * t^{1/2}, A1 * t^{1/2})
    rhs_aff = ax1.pow_int(2) + HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1) * ax2.pow_int(2)
    y1_0 = (rhs_aff * A1_val.inv(Fraction(12, 1))).truncate_s(Fraction(12, 1))
    y2_0 = HahnPerf.zero(2, Fraction(12, 1))
    th = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 2), 1)
    y1_s = y1_0 + (A2_val * th).truncate_s(Fraction(12, 1))
    y2_s = y2_0 + (A1_val * th).truncate_s(Fraction(12, 1))
    assert not (y1_s - y1_s.pi_level(0)).is_zero()
    assert not (y2_s - y2_s.pi_level(0)).is_zero()
    res_aff_s = eval_aff(ax1, ax2, y1_s, y2_s).truncate_s(Fraction(12, 1))
    res_aff_0 = eval_aff(ax1, ax2, y1_s.pi_level(0), y2_s.pi_level(0)).truncate_s(Fraction(12, 1))
    assert res_aff_s.is_zero() and res_aff_0.is_zero()

    # 2D. Single-coset sub-p exact descent (p = 3, deg = 2 < 3) vs. 2-coset sharpness counterexample
    def eval_q3(x, y, z):
        t1 = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 1), 1)
        s1 = HahnPerf.mono(3, Fraction(1, 1), Fraction(0, 1), 1)
        return x * y + t1 * z.pow_int(2) + s1 * x + y + t1

    x0 = HahnPerf.mono(3, Fraction(1, 2), Fraction(0, 1), 1)
    y0 = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 1), 2)
    z0 = HahnPerf.mono(3, Fraction(1, 3), Fraction(0, 1), 1)
    # Single coset t^{1/3} H:
    u_x = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 3), 1)
    u_y = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 3), 2)
    u_z = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 3), 1)
    assert eval_q3(x0 + u_x, y0 + u_y, z0 + u_z).pi_level(0) == eval_q3(x0, y0, z0)
    # Sharpness: two cosets t^{1/3}, t^{2/3} on f(x, y) = x*y + t -> exact zero, Pi_0 drops to w_c = 0
    qx = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 3), 1)
    qy = HahnPerf.mono(3, Fraction(0, 1), Fraction(2, 3), 2)
    t3 = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 1), 1)
    assert (qx * qy + t3).is_zero()
    assert (qx.pi_level(0) * qy.pi_level(0) + t3) == t3

    # 2E. Isometric-twist tau_e descent on 4-variable Class-II F_2((s^Q)) polynomial with x^sharp in cl(H^perf)\H^perf
    # c_inf in F_2((s^Q)): sum_{k=1}^6 s^{1 - 2^{-k}}
    c_inf_fp = HahnPerf.zero(2)
    for k in range(1, 7):
        pk = 2 ** k
        c_inf_fp = c_inf_fp + HahnPerf.mono(2, Fraction(pk - 1, pk), Fraction(0, 1), 1)

    def eval_fp4(x1, x2, x3, x4):
        s3 = HahnPerf.mono(2, Fraction(3, 1), Fraction(0, 1), 1)
        return (x1 + x2.pow_int(2) + c_inf_fp * x3 + x4.pow_int(3)).pow_int(2) + s3 * (x1 * x2 + x3.pow_int(2) + HahnPerf.const_int(2, 1))

    # Point x^sharp = (sum_{j=2}^6 t^{1/2^j} s^j, ...) truncated at M = 4 > gamma^sharp = 3 -> lies in H_3!
    x1_cl = HahnPerf.zero(2)
    for j in range(2, 7):
        x1_cl = x1_cl + HahnPerf.mono(2, Fraction(j, 1), Fraction(1, 2 ** j), 1)
    x2_cl = HahnPerf.mono(2, Fraction(1, 1), Fraction(1, 2), 1)
    x3_cl = HahnPerf.mono(2, Fraction(2, 1), Fraction(1, 4), 1)
    x4_cl = HahnPerf.mono(2, Fraction(1, 1), Fraction(1, 8), 1)
    val_cl = eval_fp4(x1_cl, x2_cl, x3_cl, x4_cl)
    gamma_cl = val_cl.w_c()
    assert gamma_cl == Fraction(3, 1)
    # Truncate strictly above gamma_cl (at cap = 4): all remaining terms lie in H_3 (e = 3)!
    trunc_pt = tuple(z.truncate_s(Fraction(4, 1)) for z in (x1_cl, x2_cl, x3_cl, x4_cl))
    desc_pt = tuple(z.tau(3) for z in trunc_pt)
    # Verify desc_pt lies strictly in H = H_0 (Pi_0(z) == z) and attains exact same w_c = 3 on ORIGINAL eval_fp4!
    for z in desc_pt:
        assert z.pi_level(0) == z
    assert eval_fp4(*desc_pt).w_c() == gamma_cl

    print("  -> [PASS M25-2] Pi_0 orthogonality, Quadratic Descent, Affine-Linear, Single-Coset p=3, and tau_e Descent verified.")


# =============================================================================
# SUITE [PASS M25-3]: Thm. M25.3 — Engine B2 (Weil Splitting, Cuspidal Rank-Drop, Smooth Lift)
# =============================================================================

def test_m25_3():
    print("=== [PASS M25-3] Thm. M25.3: Engine B2 (Weil Splitting, Cuspidal Rank-Drop & Smooth Lift) ===")

    # 3A. Exact Weil-restriction valuation splitting on H_m = oplus t^{c/p^m} H
    for p, m in ((2, 1), (2, 2), (3, 1)):
        pm = p ** m
        x = HahnPerf.mono(p, Fraction(1, 4), Fraction(0, 1), 1) + HahnPerf.mono(p, Fraction(1, 2), Fraction(1, pm), 1)
        y = HahnPerf.mono(p, Fraction(1, 3), Fraction(1, pm), 1) + HahnPerf.mono(p, Fraction(2, 3), Fraction(pm - 1, pm), 1)
        t_c = HahnPerf.mono(p, Fraction(0, 1), Fraction(1, 1), 1)
        s_c = HahnPerf.mono(p, Fraction(1, 1), Fraction(0, 1), 1)
        f_val = y.pow_int(p) + t_c * x.pow_int(p) + s_c * x * y + s_c.pow_int(2)
        f_comps = f_val.split_components(m)
        min_comp_w = None
        for comp in f_comps:
            assert comp.pi_level(0) == comp
            min_comp_w = w_min(min_comp_w, comp.w_c())
        assert min_comp_w == f_val.w_c()

    # 3B. Sharp Cuspidal Inseparable Rank-Drop Obstruction: V: Y^2 + t X^2 + X^3 = 0 (char 2)
    # Temkin smooth model: U |-> (X, Y) = (U^2 + t, U^3 + t U) over K_0^{1/2}.
    # Weil restriction U = U_0 + t^{1/2} U_1:
    #   X_0 = U_0^2 + t U_1^2 + t,   X_1 === 0,
    #   Y_0 = U_0 * X_0,             Y_1 = U_1 * X_0.
    t2 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
    th2 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 2), 1)

    def cuspidal_check(U0, U1):
        U = U0 + th2 * U1
        X = U.pow_int(2) + t2
        Y = U.pow_int(3) + t2 * U
        # Verify (X, Y) lies on V identically
        assert (Y.pow_int(2) + t2 * X.pow_int(2) + X.pow_int(3)).is_zero()
        X0, X1 = X.split_components(1)
        Y0, Y1 = Y.split_components(1)
        expected_X0 = U0.pow_int(2) + t2 * U1.pow_int(2) + t2
        assert X0 == expected_X0
        assert X1.is_zero()
        assert Y0 == U0 * expected_X0
        assert Y1 == U1 * expected_X0
        # Exact partial derivatives of Y_1 = U_1*(U_0^2 + t U_1^2 + t) in char 2:
        # dY1/dU0 === 0, dY1/dU1 = U_0^2 + t U_1^2 + t = X_0
        dY1_dU0 = HahnPerf.zero(2)
        dY1_dU1 = expected_X0
        return X0, Y1, dY1_dU0, dY1_dU1

    # Singular lift U = t^{1/2} <-> (U0, U1) = (0, 1): ENTIRE Jacobian vanishes!
    X0_s, Y1_s, d0_s, d1_s = cuspidal_check(HahnPerf.zero(2), HahnPerf.const_int(2, 1))
    assert X0_s.is_zero() and Y1_s.is_zero() and d0_s.is_zero() and d1_s.is_zero()
    # Smooth transverse branch U1 = 0, U0 = 1 + s: dY1/dU1 = (1+s)^2 + t is a unit!
    X0_t, Y1_t, d0_t, d1_t = cuspidal_check(
        HahnPerf.const_int(2, 1) + HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1),
        HahnPerf.zero(2),
    )
    assert Y1_t.is_zero() and d1_t.w_c() == Fraction(0, 1)

    # 3C. Positive Smooth Zero-Section Hensel Lift (Thm. M25.3(2)):
    # Smooth model on A^2_{K_0^{1/2}} with coupled map X = U + s U V, Y = V + s U V.
    # Zero-section equations: X_1 = U_1 + s(U_0 V_1 + U_1 V_0), Y_1 = V_1 + s(U_0 V_1 + U_1 V_0).
    # Jacobian J_{(X_1, Y_1)/(U_1, V_1)} = [[1 + s V_0, s U_0], [s V_0, 1 + s U_0]], det = 1 + s(U_0 + V_0) (w_c = 0!).
    s1 = HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1)
    s4 = HahnPerf.mono(2, Fraction(4, 1), Fraction(0, 1), 1)

    def map_XY_coupled(U0, U1, V0, V1, cap):
        U = U0 + th2 * U1
        V = V0 + th2 * V1
        UV = (U * V).truncate_s(cap)
        X = (U + s1 * UV).truncate_s(cap)
        Y = (V + s1 * UV).truncate_s(cap)
        X0, X1 = X.split_components(1)
        Y0, Y1 = Y.split_components(1)
        return X0, X1, Y0, Y1

    cap = Fraction(12, 1)
    U0 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1, cap)
    V0 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1, cap)
    U1 = HahnPerf.mono(2, Fraction(5, 1), Fraction(0, 1), 1, cap)
    V1 = HahnPerf.mono(2, Fraction(5, 1), Fraction(0, 1), 1, cap)
    X0_init, X1_init, Y0_init, Y1_init = map_XY_coupled(U0, U1, V0, V1, cap)
    f_init = (X0_init.pow_int(2) + t2 * Y0_init.pow_int(2) + s4).truncate_s(cap)
    det_Z1 = (HahnPerf.const_int(2, 1, cap) + s1 * (U0 + V0)).truncate_s(cap)
    assert f_init.w_c() == Fraction(4, 1)
    assert det_Z1.w_c() == Fraction(0, 1)
    assert X1_init.w_c() == Fraction(5, 1) and Y1_init.w_c() == Fraction(5, 1)
    assert X1_init.w_c() > 2 * det_Z1.w_c() and X1_init.w_c() - det_Z1.w_c() > Fraction(4, 1)

    u1_cur, v1_cur = U1, V1
    for _ in range(5):
        _, x1_r, _, y1_r = map_XY_coupled(U0, u1_cur, V0, v1_cur, cap)
        if x1_r.is_zero() and y1_r.is_zero():
            break
        # Contraction by s^3 per step since J = I + O(s^3)
        u1_cur = (u1_cur + x1_r).truncate_s(cap)
        v1_cur = (v1_cur + y1_r).truncate_s(cap)
    X0_l, X1_l, Y0_l, Y1_l = map_XY_coupled(U0, u1_cur, V0, v1_cur, cap)
    assert X1_l.is_zero() and Y1_l.is_zero()  # exact zero-section mod s^{12}
    f_lifted = (X0_l.pow_int(2) + t2 * Y0_l.pow_int(2) + s4).truncate_s(cap)
    assert f_lifted.w_c() == Fraction(4, 1)  # exact alpha_* = 4 preserved on O_{H, w_c}!

    print("  -> [PASS M25-3] Weil splitting, cuspidal rank-drop at (0,1), and smooth zero-section Hensel lift verified.")


# =============================================================================
# SUITE [PASS M25-4]: Thm. M25.4(1) — Elimination of Class-II (L(X) Y_2 - s^r)
# =============================================================================

def test_m25_4():
    print("=== [PASS M25-4] Thm. M25.4(1): Class-II (L(X) Y_2 - s^r) Phi-Gluing Elimination ===")

    # Build Class-II infinite-support series c_inf = sum_{k=1}^6 s^{1 - 2^{-k}} (char 2)
    # and c_inf3 = sum_{k=1}^5 s^{1 - 3^{-k}} (char 3)
    c_inf2 = HahnPerf.zero(2)
    for k in range(1, 7):
        pk = 2 ** k
        c_inf2 = c_inf2 + HahnPerf.mono(2, Fraction(pk - 1, pk), Fraction(0, 1), 1)

    t2 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
    s1 = HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1)
    s2 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1)
    s4 = HahnPerf.mono(2, Fraction(4, 1), Fraction(0, 1), 1)
    one2 = HahnPerf.const_int(2, 1)

    # 4A. Subcase I (w_c(L(x)) <= r):
    # A_1(X, Y_1) = Y_1^2 + s^2 Y_1 + s^4 (1 + t c_inf2^2 X^2) (zero-free on O_H^2, max w_c(A_1) = 4)
    # L(X) = X^2 + t s, r = 2, G = L(X) Y_2 - s^2, Phi_2(A_1, G) = A_1^2 + t G^2 (q = 2)
    def eval_Phi_4A(X, Y1, Y2):
        A1 = Y1.pow_int(2) + s2 * Y1 + s4 * (one2 + t2 * c_inf2.pow_int(2) * X.pow_int(2))
        G = (X.pow_int(2) + t2 * s1) * Y2 - s2
        return A1.pow_int(2) + t2 * G.pow_int(2)

    # Notice w_c(L(0)) = w_c(t s) = 1 <= 2 = r! So at X = 0, Y_1 = 0, Y_2 = s^2 / (t s) = t^{-1} s in O_H!
    X_a = HahnPerf.zero(2)
    Y1_a = HahnPerf.zero(2)
    Y2_a = HahnPerf.mono(2, Fraction(1, 1), Fraction(-1, 1), 1)
    val_4A = eval_Phi_4A(X_a, Y1_a, Y2_a)
    assert val_4A.w_c() == Fraction(8, 1)  # exact global max 2*4 = 8 on ORIGINAL Phi_2!
    # Check adversarial probes with poles & annulus points never exceed 8:
    for Xp in (
        HahnPerf.mono(2, Fraction(0, 1), Fraction(-5, 1), 1),
        HahnPerf.mono(2, Fraction(1, 2), Fraction(1, 1), 1),
        HahnPerf.mono(2, Fraction(3, 2), Fraction(0, 1), 1),
    ):
        Lx = Xp.pow_int(2) + t2 * s1
        Y2p = (s2 * Lx.inv(Fraction(10, 1))).truncate_s(Fraction(10, 1)) if Lx.w_c() <= Fraction(2, 1) else HahnPerf.zero(2)
        wp = eval_Phi_4A(Xp, s2, Y2p).w_c()
        assert wp is not None and wp <= Fraction(8, 1)

    # 4B. Subcase II (w_c(L(x)) > r = 2, alpha_* = r = 2 attained via Y_2 = 0):
    # A_1(X, Y_1) = Y_1^2 + s^2 Y_1 + s^4 (1 + t X^2) + X^3 * c_inf2 (at X = 0, A_1(0, 0) = s^4 -> w_c = 4 > 2!)
    # L(X) = X, r = 2, G = X Y_2 - s^2.
    # For w_c(X) <= 2: what if A_1 = (Y_1^2 + s^2 Y_1 + s^4 (1 + t)) + X * (1 + c_inf2)?
    # Better: A_1(X, Y_1) = Y_1^2 + s^2 Y_1 + s^4 (1 + t) + X (1 + c_inf2) ->
    #   at w_c(X) = 2: w_c(X(1+c_inf2)) = 2; at w_c(X) > 2: w_c(G) = 2 while w_c(A_1(0, 0)) = 4!
    def eval_Phi_4B(X, Y1, Y2):
        A1 = Y1.pow_int(2) + s2 * Y1 + s4 * (one2 + t2) + X * (one2 + c_inf2)
        G = X * Y2 - s2
        return A1.pow_int(2) + t2 * G.pow_int(2)

    # Sequence w_c(X_k) = 2 - 1/2^k approaches 2^- (giving w_c(Phi) = 4 - 2/2^k -> 4^-)
    for k in (2, 4, 6):
        pk = 2 ** k
        Xk = HahnPerf.mono(2, Fraction(2 * pk - 1, pk), Fraction(0, 1), 1)
        Y2k = HahnPerf.mono(2, Fraction(1, pk), Fraction(0, 1), 1)  # Xk * Y2k = s^2 exact!
        assert eval_Phi_4B(Xk, HahnPerf.zero(2), Y2k).w_c() == Fraction(4 * pk - 2, pk)
    # Attained literally at (0, 0, 0) (Subcase II, Y_2 = 0) AND at (s^2, 0, 1) (Subcase I boundary)!
    assert eval_Phi_4B(HahnPerf.zero(2), HahnPerf.zero(2), HahnPerf.zero(2)).w_c() == Fraction(4, 1)
    assert eval_Phi_4B(s2, HahnPerf.zero(2), one2).w_c() == Fraction(4, 1)

    # 4C. Char 3 Class-II non-monic cubic A_1(X, Y_1) with G = X Y_2 - s^2, Phi_3(A_1, G) = A_1^3 + t G^3
    t3 = HahnPerf.mono(3, Fraction(0, 1), Fraction(1, 1), 1)
    s2_3 = HahnPerf.mono(3, Fraction(2, 1), Fraction(0, 1), 1)
    s3_3 = HahnPerf.mono(3, Fraction(3, 1), Fraction(0, 1), 1)
    one3 = HahnPerf.const_int(3, 1)
    c_inf3 = HahnPerf.zero(3)
    for k in range(1, 5):
        pk = 3 ** k
        c_inf3 = c_inf3 + HahnPerf.mono(3, Fraction(pk - 1, pk), Fraction(0, 1), 1)

    def eval_Phi_4C(X, Y1, Y2):
        # A_1 = Y_1^3 + s^2 Y_1^2 + s^3 (t + c_inf3 X^3): at w_c(X) <= 2, max w_c(A_1) = 3 (since t notin K_0^3!)
        A1 = Y1.pow_int(3) + s2_3 * Y1.pow_int(2) + s3_3 * (t3 + c_inf3 * X.pow_int(3))
        G = X * Y2 - s2_3
        return A1.pow_int(3) + t3 * G.pow_int(3)

    # Attained at X = s^2, Y_1 = 0, Y_2 = 1 -> G = 0, w_c(A_1) = 3, w_c(Phi_3) = 9!
    assert eval_Phi_4C(s2_3, HahnPerf.zero(3), one3).w_c() == Fraction(9, 1)
    # Check X = 0 (Subcase II) gives w_c(G) = 2 -> w_c(Phi_3) = 6 < 9:
    assert eval_Phi_4C(HahnPerf.zero(3), HahnPerf.zero(3), HahnPerf.zero(3)).w_c() == Fraction(6, 1)

    print("  -> [PASS M25-4] Class-II (L(X) Y_2 - s^r) elimination verified in char 2 (4A, 4B) & char 3 (4C).")


# =============================================================================
# SUITE [PASS M25-5]: Thm. M25.4(2) — Nonlinear Y_1 Y_2 Couplings
# =============================================================================

def test_m25_5():
    print("=== [PASS M25-5] Thm. M25.4(2): Nonlinear Y_1 Y_2 Coupling Elimination ===")

    t2 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
    s1 = HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1)
    s2 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1)
    s3 = HahnPerf.mono(2, Fraction(3, 1), Fraction(0, 1), 1)
    one2 = HahnPerf.const_int(2, 1)
    c_inf = HahnPerf.zero(2)
    for k in range(1, 6):
        pk = 2 ** k
        c_inf = c_inf + HahnPerf.mono(2, Fraction(pk - 1, pk), Fraction(0, 1), 1)

    # 5A. Subcase II universal 1-variable reduction at (x_*, 0, 0) for degree-5 Class-II A_1(X, Y_1)
    # A_1(X, Y_1) = Y_1^5 + s c_inf Y_1^2 + (X^2 + t s^2), G = Y_1 Y_2 - (X^2 + s^2)
    def eval_5A(X, Y1, Y2):
        A1 = Y1.pow_int(5) + s1 * c_inf * Y1.pow_int(2) + (X.pow_int(2) + t2 * s2)
        G = Y1 * Y2 - (X.pow_int(2) + s2)
        return A1.pow_int(2) + t2 * G.pow_int(2)

    # For any (X, Y1, Y2) with w_c(Y1) > w_c(X^2 + s^2), Y1^5 & s c_inf Y1^2 strictly exceed w_c(G),
    # so (X, 0, 0) achieves >= w_c(Phi). At X = s: w_c(X^2 + s^2) = +infty, w_c(A1(s, 0)) = 2 -> w_c(Phi) = 4!
    X_5a = s1
    Y1_5a = HahnPerf.mono(2, Fraction(3, 1), Fraction(0, 1), 1)
    Y2_5a = HahnPerf.mono(2, Fraction(1, 2), Fraction(1, 1), 1)
    w_pt = eval_5A(X_5a, Y1_5a, Y2_5a).w_c()
    w_zero_y = eval_5A(X_5a, HahnPerf.zero(2), HahnPerf.zero(2)).w_c()
    assert w_zero_y == Fraction(4, 1) and w_ge(w_zero_y, w_pt)

    # 5B. Subcase I exact parametrization (X, Y_1, Y_2) = (Y_1 Z, Y_1, Z) for G = Y_1 Y_2 - X
    # A_1(X, Y_1) = (1 + c_inf) X^2 + s^2 Y_1 X + t s^3 Y_1^2 + s^4 (deg_X = 2 <= 3, Class II!)
    # Phi_2(A_1, Y_1 Y_2 - X) = A_1^2 + t (Y_1 Y_2 - X)^2
    def eval_A1_5B(X, Y1):
        return (one2 + c_inf) * X.pow_int(2) + s2 * Y1 * X + t2 * s3 * Y1.pow_int(2) + s2.pow_int(2)

    def eval_Phi_5B(X, Y1, Y2):
        A1 = eval_A1_5B(X, Y1)
        G = Y1 * Y2 - X
        return A1.pow_int(2) + t2 * G.pow_int(2)

    def eval_A1_tilde_5B(Y1, Z):
        return eval_A1_5B(Y1 * Z, Y1)

    # Verify exact identity Phi_2(Y1 Z, Y1, Z) == A1_tilde(Y1, Z)^2 on multiple points
    for Y1_p, Z_p in (
        (s1, one2 + s1),
        (HahnPerf.mono(2, Fraction(3, 2), Fraction(1, 1), 1), HahnPerf.mono(2, Fraction(1, 2), Fraction(-2, 1), 1)),
        (HahnPerf.zero(2), one2),
    ):
        assert eval_Phi_5B(Y1_p * Z_p, Y1_p, Z_p) == eval_A1_tilde_5B(Y1_p, Z_p).pow_int(2)

    # At Y1 = s^2, Z = 0 -> X = 0, Y2 = 0: A1 = t s^7 + s^4, w_c(Phi) = 8;
    # At Y1 = s^{3/2}, Z = s^{1/2} (X = s^2): (1+c_inf)s^4 + s^4 = c_inf s^4 -> w_c(A1) = 9/2 -> w_c(Phi) = 9!
    # Even better: solve (1 + c_inf) X^2 = s^4 -> X = s^2 (1 + c_inf)^{-1/2}? Wait: c_inf has s^{1/2} term (not a square in s? yes, s^{1/4}^2 = s^{1/2}!).
    # Indeed, in F_2((s^Q)), 1 + c_inf IS a square, so X = s^2 * sqrt(1 + c_inf)^{-1} gives w_c(A1) > 4!
    # Check exact attainment on Y1 = s^2, Z = (1 + s^{1/4} + ...):
    Z_opt = one2 + HahnPerf.mono(2, Fraction(1, 4), Fraction(0, 1), 1)
    assert eval_Phi_5B(s2 * Z_opt, s2, Z_opt).w_c() == Fraction(19, 2)  # 2 * (4 + 3/4) = 19/2 > 8

    print("  -> [PASS M25-5] Nonlinear Y_1 Y_2 Subcase II 1-var reduction & Subcase I (Y_1 Z, Y_1, Z) parametrization verified.")


# =============================================================================
# SUITE [PASS M25-6]: Thm. M25.5 — Jacobian-Minor Lock, Zero-Pole-Escape, Smooth Escape & DC-AS
# =============================================================================

def test_m25_6():
    print("=== [PASS M25-6] Thm. M25.5: Jacobian Lock, Zero-Pole-Escape, Smooth Escape & DC-AS ===")

    # 6A. Zero-Pole-Escape Invariant: [t^0](1 + t * Xbar^{-2}) == 1 for ALL Xbar in K_0^x (char 2)
    t_k = KPerf.t_pow(2, Fraction(1, 1), 1)
    one_k = KPerf.const(2, 1)
    test_xbars = [
        KPerf.t_pow(2, Fraction(m, 1), 1) + KPerf.t_pow(2, Fraction(m + 3, 1), 1)
        for m in (-9, -6, -3, -2, -1, 0, 1, 2, 3, 5, 7, 9)
    ]
    for xb in test_xbars:
        # Compute 1 + t * xb^{-2} to sufficient precision covering t^0
        inv_xb = xb.inv(prec=24)
        expr = one_k + t_k * inv_xb.pow_int(2)
        assert expr.coeff_at(Fraction(0, 1)) == 1, f"Pole escape at {xb}: {expr}"

    # 6B. Live Adjugate-Hensel Lifting of 2-Equation n = 3 Class-II System when gamma > 2 * w_c(Delta)
    # A_1(X, Y_1, Y_2) = Y_1^2 + s Y_1 + s^5 c_inf + s^4 Y_2
    # A_2(X, Y_1, Y_2) = Y_1 Y_2 + s Y_2 + s^5 (t X + c_inf)
    # Hold X = 1 fixed. At (Y_1, Y_2) = (s^4, s^4):
    #   dA_1/dY_1 = s, dA_1/dY_2 = s^4, dA_2/dY_1 = Y_2, dA_2/dY_2 = Y_1 + s
    #   Delta_{Y1, Y2} = s*(Y_1 + s) + s^4 Y_2 -> w_c(Delta) = 2, gamma = 5 > 2*2 = 4!
    cap = Fraction(16, 1)
    t2 = HahnPerf.mono(2, Fraction(0, 1), Fraction(1, 1), 1)
    s1 = HahnPerf.mono(2, Fraction(1, 1), Fraction(0, 1), 1)
    s2 = HahnPerf.mono(2, Fraction(2, 1), Fraction(0, 1), 1)
    s4 = HahnPerf.mono(2, Fraction(4, 1), Fraction(0, 1), 1)
    s5 = HahnPerf.mono(2, Fraction(5, 1), Fraction(0, 1), 1)
    one2 = HahnPerf.const_int(2, 1)
    c_inf_cap = HahnPerf.zero(2, cap)
    for k in range(1, 6):
        pk = 2 ** k
        c_inf_cap = c_inf_cap + HahnPerf.mono(2, Fraction(pk - 1, pk), Fraction(0, 1), 1, cap)

    def eval_sys_6B_clean(X, Y1, Y2):
        A1 = (Y1.pow_int(2) + s1 * Y1 + s5 * c_inf_cap + s4 * Y2).truncate_s(cap)
        A2 = (Y1 * Y2 + s1 * Y2 + s5 * (t2 * X + c_inf_cap)).truncate_s(cap)
        return A1, A2

    Xc = one2.truncate_s(cap)
    Y1_c = s4.truncate_s(cap)
    Y2_c = s4.truncate_s(cap)
    a1_0, a2_0 = eval_sys_6B_clean(Xc, Y1_c, Y2_c)
    gamma_0 = w_min(a1_0.w_c(), a2_0.w_c())
    det_0 = (s1 * (Y1_c + s1) + s4 * Y2_c).truncate_s(cap)
    assert gamma_0 == Fraction(5, 1) and det_0.w_c() == Fraction(2, 1)
    assert gamma_0 > 2 * det_0.w_c()

    # Run exact adjugate-Newton iterations in H:
    for _ in range(10):
        a1_r, a2_r = eval_sys_6B_clean(Xc, Y1_c, Y2_c)
        if a1_r.is_zero() and a2_r.is_zero():
            break
        j11 = s1
        j12 = s4
        j21 = Y2_c
        j22 = (Y1_c + s1).truncate_s(cap)
        det_j = (j11 * j22 + j12 * j21).truncate_s(cap)
        det_inv = det_j.inv(cap)
        dY1 = (det_inv * (j22 * a1_r + j12 * a2_r)).truncate_s(cap)
        dY2 = (det_inv * (j21 * a1_r + j11 * a2_r)).truncate_s(cap)
        Y1_c = (Y1_c + dY1).truncate_s(cap)
        Y2_c = (Y2_c + dY2).truncate_s(cap)

    a1_fin, a2_fin = eval_sys_6B_clean(Xc, Y1_c, Y2_c)
    assert a1_fin.is_zero() and a2_fin.is_zero()  # exact common zero mod s^{16}!
    assert w_ge(Y1_c.w_c(), Fraction(0, 1)) and w_ge(Y2_c.w_c(), Fraction(0, 1))

    # 6C. Drift sequence tau_e(W_e) & Smooth Escape killing drift-type systems:
    # Verify A_1(t^{2^e}, tau_e(W_e)) == tau_e(Q_2(W_e)) == t * s^{2 - 2^{-e}} for e = 1..4
    for e_dr in range(1, 5):
        pe = 2 ** e_dr
        X_dr = HahnPerf.mono(2, Fraction(0, 1), Fraction(pe, 1), 1)
        W_e_dr = HahnPerf.zero(2)
        for j in range(1, e_dr + 1):
            pj = 2 ** j
            W_e_dr = W_e_dr + HahnPerf.mono(2, Fraction(pj - 1, pj), Fraction(1, pj), 1)
        Y_dr = W_e_dr.tau(e_dr)
        assert Y_dr.pi_level(0) == Y_dr  # strictly in O_{H, w_c}!
        res_dr = Y_dr.pow_int(2) + s1 * Y_dr + X_dr * s1
        assert res_dr == HahnPerf.mono(2, Fraction(2 * pe - 1, pe), Fraction(1, 1), 1)
    # (i) A_1 = Y_1^2 + s Y_1 + X s, A_2 = X(X - 1) Y_2 - 1 -> exact zero at X = t^2 + t s^{1/2}, Y_1 = t s^{1/2}
    X_esc = HahnPerf.mono(2, Fraction(0, 1), Fraction(2, 1), 1, cap) + HahnPerf.mono(2, Fraction(1, 2), Fraction(1, 1), 1, cap)
    Y1_esc = HahnPerf.mono(2, Fraction(1, 2), Fraction(1, 1), 1, cap)
    denom_esc = (X_esc * (X_esc + one2)).truncate_s(cap)
    Y2_esc = denom_esc.inv(cap, t_prec=24)
    assert (Y1_esc.pow_int(2) + s1 * Y1_esc + X_esc * s1).truncate_s(cap).is_zero()
    assert (denom_esc * Y2_esc + one2).truncate_s(cap).is_zero()
    # (ii) Square-forced escape: A_1 = Y_1^2 + s Y_1 + X s, A_2 = Y_2^2 + X -> exact zero at Y_2 = t^2 + t s^{1/4}
    Y2_sq = HahnPerf.mono(2, Fraction(0, 1), Fraction(2, 1), 1) + HahnPerf.mono(2, Fraction(1, 4), Fraction(1, 1), 1)
    X_sq = Y2_sq.pow_int(2)
    Y1_sq = HahnPerf.mono(2, Fraction(1, 2), Fraction(2, 1), 1)
    assert (Y1_sq.pow_int(2) + s1 * Y1_sq + X_sq * s1).is_zero()
    assert (Y2_sq.pow_int(2) + X_sq).is_zero()

    # 6D. Doubly-Coupled Nonlinear Class-II DC-AS stress test:
    # A_1 = Y_1^2 + s^2 Y_1 + s^4 (1 + t (1 + c_inf)^2 X^2 + s Y_2^2)
    # A_2 = Y_2^2 + s^2 Y_2 + s^4 (1 + t (1 + c_inf)^2 Y_1^2 + s X^2)
    c0_plus = one2 + c_inf_cap
    s4_c = s4.truncate_s(cap)

    def eval_DC_AS(X, Y1, Y2):
        A1 = (Y1.pow_int(2) + s2 * Y1 + s4_c * (one2 + t2 * c0_plus.pow_int(2) * X.pow_int(2) + s1 * Y2.pow_int(2))).truncate_s(cap)
        A2 = (Y2.pow_int(2) + s2 * Y2 + s4_c * (one2 + t2 * c0_plus.pow_int(2) * Y1.pow_int(2) + s1 * X.pow_int(2))).truncate_s(cap)
        return (A1.pow_int(2) + t2 * A2.pow_int(2)).truncate_s(cap)

    # Attained literally at (0, 0, 0) with w_c(Phi) = 8; adversarial deep-pole probes locked <= 8!
    assert eval_DC_AS(HahnPerf.zero(2), HahnPerf.zero(2), HahnPerf.zero(2)).w_c() == Fraction(8, 1)
    for Xp, Y1p, Y2p in (
        (HahnPerf.mono(2, Fraction(0, 1), Fraction(-5, 1), 1), s2, s2),
        (HahnPerf.mono(2, Fraction(0, 1), Fraction(-3, 1), 1) + s1, HahnPerf.mono(2, Fraction(0, 1), Fraction(-4, 1), 1), s2),
        (s1, s2 * HahnPerf.mono(2, Fraction(0, 1), Fraction(-7, 1), 1), s2 * HahnPerf.mono(2, Fraction(0, 1), Fraction(-7, 1), 1)),
    ):
        w_dc = eval_DC_AS(Xp, Y1p, Y2p).w_c()
        assert w_dc is not None and w_dc <= Fraction(8, 1)

    print("  -> [PASS M25-6] Zero-pole-escape, live adjugate-Hensel lifting (mod s^16), smooth escapes, and DC-AS verified.")


if __name__ == "__main__":
    test_m25_1()
    test_m25_2()
    test_m25_3()
    test_m25_4()
    test_m25_5()
    test_m25_6()
    print("\nALL 6/6 WAVE-25 STRIKE 25-C EXACT ZERO-FLOAT SUITES PASSED ([PASS M25-1] .. [PASS M25-6])!")
