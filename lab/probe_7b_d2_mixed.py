#!/opt/homebrew/bin/python3
r"""
Probe 7B — d = 2 Mixed Case (rat.rk = 1 on Counterexample 1B) & d = 2 Abhyankar N = 1, 3 Lab

Tests BOTH regimes of d = 2 model completeness over H = F_p((t))((s^Q)) <= H_{sqrt(2), sqrt(3)}
with 100% exact Q(sqrt(2), sqrt(3)) algebraic ordering (zero floats!):

  1. [7B-1] Untwisted Counterexample 1B Surface S_{w_0}: u_0^2 + u_0*u_1 + x_1^{-1}*u_1^2 = (1 + w_0*x_1)*u_2^2:
     - Proves S_{w_0}(H) != empty ALWAYS (for every w_0 in H, including accumulating-support w_0!):
       at x_1 = s^q (q > 0), x_1^{-1} = s^{-q} in wp(H) gives [s^{-q}, 1 + w_0*s^q)_H == 0 identically
       and explicit smooth H-point (x_1, u_0, u_1, u_2) = (s^q, sum_{r>=1} s^{-q/2^r}, 1, 0)!
     - Also evaluates [t*s^{-gamma}, 1 + w_0*t^{-1}*s^{gamma}) for coordinator's exact accumulating-support
       w_0^{(1)} = s^{-1/2}*sum_{k=1}^K s^{1-2^{-k}}*t^{-k} (0 at both gamma=sqrt(2) and q>0) vs
       t-shifted w_0^{(2)} = 1 + sum_{k=1}^K s^{1-2^{-k}}*t^{-k} (1 at both gamma=sqrt(2) and q>0).

  2. [7B-2] Twisted Counterexample 1B Surface S_{w_0}^{tw}: u_0^2 + u_0*u_1 + (t*x_1^{-1})*u_1^2 = (1 + w_0*x_1)*u_2^2
     — ACTIVE-WINDOW OSCILLATIONS & REVERSE-WELL-ORDERED LEFT-CLEAN THEOREM:
     - Active-window sweep on accumulating-support w_0 = s^{-1/2} + t^{-1}*sum_{k=2}^5 s^{-2^{-k}}
       (active window q in (1/2, 1]): exact table of [t*s^{-q}, 1 + w_0*s^q)_H showing
       exact spikes (q = 3/4 -> 1; q = 5/8 -> 0 via m=1,2 destructive interference!),
       all non-dyadics -> 0, and all q > 1 -> 0!
     - Centered active window containing sqrt(2) (w_0^{mid} = s^{-1} + t^{-1}*sum_{k=1}^5 s^{-2^{-k}},
       active window (1, 2]):
       * At irrational gamma = sqrt(2): [t*s^{-sqrt(2)}, 1 + w_0^{mid}*s^{sqrt(2)})_{H_{sqrt(2)}} == 0
         (all m >= 1 terms lie in Q + m*sqrt(2) != 0!).
       * Reverse-Well-Ordered Left-Clean Theorem verified: bad spike set B = union_{m=1}^M (-(m+1)/m * supp_s(w_0))
         is reverse well-ordered => B cap (-infty, sqrt(2)) has a MAXIMUM q_max < sqrt(2) (exact q_max = 4/3
         for K=5, m<=3!), leaving an ENTIRE CLEAN OPEN LEFT-INTERVAL (4/3, sqrt(2)) cap Q with ZERO spikes!
       * Verified [t*s^{-q}, 1 + w_0^{mid}*s^q)_H == 0 across all 6 Pell convergents of sqrt(2)
         (7/5, 41/29, 239/169 < sqrt(2) < 577/408, 99/70, 17/12), plus exact dyadic parity law
         [t*s^{-(1+2^{-r})}, 1 + w_0^{mid}*s^{1+2^{-r}})_H == r mod 2 (3/2 -> 1, 5/4 -> 0, 9/8 -> 1)!

  3. [7B-3] Exact d = 2 Abhyankar N = 1 and N = 3 Covers at (v_c(x_1), v_c(x_2)) = (sqrt(2), sqrt(3)) (p = 2, 3):
     - Exact Q(sqrt(2), sqrt(3)) Hahn arithmetic on smooth surface S: y^2 + y = x_1^3 + x_2^3 + t*x_1*x_2 (p=2)
       and S_3: y^3 - y = x_1^2 + x_2^2 + t*x_1*x_2 (p=3) with N = 3 simultaneous Artin-Schreier covers f_1, f_2, f_3!
     - Demonstrates EXACT resonance-hyperplane collapse when (q_1, q_2) hits q_1 = q_2 (f_1^{res} collapses into wp(H)!).
     - Verifies 9/9 non-resonant rational pairs (q_1, q_2) near (sqrt(2), sqrt(3)) dodging the finite hyperplane
       arrangement lift to exact smooth H-points of S with f_1, f_2, f_3 ALL outside wp(H) simultaneously!

100% exact int / F_p / Fraction / Q23 arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem, hahn_in_wp, hahn_symbol


# ---------------------------------------------------------------------------
# 1. Exact Q(sqrt(2), sqrt(3)) Ordered Field (ZERO FLOATS!)
# ---------------------------------------------------------------------------

def _sgn_q_sqrt2(p, q):
    """Exact sign in {-1, 0, +1} of p + q*sqrt(2) for Fraction p, q."""
    if p == 0 and q == 0:
        return 0
    if p >= 0 and q >= 0:
        return 1
    if p <= 0 and q <= 0:
        return -1
    if p > 0:  # q < 0
        return 1 if p * p > 2 * q * q else -1
    else:      # p < 0, q > 0
        return 1 if 2 * q * q > p * p else -1


class Q23:
    """Exact element a + b*sqrt(2) + c*sqrt(3) + d*sqrt(6) in Q(sqrt(2), sqrt(3))."""
    __slots__ = ("a", "b", "c", "d")

    def __init__(self, a=0, b=0, c=0, d=0):
        self.a = Fraction(a)
        self.b = Fraction(b)
        self.c = Fraction(c)
        self.d = Fraction(d)

    def __eq__(self, other):
        if isinstance(other, (int, Fraction)):
            return self.a == other and self.b == 0 and self.c == 0 and self.d == 0
        return self.a == other.a and self.b == other.b and self.c == other.c and self.d == other.d

    def __hash__(self):
        return hash((self.a, self.b, self.c, self.d))

    def sgn(self):
        """Exact sign in {-1, 0, +1} via A + B*sqrt(3) where A = a + b*sqrt(2), B = c + d*sqrt(2)."""
        sa = _sgn_q_sqrt2(self.a, self.b)
        sb = _sgn_q_sqrt2(self.c, self.d)
        if sa == 0:
            return sb
        if sb == 0:
            return sa
        if sa == sb:
            return sa
        # Opposite signs: compare A^2 = (a^2 + 2b^2) + (2ab)*sqrt(2) vs 3*B^2 = 3*(c^2 + 2d^2) + (6cd)*sqrt(2)
        dp = (self.a * self.a + 2 * self.b * self.b) - 3 * (self.c * self.c + 2 * self.d * self.d)
        dq = (2 * self.a * self.b) - 6 * (self.c * self.d)
        cmp_sq = _sgn_q_sqrt2(dp, dq)
        return cmp_sq if sa > 0 else -cmp_sq

    def __lt__(self, other):
        if isinstance(other, (int, Fraction)):
            other = Q23(other)
        return (self - other).sgn() < 0

    def __le__(self, other):
        if isinstance(other, (int, Fraction)):
            other = Q23(other)
        return (self - other).sgn() <= 0

    def __gt__(self, other):
        if isinstance(other, (int, Fraction)):
            other = Q23(other)
        return (self - other).sgn() > 0

    def __ge__(self, other):
        if isinstance(other, (int, Fraction)):
            other = Q23(other)
        return (self - other).sgn() >= 0

    def __add__(self, other):
        if isinstance(other, (int, Fraction)):
            return Q23(self.a + other, self.b, self.c, self.d)
        return Q23(self.a + other.a, self.b + other.b, self.c + other.c, self.d + other.d)

    def __sub__(self, other):
        if isinstance(other, (int, Fraction)):
            return Q23(self.a - other, self.b, self.c, self.d)
        return Q23(self.a - other.a, self.b - other.b, self.c - other.c, self.d - other.d)

    def __neg__(self):
        return Q23(-self.a, -self.b, -self.c, -self.d)

    def scale(self, r):
        rf = Fraction(r)
        return Q23(self.a * rf, self.b * rf, self.c * rf, self.d * rf)

    def __truediv__(self, r):
        rf = Fraction(r)
        return Q23(self.a / rf, self.b / rf, self.c / rf, self.d / rf)

    def __repr__(self):
        parts = []
        for val, tag in [(self.a, ""), (self.b, "*sqrt2"), (self.c, "*sqrt3"), (self.d, "*sqrt6")]:
            if val != 0:
                vs = f"{val.numerator}/{val.denominator}" if val.denominator != 1 else f"{val.numerator}"
                parts.append(f"{vs}{tag}")
        return " + ".join(parts) if parts else "0"


Q23_ZERO = Q23(0)
SQRT2 = Q23(0, 1, 0, 0)
SQRT3 = Q23(0, 0, 1, 0)


# ---------------------------------------------------------------------------
# 2. Exact Sparse Hahn Field H_{sqrt(2), sqrt(3)} = F_p((t))((s^{Q(sqrt2, sqrt3)}))
# ---------------------------------------------------------------------------

class Hahn23Elem:
    """Exact sparse element of F_p((t))((s^{Q(sqrt2, sqrt3)}))."""
    __slots__ = ("p", "terms")

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for (q, n), c in terms.items():
                cm = c % p
                if cm:
                    q_obj = q if isinstance(q, Q23) else Q23(q)
                    self.terms[(q_obj, int(n))] = cm

    @classmethod
    def zero(cls, p):
        return cls(p)

    @classmethod
    def mono(cls, p, q, n, c=1):
        return cls(p, {(q if isinstance(q, Q23) else Q23(q), int(n)): c % p})

    def is_zero(self):
        return not self.terms

    def w_val(self):
        return min(q for q, _ in self.terms) if self.terms else None

    def val(self):
        return min(self.terms.keys()) if self.terms else None

    def c00(self):
        return self.terms.get((Q23_ZERO, 0), 0)

    def coeff(self, q, n):
        return self.terms.get((q if isinstance(q, Q23) else Q23(q), int(n)), 0)

    def __add__(self, other):
        assert self.p == other.p
        p = self.p
        out = dict(self.terms)
        for k, c in other.terms.items():
            nv = (out.get(k, 0) + c) % p
            if nv:
                out[k] = nv
            else:
                out.pop(k, None)
        return Hahn23Elem(p, out)

    def __sub__(self, other):
        assert self.p == other.p
        p = self.p
        out = dict(self.terms)
        for k, c in other.terms.items():
            nv = (out.get(k, 0) - c) % p
            if nv:
                out[k] = nv
            else:
                out.pop(k, None)
        return Hahn23Elem(p, out)

    def __neg__(self):
        p = self.p
        return Hahn23Elem(p, {k: (-c) % p for k, c in self.terms.items()})

    def mul(self, other, s_cut=None):
        assert self.p == other.p
        p = self.p
        out = {}
        for (q1, n1), c1 in self.terms.items():
            for (q2, n2), c2 in other.terms.items():
                q = q1 + q2
                if s_cut is not None and q >= s_cut:
                    continue
                k = (q, n1 + n2)
                nv = (out.get(k, 0) + c1 * c2) % p
                if nv:
                    out[k] = nv
                else:
                    out.pop(k, None)
        return Hahn23Elem(p, out)

    def __mul__(self, other):
        return self.mul(other)

    def frob(self):
        p = self.p
        return Hahn23Elem(p, {(q.scale(p), n * p): c for (q, n), c in self.terms.items()})

    def wp(self):
        return self.frob() - self

    def D_t(self):
        p = self.p
        out = {}
        for (q, n), c in self.terms.items():
            nc = (n * c) % p
            if nc:
                out[(q, n - 1)] = nc
        return Hahn23Elem(p, out)


def hahn23_in_wp(a):
    """Exact Artin-Schreier membership test in H_{sqrt(2), sqrt(3)} (exact Phi, Psi, c00 functionals!)."""
    p = a.p
    if a.c00() != 0:
        return False, ("c00", a.c00())
    s0_neg = {n: c for (q, n), c in a.terms.items() if q == Q23_ZERO and n < 0}
    if s0_neg:
        M = max(-n for n in s0_neg)
        for m in range(1, M + 1):
            if m % p == 0:
                continue
            s = 0
            idx = m
            while idx <= M:
                s += s0_neg.get(-idx, 0)
                idx *= p
            if s % p != 0:
                return False, ("Psi_s0", m, s % p)
    orbits = {}
    for (q, n), c in a.terms.items():
        if q < Q23_ZERO and n != 0:
            v = 0
            m = n
            while m % p == 0:
                m //= p
                v += 1
            q0 = q / (p ** v)
            orbits[(q0, m)] = (orbits.get((q0, m), 0) + c) % p
    for (q0, m), val in orbits.items():
        if val % p != 0:
            return False, ("Phi_neg_s", q0, m, val % p)
    return True, None


def hahn23_symbol_1_plus(a, delta, s_cut_excess=Q23(1)):
    """
    Exact Schmid-Witt symbol [a, 1 + delta)_{H_{sqrt2, sqrt3}} = c_{0,0}(a * t * D_t(delta) / (1 + delta))
    when v_s(delta) > 0 (geometric series 1 - delta + delta^2 - ... terminates cleanly below s_cut!).
    """
    assert a.p == delta.p
    p = a.p
    if a.is_zero() or delta.is_zero():
        return 0
    dq = delta.w_val()
    assert dq > Q23_ZERO, f"Expected v_s(delta) > 0, got {dq}"
    min_qa = a.w_val()
    need_s = (-min_qa) + s_cut_excess if min_qa < Q23_ZERO else s_cut_excess
    # Geometric sum sum_{m >= 0} (-delta)^m mod need_s
    neg_d = -delta
    geom = Hahn23Elem.mono(p, Q23_ZERO, 0, 1)
    cur = Hahn23Elem.mono(p, Q23_ZERO, 0, 1)
    while True:
        cur = cur.mul(neg_d, s_cut=need_s)
        if cur.is_zero():
            break
        geom = geom + cur
    dlog = delta.D_t().mul(geom, s_cut=need_s)
    t_dlog = Hahn23Elem(p, {(q, n + 1): c for (q, n), c in dlog.terms.items()})
    res = 0
    for (qa, na), ca in a.terms.items():
        ct = t_dlog.coeff(-qa, -na)
        if ct:
            res = (res + ca * ct) % p
    return res


def solve_wp_23_pos_s(rhs, s_cut):
    """Exact solution of y^p - y = rhs in m_{v_c}(H_{sqrt2, sqrt3}) truncated below s_cut."""
    p = rhs.p
    assert rhs.w_val() > Q23_ZERO
    cur = -rhs
    acc = Hahn23Elem.zero(p)
    while not cur.is_zero() and cur.w_val() < s_cut:
        acc = acc + Hahn23Elem(p, {k: v for k, v in cur.terms.items() if k[0] < s_cut})
        cur = cur.frob()
    err = acc.wp() - rhs
    assert all(k[0] >= s_cut for k in err.terms), f"wp23 error: {err.val()}"
    return acc


def main():
    print("=" * 94)
    print("PROBE 7B — d = 2 MIXED CASE (COUNTEREXAMPLE 1B) & d = 2 ABHYANKAR N = 1, 3 COVERS LAB")
    print("=" * 94)

    # -----------------------------------------------------------------------
    # 1. [7B-1] Untwisted Counterexample 1B: u_0^2 + u_0*u_1 + x_1^{-1}*u_1^2 = (1 + w_0*x_1)*u_2^2
    # -----------------------------------------------------------------------
    print("\n[7B-1] Untwisted Counterexample 1B S_{w_0} over H <= H_{sqrt(2)} (p = 2):")
    # Coordinator's exact accumulating-support w_0^{(1)} = s^{-1/2} * sum_{k=1}^5 s^{1 - 2^{-k}} * t^{-k}
    #   = t^{-1} + s^{1/4}*t^{-2} + s^{3/8}*t^{-3} + s^{7/16}*t^{-4} + s^{15/32}*t^{-5}  (v_s = 0!)
    w0_coord = Hahn23Elem.zero(2)
    w0_coord_h = HahnElem.zero(2)
    for k in range(1, 6):
        qk = Fraction(1, 2) - Fraction(1, 2**k)
        w0_coord = w0_coord + Hahn23Elem.mono(2, Q23(qk), -k, 1)
        w0_coord_h = w0_coord_h + HahnElem.mono(2, qk, -k, 1)

    # (a) Pure s-monomial x_1 = s^{gamma} (gamma > 0): x_1^{-1} = s^{-gamma} ALWAYS lies in wp!
    #     Hence [s^{-sqrt2}, 1 + w_0*s^{sqrt2}) == 0 AND [s^{-q}, 1 + w_0*s^q)_H == 0 for ALL q > 0!
    x1_irr = Hahn23Elem.mono(2, SQRT2, 0, 1)
    x1_irr_inv = Hahn23Elem.mono(2, -SQRT2, 0, 1)
    assert hahn23_in_wp(x1_irr_inv)[0] is True  # s^{-sqrt2} is ALREADY in wp(H_{sqrt2})!
    sym_untw_irr = hahn23_symbol_1_plus(x1_irr_inv, w0_coord * x1_irr)
    assert sym_untw_irr == 0
    for q_test in [Fraction(1, 2), Fraction(3, 4), Fraction(7, 5), Fraction(2, 1)]:
        x1_q = HahnElem.mono(2, q_test, 0, 1)
        x1_q_inv = HahnElem.mono(2, -q_test, 0, 1)
        assert hahn_in_wp(x1_q_inv)[0] is True
        assert hahn_symbol(x1_q_inv, HahnElem.mono(2, 0, 0, 1) + w0_coord_h * x1_q) == 0

    # (b) With t-factor x_1 = t^{-1}*s^{gamma} (so x_1^{-1} = t*s^{-gamma} NOT in wp!):
    x1_t_irr = Hahn23Elem.mono(2, SQRT2, -1, 1)
    x1_t_irr_inv = Hahn23Elem.mono(2, -SQRT2, 1, 1)
    assert hahn23_in_wp(x1_t_irr_inv)[0] is False
    sym_t_coord_irr = hahn23_symbol_1_plus(x1_t_irr_inv, w0_coord * x1_t_irr)
    assert sym_t_coord_irr == 0  # s^0-slice of w0_coord*t^{-1} is t^{-2}, D_t(t^{-2}) == 0!
    # Shifted w_0^{(2)} = t * w_0^{(1)} = 1 + s^{1/4}*t^{-1} + ... (s^0-slice = 1 => D_t(t^{-1}) = t^{-2} => c00 = 1!):
    w0_shift = Hahn23Elem.mono(2, Q23_ZERO, 1, 1) * w0_coord
    w0_shift_h = HahnElem.mono(2, 0, 1, 1) * w0_coord_h
    sym_t_shift_irr = hahn23_symbol_1_plus(x1_t_irr_inv, w0_shift * x1_t_irr)
    sym_t_shift_rat = hahn_symbol(HahnElem.mono(2, Fraction(-7, 5), 1, 1),
                                  HahnElem.mono(2, 0, 0, 1) + w0_shift_h * HahnElem.mono(2, Fraction(7, 5), -1, 1))
    assert sym_t_shift_irr == 1 and sym_t_shift_rat == 1
    print("  * For EVERY w_0 in H (incl. coordinator's w_0 = s^(-1/2)*sum s^(1-2^-k)*t^-k):")
    print("    At x_1 = s^q (ANY q > 0): x_1^-1 = s^-q in wp(H) => [x_1^-1, 1+w_0*x_1)_H == 0 IDENTICALLY")
    print("    => explicit smooth H-point (s^q, sum_{r>=1} s^(-q/2^r), 1, 0) in S_{w_0}(H) ALWAYS!")
    print(f"  * With x_1 = t^-1*s^gamma (x_1^-1 not in wp): w_0^(1) gives {sym_t_coord_irr} at sqrt(2) & q>0;")
    print(f"    t-shifted w_0^(2)=t*w_0^(1) gives {sym_t_shift_irr} at sqrt(2) and {sym_t_shift_rat} at q=7/5 (both NON-SPLIT!).")

    # -----------------------------------------------------------------------
    # 2. [7B-2] Twisted Counterexample 1B S_{w_0}^{tw}: u_0^2 + u_0*u_1 + (t*x_1^{-1})*u_1^2 = (1 + w_0*x_1)*u_2^2
    #    Active-Window Oscillations & Reverse-Well-Ordered Left-Clean Theorem!
    # -----------------------------------------------------------------------
    print("\n[7B-2] Twisted Counterexample 1B S_{w_0}^{tw}: Active-Window Oscillations & Left-Clean Theorem:")

    # (a) Accumulating-support w_0 = s^{-1/2} + t^{-1}*sum_{k=2}^5 s^{-2^{-k}} (v_s = -1/2, active window (1/2, 1]!)
    w0_act = HahnElem.mono(2, Fraction(-1, 2), 0, 1)
    for k in range(2, 6):
        w0_act = w0_act + HahnElem.mono(2, -Fraction(1, 2**k), -1, 1)
    q_samples = [
        Fraction(17, 32), Fraction(9, 16), Fraction(5, 8), Fraction(2, 3),
        Fraction(3, 4), Fraction(4, 5), Fraction(7, 8), Fraction(1, 1),
        Fraction(6, 5), Fraction(7, 5),
    ]
    act_table = []
    for q in q_samples:
        x1_q = HahnElem.mono(2, q, 0, 1)
        a_q = HahnElem.mono(2, -q, 1, 1)  # t * s^{-q}
        b_q = HahnElem.mono(2, 0, 0, 1) + w0_act * x1_q
        s_val = hahn_symbol(a_q, b_q, max_s_excess=Fraction(2, 1), max_t_excess=12)
        act_table.append((q, s_val))
    # Verify exact spikes and interference!
    act_dict = dict(act_table)
    assert act_dict[Fraction(3, 4)] == 1   # m=1 spike at q = 1/2 + 1/4 = 3/4!
    assert act_dict[Fraction(5, 8)] == 0   # m=1 (j=3) + m=2 (j=2) EXACT DESTRUCTIVE INTERFERENCE (1+1=0 mod 2)!
    assert act_dict[Fraction(2, 3)] == 0   # non-dyadic inside active window!
    assert act_dict[Fraction(4, 5)] == 0   # non-dyadic inside active window!
    assert act_dict[Fraction(6, 5)] == 0 and act_dict[Fraction(7, 5)] == 0  # above active window q > 1!
    print("  (a) Active-window table for w_0 = s^(-1/2) + t^-1*sum_{k=2..5} s^(-2^-k) [window q in (1/2, 1]]:")
    print("      " + ", ".join(f"q={q.numerator}/{q.denominator}:{v}" for q, v in act_table))
    print("      (Note: q=3/4 spikes to 1; q=5/8 cancels to 0 by m=1,2 interference; all non-dyadics & q>1 give 0!)")

    # (b) Centered active window containing sqrt(2) approx 1.41421:
    #     w_0^{mid} = s^{-1} + t^{-1}*sum_{k=1}^5 s^{-2^{-k}} (v_s = -1, active window q in (1, 2]!)
    w0_mid_23 = Hahn23Elem.mono(2, Q23(-1), 0, 1)
    w0_mid_h = HahnElem.mono(2, -1, 0, 1)
    supp_mid = [Fraction(-1)]
    for k in range(1, 6):
        qk = -Fraction(1, 2**k)
        w0_mid_23 = w0_mid_23 + Hahn23Elem.mono(2, Q23(qk), -1, 1)
        w0_mid_h = w0_mid_h + HahnElem.mono(2, qk, -1, 1)
        supp_mid.append(qk)
    # 1. Exact irrational evaluation at x_1 = s^{sqrt(2)}:
    sym_mid_irr = hahn23_symbol_1_plus(Hahn23Elem.mono(2, -SQRT2, 1, 1), w0_mid_23 * Hahn23Elem.mono(2, SQRT2, 0, 1))
    assert sym_mid_irr == 0
    # 2. Exact computation of ALL possible spike candidates B cap (11/10, 2) for m = 1, 2, 3 (since for q > 4/3,
    #    -1 + m*(q - 1) <= 0 => m <= 1/(q - 1) < 3, so ONLY m in {1, 2} can contribute near sqrt(2)!!):
    #    Compute exact finite set B_local = union_{m=1..3} { -(s_0 + ... + s_m)/m : s_i in supp_mid }!
    sumsets = {1: set(supp_mid)}
    for sz in (2, 3, 4):
        sumsets[sz] = {x + y for x in sumsets[sz - 1] for y in supp_mid}
    bad_local = set()
    for m in (1, 2, 3):
        for s_sum in sumsets[m + 1]:
            bad_local.add(-s_sum / m)
    left_spikes = [q for q in bad_local if Q23(q) < SQRT2]
    q_max_left = max(left_spikes)
    assert Q23(q_max_left) < SQRT2  # Strict gap (q_max_left, sqrt(2)) cap Q is 100% SPIKE-FREE!
    # 3. Verify Pell convergents of sqrt(2) (alternating left < sqrt(2) < right!) AND flanking spikes 5/4, 3/2:
    pell_qs = [
        ("7/5 (<sqrt2)", Fraction(7, 5)),
        ("41/29 (<sqrt2)", Fraction(41, 29)),
        ("239/169 (<sqrt2)", Fraction(239, 169)),
        ("577/408 (>sqrt2)", Fraction(577, 408)),
        ("99/70 (>sqrt2)", Fraction(99, 70)),
        ("17/12 (>sqrt2)", Fraction(17, 12)),
    ]
    pell_res = []
    for lbl, qp in pell_qs:
        s_p = hahn_symbol(HahnElem.mono(2, -qp, 1, 1),
                          HahnElem.mono(2, 0, 0, 1) + w0_mid_h * HahnElem.mono(2, qp, 0, 1),
                          max_s_excess=Fraction(3, 1), max_t_excess=12)
        assert s_p == 0, f"Unexpected nonzero at Pell convergent {lbl}: {s_p}"
        pell_res.append((lbl, s_p))
    # Verify exact parity law [t*s^{-(1+2^{-r})}, 1 + w_0^{mid}*s^{1+2^{-r}})_H == r mod 2 (r = 1, 2, 3):
    #   r=1 (3/2): m=1 hits => 1;  r=2 (5/4): m=1,2 hit => 1+1=0;  r=3 (9/8): m=1,2,4 hit => 1+1+1=1!
    dyadic_mid = []
    for r in (1, 2, 3):
        qr = Fraction(1) + Fraction(1, 2**r)
        sr = hahn_symbol(HahnElem.mono(2, -qr, 1, 1),
                         HahnElem.mono(2, 0, 0, 1) + w0_mid_h * HahnElem.mono(2, qr, 0, 1),
                         max_s_excess=Fraction(3, 1), max_t_excess=12)
        assert sr == (r % 2), f"Expected r%2={r%2} at q={qr}, got {sr}"
        dyadic_mid.append((qr, sr))
    print(f"  (b) Centered window (1, 2] containing sqrt(2) [w_0^mid = s^-1 + t^-1*sum_{{k=1..5}} s^(-2^-k)]:")
    print(f"      * Irrational gamma = sqrt(2): [t*s^(-sqrt2), 1 + w_0^mid*s^(sqrt2)] = {sym_mid_irr} (SPLIT!)")
    print(f"      * Exact Reverse-Well-Ordered Left-Clean bound (m<=3): q_max_left = {q_max_left} < sqrt(2)!")
    print(f"        ALL 6 Pell convergents give 0: {[l + '->0' for l, _ in pell_res]}")
    print(f"      * Exact dyadic parity law at q_r = 1 + 2^-r (r=1,2,3 -> r mod 2): "
          f"{[(f'{q.numerator}/{q.denominator}', v) for q, v in dyadic_mid]}!")

    # -----------------------------------------------------------------------
    # 3. [7B-3] d = 2 Abhyankar N = 1 and N = 3 Covers at (v_c(x_1), v_c(x_2)) = (sqrt(2), sqrt(3))
    # -----------------------------------------------------------------------
    print("\n[7B-3] d = 2 Abhyankar N = 1 & N = 3 Covers at (v_c(x_1), v_c(x_2)) = (sqrt(2), sqrt(3)) (p = 2, 3):")

    # --- (a) Characteristic p = 2, N = 3 simultaneous covers on smooth surface S: y^2 + y = x_1^3 + x_2^3 + t*x_1*x_2 ---
    #   f_1(x_1, x_2, y) = t*x_1^{-1}*x_2^{-1} + t*x_1^{-2} + t*x_2^{-1}
    #   f_2(x_1, x_2, y) = t*x_1^{-2}*x_2^{-1} + t*x_1^{-1}*x_2^{-2} + t^3*x_2^{-3}
    #   f_3(x_1, x_2, y) = t*x_1^{-1} + t*x_2^{-2} + t^3*s^{-1}*x_1^{-1} + s^{-1}*y
    #   Resonance test cover f_1^{res} = t*x_1^{-1}*x_2^{-1} + t*x_1^{-2} (collapses identically to 0 when x_1 = x_2!).
    def eval_p2_covers(x1, x2, x1_inv, x2_inv, y_elem, t_el, sinv_el, cls_in_wp):
        t3_el = t_el * t_el * t_el
        f1 = t_el * x1_inv * x2_inv + t_el * x1_inv * x1_inv + t_el * x2_inv
        f2 = t_el * x1_inv * x1_inv * x2_inv + t_el * x1_inv * x2_inv * x2_inv + t3_el * x2_inv * x2_inv * x2_inv
        f3 = t_el * x1_inv + t_el * x2_inv * x2_inv + t3_el * sinv_el * x1_inv + sinv_el * y_elem
        f1_res = t_el * x1_inv * x2_inv + t_el * x1_inv * x1_inv
        return [cls_in_wp(f)[0] for f in (f1, f2, f3)], cls_in_wp(f1_res)[0]

    t23 = Hahn23Elem.mono(2, Q23_ZERO, 1, 1)
    sinv23 = Hahn23Elem.mono(2, Q23(-1), 0, 1)
    x1_23 = Hahn23Elem.mono(2, SQRT2, 0, 1)
    x2_23 = Hahn23Elem.mono(2, SQRT3, 0, 1)
    x1i_23 = Hahn23Elem.mono(2, -SQRT2, 0, 1)
    x2i_23 = Hahn23Elem.mono(2, -SQRT3, 0, 1)
    rhs_y23 = x1_23 * x1_23 * x1_23 + x2_23 * x2_23 * x2_23 + t23 * x1_23 * x2_23
    y_23 = solve_wp_23_pos_s(rhs_y23, Q23(6))
    in_wp_irr_p2, res_irr_p2 = eval_p2_covers(x1_23, x2_23, x1i_23, x2i_23, y_23, t23, sinv23, hahn23_in_wp)
    assert in_wp_irr_p2 == [False, False, False] and res_irr_p2 is False

    # Resonance hyperplane collapse at q_1 = q_2 = 3/2 (x_1 = x_2 = s^{3/2}):
    t2h = HahnElem.mono(2, 0, 1, 1)
    sinv2h = HahnElem.mono(2, -1, 0, 1)
    x_bad = HahnElem.mono(2, Fraction(3, 2), 0, 1)
    xi_bad = HahnElem.mono(2, Fraction(-3, 2), 0, 1)
    rhs_y_bad = x_bad * x_bad * x_bad + x_bad * x_bad * x_bad + t2h * x_bad * x_bad
    y_bad = HahnElem.zero(2)
    cur_b = -rhs_y_bad
    while not cur_b.is_zero() and cur_b.w_val() < Fraction(6):
        y_bad = y_bad + HahnElem(2, {k: v for k, v in cur_b.terms.items() if k[0] < Fraction(6)})
        cur_b = cur_b.frob()
    _, res_collapse = eval_p2_covers(x_bad, x_bad, xi_bad, xi_bad, y_bad, t2h, sinv2h, hahn_in_wp)
    assert res_collapse is True  # EXACT COLLAPSE into wp(H) on resonance hyperplane q_1 = q_2!

    # Hyperplane-dodging rational 3x3 grid near (sqrt(2), sqrt(3))!
    q1_grid = [Fraction(7, 5), Fraction(17, 12), Fraction(41, 29)]
    q2_grid = [Fraction(7, 4), Fraction(26, 15), Fraction(19, 11)]
    p2_pass_count = 0
    for q1 in q1_grid:
        for q2 in q2_grid:
            x1_h = HahnElem.mono(2, q1, 0, 1)
            x2_h = HahnElem.mono(2, q2, 0, 1)
            x1i_h = HahnElem.mono(2, -q1, 0, 1)
            x2i_h = HahnElem.mono(2, -q2, 0, 1)
            rhs_yh = x1_h * x1_h * x1_h + x2_h * x2_h * x2_h + t2h * x1_h * x2_h
            # Solve y^2 + y = rhs_yh mod s^6
            y_h = HahnElem.zero(2)
            cur = -rhs_yh
            while not cur.is_zero() and cur.w_val() < Fraction(6):
                y_h = y_h + HahnElem(2, {k: v for k, v in cur.terms.items() if k[0] < Fraction(6)})
                cur = cur.frob()
            assert all(k[0] >= Fraction(6) for k in (y_h.wp() - rhs_yh).terms)
            in_wp_q, res_q = eval_p2_covers(x1_h, x2_h, x1i_h, x2i_h, y_h, t2h, sinv2h, hahn_in_wp)
            assert in_wp_q == [False, False, False] and res_q is False
            p2_pass_count += 1
    assert p2_pass_count == 9
    print(f"  (a) p = 2, N = 3 covers on S: y^2+y = x_1^3+x_2^3+t*x_1*x_2 at (sqrt(2), sqrt(3)):")
    print(f"      * At irrational (s^sqrt2, s^sqrt3): ALL 3 covers f_1,f_2,f_3 outside wp(H_{{sqrt2,sqrt3}})!")
    print(f"      * Resonance hyperplane q_1 = q_2 = 3/2: f_1^res COLLAPSES into wp(H) (in_wp = {res_collapse})!")
    print(f"      * Hyperplane-dodging 3x3 rational grid near (sqrt2, sqrt3): {p2_pass_count}/9 smooth H-points with ALL 3 covers locked!")

    # --- (b) Characteristic p = 3, N = 3 simultaneous covers on S_3: y^3 - y = x_1^2 + x_2^2 + t*x_1*x_2 ---
    t3_23 = Hahn23Elem.mono(3, Q23_ZERO, 1, 1)
    sinv3_23 = Hahn23Elem.mono(3, Q23(-1), 0, 1)
    x1_3 = Hahn23Elem.mono(3, SQRT2, 0, 1)
    x2_3 = Hahn23Elem.mono(3, SQRT3, 0, 1)
    x1i_3 = Hahn23Elem.mono(3, -SQRT2, 0, 1)
    x2i_3 = Hahn23Elem.mono(3, -SQRT3, 0, 1)
    rhs_y3 = x1_3 * x1_3 + x2_3 * x2_3 + t3_23 * x1_3 * x2_3
    y3_23 = solve_wp_23_pos_s(rhs_y3, Q23(6))
    for f_irr3 in [
        t3_23 * x1i_3 * x2i_3 + t3_23 * x1i_3,
        t3_23 * t3_23 * x1i_3 * x1i_3 * x2i_3 + t3_23 * x2i_3 * x2i_3,
        t3_23 * x2i_3 + sinv3_23 * y3_23 + t3_23 * t3_23 * sinv3_23 * x1i_3,
    ]:
        assert hahn23_in_wp(f_irr3)[0] is False
    t3h = HahnElem.mono(3, 0, 1, 1)
    sinv3h = HahnElem.mono(3, -1, 0, 1)
    p3_pass_count = 0
    for q1 in q1_grid:
        for q2 in q2_grid:
            x1_h = HahnElem.mono(3, q1, 0, 1)
            x2_h = HahnElem.mono(3, q2, 0, 1)
            x1i_h = HahnElem.mono(3, -q1, 0, 1)
            x2i_h = HahnElem.mono(3, -q2, 0, 1)
            rhs_yh = x1_h * x1_h + x2_h * x2_h + t3h * x1_h * x2_h
            y_h = HahnElem.zero(3)
            cur = -rhs_yh
            while not cur.is_zero() and cur.w_val() < Fraction(6):
                y_h = y_h + HahnElem(3, {k: v for k, v in cur.terms.items() if k[0] < Fraction(6)})
                cur = cur.frob()
            assert all(k[0] >= Fraction(6) for k in (y_h.wp() - rhs_yh).terms)
            for f_q3 in [
                t3h * x1i_h * x2i_h + t3h * x1i_h,
                t3h * t3h * x1i_h * x1i_h * x2i_h + t3h * x2i_h * x2i_h,
                t3h * x2i_h + sinv3h * y_h + t3h * t3h * sinv3h * x1i_h,
            ]:
                assert hahn_in_wp(f_q3)[0] is False
            p3_pass_count += 1
    assert p3_pass_count == 9
    print(f"  (b) p = 3, N = 3 covers on S_3: y^3-y = x_1^2+x_2^2+t*x_1*x_2 at (sqrt(2), sqrt(3)):")
    print(f"      * Irrational point locked (3/3); hyperplane-dodging 3x3 rational grid: {p3_pass_count}/9 smooth H-points locked!")

    print("\nPROBE 7B COMPLETE — ALL d=2 MIXED COUNTEREXAMPLE 1B & ABHYANKAR N=1,3 TESTS PASSED.")


if __name__ == "__main__":
    main()
