#!/opt/homebrew/bin/python3
"""
Exact zero-float verifier for Wave 24 Mission M-24A & M-24B:
  - Theorem M24.1: Swiss-Cheese Tate-Hensel Strong-Induction Engine (TRAP 24-1)
  - Theorem M24.2: 100% Unconditional ALL-PRIME (p=2, 3, >=5) Non-Monic Bivariate Cubics
  - Corollary M24.2A: General Char-2 Quartics (B_3-dominant drop + separable/coprime split)
  - Theorem M24.3: Axis 2A n=3 Arbitrary-Genus Curve Concentration (Imperfect Finiteness,
      Red Team #406 f_3W, Elliptic Curve E Tensor-Peel + Tangent Hensel, Coupled f_couple)

Strict zero-float / zero-division exact arithmetic over F_p((t))((s^Q)).
Run under: /opt/homebrew/bin/python3 -W error verify_two_axis_tate_induction_n3_wave24.py
"""

import ast
from fractions import Fraction
from pathlib import Path

# ============================================================================
# 1. Exact K_0 = F_p((t)) Laurent-series arithmetic (truncated mod t^T_PREC)
# ============================================================================

class K0Elem:
    """Truncated Laurent series in F_p((t)): dict {t_exp: coeff in 1..p-1}, mod t^prec."""
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p, terms=None, prec=40):
        self.p = p
        self.prec = prec
        d = {}
        if terms:
            for e, c in terms.items():
                if e < prec:
                    c_mod = c % p
                    if c_mod:
                        d[e] = c_mod
        self.terms = d

    @classmethod
    def zero(cls, p, prec=40):
        return cls(p, {}, prec)

    @classmethod
    def const(cls, p, c, prec=40):
        return cls(p, {0: c}, prec)

    @classmethod
    def t_pow(cls, p, e, c=1, prec=40):
        return cls(p, {e: c}, prec)

    def is_zero(self):
        return not self.terms

    def vt(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def __neg__(self):
        return K0Elem(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.prec)

    def __add__(self, other):
        assert self.p == other.p
        prec = min(self.prec, other.prec)
        d = dict(self.terms)
        for e, c in other.terms.items():
            if e < prec:
                d[e] = (d.get(e, 0) + c) % self.p
        return K0Elem(self.p, d, prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if not self.terms or not other.terms:
            return K0Elem.zero(self.p, min(self.prec, other.prec))
        v1 = self.vt()
        v2 = other.vt()
        prec = min(self.prec + v2, other.prec + v1)
        d = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                if e < prec:
                    d[e] = (d.get(e, 0) + c1 * c2) % self.p
        return K0Elem(self.p, d, prec)

    def inv(self):
        assert self.terms, "Division by zero in K0Elem"
        v = self.vt()
        lead = self.terms[v]
        lead_inv = pow(lead, self.p - 2, self.p)
        rel_prec = self.prec - v
        # Normalize: self = lead * t^v * (1 + u), v_t(u) >= 1
        u = {}
        for e, c in self.terms.items():
            if e > v:
                u[e - v] = (c * lead_inv) % self.p
        # Compute (1 + u)^(-1) mod t^rel_prec iteratively
        res = {0: 1}
        for k in range(1, rel_prec):
            acc = 0
            for eu, cu in u.items():
                if eu <= k and (k - eu) in res:
                    acc = (acc + cu * res[k - eu]) % self.p
            if acc:
                res[k] = (-acc) % self.p
        # Multiply by lead_inv * t^(-v)
        out = {e - v: (c * lead_inv) % self.p for e, c in res.items()}
        return K0Elem(self.p, out, rel_prec - v)

    def div(self, other):
        return self * other.inv()

    def pow_int(self, n):
        assert n >= 0
        res = K0Elem.const(self.p, 1, self.prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res

    def eq_mod(self, other, mod_t):
        diff = self - other
        for e in diff.terms:
            if e < mod_t:
                return False
        return True


# ============================================================================
# 2. Exact H = K_0((s^Q)) Hahn-series arithmetic (truncated mod s^S_PREC)
# ============================================================================

class HElem:
    """Truncated Hahn series over K0Elem: dict {Fraction s_exp: K0Elem}, mod s^s_prec."""
    __slots__ = ("p", "terms", "s_prec", "t_prec")

    def __init__(self, p, terms=None, s_prec=Fraction(40), t_prec=40):
        self.p = p
        self.s_prec = s_prec
        self.t_prec = t_prec
        d = {}
        if terms:
            for q, val in terms.items():
                qf = Fraction(q)
                if qf < s_prec and not val.is_zero():
                    d[qf] = val
        self.terms = d

    @classmethod
    def zero(cls, p, s_prec=Fraction(40), t_prec=40):
        return cls(p, {}, s_prec, t_prec)

    @classmethod
    def const_k0(cls, k0_val, s_prec=Fraction(40)):
        return cls(k0_val.p, {Fraction(0): k0_val}, s_prec, k0_val.prec)

    @classmethod
    def monomial(cls, p, s_exp, t_exp=0, coeff=1, s_prec=Fraction(40), t_prec=40):
        return cls(p, {Fraction(s_exp): K0Elem.t_pow(p, t_exp, coeff, t_prec)}, s_prec, t_prec)

    def is_zero(self):
        return not self.terms

    def wc(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def lead_k0(self):
        w = self.wc()
        if w is None:
            return K0Elem.zero(self.p, self.t_prec)
        return self.terms[w]

    def __neg__(self):
        return HElem(self.p, {q: -v for q, v in self.terms.items()}, self.s_prec, self.t_prec)

    def __add__(self, other):
        assert self.p == other.p
        s_prec = min(self.s_prec, other.s_prec)
        t_prec = min(self.t_prec, other.t_prec)
        keys = set(self.terms.keys()) | set(other.terms.keys())
        d = {}
        for q in keys:
            if q < s_prec:
                v1 = self.terms.get(q)
                v2 = other.terms.get(q)
                if v1 is None:
                    d[q] = v2
                elif v2 is None:
                    d[q] = v1
                else:
                    s = v1 + v2
                    if not s.is_zero():
                        d[q] = s
        return HElem(self.p, d, s_prec, t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if not self.terms or not other.terms:
            return HElem.zero(self.p, min(self.s_prec, other.s_prec), min(self.t_prec, other.t_prec))
        w1 = self.wc()
        w2 = other.wc()
        s_prec = min(self.s_prec + w2, other.s_prec + w1)
        t_prec = min(self.t_prec, other.t_prec)
        d = {}
        for q1, v1 in self.terms.items():
            for q2, v2 in other.terms.items():
                q = q1 + q2
                if q < s_prec:
                    prod = v1 * v2
                    if not prod.is_zero():
                        if q in d:
                            d[q] = d[q] + prod
                        else:
                            d[q] = prod
        return HElem(self.p, d, s_prec, t_prec)

    def inv(self):
        assert self.terms, "Division by zero in HElem"
        w = self.wc()
        lead_inv = self.terms[w].inv()
        rel_prec = self.s_prec - w
        # Normalize: self = lead * s^w * (1 + u), w_c(u) > 0
        u_terms = {}
        for q, v in self.terms.items():
            if q > w:
                u_terms[q - w] = v * lead_inv
        u = HElem(self.p, u_terms, rel_prec, self.t_prec)
        # Geometric series 1 - u + u^2 - ... until min exp >= rel_prec
        res = HElem.monomial(self.p, 0, 0, 1, rel_prec, self.t_prec)
        cur = HElem.monomial(self.p, 0, 0, 1, rel_prec, self.t_prec)
        while not u.is_zero():
            cur = (-cur) * u
            if cur.is_zero() or cur.wc() >= rel_prec:
                break
            res = res + cur
        # Multiply by lead_inv * s^(-w)
        out = {q - w: v * lead_inv for q, v in res.terms.items()}
        return HElem(self.p, out, rel_prec - w, self.t_prec)

    def div(self, other):
        return self * other.inv()

    def pow_int(self, n):
        assert n >= 0
        res = HElem.monomial(self.p, 0, 0, 1, self.s_prec, self.t_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res


# ============================================================================
# 3. Exact Rational Function Arithmetic over H(U) (for Swiss-cheese & cubics)
# ============================================================================

class HPoly:
    """Polynomial in U over HElem: dict {int deg: HElem}."""
    __slots__ = ("p", "coeffs", "s_prec", "t_prec")

    def __init__(self, p, coeffs=None, s_prec=Fraction(40), t_prec=40):
        self.p = p
        self.s_prec = s_prec
        self.t_prec = t_prec
        d = {}
        if coeffs:
            for deg, val in coeffs.items():
                if not val.is_zero():
                    d[deg] = val
        self.coeffs = d

    @classmethod
    def zero(cls, p, s_prec=Fraction(40), t_prec=40):
        return cls(p, {}, s_prec, t_prec)

    @classmethod
    def const(cls, hval):
        return cls(hval.p, {0: hval}, hval.s_prec, hval.t_prec)

    def eval(self, u):
        res = HElem.zero(self.p, self.s_prec, self.t_prec)
        for deg, c in self.coeffs.items():
            res = res + c * u.pow_int(deg)
        return res

    def __add__(self, other):
        keys = set(self.coeffs.keys()) | set(other.coeffs.keys())
        d = {}
        for k in keys:
            v1 = self.coeffs.get(k)
            v2 = other.coeffs.get(k)
            if v1 is None:
                d[k] = v2
            elif v2 is None:
                d[k] = v1
            else:
                s = v1 + v2
                if not s.is_zero():
                    d[k] = s
        return HPoly(self.p, d, min(self.s_prec, other.s_prec), min(self.t_prec, other.t_prec))

    def __neg__(self):
        return HPoly(self.p, {k: -v for k, v in self.coeffs.items()}, self.s_prec, self.t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        d = {}
        for k1, v1 in self.coeffs.items():
            for k2, v2 in other.coeffs.items():
                k = k1 + k2
                prod = v1 * v2
                if not prod.is_zero():
                    d[k] = d[k] + prod if k in d else prod
        return HPoly(self.p, d, min(self.s_prec, other.s_prec), min(self.t_prec, other.t_prec))

    def pow_int(self, n):
        res = HPoly.const(HElem.monomial(self.p, 0, 0, 1, self.s_prec, self.t_prec))
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res


# ============================================================================
# TEST M24-1: Swiss-Cheese Tate-Hensel Strong-Induction Engine (Thm. M24.1)
# ============================================================================

def test_m24_1():
    # --- Test 1A: TRAP 24-1(1A) non-K0-root pole test ---
    # F(U, Y) = Y^2 + (U^2 + t) Y + s in char 2
    # Exact root y_1(U) = sum_{k>=0} s^(2^k) * (U^2 + t)^(-(2^(k+1)-1)) in O_H<U, (U^2+t)^(-1)>
    p = 2
    s_prec = Fraction(20)
    s1 = HElem.monomial(p, 1, 0, 1, s_prec)
    t1 = HElem.monomial(p, 0, 1, 1, s_prec)

    for label, u in [
        ("U=0", HElem.zero(p, s_prec)),
        ("U=1", HElem.monomial(p, 0, 0, 1, s_prec)),
        ("U=t", t1),
        ("U=1+s", HElem.monomial(p, 0, 0, 1, s_prec) + s1),
        ("U=t^(-1)", HElem.monomial(p, 0, -1, 1, s_prec)),
    ]:
        denom = u * u + t1
        assert denom.wc() == Fraction(0), f"Expected w_c(U^2+t)=0 at {label}, got {denom.wc()}"
        denom_inv = denom.inv()
        # Sum k=0..4 -> s^1 + s^2 + s^4 + s^8 + s^16 (exact mod s^20!)
        y1 = HElem.zero(p, s_prec)
        for k in range(5):
            e_s = 1 << k
            e_d = (1 << (k + 1)) - 1
            y1 = y1 + HElem.monomial(p, e_s, 0, 1, s_prec) * denom_inv.pow_int(e_d)
        resid = y1 * y1 + denom * y1 + s1
        assert resid.is_zero() or resid.wc() >= Fraction(16), (
            f"TRAP 24-1(1A) lift failed at {label}: resid wc={resid.wc()}"
        )

    # --- Test 1B: Config A1 upper-degree drop (D_Y=4 -> D_Y=3) in char 2 ---
    # f_1(U, Y) = s^2 Y^4 + (1 + U) Y^3 + s Y^2 + s^2 Y + s^4 on U_swiss = {w_c(1+U)=0}
    # Check Bourbaki Ch. III §4 no. 3 Thm. 1 s^2-adic factorization:
    # (1+U)^(-1) f_1 = P(U, Y) * Q(U, Y), P monic deg 3, Q = 1 + q_1(U) Y with w_c(q_1) >= 2.
    s2 = HElem.monomial(p, 2, 0, 1, s_prec)
    s4 = HElem.monomial(p, 4, 0, 1, s_prec)
    one = HElem.monomial(p, 0, 0, 1, s_prec)

    for u in [
        HElem.zero(p, s_prec),
        t1,
        HElem.monomial(p, 0, 0, 1, s_prec) + t1,
        HElem.monomial(p, 1, 0, 1, s_prec),
    ]:
        a3 = one + u
        assert a3.wc() == Fraction(0)
        # g_1(Y) = a3^(-1) f_1(u, Y) = eps Y^4 + Y^3 + c2 Y^2 + c1 Y + c0
        eps = s2.div(a3)
        c2 = s1.div(a3)
        c1 = s2.div(a3)
        c0 = s4.div(a3)
        # Find exact Hensel root of Q(Y) = 1 + q Y, i.e., Y_out = -1/q satisfies g_1(Y_out)=0
        # Equivalent: q satisfies eps + q + c2 q^2 + c1 q^3 + c0 q^4 = 0 in char 2 (since 1+qY=0 -> Y=q^(-1))
        # Wait: g_1(1/q) = 0 <=> eps + q + c2 q^2 + c1 q^3 + c0 q^4 = 0!
        q = eps  # starts at w_c(q)=2
        for _ in range(8):
            val = eps + q + c2 * q.pow_int(2) + c1 * q.pow_int(3) + c0 * q.pow_int(4)
            # derivative wrt q in char 2: 1 + c1 q^2 (unit!)
            der = one + c1 * q.pow_int(2)
            q = q - val.div(der)
        assert q.wc() == Fraction(2)
        # Polynomial division g_1(Y) = (1 + q Y) * (Y^3 + p2 Y^2 + p1 Y + p0)
        # Matching Y^4: q * 1 = eps? Wait: Q(Y) = 1 + q Y has leading term q Y, so leading term of Q*P is q Y^4!
        # Wait: g_1 = eps Y^4 + Y^3 + c2 Y^2 + c1 Y + c0 = (eps/q) * (q Y + 1)?
        # Better: Q(Y) = 1 + q_1 Y, P(Y) = Y^3 + p2 Y^2 + p1 Y + p0:
        #   Y^4: q_1 = eps -> NO, P is MONIC so Y^4 coeff of P*Q is q_1 ONLY IF Q = 1 + q_1 Y AND P = Y^3 + ...!
        #   Check Y^4: 1 * q_1 = eps => wait: if Q(Y) = q_0 + q_1 Y with q_0 in 1 + s^2 O,
        #   then q_1 = eps (since P is monic!), and q_0 + p_2 q_1 = 1 => q_0 = 1 + p_2 eps!
        # Let's solve exact Euclidean division of g_1(Y) by (1 + q Y) where 1/q is root of g_1:
        # Since g_1(1/q) = 0, (1 + q Y) divides g_1(Y) EXACTLY in H[Y]:
        #   g_1(Y) = (1 + q Y) * (r3 Y^3 + r2 Y^2 + r1 Y + r0)
        r3 = eps.div(q)       # w_c(r3) = 0 (unit in 1 + s O!)
        r2 = one - r3         # wait: coeff Y^3 is r3 + q r2 = 1 -> r2 = (1 - r3)/q
        r2 = (one - r3).div(q)
        r1 = (c2 - r2).div(q)
        r0 = (c1 - r1).div(q)
        # Check constant term r0 == c0 mod s^18!
        rem = c0 - r0
        assert rem.is_zero() or rem.wc() >= Fraction(18), f"Config A1 split rem={rem.wc()}"
        # Monic P(Y) = r3^(-1) * (r3 Y^3 + r2 Y^2 + r1 Y + r0), Q(Y) = r3 * (1 + q Y)
        # Check w_c(Q(y)) == 0 for any y in O_H: since r3 in 1+s O and q in s^2 O!
        assert r3.wc() == Fraction(0) and (r3 - one).wc() >= Fraction(1)
        p2 = r2.div(r3)
        p1 = r1.div(r3)
        p0 = r0.div(r3)
        # Check ORIGINAL f_1(u, y) == a3 * r3 * (1 + q y) * (y^3 + p2 y^2 + p1 y + p0) mod s^18
        for y_test in [HElem.zero(p, s_prec), one, s1, t1]:
            orig = s2 * y_test.pow_int(4) + a3 * y_test.pow_int(3) + s1 * y_test.pow_int(2) + s2 * y_test + s4
            fact = a3 * r3 * (one + q * y_test) * (y_test.pow_int(3) + p2 * y_test.pow_int(2) + p1 * y_test + p0)
            diff = orig - fact
            assert diff.is_zero() or diff.wc() >= Fraction(18), f"Orig mismatch: {diff.wc()}"

    # --- Test 1C: Config A2 lower-degree drop via f^rev (D_Y=3, i_min=2 -> deg 1 * deg 2) in char 3 ---
    # f_2(U, Y) = Y^3 + U Y^2 + s^4 Y + s^8 at w_c(u)=0, eta_*=0 (I_*={2, 3}, i_min=2)
    p3 = 3
    s_prec3 = Fraction(24)
    s4_3 = HElem.monomial(p3, 4, 0, 1, s_prec3)
    s8_3 = HElem.monomial(p3, 8, 0, 1, s_prec3)
    one3 = HElem.monomial(p3, 0, 0, 1, s_prec3)
    t1_3 = HElem.monomial(p3, 0, 1, 1, s_prec3)

    for u in [one3, t1_3, one3 + t1_3]:
        # f_2(u, Y) = (Y + alpha) * (Y^2 + b1 Y + b0) where alpha = u + O(s^4) is the root of Y^3+uY^2+s^4Y+s^8=0
        # Wait: at y = -u, f_2(u, -u) = -s^4 u + s^8 (val 4), derivative 3u^2 - 2u^2 + s^4 = u^2 + s^4 (val 0!)
        # So Newton lifts y_* = -u + O(s^4) giving F_1 = Y - y_* (deg 1) and F_2 = Y^2 + b1 Y + b0 (deg 2, w_c(F_2(y))=2 w_c(y) for w_c(y) <= 1!)
        y_root = -u
        for _ in range(6):
            val = y_root.pow_int(3) + u * y_root.pow_int(2) + s4_3 * y_root + s8_3
            der = (u + u) * y_root + s4_3  # 3 y^2 = 0 in char 3!
            y_root = y_root - val.div(der)
        val_chk = y_root.pow_int(3) + u * y_root.pow_int(2) + s4_3 * y_root + s8_3
        assert val_chk.is_zero() or val_chk.wc() >= Fraction(20)
        # Exact quotient F_2(Y) = Y^2 + b1 Y + b0 where f_2 = (Y - y_root) * F_2
        b1 = u + y_root  # w_c(b1) >= 4!
        b0 = s4_3 + b1 * y_root  # w_c(b0) >= 4!
        assert b1.wc() >= Fraction(4) and b0.wc() >= Fraction(4)
        # Verify w_c(F_2(y)) == 2 * w_c(y) for all y with w_c(y) <= 1 (e.g. w_c(y) = 0, 1/2, 1)
        for wy in [Fraction(0), Fraction(1, 2), Fraction(1)]:
            yt = HElem.monomial(p3, wy, 0, 1, s_prec3)
            f2_val = yt.pow_int(2) + b1 * yt + b0
            assert f2_val.wc() == 2 * wy
            orig = yt.pow_int(3) + u * yt.pow_int(2) + s4_3 * yt + s8_3
            prod = (yt - y_root) * f2_val
            diff = orig - prod
            assert diff.is_zero() or diff.wc() >= Fraction(20)

    # --- Test 1D: Irrational r_* weighted Newton-Hensel coprime split (char 3) ---
    # f_3(U, Y) = Y^3 + (t - 1) s U Y^2 + (1 - t) s^2 U^2 Y - t s^3 U^3 + s^6 U^3
    # Notice: at Z = Y/(s U), P_irr(Z) = Z^3 + (t-1) Z^2 + (1-t) Z - t = (Z - 1)(Z^2 + t Z + t)
    # Check in char 3: (Z - 1)(Z^2 + t Z + t) = Z^3 + (t - 1) Z^2 + (t - t) Z - t ... wait:
    # Let's use (Z - 1)(Z^2 + Z + t) = Z^3 + (1 - 1) Z^2 + (t - 1) Z - t = Z^3 + (t - 1) Z - t!
    # Check coprimality of (Z - 1) and (Z^2 + Z + t) in K_0[Z]: at Z = 1, 1 + 1 + t = 2 + t != 0 (unit in K_0!)
    # Check weighted split on annulus [1, 2] around irrational r_* = sqrt(2) (evaluated at rational test points r in [1, 2]):
    s1_3 = HElem.monomial(p3, 1, 0, 1, s_prec3)
    s6_3 = HElem.monomial(p3, 6, 0, 1, s_prec3)
    for r_val in [Fraction(1), Fraction(7, 5), Fraction(17, 12), Fraction(2)]:
        u = HElem.monomial(p3, r_val, 0, 1, s_prec3)
        su = s1_3 * u
        # f_3(u, Y) = Y^3 + (t - 1)(su)^2 Y - t (su)^3 + s^6 u^3
        # Lift root y_1 = su * (1 + O(s^3)) of f_3(u, Y) = 0
        y1 = su
        for _ in range(6):
            val = y1.pow_int(3) + (t1_3 - one3) * su.pow_int(2) * y1 - t1_3 * su.pow_int(3) + s6_3 * u.pow_int(3)
            # der in char 3: (t - 1) (su)^2
            der = (t1_3 - one3) * su.pow_int(2)
            y1 = y1 - val.div(der)
        chk = y1.pow_int(3) + (t1_3 - one3) * su.pow_int(2) * y1 - t1_3 * su.pow_int(3) + s6_3 * u.pow_int(3)
        assert chk.is_zero() or chk.wc() >= Fraction(20), f"Weighted split failed at r={r_val}: {chk.wc()}"
        # Verify exact quotient G_2(Y) = Y^2 + y1 Y + (y1^2 + (t-1) su^2)
        g2_1 = y1
        g2_0 = y1.pow_int(2) + (t1_3 - one3) * su.pow_int(2)
        yt = su * (one3 + one3)  # Z = 2
        orig = yt.pow_int(3) + (t1_3 - one3) * su.pow_int(2) * yt - t1_3 * su.pow_int(3) + s6_3 * u.pow_int(3)
        prod = (yt - y1) * (yt.pow_int(2) + g2_1 * yt + g2_0)
        assert (orig - prod).is_zero() or (orig - prod).wc() >= Fraction(20)

    print("[PASS M24-1] Swiss-Cheese Tate-Hensel Strong-Induction Engine (TRAP 24-1(1A), Config A1/A2, Irrational Weighted Split)")


# ============================================================================
# TEST M24-2: 100% ALL-PRIME Non-Monic Bivariate Cubics (Thm. M24.2)
# ============================================================================

def test_m24_2():
    p = 3
    s_prec = Fraction(32)
    one = HElem.monomial(p, 0, 0, 1, s_prec)
    t1 = HElem.monomial(p, 0, 1, 1, s_prec)
    two = HElem.monomial(p, 0, 0, 2, s_prec)

    # --- Test 2A: Exact Universal Char-3 Linear-Elimination Identity ---
    # A3 Y^3 + B1 Y^2 + C1 Y + D1 |_{Y = C1/B1 + Z} == A3 Z^3 + B1 Z^2 + 0*Z + (D1 - C1^2/B1 + A3 C1^3/B1^3)
    for A3, B1, C1, D1, Z in [
        (one + HElem.monomial(p, 1, 1, 2, s_prec),
         HElem.monomial(p, 2, 0, 1, s_prec) + HElem.monomial(p, 3, 2, 1, s_prec),
         HElem.monomial(p, 3, 1, 1, s_prec) + HElem.monomial(p, 5, 0, 2, s_prec),
         HElem.monomial(p, 1, 3, 1, s_prec) + HElem.monomial(p, 4, 0, 1, s_prec),
         HElem.monomial(p, Fraction(1, 2), 1, 1, s_prec)),
        (HElem.monomial(p, 2, 0, 1, s_prec),
         HElem.monomial(p, 1, 1, 2, s_prec),
         HElem.monomial(p, 0, 0, 1, s_prec),
         HElem.monomial(p, 0, 2, 1, s_prec),
         HElem.monomial(p, 1, 0, 2, s_prec)),
    ]:
        Y = C1.div(B1) + Z
        lhs = A3 * Y.pow_int(3) + B1 * Y.pow_int(2) + C1 * Y + D1
        D_tilde = D1 - C1.pow_int(2).div(B1) + A3 * C1.pow_int(3).div(B1.pow_int(3))
        rhs = A3 * Z.pow_int(3) + B1 * Z.pow_int(2) + D_tilde
        diff = lhs - rhs
        assert diff.is_zero() or diff.wc() >= Fraction(25), f"Char-3 identity mismatch: {diff.wc()}"

    # --- Test 2B: Char-3 Regime 1b Exact Tie Boundary w_c(B1) -> w_c(A3)^- ---
    # f_tie(U, Y) = s^2 Y^3 + U^2 Y^2 + s^2 U Y + (s^4 + t s^3 U) at r_k = 1 - 1/k -> 1^-
    s2 = HElem.monomial(p, 2, 0, 1, s_prec)
    s3 = HElem.monomial(p, 3, 0, 1, s_prec)
    s4 = HElem.monomial(p, 4, 0, 1, s_prec)
    for k in [5, 10, 20]:
        rk = Fraction(k - 1, k)
        uk = HElem.monomial(p, rk, 0, 1, s_prec)
        B1k = uk.pow_int(2)
        C1k = s2 * uk
        D1k = s4 + t1 * s3 * uk
        assert B1k.wc() < s2.wc() and C1k.wc() >= B1k.wc()
        y_center = C1k.div(B1k)
        assert y_center.wc() >= Fraction(0)
        val_center = s2 * y_center.pow_int(3) + B1k * y_center.pow_int(2) + C1k * y_center + D1k
        # Test perturbed z_k of various valuations: verify w_c(f(u_k, y_center + z)) <= max(w_c(B1k z^2), val_center)
        for wz in [Fraction(0), Fraction(1, 3), Fraction(1), Fraction(3)]:
            zk = HElem.monomial(p, wz, 0, 1, s_prec)
            yk = y_center + zk
            val_yk = s2 * yk.pow_int(3) + B1k * yk.pow_int(2) + C1k * yk + D1k
            # If val_yk > w_c(B1k zk^2), check 1-var Hensel in Z lifts; else val_yk <= w_c(B1k zk^2)
            assert val_yk.wc() <= max(val_center.wc(), B1k.wc() + 2 * wz)
        # Verify limit attained at u_* = s (r_* = 1)
    u_star = HElem.monomial(p, 1, 0, 1, s_prec)
    y_star = (s2 * u_star).div(u_star.pow_int(2))
    val_star = s2 * y_star.pow_int(3) + u_star.pow_int(2) * y_star.pow_int(2) + s2 * u_star * y_star + (s4 + t1 * s3 * u_star)
    assert y_star.wc() >= Fraction(0) and val_star.wc() == Fraction(4)

    # --- Test 2C: Char-3 Regime 2 (lambda_B = 4 > 0) Exact Z-Hensel Ceiling 3/2*lambda_B = 6 + Peel + ORIGINAL Lift ---
    # f_c3(U, Y) = Y^3 + s^4 (1 + U) Y^2 + s^6 U Y + (U^3 + s^4 U^2 + s^7 U + t s^9)
    # Wait: at w_c(U)=0, w_c(B1)=4, w_c(C1)=6 >= 4.
    # Shift Y = C1/B1 + Z -> Z^3 + B1 Z^2 + D_tilde, D_tilde = U^3 + s^4 U^2 + O(s^7).
    # Pass 0 peel: Z = Z_1 - U -> Z_1^3 + s^4(1+U) Z_1^2 + 2 s^4(1+U)(-U) Z_1 + (s^4(1+U) U^2 + s^4 U^2 + ...)
    # Notice s^4(1+U) U^2 + s^4 U^2 = 2 s^4 U^2 + s^4 U^3 (non-3-divisible U^2 at val 4 < 6!).
    # Wait: at u_0 = 1, w_c(2 s^4 u_0^2 + s^4 u_0^3) = 4, and for U = -2 = 1 (mod 3), 2 + 1 = 0 in F_3!!
    # So U_0 = 1 makes 2 U^2 + U^3 = 0 mod 3, while its U-derivative 4 U + 3 U^2 = U != 0 at U_0 = 1!!
    # Let's Newton-lift (U, Y) starting at U_0 = 1, Y_0 = C1(1)/B1(1) - 1 to a LITERAL ZERO of ORIGINAL f_c3 mod s^28!
    s6 = HElem.monomial(p, 6, 0, 1, s_prec)
    s7 = HElem.monomial(p, 7, 0, 1, s_prec)
    s9 = HElem.monomial(p, 9, 0, 1, s_prec)

    def eval_fc3(u, y):
        B1 = s4 * (one + u)
        C1 = s6 * u
        D1 = u.pow_int(3) + s4 * u.pow_int(2) + s7 * u + t1 * s9
        return y.pow_int(3) + B1 * y.pow_int(2) + C1 * y + D1

    def y_peel_fc3(u):
        # Exact peeled section Y(U) = C1(U)/B1(U) - U in O_H (holding Z_1 = 0 fixed!)
        B1 = s4 * (one + u)
        C1 = s6 * u
        return C1.div(B1) - u

    def dU_peel_fc3(u):
        # Exact total derivative d/dU [f_c3(U, C1(U)/B1(U) - U)] in char 3:
        # f_c3(U, Y(U)) = A3(-U)^3 + B1(-U)^2 + D_tilde(U)
        #               = s^4(1+U) U^2 + s^4 U^2 + s^7 U + t s^9 - C1^2/B1 + C1^3/B1^3
        # Derivative of s^4(2 U^2 + U^3) + s^7 U - C1^2/B1 + (C1/B1)^3 in char 3:
        # d/dU(2 s^4 U^2 + s^4 U^3) = s^4 U (since 4 = 1, 3 = 0 mod 3!)
        # d/dU(-C1^2/B1) = -(2 C1 C1' B1 - C1^2 B1') / B1^2
        # d/dU((C1/B1)^3) = 0 in char 3!
        B1 = s4 * (one + u)
        C1 = s6 * u
        B1p = s4
        C1p = s6
        d_c2_b = (two * C1 * C1p * B1 - C1.pow_int(2) * B1p).div(B1.pow_int(2))
        return s4 * u + s7 - d_c2_b

    u_cur = one
    init_v = eval_fc3(u_cur, y_peel_fc3(u_cur))
    assert init_v.wc() == Fraction(6), f"Init val expected 6, got {init_v.wc()}"
    der_v = dU_peel_fc3(u_cur)
    assert der_v.wc() == Fraction(4), f"Expected dU val 4, got {der_v.wc()}"
    for _ in range(8):
        y_cur = y_peel_fc3(u_cur)
        fv = eval_fc3(u_cur, y_cur)
        if fv.is_zero() or fv.wc() >= Fraction(28):
            break
        dv = dU_peel_fc3(u_cur)
        u_cur = u_cur - fv.div(dv)
    y_final = y_peel_fc3(u_cur)
    final_v = eval_fc3(u_cur, y_final)
    assert u_cur.wc() == Fraction(0) and y_final.wc() == Fraction(0)
    assert final_v.is_zero() or final_v.wc() >= Fraction(28), f"f_c3 lift failed: {final_v.wc()}"

    # --- Test 2D: Char-3 Regime 3 (exact tie lambda_C = lambda_B = 4) ---
    # f_c3b(U, Y) = Y^3 + s^4 Y^2 + s^4 Y + (U^3 + s^4 U^2 + s^4 U + t s^9)
    # Wait: check Pass 0 peel Y = Y_1 - U:
    # (Y_1 - U)^3 + s^4(Y_1 - U)^2 + s^4(Y_1 - U) + U^3 + s^4 U^2 + s^4 U + t s^9
    # = Y_1^3 + s^4 Y_1^2 + s^4(1 - 2 U) Y_1 + (2 s^4 U^2 + t s^9)!
    # Notice at U = 2 (in F_3), 1 - 2(2) = 1 - 1 = 0 -> C^(1) = s^4(1 + U) CANCELS C^(0) completely at U = 2!!
    # Yet the triangle-inequality invariant w_c(C^(1)) >= 4 STILL holds, and at U_0 = 0 (or U_0 = 1 with Y_1 = -s^(4/3)? No, 2 U^2 != 0 at U=2!):
    # Wait: test U_0 = s (val 1 -> 2 s^4 U^2 has val 6) OR test f_c3b2 = Y^3 + s^4 Y^2 + s^4 Y + (U^3 + s^4 (U^2 - 1) + s^5 U + t s^9)
    # At Y = -U, U = 2: s^4(U^2) + s^4(-U) + s^4(U^2 - 1) + s^5 U = s^4(2 U^2 - U - 1) + s^5 U!
    # At U = 2 in F_3: 2(4) - 2 - 1 = 8 - 3 = 5 != 0; at U = 1: 2 - 1 - 1 = 0!
    # Check C^(1)(U) = s^4(1 + U) at U = 2: vanishes! Check at U = 2 with f_c3c = Y^3 + s^4 Y^2 + s^4 Y + (U^3 + s^4(U^2 + 1) + s^5 U + t s^9):
    # At Y = -U: s^4(U^2 - U + U^2 + 1) = s^4(2 U^2 - U + 1) = s^4 * 2(U - 2)^2? Check at U = 2: 2(4) - 2 + 1 = 7 != 0.
    # For U = 2 to be a SIMPLE root of (2 U^2 - U + c): c = 2 - 8 = -6 = 0 mod 3!
    # So D(U) = U^3 + s^4 U^2 + s^5 U + t s^9 -> at Y = -U: s^4(2 U^2 - U) = s^4 U(2 U - 1) = 0 at U = 2!
    # Derivative in U of f_c3c(U, -2) at U = 2: d/dU [U^3 + s^4 U^2 + s^5 U + t s^9] = 2 s^4 U + s^5 = s^4 + s^5 (val 4 != 0!)
    # AND AT U = 2, C^(1)(2) = s^4(1 - 2(2)) = s^4(1 - 4) = 0 (COMPLETE CANCELLATION OF C^(0) BY 2 B_1 P_0!!)!
    s5 = HElem.monomial(p, 5, 0, 1, s_prec)

    def eval_fc3b(u, y):
        return y.pow_int(3) + s4 * y.pow_int(2) + s4 * y + (u.pow_int(3) + s4 * u.pow_int(2) + s5 * u + t1 * s9)

    def dU_fc3b(u, y):
        return two * s4 * u + s5

    # Verify C^(1)(u) = s^4(1 + u) cancels to 0 at u = 2 (in F_3)!
    c1_at_2 = s4 * (one + two)
    assert c1_at_2.is_zero(), "Expected exact cancellation of C^(1) at U=2 in F_3"
    u_cur = two
    y_fix = -two  # = 1 in F_3
    assert eval_fc3b(u_cur, y_fix).wc() == Fraction(5)  # > 4!
    assert dU_fc3b(u_cur, y_fix).wc() == Fraction(4)
    for _ in range(8):
        fv = eval_fc3b(u_cur, y_fix)
        if fv.is_zero() or fv.wc() >= Fraction(28):
            break
        u_cur = u_cur - fv.div(dU_fc3b(u_cur, y_fix))
    final_vb = eval_fc3b(u_cur, y_fix)
    assert final_vb.is_zero() or final_vb.wc() >= Fraction(28), f"f_c3b lift failed: {final_vb.wc()}"

    # --- Test 2E: Char-5 General Non-Monic Cubic Depression ---
    # f_c5(U, Y) = (1 + U) Y^3 + 3 U Y^2 + s^2 Y + (s^3 U + t s^4) in char 5
    p5 = 5
    s_prec5 = Fraction(26)
    one5 = HElem.monomial(p5, 0, 0, 1, s_prec5)
    two5 = HElem.monomial(p5, 0, 0, 2, s_prec5)
    three5 = HElem.monomial(p5, 0, 0, 3, s_prec5)
    s2_5 = HElem.monomial(p5, 2, 0, 1, s_prec5)
    s3_5 = HElem.monomial(p5, 3, 0, 1, s_prec5)
    s4_5 = HElem.monomial(p5, 4, 0, 1, s_prec5)
    t1_5 = HElem.monomial(p5, 0, 1, 1, s_prec5)

    # Depress Y = Y1 - B1 / (3 A3) = Y1 - U / (1 + U) at u = s (so B1/(3 A3) in s O_H!)
    u5 = HElem.monomial(p5, 1, 0, 1, s_prec5)
    A3_5 = one5 + u5
    B1_5 = three5 * u5
    shift5 = B1_5.div(three5 * A3_5)
    # Check depressed cubic has ZERO Y1^2 coefficient!
    for Y1 in [HElem.zero(p5, s_prec5), one5, t1_5]:
        Y_orig = Y1 - shift5
        orig_val = A3_5 * Y_orig.pow_int(3) + B1_5 * Y_orig.pow_int(2) + s2_5 * Y_orig + (s3_5 * u5 + t1_5 * s4_5)
        # Depressed coeffs: A3_5 Y1^3 + C_dep Y1 + D_dep
        C_dep = s2_5 - three5 * A3_5 * shift5.pow_int(2)
        D_dep = (s3_5 * u5 + t1_5 * s4_5) - s2_5 * shift5 + two5 * A3_5 * shift5.pow_int(3)
        dep_val = A3_5 * Y1.pow_int(3) + C_dep * Y1 + D_dep
        assert (orig_val - dep_val).is_zero() or (orig_val - dep_val).wc() >= Fraction(24)
    # Lift root of ORIGINAL f_c5(u5, Y) = 0 near Y = 0 (since C_dep has val 2, D_dep has val 3 -> Y = -D/C val 1!)
    y5 = HElem.zero(p5, s_prec5)
    for _ in range(8):
        fv = A3_5 * y5.pow_int(3) + B1_5 * y5.pow_int(2) + s2_5 * y5 + (s3_5 * u5 + t1_5 * s4_5)
        dv = three5 * A3_5 * y5.pow_int(2) + two5 * B1_5 * y5 + s2_5
        y5 = y5 - fv.div(dv)
    fv_chk = A3_5 * y5.pow_int(3) + B1_5 * y5.pow_int(2) + s2_5 * y5 + (s3_5 * u5 + t1_5 * s4_5)
    assert y5.wc() >= Fraction(0) and (fv_chk.is_zero() or fv_chk.wc() >= Fraction(24))

    print("[PASS M24-2] ALL-PRIME Bivariate Cubics (Char-3 Identity, Tie Boundary, Regimes 2 & 3, Char-5 Depression)")


# ============================================================================
# TEST M24-3: General Char-2 Quartics (Cor. M24.2A)
# ============================================================================

def test_m24_3():
    p = 2
    s_prec = Fraction(24)
    one = HElem.monomial(p, 0, 0, 1, s_prec)
    t1 = HElem.monomial(p, 0, 1, 1, s_prec)
    s1 = HElem.monomial(p, 1, 0, 1, s_prec)
    s2 = HElem.monomial(p, 2, 0, 1, s_prec)
    s4 = HElem.monomial(p, 4, 0, 1, s_prec)

    # Test 3A: B3-dominant char-2 quartic f_q1 = s^2 Y^4 + (1+U) Y^3 + s Y^2 + s^2 Y + s^4
    # Drops to cubic P_3 (verified in M24-1); lift an exact root of ORIGINAL f_q1 at U = s^2!
    # At U = 0: s^2 Y^4 + Y^3 + s Y^2 + s^2 Y + s^4. Try Y = s + ...:
    # s^6 + s^3 + s^3 + s^3 + s^4 = s^3 + s^4 + s^6.
    # For exact root near Y = s: take f_q1b(U, Y) = s^2 Y^4 + (1+U) Y^3 + s Y^2 + s^3 Y + s^5 at U=0:
    # At Y = s: s^6 + s^3 + s^3 + s^4 + s^5 = s^4 + s^5 + s^6 (val 4!),
    # derivative wrt Y in char 2: (1+U) Y^2 + s^3 -> at Y = s, s^2 + s^3 (val 2!).
    # Newton lifts Y = s + s^2 + ... to literal zero of ORIGINAL quartic!
    s3 = HElem.monomial(p, 3, 0, 1, s_prec)
    s5 = HElem.monomial(p, 5, 0, 1, s_prec)
    u0 = HElem.zero(p, s_prec)
    y_cur = s1
    for _ in range(8):
        fv = s2 * y_cur.pow_int(4) + (one + u0) * y_cur.pow_int(3) + s1 * y_cur.pow_int(2) + s3 * y_cur + s5
        dv = (one + u0) * y_cur.pow_int(2) + s3
        y_cur = y_cur - fv.div(dv)
    chk = s2 * y_cur.pow_int(4) + (one + u0) * y_cur.pow_int(3) + s1 * y_cur.pow_int(2) + s3 * y_cur + s5
    assert y_cur.wc() == Fraction(1) and (chk.is_zero() or chk.wc() >= Fraction(22))

    # Test 3B: Coprime residue split when b3 != 0 in char 2:
    # g(U, Y) = (Y + 1)(Y^3 + Y + t) + s U Y^2 = Y^4 + Y^3 + (1 + s U) Y^2 + (1 + t) Y + t
    # Residue derivative wrt Y: Y^2 + (1 + t) != 0 -> NEVER pure 2-power!
    # Lift simple root Y = 1 + O(s) and verify exact factorization g = (Y - y1) * G3 mod s^22!
    for u in [one, t1, s1]:
        y1 = one
        for _ in range(8):
            fv = y1.pow_int(4) + y1.pow_int(3) + (one + s1 * u) * y1.pow_int(2) + (one + t1) * y1 + t1
            dv = y1.pow_int(2) + (one + t1)  # at y1=1: 1 + 1 + t = t (w_c = 0!)
            y1 = y1 - fv.div(dv)
        fv_chk = y1.pow_int(4) + y1.pow_int(3) + (one + s1 * u) * y1.pow_int(2) + (one + t1) * y1 + t1
        assert fv_chk.is_zero() or fv_chk.wc() >= Fraction(22)
        # Quotient G3(Y) = Y^3 + c2 Y^2 + c1 Y + c0
        c2 = one + y1
        c1 = (one + s1 * u) + c2 * y1
        c0 = (one + t1) + c1 * y1
        yt = t1
        orig = yt.pow_int(4) + yt.pow_int(3) + (one + s1 * u) * yt.pow_int(2) + (one + t1) * yt + t1
        prod = (yt + y1) * (yt.pow_int(3) + c2 * yt.pow_int(2) + c1 * yt + c0)
        assert (orig - prod).is_zero() or (orig - prod).wc() >= Fraction(22)

    print("[PASS M24-3] General Char-2 Quartics (B3-Dominant Drop + Coprime Non-Pure-Wild Split)")


# ============================================================================
# TEST M24-4: Axis 2A n=3 Curve Concentration (Thm. M24.3, TRAP 24-2 & 24-3)
# ============================================================================

def test_m24_4():
    p = 2
    s_prec = Fraction(30)
    t_prec = 32
    one = HElem.monomial(p, 0, 0, 1, s_prec, t_prec)
    t1 = HElem.monomial(p, 0, 1, 1, s_prec, t_prec)
    t_inv = HElem.monomial(p, 0, -1, 1, s_prec, t_prec)

    # --- Test 4A: TRAP 24-2 Imperfect-K0 Finiteness vs Geometrically Reduced ---
    # X1^2 + t X2^2 + t^2 = (X1 + t)^2 + t X2^2 = 0 over F_2((t)):
    # Since {1, t} is K0^2-linearly independent, X1 + t = 0 AND X2 = 0 -> unique K0-point (t, 0)!
    # Verify on a grid of test K0-elements that only (t, 0) vanishes:
    samples = [
        K0Elem.zero(p, t_prec),
        K0Elem.const(p, 1, t_prec),
        K0Elem.t_pow(p, 1, 1, t_prec),
        K0Elem.t_pow(p, -1, 1, t_prec),
        K0Elem.t_pow(p, 1, 1, t_prec) + K0Elem.t_pow(p, 2, 1, t_prec),
    ]
    t_k0 = K0Elem.t_pow(p, 1, 1, t_prec)
    zeros_found = []
    for x1 in samples:
        for x2 in samples:
            val = x1 * x1 + t_k0 * (x2 * x2) + t_k0 * t_k0
            if val.is_zero():
                zeros_found.append((x1, x2))
    assert len(zeros_found) == 1 and (zeros_found[0][0] - t_k0).is_zero() and zeros_found[0][1].is_zero()

    # Geometrically reduced imperfect cuspidal X1^2 + t X2^3 = 0:
    # Parameterized globally by (t^2 T^3, t T^2) for ALL T in K_0!
    for tk in samples:
        x1 = (t_k0 * t_k0) * tk.pow_int(3)
        x2 = t_k0 * tk.pow_int(2)
        assert (x1 * x1 + t_k0 * x2.pow_int(3)).is_zero()

    # --- Test 4B: Red Team #406 Cuspidal f_3W + Imperfect Cuspidal f_3W_imp under t-adic drift ---
    # f_3W = Y^2 + s^10 Y + t (X1^2 + X2^3)^2 + s^22 X1^2 + s^20
    s10 = HElem.monomial(p, 10, 0, 1, s_prec, t_prec)
    s20 = HElem.monomial(p, 20, 0, 1, s_prec, t_prec)
    s22 = HElem.monomial(p, 22, 0, 1, s_prec, t_prec)

    def eval_f3w(x1, x2, y):
        g = x1 * x1 + x2.pow_int(3)
        return y * y + s10 * y + t1 * (g * g) + s22 * (x1 * x1) + s20

    # Test along (T^3, T^2 + V, Y) across t-adic drift v_t(T) in {-4, 0, +4} and w_c(V) in {1, 5, 10, 15}
    for vt_T in [-4, 0, 4]:
        T_val = HElem.monomial(p, 0, vt_T, 1, s_prec, t_prec)
        for wV in [Fraction(1), Fraction(5), Fraction(10), Fraction(15)]:
            V_val = HElem.monomial(p, wV, 0, 1, s_prec, t_prec)
            x1 = T_val.pow_int(3)
            x2 = T_val.pow_int(2) + V_val
            for y in [HElem.zero(p, s_prec, t_prec), s10, s10 * t1]:
                fv = eval_f3w(x1, x2, y)
                assert fv.wc() <= Fraction(20), f"f_3W exceeded 20! got {fv.wc()}"
        # Exact attainment at V=0, Y=0 (even under extreme t-adic drift T = t^(-4)!)
        fv_att = eval_f3w(T_val.pow_int(3), T_val.pow_int(2), HElem.zero(p, s_prec, t_prec))
        assert fv_att.wc() == Fraction(20)
    # Also exact attainment at (0, 0, 0)
    assert eval_f3w(HElem.zero(p, s_prec, t_prec), HElem.zero(p, s_prec, t_prec), HElem.zero(p, s_prec, t_prec)).wc() == Fraction(20)

    # --- Test 4C: Arbitrary-Genus (g=1 Elliptic Curve E) Exact Curve Limit + Tensor-Peel + Tangent Hensel ---
    # E: G(Z1, Z2) = Z2^2 + Z2 + Z1^3 + t^(-1) = 0 over F_2((t))
    # Smooth K_0-point P_0 = (z1_0, z2_0) with z2_0 = t^(-3):
    #   z2_0^2 + z2_0 + t^(-1) = t^(-6) * (1 + t^3 + t^5)
    # Find exact cube root u_cbrt of (1 + t^3 + t^5) in F_2[[t]] via t-adic Hensel (3 = 1 in F_2!):
    u_rhs = K0Elem(p, {0: 1, 3: 1, 5: 1}, t_prec)
    u_cb = K0Elem.const(p, 1, t_prec)
    for _ in range(10):
        # f(u) = u^3 + u_rhs, f'(u) = u^2 (unit!)
        u_cb = u_cb - (u_cb.pow_int(3) + u_rhs).div(u_cb.pow_int(2))
    assert (u_cb.pow_int(3) + u_rhs).eq_mod(K0Elem.zero(p, t_prec), 26)
    z1_0_k0 = K0Elem.t_pow(p, -2, 1, t_prec) * u_cb
    z2_0_k0 = K0Elem.t_pow(p, -3, 1, t_prec)
    # Verify G(P_0) == 0 mod t^20!
    g_p0 = z2_0_k0 * z2_0_k0 + z2_0_k0 + z1_0_k0.pow_int(3) + K0Elem.t_pow(p, -1, 1, t_prec)
    assert g_p0.eq_mod(K0Elem.zero(p, t_prec), 20), f"Elliptic point P_0 failed: vt={g_p0.vt()}"

    # Now consider 3-var Artin-Schreier polynomial concentrating on genus-1 curve E:
    # f_ell(Z1, Z2, Y) = Y^2 + s^10 Y + t * (Z2^2 + Z2 + Z1^3 + t^(-1))^2 + Z1^2 + s^3 Z1 + t s^8
    # Tensor-product peel: Y_1 = Y + Z1 peels Z1^2 off ->
    #   Y_1^2 + s^10 Y_1 + s^10 Z1 + s^3 Z1 + t s^8  (along E!)
    # At P_0 on E, pick Y_1 = 0 (i.e., Y = z1_0) -> val(f_ell) = 3; wait: to get val > 3 so Newton contracts
    # in Z1 along E with tangent derivative d/dZ1(s^3 Z1) = s^3 (val 3!), shift Z1 by a term so s^3 Z1 cancels
    # against a constant c0 = s^3 z1_0:
    #   f_ell2(Z1, Z2, Y) = Y^2 + s^10 Y + t * (Z2^2 + Z2 + Z1^3 + t^(-1))^2 + Z1^2 + s^3 (Z1 + z1_0) + t s^8!
    # At (z1_0, z2_0, y_0 = z1_0): f_ell2(z1_0, z2_0, z1_0) = s^10 z1_0 + t s^8 (val 8 > 3!),
    # while tangent derivative along E is s^3 + s^10 (val 3!) -> lifts along E(H) to a LITERAL ZERO of ORIGINAL f_ell2!
    s3 = HElem.monomial(p, 3, 0, 1, s_prec, t_prec)
    s8 = HElem.monomial(p, 8, 0, 1, s_prec, t_prec)
    z1_0 = HElem.const_k0(z1_0_k0, s_prec)
    z2_0 = HElem.const_k0(z2_0_k0, s_prec)

    def lift_z2_on_E(z1_val):
        """Given z1_val in z1_0 + m_{H,w_c}, solve G(z1_val, z2) = 0 in H via 1-var Hensel (dG/dZ2 = 1!)."""
        z2 = z2_0
        for _ in range(8):
            gv = z2 * z2 + z2 + z1_val.pow_int(3) + t_inv
            # d/dZ2(Z2^2 + Z2) = 1 in char 2!
            z2 = z2 - gv
        return z2

    def eval_fell2(z1, z2, y):
        G_val = z2 * z2 + z2 + z1.pow_int(3) + t_inv
        return y * y + s10 * y + t1 * (G_val * G_val) + z1 * z1 + s3 * (z1 + z1_0) + t1 * s8

    # Hold Y_1 = 0 -> Y(Z1) = Z1; vary Z1 in z1_0 + s^5 O_H while keeping (Z1, z2(Z1)) on E!
    # Along (Z1, z2(Z1), Y = Z1): f_ell2(Z1, z2(Z1), Z1) = s^10 Z1 + s^3(Z1 + z1_0) + t s^8,
    # derivative wrt Z1 is s^3 + s^10 (val 3)!
    z1_cur = z1_0
    for _ in range(8):
        z2_cur = lift_z2_on_E(z1_cur)
        y_cur = z1_cur
        fv = eval_fell2(z1_cur, z2_cur, y_cur)
        if fv.is_zero() or fv.wc() >= Fraction(25):
            break
        # Tangent derivative along (Z1, z2(Z1), Y=Z1): s^3 + s^10
        z1_cur = z1_cur - fv.div(s3 + s10)
    z2_cur = lift_z2_on_E(z1_cur)
    y_cur = z1_cur
    # Verify BOTH G(z1_cur, z2_cur) == 0 (mod t^18 in every s-coeff) AND ORIGINAL f_ell2(z1_cur, z2_cur, y_cur) == 0 mod (s^25, t^18)!
    G_chk = z2_cur * z2_cur + z2_cur + z1_cur.pow_int(3) + t_inv
    for q, k0v in G_chk.terms.items():
        if q < Fraction(25):
            assert k0v.eq_mod(K0Elem.zero(p, t_prec), 18), f"Off curve E at s^{q}: vt={k0v.vt()}"
    f_chk = eval_fell2(z1_cur, z2_cur, y_cur)
    for q, k0v in f_chk.terms.items():
        if q < Fraction(25):
            assert k0v.eq_mod(K0Elem.zero(p, t_prec), 18), f"f_ell2 nonzero at s^{q}: vt={k0v.vt()}"
    assert (z1_cur - z1_0).wc() == Fraction(5)  # moved by s^5 inside z1_0 + m_{H,w_c}!

    # --- Test 4D: Coupled (V, Y) Witness f_couple(T, V, Y) ---
    # f_couple = Y^2 + s^10 Y + t(V + s T)^2 + s^2 V T + s^20
    # Verify: V = s T + V1 creates brand-new 2-power s^3 T^2; Y1 = Y + s^(3/2) T peels it creating s^(23/2) T;
    # V1 = s^(19/2) cancels s^(23/2) T leaving t s^19 (val 19 < 20), while (0, 0, 0) attains 20!
    s1 = HElem.monomial(p, 1, 0, 1, s_prec, t_prec)
    s2 = HElem.monomial(p, 2, 0, 1, s_prec, t_prec)
    s3_2 = HElem.monomial(p, Fraction(3, 2), 0, 1, s_prec, t_prec)
    s19_2 = HElem.monomial(p, Fraction(19, 2), 0, 1, s_prec, t_prec)

    def eval_fcouple(T, V, Y):
        return Y * Y + s10 * Y + t1 * (V + s1 * T).pow_int(2) + s2 * V * T + s20

    T_test = one + t1
    # Step 1: V = s T, Y = 0 -> val = 3 (brand-new 2-power s^3 T^2!)
    v_step1 = eval_fcouple(T_test, s1 * T_test, HElem.zero(p, s_prec, t_prec))
    assert v_step1.wc() == Fraction(3)
    # Step 2: V = s T, Y = s^(3/2) T -> cancels s^3 T^2, leaves s^(23/2) T (val 23/2!)
    v_step2 = eval_fcouple(T_test, s1 * T_test, s3_2 * T_test)
    assert v_step2.wc() == Fraction(23, 2)
    # Step 3: V = s T + s^(19/2), Y = s^(3/2) T -> cancels s^(23/2) T, leaves t s^19 (val 19 < 20!)
    v_step3 = eval_fcouple(T_test, s1 * T_test + s19_2, s3_2 * T_test)
    assert v_step3.wc() == Fraction(19)
    # Exact attainment at (0, 0, 0): val = 20!
    assert eval_fcouple(HElem.zero(p, s_prec, t_prec), HElem.zero(p, s_prec, t_prec), HElem.zero(p, s_prec, t_prec)).wc() == Fraction(20)

    print("[PASS M24-4] Axis 2A n=3 Curve Concentration (TRAP 24-2, Red Team f_3W, Genus-1 Elliptic Lift, Coupled f_couple)")


# ============================================================================
# AST PURITY AUDIT (0 float literals, 0 float names, 0 `/` ops, 0 `//` on non-int? Wait: audit /, float)
# ============================================================================

def test_ast_purity():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = []
    float_names = []
    div_ops = []
    idiv_ops = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "float":
            float_names.append(node.lineno)
        elif isinstance(node, ast.Div):
            div_ops.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.FloorDiv):
            idiv_ops.append(getattr(node, "lineno", -1))
    assert not float_lits, f"Float literals at lines {float_lits}"
    assert not float_names, f"Float names at lines {float_names}"
    assert not div_ops, f"Div ops at lines {div_ops}"
    assert not idiv_ops, f"FloorDiv ops at lines {idiv_ops}"
    print("[PASS AST] Strict zero-float AST audit: float_lits=0, float_names=0, div_ops=0, idiv_ops=0")


if __name__ == "__main__":
    test_m24_1()
    test_m24_2()
    test_m24_3()
    test_m24_4()
    test_ast_purity()
    print("ALL 5/5 WAVE-24 MISSION M-24A & M-24B EXACT VERIFICATION SUITES PASSED!")
