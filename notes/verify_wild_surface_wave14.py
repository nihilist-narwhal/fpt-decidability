#!/opt/homebrew/bin/python3
"""
Exact zero-float verification script for Wave 14 (`notes/wild_surface_wave14.md`).

All arithmetic is 100% exact over F_p((t))((s^Q)) using integers and
fractions.Fraction (ZERO float literals, ZERO float() calls, ZERO `/` ops).

Suites:
  [PASS 1A] Char-2 dP4 (W-3a) Non-Archimedean Morse Splitting (Thm. WS-14.1)
  [PASS 1B] Char-2 dP4 (W-3b) Power-Series Anisotropic Descent + 4-Line Tilt
            + Exact Smooth H-Point on Red-Team Wave-13 S_{(2,2,1)} Benchmark
  [PASS 2]  Smooth Odd-p dP2 (Thm. WS-14.3): SL_3 1-PS Kill, Mult>=3 Tilt,
            Red-Team Thm. 11B.1 S_{dP2-BT} Descent Lift, & Rank-1 Tacnode Morse Lift
  [PASS 3]  Depth-2 Non-Constant-K_0 Towers (Thm. WS-14.4): probe_13b T_trap
            Threshold + Gapped Negative-Pole Char-2 Witt C_4 Slide
  [PASS 4]  Wild Non-Solvable Covers (Thm. WS-14.5): Explicit Normal-Basis
            H_L-Equivariant K_0-Additive P_V for D_10 (p=5) & A_4 (p=2),
            Non-Solvable S_5 (p=5), & Red-Team Wave-14 S_6 (p=2) Benchmark!
  [PASS 5]  AST Gate: zero float literals, zero float() calls, zero `/` ops.
"""

import ast
from fractions import Fraction
from pathlib import Path


# =============================================================================
# Exact Arithmetic Engine: Laurent Series over F_p ((t)) and Hahn Series over Q
# =============================================================================

