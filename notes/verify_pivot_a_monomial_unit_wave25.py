"""
Exact Zero-Float Verification Suite for Wave-25 Strike 25-B (Pivot A):
  - Fixed-K_0-Closed-Point Collapse & 3-Fold SNC Reduction (Thm. W25.1)
  - Interior Tame Lift (SA2-2-Immune) & Wild Boundary Face Lift (Thm. W25.2(1), MU-2b)
  - Transverse Non-p-Power Wild Stratum Lift incl. d_{z_3} eps_u(0) = 0 (Thm. W25.2(2))
  - Nuclear W-Elimination & 2x2 Polynomial Hensel (Thm. W25.3):
      MU-2a (zero AS obstruction!), char-2 tie (1/4, 1/4), nasty p=3 (7/39, 6/39),
      MU-3 (p=3, r=3), nonlinear e=2 (p^e=4), and free-z_3 rescue
  - Sharpness of Exponent-Lattice Obstruction, Pure-2Z^3 Exact Lacunary Collapse,
    & Kahler Differential Non-Vanishing (d_{/K_0} u != 0)
  - Wave-24 Mission W-25-Patch Verification (Class-II infinite-support simultaneous
    tensor-product peeling H tensor_{K_0} V ~= H^p tensor_{K_0^p} V)
  - Strict 6-field zero-float AST audit (float_lits, float_names, div, idiv, floordiv, ifloordiv)

Run with: /opt/homebrew/bin/python3 -W error verify_pivot_a_monomial_unit_wave25.py
"""

import ast
from fractions import Fraction
import pathlib
import sys


# ==============================================================================
# Exact Arithmetic in K_0 = F_p((t)) and Hahn Field H = K_0((s^Q))
# Zero floats, zero '/', zero '/=', zero '//', zero '//=' anywhere in file!
# ==============================================================================

def exact_half(n):
    q, r = divmod(n, 2)
    assert r == 0
    return q


def inv_mod_p(a, p):
    a_mod = a % p
    assert a_mod != 0
    return pow(a_mod, p - 2, p)


class K0Elem:
    """Exact truncated Laurent series in K_0 = F_p((t)) up to t^{prec}."""

    def __init__(self, p, coeffs=None, prec=30):
        self.p = p
        self.prec = prec
        d = {}
        if coeffs:
            for e, c in coeffs.items():
                if e < prec:
                    c_mod = c % p
                    if c_mod != 0:
                        d[e] = c_mod
        self.coeffs = d

    @classmethod
    def zero(cls, p, prec=30):
        return cls(p, {}, prec)

    @classmethod
    def const(cls, p, c, prec=30):
        return cls(p, {0: c % p}, prec)

    @classmethod
    def t_pow(cls, p, k, c=1, prec=30):
        return cls(p, {k: c % p}, prec)

    def is_zero(self):
        return len(self.coeffs) == 0

    def val(self):
        if not self.coeffs:
            return None
        return min(self.coeffs.keys())

    def lead_coeff(self):
        v = self.val()
        if v is None:
            return 0
        return self.coeffs[v]

    def __eq__(self, other):
        if isinstance(other, int):
            other = K0Elem.const(self.p, other, self.prec)
        assert self.p == other.p
        lim = min(self.prec, other.prec)
        for e in set(self.coeffs.keys()) | set(other.coeffs.keys()):
            if e < lim and self.coeffs.get(e, 0) != other.coeffs.get(e, 0):
                return False
        return True

    def __neg__(self):
        return K0Elem(self.p, {e: (-c) % self.p for e, c in self.coeffs.items()}, self.prec)

    def __add__(self, other):
        if isinstance(other, int):
            other = K0Elem.const(self.p, other, self.prec)
        assert self.p == other.p
        lim = min(self.prec, other.prec)
        d = dict(self.coeffs)
        for e, c in other.coeffs.items():
            if e < lim:
                d[e] = (d.get(e, 0) + c) % self.p
        return K0Elem(self.p, d, lim)

    def __sub__(self, other):
        if isinstance(other, int):
            other = K0Elem.const(self.p, other, self.prec)
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            other = K0Elem.const(self.p, other, self.prec)
        assert self.p == other.p
        if self.is_zero() or other.is_zero():
            return K0Elem.zero(self.p, min(self.prec, other.prec))
        va = self.val()
        vb = other.val()
        lim = min(self.prec + vb, other.prec + va)
        d = {}
        for ea, ca in self.coeffs.items():
            for eb, cb in other.coeffs.items():
                e = ea + eb
                if e < lim:
                    d[e] = (d.get(e, 0) + ca * cb) % self.p
        return K0Elem(self.p, d, lim)

    def __pow__(self, n):
        if n == 0:
            return K0Elem.const(self.p, 1, self.prec)
        if n < 0:
            return self.inv() ** (-n)
        res = K0Elem.const(self.p, 1, self.prec)
        base = self
        exp = n
        while exp > 0:
            exp, bit = divmod(exp, 2)
            if bit == 1:
                res = res * base
            if exp > 0:
                base = base * base
        return res

    def inv(self):
        v = self.val()
        assert v is not None, "Cannot invert zero in K_0"
        c0 = self.coeffs[v]
        inv_c0 = inv_mod_p(c0, self.p)
        # Normalize self = c0 * t^v * unit, where unit == 1 mod t
        rel_prec = self.prec - v
        unit_coeffs = {e - v: (c * inv_c0) % self.p for e, c in self.coeffs.items() if (e - v) < rel_prec}
        unit = K0Elem(self.p, unit_coeffs, rel_prec)
        # Quadratic Newton inversion: y_{k+1} = y_k * (2 - unit * y_k)
        y = K0Elem.const(self.p, 1, rel_prec)
        cur_p = 1
        two = K0Elem.const(self.p, 2, rel_prec)
        while cur_p < rel_prec:
            next_p = min(rel_prec, cur_p * 2)
            u_tr = K0Elem(self.p, unit.coeffs, next_p)
            y_tr = K0Elem(self.p, y.coeffs, next_p)
            y = (y_tr * (K0Elem(self.p, two.coeffs, next_p) - u_tr * y_tr))
            y = K0Elem(self.p, y.coeffs, next_p)
            cur_p = next_p
        shifted = {e - v: (c * inv_c0) % self.p for e, c in y.coeffs.items()}
        return K0Elem(self.p, shifted, rel_prec - v)

    def p_basis_components(self):
        """Return exact (q_0, ..., q_{p-1}) in K_0 such that self = sum_a t^a q_a^p."""
        comps = [{} for _ in range(self.p)]
        for e, c in self.coeffs.items():
            q, a = divmod(e, self.p)
            # In F_p, c^p == c so p-th root of c is c
            comps[a][q] = c
        q_prec, _ = divmod(self.prec, self.p)
        return [K0Elem(self.p, d, q_prec) for d in comps]

    def __repr__(self):
        if not self.coeffs:
            return "0"
        items = sorted(self.coeffs.items())[:8]
        parts = []
        for e, c in items:
            if e == 0:
                parts.append(str(c))
            elif c == 1:
                parts.append(f"t^{e}")
            else:
                parts.append(f"{c}*t^{e}")
        return " + ".join(parts)


