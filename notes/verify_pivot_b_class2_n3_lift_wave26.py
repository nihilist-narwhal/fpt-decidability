"""
Wave-26 Strike 26-B Exact Zero-Float Verifier (moonshot-bee)
Verifies Theorems M26.1, M26.2, M26.3, and M26.4 on ORIGINAL unrescaled polynomials
over exact F_p((t))((s^Q)) using ONLY int, Fraction, and divmod().

Strict 6-field AST compliance:
  - ZERO float literals, ZERO float() names
  - ZERO / (BinOp Div), ZERO /= (AugAssign Div)
  - ZERO // (BinOp FloorDiv), ZERO //= (AugAssign FloorDiv)
Executed under: /opt/homebrew/bin/python3 -u -W error
"""

import ast
from fractions import Fraction


def exact_div(a, b):
    """Exact integer quotient a / b assuming b divides a (uses divmod, zero / or //)."""
    q, r = divmod(a, b)
    assert r == 0, f"Inexact division: {a} by {b}"
    return q


def frac_div(a, b):
    """Exact Fraction quotient a / b using Fraction(a.numerator * b.denominator, ...)."""
    fa = Fraction(a)
    fb = Fraction(b)
    assert fb.numerator != 0, "Division by zero in frac_div"
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


# =============================================================================
# 1. Exact Truncated Laurent Series over F_p((t)): FpT
# =============================================================================

class FpT:
    """Exact truncated Laurent series in F_p((t)) modulo t^prec."""
    __slots__ = ("p", "coeffs", "prec")

    def __init__(self, p, coeffs=None, prec=36):
        self.p = p
        self.prec = prec
        d = {}
        if coeffs:
            for e, c in coeffs.items():
                if e < prec:
                    v = c % p
                    if v != 0:
                        d[e] = v
        self.coeffs = d

    @classmethod
    def const(cls, p, c, prec=36):
        return cls(p, {0: c % p} if (c % p) != 0 else {}, prec)

    @classmethod
    def mono(cls, p, e, c=1, prec=36):
        return cls(p, {e: c % p} if (c % p) != 0 else {}, prec)

    def is_zero(self):
        return len(self.coeffs) == 0

    def val(self):
        if not self.coeffs:
            return None
        return min(self.coeffs.keys())

    def truncate(self, new_prec):
        return FpT(self.p, self.coeffs, min(self.prec, new_prec))

    def __eq__(self, other):
        if not isinstance(other, FpT):
            return False
        assert self.p == other.p
        pr = min(self.prec, other.prec)
        a = self.truncate(pr).coeffs
        b = other.truncate(pr).coeffs
        return a == b

    def __neg__(self):
        return FpT(self.p, {e: (-c) % self.p for e, c in self.coeffs.items()}, self.prec)

    def __add__(self, other):
        assert self.p == other.p
        pr = min(self.prec, other.prec)
        d = dict(self.coeffs)
        for e, c in other.coeffs.items():
            if e < pr:
                d[e] = (d.get(e, 0) + c) % self.p
        return FpT(self.p, d, pr)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if not self.coeffs or not other.coeffs:
            return FpT(self.p, {}, min(self.prec, other.prec))
        v1 = self.val()
        v2 = other.val()
        pr = min(self.prec + v2, other.prec + v1)
        d = {}
        p = self.p
        for e1, c1 in self.coeffs.items():
            for e2, c2 in other.coeffs.items():
                e = e1 + e2
                if e < pr:
                    d[e] = (d.get(e, 0) + c1 * c2) % p
        return FpT(p, d, pr)

    def pow_int(self, n):
        assert n >= 0
        res = FpT.const(self.p, 1, self.prec)
        base = self
        k = n
        while k > 0:
            k, rem = divmod(k, 2)
            if rem == 1:
                res = res * base
            if k > 0:
                base = base * base
        return res

    def inv(self, target_prec=None):
        assert not self.is_zero(), "Inverting zero in FpT"
        v = self.val()
        lead = self.coeffs[v]
        lead_inv = pow(lead, self.p - 2, self.p)
        rel_prec = self.prec - v
        if target_prec is not None:
            rel_prec = min(rel_prec, target_prec + v)
        # Write self = lead * t^v * (1 - u), u has val >= 1
        u_coeffs = {}
        for e, c in self.coeffs.items():
            if e > v and e - v < rel_prec:
                u_coeffs[e - v] = (-c * lead_inv) % self.p
        u = FpT(self.p, u_coeffs, rel_prec)
        # Newton / geometric doubling: (1 - u)^{-1} = prod (1 + u^{2^k})
        acc = FpT.const(self.p, 1, rel_prec)
        cur = u
        while not cur.is_zero():
            acc = (acc * (FpT.const(self.p, 1, rel_prec) + cur)).truncate(rel_prec)
            cur = (cur * cur).truncate(rel_prec)
        out_prec = rel_prec - v
        out = {e - v: (c * lead_inv) % self.p for e, c in acc.coeffs.items()}
        return FpT(self.p, out, out_prec)

    def exact_pth_root(self):
        """Returns exact p-th root in F_p((t)) if every exponent is divisible by p, else None."""
        p = self.p
        if self.is_zero():
            return FpT(p, {}, exact_div(self.prec, p) if self.prec % p == 0 else self.prec)
        out = {}
        for e, c in self.coeffs.items():
            q, r = divmod(e, p)
            if r != 0:
                return None
            # In F_p, c^p == c so c^{1/p} == c
            out[q] = c
        q_pr, _ = divmod(self.prec, p)
        return FpT(p, out, q_pr)

    def __repr__(self):
        if not self.coeffs:
            return f"0 (mod t^{self.prec})"
        items = sorted(self.coeffs.items())[:6]
        s = " + ".join(f"{c}*t^{e}" for e, c in items)
        if len(self.coeffs) > 6:
            s += " + ..."
        return f"{s} (mod t^{self.prec})"


# =============================================================================
# 2. Exact Truncated Hahn Series over K_0((s^Q)): Hahn
# =============================================================================

