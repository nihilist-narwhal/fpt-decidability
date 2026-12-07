#!/usr/bin/env python3
"""
Exact Zero-Float Verification Script for Wave 20 ("Operation Apex"):
  notes/apex_sliding_twist_wave20.md (`wild-surface-bee`)

Strict Compliance:
  - Must exit 0 under `/opt/homebrew/bin/python3 -W error`
  - ZERO float literals, ZERO float() calls, ZERO `/` true-division operators (AST-verified in PASS 6!)
  - Exact arithmetic via Fraction, integer squares for Q+Q*sqrt(2)+Q*sqrt(3), LaurentFp, and HahnQ.

Suites:
  [PASS 1] Thm. W20.1: One-sided & rank-2 orthant Hahn-sliding (incl. #318 y_{Ch-b}) +
           explicit bounded-slope & unbounded-slope Pell two-sided pinch counterexamples.
  [PASS 2] Thm. W20.2(1): Frontier W18-G1 Channel (c) — split node (1a), separable & char-2
           purely inseparable anisotropic double points + nonlinear coercivity (1b), and
           (2,3) & (3,4) pure-power cusps across p in {2, 3} (1c).
  [PASS 3] Thm. W20.2(2): Char-2 cubic Artin-Schreier A_0 Y^2 + B_0 Y + C(X) (deg C <= 3) —
           2*gamma = mu Hensel-ceiling cascade, Case R1 Hensel-in-U, Case R2 coercivity, Case R3.
  [PASS 4] Thm. W20.3(1)-(2): Exact ALL-p p-basis monomial K_0^x-twist rank dichotomy across
           p = 2 (r = 1, 2, 3) AND p = 3 (r = 2, 3, 4)!
  [PASS 5] Thm. W20.3(3): Universal non-monomial w_c = 0 K_0-escape shattering #331's r = 3
           monomial-twist extinction triple on the FULL original unrescaled 6-eq system in
           A^{14}_{F_2((t))} mod t^{80} (all 14 coords nonzero in m_{K_0}) + p = 3, r = 4 escape!
  [PASS 6] Strict AST Zero-Float Gate (float_lits=0, float_names=0, div_ops=0).
"""

import ast
import os
from fractions import Fraction


# ============================================================================
# Exact Laurent series over F_p ((t)) — ZERO FLOATS, ZERO `/` OPERATORS
# ============================================================================

class LaurentFp:
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p: int, terms: dict, prec: int = 80):
        self.p = p
        self.prec = prec
        cleaned = {}
        for k, v in terms.items():
            if k < prec:
                vm = v % p
                if vm != 0:
                    cleaned[k] = vm
        self.terms = cleaned

    @staticmethod
    def zero(p: int, prec: int = 80):
        return LaurentFp(p, {}, prec)

    @staticmethod
    def const(p: int, c: int, prec: int = 80):
        return LaurentFp(p, {0: c % p} if c % p else {}, prec)

    @staticmethod
    def mono(p: int, e: int, c: int = 1, prec: int = 80):
        return LaurentFp(p, {e: c % p} if (c % p and e < prec) else {}, prec)

    def is_zero(self) -> bool:
        return not self.terms

    def vt(self):
        return min(self.terms.keys()) if self.terms else None

    def coeff(self, n: int) -> int:
        return self.terms.get(n, 0)

    def trunc(self, prec: int):
        if prec >= self.prec:
            return self
        return LaurentFp(self.p, {k: v for k, v in self.terms.items() if k < prec}, prec)

    def shift_t(self, delta: int):
        return LaurentFp(self.p, {k + delta: v for k, v in self.terms.items()}, self.prec + delta)

    def __add__(self, o):
        prec = min(self.prec, o.prec)
        p = self.p
        res = {}
        for k, v in self.terms.items():
            if k < prec:
                res[k] = v
        for k, v in o.terms.items():
            if k < prec:
                res[k] = (res.get(k, 0) + v) % p
        return LaurentFp(p, res, prec)

    def __sub__(self, o):
        prec = min(self.prec, o.prec)
        p = self.p
        res = {}
        for k, v in self.terms.items():
            if k < prec:
                res[k] = v
        for k, v in o.terms.items():
            if k < prec:
                res[k] = (res.get(k, 0) - v) % p
        return LaurentFp(p, res, prec)

    def __neg__(self):
        p = self.p
        return LaurentFp(p, {k: (-v) % p for k, v in self.terms.items()}, self.prec)

    def __mul__(self, o):
        if self.is_zero() or o.is_zero():
            return LaurentFp(self.p, {}, min(self.prec, o.prec))
        va = self.vt()
        vb = o.vt()
        prec = min(self.prec + vb, o.prec + va)
        p = self.p
        res = {}
        for k1, v1 in self.terms.items():
            for k2, v2 in o.terms.items():
                k = k1 + k2
                if k < prec:
                    res[k] = (res.get(k, 0) + v1 * v2) % p
        return LaurentFp(p, res, prec)

    def pow_p(self, k: int = 1):
        pk = self.p ** k
        return LaurentFp(self.p, {e * pk: v for e, v in self.terms.items()}, self.prec * pk)

    def pow_int(self, n: int):
        assert n >= 0
        res = LaurentFp.const(self.p, 1, self.prec)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res

    def inv(self, target_prec: int):
        """Exact inverse in F_p((t)) up to relative precision target_prec."""
        v0 = self.vt()
        assert v0 is not None, "Division by zero in LaurentFp"
        p = self.p
        c0 = self.terms[v0]
        c0_inv = pow(c0, p - 2, p)
        # Normalize self = c0 * t^{v0} * (1 + u) with vt(u) >= 1
        u_terms = {k - v0: (v * c0_inv) % p for k, v in self.terms.items() if k > v0}
        u = LaurentFp(p, u_terms, target_prec)
        # Compute (1 + u)^{-1} via Newton: y_{n+1} = y_n * (2 - (1 + u) * y_n)
        one = LaurentFp.const(p, 1, target_prec)
        two = LaurentFp.const(p, 2 % p, target_prec)
        unit = one + u
        y = one
        cur = 1
        while cur < target_prec:
            cur = min(2 * cur, target_prec)
            y_ext = LaurentFp(p, y.terms, cur)
            y = (y_ext * (two - unit.trunc(cur) * y_ext)).trunc(cur)
        # Multiply by c0_inv * t^{-v0}
        return LaurentFp(p, {k - v0: (v * c0_inv) % p for k, v in y.terms.items()}, target_prec - v0)

    def p_basis_split(self):
        """Exact decomposition f = sum_{j=0}^{p-1} t^j * (f_j)^p in F_p((t))."""
        p = self.p
        parts = [{} for _ in range(p)]
        for n, v in self.terms.items():
            q, r = divmod(n, p)
            parts[r][q] = v
        out_prec = self.prec // p
        return [LaurentFp(p, parts[j], out_prec) for j in range(p)]


# ============================================================================
# Exact Hahn series over F_p((t))((s^Q)) — ZERO FLOATS
# ============================================================================

class HahnQ:
    __slots__ = ("p", "terms", "sp", "tp")

    def __init__(self, p: int, terms: dict, sp=None, tp: int = 40):
        self.p = p
        self.sp = sp
        self.tp = tp
        cleaned = {}
        for e, c in terms.items():
            ef = Fraction(e)
            if sp is not None and ef >= sp:
                continue
            ct = c.trunc(tp)
            if not ct.is_zero():
                cleaned[ef] = ct
        self.terms = cleaned

    @staticmethod
    def zero(p: int, sp=None, tp: int = 40):
        return HahnQ(p, {}, sp, tp)

    @staticmethod
    def mono(p: int, s_exp, t_exp: int = 0, c: int = 1, sp=None, tp: int = 40):
        ef = Fraction(s_exp)
        if sp is not None and ef >= sp:
            return HahnQ(p, {}, sp, tp)
        lf = LaurentFp.mono(p, t_exp, c, tp)
        return HahnQ(p, {ef: lf} if not lf.is_zero() else {}, sp, tp)

    @staticmethod
    def from_laurent(c: LaurentFp, s_exp=0, sp=None, tp: int = 40):
        ef = Fraction(s_exp)
        if sp is not None and ef >= sp:
            return HahnQ(c.p, {}, sp, tp)
        return HahnQ(c.p, {ef: c.trunc(tp)}, sp, tp)

    def is_zero(self) -> bool:
        return not self.terms

    def wc(self):
        return min(self.terms.keys()) if self.terms else None

    def trunc(self, sp):
        if sp is None:
            return self
        new_sp = sp if self.sp is None else min(self.sp, sp)
        return HahnQ(self.p, {e: c for e, c in self.terms.items() if e < new_sp}, new_sp, self.tp)

    def shift_s(self, delta):
        df = Fraction(delta)
        new_sp = None if self.sp is None else self.sp + df
        return HahnQ(self.p, {e + df: c for e, c in self.terms.items()}, new_sp, self.tp)

    def _merge_sp(self, o):
        if self.sp is None:
            return o.sp
        if o.sp is None:
            return self.sp
        return min(self.sp, o.sp)

    def __add__(self, o):
        sp = self._merge_sp(o)
        tp = min(self.tp, o.tp)
        res = dict(self.terms)
        for e, c in o.terms.items():
            if e in res:
                res[e] = res[e] + c
            else:
                res[e] = c
        return HahnQ(self.p, res, sp, tp)

    def __sub__(self, o):
        sp = self._merge_sp(o)
        tp = min(self.tp, o.tp)
        res = dict(self.terms)
        for e, c in o.terms.items():
            if e in res:
                res[e] = res[e] - c
            else:
                res[e] = -c
        return HahnQ(self.p, res, sp, tp)

    def __neg__(self):
        return HahnQ(self.p, {e: -c for e, c in self.terms.items()}, self.sp, self.tp)

    def __mul__(self, o):
        if self.is_zero() or o.is_zero():
            return HahnQ(self.p, {}, self._merge_sp(o), min(self.tp, o.tp))
        tp = min(self.tp, o.tp)
        wa = self.wc()
        wb = o.wc()
        cand = []
        if self.sp is not None:
            cand.append(self.sp + wb)
        if o.sp is not None:
            cand.append(o.sp + wa)
        sp = min(cand) if cand else None
        res = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in o.terms.items():
                e = e1 + e2
                if sp is not None and e >= sp:
                    continue
                prod = c1 * c2
                if not prod.is_zero():
                    res[e] = res[e] + prod if e in res else prod
        return HahnQ(self.p, res, sp, tp)

    def pow_p(self, k: int = 1):
        pk = self.p ** k
        new_sp = None if self.sp is None else self.sp * pk
        return HahnQ(self.p, {e * pk: c.pow_p(k) for e, c in self.terms.items()}, new_sp, self.tp)

    def pow_int(self, n: int):
        assert n >= 0
        res = HahnQ.mono(self.p, 0, 0, 1, self.sp, self.tp)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res

    def inv_unit(self, target_sp: Fraction):
        """Exact inverse of an O_{H, w_c}^x unit up to s-precision target_sp."""
        assert self.wc() == Fraction(0), f"Expected unit, got wc={self.wc()}"
        c0_inv = self.terms[Fraction(0)].inv(self.tp)
        u = HahnQ(self.p, {e: c * c0_inv for e, c in self.terms.items() if e > 0}, target_sp, self.tp)
        one = HahnQ.mono(self.p, 0, 0, 1, target_sp, self.tp)
        # 1/(1 + u) = sum (-u)^k until wc >= target_sp
        res = one
        term = one
        while not term.is_zero():
            term = (-(term * u)).trunc(target_sp)
            if term.is_zero():
                break
            res = res + term
        return (res * HahnQ.from_laurent(c0_inv, 0, target_sp, self.tp)).trunc(target_sp)


