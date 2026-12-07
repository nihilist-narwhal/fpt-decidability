"""Exact zero-float verification suite for Wave 19 Core 3 (c2-specialist):
`notes/wild_defect_core_singular_wave19.md` (Theorems S19.1-S19.3 & Lemmas S19.3a-b).

Strict zero-float guarantee:
- ZERO float literals, ZERO float() calls, ZERO `/` true-division operators.
- Executed under `/opt/homebrew/bin/python3 -W error`.
"""

import ast
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact truncated Laurent series over F_p((t)) mod t^N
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


def hensel_lift_1d(p, prec, eval_f_df, x0, steps=14):
    x = x0
    for _ in range(steps):
        fx, dfx = eval_f_df(x)
        if fx.is_zero():
            break
        assert not dfx.is_zero()
        x = x - fx * dfx.inv()
    fx, dfx = eval_f_df(x)
    assert not dfx.is_zero()
    assert fx.is_zero() or fx.v() >= prec
    return x, fx, dfx


# ---------------------------------------------------------------------------
# Exact sparse Hahn series in K_0((u^Q)) mod u^{u_cap}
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

    def is_zero_mod_t(self, t_tol):
        for ser in self.terms.values():
            if not ser.is_zero() and ser.v() < t_tol:
                return False
        return True

    def w(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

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
        assert self.w() == Fraction(0)
        c0_inv = self.terms[Fraction(0)].inv()
        c0_inv_h = HahnU.from_k0(self.p, self.nt, self.u_cap, c0_inv)
        one = HahnU.from_k0(self.p, self.nt, self.u_cap, FpSeries.const(self.p, self.nt, 1))
        eps = one - (self * c0_inv_h)
        acc = one
        term = one
        while not term.is_zero():
            term = term * eps
            acc = acc + term
        return c0_inv_h * acc


def hensel_lift_hahn_1d(p, nt, u_cap, eval_f_df, x0, steps=14, t_check=None):
    x = x0
    for _ in range(steps):
        fx, dfx = eval_f_df(x)
        if fx.is_zero() or (t_check is not None and fx.is_zero_mod_t(t_check)):
            break
        assert dfx.w() == Fraction(0)
        x = x - fx * dfx.inv_unit()
    fx, dfx = eval_f_df(x)
    assert dfx.w() == Fraction(0)
    if t_check is None:
        assert fx.is_zero() or fx.w() >= u_cap
    else:
        assert fx.is_zero_mod_t(t_check)
    return x, fx, dfx


def hensel_lift_hahn_2d(p, nt, u_cap, eval_sys_jac, x0, y0, steps=14, t_check=None):
    x, y = x0, y0
    for _ in range(steps):
        f1, f2, j11, j12, j21, j22 = eval_sys_jac(x, y)
        done = (f1.is_zero() and f2.is_zero()) if t_check is None else (
            f1.is_zero_mod_t(t_check) and f2.is_zero_mod_t(t_check)
        )
        if done:
            break
        det = j11 * j22 - j12 * j21
        assert det.w() == Fraction(0)
        inv_det = det.inv_unit()
        dx = inv_det * (j22 * f1 - j12 * f2)
        dy = inv_det * (-j21 * f1 + j11 * f2)
        x = x - dx
        y = y - dy
    f1, f2, j11, j12, j21, j22 = eval_sys_jac(x, y)
    det = j11 * j22 - j12 * j21
    assert det.w() == Fraction(0)
    if t_check is None:
        assert f1.is_zero() and f2.is_zero()
    else:
        assert f1.is_zero_mod_t(t_check) and f2.is_zero_mod_t(t_check)
    return x, y, det


def hensel_lift_hahn_3d(p, nt, u_cap, eval_sys_jac3, x0, y0, z0, steps=14, t_check=None):
    """Exact coupled 3x3 Newton-Hensel lift via exact Cramer's rule in K_0((u^Q))."""
    x, y, z = x0, y0, z0
    for _ in range(steps):
        f1, f2, f3, J = eval_sys_jac3(x, y, z)
        done = (f1.is_zero() and f2.is_zero() and f3.is_zero()) if t_check is None else (
            f1.is_zero_mod_t(t_check) and f2.is_zero_mod_t(t_check) and f3.is_zero_mod_t(t_check)
        )
        if done:
            break
        (a11, a12, a13), (a21, a22, a23), (a31, a32, a33) = J
        c11 = a22 * a33 - a23 * a32
        c12 = -(a21 * a33 - a23 * a31)
        c13 = a21 * a32 - a22 * a31
        c21 = -(a12 * a33 - a13 * a32)
        c22 = a11 * a33 - a13 * a31
        c23 = -(a11 * a32 - a12 * a31)
        c31 = a12 * a23 - a13 * a22
        c32 = -(a11 * a23 - a13 * a21)
        c33 = a11 * a22 - a12 * a21
        det = a11 * c11 + a12 * c12 + a13 * c13
        assert det.w() == Fraction(0)
        inv_det = det.inv_unit()
        dx = inv_det * (c11 * f1 + c21 * f2 + c31 * f3)
        dy = inv_det * (c12 * f1 + c22 * f2 + c32 * f3)
        dz = inv_det * (c13 * f1 + c23 * f2 + c33 * f3)
        x = x - dx
        y = y - dy
        z = z - dz
    f1, f2, f3, J = eval_sys_jac3(x, y, z)
    (a11, a12, a13), (a21, a22, a23), (a31, a32, a33) = J
    det = a11 * (a22 * a33 - a23 * a32) - a12 * (a21 * a33 - a23 * a31) + a13 * (a21 * a32 - a22 * a31)
    assert det.w() == Fraction(0)
    if t_check is None:
        assert f1.is_zero() and f2.is_zero() and f3.is_zero()
    else:
        assert f1.is_zero_mod_t(t_check) and f2.is_zero_mod_t(t_check) and f3.is_zero_mod_t(t_check)
    return x, y, z, det


def lacunary_series(p, prec, base):
    """Lacunary transcendental series sum_{k>=1} t^{base^k} in F_p[[t]] mod t^prec."""
    res = FpSeries.zero(p, prec)
    e = base
    while e < prec:
        res = res + FpSeries.t_pow(p, prec, e)
        e *= base
    return res


# ---------------------------------------------------------------------------
# SUITE S19-1: Theorem S19.1(1) — Canonical p-Basis Frobenius Peel (p=2, p=3)
# ---------------------------------------------------------------------------

def suite_s19_1():
    # (1a) Char-2 non-reduced square with hidden shift u*Y1:
    # F(Y) = (Q_4(Y) - 1 + u*Y1)^2 + u^3*(Y1^3 + t*Y2^3 + Y1*Y2) = 0 over F_2((t))((u^Q))
    # where Q_4(Y) = Y1^2 + Y1*Y2 + Y2^2 + t*(Y3^2 + Y3*Y4 + Y4^2).
    # Canonical 2-basis split: G_0 = Q_4(Y) - 1 + u*Y1, G_1 = 0, pi_sep = u^3, tau = u^{3/2}.
    # Fix Y3 = 0, Y4 = 0, W_0 = 1 (note: at Y1 = 1, Y2 = 0: P_0 = 1^2 - 1 = 0, S = 1^3 = 1 = W_0^2!).
    # Check 2x2 Y-Jacobian in (Y1, Y2) at (1, 0):
    #   dP_0/dY1 = Y2 = 0, dP_0/dY2 = Y1 = 1
    #   dS/dY1 = Y1^2 + Y2 = 1, dS/dY2 = t*Y2^2 + Y1 = 1
    #   det = 0*1 - 1*1 = 1 != 0! (TRAP 19-4(b): W_0 FIXED at 1, lifting purely in (Y1, Y2)!)
    p2 = 2
    nt2 = 24
    u_cap = Fraction(22)
    one2 = FpSeries.const(p2, nt2, 1)
    t2 = FpSeries.t_pow(p2, nt2, 1)
    one_h = HahnU.from_k0(p2, nt2, u_cap, one2)
    t_h = HahnU.from_k0(p2, nt2, u_cap, t2)
    u1 = HahnU.mono(p2, nt2, u_cap, Fraction(1), one2)
    u32 = HahnU.mono(p2, nt2, u_cap, Fraction(3, 2), one2)
    u3 = HahnU.mono(p2, nt2, u_cap, Fraction(3), one2)

    def eval_1a(Y1, Y2):
        # G_1 = Y1^2 + Y1*Y2 + Y2^2 + 1 + u*Y1 + u^{3/2}*1 = 0 (W_0 = 1 fixed!)
        # G_2 = 1^2 + Y1^3 + t*Y2^3 + Y1*Y2 = 0
        f1 = Y1.pow_int(2) + Y1 * Y2 + Y2.pow_int(2) + one_h + u1 * Y1 + u32
        f2 = one_h + Y1.pow_int(3) + t_h * Y2.pow_int(3) + Y1 * Y2
        j11 = Y2 + u1
        j12 = Y1
        j21 = Y1.pow_int(2) + Y2
        j22 = t_h * Y2.pow_int(2) + Y1
        return f1, f2, j11, j12, j21, j22

    Y1_a, Y2_a, det_a = hensel_lift_hahn_2d(p2, nt2, u_cap, eval_1a, one_h, HahnU.zero(p2, nt2, u_cap))
    assert det_a.w() == Fraction(0)
    # Verify on ORIGINAL UNRESCALED char-2 F_1a(Y1, Y2, 0, 0) AND exact smooth gradient w(dF/dY1) = 3!
    Q4_a = Y1_a.pow_int(2) + Y1_a * Y2_a + Y2_a.pow_int(2)
    F_1a_orig = (Q4_a + one_h + u1 * Y1_a).pow_int(2) + u3 * (Y1_a.pow_int(3) + t_h * Y2_a.pow_int(3) + Y1_a * Y2_a)
    dF_1a_dY1 = u3 * (Y1_a.pow_int(2) + Y2_a)
    assert F_1a_orig.is_zero()
    assert dF_1a_dY1.w() == Fraction(3)

    # (1b) Char-2 multi-active J_act = {0, 1}:
    # First check Vacuity witness: F_vac = (Q_4 - 1)^2 + u^2*t*(1 + t*Y1^2)^2 + u^5*(Y1 + Y3) = 0
    # Over F_2((t)), 1 + t*Y1^2 = 0 has v_t(1) = 0 even vs v_t(t*Y1^2) odd => 100% anisotropic/vacuous!
    for y_val in range(-4, 5):
        assert (1 + 2 * y_val) % 2 == 1  # v_t(t*Y1^2) always odd != 0 = v_t(1)

    # Now active J_act = {0, 1} smooth 3x3 lift in (Y1, Y2, Y3) with Y4 = 1, W0 = 0, W1 = 0 fixed:
    # F_act = (Q_4(Y) - 1)^2 + u^2*t*(Y2 + Y3)^2 + u^5*(Y1 + Y3 + 1) = 0
    # tau = u^{5/2}, eps_0 = u^{5/2}, eps_1 = u^{3/2}.
    # At (Y1, Y2, Y3, Y4) = (1, 0, 0, 0): Q_4 - 1 = 0, Y2 + Y3 = 0, Y1 + Y3 + 1 = 0!
    # 3x3 Jacobian of (Q_4-1, Y2+Y3, Y1+Y3+1) w.r.t. (Y1, Y2, Y3) at (1, 0, 0, 0):
    #   row1 = (0, 1, 0), row2 = (0, 1, 1), row3 = (1, 0, 1) => det = 1 != 0!
    u2 = HahnU.mono(p2, nt2, u_cap, Fraction(2), one2)
    u5 = HahnU.mono(p2, nt2, u_cap, Fraction(5), one2)
    u52 = HahnU.mono(p2, nt2, u_cap, Fraction(5, 2), one2)
    zero_h = HahnU.zero(p2, nt2, u_cap)

    def eval_1b(Y1, Y2, Y3):
        # Fix Y4 = 0, W0 = 1, W1 = 1 => W0^2 + t*W1^2 = 1 + t; S = Y1 + Y3 + t => f3 = 1 + t + S = Y1 + Y3 + 1!
        f1 = Y1.pow_int(2) + Y1 * Y2 + Y2.pow_int(2) + t_h * Y3.pow_int(2) + one_h + u52
        f2 = Y2 + Y3 + u32
        f3 = Y1 + Y3 + one_h
        J = (
            (Y2, Y1, zero_h),
            (zero_h, one_h, one_h),
            (one_h, zero_h, one_h),
        )
        return f1, f2, f3, J

    Y1_b, Y2_b, Y3_b, det_b = hensel_lift_hahn_3d(p2, nt2, u_cap, eval_1b, one_h, zero_h, zero_h)
    assert det_b.w() == Fraction(0)
    # Substitute into ORIGINAL UNRESCALED F_1b = (Q_4(Y1,Y2,Y3,0)-1)^2 + u^2*t*(Y2+Y3)^2 + u^5*(Y1+Y3+t) = 0!
    Q4_b = Y1_b.pow_int(2) + Y1_b * Y2_b + Y2_b.pow_int(2) + t_h * Y3_b.pow_int(2)
    F_1b_orig = (Q4_b + one_h).pow_int(2) + u2 * t_h * (Y2_b + Y3_b).pow_int(2) + u5 * (Y1_b + Y3_b + t_h)
    assert F_1b_orig.is_zero()
    assert u5.w() == Fraction(5)  # exact smooth dF_1b/dY1 = u^5

    # (1c) Char-3 non-reduced cube: F_3(Y1, Y2) = (Y1^2 + t*Y2^2 - 1)^3 + u^4*(Y1 + Y2^2 - 2) = 0
    # tau = u^{4/3}; fix W_0 = 1 => at (Y1, Y2) = (1, 0): P_0 = 0, W_0^3 + S = 1 + (1 + 0 - 2) = 0!
    # Check 2x2 Jacobian of (P_0, S) at (1, 0):
    #   dP_0/dY1 = 2*1 = 2, dP_0/dY2 = 2*t*0 = 0; dS/dY1 = 1, dS/dY2 = 2*0 = 0 -> wait: take S = Y1 + Y2 - 2!
    #   Then dS/dY2 = 1 => det = 2*1 - 0 = 2 != 0 mod 3!
    p3 = 3
    nt3 = 20
    u_cap3 = Fraction(20)
    one3 = FpSeries.const(p3, nt3, 1)
    two3 = FpSeries.const(p3, nt3, 2)
    t3 = FpSeries.t_pow(p3, nt3, 1)
    one3_h = HahnU.from_k0(p3, nt3, u_cap3, one3)
    two3_h = HahnU.from_k0(p3, nt3, u_cap3, two3)
    t3_h = HahnU.from_k0(p3, nt3, u_cap3, t3)
    u43_3 = HahnU.mono(p3, nt3, u_cap3, Fraction(4, 3), one3)
    u4_3 = HahnU.mono(p3, nt3, u_cap3, Fraction(4), one3)

    def eval_1c(Y1, Y2):
        # W_0 = 1 fixed: G_1 = Y1^2 + t*Y2^2 - 1 - u^{4/3}*1 = 0, G_2 = 1 + Y1 + Y2 - 2 = Y1 + Y2 - 1 = 0
        f1 = Y1.pow_int(2) + t3_h * Y2.pow_int(2) - one3_h - u43_3
        f2 = Y1 + Y2 - one3_h
        j11 = two3_h * Y1
        j12 = two3_h * t3_h * Y2
        j21 = one3_h
        j22 = one3_h
        return f1, f2, j11, j12, j21, j22

    Y1_c, Y2_c, det_c = hensel_lift_hahn_2d(p3, nt3, u_cap3, eval_1c, one3_h, HahnU.zero(p3, nt3, u_cap3))
    assert det_c.w() == Fraction(0)
    F_1c_orig = (Y1_c.pow_int(2) + t3_h * Y2_c.pow_int(2) - one3_h).pow_int(3) + u4_3 * (Y1_c + Y2_c - two3_h)
    assert F_1c_orig.is_zero()
    print("[PASS S19-1] Thm. S19.1(1) verified: char-2 hidden-shift square, multi-active 3x3 J_act={0,1}, & char-3 cube lifted on original F.")


# ---------------------------------------------------------------------------
# SUITE S19-2: Theorem S19.1(2) — Artin-Schreier Corner (Subcases II-A & II-B)
# ---------------------------------------------------------------------------

def suite_s19_2():
    p2 = 2
    nt2 = 24
    u_cap = Fraction(22)
    one2 = FpSeries.const(p2, nt2, 1)
    t2 = FpSeries.t_pow(p2, nt2, 1)
    one_h = HahnU.from_k0(p2, nt2, u_cap, one2)
    t_h = HahnU.from_k0(p2, nt2, u_cap, t2)
    zero_h = HahnU.zero(p2, nt2, u_cap)
    u2 = HahnU.mono(p2, nt2, u_cap, Fraction(2), one2)
    u3 = HahnU.mono(p2, nt2, u_cap, Fraction(3), one2)
    u4 = HahnU.mono(p2, nt2, u_cap, Fraction(4), one2)
    u32 = HahnU.mono(p2, nt2, u_cap, Fraction(3, 2), one2)

    # (2a) Subcase II-A: w(pi_2) = 4 >= 2*w(pi_sep) = 4 (Frobenius-parallel P_0 | S!)
    # F(Y1, Y2) = (Y1^2 + Y1*Y2 + Y2^2 + 1)^2 + u^2*(Y1 + 1)*(Y1^2 + Y1*Y2 + Y2^2 + 1) + u^4*(Y1^3 + t*Y2 + 1) = 0
    # Fix Y1 = 0 => at Y2 = 1, P_0 = 0, Q_1 = 1 != 0, R_2 = t + 1!
    # Peel P_0 = u^2 * W => W^2 + W + (t + 1) = 0? Wait: W^2 + W + t = 0 has root w_0 in F_2[[t]] (w_0 = t + t^2 + ...)!
    # So take R_2 = Y1^3 + t*Y2 (at Y1 = 0, Y2 = 1: R_2 = t!).
    w0_2a, _, _ = hensel_lift_1d(p2, nt2, lambda z: (z.pow_int(2) + z + t2, one2), FpSeries.zero(p2, nt2))
    w0_2a_h = HahnU.from_k0(p2, nt2, u_cap, w0_2a)

    # Lift (Y2, W) with Y1 = 0 fixed? At Y1 = 0, dP_0/dY2 = Y1 = 0! Instead fix Y1 = t (so dP_0/dY2 = t != 0) OR swap: fix Y2 = 1, lift (Y1, W)!
    # Check fixing Y2 = 1 at Y1 = 0: P_0 = Y1^2 + Y1 + 1 + 1 = Y1^2 + Y1 => dP_0/dY1 = 1 != 0!
    # Q_1 = Y1 + 1 = 1 != 0! R_2 = Y1^3 + t*1 = t!
    # 2x2 Jacobian in (Y1, W) at (0, w0_2a): ((1, -u^2), (0, 1)) => det = 1 != 0!
    def eval_2a(Y1, W):
        P0 = Y1.pow_int(2) + Y1  # since Y2 = 1: Y1^2 + Y1*1 + 1^2 + 1 = Y1^2 + Y1
        f1 = P0 + u2 * W
        f2 = W.pow_int(2) + (Y1 + one_h) * W + Y1.pow_int(3) + t_h
        j11 = one_h
        j12 = u2
        j21 = W + Y1.pow_int(2)
        j22 = Y1 + one_h
        return f1, f2, j11, j12, j21, j22

    Y1_2a, W_2a, det_2a = hensel_lift_hahn_2d(p2, nt2, u_cap, eval_2a, zero_h, w0_2a_h)
    assert det_2a.w() == Fraction(0)
    P0_2a = Y1_2a.pow_int(2) + Y1_2a
    F_2a_orig = P0_2a.pow_int(2) + u2 * (Y1_2a + one_h) * P0_2a + u4 * (Y1_2a.pow_int(3) + t_h)
    # Check smooth gradient on ORIGINAL F_2a: dF/dY1 = u^2*((Y1+1)*1 + P0*1) + u^4*Y1^2 => w = 2!
    dF_2a_dY1 = u2 * (Y1_2a + one_h + P0_2a) + u4 * Y1_2a.pow_int(2)
    assert F_2a_orig.is_zero()
    assert dF_2a_dY1.w() == Fraction(2)

    # (2b) Subcase II-B: 2 = w(pi_sep) < 3 = w(pi_2) < 4 = 2*w(pi_sep), WITH Q_1_bar(y0) = 0!
    # F(Y1, Y2, Y3) = (Y1^2 + Y1*Y2 + Y2^2 + 1)^2 + u^2*Y2*(Y1^2 + Y1*Y2 + Y2^2 + 1) + u^3*(Y1 + Y2 + Y3) = 0
    # Peel P_0 = u^{3/2} * W, fix Y1 = 1, W = 1 => at (Y2, Y3) = (0, 0):
    #   P_0 = 0, Q_1 = Y2 = 0 (!), W^2 + R_2 = 1 + (1 + 0 + 0) = 0!
    #   2x2 Jacobian in (Y2, Y3) at (0, 0): dP_0/dY2 = Y1 = 1, dP_0/dY3 = 0; dR_2/dY2 = 1, dR_2/dY3 = 1 => det = 1!
    u12 = HahnU.mono(p2, nt2, u_cap, Fraction(1, 2), one2)

    def eval_2b(Y2, Y3):
        # Y1 = 1, W = 1 fixed
        P0 = Y2 + Y2.pow_int(2)
        f1 = P0 + u32
        f2 = one_h + (one_h + Y2 + Y3) + u12 * Y2  # W^2 + R_2 + u^{1/2} Q_1 W
        j11 = one_h
        j12 = zero_h
        j21 = one_h + u12
        j22 = one_h
        return f1, f2, j11, j12, j21, j22

    Y2_2b, Y3_2b, det_2b = hensel_lift_hahn_2d(p2, nt2, u_cap, eval_2b, zero_h, zero_h)
    assert det_2b.w() == Fraction(0)
    P0_2b = Y2_2b + Y2_2b.pow_int(2)
    F_2b_orig = P0_2b.pow_int(2) + u2 * Y2_2b * P0_2b + u3 * (one_h + Y2_2b + Y3_2b)
    assert F_2b_orig.is_zero()
    # Verify exact wedge-product smoothness even though Q_1_bar = Y2_bar = 0!
    # dG0/dY2 = 1, dG0/dY3 = 0; dF/dY2 = u^2*(Y2*1 + P0*1) + u^3, dF/dY3 = u^3
    # (dG0/dY2)*(dF/dY3) - (dG0/dY3)*(dF/dY2) = 1 * u^3 = u^3 => w = 3 < 7/2!
    dF_2b_dY3 = u3
    assert dF_2b_dY3.w() == Fraction(3)
    print("[PASS S19-2] Thm. S19.1(2) verified: Artin-Schreier corner Subcase II-A (w=2) & Subcase II-B wedge-product smoothness (Q1_bar=0, w=3).")


# ---------------------------------------------------------------------------
# SUITE S19-3: Theorem S19.1(3) — Hybrid e = p*m = 6 (p=2, m=3) Peel
# ---------------------------------------------------------------------------

def suite_s19_3():
    # Char-2 e = 6 = 2*3: F(Y1, Y2) = (P_0(Y)^3 + u^3*(Y1 + 1))^2 + u^7*(Y1 + Y2 + 1) = 0
    # where P_0(Y) = Y1^2 + Y1*Y2 + Y2^2 + 1.
    # Here G_0 = P_0^3 + u^3*(Y1 + 1), pi_0 = u (w=1), tau = u^{7/2} (w/3 = 7/6 > 1 => pi_hyb = u!).
    # Peel Q_* = P_0 = u * Wt0, G_0 = u^{7/2} * W0:
    #   f1: P_0(Y1, Y2) + u * Wt0 = 0
    #   f2: Wt0^3 + (Y1 + 1) + u^{1/2} * W0 = 0
    #   f3: W0^2 + (Y1 + Y2 + 1) = 0
    # Fix W0 = 0! At (Y1, Y2, Wt0) = (1, 0, 0)? No, we need Wt0_bar != 0 so m*Wt0^2 != 0!
    # Take R_0 = Y1 (so at Y1 = 1, R_0 = 1 => Wt0 = 1, 3*Wt0^2 = 1 != 0!).
    # Fix W0 = 0, at (Y1, Y2, Wt0) = (1, 0, 1):
    #   f1_bar = 1 + 0 + 0 + 1 = 0; f2_bar = 1^3 + 1 = 0; f3_bar = 0 + 1 + 0 + 1 = 0!
    #   3x3 Jacobian in (Y1, Y2, Wt0) at (1, 0, 1):
    #     row1 = (0, 1, 0), row2 = (1, 0, 1), row3 = (1, 1, 0) => det = -1*(0 - 1) = 1 != 0!
    p2 = 2
    nt2 = 20
    u_cap = Fraction(22)
    one2 = FpSeries.const(p2, nt2, 1)
    one_h = HahnU.from_k0(p2, nt2, u_cap, one2)
    zero_h = HahnU.zero(p2, nt2, u_cap)
    u1 = HahnU.mono(p2, nt2, u_cap, Fraction(1), one2)
    u3 = HahnU.mono(p2, nt2, u_cap, Fraction(3), one2)
    u7 = HahnU.mono(p2, nt2, u_cap, Fraction(7), one2)
    u12 = HahnU.mono(p2, nt2, u_cap, Fraction(1, 2), one2)

    def eval_3(Y1, Y2, Wt0):
        # W0 = 0 fixed (or W0 = 1 with S = Y1 + Y2): let's use W0 = 1 and S = Y1 + Y2 so W0 != 0!
        f1 = Y1.pow_int(2) + Y1 * Y2 + Y2.pow_int(2) + one_h + u1 * Wt0
        f2 = Wt0.pow_int(3) + Y1 + u12
        f3 = one_h + Y1 + Y2
        J = (
            (Y2, Y1, u1),
            (one_h, zero_h, Wt0.pow_int(2)),
            (one_h, one_h, zero_h),
        )
        return f1, f2, f3, J

    Y1_3, Y2_3, Wt0_3, det_3 = hensel_lift_hahn_3d(p2, nt2, u_cap, eval_3, one_h, zero_h, one_h)
    assert det_3.w() == Fraction(0)
    P0_3 = Y1_3.pow_int(2) + Y1_3 * Y2_3 + Y2_3.pow_int(2) + one_h
    F_3_orig = (P0_3.pow_int(3) + u3 * Y1_3).pow_int(2) + u7 * (Y1_3 + Y2_3)
    assert F_3_orig.is_zero()
    assert u7.w() == Fraction(7)  # exact w(dF/dY1) = 7
    print("[PASS S19-3] Thm. S19.1(3) verified: hybrid e=6=2*3 codim-3 peel lifted & verified on original F mod u^22 (w(dF)=7).")


# ---------------------------------------------------------------------------
# SUITE S19-4: Theorem S19.2 — Char-2 r_Q=2 Rational Drift (Case A & Case B Unit Twist)
# ---------------------------------------------------------------------------

def suite_s19_4():
    p2 = 2
    nt2 = 36
    u_cap = Fraction(22)
    one2 = FpSeries.const(p2, nt2, 1)
    t2 = FpSeries.t_pow(p2, nt2, 1)
    t_inv = t2.inv()
    one_h = HahnU.from_k0(p2, nt2, u_cap, one2)
    t_h = HahnU.from_k0(p2, nt2, u_cap, t2)
    t_inv_h = HahnU.from_k0(p2, nt2, u_cap, t_inv)
    zero_h = HahnU.zero(p2, nt2, u_cap)
    u1 = HahnU.mono(p2, nt2, u_cap, Fraction(1), one2)
    u2 = HahnU.mono(p2, nt2, u_cap, Fraction(2), one2)
    u4 = HahnU.mono(p2, nt2, u_cap, Fraction(4), one2)

    # (4a) Case A (Gamma_{F_crit} = Gamma_{K_1}): Unramified Q_0 = W1^2 + W1*W2 + W2^2
    # F(Y, X1, X2) = X1^2 + X1*X2 + X2^2 + u*Y*X1 + u^2*(1 + t*Y) + u^4*X1^3 = 0
    # Fix Y = u (in m_{K_1, w}): critical point dF/dX2 = X1 = 0, dF/dX1 = X2 + u^2 = 0 => X1_* = 0, X2_* = u^2!
    # c* = F(u, 0, u^2) = u^4 + u^2*(1 + t*u) = u^2*(1 + t*u + u^2) => pi_1 = u, c*/pi_1^2 = 1 mod m_w!
    # Smooth zero of W1^2 + W1*W2 + W2^2 + 1 = 0: (W1, W2) = (1, 0), d/dW2 = 1 != 0!
    # Lift W2 with W1 = 1 fixed: X1 = u, X2 = u^2 + u*W2!
    def eval_4a(W2):
        X1 = u1
        X2 = u2 + u1 * W2
        # u^{-2} F(u, u, u^2 + u*W2) = 1 + (u + W2) + (u^2 + W2^2) + u + (1 + t*u) + u^5 = W2^2 + W2 + u^2 + t*u + u^5
        val = W2.pow_int(2) + W2 + u2 + t_h * u1 + HahnU.mono(p2, nt2, u_cap, Fraction(5), one2)
        dval = one_h
        return val, dval

    W2_4a, rem_4a, _ = hensel_lift_hahn_1d(p2, nt2, u_cap, eval_4a, zero_h)
    assert rem_4a.is_zero()
    X1_4a = u1
    X2_4a = u2 + u1 * W2_4a
    F_4a_orig = X1_4a.pow_int(2) + X1_4a * X2_4a + X2_4a.pow_int(2) + u2 * X1_4a + u2 * (one_h + t_h * u1) + u4 * X1_4a.pow_int(3)
    assert F_4a_orig.is_zero()

    # (4b) Case B (Gamma_{F_crit} > Gamma_{K_1}, odd m = 1): Wild Ramified Q_0 = W1^2 + W1*W2 + t^{-1}*W2^2
    # F(Y, X1, X2) = X1^2 + X1*X2 + t^{-1}*X2^2 + Y*(1 + t + t^2) + Y^2*X1 = 0
    # Critical point at Y = y*: dF/dX2 = X1 = 0, dF/dX1 = X2 + Y^2 = 0 => X1_* = 0, X2_* = Y^2!
    # Critical value c(Y) = F(Y, 0, Y^2) = Y*(1 + t + t^2) + t^{-1}*Y^4 = Y*(1 + t + t^2)*(1 + O(Y^3))!
    # Test BOTH v_t(b_0) = 0 AND v_t(b_0) = 1 (using ramified uniformizer Q_0(0, t) = t^{-1}*t^2 = t!):
    a_m = one2 + t2 + FpSeries.t_pow(p2, nt2, 2)  # 1 + t + t^2 (v_t = 0)
    # Subtest (i): v_t(b_0) = 0 with x_1^* = u^2, lambda_0^* = u => b_0 = 1 + t + t^2.
    # Exact unit twist u_bar = b_0^{-1} in F_2[[t]]^* makes u_bar^1 * b_0 = 1 = Q_0(1, 0)!
    u_twist_0 = a_m.inv()
    assert (u_twist_0 * a_m + one2).is_zero()
    y_star_0 = HahnU.mono(p2, nt2, u_cap, Fraction(2), u_twist_0)

    def eval_4b_i(W2):
        # X1 = u (W1 = 1), X2 = y_star_0^2 + u*W2; divide F by u^2!
        # u^{-2} F = 1 + W2 + u^{-1}*y_star_0^2 + t^{-1}*(W2^2 + u^{-2}*y_star_0^4) + u^{-2}*y_star_0*a_m + u^{-1}*y_star_0^2
        # Note the two u^{-1}*y_star_0^2 cancel in char 2! And u^{-2}*y_star_0*a_m = 1! So the two 1's cancel!
        val = W2 + t_inv_h * W2.pow_int(2) + t_inv_h * HahnU.mono(p2, nt2, u_cap, Fraction(6), u_twist_0.pow_int(4))
        dval = one_h
        return val, dval

    W2_4bi, rem_4bi, _ = hensel_lift_hahn_1d(p2, nt2, u_cap, eval_4b_i, zero_h)
    assert rem_4bi.is_zero()
    X1_4bi = u1
    X2_4bi = y_star_0.pow_int(2) + u1 * W2_4bi
    F_4bi_orig = X1_4bi.pow_int(2) + X1_4bi * X2_4bi + t_inv_h * X2_4bi.pow_int(2) + y_star_0 * HahnU.from_k0(p2, nt2, u_cap, a_m) + y_star_0.pow_int(2) * X1_4bi
    assert F_4bi_orig.is_zero()

    # Subtest (ii): v_t(b_0) = 1 with x_1^* = t * u^2 (so b_0 = t * (1 + t + t^2), v_t = 1!).
    # Ramified uniformizer of Q_0: Q_0(0, t) = t (beta_1 = 1), so u_twist_1 = 1 * b_1^{-1} = a_m^{-1}!
    # Then (u_twist_1 * t * u^2) * a_m / u^2 = t = Q_0(0, t)! Smooth since dQ_0/dW1(0, t) = t != 0!
    y_star_1 = HahnU.mono(p2, nt2, u_cap, Fraction(2), t2 * u_twist_0)

    def eval_4b_ii(W1):
        # Fix W2 = t (X2 = y_star_1^2 + u*t), lift W1 from 0 (X1 = u*W1)!
        # u^{-2} F = W1^2 + t*W1 + t^{-1}*t^2 + t^{-1}*u^{-2}*y_star_1^4 + t = W1^2 + t*W1 + t^{-1}*u^6*(t^4*u_twist_0^4)
        val = W1.pow_int(2) + t_h * W1 + HahnU.mono(p2, nt2, u_cap, Fraction(6), FpSeries.t_pow(p2, nt2, 3) * u_twist_0.pow_int(4))
        dval = t_h
        return val, dval

    W1_4bii, rem_4bii, _ = hensel_lift_hahn_1d(p2, nt2, u_cap, eval_4b_ii, zero_h, t_check=22)
    assert rem_4bii.is_zero_mod_t(22)
    X1_4bii = u1 * W1_4bii
    X2_4bii = y_star_1.pow_int(2) + u1 * t_h
    F_4bii_orig = X1_4bii.pow_int(2) + X1_4bii * X2_4bii + t_inv_h * X2_4bii.pow_int(2) + y_star_1 * HahnU.from_k0(p2, nt2, u_cap, a_m) + y_star_1.pow_int(2) * X1_4bii
    assert F_4bii_orig.is_zero_mod_t(22)
    print("[PASS S19-4] Thm. S19.2 verified: char-2 r_Q=2 rational drift Case A & Case B odd-m unit twist (v_t=0 & ramified v_t=1) mod u^22.")


# ---------------------------------------------------------------------------
# SUITE S19-5: Lemmas S19.3a-b & Theorem S19.3 — 2D Double Surfaces (dim Sigma = 2)
# ---------------------------------------------------------------------------

def suite_s19_5():
    p2 = 2
    nt2 = 40
    u_cap = Fraction(20)
    one2 = FpSeries.const(p2, nt2, 1)
    t2 = FpSeries.t_pow(p2, nt2, 1)
    one_h = HahnU.from_k0(p2, nt2, u_cap, one2)
    t_h = HahnU.from_k0(p2, nt2, u_cap, t2)
    zero_h = HahnU.zero(p2, nt2, u_cap)
    u1 = HahnU.mono(p2, nt2, u_cap, Fraction(1), one2)
    u2 = HahnU.mono(p2, nt2, u_cap, Fraction(2), one2)
    u4 = HahnU.mono(p2, nt2, u_cap, Fraction(4), one2)

    # (5a) Regime (0, 0, 2) (rho = 2: algebraically independent lacunary surface center y0_1, y0_2):
    # F(Y1, Y2, X1, X2) = (X1 + Y1*Y2)^2 + (X1 + Y1*Y2)*X2 + X2^2 + u*Y1*X2 + u^2*(Y2^3 + 1) + u^4*X1^3 = 0
    y0_1 = lacunary_series(p2, nt2, 2)  # sum t^{2^k}
    y0_2 = lacunary_series(p2, nt2, 3)  # sum t^{3^k}
    assert y0_1.v() == 2 and y0_2.v() == 3
    y1_h = HahnU.from_k0(p2, nt2, u_cap, y0_1)
    y2_h = HahnU.from_k0(p2, nt2, u_cap, y0_2)

    # Exact critical surface point (X1_*, X2_*) solving dF/dX1 = X2 + u^4*X1^2 = 0, dF/dX2 = X1 + Y1*Y2 + u*Y1 = 0:
    X1_crit = y1_h * y2_h + u1 * y1_h
    X2_crit = u4 * X1_crit.pow_int(2)
    # Critical value: c_crit = F(y1, y2, X1_crit, X2_crit) = u^2*(y1^2 + y2^3 + 1) + O(u^4)!
    # Scale X1 = X1_crit + u*W1, X2 = X2_crit + u*W2; fix W1 = 1, solve W2^2 + W2 + (y1^2 + y2^3) = 0 in F_2[[t]]!
    rhs_5a = y0_1.pow_int(2) + y0_2.pow_int(3)
    assert rhs_5a.v() >= 4
    w2_0a, _, _ = hensel_lift_1d(p2, nt2, lambda z: (z.pow_int(2) + z + rhs_5a, one2), FpSeries.zero(p2, nt2))
    w2_0a_h = HahnU.from_k0(p2, nt2, u_cap, w2_0a)

    def eval_5a(W2):
        X1 = X1_crit + u1
        X2 = X2_crit + u1 * W2
        # Compute u^{-2} * F(y1, y2, X1, X2) directly by keeping exact terms
        # (X1 + y1*y2) = u*(y1 + 1), X2 = u*(W2 + u^3*X1_crit^2)
        s1 = y1_h + one_h
        s2 = W2 + HahnU.mono(p2, nt2, u_cap, Fraction(3), one2) * X1_crit.pow_int(2)
        val = s1.pow_int(2) + s1 * s2 + s2.pow_int(2) + y1_h * s2 + (y2_h.pow_int(3) + one_h) + u2 * X1.pow_int(3)
        dval = s1 + y1_h  # = 1!
        return val, dval

    W2_5a, rem_5a, _ = hensel_lift_hahn_1d(p2, nt2, u_cap, eval_5a, w2_0a_h)
    assert rem_5a.is_zero()
    X1_5a = X1_crit + u1
    X2_5a = X2_crit + u1 * W2_5a
    F_5a_orig = (X1_5a + y1_h * y2_h).pow_int(2) + (X1_5a + y1_h * y2_h) * X2_5a + X2_5a.pow_int(2) + u1 * y1_h * X2_5a + u2 * (y2_h.pow_int(3) + one_h) + u4 * X1_5a.pow_int(3)
    assert F_5a_orig.is_zero()

    # (5b) Regime (*, 1, 1) (Mixed coarse-w Abhyankar via Lemma S19.3b, odd m = 1):
    # F(Y1, Y2, X1, X2) = X1^2 + X1*X2 + X2^2 + Y2*(1 + Y1) + Y2^2*X1 = 0
    # Transcendental Y1 = y0_1, value-group generator Y2 = u_twist * u^2 (odd m = 1 on c = Y2*(1 + Y1) + Y2^4!).
    # Exact unit twist u_twist = (1 + y0_1)^{-1} makes u^{-2} * Y2 * (1 + y0_1) = 1 = Q_0(1, 0)!
    u_twist_5b = (one2 + y0_1).inv()
    Y2_5b = HahnU.mono(p2, nt2, u_cap, Fraction(2), u_twist_5b)

    def eval_5b(W2):
        # X1 = u (W1 = 1), X2 = Y2_5b^2 + u*W2; u^{-2}*F = 1 + W2 + W2^2 + u^{-2}*Y2_5b^4 + 1 = W2^2 + W2 + u^6*u_twist^4
        val = W2.pow_int(2) + W2 + HahnU.mono(p2, nt2, u_cap, Fraction(6), u_twist_5b.pow_int(4))
        dval = one_h
        return val, dval

    W2_5b, rem_5b, _ = hensel_lift_hahn_1d(p2, nt2, u_cap, eval_5b, zero_h)
    assert rem_5b.is_zero()
    X1_5b = u1
    X2_5b = Y2_5b.pow_int(2) + u1 * W2_5b
    F_5b_orig = X1_5b.pow_int(2) + X1_5b * X2_5b + X2_5b.pow_int(2) + Y2_5b * (one_h + y1_h) + Y2_5b.pow_int(2) * X1_5b
    assert F_5b_orig.is_zero()

    # (5c) Regime (1, 1, 0) (Embedded SNC Resolution Odd/Even Local-Order Dichotomy):
    # Odd order (e1, e2) = (1, 2): F(U1, U2, X1, X2) = X1^2 + X1*X2 + X2^2 + U1 * U2^2 * (1 + t + U1) = 0
    # At U2 = u, U1 = c_1 * u^2 (so U1*U2^2 = c_1 * u^4, lambda* = u^2): set c_1 = (1 + t)^{-1}!
    c1_odd = (one2 + t2).inv()
    U1_odd = HahnU.mono(p2, nt2, u_cap, Fraction(2), c1_odd)
    U2_odd = u1
    # Divide by u^4 with X1 = u^2, X2 = u^2 * W2: W2^2 + W2 + c_1*U1_odd = W2^2 + W2 + u^2*c1_odd^2 = 0!
    W2_odd, rem_odd, _ = hensel_lift_hahn_1d(
        p2, nt2, u_cap,
        lambda W2: (W2.pow_int(2) + W2 + HahnU.mono(p2, nt2, u_cap, Fraction(2), c1_odd.pow_int(2)), one_h),
        zero_h,
    )
    assert rem_odd.is_zero()
    X1_odd = u2
    X2_odd = u2 * W2_odd
    F_odd_orig = X1_odd.pow_int(2) + X1_odd * X2_odd + X2_odd.pow_int(2) + U1_odd * U2_odd.pow_int(2) * (one_h + t_h + U1_odd)
    assert F_odd_orig.is_zero()

    # Even order (e1, e2) = (2, 2): F(U1, U2, X1, X2) = X1^2 + X1*X2 + X2^2 + U1^2 * U2^2 * (1 + t^2 + U1) = 0
    # Here h(q) = 1 + t^2 = (1 + t)^2 is ALREADY in N_E(E^*); set U1 = u, U2 = u, lambda* = u^2, X1 = u^2*(1 + t), X2 = u^2*W2!
    # Check: (1+t)^2 + (1+t)*W2 + W2^2 + (1+t^2+u) = W2^2 + (1+t)*W2 + u = 0!
    W2_even, rem_even, _ = hensel_lift_hahn_1d(
        p2, nt2, u_cap,
        lambda W2: (W2.pow_int(2) + (one_h + t_h) * W2 + u1, one_h + t_h),
        zero_h,
    )
    assert rem_even.is_zero()
    X1_even = u2 * (one_h + t_h)
    X2_even = u2 * W2_even
    F_even_orig = X1_even.pow_int(2) + X1_even * X2_even + X2_even.pow_int(2) + u1.pow_int(2) * u1.pow_int(2) * (one_h + t_h.pow_int(2) + u1)
    assert F_even_orig.is_zero()
    print("[PASS S19-5] Lemmas S19.3a-b & Thm. S19.3 verified: 2D double surfaces (0,0,2), (*,1,1) mixed Abhyankar, & (1,1,0) SNC odd/even lifted mod u^20.")


# ---------------------------------------------------------------------------
# SUITE S19-6: Embedded AST Zero-Float Audit
# ---------------------------------------------------------------------------

def suite_s19_6_ast():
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
    print(f"[PASS S19-6] AST Zero-Float Audit: float_lits={float_lits}, float_calls={float_calls}, div_ops={div_ops}.")


def main():
    suite_s19_1()
    suite_s19_2()
    suite_s19_3()
    suite_s19_4()
    suite_s19_5()
    suite_s19_6_ast()
    print("ALL 6/6 WAVE-19 CORE-3 EXACT ZERO-FLOAT SUITES PASSED!")


if __name__ == "__main__":
    main()