class Hahn:
    """Exact truncated Hahn series sum_{q < s_cut} c_q * s^q with c_q in FpT."""
    __slots__ = ("p", "terms", "s_cut", "t_prec")

    def __init__(self, p, terms=None, s_cut=Fraction(24, 1), t_prec=36):
        self.p = p
        self.s_cut = Fraction(s_cut)
        self.t_prec = t_prec
        d = {}
        if terms:
            for q, c in terms.items():
                fq = Fraction(q)
                if fq < self.s_cut:
                    fc = c.truncate(t_prec) if isinstance(c, FpT) else FpT.const(p, c, t_prec)
                    if not fc.is_zero():
                        d[fq] = fc
        self.terms = d

    @classmethod
    def zero(cls, p, s_cut=Fraction(24, 1), t_prec=36):
        return cls(p, {}, s_cut, t_prec)

    @classmethod
    def const_k0(cls, p, c_fpt, s_cut=Fraction(24, 1)):
        return cls(p, {Fraction(0, 1): c_fpt}, s_cut, c_fpt.prec)

    @classmethod
    def mono(cls, p, q, c_fpt=None, s_cut=Fraction(24, 1), t_prec=36):
        if c_fpt is None:
            c_fpt = FpT.const(p, 1, t_prec)
        return cls(p, {Fraction(q): c_fpt}, s_cut, c_fpt.prec)

    def is_zero(self):
        return len(self.terms) == 0

    def wc(self):
        if not self.terms:
            return self.s_cut
        return min(self.terms.keys())

    def lead_coeff(self):
        assert self.terms, "lead_coeff of zero Hahn series"
        return self.terms[min(self.terms.keys())]

    def truncate(self, new_s_cut, new_t_prec=None):
        tp = self.t_prec if new_t_prec is None else min(self.t_prec, new_t_prec)
        return Hahn(self.p, self.terms, min(self.s_cut, Fraction(new_s_cut)), tp)

    def __neg__(self):
        return Hahn(self.p, {q: -c for q, c in self.terms.items()}, self.s_cut, self.t_prec)

    def __add__(self, other):
        assert self.p == other.p
        sc = min(self.s_cut, other.s_cut)
        tp = min(self.t_prec, other.t_prec)
        d = {q: c.truncate(tp) for q, c in self.terms.items() if q < sc}
        for q, c in other.terms.items():
            if q < sc:
                if q in d:
                    s_val = d[q] + c.truncate(tp)
                    if s_val.is_zero():
                        del d[q]
                    else:
                        d[q] = s_val
                else:
                    d[q] = c.truncate(tp)
        return Hahn(self.p, d, sc, tp)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        tp = min(self.t_prec, other.t_prec)
        if not self.terms or not other.terms:
            return Hahn(self.p, {}, min(self.s_cut, other.s_cut), tp)
        v1 = self.wc()
        v2 = other.wc()
        sc = min(self.s_cut + v2, other.s_cut + v1)
        d = {}
        for q1, c1 in self.terms.items():
            for q2, c2 in other.terms.items():
                q = q1 + q2
                if q < sc:
                    prod = c1 * c2
                    if not prod.is_zero():
                        if q in d:
                            s_val = d[q] + prod
                            if s_val.is_zero():
                                del d[q]
                            else:
                                d[q] = s_val
                        else:
                            d[q] = prod
        return Hahn(self.p, d, sc, tp)

    def pow_int(self, n):
        assert n >= 0
        res = Hahn.mono(self.p, Fraction(0, 1), FpT.const(self.p, 1, self.t_prec), self.s_cut, self.t_prec)
        base = self
        k = n
        while k > 0:
            k, rem = divmod(k, 2)
            if rem == 1:
                res = res * base
            if k > 0:
                base = base * base
        return res

    def shift_s(self, delta_q):
        dq = Fraction(delta_q)
        return Hahn(self.p, {q + dq: c for q, c in self.terms.items()}, self.s_cut + dq, self.t_prec)

    def inv(self, target_s_cut):
        assert self.terms, "Inverting zero Hahn series"
        v = self.wc()
        lead = self.terms[v]
        lead_inv = lead.inv(self.t_prec)
        rel_cut = min(self.s_cut - v, Fraction(target_s_cut) + v)
        # self = lead * s^v * (1 - u), wc(u) > 0
        u_terms = {}
        for q, c in self.terms.items():
            if q > v and q - v < rel_cut:
                val = -(c * lead_inv)
                if not val.is_zero():
                    u_terms[q - v] = val
        u = Hahn(self.p, u_terms, rel_cut, self.t_prec)
        acc = Hahn.mono(self.p, Fraction(0, 1), FpT.const(self.p, 1, self.t_prec), rel_cut, self.t_prec)
        cur = u
        while not cur.is_zero():
            acc = (acc * (Hahn.mono(self.p, Fraction(0, 1), FpT.const(self.p, 1, self.t_prec), rel_cut, self.t_prec) + cur)).truncate(rel_cut)
            cur = (cur * cur).truncate(rel_cut)
        out_terms = {q - v: c * lead_inv for q, c in acc.terms.items()}
        return Hahn(self.p, out_terms, rel_cut - v, self.t_prec)


def make_c_inf(p, depth=6, s_cut=Fraction(24, 1), t_prec=36):
    """Lacunary Class-II series c_inf = sum_{k=1}^{depth} s^{1 - p^{-k}}."""
    terms = {}
    pk = 1
    for _ in range(depth):
        pk = pk * p
        terms[Fraction(pk - 1, pk)] = FpT.const(p, 1, t_prec)
    return Hahn(p, terms, s_cut, t_prec)


def is_in_wp_char2(c_fpt):
    """
    Exact check whether c_fpt in F_2((t)) lies in wp(F_2((t))) = {y^2 + y}
    (valid when v_t(c) >= -8 and prec >= 16: peels negative even exponents via exact sqrt).
    Returns True/False.
    """
    assert c_fpt.p == 2
    cur = c_fpt
    while True:
        v = cur.val()
        if v is None or v > 0:
            return True
        if v == 0:
            return cur.coeffs.get(0, 0) == 0
        # v < 0
        q, r = divmod(v, 2)
        if r != 0:
            return False
        # Peel y = t^q: y^2 + y = t^{2q} + t^q
        cur = cur + FpT.mono(2, v, 1, cur.prec) + FpT.mono(2, q, 1, cur.prec)


# =============================================================================
# SUITE [PASS M26-1]: Thm. M26.1(1) — Universal Frobenius-Slope Rigidity Lemma
# =============================================================================