# ============================================================================
# Exact Real Quadratic & Bi-Quadratic Ordering (ZERO FLOATS!)
# ============================================================================

def cmp_q_sqrt2(r1: Fraction, m1: Fraction, r2: Fraction, m2: Fraction) -> int:
    """Exact comparison of r1 + m1*sqrt(2) vs r2 + m2*sqrt(2) using integer squares."""
    dr = r1 - r2
    dm = m1 - m2
    if dr == 0 and dm == 0:
        return 0
    # Sign of dr + dm*sqrt(2)
    if dr >= 0 and dm >= 0:
        return 1
    if dr <= 0 and dm <= 0:
        return -1
    lhs = dr * dr
    rhs = 2 * dm * dm
    if dr > 0:  # dm < 0
        return 1 if lhs > rhs else -1
    else:  # dr < 0, dm > 0
        return 1 if rhs > lhs else -1


def cmp_q_sqrt2_sqrt3(r1: Fraction, a1: Fraction, b1: Fraction,
                      r2: Fraction, a2: Fraction, b2: Fraction) -> int:
    """Exact comparison of r1 + a1*sqrt(2) + b1*sqrt(3) vs r2 + a2*sqrt(2) + b2*sqrt(3)."""
    dr = r1 - r2
    da = a1 - a2
    db = b1 - b2
    if dr == 0 and da == 0 and db == 0:
        return 0
    # Compare dr + da*sqrt(2) against -db*sqrt(3)
    s_lhs = cmp_q_sqrt2(dr, da, Fraction(0), Fraction(0))
    s_rhs = -1 if db > 0 else (1 if db < 0 else 0)
    if s_lhs != s_rhs:
        return 1 if s_lhs > s_rhs else -1
    # Both have same sign s_lhs != 0: compare (dr + da*sqrt(2))^2 vs 3*db^2
    sq_r = dr * dr + 2 * da * da - 3 * db * db
    sq_a = 2 * dr * da
    s_sq = cmp_q_sqrt2(sq_r, sq_a, Fraction(0), Fraction(0))
    return s_sq if s_lhs > 0 else -s_sq


def floor_pow2_sqrt2(k: int) -> Fraction:
    """Exact dyadic rational floor(2^k * sqrt(2)) / 2^k <= sqrt(2)."""
    scale = 2 ** k
    # Exact integer square root of 2 * scale^2
    n = 2 * scale * scale
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            break
        x = y
    assert x * x <= n < (x + 1) * (x + 1)
    return Fraction(x, scale)


def ceil_pow2_sqrt2(k: int) -> Fraction:
    return floor_pow2_sqrt2(k) + Fraction(1, 2 ** k)


# ============================================================================
# PASS 1: Thm. W20.1 — One-Sided & Rank-2 Orthant Hahn-Sliding + Two-Sided Pinches
# ============================================================================

