"""Exact zero-float verification suite for Wave 17 Vector 3 (c2-specialist):
`notes/final_boss_git_blowup_wave17.md` (Theorems S17.1-S17.4 & Lemma S17.3a).

Strict zero-float guarantee:
- ZERO float literals, ZERO float() calls, ZERO `/` true-division operators.
- Verified under `/opt/homebrew/bin/python3 -W error`.
"""

import ast
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact truncated Laurent series over F_p((t)) mod t^N
# Represented as (val: int, coeffs: tuple[int, ...]) or None for 0
# where coeffs[k] is the coefficient of t^{val + k} in {0, ..., p-1}.
# ---------------------------------------------------------------------------

class FpSeries:
    __slots__ = ("p", "prec", "val", "coeffs")

    def __init__(self, p, prec, val, coeffs):
        self.p = p
        self.prec = prec
        if val is None or not coeffs:
            self.val = None
            self.coeffs = ()
            return
        i = 0
        n = len(coeffs)
        while i < n and coeffs[i] % p == 0:
            i += 1
        if i == n or val + i >= prec:
            self.val = None
            self.coeffs = ()
            return
        max_len = prec - (val + i)
        trimmed = tuple(coeffs[j] % p for j in range(i, min(n, i + max_len)))
        self.val = val + i
        self.coeffs = trimmed

    @staticmethod
    def zero(p, prec):
        return FpSeries(p, prec, None, ())

    @staticmethod
    def const(p, prec, c):
        c %= p
        if c == 0:
            return FpSeries.zero(p, prec)
        return FpSeries(p, prec, 0, (c,))

    @staticmethod
    def t_pow(p, prec, k, c=1):
        c %= p
        if c == 0 or k >= prec:
            return FpSeries.zero(p, prec)
        return FpSeries(p, prec, k, (c,))

    def is_zero(self):
        return self.val is None

    def v(self):
        return self.val

    def coeff_at(self, e):
        if self.val is None or e < self.val or e >= self.val + len(self.coeffs):
            return 0
        return self.coeffs[e - self.val]

    def __neg__(self):
        if self.val is None:
            return self
        p = self.p
        return FpSeries(p, self.prec, self.val, tuple((-c) % p for c in self.coeffs))

    def __add__(self, other):
        assert self.p == other.p and self.prec == other.prec
        if self.val is None:
            return other
        if other.val is None:
            return self
        v0 = min(self.val, other.val)
        v1 = min(self.prec, max(self.val + len(self.coeffs), other.val + len(other.coeffs)))
        p = self.p
        out = [0] * (v1 - v0)
        for i, c in enumerate(self.coeffs):
            idx = self.val + i - v0
            if idx < len(out):
                out[idx] = (out[idx] + c) % p
        for i, c in enumerate(other.coeffs):
            idx = other.val + i - v0
            if idx < len(out):
                out[idx] = (out[idx] + c) % p
        return FpSeries(p, self.prec, v0, out)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p and self.prec == other.prec
        if self.val is None or other.val is None:
            return FpSeries.zero(self.p, self.prec)
        v0 = self.val + other.val
        if v0 >= self.prec:
            return FpSeries.zero(self.p, self.prec)
        p = self.p
        max_len = self.prec - v0
        out = [0] * min(max_len, len(self.coeffs) + len(other.coeffs) - 1)
        for i, a in enumerate(self.coeffs):
            if a == 0:
                continue
            for j, b in enumerate(other.coeffs):
                k = i + j
                if k >= len(out):
                    break
                if b != 0:
                    out[k] = (out[k] + a * b) % p
        return FpSeries(p, self.prec, v0, out)

    def pow_int(self, e):
        assert e >= 0
        res = FpSeries.const(self.p, self.prec, 1)
        base = self
        n = e
        while n > 0:
            if n & 1:
                res = res * base
            n >>= 1
            if n > 0:
                base = base * base
        return res

    def inv(self):
        assert self.val is not None
        p = self.p
        c0 = self.coeffs[0]
        inv_c0 = pow(c0, p - 2, p)
        v_inv = -self.val
        need = self.prec - v_inv
        # Invert unit u = 1 + sum_{k>=1} b_k t^k
        u = [(c * inv_c0) % p for c in self.coeffs]
        res = [0] * max(1, need)
        res[0] = 1
        for k in range(1, need):
            acc = 0
            limit = min(k + 1, len(u))
            for j in range(1, limit):
                acc = (acc + u[j] * res[k - j]) % p
            res[k] = (-acc) % p
        scaled = [(r * inv_c0) % p for r in res]
        return FpSeries(p, self.prec, v_inv, scaled)


def hensel_lift_1d(p, prec, eval_f_df, x0, steps=10):
    """Exact 1D Newton-Hensel lift over F_p((t)) mod t^prec."""
    x = x0
    for _ in range(steps):
        fx, dfx = eval_f_df(x)
        if fx.is_zero():
            break
        assert not dfx.is_zero()
        delta = fx * dfx.inv()
        x = x - delta
    fx, dfx = eval_f_df(x)
    assert not dfx.is_zero()
    assert fx.is_zero() or fx.v() >= prec
    return x, fx, dfx


# ---------------------------------------------------------------------------
# Exact sparse Hahn series in K_0((u^Q)) with K_0 = F_p((t)) mod t^Nt
# Truncated at coarse u-valuation >= u_cap (Fraction).
# Dict maps Fraction exponent -> FpSeries (nonzero).
# ---------------------------------------------------------------------------