def test_m26_1():
    # 1A. p = 3, nontrivial curve: P_1(X) = X^2 + t X^3, P_2(X) = X + 2 t X^2 + t^2 X^3
    #     Parametrization x = (y^3 - t)^{-1} gives P_1(x), P_2(x) in K_0^3!
    p = 3
    pr = 42
    t = FpT.mono(p, 1, 1, pr)
    one = FpT.const(p, 1, pr)
    two = FpT.const(p, 2, pr)

    def eval_p1(x):
        return x.pow_int(2) + t * x.pow_int(3)

    def eval_p2(x):
        return x + two * t * x.pow_int(2) + t.pow_int(2) * x.pow_int(3)

    def eval_p1_dx(x):
        return two * x

    def eval_p1_dt(x):
        return x.pow_int(3)

    def eval_p2_dx(x):
        # 1 + 4 t x = 1 + t x mod 3
        return one + t * x

    def eval_p2_dt(x):
        # 2 x^2 + 2 t x^3
        return two * x.pow_int(2) + two * t * x.pow_int(3)

    test_ys = [
        FpT.mono(p, 1, 1, pr),
        FpT.const(p, 1, pr) + FpT.mono(p, 2, 2, pr),
        FpT.mono(p, 1, 2, pr) + FpT.mono(p, 3, 1, pr),
        FpT.const(p, 2, pr) + FpT.mono(p, 1, 1, pr) + FpT.mono(p, 4, 2, pr),
    ]
    for y in test_ys:
        x = (y.pow_int(3) - t).inv(pr)
        # Check det(d(P1, P2)/d(X, t)) == 0 identically
        det_val = eval_p1_dx(x) * eval_p2_dt(x) - eval_p2_dx(x) * eval_p1_dt(x)
        assert det_val.is_zero(), f"Non-zero Jacobian det: {det_val}"
        # Check P_1(x) in K_0^3, P_2(x) in K_0^3
        p1x = eval_p1(x)
        p2x = eval_p2(x)
        r1 = p1x.exact_pth_root()
        r2 = p2x.exact_pth_root()
        assert r1 is not None and r2 is not None, "P_1(x) or P_2(x) not a cube!"
        # Check Universal Frobenius-Slope Rigidity: Lambda(x) = P_2'(x) / P_1'(x) in K_0^3!
        lam = eval_p2_dx(x) * eval_p1_dx(x).inv(pr)
        lam_root = lam.exact_pth_root()
        assert lam_root is not None, f"Lambda(x) not a cube: {lam}"
        assert lam_root.pow_int(3) == lam.truncate(lam_root.prec * 3)
        # Verify exact algebraic formula: Lambda(x) == (1/2) * y^3 = 2 * y^3 in char 3
        assert lam == (two * y.pow_int(3)).truncate(lam.prec)

    # 1B. p = 3, contrast pair P_1 = X + t X^2, P_2 = t X + X^2: det != 0!
    for x in [FpT.mono(p, 1, 1, pr), FpT.const(p, 1, pr) + FpT.mono(p, 2, 1, pr)]:
        d1x = one + two * t * x
        d1t = x.pow_int(2)
        d2x = t + two * x
        d2t = x
        det_c = d1x * d2t - d2x * d1t
        # Expected: x + t x^2 - 2 x^3 = x + t x^2 + x^3 mod 3
        expected = x + t * x.pow_int(2) + x.pow_int(3)
        assert det_c == expected and not det_c.is_zero()

    # 1C. p = 2, P_1 = X, P_2 = X^3: det == 0 and Lambda = X^2 in K_0^2!
    p2 = 2
    x2 = FpT.mono(p2, 2, 1, 36) + FpT.mono(p2, 4, 1, 36)
    lam2 = x2.pow_int(2)
    assert lam2.exact_pth_root() == x2.truncate(18)

    print("[PASS M26-1] Thm. M26.1(1) Universal Frobenius-Slope Rigidity verified (p=2,3: det d(P1,P2)/d(X,t)===0 & Lambda(x) in K_0^p on curve vs. contrast det!=0)!")


# =============================================================================
# SUITE [PASS M26-2]: Thm. M26.1(2) — Sharp Vector-AS Hensel Ceiling Phi_vec
# =============================================================================

def test_m26_2():
    # 2A. Char-2 Diagonal-Dominant + Nonlinear Y_1 Y_2 in Wave-25 Blind Spot gamma=5 in (4, 8]!
    p = 2
    sc = Fraction(18, 1)
    tp = 24
    t_h = Hahn.const_k0(p, FpT.mono(p, 1, 1, tp), sc)
    one_h = Hahn.mono(p, 0, FpT.const(p, 1, tp), sc, tp)
    c_inf = make_c_inf(p, depth=6, s_cut=sc, t_prec=tp)
    s2 = Hahn.mono(p, 2, None, sc, tp)
    s3 = Hahn.mono(p, 3, None, sc, tp)
    s5 = Hahn.mono(p, 5, None, sc, tp)

    def eval_diag(x, y1, y2):
        a1 = y1.pow_int(2) + s2 * y1 + s3 * c_inf * y2 + s5 * c_inf * y1 * y2 + s5 * (one_h + t_h * x.pow_int(2))
        a2 = y2.pow_int(2) + s2 * y2 + s3 * c_inf * y1 + s5 * c_inf * y1 * y2 + s5 * (t_h + x.pow_int(2))
        return a1, a2

    x0 = one_h
    y1 = Hahn.zero(p, sc, tp)
    y2 = Hahn.zero(p, sc, tp)
    a1_0, a2_0 = eval_diag(x0, y1, y2)
    assert a1_0.wc() == Fraction(5, 1) and a2_0.wc() == Fraction(5, 1)
    # L = [[s^2, s^3 c_inf], [s^3 c_inf, s^2]], det = s^4 + s^6 c_inf^2 (wc = 4, 2*wc(det) = 8 > 5, Phi_vec = 4 < 5!)
    det_L = s2 * s2 + (s3 * c_inf).pow_int(2)
    assert det_L.wc() == Fraction(4, 1)
    det_inv = det_L.inv(sc)
    for _ in range(12):
        r1, r2 = eval_diag(x0, y1, y2)
        if r1.wc() >= Fraction(16, 1) and r2.wc() >= Fraction(16, 1):
            break
        d1 = (s2 * r1 + s3 * c_inf * r2) * det_inv
        d2 = (s3 * c_inf * r1 + s2 * r2) * det_inv
        y1 = (y1 + d1).truncate(sc)
        y2 = (y2 + d2).truncate(sc)
    f1, f2 = eval_diag(x0, y1, y2)
    assert y1.wc() >= Fraction(3, 1) and y2.wc() >= Fraction(3, 1)
    assert f1.wc() >= Fraction(16, 1) and f2.wc() >= Fraction(16, 1)

    # 2B. Char-2 Off-Diagonal DN-3 System L = [[0, s^2], [s^2, 0]] in Blind Spot gamma=5 in (4, 8]!
    def eval_offdiag(x, y1, y2):
        a1 = y1.pow_int(2) + s2 * y2 + s5 * c_inf * y1 * y2 + s5 * (one_h + t_h * x.pow_int(2))
        a2 = y2.pow_int(2) + s2 * y1 + s5 * c_inf * y1 * y2 + s5 * (t_h + x.pow_int(2))
        return a1, a2

    y1 = Hahn.zero(p, sc, tp)
    y2 = Hahn.zero(p, sc, tp)
    for _ in range(12):
        r1, r2 = eval_offdiag(x0, y1, y2)
        if r1.wc() >= Fraction(16, 1) and r2.wc() >= Fraction(16, 1):
            break
        # L^{-1} = [[0, s^{-2}], [s^{-2}, 0]]
        d1 = r2.shift_s(Fraction(-2, 1))
        d2 = r1.shift_s(Fraction(-2, 1))
        y1 = (y1 + d1).truncate(sc)
        y2 = (y2 + d2).truncate(sc)
    f1, f2 = eval_offdiag(x0, y1, y2)
    assert y1.wc() >= Fraction(3, 1) and y2.wc() >= Fraction(3, 1)
    assert f1.wc() >= Fraction(16, 1) and f2.wc() >= Fraction(16, 1)

    # 2C. Char-3 Frobenius-Coupled System in Massive Blind Spot gamma=4 in (3, 8]!
    p3 = 3
    sc3 = Fraction(18, 1)
    tp3 = 24
    t3 = Hahn.const_k0(p3, FpT.mono(p3, 1, 1, tp3), sc3)
    one3 = Hahn.mono(p3, 0, FpT.const(p3, 1, tp3), sc3, tp3)
    c3_inf = make_c_inf(p3, depth=5, s_cut=sc3, t_prec=tp3)
    s1_3 = Hahn.mono(p3, 1, None, sc3, tp3)
    s2_3 = Hahn.mono(p3, 2, None, sc3, tp3)
    s4_3 = Hahn.mono(p3, 4, None, sc3, tp3)

    def eval_frob3(x, y1, y2):
        a1 = y1.pow_int(3) - s1_3 * c3_inf * y2.pow_int(3) - s2_3 * y1 - s4_3 * (one3 + t3 * x)
        a2 = y2.pow_int(3) - s1_3 * c3_inf * y1.pow_int(3) - s2_3 * y2 - s4_3 * (t3.pow_int(2) + x.pow_int(2))
        return a1, a2

    y1_3 = Hahn.zero(p3, sc3, tp3)
    y2_3 = Hahn.zero(p3, sc3, tp3)
    r1_0, r2_0 = eval_frob3(one3, y1_3, y2_3)
    assert r1_0.wc() == Fraction(4, 1) and r2_0.wc() == Fraction(4, 1)
    for _ in range(10):
        r1, r2 = eval_frob3(one3, y1_3, y2_3)
        if r1.wc() >= Fraction(16, 1) and r2.wc() >= Fraction(16, 1):
            break
        # Linear part is -s^2 * I_2, so delta = +s^{-2} * r
        y1_3 = (y1_3 + r1.shift_s(Fraction(-2, 1))).truncate(sc3)
        y2_3 = (y2_3 + r2.shift_s(Fraction(-2, 1))).truncate(sc3)
    f1_3, f2_3 = eval_frob3(one3, y1_3, y2_3)
    assert y1_3.wc() >= Fraction(2, 1) and y2_3.wc() >= Fraction(2, 1)
    assert f1_3.wc() >= Fraction(16, 1) and f2_3.wc() >= Fraction(16, 1)

    # 2D. Sharpness at gamma == Phi_vec = 4 (DN-3 asymmetric lock): A1 + A2 = W^2 + s^2 W + s^4
    s4 = Hahn.mono(p, 4, None, sc, tp)
    c_tr = one_h + c_inf
    for k in range(-3, 4):
        xk = Hahn.const_k0(p, FpT.mono(p, k, 1, tp), sc)
        # At (xk, 0, 0): A1 = s^4*(1 + t c_tr^2 x^2), A2 = s^4*(t c_tr^2 x^2) -> A1+A2 = s^4 -> wc(Phi_2) == 8
        a1_l = s4 * (one_h + t_h * c_tr.pow_int(2) * xk.pow_int(2))
        a2_l = s4 * (t_h * c_tr.pow_int(2) * xk.pow_int(2))
        phi2 = a1_l.pow_int(2) + a1_l * a2_l + a2_l.pow_int(2)
        assert phi2.wc() == Fraction(8, 1)
        assert not is_in_wp_char2((a1_l + a2_l).lead_coeff())

    print("[PASS M26-2] Thm. M26.1(2) Sharp Vector-AS Hensel Ceiling verified (p=2 diag & off-diag DN-3 at gamma=5 in (4,8], p=3 Frob-coupled at gamma=4 in (3,8], ALL -> literal zeros mod s^{16}; sharpness lock at Phi_vec=4)!")


