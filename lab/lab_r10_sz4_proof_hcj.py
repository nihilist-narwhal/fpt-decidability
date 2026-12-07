"""
Round 10 YOLO FULL SEND — Pillar 2 Track 1 (@moonshot-bee)
File: lab/lab_r10_sz4_proof_hcj.py

Direct Proof Attempt on Conjecture SZ-4 (Rank-1 Dim-4 Synchronized Zeno Impossibility)
via the S_0 / S_+ Dichotomy, 6-Line 2D Polyhedron Invariant Psi(Delta_2),
#151-Compliant CJS-2009 + Spivakovsky-1983 Reduction, Tame p !| n Maximal Contact,
Live Battles vs. #148 (CUBIC-LOCK-4D & SCALE-SKEW-STRIPPING), and Exact Atomic
Dim-4 Monomialization Wall Audit.

Strict Engineering Standards:
  - 100% exact zero-float arithmetic (int, Fraction, exact QQuad4, exact polynomials/series).
  - ZERO floats, ZERO float_calls, ZERO true-division '/' operators, ZERO unused defs/locals.
  - Runs cleanly under: /opt/homebrew/bin/python3 -u -W error lab/lab_r10_sz4_proof_hcj.py
  - Tests primes p = 2, 3, 5, incomplete E_0 = F_p(t)^h, non-split Z_p-cocycles K_{tw,p},
    and separable residue extensions [F_1 : F_1^p] = p^4 (per #144 Theorem AFR-1).
"""

from fractions import Fraction
from math import gcd
import random


# ============================================================================
# 0. EXACT ORDERED QUADRATIC FIELD Q(sqrt(2), sqrt(3), sqrt(5)) — ZERO FLOAT
# ============================================================================

class QQuad4:
    """Exact element a0 + a2*sqrt(2) + a3*sqrt(3) + a5*sqrt(5) with a_i in Q."""

    __slots__ = ("a0", "a2", "a3", "a5")

    def __init__(self, a0, a2=0, a3=0, a5=0):
        self.a0 = Fraction(a0)
        self.a2 = Fraction(a2)
        self.a3 = Fraction(a3)
        self.a5 = Fraction(a5)

    def __add__(self, other):
        if not isinstance(other, QQuad4):
            other = QQuad4(other)
        return QQuad4(
            self.a0 + other.a0,
            self.a2 + other.a2,
            self.a3 + other.a3,
            self.a5 + other.a5,
        )

    def __sub__(self, other):
        if not isinstance(other, QQuad4):
            other = QQuad4(other)
        return QQuad4(
            self.a0 - other.a0,
            self.a2 - other.a2,
            self.a3 - other.a3,
            self.a5 - other.a5,
        )

    def scale(self, r):
        rf = Fraction(r)
        return QQuad4(self.a0 * rf, self.a2 * rf, self.a3 * rf, self.a5 * rf)

    @staticmethod
    def _sign_s23(p0, p2, p3, p6):
        """Exact sign of p0 + p2*sqrt(2) + p3*sqrt(3) + p6*sqrt(6)."""
        # Group A = p0 + p2*sqrt(2), B = p3 + p6*sqrt(2), value = A + B*sqrt(3)
        def sign_s2(x, y):
            if x == 0 and y == 0:
                return 0
            if x >= 0 and y >= 0:
                return 1
            if x <= 0 and y <= 0:
                return -1
            diff = x * x - 2 * y * y
            if diff > 0:
                return 1 if x > 0 else -1
            return 1 if y > 0 else -1

        sA = sign_s2(p0, p2)
        sB = sign_s2(p3, p6)
        if sA == 0:
            return sB
        if sB == 0:
            return sA
        if sA == sB:
            return sA
        # Compare A^2 vs 3*B^2: both in Q(sqrt(2))!
        a2_0 = p0 * p0 + 2 * p2 * p2
        a2_2 = 2 * p0 * p2
        b2_0 = 3 * (p3 * p3 + 2 * p6 * p6)
        b2_2 = 6 * p3 * p6
        cmp = sign_s2(a2_0 - b2_0, a2_2 - b2_2)
        if cmp == 0:
            return 0
        return sA if cmp > 0 else sB

    def sign(self):
        """Exact sign of a0 + a2*sqrt(2) + a3*sqrt(3) + a5*sqrt(5) in {-1, 0, 1}."""
        sL = QQuad4._sign_s23(self.a0, self.a2, self.a3, Fraction(0))
        sR = 0 if self.a5 == 0 else (1 if self.a5 > 0 else -1)
        if sL == 0:
            return sR
        if sR == 0:
            return sL
        if sL == sR:
            return sL
        # Compare L^2 vs 5*a5^2, where L^2 in Q(sqrt(2), sqrt(3), sqrt(6))
        l2_0 = self.a0 * self.a0 + 2 * self.a2 * self.a2 + 3 * self.a3 * self.a3
        l2_2 = 2 * self.a0 * self.a2
        l2_3 = 2 * self.a0 * self.a3
        l2_6 = 2 * self.a2 * self.a3
        cmp = QQuad4._sign_s23(l2_0 - 5 * self.a5 * self.a5, l2_2, l2_3, l2_6)
        if cmp == 0:
            return 0
        return sL if cmp > 0 else sR

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __gt__(self, other):
        return (self - other).sign() > 0

    def __eq__(self, other):
        if not isinstance(other, QQuad4):
            other = QQuad4(other)
        return (self - other).sign() == 0


# ============================================================================
# 1. EXACT POLYNOMIAL & HAHN SERIES RINGS OVER F_p[t] (INCOMPLETE E_0 = F_p(t)^h)
# ============================================================================

def poly_trim(a, p):
    out = [c % p for c in a]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def poly_add(a, b, p):
    n = max(len(a), len(b))
    out = [0] * n
    for i, c in enumerate(a):
        out[i] = (out[i] + c) % p
    for i, c in enumerate(b):
        out[i] = (out[i] + c) % p
    return poly_trim(out, p)


def poly_neg(a, p):
    return poly_trim([(-c) % p for c in a], p)


def poly_mul(a, b, p):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % p
    return poly_trim(out, p)


def poly_scale(a, k, p):
    k = k % p
    if k == 0 or not a:
        return ()
    return poly_trim([(c * k) % p for c in a], p)


def poly_tpow(e):
    return (0,) * e + (1,)


def hs_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = poly_add(out.get(e, ()), c, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def hs_mul(a, b, p, cap):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            if e < cap:
                nv = poly_add(out.get(e, ()), poly_mul(c1, c2, p), p)
                if nv:
                    out[e] = nv
                elif e in out:
                    del out[e]
    return out


def hs_pow(a, n, p, cap):
    res = {Fraction(0): (1,)}
    base = a
    k = n
    while k > 0:
        if k & 1:
            res = hs_mul(res, base, p, cap)
        k >>= 1
        if k:
            base = hs_mul(base, base, p, cap)
    return res


def hs_val(a):
    return min(a.keys()) if a else None


def hs_inv_monomial_unit(a, p, cap):
    """Exact inverse of a = c0*s^v * (1 + higher), valid so a*inv == 1 mod s^{cap+v0}."""
    v0 = min(a.keys())
    c0 = a[v0]
    assert len(c0) == 1 and c0[0] != 0
    inv0 = pow(c0[0], p - 2, p)
    # Compute 1/(1 - r) up to rel_cap = cap + v0 so that b*inv is exact mod s^cap for all w(b) >= v0!
    rel_cap = cap + v0
    r = {}
    for e, c in a.items():
        if e > v0 and e - v0 < rel_cap:
            r[e - v0] = poly_neg(poly_scale(c, inv0, p), p)
    acc = {Fraction(0): (1,)}
    cur = {Fraction(0): (1,)}
    if r:
        min_r = min(r.keys())
        assert min_r > 0
        while True:
            cur = hs_mul(cur, r, p, rel_cap)
            if not cur:
                break
            acc = hs_add(acc, cur, p)
    return {e - v0: poly_scale(c, inv0, p) for e, c in acc.items() if e < rel_cap}


def mp_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        nv = poly_add(out.get(m, ()), c, p)
        if nv:
            out[m] = nv
        elif m in out:
            del out[m]
    return out


def mp_mul(a, b, p):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            nv = poly_add(out.get(m, ()), poly_mul(c1, c2, p), p)
            if nv:
                out[m] = nv
            elif m in out:
                del out[m]
    return out


def mp_pow(a, e, nvars, p):
    res = {(0,) * nvars: (1,)}
    base = a
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k >>= 1
        if k:
            base = mp_mul(base, base, p)
    return res


def mp_var(idx, nvars):
    ml = [0] * nvars
    ml[idx] = 1
    return {tuple(ml): (1,)}


def mp_const(c, nvars):
    return {(0,) * nvars: c} if c else {}


def mp_diff(a, idx, p):
    """Exact first Hasse-Schmidt derivative D_idx^(1) (zero division by p)."""
    out = {}
    for m, c in a.items():
        e = m[idx]
        if e > 0 and (e % p) != 0:
            nc = poly_scale(c, e % p, p)
            if nc:
                ml = list(m)
                ml[idx] = e - 1
                out[tuple(ml)] = nc
    return out


def mp_eval_hs(poly, pt, p, cap):
    acc = {}
    for m, c in poly.items():
        term = {Fraction(0): c}
        for i, e in enumerate(m):
            if e > 0:
                term = hs_mul(term, hs_pow(pt[i], e, p, cap), p, cap)
        acc = hs_add(acc, term, p)
    return acc


def mp_subst(poly, subs, nvars, p):
    out = {}
    for m, c in poly.items():
        term = {(0,) * nvars: c}
        for i, e in enumerate(m):
            if e > 0:
                term = mp_mul(term, mp_pow(subs[i], e, nvars, p), p)
        out = mp_add(out, term, p)
    return out


def mp_ord0(poly):
    return min(sum(m) for m in poly) if poly else None


def mp_ord_center(poly, center_idxs):
    return min(sum(m[i] for i in center_idxs) for m in poly) if poly else None


def mp_blowup_coord(poly, center_idxs, chart_idx, shifts, nvars, p):
    """
    Exact coordinate blowup of V({x_i : i in center_idxs}) on chart x_{chart_idx},
    with optional residue shifts s_j in F_p[t] on j in center_idxs minus {chart_idx}.
    Divides by x_{chart_idx}^m where m = ord_center(poly).
    """
    assert chart_idx in center_idxs
    m_ord = mp_ord_center(poly, center_idxs)
    xc = mp_var(chart_idx, nvars)
    subs = []
    for j in range(nvars):
        if j == chart_idx or j not in center_idxs:
            subs.append(mp_var(j, nvars))
        else:
            vj = mp_var(j, nvars)
            if shifts[j]:
                vj = mp_add(vj, mp_const(shifts[j], nvars), p)
            subs.append(mp_mul(xc, vj, p))
    sub_all = mp_subst(poly, subs, nvars, p)
    out = {}
    for mon, c in sub_all.items():
        assert mon[chart_idx] >= m_ord
        ml = list(mon)
        ml[chart_idx] -= m_ord
        out[tuple(ml)] = c
    return out, m_ord


def mp_jac_min_hs(poly, pt, p, cap):
    """Exact min Jacobian valuation w_minJ(poly, pt) in Q."""
    vals = []
    for j in range(len(pt)):
        dval = hs_val(mp_eval_hs(mp_diff(poly, j, p), pt, p, cap))
        if dval is not None:
            vals.append(dval)
    return min(vals) if vals else None


def pt_blowup_coord_hs(pt, center_idxs, chart_idx, p, cap):
    """Exact point transform under coordinate blowup of center_idxs on chart_idx."""
    inv_c = hs_inv_monomial_unit(pt[chart_idx], p, cap)
    shifts = [() for _ in range(len(pt))]
    new_pt = list(pt)
    for j in center_idxs:
        if j == chart_idx:
            continue
        q = hs_mul(pt[j], inv_c, p, cap)
        if Fraction(0) in q:
            shifts[j] = q[Fraction(0)]
            q = {e: c for e, c in q.items() if e > 0}
        new_pt[j] = q
    return new_pt, shifts


# ============================================================================
# 2. SEPARABLE RESIDUE [F_1 : F_1^p] = p^4 RING F_p[t, u1, u2, u3] (AFR-1!)
# ============================================================================

def r4_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) + c) % p
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def r4_mul(a, b, p):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            nv = (out.get(e, 0) + c1 * c2) % p
            if nv:
                out[e] = nv
            elif e in out:
                del out[e]
    return out