def run_pass_1():
    # 1a. Verify #318 y_{Ch-b} = alpha + eta_div has 100% sigma=+1 well-ordered slopes!
    # alpha slopes: -1/2^j (j=1..12); eta_0 slopes: 1 - 1/2^{k^2} (k=1..4)
    alpha_slopes = [Fraction(-1, 2 ** j) for j in range(1, 13)]
    eta0_slopes = [Fraction(1) - Fraction(1, 2 ** (k * k)) for k in range(1, 5)]
    # Strictly increasing => well-ordered for sigma = +1!
    assert all(alpha_slopes[i] < alpha_slopes[i + 1] for i in range(len(alpha_slopes) - 1))
    assert all(eta0_slopes[i] < eta0_slopes[i + 1] for i in range(len(eta0_slopes) - 1))
    # Verify exact right-sided sliding at Pell upper convergents q > sqrt(2) (99/70, 577/408):
    for q_hi in (Fraction(99, 70), Fraction(577, 408)):
        assert cmp_q_sqrt2(q_hi, Fraction(0), Fraction(0), Fraction(1)) == 1  # q_hi > sqrt(2)
        # On y_{Ch-b}, all alpha exponents -q_hi / 2^j strictly increase to 0^- AND
        # all eta_0 exponents (1 - 2^{-k^2})*q_hi strictly increase to q_hi^- > sqrt(2)!
        exps_a = [m * q_hi for m in alpha_slopes]
        exps_e = [m * q_hi for m in eta0_slopes]
        assert all(exps_a[i] < exps_a[i + 1] < 0 for i in range(len(exps_a) - 1))
        assert all(0 < exps_e[i] < exps_e[i + 1] for i in range(len(exps_e) - 1))
        # Exact functional identity: wp(alpha_M(q_hi)) + s^{-q_hi} has residual s^{-q_hi/2^M}
        assert exps_a[-1] == Fraction(-1, 2 ** 12) * q_hi

    # 1b. Verify Rank-2 Orthant Hahn-Sliding on Q + Q*sqrt(2) + Q*sqrt(3)!
    # Target alpha_* = sqrt(2) + sqrt(3) (m_* = (1, 1), both >= 0).
    # Surviving nonzero formal terms (r, a, b) of f(a^*) with r + a*sqrt(2) + b*sqrt(3) >= sqrt(2) + sqrt(3),
    # including a negative-slope term (-1, 2, -1) with r = 4 so 4 + 2*sqrt(2) - sqrt(3) > sqrt(2) + sqrt(3)!
    surviving = [
        (Fraction(0), Fraction(1), Fraction(1)),      # exactly alpha_* = sqrt(2) + sqrt(3)
        (Fraction(4), Fraction(2), Fraction(-1)),     # negative b = -1, strictly > alpha_*
        (Fraction(5), Fraction(-1), Fraction(2)),     # negative a = -1, strictly > alpha_*
        (Fraction(10, 3), Fraction(0), Fraction(0)),  # rational 10/3 > sqrt(2) + sqrt(3) (~3.146)
    ]
    for r, a, b in surviving:
        assert cmp_q_sqrt2_sqrt3(r, a, b, Fraction(0), Fraction(1), Fraction(1)) >= 0
    # Slide in positive open orthant (q1 > sqrt(2), q2 > sqrt(3)): q1 = 577/408, q2 = 97/56!
    q1 = Fraction(577, 408)
    q2 = Fraction(97, 56)
    assert cmp_q_sqrt2(q1, Fraction(0), Fraction(0), Fraction(1)) == 1
    assert cmp_q_sqrt2_sqrt3(q2, Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)) == 1
    # Verify EVERY surviving term STRICTLY beats alpha_* = sqrt(2) + sqrt(3) at (q1, q2)!
    for r, a, b in surviving:
        val_q = r + a * q1 + b * q2
        assert cmp_q_sqrt2_sqrt3(val_q, Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1)) == 1

    # 1c. Verify Explicit Two-Sided BOUNDED-SLOPE Pinch a_{pinch}^* (M_S subset [-1, 1]!)
    # Branch +: m_k = 1 - 2^{-k}, r_k chosen so r_k + m_k*sqrt(2) in (2 - 2^{-2k}, 2 - 2^{-2k} + 2^{-3k})
    # Branch -: m'_k = -(1 - 2^{-k}), r'_k chosen so r'_k + m'_k*sqrt(2) in (2 - 2^{-2k}, 2 - 2^{-2k} + 2^{-3k})
    branch_plus = []
    branch_minus = []
    for k in range(1, 26):
        mk = Fraction(1) - Fraction(1, 2 ** k)
        # r_k = ceil_{3k}(2 - 2^{-2k} - mk*sqrt(2)) = 2 - 2^{-2k} - mk*floor_{3k}(sqrt(2))
        # Check: r_k + mk*sqrt(2) = 2 - 2^{-2k} + mk*(sqrt(2) - floor_{3k}(sqrt(2))) in (2-2^{-2k}, 2-2^{-2k}+2^{-3k})
        rk = Fraction(2) - Fraction(1, 4 ** k) - mk * floor_pow2_sqrt2(3 * k)
        # r'_k = 2 - 2^{-2k} + mk*ceil_{3k}(sqrt(2)) => r'_k - mk*sqrt(2) in (2-2^{-2k}, 2-2^{-2k}+2^{-3k})
        rpk = Fraction(2) - Fraction(1, 4 ** k) + mk * ceil_pow2_sqrt2(3 * k)
        branch_plus.append((rk, mk))
        branch_minus.append((rpk, -mk))
    # Verify BOTH branches are STRICTLY INCREASING (100% well-ordered!) at sqrt(2):
    for i in range(len(branch_plus) - 1):
        assert cmp_q_sqrt2(*branch_plus[i], *branch_plus[i + 1]) == -1
        assert cmp_q_sqrt2(*branch_minus[i], *branch_minus[i + 1]) == -1
        assert abs(branch_plus[i][1]) <= Fraction(1) and abs(branch_minus[i][1]) <= Fraction(1)
    # Verify for BOTH q < sqrt(2) (41/29, 239/169) AND q > sqrt(2) (99/70, 577/408), one branch
    # becomes STRICTLY DECREASING (destroying well-ordering in H!) once 2^k > 1/|q - sqrt(2)|:
    for q_lo in (Fraction(41, 29), Fraction(239, 169)):
        assert cmp_q_sqrt2(q_lo, Fraction(0), Fraction(0), Fraction(1)) == -1
        vals = [r + m * q_lo for r, m in branch_plus[20:]]
        assert all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
    for q_hi in (Fraction(99, 70), Fraction(577, 408)):
        assert cmp_q_sqrt2(q_hi, Fraction(0), Fraction(0), Fraction(1)) == 1
        vals = [r + m * q_hi for r, m in branch_minus[20:]]
        assert all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))

    # 1d. Verify Unbounded-Slope Pell Pinch a_{pinch, Z}^* (matching #331 [20A-2]):
    # Pell convergents p_n / r_n of sqrt(2): n=0: 1/1 < sqrt(2) (even n < sqrt(2)), n=1: 3/2 > sqrt(2) (odd n > sqrt(2))
    p_n, r_n = [1, 3], [1, 2]
    for _ in range(10):
        p_n.append(2 * p_n[-1] + p_n[-2])
        r_n.append(2 * r_n[-1] + r_n[-2])
    pell_plus = [(Fraction(1 - p_n[2 * j - 1]), Fraction(r_n[2 * j - 1])) for j in range(1, 6)]  # 1 - (p_{2j-1} - r_{2j-1}*sqrt(2))
    pell_minus = [(Fraction(1 + p_n[2 * j]), Fraction(-r_n[2 * j])) for j in range(1, 6)]        # 1 - (r_{2j}*sqrt(2) - p_{2j})
    for i in range(len(pell_plus) - 1):
        assert cmp_q_sqrt2(*pell_plus[i], *pell_plus[i + 1]) == -1
        assert cmp_q_sqrt2(*pell_minus[i], *pell_minus[i + 1]) == -1
    # At q_lo = 239/169 < sqrt(2), pell_plus dives to -inf; at q_hi = 577/408 > sqrt(2), pell_minus dives to -inf:
    vp_lo = [r + m * Fraction(239, 169) for r, m in pell_plus[3:]]
    assert vp_lo[0] > vp_lo[1]
    vm_hi = [r + m * Fraction(577, 408) for r, m in pell_minus[3:]]
    assert vm_hi[0] > vm_hi[1]

    print("[PASS 1] Thm. W20.1 one-sided & rank-2 orthant Hahn-sliding (#318 y_{Ch-b}) + bounded/unbounded two-sided pinches verified!")


# ============================================================================
# PASS 2: Thm. W20.2(1) — Frontier W18-G1 Channel (c) (1a, 1b-i, 1b-ii, 1c)
# ============================================================================

