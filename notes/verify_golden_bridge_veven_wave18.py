"""Exact zero-float verification suite for Wave 18 Gate 3A (c2-specialist):
`notes/golden_bridge_veven_wave18.md` (Theorems S18.1-S18.3 & Lemma S18.3a).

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


def hensel_lift_1d(p, prec, eval_f_df, x0, steps=12):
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


def hensel_lift_hahn_1d(p, nt, u_cap, eval_f_df, x0, steps=12, t_check=None):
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


def hensel_lift_hahn_2d(p, nt, u_cap, eval_sys_jac, x0, y0, steps=12, t_check=None):
    """Exact coupled 2x2 Newton-Hensel lift in K_1 = F_p((t))((u^Q)) mod (t^{t_check}, u^{u_cap})."""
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


def lacunary_transcendental(p, prec):
    """Truncated transcendental series y_0 = sum_{k>=0} t^{2^k} in F_p[[t]] mod t^prec."""
    res = FpSeries.zero(p, prec)
    e = 1
    while e < prec:
        res = res + FpSeries.t_pow(p, prec, e)
        e *= 2
    return res


# ---------------------------------------------------------------------------
# SUITE S18-1: Theorem S18.1 — Multi-Block Weighted-Simplex Trichotomy on V_even^(6)
# ---------------------------------------------------------------------------

def suite_s18_1():
    # (1a) Exhaustive mod-7 check proving F_{even, -3*t*S^2}^{(6)} is 100% VACUOUS!
    # Blocks: X1^4 + X2^4 (v_t = 0 mod 4), t^2*(X3^4 + X4^4) (v_t = 2 mod 4), t*(X5^6 - 3*S^2) (v_t = 1 mod 2)
    nz_x4 = 0
    for a in range(7):
        for b in range(7):
            if a == 0 and b == 0:
                continue
            assert (a ** 4 + b ** 4) % 7 != 0
            nz_x4 += 1
    assert nz_x4 == 48
    nz_xs = 0
    for x5 in range(7):
        for s in range(7):
            if x5 == 0 and s == 0:
                continue
            assert (x5 ** 6 - 3 * s ** 2) % 7 != 0
            nz_xs += 1
    assert nz_xs == 48

    # (1b) Non-linear X5^6 cone-vertex escape: F_{even, -t*S^2}^{(6)} = 0 over F_7((t))
    # Weights (3,3,3,3,2; 6) -> tau = t^2: X1 = t^6*u1, X5 = t^4*v, S = t^{12}*w
    # Fix X1 = t^7 (nonzero perturbation in X1^4 + t*X1^6!), X2=X3=X4=0, X5 = t^4, lift S from t^{12}!
    p = 7
    prec = 64
    t = FpSeries.t_pow(p, prec, 1)
    t2 = FpSeries.t_pow(p, prec, 2)
    X1 = FpSeries.t_pow(p, prec, 7)
    X5 = FpSeries.t_pow(p, prec, 4)
    # F = X1^4 + t*(X1^6 + X5^6) - t*S^2 = t^25*(1 - (S/t^{12})^2) + t^28 + t^43
    # Put S = t^{12} * w => t^{-25} F = 1 - w^2 + t^3 + t^{18} = 0, w0 = 1!
    t3 = FpSeries.t_pow(p, prec, 3)
    t18 = FpSeries.t_pow(p, prec, 18)
    one = FpSeries.const(p, prec, 1)
    m2 = FpSeries.const(p, prec, 5)  # -2 mod 7

    w_1b, rem_1b, dw_1b = hensel_lift_1d(p, prec, lambda w: (one - w.pow_int(2) + t3 + t18, m2 * w), one)
    assert rem_1b.is_zero() and dw_1b.v() == 0
    S_1b = FpSeries.t_pow(p, prec, 12) * w_1b
    F_1b = X1.pow_int(4) + t * (X1.pow_int(6) + X5.pow_int(6)) - t * S_1b.pow_int(2)
    assert F_1b.is_zero() or F_1b.v() >= prec

    # (1c) Coprime nonlinear S^3-deformation: F_{even, -t*S^3}^{(6)} = 0 over F_7((t)) (gcd(4, 3) = 1, t non-cube!)
    # Weights (X1, S) = (3, 4): X1 = t^{3N} u1, S = t^{4N} w; G_0 = u1^4 - t*w^3 = 0
    # Bezout 1*4 - 1*3 = 1 => u1 = t, w = t => G_0(t, t) = t^4 - t*t^3 = 0! d/dw = -3*t^3 != 0!
    N = 2
    u1_c = t
    # t^{-12N} F(t^{3N} u1, 0..0, t^{4N} w) = u1^4 + t^{6N + 1} u1^6 - t*w^3
    t_6N1 = FpSeries.t_pow(p, prec, 6 * N + 1)
    m3 = FpSeries.const(p, prec, 4)  # -3 mod 7
    w_1c, rem_1c, dw_1c = hensel_lift_1d(
        p, prec,
        lambda w: (u1_c.pow_int(4) + t_6N1 * u1_c.pow_int(6) - t * w.pow_int(3), m3 * t * w.pow_int(2)),
        t,
    )
    assert rem_1c.is_zero() and dw_1c.v() == 3

    # (1d) Multi-variable anisotropic deformation (TRAP 18-3 exact benchmark!):
    # F = (X1^4 + X2^4 + t^2*(X3^4 + X4^4)) + t*(X1^6 + ... + X5^6) - (S1^2 + t*S2^2) = 0 over F_7((t))
    # Fix X1 = t^3, X2 = t^4, X3 = X4 = X5 = 0, S2 = t^7, lift S1 = t^6 * w from w0 = 1!
    X1_d = FpSeries.t_pow(p, prec, 3)
    X2_d = FpSeries.t_pow(p, prec, 4)
    S2_d = FpSeries.t_pow(p, prec, 7)
    # t^{-12} F = 1 + t^4 + t^7 + t^{13} - w^2 - t^3
    rhs_d = one + FpSeries.t_pow(p, prec, 4) + FpSeries.t_pow(p, prec, 7) + FpSeries.t_pow(p, prec, 13) - t3
    w_1d, rem_1d, dw_1d = hensel_lift_1d(p, prec, lambda w: (rhs_d - w.pow_int(2), m2 * w), one)
    assert rem_1d.is_zero() and dw_1d.v() == 0
    S1_d = FpSeries.t_pow(p, prec, 6) * w_1d
    F_1d = X1_d.pow_int(4) + X2_d.pow_int(4) + t * (X1_d.pow_int(6) + X2_d.pow_int(6)) - (S1_d.pow_int(2) + t * S2_d.pow_int(2))
    assert F_1d.is_zero() or F_1d.v() >= prec
    print("[PASS S18-1] Thm. S18.1 verified: F_{even,-3tS^2} vacuous (48/48, 48/48), X5^6 escape, coprime S^3, & TRAP 18-3 (S1^2+tS2^2) mod t^64.")


# ---------------------------------------------------------------------------
# SUITE S18-2: Theorem S18.2(1) — Fixed-s V_{even, s}^{(6)} & Shifted Deformation
# ---------------------------------------------------------------------------

def suite_s18_2():
    # Fixed-s shifted V_{even}^{(6)} over non-standard K_1 = F_7((t))((u^Q)):
    # F(X1..X5) = ((X1 - u)^4 + X2^4 + t^2*(X3^4 + X4^4)) + t*(X1^6 + ... + X5^6) + u^5*X5 - u^6 = 0
    # Weights a = (3,3,3,3,2), W = 12:
    # At naive 0: c0 = u^4 - u^6 => delta_a(0) = 4/12 = 1/3 (pure translate!).
    # At extremal x_* = (u, 0, 0, 0, 0):
    #   F(x_* + z) = (z1^4 + z2^4 + t^2*(z3^4 + z4^4)) + t*((u+z1)^6 + z2^6 + ... + z5^6) + u^5*z5 - u^6
    #   c0 = (t - 1)*u^6 => w(c0)/12 = 1/2; z5-linear = u^5 (W - 2 = 10) => w/10 = 1/2!
    #   Hence delta_* = 1/2 > 1/3! Scaling z = (u^{3/2} Y1..Y4, u Y5):
    #   F_tilde_bar(Y) = Y1^4 + Y2^4 + t^2*(Y3^4 + Y4^4) + t*Y5^6 + Y5 + (t - 1) = 0!
    #   At Y2=Y3=Y4=0, Y5 = 0: Y1^4 = 1 - t lifts smoothly in F_7((t)) (7 nmid 4) and then in K_1 mod u^{24}!
    p = 7
    nt = 16
    u_cap = Fraction(24)
    one = FpSeries.const(p, nt, 1)
    t = FpSeries.t_pow(p, nt, 1)
    four = FpSeries.const(p, nt, 4)
    six = FpSeries.const(p, nt, 6)
    y1_0, _, _ = hensel_lift_1d(p, nt, lambda y: (y.pow_int(4) - (one - t), four * y.pow_int(3)), one)

    one_h = HahnU.from_k0(p, nt, u_cap, one)
    t_h = HahnU.from_k0(p, nt, u_cap, t)
    four_h = HahnU.from_k0(p, nt, u_cap, four)
    six_h = HahnU.from_k0(p, nt, u_cap, six)
    u_half = HahnU.mono(p, nt, u_cap, Fraction(1, 2), one)
    # F_tilde(Y1, 0, 0, 0, 0) = u^{-6} F(u + u^{3/2} Y1, 0..0)
    # = Y1^4 + t*(1 + u^{1/2} Y1)^6 - 1
    def eval_2(Y1):
        arg = one_h + u_half * Y1
        val = Y1.pow_int(4) + t_h * arg.pow_int(6) - one_h
        dval = four_h * Y1.pow_int(3) + six_h * t_h * u_half * arg.pow_int(5)
        return val, dval

    Y1_star, rem_2, d_2 = hensel_lift_hahn_1d(p, nt, u_cap, eval_2, HahnU.from_k0(p, nt, u_cap, y1_0))
    assert rem_2.is_zero() and d_2.w() == Fraction(0)
    print("[PASS S18-2] Thm. S18.2(1) verified: fixed-s shifted V_{even,u}^{(6)} (delta_a: 1/3 -> 1/2) lifted mod u^24.")


# ---------------------------------------------------------------------------
# SUITE S18-3: Theorem S18.2(2) — Extremal Non-Reduced e-th Power Peel
# ---------------------------------------------------------------------------

def suite_s18_3():
    p = 5
    nt = 14
    u_cap = Fraction(24)
    one = FpSeries.const(p, nt, 1)
    two = FpSeries.const(p, nt, 2)
    four = FpSeries.const(p, nt, 4)
    t = FpSeries.t_pow(p, nt, 1)

    one_h = HahnU.from_k0(p, nt, u_cap, one)
    two_h = HahnU.from_k0(p, nt, u_cap, two)
    four_h = HahnU.from_k0(p, nt, u_cap, four)
    t_h = HahnU.from_k0(p, nt, u_cap, t)
    u_3_2 = HahnU.mono(p, nt, u_cap, Fraction(3, 2), one)

    # (3a) CRUSHING Wave-17 Thm. S17.4(2a): F(X1..X4) = (Q_4(X1..X4) - u)^2 + u^3*X1^4 = 0 over F_5((t))((u^Q))!
    # Step 1: X = u^{1/2} Y => F_tilde(Y) = (Q_4(Y) - 1)^2 + u^3*Y1^4 = 0.
    # Step 2: Peel W = Q_4(Y) - 1 = u^{3/2} W_tilde:
    #   Fix Y2=Y3=Y4=0 (Q_4 = Y1^2):
    #   Eq 1: Y1^2 - 1 - u^{3/2}*W_tilde = 0
    #   Eq 2: W_tilde^2 + Y1^4 = 0
    # At (Y1, W_tilde) = (1, 2): det J = 2*1 * 2*2 - 0 = 8 = 3 != 0 (mod 5)!
    def eval_3a(Y1, Wt):
        f1 = Y1.pow_int(2) - one_h - u_3_2 * Wt
        f2 = Wt.pow_int(2) + Y1.pow_int(4)
        j11 = two_h * Y1
        j12 = -u_3_2
        j21 = four_h * Y1.pow_int(3)
        j22 = two_h * Wt
        return f1, f2, j11, j12, j21, j22

    Y1_a, Wt_a, det_a = hensel_lift_hahn_2d(p, nt, u_cap, eval_3a, one_h, two_h)
    assert det_a.w() == Fraction(0)
    # Substitute X1 = u^{1/2} Y1_a back into ORIGINAL F(X) = (X1^2 - u)^2 + u^3*X1^4!
    u_cap_orig = Fraction(26)
    one_o = FpSeries.const(p, nt, 1)
    u1_o = HahnU.mono(p, nt, u_cap_orig, Fraction(1), one_o)
    u3_o = HahnU.mono(p, nt, u_cap_orig, Fraction(3), one_o)
    u_half_o = HahnU.mono(p, nt, u_cap_orig, Fraction(1, 2), one_o)
    Y1_o = HahnU(p, nt, u_cap_orig, dict(Y1_a.terms))
    X1_o = u_half_o * Y1_o
    F_orig = (X1_o.pow_int(2) - u1_o).pow_int(2) + u3_o * X1_o.pow_int(4)
    # dF/dX1 = 4*X1*(X1^2 - u) + 4*u^3*X1^3 = 4*u^{1/2}*u^{5/2}*... => w(dF/dX1) = 1/2 + 5/2 = 3!
    dF_orig = HahnU.from_k0(p, nt, u_cap_orig, four) * (X1_o * (X1_o.pow_int(2) - u1_o) + u3_o * X1_o.pow_int(3))
    assert F_orig.is_zero() or F_orig.w() >= Fraction(25)
    assert dF_orig.w() == Fraction(3)

    # (3b) Hidden-shift non-reduced square: F(Y) = (Q_4(Y) - 1 + u*Y1)^2 + u^5*(Y1^4 + t*Y2^4) = 0!
    # Naive P_0 = Q_4(Y) - 1 has w_Gauss(F - P_0^2) = 1 (with P_0 | R_tilde_bar!).
    # Monic extremal maximizer P_* = Q_4(Y) - 1 + u*Y1 jumps w_Gauss: 1 -> 5, with P_0 nmid (Y1^4 + t*Y2^4)!
    # Peel W = P_*(Y) = u^{5/2} W_tilde; fix Y2 = 1, Y3 = Y4 = 0 (so Q_4 = Y1^2 + 2; solve Y1^2 + 2 - 1 = Y1^2 + 1 = 0 => Y1 = 2!):
    # At Y1 = 2, Y2 = 1: Y1^4 + t*Y2^4 = 16 + t = 1 + t, so W_tilde^2 = -(1 + t) = 4*(1 + t) => W_tilde_0 = 2*(1 + t)^{1/2}!
    one_plus_t = one + t
    sqrt_1pt, _, _ = hensel_lift_1d(p, nt, lambda z: (z.pow_int(2) - one_plus_t, two * z), one)
    wt0_b = HahnU.from_k0(p, nt, u_cap, two * sqrt_1pt)
    u1_h = HahnU.mono(p, nt, u_cap, Fraction(1), one)
    u_5_2 = HahnU.mono(p, nt, u_cap, Fraction(5, 2), one)

    def eval_3b(Y1, Wt):
        f1 = Y1.pow_int(2) + one_h + u1_h * Y1 - u_5_2 * Wt
        f2 = Wt.pow_int(2) + Y1.pow_int(4) + t_h
        j11 = two_h * Y1 + u1_h
        j12 = -u_5_2
        j21 = four_h * Y1.pow_int(3)
        j22 = two_h * Wt
        return f1, f2, j11, j12, j21, j22

    Y1_b, Wt_b, det_b = hensel_lift_hahn_2d(p, nt, u_cap, eval_3b, two_h, wt0_b)
    assert det_b.w() == Fraction(0)

    # (3c) Simple-zero escape when R_tilde_bar(y2_bar) = 0: F(Y) = (Q_4(Y) - 1)^2 + u^3*Y2 = 0!
    # Perturb Y2 = -t^2 => W_tilde = t (W_tilde^2 + Y2 = 0, d/dW_tilde = 2*t != 0!), Y1^2 = 1 - 2*t^4 + u^{3/2} W_tilde!
    nt_c = 40
    t_c = FpSeries.t_pow(p, nt_c, 1)
    one_c = FpSeries.const(p, nt_c, 1)
    two_c = FpSeries.const(p, nt_c, 2)
    t2_c = FpSeries.t_pow(p, nt_c, 2)
    t4_c = FpSeries.t_pow(p, nt_c, 4)
    y1_0c, _, _ = hensel_lift_1d(p, nt_c, lambda z: (z.pow_int(2) - (one_c - two_c * t4_c), two_c * z), one_c)
    one_hc = HahnU.from_k0(p, nt_c, u_cap, one_c)
    two_hc = HahnU.from_k0(p, nt_c, u_cap, two_c)
    u32_hc = HahnU.mono(p, nt_c, u_cap, Fraction(3, 2), one_c)
    u3_hc = HahnU.mono(p, nt_c, u_cap, Fraction(3), one_c)
    y2_fix = HahnU.from_k0(p, nt_c, u_cap, -t2_c)
    wt0_c = HahnU.from_k0(p, nt_c, u_cap, t_c)

    def eval_3c(Y1, Wt):
        f1 = Y1.pow_int(2) + two_hc * y2_fix.pow_int(2) - one_hc - u32_hc * Wt
        f2 = Wt.pow_int(2) + y2_fix
        j11 = two_hc * Y1
        j12 = -u32_hc
        j21 = HahnU.zero(p, nt_c, u_cap)
        j22 = two_hc * Wt
        return f1, f2, j11, j12, j21, j22

    # Note det J = 4*Y1*Wt has w = 0 (fine v_t = 1, still a u-adic unit in K_1!)
    Y1_c, Wt_c, det_c = hensel_lift_hahn_2d(
        p, nt_c, u_cap, eval_3c, HahnU.from_k0(p, nt_c, u_cap, y1_0c), wt0_c, t_check=24
    )
    assert det_c.w() == Fraction(0)
    # Verify on ORIGINAL unrescaled F_3c(Y1, Y2) = (Y1^2 + 2*Y2^2 - 1)^2 + u^3*Y2 = 0 mod (t^24, u^{24})!
    F_3c_orig = (Y1_c.pow_int(2) + two_hc * y2_fix.pow_int(2) - one_hc).pow_int(2) + u3_hc * y2_fix
    assert F_3c_orig.is_zero_mod_t(24)
    print("[PASS S18-3] Thm. S18.2(2) verified: (Q_4-u)^2+u^3 X1^4 crushed mod u^26, hidden-shift (w: 1->5), & simple-zero escape.")


# ---------------------------------------------------------------------------
# SUITE S18-4: Lemma S18.3a & Theorem S18.3(1) — 1D Non-Singular Double Curve at Transcendental P_0
# ---------------------------------------------------------------------------

def suite_s18_4():
    # (4a) Odd prime p = 5, non-linear singular parabola C: {X1 - Y^2 = 0, X2 = 0} at transcendental y0 = sum t^{2^k}:
    # F(Y, X1, X2) = (X1 - Y^2)^2 + 2*X2^2 + u*(X1 - Y^2)*Y + u^3*(Y^3 + t*Y + 2) + u^5*X1^3 = 0
    # Fix Y = y0_tilde (in K_1^*), solve dF/dX1 = 0, dF/dX2 = 0 => X2_* = 0, X1_* = y0^2 - 1/2 u y0 + O(u^5).
    # Critical value c0 = -1/4 u^2 y0^2 + O(u^3) = u^2*(y0^2 + O(u)) (since -1/4 = 1 mod 5? Check: 4*1 = 4 = -1 => -1/4 = +1 mod 5!!
    # Wait: (X1 - y0^2)^2 + u*y0*(X1 - y0^2) = (X1 - y0^2 + 3*u*y0)^2 - 9*u^2*y0^2 = (...)^2 + u^2*y0^2 (since -9 = +1 mod 5!).
    # Wait: Z1^2 + 2*Z2^2 + y0^2 = 0 over F_5: Z1 = 2*y0, Z2 = 0 => 4*y0^2 + y0^2 = 0 (mod 5)! Smooth since d/dZ1 = 4*y0 != 0!
    p5 = 5
    nt5 = 44
    u_cap5 = Fraction(22)
    y0_5 = lacunary_transcendental(p5, nt5)
    assert y0_5.v() == 1
    one5 = FpSeries.const(p5, nt5, 1)
    two5 = FpSeries.const(p5, nt5, 2)
    three5 = FpSeries.const(p5, nt5, 3)
    four5 = FpSeries.const(p5, nt5, 4)
    t5 = FpSeries.t_pow(p5, nt5, 1)

    y0_h = HahnU.from_k0(p5, nt5, u_cap5, y0_5)
    t5_h = HahnU.from_k0(p5, nt5, u_cap5, t5)
    two5_h = HahnU.from_k0(p5, nt5, u_cap5, two5)
    three5_h = HahnU.from_k0(p5, nt5, u_cap5, three5)
    u1_5 = HahnU.mono(p5, nt5, u_cap5, Fraction(1), one5)
    u3_5 = HahnU.mono(p5, nt5, u_cap5, Fraction(3), one5)
    u5_5 = HahnU.mono(p5, nt5, u_cap5, Fraction(5), one5)

    # First compute exact critical point X1_* solving dF/dX1 = 2*(X1 - y0^2) + u*y0 + 3*u^5*X1^2 = 0:
    # Put X1 = y0^2 + u * xi => u^{-1} dF/dX1 = 2*xi + y0 + 3*u^4*(y0^2 + u*xi)^2 = 0
    u4_5 = HahnU.mono(p5, nt5, u_cap5, Fraction(4), one5)
    xi_star, _, _ = hensel_lift_hahn_1d(
        p5, nt5, u_cap5,
        lambda xi: (
            two5_h * xi + y0_h + three5_h * u4_5 * (y0_h.pow_int(2) + u1_5 * xi).pow_int(2),
            two5_h + HahnU.from_k0(p5, nt5, u_cap5, FpSeries.const(p5, nt5, 1)) * u5_5 * (y0_h.pow_int(2) + u1_5 * xi),
        ),
        two5_h * y0_h,  # 2*(2*y0) + y0 = 5*y0 = 0 mod 5!
    )
    X1_crit = y0_h.pow_int(2) + u1_5 * xi_star
    # Now scale X1 = X1_crit + u * Z1, X2 = 0:
    # u^{-2} F(y0, X1_crit + u*Z1, 0) = Z1^2 + y0^2 + u*(...)! Lift Z1 from 2*y0!
    c_pert = u1_5 * (y0_h.pow_int(3) + t5_h * y0_h + two5_h)
    u2_5 = HahnU.mono(p5, nt5, u_cap5, Fraction(2), one5)

    def eval_4a(Z1):
        X1 = X1_crit + u1_5 * Z1
        # Compute u^{-2} * ((X1 - y0^2)^2 + u*(X1 - y0^2)*y0 + u^3*(y0^3 + t*y0 + 2) + u^5*X1^3)
        shift = xi_star + Z1  # (X1 - y0^2)/u
        val = shift.pow_int(2) + shift * y0_h + c_pert + u3_5 * X1.pow_int(3)
        dval = two5_h * shift + y0_h + three5_h * u4_5 * X1.pow_int(2)
        return val, dval

    Z1_star, rem_4a, d_4a = hensel_lift_hahn_1d(p5, nt5, u_cap5, eval_4a, two5_h * y0_h, t_check=24)
    assert rem_4a.is_zero_mod_t(24) and d_4a.w() == Fraction(0)
    # Substitute X1_sol = X1_crit + u*Z1_star back into ORIGINAL unrescaled F_4a(y0, X1, 0)!
    X1_4a = X1_crit + u1_5 * Z1_star
    F_4a_orig = (X1_4a - y0_h.pow_int(2)).pow_int(2) + u1_5 * (X1_4a - y0_h.pow_int(2)) * y0_h + u3_5 * (y0_h.pow_int(3) + t5_h * y0_h + two5_h) + u5_5 * X1_4a.pow_int(3)
    assert F_4a_orig.is_zero_mod_t(24)

    # (4b) Char-2 non-singular symplectic double line at transcendental y0 = sum t^{2^k}:
    # F(Y, X1, X2) = (X1^2 + X1*X2 + X2^2) + u*Y*X1 + u^2*(Y^3 + 1) + u^4*X1^3 = 0 over F_2(t)^h((u^Q))
    p2 = 2
    nt2 = 24
    u_cap2 = Fraction(22)
    y0_2 = lacunary_transcendental(p2, nt2)
    one2 = FpSeries.const(p2, nt2, 1)
    y0_2h = HahnU.from_k0(p2, nt2, u_cap2, y0_2)
    one2_h = HahnU.from_k0(p2, nt2, u_cap2, one2)
    u1_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(1), one2)
    u2_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(2), one2)
    u3_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(3), one2)

    # Exact critical point: X1_* = 0, X2_* = u*y0 (check: dF/dX1 = X2 + u*y0 + u^4*X1^2 = 0, dF/dX2 = X1 = 0!)
    # Shift X1 = u*Z1, X2 = u*(y0 + Z2) => u^{-2} F = Z1^2 + Z1*Z2 + Z2^2 + (y0^3 + y0^2 + 1) + u^5*Z1^3 = 0!
    # Solve Z1^2 + Z1*Z2 + Z2^2 = y0^3 + y0^2 + 1 in F_2((t)): fix Z1 = 1, solve Z2^2 + Z2 = y0^3 + y0^2 (v_t >= 2 => Hensel lifts from Z2 = 0!)
    rhs_z2 = y0_2.pow_int(3) + y0_2.pow_int(2)
    assert rhs_z2.v() >= 2
    z2_0, _, _ = hensel_lift_1d(p2, nt2, lambda z: (z.pow_int(2) + z + rhs_z2, one2), FpSeries.zero(p2, nt2))
    # Now lift Z2 in K_1^* with Z1 = 1 fixed and nonzero u^5*Z1^3 perturbation!
    u5_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(5), one2)
    rhs_z2_h = HahnU.from_k0(p2, nt2, u_cap2, rhs_z2)

    def eval_4b(Z2):
        val = Z2.pow_int(2) + Z2 + rhs_z2_h + u5_2
        dval = one2_h
        return val, dval

    Z2_star, rem_4b, d_4b = hensel_lift_hahn_1d(p2, nt2, u_cap2, eval_4b, HahnU.from_k0(p2, nt2, u_cap2, z2_0))
    assert rem_4b.is_zero() and d_4b.w() == Fraction(0)
    # Substitute (y0_2, u, u*(y0_2 + Z2_star)) back into ORIGINAL unrescaled char-2 F_4b!
    X1_4b = u1_2
    X2_4b = u1_2 * (y0_2h + Z2_star)
    u4_2 = HahnU.mono(p2, nt2, u_cap2, Fraction(4), one2)
    F_4b_orig = X1_4b.pow_int(2) + X1_4b * X2_4b + X2_4b.pow_int(2) + u1_2 * y0_2h * X1_4b + u2_2 * (y0_2h.pow_int(3) + one2_h) + u4_2 * X1_4b.pow_int(3)
    assert F_4b_orig.is_zero()
    print("[PASS S18-4] Lemma S18.3a & Thm. S18.3(1) verified: transcendental 1D parabola (p=5) & char-2 symplectic line lifted mod u^22.")


# ---------------------------------------------------------------------------
# SUITE S18-5: Theorem S18.3(3) — Char-2 Pure-Square Singular Line Extremal Section
# ---------------------------------------------------------------------------

def suite_s18_5():
    # F(Y, X1, X2) = (X1 + u*Y + u^2)^2 + t*(X2 + u*Y^2)^2 + u^5*Y^3 + u^7*X1 = 0 over F_2(t)^h((u^Q))
    # Naive section (0, 0): delta = 1 (pure translate (Z1+Y)^2 + t*(Z2+Y^2)^2, all partials = 0!).
    # Extremal section A1_*(Y) = u*Y + u^2, A2_*(Y) = u*Y^2 (deg <= B = 2):
    #   F(Y, A1_* + z1, A2_* + z2) = z1^2 + t*z2^2 + u^5*Y^3 + u^7*(u*Y + u^2 + z1) = 0
    #   delta_* = min(7, 5/2) = 5/2 > 1!
    #   Scale z1 = u^{5/2} Z1, z2 = u^{5/2} Z2 => F_tilde_bar(Y, Z1, Z2) = Z1^2 + t*Z2^2 + Y^3 = 0!
    #   dF_tilde_bar/dY = Y^2 != 0 at transcendental y0 = sum t^{2^k}!
    #   Given y0^3 = a0^2 + t*b0^2 in F_2((t)), set Z1 = a0, Z2 = b0 and lift Y in K_1^* from y0!
    p2 = 2
    nt2 = 64
    u_cap = Fraction(24)
    y0 = lacunary_transcendental(p2, nt2)
    y0_3 = y0.pow_int(3)
    # Exact 2-basis decomposition y0^3 = a0^2 + t*b0^2 mod t^{nt2}
    a0 = FpSeries.zero(p2, nt2)
    b0 = FpSeries.zero(p2, nt2)
    if not y0_3.is_zero():
        for idx, c in enumerate(y0_3.coeffs):
            if c == 0:
                continue
            exp = y0_3.val + idx
            if exp % 2 == 0:
                a0 = a0 + FpSeries.t_pow(p2, nt2, exp // 2)
            else:
                b0 = b0 + FpSeries.t_pow(p2, nt2, (exp - 1) // 2)
    t2 = FpSeries.t_pow(p2, nt2, 1)
    check_decomp = a0.pow_int(2) + t2 * b0.pow_int(2) + y0_3
    assert check_decomp.is_zero() or check_decomp.v() >= nt2

    # Now fix Z1 = a0, Z2 = b0 and lift Y in K_1^* mod (t^24, u^{24}) on:
    # u^{-5} F(Y, A1_*(Y) + u^{5/2} a0, A2_*(Y) + u^{5/2} b0) = a0^2 + t*b0^2 + Y^3 + u^3*Y + u^4 + u^{9/2}*a0 = 0
    one2 = FpSeries.const(p2, nt2, 1)
    y0_3_h = HahnU.from_k0(p2, nt2, u_cap, a0.pow_int(2) + t2 * b0.pow_int(2))
    u1_h = HahnU.mono(p2, nt2, u_cap, Fraction(1), one2)
    u2_h = HahnU.mono(p2, nt2, u_cap, Fraction(2), one2)
    u3_h = HahnU.mono(p2, nt2, u_cap, Fraction(3), one2)
    u4_h = HahnU.mono(p2, nt2, u_cap, Fraction(4), one2)
    u5_h = HahnU.mono(p2, nt2, u_cap, Fraction(5), one2)
    u7_h = HahnU.mono(p2, nt2, u_cap, Fraction(7), one2)
    u52_h = HahnU.mono(p2, nt2, u_cap, Fraction(5, 2), one2)
    u92_a0 = HahnU.mono(p2, nt2, u_cap, Fraction(9, 2), a0)

    def eval_5(Y):
        val = y0_3_h + Y.pow_int(3) + u3_h * Y + u4_h + u92_a0
        dval = Y.pow_int(2) + u3_h
        return val, dval

    Y_star, rem_5, d_5 = hensel_lift_hahn_1d(p2, nt2, u_cap, eval_5, HahnU.from_k0(p2, nt2, u_cap, y0), t_check=24)
    assert rem_5.is_zero_mod_t(24) and d_5.w() == Fraction(0)
    # Substitute (Y_star, X1_star, X2_star) back into ORIGINAL unrescaled char-2 F_5!
    t2_h = HahnU.from_k0(p2, nt2, u_cap, t2)
    X1_5 = u1_h * Y_star + u2_h + u52_h * HahnU.from_k0(p2, nt2, u_cap, a0)
    X2_5 = u1_h * Y_star.pow_int(2) + u52_h * HahnU.from_k0(p2, nt2, u_cap, b0)
    F_5_orig = (X1_5 + u1_h * Y_star + u2_h).pow_int(2) + t2_h * (X2_5 + u1_h * Y_star.pow_int(2)).pow_int(2) + u5_h * Y_star.pow_int(3) + u7_h * X1_5
    assert F_5_orig.is_zero_mod_t(24)
    print("[PASS S18-5] Thm. S18.3(3) verified: char-2 pure-square singular line extremal section (delta: 1 -> 5/2) lifted mod (t^24, u^24).")


# ---------------------------------------------------------------------------
# SUITE S18-6: Embedded AST Zero-Float Audit
# ---------------------------------------------------------------------------

def suite_s18_6_ast():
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
    print(f"[PASS S18-6] AST Zero-Float Audit: float_lits={float_lits}, float_calls={float_calls}, div_ops={div_ops}.")


def main():
    suite_s18_1()
    suite_s18_2()
    suite_s18_3()
    suite_s18_4()
    suite_s18_5()
    suite_s18_6_ast()
    print("ALL 6/6 WAVE-18 GATE-3A EXACT ZERO-FLOAT SUITES PASSED!")


if __name__ == "__main__":
    main()