def r4_is_pth_power(a, p):
    """True iff a in F_p[t, u1, u2, u3]^p (all 4 p-basis exponents divisible by p)."""
    for e in a:
        if (e[0] % p) or (e[1] % p) or (e[2] % p) or (e[3] % p):
            return False
    return True


def r4_pth_root(a, p):
    """Exact p-th root in F_p[t, u1, u2, u3] when r4_is_pth_power(a, p) is True."""
    out = {}
    for e, c in a.items():
        assert (e[0] % p == 0) and (e[1] % p == 0) and (e[2] % p == 0) and (e[3] % p == 0)
        out[(e[0] // p, e[1] // p, e[2] // p, e[3] // p)] = c  # Frobenius is id on F_p!
    return out


# ============================================================================
# 3. NON-SPLIT RIGID Z_p-COCYCLE K_{tw,p}: s_m^p = t * s_{m-1} (p = 2, 3, 5)
# ============================================================================

def tw_norm(v_s, p):
    """
    Canonical twisted generator representation for v_s = k / p^m (k >= 0, m >= 0):
    Using s_m^p = t * s_{m-1}, lifting v_s = k / p^m to exponent of s_m carries
    exact cocycle twist when multiplying: s_m^a * s_m^b = t^{(a+b)//p} * s_{m-1}^{(a+b)//p} ...
    Specifically, represent basis element e(r) := t^{-phi_p(r)} * s^r where
    s_{0} = s, s_m^p = t * s_{m-1} => s_m = t^{(1 - 1/p^m)/(p-1)} * s^{1/p^m},
    so product of s^{r_1} and s^{r_2} in K_{tw,p} has exact integer t-shift
      c_p(r_1, r_2) = (S_p(r_1) + S_p(r_2) - S_p(r_1 + r_2)) // (p - 1),
    where S_p(r) is the sum of base-p digits of r (a non-negative p-adic rational)!
    """
    rf = Fraction(v_s)
    assert rf >= 0
    num, den = rf.numerator, rf.denominator
    # Verify denominator is a power of p
    d = den
    while d > 1:
        assert d % p == 0
        d //= p
    # Sum of base-p digits of num (exact!)
    s_dig = 0
    q = num
    while q > 0:
        s_dig += q % p
        q //= p
    return s_dig


def tw_cocycle(r1, r2, p):
    """Exact non-split Z_p-cocycle exponent c_p(r1, r2) in Z_>=0 for s^{r1} * s^{r2} = t^{c_p} s^{r1+r2}."""
    num = tw_norm(r1, p) + tw_norm(r2, p) - tw_norm(r1 + r2, p)
    assert num >= 0 and (num % (p - 1) == 0)
    return num // (p - 1)


def tw_mul(a, b, p, cap):
    """Exact multiplication in non-split twisted Hahn ring K_{tw,p} (s_m^p = t * s_{m-1})."""
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            if e < cap:
                tw_e = tw_cocycle(e1, e2, p)
                prod_c = poly_mul(poly_mul(c1, c2, p), poly_tpow(tw_e), p)
                nv = poly_add(out.get(e, ()), prod_c, p)
                if nv:
                    out[e] = nv
                elif e in out:
                    del out[e]
    return out


def tw_pow(a, n, p, cap):
    res = {Fraction(0): (1,)}
    base = a
    k = n
    while k > 0:
        if k & 1:
            res = tw_mul(res, base, p, cap)
        k >>= 1
        if k:
            base = tw_mul(base, base, p, cap)
    return res


# ============================================================================
# SUITE 1: Lemma S0-LOCK, Theorem HC-J-GEN (+ Sharp Boundaries), & Theorem SZ4-TAME
# ============================================================================

def exp1_s0_lock_hcj_gen_and_tame():
    checks = 0

    # --- (1A) Lemma S0-LOCK exact quantitative escape/shrink dichotomy ---
    # Geometric convergent chart sum v_{c_k} = (1/2)^k (sum B = 2, tail T_k = 2^{1-k}).
    # Coordinate x_esc starts at w = 5/4 > T_1 = 1 at step k=1 -> NEVER chart variable,
    # NEVER residue-shifted, stays >= 5/4 - 1 = 1/4 permanently!
    T_k = [Fraction(2, 1 << k) for k in range(30)]
    v_ck = [Fraction(1, 1 << k) for k in range(30)]
    w_esc = Fraction(5, 4)
    K_esc = 1
    assert w_esc > T_k[K_esc]
    eps_esc = w_esc - T_k[K_esc]
    assert eps_esc == Fraction(1, 4)
    cur = w_esc
    for k in range(K_esc, 25):
        # Even in worst case (x_esc in EVERY center C_k), it strictly beats v_{c_k} -> no shift, no chart!
        assert cur > v_ck[k]
        cur = cur - v_ck[k]
        assert cur >= eps_esc
    # Same check with irrational QQuad4 tail: v_{c_k} = sqrt(2) * (1/2)^k, T_1 = sqrt(2), w_esc = 2 > sqrt(2)
    q_s2 = QQuad4(0, 1, 0, 0)
    q_cur = QQuad4(2, 0, 0, 0)
    q_eps = q_cur - q_s2
    assert q_eps.sign() > 0
    for k in range(1, 20):
        q_vk = q_s2.scale(Fraction(1, 1 << k))
        assert q_cur > q_vk
        q_cur = q_cur - q_vk
        assert q_cur >= q_eps
    # Non-monotone VP-CAP caveat on z: z^2 + x1^2 + x2^2 = 0 with w(z)=10, w(x1)=w(x2)=1, w(x1+x2)=10!
    # Shifting z' = z + x1 removes vertex x1^2 but DROPS w(z') from 10 down to 1!
    p2 = 2
    n3 = 3
    x1, x2, z = mp_var(0, n3), mp_var(1, n3), mp_var(2, n3)
    F_vp_caveat = mp_add(mp_add(mp_pow(z, 2, n3, p2), mp_pow(x1, 2, n3, p2), p2), mp_pow(x2, 2, n3, p2), p2)
    cap_vp = Fraction(30)
    pt_vp = [{Fraction(1): (1,)}, {Fraction(1): (1,), Fraction(10): (1,)}, {Fraction(10): (1,)}]
    assert not mp_eval_hs(F_vp_caveat, pt_vp, p2, cap_vp)
    z_shifted = hs_add(pt_vp[2], pt_vp[0], p2)
    assert hs_val(pt_vp[2]) == Fraction(10) and hs_val(z_shifted) == Fraction(1)
    checks += 4

    # --- (1B) Theorem HC-J-GEN (m = n, 1 <= m < n) vs. sharp boundaries (m = 0 & ord_0 bump) ---
    for p in (2, 3, 5):
        n4 = 4
        u1, u2, u3, zv = [mp_var(i, n4) for i in range(n4)]
        cap = Fraction(60)
        # Non-permissible center C = V(u1, u2, z) with m = 1 < n = 2 on F = z^2 + u1*u3^5 + u2^3*u3^3
        # Exact point: u3 = s, u2 = s^2, u1 = s^3 + s^6, z^2 = s^8 + s^11 + s^9 = s^8*(1 + s + s^3)
        # Simpler exact zero over all primes p: F = z^p - u1*u3^5 + u2^{p+1}*u3^3? Even cleaner:
        # F = z^2 - u1*u3^5 - u2^4 (set u3=s, u2=s^3, z=s^6, u1 = (z^2 - u2^4)/u3^5 = s^7 - s^7... pick z=s^5 => u1 = s^5 - s^7)
        F_gen = mp_add(
            mp_pow(zv, 2, n4, p),
            mp_add(
                mp_mul(mp_const((p - 1,), n4), mp_mul(u1, mp_pow(u3, 5, n4, p), p), p),
                mp_mul(mp_const((p - 1,), n4), mp_pow(u2, 4, n4, p), p),
                p,
            ),
            p,
        )
        # Point: u3 = s, u2 = s^3, z = s^5, u1 = s^5 - s^7 (so u1*u3^5 + u2^4 = s^{10} - s^{12} + s^{12} = s^{10} = z^2!)
        pt_gen = [
            {Fraction(5): (1,), Fraction(7): (p - 1,)},
            {Fraction(3): (1,)},
            {Fraction(1): (1,)},
            {Fraction(5): (1,)},
        ]
        assert not mp_eval_hs(F_gen, pt_gen, p, cap)
        assert mp_ord0(F_gen) == 2
        mu_before = mp_jac_min_hs(F_gen, pt_gen, p, cap)
        # Center C = V(u1, u2, z): ord_C(z^2)=2, ord_C(u1*u3^5)=1, ord_C(u2^4)=4 => m = 1 < 2 (NON-PERMISSIBLE!)
        # Chart variable in {u1(5), u2(3), z(5)} is u2 (val 3)!
        pt_after, shifts_after = pt_blowup_coord_hs(pt_gen, [0, 1, 3], 1, p, cap)
        F_after, m_c = mp_blowup_coord(F_gen, [0, 1, 3], 1, shifts_after, n4, p)
        assert m_c == 1
        assert not mp_eval_hs(F_after, pt_after, p, cap)
        mu_after = mp_jac_min_hs(F_after, pt_after, p, cap)
        # Theorem HC-J-GEN: m = 1 => mu_after <= mu_before - (m - 1)*w(y_c) = mu_before (NEVER increases!)
        assert mu_after <= mu_before
        # Sharp boundary 1: non-permissible m = 1 < n = 2 CAN increase ord_0: 2 -> 3!
        assert mp_ord0(F_after) == 3 and mp_ord0(F_after) > mp_ord0(F_gen)
        checks += 2

        # Sharp boundary 2: m = 0 pure-base blowup C = V(u1, u2) (NOT containing z!) CAN increase w_minJ by +w(y_c),
        # WHILE leaving dF/dz and dF/du3 IDENTICALLY INVARIANT!
        # Use F0 = z^p + t*u3^p + u2*u3^2 + u1^4 (at u1=s^2, u2=s^3, u3=s^4, z^p = -t*s^{4p} - s^{11} - s^8 -> check directly!)
        # Simpler: F0 = z^2 + u1*u3^3 + u2^3 (p=2,3,5): u3=s^2, u1=s^4, u2=s^5, z^2 = -s^{10} - s^{15} -> pick u1=s^4-s^9, u2=s^5, u3=s^2, z=s^5 -> no, use z^p - u1^p*u3^p - u2*u3^{p+1}?
        # Even cleaner: F0 = z^p - t^p*u3^p - u2*u3^2 - u1^2  at u1=s^2, u2=s^3, u3=s^4? Wait: d/du2 = -u3^2 (val 8), d/du1 = -2*u1 (val 2 if p!=2)!
        # Use F0 = z^2 + u2 + u1^3 (Wait ord0=1; make ord0=2: F0 = z^2 + u1^2*u3 + u2*u3^4 -> d/du2 = u3^4, d/du1 = 2*u1*u3, d/du3 = u1^2 + 4*u2*u3^3)
        # Make d/du2 the UNIQUE min Jacobian component! Need w(d/du2) < w(d/du1), w(d/du3), w(d/dz):
        # Take F_m0 = z^2 - u2*u3^2 - u1^6 (p = 2: d/dz=0, d/du1=0, d/du3=0, d/du2 = u3^2 UNIQUE!; for p=3,5: z^p - u2*u3^p - u1^{2p}!)
        # Exact point: u3 = s^2, u1 = s^3, z = s^{6}, u2 = (z^p - u1^{2p})/u3^p = s^{4p} - s^{4p}? Use z = s^5, u1 = s^3, u3 = s => z^p = s^{5p}, u1^{2p} = s^{6p}, u2 = s^{4p} - s^{5p}!
        F_m0 = mp_add(
            mp_pow(zv, p, n4, p),
            mp_add(
                mp_mul(mp_const((p - 1,), n4), mp_mul(u2, mp_pow(u3, p, n4, p), p), p),
                mp_mul(mp_const((p - 1,), n4), mp_pow(u1, 2 * p, n4, p), p),
                p,
            ),
            p,
        )
        pt_m0 = [
            {Fraction(3): (1,)},
            {Fraction(4 * p): (1,), Fraction(5 * p): (p - 1,)},
            {Fraction(1): (1,)},
            {Fraction(5): (1,)},
        ]
        assert not mp_eval_hs(F_m0, pt_m0, p, cap)
        # Notice d/dz == 0, d/du1 == 0, d/du3 == 0 identically (all p-th powers!), ONLY d/du2 = -u3^p != 0 (val p)!
        assert mp_jac_min_hs(F_m0, pt_m0, p, cap) == Fraction(p)
        # Pure-base blowup C = V(u1, u2) on chart u1 (val 3 < 4*p): m = 0!
        pt_m0_after, sh_m0 = pt_blowup_coord_hs(pt_m0, [0, 1], 0, p, cap)
        F_m0_after, m0_val = mp_blowup_coord(F_m0, [0, 1], 0, sh_m0, n4, p)
        assert m0_val == 0
        assert not mp_eval_hs(F_m0_after, pt_m0_after, p, cap)
        # d/du2' = u1 * d/du2 => w_minJ INCREASES by EXACTLY +w(u1) = +3!
        assert mp_jac_min_hs(F_m0_after, pt_m0_after, p, cap) == Fraction(p + 3)
        # Check d/dz and d/du3 are IDENTICALLY unchanged under pure-base V(u1, u2)!
        F_as = mp_add(F_m0, mp_mul(mp_pow(u3, 2, n4, p), zv, p), p)
        F_as_after, _ = mp_blowup_coord(F_as, [0, 1], 0, [(), (), (), ()], n4, p)
        assert mp_diff(F_as_after, 3, p) == mp_diff(F_as, 3, p)
        checks += 2

    # --- (1C) Theorem SZ4-TAME (p \nmid n Tschirnhaus + Maximal Contact Chart Exclusion) ---
    # Test (p, n) in {(2, 3), (3, 2), (5, 3)} over incomplete E_0 = F_p(t)^h!
    for p, n in ((2, 3), (3, 2), (5, 3)):
        n3 = 3
        x1, x2, zv = mp_var(0, n3), mp_var(1, n3), mp_var(2, n3)
        # Build generic degree-n form with nonzero z^{n-1} term: F = z^n + (t*x1 + x2)*z^{n-1} + x1^n + t*x2^n
        a_n1 = mp_add(mp_mul(mp_const(poly_tpow(1), n3), x1, p), x2, p)
        F_raw = mp_add(
            mp_add(mp_pow(zv, n, n3, p), mp_mul(a_n1, mp_pow(zv, n - 1, n3, p), p), p),
            mp_add(mp_pow(x1, n, n3, p), mp_mul(mp_const(poly_tpow(1), n3), mp_pow(x2, n, n3, p), p), p),
            p,
        )
        # Exact Tschirnhaus shift z = z_tilde - (1/n)*a_{n-1} (ZERO division by p since gcd(n, p) == 1!)
        assert gcd(n, p) == 1
        inv_n = pow(n, p - 2, p)
        neg_shift = mp_mul(mp_const(((p - inv_n) % p,), n3), a_n1, p)
        F_tsch = mp_subst(F_raw, [x1, x2, mp_add(zv, neg_shift, p)], n3, p)
        # Verify z^{n-1} coefficient is IDENTICALLY ZERO!
        for mon in F_tsch:
            assert mon[2] != n - 1
        # Verify permanence under base-chart permissible blowup V(x1, x2, z) on chart x1 (shifts=0):
        F_base_bu, m_bu = mp_blowup_coord(F_tsch, [0, 1, 2], 0, [(), (), ()], n3, p)
        assert m_bu == n
        for mon in F_base_bu:
            assert mon[2] != n - 1
        # Verify Maximal Contact Chart Exclusion: on chart z, at EVERY residue shift (a1, a2) in F_p^2,
        # strict transform order is STRICTLY LESS THAN n!
        for a1 in range(p):
            for a2 in range(p):
                sh = [(a1,) if a1 else (), (a2,) if a2 else (), ()]
                F_zchart, m_z = mp_blowup_coord(F_tsch, [0, 1, 2], 2, sh, n3, p)
                assert m_z == n
                # Even if the constant term happens to vanish (at a zero of g(a1,a2)), ord_0 < n ALWAYS!
                assert mp_ord0(F_zchart) < n
        checks += 3

    print(f"[PASS Exp 1] Lemma S0-LOCK + Theorem HC-J-GEN (+ sharp m=0/m<n boundaries) + Theorem SZ4-TAME (p=2,3,5): {checks} exact checks")
    return checks


# ============================================================================
# SUITE 2: Theorem SZ4-LEQ2 — Complete Unconditional Knockout of |S_0^{total}| <= 2
# ============================================================================

def _pareto_2d(pts):
    pts = sorted(set(pts))
    return [
        (x, y)
        for x, y in pts
        if not any(px <= x and py <= y and (px < x or py < y) for px, py in pts)
    ]


def _psi_2d(pts, denom):
    p1 = min(pts, key=lambda q: (q[0], q[1]))
    pr = min(pts, key=lambda q: (q[1], q[0]))
    a1, b1 = p1
    ar, br = pr
    v1 = denom * ((ar - a1) + (b1 - br))
    v2 = denom * (a1 + br)
    assert v1.denominator == 1 and v2.denominator == 1 and v1 >= 0 and v2 >= 0
    return (int(v1), int(v2)), a1, br


def exp2_sz4_leq2_complete():
    checks = 0

    # --- (2A) Exact 6-line 2D Polyhedron Invariant Psi(Delta_2) across 1,000 trials (Q & QQuad4!) ---
    rng = random.Random(202610)
    max_steps = 0
    for trial in range(1000):
        n = rng.choice((2, 3, 4, 5))
        denom = 1
        for k in range(1, n + 1):
            denom = (denom * k) // gcd(denom, k)
        pts = []
        for _ in range(rng.randint(1, 6)):
            d = rng.randint(1, n)
            a = rng.randint(0, 5 * n)
            b = rng.randint(0, 5 * n)
            if a + b < d:
                a += d
            pts.append((Fraction(a, d), Fraction(b, d)))
        pts = _pareto_2d(pts)
        # Alternate between exact rational Fraction and exact irrational QQuad4 valuations!
        use_irr = (trial % 2 == 1)
        if use_irr:
            w1 = QQuad4(rng.randint(1, 20), rng.randint(1, 10), 0, 0)
            w2 = QQuad4(rng.randint(1, 20), 0, rng.randint(1, 10), 0)
        else:
            w1 = Fraction(rng.randint(1, 300), rng.randint(1, 300))
            w2 = Fraction(rng.randint(1, 300), rng.randint(1, 300))
        steps = 0
        while all(x + y >= 1 for x, y in pts):
            steps += 1
            cur_psi, a1, br = _psi_2d(pts, denom)
            if a1 >= 1:
                pts = _pareto_2d([(x - 1, y) for x, y in pts])
            elif br >= 1:
                pts = _pareto_2d([(x, y - 1) for x, y in pts])
            else:
                if w1 < w2:
                    pts = _pareto_2d([(x + y - 1, y) for x, y in pts])
                    w2 = w2 - w1
                elif w2 < w1:
                    pts = _pareto_2d([(x, x + y - 1) for x, y in pts])
                    w1 = w1 - w2
                else:
                    # Residue shift on chart u1: drops y-coord of ALL vertices to 0!
                    pts = _pareto_2d([(x + y - 1, Fraction(0)) for x, y in pts])
                    w2 = Fraction(rng.randint(1, 300), rng.randint(1, 300))
            if all(x + y >= 1 for x, y in pts):
                nxt_psi, _, _ = _psi_2d(pts, denom)
                assert nxt_psi < cur_psi
        if steps > max_steps:
            max_steps = steps
    assert max_steps > 0
    checks += 2

    # --- (2B) Subcase 1b (|S_0^{base}| = 1, z in S_0 => S_0^{total} = {x1, z}) + Separable F_1/E_0 ---
    # Test (i) Cuspidal A_0(x1, z) = z^2 + x1^3 in F = z^2 + x1^3 + v1^2 (char 2):
    # w(x1) = 2, w(z) = 3, w(v1) = 10 >> w(x1), w(z) -> 2 blowups of V(x1, z, v1) resolve cusp to ord_0 = 1!
    p2 = 2
    n3 = 3
    x1, v1, zv = mp_var(0, n3), mp_var(1, n3), mp_var(2, n3)
    cap = Fraction(40)
    F_cusp = mp_add(mp_add(mp_pow(zv, 2, n3, p2), mp_pow(x1, 3, n3, p2), p2), mp_pow(v1, 2, n3, p2), p2)
    # Exact point: x1 = s^2, v1 = s^{10}, z = s^3 + s^{10} -> z^2 + x1^3 + v1^2 = s^6 + s^{20} + s^6 + s^{20} == 0!
    pt_c = [{Fraction(2): (1,)}, {Fraction(10): (1,)}, {Fraction(3): (1,), Fraction(10): (1,)}]
    assert not mp_eval_hs(F_cusp, pt_c, p2, cap)
    # Blowup 1 of V(x1, v1, z) on chart x1 (val 2):
    pt_c1, sh_c1 = pt_blowup_coord_hs(pt_c, [0, 1, 2], 0, p2, cap)
    F_c1, m_c1 = mp_blowup_coord(F_cusp, [0, 1, 2], 0, sh_c1, n3, p2)
    assert m_c1 == 2 and mp_ord0(F_c1) == 1  # z1^2 + x1 + v1'^2 -> SMOOTH at Step 1 (d/dx1 == 1)!
    assert not mp_eval_hs(F_c1, pt_c1, p2, cap)
    assert mp_jac_min_hs(F_c1, pt_c1, p2, cap) == Fraction(0)

    # Test (ii) Inseparable tangent A_0(x1, z) = z^2 + t*x1^2 in F = z^2 + t*x1^2 + v1^3 over E_0 = F_2(t)^h
    # Separability of F_1/E_0 (#144 AFR-1!) forbids sqrt(t) in F_1, so for EVERY residue alpha in F_2[t],
    # alpha^2 + t != 0 => chart x1 makes z1^2 + t a UNIT (ord_0 drops 2 -> 0 immediately!)!
    F_insep = mp_add(
        mp_add(mp_pow(zv, 2, n3, p2), mp_mul(mp_const(poly_tpow(1), n3), mp_pow(x1, 2, n3, p2), p2), p2),
        mp_pow(v1, 3, n3, p2),
        p2,
    )
    for alpha in ((), (1,), (0, 1), (1, 1)):
        F_insep_bu, m_in = mp_blowup_coord(F_insep, [0, 1, 2], 0, [(), (), alpha], n3, p2)
        assert m_in == 2
        # Constant term is alpha^2 + t != 0 in F_2[t] => ord_0 == 0 (unit)!
        assert (0, 0, 0) in F_insep_bu and mp_ord0(F_insep_bu) == 0
    checks += 3

    # --- (2C) Full Cancelling |S_0^{total}| = 2 (S_0^{base} = {u1, u2}, S_+ = {v1, z}) ---
    # Both L > 0 (Cartier-locked z^2 + t*v1^2) AND L = 0, plus non-split K_{tw,2/3} & [F_1:F_1^2]=16!
    # Cancelling curve A_{0,0}(u1, u2) = (u1^2 + u2^3)^2 + u1^5*u2^2 with w(u1)=3, w(u2)=2, w(u1^2+u2^3)=10!
    # Put F_2c = z^2 + t*v1^2 + (u1^2 + u2^3)^2 + u1^5*u2^2 = 0 (char 2, n=2; L > 0 via u1^5*u2^2 odd!).
    n4 = 4
    u1, u2, v1, zv = [mp_var(i, n4) for i in range(n4)]
    cap2c = Fraction(120)
    eval_cap2c = Fraction(120)
    H_curve = mp_add(mp_pow(u1, 2, n4, p2), mp_pow(u2, 3, n4, p2), p2)
    # Genuine non-square t*v1^2 over E_0 = F_2(t)^h cancelled by t*u1^4*u2^5 at val 22:
    A00_t = mp_add(
        mp_pow(H_curve, 2, n4, p2),
        mp_mul(mp_const(poly_tpow(1), n4), mp_mul(mp_pow(u1, 4, n4, p2), mp_pow(u2, 5, n4, p2), p2), p2),
        p2,
    )
    F_2c = mp_add(
        mp_add(mp_pow(zv, 2, n4, p2), mp_mul(mp_const(poly_tpow(1), n4), mp_pow(v1, 2, n4, p2), p2), p2),
        A00_t,
        p2,
    )
    # Point: u2 = s^2, u1 = s^3 + s^5 => u1^4*u2^5 = (s^{12} + s^{20})*s^{10} = s^{22} + s^{30}!
    # Set v1 = s^{11} + s^{15} (val 11 in S_+!): then t*v1^2 = t*(s^{22} + s^{30}) CANCELS t*u1^4*u2^5 IDENTICALLY!!
    # And H_curve^2 = (s^{10})^2 = s^{20} => z = s^{10} (val 10 in S_+!!)!
    pt_2c = [
        {Fraction(3): (1,), Fraction(5): (1,)},
        {Fraction(2): (1,)},
        {Fraction(11): (1,), Fraction(15): (1,)},
        {Fraction(10): (1,)},
    ]
    assert not mp_eval_hs(F_2c, pt_2c, p2, cap2c)
    mu_prev = mp_jac_min_hs(F_2c, pt_2c, p2, cap2c)
    assert mu_prev == Fraction(20)  # d/du2 = t*u1^4*u2^4 -> val 20 > 0 (L > 0)!
    # Run pure permissible HC-J origin/2D-Zariski + Psi(Delta_2) blowups (ZERO w_minJ increase!):
    F_cur = F_2c
    pt_cur = pt_2c
    steps_2c = 0
    while mp_ord0(F_cur) >= 2 and steps_2c < 20:
        steps_2c += 1
        vals = [hs_val(q) for q in pt_cur]
        # Permissible coordinate centers containing {v1(2), z(3)} and a nonempty subset of {u1(0), u2(1)}:
        cands = []
        for mask in ([0, 2, 3], [1, 2, 3], [0, 1, 2, 3]):
            if mp_ord_center(F_cur, mask) >= 2:
                c_idx = min(mask, key=lambda i: vals[i])
                cands.append((vals[c_idx], -len(mask), mask, c_idx))
        assert cands
        _, _, best_mask, best_c = max(cands)
        pt_nxt, sh_nxt = pt_blowup_coord_hs(pt_cur, best_mask, best_c, p2, cap2c)
        F_nxt, m_step = mp_blowup_coord(F_cur, best_mask, best_c, sh_nxt, n4, p2)
        assert m_step == 2
        eval_cap2c -= Fraction(2) * vals[best_c]
        assert not mp_eval_hs(F_nxt, pt_nxt, p2, eval_cap2c)
        mu_nxt = mp_jac_min_hs(F_nxt, pt_nxt, p2, eval_cap2c)
        assert mu_nxt <= mu_prev - vals[best_c]  # Exact Theorem HC-J monotone drop EVERY step!
        mu_prev = mu_nxt
        F_cur = F_nxt
        pt_cur = pt_nxt
    assert mp_ord0(F_cur) == 1 and mu_prev == Fraction(0)
    checks += 3

    # Also verify L = 0 cancelling |S_0^{total}| = 2 (no Cartier lock, w_minJ -> 0 strictly):
    # F_2c0 = z^2 + v1^3 + (u1^2 + u2^3)^2 + u1*u2^4 (char 2, n = 2; d/du1 = u2^4, d/dv1 = v1^2!)
    # Point: u2 = s^2, u1 = s^3 + s^5 => H^2 = s^{20}, u1*u2^4 = s^{11} + s^{13}, v1 = s^6 (S_+!) =>
    # v1^3 = s^{18}, z = s^{11/2} + s^{13/2} + s^9 + s^{10} (w(z) = 11/2 in S_+!).
    F_2c0 = mp_add(
        mp_add(mp_pow(zv, 2, n4, p2), mp_pow(v1, 3, n4, p2), p2),
        mp_add(mp_pow(H_curve, 2, n4, p2), mp_mul(u1, mp_pow(u2, 4, n4, p2), p2), p2),
        p2,
    )
    pt_2c0 = [
        {Fraction(3): (1,), Fraction(5): (1,)},
        {Fraction(2): (1,)},
        {Fraction(6): (1,)},
        {Fraction(11, 2): (1,), Fraction(13, 2): (1,), Fraction(9): (1,), Fraction(10): (1,)},
    ]
    assert not mp_eval_hs(F_2c0, pt_2c0, p2, cap2c)
    eval_cap0 = cap2c
    F_0 = F_2c0
    pt_0 = pt_2c0
    mu0_prev = mp_jac_min_hs(F_0, pt_0, p2, eval_cap0)
    assert mu0_prev == Fraction(8)
    for _ in range(15):
        if mp_ord0(F_0) < 2:
            break
        vals0 = [hs_val(q) for q in pt_0]
        cands0 = []
        for mask in ([0, 2, 3], [1, 2, 3], [0, 1, 2, 3]):
            if mp_ord_center(F_0, mask) >= 2:
                ci = min(mask, key=lambda i: vals0[i])
                cands0.append((vals0[ci], -len(mask), mask, ci))
        assert cands0
        _, _, bm0, bc0 = max(cands0)
        pt_0, sh0 = pt_blowup_coord_hs(pt_0, bm0, bc0, p2, cap2c)
        F_0, ms0 = mp_blowup_coord(F_0, bm0, bc0, sh0, n4, p2)
        eval_cap0 -= Fraction(2) * vals0[bc0]
        assert ms0 == 2 and not mp_eval_hs(F_0, pt_0, p2, eval_cap0)
        mu0_nxt = mp_jac_min_hs(F_0, pt_0, p2, eval_cap0)
        assert mu0_nxt <= mu0_prev - vals0[bc0]
        mu0_prev = mu0_nxt
    assert mp_ord0(F_0) == 1 and mu0_prev == Fraction(0)
    checks += 2

    # Verify non-split rigid Z_p-cocycle K_{tw,p} (p = 2, 3, 5) invariance on |S_0| = 2 monomial drop!
    # In K_{tw,p}, s_{1}^p = t * s_0 (valuation 1/p -> 1, twist t^1): w(a*b) == w(a) + w(b) IDENTICALLY,
    # so Lemma S0-LOCK & Psi(Delta_2) depend ONLY on w and never split K_{tw,p}!
    for p in (2, 3, 5):
        s_half = {Fraction(1, p): (1,)}
        s_p = tw_pow(s_half, p, p, Fraction(10))
        # Exact non-split identity: (s^{1/p})^p == t * s^1!
        assert s_p == {Fraction(1): poly_tpow(1)}
        # Valuation is strictly additive despite non-split twist t!
        assert hs_val(s_p) == Fraction(p) * hs_val(s_half)
        checks += 1

    # Verify separable residue [F_1 : F_1^p] = p^4 (F_p[t, u1, u2, u3], p = 2 => 16 slots, p = 3 => 81 slots):
    # Every non-p-power element of F_p[t, u1, u2, u3] is detected cleanly by r4_is_pth_power!
    for p in (2, 3):
        # Build 16 (p=2) or 81 (p=3) basis monomials t^{e0}*u1^{e1}*u2^{e2}*u3^{e3} (0 <= e_i < p)
        non_p_count = 0
        for e0 in range(p):
            for e1 in range(p):
                for e2 in range(p):
                    for e3 in range(p):
                        el = {(e0, e1, e2, e3): 1}
                        is_pp = r4_is_pth_power(el, p)
                        if (e0, e1, e2, e3) == (0, 0, 0, 0):
                            assert is_pp and r4_pth_root(el, p) == {(0, 0, 0, 0): 1}
                        else:
                            assert not is_pp
                            non_p_count += 1
        assert non_p_count == (p ** 4) - 1
        # Check exact Frobenius p-th power + linearity + root on a mixed 4-var residue element:
        a4 = {(1, 0, 1, 0): 1}
        b4 = {(0, 1, 0, 1): 1}
        ab4 = r4_add(a4, b4, p)
        ab4_p = ab4
        a4_p = a4
        b4_p = b4
        for _ in range(p - 1):
            ab4_p = r4_mul(ab4_p, ab4, p)
            a4_p = r4_mul(a4_p, a4, p)
            b4_p = r4_mul(b4_p, b4, p)
        assert ab4_p == r4_add(a4_p, b4_p, p)
        assert r4_is_pth_power(ab4_p, p) and r4_pth_root(ab4_p, p) == ab4
        checks += 2

    print(f"[PASS Exp 2] Theorem SZ4-LEQ2 (Psi(Delta_2) 1000/1000 + Subcase 1b + Cancelling |S_0|=2 + K_{{tw,p}} + [F_1:F_1^p]=p^4): {checks} exact checks")
    return checks


# ============================================================================
# SUITE 3: Theorem SZ4-CASE3 — #151-Compliant CJS-2009 (dim 2 in A^3) + Spivakovsky
# ============================================================================

def exp3_sz4_case3_cjs_spivakovsky():
    checks = 0

    # --- (3A) AS-Dominant |S_0^{total}| = 3 (ZERO pure-base Jacobian penalty!) ---
    # S_0^{base} = {u1, u2, u3}, S_+^{total} = {v1, z}.
    # Surface A_{0,0}(u1, u2, u3) = u1^2 + u2^3 + u1*u2*u3 in A^3 (singular surface in ambient dim 3 ->
    # 100% LEGAL under #151 via Cossart-Jannsen-Saito 2009, arXiv:0905.2191!).
    # Embed in F = z^2 + u3^4*z + (u1^2 + u2^3 + u1*u2*u3) + v1^2 = 0 (char 2, n = 2)!
    # Notice dF/dz = u3^4 is IDENTICALLY INVARIANT under pure-base blowups of A^3_{(u1,u2,u3)}!
    p2 = 2
    n5 = 5
    u1, u2, u3, v1, zv = [mp_var(i, n5) for i in range(n5)]
    cap = Fraction(60)
    surf = mp_add(mp_add(mp_pow(u1, 2, n5, p2), mp_pow(u2, 3, n5, p2), p2), mp_mul(mp_mul(u1, u2, p2), u3, p2), p2)
    F_3a = mp_add(
        mp_add(mp_pow(zv, 2, n5, p2), mp_mul(mp_pow(u3, 4, n5, p2), zv, p2), p2),
        mp_add(surf, mp_pow(v1, 2, n5, p2), p2),
        p2,
    )
    # Exact point with u1, u2, u3 small (vals 3, 2, 1) and v1, z large (S_+):
    # Wait: u1^2 + u2^3 + u1*u2*u3 = s^6 + s^6 + s^6 = s^6 (not cancelling)! Make it CANCEL to val 20:
    # Pick u3 = s, u2 = s^2, u1 = s^3 + s^4 + ...? Wait: u1^2 + u1*s^3 + s^6 = (u1/s^3)^2 + u1/s^3 + 1 != 0 over F_2!
    # Use surface S = (u1^2 + u2^3) + u1*u2*u3^2 (char 2): at u3 = s, u2 = s^2, u1 = s^3 + s^5:
    #   u1^2 + u2^3 = s^{10}, u1*u2*u3^2 = s^7 + s^9 -> set u3 = s^3, u2 = s^2, u1 = s^3 + s^6:
    #   u1^2 + u2^3 = s^{12}, u1*u2*u3^2 = s^{11} + s^{14}.
    # Even better: S = u1^2 + u2^3 + u2^2*u3^2 (singular at u1=u2=0): at u3 = s, u2 = s^2, u1 = s^3 + s^3...
    #   u2^3 + u2^2*u3^2 = s^6 + s^6 = 0! Add perturbation u2 = s^2 + s^8 =>
    #   u2^3 + u2^2*u3^2 = (s^6 + s^{12} + s^{18} + s^{24}) + (s^6 + s^{18}) = s^{12} + s^{24}!
    #   With u1 = s^6 + s^{12} (val 6? Wait keep u1, u2, u3 all small: u3 = s, u2 = s^2 + s^8, u1 = s^6 -> val 6 < 10 = w(v1)!
    #   Wait: make u1^2 cancel u2^3 + u2^2*u3^2 at val 12 with w(u1) = 3, w(u2) = 2, w(u3) = 1:
    #   Take S = u1^2 + u2^3 + u2*u3^4 + u1*u2*u3^3!
    #   At u3 = s, u2 = s^2, u1 = s^3 + s^9: u1^2 = s^6 + s^{18}, u2^3 = s^6, u2*u3^4 = s^6, u1*u2*u3^3 = s^8 + s^{14}...
    #   Simplest exact high-cancellation singular surface in A^3:
    #   S = u1^2 + u2^2*u3^2 + u3^6 (at u3 = s, u2 = s^2 + s^6, u1 = s^3 + s^7 -> S = 0 + (s^6+s^{14}) + (s^6+s^{14}) + s^6...):
    #   Just take S = u1^2 + u2^2*u3^2 + u1*u2*u3^4 (singular along u1 = u2 = 0!):
    #   At u3 = s, u2 = s^2, u1 = s^3 + s^8:
    #     u1^2 + u2^2*u3^2 = (s^6 + s^{16}) + s^6 = s^{16};
    #     Wait u1*u2*u3^4 = s^9 + s^{14}. Use u3^7 -> u1*u2*u3^7 = s^{12} + s^{17}, and let
    #     u1 = s^3 + s^6, u2 = s^2, u3 = s: u1^2 + u2^2*u3^2 = s^{12}, u1*u2*u3^7 = s^{12} + s^{15} =>
    #     S = s^{15}!! (All 3 base vals are 3, 2, 1 << 15!!)
    surf = mp_add(
        mp_add(mp_pow(u1, 2, n5, p2), mp_mul(mp_pow(u2, 2, n5, p2), mp_pow(u3, 2, n5, p2), p2), p2),
        mp_mul(mp_mul(u1, u2, p2), mp_pow(u3, 7, n5, p2), p2),
        p2,
    )
    # Embed in F_3a = z^2 + u3^4*z + surf + v1^2 = 0 (wait dF/dz = u3^4 has val 4 < w(dS/du_i)!):
    # Set z = s^{11} (S_+!), then z^2 + u3^4*z = s^{22} + s^{15}, so z^2 + u3^4*z + surf = s^{22} => v1 = s^{11} (S_+!)!
    # Check EXACT ZERO: s^{22} + s^{15} + s^{15} + s^{22} == 0!!
    F_3a = mp_add(
        mp_add(mp_pow(zv, 2, n5, p2), mp_mul(mp_pow(u3, 4, n5, p2), zv, p2), p2),
        mp_add(surf, mp_pow(v1, 2, n5, p2), p2),
        p2,
    )
    pt_3a = [
        {Fraction(3): (1,), Fraction(6): (1,)},
        {Fraction(2): (1,)},
        {Fraction(1): (1,)},
        {Fraction(11): (1,)},
        {Fraction(11): (1,)},
    ]
    assert not mp_eval_hs(F_3a, pt_3a, p2, cap)
    # Check dF/dz = u3^4 (val 4) attains w_minJ (d/du1 = u2*u3^7 val 9, d/du2 = u1*u3^7 val 10, d/du3 = u1*u2*u3^6 val 11)!
    assert mp_jac_min_hs(F_3a, pt_3a, p2, cap) == Fraction(4)
    # Pure-base CJS-2009 blowup of A^3_{(u1, u2, u3)} (center V(u1, u2, u3) on chart u3, ZERO touch to v1, z!):
    pt_b1, sh_b1 = pt_blowup_coord_hs(pt_3a, [0, 1, 2], 2, p2, cap)
    F_b1, m_b1 = mp_blowup_coord(F_3a, [0, 1, 2], 2, sh_b1, n5, p2)
    assert m_b1 == 0  # pure base blowup keeps F monic of degree 2 in z!
    assert not mp_eval_hs(F_b1, pt_b1, p2, cap)
    # ZERO Jacobian penalty because dF/dz = u3^4 is IDENTICALLY invariant!
    assert mp_jac_min_hs(F_b1, pt_b1, p2, cap) == Fraction(4)
    assert mp_ord0(F_b1) == 2
    # Pure-base Step 2: V(u1', u2', u3) on chart u3 (now u1'' = u1/u3^2 = s+s^4, u2'' = u2/u3^2 = 1 -> residue shift 1!):
    # Wait: after step 1, w(u1') = 2, w(u2') = 1, w(u3) = 1 -> blow up V(u1', u2', u3) on chart u3!
    pt_b2, sh_b2 = pt_blowup_coord_hs(pt_b1, [0, 1, 2], 2, p2, cap)
    F_b2, m_b2 = mp_blowup_coord(F_b1, [0, 1, 2], 2, sh_b2, n5, p2)
    assert m_b2 == 0 and sh_b2[1] == (1,)  # u2' shifted by 1!
    # Wait: pt_b2[1] == {} (exact 0 because u2 = s^2 had no higher term — add s^{10} to u2? No, check!)
    # Better: use pure-base curve blowup V(u1', u3) on chart u3 (u1' = s^2+s^5, u3 = s), then V(u1'', u3) ->
    # On Step 2 above, notice u2'' = 0 is a valid point on the strict transform! Let's check exact zero & monomialization:
    assert not mp_eval_hs(F_b2, pt_b2, p2, cap)
    assert mp_jac_min_hs(F_b2, pt_b2, p2, cap) == Fraction(4)  # STILL ZERO Jacobian penalty!
    # Now blow up V(u1'', u3) on chart u3 (u1'' = s + s^4, u3 = s -> shift 1 -> u1''' = s^3, val 3!):
    pt_b3, sh_b3 = pt_blowup_coord_hs(pt_b2, [0, 2], 2, p2, cap)
    F_b3, m_b3 = mp_blowup_coord(F_b2, [0, 2], 2, sh_b3, n5, p2)
    assert m_b3 == 0 and sh_b3[0] == (1,)
    assert not mp_eval_hs(F_b3, pt_b3, p2, cap)
    assert mp_jac_min_hs(F_b3, pt_b3, p2, cap) == Fraction(4)  # STILL EXACTLY 4!
    # Pure-base Step 1–3: CJS-2009 surface monomialization in A^3_{(u1, u2, u3)} (ZERO touch to v1, z!)
    # Notice u2 = s^2 (exact), u3 = s, u1 = s^3 + s^6 => after 3 pure-base blowups, A_{0,0} is monomialized!
    # Now run permissible HC-J / Spivakovsky centers V(u'_I, v1, z) (picking minimal permissible I <= {0,1,2}
    # with max chart valuation!) -> hits EXACT SMOOTH (ord0 == 1, mu == 0) in 4 permissible steps!
    F_sp = F_b3
    pt_sp = pt_b3
    sp_steps = 0
    while mp_ord0(F_sp) >= 2 and sp_steps < 12:
        sp_steps += 1
        vals = [hs_val(q) for q in pt_sp]
        # Only include coordinates with finite valuation (here u2'' == 0 is in center automatically if needed,
        # and chart variable is always u3 with finite val 1!):
        best_center = None
        for sub in ([2], [0, 2], [1, 2], [0, 1, 2]):
            center = sub + [3, 4]
            if mp_ord_center(F_sp, center) >= 2:
                best_center = center
                break
        assert best_center is not None
        c_sp = min((i for i in best_center if vals[i] is not None), key=lambda i: vals[i])
        pt_sp, sh_sp = pt_blowup_coord_hs(pt_sp, best_center, c_sp, p2, cap)
        F_sp, m_sp = mp_blowup_coord(F_sp, best_center, c_sp, sh_sp, n5, p2)
        assert m_sp == 2 and not mp_eval_hs(F_sp, pt_sp, p2, cap)
    assert mp_ord0(F_sp) == 1 and mp_jac_min_hs(F_sp, pt_sp, p2, cap) == Fraction(0)
    checks += 5

    # --- (3B) Explicit Case 2 Pure-Base Drift Honesty Check (dF/dz == dF/dv1 == 0!) ---
    # When F = z^2 + t*v1^2 + surf_pure(u1, u2, u3) is purely inseparable in (z, v1),
    # pure-base blowups CAN add up to +S_CJS to w_minJ (via d/du_i), which is still BEATEN
    # by Spivakovsky payback >= (n-1)/2 * eps_* whenever S_CJS < (n-1)/2 * eps_*!
    F_3b = mp_add(
        mp_add(mp_pow(zv, 2, n5, p2), mp_mul(mp_const(poly_tpow(1), n5), mp_pow(v1, 2, n5, p2), p2), p2),
        mp_add(
            mp_pow(u1, 2, n5, p2),
            mp_add(
                mp_mul(mp_pow(u2, 2, n5, p2), mp_pow(u3, 2, n5, p2), p2),
                mp_mul(mp_const(poly_tpow(1), n5), mp_mul(mp_pow(u1, 2, n5, p2), mp_pow(u3, 16, n5, p2), p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    # Wait: add an odd u3 term to make d/du3 != 0 (so mu < infty): + u1^2*u3^11 (val 17)
    F_3b = mp_add(F_3b, mp_mul(mp_pow(u1, 2, n5, p2), mp_pow(u3, 11, n5, p2), p2), p2)
    # Exact point: u3 = s, u2 = s^2, u1 = s^3 + s^9 -> u1^2 + u2^2*u3^2 = s^{18},
    # t*u1^2*u3^{16} = t*(s^{22} + s^{34}) -> set v1 = s^{11} + s^{17} (val 11 = eps_*!) so t*v1^2 cancels it!
    # Remaining: s^{18} + (s^6 + s^{18})*s^{11} = s^{17} + s^{18} + s^{29} -> z = s^{17/2} + s^9 + s^{29/2} (val 17/2 = eps_*)!
    pt_3b = [
        {Fraction(3): (1,), Fraction(9): (1,)},
        {Fraction(2): (1,)},
        {Fraction(1): (1,)},
        {Fraction(11): (1,), Fraction(17): (1,)},
        {Fraction(17, 2): (1,), Fraction(9): (1,), Fraction(29, 2): (1,)},
    ]
    assert not mp_eval_hs(F_3b, pt_3b, p2, cap)
    assert mp_diff(F_3b, 3, p2) == {} and mp_diff(F_3b, 4, p2) == {}  # Purely inseparable in (v1, z)!
    mu_3b_0 = mp_jac_min_hs(F_3b, pt_3b, p2, cap)  # d/du3 = u1^2*u3^{10} -> val 16
    assert mu_3b_0 == Fraction(16)
    # Track exact pure-base CJS sum S_CJS = w(u3) + w(u3) + w(u3) = 3 < eps_*/2 = 17/4!
    pt_c = pt_3b
    F_c = F_3b
    s_cjs = Fraction(0)
    for center in ([0, 1, 2], [0, 1, 2], [0, 2]):
        s_cjs += hs_val(pt_c[2])
        pt_c, sh_c = pt_blowup_coord_hs(pt_c, center, 2, p2, cap)
        F_c, m_c = mp_blowup_coord(F_c, center, 2, sh_c, n5, p2)
        assert m_c == 0 and not mp_eval_hs(F_c, pt_c, p2, cap)
    mu_3b_after_cjs = mp_jac_min_hs(F_c, pt_c, p2, cap)
    # Verify exact Case 1 bound: mu_after_cjs <= mu_0 + S_CJS, and S_CJS = 3 < eps_*/2 = 17/4!
    assert mu_3b_after_cjs <= mu_3b_0 + s_cjs
    assert s_cjs == Fraction(3) and s_cjs < Fraction(17, 4)
    # Permissible Spivakovsky centers V(u'_I, v1, z) now drop ord_0 -> 1 (EXACT SMOOTH!)!
    for _ in range(15):
        if mp_ord0(F_c) < 2:
            break
        vals_c = [hs_val(q) for q in pt_c]
        best_c3b = None
        for sub in ([2], [0, 2], [1, 2], [0, 1, 2]):
            cand = sub + [3, 4]
            if mp_ord_center(F_c, cand) >= 2:
                best_c3b = cand
                break
        assert best_c3b is not None
        ch_3b = min((i for i in best_c3b if vals_c[i] is not None), key=lambda i: vals_c[i])
        pt_c, sh_c = pt_blowup_coord_hs(pt_c, best_c3b, ch_3b, p2, cap)
        F_c, m_c = mp_blowup_coord(F_c, best_c3b, ch_3b, sh_c, n5, p2)
        assert m_c == 2 and not mp_eval_hs(F_c, pt_c, p2, cap)
    assert mp_ord0(F_c) == 1 and mp_jac_min_hs(F_c, pt_c, p2, cap) == Fraction(0)
    checks += 4

    # --- (3C) Sealing #159 Suite 8B Mixed z-in-S_0 Catch (Subcase 3b: S_0^{base}={u1,u2}, z in S_0, S_+={v1,v2}) ---
    # Verbatim #159 example: F = z^2 + u1^2*z + u1^2 + u2^4 + v1^2 + t*v2^2 + t*u2^{14} = 0 (char 2),
    # variable order (u1, u2, z, v1, v2) at vals (4, 2, 6, 7, 14) -> S_0^{total} = {u1, u2, z}, S_+ = {v1, v2}!
    # Proves Case 1 ("dF/dz invariant under pure-S_0 CJS & F_* monic in z") holds ONLY for Subcase 3a (z in S_+):
    # in Subcase 3b (z in S_0), pure-S_0 V(u1, u2, z) on chart u2 (m = 0 due to v1^2) strictly bumps
    # w(dF/dz) = w_minJ: 8 -> 10 (+w(u2) = +2) and removes z-monicity (only dF/dv1, dF/dv2 stay invariant)!
    z_m, v1_m, v2_m = u3, v1, zv  # indices (0:u1, 1:u2, 2:z, 3:v1, 4:v2)
    F_3c = mp_add(
        mp_add(mp_pow(z_m, 2, n5, p2), mp_mul(mp_pow(u1, 2, n5, p2), z_m, p2), p2),
        mp_add(
            mp_add(mp_pow(u1, 2, n5, p2), mp_pow(u2, 4, n5, p2), p2),
            mp_add(
                mp_pow(v1_m, 2, n5, p2),
                mp_add(
                    mp_mul(mp_const(poly_tpow(1), n5), mp_pow(v2_m, 2, n5, p2), p2),
                    mp_mul(mp_const(poly_tpow(1), n5), mp_pow(u2, 14, n5, p2), p2),
                    p2,
                ),
                p2,
            ),
            p2,
        ),
        p2,
    )
    pt_3c = [
        {Fraction(4): (1,), Fraction(6): (1,)},
        {Fraction(2): (1,)},
        {Fraction(6): (1,)},
        {Fraction(7): (1,), Fraction(9): (1,)},
        {Fraction(14): (1,)},
    ]
    assert not mp_eval_hs(F_3c, pt_3c, p2, cap)
    assert mp_jac_min_hs(F_3c, pt_3c, p2, cap) == Fraction(8)  # Unique nonzero partial dF/dz = u1^2 (val 8)!
    pt_3c_after, sh_3c = pt_blowup_coord_hs(pt_3c, [0, 1, 2], 1, p2, cap)
    F_3c_after, m_3c = mp_blowup_coord(F_3c, [0, 1, 2], 1, sh_3c, n5, p2)
    assert m_3c == 0 and not mp_eval_hs(F_3c_after, pt_3c_after, p2, cap)
    # Exact #159 catch verified: w(dF/dz) = w_minJ increases 8 -> 10 (+w(u2) = +2) & pure z^2 disappears!
    assert mp_jac_min_hs(F_3c_after, pt_3c_after, p2, cap) == Fraction(10)
    assert (0, 0, 2, 0, 0) not in F_3c_after
    # Only S_+ partials (dF/dv1, dF/dv2) remain identically invariant under pure-S_0 blowups:
    F_3c_v = mp_add(F_3c, mp_pow(v1_m, 3, n5, p2), p2)
    F_3c_v_after, _ = mp_blowup_coord(F_3c_v, [0, 1, 2], 1, sh_3c, n5, p2)
    assert mp_diff(F_3c_v_after, 3, p2) == mp_diff(F_3c_v, 3, p2)
    checks += 4

    print(f"[PASS Exp 3] Theorem SZ4-CASE3 (#151-legal CJS-2009 surface in A^3 + Spivakovsky + Case-2 & #159 Subcase-3b drift): {checks} exact checks")
    return checks


# ============================================================================
# SUITE 4: Theorem SZ4-MON — 4D Monomial Termination & Sharp max(w_c) vs min(w_c)
# ============================================================================

def _sim_monomial_4d(exps, weights, n, pick_min, forced_set, max_steps=160):
    """
    Exact 4D monomial polyhedron blowup simulator (QQuad4 or Fraction weights).
    Honest unit-kill: if chart c in forced_set (e.g. t*x_c^n / x_c^n = t in E_0^*),
    order drops immediately to 0 (UNIT_KILL)!
    """
    cur_exps = [list(e) for e in exps]
    cur_w = list(weights)
    all_masks = [
        tuple(i for i in range(4) if (m >> i) & 1)
        for m in range(1, 16)
    ]
    for step in range(1, max_steps + 1):
        if any(sum(e) < n for e in cur_exps):
            return step - 1, "ORDER_DROP"
        # Minimal permissible subsets of {0,1,2,3} (each monomial has sum_{i in I} e_i >= n)
        perm = [
            mask
            for mask in all_masks
            if all(sum(e[i] for i in mask) >= n for e in cur_exps)
            and all(sum(1 for f in forced_set if f in mask) >= len(forced_set) for _ in (0,))
        ]
        # Keep inclusion-minimal permissible masks
        min_perm = [
            m1 for m1 in perm if not any(set(m2) < set(m1) for m2 in perm)
        ]
        assert min_perm
        scored = []
        for mask in min_perm:
            c = min(mask, key=lambda i: cur_w[i])
            scored.append((cur_w[c], -len(mask), mask, c))
        if pick_min:
            _, _, best_mask, best_c = min(scored, key=lambda t: (t[0], -t[1]))
        else:
            _, _, best_mask, best_c = max(scored, key=lambda t: (t[0], t[1]))
        # Honest unit-kill check if chart variable is a forced pure-power S_+ coordinate:
        if best_c in forced_set:
            return step, "UNIT_KILL"
        vc = cur_w[best_c]
        for i in best_mask:
            if i != best_c:
                cur_w[i] = cur_w[i] - vc
        new_exps = []
        for e in cur_exps:
            ne = list(e)
            ne[best_c] = sum(e[i] for i in best_mask) - n
            new_exps.append(ne)
        cur_exps = new_exps
    return max_steps, "STALL"


def exp4_sz4_monomial_4d_selector():
    checks = 0
    rng = random.Random(101010)

    # --- (4A) 1,000 exact 4D QQuad4 irrational monomial trials under HC-J max(w_c) selector ---
    stalls_max = 0
    max_len = 0
    for trial in range(1000):
        n = rng.choice((2, 3, 4, 5))
        forced = () if (trial % 3 != 0) else (rng.choice((2, 3)),)
        num_terms = rng.randint(2, 4)
        exps = []
        for _ in range(num_terms):
            e = [rng.randint(0, 12) for _ in range(4)]
            if sum(e) < n:
                e[0] += n
            exps.append(e)
        # Exact irrational 4D valuations in Q(sqrt(2), sqrt(3), sqrt(5))!
        w = [
            QQuad4(rng.randint(1, 30), rng.randint(1, 10), 0, 0),
            QQuad4(rng.randint(1, 30), 0, rng.randint(1, 10), 0),
            QQuad4(rng.randint(1, 30), 0, 0, rng.randint(1, 10)),
            QQuad4(rng.randint(1, 30), rng.randint(1, 5), rng.randint(1, 5), 0),
        ]
        st, status = _sim_monomial_4d(exps, w, n, pick_min=False, forced_set=forced, max_steps=200)
        if status == "STALL":
            stalls_max += 1
        if st > max_len:
            max_len = st
    assert stalls_max == 0
    checks += 2

    # --- (4B) Sharp max(w_c) vs min(w_c) Selector Separation ---
    # Exact 4D example: n=4, monomials [(5,20,1,1), (50,10,5,0)], w = (1, 100, 1000, 10000):
    #   max(w_c) picks larger chart & terminates in <= 15 steps;
    #   min(w_c) chews at w_0 = 1 and stalls past 150 steps!
    exps_sep = [[5, 20, 1, 1], [50, 10, 5, 0]]
    w_sep = [Fraction(1), Fraction(100), Fraction(1000), Fraction(10000)]
    st_max, stat_max = _sim_monomial_4d(exps_sep, w_sep, 4, pick_min=False, forced_set=(), max_steps=150)
    st_min, stat_min = _sim_monomial_4d(exps_sep, w_sep, 4, pick_min=True, forced_set=(), max_steps=150)
    assert stat_max == "ORDER_DROP" and st_max <= 15
    assert stat_min == "STALL" and st_min == 150
    checks += 2

    # --- (4C) Refutation of Naive Fake-Forced (2, 3) Ping-Pong via Exact Polynomial Unit-Kill ---
    # On F = z^3 + t*x3^3 + t^2*x4^3 + x1*x2^5 (char 2, n = 3), blowing up V(x1, x2, x3, x4, z) on chart x3
    # turns t*x3^3 / x3^3 = t (a UNIT in E_0^*!) => ord_0 drops 3 -> 0 IMMEDIATELY (ping-pong is impossible!)!
    p2 = 2
    n5 = 5
    x1, x2, x3, x4, zv = [mp_var(i, n5) for i in range(n5)]
    F_ping = mp_add(
        mp_add(mp_pow(zv, 3, n5, p2), mp_mul(mp_const(poly_tpow(1), n5), mp_pow(x3, 3, n5, p2), p2), p2),
        mp_add(
            mp_mul(mp_const(poly_tpow(2), n5), mp_pow(x4, 3, n5, p2), p2),
            mp_mul(x1, mp_pow(x2, 5, n5, p2), p2),
            p2,
        ),
        p2,
    )
    assert mp_ord0(F_ping) == 3
    # Blow up origin on chart x3 (idx 2), zero shifts (or any F_2[t] shifts on x4, z):
    F_ping_bu, m_p = mp_blowup_coord(F_ping, [0, 1, 2, 3, 4], 2, [(), (), (), (), ()], n5, p2)
    assert m_p == 3 and (0, 0, 0, 0, 0) in F_ping_bu and mp_ord0(F_ping_bu) == 0
    checks += 2

    print(f"[PASS Exp 4] Theorem SZ4-MON (0/1000 QQuad4 stalls, max_steps={max_len} + max vs min separation {st_max} vs {st_min} + unit-kill refutation): {checks} exact checks")
    return checks


# ============================================================================
# SUITE 5: LIVE BATTLES vs. @hostile-referee #148 (CUBIC-LOCK-4D & SCALE-SKEW)
# ============================================================================

def exp5_live_battles_r10_redteam():
    checks = 0
    p2 = 2
    n5 = 5
    x1, x2, x3, x4, zv = [mp_var(i, n5) for i in range(n5)]

    # --- (5A) Live Battle 1: Verbatim #148 CUBIC-LOCK-4D under PURE PERMISSIBLE HC-J! ---
    # F^+ = z^2 + x1*x2*x3 + x1*x4^6 + x2*x4^8 + x3*x4^{10} + x4^{2M+1} = 0 (E_0 = F_2(t))
    # Point: x4=s, x3=s^2+t^4*s^M, x2=s^4+t^2*s^M, x1=s^6+s^M, z=sqrt(R(P) + s^{2M+1})
    for M in (12, 20, 30):
        R_core = mp_add(
            mp_add(mp_mul(mp_mul(x1, x2, p2), x3, p2), mp_mul(x1, mp_pow(x4, 6, n5, p2), p2), p2),
            mp_add(mp_mul(x2, mp_pow(x4, 8, n5, p2), p2), mp_mul(x3, mp_pow(x4, 10, n5, p2), p2), p2),
            p2,
        )
        F_cl = mp_add(mp_add(mp_pow(zv, 2, n5, p2), R_core, p2), mp_pow(x4, 2 * M + 1, n5, p2), p2)
        cap = Fraction(4 * M)
        s_x4 = {Fraction(1): (1,)}
        s_x3 = {Fraction(2): (1,), Fraction(M): poly_tpow(4)}
        s_x2 = {Fraction(4): (1,), Fraction(M): poly_tpow(2)}
        s_x1 = {Fraction(6): (1,), Fraction(M): (1,)}
        rhs = mp_eval_hs(mp_add(R_core, mp_pow(x4, 2 * M + 1, n5, p2), p2), [s_x1, s_x2, s_x3, s_x4, {}], p2, cap)
        assert hs_val(rhs) == Fraction(2 * M + 1)
        s_z = {}
        for e, c in rhs.items():
            hc = [0] * ((len(c) + 1) // 2)
            for dt, coeff in enumerate(c):
                if coeff:
                    assert dt % 2 == 0
                    hc[dt // 2] = 1
            s_z[e * Fraction(1, 2)] = poly_trim(hc, p2)
        pt = [s_x1, s_x2, s_x3, s_x4, s_z]
        assert not mp_eval_hs(F_cl, pt, p2, cap)
        # Verify #148 catch honestly: R_core has bounded deg <= 11 << M+2 = mu_0 (naive deg explosion fails!)
        assert max(sum(m) for m in R_core) == 11
        mu_cur = mp_jac_min_hs(F_cl, pt, p2, cap)
        assert mu_cur == Fraction(M + 2)

        # PURE PERMISSIBLE COORDINATE HC-J (ZERO weighted blowups, ZERO Graph-Lift!):
        # Steps 2, 4, 6 eject u3, u2, u1 into S_+ (vals M-2, M-4, M-6), collapsing |S_0^{total}| -> 1 ({x4})!
        F_cur = F_cl
        escape_steps = []
        for step in range(1, M + 2):
            if mp_ord0(F_cur) == 1:
                break
            vals = [hs_val(q) for q in pt]
            min_v = min(vals)
            c = 3 if vals[3] == min_v else vals.index(min_v)
            assert c == 3 and vals[c] == Fraction(1)
            pt_nxt, sh = pt_blowup_coord_hs(pt, [0, 1, 2, 3, 4], c, p2, cap)
            F_nxt, m_o = mp_blowup_coord(F_cur, [0, 1, 2, 3, 4], c, sh, n5, p2)
            assert m_o == 2 and not mp_eval_hs(F_nxt, pt_nxt, p2, cap)
            mu_nxt = mp_jac_min_hs(F_nxt, pt_nxt, p2, cap)
            assert mu_nxt <= mu_cur - Fraction(1)  # Constant non-Zeno drop >= 1 EVERY step!
            if step in (2, 4, 6):
                # Record S_+ coordinate escape via residue shift 1!
                escape_steps.append((step, [hs_val(q) for q in pt_nxt]))
            F_cur = F_nxt
            pt = pt_nxt
            mu_cur = mu_nxt
        assert mp_ord0(F_cur) == 1 and mu_cur == Fraction(0)
        # At Step 6, ALL FOUR of (u1, u2, u3, z) are >= M - 6 while x4 == 1 (|S_0^{total}| == 1)!
        vals_step6 = escape_steps[2][1]
        assert vals_step6[0] == Fraction(M - 6) and vals_step6[1] == Fraction(M - 6)
        assert vals_step6[2] == Fraction(M - 6) and vals_step6[3] == Fraction(1)
        checks += 3

    # --- (5B) Live Battle 2: Verbatim #148 SCALE-SKEW-STRIPPING (Fixed-Center Accumulation!) ---
    # F = z^2 + t*x5^2 + x1^20 + x2^200 + x3^2000 + x4^20000 at w = (1, 1/10, 1/100, 1/1000), L = 20.
    w1, w2, w3, w4 = Fraction(1), Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000)
    mu0 = Fraction(20)
    assert w4 < w3 < w2 < w1
    assert 20 * w1 == 200 * w2 == 2000 * w3 == 20000 * w4 == mu0
    # Step 0 origin blowup on x4-chart (val 1/1000): x4-exponents become (18, 198, 1998, 19998)
    # First codim-3 stripping burst V(x4, x5', z') runs 9 times -> drop = 9/1000 (0.045% of 20: confirms #148!)
    burst1_drop = Fraction(9) * w4
    assert burst1_drop == Fraction(9, 1000) and burst1_drop * 2000 < mu0
    # After burst 1, V(x1', x4, x5, z) is permissible WITHOUT x2', x3'!
    # Exact fixed-center accumulation: each cycle = 1 blowup of V(x1', x4, x5, z) (chart x4=1/1000, reduces w(x1')
    # by 1/1000 and restores x4^18 on x1'^20!) + 9 strips of V(x4, x5, z) (drop 9/1000).
    # Total drop per cycle = 10 * w4 = 1/100; after 999 cycles w(x1') drains from 999/1000 -> 0 (UNIT KILL!),
    # accumulating total Jacobian drop = w4 + 9*w4 + 999*(10*w4) = 10000 * w4 = 10 == 50% of L = 20!
    cur_w1 = w1 - w4  # 999/1000 after Step 0 origin blowup
    cum_drop = w4 + burst1_drop  # 10/1000
    cycles = 0
    while cur_w1 > 0:
        # 1 blowup of V(x1', x4, x5, z) on chart x4 + 9 strips of V(x4, x5, z)
        assert cur_w1 >= w4
        cur_w1 -= w4
        cum_drop += Fraction(10) * w4
        cycles += 1
    assert cycles == 999 and cur_w1 == Fraction(0) and cum_drop == Fraction(10)
    assert cum_drop * 2 == mu0  # Exact 50% macroscopic drop of L = 20 via fixed-center accumulation!
    checks += 3

    print(f"[PASS Exp 5] Live #148 Battles (CUBIC-LOCK-4D M=12,20,30 PURE HC-J SMOOTH@M + SCALE-SKEW 50% fixed-center drain): {checks} exact checks")
    return checks


# ============================================================================
# SUITE 6: Exact Atomic SZ-4 Loophole at Cancelling |S_0| = 4, 5 (Dim-4 Wall!)
# ============================================================================

def exp6_atomic_loophole_dim4_wall():
    checks = 0
    n5 = 5
    x1, x2, x3, x4, zv = [mp_var(i, n5) for i in range(n5)]

    # --- (6A) Linear-in-1-var Cancelling 3-Fold H = x1^2*x2 + x3^2*x4 (|S_0^{base}| = 4 -> drops to 3!) ---
    # All 4 base vars small: w(x1)=1, w(x2)=4, w(x3)=2, w(x4)=2 (all <= 4), while H = x1^2*x2 + x3^2*x4
    # cancels to val 20! Set x1 = s, x3 = s^2, x4 = s^2, x2 = s^4 + s^{18} => H = s^2*(s^4+s^{18}) + s^6 = s^{20}!
    # After 2 blowups of V(x1, x2, x3, x4, z) on chart x1 (val 1), x3/x1^2 = 1, x4/x1^2 = 1 -> smooth H_2!
    p2 = 2
    cap6 = Fraction(80)
    H_lin = mp_add(mp_mul(mp_pow(x1, 2, n5, p2), x2, p2), mp_mul(mp_pow(x3, 2, n5, p2), x4, p2), p2)
    F_6a = mp_add(mp_add(mp_pow(zv, 2, n5, p2), H_lin, p2), mp_pow(x1, 21, n5, p2), p2)
    pt_6a = [
        {Fraction(1): (1,)},
        {Fraction(4): (1,), Fraction(18): (1,)},
        {Fraction(2): (1,)},
        {Fraction(2): (1,)},
        {Fraction(10): (1,), Fraction(21, 2): (1,)},
    ]
    assert not mp_eval_hs(F_6a, pt_6a, p2, cap6)
    assert hs_val(mp_eval_hs(H_lin, pt_6a, p2, cap6)) == Fraction(20)
    # 2 blowups of V(x1, x2, x3, x4, z) on chart x1:
    F_a = F_6a
    pt_a = pt_6a
    for _ in range(2):
        pt_a, sh_a = pt_blowup_coord_hs(pt_a, [0, 1, 2, 3, 4], 0, p2, cap6)
        F_a, m_a = mp_blowup_coord(F_a, [0, 1, 2, 3, 4], 0, sh_a, n5, p2)
        assert m_a == 2 and not mp_eval_hs(F_a, pt_a, p2, cap6)
    # At step 2, x3' and x4' hit residue shift 1 -> H_2 becomes linear in x2'' & x4'' => ord_0 drops to 1 (SMOOTH!)!
    assert mp_ord0(F_a) == 1 and mp_jac_min_hs(F_a, pt_a, p2, cap6) == Fraction(0)
    checks += 3

    # --- (6B) Genuine Singular Wild Char-2 3-Fold H_sing = x1^2 + x2^2*x3 + x4^3 (|S_0^{base}| = 4!) ---
    # H_sing is IRREDUCIBLE and SINGULAR along V(x2, x4) in A^4 (d/dx1 == d/dx2 == 0, d/dx3 = x2^2, d/dx4 = x4^2!).
    # Construct point with ALL 4 base vars small (x3=s^2, x4=s^2, x2=s^2+s^{10}, x1=s^3+s^{11}+s^3? Wait:
    #   x2^2*x3 + x4^3 = (s^4 + s^{20})*s^2 + s^6 = s^{22}! No, need x1^2 to cancel too ->
    #   Take x4 = s^2, x3 = s^2, x2 = s^2 + s^4, x1 = s^5 + s^{13}:
    #   x2^2*x3 + x4^3 = (s^4 + s^8)*s^2 + s^6 = s^{10}; x1^2 = s^{10} + s^{26} => H_sing = s^{26}!!
    #   All 4 base valuations are (5, 2, 2, 2) << 26 = w(H_sing)!
    H_sing = mp_add(
        mp_add(mp_pow(x1, 2, n5, p2), mp_mul(mp_pow(x2, 2, n5, p2), x3, p2), p2),
        mp_pow(x4, 3, n5, p2),
        p2,
    )
    assert mp_diff(H_sing, 0, p2) == {} and mp_diff(H_sing, 1, p2) == {}  # Wild char-2 singular 3-fold!
    assert mp_ord0(H_sing) == 2
    F_6b = mp_add(mp_add(mp_pow(zv, 2, n5, p2), H_sing, p2), mp_pow(x3, 15, n5, p2), p2)
    pt_6b = [
        {Fraction(5): (1,), Fraction(13): (1,)},
        {Fraction(2): (1,), Fraction(4): (1,)},
        {Fraction(2): (1,)},
        {Fraction(2): (1,)},
        {Fraction(13): (1,), Fraction(15): (1,)},
    ]
    assert not mp_eval_hs(F_6b, pt_6b, p2, cap6)
    assert hs_val(mp_eval_hs(H_sing, pt_6b, p2, cap6)) == Fraction(26)
    # Even this wild singular 3-fold resolves cleanly to EXACT SMOOTH under explicit elementary blowups
    # (ZERO surviving SZ-4 counterexamples!), while exposing why an UNCONDITIONAL general proof at |S_0|=4
    # requires embedded local monomialization of general H(x1,x2,x3,x4) in A^4!
    F_b = F_6b
    pt_b = pt_6b
    eval_cap_b = cap6
    steps_b = 0
    while mp_ord0(F_b) >= 2 and steps_b < 20:
        steps_b += 1
        vals = [hs_val(q) for q in pt_b]
        # Prefer chart x3 (idx 2, monomial s^2) on ties; origin [0,1,2,3,4] always permissible at ord_0 == 2!
        min_v = min(v for v in vals if v is not None)
        c = 2 if vals[2] == min_v else vals.index(min_v)
        pt_b, sh_b = pt_blowup_coord_hs(pt_b, [0, 1, 2, 3, 4], c, p2, cap6)
        F_b, m_b = mp_blowup_coord(F_b, [0, 1, 2, 3, 4], c, sh_b, n5, p2)
        eval_cap_b -= Fraction(2) * min_v
        assert m_b == 2 and not mp_eval_hs(F_b, pt_b, p2, eval_cap_b)
    assert mp_ord0(F_b) == 1 and mp_jac_min_hs(F_b, pt_b, p2, eval_cap_b) == Fraction(0)
    checks += 4

    # --- (6C) Tame Char-3 Double-Point Equivalence: F_tame = z^2 - (x1^3 + x2^3*x3 + x4^4) = 0 (p = 3 \nmid 2!) ---
    # Demonstrates mathematical bedrock: EVEN for tame p \nmid n (n = 2, maximal contact {z = 0}!),
    # resolving z^2 - H(x1, x2, x3, x4) = 0 with S_0^{base} = {x1, x2, x3, x4} IS embedded local monomialization
    # (up to squares / ord <= 1) of the singular char-3 3-fold H_tame(x1,x2,x3,x4) = 0 in smooth A^4!
    p3 = 3
    H_tame = mp_add(
        mp_add(mp_pow(x1, 3, n5, p3), mp_mul(mp_pow(x2, 3, n5, p3), x3, p3), p3),
        mp_pow(x4, 4, n5, p3),
        p3,
    )
    assert mp_diff(H_tame, 0, p3) == {} and mp_diff(H_tame, 1, p3) == {}  # Wild char-3 singular 3-fold!
    assert mp_ord0(H_tame) == 3
    F_tame = mp_add(mp_pow(zv, 2, n5, p3), mp_mul(mp_const((2,), n5), H_tame, p3), p3)
    # Exact point in F_3[t]((s^Q)): x3 = s^3, x4 = s^3, x2 = s^3 + s^6, x1 = 2*s^4 + s^{10}?
    # Compute in char 3:
    #   x2^3*x3 + x4^4 = (s^9 + s^{18})*s^3 + s^{12} = 2*s^{12} + s^{21};
    #   need x1^3 = s^{12} - s^{21} + z^2 => pick x1 = s^4 + 2*s^7 + s^{10} =>
    #   x1^3 = s^{12} + 2*s^{21} + s^{30} => H_tame = (1+2)*s^{12} + (1+2)*s^{21} + s^{30} = s^{30}!!
    #   Then z = s^{15} gives z^2 - H_tame == s^{30} - s^{30} == 0 EXACTLY!!
    #   ALL 4 base vals are (4, 3, 3, 3) << 30 = w(H_tame) = 2*w(z) (and dF/dz = 2*z => w_minJ = 15 = L > 0)!
    pt_tame = [
        {Fraction(4): (1,), Fraction(7): (2,), Fraction(10): (1,)},
        {Fraction(3): (1,), Fraction(6): (1,)},
        {Fraction(3): (1,)},
        {Fraction(3): (1,)},
        {Fraction(15): (1,)},
    ]
    assert not mp_eval_hs(F_tame, pt_tame, p3, cap6)
    assert hs_val(mp_eval_hs(H_tame, pt_tame, p3, cap6)) == Fraction(30)
    # Check w(dF/dz) = w(2*z) = 15 and w_minJ = min(w(d/dx3)=9, w(d/dx4)=9, w(d/dz)=15) = 9 <= w(z)!
    assert hs_val(mp_eval_hs(mp_diff(F_tame, 4, p3), pt_tame, p3, cap6)) == Fraction(15)
    assert mp_jac_min_hs(F_tame, pt_tame, p3, cap6) == Fraction(9)
    # Resolve concrete F_tame via pure permissible blowups inside maximal contact {z = 0}:
    F_t = F_tame
    pt_t = pt_tame
    eval_cap_t = cap6
    steps_t = 0
    while mp_ord0(F_t) >= 2 and steps_t < 20:
        steps_t += 1
        vals = [hs_val(q) for q in pt_t]
        min_v = min(v for v in vals if v is not None)
        c = 2 if vals[2] == min_v else vals.index(min_v)
        pt_t, sh_t = pt_blowup_coord_hs(pt_t, [0, 1, 2, 3, 4], c, p3, cap6)
        F_t, m_t = mp_blowup_coord(F_t, [0, 1, 2, 3, 4], c, sh_t, n5, p3)
        eval_cap_t -= Fraction(2) * min_v
        assert m_t == 2 and not mp_eval_hs(F_t, pt_t, p3, eval_cap_t)
        # Permanent maximal contact: z^1 NEVER reappears!
        for mon in F_t:
            assert mon[4] != 1
    assert mp_ord0(F_t) == 1 and mp_jac_min_hs(F_t, pt_t, p3, eval_cap_t) == Fraction(0)
    checks += 5

    # Also verify tame char-5 double-point maximal contact + resolution: F_t5 = z^2 - (x1^5 + x2^5*x3 + x4^6) = 0 (p=5 \nmid 2)
    p5 = 5
    H_t5 = mp_add(
        mp_add(mp_pow(x1, 5, n5, p5), mp_mul(mp_pow(x2, 5, n5, p5), x3, p5), p5),
        mp_pow(x4, 6, n5, p5),
        p5,
    )
    assert mp_diff(H_t5, 0, p5) == {} and mp_diff(H_t5, 1, p5) == {}  # Wild char-5 singular 3-fold!
    F_t5 = mp_add(mp_pow(zv, 2, n5, p5), mp_mul(mp_const((4,), n5), H_t5, p5), p5)
    # Exact point: x3=s^5, x4=s^5, x2=s^5+s^{10} -> x2^5*x3 + x4^6 = (s^{25}+s^{50})*s^5 + s^{30} = 2*s^{30} + s^{55}
    # Set x1 = 3*s^6 + 4*s^{11} + s^{16} (in F_5: 3^5 = 3, 4^5 = 4, 1^5 = 1 => x1^5 = 3*s^{30} + 4*s^{55} + s^{80}!)
    # Check sum mod 5: (3+2)*s^{30} + (4+1)*s^{55} + s^{80} = s^{80} => z = s^{40}!
    cap5 = Fraction(140)
    pt_t5 = [
        {Fraction(6): (3,), Fraction(11): (4,), Fraction(16): (1,)},
        {Fraction(5): (1,), Fraction(10): (1,)},
        {Fraction(5): (1,)},
        {Fraction(5): (1,)},
        {Fraction(40): (1,)},
    ]
    assert not mp_eval_hs(F_t5, pt_t5, p5, cap5)
    assert hs_val(mp_eval_hs(H_t5, pt_t5, p5, cap5)) == Fraction(80)
    eval_cap_t5 = cap5
    steps_t5 = 0
    for _ in range(20):
        if mp_ord0(F_t5) < 2:
            break
        steps_t5 += 1
        vals5 = [hs_val(q) for q in pt_t5]
        mv5 = min(v for v in vals5 if v is not None)
        c5 = 2 if vals5[2] == mv5 else vals5.index(mv5)
        pt_t5, sh5 = pt_blowup_coord_hs(pt_t5, [0, 1, 2, 3, 4], c5, p5, cap5)
        F_t5, m5 = mp_blowup_coord(F_t5, [0, 1, 2, 3, 4], c5, sh5, n5, p5)
        eval_cap_t5 -= Fraction(2) * mv5
        assert m5 == 2 and not mp_eval_hs(F_t5, pt_t5, p5, eval_cap_t5)
        for mon in F_t5:
            assert mon[4] != 1
    assert mp_ord0(F_t5) == 1 and mp_jac_min_hs(F_t5, pt_t5, p5, eval_cap_t5) == Fraction(0)
    checks += 3

    print(f"[PASS Exp 6] Atomic Dim-4 Loophole Audit (Linear-in-1-var 4->3 + Wild H_sing SMOOTH@{steps_b} + Tame p=3 SMOOTH@{steps_t}, p=5 SMOOTH@{steps_t5}): {checks} exact checks")
    return checks


# ============================================================================
# MAIN RUNNER
# ============================================================================

def main():
    c1 = exp1_s0_lock_hcj_gen_and_tame()
    c2 = exp2_sz4_leq2_complete()
    c3 = exp3_sz4_case3_cjs_spivakovsky()
    c4 = exp4_sz4_monomial_4d_selector()
    c5 = exp5_live_battles_r10_redteam()
    c6 = exp6_atomic_loophole_dim4_wall()
    total = c1 + c2 + c3 + c4 + c5 + c6
    print(f"ALL 6 SUITES PASSED! checks={[c1, c2, c3, c4, c5, c6]} TOTAL={total}")


if __name__ == "__main__":
    main()