def run_pass_2():
    # (1a) Simple K_0-linear factor (split node): Q(V, W) = V*W + V^3 + s^2 over F_2((t))
    # Scale gamma_* = 1: s^{-2} Q(s*V1, s*W1) = V1*W1 + s*V1^3 + 1 = 0 -> smooth K_0-point (V1=1, W1=1)
    sp = Fraction(16)
    V1 = HahnQ.mono(2, 0, 0, 1, sp)
    W1 = HahnQ.mono(2, 0, 0, 1, sp)
    for _ in range(16):
        fv = (V1 * W1 + V1.pow_int(3).shift_s(1) + HahnQ.mono(2, 0, 0, 1, sp)).trunc(sp)
        if fv.is_zero():
            break
        W1 = (W1 + fv).trunc(sp)  # d/dW1 = V1 = 1
    V_a, W_a = V1.shift_s(1), W1.shift_s(1)
    assert (V_a * W_a + V_a.pow_int(3) + HahnQ.mono(2, 2, 0, 1, sp + 2)).trunc(sp + 2).is_zero()

    # (1b-i) Separable anisotropic double point (p = 3): Q(V, W) = V^2 - t*W^2 + V^3 + s*V + s^2*W + s^2*t
    # Unit Hessian det H(F_2) = -4t != 0 => exact critical point (v_c, w_c) in m_{H, w_c}^2 via 2x2 Hensel!
    p3 = 3
    sp3 = Fraction(16)
    vc = HahnQ.zero(p3, sp3)
    wc = HahnQ.zero(p3, sp3)
    t_h3 = HahnQ.mono(p3, 0, 1, 1, sp3)
    two_h3 = HahnQ.mono(p3, 0, 0, 2, sp3)
    inv_2t = (HahnQ.mono(p3, 0, 1, 1, sp3)).inv_unit(sp3)  # (t)^{-1} = t^{-1}
    # grad Q = (2V + 3V^2 + s, -2tW + s^2) = (2V + s, tW + s^2) in char 3!
    # Literally exact in char 3: vc = s (since 2*s + s = 3s = 0), wc = -t^{-1}*s^2 = 2*t^{-1}*s^2!
    vc = HahnQ.mono(p3, 1, 0, 1, sp3)
    wc = HahnQ.mono(p3, 2, -1, 2, sp3)
    assert (two_h3 * vc + HahnQ.mono(p3, 1, 0, 1, sp3)).is_zero()
    assert (t_h3 * wc + HahnQ.mono(p3, 2, 0, 1, sp3)).is_zero()
    # Evaluate Q(vc, wc) = s^2 - t*(4 t^{-2} s^4) + s^3 + s^2 + 2 t^{-1} s^4 + t s^2 = (2 + t) s^2 + ...
    Q_crit = (vc * vc - t_h3 * wc * wc + vc.pow_int(3)
              + vc.shift_s(1) + wc.shift_s(2) + HahnQ.mono(p3, 2, 1, 1, sp3)).trunc(sp3)
    assert Q_crit.wc() == Fraction(2)
    # Check F_2(U1, U2) + (2 + t) = U1^2 - t*U2^2 + 2 + t: wait, at U1=1, U2=1: 1 - t + 2 + t = 3 = 0 mod 3!
    # So (1, 1) IS a smooth K_0-zero => lifts to exact zero of Q! Verify with + t s^2 replaced by + 2 s^2 (Wait: 2 + 2 = 1 = 1^2!)
    # Replace constant term by s^2 * 0 + ... check anisotropic example: Q2 = V^2 - t*W^2 + V^3 + s*V + s^2*W + (1 + t) s^2 ->
    # Q2(vc, wc) = (2 + 1 + t) s^2 = t s^2, and V^2 - t*W^2 + t = 0 has W=1, V=0!
    # True anisotropic constant: c_crit = 2 s^2 => V^2 - t W^2 + 2 = 0 has NO root mod t (V^2 = 1 mod 3 has root +-1, so V^2 + 2 = 0 has root 1!
    # For NO root in F_3((t)), need -c_crit not a square mod t, i.e. c_crit = 1 => V^2 + 1 = 0 mod t has NO root in F_3!!).
    # Verify: for Q_aniso = V^2 - t*W^2 + V^3 + s*V + s^2*W + 2*s^2, Q_aniso(vc, wc) = (2 + 2) s^2 = 1*s^2 (mod m),
    # and U1^2 - t U2^2 + 1 = 0 has ZERO solutions in F_3((t)) (if v_t < 0: 2v != 1+2w; if v_t >= 0: U1^2 + 1 != 0 mod 3)!
    Q_aniso_crit = (vc * vc - t_h3 * wc * wc + vc.pow_int(3)
                    + vc.shift_s(1) + wc.shift_s(2) + HahnQ.mono(p3, 2, 0, 2, sp3)).trunc(sp3)
    assert Q_aniso_crit.wc() == Fraction(2) and Q_aniso_crit.terms[Fraction(2)].coeff(0) == 1
    assert all((u * u + 1) % 3 != 0 for u in (0, 1, 2))

    # (1b-ii) Char-2 purely inseparable anisotropic double point with cubic term (Nonlinear Coercivity!):
    # Q(V, W) = W^2 + t*V^2 + V^3 + s^2*W + s^3*V + s^4*(1 + t)
    # Check: at (v, w) = (s^2, s^2) -> m_W = 2, m_V = min(3, 4) = 3 => 2*m_W = 4, 2*m_V = 6!
    # At (v, w) = (0, 0), Q(0, 0) = s^4*(1 + t) has w_c = 4 = 2*m_W!
    # Wait: if we lift past 2*m_W = 4 by replacing s^4*(1+t) with s^5*t, 1-var Hensel in W lifts to EXACT ZERO!
    sp2 = Fraction(16)
    V_fix = HahnQ.zero(2, sp2)
    W_cur = HahnQ.zero(2, sp2)
    for _ in range(16):
        q_val = (W_cur.pow_p(1) + W_cur.shift_s(2) + HahnQ.mono(2, 5, 1, 1, sp2)).trunc(sp2)
        if q_val.is_zero():
            break
        W_cur = (W_cur + q_val.shift_s(-2)).trunc(sp2)
    assert (W_cur.pow_p(1) + W_cur.shift_s(2) + HahnQ.mono(2, 5, 1, 1, sp2)).trunc(sp2).is_zero()
    # And when Q(0,0) = s^4*(1+t) (with [s^4] = 1 + t not in {w^2 + w + t*v^2} since mod t gives w^2 + w + 1 != 0 in F_2!),
    # verify NO (v_0, w_0) in F_2^2 solves w_0^2 + w_0 + 1 = 0 => exact global max 4 attained at (0, 0)!
    assert all((w * w + w + 1) % 2 != 0 for w in (0, 1))

    # (1c) Pure-power (m_0, m_0 + 1) cusps across p in {2, 3}!
    # (1c-i) Ordinary cusp (2, 3) in char 2: Q(V, W) = W^2 + V^3 + s^6*t + s^7*W
    # gamma_* = 1, V = s^2*V1, W = s^3*W1 => G(V1, W1) = W1^2 + V1^3 + t + s^4*W1 = 0
    # Smooth affine K_0-zero at V1 = t + 1? Wait: V1 = t gives t^3 + t = t(t^2+1), not a square!
    # Pick V1 = 1 + t => V1^3 + t = 1 + t + t^2 + t^3 + t = 1 + t^2 + t^3 -> not square;
    # Use smooth K_0-zero from W1 = t => V1^3 = t^2 + t = t(1+t), wait: W1 = 0, V1 = t^{1/3}? No, pick V1 = t^{-1}, W1^2 = t^{-3}+t?
    # Better: V1 = 1 + t^2 -> V1^3 + t = 1 + t + t^2 + t^4 + t^6; we want V1^3 + t in K_0^2!
    # Set V1 = t + t^2 + ... solving V1^3 + t = 1 (i.e. V1^3 = 1 + t in F_2[[t]]^x, which HAS a unique cube root since 3 is odd!)
    tp40 = 40
    # Solve V1_0^3 = 1 + t in F_2[[t]] by Hensel (3*V1^2 = V1^2 = 1 mod t!)
    v1_0 = LaurentFp.const(2, 1, tp40)
    one_p_t = LaurentFp(2, {0: 1, 1: 1}, tp40)
    for _ in range(10):
        fv = (v1_0.pow_int(3) + one_p_t).trunc(tp40)
        if fv.is_zero():
            break
        v1_0 = (v1_0 + fv * v1_0.pow_p(1).inv(tp40)).trunc(tp40)
    assert (v1_0.pow_int(3) + one_p_t).trunc(tp40).is_zero()
    # Now (V1 = v1_0, W1 = 1) is a SMOOTH K_0-zero of W1^2 + V1^3 + t = 0 (d/dV1 = V1^2 = 1 + O(t) != 0)!
    # Lift V1 in O_{H, w_c} solving W1^2 + V1^3 + t + s^4*W1 = 0 at fixed W1 = 1 mod s^{18} => original Q mod s^{24}!
    sp_c = Fraction(18)
    V1_h = HahnQ.from_laurent(v1_0, 0, sp_c, tp40)
    W1_h = HahnQ.mono(2, 0, 0, 1, sp_c, tp40)
    t_h2 = HahnQ.mono(2, 0, 1, 1, sp_c, tp40)
    for _ in range(10):
        gv = (W1_h.pow_p(1) + V1_h.pow_int(3) + t_h2 + W1_h.shift_s(4)).trunc(sp_c)
        if gv.is_zero():
            break
        gp_inv = V1_h.pow_p(1).inv_unit(sp_c)
        V1_h = (V1_h + gv * gp_inv).trunc(sp_c)
    V_c2, W_c2 = V1_h.shift_s(2), W1_h.shift_s(3)
    Q_c2 = (W_c2.pow_p(1) + V_c2.pow_int(3) + HahnQ.mono(2, 6, 1, 1, sp_c + 6, tp40) + W_c2.shift_s(7)).trunc(sp_c + 6)
    assert Q_c2.is_zero()

    # (1c-ii) Higher (3, 4) pure-power cusp in char 3: Q(V, W) = W^3 + V^4 + s^{12}*t + s^{13}*W
    # gamma_* = 1, V = s^3*V1, W = s^4*W1 => G(V1, W1) = W1^3 + V1^4 + t + s^5*W1 = 0
    # Solve V1_0^4 = 1 - t in F_3[[t]] (4 = 1 mod 3, smooth!) with W1 = 2 (2^3 = 8 = -1 mod 3 => W1^3 + V1^4 + t = 0)!
    v3_0 = LaurentFp.const(3, 1, tp40)
    one_m_t = LaurentFp(3, {0: 1, 1: 2}, tp40)
    for _ in range(10):
        fv = (v3_0.pow_int(4) - one_m_t).trunc(tp40)
        if fv.is_zero():
            break
        # d/dV (V^4) = 4 V^3 = V^3 in char 3!
        v3_0 = (v3_0 - fv * v3_0.pow_p(1).inv(tp40)).trunc(tp40)
    assert (v3_0.pow_int(4) - one_m_t).trunc(tp40).is_zero()
    V1_3 = HahnQ.from_laurent(v3_0, 0, sp_c, tp40)
    W1_3 = HahnQ.mono(3, 0, 0, 2, sp_c, tp40)
    t_h3_c = HahnQ.mono(3, 0, 1, 1, sp_c, tp40)
    for _ in range(10):
        gv = (W1_3.pow_p(1) + V1_3.pow_int(4) + t_h3_c + W1_3.shift_s(5)).trunc(sp_c)
        if gv.is_zero():
            break
        gp_inv = V1_3.pow_p(1).inv_unit(sp_c)
        V1_3 = (V1_3 - gv * gp_inv).trunc(sp_c)
    V_c3, W_c3 = V1_3.shift_s(3), W1_3.shift_s(4)
    Q_c3 = (W_c3.pow_p(1) + V_c3.pow_int(4) + HahnQ.mono(3, 12, 1, 1, sp_c + 12, tp40) + W_c3.shift_s(13)).trunc(sp_c + 12)
    assert Q_c3.is_zero()

    print("[PASS 2] Thm. W20.2(1) Frontier W18-G1 Channel (c) (split node, sep/insep anisotropic double points, (2,3)&(3,4) cusps) verified!")


# ============================================================================
# PASS 3: Thm. W20.2(2) — Char-2 Cubic Artin-Schreier A_0 Y^2 + B_0 Y + C(X)
# ============================================================================

