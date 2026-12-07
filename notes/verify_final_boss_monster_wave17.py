#!/usr/bin/env python3
"""
Exact Zero-Float Verification Companion for Wave 17 ("Operation Final Boss"):
  1. [PASS 1] Lemma W17.1 (Clean Sign-Splitting of F_m'' at Depth 3 via 0^--Contraction)
              & Thm. W17.1 Base B(0) (q-orbit cancellation vs. finite-coset lock + F_q period-p witness)
  2. [PASS 2] Thm. W17.1 Core Engine: Exact polynomial identity S(T) = -(T-1)^{p-1} - (T-1)^{p-2}
              and p-step iteration identity killing c_d in F_q for ALL primes p in {2, 3, 5, 7}
              and ALL 1 <= d <= p - 1 (both over F_p and F_{p^2})
  3. [PASS 3] Thms. W17.1-W17.3: Unconditional Depth-3 (P1-D3) forward-q-chain downward peeling
              on C_8-Witt (p=2), D_{16} (p=2), C_{27}-Witt (p=3), Wild-t-inertia K_1/F_2((t)),
              plus Diagonal Series D^* transcendence check (#272 Thm. 17C.1(2))
  4. [PASS 4] Thm. W17.4 (Char 2): Crushing #272 V_trans^{++} AND All-Automorphism-Locked
              Ordinal-(omega+1) Anisotropic-Base V_deep^{++} via Ordinal-Aware Complete-DVR Compression
  5. [PASS 5] Thm. W17.4 (Char 3): Crushing Strongly Negative Non-Additive Ordinal-(omega+1)
              Anisotropic-Base 4-Fold V_{na-deep}^{++} via Ordinal-Aware Dominant-Root Hasse-Taylor
  6. [PASS 6] Strict AST Zero-Float Gate (0 float literals, 0 float() calls, 0 '/' operators)

STRICT ZERO-FLOAT DISCIPLINE: Only exact int, Fraction, finite-field, Laurent, and Hahn arithmetic.
Run with: /opt/homebrew/bin/python3 -W error notes/verify_final_boss_monster_wave17.py
"""

import ast
from fractions import Fraction
from math import gcd
from pathlib import Path


# ============================================================================
# EXACT PRIMITIVES: F_p, F_{p^2}, RadExp(q + a*sqrt(2) + b*sqrt(3)), LaurentFp, HahnQ
# ============================================================================

def sign_a_sqrt2_b_sqrt3(a: Fraction, b: Fraction) -> int:
    """Exact sign of a*sqrt(2) + b*sqrt(3) in {-1, 0, 1} using integer squaring."""
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    lhs = 2 * a * a
    rhs = 3 * b * b
    if a > 0:  # b < 0
        return 1 if lhs > rhs else -1
    # a < 0, b > 0
    return 1 if rhs > lhs else -1


def sign_rad(q: Fraction, a: Fraction, b: Fraction) -> int:
    """Exact sign of q + a*sqrt(2) + b*sqrt(3) in {-1, 0, 1}."""
    if a == 0 and b == 0:
        return 1 if q > 0 else (-1 if q < 0 else 0)
    s_ir = sign_a_sqrt2_b_sqrt3(a, b)
    if q == 0:
        return s_ir
    if q > 0 and s_ir > 0:
        return 1
    if q < 0 and s_ir < 0:
        return -1
    # Opposite signs: compare q^2 vs (a*sqrt(2) + b*sqrt(3))^2 = 2a^2 + 3b^2 + 2ab*sqrt(6)
    # Equivalent to comparing (q^2 - 2a^2 - 3b^2) vs 2ab*sqrt(6)
    rem = q * q - 2 * a * a - 3 * b * b
    ab = 2 * a * b
    # Determine sign of (q^2 - (a*sqrt2 + b*sqrt3)^2) = rem - ab*sqrt(6)
    if ab == 0:
        cmp_sq = 1 if rem > 0 else -1
    elif rem >= 0 and ab <= 0:
        cmp_sq = 1
    elif rem <= 0 and ab >= 0:
        cmp_sq = -1
    elif rem > 0 and ab > 0:
        cmp_sq = 1 if rem * rem > 6 * ab * ab else -1
    else:  # rem < 0 and ab < 0
        cmp_sq = 1 if 6 * ab * ab > rem * rem else -1
    if q > 0:
        return 1 if cmp_sq > 0 else -1
    return -1 if cmp_sq > 0 else 1