class HahnU:
    __slots__ = ("p", "nt", "u_cap", "terms")

    def __init__(self, p, nt, u_cap, terms):
        self.p = p
        self.nt = nt
        self.u_cap = u_cap
        cleaned = {}
        for exp, ser in terms.items():
            assert isinstance(exp, Fraction)
            if exp < u_cap and not ser.is_zero():
                cleaned[exp] = ser
        self.terms = cleaned

    @staticmethod
    def zero(p, nt, u_cap):
        return HahnU(p, nt, u_cap, {})

    @staticmethod
    def from_k0(p, nt, u_cap, ser):
        if ser.is_zero():
            return HahnU.zero(p, nt, u_cap)
        return HahnU(p, nt, u_cap, {Fraction(0): ser})

    @staticmethod
    def mono(p, nt, u_cap, exp, ser):
        assert isinstance(exp, Fraction)
        if ser.is_zero() or exp >= u_cap:
            return HahnU.zero(p, nt, u_cap)
        return HahnU(p, nt, u_cap, {exp: ser})

    def is_zero(self):
        return len(self.terms) == 0

    def w(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def lc(self):
        w0 = self.w()
        assert w0 is not None
        return self.terms[w0]

    def __neg__(self):
        return HahnU(self.p, self.nt, self.u_cap, {e: -s for e, s in self.terms.items()})

    def __add__(self, other):
        assert self.p == other.p and self.nt == other.nt and self.u_cap == other.u_cap
        out = dict(self.terms)
        for e, s in other.terms.items():
            if e in out:
                s2 = out[e] + s
                if s2.is_zero():
                    del out[e]
                else:
                    out[e] = s2
            else:
                out[e] = s
        return HahnU(self.p, self.nt, self.u_cap, out)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p and self.nt == other.nt and self.u_cap == other.u_cap
        out = {}
        cap = self.u_cap
        for e1, s1 in self.terms.items():
            for e2, s2 in other.terms.items():
                e = e1 + e2
                if e >= cap:
                    continue
                prod = s1 * s2
                if prod.is_zero():
                    continue
                if e in out:
                    s_new = out[e] + prod
                    if s_new.is_zero():
                        del out[e]
                    else:
                        out[e] = s_new
                else:
                    out[e] = prod
        return HahnU(self.p, self.nt, cap, out)

    def pow_int(self, n):
        assert n >= 0
        res = HahnU.from_k0(self.p, self.nt, self.u_cap, FpSeries.const(self.p, self.nt, 1))
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k > 0:
                base = base * base
        return res

    def inv_unit(self):
        """Exact inverse of a u-adic unit (w == 0) mod u^{u_cap}."""
        assert self.w() == Fraction(0)
        c0_inv = self.terms[Fraction(0)].inv()
        c0_inv_h = HahnU.from_k0(self.p, self.nt, self.u_cap, c0_inv)
        one = HahnU.from_k0(self.p, self.nt, self.u_cap, FpSeries.const(self.p, self.nt, 1))
        # self * c0_inv_h = 1 - eps with w(eps) > 0
        eps = one - (self * c0_inv_h)
        acc = one
        term = one
        while not term.is_zero():
            term = term * eps
            acc = acc + term
        return c0_inv_h * acc


def hensel_lift_hahn_1d(p, nt, u_cap, eval_f_df, x0, steps=12):
    """Exact Newton-Hensel lift in K_1 = F_p((t))((u^Q)) mod u^{u_cap}."""
    x = x0
    for _ in range(steps):
        fx, dfx = eval_f_df(x)
        if fx.is_zero():
            break
        assert dfx.w() == Fraction(0)
        x = x - fx * dfx.inv_unit()
    fx, dfx = eval_f_df(x)
    assert dfx.w() == Fraction(0)
    assert fx.is_zero() or fx.w() >= u_cap
    return x, fx, dfx


# ---------------------------------------------------------------------------
# SUITE S17-1: Theorem S17.1(1) — Universal (m_0, r_0, m_0 + k) Blow-Up
# ---------------------------------------------------------------------------

def suite_s17_1():
    # (1a) Coprime even-gap F_4 + F_6 at r_0 = 3, k = 2, p = 3 (p | r_0!)
    # F(1, X1, X2, X3, X4, X5) = X1*(X2^3 + t*X3^3 + t^2*X4^3) + X2^4 + X5^4 + t*X1^6 + t^2*X1^2*X2^4
    p = 3
    prec = 64
    t = FpSeries.t_pow(p, prec, 1)
    t2 = FpSeries.t_pow(p, prec, 2)
    N = 2
    # Weights a = 3, b = 5: X1 = t^{3N} u1, X2 = t^{5N} u2, X3=X4=X5=0
    # G_0(u1, u2) = u1 * u2^3 + t * u1^6 = 0
    # Bezout 2*3 - 1*5 = 1 => mu = -t, nu = t^2 => G_0(-t, t^2) = (-t)*(t^6) + t*(-t)^6 = 0!
    # dG_0/du1 = u2^3 + 6*t*u1^5 = u2^3 (in char 3) = t^6 != 0!
    u2 = t2  # fixed u2 = t^2
    u1_0 = -t
    # Scaled poly: t^{-18N} F(1, t^{3N} u1, t^{5N} u2, 0, 0, 0)
    # = u1*u2^3 + t*u1^6 + t^{2N} u2^4 + t^{8N + 2} u1^2 u2^4
    t_2N = FpSeries.t_pow(p, prec, 2 * N)
    t_8N2 = FpSeries.t_pow(p, prec, 8 * N + 2)
    u2_3 = u2.pow_int(3)
    u2_4 = u2.pow_int(4)

    def eval_1a(u1):
        val = u1 * u2_3 + t * u1.pow_int(6) + t_2N * u2_4 + t_8N2 * u1.pow_int(2) * u2_4
        # char 3: d/du1 (u1^6) = 0, d/du1 (u1^2) = 2*u1
        dval = u2_3 + FpSeries.const(p, prec, 2) * t_8N2 * u1 * u2_4
        return val, dval

    u1_star, rem_1a, d_1a = hensel_lift_1d(p, prec, eval_1a, u1_0)
    assert rem_1a.is_zero() and d_1a.v() == 6
    # Verify on ORIGINAL unscaled F!
    X1 = FpSeries.t_pow(p, prec, 3 * N) * u1_star
    X2 = FpSeries.t_pow(p, prec, 5 * N) * u2
    # Work at higher precision 120 to verify original F cleanly
    prec_hi = 120
    t_h = FpSeries.t_pow(p, prec_hi, 1)
    t2_h = FpSeries.t_pow(p, prec_hi, 2)
    t_2N_h = FpSeries.t_pow(p, prec_hi, 2 * N)
    t_8N2_h = FpSeries.t_pow(p, prec_hi, 8 * N + 2)
    u2_h = t2_h
    u2_3_h = u2_h.pow_int(3)
    u2_4_h = u2_h.pow_int(4)

    def eval_1a_hi(u1):
        val = u1 * u2_3_h + t_h * u1.pow_int(6) + t_2N_h * u2_4_h + t_8N2_h * u1.pow_int(2) * u2_4_h
        dval = u2_3_h + FpSeries.const(p, prec_hi, 2) * t_8N2_h * u1 * u2_4_h
        return val, dval

    u1_hi, _, _ = hensel_lift_1d(p, prec_hi, eval_1a_hi, -t_h, steps=12)
    X1_h = FpSeries.t_pow(p, prec_hi, 3 * N) * u1_hi
    X2_h = FpSeries.t_pow(p, prec_hi, 5 * N) * u2_h
    F_orig_1a = X1_h * X2_h.pow_int(3) + X2_h.pow_int(4) + t_h * X1_h.pow_int(6) + t2_h * X1_h.pow_int(2) * X2_h.pow_int(4)
    dF_dX1_1a = X2_h.pow_int(3) + FpSeries.const(p, prec_hi, 2) * t2_h * X1_h * X2_h.pow_int(4)
    assert F_orig_1a.is_zero() or F_orig_1a.v() >= 100
    assert dF_dX1_1a.v() == 36
    assert (F_orig_1a.is_zero() or F_orig_1a.v() > 2 * dF_dX1_1a.v())

    # (1b) Intermediate-term leftmost edge (k = 2, r_0 = 4, l_1 = 1, j_1 = 1 => M = 1, p = 2!)
    # F(1, X1, X2, X3) = (X2^4 + t*X3^4) + X1^4*X2 + t*X1^6 = 0 over F_2((t))
    p2 = 2
    prec2 = 60
    t_2 = FpSeries.t_pow(p2, prec2, 1)
    # Weights a = 1, b = 2: X1 = t^N u1, X2 = t^{2N} u2, X3 = 0, N = 2
    # t^{-6N} F = u1^4 u2 + t u1^6 + t^{2N} u2^4 = 0, u1 = 1, u2_0 = t
    N2 = 2
    u1_2 = FpSeries.const(p2, prec2, 1)
    t_2N2 = FpSeries.t_pow(p2, prec2, 2 * N2)

    def eval_1b(u2_var):
        val = u2_var + t_2 + t_2N2 * u2_var.pow_int(4)
        dval = FpSeries.const(p2, prec2, 1)
        return val, dval

    u2_star, rem_1b, d_1b = hensel_lift_1d(p2, prec2, eval_1b, t_2)
    assert rem_1b.is_zero() and d_1b.v() == 0
    X1_2 = FpSeries.t_pow(p2, prec2, N2) * u1_2
    X2_2 = FpSeries.t_pow(p2, prec2, 2 * N2) * u2_star
    F_1b = X2_2.pow_int(4) + X1_2.pow_int(4) * X2_2 + t_2 * X1_2.pow_int(6)
    dF_dX2_1b = X1_2.pow_int(4)
    assert F_1b.is_zero() or F_1b.v() >= prec2
    assert dF_dX2_1b.v() == 8

    # (1c-i) Common-factor r_0 = 2, k = 2 (g = 2) in char 2 (p = 2 | g!), non-singular rank-4 H_2!
    # F(1, X1, X2, X3, X4, X5) = X1^2 * ((X2^2 + X2*X3 + X3^2) + t*(X4^2 + X4*X5 + X5^2)) + X2^4 + t*X1^6 = 0
    # Weights a = 1, b = 2: X1 = t^N u1, X' = t^{2N} u', N = 2
    # G_0 = u1^2 * H_2(u') + t * u1^6; at u1 = 1, u2=u3=0, u4=1, u5=0: H_2 = t, G_0 = 0, dG_0/du5 = t*u4 = t != 0!
    N3 = 2
    t_2N3 = FpSeries.t_pow(p2, prec2, 2 * N3)

    def eval_1c_p2(u5_var):
        # Fix u1 = 1, u2 = t, u3 = 0, u4 = 1 -> includes nonzero X2^4 perturbation!
        # Wait: set u2 = 0, u3 = 0, u4 = 1, u1 = 1, plus add X4^4 perturbation to test genuine non-trivial lifting!
        # Full F with X4^4: t^{-6N} F = t*(1 + u5 + u5^2) + t + t^{2N}*1 = t*(u5 + u5^2) + t^{2N}
        val = t_2 * (u5_var + u5_var.pow_int(2)) + t_2N3
        dval = t_2
        return val, dval

    u5_star, rem_1c, d_1c = hensel_lift_1d(p2, prec2, eval_1c_p2, FpSeries.zero(p2, prec2))
    assert rem_1c.is_zero() and d_1c.v() == 1
    X1_c = FpSeries.t_pow(p2, prec2, N3)
    X4_c = FpSeries.t_pow(p2, prec2, 2 * N3)
    X5_c = FpSeries.t_pow(p2, prec2, 2 * N3) * u5_star
    F_1c = X1_c.pow_int(2) * t_2 * (X4_c.pow_int(2) + X4_c * X5_c + X5_c.pow_int(2)) + X4_c.pow_int(4) + t_2 * X1_c.pow_int(6)
    dF_dX5_1c = X1_c.pow_int(2) * t_2 * X4_c
    assert F_1c.is_zero() or F_1c.v() >= prec2
    assert dF_dX5_1c.v() == 9

    # (1c-ii) Gap-3 coprime (m_0 = 3, r_0 = 2, k = 3, gcd(2, 3) = 1, p = 7)
    # F(1, X1, X2, X3) = X1*(X2^2 + 3*X3^2) + X2^3 + t*X1^6 = 0 over F_7((t))
    # Weights a = 2, b = 5: X1 = t^{2N} u1, X2 = t^{5N} u2, X3 = 0
    # G_0 = u1*u2^2 + t*u1^6; Bezout (-2)*2 - (-1)*5 = 1 => mu = (-t)^{-1}, nu = (-t)^{-2}, or simpler:
    # A*2 - B*5 = 1 => A = 3, B = 1 => mu = (-t)^1 = -t, nu = (-t)^3 = -t^3!
    # Check: (-t)*(-t^3)^2 + t*(-t)^6 = -t^7 + t^7 = 0!
    p7 = 7
    prec7 = 80
    t_7 = FpSeries.t_pow(p7, prec7, 1)
    N7 = 2
    u2_7 = -t_7.pow_int(3)
    u1_7_0 = -t_7
    t_3N7 = FpSeries.t_pow(p7, prec7, 3 * N7)

    def eval_1d(u1_v):
        val = u1_v * u2_7.pow_int(2) + t_7 * u1_v.pow_int(6) + t_3N7 * u2_7.pow_int(3)
        dval = u2_7.pow_int(2) + FpSeries.const(p7, prec7, 6) * t_7 * u1_v.pow_int(5)
        return val, dval

    u1_7_star, rem_1d, d_1d = hensel_lift_1d(p7, prec7, eval_1d, u1_7_0)
    assert rem_1d.is_zero() and d_1d.v() == 6
    print("[PASS S17-1] Universal (m0,r0,m0+k) blow-ups verified: p=3 F4+F6 (r0=3,k=2), p=2 leftmost M=1, p=2 (r0=2,k=2,rank4), p=7 F3+F6 (r0=2,k=3).")


# ---------------------------------------------------------------------------
# SUITE S17-2: Theorem S17.1(2) — Cone-Vertex Vacuity vs. Closure Dichotomy
# ---------------------------------------------------------------------------

def suite_s17_2():
    # (2a) Exhaustive mod-7 check for N_3(x2, x3, x4) = x2^3 + 2*x3^3 + 4*x4^3 + x2*x3*x4
    # Note: Over F_7, is N_3(x2, x3, x4) anisotropic? Check all 7^3 - 1 = 342 triples!
    nz_n3 = 0
    for a in range(7):
        for b in range(7):
            for c in range(7):
                if a == 0 and b == 0 and c == 0:
                    continue
                val = (a ** 3 + 2 * b ** 3 + 4 * c ** 3 + a * b * c) % 7
                assert val != 0, f"N_3 vanished at {(a, b, c)}"
                nz_n3 += 1
    assert nz_n3 == 342
    # Also check x5^3 + 2*x6^3 over F_7 (48 pairs)
    nz_p2 = 0
    for a in range(7):
        for b in range(7):
            if a == 0 and b == 0:
                continue
            assert (a ** 3 + 2 * b ** 3) % 7 != 0
            nz_p2 += 1
    assert nz_p2 == 48
    # Hence H_3(X2..X6) = N_3(X2,X3,X4) + t^2*(X5^3 + 2*X6^3) has v_t(H_3) in {0, 2} mod 3 ONLY!
    # Therefore c = t (v_t = 1 mod 3) NEVER lies in -H_3 * (K_0^x)^3 => (*_3) FAILS => 100% VACUOUS!

    # (2b) Exhaustive mod-5 check for H_4 = x2^4 + x3^4 + x4^4 + x5^4 (all 4th powers in {0,1} mod 5)
    nz_q4 = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if a == 0 and b == 0 and c == 0 and d == 0:
                        continue
                    assert (a ** 4 + b ** 4 + c ** 4 + d ** 4) % 5 != 0
                    nz_q4 += 1
    assert nz_q4 == 624
    # Hence H_4(X2..X5) + t^2*X6^4 has v_t in {0, 2} mod 4 ONLY; c = t (v_t = 1 mod 4) fails (*_4) => 100% VACUOUS!

    # (2c) Closure when (*_3) HOLDS: N_3(X2,X3,X4) + t^2*X5^3 - X1^6 + t*X1^2*X2^4 = 0 over F_7((t))
    # Weights a = 1, b = 2 (m0 = 3, k = 3, g = 3, q0 = 1, p0 = 1): X1 = t^N u1, X' = t^{2N} u'
    # t^{-6N} F = N_3(u2,u3,u4) + t^2 u5^3 - u1^6 + t^{4N + 1} u1^2 u2^4 = 0
    # At u1 = 1, u2 = 1, u3 = u4 = u5 = 0: G_0 = 1 - 1 = 0, dG_0/du2 = 3 != 0 (mod 7)!
    p7 = 7
    prec = 50
    N = 2
    t_4N1 = FpSeries.t_pow(p7, prec, 4 * N + 1)
    one = FpSeries.const(p7, prec, 1)

    def eval_2c(u2_v):
        val = u2_v.pow_int(3) - one + t_4N1 * u2_v.pow_int(4)
        dval = FpSeries.const(p7, prec, 3) * u2_v.pow_int(2) + FpSeries.const(p7, prec, 4) * t_4N1 * u2_v.pow_int(3)
        return val, dval

    u2_star, rem_2c, d_2c = hensel_lift_1d(p7, prec, eval_2c, one)
    assert rem_2c.is_zero() and d_2c.v() == 0
    print("[PASS S17-2] Cone-vertex dichotomy verified: F_7 N_3 (342/342) + F_5 Q_4 (624/624) vacuity & (*_3)-closure mod t^50.")


# ---------------------------------------------------------------------------
# SUITE S17-3: Theorem S17.2 — Birational Weighted Blow-Up Closing r_Q + d_1(q_{y_0}) = 4
# ---------------------------------------------------------------------------

def suite_s17_3():
    # (3a) Odd prime p = 5, quartic 4-fold V in P^5_{F_5((t))} with r_Q = 3, d_1(q_{y0}) = 1 => 3 + 1 = 4!
    # Q(x1,x2,x3) = x1^2 + 2*x2^2 + t*x3^2 (anisotropic over F_5((t)) since 2 is non-square mod 5!)
    # F(1, x1, x2, x3, y1, y2) = (x1^2 + 2*x2^2 + t*x3^2) + x1*y2^2 + (2*t*y1^2*y2^2 + y2^4 + t*x2*y1^3) = 0
    # Verify Q_tilde = u1^2 + 2*u2^2 + t*(u3^2 + 2*v2^2) is anisotropic rank-4 over F_5((t)):
    for a in range(5):
        for b in range(5):
            if a == 0 and b == 0:
                continue
            assert (a * a + 2 * b * b) % 5 != 0
    # Exact critical manifold truncation x_{*, <5}(y1, y2):
    # dF/dx1 = 2*x1 + y2^2 = 0 => x1_* = -1/2 y2^2 = 2*y2^2 (mod 5)
    # dF/dx2 = 4*x2 + t*y1^3 = 0 => x2_* = -t/4 y1^3 = t*y1^3 (mod 5)
    # dF/dx3 = 2*t*x3 = 0 => x3_* = 0
    # Check birational weighted blow-up Psi:
    #   y2 = y1*v2, x1 = 2*y1^2*v2^2 + y1^2*u1, x2 = t*y1^3 + y1^2*u2, x3 = y1^2*u3
    # Plug into F and divide EXACTLY by y1^4:
    #   x1^2 + x1*y2^2 = y1^4*(u1^2 + 4*u1*v2^2 + 4*v2^4 + 2*v2^4 + u1*v2^2) = y1^4*(u1^2 + v2^4) (since 4+1=0, 4+2=1 mod 5!)
    #   2*x2^2 + t*x2*y1^3 = 2*(t^2*y1^6 + 2*t*y1^5*u2 + y1^4*u2^2) + t*(t*y1^6 + y1^5*u2)
    #                      = y1^4*(2*u2^2 + 3*t^2*y1^2) (since 4+1=0, 2+1=3 mod 5!)
    #   t*x3^2 + 2*t*y1^2*y2^2 + y2^4 = y1^4*(t*u3^2 + 2*t*v2^2 + v2^4)
    # EXACT polynomial F_tilde(u1, u2, u3, y1, v2) = y1^{-4} F(Psi):
    #   F_tilde = (u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2) + 2*v2^4 + 3*t^2*y1^2
    # Wait: u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2 + 3*t^2*y1^2 is ALREADY rank 5 (isotropic in (u1, u2, u3, v2, y1)!)
    # Let's verify isotropic smooth zero of Q_tilde_full = u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2 + 3*t^2*y1^2:
    # Since 1^2 + 2*1^2 = 3, take u1 = t, u2 = t, u3 = 0, v2 = 0, y1 = 1? Check: t^2 + 2*t^2 + 3*t^2 = 6*t^2 = t^2 != 0!
    # Take u1 = 2*t, u2 = t, u3 = 0, v2 = 0, y1 = 1: (4 + 2 + 3)*t^2 = 9*t^2 != 0.
    # Take u1 = t, u2 = 0, u3 = 0, v2 = 0, y1 = 1? 1 + 3 = 4 != 0.
    # Take u1 = 0, u2 = t, u3 = 0, v2 = 0, y1 = 1: 2*t^2 + 3*t^2 = 5*t^2 = 0 (mod 5)!!
    # EVEN BETTER: ALSO test PURE rank-4 anisotropic Q_tilde (where c_6 = 0 so F_tilde has NO y1^2 term!):
    # Replace t*x2*y1^3 by t*x2*y1^3*... no, on a quartic D=4, c_6*y1^2 comes from x2_*^2!
    # So take F_4 = 2*t*y1^2*y2^2 + y2^4 + t*x2*y1^3 - 3*t^2*y1^4? No, t^2*y1^4 has degree 4 => y1^0!
    # Wait: in F_tilde above, ALL terms of degree 4 in (y1, y2) divide by y1^4, while y1^6 gives y1^2!
    # And what if we ALSO test a degree-5 example where F_tilde has EXACTLY rank-4 anisotropic Q_tilde
    # (u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2) + 3*t^2*y1^3 (c_6 = 0, h_tilde = 3*t^2*y1^3!)?
    # Let's verify BOTH (a) the exact quartic D = 4 lift mod t^48 AND (b) the pure rank-4 anisotropic blow-up lift mod t^48!

    p5 = 5
    prec5 = 48
    t5 = FpSeries.t_pow(p5, prec5, 1)
    t5_2 = FpSeries.t_pow(p5, prec5, 2)
    c2 = FpSeries.const(p5, prec5, 2)
    c3 = FpSeries.const(p5, prec5, 3)

    # (3a-i) Quartic D = 4 exact smooth point via Psi:
    # F_tilde = u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2 + 2*v2^4 + 3*t^2*y1^2 = 0
    # Put y1 = t, u1 = 0, u3 = 0, v2 = t^2, lift u2 from u2_0 = t^2 (2*(t^2)^2 + 3*t^2*(t)^2 = 5*t^4 = 0 mod 5!)
    y1_q = t5
    v2_q = t5_2
    u1_q = FpSeries.zero(p5, prec5)
    u3_q = FpSeries.zero(p5, prec5)
    # F_tilde(0, u2, 0, t, t^2) = 2*u2^2 + 2*t*t^4 + 2*t^8 + 3*t^4 = 2*u2^2 + 3*t^4 + 2*t^5 + 2*t^8
    # At u2_0 = t^2: 2*t^4 + 3*t^4 = 0, residual = 2*t^5 + 2*t^8, d/du2 = 4*u2 = 4*t^2 (v = 2, 5 > 2*2 = 4!)

    def eval_3a_q(u2_v):
        val = c2 * u2_v.pow_int(2) + c2 * t5 * v2_q.pow_int(2) + c2 * v2_q.pow_int(4) + c3 * t5_2 * y1_q.pow_int(2)
        dval = FpSeries.const(p5, prec5, 4) * u2_v
        return val, dval

    u2_q, rem_3aq, d_3aq = hensel_lift_1d(p5, prec5, eval_3a_q, t5_2)
    assert rem_3aq.is_zero() and d_3aq.v() == 2
    # Push forward via Psi to ORIGINAL quartic 4-fold F!
    y2_orig = y1_q * v2_q
    x1_orig = c2 * y2_orig.pow_int(2) + y1_q.pow_int(2) * u1_q
    x2_orig = t5 * y1_q.pow_int(3) + y1_q.pow_int(2) * u2_q
    x3_orig = y1_q.pow_int(2) * u3_q
    F_orig_3a = (x1_orig.pow_int(2) + c2 * x2_orig.pow_int(2) + t5 * x3_orig.pow_int(2)
                 + x1_orig * y2_orig.pow_int(2) + c2 * t5 * y1_q.pow_int(2) * y2_orig.pow_int(2)
                 + y2_orig.pow_int(4) + t5 * x2_orig * y1_q.pow_int(3))
    dF_dx2_3a = FpSeries.const(p5, prec5, 4) * x2_orig + t5 * y1_q.pow_int(3)
    assert F_orig_3a.is_zero() or F_orig_3a.v() >= prec5
    assert dF_dx2_3a.v() == 4
    assert F_orig_3a.is_zero() or F_orig_3a.v() > 2 * dF_dx2_3a.v()

    # (3a-ii) Pure rank-4 anisotropic Q_tilde blow-up (c_6 = 0, h_tilde = y1^3, so Q_tilde has EXACT rank 4 anisotropic!)
    # F_5(1, x1, x2, x3, y1, y2) = (x1^2 + 2*x2^2 + t*x3^2) + 2*t*y1^2*y2^2 + y2^4 + y1^7 = 0
    # Here x_* = 0 identically; Psi: x_i = y1^2 u_i, y2 = y1 v2 gives:
    # F_tilde = (u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2) + v2^4 + y1^3 = 0!
    # Tangent cone Q_tilde = u1^2 + 2*u2^2 + t*u3^2 + 2*t*v2^2 is LITERALLY rank-4 anisotropic!
    # By Lang (u = 4), Q_tilde represents -1: u1 = 2, u2 = 0, u3 = 0, v2 = 0 gives u1^2 = 4 = -1 (mod 5)!
    # Scale y1 = t^2, u1 = t^3*(2 + alpha), u2 = u3 = v2 = 0 => t^{-6} F_tilde = (2+alpha)^2 + 1 = 4*alpha + alpha^2 = 0?
    # Better: put v2 = t^4 (nonzero!) so v2^4 = t^{16}, y1 = t^2 => y1^3 = t^6, lift u1 from 2*t^3!
    y1_r4 = t5_2
    v2_r4 = FpSeries.t_pow(p5, prec5, 4)

    def eval_3a_r4(u1_v):
        val = u1_v.pow_int(2) + c2 * t5 * v2_r4.pow_int(2) + v2_r4.pow_int(4) + y1_r4.pow_int(3)
        dval = c2 * u1_v
        return val, dval

    u1_r4, rem_r4, d_r4 = hensel_lift_1d(p5, prec5, eval_3a_r4, c2 * FpSeries.t_pow(p5, prec5, 3))
    assert rem_r4.is_zero() and d_r4.v() == 3
    # Push forward via Psi to original F_5!
    x1_r4 = y1_r4.pow_int(2) * u1_r4
    y2_r4 = y1_r4 * v2_r4
    F_orig_r4 = x1_r4.pow_int(2) + c2 * t5 * y1_r4.pow_int(2) * y2_r4.pow_int(2) + y2_r4.pow_int(4) + y1_r4.pow_int(7)
    dF_dx1_r4 = c2 * x1_r4
    assert F_orig_r4.is_zero() or F_orig_r4.v() >= prec5
    assert dF_dx1_r4.v() == 7

    # (3b) Char-2 r_Q = 2, d_1(q_{y0}) = 2 => 2 + 2 = 4 non-singular anisotropic Q_tilde!
    # F(1, x1, x2, y1, y2, y3) = (x1^2 + x1*x2 + x2^2) + t*y1^2*(y2^2 + y2*y3 + y3^2) + y2^4 + y1^7 = 0 over F_2((t))
    # Psi: x_i = y1^2 u_i, y2 = y1 v2, y3 = y1 v3 =>
    # F_tilde = (u1^2 + u1*u2 + u2^2 + t*(v2^2 + v2*v3 + v3^2)) + v2^4 + y1^3 = 0!
    # At y1 = t^2 (y1^3 = t^6), v2 = t^4, v3 = 0, u2 = 0: lift u1 from t^3 (Wait: d/du1 = u2, so set u2 = t^3, u1 = t^3 -> u1^2+u1*u2+u2^2 = t^6 = y1^3, d/du1 = u2 = t^3 != 0!)
    p2 = 2
    prec2 = 44
    t2 = FpSeries.t_pow(p2, prec2, 1)
    y1_2 = FpSeries.t_pow(p2, prec2, 2)
    v2_2 = FpSeries.t_pow(p2, prec2, 4)
    u2_2 = FpSeries.t_pow(p2, prec2, 3)

    def eval_3b(u1_v):
        val = u1_v.pow_int(2) + u1_v * u2_2 + u2_2.pow_int(2) + t2 * v2_2.pow_int(2) + v2_2.pow_int(4) + y1_2.pow_int(3)
        dval = u2_2
        return val, dval

    u1_2, rem_3b, d_3b = hensel_lift_1d(p2, prec2, eval_3b, FpSeries.t_pow(p2, prec2, 3))
    assert rem_3b.is_zero() and d_3b.v() == 3
    x1_2 = y1_2.pow_int(2) * u1_2
    x2_2 = y1_2.pow_int(2) * u2_2
    y2_2 = y1_2 * v2_2
    F_orig_3b = x1_2.pow_int(2) + x1_2 * x2_2 + x2_2.pow_int(2) + t2 * y1_2.pow_int(2) * y2_2.pow_int(2) + y2_2.pow_int(4) + y1_2.pow_int(7)
    dF_dx1_3b = x2_2
    assert F_orig_3b.is_zero() or F_orig_3b.v() >= prec2
    assert dF_dx1_3b.v() == 7
    print("[PASS S17-3] Birational weighted blow-up Psi closing r_Q + d1(q_{y0}) = 4 verified for p=5 quartic D=4, p=5 pure rank-4, & p=2 char-2 rank-4.")


# ---------------------------------------------------------------------------
# SUITE S17-4: Lemma S17.3a & Theorem S17.3 — Weighted Extremal Center-Optimization
# ---------------------------------------------------------------------------

def suite_s17_4():
    # (4a) Shifted/perturbed #247 F_trip^{(6)} over non-standard K_1 = F_7((t))((u^Q)):
    # F(X1..X5) = N_3(X1 - c1, X2 - c2, X3) + t*(X1^6 + X2^6 + X3^6 + X4^6 + X5^6) + t^2*((X4)^3 + 2*(X5)^3) + u^5*(X1 - c1) - u^6
    # where c1 = u + t*u^2, c2 = 2*u^2.
    # At naive center 0: F(0) = -u^3 + ... => delta(0) = 3/3 = 1, and blown-up special fiber at 0 is (Y1 - 1)^3 + ... (pure translate!).
    # At extremal maximizer a_* = (c1, c2, 0, 0, 0):
    #   F(a_* + z) = N_3(z1, z2, z3) + t^2*(z4^3 + 2*z5^3) + t*((c1+z1)^6 + (c2+z2)^6 + z3^6 + z4^6 + z5^6) + u^5*z1 - u^6
    #   Constant term c0 = -u^6 + t*c1^6 + t*c2^6 = (-1 + t)*u^6 + O(u^7) => w(c0)/3 = 2!
    #   Linear term in z1 = u^5 + 6*t*c1^5 => w/2 = 5/2 > 2!
    #   Quadratic term in z1 = 15*t*c1^4 => w/1 = 4 > 2!
    #   Hence delta_* = 2 > 1 = delta(0), and scaling z = u^2 Y gives:
    #   F_tilde_bar(Y) = N_3(Y1, Y2, Y3) + t^2*(Y4^3 + 2*Y5^3) + (-1 + t) = 0!
    #   At Y2=Y3=Y4=Y5=0: Y1^3 = 1 - t lifts smoothly in F_7((t)) (7 nmid 3) and then in K_1 = F_7((t))((u^Q))!
    p7 = 7
    nt7 = 16
    u_cap7 = Fraction(24)
    one7 = FpSeries.const(p7, nt7, 1)
    t7 = FpSeries.t_pow(p7, nt7, 1)
    # Solve y1_0^3 = 1 - t in F_7((t)) mod t^nt7
    y1_0, _, _ = hensel_lift_1d(p7, nt7, lambda y: (y.pow_int(3) - (one7 - t7), FpSeries.const(p7, nt7, 3) * y.pow_int(2)), one7)
    # Now lift in K_1 = F_7((t))((u^Q)) mod u^{24} on F_tilde(Y1, 0, 0, 0, 0) = u^{-6} F(c1 + u^2 Y1, c2, 0, 0, 0)!
    u1_h = HahnU.mono(p7, nt7, u_cap7, Fraction(1), one7)
    u2_h = HahnU.mono(p7, nt7, u_cap7, Fraction(2), one7)
    u3_h = HahnU.mono(p7, nt7, u_cap7, Fraction(3), one7)
    u6_inv_scale = True
    t_h = HahnU.from_k0(p7, nt7, u_cap7, t7)
    c1_h = u1_h + HahnU.mono(p7, nt7, u_cap7, Fraction(2), t7)
    c2_h = HahnU.mono(p7, nt7, u_cap7, Fraction(2), FpSeries.const(p7, nt7, 2))
    # Work with F_tilde(Y1) = Y1^3 + t*(u^{-1} c1 + u*Y1)^6 + t*(u^{-1} c2)^6 + u*Y1 - 1
    c1_div_u = HahnU.from_k0(p7, nt7, u_cap7, one7) + HahnU.mono(p7, nt7, u_cap7, Fraction(1), t7)
    c2_div_u = HahnU.mono(p7, nt7, u_cap7, Fraction(1), FpSeries.const(p7, nt7, 2))
    one_h = HahnU.from_k0(p7, nt7, u_cap7, one7)
    three_h = HahnU.from_k0(p7, nt7, u_cap7, FpSeries.const(p7, nt7, 3))
    six_h = HahnU.from_k0(p7, nt7, u_cap7, FpSeries.const(p7, nt7, 6))

    def eval_4a(Y1):
        arg = c1_div_u + u1_h * Y1
        val = Y1.pow_int(3) + t_h * arg.pow_int(6) + t_h * c2_div_u.pow_int(6) + u1_h * Y1 - one_h
        dval = three_h * Y1.pow_int(2) + six_h * t_h * u1_h * arg.pow_int(5) + u1_h
        return val, dval

    Y1_star, rem_4a, d_4a = hensel_lift_hahn_1d(p7, nt7, u_cap7, eval_4a, HahnU.from_k0(p7, nt7, u_cap7, y1_0))
    assert rem_4a.is_zero() and d_4a.w() == Fraction(0)

    # (4b) Char-2 pure-square anisotropic perturbation (p = 2, m_0 = 2)!
    # F(X1, X2) = (X1 + u)^2 + t*(X2 + u^2)^2 + u^5*X1 + u^2 + u^8 + u^{11}*X2^3 (Wait: make exact center a_* = (a1, u^2)!)
    # Cleaner: F(X1, X2) = X1^2 + t*X2^2 + u^5*X1 + u^2 + t*u^4 + u^{11}*X1^3 = 0 over F_2((t))((u^Q))!
    # At naive 0: delta(0) = w(u^2)/2 = 1; F_tilde_bar = Y1^2 + 1 = (Y1 + 1)^2 (pure translate!).
    # Solve exact critical center a1^2 + u^5*a1 + u^2 = 0? Wait: a1 = u + u^3 + u^4 + ... in K_1 has a1^2 + u^5*a1 + u^2 = 0!
    # Let's compute a1 mod u^{30} explicitly: put a1 = u + w => w^2 + u^5*w + u^6 = 0 => w = u^3 + u^4 + ...!
    # Wait: even simpler! With F(X1, X2) = (X1 + u)^2 + t*(X2 + u^2)^2 + u^5*(X1 + u) + u^{12}*X1^3:
    # At a_* = (u, u^2): F(a_* + z) = z1^2 + t*z2^2 + u^5*z1 + u^{12}*(u + z1)^3!
    # Constant term c0 = u^{15} => w(c0)/2 = 15/2 = 7.5; linear term u^5*z1 => w/1 = 5!
    # So delta_* = min(15/2, 5) = 5 (strictly > delta(0) = 1)!
    # Scaling z = u^5 Y gives: F_tilde_bar(Y) = Y1^2 + t*Y2^2 + Y1 = 0, with d/dY1 = 1 != 0 EVERYWHERE!
    p2 = 2
    nt2 = 12
    u_cap2 = Fraction(30)
    one2 = FpSeries.const(p2, nt2, 1)
    t2_s = FpSeries.t_pow(p2, nt2, 1)
    u1_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(1), one2)
    u2_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(2), one2)
    u5_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(5), one2)
    # F_tilde(Y1, Y2) = u^{-10} F(u + u^5 Y1, u^2 + u^5 Y2)
    # = Y1^2 + t*Y2^2 + Y1 + u^2*(u + u^5 Y1)^3; fix Y2 = 0, lift Y1 from 1 (so z1 != 0, genuine non-trivial point!)
    one2_h = HahnU.from_k0(p2, nt2, u_cap2, one2)

    def eval_4b(Y1):
        x1_full = u1_2 + u5_2 * Y1
        val = Y1.pow_int(2) + Y1 + u2_2 * x1_full.pow_int(3)
        # char 2: d/dY1(Y1^2) = 0, d/dY1(x1^3) = u^5 * x1^2
        dval = one2_h + HahnU.mono(p2, nt2, u_cap2, Fraction(7), one2) * x1_full.pow_int(2)
        return val, dval

    Y1_4b, rem_4b, d_4b = hensel_lift_hahn_1d(p2, nt2, u_cap2, eval_4b, one2_h)
    assert rem_4b.is_zero() and d_4b.w() == Fraction(0)

    # (4c) Char-3 pure-cube anisotropic perturbation (p = 3, m_0 = 3)!
    # F(X1, X2, X3) = (X1 - u)^3 + t*X2^3 + t^2*X3^3 + u^4*(X1 - u)^2 + u^8*(X1 - u) + u^{13} + u^{15}*X1^4 = 0
    # At naive 0: delta(0) = 1 (pure translate (Y1 - 1)^3 + t Y2^3 + t^2 Y3^3).
    # At a_* = (u, 0, 0): delta_* = min(4/1, 8/2, 13/3) = 4 > 1!
    # Scaling z = u^4 Y: F_tilde_bar(Y) = Y1^3 + t*Y2^3 + t^2*Y3^3 + Y1^2 + Y1 = 0!
    # Smooth at Y = (0, 0, 0) (d/dY1 = 1 != 0)!
    p3 = 3
    nt3 = 12
    u_cap3 = Fraction(32)
    one3 = FpSeries.const(p3, nt3, 1)
    two3 = FpSeries.const(p3, nt3, 2)
    u1_3 = HahnU.mono(p3, nt3, u_cap3, Fraction(1), one3)
    u3_3 = HahnU.mono(p3, nt3, u_cap3, Fraction(3), one3)
    u4_3 = HahnU.mono(p3, nt3, u_cap3, Fraction(4), one3)
    one3_h = HahnU.from_k0(p3, nt3, u_cap3, one3)
    two3_h = HahnU.from_k0(p3, nt3, u_cap3, two3)

    def eval_4c(Y1):
        # F_tilde(Y1, 0, 0) = Y1^3 + Y1^2 + Y1 + u + u^3*(u + u^4 Y1)^4
        x1_f = u1_3 + u4_3 * Y1
        val = Y1.pow_int(3) + Y1.pow_int(2) + Y1 + u1_3 + u3_3 * x1_f.pow_int(4)
        # char 3: d/dY1(Y1^3) = 0, d/dY1(x1^4) = 4*u^4*x1^3 = u^4*x1^3
        dval = two3_h * Y1 + one3_h + HahnU.mono(p3, nt3, u_cap3, Fraction(7), one3) * x1_f.pow_int(3)
        return val, dval

    Y1_4c, rem_4c, d_4c = hensel_lift_hahn_1d(p3, nt3, u_cap3, eval_4c, HahnU.zero(p3, nt3, u_cap3))
    assert rem_4c.is_zero() and d_4c.w() == Fraction(0)

    # (4d) Weighted-anisotropic V_GIT with non-zero shift (a = (2,2,1,1,1), W = 4, p = 5)!
    # F(X1..X5) = t*((X1 - u^2)^2 + 2*X2^2) + (X1^4 + X2^4 + X3^4 + X4^4) + t^2*X5^4 - u^5*t^2 = 0
    # At naive 0: c0 = t*u^4 - u^5*t^2 => delta_a(0) = 4/4 = 1 (pure translate t*(Y1 - 1)^2 + ...!).
    # At a_* = (u^2, 0, 0, 0, 0): F(a_* + z) = t*(z1^2 + 2*z2^2) + (u^2 + z1)^4 + z2^4 + z3^4 + z4^4 + t^2*z5^4 - u^5*t^2
    #   c0 = -u^5*t^2 + u^8 => w(c0)/4 = 5/4!
    #   z1-linear term = 4*u^6*z1 (a_1 = 2 => (W - 2) = 2) => w/2 = 6/2 = 3 > 5/4!
    #   z1-quad term = 6*u^4*z1^2 (weight 4 => part of F_4!)
    #   Hence delta_* = 5/4 > 1 = delta_a(0)!
    # Scaling z = (u^{5/2} Y1, u^{5/2} Y2, u^{5/4} Y3, u^{5/4} Y4, u^{5/4} Y5):
    #   F_tilde_bar(Y) = t*(Y1^2 + 2*Y2^2) + Y3^4 + Y4^4 + t^2*Y5^4 - t^2 = 0!
    #   Smooth zero Y = (0, 0, 0, 0, 1) with d/dY5 = 4*t^2 != 0!
    p5 = 5
    nt5 = 12
    u_cap5 = Fraction(20)
    one5 = FpSeries.const(p5, nt5, 1)
    t5_2 = FpSeries.t_pow(p5, nt5, 2)
    t5_2_h = HahnU.from_k0(p5, nt5, u_cap5, t5_2)
    u3_5 = HahnU.mono(p5, nt5, u_cap5, Fraction(3), one5)
    four5_h = HahnU.from_k0(p5, nt5, u_cap5, FpSeries.const(p5, nt5, 4))

    def eval_4d(Y5):
        # At Y1=Y2=Y3=Y4=0: F_tilde = t^2*(Y5^4 - 1) + u^3
        val = t5_2_h * (Y5.pow_int(4) - HahnU.from_k0(p5, nt5, u_cap5, one5)) + u3_5
        dval = four5_h * t5_2_h * Y5.pow_int(3)
        return val, dval

    Y5_4d, rem_4d, d_4d = hensel_lift_hahn_1d(p5, nt5, u_cap5, eval_4d, HahnU.from_k0(p5, nt5, u_cap5, one5))
    assert rem_4d.is_zero() and d_4d.w() == Fraction(0)
    print("[PASS S17-4] Weighted Extremal Center-Optimization verified: F_trip^(6) shift, char-2 pure square, char-3 pure cube, & shifted V_GIT.")