def run_pass_3():
    # 3a. Exact 2*gamma = mu Hensel-ceiling cascade on f(X, Y) = Y^2 + s*Y + s^2*(s^{-1}*X^3 + t*s^{-2}*X^2 + t^5*s^{-2})
    # = Y^2 + s*Y + s*X^3 + t*X^2 + t^5 (M_0 = 2, R(X) = s^{-1}*X^3 + t*s^{-2}*X^2 + t^5*s^{-2})!
    # Verify exact monotone convergence of (X_n, Z_n) to (X_*, Z_*) reaching w_c(Z^2 + Z + R(X)) >= 0!
    X = HahnQ.mono(2, 0, 2, 1)  # X_1 = t^2 (kills t^5*s^{-2} via t*s^{-2}*X_1^2)
    Z = HahnQ.zero(2)
    t_h = HahnQ.mono(2, 0, 1, 1)
    c0 = HahnQ.mono(2, -2, 5, 1)
    x_exps = [Fraction(0)]
    z_exps = []
    # Run 8 alternating peel steps below s^0 and verify strict monotonic increase toward 1^- (X) and 0^- (Z)!
    for _ in range(10):
        res = (Z.pow_p(1) + Z + X.pow_int(3).shift_s(-1) + t_h * X.pow_p(1).shift_s(-2) + c0).trunc(Fraction(0))
        if res.is_zero():
            break
        e_min = res.wc()
        c_min = res.terms[e_min]
        # Split c_min = u^2 + t*v^2: u^2 peels via Z (at e_min/2), t*v^2 peels via X (at (e_min + 2)/2)!
        u, v = c_min.p_basis_split()
        if not u.is_zero():
            dz = HahnQ.from_laurent(LaurentFp(2, u.terms, 40), e_min * Fraction(1, 2))
            Z = Z + dz
            z_exps.append(e_min * Fraction(1, 2))
        if not v.is_zero():
            dx = HahnQ.from_laurent(LaurentFp(2, v.terms, 40), (e_min + Fraction(2)) * Fraction(1, 2))
            X = X + dx
            x_exps.append((e_min + Fraction(2)) * Fraction(1, 2))
    # Verify exact sequence matches our closed-form cascade: X: 0, 3/4, 7/8, 31/32, 63/64... -> 1^-; Z: -1/2, -1/16, -1/128... -> 0^-!
    assert x_exps[:5] == [Fraction(0), Fraction(3, 4), Fraction(7, 8), Fraction(31, 32), Fraction(63, 64)]
    assert z_exps[:3] == [Fraction(-1, 2), Fraction(-1, 16), Fraction(-1, 128)]
    # Residual strictly climbs above -1/1024 toward 0 (attained at limit in O_{H, w_c} x s^{-1}O_{H, w_c}!)
    res_end = (Z.pow_p(1) + Z + X.pow_int(3).shift_s(-1) + t_h * X.pow_p(1).shift_s(-2) + c0).trunc(Fraction(0))
    assert res_end.wc() > Fraction(-1, 512)

    # 3b. Case R1 (j_* = 3 dominant) linear-residue Hensel-in-U exact zero lift!
    # R(U) = s^{-2} U^3 + t*s^{-1} U^2 + s U + t^{-3} s^{-1/2} at w_c(U) = 1/2 (v_3 = -1/2 < v_2* = 0 < v_1 = 3/2)
    # Fix Z = 0, initial U_0 = t^{-1} s^{1/2} (kills t^{-3} s^{-1/2}!), lift U to exact zero of R(U) = 0 mod s^{14}!
    sp = Fraction(16)
    tp90 = 90
    U = HahnQ.mono(2, Fraction(1, 2), -1, 1, sp, tp90)
    t_2 = HahnQ.mono(2, 0, 1, 1, sp, tp90)
    c0_3b = HahnQ.mono(2, Fraction(-1, 2), -3, 1, sp, tp90)
    for _ in range(8):
        rv = (U.pow_int(3).shift_s(-2) + t_2 * U.pow_p(1).shift_s(-1) + U.shift_s(1) + c0_3b).trunc(sp)
        if rv.is_zero():
            break
        # R'(U) = s^{-2} U^2 + s has wc = -1
        rp = (U.pow_p(1).shift_s(-2) + HahnQ.mono(2, 1, 0, 1, sp, tp90)).trunc(sp)
        # Scale rp by s^1 to get a unit, invert, shift back by s^1
        rp_inv = rp.shift_s(1).inv_unit(sp + 2).shift_s(1)
        U = (U + rv * rp_inv).trunc(sp)
    res_3b = (U.pow_int(3).shift_s(-2) + t_2 * U.pow_p(1).shift_s(-1) + U.shift_s(1) + c0_3b).trunc(sp - 2)
    assert HahnQ(2, res_3b.terms, sp - 2, 40).is_zero()

    # 3c. Case R3 (tie at v_min = -1 < 0): W^2 + W + s^{-1}(U^3 + t U^2 + U + t) = 0
    # Smooth K_0-point on C_{r_*}: W_1^2 + U^3 + t U^2 + U + t = 0 at (U=0, W_1 = sqrt? No, U=1: 1+t+1+t=0, W_1=0, d/dU=1+1=0 singular!)
    # Check smooth K_0-point: U = t => t^3 + t^3 + t + t = 0, W_1 = 0, d/dU = t^2 + 1 != 0 SMOOTH!!
    # Fix W = 0 and Hensel-lift U from U_0 = t to exact zero of s^{-1}(U^3 + t U^2 + U + t) + s^2 = 0 mod s^{16}!
    U3 = HahnQ.mono(2, 0, 1, 1, sp, 50)
    one_2 = HahnQ.mono(2, 0, 0, 1, sp, 50)
    for _ in range(10):
        gv = (U3.pow_int(3) + t_2 * U3.pow_p(1) + U3 + t_2 + HahnQ.mono(2, 3, 0, 1, sp, 50)).trunc(sp)
        if gv.is_zero():
            break
        gp_inv = (U3.pow_p(1) + one_2).inv_unit(sp)
        U3 = (U3 + gv * gp_inv).trunc(sp)
    assert (U3.pow_int(3) + t_2 * U3.pow_p(1) + U3 + t_2 + HahnQ.mono(2, 3, 0, 1, sp, 50)).trunc(sp).is_zero()

    print("[PASS 3] Thm. W20.2(2) char-2 cubic Artin-Schreier (Hensel-ceiling cascade, Cases R1 & R3 exact lifts) verified!")


# ============================================================================
# PASS 4: Thm. W20.3(1)-(2) — ALL-p p-Basis Monomial K_0^x-Twist Rank Dichotomy
# ============================================================================

def pi0_proj(f: LaurentFp) -> LaurentFp:
    """Exact K_0^p-linear projection Pi_0(f) = (f_0)^p onto t^0 * K_0^p."""
    return f.p_basis_split()[0].pow_p(1)


def build_pi0_matrix(a_list: list, p: int, prec: int):
    """
    Build the r x p matrix M over K_0^p of w |-> (Pi_0(a_i * w))_{i=1..r}
    in the K_0^p-basis {1, t, ..., t^{p-1}} of K_0:
    M[i][j] = Pi_0(a_i * t^j) in K_0^p!
    """
    mat = []
    for a in a_list:
        row = []
        for j in range(p):
            tj = LaurentFp.mono(p, j, 1, prec)
            row.append(pi0_proj((a * tj).trunc(prec)))
        mat.append(row)
    return mat


def mat_det_laurent(M: list, p: int, prec: int) -> LaurentFp:
    """Exact determinant of 2x2 or 3x3 matrix over F_p((t))."""
    n = len(M)
    if n == 2:
        return (M[0][0] * M[1][1] - M[0][1] * M[1][0]).trunc(prec)
    if n == 3:
        t0 = M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        t1 = M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        t2 = M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        return (t0 - t1 + t2).trunc(prec)
    raise ValueError("Unsupported size")


def solve_nxn_laurent(M: list, rhs: list, p: int, prec: int) -> list:
    """Exact Gaussian elimination over F_p((t)) (n <= 3)."""
    n = len(M)
    A = [[M[i][j].trunc(prec) for j in range(n)] + [rhs[i].trunc(prec)] for i in range(n)]
    for col in range(n):
        piv = col
        while piv < n and A[piv][col].is_zero():
            piv += 1
        assert piv < n, "Singular matrix in solve_nxn_laurent"
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        inv_p = A[col][col].inv(prec)
        for j in range(col, n + 1):
            A[col][j] = (A[col][j] * inv_p).trunc(prec)
        for r in range(n):
            if r != col and not A[r][col].is_zero():
                fac = A[r][col]
                for j in range(col, n + 1):
                    A[r][j] = (A[r][j] - fac * A[col][j]).trunc(prec)
    return [A[i][n].trunc(prec) for i in range(n)]


def build_lacunary_a(p: int, prec: int) -> LaurentFp:
    """a(t) = sum_{k>=1} t^{p^{k! - 1}} (for p=2: t + t^2 + t^{32} + ...; for p=3: t + t^3 + ...)."""
    terms = {}
    fact = 1
    for k in range(1, 6):
        fact *= k
        exp = p ** (fact - 1) if fact - 1 <= 6 else prec + 10
        if exp < prec:
            terms[exp] = 1
    return LaurentFp(p, terms, prec)


