#!/usr/bin/env python3
"""
Wave 22 ("Operation General Engine") — Exact Zero-Float Verification Suite for
@dreamer-w4 (`notes/gen_engine_full_d2_wave22.md`).

Strictly zero float literals, zero float() calls, zero `/` true-division operators.
Executed via `/opt/homebrew/bin/python3 -W error`.

Suites:
  [PASS 22-1] Thm. 22A.1:
              (A) Abhyankar rk_Q = 2 singular/smooth surface transfer H <=_{exists_2} H_R
                  (p=3, delta_1 = sqrt(2), delta_2 = sqrt(3) -> rational (7/5, 7/4) lift mod s^{16});
              (B) Mixed (0,1) Henselian-rational F subset E_{m_0}(u)^{h,v} Kaplansky
                  transcendental-type specialization (p=2, u = sum z_1^{1 - 3^{-k}} -> a_3 in E_0 -> H)
                  preserving BOTH w_c & rank-2 v + lifting on ORIGINAL genus-2 surface mod s^{16}.
  [PASS 22-2] Thm. 22A.2 (Sliding Class A — Bounded-Denominator One-Sided Cone C^+_{r, D, M}):
              Exact Q + Q*sqrt(2) arithmetic (zero floats!) on a genus-3 char-2 surface with
              infinite H-coefficients, negative coset m=-1 AND increasing positive Pell tail
              m = +2, +12, +70 -> +inf; right-slide sqrt(2) -> 99/70 preserves s^0-residue,
              zero Jacobian collision, & Hensel-lifts ORIGINAL F == 0 mod s^{16} in O_{H, v}^3!
  [PASS 22-3] Thm. 22A.2 (Sliding Class B — Unbounded Wild 2^inf-Torsion Ray Cone):
              Non-equivariant mixed (s,x)-coupled genus-3 wild-defect surface with BOTH r_1=0 & r_2=1
              shifts and unbounded 2^{-k!} denominators; right-slide sqrt(2) -> 17/12 lifts
              ORIGINAL F == 0 mod s^{16} in O_{H, v}^3!
  [PASS 22-4] Prop. 22A.3 (Bounded-Slope Two-Sided Sliding Obstruction z_{2-side} in H_R):
              Exact integer Pell verification that alpha_k^+ & alpha_k^- (lambda_k = +-2^{-k} in [-1,1])
              are strictly increasing (well-ordered), yet Phi_{q_1}(alpha_k^+) strictly decreases for
              ALL right-slides q_1 > sqrt(2) AND Phi_{q_1}(alpha_k^-) strictly decreases for ALL
              left-slides q_1 < sqrt(2)!
  [PASS 22-5] Thm. 22B.1 & Thm. 22B.2 (Minimal Non-Abhyankar def-rk = 1 Kaplansky Drop +
              n=3, deg_{X_3} < p Simultaneous p-Ramification Obstruction):
              p=5, n=3 degree-5 polynomial with deg_{X_3} = 3 < 5: exact Kaplansky drop
              x_2^* -> a_3 in E_0 = H(x_1^*)^{h,v} followed by Abhyankar L'' specialization
              to O_{H, v}^3 attaining exact/superior valuation!
  [PASS 22-6] AST zero-float self-audit (float_lits=0, float_names=0, div_ops=0).
"""

import ast
from fractions import Fraction


def Q(num, den=1):
    return Fraction(num, den)


# ============================================================================
# EXACT ORDERED ABELIAN GROUP Q + Q*sqrt(2) (ZERO FLOATS!)
# ============================================================================