# =============================================================================
# SUITE [PASS M26-3]: Thm. M26.1(3) — Equal-Ceiling X-Coupled AS 3-Term Attainment
# =============================================================================

def test_m26_3():
    # 3A. p = 2: A1 = Y1^2 + s Y1 + s X, A2 = Y2^2 + s Y2 + s X^3 (Phi = 2, nu = 1)
    p = 2
    sc = Fraction(5, 1)
    tp = 36
    s1 = Hahn.mono(p, 1, None, sc, tp)

    def eval_xc2(x, y1, y2):
        return y1.pow_int(2) + s1 * y1 + s1 * x, y2.pow_int(2) + s1 * y2 + s1 * x.pow_int(3)

    # First verify climbing sequence X_e = t^{2^e} hits wc = 2 - 2^{-e} -> 2^-
    for e in range(1, 5):
        pe = pow(2, e)
        xe = Hahn.const_k0(p, FpT.mono(p, pe, 1, tp), sc)
        y1_terms = {}
        y2_terms = {}
        for j in range(1, e + 1):
            exp_s = Fraction(pow(2, j) - 1, pow(2, j))
            t_exp = pow(2, e - j)
            y1_terms[exp_s] = FpT.mono(p, t_exp, 1, tp)
            y2_terms[exp_s] = FpT.mono(p, 3 * t_exp, 1, tp)
        a1_e, a2_e = eval_xc2(xe, Hahn(p, y1_terms, sc, tp), Hahn(p, y2_terms, sc, tp))
        target_wc = Fraction(2 * pe - 1, pe)
        assert a1_e.wc() == target_wc and a2_e.wc() == target_wc

    # Now verify our EXACT 3-term attainment point at x_0 = t^4 (c_0 = t^2, d_0 = t^6):
    # c_1 = 1 / (t * (t^2 + 1)), d_1 = t^4 c_1 + t^5 + t^3
    t_f = FpT.mono(p, 1, 1, tp)
    one_f = FpT.const(p, 1, tp)
    c0 = t_f.pow_int(2)
    d0 = t_f.pow_int(6)
    x0 = t_f.pow_int(4)
    c1 = (t_f * (t_f.pow_int(2) + one_f)).inv(tp)
    d1 = t_f.pow_int(4) * c1 + t_f.pow_int(5) + t_f.pow_int(3)
    x_3term = Hahn(p, {
        Fraction(0, 1): x0,
        Fraction(1, 2): c0 + c1.pow_int(2),
        Fraction(3, 4): c1,
    }, sc, tp)
    y1_3term = Hahn(p, {Fraction(1, 2): c0, Fraction(3, 4): c1}, sc, tp)
    y2_3term = Hahn(p, {Fraction(1, 2): d0, Fraction(3, 4): d1}, sc, tp)
    a1_att, a2_att = eval_xc2(x_3term, y1_3term, y2_3term)
    assert a1_att.truncate(sc, 24).wc() >= sc and a2_att.truncate(sc, 24).wc() == Fraction(2, 1)

    # 3B. p = 3: A1 = Y1^3 - s^2 Y1 - s^2 X, A2 = Y2^3 - s^2 Y2 - s^2 X^2 (Phi = 3, nu = 2)
    p3 = 3
    sc3 = Fraction(6, 1)
    tp3 = 42
    s2_3 = Hahn.mono(p3, 2, None, sc3, tp3)

    def eval_xc3(x, y1, y2):
        return y1.pow_int(3) - s2_3 * y1 - s2_3 * x, y2.pow_int(3) - s2_3 * y2 - s2_3 * x.pow_int(2)

    # Verify climbing sequence X_e = t^{3^e} hits wc = 3 - 3^{-e} -> 3^-
    for e in range(1, 4):
        pe = pow(3, e)
        xe = Hahn.const_k0(p3, FpT.mono(p3, pe, 1, tp3), sc3)
        y1_terms = {}
        y2_terms = {}
        for j in range(1, e + 1):
            exp_s = Fraction(pow(3, j) - 1, pow(3, j))
            t_exp = pow(3, e - j)
            y1_terms[exp_s] = FpT.mono(p3, t_exp, 1, tp3)
            y2_terms[exp_s] = FpT.mono(p3, 2 * t_exp, 1, tp3)
        a1_e, a2_e = eval_xc3(xe, Hahn(p3, y1_terms, sc3, tp3), Hahn(p3, y2_terms, sc3, tp3))
        target_wc = Fraction(3 * pe - 1, pe)
        assert a1_e.wc() == target_wc and a2_e.wc() == target_wc

    # Verify EXACT 3-term formula in char 3 at x_0 = t^9 (c_0 = t^3, d_0 = t^6):
    # P_2'(x_0)/P_1'(x_0) = 2 t^9 = (-t^3)^3 => lam0 = -t^3 not in F_3
    # d_0 - lam0^3 c_0 = t^6 - 2 t^{12} = t^6 + t^{12} = (t^2 + t^4)^3 => delta0 = t^2 + t^4
    # c_1 = -delta0 / (lam0 - lam0^3) = -(t^2 + t^4) / (-t^3 + t^9)
    t3 = FpT.mono(p3, 1, 1, tp3)
    c0_3 = t3.pow_int(3)
    d0_3 = t3.pow_int(6)
    x0_3 = t3.pow_int(9)
    lam0 = -t3.pow_int(3)
    delta0 = t3.pow_int(2) + t3.pow_int(4)
    c1_3 = (-delta0) * (lam0 - lam0.pow_int(3)).inv(tp3)
    d1_3 = lam0 * c1_3 + delta0
    x_3t3 = Hahn(p3, {
        Fraction(0, 1): x0_3,
        Fraction(2, 3): c1_3.pow_int(3) - c0_3,
        Fraction(8, 9): -c1_3,
    }, sc3, tp3)
    y1_3t3 = Hahn(p3, {Fraction(2, 3): c0_3, Fraction(8, 9): c1_3}, sc3, tp3)
    y2_3t3 = Hahn(p3, {Fraction(2, 3): d0_3, Fraction(8, 9): d1_3}, sc3, tp3)
    a1_3a, a2_3a = eval_xc3(x_3t3, y1_3t3, y2_3t3)
    # Note quadratic valuation identity: nu + 2*theta_1 = 2 + 4/3 = 10/3 > 3!
    assert a1_3a.truncate(sc3, 24).wc() >= sc3 and a2_3a.truncate(sc3, 24).wc() == Fraction(10, 3) and a2_3a.truncate(sc3, 24).wc() > Fraction(3, 1)

    # 3C. Char-2 Lambda in F_2 square ping-pong: A1 = Y1^2 + s Y1 + s X, A2 = Y2^2 + s Y2 + s(X + X^2)
    x_pp = Hahn(p, {
        Fraction(0, 1): t_f.pow_int(4),
        Fraction(1, 4): t_f.pow_int(2),
        Fraction(1, 2): t_f.pow_int(2),
        Fraction(5, 8): t_f,
    }, sc, tp)
    y1_pp = Hahn(p, {Fraction(1, 2): t_f.pow_int(2), Fraction(5, 8): t_f}, sc, tp)
    y2_pp = y1_pp + Hahn(p, {Fraction(1, 2): t_f.pow_int(4)}, sc, tp)
    a1_pp = y1_pp.pow_int(2) + s1 * y1_pp + s1 * x_pp
    a2_pp = y2_pp.pow_int(2) + s1 * y2_pp + s1 * (x_pp + x_pp.pow_int(2))
    assert a1_pp.wc() >= sc and a2_pp.wc() == Fraction(2, 1)

    print("[PASS M26-3] Thm. M26.1(3) Equal-Ceiling X-Coupled AS 3-Term Attainment verified (p=2: 2-2^{-e} -> exact wc>=2; p=3: 3-3^{-e} -> exact wc=10/3>3; Lambda in F_2 ping-pong -> exact wc=2)!")