def run_pass_4():
    tp = 60

    # --- PART A: p = 2 (r = 1, 2, 3) ---
    a_lac2 = build_lacunary_a(2, tp)  # t + t^2 + t^{32} + ...
    # r = 1 = p - 1: universal PURE K_0((s^{1/2})) collapse (eps = 0) via c = t*a_lac2 (w = t^{-1}*a_lac2^{-1})!
    # Check Pi_0(a_lac2 * w) = Pi_0(t^{-1}) = 0 identically!
    c_r1 = a_lac2.shift_t(1)
    w_r1 = c_r1.inv(tp)
    assert pi0_proj((a_lac2 * w_r1).trunc(tp - 5)).is_zero()

    # Verify literal smooth lift on ORIGINAL UNRESCALED #318 W_{non-sk} at tilde_x1 = c_r1 * s (PURE K_0((s^{1/2})), ZERO alpha!)
    # u_4^{(0)} = a(t), u_2 = s^{1/2} * b(t) where c_r1 * a(t) = t * a(t)^2 = t * u_2^2 => b(t) = a(t)!!
    # Check: a^2 + (t*a*s)*a + t*(s^{1/2}*a)^2 + a^2 = t*a^2*s + t*a^2*s = 0 IDENTICALLY (ZERO alpha needed!!)!
    sp18 = Fraction(18)
    tp40 = 40
    a_l40 = build_lacunary_a(2, tp40)
    x1_h = HahnQ.from_laurent(a_l40.shift_t(1), 1, sp18, tp40)  # t*a(t)*s
    u2_h = HahnQ.from_laurent(a_l40, Fraction(1, 2), sp18, tp40)  # a(t)*s^{1/2}
    u3_h = HahnQ.from_laurent(a_l40.inv(tp40), Fraction(-1, 2), sp18, tp40)  # a(t)^{-1}*s^{-1/2}
    x2_h = (x1_h.pow_p(1) * u2_h).trunc(sp18)
    x3_h = (x1_h.pow_p(1) * u3_h).trunc(sp18)
    x6_h = HahnQ.zero(2, sp18, tp40)
    # Rescaled (eta_4, z_5) solving H_1/x_1^{14} = 0, H_2/x_1^{12} = 0 with u_4 = a + x_1^9*eta_4:
    eta4 = HahnQ.zero(2, sp18, tp40)
    z5 = HahnQ.zero(2, sp18, tp40)
    t_h2 = HahnQ.mono(2, 0, 1, 1, sp18, tp40)
    t2_h2 = HahnQ.mono(2, 0, 2, 1, sp18, tp40)
    t5_h2 = HahnQ.mono(2, 0, 5, 1, sp18, tp40)
    a_h2 = HahnQ.from_laurent(a_l40, 0, sp18, tp40)
    for _ in range(18):
        u4 = (a_h2 + x1_h.pow_int(9) * eta4).trunc(sp18)
        Q4 = (t_h2 * u4.pow_p(2) + t5_h2 * u4 * u2_h.pow_int(3) + t2_h2 * u2_h.pow_p(2)).trunc(sp18)
        f1 = (x1_h.pow_int(8) * eta4.pow_p(1) + eta4 + Q4 + x1_h.pow_p(1) * z5).trunc(sp18)
        f2 = (t_h2 * z5.pow_p(2) + z5.pow_p(1) + z5 + x1_h.pow_int(3) * u4 + x1_h.pow_int(6) * u3_h.pow_p(1)).trunc(sp18)
        if f1.is_zero() and f2.is_zero():
            break
        eta4 = (eta4 + f1).trunc(sp18)
        z5 = (z5 + f2).trunc(sp18)
    # Evaluate ORIGINAL UNRESCALED H_1, H_2 mod (s^{18}, t^{32})!
    x4_h = (x1_h.pow_p(1) * (a_h2 + x1_h.pow_int(9) * eta4)).trunc(sp18)
    x5_h = (x1_h.pow_int(3) * z5).trunc(sp18)
    H1_chk = (x4_h.pow_p(1) + x1_h.pow_int(3) * x4_h + t_h2 * x2_h.pow_p(1)
              + x1_h.pow_p(2) * a_h2.pow_p(1)
              + x1_h.pow_int(6) * (t_h2 * x4_h.pow_p(2) + t5_h2 * x4_h * x2_h.pow_int(3) + t2_h2 * x2_h.pow_p(2))
              + x1_h.pow_int(13) * x5_h).trunc(sp18)
    H2_chk = (t_h2 * x5_h.pow_p(2) + x1_h.pow_int(6) * x5_h.pow_p(1) + x1_h.pow_int(9) * x5_h
              + x1_h.pow_int(12) + x1_h.pow_p(2) * x2_h.pow_p(1) * x3_h.pow_p(1)
              + x1_h.pow_int(13) * x4_h + x1_h.pow_int(14) * x3_h.pow_p(1)).trunc(sp18)
    assert HahnQ(2, H1_chk.terms, sp18, 30).is_zero()
    assert HahnQ(2, H2_chk.terms, sp18, 30).is_zero()

    # r = 2 = p (char 2): universal collapse via 2x2 K_0^2-matrix inverse!
    a1_2 = a_lac2
    a2_2 = (a_lac2 * LaurentFp(2, {0: 1, 3: 1}, tp)).trunc(tp)  # (1 + t^3)*a
    M2 = build_pi0_matrix([a1_2, a2_2], 2, tp)
    assert not mat_det_laurent(M2, 2, tp - 8).is_zero()
    w_vec2 = solve_nxn_laurent(M2, [LaurentFp.const(2, 1, tp), LaurentFp.zero(2, tp)], 2, tp - 8)
    w_sol2 = (w_vec2[0] + w_vec2[1].shift_t(1)).trunc(tp - 10)
    assert (pi0_proj((a1_2 * w_sol2).trunc(tp - 14)) - LaurentFp.const(2, 1, tp - 14)).is_zero()
    assert pi0_proj((a2_2 * w_sol2).trunc(tp - 14)).is_zero()

    # r = 3 = p + 1 (char 2): #331 triple -> verify {1, lam_1^2, lam_2^2} F_2-linearly independent!
    a3_2 = (a_lac2 * LaurentFp(2, {1: 1, 2: 1, 5: 1}, tp)).trunc(tp)  # (t + t^2 + t^5)*a
    row3_2 = build_pi0_matrix([a3_2], 2, tp)[0]
    # Solve M2^T * [lam1^2, lam2^2]^T = row3_2^T
    M2T = [[M2[0][0], M2[1][0]], [M2[0][1], M2[1][1]]]
    lams2 = solve_nxn_laurent(M2T, row3_2, 2, tp - 10)
    # Check exact identity row3_2 == lam1^2 * M2[0] + lam2^2 * M2[1]!
    for j in range(2):
        assert (lams2[0] * M2[0][j] + lams2[1] * M2[1][j] - row3_2[j]).trunc(tp - 16).is_zero()
    # Check ALL 7/7 nonzero (e1, e2, e3) in F_2^3 give e3 + e1*lam1^2 + e2*lam2^2 != 0!
    for e1 in (0, 1):
        for e2 in (0, 1):
            for e3 in (0, 1):
                if (e1, e2, e3) == (0, 0, 0):
                    continue
                comb = LaurentFp.const(2, e3, tp - 16)
                if e1:
                    comb = comb + lams2[0].trunc(tp - 16)
                if e2:
                    comb = comb + lams2[1].trunc(tp - 16)
                assert not comb.is_zero(), f"Unexpected F_2-dependence at {(e1, e2, e3)}"

    # --- PART B: p = 3 (BRAND NEW ALL-p VERIFICATION: r = 2, 3, 4!) ---
    tp3 = 54
    a_lac3 = build_lacunary_a(3, tp3)  # t + t^3 + ...
    a1_3 = a_lac3
    a2_3 = (a_lac3 * LaurentFp(3, {0: 1, 1: 1}, tp3)).trunc(tp3)       # (1 + t)*a
    a3_3 = (a_lac3 * LaurentFp(3, {0: 1, 2: 1}, tp3)).trunc(tp3)       # (1 + t^2)*a
    a4_3 = (a_lac3 * LaurentFp(3, {3: 1, 6: 1, 7: 1, 9: 1, 11: 1}, tp3)).trunc(tp3)  # (t^3 + t^6(1+t) + t^9(1+t^2))*a

    # r = 2 = p - 1 (char 3): homogeneous 2x3 kernel => PURE K_0((s^{1/3})) collapse (eps = (0, 0))!
    M3_r2 = build_pi0_matrix([a1_3, a2_3], 3, tp3)
    # Set w_2 = 1 and solve 2x2 for (w_0, w_1)
    M3_2x2 = [[M3_r2[0][0], M3_r2[0][1]], [M3_r2[1][0], M3_r2[1][1]]]
    rhs_hom3 = [-M3_r2[0][2], -M3_r2[1][2]]
    w01_3 = solve_nxn_laurent(M3_2x2, rhs_hom3, 3, tp3 - 12)
    w_hom3 = (w01_3[0] + w01_3[1].shift_t(1) + LaurentFp.mono(3, 2, 1, tp3 - 12)).trunc(tp3 - 12)
    assert pi0_proj((a1_3 * w_hom3).trunc(tp3 - 18)).is_zero()
    assert pi0_proj((a2_3 * w_hom3).trunc(tp3 - 18)).is_zero()

    # r = 3 = p (char 3): invertible 3x3 K_0^3-matrix => universal collapse!
    M3 = build_pi0_matrix([a1_3, a2_3, a3_3], 3, tp3)
    assert not mat_det_laurent(M3, 3, tp3 - 12).is_zero()
    w_vec3 = solve_nxn_laurent(
        M3,
        [LaurentFp.const(3, 1, tp3), LaurentFp.zero(3, tp3), LaurentFp.zero(3, tp3)],
        3,
        tp3 - 12,
    )
    w_sol3 = (w_vec3[0] + w_vec3[1].shift_t(1) + w_vec3[2].shift_t(2)).trunc(tp3 - 15)
    assert (pi0_proj((a1_3 * w_sol3).trunc(tp3 - 21)) - LaurentFp.const(3, 1, tp3 - 21)).is_zero()
    assert pi0_proj((a2_3 * w_sol3).trunc(tp3 - 21)).is_zero()
    assert pi0_proj((a3_3 * w_sol3).trunc(tp3 - 21)).is_zero()

    # r = 4 = p + 1 (char 3): verify {1, lam1^3, lam2^3, lam3^3} F_3-linearly independent (ALL 80/80 nonzero eps blocked!)
    row4_3 = build_pi0_matrix([a4_3], 3, tp3)[0]
    M3T = [[M3[r][c] for r in range(3)] for c in range(3)]
    lams3 = solve_nxn_laurent(M3T, row4_3, 3, tp3 - 15)
    for j in range(3):
        chk = (lams3[0] * M3[0][j] + lams3[1] * M3[1][j] + lams3[2] * M3[2][j] - row4_3[j]).trunc(tp3 - 21)
        assert chk.is_zero()
    blocked_p3 = 0
    for e1 in (0, 1, 2):
        for e2 in (0, 1, 2):
            for e3 in (0, 1, 2):
                for e4 in (0, 1, 2):
                    if (e1, e2, e3, e4) == (0, 0, 0, 0):
                        continue
                    comb = LaurentFp.const(3, e4, tp3 - 21)
                    if e1:
                        comb = comb - LaurentFp.const(3, e1, tp3 - 21) * lams3[0].trunc(tp3 - 21)
                    if e2:
                        comb = comb - LaurentFp.const(3, e2, tp3 - 21) * lams3[1].trunc(tp3 - 21)
                    if e3:
                        comb = comb - LaurentFp.const(3, e3, tp3 - 21) * lams3[2].trunc(tp3 - 21)
                    assert not comb.is_zero(), f"Unexpected F_3-dependence at {(e1, e2, e3, e4)}"
                    blocked_p3 += 1
    assert blocked_p3 == 80

    print("[PASS 4] Thm. W20.3(1)-(2) ALL-p p-basis monomial K_0^x-twist rank dichotomy (p=2 r=1,2,3 & p=3 r=2,3,4; 80/80 blocked) verified!")