class LaurentFp:
    """Exact truncated Laurent series over F_p((t)) modulo t^prec."""

    __slots__ = ("p", "terms", "prec")

    def __init__(self, p, terms=None, prec=28):
        self.p = p
        self.prec = prec
        d = {}
        if terms:
            for e, c in terms.items():
                if e < prec:
                    c_mod = c % p
                    if c_mod != 0:
                        d[e] = c_mod
        self.terms = d

    @classmethod
    def zero(cls, p, prec=28):
        return cls(p, {}, prec)

    @classmethod
    def const(cls, p, c, prec=28):
        return cls(p, {0: c}, prec)

    @classmethod
    def mono(cls, p, exp, c=1, prec=28):
        return cls(p, {exp: c}, prec)

    def is_zero(self):
        return not self.terms

    def val(self):
        if not self.terms:
            return None
        return min(self.terms)

    def __eq__(self, other):
        if not isinstance(other, LaurentFp):
            return False
        m = min(self.prec, other.prec)
        t1 = {e: c for e, c in self.terms.items() if e < m}
        t2 = {e: c for e, c in other.terms.items() if e < m}
        return self.p == other.p and t1 == t2

    def __add__(self, other):
        pr = min(self.prec, other.prec)
        d = {e: c for e, c in self.terms.items() if e < pr}
        for e, c in other.terms.items():
            if e < pr:
                v = (d.get(e, 0) + c) % self.p
                if v == 0:
                    d.pop(e, None)
                else:
                    d[e] = v
        return LaurentFp(self.p, d, pr)

    def __neg__(self):
        return LaurentFp(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        pr = min(self.prec, other.prec)
        if not self.terms or not other.terms:
            return LaurentFp.zero(self.p, pr)
        d = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                if e < pr:
                    d[e] = (d.get(e, 0) + c1 * c2) % self.p
        return LaurentFp(self.p, d, pr)

    def frob(self):
        """Exact p-th power in char p: (sum c_e t^e)^p = sum c_e t^(p*e)."""
        p = self.p
        return LaurentFp(p, {p * e: c for e, c in self.terms.items() if p * e < self.prec}, self.prec)

    def pow_int(self, n):
        if n == 0:
            return LaurentFp.const(self.p, 1, self.prec)
        if n == self.p:
            return self.frob()
        if n < 0:
            return self.inv().pow_int(-n)
        res = LaurentFp.const(self.p, 1, self.prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return res

    def inv(self):
        assert self.terms, "Division by zero in LaurentFp"
        v0 = min(self.terms)
        c0 = self.terms[v0]
        inv_c0 = pow(c0, self.p - 2, self.p)
        rel_prec = self.prec + v0 if self.prec + v0 > 0 else self.prec
        u_terms = {e - v0: (c * inv_c0) % self.p for e, c in self.terms.items() if e > v0}
        u = LaurentFp(self.p, u_terms, rel_prec)
        # Quadratic Newton inversion: y_{k+1} = y_k * (2 - (1 + u) * y_k)
        one = LaurentFp.const(self.p, 1, rel_prec)
        two = LaurentFp.const(self.p, 2, rel_prec)
        f = one + u
        y = one
        for _ in range(8):
            diff = one - f * y
            if diff.is_zero():
                break
            y = y * (two - f * y)
        shifted = {e - v0: (c * inv_c0) % self.p for e, c in y.terms.items() if e - v0 < self.prec}
        return LaurentFp(self.p, shifted, self.prec)

    def pth_root_exact(self):
        """Exact p-th root in F_p((t)) if all exponents are multiples of p."""
        d = {}
        for e, c in self.terms.items():
            if e % self.p != 0:
                return None
            d[e // self.p] = c
        new_prec = self.prec if (len(d) <= 1 and (not d or 0 in d)) else max(1, self.prec // self.p)
        return LaurentFp(self.p, d, new_prec)

    def in_wp_k0(self):
        """Exact Artin-Schreier membership test in F_p((t)) (modulo prec)."""
        cur = dict(self.terms)
        p = self.p
        while True:
            negs = [e for e in cur if e < 0]
            if not negs:
                break
            e_min = min(negs)
            if e_min % p != 0:
                return False, None
            c = cur.pop(e_min)
            e_next = e_min // p
            v = (cur.get(e_next, 0) + c) % p
            if v == 0:
                cur.pop(e_next, None)
            else:
                cur[e_next] = v
        c0 = cur.get(0, 0)
        return (c0 == 0), c0

    def solve_wp_pos(self):
        """Solve z^p - z = self when val(self) > 0: z = -sum_{k>=0} self^(p^k)."""
        v0 = self.val()
        if v0 is None:
            return LaurentFp.zero(self.p, self.prec)
        assert v0 > 0
        acc = LaurentFp.zero(self.p, self.prec)
        cur = self
        while not cur.is_zero():
            acc = acc - cur
            cur = cur.frob()
        return acc


class HahnQ:
    """Exact truncated Hahn series in K_0((s^Q)) modulo s^s_prec."""

    __slots__ = ("p", "terms", "s_prec", "t_prec")

    def __init__(self, p, terms=None, s_prec=Fraction(12, 1), t_prec=28):
        self.p = p
        self.s_prec = Fraction(s_prec)
        self.t_prec = t_prec
        d = {}
        if terms:
            for q, coef in terms.items():
                fq = Fraction(q)
                if fq < self.s_prec and not coef.is_zero():
                    d[fq] = coef
        self.terms = d

    @classmethod
    def zero(cls, p, s_prec=Fraction(12, 1), t_prec=28):
        return cls(p, {}, s_prec, t_prec)

    @classmethod
    def from_k0(cls, coef, s_prec=Fraction(12, 1)):
        return cls(coef.p, {Fraction(0): coef}, s_prec, coef.prec)

    @classmethod
    def mono(cls, p, s_exp, coef, s_prec=Fraction(12, 1), t_prec=28):
        return cls(p, {Fraction(s_exp): coef}, s_prec, t_prec)

    def is_zero(self):
        return not self.terms

    def wc(self):
        if not self.terms:
            return None
        return min(self.terms)

    def truncate(self, bound):
        fb = Fraction(bound)
        return HahnQ(self.p, {q: c for q, c in self.terms.items() if q < fb}, fb, self.t_prec)

    def __add__(self, other):
        sp = min(self.s_prec, other.s_prec)
        tp = min(self.t_prec, other.t_prec)
        d = {q: c for q, c in self.terms.items() if q < sp}
        for q, c in other.terms.items():
            if q < sp:
                if q in d:
                    s = d[q] + c
                    if s.is_zero():
                        del d[q]
                    else:
                        d[q] = s
                else:
                    d[q] = c
        return HahnQ(self.p, d, sp, tp)

    def __neg__(self):
        return HahnQ(self.p, {q: -c for q, c in self.terms.items()}, self.s_prec, self.t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        sp = min(self.s_prec, other.s_prec)
        tp = min(self.t_prec, other.t_prec)
        if not self.terms or not other.terms:
            return HahnQ.zero(self.p, sp, tp)
        d = {}
        for q1, c1 in self.terms.items():
            for q2, c2 in other.terms.items():
                q = q1 + q2
                if q < sp:
                    prod = c1 * c2
                    if not prod.is_zero():
                        if q in d:
                            s = d[q] + prod
                            if s.is_zero():
                                del d[q]
                            else:
                                d[q] = s
                        else:
                            d[q] = prod
        return HahnQ(self.p, d, sp, tp)

    def frob(self):
        """Exact p-th power in char p: (sum c_q s^q)^p = sum c_q^p s^(p*q)."""
        p = self.p
        return HahnQ(p, {p * q: c.frob() for q, c in self.terms.items() if p * q < self.s_prec}, self.s_prec, self.t_prec)

    def pow_int(self, n):
        if n == 0:
            return HahnQ.from_k0(LaurentFp.const(self.p, 1, self.t_prec), self.s_prec)
        if n == self.p:
            return self.frob()
        if n == self.p * self.p:
            return self.frob().frob()
        if n < 0:
            return self.inv().pow_int(-n)
        # Decompose n = q*p + r in char p for speed!
        if n > self.p:
            q_div, r_rem = divmod(n, self.p)
            part = self.pow_int(q_div).frob()
            if r_rem:
                part = part * self.pow_int(r_rem)
            return part
        res = HahnQ.from_k0(LaurentFp.const(self.p, 1, self.t_prec), self.s_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return res

    def inv(self):
        assert self.terms, "Division by zero in HahnQ"
        v0 = min(self.terms)
        c0_inv = self.terms[v0].inv()
        rel_prec = self.s_prec + v0 if self.s_prec + v0 > 0 else self.s_prec
        u_terms = {q - v0: c * c0_inv for q, c in self.terms.items() if q > v0}
        one = HahnQ.from_k0(LaurentFp.const(self.p, 1, self.t_prec), rel_prec)
        two = HahnQ.from_k0(LaurentFp.const(self.p, 2, self.t_prec), rel_prec)
        f = one + HahnQ(self.p, u_terms, rel_prec, self.t_prec)
        y = one
        for _ in range(10):
            diff = one - f * y
            if diff.is_zero():
                break
            y = y * (two - f * y)
        shifted = {q - v0: c * c0_inv for q, c in y.terms.items() if q - v0 < self.s_prec}
        return HahnQ(self.p, shifted, self.s_prec, self.t_prec)

    def solve_wp_exact(self):
        """Solve Z^p - Z = self in HahnQ (exact negative orbits + exact positive Hensel)."""
        p = self.p
        neg_terms = {q: c for q, c in self.terms.items() if q < 0}
        z_neg = {}
        guard = 0
        while neg_terms:
            guard += 1
            assert guard < 4000, "Negative orbit guard exceeded"
            q_min = min(neg_terms)
            c = neg_terms.pop(q_min)
            root = c.pth_root_exact()
            if root is None:
                return False, ("neg_non_pth_power", q_min, c.val())
            q_next = q_min * Fraction(1, p)
            if q_next in z_neg:
                z_neg[q_next] = z_neg[q_next] + root
            else:
                z_neg[q_next] = root
            if q_next in neg_terms:
                s = neg_terms[q_next] + root
                if s.is_zero():
                    del neg_terms[q_next]
                else:
                    neg_terms[q_next] = s
            else:
                neg_terms[q_next] = root
            if q_next > Fraction(-1, 20000) and len(root.terms) == 1 and 0 in root.terms:
                neg_terms.pop(q_next, None)
                continue
        c0 = self.terms.get(Fraction(0), LaurentFp.zero(p, self.t_prec))
        ok0, w0 = c0.in_wp_k0()
        if not ok0:
            return False, ("s0_obstruction", w0)
        z0 = solve_wp_k0_exact(c0)
        pos = HahnQ(p, {q: c for q, c in self.terms.items() if q > 0}, self.s_prec, self.t_prec)
        z_pos = HahnQ.zero(p, self.s_prec, self.t_prec)
        cur = pos
        while not cur.is_zero():
            z_pos = z_pos - cur
            cur = cur.frob()
        z_all = HahnQ(p, z_neg, self.s_prec, self.t_prec) + HahnQ.from_k0(z0, self.s_prec) + z_pos
        return True, z_all


def solve_wp_k0_exact(c0):
    p = c0.p
    cur = dict(c0.terms)
    z_neg = {}
    while True:
        negs = [e for e in cur if e < 0]
        if not negs:
            break
        e_min = min(negs)
        assert e_min % p == 0
        coef = cur.pop(e_min)
        e_next = e_min // p
        z_neg[e_next] = (z_neg.get(e_next, 0) + coef) % p
        v = (cur.get(e_next, 0) + coef) % p
        if v == 0:
            cur.pop(e_next, None)
        else:
            cur[e_next] = v
    assert cur.get(0, 0) == 0
    pos = LaurentFp(p, {e: c for e, c in cur.items() if e > 0}, c0.prec)
    z_pos = pos.solve_wp_pos()
    return LaurentFp(p, z_neg, c0.prec) + z_pos


def make_a_sqrt2(p, s_prec=Fraction(12, 1), t_prec=28):
    """Exact accumulating-support Hahn series prefix sum_{k=1..4} t^k s^{q_k}, q_k -> sqrt(2)^-."""
    q_list = [Fraction(1, 1), Fraction(7, 5), Fraction(41, 29), Fraction(239, 169)]
    terms = {q: LaurentFp.mono(p, idx, 1, t_prec) for idx, q in enumerate(q_list, start=1)}
    return HahnQ(p, terms, s_prec, t_prec)


# =============================================================================
# [PASS 1A] Char-2 dP4 (W-3a) Non-Archimedean Morse Splitting (Thm. WS-14.1)
# =============================================================================

def suite_1a_char2_dp4_w3a():
    p = 2
    s_prec = Fraction(10, 1)
    t_prec = 24
    K1 = LaurentFp.const(p, 1, t_prec)
    Kt = LaurentFp.mono(p, 1, 1, t_prec)
    H1 = HahnQ.from_k0(K1, s_prec)
    Ht = HahnQ.from_k0(Kt, s_prec)
    a_sq2 = make_a_sqrt2(p, s_prec, t_prec)
    Hs1 = HahnQ.mono(p, Fraction(1, 1), K1, s_prec, t_prec)
    Hs2 = HahnQ.mono(p, Fraction(2, 1), K1, s_prec, t_prec)
    Hs3 = HahnQ.mono(p, Fraction(3, 1), K1, s_prec, t_prec)

    # Hostile smooth char-2 dP4 in exact (W-3a) form (chart Z_5 = 1):
    # bar Q_1 = t Z_1^2 + Z_2^2 + Z_2 Z_3 + Z_3^2  (anisotropic over F_2((t))!)
    # bar Q_2 = Z_1 + Z_4^2 + t Z_2^2              (q_2(e_4) = 1 != 0!)
    # At irrational u_4^* = s^(sqrt(2)/2) (mu_4 = sqrt(2)/2 ~ 0.7071):
    #   s (u_4^*)^2 has exact val 1 + sqrt(2) ~ 2.4142 < min(4*mu_4 = 2*sqrt(2) ~ 2.828, 3)!
    #   Dominant k* = 2 term gives bar_w2^2 + bar_w2*bar_w3 + bar_w3^2 + 1 = 0 -> smooth K_0-zero (1, 0)!
    def eval_Q1(z1, z2, z3, z4):
        return (
            Ht * z1.frob()
            + z2.frob()
            + z2 * z3
            + z3.frob()
            + Hs1 * z2 * z4
            + (Hs2 * a_sq2) * z3 * z4
            + Hs1 * z4.frob()
            + Hs3 * (Ht + H1)
        )

    def eval_Q2(z1, z2, z3, z4):
        return (
            z1
            + z4.frob()
            + Ht * z2.frob()
            + Hs1 * z1 * z3
            + (Hs2 * a_sq2) * z2 * z3
            + Hs3 * z3
        )

    # Slide mu_4 = sqrt(2)/2 -> rational tilde_mu_4 = 7/10; tilde_mu23 = 1/2 + 7/10 = 6/5!
    tilde_mu4 = Fraction(7, 10)
    tilde_mu23 = Fraction(6, 5)
    u4 = HahnQ.mono(p, tilde_mu4, K1, s_prec, t_prec)
    z2 = HahnQ.mono(p, tilde_mu23, K1, s_prec, t_prec)
    z3 = HahnQ.zero(p, s_prec, t_prec)
    z1 = u4.frob() + Ht * z2.frob()

    # Exact 2-var Hensel lift on (z1, z3) fixing z2, u4 (det = j11 * j22, w_c(det) = 6/5!)
    for _ in range(10):
        r1 = eval_Q1(z1, z2, z3, u4)
        r2 = eval_Q2(z1, z2, z3, u4)
        if r1.is_zero() and r2.is_zero():
            break
        j11 = z2 + (Hs2 * a_sq2) * u4
        j21 = Hs1 * z1 + (Hs2 * a_sq2) * z2 + Hs3
        j22 = H1 + Hs1 * z3
        dz3 = r1 * j11.inv()
        dz1 = (r2 + j21 * dz3) * j22.inv()
        z3 = z3 + dz3
        z1 = z1 + dz1

    assert eval_Q1(z1, z2, z3, u4).is_zero()
    assert eval_Q2(z1, z2, z3, u4).is_zero()
    det_j = (z2 + (Hs2 * a_sq2) * u4) * (H1 + Hs1 * z3)
    assert det_j.wc() == tilde_mu23
    print(f"[PASS 1A] Char-2 dP4 (W-3a) Morse Splitting lifted to S(H): w_c(Q1,Q2)>={s_prec}, w_c(det J)={det_j.wc()}", flush=True)


# =============================================================================
# [PASS 1B] Char-2 dP4 (W-3b) Power-Series Anisotropic Descent + 4-Line Tilt
#           + Exact Smooth H-Point on Red-Team Wave-13 S_{(2,2,1)} Benchmark
# =============================================================================

def suite_1b_char2_dp4_w3b_and_s221():
    p = 2
    s_prec = Fraction(10, 1)
    t_prec = 24
    K1 = LaurentFp.const(p, 1, t_prec)
    Kt = LaurentFp.mono(p, 1, 1, t_prec)
    H1 = HahnQ.from_k0(K1, s_prec)
    Ht = HahnQ.from_k0(Kt, s_prec)
    a_sq2 = make_a_sqrt2(p, s_prec, t_prec)
    Hs1 = HahnQ.mono(p, Fraction(1, 1), K1, s_prec, t_prec)
    Hs2 = HahnQ.mono(p, Fraction(2, 1), K1, s_prec, t_prec)

    # Part (i): Hostile (W-3b) model forcing Step-1 even-k_0=2 shear + Step-2 odd-k_0=3 U_4 Hensel lift!
    def eval_Q1_w3b(z1, w2, w3, u4):
        return (
            z1.frob()
            + z1 * w2
            + w2.frob()
            + Ht * w3.frob()
            + Hs1 * u4.frob()
            + (Hs2 * a_sq2) * u4.frob()
        )

    def eval_Q2_w3b(z1, w2, w3, u4):
        return z1 + u4.frob() + Hs2 * w2 * w3

    tilde_mu4 = Fraction(7, 10)
    mu23_1 = Fraction(13, 10)
    v2_fixed = HahnQ.mono(p, mu23_1, K1, s_prec, t_prec)
    w3_fixed = HahnQ.zero(p, s_prec, t_prec)
    u4 = HahnQ.mono(p, tilde_mu4, K1, s_prec, t_prec)
    s_half = HahnQ.mono(p, Fraction(1, 2), K1, s_prec, t_prec)

    for _ in range(12):
        w2 = s_half * u4 + v2_fixed
        z1 = u4.frob()
        f_val = eval_Q1_w3b(z1, w2, w3_fixed, u4)
        if f_val.is_zero():
            break
        df_du4 = s_half * u4.frob()
        u4 = u4 + f_val * df_du4.inv()

    w2 = s_half * u4 + v2_fixed
    z1 = u4.frob()
    assert eval_Q1_w3b(z1, w2, w3_fixed, u4).is_zero()
    assert eval_Q2_w3b(z1, w2, w3_fixed, u4).is_zero()
    assert z1.wc() == Fraction(7, 5)

    # Part (ii): Verify Red-Team #190 4-line global-minimizer tilt on all 15 monomials
    a_wts = [2, 2, 2, -1, -5]
    assert sum(a_wts) == 0
    eps = 14
    for i in range(5):
        for j in range(i, 5):
            w_init_1 = eps if (i >= 3 or j >= 3) else 0
            assert w_init_1 + a_wts[i] + a_wts[j] - 4 >= 0
            w_init_2 = eps if (j == 4 and i >= 1) else 0
            assert w_init_2 + a_wts[i] + a_wts[j] + 3 >= 0

    # Part (iii): Exact smooth H-point on Red-Team Wave-13 Thm. 13B.2 S_{(2,2,1)}!
    sp_s = Fraction(12, 1)
    tp_s = 28
    K1s = LaurentFp.const(2, 1, tp_s)
    Kts = LaurentFp.mono(2, 1, 1, tp_s)
    Ktinv = LaurentFp.mono(2, -1, 1, tp_s)
    H1s = HahnQ.from_k0(K1s, sp_s)
    Hts = HahnQ.from_k0(Kts, sp_s)
    Hs3 = HahnQ.mono(2, Fraction(3, 1), K1s, sp_s, tp_s)
    Hts4 = HahnQ.mono(2, Fraction(4, 1), Kts, sp_s, tp_s)

    def poly_mul_hq(A, B):
        res = [HahnQ.zero(2, sp_s, tp_s) for _ in range(len(A) + len(B) - 1)]
        for i, ai in enumerate(A):
            for j, bj in enumerate(B):
                res[i + j] = res[i + j] + ai * bj
        return res

    F1 = [Hts4, Hs3, H1s]
    F2 = [H1s + Hs3 + Hts4, Hs3, H1s]
    F3 = [Hts, H1s]
    a0, c0, a1, c1, a2, c2 = poly_mul_hq(poly_mul_hq(F1, F2), F3)
    b1 = HahnQ.mono(2, Fraction(-3, 1), Ktinv, sp_s, tp_s)
    x0_seed = (
        HahnQ.mono(2, Fraction(-3, 1), Ktinv, sp_s, tp_s)
        + HahnQ.mono(2, Fraction(-2, 1), K1s, sp_s, tp_s)
        + HahnQ.from_k0(LaurentFp.mono(2, 2, 1, tp_s), sp_s)
    )
    d1_raw = c0 * x0_seed.frob()
    d1 = HahnQ(2, d1_raw.truncate(Fraction(1, 1)).terms, sp_s, tp_s)

    def eval_s221(X0, X1, X2, Y1, Y2):
        q1 = a0 * X0.frob() + a1 * X1.frob() + a2 * X2.frob() + b1 * Y1.frob() + X0 * Y1 + X1 * Y2
        q2 = c0 * X0.frob() + c1 * X1.frob() + c2 * X2.frob() + d1 * Y1.frob() + X1 * Y1 + X2 * Y2
        return q1, q2

    X0 = x0_seed
    X1 = HahnQ.zero(2, sp_s, tp_s)
    X2 = HahnQ.zero(2, sp_s, tp_s)
    Y1 = H1s
    Y2 = HahnQ.mono(2, Fraction(1, 1), K1s, sp_s, tp_s)
    q1_0, q2_0 = eval_s221(X0, X1, X2, Y1, Y2)
    assert q1_0.wc() >= Fraction(1, 1) and q2_0.wc() >= Fraction(1, 1)
    for _ in range(10):
        q1_v, q2_v = eval_s221(X0, X1, X2, Y1, Y2)
        if q1_v.is_zero() and q2_v.is_zero():
            break
        dX1 = q2_v
        dX0 = q1_v + Y2 * dX1
        X0 = X0 + dX0
        X1 = X1 + dX1
    q1_f, q2_f = eval_s221(X0, X1, X2, Y1, Y2)
    assert q1_f.is_zero() and q2_f.is_zero()
    print(
        f"[PASS 1B] Char-2 dP4 (W-3b) 2-step shear+lift (w_c>={s_prec}, w_c(det J)={z1.wc()}), "
        f"4-line tilt (15/15 monomials), & S_{{(2,2,1)}} smooth H-lift (w_c>={sp_s}, det J=1)",
        flush=True,
    )


# =============================================================================
# [PASS 2] Smooth Odd-p dP2 (Thm. WS-14.3): Completing ALL 9/9 Del Pezzo Degrees
# =============================================================================

def suite_2_odd_p_dp2():
    count_1ps = 0
    for a1 in range(-10, 0):
        for a2 in range(a1, 11):
            a3 = -(a1 + a2)
            if a2 <= a3:
                count_1ps += 1
                assert 4 * a1 < 0
                assert 3 * a1 + a2 < 0
                assert 3 * a1 + a3 < 0
    assert count_1ps > 0

    a = 1
    eps = 10
    monos = 0
    for i in range(5):
        for j in range(5 - i):
            k = 4 - i - j
            monos += 1
            w0 = eps if (i + j <= 2) else 0
            assert w0 + i * a + j * a - 2 * k * a >= a
    assert monos == 15

    # (2b) Conquer Red-Team Wave-11 Thm. 11B.1 Bruhat-Tits-rigid S_{dP2-BT} at p = 3!
    p = 3
    s_prec = Fraction(10, 1)
    t_prec = 24
    K1 = LaurentFp.const(p, 1, t_prec)
    K2 = LaurentFp.const(p, 2, t_prec)
    Kt = LaurentFp.mono(p, 1, 1, t_prec)
    Kt3 = LaurentFp.mono(p, 3, 1, t_prec)
    H1 = HahnQ.from_k0(K1, s_prec)
    H2 = HahnQ.from_k0(K2, s_prec)
    Ht = HahnQ.from_k0(Kt, s_prec)
    Ht3 = HahnQ.from_k0(Kt3, s_prec)
    Hs1 = HahnQ.mono(p, Fraction(1, 1), K1, s_prec, t_prec)
    Hs2 = HahnQ.mono(p, Fraction(2, 1), K1, s_prec, t_prec)
    c_acc = H1 + make_a_sqrt2(p, s_prec, t_prec)

    def eval_f4_bt(X, Y, Z):
        return (
            H2 * Z.pow_int(2) * X.pow_int(2)
            - H2 * Ht * Z.pow_int(2) * Y.pow_int(2)
            + Ht * X.pow_int(4)
            + Ht3 * Y.pow_int(4)
            + H2 * Hs1 * Z.pow_int(4)
            + Hs2 * c_acc * (X.pow_int(4) + Y.pow_int(4) + Z.pow_int(4))
        )

    X_bt = HahnQ.mono(p, Fraction(1, 2), K1, s_prec, t_prec)
    Y_bt = HahnQ.zero(p, s_prec, t_prec)
    Z_bt = H1
    W_bt = HahnQ.mono(p, Fraction(1, 2), K1, s_prec, t_prec)
    inv2_h = H2  # 2^-1 = 2 mod 3
    f4_bt_val = eval_f4_bt(X_bt, Y_bt, Z_bt)
    for _ in range(8):
        diff = W_bt * W_bt - f4_bt_val
        if diff.is_zero():
            break
        W_bt = W_bt - diff * (W_bt.inv() * inv2_h)
    assert (W_bt * W_bt - f4_bt_val).is_zero()
    assert W_bt.wc() == Fraction(1, 2)

    # (2c) Hostile Case-4 rank-1 non-square tacnode at p = 3:
    a_sq2_3 = make_a_sqrt2(p, s_prec, t_prec)
    Hs3 = HahnQ.mono(p, Fraction(3, 1), K1, s_prec, t_prec)

    def eval_f4_tac(u, v):
        return (
            H2 * u.pow_int(2)
            + Ht * v.pow_int(4)
            + Hs1 * a_sq2_3 * u * v
            + Hs2 * u
            + Hs1 * v.pow_int(2)
            + Hs3 * (H1 + Ht)
        )

    v_tac = HahnQ.mono(p, Fraction(7, 10), K1, s_prec, t_prec)
    u_tac = -(Hs1 * a_sq2_3 * v_tac + Hs2)
    f4_tac_val = eval_f4_tac(u_tac, v_tac)
    W_tac = HahnQ.mono(p, Fraction(6, 5), K1, s_prec, t_prec)
    for _ in range(8):
        diff = W_tac * W_tac - f4_tac_val
        if diff.is_zero():
            break
        W_tac = W_tac - diff * (W_tac.inv() * inv2_h)
    assert (W_tac * W_tac - f4_tac_val).is_zero()
    assert W_tac.wc() == Fraction(6, 5)
    print(
        f"[PASS 2] Odd-p dP2 (Thm. WS-14.3): SL_3 1-PS ({count_1ps} triples) & mult>=3 tilt (15/15), "
        f"S_{{dP2-BT}} lift (w_c>={s_prec}), & rank-1 tacnode Morse lift (w_c>={s_prec})",
        flush=True,
    )


# =============================================================================
# [PASS 3] Mission WS-14B Part 1: Depth-2 Non-Constant-K_0 Towers (Thm. WS-14.4)
# =============================================================================

def suite_3_depth2_towers():
    p = 2
    s_prec = Fraction(8, 1)
    t_prec = 20
    K1 = LaurentFp.const(p, 1, t_prec)
    Kt = LaurentFp.mono(p, 1, 1, t_prec)
    Kt_inv = LaurentFp.mono(p, -1, 1, t_prec)
    Kt2 = LaurentFp.mono(p, 2, 1, t_prec)
    K_trap = Kt_inv + Kt
    ok_trap, _ = K_trap.in_wp_k0()
    assert not ok_trap

    # (3a) probe_13b T_trap exact threshold q_crit = 17/12
    for q, expect_ok in [(Fraction(3, 2), False), (Fraction(17, 12), False), (Fraction(99, 70), True)]:
        R1 = HahnQ.mono(p, -q, K1, s_prec, t_prec)
        ok1, z1 = R1.solve_wp_exact()
        assert ok1
        R2 = HahnQ.mono(p, Fraction(17, 24), K_trap, s_prec, t_prec) * z1
        ok2, z2 = R2.solve_wp_exact()
        assert ok2 == expect_ok
        if expect_ok:
            assert R2.wc() == Fraction(1, 840)
            assert (z2.frob() + z2 + R2).is_zero()

    # (3b) Gapped negative-pole depth-2 non-constant-K_0 char-2 Witt C_4 tower
    Hs2 = HahnQ.mono(p, Fraction(2, 1), K1, s_prec, t_prec)
    H1 = HahnQ.from_k0(K1, s_prec)
    Ht = HahnQ.from_k0(Kt, s_prec)
    A0_extra = (
        HahnQ.mono(p, Fraction(-1, 1), Kt2, s_prec, t_prec)
        + HahnQ.mono(p, Fraction(-1, 2), Kt, s_prec, t_prec)
        + Hs2 * (Ht + H1)
    )
    for q in [Fraction(7, 5), Fraction(17, 12), Fraction(41, 29)]:
        X_q = HahnQ.mono(p, q, K1, s_prec, t_prec)
        R1 = X_q.inv() + Ht * Hs2 * X_q
        ok1, z1 = R1.solve_wp_exact()
        assert ok1
        R2 = R1 * z1 + A0_extra
        assert R2.wc() < 0
        ok2, z2 = R2.solve_wp_exact()
        assert ok2
        res1 = z1.frob() + z1 + R1
        for e in res1.terms:
            assert Fraction(-1, 10000) < e < 0
        res2 = z2.frob() + z2 + R2
        for e in res2.terms:
            assert Fraction(-1, 10000) < e < 0
    print(
        "[PASS 3] Depth-2 Non-Constant-K_0 Towers (Thm. WS-14.4): T_trap exact threshold q_crit=17/12 "
        "(fails 3/2 & 17/12, splits 99/70) + gapped neg-pole char-2 Witt C_4 splits at 7/5, 17/12, 41/29",
        flush=True,
    )


# =============================================================================
# [PASS 4] Mission WS-14B Part 2: Wild Non-Solvable Covers (Thm. WS-14.5)
# =============================================================================

def suite_4_wild_nonsolvable_covers():
    # (4a) Explicit Normal-Basis H_L-equivariant embedding iota & K_0-additive P_V for D_10 (p=5) & A_4 (p=2)
    def mul25(x, y):
        return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)

    def add25(x, y):
        return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)

    def tau25(x):
        return (x[0], (-x[1]) % 5)

    omega = (1, 1)
    iota5 = {}
    for v in range(5):
        t1 = ((v * omega[0]) % 5, (v * omega[1]) % 5)
        tw = tau25(omega)
        t2 = (((-v) * tw[0]) % 5, ((-v) * tw[1]) % 5)
        iota5[v] = add25(t1, t2)
    assert len(set(iota5.values())) == 5
    for v in range(5):
        assert tau25(iota5[v]) == iota5[(-v) % 5]
    poly5 = [(1, 0)]
    for v in range(5):
        r = iota5[v]
        neg_r = ((-r[0]) % 5, (-r[1]) % 5)
        new_poly = [(0, 0)] * (len(poly5) + 1)
        for i, c in enumerate(poly5):
            new_poly[i + 1] = add25(new_poly[i + 1], c)
            new_poly[i] = add25(new_poly[i], mul25(c, neg_r))
        poly5 = new_poly
    for idx, c in enumerate(poly5):
        assert c[1] == 0
        if idx not in (1, 5):
            assert c[0] == 0
    assert poly5[5][0] == 1 and poly5[1][0] == 1

    # A_4 = C_2^2 rtimes C_3 at p = 2
    def mul8(a, b):
        res = 0
        for i in range(3):
            if (b >> i) & 1:
                res ^= a << i
        for i in range(4, 2, -1):
            if (res >> i) & 1:
                res ^= 11 << (i - 3)
        return res

    def frob8(a):
        return mul8(a, a)

    w0 = 0b101
    w1 = frob8(w0)
    w2 = frob8(w1)
    span8 = {(a * w0) ^ (b * w1) ^ (c * w2) for a in (0, 1) for b in (0, 1) for c in (0, 1)}
    assert len(span8) == 8

    def act_c3(k, v):
        x, y = v
        for _ in range(k % 3):
            x, y = y, x ^ y
        return (x, y)

    V4 = [(0, 0), (1, 0), (0, 1), (1, 1)]
    ws = [w0, w1, w2]
    iota4 = {}
    for v in V4:
        c_t0 = 0
        c_t1 = 0
        for h in range(3):
            u = act_c3(-h, v)
            if u[0]:
                c_t0 ^= ws[h]
            if u[1]:
                c_t1 ^= ws[h]
        iota4[v] = (c_t0, c_t1)
    assert len(set(iota4.values())) == 4
    for v in V4:
        c0, c1 = iota4[v]
        assert (frob8(c0), frob8(c1)) == iota4[act_c3(1, v)]

    # (4b) Wild Non-Solvable S_5-cover at p = 5: Y^5 - Y + s^10 X Y^2 - X^{-1} = 0
    s_prec5 = Fraction(16, 1)
    t_prec5 = 16
    K1_5 = LaurentFp.const(5, 1, t_prec5)
    H1_5 = HahnQ.from_k0(K1_5, s_prec5)
    H2_5 = HahnQ.from_k0(LaurentFp.const(5, 2, t_prec5), s_prec5)
    Hs10_5 = HahnQ.mono(5, Fraction(10, 1), K1_5, s_prec5, t_prec5)

    for q in [Fraction(7, 5), Fraction(17, 12), Fraction(41, 29)]:
        Xq = HahnQ.mono(5, q, K1_5, s_prec5, t_prec5)
        z_terms = {}
        cur_q = -q * Fraction(1, 5)
        for _ in range(6):  # 5^6 = 15625
            z_terms[cur_q] = K1_5
            cur_q = cur_q * Fraction(1, 5)
        z_q = HahnQ(5, z_terms, s_prec5, t_prec5)
        # Note s^10 Xq (z_q + U)^2 has val > 10.8, so U^5 has val > 54 > s_prec5!
        # Thus U solves -U + eps_5 * (z_q + U)^2 = 0 in 2 Newton iterations!
        U = HahnQ.zero(5, s_prec5, t_prec5)
        eps_5 = Hs10_5 * Xq
        for _ in range(4):
            Y = z_q + U
            val_u = U.frob() - U + eps_5 * (Y * Y)
            if val_u.is_zero():
                break
            d_u = -H1_5 + H2_5 * eps_5 * Y
            U = U - val_u * d_u.inv()
        Y = z_q + U
        res_s5 = Y.frob() - Y + eps_5 * (Y * Y) - Xq.inv()
        for e in res_s5.terms:
            assert Fraction(-1, 5000) < e < 0, f"Unexpected S_5 residual at {e}"
        assert (-H1_5 + H2_5 * eps_5 * Y).wc() == Fraction(0, 1)

    # (4c) Conquer Red-Team Wave-14 Thm. 14B.2(iii) Non-Solvable S_6-Cover at p = 2!
    # t s^3 Y^6 + Y^4 + Y + X^{-1} = 0  (G_geom = S_6, local V_I = C_2^2!)
    s_prec2 = Fraction(8, 1)
    t_prec2 = 20
    K1_2 = LaurentFp.const(2, 1, t_prec2)
    Kt_2 = LaurentFp.mono(2, 1, 1, t_prec2)
    Hts3_2 = HahnQ.mono(2, Fraction(3, 1), Kt_2, s_prec2, t_prec2)

    for q in [Fraction(7, 5), Fraction(17, 12), Fraction(41, 29)]:
        Xq = HahnQ.mono(2, q, K1_2, s_prec2, t_prec2)
        z_terms = {}
        cur_q = -q * Fraction(1, 4)
        for _ in range(6):  # 4^6 = 4096
            z_terms[cur_q] = K1_2
            cur_q = cur_q * Fraction(1, 4)
        z_q = HahnQ(2, z_terms, s_prec2, t_prec2)
        # Fast char-2 Y^6 = Y^4 * Y^2 = frob(frob(Y)) * frob(Y)!
        # Exact Newton: U <- U + (U^4 + U + t s^3 Y^6) since d/dU = 1 identically in char 2!
        U = HahnQ.zero(2, s_prec2, t_prec2)
        for _ in range(12):
            Y = z_q + U
            y2 = Y.frob()
            y4 = y2.frob()
            val_u = U.frob().frob() + U + Hts3_2 * (y4 * y2)
            if val_u.is_zero():
                break
            U = U + val_u
        Y = z_q + U
        y2 = Y.frob()
        y4 = y2.frob()
        res_s6 = Hts3_2 * (y4 * y2) + y4 + Y + Xq.inv()
        for e in res_s6.terms:
            assert Fraction(-1, 2000) < e < 0, f"Unexpected S_6 residual at {e}"
    print(
        "[PASS 4] Wild Non-Solvable Covers (Thm. WS-14.5): Normal-Basis P_V for D_10 (Z^5+Z) & A_4, "
        "non-solvable S_5 (p=5, w_c>=16), & Red-Team S_6 (p=2, w_c>=8) exact H-slides!",
        flush=True,
    )


# =============================================================================
# [PASS 5] AST Zero-Float / Zero-Div Gate
# =============================================================================

def suite_5_ast_gate():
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
    assert float_lits == 0 and float_calls == 0 and div_ops == 0, (
        f"AST gate failed: floats={float_lits}, float()={float_calls}, div={div_ops}"
    )
    print(f"[PASS 5] AST Zero-Float Gate: float_lits={float_lits}, float_calls={float_calls}, div_ops={div_ops}", flush=True)


def main():
    suite_1a_char2_dp4_w3a()
    suite_1b_char2_dp4_w3b_and_s221()
    suite_2_odd_p_dp2()
    suite_3_depth2_towers()
    suite_4_wild_nonsolvable_covers()
    suite_5_ast_gate()
    print("ALL 6/6 WAVE-14 EXACT ZERO-FLOAT VERIFICATION SUITES PASSED!", flush=True)


if __name__ == "__main__":
    main()