class RadExp:
    """Exact element q + a*sqrt(2) + b*sqrt(3) in Q + Q*sqrt(2) + Q*sqrt(3)."""
    __slots__ = ("q", "a", "b")

    def __init__(self, q=0, a=0, b=0):
        self.q = Fraction(q)
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __eq__(self, other):
        return self.q == other.q and self.a == other.a and self.b == other.b

    def __hash__(self):
        return hash((self.q, self.a, self.b))

    def __lt__(self, other):
        return sign_rad(self.q - other.q, self.a - other.a, self.b - other.b) < 0

    def __le__(self, other):
        return sign_rad(self.q - other.q, self.a - other.a, self.b - other.b) <= 0

    def __add__(self, other):
        return RadExp(self.q + other.q, self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return RadExp(self.q - other.q, self.a - other.a, self.b - other.b)

    def __neg__(self):
        return RadExp(-self.q, -self.a, -self.b)

    def scale(self, c: Fraction):
        return RadExp(self.q * c, self.a * c, self.b * c)

    def is_zero(self) -> bool:
        return self.q == 0 and self.a == 0 and self.b == 0

    def is_neg(self) -> bool:
        return sign_rad(self.q, self.a, self.b) < 0

    def is_pos(self) -> bool:
        return sign_rad(self.q, self.a, self.b) > 0

    def __repr__(self):
        return f"Rad({self.q},{self.a},{self.b})"


ZERO_RAD = RadExp(0, 0, 0)
NEG_SQRT2 = RadExp(0, -1, 0)
NEG_SQRT3 = RadExp(0, 0, -1)


class LaurentFp:
    """Exact truncated Laurent series in F_p((t)) mod t^prec (prec=None means exact finite)."""
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p: int, terms=None, prec=None):
        self.p = p
        self.prec = prec
        d = {}
        if terms:
            for e, c in terms.items():
                if prec is not None and e >= prec:
                    continue
                v = c % p
                if v:
                    d[e] = v
        self.terms = d

    @staticmethod
    def const(p: int, c: int, prec=None):
        return LaurentFp(p, {0: c}, prec)

    @staticmethod
    def mono(p: int, e: int, c: int = 1, prec=None):
        return LaurentFp(p, {e: c}, prec)

    def is_zero(self) -> bool:
        return not self.terms

    def val(self):
        return min(self.terms.keys()) if self.terms else None

    def coeff(self, e: int) -> int:
        return self.terms.get(e, 0)

    def _mp(self, other):
        if self.prec is None:
            return other.prec
        if other.prec is None:
            return self.prec
        return min(self.prec, other.prec)

    def __add__(self, other):
        pr = self._mp(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            d[e] = (d.get(e, 0) + c) % self.p
        return LaurentFp(self.p, d, pr)

    def __sub__(self, other):
        pr = self._mp(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            d[e] = (d.get(e, 0) - c) % self.p
        return LaurentFp(self.p, d, pr)

    def __neg__(self):
        return LaurentFp(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.prec)

    def __mul__(self, other):
        if not self.terms or not other.terms:
            return LaurentFp(self.p, {}, self._mp(other))
        v1, v2 = self.val(), other.val()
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
        return LaurentFp(p, d, pr)

    def pow_p(self, k: int = 1):
        pk = self.p ** k
        pr = None if self.prec is None else self.prec * pk
        return LaurentFp(self.p, {e * pk: c for e, c in self.terms.items()}, pr)

    def inv(self, prec: int):
        v0 = self.val()
        assert v0 is not None
        c0 = self.terms[v0]
        inv_c0 = pow(c0, self.p - 2, self.p)
        # Write self = c0 * t^v0 * (1 - u)
        u_terms = {e - v0: (-c * inv_c0) % self.p for e, c in self.terms.items() if e > v0}
        # Compute 1 + u + u^2 + ... mod t^(prec + v0)
        rel_prec = prec + v0
        res = LaurentFp(self.p, {0: 1}, rel_prec)
        u = LaurentFp(self.p, u_terms, rel_prec)
        cur = u
        while not cur.is_zero():
            res = res + cur
            cur = LaurentFp(self.p, (cur * u).terms, rel_prec)
        return LaurentFp(self.p, {e - v0: (c * inv_c0) % self.p for e, c in res.terms.items()}, prec)

    def __eq__(self, other):
        return self.p == other.p and self.terms == other.terms


class HahnRad:
    """Exact sparse Hahn series in F_p((t))((s^{Q + Q*sqrt2 + Q*sqrt3})) with exact RadExp keys."""
    __slots__ = ("p", "terms", "s_prec")

    def __init__(self, p: int, terms=None, s_prec: RadExp = None):
        self.p = p
        self.s_prec = s_prec
        d = {}
        if terms:
            for e, c in terms.items():
                if s_prec is not None and not (e < s_prec):
                    continue
                if isinstance(c, int):
                    c = LaurentFp.const(p, c)
                if not c.is_zero():
                    d[e] = c
        self.terms = d

    def is_zero(self) -> bool:
        return not self.terms

    def wc(self):
        return min(self.terms.keys()) if self.terms else None

    def _sp(self, other):
        if self.s_prec is None:
            return other.s_prec
        if other.s_prec is None:
            return self.s_prec
        return self.s_prec if self.s_prec < other.s_prec else other.s_prec

    def __add__(self, other):
        sp = self._sp(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            if e in d:
                s = d[e] + c
                if s.is_zero():
                    del d[e]
                else:
                    d[e] = s
            else:
                d[e] = c
        return HahnRad(self.p, d, sp)

    def __sub__(self, other):
        sp = self._sp(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            if e in d:
                s = d[e] - c
                if s.is_zero():
                    del d[e]
                else:
                    d[e] = s
            else:
                d[e] = -c
        return HahnRad(self.p, d, sp)

    def __mul__(self, other):
        if not self.terms or not other.terms:
            return HahnRad(self.p, {}, self._sp(other))
        w1, w2 = self.wc(), other.wc()
        sp = None
        if self.s_prec is not None:
            sp = self.s_prec + w2
        if other.s_prec is not None:
            sp2 = other.s_prec + w1
            sp = sp2 if sp is None else (sp if sp < sp2 else sp2)
        d = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                if sp is not None and not (e < sp):
                    continue
                prod = c1 * c2
                if not prod.is_zero():
                    d[e] = d[e] + prod if e in d else prod
        return HahnRad(self.p, d, sp)

    def pow_p(self, k: int = 1):
        pk = self.p ** k
        sp = None if self.s_prec is None else self.s_prec.scale(Fraction(pk))
        return HahnRad(self.p, {e.scale(Fraction(pk)): c.pow_p(k) for e, c in self.terms.items()}, sp)

    def root_p_pure_fp(self, k: int = 1):
        """Exact p^k-th root for pure F_p coefficients."""
        inv_pk = Fraction(1, self.p ** k)
        sp = None if self.s_prec is None else self.s_prec.scale(inv_pk)
        out = {}
        for e, c in self.terms.items():
            assert set(c.terms.keys()).issubset({0}), f"Expected pure F_p coeff, got {c.terms}"
            out[e.scale(inv_pk)] = c
        return HahnRad(self.p, out, sp)

    def wp(self):
        return self.pow_p(1) - self

    def slice_t(self, n: int):
        """Return pure-F_p HahnRad of [t^n] coefficients."""
        out = {}
        for e, c in self.terms.items():
            v = c.coeff(n)
            if v:
                out[e] = LaurentFp.const(self.p, v)
        return HahnRad(self.p, out, self.s_prec)

    def split_sign(self):
        neg, zero, pos = {}, {}, {}
        for e, c in self.terms.items():
            if e.is_neg():
                neg[e] = c
            elif e.is_zero():
                zero[e] = c
            else:
                pos[e] = c
        return (HahnRad(self.p, neg, self.s_prec),
                HahnRad(self.p, zero, self.s_prec),
                HahnRad(self.p, pos, self.s_prec))

    def truncate(self, s_prec: RadExp):
        return HahnRad(self.p, self.terms, s_prec)


class HahnQ:
    """Exact Hahn series in F_p((t))((s^Q)) truncated at s_prec (Fraction) and t_prec."""
    __slots__ = ("p", "terms", "s_prec", "t_prec")

    def __init__(self, p: int, terms=None, s_prec: Fraction = None, t_prec: int = None):
        self.p = p
        self.s_prec = s_prec
        self.t_prec = t_prec
        d = {}
        if terms:
            for e, c in terms.items():
                ef = Fraction(e)
                if s_prec is not None and ef >= s_prec:
                    continue
                if isinstance(c, int):
                    c = LaurentFp.const(p, c, t_prec)
                elif t_prec is not None and (c.prec is None or c.prec > t_prec):
                    c = LaurentFp(p, c.terms, t_prec)
                if not c.is_zero():
                    d[ef] = c
        self.terms = d

    @staticmethod
    def mono(p: int, s_exp, t_exp: int = 0, c: int = 1, s_prec=None, t_prec=None):
        return HahnQ(p, {Fraction(s_exp): LaurentFp.mono(p, t_exp, c, t_prec)}, s_prec, t_prec)

    def is_zero(self) -> bool:
        return not self.terms

    def wc(self):
        return min(self.terms.keys()) if self.terms else None

    def _sp(self, other):
        if self.s_prec is None:
            return other.s_prec
        if other.s_prec is None:
            return self.s_prec
        return min(self.s_prec, other.s_prec)

    def _tp(self, other):
        if self.t_prec is None:
            return other.t_prec
        if other.t_prec is None:
            return self.t_prec
        return min(self.t_prec, other.t_prec)

    def __add__(self, other):
        sp, tp = self._sp(other), self._tp(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            d[e] = d[e] + c if e in d else c
        return HahnQ(self.p, d, sp, tp)

    def __sub__(self, other):
        sp, tp = self._sp(other), self._tp(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            d[e] = d[e] - c if e in d else -c
        return HahnQ(self.p, d, sp, tp)

    def __neg__(self):
        return HahnQ(self.p, {e: -c for e, c in self.terms.items()}, self.s_prec, self.t_prec)

    def __mul__(self, other):
        if not self.terms or not other.terms:
            return HahnQ(self.p, {}, self._sp(other), self._tp(other))
        w1, w2 = self.wc(), other.wc()
        sp = None
        if self.s_prec is not None:
            sp = self.s_prec + w2
        if other.s_prec is not None:
            sp2 = other.s_prec + w1
            sp = sp2 if sp is None else min(sp, sp2)
        tp = self._tp(other)
        d = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                if sp is not None and e >= sp:
                    continue
                prod = c1 * c2
                if not prod.is_zero():
                    d[e] = d[e] + prod if e in d else prod
        return HahnQ(self.p, d, sp, tp)

    def pow_int(self, n: int):
        if n == 0:
            return HahnQ.mono(self.p, 0, 0, 1, self.s_prec, self.t_prec)
        if n == 1:
            return self
        res = HahnQ.mono(self.p, 0, 0, 1, None, self.t_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return HahnQ(self.p, res.terms, self.s_prec, self.t_prec)

    def pow_p(self, k: int = 1):
        pk = self.p ** k
        sp = None if self.s_prec is None else self.s_prec * pk
        return HahnQ(self.p, {e * pk: c.pow_p(k) for e, c in self.terms.items()}, sp, self.t_prec)

    def shift_s(self, delta: Fraction):
        sp = None if self.s_prec is None else self.s_prec + delta
        return HahnQ(self.p, {e + delta: c for e, c in self.terms.items()}, sp, self.t_prec)

    def trunc(self, s_prec: Fraction):
        return HahnQ(self.p, self.terms, s_prec, self.t_prec)


# ============================================================================
# EXACT FINITE FIELD F_{p^2} FOR PASS 2
# ============================================================================

class Fp2:
    """Exact F_{p^2} = F_p[w]/(w^2 + c1*w + c0)."""
    def __init__(self, p: int, a: int, b: int, c1: int, c0: int):
        self.p = p
        self.a = a % p
        self.b = b % p
        self.c1 = c1 % p
        self.c0 = c0 % p

    def __add__(self, o):
        return Fp2(self.p, self.a + o.a, self.b + o.b, self.c1, self.c0)

    def __sub__(self, o):
        return Fp2(self.p, self.a - o.a, self.b - o.b, self.c1, self.c0)

    def __mul__(self, o):
        # (a + b w)(a' + b' w) = aa' + (ab' + ba')w + bb'(-c0 - c1 w)
        p = self.p
        bb = (self.b * o.b) % p
        na = (self.a * o.a - bb * self.c0) % p
        nb = (self.a * o.b + self.b * o.a - bb * self.c1) % p
        return Fp2(p, na, nb, self.c1, self.c0)

    def pow(self, e: int):
        res = Fp2(self.p, 1, 0, self.c1, self.c0)
        base = self
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e:
                base = base * base
        return res

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b


def get_irred_quad(p: int):
    """Find irreducible w^2 + c1*w + c0 over F_p."""
    for c1 in range(p):
        for c0 in range(1, p):
            if all((x * x + c1 * x + c0) % p != 0 for x in range(p)):
                return c1, c0
    raise RuntimeError("No irreducible quadratic found")


# ============================================================================
# PASS 1: Lemma W17.1 (Clean Sign-Splitting at Depth 3) & Thm. W17.1 Base B(0)
# ============================================================================

def run_pass_1():
    # Part 1a: Lemma W17.1 clean sign-splitting on F_2'' (C_4-Witt tower at p = 2)
    p = 2
    # y1: y1^2 + y1 = s^{-sqrt2}, truncated to N1 = 7 terms
    y1 = HahnRad(p, {NEG_SQRT2.scale(Fraction(1, 2 ** k)): 1 for k in range(1, 8)})
    R1 = HahnRad(p, {NEG_SQRT2: 1})
    # y2: y2^2 + y2 = R2 = s^{-sqrt2} * y1
    R2 = R1 * y1
    y2 = HahnRad(p, {})
    for k in range(1, 7):
        y2 = y2 + R2.root_p_pure_fp(k)
    # Build X in F_2'' with positive-times-negative cross-terms:
    # A_pos = t * s^{1/2} + t^{-1} * s^2, A_neg = t^{-3} * s^{-1/4} + t^2
    # X = A_pos * y2 + A_neg * y1 + (t + t^{-2}) * s^0 + t^3 * s^{3/4}
    A_pos = HahnRad(p, {RadExp(Fraction(1, 2)): LaurentFp.mono(p, 1),
                        RadExp(2): LaurentFp.mono(p, -1)})
    A_neg = HahnRad(p, {RadExp(Fraction(-1, 4)): LaurentFp.mono(p, -3),
                        ZERO_RAD: LaurentFp.mono(p, 2)})
    X = A_pos * y2 + A_neg * y1 + HahnRad(p, {ZERO_RAD: LaurentFp(p, {1: 1, -2: 1}),
                                               RadExp(Fraction(3, 4)): LaurentFp.mono(p, 3)})
    # Notice raw A_pos * y2 mixes negative and positive exponents!
    # Apply Lemma W17.1: 0^--contraction w2^(n) = sum_{j=1}^n R2^{1/2^j} in E_1
    # Need w_c(tilde_y2) = w_c(R2)/2^{n+1} > -eta_+/4. Here w_c(R2) = -3/2 * sqrt2 ~ -2.12,
    # and smallest positive exponent of A_pos is 1/2 -> need 2.12 / 2^{n+1} < 1/4 => n = 4!
    w2 = HahnRad(p, {})
    for j in range(1, 5):
        w2 = w2 + R2.root_p_pure_fp(j)
    tilde_y2 = y2 - w2
    assert tilde_y2.wc() > RadExp(Fraction(-1, 4)), f"w_c(tilde_y2)={tilde_y2.wc()}"
    # Now rewrite X = A_pos * tilde_y2 + (A_pos * w2 + A_neg * y1 + ...)
    # Verify A_pos * tilde_y2 is 100% strictly positive (zero negative/zero leakage!)
    term2 = A_pos * tilde_y2
    t2_neg, t2_zero, t2_pos = term2.split_sign()
    assert t2_neg.is_zero() and t2_zero.is_zero() and not t2_pos.is_zero()
    # Now apply Stage-1 0^--contraction to X_0 = A_pos * w2 + A_neg * y1 + ...
    # Note A_pos * w2 is in F_1'', and every term of w2 has support in Lambda_2 < 0.
    # Its positive part has min positive exponent >= eta_1 > 0:
    X0 = A_pos * w2 + A_neg * y1 + HahnRad(p, {ZERO_RAD: LaurentFp(p, {1: 1, -2: 1}),
                                                RadExp(Fraction(3, 4)): LaurentFp.mono(p, 3)})
    # Direct exact identity X == term2 + X0
    assert (X - (term2 + X0)).is_zero()
    X_neg, X_zero, X_pos = X.split_sign()
    X0_neg, X0_zero, X0_pos = X0.split_sign()
    assert (X_neg - X0_neg).is_zero()
    assert (X_zero - X0_zero).is_zero()
    assert (X_pos - (term2 + X0_pos)).is_zero()
    # Check X_zero is pure s^0 (in K_0''):
    assert set(X_zero.terms.keys()) == {ZERO_RAD}
    assert X_zero.terms[ZERO_RAD] == LaurentFp(p, {1: 1, -2: 1})

    # Part 1b: Thm. W17.1 Base B(0) — q-orbit cancellation vs. non-canceling lock & F_q period-p witness
    # Canceling T_can = s^{-sqrt2} - s^{-sqrt2/2} = wp(s^{-sqrt2/2}) in wp(E_0):
    T_can = HahnRad(p, {NEG_SQRT2: 1, NEG_SQRT2.scale(Fraction(1, 2)): 1})
    y_can = HahnRad(p, {})
    for k in range(1, 8):
        y_can = y_can + T_can.root_p_pure_fp(k)
    # Every orbit term r >= 2 cancels identically -> y_can has ONLY ONE term s^{-sqrt2/2} (in E_0!)
    # (ignoring finite cutoff artifact at k=7 -> check terms with r in [1..6]):
    for r in range(2, 7):
        assert NEG_SQRT2.scale(Fraction(1, 2 ** r)) not in y_can.terms
    assert NEG_SQRT2.scale(Fraction(1, 2)) in y_can.terms

    # Non-canceling T_non = s^{-sqrt2}: every r >= 1 survives with c(C) = 1 != 0!
    T_non = HahnRad(p, {NEG_SQRT2: 1})
    y_non = HahnRad(p, {})
    for k in range(1, 8):
        y_non = y_non + T_non.root_p_pure_fp(k)
    for r in range(1, 8):
        assert NEG_SQRT2.scale(Fraction(1, 2 ** r)) in y_non.terms

    # Explicit [s^0] F_q period-p witness: x_{k-1}^q - x_k + c = 0 (B=0) for ALL primes p in {2,3,5}
    for pr in (2, 3, 5):
        c1, c0 = get_irred_quad(pr)
        q = pr * pr
        c_val = Fp2(pr, 1, 1, c1, c0)  # nonzero element of F_{p^2} \ F_p
        xs = [Fp2(pr, (k * c_val.a) % pr, (k * c_val.b) % pr, c1, c0) for k in range(2 * pr + 1)]
        for k in range(1, 2 * pr + 1):
            lhs = xs[k - 1].pow(q) - xs[k] + c_val
            assert lhs == Fp2(pr, 0, 0, c1, c0), f"Period-p F_q witness failed at p={pr}, k={k}"
        # Confirm period is exactly p:
        assert xs[pr] == xs[0] and xs[1] != xs[0]

    print("[PASS 1] Lemma W17.1 (depth-3 0^--contraction sign-splitting) & B(0) orbit-cancel / F_q period-p verified.")


# ============================================================================
# PASS 2: Thm. W17.1 Core Algebraic Engine — S(T) = -(T-1)^{p-1} - (T-1)^{p-2}
#         & Exact p-Step Iteration Identity Killing c_d for p in {2, 3, 5, 7}
# ============================================================================

def poly_add_fp(a, b, p):
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_mul_fp(a, b, p):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % p
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_pow_fp(a, e, p):
    res = [1]
    base = list(a)
    while e > 0:
        if e & 1:
            res = poly_mul_fp(res, base, p)
        e >>= 1
        if e:
            base = poly_mul_fp(base, base, p)
    return res


def run_pass_2():
    for p in (2, 3, 5, 7):
        # 1. Verify sum_{i=0}^{p-1} T^i == (T - 1)^{p-1} in F_p[T]
        t_minus_1 = [(-1) % p, 1]
        psi = [1] * p
        assert psi == poly_pow_fp(t_minus_1, p - 1, p), f"Psi failed at p={p}"

        # 2. Verify S(T) = sum_{i=0}^{p-1} i * T^i == -(T - 1)^{p-1} - (T - 1)^{p-2} in F_p[T]
        S_T = [i % p for i in range(p)]
        while len(S_T) > 1 and S_T[-1] == 0:
            S_T.pop()
        p1 = poly_pow_fp(t_minus_1, p - 1, p)
        p2 = poly_pow_fp(t_minus_1, p - 2, p)
        neg_sum = poly_add_fp([(-x) % p for x in p1], [(-x) % p for x in p2], p)
        assert S_T == neg_sum, f"S(T) identity failed at p={p}: {S_T} vs {neg_sum}"

        # 3. Verify exact p-step iteration identity over F_{p^2} (q = p^2, Q = q^p)
        #    for ALL 1 <= d <= p - 1 and arbitrary a0, c_d in F_{p^2}!
        c1, c0 = get_irred_quad(p)
        a0 = Fp2(p, 1, 1, c1, c0)
        cd = Fp2(p, 0, 1, c1, c0)
        # Represent linear combinations of R^{q^i} (0 <= i <= p-1) as length-p vectors in F_{p^2}
        # In the p-step sum: sum_{r=1}^p (d * (a0 + (r - 1)*cd) * R)^{q^{p - r}}
        # Note (a0 + (r-1)*cd)^{q^i} = a0 + (r-1)*cd because a0, cd in F_q!
        for d in range(1, p):
            d_el = Fp2(p, d, 0, c1, c0)
            lhs_R = [Fp2(p, 0, 0, c1, c0) for _ in range(p)]
            for r in range(1, p + 1):
                i = p - r
                r_minus_1 = Fp2(p, r - 1, 0, c1, c0)
                coeff = d_el * (a0 + r_minus_1 * cd)
                lhs_R[i] = lhs_R[i] + coeff
            # Formula: d * a0 * (T - 1)^{p-1}(R) + d * cd * (T - 1)^{p-2}(R)
            rhs_R = [Fp2(p, 0, 0, c1, c0) for _ in range(p)]
            for i, c in enumerate(p1):
                rhs_R[i] = rhs_R[i] + d_el * a0 * Fp2(p, c, 0, c1, c0)
            for i, c in enumerate(p2):
                rhs_R[i] = rhs_R[i] + d_el * cd * Fp2(p, c, 0, c1, c0)
            assert lhs_R == rhs_R, f"p-step W_d formula mismatch at p={p}, d={d}"

        # 4. Verify kernel of (T - 1)^{p-2} on non-constant Hahn series is {0}:
        # Test on R_test = s^{-sqrt2} + s^{1/3} in F_p((s^R))
        R_test = HahnRad(p, {NEG_SQRT2: 1, RadExp(Fraction(1, 3)): 1})
        cur = R_test
        for _ in range(p - 2):
            cur = cur.pow_p(1) - cur  # (T - 1) for q = p
        assert not cur.is_zero(), f"(T-1)^(p-2) killed non-constant at p={p}"
        # Confirm strictly smaller negative valuation: w_c(cur) = p^{p-2} * (-sqrt2)
        assert cur.wc() == NEG_SQRT2.scale(Fraction(p ** (p - 2)))

    print("[PASS 2] Thm. W17.1 exact S(T) = -(T-1)^{p-1} - (T-1)^{p-2} & p-step W_d identity verified for p in {2,3,5,7}!")


# ============================================================================
# PASS 3: Thms. W17.1-W17.3 — Depth-3 Forward-q-Chain Peeling (C_8-Witt, D_{16},
#         Char-3 C_{27}-Witt, Wild-t-Inertia K_1) + Diagonal D^* Transcendence
# ============================================================================

def forward_q_chain_verify(p: int, z_slices: dict, R_slices: dict, q: int = None):
    """Verify exact t^n-slice recursion z_{n/q}^q - z_n = R_n for all nonzero n."""
    if q is None:
        q = p
    k_q = 0
    tmp = q
    while tmp > 1:
        tmp //= p
        k_q += 1
    all_n = set(z_slices.keys()) | set(R_slices.keys())
    for n in all_n:
        assert n != 0
        lhs = -z_slices.get(n, HahnRad(p, {}))
        if n % q == 0 and (n // q) in z_slices:
            lhs = lhs + z_slices[n // q].pow_p(k_q)
        rhs = R_slices.get(n, HahnRad(p, {}))
        assert (lhs - rhs).is_zero(), f"Slice mismatch at n={n}"


def run_pass_3():
    # --- 3a: Depth-3 C_8-Witt (p = 2, degree 8 over E_0) ---
    p = 2
    y1 = HahnRad(p, {NEG_SQRT2.scale(Fraction(1, 2 ** k)): 1 for k in range(1, 5)})
    R1 = HahnRad(p, {NEG_SQRT2: 1})
    R2 = R1 * y1
    y2 = HahnRad(p, {})
    for k in range(1, 4):
        y2 = y2 + R2.root_p_pure_fp(k)
    R3 = R1 * y1 * y2
    # Build exact Depth-3 F_3'' coboundary z = D_1 * Y_3 + D_0 in F_2''[Y_3]/(Y_3^2 - Y_3 - R3)
    # with D_1, D_0 in F_2'', [t^0] = 0:
    D1 = HahnRad(p, {RadExp(Fraction(-1, 2)): LaurentFp.mono(p, -1),
                     RadExp(Fraction(1, 3)): LaurentFp.mono(p, 2)}) * y1 + HahnRad(
        p, {RadExp(Fraction(-1, 4)): LaurentFp.mono(p, 1)}) * y2
    D0 = HahnRad(p, {RadExp(Fraction(-1, 2)): LaurentFp.mono(p, -3),
                     RadExp(Fraction(1, 2)): LaurentFp.mono(p, 1)}) * y1 * y2
    # Exact R = wp(z) = B_1 * Y_3 + B_0 using Y_3^2 = Y_3 + R3:
    B1 = D1.wp()
    B0 = D1.pow_p(1) * R3 + D0.wp()
    # Reconstruct d_{n, 1} = [t^n] D1 blindly from B1 alone via forward-2-chain recursion:
    t_exps_B1 = sorted({e for c in B1.terms.values() for e in c.terms.keys()})
    D1_rec = HahnRad(p, {})
    seen_n = set()
    for n in t_exps_B1:
        cur = n
        while cur not in seen_n and abs(cur) <= 16:
            seen_n.add(cur)
            v2 = 0
            tmp = abs(cur)
            while tmp % 2 == 0:
                tmp //= 2
                v2 += 1
            acc = HahnRad(p, {})
            for r in range(v2 + 1):
                sl = B1.slice_t(cur // (2 ** r))
                if not sl.is_zero():
                    acc = acc + sl.pow_p(r)
            if not acc.is_zero():
                D1_rec = D1_rec + HahnRad(p, {e: LaurentFp.mono(p, cur, c.coeff(0)) for e, c in acc.terms.items()})
            cur *= 2
    assert (D1_rec - D1).is_zero(), "Blind C_8-Witt downward peeling failed on D1!"
    B0_rem = B0 - D1_rec.pow_p(1) * R3
    t_exps_B0 = sorted({e for c in B0_rem.terms.values() for e in c.terms.keys()})
    D0_rec = HahnRad(p, {})
    seen_n0 = set()
    for n in t_exps_B0:
        cur = n
        while cur not in seen_n0 and abs(cur) <= 16:
            seen_n0.add(cur)
            v2 = 0
            tmp = abs(cur)
            while tmp % 2 == 0:
                tmp //= 2
                v2 += 1
            acc = HahnRad(p, {})
            for r in range(v2 + 1):
                sl = B0_rem.slice_t(cur // (2 ** r))
                if not sl.is_zero():
                    acc = acc + sl.pow_p(r)
            if not acc.is_zero():
                D0_rec = D0_rec + HahnRad(p, {e: LaurentFp.mono(p, cur, c.coeff(0)) for e, c in acc.terms.items()})
            cur *= 2
    assert (D0_rec - D0).is_zero(), "Blind C_8-Witt downward peeling failed on D0!"

    # --- 3b: Depth-3 Char-3 C_{27}-Witt downward peeling (d = 2 -> 1 -> 0!) ---
    p3 = 3
    y1_3 = HahnRad(p3, {NEG_SQRT2.scale(Fraction(1, 3 ** k)): 1 for k in range(1, 4)})
    R1_3 = HahnRad(p3, {NEG_SQRT2: 1})
    R2_3 = R1_3 * y1_3 * y1_3
    y2_3 = HahnRad(p3, {})
    for k in range(1, 3):
        y2_3 = y2_3 + R2_3.root_p_pure_fp(k)
    R3_3 = R1_3 * y2_3
    D2_3 = HahnRad(p3, {RadExp(Fraction(-1, 2)): LaurentFp.mono(p3, -1, 2)}) * y1_3
    D1_3 = HahnRad(p3, {RadExp(Fraction(1, 2)): LaurentFp.mono(p3, 1, 1)}) * y2_3
    D0_3 = HahnRad(p3, {RadExp(Fraction(-1, 3)): LaurentFp.mono(p3, -2, 1)}) * y1_3 * y2_3
    B2_3 = D2_3.wp()
    D2p_R3 = D2_3.pow_p(1) * R3_3
    B1_3 = D1_3.wp() + D2p_R3 + D2p_R3
    B0_3 = D0_3.wp() + (D2p_R3 * R3_3) + (D1_3.pow_p(1) * R3_3)

    def blind_recover_p3(B_in):
        t_exps = sorted({e for c in B_in.terms.values() for e in c.terms.keys()})
        rec = HahnRad(p3, {})
        seen = set()
        for n in t_exps:
            cur = n
            while cur not in seen and abs(cur) <= 27:
                seen.add(cur)
                v3 = 0
                tmp = abs(cur)
                while tmp % 3 == 0:
                    tmp //= 3
                    v3 += 1
                acc = HahnRad(p3, {})
                for r in range(v3 + 1):
                    sl = B_in.slice_t(cur // (3 ** r))
                    if not sl.is_zero():
                        acc = acc - sl.pow_p(r)
                if not acc.is_zero():
                    rec = rec + HahnRad(p3, {e: LaurentFp.mono(p3, cur, c.coeff(0)) for e, c in acc.terms.items()})
                cur *= 3
        return rec

    D2_rec = blind_recover_p3(B2_3)
    assert (D2_rec - D2_3).is_zero(), "Char-3 Depth-3 d=2 recovery failed!"
    D2r_R3 = D2_rec.pow_p(1) * R3_3
    B1_rem = B1_3 - D2r_R3 - D2r_R3
    D1_rec_3 = blind_recover_p3(B1_rem)
    assert (D1_rec_3 - D1_3).is_zero(), "Char-3 Depth-3 d=1 recovery failed!"
    B0_rem_3 = B0_3 - (D2r_R3 * R3_3) - (D1_rec_3.pow_p(1) * R3_3)
    D0_rec_3 = blind_recover_p3(B0_rem_3)
    assert (D0_rec_3 - D0_3).is_zero(), "Char-3 Depth-3 d=0 recovery failed!"

    # --- 3c: Wild-t-inertia K_1 / F_2((t)) isomorphism K_1 = F_2((pi_t)) ---
    prec_pi = 24
    pi = LaurentFp.mono(2, 1, 1, prec_pi)
    u = LaurentFp.mono(2, -1, 1, prec_pi)
    one_plus_pi = LaurentFp(2, {0: 1, 1: 1}, prec_pi)
    t_in_pi = (pi * pi) * one_plus_pi.inv(prec_pi)
    res_wild = u * u + u + t_in_pi.inv(prec_pi)
    assert all(e >= prec_pi - 4 for e in res_wild.terms.keys()), f"Wild-t K_1 failed: {res_wild.terms}"

    # --- 3d: Diagonal series z_diag^* & D^* (#272 Thm. 17C.1(2)) ---
    for J in range(1, 7):
        z_d = HahnRad(2, {})
        a_d = HahnRad(2, {})
        D_d = HahnRad(2, {})
        for j in range(1, J + 1):
            qj = Fraction(j, j + 1)
            base_exp = RadExp(qj, -1, 0)
            a_d = a_d + HahnRad(2, {base_exp: LaurentFp.mono(2, -(2 ** j))})
            D_d = D_d + HahnRad(2, {base_exp.scale(Fraction(1, 2 ** j)): LaurentFp.mono(2, -1)})
            for k in range(1, j + 1):
                z_d = z_d + HahnRad(2, {base_exp.scale(Fraction(1, 2 ** k)): LaurentFp.mono(2, -(2 ** (j - k)))})
        assert (z_d.wp() - (a_d + D_d)).is_zero(), f"Diagonal identity failed at J={J}"

    print("[PASS 3] Thms. W17.1-W17.3 Depth-3 C_8-Witt, Char-3 C_{27}-Witt, Wild-t-inertia K_1, & Diagonal D^* verified!")


# ============================================================================
# PASS 4: Thm. W17.4 (Char 2) — Crushing #272 V_trans^{++} AND All-Automorphism-Locked
#         Ordinal-(omega+1) Anisotropic-Base 4-Fold V_deep^{++}
# ============================================================================

def hensel_solve_wp_pos(p: int, rhs: HahnQ, s_prec: Fraction):
    """Solve Z^p - Z = rhs for w_c(rhs) > 0 in HahnQ mod s_prec via exact Newton/fixed-point."""
    assert rhs.is_zero() or rhs.wc() > 0
    z = -rhs
    while True:
        res = (z.pow_p(1) - z - rhs).trunc(s_prec)
        if res.is_zero():
            return z.trunc(s_prec)
        z = (z + res).trunc(s_prec)


def run_pass_4():
    p = 2
    # --- 4a: Crush #272 V_trans^{++} via Ordinal-Aware Complete-DVR Compression (K = 1, 2) ---
    # F_trans^{++} = X5^2 + X1^3 X5 + X1^6 + X1^4 X2^2 + X1^6(t X3^2 + X1 X4^2) = 0
    sp_vt = Fraction(10)
    s_el = HahnQ.mono(p, 1, 0, 1, sp_vt)
    t_el = HahnQ.mono(p, 0, 1, 1, sp_vt)
    for K in (1, 2):
        # Ordinal-aware skeleton: keep ordinal-omega term s^1 PLUS K complete wp-blocks!
        X2_K = HahnQ.mono(p, 1, 0, 1, sp_vt)
        z_neg_K = HahnQ(p, {}, sp_vt)
        for k in range(1, K + 1):
            X2_K = X2_K + HahnQ.mono(p, Fraction(1) - Fraction(1, 3 ** k), 1, 1, sp_vt)
            X2_K = X2_K + HahnQ.mono(p, Fraction(1) - Fraction(2, 3 ** k), 2, 1, sp_vt)
            z_neg_K = z_neg_K + HahnQ.mono(p, Fraction(-2, 3 ** k), 2, 1, sp_vt)
        X3_K = HahnQ.mono(p, Fraction(4, 5), 0, 1, sp_vt)
        X4_K = HahnQ.mono(p, Fraction(6, 7), 0, 1, sp_vt)
        # Positive tail rhs_pos = t * X3_K^2 + s * X4_K^2 has w_c = 8/5 > 0
        rhs_pos = (t_el * X3_K.pow_p(1) + s_el * X4_K.pow_p(1)).trunc(sp_vt)
        z_pos_K = hensel_solve_wp_pos(p, rhs_pos, sp_vt)
        Z_K = z_neg_K + z_pos_K
        X5_K = Z_K.shift_s(Fraction(3)).trunc(sp_vt)
        # Verify literally on ORIGINAL UNRESCALED F_trans^{++} mod s^{10}!
        F_val = (X5_K.pow_p(1) + X5_K.shift_s(Fraction(3)) + HahnQ.mono(p, 6, 0, 1, sp_vt)
                 + X2_K.pow_p(1).shift_s(Fraction(4))
                 + (t_el * X3_K.pow_p(1) + X4_K.pow_p(1).shift_s(Fraction(1))).shift_s(Fraction(6)))
        assert F_val.trunc(sp_vt).is_zero(), f"V_trans^++ K={K} residual nonzero: {F_val.terms}"
        # Confirm Z_K lives directly in pure complete DVR K_0((s^{1/N_K})) (bounded denominators!):
        denoms = {e.denominator for e in X5_K.terms.keys()}
        lcm_d = 1
        for d in denoms:
            lcm_d = lcm_d * d // gcd(lcm_d, d)
        assert lcm_d == (3 ** K) * 5 * 7 or (3 ** K * 5 * 7) % lcm_d == 0

    # --- 4b: Construct & Crush V_deep^{++} (ALL-Automorphism Locked + Ordinal-(omega+1) + Anisotropic {X2=0}) ---
    # F_deep^{++} = X5^4 + X1^6 X5^2 + X1^{15} X5 + X1^{12} + X1^8 X2^4 + X1^{26}(X3^2 + t X4^2) = 0
    # Verify ALL-cutoff crash for c < 1: [s^0](1 + s^{-4} X2_{<c}^4 + ...) = 1, and Z0^4 + Z0^2 + 1 != 0 in F_2
    assert all((z0 ** 4 + z0 ** 2 + 1) % 2 != 0 for z0 in (0, 1))
    # Verify Ordinal-Aware Complete-DVR Compression on ORIGINAL UNRESCALED F_deep^{++} mod s^{24} for K = 1, 2!
    sp_vd = Fraction(24)
    sp_z = Fraction(15)
    for K in (1, 2):
        # Ordinal-aware skeleton: s^1 (at ordinal omega!) + K paired blocks in F_2((s^{1/3^K}))
        X2_K = HahnQ.mono(p, 1, 0, 1, sp_vd)
        z_neg_K = HahnQ(p, {}, sp_z)
        for k in range(1, K + 1):
            X2_K = X2_K + HahnQ.mono(p, Fraction(1) - Fraction(1, 3 ** k), 0, 1, sp_vd)
            X2_K = X2_K + HahnQ.mono(p, Fraction(1) - Fraction(2, 3 ** k), 0, 1, sp_vd)
            z_neg_K = z_neg_K + HahnQ.mono(p, Fraction(-2, 3 ** k), 0, 1, sp_z)
        X3_K = HahnQ.mono(p, Fraction(4, 5), 0, 1, sp_vd)
        X4_K = HahnQ.mono(p, Fraction(6, 7), 0, 1, sp_vd)

        # S0_K = sum_{k=1}^K s^{3 - 3^{-k}} so S0_K^2 == s^6 * z_neg_K identically!
        S0_K = HahnQ(p, {}, sp_z)
        for k in range(1, K + 1):
            S0_K = S0_K + HahnQ.mono(p, Fraction(3) - Fraction(1, 3 ** k), 0, 1, sp_z)
        assert (S0_K.pow_p(1) - z_neg_K.shift_s(Fraction(6))).is_zero()

        def apply_T(f_fp: HahnQ, m_max: int):
            out = HahnQ(p, {}, sp_z)
            for m in range(m_max + 1):
                inv2m = Fraction(1, 2 ** m)
                shift = Fraction(6) * (Fraction(1) - inv2m)
                piece = HahnQ(p, {e * inv2m + shift: c for e, c in f_fp.terms.items()}, sp_z)
                out = out + piece
            return out

        # Check delta1^2 + s^6 delta1 == S0_K^2 and delta2^2 + s^6 delta2 == S0_K^4 mod s^{119/10}
        # (m_max = 7 pushes tail residual past 12 - (10/3)/128 > 119/10!)
        delta1 = apply_T(S0_K, 7)
        delta2 = apply_T(S0_K.pow_p(1), 7)
        assert (delta1.pow_p(1) + delta1.shift_s(Fraction(6)) - S0_K.pow_p(1)).trunc(Fraction(119, 10)).is_zero()
        assert (delta2.pow_p(1) + delta2.shift_s(Fraction(6)) - S0_K.pow_p(2)).trunc(Fraction(119, 10)).is_zero()
        # Residual R_{>12} = (delta1 - S0_K)^4 + delta2^4 has w_c >= 52/3 > 12!
        R_gt12 = ((delta1 - S0_K).pow_p(2) + delta2.pow_p(2)).trunc(Fraction(24))
        assert R_gt12.wc() > Fraction(12)
        # Solve s^{12} eta^4 + eta^2 + eta = s^{-12} R_{>12} + s^2 (X3_K^2 + t X4_K^2) mod s^9
        rhs_eta = (R_gt12.shift_s(Fraction(-12))
                   + (X3_K.pow_p(1) + HahnQ.mono(p, 0, 1, 1) * X4_K.pow_p(1)).shift_s(Fraction(2))).trunc(Fraction(9))
        assert rhs_eta.wc() == Fraction(18, 5)
        eta = rhs_eta
        for _ in range(8):
            res_e = (eta.pow_p(2).shift_s(Fraction(12)) + eta.pow_p(1) + eta + rhs_eta).trunc(Fraction(9))
            if res_e.is_zero():
                break
            eta = (eta + res_e).trunc(Fraction(9))
        assert (eta.pow_p(2).shift_s(Fraction(12)) + eta.pow_p(1) + eta + rhs_eta).trunc(Fraction(9)).is_zero()

        # Reassemble X5_K = s^3 * (z_neg_K + delta1 + delta2 + s^6 eta) and verify on ORIGINAL UNRESCALED F_deep^{++} mod s^{239/10}!
        Z_K = (z_neg_K + delta1 + delta2 + eta.shift_s(Fraction(6))).trunc(sp_z)
        X5_K = Z_K.shift_s(Fraction(3)).trunc(sp_vd)
        F_deep_val = (X5_K.pow_p(2)
                      + X5_K.pow_p(1).shift_s(Fraction(6))
                      + X5_K.shift_s(Fraction(15))
                      + HahnQ.mono(p, 12, 0, 1, sp_vd)
                      + X2_K.pow_p(2).shift_s(Fraction(8))
                      + (X3_K.pow_p(1) + HahnQ.mono(p, 0, 1, 1, sp_vd) * X4_K.pow_p(1)).shift_s(Fraction(26)))
        assert F_deep_val.trunc(Fraction(239, 10)).is_zero(), f"V_deep^++ K={K} residual nonzero: {F_deep_val.trunc(Fraction(239, 10)).terms}"

    # Verify global smooth F_2((t))-point on ORIGINAL UNRESCALED V_deep^{++} mod t^{44} (via X1 = t, X2 = t, X3 = t^2, X4 = t^3):
    prec_t = 44
    x1 = LaurentFp.mono(2, 1, 1, prec_t)
    x2 = LaurentFp.mono(2, 1, 1, prec_t)
    x3 = LaurentFp.mono(2, 2, 1, prec_t)
    x4 = LaurentFp.mono(2, 3, 1, prec_t)
    # Equation for X5: X5^4 + t^6 X5^2 + t^{15} X5 + t^{26}(t^4 + t^7) = 0 (since t^{12} + t^8 * t^4 = 0!)
    # Put X5 = t^{15} Y => t^{60} Y^4 + t^{36} Y^2 + t^{30} Y + t^{30} + t^{33} = 0 => Y = 1 + t^3 + ...
    x5 = LaurentFp.mono(2, 15, 1, prec_t)
    for _ in range(12):
        # F(x5) = x5^4 + t^6 x5^2 + t^{15} x5 + t^{30} + t^{33}; dF/dX5 = t^{15}
        fv = x5.pow_p(2) + (x1.pow_p(2) * x1 * x1) * x5.pow_p(1) + LaurentFp.mono(2, 15, 1, prec_t) * x5 + LaurentFp(2, {30: 1, 33: 1}, prec_t)
        # Shift down by t^{15}
        corr = LaurentFp(2, {e - 15: c for e, c in fv.terms.items() if e < prec_t}, prec_t)
        if corr.is_zero():
            break
        x5 = x5 + corr
    fv_final = (x5.pow_p(2)
                + LaurentFp.mono(2, 6, 1, prec_t) * x5.pow_p(1)
                + LaurentFp.mono(2, 15, 1, prec_t) * x5
                + LaurentFp.mono(2, 12, 1, prec_t)
                + LaurentFp.mono(2, 8, 1, prec_t) * x2.pow_p(2)
                + LaurentFp.mono(2, 26, 1, prec_t) * (x3.pow_p(1) + LaurentFp.mono(2, 1, 1, prec_t) * x4.pow_p(1)))
    assert fv_final.is_zero(), f"V_deep^++ F_2((t))-lift failed: {fv_final.terms}"

    print("[PASS 4] Thm. W17.4 (Char 2): #272 V_trans^++ (mod s^10) & ALL-aut-locked ordinal-(omega+1) V_deep^++ (mod s^{239/10} & t^44) crushed!")


# ============================================================================
# PASS 5: Thm. W17.4 (Char 3) — Strongly Negative Non-Additive Ordinal-(omega+1)
#         Anisotropic-Base 4-Fold V_{na-deep}^{++} via Dominant-Root Hasse-Taylor
# ============================================================================

def run_pass_5():
    p = 3
    # F_{na-deep}^{++} = X5^3 + X1^3 X5^2 - X1^8 X5 - X1^3 - X1^5 + X1^6 - X2^3 + X1^9 (X3^3 + t X4^3) = 0
    # 1. Confirm T0^3 - T0 + 1 == 0 has ZERO roots in F_3 (blocking ALL cutoffs c < 2 AND {X2=0} \cap m_{K_0}^5!)
    assert all((t0 ** 3 - t0 + 1) % 3 != 0 for t0 in (0, 1, 2))

    # 2. Verify Ordinal-Aware Dominant-Root Hasse-Taylor Complete-DVR Compression for K = 1, 2
    #    on ORIGINAL UNRESCALED F_{na-deep}^{++} mod s^{13}!
    sp_orig = Fraction(13)
    sp_T = Fraction(8)
    s1 = HahnQ.mono(p, 1, 0, 1, sp_T)
    s4 = HahnQ.mono(p, 4, 0, 1, sp_T)
    t_el = HahnQ.mono(p, 0, 1, 1, sp_T)

    for K in (1, 2):
        # Ordinal-aware skeleton: keep ordinal-omega s^2 PLUS K paired blocks in F_3((s^{1/7^K}))
        X2_K = HahnQ.mono(p, 2, 0, 1, sp_orig)
        T_neg = HahnQ(p, {}, sp_T)
        for k in range(1, K + 1):
            X2_K = X2_K + HahnQ.mono(p, Fraction(2) - Fraction(1, 7 ** k), 0, 1, sp_orig)
            X2_K = X2_K - HahnQ.mono(p, Fraction(2) - Fraction(3, 7 ** k), 0, 1, sp_orig)
            T_neg = T_neg - HahnQ.mono(p, Fraction(-3, 7 ** k), 0, 1, sp_T)
        rhs_check = (HahnQ.mono(p, 0, 0, 1, sp_T) - X2_K.pow_p(1).shift_s(Fraction(-6))).trunc(sp_T)
        assert (T_neg.pow_p(1) - T_neg + rhs_check).is_zero(), f"Char-3 block identity failed at K={K}"

        X3_K = HahnQ.mono(p, Fraction(4, 5), 0, 1, sp_orig)
        X4_K = HahnQ.mono(p, Fraction(10, 11), 0, 1, sp_orig)
        const_pos = (HahnQ.mono(p, 3, 0, -1, sp_T) + (X3_K.pow_p(1) + t_el * X4_K.pow_p(1)).shift_s(Fraction(3))).trunc(sp_T)
        T_cur = T_neg
        for _ in range(24):
            G_val = (T_cur.pow_p(1) - T_cur + s1 * T_cur.pow_int(2) - s4 * T_cur + rhs_check + const_pos).trunc(sp_T)
            if G_val.is_zero():
                break
            T_cur = (T_cur + G_val).trunc(sp_T)
        G_final = (T_cur.pow_p(1) - T_cur + s1 * T_cur.pow_int(2) - s4 * T_cur + rhs_check + const_pos).trunc(sp_T)
        assert G_final.is_zero(), f"V_{{na-deep}}^++ K={K} T-lift failed: {G_final.terms}"

        X5_K = (HahnQ.mono(p, 1, 0, 1, sp_orig) + T_cur.shift_s(Fraction(2))).trunc(sp_orig)
        F_na = (X5_K.pow_p(1)
                + X5_K.pow_int(2).shift_s(Fraction(3))
                - X5_K.shift_s(Fraction(8))
                - HahnQ.mono(p, 3, 0, 1, sp_orig)
                - HahnQ.mono(p, 5, 0, 1, sp_orig)
                + HahnQ.mono(p, 6, 0, 1, sp_orig)
                - X2_K.pow_p(1)
                + (X3_K.pow_p(1) + HahnQ.mono(p, 0, 1, 1, sp_orig) * X4_K.pow_p(1)).shift_s(Fraction(9)))
        assert F_na.trunc(sp_orig).is_zero(), f"V_{{na-deep}}^++ K={K} unrescaled residual nonzero: {F_na.trunc(sp_orig).terms}"

    # 3. Verify smooth F_3((t))-point on ORIGINAL UNRESCALED V_{na-deep}^{++} mod t^{44}
    #    at X1 = t, X2 = t^2, X3 = t, X4 = t^2 (X5 = t + t^2 T -> T^3 - T + t T^2 - t^4 T - t^3 + t^3(t^3 + t^7) = 0):
    prec_t = 44
    x1 = LaurentFp.mono(3, 1, 1, prec_t)
    x2 = LaurentFp.mono(3, 2, 1, prec_t)
    x3 = LaurentFp.mono(3, 1, 1, prec_t)
    x4 = LaurentFp.mono(3, 2, 1, prec_t)
    T_t = LaurentFp(3, {}, prec_t)
    for _ in range(50):
        gt = (T_t.pow_p(1) - T_t + x1 * T_t * T_t - LaurentFp.mono(3, 4, 1, prec_t) * T_t
              - LaurentFp.mono(3, 3, 1, prec_t) + LaurentFp.mono(3, 6, 1, prec_t) + LaurentFp.mono(3, 10, 1, prec_t))
        if gt.is_zero():
            break
        T_t = T_t + gt
    x5_t = x1 + LaurentFp.mono(3, 2, 1, prec_t) * T_t
    F_na_t = (x5_t.pow_p(1)
              + LaurentFp.mono(3, 3, 1, prec_t) * x5_t * x5_t
              - LaurentFp.mono(3, 8, 1, prec_t) * x5_t
              - LaurentFp.mono(3, 3, 1, prec_t)
              - LaurentFp.mono(3, 5, 1, prec_t)
              + LaurentFp.mono(3, 6, 1, prec_t)
              - x2.pow_p(1)
              + LaurentFp.mono(3, 9, 1, prec_t) * (x3.pow_p(1) + x1 * x4.pow_p(1)))
    assert F_na_t.is_zero(), f"V_{{na-deep}}^++ F_3((t))-lift failed: {F_na_t.terms}"
    # Verify smoothness: dF/dX5 = 2 X1^3 X5 - X1^8 has v_t = 4 < inf!
    dF_dX5 = LaurentFp.mono(3, 3, 2, prec_t) * x5_t - LaurentFp.mono(3, 8, 1, prec_t)
    assert dF_dX5.val() == 4

    print("[PASS 5] Thm. W17.4 (Char 3): Strongly negative non-additive ordinal-(omega+1) V_{na-deep}^++ crushed (mod s^13 & t^44, v_t(dF/dX5)=4)!")


# ============================================================================
# PASS 6: Strict AST Zero-Float Gate
# ============================================================================

def run_pass_6():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value).__name__ == "float"]
    float_names = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "float"]
    div_ops = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    assert not float_lits and not float_names and not div_ops, (
        f"AST Zero-Float violation: lits={float_lits}, names={float_names}, divs={div_ops}"
    )
    print("[PASS 6] AST Zero-Float Gate CLEAN: float_lits=0, float_names=0, div_ops=0.")


if __name__ == "__main__":
    run_pass_1()
    run_pass_2()
    run_pass_3()
    run_pass_4()
    run_pass_5()
    run_pass_6()
    print("ALL 6/6 WAVE-17 OPERATION FINAL BOSS SUITES PASSED WITH ZERO FLOATS!")