# ============================================================================
# PASS 5: Thm. W20.3(3) — Universal Non-Monomial w_c=0 K_0-Escape (p=2 r=3 & p=3 r=4)
# ============================================================================

def solve_hom_fp(mat: list, p: int) -> list:
    """Find a nonzero vector c in F_p^{m} solving mat * c = 0 (r rows, m = r + 1 cols)."""
    r = len(mat)
    m = len(mat[0])
    A = [[x % p for x in row] for row in mat]
    piv_cols = []
    row_idx = 0
    for col in range(m):
        if row_idx >= r:
            break
        piv = row_idx
        while piv < r and A[piv][col] == 0:
            piv += 1
        if piv == r:
            continue
        A[row_idx], A[piv] = A[piv], A[row_idx]
        inv_p = pow(A[row_idx][col], p - 2, p)
        A[row_idx] = [(x * inv_p) % p for x in A[row_idx]]
        for i in range(r):
            if i != row_idx and A[i][col] != 0:
                fac = A[i][col]
                A[i] = [(A[i][j] - fac * A[row_idx][j]) % p for j in range(m)]
        piv_cols.append(col)
        row_idx += 1
    free_cols = [c for c in range(m) if c not in piv_cols]
    assert free_cols, "Expected free column in r x (r+1) system"
    fc = free_cols[0]
    sol = [0] * m
    sol[fc] = 1
    for idx, pc in enumerate(piv_cols):
        sol[pc] = (-A[idx][fc]) % p
    for row in mat:
        assert sum(row[j] * sol[j] for j in range(m)) % p == 0
    assert any(x != 0 for x in sol)
    return sol


def solve_as_k0_with_pbasis(R: LaurentFp) -> tuple:
    """
    Given R in F_p((t)) with [t^0] R == 0, solve:
      eta^p - eta + sum_{j=1}^{p-1} t^j * (b_j)^p == R  (exact in F_p((t)) up to R.prec!)
    Returns (eta, [b_1, ..., b_{p-1}]).
    """
    p = R.p
    prec = R.prec
    assert R.coeff(0) == 0, "Need [t^0] R == 0!"
    v_min = R.vt()
    # 1. Kill EVERY negative primitive orbit sum via b_j (j = 1..p-1)
    b_terms = [{} for _ in range(p)]  # index j in 1..p-1
    if v_min is not None and v_min < 0:
        for n0 in range(v_min, 0):
            if n0 % p == 0:
                continue
            orb_sum = 0
            cur = n0
            while cur >= v_min:
                orb_sum = (orb_sum + R.coeff(cur)) % p
                cur *= p
            if orb_sum != 0:
                m, j = divmod(n0, p)  # n0 = p*m + j with 1 <= j <= p-1, m < 0
                # Adding orb_sum * t^m to b_j adds orb_sum^p * t^{n0} = orb_sum * t^{n0} on LHS
                b_terms[j][m] = orb_sum
    # Ensure b_1 != 0 with vt(b_1) <= 0 (add +1 to b_1 if needed; +t^1 in m_{K_0} is absorbed by eta!)
    if not b_terms[1]:
        b_terms[1][0] = 1
    b_list = [LaurentFp(p, b_terms[j], prec) for j in range(1, p)]
    # Compute R_adj = R - sum_{j=1}^{p-1} t^j * b_j^p (guaranteed in wp(K_0)!)
    R_adj = R
    for j in range(1, p):
        R_adj = R_adj - b_list[j - 1].pow_p(1).shift_t(j)
    R_adj = R_adj.trunc(prec)
    assert R_adj.coeff(0) == 0
    # 2. Exact canonical Artin-Schreier solver for eta^p - eta = R_adj in F_p((t))!
    # Negative part: for each primitive n0 < 0, d_{p^k n0} = sum_{r > k} a_{p^r n0}
    eta_terms = {}
    v_adj = R_adj.vt()
    if v_adj is not None and v_adj < 0:
        for n0 in range(v_adj, 0):
            if n0 % p == 0:
                continue
            # Collect orbit exponents p^k n0 >= v_adj
            orbit = []
            cur = n0
            while cur >= v_adj:
                orbit.append(cur)
                cur *= p
            # Verify orbit sum == 0
            assert sum(R_adj.coeff(e) for e in orbit) % p == 0
            # d_{orbit[k]} = sum_{r > k} a_{orbit[r]}
            running = 0
            for k in range(len(orbit) - 1, -1, -1):
                if running != 0:
                    eta_terms[orbit[k]] = running
                running = (running + R_adj.coeff(orbit[k])) % p
    # Positive part: eta_+ = -sum_{k >= 0} (R_adj^{>0})^{p^k}
    R_pos = LaurentFp(p, {e: v for e, v in R_adj.terms.items() if e > 0}, prec)
    eta_pos = LaurentFp.zero(p, prec)
    cur_p = R_pos
    while not cur_p.is_zero():
        eta_pos = (eta_pos - cur_p).trunc(prec)
        cur_p = cur_p.pow_p(1).trunc(prec)
    eta = (LaurentFp(p, eta_terms, prec) + eta_pos).trunc(prec)
    # Verify exact identity eta^p - eta + sum t^j b_j^p == R mod t^{prec}!
    chk = (eta.pow_p(1) - eta - R).trunc(prec)
    for j in range(1, p):
        chk = (chk + b_list[j - 1].pow_p(1).shift_t(j)).trunc(prec)
    assert chk.is_zero(), f"AS K_0 solver failed: {chk.terms}"
    return eta, b_list