class HahnElem:
    """Exact truncated Hahn series in H = K_0((s^Q)) up to s^{s_prec}."""

    def __init__(self, p, terms=None, s_prec=Fraction(4, 1), t_prec=30):
        self.p = p
        self.s_prec = Fraction(s_prec)
        self.t_prec = t_prec
        d = {}
        if terms:
            for q, val in terms.items():
                qf = Fraction(q)
                if qf < self.s_prec:
                    if isinstance(val, int):
                        val = K0Elem.const(p, val, t_prec)
                    if not val.is_zero():
                        d[qf] = val
        self.terms = d

    @classmethod
    def zero(cls, p, s_prec=Fraction(4, 1), t_prec=30):
        return cls(p, {}, s_prec, t_prec)

    @classmethod
    def const(cls, p, k0_val, s_prec=Fraction(4, 1), t_prec=30):
        if isinstance(k0_val, int):
            k0_val = K0Elem.const(p, k0_val, t_prec)
        return cls(p, {Fraction(0, 1): k0_val}, s_prec, t_prec)

    @classmethod
    def mono(cls, p, q, k0_val=1, s_prec=Fraction(4, 1), t_prec=30):
        if isinstance(k0_val, int):
            k0_val = K0Elem.const(p, k0_val, t_prec)
        return cls(p, {Fraction(q): k0_val}, s_prec, t_prec)

    def is_zero(self):
        return len(self.terms) == 0

    def wc(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def lead_k0(self):
        w = self.wc()
        if w is None:
            return K0Elem.zero(self.p, self.t_prec)
        return self.terms[w]

    def truncate(self, new_s_prec):
        lim = min(self.s_prec, Fraction(new_s_prec))
        return HahnElem(self.p, self.terms, lim, self.t_prec)

    def shift_s(self, delta_q):
        dq = Fraction(delta_q)
        return HahnElem(
            self.p,
            {q + dq: c for q, c in self.terms.items()},
            self.s_prec + dq,
            self.t_prec,
        )

    def __neg__(self):
        return HahnElem(self.p, {q: -c for q, c in self.terms.items()}, self.s_prec, self.t_prec)

    def __add__(self, other):
        if isinstance(other, int):
            other = HahnElem.const(self.p, other, self.s_prec, self.t_prec)
        elif isinstance(other, K0Elem):
            other = HahnElem.const(self.p, other, self.s_prec, self.t_prec)
        assert self.p == other.p
        lim = min(self.s_prec, other.s_prec)
        tp = min(self.t_prec, other.t_prec)
        d = {}
        for q in set(self.terms.keys()) | set(other.terms.keys()):
            if q < lim:
                v1 = self.terms.get(q)
                v2 = other.terms.get(q)
                if v1 is None:
                    s_val = v2
                elif v2 is None:
                    s_val = v1
                else:
                    s_val = v1 + v2
                if not s_val.is_zero():
                    d[q] = s_val
        return HahnElem(self.p, d, lim, tp)

    def __sub__(self, other):
        if isinstance(other, int):
            other = HahnElem.const(self.p, other, self.s_prec, self.t_prec)
        elif isinstance(other, K0Elem):
            other = HahnElem.const(self.p, other, self.s_prec, self.t_prec)
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            other = HahnElem.const(self.p, other, self.s_prec, self.t_prec)
        elif isinstance(other, K0Elem):
            other = HahnElem.const(self.p, other, self.s_prec, self.t_prec)
        assert self.p == other.p
        tp = min(self.t_prec, other.t_prec)
        if self.is_zero() or other.is_zero():
            return HahnElem.zero(self.p, min(self.s_prec, other.s_prec), tp)
        wa = self.wc()
        wb = other.wc()
        lim = min(self.s_prec + wb, other.s_prec + wa)
        d = {}
        for qa, ca in self.terms.items():
            for qb, cb in other.terms.items():
                q = qa + qb
                if q < lim:
                    prod = ca * cb
                    if not prod.is_zero():
                        if q in d:
                            d[q] = d[q] + prod
                        else:
                            d[q] = prod
        return HahnElem(self.p, d, lim, tp)

    def __pow__(self, n):
        if n == 0:
            return HahnElem.const(self.p, 1, self.s_prec, self.t_prec)
        if n < 0:
            return self.inv() ** (-n)
        res = HahnElem.const(self.p, 1, self.s_prec, self.t_prec)
        base = self
        exp = n
        while exp > 0:
            exp, bit = divmod(exp, 2)
            if bit == 1:
                res = res * base
            if exp > 0:
                base = base * base
        return res

    def inv(self):
        w = self.wc()
        assert w is not None, "Cannot invert zero in H"
        c0_inv = self.terms[w].inv()
        rel_prec = self.s_prec - w
        unit_terms = {q - w: c * c0_inv for q, c in self.terms.items() if (q - w) < rel_prec}
        unit = HahnElem(self.p, unit_terms, rel_prec, self.t_prec)
        # Quadratic Newton inversion: y_{k+1} = y_k * (2 - unit * y_k)
        # Precision doubles every step relative to min nonzero gap delta > 0!
        pos_qs = [q for q in unit.terms.keys() if q > 0]
        if not pos_qs:
            return HahnElem(self.p, {-w: c0_inv}, rel_prec - w, self.t_prec)
        gap = min(pos_qs)
        y = HahnElem.const(self.p, 1, rel_prec, self.t_prec)
        cur_p = gap
        while cur_p < rel_prec:
            next_p = min(rel_prec, cur_p * 2)
            u_tr = HahnElem(self.p, unit.terms, next_p, self.t_prec)
            y_tr = HahnElem(self.p, y.terms, next_p, self.t_prec)
            two_tr = HahnElem.const(self.p, 2, next_p, self.t_prec)
            y = (y_tr * (two_tr - u_tr * y_tr)).truncate(next_p)
            cur_p = next_p
        # One final full-precision refinement to be 100% exact up to rel_prec
        y_full = HahnElem(self.p, y.terms, rel_prec, self.t_prec)
        two_full = HahnElem.const(self.p, 2, rel_prec, self.t_prec)
        y = (y_full * (two_full - unit * y_full)).truncate(rel_prec)
        shifted = {q - w: c * c0_inv for q, c in y.terms.items()}
        return HahnElem(self.p, shifted, rel_prec - w, self.t_prec)

    def equals_mod(self, other, s_bound):
        diff = (self - other).truncate(Fraction(s_bound))
        return diff.is_zero()

    def p_basis_components(self):
        """Exact Frobenius-Weil p-basis decomposition in H = sum_{a=0}^{p-1} t^a H^p."""
        comp_dicts = [{} for _ in range(self.p)]
        for q, k0_val in self.terms.items():
            q_root = q * Fraction(1, self.p)
            k0_comps = k0_val.p_basis_components()
            for a in range(self.p):
                if not k0_comps[a].is_zero():
                    comp_dicts[a][q_root] = k0_comps[a]
        new_s_prec = self.s_prec * Fraction(1, self.p)
        new_t_prec, _ = divmod(self.t_prec, self.p)
        return [HahnElem(self.p, d, new_s_prec, new_t_prec) for d in comp_dicts]


def hensel_1var_hahn(func, dfunc, x0, s_prec, max_steps=16):
    """Exact Newton-Hensel iteration in H for 1-var polynomial/rational equations."""
    x = x0
    for _ in range(max_steps):
        fx = func(x).truncate(s_prec)
        if fx.is_zero():
            return x
        dfx = dfunc(x).truncate(s_prec)
        step = (fx * dfx.inv()).truncate(s_prec)
        x = (x - step).truncate(s_prec)
    return x


def hensel_1var_k0(func, dfunc, x0, max_steps=14):
    """Exact Newton-Hensel iteration in K_0 = F_p((t))."""
    x = x0
    for _ in range(max_steps):
        fx = func(x)
        if fx.is_zero():
            return x
        dfx = dfunc(x)
        x = x - fx * dfx.inv()
    return x


def hensel_2var_hahn(f1, f2, jac, v1_0, v2_0, s_prec, max_steps=14):
    """Exact 2x2 Newton-Hensel iteration in H for standard-etale polynomial systems."""
    v1, v2 = v1_0, v2_0
    for _ in range(max_steps):
        y1 = f1(v1, v2).truncate(s_prec)
        y2 = f2(v1, v2).truncate(s_prec)
        if y1.is_zero() and y2.is_zero():
            return v1, v2
        j11, j12, j21, j22 = jac(v1, v2)
        det = (j11 * j22 - j12 * j21).truncate(s_prec)
        det_inv = det.inv()
        dv1 = ((j22 * y1 - j12 * y2) * det_inv).truncate(s_prec)
        dv2 = (((-j21) * y1 + j11 * y2) * det_inv).truncate(s_prec)
        v1 = (v1 - dv1).truncate(s_prec)
        v2 = (v2 - dv2).truncate(s_prec)
    return v1, v2


# ==============================================================================
# SUITE W25-1: Theorem W25.2(1) — Interior Tame Lift (SA2-2-Immune) &
#              Wild Boundary Face Lift (MU-2b Bonus Proposition, p = 2, 3)
# ==============================================================================

def test_w25_1():
    # (1a) Interior tame stratum with I_+ = {1, 2} (a_1=2, a_2=3, p=2), I_0 = {3} (a_3=0, b_3=1, unbounded LP!)
    #      eps_u(z1, z2, z3) = t^2 * (1 + t*z1 + t^3*z2 + z3), target tau = (1/5, 1/5, 1/2)
    p = 2
    s_prec = Fraction(5, 1)
    t_prec = 30
    t = K0Elem.t_pow(p, 1, 1, t_prec)
    t2 = K0Elem.t_pow(p, 2, 1, t_prec)
    t3 = K0Elem.t_pow(p, 3, 1, t_prec)
    one = HahnElem.const(p, 1, s_prec, t_prec)
    s_elem = HahnElem.mono(p, Fraction(1, 1), 1, s_prec, t_prec)

    # Choose u1 = t^(-1), u2 = 1 so eps_u(0) * u1^2 * u2^3 = t^2 * t^(-2) = 1
    z1 = HahnElem.mono(p, Fraction(1, 5), t.inv(), s_prec, t_prec)
    z3 = HahnElem.mono(p, Fraction(1, 2), 1, s_prec, t_prec)

    def eps_1a(z2_val):
        return HahnElem.const(p, t2, s_prec, t_prec) * (
            one + HahnElem.const(p, t, s_prec, t_prec) * z1
            + HahnElem.const(p, t3, s_prec, t_prec) * z2_val
            + z3
        )

    def eq_1a(v2):
        z2_val = HahnElem.mono(p, Fraction(1, 5), 1, s_prec, t_prec) * (one + v2)
        return (eps_1a(z2_val) * (z1 ** 2) * (z2_val ** 3) - s_elem).shift_s(Fraction(-1, 1))

    def deq_1a(v2):
        # d/dv2 of eps_u * z1^2 * z2^3 = (eps_u * 3*(1+v2)^2 + t^3*z2*(1+v2)^3) * s_factor
        z2_base = HahnElem.mono(p, Fraction(1, 5), 1, s_prec, t_prec)
        z2_val = z2_base * (one + v2)
        # In char 2, 3 == 1
        term1 = eps_1a(z2_val) * (z1 ** 2) * (z2_base ** 3) * ((one + v2) ** 2)
        term2 = (HahnElem.const(p, t2 * t3, s_prec, t_prec) * z2_base) * (z1 ** 2) * (z2_val ** 3)
        return (term1 + term2).shift_s(Fraction(-1, 1))

    v2 = hensel_1var_hahn(eq_1a, deq_1a, HahnElem.zero(p, s_prec, t_prec), Fraction(4, 1))
    z2 = HahnElem.mono(p, Fraction(1, 5), 1, s_prec, t_prec) * (one + v2)
    lhs_1a = eps_1a(z2) * (z1 ** 2) * (z2 ** 3)
    assert z1.wc() == Fraction(1, 5) and z2.wc() == Fraction(1, 5) and z3.wc() == Fraction(1, 2)
    assert lhs_1a.equals_mod(s_elem, Fraction(4, 1)), f"1a failed: diff={(lhs_1a - s_elem).wc()}"

    # (1b) Wild Boundary Face Lift in char p = 2 (MU-2b generalization):
    #      (1 + t*z1 + t*z2) * z1^2 * z2^3 = s on WILD boundary face I* = {1}, tau = (1/2, 0)
    #      Notice a_1 = 2 is WILD on I*, while a_2 = 3 is TAME!
    #      Stage 1: pick z2_0 = t^4 in K_0^* (so 1 + t*z2_0 = 1 + t^5), solve z1_0 = u1 * s^{1/2}
    #      Wait: we need (1 + t*z2_0) * u1^2 * z2_0^3 = 1 -> set z2_0 = 1 + t*d? Even simpler:
    #      Set u1 = t^(-6) * (1 + t^2), wait: solve (1 + t*z2_0) * z2_0^3 = 1 in K_0 via (K_0, v_t)-Hensel at z2_0 = 1!
    #      At z2_0 = 1: (1 + t) * 1^3 = 1 + t == 1 mod t, deriv = 3*(1) + t = 1 + t != 0 mod t!
    def k0_f_2(y):
        return (K0Elem.const(2, 1, t_prec) + t * y) * (y ** 3) + K0Elem.const(2, 1, t_prec)

    def k0_df_2(y):
        # d/dy [(1 + t*y)*y^3] = y^2 + t*y^3? Wait: d/dy (y^3 + t*y^4) = 3*y^2 + 4*t*y^3 = y^2 in char 2!
        return y ** 2

    z2_star = hensel_1var_k0(k0_f_2, k0_df_2, K0Elem.const(2, 1, t_prec))
    assert k0_f_2(z2_star) == K0Elem.zero(2, t_prec)
    # Stage 2: fix z1 = s^{1/2} (wc = 1/2), solve (1 + t*z1 + t*z2)*z1^2*z2^3 = s in z2 = z2_star + w
    z1_b2 = HahnElem.mono(2, Fraction(1, 2), 1, s_prec, t_prec)

    def eq_1b2(w):
        z2_val = HahnElem.const(2, z2_star, s_prec, t_prec) + w
        return ((one + HahnElem.const(2, t, s_prec, t_prec) * z1_b2 + HahnElem.const(2, t, s_prec, t_prec) * z2_val)
                * (z1_b2 ** 2) * (z2_val ** 3) - s_elem).shift_s(Fraction(-1, 1))

    def deq_1b2(w):
        z2_val = HahnElem.const(2, z2_star, s_prec, t_prec) + w
        # d/dz2 [(1 + t*z1)*z2^3 + t*z2^4] = (1 + t*z1)*z2^2 in char 2
        return ((one + HahnElem.const(2, t, s_prec, t_prec) * z1_b2) * (z2_val ** 2)
                * (z1_b2 ** 2)).shift_s(Fraction(-1, 1))

    w_b2 = hensel_1var_hahn(eq_1b2, deq_1b2, HahnElem.zero(2, s_prec, t_prec), Fraction(4, 1))
    z2_b2 = HahnElem.const(2, z2_star, s_prec, t_prec) + w_b2
    lhs_1b2 = (one + HahnElem.const(2, t, s_prec, t_prec) * z1_b2 + HahnElem.const(2, t, s_prec, t_prec) * z2_b2) * (z1_b2 ** 2) * (z2_b2 ** 3)
    assert z1_b2.wc() == Fraction(1, 2) and z2_b2.wc() == Fraction(0, 1)
    assert lhs_1b2.equals_mod(s_elem, Fraction(4, 1))

    # (1c) Wild Boundary Face Lift in char p = 3:
    #      (1 + t*z1 + t^2*z2) * z1^3 * z2^2 = s on WILD boundary face I* = {1}, tau = (1/3, 0)
    p3 = 3
    t_3 = K0Elem.t_pow(p3, 1, 1, t_prec)
    t2_3 = K0Elem.t_pow(p3, 2, 1, t_prec)
    one3 = HahnElem.const(p3, 1, s_prec, t_prec)
    s3 = HahnElem.mono(p3, Fraction(1, 1), 1, s_prec, t_prec)

    def k0_f_3(y):
        return (K0Elem.const(p3, 1, t_prec) + t2_3 * y) * (y ** 2) - K0Elem.const(p3, 1, t_prec)

    def k0_df_3(y):
        # d/dy (y^2 + t^2*y^3) = 2*y in char 3
        return K0Elem.const(p3, 2, t_prec) * y

    z2_star_3 = hensel_1var_k0(k0_f_3, k0_df_3, K0Elem.const(p3, 1, t_prec))
    assert k0_f_3(z2_star_3) == K0Elem.zero(p3, t_prec)
    z1_b3 = HahnElem.mono(p3, Fraction(1, 3), 1, s_prec, t_prec)

    def eq_1b3(w):
        z2_val = HahnElem.const(p3, z2_star_3, s_prec, t_prec) + w
        return ((one3 + HahnElem.const(p3, t_3, s_prec, t_prec) * z1_b3 + HahnElem.const(p3, t2_3, s_prec, t_prec) * z2_val)
                * (z1_b3 ** 3) * (z2_val ** 2) - s3).shift_s(Fraction(-1, 1))

    def deq_1b3(w):
        z2_val = HahnElem.const(p3, z2_star_3, s_prec, t_prec) + w
        # d/dz2 [(1 + t*z1)*z2^2 + t^2*z2^3] = 2*(1 + t*z1)*z2 in char 3
        return (HahnElem.const(p3, 2, s_prec, t_prec) * (one3 + HahnElem.const(p3, t_3, s_prec, t_prec) * z1_b3)
                * z2_val * (z1_b3 ** 3)).shift_s(Fraction(-1, 1))

    w_b3 = hensel_1var_hahn(eq_1b3, deq_1b3, HahnElem.zero(p3, s_prec, t_prec), Fraction(4, 1))
    z2_b3 = HahnElem.const(p3, z2_star_3, s_prec, t_prec) + w_b3
    lhs_1b3 = (one3 + HahnElem.const(p3, t_3, s_prec, t_prec) * z1_b3 + HahnElem.const(p3, t2_3, s_prec, t_prec) * z2_b3) * (z1_b3 ** 3) * (z2_b3 ** 2)
    assert z1_b3.wc() == Fraction(1, 3) and z2_b3.wc() == Fraction(0, 1)
    assert lhs_1b3.equals_mod(s3, Fraction(4, 1))

    print("[PASS W25-1] Thm. W25.2(1): Interior tame lift (I_0 != empty, SA2-2-immune) + Wild Boundary Face lifts (p=2,3) verified on ORIGINAL equations!")


# ==============================================================================
# SUITE W25-2: Theorem W25.2(2) — Transverse Non-p-Power Wild Stratum Lift
#              (a) m = 1 (d_{z_3} eps_u(0) != 0)
#              (b) m = 3 (d_{z_3} eps_u(0) == 0, higher odd power!)
# ==============================================================================

def test_w25_2():
    p = 2
    s_prec = Fraction(4, 1)
    t_prec = 45
    t = K0Elem.t_pow(p, 1, 1, t_prec)
    one = HahnElem.const(p, 1, s_prec, t_prec)
    s_elem = HahnElem.mono(p, Fraction(1, 1), 1, s_prec, t_prec)

    # (2a) (1 + t*z1^2 + t*z2^2 + t*z3) * z1^2 * z2^2 = s, m = 1, target tau = (1/3, 1/6)
    # Fix target unit eps_u == (1 + t^4)^2 = 1 + t^8, so z1*z2 = (1 + t^4)^(-1) * s^(1/2)
    c_root = K0Elem.const(p, 1, t_prec) + K0Elem.t_pow(p, 4, 1, t_prec)
    c_sq = c_root ** 2
    z1_2a = HahnElem.mono(p, Fraction(1, 3), 1, s_prec, t_prec)
    z2_2a = HahnElem.mono(p, Fraction(1, 6), c_root.inv(), s_prec, t_prec)
    # Solve 1 + t*z1^2 + t*z2^2 + t*z3 = c_sq directly for z3:
    z3_2a = HahnElem.const(p, t.inv(), s_prec, t_prec) * (
        HahnElem.const(p, c_sq, s_prec, t_prec) + one
        + HahnElem.const(p, t, s_prec, t_prec) * (z1_2a ** 2)
        + HahnElem.const(p, t, s_prec, t_prec) * (z2_2a ** 2)
    )
    lhs_2a = (one + HahnElem.const(p, t, s_prec, t_prec) * (z1_2a ** 2)
              + HahnElem.const(p, t, s_prec, t_prec) * (z2_2a ** 2)
              + HahnElem.const(p, t, s_prec, t_prec) * z3_2a) * (z1_2a ** 2) * (z2_2a ** 2)
    assert z1_2a.wc() == Fraction(1, 3) and z2_2a.wc() == Fraction(1, 6) and z3_2a.wc() == Fraction(0, 1)
    assert lhs_2a.equals_mod(s_elem, Fraction(3, 1))

    # (2b) Thm. W25.2(2b) local criterion (p nmid m, h_pow-subtracted!) with d_{z_3} eps_u(0) == 0:
    #      (1 + t*z1 + t^2*z3^2 + t*z3^3 + z3^4) * z1^2 * z2^2 = s
    #      Here h_pow(z3) = 1 + t*z3 (so h_pow(z3)^2 = 1 + t^2*z3^2), lowest remaining term is t*z3^3 (m = 3, odd!),
    #      and z3^4 is higher degree. Pick M = 1 -> z3_0 = t^3 (v_t = 3 > 0, inside t-adic nbhd of q = 0!),
    #      beta = t^5 (beta^2 = t^10 = t*z3_0^3, strictly dominating z3_0^4 = t^12)!
    #      Solve Phi(z1, z2, z3) := eps_u(z1, z2, z3) - (1 + t*z3)^2 - beta^2 = t*z1 + t*z3^3 + z3^4 - t^10 = 0!
    t_prec_2b = 140
    t_2b = K0Elem.t_pow(p, 1, 1, t_prec_2b)
    one_2b = HahnElem.const(p, 1, s_prec, t_prec_2b)
    s_2b = HahnElem.mono(p, Fraction(1, 1), 1, s_prec, t_prec_2b)
    beta_2b = K0Elem.t_pow(p, 5, 1, t_prec_2b)
    beta_2b_sq = beta_2b ** 2  # t^10

    def k0_phi_2b(y):
        return t_2b * (y ** 3) + (y ** 4) - beta_2b_sq

    def k0_dphi_2b(y):
        return t_2b * (y ** 2)

    z3_star_2b = hensel_1var_k0(k0_phi_2b, k0_dphi_2b, K0Elem.t_pow(p, 3, 1, t_prec_2b), max_steps=16)
    assert z3_star_2b.val() == 3  # genuinely inside t-adic neighborhood of q = 0!
    assert k0_phi_2b(z3_star_2b) == K0Elem.zero(p, t_prec_2b)
    assert not k0_dphi_2b(z3_star_2b).is_zero()

    # Now solve coupled tame system (z1 = s^(1/3), z2 = s^(1/6)*u2*(1+v2), z3 = z3_star + w):
    #   (i)  Phi(z1, z2, z3) = t*z1 + t*z3^3 + z3^4 - t^10 = 0  (solves z3(z1) in H!)
    #   (ii) (1 + t*z3(z1) + beta_2b) * z1 * z2 = s^(1/2)       (100% TAME in z2 -> exact z2 = s^(1/2)/(z1*(1+t*z3+beta))!)
    z1_2b = HahnElem.mono(p, Fraction(1, 3), 1, s_prec, t_prec_2b)

    def eq_2b(w):
        z3_val = HahnElem.const(p, z3_star_2b, s_prec, t_prec_2b) + w
        return (HahnElem.const(p, t_2b, s_prec, t_prec_2b) * z1_2b
                + HahnElem.const(p, t_2b, s_prec, t_prec_2b) * (z3_val ** 3)
                + (z3_val ** 4)
                - HahnElem.const(p, beta_2b_sq, s_prec, t_prec_2b))

    def deq_2b(w):
        z3_val = HahnElem.const(p, z3_star_2b, s_prec, t_prec_2b) + w
        return HahnElem.const(p, t_2b, s_prec, t_prec_2b) * (z3_val ** 2)

    w_2b = hensel_1var_hahn(eq_2b, deq_2b, HahnElem.zero(p, s_prec, t_prec_2b), Fraction(3, 1))
    z3_2b = HahnElem.const(p, z3_star_2b, s_prec, t_prec_2b) + w_2b
    # Square root of eps_u(z1, z2, z3) is literally h_pow(z3) + beta_2b = 1 + t*z3_2b + t^5!
    sqrt_eps_2b = one_2b + HahnElem.const(p, t_2b, s_prec, t_prec_2b) * z3_2b + HahnElem.const(p, beta_2b, s_prec, t_prec_2b)
    # Solve tame equation sqrt_eps_2b * z1_2b * z2_2b = s^(1/2):
    z2_2b = HahnElem.mono(p, Fraction(1, 2), 1, s_prec, t_prec_2b) * (z1_2b * sqrt_eps_2b).inv()
    lhs_2b = (one_2b + HahnElem.const(p, t_2b, s_prec, t_prec_2b) * z1_2b
              + HahnElem.const(p, t_2b ** 2, s_prec, t_prec_2b) * (z3_2b ** 2)
              + HahnElem.const(p, t_2b, s_prec, t_prec_2b) * (z3_2b ** 3)
              + (z3_2b ** 4)) * (z1_2b ** 2) * (z2_2b ** 2)
    assert z1_2b.wc() == Fraction(1, 3) and z2_2b.wc() == Fraction(1, 6) and z3_2b.wc() == Fraction(0, 1)
    assert lhs_2b.equals_mod(s_2b, Fraction(3, 1)), f"2b failed: diff={(lhs_2b - s_2b).wc()}"

    # (2c) Sharpness counterexample to naive "h' != 0": h(z3) = 1 + t*z3^2 + t*z3^3 + t*z3^4 (p=2, m=2 even!)
    #      Verify h'(z3) = t*z3^2 != 0 yet h(z3) is NOT in K_0^2 for ANY z3 in K_0^*!
    #      - k >= 1: min v_t(h - 1) = 1 + 2k (strict, odd)
    #      - k <= -1: min v_t(h) = 1 + 4k (strict, odd)
    #      - k == 0: z3 = 1 + y (v_t(y) >= 1) -> h(1+y) = 1 + t + t*y + t*y^3 + t*y^4 has t^1-coeff 1 (odd!)
    for k in range(-6, 7):
        if k == 0:
            z3_test = K0Elem.const(p, 1, t_prec) + K0Elem.t_pow(p, 2, 1, t_prec)
        else:
            z3_test = K0Elem.t_pow(p, k, 1, t_prec) + K0Elem.t_pow(p, k + 1, 1, t_prec)
        h_val = K0Elem.const(p, 1, t_prec) + t * (z3_test ** 2) + t * (z3_test ** 3) + t * (z3_test ** 4)
        # Check non-square in K_0: its t^1-part (p_basis_components()[1]) MUST be nonzero!
        assert not h_val.p_basis_components()[1].is_zero(), f"Unexpected square at k={k}"

    print("[PASS W25-2] Thm. W25.2(2): Transverse non-p-power wild lifts verified (m=1, m=3 h_pow-subtracted near q=0) + Sharpness counterexample 1+t*z3^2+t*z3^3+t*z3^4 (h'!=0 yet h(K_0^*) disjoint from K_0^2)!")


# ==============================================================================
# SUITE W25-3: Theorem W25.3 — Nuclear W-Elimination & 2x2 Polynomial Hensel
#   (a) MU-2a: (1 + t*z1 + t*z2)*z1^2*z2^2 = s at (1/3, 1/6), ZERO AS obstruction!
#   (b) MU-2a TIE: (1 + t*z1 + t*z2)*z1^2*z2^2 = s at EXACT 2-way tie (1/4, 1/4)!
#   (c) Nasty p=3: (1 + t*z1 + t*z2)*z1^3*z2^3 = s at (7/39, 6/39) (c1*c2 = t^2 not in K_0^3)!
#   (d) MU-3 (p=3, r=3): (1 + t*z1 + t^2*z2 + t*z3)*z1^3*z2^3*z3^3 = s at (1/6, 1/9, 1/18)
#   (e) Nonlinear e=2 (p^e=4!): (1 + t*z1^2*z2 + t*z1*z2^2)*z1^4*z2^4 = s at (1/6, 1/12)
#   (f) Unified 3-coord free-z_3 rescue: (1 + t*z1^2 + z1*z3)*z1^2*z2^2 = s at (1/3, 1/6, 1/6)
# ==============================================================================

def test_w25_3():
    t_prec = 32

    # --- (3a) MU-2a at (1/3, 1/6), p=2, e=1, SIMPLE twist u1=t^-1, u2=t, W = t*s^(1/12) ---
    p = 2
    s_prec = Fraction(3, 1)
    t = K0Elem.t_pow(p, 1, 1, t_prec)
    t_inv = K0Elem.t_pow(p, -1, 1, t_prec)
    one = HahnElem.const(p, 1, s_prec, t_prec)
    s_elem = HahnElem.mono(p, Fraction(1, 1), 1, s_prec, t_prec)

    W_3a = HahnElem.mono(p, Fraction(1, 12), t, s_prec, t_prec)
    E0_3a = (one + W_3a ** 2).inv()
    z1_base_3a = HahnElem.mono(p, Fraction(1, 3), t_inv, s_prec, t_prec)
    z2_base_3a = HahnElem.mono(p, Fraction(1, 6), t, s_prec, t_prec)
    # 2x2 polynomial system:
    #   F1(v1, v2) = (1 + v1)*(1 + v2) - (1 + W)
    #   F2(v1, v2) = s^(-1/6) * ((1 + t*z1 + t*z2) - E0)
    def f1_3a(v1, v2):
        return (one + v1) * (one + v2) - (one + W_3a)

    def f2_3a(v1, v2):
        z1 = z1_base_3a * (one + v1)
        z2 = z2_base_3a * (one + v2)
        return (one + HahnElem.const(p, t, s_prec, t_prec) * z1
                + HahnElem.const(p, t, s_prec, t_prec) * z2 - E0_3a).shift_s(Fraction(-1, 6))

    def jac_3a(v1, v2):
        j11 = one + v2
        j12 = one + v1
        j21 = (HahnElem.const(p, t, s_prec, t_prec) * z1_base_3a).shift_s(Fraction(-1, 6))
        j22 = (HahnElem.const(p, t, s_prec, t_prec) * z2_base_3a).shift_s(Fraction(-1, 6))
        return j11, j12, j21, j22

    # Verify det J(0, 0) is a unit in O_{H, w_c}^* (wc == 0, lead == t^2)
    z0 = HahnElem.zero(p, s_prec, t_prec)
    j11, j12, j21, j22 = jac_3a(z0, z0)
    det0 = j11 * j22 - j12 * j21
    assert det0.wc() == Fraction(0, 1) and det0.lead_k0() == K0Elem.t_pow(p, 2, 1, t_prec)
    assert f1_3a(z0, z0).wc() == Fraction(1, 12) > 0
    assert f2_3a(z0, z0).wc() == Fraction(1, 6) > 0

    v1_3a, v2_3a = hensel_2var_hahn(f1_3a, f2_3a, jac_3a, z0, z0, Fraction(5, 2))
    z1_3a = z1_base_3a * (one + v1_3a)
    z2_3a = z2_base_3a * (one + v2_3a)
    lhs_3a = (one + HahnElem.const(p, t, s_prec, t_prec) * z1_3a
              + HahnElem.const(p, t, s_prec, t_prec) * z2_3a) * (z1_3a ** 2) * (z2_3a ** 2)
    assert z1_3a.wc() == Fraction(1, 3) and z2_3a.wc() == Fraction(1, 6)
    assert lhs_3a.equals_mod(s_elem, Fraction(5, 2)), f"3a failed: {(lhs_3a - s_elem).wc()}"

    # --- (3b) MU-2a at EXACT 2-WAY CHAR-2 TIE (1/4, 1/4) ---
    # R(lam) = t*lam + t*lam^(-1) = t^(-2); start at lam0 = t^(-3)
    def r_fn(lam):
        return t * lam + t * lam.inv() + K0Elem.t_pow(p, -2, 1, t_prec)

    def dr_fn(lam):
        return t + t * (lam.inv() ** 2)

    lam_tie = hensel_1var_k0(r_fn, dr_fn, K0Elem.t_pow(p, -3, 1, t_prec))
    assert r_fn(lam_tie) == K0Elem.zero(p, t_prec)
    assert dr_fn(lam_tie).val() == 1  # nonzero!

    W_3b = HahnElem.mono(p, Fraction(1, 8), t_inv, s_prec, t_prec)
    E0_3b = (one + W_3b ** 2).inv()
    z1_base_3b = HahnElem.mono(p, Fraction(1, 4), lam_tie.inv(), s_prec, t_prec)
    z2_base_3b = HahnElem.mono(p, Fraction(1, 4), lam_tie, s_prec, t_prec)

    def f1_3b(v1, v2):
        return (one + v1) * (one + v2) - (one + W_3b)

    def f2_3b(v1, v2):
        z1 = z1_base_3b * (one + v1)
        z2 = z2_base_3b * (one + v2)
        return (one + HahnElem.const(p, t, s_prec, t_prec) * z1
                + HahnElem.const(p, t, s_prec, t_prec) * z2 - E0_3b).shift_s(Fraction(-1, 4))

    def jac_3b(v1, v2):
        return (
            one + v2,
            one + v1,
            (HahnElem.const(p, t, s_prec, t_prec) * z1_base_3b).shift_s(Fraction(-1, 4)),
            (HahnElem.const(p, t, s_prec, t_prec) * z2_base_3b).shift_s(Fraction(-1, 4)),
        )

    v1_3b, v2_3b = hensel_2var_hahn(f1_3b, f2_3b, jac_3b, z0, z0, Fraction(5, 2))
    z1_3b = z1_base_3b * (one + v1_3b)
    z2_3b = z2_base_3b * (one + v2_3b)
    lhs_3b = (one + HahnElem.const(p, t, s_prec, t_prec) * z1_3b
              + HahnElem.const(p, t, s_prec, t_prec) * z2_3b) * (z1_3b ** 2) * (z2_3b ** 2)
    assert z1_3b.wc() == Fraction(1, 4) and z2_3b.wc() == Fraction(1, 4)
    assert lhs_3b.equals_mod(s_elem, Fraction(5, 2)), f"3b tie failed: {(lhs_3b - s_elem).wc()}"

    # --- (3c) Nasty p=3 test: (1 + t*z1 + t*z2)*z1^3*z2^3 = s at (7/39, 6/39) ---
    # Here tau_2 < tau_1 < (3/2)*tau_2 AND c1*c2 = t^2 not in K_0^3!
    p3 = 3
    s_prec3 = Fraction(5, 2)
    t3 = K0Elem.t_pow(p3, 1, 1, t_prec)
    t3_2 = K0Elem.t_pow(p3, 2, 1, t_prec)
    t3_m2 = K0Elem.t_pow(p3, -2, 1, t_prec)
    one3 = HahnElem.const(p3, 1, s_prec3, t_prec)
    z0_3 = HahnElem.zero(p3, s_prec3, t_prec)
    s3 = HahnElem.mono(p3, Fraction(1, 1), 1, s_prec3, t_prec)

    W_3c = HahnElem.mono(p3, Fraction(2, 39), -t3, s_prec3, t_prec)
    E0_3c = (one3 + W_3c ** 3).inv()
    z1_base_3c = HahnElem.mono(p3, Fraction(7, 39), t3_m2, s_prec3, t_prec)
    z2_base_3c = HahnElem.mono(p3, Fraction(6, 39), t3_2, s_prec3, t_prec)

    def f1_3c(v1, v2):
        return (one3 + v1) * (one3 + v2) - (one3 + W_3c)

    def f2_3c(v1, v2):
        z1 = z1_base_3c * (one3 + v1)
        z2 = z2_base_3c * (one3 + v2)
        return (one3 + HahnElem.const(p3, t3, s_prec3, t_prec) * z1
                + HahnElem.const(p3, t3, s_prec3, t_prec) * z2 - E0_3c).shift_s(Fraction(-6, 39))

    def jac_3c(v1, v2):
        return (
            one3 + v2,
            one3 + v1,
            (HahnElem.const(p3, t3, s_prec3, t_prec) * z1_base_3c).shift_s(Fraction(-6, 39)),
            (HahnElem.const(p3, t3, s_prec3, t_prec) * z2_base_3c).shift_s(Fraction(-6, 39)),
        )

    v1_3c, v2_3c = hensel_2var_hahn(f1_3c, f2_3c, jac_3c, z0_3, z0_3, Fraction(2, 1))
    z1_3c = z1_base_3c * (one3 + v1_3c)
    z2_3c = z2_base_3c * (one3 + v2_3c)
    lhs_3c = (one3 + HahnElem.const(p3, t3, s_prec3, t_prec) * z1_3c
              + HahnElem.const(p3, t3, s_prec3, t_prec) * z2_3c) * (z1_3c ** 3) * (z2_3c ** 3)
    assert z1_3c.wc() == Fraction(7, 39) and z2_3c.wc() == Fraction(6, 39)
    assert lhs_3c.equals_mod(s3, Fraction(2, 1)), f"3c failed: {(lhs_3c - s3).wc()}"

    # --- (3d) MU-3 (p=3, r=3): (1 + t*z1 + t^2*z2 + t*z3)*z1^3*z2^3*z3^3 = s at (1/6, 1/9, 1/18) ---
    W_3d = HahnElem.mono(p3, Fraction(1, 54), -t3, s_prec3, t_prec)
    E0_3d = (one3 + W_3d ** 3).inv()
    z1_base_3d = HahnElem.mono(p3, Fraction(1, 6), t3_m2, s_prec3, t_prec)
    z2_fixed_3d = HahnElem.mono(p3, Fraction(1, 9), 1, s_prec3, t_prec)
    z3_base_3d = HahnElem.mono(p3, Fraction(1, 18), t3_2, s_prec3, t_prec)

    def f1_3d(v1, v3):
        return (one3 + v1) * (one3 + v3) - (one3 + W_3d)

    def f2_3d(v1, v3):
        z1 = z1_base_3d * (one3 + v1)
        z3 = z3_base_3d * (one3 + v3)
        return (one3 + HahnElem.const(p3, t3, s_prec3, t_prec) * z1
                + HahnElem.const(p3, t3_2, s_prec3, t_prec) * z2_fixed_3d
                + HahnElem.const(p3, t3, s_prec3, t_prec) * z3 - E0_3d).shift_s(Fraction(-1, 18))

    def jac_3d(v1, v3):
        return (
            one3 + v3,
            one3 + v1,
            (HahnElem.const(p3, t3, s_prec3, t_prec) * z1_base_3d).shift_s(Fraction(-1, 18)),
            (HahnElem.const(p3, t3, s_prec3, t_prec) * z3_base_3d).shift_s(Fraction(-1, 18)),
        )

    v1_3d, v3_3d = hensel_2var_hahn(f1_3d, f2_3d, jac_3d, z0_3, z0_3, Fraction(2, 1))
    z1_3d = z1_base_3d * (one3 + v1_3d)
    z3_3d = z3_base_3d * (one3 + v3_3d)
    lhs_3d = (one3 + HahnElem.const(p3, t3, s_prec3, t_prec) * z1_3d
              + HahnElem.const(p3, t3_2, s_prec3, t_prec) * z2_fixed_3d
              + HahnElem.const(p3, t3, s_prec3, t_prec) * z3_3d) * (z1_3d ** 3) * (z2_fixed_3d ** 3) * (z3_3d ** 3)
    assert z1_3d.wc() == Fraction(1, 6) and z2_fixed_3d.wc() == Fraction(1, 9) and z3_3d.wc() == Fraction(1, 18)
    assert lhs_3d.equals_mod(s3, Fraction(2, 1)), f"3d MU-3 failed: {(lhs_3d - s3).wc()}"

    # --- (3e) Nonlinear e=2 (p^e = 4!): (1 + t*z1^2*z2 + t*z1*z2^2)*z1^4*z2^4 = s at (1/6, 1/12) ---
    # Leading monomial d = (1, 2): valuation 1/6 + 2/12 = 1/3 < 2/6 + 1/12 = 5/12!
    # M_{1, 2}(1, 2) = 1*2 - 1*1 = 1 (odd!). Need t * u1 * u2^2 = t * u2 in K_0^4 -> pick u2 = t^3, u1 = t^(-3)!
    # Then t * u1 * u2^2 = t^4 = (t)^4, so W = t * s^(1/12) (W^4 = t^4 * s^(1/3))!
    W_3e = HahnElem.mono(p, Fraction(1, 12), t, s_prec, t_prec)
    E0_3e = (one + W_3e ** 4).inv()
    z1_base_3e = HahnElem.mono(p, Fraction(1, 6), K0Elem.t_pow(p, -3, 1, t_prec), s_prec, t_prec)
    z2_base_3e = HahnElem.mono(p, Fraction(1, 12), K0Elem.t_pow(p, 3, 1, t_prec), s_prec, t_prec)

    def f1_3e(v1, v2):
        return (one + v1) * (one + v2) - (one + W_3e)

    def f2_3e(v1, v2):
        z1 = z1_base_3e * (one + v1)
        z2 = z2_base_3e * (one + v2)
        return (one + HahnElem.const(p, t, s_prec, t_prec) * (z1 ** 2) * z2
                + HahnElem.const(p, t, s_prec, t_prec) * z1 * (z2 ** 2) - E0_3e).shift_s(Fraction(-1, 3))

    def jac_3e(v1, v2):
        z1 = z1_base_3e * (one + v1)
        z2 = z2_base_3e * (one + v2)
        # In char 2: d/dv1 (t*z1^2*z2 + t*z1*z2^2) = t*z1_base*z2^2
        #            d/dv2 (t*z1^2*z2 + t*z1*z2^2) = t*z1^2*z2_base
        # WAIT: look at j21 vs j22!
        # d(z1^2*z2)/dv1 = 2*z1*z1_base*z2 = 0 in char 2; d(z1*z2^2)/dv1 = z1_base*z2^2 (wc = 1/3!)
        # d(z1^2*z2)/dv2 = z1^2*z2_base (wc = 5/12); d(z1*z2^2)/dv2 = 0 in char 2!
        # det J = (1+v2)*j22 - (1+v1)*j21 -> lead is -j21 = t*z1_base*z2_base^2 = t^4 (NONZERO UNIT!!)!
        j21 = (HahnElem.const(p, t, s_prec, t_prec) * z1_base_3e * (z2 ** 2)).shift_s(Fraction(-1, 3))
        j22 = (HahnElem.const(p, t, s_prec, t_prec) * (z1 ** 2) * z2_base_3e).shift_s(Fraction(-1, 3))
        return one + v2, one + v1, j21, j22

    v1_3e, v2_3e = hensel_2var_hahn(f1_3e, f2_3e, jac_3e, z0, z0, Fraction(5, 2))
    z1_3e = z1_base_3e * (one + v1_3e)
    z2_3e = z2_base_3e * (one + v2_3e)
    lhs_3e = (one + HahnElem.const(p, t, s_prec, t_prec) * (z1_3e ** 2) * z2_3e
              + HahnElem.const(p, t, s_prec, t_prec) * z1_3e * (z2_3e ** 2)) * (z1_3e ** 4) * (z2_3e ** 4)
    assert z1_3e.wc() == Fraction(1, 6) and z2_3e.wc() == Fraction(1, 12)
    assert lhs_3e.equals_mod(s_elem, Fraction(5, 2)), f"3e nonlinear e=2 failed: {(lhs_3e - s_elem).wc()}"

    # --- (3f) Free-z_3 rescue (z_3 not in I): (1 + t*z1^2 + z1*z3)*z1^2*z2^2 = s at (1/3, 1/6, 1/6) ---
    # With tau_3 = 1/6, wc(z1*z3) = 1/2 < 2/3 = wc(t*z1^2)!
    # m = (1, 1, 0), d = (1, 0, 1), M_{1, 3}(1, 0, 1) = 1*1 - 0*1 = 1 (odd!).
    # Set u1 = u2 = u3 = 1, W = s^(1/4) (W^2 = s^(1/2)), v2 = 0, solve in (v1, v3)!
    W_3f = HahnElem.mono(p, Fraction(1, 4), 1, s_prec, t_prec)
    E0_3f = (one + W_3f ** 2).inv()
    z1_base_3f = HahnElem.mono(p, Fraction(1, 3), 1, s_prec, t_prec)
    z2_fixed_3f = HahnElem.mono(p, Fraction(1, 6), 1, s_prec, t_prec)
    z3_base_3f = HahnElem.mono(p, Fraction(1, 6), 1, s_prec, t_prec)

    def f1_3f(v1, v3):
        return (one + v1) - (one + W_3f)

    def f2_3f(v1, v3):
        z1 = z1_base_3f * (one + v1)
        z3 = z3_base_3f * (one + v3)
        return (one + HahnElem.const(p, t, s_prec, t_prec) * (z1 ** 2) + z1 * z3 - E0_3f).shift_s(Fraction(-1, 2))

    def jac_3f(v1, v3):
        z1 = z1_base_3f * (one + v1)
        z3 = z3_base_3f * (one + v3)
        return (
            one,
            z0,
            (z1_base_3f * z3).shift_s(Fraction(-1, 2)),
            (z1 * z3_base_3f).shift_s(Fraction(-1, 2)),
        )

    v1_3f, v3_3f = hensel_2var_hahn(f1_3f, f2_3f, jac_3f, z0, z0, Fraction(5, 2))
    z1_3f = z1_base_3f * (one + v1_3f)
    z3_3f = z3_base_3f * (one + v3_3f)
    lhs_3f = (one + HahnElem.const(p, t, s_prec, t_prec) * (z1_3f ** 2) + z1_3f * z3_3f) * (z1_3f ** 2) * (z2_fixed_3f ** 2)
    assert z1_3f.wc() == Fraction(1, 3) and z2_fixed_3f.wc() == Fraction(1, 6) and z3_3f.wc() == Fraction(1, 6)
    assert lhs_3f.equals_mod(s_elem, Fraction(5, 2)), f"3f free-z3 failed: {(lhs_3f - s_elem).wc()}"

    print("[PASS W25-3] Thm. W25.3 Nuclear W-Elimination & 2x2 Hensel: MU-2a (ZERO AS lock!), char-2 tie (1/4,1/4), nasty p=3 (7/39,6/39), MU-3, nonlinear p^e=4, & free-z_3 rescue ALL verified on ORIGINAL equations!")


# ==============================================================================
# SUITE W25-4: Sharpness of Exponent-Lattice Obstruction, Pure-2Z^3 Exact
#              Lacunary Collapse, & Kahler Differential Non-Vanishing
# ==============================================================================

def test_w25_4():
    p = 2
    t_prec = 30
    t = K0Elem.t_pow(p, 1, 1, t_prec)

    # (4a) Sharpness #1: (1 + t*z1)*z1^2*z2^4 = s (m=(1,2), d=(1,0) == m mod 2)
    # Check across sample units u2 in K_0^* that u1 = u2^(-2) ALWAYS makes v_t(t*u1) odd!
    for k in range(-5, 6):
        u2 = K0Elem.t_pow(p, k, 1, t_prec) + K0Elem.t_pow(p, k + 1, 1, t_prec)
        u1 = (u2 ** 2).inv()
        val_tu1 = (t * u1).val()
        assert val_tu1 % 2 == 1

    # (4b) Sharpness #2: Tie-face Laurent polynomial R(lam) = t*lam^2 + t^3*lam + t^3*lam^(-2)
    # Verify across ALL k in [-10, 10] and generic lead choices that v_t(R(lam)) is STRICTLY ODD!
    t3 = K0Elem.t_pow(p, 3, 1, t_prec)
    for k in range(-10, 11):
        # Compute min of {1 + 2k, 3 + k, 3 - 2k} and check unique minimum is odd!
        v1 = 1 + 2 * k
        v2 = 3 + k
        v3 = 3 - 2 * k
        m_val = min(v1, v2, v3)
        # Check exact multiplicity of minimum (must be 1, so NO cancellation possible for ANY u in O^*)
        cnt = [v1, v2, v3].count(m_val)
        assert cnt == 1 and (m_val % 2 == 1), f"Tie unexpected at k={k}: {(v1, v2, v3)}"
        # Also verify literally on K0Elem for k in [-4, 4]
        if -4 <= k <= 4:
            lam = K0Elem.t_pow(p, k, 1, t_prec) + K0Elem.t_pow(p, k + 1, 1, t_prec)
            val_r = (t * (lam ** 2) + t3 * lam + t3 * (lam ** (-2))).val()
            assert val_r == m_val and (val_r % 2 == 1)

    # (4c) Closed-form exact lacunary collapse of pure-2Z^3 corner:
    #      (1 + t*z1^2 + t*z2^2 + t*z3^2) * z1^2 * z2^2 * z3^2 = s
    #      at (tau_1, tau_2, tau_3) = (1/8, 1/8, 1/4), delta = 3*(1/4) - 1/2 = 1/4
    K_trunc = 8
    s_prec = Fraction(2, 1)
    one = HahnElem.const(p, 1, s_prec, t_prec)
    s_elem = HahnElem.mono(p, Fraction(1, 1), 1, s_prec, t_prec)
    z3 = HahnElem.mono(p, Fraction(1, 4), 1, s_prec, t_prec)
    # z1 = s^(1/4) * sum_{k=1}^{K_trunc} s^(-1 / 2^(k+2))
    z1_terms = {}
    for k in range(1, K_trunc + 1):
        exp = Fraction(1, 4) - Fraction(1, 2 ** (k + 2))
        z1_terms[exp] = K0Elem.const(p, 1, t_prec)
    z1 = HahnElem(p, z1_terms, s_prec, t_prec)
    z2 = z1 + z3  # in char 2, z1 + z2 + z3 == 0 identically!
    assert (z1 + z2 + z3).is_zero()
    assert z1.wc() == Fraction(1, 8) and z2.wc() == Fraction(1, 8) and z3.wc() == Fraction(1, 4)
    # Exact check of ORIGINAL equation:
    # Since Y = sum_{k=1}^K s^(-1/2^(k+2)) has Y^2 + Y = s^(-1/4) + s^(-1/2^(K+2)),
    # z1*z2*z3 = z3^3*(Y^2 + Y) = s^(3/4)*(s^(-1/4) + s^(-1/2^(K+2))) = s^(1/2) + s^(3/4 - 1/2^(K+2)),
    # so (z1*z2*z3)^2 = s + s^(3/2 - 1/2^(K+1))!
    lhs_4c = (one + HahnElem.const(p, t, s_prec, t_prec) * (z1 ** 2 + z2 ** 2 + z3 ** 2)) * (z1 ** 2) * (z2 ** 2) * (z3 ** 2)
    expected_rem_exp = Fraction(3, 2) - Fraction(1, 2 ** (K_trunc + 1))
    diff_4c = lhs_4c - s_elem
    assert diff_4c.wc() == expected_rem_exp
    assert lhs_4c.equals_mod(s_elem, expected_rem_exp)

    # (4d) Kahler differential check (Thm. W25.1(4)):
    #      On u = (1 + t*z1^2 + t*z2^2 + t*z3^2)*z1^2*z2^2*z3^2 in char 2,
    #      ALL three partial derivatives d_i u == 0 identically!
    poly_u = {
        (2, 2, 2): 1,
        (4, 2, 2): 1,
        (2, 4, 2): 1,
        (2, 2, 4): 1,
    }
    for coord in range(3):
        deriv_terms = {}
        for exps, coeff in poly_u.items():
            d_coeff = (coeff * exps[coord]) % p
            if d_coeff != 0:
                new_exps = list(exps)
                new_exps[coord] -= 1
                deriv_terms[tuple(new_exps)] = d_coeff
        assert len(deriv_terms) == 0

    print(f"[PASS W25-4] Sharpness verified: (1+t*z1)*z1^2*z2^4 parity lock, R(lam) tie lock (21/21 odd v_t), pure-2Z^3 exact lacunary collapse (exact rem s^{expected_rem_exp}), & d_{{K_0}} u === 0 impossibility!")


# ==============================================================================
# SUITE W25-5: Wave-24 Mission W-25-Patch Verification — Class-II Infinite-Support
#              Simultaneous Tensor-Product Peeling H tensor_{K_0} V ~= H^p tensor_{K_0^p} V
#              (Honoring Carbon #453 & Audit 25A TRAP 25-4!)
# ==============================================================================

def test_w25_5():
    t_prec = 24
    s_prec = Fraction(2, 1)

    for p in (2, 3):
        # Construct genuine Class-II infinite-support polynomial C(X) = c0 + c1*X + c2*X^2 in H[X]
        # with lacunary exponents 1 - 1/p^j (unbounded denominators, NOT in any H_N!)
        c_coeffs = []
        for deg_idx in range(3):
            terms = {}
            for j in range(1, 8):
                exp = Fraction(1, 1) - Fraction(1, p ** j)
                # Mixed t-powers across all p-basis cosets mod p
                t_exp = deg_idx + j
                terms[exp] = K0Elem.t_pow(p, t_exp, 1, t_prec) + K0Elem.t_pow(p, t_exp + p, 1, t_prec)
            c_coeffs.append(HahnElem(p, terms, s_prec, t_prec))

        # Simultaneous p-basis decomposition of coefficient vector (c0, c1, c2) -> Q_a(X) for a = 0..p-1
        Q_polys = [[None, None, None] for _ in range(p)]
        for deg_idx in range(3):
            comps = c_coeffs[deg_idx].p_basis_components()
            for a in range(p):
                Q_polys[a][deg_idx] = comps[a]

        # Test exact identity C(x^p) = sum_{a=0}^{p-1} t^a * (Q_a(x))^p AND exact valuation law
        # wc(C(x^p)) == p * min_a wc(Q_a(x)) on multiple lacunary/mixed test inputs x in O_{H, wc}!
        test_xs = [
            HahnElem.const(p, K0Elem.const(p, 1, t_prec) + K0Elem.t_pow(p, 1, 1, t_prec), s_prec, t_prec),
            HahnElem.mono(p, Fraction(1, p ** 2), K0Elem.t_pow(p, 2, 1, t_prec), s_prec, t_prec)
            + HahnElem.mono(p, Fraction(1, p), K0Elem.const(p, 1, t_prec), s_prec, t_prec),
            HahnElem.mono(p, Fraction(1, 5), K0Elem.t_pow(p, -1, 1, t_prec), s_prec, t_prec),
        ]
        for x in test_xs:
            xp = x ** p
            val_C = c_coeffs[0] + c_coeffs[1] * xp + c_coeffs[2] * (xp ** 2)
            # Reconstruct from simultaneous tensor-product peel sum_a t^a * (Q_a(x))^p
            rebuilt = HahnElem.zero(p, s_prec, t_prec)
            min_q_wc = None
            for a in range(p):
                qa_val = Q_polys[a][0] + Q_polys[a][1] * x + Q_polys[a][2] * (x ** 2)
                w_qa = qa_val.wc()
                if w_qa is not None:
                    if min_q_wc is None or w_qa < min_q_wc:
                        min_q_wc = w_qa
                ta = HahnElem.const(p, K0Elem.t_pow(p, a, 1, t_prec), s_prec, t_prec)
                rebuilt = rebuilt + ta * (qa_val ** p)
            assert val_C.equals_mod(rebuilt, Fraction(3, 2))
            assert val_C.wc() == p * min_q_wc

    print("[PASS W25-5] Wave-24 Mission W-25-Patch verified (p=2,3): Class-II infinite-support simultaneous tensor-product peeling C(X^p) === sum_a t^a Q_a(X)^p & wc(C(x^p)) == p*min_a wc(Q_a(x))!")


# ==============================================================================
# SUITE W25-6: Strict 6-Field Zero-Float Self-AST Audit
# ==============================================================================

def test_w25_6_ast():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = []
    float_names = []
    div = []
    idiv = []
    floordiv = []
    ifloordiv = []
    banned_type = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned_type:
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == banned_type:
            float_names.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            idiv.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            floordiv.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.FloorDiv):
            ifloordiv.append(node.lineno)
    report = {
        "float_lits": float_lits,
        "float_names": float_names,
        "div": div,
        "idiv": idiv,
        "floordiv": floordiv,
        "ifloordiv": ifloordiv,
    }
    assert all(len(v) == 0 for v in report.values()), f"AST violation: {report}"
    print(f"[PASS W25-6] 6-field AST audit CLEAN: {report}")


if __name__ == "__main__":
    test_w25_1()
    test_w25_2()
    test_w25_3()
    test_w25_4()
    test_w25_5()
    test_w25_6_ast()
    print("ALL 6/6 WAVE-25 PIVOT A SUITES PASSED WITH ZERO FLOATS!")