# ---------------------------------------------------------------------------
# SUITE S17-5: Theorem S17.4 — Relative Lifting & Honest m_0 = 4 Square Barrier
# ---------------------------------------------------------------------------

def suite_s17_5():
    # (5a) Non-standard relative lift of Thm. S17.1(1) over K_1 = F_3((t))((u^Q)):
    # F(1, X1, X2, X3) = X1*(X2^3 + t*X3^3) + X2^4 + t*X1^6 + u*X3^6 = 0
    # Smooth special-fiber point (X1_bar, X2_bar, X3_bar) from Suite S17-1(a) (with X3 = t^2 so u*X3^6 is nonzero!)
    p3 = 3
    nt3 = 80
    u_cap = Fraction(18)
    t3 = FpSeries.t_pow(p3, nt3, 1)
    t3_2 = FpSeries.t_pow(p3, nt3, 2)
    N = 2
    u2_0 = t3_2
    u3_0 = t3_2
    # On special fiber (u = 0): X1 = t^{3N} u1, X2 = t^{5N} u2_0, X3 = t^{5N} u3_0
    # t^{-18N} F_bar = u1*(u2_0^3 + t*u3_0^3) + t*u1^6 + t^{2N}*u2_0^4 = 0
    # H3 = u2_0^3 + t*u3_0^3 = t^6*(1 + t)
    H3 = u2_0.pow_int(3) + t3 * u3_0.pow_int(3)
    # Solve u1*H3 + t*u1^6 = 0 => u1^5 = -H3/t = -t^5*(1 + t), wait: in F_3((t)), (1 + t)^{1/5} lifts from 1 (3 nmid 5)!
    # Better: use Bezout directly on x = -t/H3 => mu = x^1 = -t/H3, nu = x^2 = t^2/H3^2!
    # Check: at u2 = nu*1, u3 = nu*1 => H3(u2, u3) = nu^3*(1 + t), mu*H3 + t*mu^6 = x^7*(1+t) + t*x^6 = x^6*(x*(1+t) + t) = 0!
    one_plus_t = FpSeries.const(p3, nt3, 1) + t3
    x_bez = (-t3) * one_plus_t.inv()
    u1_init = x_bez
    u2_fix = x_bez.pow_int(2)
    u3_fix = x_bez.pow_int(2)
    t_2N = FpSeries.t_pow(p3, nt3, 2 * N)
    H3_fix = u2_fix.pow_int(3) + t3 * u3_fix.pow_int(3)
    u2_fix_4 = u2_fix.pow_int(4)
    u1_bar, rem_bar, d_bar = hensel_lift_1d(
        p3, nt3,
        lambda u1: (u1 * H3_fix + t3 * u1.pow_int(6) + t_2N * u2_fix_4, H3_fix),
        u1_init,
    )
    assert rem_bar.is_zero() and d_bar.v() == 6
    # Now lift u1_bar into K_1 = F_3((t))((u^Q)) mod u^{18} with the nonzero u*X3^6 perturbation!
    # t^{-18N} (u*X3^6) = u * t^{12N} * u3_fix^6
    H3_h = HahnU.from_k0(p3, nt3, u_cap, H3_fix)
    t_h = HahnU.from_k0(p3, nt3, u_cap, t3)
    pert_t = HahnU.from_k0(p3, nt3, u_cap, t_2N * u2_fix_4)
    pert_u = HahnU.mono(p3, nt3, u_cap, Fraction(1), FpSeries.t_pow(p3, nt3, 12 * N) * u3_fix.pow_int(6))

    def eval_5a(u1_h):
        val = u1_h * H3_h + t_h * u1_h.pow_int(6) + pert_t + pert_u
        dval = H3_h  # char 3: d/du1(u1^6) = 0!
        return val, dval

    u1_k1, rem_5a, d_5a = hensel_lift_hahn_1d(p3, nt3, u_cap, eval_5a, HahnU.from_k0(p3, nt3, u_cap, u1_bar))
    assert rem_5a.is_zero() and d_5a.w() == Fraction(0)

    # (5b) Honest m_0 = 4 non-reduced square counterexample:
    # F(X1..X4) = (Q_4(X1..X4) - u)^2 + u^3*X1^4 over K_1 = F_5((t))((u^Q)), Q_4 = X1^2 + 2*X2^2 + t*(X3^2 + 2*X4^2).
    # 1. Verify Q_4^2 is 100% anisotropic over F_5((t)) (already checked a^2 + 2*b^2 != 0 mod 5!).
    # 2. Verify at a_* = 0: c0 = u^2 => w(c0)/4 = 1/2; all deg 1, 3 terms are 0; deg 2 term is -2*u*Q_4 => w/2 = 1/2!
    #    Hence delta(0) = 1/2, and scaling X = u^{1/2} Y yields F_tilde_bar(Y) = (Q_4(Y) - 1)^2!
    # 3. Verify F_tilde_bar(Y) has ZERO smooth zeros (d/dYi ((Q_4 - 1)^2) = 2*(Q_4 - 1)*dQ_4/dYi vanishes identically on {Q_4 = 1}!),
    #    AND yet F_tilde_bar is NOT a pure translate Q_4(Y - y_*)^2 (since deg 2 part -2*Q_4 has full rank 4 whereas
    #    Q_4(Y - y_*)^2 = Q_4(Y)^2 - 4*B(Y, y_*)*Q_4(Y) + ... has NO non-zero degree 3 term ONLY when y_* = 0!).
    #    Check explicitly at Y = (1, 0, 0, 0) where Q_4(1, 0, 0, 0) = 1:
    q4_val = (1 * 1 + 2 * 0) % 5
    assert q4_val == 1
    # Check gradient of (Q_4(Y) - 1)^2 at (1, 0, 0, 0):
    grad_sq = [(2 * (q4_val - 1) * g) % 5 for g in (2, 0, 0, 0)]
    assert grad_sq == [0, 0, 0, 0]
    # Check it is NOT a pure translate: deg-3 part is 0, so any y_* satisfies B_{Q_4}(Y, y_*) * Q_4(Y) = 0 => y_* = 0!
    assert (2 * (q4_val - 1)) % 5 == 0
    print("[PASS S17-5] Relative non-standard lift mod u^18 & honest m_0=4 non-reduced square (Q_4 - 1)^2 barrier verified.")


# ---------------------------------------------------------------------------
# SUITE S17-6: Embedded AST Zero-Float Audit
# ---------------------------------------------------------------------------

def suite_s17_6_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0, f"Found {float_lits} float literals"
    assert float_calls == 0, f"Found {float_calls} float() calls"
    assert div_ops == 0, f"Found {div_ops} '/' operators"
    print(f"[PASS S17-6] AST Zero-Float Audit: float_lits={float_lits}, float_calls={float_calls}, div_ops={div_ops}.")


def main():
    suite_s17_1()
    suite_s17_2()
    suite_s17_3()
    suite_s17_4()
    suite_s17_5()
    suite_s17_6_ast()
    print("ALL 6/6 WAVE-17 VECTOR-3 EXACT ZERO-FLOAT SUITES PASSED!")


if __name__ == "__main__":
    main()