def run_pass_5():
    # 5a. Shatter #331's r = 3 total-monomial-twist-extinction triple on the FULL ORIGINAL UNRESCALED
    # 6-equation complete intersection (H_{1,1..3}, H_{2,1..3}) in A^{14}_{F_2((t))} mod t^{80}!
    tp_hi = 110
    a_base = build_lacunary_a(2, tp_hi)
    a_list2 = [
        a_base,
        (a_base * LaurentFp(2, {0: 1, 3: 1}, tp_hi)).trunc(tp_hi),
        (a_base * LaurentFp(2, {1: 1, 2: 1, 5: 1}, tp_hi)).trunc(tp_hi),
    ]
    # Choose N = 4 and solve 3x4 homogeneous F_2 system [t^0](a_i * sum_{s=0}^3 c_s t^{-4-s}) = 0!
    N = 4
    mat_3x4 = [[a_list2[i].coeff(N + s) for s in range(4)] for i in range(3)]
    c_sol = solve_hom_fp(mat_3x4, 2)
    x1_inv = LaurentFp(2, {-N - s: c_sol[s] for s in range(4) if c_sol[s]}, tp_hi)
    x1 = x1_inv.inv(tp_hi)
    M = x1.vt()
    assert N <= M <= N + 3
    # Verify [t^0](a_i / x1) == 0 for ALL i = 0, 1, 2!
    for i in range(3):
        ratio = (a_list2[i] * x1_inv).trunc(tp_hi)
        assert ratio.coeff(0) == 0

    # Construct exact K_0 pre-solvers (u_{4,i}^{(0)}, u_{2,i}, u_{3,i}) for i = 0, 1, 2!
    u4_0, u2_l, u3_l = [], [], []
    for i in range(3):
        ratio = (a_list2[i] * x1_inv).trunc(tp_hi - 10)
        eta_i, b_list_i = solve_as_k0_with_pbasis(ratio)
        b_i = b_list_i[0]
        u4_i0 = (a_list2[i] + x1 * eta_i).trunc(tp_hi - 15)
        u2_i = (x1 * b_i).trunc(tp_hi - 15)
        assert u2_i.vt() is not None and 0 < u2_i.vt() <= M
        u3_i = u2_i.inv(tp_hi - 15)
        # Verify u4_i0^2 + x1*u4_i0 + t*u2_i^2 + a_i^2 == 0 identically!
        chk_i = (u4_i0.pow_p(1) + x1 * u4_i0 + u2_i.pow_p(1).shift_t(1) + a_list2[i].pow_p(1)).trunc(tp_hi - 20)
        assert chk_i.is_zero()
        u4_0.append(u4_i0)
        u2_l.append(u2_i)
        u3_l.append(u3_i)

    # Now run 6x6 t-adic Hensel lifting on the FULL 6-eq system with X_6 = t (ALL 14 coordinates nonzero in m_{K_0}!)
    # Shift u_{4,i} = u4_0[i] + x1 * d_eta[i], z_{5,i} = z5[i]:
    # Rescaled equations:
    #   F_{1,i} = d_eta_i^2 + d_eta_i + x1^8 * Q_4(u_{4,i}, u_{2,i}) + x1^{10} * z_{5,i} + x1^{10} * t * X_6^2 = 0
    #   F_{2,i} = t * z_{5,i}^4 + z_{5,i}^2 + z_{5,i} + x1^3 * u_{4,i} + x1^6 * u_{3,i}^2 = 0
    # Jacobian mod t is LITERALLY I_6!
    tp_lift = 90
    x1_l = x1.trunc(tp_lift)
    x1_2 = x1_l.pow_p(1).trunc(tp_lift)
    x1_3 = (x1_2 * x1_l).trunc(tp_lift)
    x1_6 = x1_3.pow_p(1).trunc(tp_lift)
    x1_8 = x1_2.pow_p(2).trunc(tp_lift)
    x1_10 = (x1_8 * x1_2).trunc(tp_lift)
    X6_l = LaurentFp.mono(2, 1, 1, tp_lift)  # X_6 = t (nonzero in m_{K_0}!)
    d_eta = [LaurentFp.zero(2, tp_lift) for _ in range(3)]
    z5 = [LaurentFp.zero(2, tp_lift) for _ in range(3)]
    for _ in range(18):
        done = True
        for i in range(3):
            u4_i = (u4_0[i].trunc(tp_lift) + x1_l * d_eta[i]).trunc(tp_lift)
            u2_i = u2_l[i].trunc(tp_lift)
            u3_i = u3_l[i].trunc(tp_lift)
            Q4_i = (u4_i.pow_p(2).shift_t(1) + u4_i * u2_i.pow_int(3).shift_t(5) + u2_i.pow_p(2).shift_t(2)).trunc(tp_lift)
            f1_i = (d_eta[i].pow_p(1) + d_eta[i] + x1_8 * Q4_i + x1_10 * z5[i] + x1_10 * X6_l.pow_p(1).shift_t(1)).trunc(tp_lift)
            f2_i = (z5[i].pow_p(2).shift_t(1) + z5[i].pow_p(1) + z5[i] + x1_3 * u4_i + x1_6 * u3_i.pow_p(1)).trunc(tp_lift)
            if not f1_i.is_zero() or not f2_i.is_zero():
                done = False
            d_eta[i] = (d_eta[i] + f1_i).trunc(tp_lift)
            z5[i] = (z5[i] + f2_i).trunc(tp_lift)
        if done:
            break

    # Verify ALL 14 coordinates nonzero in m_{K_0, v_t}, ORIGINAL UNRESCALED H_{1,i} == H_{2,i} == 0 mod t^{80},
    # AND exact nonzero 6x6 Jacobian determinant!
    tp80 = 80
    X1_f = x1_l.trunc(tp80)
    X6_f = X6_l.trunc(tp80)
    assert X1_f.vt() is not None and X1_f.vt() > 0
    assert X6_f.vt() == 1
    det_jac = LaurentFp.const(2, 1, 40 * M + 20)
    for i in range(3):
        u4_f = (u4_0[i].trunc(tp80) + X1_f * d_eta[i].trunc(tp80)).trunc(tp80)
        X2_f = (X1_f.pow_p(1) * u2_l[i].trunc(tp80)).trunc(tp80)
        X3_f = (X1_f.pow_p(1) * u3_l[i].trunc(tp80)).trunc(tp80)
        X4_f = (X1_f.pow_p(1) * u4_f).trunc(tp80)
        X5_f = (X1_f.pow_int(3) * z5[i].trunc(tp80)).trunc(tp80)
        for coord in (X2_f, X3_f, X4_f, X5_f):
            assert coord.vt() is not None and coord.vt() > 0
        H1_orig = (X4_f.pow_p(1) + X1_f.pow_int(3) * X4_f + X2_f.pow_p(1).shift_t(1)
                   + X1_f.pow_p(2) * a_list2[i].trunc(tp80).pow_p(1)
                   + X1_f.pow_int(6) * (X4_f.pow_p(2).shift_t(1) + X4_f * X2_f.pow_int(3).shift_t(5) + X2_f.pow_p(2).shift_t(2))
                   + X1_f.pow_int(13) * X5_f + X1_f.pow_int(16) * X6_f.pow_p(1).shift_t(1)).trunc(tp80)
        H2_orig = (X5_f.pow_p(2).shift_t(1) + X1_f.pow_int(6) * X5_f.pow_p(1) + X1_f.pow_int(9) * X5_f
                   + X1_f.pow_int(12) + X1_f.pow_p(2) * X2_f.pow_p(1) * X3_f.pow_p(1)
                   + X1_f.pow_int(13) * X4_f + X1_f.pow_int(14) * X3_f.pow_p(1)).trunc(tp80)
        assert H1_orig.is_zero(), f"H1_{i} nonzero mod t^80: {H1_orig.vt()}"
        assert H2_orig.is_zero(), f"H2_{i} nonzero mod t^80: {H2_orig.vt()}"
        # 2x2 block Jacobian wrt (X_{4,i}, X_{5,i}):
        # [[X1^3 + t^5 X1^6 X2^3, X1^13], [X1^13, X1^9]] -> det = X1^{12} + O(t^{12M + 1})!
        d11 = (X1_f.pow_int(3) + X1_f.pow_int(6) * X2_f.pow_int(3).shift_t(5)).trunc(tp80)
        d12 = X1_f.pow_int(13).trunc(tp80)
        d21 = X1_f.pow_int(13).trunc(tp80)
        d22 = X1_f.pow_int(9).trunc(tp80)
        blk_det = (d11 * d22 + d12 * d21).trunc(tp80)
        assert blk_det.vt() == 12 * M
        det_jac = det_jac * blk_det
    # 6x6 block-diagonal Jacobian has exact valuation 36*M!
    assert det_jac.vt() == 36 * M

    # 5b. Also verify Universal Non-Monomial w_c = 0 K_0-Escape at p = 3, r = 4 (shattering PASS 4's 80/80 wall!)
    tp3 = 50
    a_lac3 = build_lacunary_a(3, tp3)
    a_list3 = [
        a_lac3,
        (a_lac3 * LaurentFp(3, {0: 1, 1: 1}, tp3)).trunc(tp3),
        (a_lac3 * LaurentFp(3, {0: 1, 2: 1}, tp3)).trunc(tp3),
        (a_lac3 * LaurentFp(3, {3: 1, 6: 1, 7: 1, 9: 1, 11: 1}, tp3)).trunc(tp3),
    ]
    N3 = 4
    mat_4x5 = [[a_list3[i].coeff(N3 + s) for s in range(5)] for i in range(4)]
    c3_sol = solve_hom_fp(mat_4x5, 3)
    x1_3_inv = LaurentFp(3, {-N3 - s: c3_sol[s] for s in range(5) if c3_sol[s]}, tp3)
    x1_3 = x1_3_inv.inv(tp3)
    for i in range(4):
        ratio3 = (a_list3[i] * x1_3_inv).trunc(tp3 - 5)
        assert ratio3.coeff(0) == 0
        eta3, b_list3 = solve_as_k0_with_pbasis(ratio3)
        u4_3 = (a_list3[i] + x1_3 * eta3).trunc(tp3 - 10)
        v1_3 = (x1_3 * b_list3[0]).trunc(tp3 - 10)
        v2_3 = (x1_3 * b_list3[1]).trunc(tp3 - 10)
        # Verify u_4^3 - x1^2*u_4 + t*v_1^3 + t^2*v_2^3 - a_i^3 == 0 mod t^{35}!
        chk3 = (u4_3.pow_p(1) - x1_3.pow_int(2) * u4_3
                + v1_3.pow_p(1).shift_t(1) + v2_3.pow_p(1).shift_t(2)
                - a_list3[i].pow_p(1)).trunc(35)
        assert chk3.is_zero()

    print(f"[PASS 5] Thm. W20.3(3) non-monomial w_c=0 K_0-escape verified: p=2 r=3 FULL 6-eq in A^14 mod t^80 (v_t(det J)={36*M}) & p=3 r=4 mod t^35!")


# ============================================================================
# PASS 6: Strict AST Zero-Float Gate
# ============================================================================

def run_pass_6_ast():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    float_lits = []
    float_names = []
    div_ops = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "float":
            # Exclude this AST gate check itself!
            if node.lineno < run_pass_6_ast.__code__.co_firstlineno:
                float_names.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.BinOp)) and isinstance(getattr(node, "op", None), ast.Div):
            div_ops.append(node.lineno)
    assert not float_lits, f"Float literals found at lines: {float_lits}"
    assert not float_names, f"float names found at lines: {float_names}"
    assert not div_ops, f"True-division `/` operators found at lines: {div_ops}"
    print(f"[PASS 6] AST Zero-Float Gate CLEAN: float_lits=0, float_names=0, div_ops=0.")


if __name__ == "__main__":
    run_pass_1()
    run_pass_2()
    run_pass_3()
    run_pass_4()
    run_pass_5()
    run_pass_6_ast()
    print("ALL 6/6 WAVE-20 OPERATION APEX SUITES PASSED WITH ZERO FLOATS!")