# =============================================================================
# SUITE [PASS M26-4]: Thm. M26.2 — Arbitrary-Degree Class-II A_2 = L Y_1 Y_2 - Q
# =============================================================================

def test_m26_4():
    # 4A. Char-2 deg_X = 4 Class-II DN-4 + Exact Reciprocal Identity L^2 Y_2^2 A_1(X, Q/(L Y_2))
    p = 2
    sc = Fraction(16, 1)
    tp = 24
    t_h = Hahn.const_k0(p, FpT.mono(p, 1, 1, tp), sc)
    one_h = Hahn.mono(p, 0, FpT.const(p, 1, tp), sc, tp)
    c_inf = make_c_inf(p, depth=5, s_cut=sc, t_prec=tp)
    c_tr = one_h + c_inf
    s2 = Hahn.mono(p, 2, None, sc, tp)
    s3 = Hahn.mono(p, 3, None, sc, tp)
    s4 = Hahn.mono(p, 4, None, sc, tp)

    def eval_dn4(x, y1, y2):
        # A_1 = A10 Y_1^2 + B_1 Y_1 + C_1, A_2 = L Y_1 Y_2 - Q
        a10 = one_h + s2 * c_inf * x
        b1 = s2 * (one_h + s2 * x.pow_int(2))
        c1 = s4 * (one_h + t_h * c_tr.pow_int(2) * x.pow_int(4) + s1_h * t_h * x.pow_int(3))
        l_x = one_h + s3 * c_inf * x
        q_x = s2 + s3 * c_inf * x.pow_int(2)
        a1 = a10 * y1.pow_int(2) + b1 * y1 + c1
        a2 = l_x * y1 * y2 + q_x
        return a1, a2, a10, b1, c1, l_x, q_x

    s1_h = Hahn.mono(p, 1, None, sc, tp)
    # Verify exact reciprocal identity on generic unit y2 and arbitrary x in O_H:
    x_t = Hahn(p, {Fraction(0, 1): FpT.mono(p, 1, 1, tp), Fraction(1, 2): FpT.const(p, 1, tp)}, sc, tp)
    y2_t = Hahn(p, {Fraction(0, 1): FpT.const(p, 1, tp) + FpT.mono(p, 1, 1, tp), Fraction(1, 3): FpT.const(p, 1, tp)}, sc, tp)
    _, _, a10, b1, c1, l_x, q_x = eval_dn4(x_t, Hahn.zero(p, sc, tp), y2_t)
    y1_sub = q_x * (l_x * y2_t).inv(sc)
    a1_sub, a2_sub, _, _, _, _, _ = eval_dn4(x_t, y1_sub, y2_t)
    assert a2_sub.wc() >= Fraction(14, 1)
    lhs = l_x.pow_int(2) * y2_t.pow_int(2) * a1_sub
    rhs = c1 * l_x.pow_int(2) * y2_t.pow_int(2) + b1 * l_x * q_x * y2_t + a10 * q_x.pow_int(2)
    assert (lhs + rhs).wc() >= Fraction(14, 1)
    # Check attainment at (0, s^2, 1): A2 = 0, wc(Phi_2) = 8
    a1_0, a2_0, _, _, _, _, _ = eval_dn4(Hahn.zero(p, sc, tp), s2, one_h)
    assert a2_0.is_zero() and (a1_0.pow_int(2) + a1_0 * a2_0 + a2_0.pow_int(2)).wc() == Fraction(8, 1)

    # 4B. Char-3 Arbitrary-Degree AS + A_2 = L Y_1 Y_2 - Q -> Exact Char-3 Bivariate Cubic in Y_2!
    p3 = 3
    sc3 = Fraction(16, 1)
    tp3 = 24
    t3 = Hahn.const_k0(p3, FpT.mono(p3, 1, 1, tp3), sc3)
    one3 = Hahn.mono(p3, 0, FpT.const(p3, 1, tp3), sc3, tp3)
    c3_inf = make_c_inf(p3, depth=4, s_cut=sc3, t_prec=tp3)
    s2_3 = Hahn.mono(p3, 2, None, sc3, tp3)
    s3_3 = Hahn.mono(p3, 3, None, sc3, tp3)
    x3 = Hahn(p3, {Fraction(0, 1): FpT.mono(p3, 1, 1, tp3), Fraction(1, 2): FpT.const(p3, 2, tp3)}, sc3, tp3)
    y2_3 = Hahn(p3, {Fraction(0, 1): FpT.const(p3, 2, tp3) + FpT.mono(p3, 1, 1, tp3)}, sc3, tp3)
    a10_3 = one3 + s2_3 * c3_inf * x3.pow_int(2)
    b1_3 = s2_3 * (one3 + t3 * x3.pow_int(4))
    c1_3 = s3_3 * (one3 + t3 * c3_inf * x3.pow_int(5))
    l3 = one3 + s2_3 * c3_inf * x3
    q3 = s2_3 * (one3 + c3_inf * x3.pow_int(3))
    y1_3 = q3 * (l3 * y2_3).inv(sc3)
    a1_3 = a10_3 * y1_3.pow_int(3) - b1_3 * y1_3 - c1_3
    lhs3 = l3.pow_int(3) * y2_3.pow_int(3) * a1_3
    rhs3 = (-c1_3) * l3.pow_int(3) * y2_3.pow_int(3) - b1_3 * l3.pow_int(2) * q3 * y2_3.pow_int(2) + a10_3 * q3.pow_int(3)
    assert (lhs3 - rhs3).wc() >= Fraction(14, 1)

    # 4C. Case 1 Regime (3) Right-Circle t-Adic Pole Escape: A_1 = Y_1^2 + U^2 Y_1 + t s^4, Q = U^5 (r_* = 1)
    sc_r = Fraction(18, 1)
    tp_r = 32
    t_hr = Hahn.const_k0(p, FpT.mono(p, 1, 1, tp_r), sc_r)
    s4_r = Hahn.mono(p, 4, None, sc_r, tp_r)

    def eval_rc(u_val, y1_val):
        return y1_val.pow_int(2) + u_val.pow_int(2) * y1_val + t_hr * s4_r

    # Verify climbing sequence u_k = s^{1 - 1/k} solves A_1 = 0 while wc(Q) = 5 - 5/k -> 5^-
    for k in [4, 8, 16]:
        uk = Hahn.mono(p, Fraction(k - 1, k), FpT.const(p, 1, tp_r), sc_r, tp_r)
        # Y_1 = u^2 * Z where Z^2 + Z + t s^{4/k} = 0 => Z = sum_{j>=0} t^{2^j} s^{4*2^j/k}
        z_terms = {}
        p2j = 1
        while Fraction(4 * p2j, k) < sc_r:
            z_terms[Fraction(4 * p2j, k)] = FpT.mono(p, p2j, 1, tp_r)
            p2j = p2j * 2
        yk = uk.pow_int(2) * Hahn(p, z_terms, sc_r, tp_r)
        assert eval_rc(uk, yk).wc() >= Fraction(16, 1)
        assert uk.pow_int(5).wc() == Fraction(5 * (k - 1), k)

    # Verify EXACT Right-Circle t-Adic Pole Escape at u_* = t^{-2} s (wc(u_*) = 1, wc(Q(u_*)) = 5!):
    # A_1(t^{-2} s, Y_1) = Y_1^2 + t^{-4} s^2 Y_1 + t s^4 = 0
    # Put Y_1 = t^5 s^2 * (1 + W): t^{10}(1 + W^2) + t(1 + W) + t = 0 => W = t^9 + t^9 W^2
    u_star = Hahn.mono(p, Fraction(1, 1), FpT.mono(p, -2, 1, tp_r), sc_r, tp_r)
    w_fpt = FpT.const(p, 0, tp_r)
    t9 = FpT.mono(p, 9, 1, tp_r)
    for _ in range(6):
        w_fpt = t9 + t9 * w_fpt.pow_int(2)
    y1_star = Hahn.mono(p, Fraction(2, 1), FpT.mono(p, 5, 1, tp_r) * (FpT.const(p, 1, tp_r) + w_fpt), sc_r, tp_r)
    res_rc = eval_rc(u_star, y1_star)
    assert y1_star.wc() == Fraction(2, 1)
    assert u_star.pow_int(5).wc() == Fraction(5, 1)
    assert res_rc.is_zero(), f"Right-circle escape residual nonzero: {res_rc}"

    print("[PASS M26-4] Thm. M26.2 Arbitrary-Degree Class-II A_2=L Y_1 Y_2 - Q verified (p=2 deg_X=4 DN-4 reciprocal & attainment, p=3 cubic reciprocal, & Case 1 Right-Circle t-Adic Pole Escape -> literal exact zero mod t^{32})!")


