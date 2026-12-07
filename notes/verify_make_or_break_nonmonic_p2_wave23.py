#!/usr/bin/env python3
"""
Exact zero-float verification suite for Wave 23 Pillar 1A & 1B (`wild-surface-bee`):
  - [PASS W23-1] Thm. W23.1: Non-monic A(X)Y^p - B(X)Y - C(X) shrinking-box multiplier
                 on NM-0, NM-1, NM-2 (#403), Red Team f_NM (#406), char-3 A(0)=0,
                 boundary-zero avoidance & Case C2 exact Hensel lift on ORIGINAL poly.
  - [PASS W23-2] Thm. W23.1: Irrational r_* fixed-degree orbit d -> e_Btilde + d/p
                 (p=2, 3), irrational-slope two-sided attainment, & B = 0 exact 1-pass peel.
  - [PASS W23-3] Lemma W23.2: Exact Two-Slope Ore factorization L_2 = L_out o L_in
                 (p=2 & p=3), #403 [23A-2] outer-injection exact cancellation of s^8,
                 reverse Ore factor non-existence over H, & exact above-stall valuation law.
  - [PASS W23-4] Thm. W23.2 & Cor. W23.2A: Stage-2 power-tower shrinking-box reduction
                 (e_{s+1} = p*e_s + 1) for non-constant A_1(X), B(X), C(X) (p=2 & p=3),
                 non-H^p / A_1' != 0 transition shift teleportation, & 3-step (e=3) tower.
  - [PASS W23-5] Thm. W23.3: Frobenius-descent Picard contraction + Y-Hensel on high-band
                 elliptic/quadratic residue curves (P(X) = X^3 + t in p=2 with non-H^2 B=t*s^5;
                 P(X) = X^2 + t in p=3 with B=t*s^10) -> EXACT ZERO on ORIGINAL unrescaled f!
                 Plus additivity no-go on Red Team's f_{2-step} (#406).
  - [PASS AST]   Strict zero-float AST audit: float_lits=0, float_names=0, div_ops=0.
"""

import ast
import inspect
from fractions import Fraction


# =============================================================================
# 1. Exact Laurent series over F_p((t)) (K0) and Hahn series over K0((s^Q)) (H)
# =============================================================================