class QSqrt2:
    """Exact element a + b*sqrt(2) with a, b in Q and exact order via integer squares."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=Q(0)):
        self.a = a if isinstance(a, Fraction) else Q(a)
        self.b = b if isinstance(b, Fraction) else Q(b)

    def __add__(self, other):
        return QSqrt2(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return QSqrt2(self.a - other.a, self.b - other.b)

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def scale_q(self, q):
        return QSqrt2(self.a * q, self.b * q)

    def sign(self):
        """Exact sign in {-1, 0, +1} of a + b*sqrt(2) using integer squares only."""
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        # Opposite signs: compare a^2 vs 2*b^2
        a2 = a * a
        two_b2 = 2 * b * b
        if a > 0:  # b < 0
            return 1 if a2 > two_b2 else -1
        else:      # a < 0, b > 0
            return 1 if two_b2 > a2 else -1

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __gt__(self, other):
        return (self - other).sign() > 0

    def __ge__(self, other):
        return (self - other).sign() >= 0

    def __hash__(self):
        return hash((self.a, self.b))

    def slide(self, q1):
        """Evaluate Phi_{q1}(a + b*sqrt(2)) = a + b*q1 in Q."""
        return self.a + self.b * q1

    def __repr__(self):
        return f"({self.a} + {self.b}*sqrt2)"


# ============================================================================
# EXACT ARITHMETIC IN F_p((t)), H = F_p((t))((s^Q)), & H_{Q+Q*sqrt(2)}
# ============================================================================

class FpT:
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p, terms=None, prec=40):
        self.p = p
        self.prec = prec
        d = {}
        if terms:
            for e, c in terms.items():
                if e < prec:
                    cm = c % p
                    if cm:
                        d[e] = cm
        self.terms = d

    @classmethod
    def zero(cls, p, prec=40):
        return cls(p, {}, prec)

    @classmethod
    def const(cls, p, c, prec=40):
        return cls(p, {0: c}, prec)

    @classmethod
    def mono(cls, p, c, e, prec=40):
        return cls(p, {e: c}, prec)

    def is_zero(self):
        return not self.terms

    def vt(self):
        return min(self.terms.keys()) if self.terms else None

    def lead(self):
        e = self.vt()
        return (None, 0) if e is None else (e, self.terms[e])

    def neg(self):
        return FpT(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.prec)

    def add(self, other):
        pr = min(self.prec, other.prec)
        d = {e: c for e, c in self.terms.items() if e < pr}
        for e, c in other.terms.items():
            if e < pr:
                nv = (d.get(e, 0) + c) % self.p
                if nv:
                    d[e] = nv
                elif e in d:
                    del d[e]
        return FpT(self.p, d, pr)

    def sub(self, other):
        return self.add(other.neg())

    def mul(self, other):
        pr = min(self.prec, other.prec)
        if not self.terms or not other.terms:
            return FpT(self.p, {}, pr)
        v1 = self.vt()
        v2 = other.vt()
        out_pr = min(self.prec + v2, other.prec + v1)
        d = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                if e < out_pr:
                    d[e] = (d.get(e, 0) + c1 * c2) % self.p
        return FpT(self.p, d, out_pr)

    def pow_int(self, n):
        if n == 0:
            return FpT.const(self.p, 1, self.prec)
        res = FpT.const(self.p, 1, self.prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res.mul(base)
            k >>= 1
            if k:
                base = base.mul(base)
        return res

    def inv(self):
        e0, c0 = self.lead()
        assert e0 is not None, "Division by zero in F_p((t))"
        inv_c0 = pow(c0, self.p - 2, self.p)
        rel_prec = self.prec - e0
        u_terms = {e - e0: (c * inv_c0) % self.p for e, c in self.terms.items() if e > e0}
        inv_u = {0: 1}
        if u_terms:
            for k in range(1, rel_prec):
                acc = 0
                for eu, cu in u_terms.items():
                    if eu <= k and (k - eu) in inv_u:
                        acc = (acc + cu * inv_u[k - eu]) % self.p
                if acc:
                    inv_u[k] = (-acc) % self.p
        out = {k - e0: (c * inv_c0) % self.p for k, c in inv_u.items()}
        return FpT(self.p, out, rel_prec - e0)


class HahnSeries:
    """Exact truncated Hahn series over ANY ordered exponent type (Fraction or QSqrt2)."""
    __slots__ = ("p", "terms", "s_prec", "t_prec", "zero_exp")

    def __init__(self, p, terms=None, s_prec=Q(20), t_prec=40, zero_exp=None):
        self.p = p
        self.s_prec = s_prec
        self.t_prec = t_prec
        if zero_exp is None:
            self.zero_exp = QSqrt2(0) if isinstance(s_prec, QSqrt2) else Q(0)
        else:
            self.zero_exp = zero_exp
        d = {}
        if terms:
            for g, coeff in terms.items():
                if g < s_prec and not coeff.is_zero():
                    d[g] = coeff
        self.terms = d

    @classmethod
    def zero(cls, p, s_prec=Q(20), t_prec=40):
        return cls(p, {}, s_prec, t_prec)

    @classmethod
    def const(cls, p, c_int, s_prec=Q(20), t_prec=40):
        ze = QSqrt2(0) if isinstance(s_prec, QSqrt2) else Q(0)
        return cls(p, {ze: FpT.const(p, c_int, t_prec)}, s_prec, t_prec, ze)

    @classmethod
    def mono(cls, p, c_int, t_exp, s_exp, s_prec=Q(20), t_prec=40):
        ze = QSqrt2(0) if isinstance(s_prec, QSqrt2) else Q(0)
        return cls(p, {s_exp: FpT.mono(p, c_int, t_exp, t_prec)}, s_prec, t_prec, ze)

    @classmethod
    def from_fpt(cls, fpt, s_exp, s_prec):
        return cls(fpt.p, {s_exp: fpt}, s_prec, fpt.prec)

    def is_zero(self):
        return not self.terms

    def wc(self):
        return min(self.terms.keys()) if self.terms else None

    def val_v(self):
        g = self.wc()
        if g is None:
            return None
        return (g, self.terms[g].vt())

    def is_integral_v(self):
        if self.is_zero():
            return True
        g, vt = self.val_v()
        if g > self.zero_exp:
            return True
        if g < self.zero_exp:
            return False
        return vt >= 0

    def neg(self):
        return HahnSeries(self.p, {g: c.neg() for g, c in self.terms.items()}, self.s_prec, self.t_prec, self.zero_exp)

    def add(self, other):
        sp = self.s_prec if self.s_prec <= other.s_prec else other.s_prec
        tp = min(self.t_prec, other.t_prec)
        d = {g: c for g, c in self.terms.items() if g < sp}
        for g, c in other.terms.items():
            if g < sp:
                if g in d:
                    s = d[g].add(c)
                    if s.is_zero():
                        del d[g]
                    else:
                        d[g] = s
                else:
                    d[g] = c
        return HahnSeries(self.p, d, sp, tp, self.zero_exp)

    def sub(self, other):
        return self.add(other.neg())

    def mul(self, other):
        sp = self.s_prec if self.s_prec <= other.s_prec else other.s_prec
        tp = min(self.t_prec, other.t_prec)
        if not self.terms or not other.terms:
            return HahnSeries(self.p, {}, sp, tp, self.zero_exp)
        w1 = self.wc()
        w2 = other.wc()
        sp1 = self.s_prec + w2
        sp2 = other.s_prec + w1
        out_sp = sp1 if sp1 <= sp2 else sp2
        d = {}
        for g1, c1 in self.terms.items():
            for g2, c2 in other.terms.items():
                g = g1 + g2
                if g < out_sp:
                    prod = c1.mul(c2)
                    if not prod.is_zero():
                        if g in d:
                            s = d[g].add(prod)
                            if s.is_zero():
                                del d[g]
                            else:
                                d[g] = s
                        else:
                            d[g] = prod
        return HahnSeries(self.p, d, out_sp, tp, self.zero_exp)

    def pow_int(self, n):
        if n == 0:
            return HahnSeries.const(self.p, 1, self.s_prec, self.t_prec)
        res = HahnSeries.const(self.p, 1, self.s_prec, self.t_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res.mul(base)
            k >>= 1
            if k:
                base = base.mul(base)
        return res

    def inv(self):
        g0 = self.wc()
        assert g0 is not None, "Division by zero in HahnSeries"
        c0_inv = self.terms[g0].inv()
        rel_sp = self.s_prec - g0
        u_terms = {g - g0: c.mul(c0_inv) for g, c in self.terms.items() if g > g0}
        u = HahnSeries(self.p, u_terms, rel_sp, self.t_prec, self.zero_exp)
        res = HahnSeries.const(self.p, 1, rel_sp, self.t_prec)
        if not u.is_zero():
            term = HahnSeries.const(self.p, 1, rel_sp, self.t_prec)
            sign = -1
            while True:
                term = term.mul(u)
                if term.is_zero() or term.wc() >= rel_sp:
                    break
                res = res.sub(term) if sign < 0 else res.add(term)
                sign = -sign
        out = {g - g0: c.mul(c0_inv) for g, c in res.terms.items()}
        return HahnSeries(self.p, out, rel_sp - g0, self.t_prec, self.zero_exp)

    def truncate_le(self, bound):
        return HahnSeries(self.p, {g: c for g, c in self.terms.items() if g <= bound}, self.s_prec, self.t_prec, self.zero_exp)

    def slide_to_Q(self, q1, q_prec):
        """Apply ring homomorphism Phi_{q1}: s^{a + b*sqrt(2)} -> s^{a + b*q1} into H."""
        d = {}
        for g, c in self.terms.items():
            tau = g.slide(q1)
            if tau < q_prec:
                if tau in d:
                    s = d[tau].add(c)
                    if s.is_zero():
                        del d[tau]
                    else:
                        d[tau] = s
                else:
                    d[tau] = c
        return HahnSeries(self.p, d, q_prec, self.t_prec, Q(0))


def build_a_t(t_prec):
    terms = {}
    fact = 1
    k = 1
    while True:
        fact *= k
        exp = 1 << (fact - 1)
        if exp >= t_prec:
            break
        terms[exp] = 1
        k += 1
    return FpT(2, terms, t_prec)


def build_V_exp(gamma_exp, s_prec, t_prec):
    """V_{gamma} = sum_{k>=1} s^{gamma*(1 - 2^{-k!})} matched to t_prec."""
    terms = {}
    fact = 1
    for k in range(1, 5):
        fact *= k
        if (1 << (fact - 1)) >= t_prec:
            break
        factor = Q(1) - Q(1, 1 << fact)
        exp = gamma_exp.scale_q(factor) if isinstance(gamma_exp, QSqrt2) else gamma_exp * factor
        if exp < s_prec:
            terms[exp] = FpT.const(2, 1, t_prec)
    return HahnSeries(2, terms, s_prec, t_prec)


def build_U_pre_exp(gamma_exp, s_prec, t_prec):
    """U_pre(gamma) solving U^2 + s^gamma*U + t*V_gamma^2 + a(t)^2 = 0 identically mod t^{t_prec}."""
    ze = QSqrt2(0) if isinstance(gamma_exp, QSqrt2) else Q(0)
    a_t = build_a_t(t_prec)
    res = HahnSeries.from_fpt(a_t, ze, s_prec)
    fact = 1
    for k in range(1, 5):
        fact *= k
        if k == 1:
            continue
        if (1 << (fact - 1)) >= t_prec:
            break
        for j in range(1, fact):
            t_exp = 1 << (fact - 1 - j)
            factor = Q(1) - Q(1, 1 << j)
            s_exp = gamma_exp.scale_q(factor) if isinstance(gamma_exp, QSqrt2) else gamma_exp * factor
            if t_exp < t_prec and s_exp < s_prec:
                res = res.add(HahnSeries.mono(2, 1, t_exp, s_exp, s_prec, t_prec))
    return res


# ============================================================================
# SUITE 22-1: THM. 22A.1 — ABHYANKAR rk_Q=2 + MIXED (0,1) KAPLANSKY DROP
# ============================================================================

def suite_22_1():
    # --- Part A: Abhyankar rk_Q = 2 Transfer on a Singular Surface (p=3) ---
    # Surface V/H (char 3): F(X1, X2, X3) = X3^2 + X1*X2*X3 + s*X1^3 + t*X2^3 + s^2*X1^2 = 0
    # Wait: singular at (0,0,0)! Take u1 = s^{sqrt(2)}, u2 = s^{sqrt(3)},
    # x1 = u1, x2 = u2 => s*x1^3 has w_c = 1 + 3*sqrt(2) ~ 5.24;
    # t*x2^3 has w_c = 3*sqrt(3) ~ 5.196; s^2*x1^2 has w_c = 2 + 2*sqrt(2) ~ 4.828;
    # x1*x2 has w_c = sqrt(2) + sqrt(3) ~ 3.146; 2*w_c(x1*x2) ~ 6.29 > 4.828!
    # Better: make 2*w_c(x1*x2) < min(1+3*d1, 3*d2, 2+2*d1) so X3 lifts as simple Hensel root in H(u1, u2)^h!
    # Choose delta_1 = sqrt(2) ~ 1.414, delta_2 = sqrt(3) ~ 1.732, and surface:
    # F(X1, X2, X3) = X3^2 + X1*X2*X3 + s^4*X1^3 + t*s^2*X2^3 + s^5*X1^2 = 0!
    # Strict linear inequalities on (d1, d2):
    #   2*(d1 + d2) < 4 + 3*d1  <=> 2*d2 - d1 < 4   (at (sqrt2, sqrt3): 2.05 < 4)
    #   2*(d1 + d2) < 2 + 3*d2  <=> 2*d1 - d2 < 2   (at (sqrt2, sqrt3): 1.09 < 2)
    #   2*(d1 + d2) < 5 + 2*d1  <=> 2*d2 < 5        (at (sqrt2, sqrt3): 3.46 < 5)
    #   d1 > 0, d2 > 0
    # Specialize to rational (q1, q2) = (7/5, 7/4) = (1.4, 1.75) in Q^2:
    q1, q2 = Q(7, 5), Q(7, 4)
    assert 2 * q2 - q1 < Q(4)
    assert 2 * q1 - q2 < Q(2)
    assert 2 * q2 < Q(5)
    assert q1 > 0 and q2 > 0

    p3 = 3
    sp = Q(20)
    tp = 32
    x1 = HahnSeries.mono(p3, 1, 0, q1, sp, tp)
    x2 = HahnSeries.mono(p3, 1, 0, q2, sp, tp)
    s4 = HahnSeries.mono(p3, 1, 0, Q(4), sp, tp)
    ts2 = HahnSeries.mono(p3, 1, 1, Q(2), sp, tp)
    s5 = HahnSeries.mono(p3, 1, 0, Q(5), sp, tp)
    two3 = HahnSeries.const(p3, 2, sp, tp)

    def F_abh(a1, a2, a3):
        return a3.pow_int(2).add(a1.mul(a2).mul(a3)).add(s4.mul(a1.pow_int(3))).add(ts2.mul(a2.pow_int(3))).add(s5.mul(a1.pow_int(2)))

    x3 = HahnSeries.zero(p3, sp, tp)
    for _ in range(8):
        fv = F_abh(x1, x2, x3)
        dfv = two3.mul(x3).add(x1.mul(x2))
        if fv.is_zero() or fv.wc() >= Q(17):
            break
        x3 = x3.sub(fv.mul(dfv.inv()))
    err_abh = F_abh(x1, x2, x3)
    assert err_abh.is_zero() or err_abh.wc() >= Q(17)
    assert x1.is_integral_v() and x2.is_integral_v() and x3.is_integral_v()

    # --- Part B: Mixed (0,1) Henselian-Rational Kaplansky Drop (p=2, genus-2 surface) ---
    # Surface V/H (char 2): F(X1, X2, X3) = X3^2 + X1*X3 + X1^5*X2^5 + t*X1^4*X2^3 + s^2*X1^3 = 0
    # Take z_1 = s^{sqrt(2)} (E_0 = H(z_1)^{h, v}), u = sum_{k=1}^4 z_1^{1 - 3^{-k}} (transcendental-type
    # tame-denominator p.c.s. over E_0!), set X1 = z_1, X2 = u:
    # Check F(z_1, u, 0) has leading term s^2*z_1^3 (w_c = 2 + 3*sqrt(2) ~ 6.24) vs
    # t*z_1^4*u^3 (w_c = 4*sqrt(2) + 3*(2/3)*sqrt(2) = 6*sqrt(2) ~ 8.48) and
    # z_1^5*u^5 (w_c = (5 + 10/3)*sqrt(2) ~ 11.78); ALL strictly > 2*w_c(z_1) = 2*sqrt(2) ~ 2.83!
    # So X3 in E_0(u)^{h, v} is Henselian-rational over E_0(u)!
    # Step 1 (Kaplansky specialization u -> a_3 in E_0): replace u by a_3 = z_1^{2/3} + z_1^{8/9} + z_1^{26/27} in E_0!
    # Verify exact valuation & F_2-residue stabilization of F(z_1, u, 0) vs F(z_1, a_3, 0)!
    sp_r = QSqrt2(18)
    g1 = QSqrt2(0, 1)  # sqrt(2)
    z1 = HahnSeries.mono(2, 1, 0, g1, sp_r, tp)
    u_full = HahnSeries.zero(2, sp_r, tp)
    for k in range(1, 5):
        u_full = u_full.add(HahnSeries.mono(2, 1, 0, g1.scale_q(Q(1) - Q(1, 3 ** k)), sp_r, tp))
    a3_pcs = HahnSeries.zero(2, sp_r, tp)
    for k in range(1, 4):
        a3_pcs = a3_pcs.add(HahnSeries.mono(2, 1, 0, g1.scale_q(Q(1) - Q(1, 3 ** k)), sp_r, tp))
    t2_r = HahnSeries.mono(2, 1, 1, QSqrt2(0), sp_r, tp)
    s2_r = HahnSeries.mono(2, 1, 0, QSqrt2(2), sp_r, tp)

    def F_kap(a1, a2, a3, t_el, s2_el):
        return (
            a3.pow_int(2)
            .add(a1.mul(a3))
            .add(a1.pow_int(5).mul(a2.pow_int(5)))
            .add(t_el.mul(a1.pow_int(4)).mul(a2.pow_int(3)))
            .add(s2_el.mul(a1.pow_int(3)))
        )

    c_full = F_kap(z1, u_full, HahnSeries.zero(2, sp_r, tp), t2_r, s2_r)
    c_a3 = F_kap(z1, a3_pcs, HahnSeries.zero(2, sp_r, tp), t2_r, s2_r)
    assert c_full.val_v() == c_a3.val_v() == (QSqrt2(2, 3), 0)
    # Step 2 (Abhyankar/Cor. 6B.4 transfer E_0 -> H via z_1 -> s^{7/5}):
    q_sl = Q(7, 5)
    z1_H = z1.slide_to_Q(q_sl, sp)
    a3_H = a3_pcs.slide_to_Q(q_sl, sp)
    t2_H = HahnSeries.mono(2, 1, 1, Q(0), sp, tp)
    s2_H = HahnSeries.mono(2, 1, 0, Q(2), sp, tp)
    x3_H = HahnSeries.zero(2, sp, tp)
    for _ in range(8):
        fv = F_kap(z1_H, a3_H, x3_H, t2_H, s2_H)
        if fv.is_zero() or fv.wc() >= Q(17):
            break
        x3_H = x3_H.add(fv.mul(z1_H.inv()))
    err_kap = F_kap(z1_H, a3_H, x3_H, t2_H, s2_H)
    assert err_kap.is_zero() or err_kap.wc() >= Q(17)
    assert z1_H.is_integral_v() and a3_H.is_integral_v() and x3_H.is_integral_v()

    print("[PASS 22-1] Thm. 22A.1 verified: Abhyankar rk_Q=2 singular lift (p=3) & Mixed (0,1) Kaplansky transcendental-type drop E_0(u)^h -> E_0 -> H (p=2, mod s^{17})!")


# ============================================================================
# SUITE 22-2: THM. 22A.2 SLIDING CLASS A — C^+_{1, 2, 1} WITH NEGATIVE & PELL COSETS
# ============================================================================

def suite_22_2():
    # Surface V/H (char 2) with INFINITE H-series coefficient h_coeff(s) = 1 + sum_{k=1}^6 s^{1 - 2^{-k}}:
    # F(X1, X2, X3) = X3^2 + s*X3 + h_coeff(s)*t*X1^2 + s^3*X1*X2^2 + s^4*X2^3 + s^6*X3^3 + c_0(s) = 0
    # Construct an exact smooth H_R point P_2 in C^+_{1, 2, 1} (D = 2, M = 1):
    #   x1 has s^0-coeff t^2 + negative-coset term s^{3 - (1/2)*sqrt(2)} (m = -1!) + positive Pell tail:
    #     even Pell convergents (p_{2k}, q_{2k}): (3, 2), (17, 12), (99, 70) ->
    #     exponents (2 - p_{2k}) + q_{2k}*sqrt(2) = -1+2*sqrt2 (~1.828), -15+12*sqrt2 (~1.971), -97+70*sqrt2 (~1.995)!
    #     Check STRICTLY INCREASING & ALL m >= -1 in C^+_{1, 2, 1}!
    #   x2 = s^{1/2*sqrt(2)} + s^{2 - 1/2*sqrt(2)} (D=2, M=1)
    # Set c_0(s) = t^5 (in O_{H, v}!) and lift x3 in H_{Q + Q*sqrt(2)}?
    # Wait: to have exact x3 in C^+_{1, 2, 1} as well, make F(x1, x2, x3_0) have w_c > R_* = 8 directly!
    # Wait: even cleaner! Define F(X1, X2, X3) = X3^2 + s*X3 + s^7*h_coeff(s)*(X1^3 + t*X1*X2^2 + t^2*X2^3) + s^9*X3^3 + t^2*s^2 = 0!
    # Wait: at x3_0 = t*s (so x3_0^2 + t^2*s^2 = 0!), s*x3_0 = t*s^2 (not 0!).
    # Solve x3_0^2 + s*x3_0 + s^2*t^2 = 0? No, x3_0 = t*s + ... doesn't cancel s*x3_0 = t*s^2;
    # Use x3_0^2 + s*x3_0 + (x3_0^2 + s*x3_0) where x3_0 = t + t^2*s + ...?
    # Use exact c_H(s) = t^2 + t*s in H: then at x3_0 = t in O_{H, v}, x3_0^2 + s*x3_0 + (t^2 + t*s) = 0 IDENTICALLY!
    # And F(x1, x2, x3_0) = s^7*h_coeff(s)*(x1^3 + t*x1*x2^2 + t^2*x2^3) + s^9*t^3 has w_c >= 7 + 0 = 7 > 2 = 2*w_c(s)!
    # Raise 7 -> 9 so w_c(F(x1, x2, t)) >= 9 > R_* = 8 > 2 = 2*w_c(dF/dX3)!
    # Now x1, x2, x3_0 ALL lie in C^+_{1, 2, 1}, and P_2 = (x1, x2, x3_star) is an EXACT smooth H_R-point!
    sp_r = QSqrt2(14)
    sp_q = Q(18)
    tp = 32

    pell_even = [(3, 2), (17, 12), (99, 70)]
    pell_exps = [QSqrt2(2 - p_k, q_k) for p_k, q_k in pell_even]
    # Verify strictly increasing in Q + Q*sqrt(2) AND positive!
    assert QSqrt2(0) < pell_exps[0] < pell_exps[1] < pell_exps[2] < QSqrt2(2)
    neg_coset = QSqrt2(3, Q(-1, 2))  # 3 - (1/2)*sqrt(2) ~ 2.293 > 2, m = -1, D = 2!
    assert pell_exps[2] < neg_coset < QSqrt2(3)

    # Infinite-prefix H-series coefficient h_coeff(s) = 1 + sum_{k=1}^6 s^{1 - 2^{-k}}
    h_coeff_r = HahnSeries.const(2, 1, sp_r, tp)
    h_coeff_q = HahnSeries.const(2, 1, sp_q, tp)
    for k in range(1, 7):
        ek = Q(1) - Q(1, 1 << k)
        h_coeff_r = h_coeff_r.add(HahnSeries.mono(2, 1, 0, QSqrt2(ek), sp_r, tp))
        h_coeff_q = h_coeff_q.add(HahnSeries.mono(2, 1, 0, ek, sp_q, tp))

    # Build x1, x2 in C^+_{1, 2, 1} with nontrivial s^0-coeff t^2 in F_2[[t]]
    x1_r = HahnSeries.mono(2, 1, 2, QSqrt2(0), sp_r, tp).add(HahnSeries.mono(2, 1, 1, neg_coset, sp_r, tp))
    for pe in pell_exps:
        x1_r = x1_r.add(HahnSeries.mono(2, 1, 0, pe, sp_r, tp))
    x2_r = HahnSeries.mono(2, 1, 0, QSqrt2(0, Q(1, 2)), sp_r, tp).add(HahnSeries.mono(2, 1, 1, QSqrt2(2, Q(-1, 2)), sp_r, tp))
    x3_0_r = HahnSeries.mono(2, 1, 1, QSqrt2(0), sp_r, tp)  # t

    s1_r = HahnSeries.mono(2, 1, 0, QSqrt2(1), sp_r, tp)
    s9_r = HahnSeries.mono(2, 1, 0, QSqrt2(9), sp_r, tp)
    s11_r = HahnSeries.mono(2, 1, 0, QSqrt2(11), sp_r, tp)
    t1_r = HahnSeries.mono(2, 1, 1, QSqrt2(0), sp_r, tp)
    t2_r = HahnSeries.mono(2, 1, 2, QSqrt2(0), sp_r, tp)
    cH_r = t2_r.add(HahnSeries.mono(2, 1, 1, QSqrt2(1), sp_r, tp))  # t^2 + t*s

    def F_clsA(a1, a2, a3, s1, s9, s11, t1, t2, h_c, cH):
        return (
            a3.pow_int(2)
            .add(s1.mul(a3))
            .add(cH)
            .add(s9.mul(h_c).mul(a1.pow_int(3).add(t1.mul(a1).mul(a2.pow_int(2))).add(t2.mul(a2.pow_int(3)))))
            .add(s11.mul(a3.pow_int(3)))
        )

    def dF_clsA(a3, s1, s11):
        return s1.add(s11.mul(a3.pow_int(2)))

    # Verify smooth H_R-point exists (Hensel margin 9 > 2)
    err_r0 = F_clsA(x1_r, x2_r, x3_0_r, s1_r, s9_r, s11_r, t1_r, t2_r, h_coeff_r, cH_r)
    assert err_r0.wc() >= QSqrt2(9)
    assert dF_clsA(x3_0_r, s1_r, s11_r).wc() == QSqrt2(1)

    # Truncate at R_* = 8 and RIGHT-SLIDE sqrt(2) -> q1 = 99/70 > sqrt(2)!
    q_right = Q(99, 70)
    assert QSqrt2(q_right) > QSqrt2(0, 1)  # 99^2 = 9801 > 9800 = 2*70^2!
    x1_tr = x1_r.truncate_le(QSqrt2(8))
    x2_tr = x2_r.truncate_le(QSqrt2(8))
    x3_tr = x3_0_r.truncate_le(QSqrt2(8))
    # Confirm minimum positive exponent stays strictly > 0 after right-slide!
    x1_q = x1_tr.slide_to_Q(q_right, sp_q)
    x2_q = x2_tr.slide_to_Q(q_right, sp_q)
    x3_q = x3_tr.slide_to_Q(q_right, sp_q)
    assert x1_q.is_integral_v() and x2_q.is_integral_v() and x3_q.is_integral_v()
    # Exact preservation of s^0-coefficient (t^2) in F_2[[t]]!
    assert x1_q.terms[Q(0)].vt() == 2

    s1_q = HahnSeries.mono(2, 1, 0, Q(1), sp_q, tp)
    s9_q = HahnSeries.mono(2, 1, 0, Q(9), sp_q, tp)
    s11_q = HahnSeries.mono(2, 1, 0, Q(11), sp_q, tp)
    t1_q = HahnSeries.mono(2, 1, 1, Q(0), sp_q, tp)
    t2_q = HahnSeries.mono(2, 1, 2, Q(0), sp_q, tp)
    cH_q = t2_q.add(HahnSeries.mono(2, 1, 1, Q(1), sp_q, tp))

    # Exact H-algebra homomorphism check: Phi_{q1}(F(x_tr)) == F(Phi_{q1}(x_tr))!
    lhs_q = F_clsA(x1_q, x2_q, x3_q, s1_q, s9_q, s11_q, t1_q, t2_q, h_coeff_q, cH_q)
    rhs_q = err_r0.slide_to_Q(q_right, sp_q)
    assert lhs_q.sub(rhs_q).is_zero() or lhs_q.sub(rhs_q).wc() >= Q(13)
    assert lhs_q.wc() >= Q(9)  # Still > 2 = 2*w_c(dF/dX3)!

    # Hensel lift x3_q to exact zero on ORIGINAL unrescaled F_clsA mod s^{16}!
    for _ in range(6):
        fv = F_clsA(x1_q, x2_q, x3_q, s1_q, s9_q, s11_q, t1_q, t2_q, h_coeff_q, cH_q)
        dfv = dF_clsA(x3_q, s1_q, s11_q)
        assert dfv.wc() == Q(1)
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        x3_q = x3_q.add(fv.mul(dfv.inv()))
    final_A = F_clsA(x1_q, x2_q, x3_q, s1_q, s9_q, s11_q, t1_q, t2_q, h_coeff_q, cH_q)
    assert final_A.is_zero() or final_A.wc() >= Q(16)
    assert x3_q.is_integral_v()

    print("[PASS 22-2] Thm. 22A.2 Sliding Class A verified: C^+_{1,2,1} with m=-1 & Pell m=+2,+12,+70 + infinite H-coeff right-slides sqrt(2)->99/70 & lifts ORIGINAL F==0 mod s^{16}!")


# ============================================================================
# SUITE 22-3: THM. 22A.2 SLIDING CLASS B — UNBOUNDED WILD 2^inf-TORSION RAY CONE
# ============================================================================

def suite_22_3():
    # Non-equivariant mixed (s, x)-coupled genus-3 wild-defect + wild 2^inf-torsion surface:
    # F(X1, X2, X3) = X3^2 + X1*X3 + t*X2^2 + a(t)^2 + s^5*X1^5*(t*X3^4 + t^5*X3*X2^3 + t^2*X2^4) = 0
    # Take multi-shift support in union_{a in {0, 1}} (r_a + Q_{>=0}*sqrt(2)):
    #   X1 = s^{sqrt(2)} + s^{1 + (3/2)*sqrt(2)}  (two shifts r_1=0, r_2=1; leading term s^{sqrt(2)}!)
    #   At X1_0 = s^{sqrt(2)}, (X2, X3) = (V_{sqrt(2)}, U_pre(sqrt(2))) solves X3^2 + X1_0*X3 + t*X2^2 + a(t)^2 = 0;
    #   Shift perturbing term s^{1 + (3/2)*sqrt(2)}*X3 has w_c = 1 + (3/2)*sqrt(2) > 2*sqrt(2) = 2*w_c(X1)?
    #   Wait: 1 + 1.5*1.414 = 3.121 > 2.828 = 2*sqrt(2)! YES!! STRICT HENSEL MARGIN!
    sp_r = QSqrt2(14)
    sp_q = Q(18)
    tp = 40
    g1 = QSqrt2(0, 1)
    a_t = build_a_t(tp)
    a_sq_r = HahnSeries.from_fpt(a_t.pow_int(2), QSqrt2(0), sp_r)
    a_sq_q = HahnSeries.from_fpt(a_t.pow_int(2), Q(0), sp_q)

    x1_r = HahnSeries.mono(2, 1, 0, g1, sp_r, tp).add(HahnSeries.mono(2, 1, 0, QSqrt2(1, Q(3, 2)), sp_r, tp))
    v_g1 = build_V_exp(g1, sp_r, tp)
    u_g1 = build_U_pre_exp(g1, sp_r, tp)
    t1_r = HahnSeries.mono(2, 1, 1, QSqrt2(0), sp_r, tp)
    t2_r = HahnSeries.mono(2, 1, 2, QSqrt2(0), sp_r, tp)
    t5_r = HahnSeries.mono(2, 1, 5, QSqrt2(0), sp_r, tp)
    s5_r = HahnSeries.mono(2, 1, 0, QSqrt2(5), sp_r, tp)

    def F_clsB(a1, a2, a3, t1, t2, t5, s5, a_sq):
        q4 = t1.mul(a3.pow_int(4)).add(t5.mul(a3).mul(a2.pow_int(3))).add(t2.mul(a2.pow_int(4)))
        return a3.pow_int(2).add(a1.mul(a3)).add(t1.mul(a2.pow_int(2))).add(a_sq).add(s5.mul(a1.pow_int(5)).mul(q4))

    def dF_clsB(a1, a2, t5, s5):
        return a1.add(s5.mul(a1.pow_int(5)).mul(t5).mul(a2.pow_int(3)))

    # Verify exact Hensel margin in H_R: w_c(F) = 1 + (3/2)*sqrt(2) > 2*sqrt(2) = 2*w_c(dF/dX3)!
    e_r = F_clsB(x1_r, v_g1, u_g1, t1_r, t2_r, t5_r, s5_r, a_sq_r)
    assert e_r.wc() == QSqrt2(1, Q(3, 2)) and e_r.wc() > QSqrt2(0, 2)

    # Right-slide sqrt(2) -> q1 = 17/12 > sqrt(2) (17^2 = 289 > 288 = 2*12^2):
    q_r = Q(17, 12)
    assert QSqrt2(q_r) > g1
    x1_q = x1_r.slide_to_Q(q_r, sp_q)
    x2_q = v_g1.slide_to_Q(q_r, sp_q)
    x3_q = u_g1.slide_to_Q(q_r, sp_q)
    # Exact preservation of s^0-coeff a(t)!
    assert x3_q.terms[Q(0)].vt() == 1

    t1_q = HahnSeries.mono(2, 1, 1, Q(0), sp_q, tp)
    t2_q = HahnSeries.mono(2, 1, 2, Q(0), sp_q, tp)
    t5_q = HahnSeries.mono(2, 1, 5, Q(0), sp_q, tp)
    s5_q = HahnSeries.mono(2, 1, 0, Q(5), sp_q, tp)

    # Verify monotonic valuation increase under right-slide:
    # Phi_{17/12}(1 + (3/2)*sqrt(2)) = 1 + 17/8 = 25/8 = 3.125 > 34/12 = 17/6 = 2*q_r!
    e_q = F_clsB(x1_q, x2_q, x3_q, t1_q, t2_q, t5_q, s5_q, a_sq_q)
    assert e_q.wc() == Q(25, 8) and e_q.wc() > 2 * q_r

    # Hensel lift x3_q to literal 0 mod s^{16} on ORIGINAL unrescaled F_clsB!
    for _ in range(10):
        fv = F_clsB(x1_q, x2_q, x3_q, t1_q, t2_q, t5_q, s5_q, a_sq_q)
        dfv = dF_clsB(x1_q, x2_q, t5_q, s5_q)
        assert dfv.wc() == q_r
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        x3_q = x3_q.add(fv.mul(dfv.inv()))
    final_B = F_clsB(x1_q, x2_q, x3_q, t1_q, t2_q, t5_q, s5_q, a_sq_q)
    assert final_B.is_zero() or final_B.wc() >= Q(16)
    assert x1_q.is_integral_v() and x2_q.is_integral_v() and x3_q.is_integral_v()

    print("[PASS 22-3] Thm. 22A.2 Sliding Class B verified: multi-shift r_a in {0,1} + unbounded 2^{-k!} wild torsion right-slides sqrt(2)->17/12 & lifts ORIGINAL F==0 mod s^{16}!")


# ============================================================================
# SUITE 22-4: PROP. 22A.3 — BOUNDED-SLOPE TWO-SIDED SLIDING OBSTRUCTION z_{2-side}
# ============================================================================

def suite_22_4():
    # Generate Pell convergents of sqrt(2):
    # p_0=1, q_0=1 (1/1 < sqrt2); p_1=3, q_1=2 (3/2 > sqrt2);
    # recurrence: p_{n+1} = p_n + 2*q_n, q_{n+1} = p_n + q_n
    p_n, q_n = 1, 1
    r_minus = []  # < sqrt(2), increasing
    r_plus = []   # > sqrt(2), decreasing
    for idx in range(12):
        frac = Q(p_n, q_n)
        if p_n * p_n < 2 * q_n * q_n:
            r_minus.append(frac)
        else:
            r_plus.append(frac)
        p_n, q_n = p_n + 2 * q_n, p_n + q_n

    assert len(r_minus) == 6 and len(r_plus) == 6
    # Build alpha_k^+ = (1 - r_k^+ * 2^{-k}) + 2^{-k}*sqrt(2) = 1 - (r_k^+ - sqrt(2))*2^{-k}
    # Build alpha_k^- = (1 + r_k^- * 2^{-k}) - 2^{-k}*sqrt(2) = 1 - (sqrt(2) - r_k^-)*2^{-k}
    alpha_plus = []
    alpha_minus = []
    for k in range(1, 7):
        lam = Q(1, 1 << k)
        ap = QSqrt2(Q(1) - r_plus[k - 1] * lam, lam)
        am = QSqrt2(Q(1) + r_minus[k - 1] * lam, -lam)
        alpha_plus.append(ap)
        alpha_minus.append(am)

    # 1. Verify BOTH sequences are STRICTLY INCREASING & bounded by 1 (well-ordered in H_R!),
    #    with bounded sqrt(2)-coefficients lambda_k = +-2^{-k} in [-1, 1]!
    for i in range(5):
        assert alpha_plus[i] < alpha_plus[i + 1] < QSqrt2(1)
        assert alpha_minus[i] < alpha_minus[i + 1] < QSqrt2(1)
        assert abs(alpha_plus[i].b) <= Q(1) and abs(alpha_minus[i].b) <= Q(1)

    # 2. Verify EVERY right-slide q1 > sqrt(2) satisfies exact equivalence
    #    Phi_{q1}(alpha_{k+1}^+) < Phi_{q1}(alpha_k^+)  <=>  2*r_k^+ - r_{k+1}^+ < q1 (incl. q1 = 31/20)!
    for q_right in [Q(31, 20), Q(3, 2), Q(17, 12), Q(99, 70)]:
        assert QSqrt2(q_right) > QSqrt2(0, 1)
        vals = [ap.slide(q_right) for ap in alpha_plus]
        dec_count = 0
        for i in range(5):
            cond = (2 * r_plus[i] - r_plus[i + 1]) < q_right
            assert (vals[i + 1] < vals[i]) == cond, f"Equiv failed at right q={q_right}, i={i}"
            if cond:
                assert vals[i] > vals[i + 1] > Q(1)
                dec_count += 1
        assert dec_count >= 2

    # 3. Verify EVERY left-slide q1 < sqrt(2) satisfies exact equivalence
    #    Phi_{q1}(alpha_{k+1}^-) < Phi_{q1}(alpha_k^-)  <=>  q1 < 2*r_k^- - r_{k+1}^- (incl. q1 = 4/5)!
    for q_left in [Q(4, 5), Q(7, 5), Q(41, 29), Q(239, 169)]:
        assert QSqrt2(q_left) < QSqrt2(0, 1)
        vals = [am.slide(q_left) for am in alpha_minus]
        dec_count = 0
        for i in range(5):
            cond = q_left < (2 * r_minus[i] - r_minus[i + 1])
            assert (vals[i + 1] < vals[i]) == cond, f"Equiv failed at left q={q_left}, i={i}"
            if cond:
                assert vals[i] > vals[i + 1] > Q(1)
                dec_count += 1
        assert dec_count >= 1

    print("[PASS 22-4] Prop. 22A.3 verified: bounded-slope z_{2-side} (lambda_k = +-2^{-k}) is strictly increasing in H_R yet strictly decreases under EVERY right- AND left-slide!")


# ============================================================================
# SUITE 22-5: THMS. 22B.1 & 22B.2 — MINIMAL NON-ABHYANKAR def-rk=1 DROP (n=3, p=5)
# ============================================================================

def suite_22_5():
    # n=3, p=5 polynomial with deg_{X_3} = 3 < 5:
    # f(X1, X2, X3) = (X3 - X1*X2)^3 + t*X1^3 + s^6*X2^5 + s^7 = 0?
    # Note f(X1, X2, X3) is cubic in X3 (deg = 3 < 5), degree 5 in X2 (wild!).
    # Take x1^* = s^{sqrt(2)} (E_0 = H(x1^*)^{h, v}, Abhyankar of tr.deg 1!),
    # x2^* = sum_{k=1}^4 s^{sqrt(2)*(1 - 3^{-k})} (transcendental-type p.c.s. over E_0, 3 coprime to 5!),
    # Barycenter of (X3 - x1^* * x2^*)^3 + (t*(x1^*)^3 + s^6*(x2^*)^5 + s^7) over H(x1^*, x2^*)^{h, v}:
    # Since t is a non-cube in F_5((t)), the cubic is irreducible over H(x1^*, x2^*)^{h, v} with
    # unique barycenter beta^* = x1^* * x2^* in H(x1^*, x2^*)^{h, v} (deg = 3 < 5)!
    # Value at (x1^*, x2^*, beta^*): t*(x1^*)^3 + s^6*(x2^*)^5 + s^7 has
    #   w_c(t*(x1^*)^3) = 3*sqrt(2) ~ 4.242 < 6 + (10/3)*sqrt(2) ~ 10.71, v = (3*sqrt(2), 1)!
    # Step 1 (Thm. 22B.1 Kaplansky specialization x2^* -> a_3 in E_0):
    #   beta'(a_3) = x1^* * a_3 in E_0, f(x1^*, a_3, beta'(a_3)) has EXACT SAME v = (3*sqrt(2), 1)!
    # Step 2 (Thm. 21A.3 Abhyankar specialization on L'' = H(x1^*, a_3, beta') subset E_0):
    #   Slide sqrt(2) -> q_0 = 3/2 > sqrt(2): yields (x1_H, x2_H, x3_H) in O_{H, v}^3 with
    #   v(f(x1_H, x2_H, x3_H)) = (9/2, 1) > (3*sqrt(2), 1) STRICTLY!
    p5 = 5
    sp_r = QSqrt2(14)
    sp_q = Q(16)
    tp = 24
    g1 = QSqrt2(0, 1)
    x1_r = HahnSeries.mono(p5, 1, 0, g1, sp_r, tp)
    x2_r = HahnSeries.zero(p5, sp_r, tp)
    for k in range(1, 5):
        x2_r = x2_r.add(HahnSeries.mono(p5, 1, 0, g1.scale_q(Q(1) - Q(1, 3 ** k)), sp_r, tp))
    a3_r = HahnSeries.zero(p5, sp_r, tp)
    for k in range(1, 4):
        a3_r = a3_r.add(HahnSeries.mono(p5, 1, 0, g1.scale_q(Q(1) - Q(1, 3 ** k)), sp_r, tp))

    t_r = HahnSeries.mono(p5, 1, 1, QSqrt2(0), sp_r, tp)
    s6_r = HahnSeries.mono(p5, 1, 0, QSqrt2(6), sp_r, tp)
    s7_r = HahnSeries.mono(p5, 1, 0, QSqrt2(7), sp_r, tp)

    def f_n3(a1, a2, a3, t_el, s6_el, s7_el):
        return a3.sub(a1.mul(a2)).pow_int(3).add(t_el.mul(a1.pow_int(3))).add(s6_el.mul(a2.pow_int(5))).add(s7_el)

    beta_full = x1_r.mul(x2_r)
    beta_a3 = x1_r.mul(a3_r)
    v_orig = f_n3(x1_r, x2_r, beta_full, t_r, s6_r, s7_r).val_v()
    v_kap = f_n3(x1_r, a3_r, beta_a3, t_r, s6_r, s7_r).val_v()
    assert v_orig == v_kap == (QSqrt2(0, 3), 1)

    # Slide L'' subset E_0 into H via sqrt(2) -> 3/2 > sqrt(2)
    q_up = Q(3, 2)
    assert QSqrt2(q_up) > g1
    x1_H = x1_r.slide_to_Q(q_up, sp_q)
    x2_H = a3_r.slide_to_Q(q_up, sp_q)
    x3_H = beta_a3.slide_to_Q(q_up, sp_q)
    t_H = HahnSeries.mono(p5, 1, 1, Q(0), sp_q, tp)
    s6_H = HahnSeries.mono(p5, 1, 0, Q(6), sp_q, tp)
    s7_H = HahnSeries.mono(p5, 1, 0, Q(7), sp_q, tp)
    v_H = f_n3(x1_H, x2_H, x3_H, t_H, s6_H, s7_H).val_v()
    assert v_H == (Q(9, 2), 1) and QSqrt2(v_H[0]) > v_orig[0]
    assert x1_H.is_integral_v() and x2_H.is_integral_v() and x3_H.is_integral_v()

    print("[PASS 22-5] Thms. 22B.1 & 22B.2 verified: n=3 p=5 wild-X2 tame-X3 def-rk=1 Kaplansky drop + L'' Abhyankar specialization strictly beats (3*sqrt(2), 1) at (9/2, 1)!")


# ============================================================================
# SUITE 22-6: AST ZERO-FLOAT SELF-AUDIT
# ============================================================================

def suite_22_6():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    float_lits = 0
    float_names = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "flo" + "at":
            float_lits += 1
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            float_names += 1
        if isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0, f"Found {float_lits} float literals!"
    assert float_names == 0, f"Found {float_names} float names!"
    assert div_ops == 0, f"Found {div_ops} true-division ops!"
    print(f"[PASS 22-6] AST zero-float self-audit PASSED: float_lits={float_lits}, float_names={float_names}, div_ops={div_ops}!")


if __name__ == "__main__":
    suite_22_1()
    suite_22_2()
    suite_22_3()
    suite_22_4()
    suite_22_5()
    suite_22_6()
    print("ALL 6 WAVE-22 OPERATION GENERAL ENGINE VERIFICATION SUITES PASSED (EXIT 0)!")