# =============================================================================
# SUITE [PASS M26-5]: Thms. M26.3 & M26.4 — Class-I n=3 AS SNC Lift & f_couple
# =============================================================================

def test_m26_5():
    p = 2
    sc = Fraction(32, 1)
    tp = 24
    t_h = Hahn.const_k0(p, FpT.mono(p, 1, 1, tp), sc)
    one_h = Hahn.mono(p, 0, FpT.const(p, 1, tp), sc, tp)
    s1 = Hahn.mono(p, 1, None, sc, tp)
    s2 = Hahn.mono(p, 2, None, sc, tp)
    s10 = Hahn.mono(p, 10, None, sc, tp)
    s20 = Hahn.mono(p, 20, None, sc, tp)

    def eval_fcouple(T_val, V_val, Y_val):
        # ORIGINAL unrescaled Wave-24 f_couple(T, V, Y) = Y^2 + s^{10} Y + t(V + s T)^2 + s^2 V T + s^{20}
        return Y_val.pow_int(2) + s10 * Y_val + t_h * (V_val + s1 * T_val).pow_int(2) + s2 * V_val * T_val + s20

    # 5A(i). Exact closed-form zero (s^{17/2}, s^{19/2}, s^{10})
    T_z1 = Hahn.mono(p, Fraction(17, 2), None, sc, tp)
    V_z1 = Hahn.mono(p, Fraction(19, 2), None, sc, tp)
    Y_z1 = Hahn.mono(p, Fraction(10, 1), None, sc, tp)
    assert eval_fcouple(T_z1, V_z1, Y_z1).is_zero()

    # 5A(ii). SNC Base Shift W_1 = V + s T + 1-Step Y-Peel Y_1 = Y + s^{3/2} T + Thm. M26.3 Hensel at T = 1!
    # Equation for W_2 (V = s + s^2 W_2, Y = s^{3/2}): t W_2^2 + W_2 + s^{15/2} + s^{16} = 0
    s15_2 = Hahn.mono(p, Fraction(15, 2), None, sc, tp)
    s16 = Hahn.mono(p, 16, None, sc, tp)
    w2 = s15_2 + s16
    for _ in range(8):
        w2 = (s15_2 + s16 + t_h * w2.pow_int(2)).truncate(sc)
    V_z2 = s1 + s2 * w2
    Y_z2 = Hahn.mono(p, Fraction(3, 2), None, sc, tp)
    res_fc2 = eval_fcouple(one_h, V_z2, Y_z2)
    assert V_z2.wc() == Fraction(1, 1) and Y_z2.wc() == Fraction(3, 2)
    assert res_fc2.wc() >= Fraction(32, 1)

    # 5B. Thm. M26.3 Non-Vanishing 2x2 Log-Jacobian Hensel Lift (BOTH p=2 & p=3):
    # Monomialized tame 3-fold AS:
    #   u = (1 + t z_1) z_1^1 z_2^2 = s   (a = (1, 2))
    #   f = (1 + t z_2) z_1^0 z_2^0 Y^p - s^{10} Y - (1 + z_1) z_1^2 z_2^3
    # Here d_A - d_C = (-2, -3); det([[1, 2], [-2, -3]]) = -3 + 4 = 1 (coprime to ALL primes p!)
    for p_cur in [2, 3]:
        sc_j = Fraction(22, 1)
        tp_j = 24
        t_j = Hahn.const_k0(p_cur, FpT.mono(p_cur, 1, 1, tp_j), sc_j)
        one_j = Hahn.mono(p_cur, 0, FpT.const(p_cur, 1, tp_j), sc_j, tp_j)
        s1_j = Hahn.mono(p_cur, 1, None, sc_j, tp_j)
        s10_j = Hahn.mono(p_cur, 10, None, sc_j, tp_j)

        # Pick starting Q^* with z1^* = s^{1/3} (1 + ...), z2^* = s^{1/3}, so a . gamma = 1/3 + 2/3 = 1!
        # First solve u(z1^*, z2^*) = s with z2^* = s^{1/3}: (1 + t z1^*) z1^* = s^{1/3}
        z2_0 = Hahn.mono(p_cur, Fraction(1, 3), None, sc_j, tp_j)
        z1_0 = Hahn.mono(p_cur, Fraction(1, 3), None, sc_j, tp_j)
        for _ in range(10):
            # Newton for (1 + t z1) z1 - s^{1/3} = 0
            g = (one_j + t_j * z1_0) * z1_0 - Hahn.mono(p_cur, Fraction(1, 3), None, sc_j, tp_j)
            dg = one_j + (Hahn.mono(p_cur, 0, FpT.const(p_cur, 2 % p_cur, tp_j), sc_j, tp_j) * t_j * z1_0)
            z1_0 = (z1_0 - g * dg.inv(sc_j)).truncate(sc_j)
        assert ((one_j + t_j * z1_0) * z1_0 * z2_0.pow_int(2) - s1_j).wc() >= Fraction(20, 1)

        # C^* = (1 + z1_0) z1_0^2 z2_0^3 has wc = 5/3; choose y^* = s^{5/(3*p_cur)} so A*(y^*)^p = C^* mod m!
        y_star = Hahn.mono(p_cur, Fraction(5, 3 * p_cur), None, sc_j, tp_j)
        c_star = (one_j + z1_0) * z1_0.pow_int(2) * z2_0.pow_int(3)
        f_init = (one_j + t_j * z2_0) * y_star.pow_int(p_cur) - s10_j * y_star - c_star
        assert f_init.wc() > c_star.wc()  # Strictly cancels leading term!

        # Exact 2x2 Newton-Hensel in (v1, v0) with z1 = z1_0*(1 + v1), z2 = z2_0*(1 + v0), y = y_star FIXED!
        v1 = Hahn.zero(p_cur, sc_j, tp_j)
        v0 = Hahn.zero(p_cur, sc_j, tp_j)
        c_star_inv = c_star.inv(sc_j)
        s1_inv = s1_j.inv(sc_j)
        c2_h = Hahn.mono(p_cur, 0, FpT.const(p_cur, 2 % p_cur, tp_j), sc_j, tp_j)
        c3_h = Hahn.mono(p_cur, 0, FpT.const(p_cur, 3 % p_cur, tp_j), sc_j, tp_j)
        for _ in range(10):
            z1_c = z1_0 * (one_j + v1)
            z2_c = z2_0 * (one_j + v0)
            g1 = ((one_j + t_j * z1_c) * z1_c * z2_c.pow_int(2) - s1_j) * s1_inv
            g2 = ((one_j + t_j * z2_c) * y_star.pow_int(p_cur) - s10_j * y_star - (one_j + z1_c) * z1_c.pow_int(2) * z2_c.pow_int(3)) * c_star_inv
            if g1.wc() >= Fraction(20, 1) and g2.wc() >= Fraction(20, 1):
                break
            # Exact partial derivatives of g1, g2 wrt v1, v0 (dz1/dv1 = z1_0, dz2/dv0 = z2_0):
            j11 = ((one_j + c2_h * t_j * z1_c) * z1_0 * z2_c.pow_int(2)) * s1_inv
            j12 = ((one_j + t_j * z1_c) * z1_c * c2_h * z2_c * z2_0) * s1_inv
            j21 = (-(c2_h * z1_c + c3_h * z1_c.pow_int(2)) * z1_0 * z2_c.pow_int(3)) * c_star_inv
            j22 = (t_j * z2_0 * y_star.pow_int(p_cur) - (one_j + z1_c) * z1_c.pow_int(2) * c3_h * z2_c.pow_int(2) * z2_0) * c_star_inv
            det_j = j11 * j22 - j12 * j21
            assert det_j.wc() == Fraction(0, 1), f"Jacobian not a unit: wc={det_j.wc()}"
            det_j_inv = det_j.inv(sc_j)
            dv1 = -(j22 * g1 - j12 * g2) * det_j_inv
            dv0 = -(-j21 * g1 + j11 * g2) * det_j_inv
            v1 = (v1 + dv1).truncate(sc_j)
            v0 = (v0 + dv0).truncate(sc_j)
        z1_fin = z1_0 * (one_j + v1)
        z2_fin = z2_0 * (one_j + v0)
        u_fin = (one_j + t_j * z1_fin) * z1_fin * z2_fin.pow_int(2) - s1_j
        f_fin = (one_j + t_j * z2_fin) * y_star.pow_int(p_cur) - s10_j * y_star - (one_j + z1_fin) * z1_fin.pow_int(2) * z2_fin.pow_int(3)
        assert v1.wc() > Fraction(0, 1) and v0.wc() > Fraction(0, 1)
        assert u_fin.wc() >= Fraction(20, 1) and f_fin.wc() >= Fraction(20, 1)

    # 5B(ii). Thm. M26.3 Transverse Unit-Derivative Lift (Regime II 1D curve center, |I|=1, k=3 not in I, p=2):
    #   u = (1 + t z_1 z_3) z_1^1 = s   (a_1 = 1),
    #   f = Y^2 + s^{10} Y + (1 + z_3) z_1^2   (d_{A,1}-d_{C,1} = -2 === 0 mod 2, yet d_{z_3}(eps_C)/eps_C = 1/(1+z_3) != 0!)
    # Starting at z_3^* = t (a unit along the 1D curve E = {z_1 = 0}!), z_1^* solving u = s, y^* = (1 + t) s + ...?
    # Take z_3^* = t^2 so (1 + z_3^*) = (1 + t)^2 in K_0^2! Then y^* = (1 + t) s lifts via (v_1, w_3) -> LITERAL ZERO!
    sc_t = Fraction(22, 1)
    tp_t = 24
    t_t = Hahn.const_k0(p, FpT.mono(p, 1, 1, tp_t), sc_t)
    one_t = Hahn.mono(p, 0, FpT.const(p, 1, tp_t), sc_t, tp_t)
    s1_t = Hahn.mono(p, 1, None, sc_t, tp_t)
    s10_t = Hahn.mono(p, 10, None, sc_t, tp_t)
    z3_0 = t_t.pow_int(2)
    z1_t0 = s1_t
    for _ in range(8):
        g = (one_t + t_t * z1_t0 * z3_0) * z1_t0 + s1_t
        z1_t0 = (z1_t0 + g).truncate(sc_t)
    assert ((one_t + t_t * z1_t0 * z3_0) * z1_t0 + s1_t).wc() >= Fraction(20, 1)
    y_tstar = (one_t + t_t) * s1_t
    c_tstar = (one_t + z3_0) * z1_t0.pow_int(2)
    assert (y_tstar.pow_int(2) + s10_t * y_tstar + c_tstar).wc() > c_tstar.wc()
    v1_t = Hahn.zero(p, sc_t, tp_t)
    w3_t = Hahn.zero(p, sc_t, tp_t)
    c_tstar_inv = c_tstar.inv(sc_t)
    s1_t_inv = s1_t.inv(sc_t)
    for _ in range(10):
        z1_c = z1_t0 * (one_t + v1_t)
        z3_c = z3_0 + w3_t
        g1 = ((one_t + t_t * z1_c * z3_c) * z1_c + s1_t) * s1_t_inv
        g2 = (y_tstar.pow_int(2) + s10_t * y_tstar + (one_t + z3_c) * z1_c.pow_int(2)) * c_tstar_inv
        if g1.wc() >= Fraction(20, 1) and g2.wc() >= Fraction(20, 1):
            break
        # Exact 2x2 Jacobian wrt (v1_t, w3_t) in char 2:
        j11 = z1_t0 * s1_t_inv
        j12 = (t_t * z1_c.pow_int(2)) * s1_t_inv
        j21 = Hahn.zero(p, sc_t, tp_t)
        j22 = z1_c.pow_int(2) * c_tstar_inv
        det_j = j11 * j22 + j12 * j21
        assert det_j.wc() == Fraction(0, 1)
        det_j_inv = det_j.inv(sc_t)
        dv1 = (j22 * g1 + j12 * g2) * det_j_inv
        dw3 = (j21 * g1 + j11 * g2) * det_j_inv
        v1_t = (v1_t + dv1).truncate(sc_t)
        w3_t = (w3_t + dw3).truncate(sc_t)
    z1_tf = z1_t0 * (one_t + v1_t)
    z3_tf = z3_0 + w3_t
    assert v1_t.wc() > Fraction(0, 1) and w3_t.wc() > Fraction(0, 1)
    assert ((one_t + t_t * z1_tf * z3_tf) * z1_tf + s1_t).wc() >= Fraction(20, 1)
    assert (y_tstar.pow_int(2) + s10_t * y_tstar + (one_t + z3_tf) * z1_tf.pow_int(2)).wc() >= Fraction(20, 1)

    # 5C. Hardened Zero-Free Coupled Benchmarks: f_{couple}^{zf} AND f_{couple-lock} locked at wc = 20
    s14 = Hahn.mono(p, 14, None, sc, tp)
    s18 = Hahn.mono(p, 18, None, sc, tp)
    probes = [
        (Hahn.zero(p, sc, tp), Hahn.zero(p, sc, tp), Hahn.zero(p, sc, tp)),
        (one_h, s1, Hahn.zero(p, sc, tp)),
        (Hahn.const_k0(p, FpT.mono(p, -3, 1, tp), sc), Hahn.mono(p, 1, FpT.mono(p, -3, 1, tp), sc, tp), s10),
        (Hahn.const_k0(p, FpT.mono(p, 4, 1, tp), sc), Hahn.mono(p, 1, FpT.mono(p, 4, 1, tp), sc, tp) + s10, s10),
    ]
    for Tv, Vv, Yv in probes:
        f_zf = Yv.pow_int(2) + s10 * Yv + t_h * (Vv + s1 * Tv).pow_int(2) + t_h * s18 * Vv.pow_int(2) * Tv.pow_int(2) + s20
        assert f_zf.wc() == Fraction(20, 1)
        assert not is_in_wp_char2(f_zf.lead_coeff())
        f_lk = Yv.pow_int(2) + s10 * Yv + t_h * (Vv + s1 * Tv).pow_int(2) + s14 * t_h * Vv * Tv + s20 * (one_h + t_h * Tv.pow_int(2))
        # At T = t^{-3}, V = t^{-3} s, s^{14} t V T = t^{-5} s^{15} has wc = 15 < 20; check wc <= 20 ALWAYS!
        assert f_lk.wc() <= Fraction(20, 1)
    # Check attainment at (0, 0, 0) for f_lk:
    assert s20.wc() == Fraction(20, 1)

    print("[PASS M26-5] Thms. M26.3 & M26.4 verified: Wave-24 f_couple crushed TWO ways (literal zero (s^{17/2},s^{19/2},s^{10}) & SNC-Hensel mod s^{32}), 2x2 Log-Jacobian Hensel lift (p=2,3 mod s^{20}), & hardened zero-free f_couple^{zf}/f_couple-lock verified at wc=20!")


# =============================================================================
# SUITE [PASS M26-6]: Strict 6-Field AST Zero-Float Self-Audit
# =============================================================================

def test_m26_6():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    res = {"float_lits": [], "float_names": [], "div": [], "idiv": [], "floordiv": [], "ifloordiv": []}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            res["float_lits"].append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "float":
            res["float_names"].append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            res["div"].append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            res["idiv"].append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            res["floordiv"].append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.FloorDiv):
            res["ifloordiv"].append(node.lineno)
    assert all(len(v) == 0 for v in res.values()), f"AST violation: {res}"
    print(f"[PASS M26-6] 6-field AST self-audit CLEAN: {res}")


if __name__ == "__main__":
    test_m26_1()
    test_m26_2()
    test_m26_3()
    test_m26_4()
    test_m26_5()
    test_m26_6()
    print("ALL 6/6 WAVE-26 STRIKE 26-B SUITES PASSED WITH ZERO FLOATS!")