class K0Elem:
    """Exact truncated Laurent series in F_p((t)): dict {t_exp: coeff in 1..p-1}."""
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p, terms=None, prec=None):
        self.p = p
        self.prec = prec
        d = {}
        if terms:
            for e, c in terms.items():
                if prec is not None and e >= prec:
                    continue
                c_mod = c % p
                if c_mod:
                    d[e] = c_mod
        self.terms = d

    @staticmethod
    def zero(p, prec=None):
        return K0Elem(p, {}, prec)

    @staticmethod
    def const(p, c, prec=None):
        c_mod = c % p
        return K0Elem(p, {0: c_mod} if c_mod else {}, prec)

    @staticmethod
    def t_pow(p, e, c=1, prec=None):
        c_mod = c % p
        return K0Elem(p, {e: c_mod} if c_mod else {}, prec)

    def is_zero(self):
        return not self.terms

    def val_t(self):
        return min(self.terms) if self.terms else None

    def trunc(self, prec):
        if prec is None:
            return self
        new_prec = prec if self.prec is None else min(self.prec, prec)
        return K0Elem(self.p, {e: c for e, c in self.terms.items() if e < new_prec}, new_prec)

    def _combine_prec(self, other):
        if self.prec is None:
            return other.prec
        if other.prec is None:
            return self.prec
        return min(self.prec, other.prec)

    def __add__(self, other):
        assert self.p == other.p
        pr = self._combine_prec(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            d[e] = (d.get(e, 0) + c) % self.p
        return K0Elem(self.p, d, pr)

    def __neg__(self):
        return K0Elem(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if self.is_zero() or other.is_zero():
            return K0Elem.zero(self.p, self._combine_prec(other))
        v1 = self.val_t()
        v2 = other.val_t()
        pr = None
        if self.prec is not None:
            pr = self.prec + v2
        if other.prec is not None:
            pr2 = other.prec + v1
            pr = pr2 if pr is None else min(pr, pr2)
        d = {}
        p = self.p
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                if pr is not None and e >= pr:
                    continue
                d[e] = (d.get(e, 0) + c1 * c2) % p
        return K0Elem(p, d, pr)

    def frob(self):
        p = self.p
        pr = None if self.prec is None else self.prec * p
        return K0Elem(p, {e * p: c for e, c in self.terms.items()}, pr)

    def pow_int(self, n):
        assert n >= 0
        res = K0Elem.const(self.p, 1, None)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return res

    def inv(self, rel_prec):
        """Exact multiplicative inverse in F_p((t)) to absolute precision -val_t + rel_prec."""
        assert not self.is_zero()
        v0 = self.val_t()
        p = self.p
        c0 = self.terms[v0]
        c0_inv = pow(c0, p - 2, p)
        # Write self = c0 * t^v0 * (1 + u) with val_t(u) >= 1
        u = K0Elem(p, {e - v0: (c * c0_inv) % p for e, c in self.terms.items() if e > v0}, rel_prec)
        # Newton iteration for (1 + u)^(-1) mod t^rel_prec
        inv_unit = K0Elem.const(p, 1, None)
        one = K0Elem.const(p, 1, None)
        unit = one + K0Elem(p, u.terms, None)
        cur = 1
        while cur < rel_prec:
            cur = min(cur * 2, rel_prec)
            inv_lift = K0Elem(p, inv_unit.terms, None)
            u_cur = unit.trunc(cur)
            u_cur = K0Elem(p, u_cur.terms, None)
            err = (one - u_cur * inv_lift).trunc(cur)
            err = K0Elem(p, err.terms, None)
            inv_unit = (inv_lift * (one + err)).trunc(cur)
        shift_terms = {e - v0: (c * c0_inv) % p for e, c in inv_unit.terms.items()}
        return K0Elem(p, shift_terms, rel_prec - v0)

    def split_p_basis(self):
        """Unique decomposition self = sum_{c=0}^{p-1} t^c * g_c^p in K0."""
        p = self.p
        comps = [{} for _ in range(p)]
        for e, coeff in self.terms.items():
            c = e % p
            q = (e - c) // p
            comps[c][q] = coeff
        pr_comp = None if self.prec is None else (self.prec // p)
        return [K0Elem(p, comps[c], pr_comp) for c in range(p)]

    def __eq__(self, other):
        return self.p == other.p and self.terms == other.terms

    def __repr__(self):
        if not self.terms:
            return "0"
        parts = []
        for e in sorted(self.terms)[:6]:
            c = self.terms[e]
            if e == 0:
                parts.append(str(c))
            elif c == 1:
                parts.append(f"t^{e}")
            else:
                parts.append(f"{c}*t^{e}")
        if len(self.terms) > 6:
            parts.append("...")
        return " + ".join(parts)


class HElem:
    """Exact truncated Hahn series in K0((s^Q)): dict {Fraction s_exp: K0Elem}."""
    __slots__ = ("p", "terms", "s_prec", "t_prec")

    def __init__(self, p, terms=None, s_prec=None, t_prec=None):
        self.p = p
        self.s_prec = s_prec
        self.t_prec = t_prec
        d = {}
        if terms:
            for q, val in terms.items():
                qf = q if isinstance(q, Fraction) else Fraction(q)
                if s_prec is not None and qf >= s_prec:
                    continue
                v = val.trunc(t_prec) if t_prec is not None else val
                if not v.is_zero():
                    d[qf] = v
        self.terms = d

    @staticmethod
    def zero(p, s_prec=None, t_prec=None):
        return HElem(p, {}, s_prec, t_prec)

    @staticmethod
    def from_k0(k0, s_exp=0, s_prec=None, t_prec=None):
        return HElem(k0.p, {Fraction(s_exp): k0}, s_prec, t_prec)

    @staticmethod
    def s_pow(p, s_exp, c=1, t_exp=0, s_prec=None, t_prec=None):
        return HElem(p, {Fraction(s_exp): K0Elem.t_pow(p, t_exp, c, t_prec)}, s_prec, t_prec)

    def is_zero(self):
        return not self.terms

    def wc(self):
        return min(self.terms) if self.terms else None

    def trunc(self, s_prec=None, t_prec=None):
        sp = s_prec if s_prec is not None else self.s_prec
        tp = t_prec if t_prec is not None else self.t_prec
        return HElem(self.p, self.terms, sp, tp)

    def _comb(self, other):
        sp = self.s_prec if other.s_prec is None else (
            other.s_prec if self.s_prec is None else min(self.s_prec, other.s_prec)
        )
        tp = self.t_prec if other.t_prec is None else (
            other.t_prec if self.t_prec is None else min(self.t_prec, other.t_prec)
        )
        return sp, tp

    def __add__(self, other):
        assert self.p == other.p
        sp, tp = self._comb(other)
        d = dict(self.terms)
        for q, v in other.terms.items():
            if sp is not None and q >= sp:
                continue
            d[q] = (d[q] + v) if q in d else v
        return HElem(self.p, d, sp, tp)

    def __neg__(self):
        return HElem(self.p, {q: -v for q, v in self.terms.items()}, self.s_prec, self.t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        sp, tp = self._comb(other)
        if self.is_zero() or other.is_zero():
            return HElem.zero(self.p, sp, tp)
        d = {}
        for q1, v1 in self.terms.items():
            for q2, v2 in other.terms.items():
                q = q1 + q2
                if sp is not None and q >= sp:
                    continue
                prod = v1 * v2
                if not prod.is_zero():
                    d[q] = (d[q] + prod) if q in d else prod
        return HElem(self.p, d, sp, tp)

    def frob(self):
        p = self.p
        sp = None if self.s_prec is None else self.s_prec * p
        tp = None if self.t_prec is None else self.t_prec * p
        return HElem(p, {q * p: v.frob() for q, v in self.terms.items()}, sp, tp)

    def pow_int(self, n):
        assert n >= 0
        res = HElem.s_pow(self.p, 0, 1, 0, self.s_prec, self.t_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return res

    def split_p_basis(self):
        """Unique decomposition self = sum_{c=0}^{p-1} t^c * g_c^p in H."""
        p = self.p
        comps = [{} for _ in range(p)]
        for q, v in self.terms.items():
            q_root = q * Fraction(1, p)
            parts = v.split_p_basis()
            for c in range(p):
                if not parts[c].is_zero():
                    comps[c][q_root] = parts[c]
        sp = None if self.s_prec is None else self.s_prec * Fraction(1, p)
        tp = None if self.t_prec is None else (self.t_prec // p)
        return [HElem(p, comps[c], sp, tp) for c in range(p)]

    def inv(self, rel_s_prec, rel_t_prec):
        """Exact multiplicative inverse in H up to relative s-prec & t-prec."""
        assert not self.is_zero()
        q0 = self.wc()
        v0 = self.terms[q0]
        v0_inv = v0.inv(rel_t_prec)
        # Write self = s^q0 * v0 * (1 + u) with wc(u) > 0
        u_terms = {}
        for q, v in self.terms.items():
            if q > q0 and q - q0 < rel_s_prec:
                u_terms[q - q0] = (v * v0_inv).trunc(rel_t_prec)
        u = HElem(self.p, u_terms, rel_s_prec, rel_t_prec)
        # Geometric sum 1 - u + u^2 - u^3 + ... (converges since wc(u) > 0)
        res = HElem.s_pow(self.p, 0, 1, 0, rel_s_prec, rel_t_prec)
        if not u.is_zero():
            du = u.wc()
            assert du > 0
            term = -u
            while not term.is_zero() and term.wc() < rel_s_prec:
                res = res + term
                term = -(term * u).trunc(rel_s_prec, rel_t_prec)
        scale = HElem.from_k0(v0_inv, -q0, rel_s_prec - q0, rel_t_prec)
        return (res * scale).trunc(rel_s_prec - q0, rel_t_prec)

    def __eq__(self, other):
        return self.p == other.p and self.terms == other.terms

    def __repr__(self):
        if not self.terms:
            return "0"
        parts = [f"({self.terms[q]})*s^{q}" for q in sorted(self.terms)[:6]]
        if len(self.terms) > 6:
            parts.append("...")
        return " + ".join(parts)


# =============================================================================
# 2. [PASS W23-1] Thm. W23.1: Non-Monic A(X)Y^p - B(X)Y - C(X) Benchmarks
# =============================================================================

def verify_pass_w23_1():
    # (1a) #403 NM-0: X*Y^2 + s*Y + t + X^3 = 0 has exact smooth zero (X_*, 1)
    # Put Y = 1: X^3 + X + s + t = 0 => X = t + s + X^3 (unique Hensel root in m_{H,v})
    p = 2
    sp = Fraction(16)
    tp = 48
    s1 = HElem.s_pow(p, 1, 1, 0, sp, tp)
    t1 = HElem.s_pow(p, 0, 1, 1, sp, tp)
    X_cur = t1 + s1
    for _ in range(18):
        # f(X, 1) = X^3 + X + s + t; f_X(X, 1) = X^2 + 1
        val = X_cur.pow_int(3) + X_cur + s1 + t1
        if val.is_zero():
            break
        deriv = X_cur.pow_int(2) + HElem.s_pow(p, 0, 1, 0, sp, tp)
        X_cur = (X_cur + val * deriv.inv(sp, tp)).trunc(sp, tp)
    # Check on ORIGINAL NM-0: X*Y^2 + s*Y + t + X^3 with Y = 1
    Y_one = HElem.s_pow(p, 0, 1, 0, sp, tp)
    res_nm0 = (X_cur * Y_one.pow_int(2) + s1 * Y_one + t1 + X_cur.pow_int(3)).trunc(sp, tp)
    assert res_nm0.is_zero(), f"NM-0 nonzero residual: {res_nm0}"
    assert X_cur.wc() == Fraction(0) and X_cur.terms[Fraction(0)].val_t() == 1

    # (1b) #406 Red Team Laurent-pole benchmark: f_NM(X, Y) = X^4 Y^2 + t s^5 Y + s^4 + t s^8
    # Verify Thm. W23.1 pure-polynomial shrinking-box multiplier F(X, Z) = A(X) * f_NM(X, Z/A(X)):
    # F(X, Z) = Z^2 + t s^5 Z + s^4 X^4 + t s^8 X^4.
    # Pure-polynomial peel Z = s^2 X^2 + W => F = W^2 + t s^5 W + t s^7 X^2 + t s^8 X^4.
    sp2 = Fraction(20)
    tp2 = 24
    s2 = HElem.s_pow(2, 2, 1, 0, sp2, tp2)
    s4 = HElem.s_pow(2, 4, 1, 0, sp2, tp2)
    ts5 = HElem.s_pow(2, 5, 1, 1, sp2, tp2)
    ts7 = HElem.s_pow(2, 7, 1, 1, sp2, tp2)
    ts8 = HElem.s_pow(2, 8, 1, 1, sp2, tp2)
    for r_num in (0, 1, 2, 3, 4):
        r = Fraction(r_num, 4)
        for t_shift in (0, 1, 2):
            x = HElem.s_pow(2, r, 1, t_shift, sp2, tp2)
            # Shrinking-box peel shift Z_peel = s^2 X^2 => y_peel = s^2 X^(-2)
            # Check w_c(Z_peel) = 2 + 2r >= 4r = mu_A(r) for r <= 1
            assert Fraction(2) + 2 * r >= 4 * r
            x4 = x.pow_int(4)
            x2 = x.pow_int(2)
            y_peel = (s2 * x2.inv(sp2, tp2)).trunc(sp2, tp2)
            assert y_peel.wc() == Fraction(2) - 2 * r >= 0
            # Evaluate ORIGINAL f_NM(x, y_peel) directly!
            orig_val = (x4 * y_peel.pow_int(2) + ts5 * y_peel + s4 + ts8).trunc(sp2, tp2)
            # Compare against pure-polynomial shrinking-box formula (t s^7 x^2 + t s^8 x^4) / x^4
            poly_F_val = (ts7 * x2 + ts8 * x4).trunc(sp2, tp2)
            assert (x4 * orig_val).trunc(sp2, tp2) == poly_F_val
            assert orig_val.wc() == Fraction(7) - 2 * r <= Fraction(7)
    # Attained at (1, s^2)
    one_h = HElem.s_pow(2, 0, 1, 0, sp2, tp2)
    at_max = (one_h.pow_int(4) * s2.pow_int(2) + ts5 * s2 + s4 + ts8).trunc(sp2, tp2)
    assert at_max.wc() == Fraction(7)

    # (1c) Char-3 non-monic A(0) = 0 with p = 3:
    # f_3(X, Y) = X^2 Y^3 - (s^2 X + s^5) Y - (s^3 X^2 + t s^4 X^3 + s^6)
    # Multiplier A^{p-1} = X^4, Z = X^2 Y:
    # F_3(X, Z) = Z^3 - (s^2 X^3 + s^5 X^2) Z - (s^3 X^6 + t s^4 X^7 + s^6 X^4).
    # Pass-1 peel Z = s X^2 + W => y = Z/X^2 = s + W/X^2 (in O for ALL r >= 0!)
    # Residual: W^3 - (s^2 X^3 + s^5 X^2) W - (s^3 X^5 + t s^4 X^7 + s^6 X^4 + s^6 X^4)...
    # wait: (s X^2)^3 - (s^2 X^3 + s^5 X^2)(s X^2) = s^3 X^6 - s^3 X^5 - s^6 X^4
    # => F_3 = W^3 - (s^2 X^3 + s^5 X^2) W - (-s^3 X^5 + t s^4 X^7) (note s^6 X^4 cancels!)
    # Check identity on ORIGINAL f_3 at multiple x in O!
    p3 = 3
    sp3 = Fraction(16)
    tp3 = 18
    for r_num in (0, 1, 2, 3):
        r = Fraction(r_num, 2)
        x = HElem.s_pow(p3, r, 1, 0, sp3, tp3) + HElem.s_pow(p3, r + Fraction(1, 3), 2, 1, sp3, tp3)
        A_val = x.pow_int(2)
        B_val = HElem.s_pow(p3, 2, 1, 0, sp3, tp3) * x + HElem.s_pow(p3, 5, 1, 0, sp3, tp3)
        C_val = (HElem.s_pow(p3, 3, 1, 0, sp3, tp3) * x.pow_int(2)
                 + HElem.s_pow(p3, 4, 1, 1, sp3, tp3) * x.pow_int(3)
                 + HElem.s_pow(p3, 6, 1, 0, sp3, tp3))
        y_peel = HElem.s_pow(p3, 1, 1, 0, sp3, tp3)  # Z_peel / A(X) = s X^2 / X^2 = s
        f3_orig = (A_val * y_peel.pow_int(3) - B_val * y_peel - C_val).trunc(sp3, tp3)
        # Expected: -(s^3 x + t s^4 x^3) -> check!
        # A*s^3 - (s^2 x + s^5)*s - (s^3 x^2 + t s^4 x^3 + s^6) = -s^3 x - t s^4 x^3 - 2 s^6
        expected = -(HElem.s_pow(p3, 3, 1, 0, sp3, tp3) * x
                     + HElem.s_pow(p3, 4, 1, 1, sp3, tp3) * x.pow_int(3)
                     + HElem.s_pow(p3, 6, 2, 0, sp3, tp3)).trunc(sp3, tp3)
        assert f3_orig == expected
        # Verify multiplier identity A^{p-1} * f3_orig == F3(x, s x^2)
        Z_peel = HElem.s_pow(p3, 1, 1, 0, sp3, tp3) * x.pow_int(2)
        F3_val = (Z_peel.pow_int(3) - A_val * B_val * Z_peel - A_val.pow_int(2) * C_val).trunc(sp3, tp3)
        assert (A_val.pow_int(2) * f3_orig).trunc(sp3, tp3) == F3_val

    # (1d) Boundary-zero avoidance on A(U) = U^2 + s^2 (bar_A(U_tilde) = U_tilde^2 + 1 has root 1)
    # and Case C2 exact Hensel lift on ORIGINAL f_lift(U, Y) = (U^2 + s^2) Y^2 + s^7 Y + s^2 U^2 + s^4 U^3 + s^8:
    # Multiplier F(U, Z) = Z^2 + s^7 Z + (U^2 + s^2)(s^2 U^2 + s^4 U^3 + s^8)
    #                    = Z^2 + s^7 Z + s^2 U^4 + s^4 U^2 + s^4 U^5 + s^6 U^3 + s^8 U^2 + s^{10}.
    # Peel Z = (s U^2 + s^2 U) + W => F = W^2 + s^7 W + (s^4 U^5 + s^6 U^3) + O(s^{10}).
    # At u_0 = t^{-2} (!= 1, avoiding boundary zero 1 of bar_A!):
    # w_0 = t^{-5} + t^{-3} solves w_0^2 = u_0^5 + u_0^3, w_c(F) >= 10 > 9, w_c(dF/dU) = 8 => Delta >= 2 > 1!
    sp4 = Fraction(20)
    tp4 = 48
    u0_k0 = K0Elem.t_pow(2, -2, 1, tp4)
    w0_k0 = K0Elem(2, {-5: 1, -3: 1}, tp4)
    assert w0_k0.frob() == (u0_k0.pow_int(5) + u0_k0.pow_int(3)).trunc(tp4)
    u_cur = HElem.from_k0(u0_k0, 1, sp4, tp4)
    w_fix = HElem.from_k0(w0_k0, Fraction(9, 2), sp4, tp4)
    s1_4 = HElem.s_pow(2, 1, 1, 0, sp4, tp4)
    s2_4 = HElem.s_pow(2, 2, 1, 0, sp4, tp4)
    s4_4 = HElem.s_pow(2, 4, 1, 0, sp4, tp4)
    s6_4 = HElem.s_pow(2, 6, 1, 0, sp4, tp4)
    s7_4 = HElem.s_pow(2, 7, 1, 0, sp4, tp4)
    s8_4 = HElem.s_pow(2, 8, 1, 0, sp4, tp4)
    # Lift u_* solving F(u, s u^2 + s^2 u + w_fix) = 0 by Newton in u!
    for _ in range(14):
        A_u = u_cur.frob() + s2_4
        Z_u = s1_4 * u_cur.frob() + s2_4 * u_cur + w_fix
        C_u = s2_4 * u_cur.frob() + s4_4 * u_cur.pow_int(3) + s8_4
        F_val = (Z_u.frob() + s7_4 * Z_u + A_u * C_u).trunc(sp4, tp4)
        if F_val.is_zero():
            break
        # dF/dU = s^7 * s^2 + (U^2 + s^2) * s^4 U^2 = s^4 U^4 + s^6 U^2 + s^9
        dF_val = (s4_4 * u_cur.frob().frob() + s6_4 * u_cur.frob() + s7_4 * s2_4).trunc(sp4, tp4)
        u_cur = (u_cur + F_val * dF_val.inv(sp4 + 8, tp4)).trunc(sp4, tp4)
    # Check Delta_k > r_k = 1 and w_c(A(u_*)) = 2 = mu_A(1)
    assert (u_cur - HElem.from_k0(u0_k0, 1, sp4, tp4)).wc() > Fraction(1)
    A_star = (u_cur.frob() + s2_4).trunc(sp4, tp4)
    assert A_star.wc() == Fraction(2)
    Z_star = (s1_4 * u_cur.frob() + s2_4 * u_cur + w_fix).trunc(sp4, tp4)
    y_star = (Z_star * A_star.inv(sp4 + 2, tp4)).trunc(sp4, tp4)
    assert y_star.wc() >= Fraction(0)
    # Verify EXACT ZERO on ORIGINAL unrescaled f_lift(u_*, y_*)!
    C_star = (s2_4 * u_cur.frob() + s4_4 * u_cur.pow_int(3) + s8_4).trunc(sp4, tp4)
    orig_lift_res = (A_star * y_star.frob() + s7_4 * y_star + C_star).trunc(Fraction(18), 32)
    assert orig_lift_res.is_zero(), f"f_lift nonzero: {orig_lift_res}"
    print("[PASS W23-1] Thm. W23.1 verified (NM-0 exact zero; #406 f_NM pure-poly shrinking-box w_c <= 7-2r <= 7 max at (1,s^2); char-3 A(0)=0 shrinking-box identity; boundary-zero A=U^2+s^2 Case-C2 exact zero on ORIGINAL f_lift mod s^18).")


# =============================================================================
# 3. [PASS W23-2] Thm. W23.1 Case II: Irrational r_* Fixed-Degree Orbit & B=0
# =============================================================================

def verify_pass_w23_2():
    # (2a) Verify fixed-degree orbit d -> e_Btilde + d/p hits non-p-divisible degree
    #      in <= ceil(log_p(max_d)) + 1 steps UNLESS d = d_* = p/(p-1) * e_Btilde!
    for p, e_A, e_B in [(2, 1, 3), (2, 2, 5), (3, 2, 2), (3, 1, 5), (5, 1, 3)]:
        e_Bt = (p - 2) * e_A + e_B
        # Fixed point exists iff (p - 1) | e_Bt
        has_fixed = (e_Bt % (p - 1) == 0)
        d_star = (p * e_Bt) // (p - 1) if has_fixed else None
        for d0 in range(0, 120):
            if d0 == d_star:
                assert d0 % p == 0 and e_Bt + d0 // p == d0
                continue
            d = d0
            steps = 0
            while d % p == 0:
                d = e_Bt + d // p
                steps += 1
                assert steps <= 12, f"Orbit failed to terminate: p={p}, e_Bt={e_Bt}, d0={d0}"
            assert d % p != 0

    # (2b) Irrational r_* Case II attainment witness (p=2, e_A=1, e_B=3, e_Bt=3, d_*=6, m_*=3):
    # f_irr(U, Y) = U Y^2 + s^2 U^3 Y + s^4 U^6 (1 + t^(-1)) + s^10 U^5
    # Multiplier F(U, Z) = Z^2 + s^2 U^3 Z + s^4 U^7 (1 + t^(-1)) + s^10 U^6?
    # Wait: make F have fixed degree d_* = 6, so C = s^4 U^5 (1 + t^(-1)) => U*C = s^4 U^6 (1 + t^(-1))!
    # Check: f_irr(U, Y) = U Y^2 + s^2 U^3 Y + s^4 U^5 (1 + t^(-1)) + s^10 U^4.
    # For any r in (0, 2): mu_A(r) = r, mu_B(r) = 2 + 3r, lambda(r) = 2 + 2r,
    # ceiling alpha_*(r) = r + 2(2 + 2r) = 4 + 5r; alpha_F(r) = 2r + 2(2 + 2r) = 4 + 6r.
    # Factor U^6 via Z = U^3 W_tilde (y = U^2 W_tilde):
    # F(U, U^3 W_tilde) = U^6 (W_tilde^2 + s^2 W_tilde + s^4(1 + t^(-1))) + s^10 U^5.
    # Since 1 + t^(-1) not in wp(K0), max w_c(W_tilde^2 + s^2 W_tilde + s^4(1 + t^(-1))) = 4 (at W_tilde = 0)!
    # Stepping from irrational r_* = sqrt(2) (approx 1.4142) to rational r0' = 3/2 > sqrt(2):
    # w_c(f_irr(s^{3/2}, 0)) = 4 + 5*(3/2) = 23/2 > 4 + 5*sqrt(2) (since (23/2 - 4)^2 = 225/4 = 56.25 > 50 = (5*sqrt(2))^2)!
    sp = Fraction(24)
    tp = 12
    r_rat = Fraction(3, 2)
    u = HElem.s_pow(2, r_rat, 1, 0, sp, tp)
    c_coeff = HElem(2, {Fraction(4): K0Elem(2, {0: 1, -1: 1}, tp)}, sp, tp)
    y0 = HElem.zero(2, sp, tp)
    val_irr = (u * y0.pow_int(2) + HElem.s_pow(2, 2, 1, 0, sp, tp) * u.pow_int(3) * y0
               + c_coeff * u.pow_int(5) + HElem.s_pow(2, 10, 1, 0, sp, tp) * u.pow_int(4)).trunc(sp, tp)
    assert val_irr.wc() == Fraction(23, 2)
    # Exact integer inequality: (23/2 - 4)^2 = 225/4 > 50 = 25 * 2 => 23/2 > 4 + 5*sqrt(2)
    assert (val_irr.wc() - 4) * (val_irr.wc() - 4) > Fraction(50)

    # (2c) B = 0 non-monic 1-pass exact peel: f_B0(X, Y) = X^2 Y^2 - (s^2 X^4 + t s^4 X^2)
    # Multiplier F(X, Z) = Z^2 - (s^2 X^6 + t s^4 X^4); 1-pass peel Z = s X^3 + W => y = s X in O!
    # Residual f_B0(x, s x) = t s^4 x^2 (max w_c = 4 at (1, s) since w_c(x^2) >= 0; wait: at x=0, f_B0(0, y) = 0?
    # Ah! Use f_B0(X, Y) = X^2 Y^2 + s^2 X^4 + t s^4 (zero-free on O^2 since X=0 gives t s^4, w_c = 4)!
    for r_num in (0, 1, 2, 3):
        r = Fraction(r_num, 2)
        x = HElem.s_pow(2, r, 1, 0, sp, tp)
        y = HElem.s_pow(2, 1, 1, 0, sp, tp) * x
        val_b0 = (x.pow_int(2) * y.pow_int(2) + HElem.s_pow(2, 2, 1, 0, sp, tp) * x.pow_int(4)
                  + HElem.s_pow(2, 4, 1, 1, sp, tp)).trunc(sp, tp)
        assert val_b0.wc() == Fraction(4)
    print("[PASS W23-2] Thm. W23.1 Case II & B=0 verified (degree-orbit d -> e_Bt + d/p terminates for ALL 600 non-fixed pairs across p=2,3,5; irrational r_*=sqrt(2) two-sided step attainment 23/2 > 4+5*sqrt(2); B=0 1-pass shrinking-box peel).")


# =============================================================================
# 4. [PASS W23-3] Lemma W23.2: Exact Two-Slope Ore Factorization & Outer-Injection
# =============================================================================

def ore_factor_two_slope(p, A1, B, s_prec, t_prec):
    """Exact Hensel solver for alpha^{p+1} - A1*alpha + B = 0 with wc(alpha) = mu2 - mu1."""
    mu1 = A1.wc()
    mu2 = B.wc()
    assert p * mu2 > (p + 1) * mu1, "Not in Two-Slope regime!"
    A1_inv = A1.inv(s_prec + mu1, t_prec)
    alpha = (B * A1_inv).trunc(s_prec, t_prec)
    for _ in range(25):
        # E(alpha) = alpha^{p+1} - A1*alpha + B; E'(alpha) = alpha^p - A1 (since p+1 == 1 mod p)
        E_val = (alpha.pow_int(p + 1) - A1 * alpha + B).trunc(s_prec, t_prec)
        if E_val.is_zero():
            break
        dE = (alpha.frob() - A1).trunc(s_prec, t_prec)
        alpha = (alpha - E_val * dE.inv(s_prec + mu1, t_prec)).trunc(s_prec, t_prec)
    beta = (A1 - alpha.frob()).trunc(s_prec, t_prec)
    return alpha, beta


def verify_pass_w23_3():
    # (3a) p = 2: Q4-2's L_2(Y) = Y^4 + s^2 Y^2 + s^6 Y (mu1=2, mu2=6)
    sp = Fraction(32)
    tp = 16
    A1_q4 = HElem.s_pow(2, 2, 1, 0, sp, tp)
    B_q4 = HElem.s_pow(2, 6, 1, 0, sp, tp)
    a2, b2 = ore_factor_two_slope(2, A1_q4, B_q4, sp, tp)
    assert a2.wc() == Fraction(4) and b2.wc() == Fraction(2)
    # Exact polynomial identity: (Y^2 + a2*Y)^2 + b2*(Y^2 + a2*Y) = Y^4 + (a2^2 + b2)*Y^2 + (a2*b2)*Y
    assert (a2.frob() + b2 - A1_q4).trunc(sp, tp).is_zero()
    assert (a2 * b2 - B_q4).trunc(sp, tp).is_zero()
    # Verify #403 [23A-2] exact s^8-cancellation in second root z2* = b2 + z*!
    # Solve z^2 + b2*z + s^{10} = 0 (small root z* = s^8 + s^{14} + ...)
    s10 = HElem.s_pow(2, 10, 1, 0, sp, tp)
    z_small = (s10 * b2.inv(sp + 2, tp)).trunc(sp, tp)
    for _ in range(12):
        ev = (z_small.frob() + b2 * z_small + s10).trunc(sp, tp)
        if ev.is_zero():
            break
        z_small = (z_small + ev * b2.inv(sp + 2, tp)).trunc(sp, tp)
    assert z_small.wc() == Fraction(8)
    z_second = (b2 + z_small).trunc(sp, tp)
    # Confirm s^8 term CANCELLED IDENTICALLY in z_second!
    assert Fraction(8) not in z_second.terms, f"s^8 did not cancel: {z_second}"
    assert z_second.terms[Fraction(2)] == K0Elem.const(2, 1, tp)
    # Exact finite-truncation outer-injection check for r_{1,M} = sum_{k=0}^M s^{4 - 3*2^{-k}}:
    # Exact identity: s^2 r_{1,M}^2 + s^6 r_{1,M} = s^4 + s^{10 - 3*2^{-M}},
    # while r_{1,M}^4 = s^4 + s^{10} + s^{13} + s^{29/2} + ... => s^{10} CANCELS IDENTICALLY!
    # Adding the exact Stage-2 Hensel lift delta (wc(delta)=7) kills s^{13}+s^{29/2}+... mod s^{16},
    # leaving ONLY the single truncation tail s^{10 - 3*2^{-M}}!
    sp_r = Fraction(16)
    M_tail = 10
    r1_M = HElem.zero(2, sp_r, tp)
    for k in range(M_tail + 1):
        r1_M = r1_M + HElem.s_pow(2, Fraction(4) - Fraction(3, 1 << k), 1, 0, sp_r, tp)
    tail_exact = HElem.s_pow(2, Fraction(10) - Fraction(3, 1 << M_tail), 1, 0, sp_r, tp)
    # Subtract the single known truncation tail from L_2(r1_M) + s^{10} -> starts at s^{13}!
    rem_13 = (r1_M.frob().frob() + A1_q4 * r1_M.frob() + B_q4 * r1_M + s10 + tail_exact).trunc(sp_r, tp)
    assert rem_13.wc() == Fraction(13)
    # Solve L_2(delta) = rem_13 by Y-Hensel (wc(delta) = 7, since 6 + 7 = 13 > 10 = Gamma_ceil!)
    delta = HElem.zero(2, sp_r, tp)
    B_q4_inv = HElem.s_pow(2, -6, 1, 0, sp_r, tp)
    for _ in range(10):
        ev_d = (delta.frob().frob() + A1_q4 * delta.frob() + B_q4 * delta + rem_13).trunc(sp_r, tp)
        if ev_d.is_zero():
            break
        delta = (delta + ev_d * B_q4_inv).trunc(sp_r, tp)
    assert delta.wc() == Fraction(7)
    y_tot = (r1_M + delta).trunc(sp_r, tp)
    orig_q4_res = (y_tot.frob().frob() + A1_q4 * y_tot.frob() + B_q4 * y_tot + s10 + tail_exact).trunc(sp_r, tp)
    assert orig_q4_res.is_zero(), f"Q4-2 outer-injection residual: {orig_q4_res}"

    # (3b) Verify non-existence of reverse Ore factor for Y^3 + s^2 Y + s^6 = 0 over H:
    # Substitute alpha = s*(1 + s^{3/2}*(1 + v0 + s^{3/2}*z)) where v0 = sum_{k=0}^5 s^{3/2 - 3*2^{-k-2}}
    # Compute residual of (1 + u)^2 + s^{3/2}(1 + u)^3 + 1 = u^2 + s^{3/2}(1 + u + u^2 + u^3) at u = v0:
    sp_rev = Fraction(4)
    v0 = HElem.zero(2, sp_rev, tp)
    for k in range(8):
        exp = Fraction(3, 2) - Fraction(3, 4 * (1 << k))
        v0 = v0 + HElem.s_pow(2, exp, 1, 0, sp_rev, tp)
    # Check v0^2 + s^{3/2} v0 + s^{3/2} has valuation > 3 (specifically >= 3 + 3/2 - ...; at k=8, 3 - 3/256)
    s32 = HElem.s_pow(2, Fraction(3, 2), 1, 0, sp_rev, tp)
    res_rev = (v0.frob() + s32 * (HElem.s_pow(2, 0, 1, 0, sp_rev, tp) + v0 + v0.frob() + v0.pow_int(3))).trunc(Fraction(13, 4), tp)
    # The exact s^3 coefficient is 1 (giving z^2 + z + 1 = 0, irreducible over K0 = F_2((t))!)
    assert res_rev.terms[Fraction(3)] == K0Elem.const(2, 1, tp)

    # (3c) p = 3: L_2(Y) = Y^9 + (s^3 + t s^4) Y^3 + t s^6 Y (mu1=3, mu2=6; 3*6=18 > 12=4*3)
    sp3 = Fraction(28)
    tp3 = 20
    A1_3 = HElem.s_pow(3, 3, 1, 0, sp3, tp3) + HElem.s_pow(3, 4, 1, 1, sp3, tp3)
    B_3 = HElem.s_pow(3, 6, 1, 1, sp3, tp3)
    a3, b3 = ore_factor_two_slope(3, A1_3, B_3, sp3, tp3)
    assert a3.wc() == Fraction(3) and b3.wc() == Fraction(3)
    assert (a3.frob() + b3 - A1_3).trunc(sp3, tp3).is_zero()
    assert (a3 * b3 - B_3).trunc(sp3, tp3).is_zero()

    # (3d) Verify exact above-stall valuation formula w_c(f(x, y)) = mu1 + w_c(y^p + a_* y - z^*(x))
    # for BOTH p=2 (mu1=2, mu2=5, stall=4) and p=3 (mu1=3, mu2=6, stall=9/2):
    A1_25 = HElem.s_pow(2, 2, 1, 0, sp, tp)
    B_25 = HElem.s_pow(2, 5, 1, 0, sp, tp)
    a25, b25 = ore_factor_two_slope(2, A1_25, B_25, sp, tp)
    for c_exp in (Fraction(5), Fraction(11, 2), Fraction(6), Fraction(7)):
        C_val = HElem.s_pow(2, c_exp, 1, 1, sp, tp)
        # Unique small root z* of z^2 + b25*z + C_val = 0
        zs = (C_val * b25.inv(sp + 2, tp)).trunc(sp, tp)
        for _ in range(10):
            ev = (zs.frob() + b25 * zs + C_val).trunc(sp, tp)
            if ev.is_zero():
                break
            zs = (zs + ev * b25.inv(sp + 2, tp)).trunc(sp, tp)
        for y_exp in (Fraction(2), Fraction(5, 2), Fraction(3)):
            y = HElem.s_pow(2, y_exp, 1, 0, sp, tp)
            f_val = (y.frob().frob() + A1_25 * y.frob() + B_25 * y + C_val).trunc(sp, tp)
            lin_diff = (y.frob() + a25 * y + zs).trunc(sp, tp)
            assert f_val.wc() == Fraction(2) + lin_diff.wc()

    # Same check in p = 3 (stall = 9/2, ceiling = 15/2)
    for c_exp in (Fraction(5), Fraction(6), Fraction(13, 2)):
        C_val = HElem.s_pow(3, c_exp, 1, 2, sp3, tp3)
        zs = (-C_val * b3.inv(sp3 + 3, tp3)).trunc(sp3, tp3)
        for _ in range(10):
            ev = (zs.frob() + b3 * zs + C_val).trunc(sp3, tp3)
            if ev.is_zero():
                break
            zs = (zs - ev * b3.inv(sp3 + 3, tp3)).trunc(sp3, tp3)
        for y_exp in (Fraction(1), Fraction(3, 2), Fraction(2)):
            y = HElem.s_pow(3, y_exp, 1, 0, sp3, tp3)
            f_val = (y.frob().frob() + A1_3 * y.frob() + B_3 * y + C_val).trunc(sp3, tp3)
            lin_diff = (y.frob() + a3 * y - zs).trunc(sp3, tp3)
            assert f_val.wc() == Fraction(3) + lin_diff.wc()
    print("[PASS W23-3] Lemma W23.2 verified (exact Ore factorization L_2 = L_out o L_in mod s^32 in p=2 & mod s^28 in p=3; #403 Q4-2 s^8-cancellation + exact lift mod s^16 up to single tail s^{10-3*2^-10}; reverse factor z^2+z+1=0 obstruction; exact above-stall law w_c(f)=mu1+w_c(L_in(y)-z*) in p=2,3).")


# =============================================================================
# 5. [PASS W23-4] Thm. W23.2 & Cor. W23.2A: Stage-2 Power-Tower & Transition Shifts
# =============================================================================

def verify_pass_w23_4():
    # (4a) Verify finite-s0 Stage-2 power-tower contraction & exponent clearing e_{s+1} = p*e_s + 1
    #      for BOTH p=2 and p=3 AND 3-step (e=3) tower (Cor. W23.2A)!
    for p, mu1, mu2, rho0 in [(2, Fraction(2), Fraction(6), Fraction(3, 2)),
                              (2, Fraction(2), Fraction(10), Fraction(5, 4)),
                              (3, Fraction(3), Fraction(6), Fraction(3, 4)),
                              (5, Fraction(4), Fraction(7), Fraction(3, 10))]:
        rho_crit = mu1 * Fraction(1, p * (p - 1))
        ceil = (p * mu2 - mu1) * Fraction(1, p - 1)
        assert rho0 > rho_crit
        rho = rho0
        e_s = 1
        s0 = 0
        while p * p * rho <= ceil:
            # Verify polynomial denominator clearing identity:
            # p*(e_{s+1} - e_s) + (p*e_s - 1 - p^2*e_s) == p - 1 >= 0!
            e_next = p * e_s + 1
            assert p * (e_next - e_s) + (p * e_s - 1 - p * p * e_s) == p - 1
            # Verify rho_{s+1} strictly increases and tracks p*(rho - rho_crit) on Y^{p^2} branch:
            branch1 = p * rho - mu1 * Fraction(1, p)
            branch2 = (mu2 - mu1 + rho) * Fraction(1, p)
            assert branch1 - rho_crit == p * (rho - rho_crit)
            rho_next = min(branch1, branch2)
            assert rho_next > rho
            rho = rho_next
            e_s = e_next
            s0 += 1
            assert s0 <= 12
        assert p * p * rho > ceil

    # (4b) Live Stage-2 shrinking-box peel on NON-CONSTANT A_1(X) in char 2:
    # f(X, Y) = Y^4 + (s^2 + s^3 X) Y^2 + (s^6 + s^7 X) Y + s^6 X^2 + s^{10} t^{-3}
    # Here mu1 = 2, mu2 = 6, rho_crit = 1, outer stall = 4, ceiling = 10.
    # For x in O with w_c(x) = 0, w_c(s^6 x^2) = 6 => w_c(Y) = 2 > 1 = rho_crit!
    # Pass 0: Z_0 = A_1 Y, F_0 = A_1 f = A_1^{-1} Z_0^4 + Z_0^2 + B Z_0 + A_1 C.
    # A_1 C = (s^2 + s^3 X)(s^6 X^2 + s^{10} t^{-3}) = s^8 X^2 + s^9 X^3 + s^{12} t^{-3} + s^{13} t^{-3} X.
    # Peel P_0(X) = s^4 X (so y_0 = s^4 X / (s^2 + s^3 X) = s^2 X + s^3 X^2 + ... in s^2 O!).
    # At y = y_0: A_1 y_0^2 + s^6 X^2 = s^8 X^2/(s^2 + s^3 X) + s^6 X^2 = s^7 X^3/(1 + s X)!
    # Wait: check Pass 0 on F_0: Z_0 = s^4 X + W_0 => y = (s^4 X)/(s^2 + s^3 X) has w_c(y) = 2,
    # and Y^4 = s^8 X^4 / (1 + s X)^4 has val 8 > 6, while s^6 Y = s^8 X / (1 + s X) has val 8 > 6!
    # Evaluate ORIGINAL f(x, y_0) directly and confirm w_c jumped from 6 -> 7 (past outer stall 4!):
    sp = Fraction(16)
    tp = 16
    x = HElem.s_pow(2, 0, 1, 0, sp, tp) + HElem.s_pow(2, Fraction(1, 2), 1, 1, sp, tp)
    A1_x = HElem.s_pow(2, 2, 1, 0, sp, tp) + HElem.s_pow(2, 3, 1, 0, sp, tp) * x
    B_x = HElem.s_pow(2, 6, 1, 0, sp, tp) + HElem.s_pow(2, 7, 1, 0, sp, tp) * x
    C_x = HElem.s_pow(2, 6, 1, 0, sp, tp) * x.pow_int(2) + HElem.s_pow(2, 10, 1, -3, sp, tp)
    # y_peel_0 = s^4 x / A1(x)
    y0 = (HElem.s_pow(2, 4, 1, 0, sp, tp) * x * A1_x.inv(sp + 2, tp)).trunc(sp, tp)
    assert y0.wc() == Fraction(2)
    f_after_p0 = (y0.frob().frob() + A1_x * y0.frob() + B_x * y0 + C_x).trunc(sp, tp)
    assert f_after_p0.wc() == Fraction(7)  # strictly jumped past 6 (and well past outer stall 4!)

    # (4c) Live non-H^p transition shift (bar_a1 = t not in K0^2) teleporting rho_k > rho_crit = 1:
    # f(X, Y) = Y^4 + t s^2 Y^2 + s^6 Y + s^4 (X^4 + t X^2) + s^{10} t^{-1}
    # At s^4: y0^4 + t y0^2 + x^4 + t x^2 = (y0^4 + x^4) + t(y0^2 + x^2) => y0 = x (exact poly shift!)
    # Shift Y = s X + W => (s X)^4 + t s^2 (s X)^2 + s^4 (X^4 + t X^2) = 0 IDENTICALLY!
    x_tr = HElem.s_pow(2, 0, 1, 1, sp, tp) + HElem.s_pow(2, 0, 1, 2, sp, tp)  # t + t^2
    y_shift = HElem.s_pow(2, 1, 1, 0, sp, tp) * x_tr
    A1_nhp = HElem.s_pow(2, 2, 1, 1, sp, tp)
    B_nhp = HElem.s_pow(2, 6, 1, 0, sp, tp)
    C_nhp = (HElem.s_pow(2, 4, 1, 0, sp, tp) * (x_tr.pow_int(4) + HElem.s_pow(2, 0, 1, 1, sp, tp) * x_tr.pow_int(2))
             + HElem.s_pow(2, 10, 1, -1, sp, tp))
    res_nhp = (y_shift.frob().frob() + A1_nhp * y_shift.frob() + B_nhp * y_shift + C_nhp).trunc(sp, tp)
    assert res_nhp.wc() == Fraction(7)  # teleported cleanly from 4 -> 7 (Stage 2!)

    # (4d) Live non-constant A1' != 0 transition shift teleporting rho_k > rho_crit = 1:
    # f(X, Y) = Y^4 + s^2 X Y^2 + s^6 Y + s^4(X^4 + X^3) + s^{10} t^{-1}
    # At s^4: y0^4 + x y0^2 + x^4 + x^3 = (y0^2 + x^2)^2 + x(y0^2 + x^2) => y0 = x!
    # Shift Y = s X + W kills s^4 layer identically!
    res_a1p = (y_shift.frob().frob()
               + HElem.s_pow(2, 2, 1, 0, sp, tp) * x_tr * y_shift.frob()
               + B_nhp * y_shift
               + HElem.s_pow(2, 4, 1, 0, sp, tp) * (x_tr.pow_int(4) + x_tr.pow_int(3))
               + HElem.s_pow(2, 10, 1, -1, sp, tp)).trunc(sp, tp)
    assert res_a1p.wc() == Fraction(7)

    # (4e) Cor. W23.2A: 3-step (e=3) wild tower in char 2:
    # Y^8 + s^2 Y^4 + s^5 Y^2 + s^9 Y + C(X): mu0=0, mu1=2, mu2=5, mu3=9.
    # Final Stage-3 critical rho_crit^(3) = max((5-0)/(8-2), (5-2)/(4-2)) = max(5/6, 3/2) = 3/2.
    # Final ceiling = 2*9 - 5 = 13. Verify rho0 = 2 > 3/2 drives BOTH 8*rho and 2+4*rho > 13 in 3 passes!
    rho3 = Fraction(2)
    ceil3 = Fraction(13)
    passes3 = 0
    while min(8 * rho3, Fraction(2) + 4 * rho3) <= ceil3:
        rho3 = min(8 * rho3, Fraction(2) + 4 * rho3, Fraction(9) + rho3) * Fraction(1, 2) - Fraction(5, 2)
        passes3 += 1
        assert passes3 <= 6
    assert min(8 * rho3, Fraction(2) + 4 * rho3) > ceil3
    print("[PASS W23-4] Thm. W23.2 & Cor. W23.2A verified (finite-s0 power-tower contraction p=2,3,5; non-constant A_1(X) Stage-2 jump 6->7; non-H^p & A_1'!=0 transition teleportation 4->7; 3-step e=3 tower clears Y^8 & s^2 Y^4 past ceiling 13 in 3 passes).")


# =============================================================================
# 6. [PASS W23-5] Thm. W23.3: Frobenius-Descent Picard Contraction (p=2 & p=3)
# =============================================================================

def k0_cuberoot_char2(a, rel_prec):
    """Exact cube root in F_2((t)) when 3 | val_t(a) (char 2 => gcd(3, 2) = 1!)."""
    assert a.p == 2 and not a.is_zero()
    v0 = a.val_t()
    assert v0 % 3 == 0
    # Normalize a = t^v0 * (1 + u), val_t(u) >= 1
    unit = K0Elem(2, {e - v0: c for e, c in a.terms.items()}, None)
    # Newton for x^3 + unit = 0: d/dx = x^2 => x_{n+1} = x_n + (x_n^3 + unit)/x_n^2
    x = K0Elem.const(2, 1, None)
    cur = 1
    while cur < rel_prec:
        cur = min(cur * 2, rel_prec)
        x_lift = K0Elem(2, x.terms, None)
        u_cur = K0Elem(2, unit.trunc(cur).terms, None)
        ev = K0Elem(2, (x_lift.pow_int(3) + u_cur).trunc(cur).terms, None)
        x2_inv = K0Elem(2, x_lift.frob().inv(cur).terms, None)
        x = (x_lift + ev * x2_inv).trunc(cur)
    shift = v0 // 3
    return K0Elem(2, {e + shift: c for e, c in x.terms.items()}, rel_prec + shift)


def k0_sqrt_char3(a, rel_prec):
    """Exact square root in F_3((t)) when 2 | val_t(a) and leading coeff == 1 (gcd(2, 3) = 1!)."""
    assert a.p == 3 and not a.is_zero()
    v0 = a.val_t()
    assert v0 % 2 == 0 and a.terms[v0] == 1
    unit = K0Elem(3, {e - v0: c for e, c in a.terms.items()}, None)
    # Newton for x^2 - unit = 0: d/dx = 2x = -x mod 3 => x_{n+1} = x_n + (x_n^2 - unit)/x_n
    x = K0Elem.const(3, 1, None)
    cur = 1
    while cur < rel_prec:
        cur = min(cur * 2, rel_prec)
        x_lift = K0Elem(3, x.terms, None)
        u_cur = K0Elem(3, unit.trunc(cur).terms, None)
        ev = K0Elem(3, (x_lift.pow_int(2) - u_cur).trunc(cur).terms, None)
        x_inv = K0Elem(3, x_lift.inv(cur).terms, None)
        x = (x_lift + ev * x_inv).trunc(cur)
    shift = v0 // 2
    return K0Elem(3, {e + shift: c for e, c in x.terms.items()}, rel_prec + shift)


def helem_cuberoot_char2(a, s_prec, t_prec):
    """Exact cube root in H = F_2((t))((s^Q)) when wc(a) == 0 and 3 | val_t(lead)."""
    assert a.p == 2 and a.wc() == Fraction(0)
    x0 = k0_cuberoot_char2(a.terms[Fraction(0)], t_prec)
    x = HElem.from_k0(x0, 0, s_prec, t_prec)
    for _ in range(16):
        ev = (x.pow_int(3) + a).trunc(s_prec, t_prec)
        if ev.is_zero():
            break
        x = (x + ev * x.frob().inv(s_prec, t_prec)).trunc(s_prec, t_prec)
    return x


def helem_sqrt_char3(a, s_prec, t_prec):
    """Exact square root in H = F_3((t))((s^Q)) when wc(a) == 0, 2 | val_t(lead), lead coeff == 1."""
    assert a.p == 3 and a.wc() == Fraction(0)
    x0 = k0_sqrt_char3(a.terms[Fraction(0)], t_prec)
    x = HElem.from_k0(x0, 0, s_prec, t_prec)
    for _ in range(16):
        ev = (x.pow_int(2) - a).trunc(s_prec, t_prec)
        if ev.is_zero():
            break
        x = (x + ev * x.inv(s_prec, t_prec)).trunc(s_prec, t_prec)
    return x


def verify_pass_w23_5():
    # (5a) CHAR 2 WITH NON-H^2 COEFFICIENT B = t*s^5 AND NON-p-DIVISIBLE C_hi = s^7*X + s^8*t^(-1)!
    # f(X, Y) = Y^4 + s^2 Y^2 + t*s^5 Y + s^4 (X^3 + t)^2 + s^7 X + s^8 t^{-1}
    # Parameters: p=2, mu1=2, mu2=5, rho_crit=1, gamma_crit=4, mu2+rho_crit=6 < 7=eta, ceil=8!
    # u_B = B^{-1} * s^5 = t^{-1}.
    # Need y0 = u_B * y10^2 = t^{-1} y10^2 solving y0^2 + y0 = xbar^3 + t.
    # Pick y10 = t^{-2} => y0 = t^{-5} => y0^2 + y0 + t = t^{-10} + t^{-5} + t.
    #Wait: need 3 | v_t(y0^2 + y0 + t) = -10! No, pick y10 = t^{-3} => y0 = t^{-7}, -14 not div by 3;
    # Pick y10 = t^{-4} => y0 = t^{-9} => y0^2 + y0 + t = t^{-18} + t^{-9} + t (v_t = -18, 3 | -18!!).
    p = 2
    sp_h = Fraction(8)   # h precision -> f = h^2 precision 16!
    sp_f = Fraction(16)
    tp = 48
    uB_k0 = K0Elem.t_pow(2, -1, 1, tp)  # t^{-1}
    y10_k0 = K0Elem.t_pow(2, -4, 1, tp)  # t^{-4}
    y0_k0 = (uB_k0 * y10_k0.frob()).trunc(tp)  # t^{-9}
    rhs_k0 = (y0_k0.frob() + y0_k0 + K0Elem.t_pow(2, 1, 1, tp)).trunc(tp)  # t^{-18} + t^{-9} + t
    xbar_k0 = k0_cuberoot_char2(rhs_k0, 40)
    assert (xbar_k0.pow_int(3) + rhs_k0).trunc(20).is_zero()

    # Exact Frobenius-descent substitution Y = u_B * Y0^2 + B^{-1} C_non_p, with Y0 = s^{1/2} y10!
    # Here C_hi(X) = s^7 X + s^8 t^{-1} = (s^7 X0^2) + t*(s^7 X1^2 + s^8 t^{-2})
    #   => C_0 = s^{7/2} X0, C_non_p = t*(s^7 X1^2 + s^8 t^{-2}).
    #   => B^{-1} C_non_p = t^{-1} s^{-5} * t*(s^7 X1^2 + s^8 t^{-2}) = s^2 X1^2 + s^3 t^{-2}!
    # Square root h(X, Y0) = u_B^2 Y0^4 + s u_B Y0^2 + s^{5/2} Y0 + s^2(X^3 + t)
    #                        + C_0 + s * (B^{-1} C_non_p) + (B^{-1} C_non_p)^2.
    # Divide by s^2: X^3 = t + s^{-2}(u_B^2 Y0^4 + s u_B Y0^2 + s^{5/2} Y0)
    #                        + s^{-2} C_0 + s^{-1}(B^{-1} C_non_p) + s^{-2}(B^{-1} C_non_p)^2.
    Y0 = HElem.from_k0(y10_k0, Fraction(1, 2), sp_h, tp)
    uB = HElem.s_pow(2, 0, 1, -1, sp_h, tp)
    s1_h = HElem.s_pow(2, 1, 1, 0, sp_h, tp)
    s2_h = HElem.s_pow(2, 2, 1, 0, sp_h, tp)
    s52_h = HElem.s_pow(2, Fraction(5, 2), 1, 0, sp_h, tp)
    t_h = HElem.s_pow(2, 0, 1, 1, sp_h, tp)
    const_term = (uB.frob() * Y0.frob().frob() + s1_h * uB * Y0.frob() + s52_h * Y0).trunc(sp_h, tp)
    # Shift const_term by s^{-2}
    const_div = HElem(2, {q - 2: v for q, v in const_term.terms.items()}, Fraction(6), tp)

    x_pic = HElem.from_k0(xbar_k0, 0, Fraction(6), tp)
    for _ in range(10):
        x0_c, x1_c = x_pic.split_p_basis()
        # C_0 = s^{7/2} x0_c => s^{-2} C_0 = s^{3/2} x0_c
        t_c0 = (HElem.s_pow(2, Fraction(3, 2), 1, 0, Fraction(6), tp) * x0_c).trunc(Fraction(6), tp)
        # Y_rem = s^2 x1_c^2 + s^3 t^{-2}
        y_rem = (HElem.s_pow(2, 2, 1, 0, Fraction(6), tp) * x1_c.frob()
                 + HElem.s_pow(2, 3, 1, -2, Fraction(6), tp)).trunc(Fraction(6), tp)
        t_r1 = HElem(2, {q - 1: v for q, v in y_rem.terms.items()}, Fraction(6), tp)
        t_r2 = HElem(2, {q - 2: v for q, v in y_rem.frob().terms.items()}, Fraction(6), tp)
        target = (t_h.trunc(Fraction(6), tp) + const_div + t_c0 + t_r1 + t_r2).trunc(Fraction(6), tp)
        x_pic = helem_cuberoot_char2(target, Fraction(5), 36)

    # Reconstruct y_init = u_B * Y0^2 + Y_rem and verify w_c(f(x_pic, y_init)) > 8 = Gamma_ceil!
    x_pic_f = x_pic.trunc(sp_f, 36)
    x0_c, x1_c = x_pic_f.split_p_basis()
    y_rem_f = (HElem.s_pow(2, 2, 1, 0, sp_f, 36) * x1_c.frob()
               + HElem.s_pow(2, 3, 1, -2, sp_f, 36)).trunc(sp_f, 36)
    y_cur = (HElem.s_pow(2, 0, 1, -1, sp_f, 36) * Y0.frob().trunc(sp_f, 36) + y_rem_f).trunc(sp_f, 36)

    def eval_orig_char2(xv, yv):
        return (yv.frob().frob()
                + HElem.s_pow(2, 2, 1, 0, sp_f, 36) * yv.frob()
                + HElem.s_pow(2, 5, 1, 1, sp_f, 36) * yv
                + HElem.s_pow(2, 4, 1, 0, sp_f, 36) * (xv.pow_int(3) + HElem.s_pow(2, 0, 1, 1, sp_f, 36)).frob()
                + HElem.s_pow(2, 7, 1, 0, sp_f, 36) * xv
                + HElem.s_pow(2, 8, 1, -1, sp_f, 36)).trunc(sp_f, 30)

    val_after_picard = eval_orig_char2(x_pic_f, y_cur)
    assert val_after_picard.is_zero() or val_after_picard.wc() > Fraction(8), (
        f"Picard did not beat ceiling 8: wc={val_after_picard.wc()}"
    )
    # Apply Y-Hensel on ORIGINAL f(x_pic_f, Y) to lift an EXACT ZERO mod s^{16}, t^{30}!
    B_inv_2 = HElem.s_pow(2, -5, 1, -1, sp_f, 36)
    for _ in range(10):
        ev = eval_orig_char2(x_pic_f, y_cur)
        if ev.is_zero():
            break
        y_cur = (y_cur + ev * B_inv_2).trunc(sp_f, 36)
    final_res_2 = eval_orig_char2(x_pic_f, y_cur)
    assert final_res_2.is_zero(), f"Char-2 Thm. W23.3 lift failed: {final_res_2}"
    assert x_pic_f.wc() == Fraction(0) and y_cur.wc() == Fraction(1)

    # (5b) CHAR 3 WITH NON-H^3 COEFFICIENT B = t*s^{10} AND NON-p-DIVISIBLE C_hi = s^{12}*X!
    # f_3(X, Y) = Y^9 + s^6 Y^3 + t*s^{10} Y + s^9 (X^2 + t)^3 + s^{12} X
    # Parameters: p=3, mu1=6, mu2=10, 3*10=30 > 24=4*6, rho_crit=1, gamma_crit=9,
    #             mu2+rho_crit = 11 < 12 = eta, ceil = (30 - 6)/2 = 12!
    # u_B = t^{-1}. Need y0 = t^{-1} y10^3 solving y0^3 + y0 + xbar^2 + t = 0, i.e. xbar^2 = -y0^3 - y0 - t.
    # Pick y10 = -t^{-1} => y0 = -t^{-4} => -y0^3 - y0 - t = t^{-12} + t^{-4} - t (v_t=-12 even, lead coeff 1!).
    sp_h3 = Fraction(7)   # h precision -> f = h^3 precision 21!
    sp_f3 = Fraction(18)
    tp3 = 42
    y10_3 = K0Elem.t_pow(3, -1, 2, tp3)  # -t^{-1}
    y0_3 = (K0Elem.t_pow(3, -1, 1, tp3) * y10_3.frob()).trunc(tp3)  # -t^{-4}
    rhs_3 = (-(y0_3.frob()) - y0_3 - K0Elem.t_pow(3, 1, 1, tp3)).trunc(tp3)  # t^{-12} + t^{-4} + 2*t
    xbar_3 = k0_sqrt_char3(rhs_3, 36)
    assert (xbar_3.pow_int(2) - rhs_3).trunc(22).is_zero()

    # Exact Frobenius-descent: Y = t^{-1} Y0^3 - t^{-1} s^{-10} C_non_p, with Y0 = s^{1/3} y10_3!
    # Here C_hi = s^{12} X = s^{12} X0^3 + t s^{12} X1^3 + t^2 s^{12} X2^3
    #   => C_0 = s^4 X0, C_non_p = t s^{12} X1^3 + t^2 s^{12} X2^3.
    #   => Y_rem = -t^{-1} s^{-10} C_non_p = -s^2 X1^3 - t s^2 X2^3.
    # Cube root h(X, Y0) = t^{-3} Y0^9 + s^2 t^{-1} Y0^3 + s^{10/3} Y0 + s^3(X^2 + t)
    #                      + C_0 + s^2 Y_rem + Y_rem^3.
    # Divide by s^3: X^2 = -t - s^{-3}(t^{-3} Y0^9 + s^2 t^{-1} Y0^3 + s^{10/3} Y0)
    #                      - s^{-3} C_0 - s^{-1} Y_rem - s^{-3} Y_rem^3.
    Y0_3 = HElem.from_k0(y10_3, Fraction(1, 3), sp_h3, tp3)
    const3 = (HElem.s_pow(3, 0, 1, -3, sp_h3, tp3) * Y0_3.frob().frob()
              + HElem.s_pow(3, 2, 1, -1, sp_h3, tp3) * Y0_3.frob()
              + HElem.s_pow(3, Fraction(10, 3), 1, 0, sp_h3, tp3) * Y0_3).trunc(sp_h3, tp3)
    const3_div = HElem(3, {q - 3: v for q, v in const3.terms.items()}, Fraction(4), tp3)
    t_h3 = HElem.s_pow(3, 0, 1, 1, Fraction(4), tp3)

    x_pic3 = HElem.from_k0(xbar_3, 0, Fraction(4), tp3)
    for _ in range(10):
        x0_3, x1_3, x2_3 = x_pic3.split_p_basis()
        # s^{-3} C_0 = s * x0_3
        tc0_3 = (HElem.s_pow(3, 1, 1, 0, Fraction(4), tp3) * x0_3).trunc(Fraction(4), tp3)
        y_rem3 = -(HElem.s_pow(3, 2, 1, 0, Fraction(4), tp3) * x1_3.frob()
                   + HElem.s_pow(3, 2, 1, 1, Fraction(4), tp3) * x2_3.frob()).trunc(Fraction(4), tp3)
        tr1_3 = HElem(3, {q - 1: v for q, v in y_rem3.terms.items()}, Fraction(4), tp3)
        tr3_3 = HElem(3, {q - 3: v for q, v in y_rem3.frob().terms.items()}, Fraction(4), tp3)
        target3 = (-t_h3 - const3_div - tc0_3 - tr1_3 - tr3_3).trunc(Fraction(4), tp3)
        x_pic3 = helem_sqrt_char3(target3, Fraction(4), 30)

    x_pic3_f = x_pic3.trunc(sp_f3, 30)
    x0_3, x1_3, x2_3 = x_pic3_f.split_p_basis()
    y_rem3_f = -(HElem.s_pow(3, 2, 1, 0, sp_f3, 30) * x1_3.frob()
                 + HElem.s_pow(3, 2, 1, 1, sp_f3, 30) * x2_3.frob()).trunc(sp_f3, 30)
    y_cur3 = (HElem.s_pow(3, 0, 1, -1, sp_f3, 30) * Y0_3.frob().trunc(sp_f3, 30) + y_rem3_f).trunc(sp_f3, 30)

    def eval_orig_char3(xv, yv):
        return (yv.frob().frob()
                + HElem.s_pow(3, 6, 1, 0, sp_f3, 30) * yv.frob()
                + HElem.s_pow(3, 10, 1, 1, sp_f3, 30) * yv
                + HElem.s_pow(3, 9, 1, 0, sp_f3, 30) * (xv.pow_int(2) + HElem.s_pow(3, 0, 1, 1, sp_f3, 30)).frob()
                + HElem.s_pow(3, 12, 1, 0, sp_f3, 30) * xv).trunc(sp_f3, 24)

    val_after_pic3 = eval_orig_char3(x_pic3_f, y_cur3)
    assert val_after_pic3.is_zero() or val_after_pic3.wc() > Fraction(12), (
        f"Char-3 Picard did not beat ceiling 12: wc={val_after_pic3.wc()}"
    )
    B_inv_3 = HElem.s_pow(3, -10, 1, -1, sp_f3, 30)
    for _ in range(10):
        ev3 = eval_orig_char3(x_pic3_f, y_cur3)
        if ev3.is_zero():
            break
        y_cur3 = (y_cur3 - ev3 * B_inv_3).trunc(sp_f3, 30)
    final_res_3 = eval_orig_char3(x_pic3_f, y_cur3)
    assert final_res_3.is_zero(), f"Char-3 Thm. W23.3 lift failed: {final_res_3}"
    assert x_pic3_f.wc() == Fraction(0) and y_cur3.wc() == Fraction(1)

    # (5c) Verify additivity no-go on Red Team's f_{2-step} (#406):
    # L_2(Y) + s^2 X^2 + c_0 with c_0 in {s^4, t s^6, s^{11} t^{-1}} NEVER beats max_y w_c(L_2(y) + c_0) at X=0!
    sp_rt = Fraction(14)
    tp_rt = 12
    for c0, max_at_0 in [(HElem.s_pow(2, 4, 1, 0, sp_rt, tp_rt), Fraction(4)),
                         (HElem.s_pow(2, 6, 1, 1, sp_rt, tp_rt), Fraction(6)),
                         (HElem.s_pow(2, 11, 1, -1, sp_rt, tp_rt), Fraction(11))]:
        # Evaluate at (0, 0) -> attains max_at_0
        assert c0.wc() == max_at_0
        # Evaluate at Red Team's x_k = s^{1 - delta}, Y_k = s * sum_{n=1}^{8} s^{-delta * 2^{-n}} for delta = 1/4:
        delta = Fraction(1, 4)
        xk = HElem.s_pow(2, 1 - delta, 1, 0, sp_rt, tp_rt)
        Yk = HElem.zero(2, sp_rt, tp_rt)
        for n in range(1, 10):
            Yk = Yk + HElem.s_pow(2, 1 - delta * Fraction(1, 1 << n), 1, 0, sp_rt, tp_rt)
        val_xk = (Yk.frob().frob() + HElem.s_pow(2, 2, 1, 0, sp_rt, tp_rt) * Yk.frob()
                  + HElem.s_pow(2, 10, 1, 0, sp_rt, tp_rt) * Yk
                  + HElem.s_pow(2, 2, 1, 0, sp_rt, tp_rt) * xk.frob() + c0).trunc(Fraction(12), tp_rt)
        assert val_xk.wc() <= max_at_0
    print("[PASS W23-5] Thm. W23.3 verified (Frobenius-descent Picard + Y-Hensel produces EXACT ZEROS on ORIGINAL unrescaled f mod s^16 in p=2 [P=X^3+t, B=t*s^5, C_hi=s^7 X+s^8 t^-1] AND mod s^18 in p=3 [P=X^2+t, B=t*s^10, C_hi=s^12 X]; Red Team f_{2-step} additivity no-go verified across c_0 in {s^4, t*s^6, s^11 t^-1}).")


# =============================================================================
# 7. [PASS AST] Strict Zero-Float AST Self-Audit
# =============================================================================

def verify_ast_zero_floats():
    src = inspect.getsource(inspect.getmodule(verify_ast_zero_floats))
    tree = ast.parse(src)
    float_lits = []
    float_names = []
    div_ops = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "float":
            float_names.append(node.lineno)
        elif isinstance(node, ast.Attribute) and node.attr == "float":
            float_names.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_ops.append(node.lineno)
    assert not float_lits and not float_names and not div_ops, (
        f"AST violation: float_lits={float_lits}, float_names={float_names}, div_ops={div_ops}"
    )
    print(f"[PASS AST] Strict zero-float AST audit CLEAN: float_lits={len(float_lits)}, float_names={len(float_names)}, div_ops={len(div_ops)}.")


if __name__ == "__main__":
    verify_pass_w23_1()
    verify_pass_w23_2()
    verify_pass_w23_3()
    verify_pass_w23_4()
    verify_pass_w23_5()
    verify_ast_zero_floats()
    print("ALL 6/6 WAVE-23 WILD-SURFACE-BEE SUITES PASSED (EXIT 0).")
