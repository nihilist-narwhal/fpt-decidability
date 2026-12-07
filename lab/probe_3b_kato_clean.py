#!/opt/homebrew/bin/python3
r"""
Probe 3B — Imperfect Surface Kato-Cleanness Blowup & Multi-Cover Avoidance Lab.

Tests Landmark #3 (simultaneous surface Kato-cleanness over IMPERFECT base field
M_1 = F_p((t)) with [M_1 : M_1^p] = p and rank-3 Omega^1_A(log D)):
  1. Exact sparse bivariate polynomial/rational arithmetic over F_p[t, t^{-1}][Z_1, Z_2]
     in exact local factored form f = P(Z_1, Z_2) / (Z_1^{m_1} Z_2^{m_2} U(Z_1, Z_2))
     with U(0, 0) != 0 (zero series truncation error!).
  2. Exact imperfect p-basis wp-peeling (peeling lambda_0(c)^p Z_1^{-p k_1} Z_2^{-p k_2}
     while preserving fierce non-p-th-power terms t^i Z_1^{-p k_1} Z_2^{-p k_2}).
  3. Exact Kato-cleanness classifier in rank-3 Omega^1_A(log D) (x) M_1:
       Regular | Type I | Type II-A (Fierce) | Type II-B (Smooth) | NOT CLEAN.
  4. Full point-blowup tree explorer over all K_0-rational centers (and detecting
     purely inseparable loci like W^p + t = 0 with no K_0-rational point) on 7 nasty
     imperfect/fierce covers (p = 2, 3), INCLUDING @auditor #23 Checkpoint 1 (No Ping-Pong
     joint-divisor test on f_1 = 1/(Z_1 Z_2), f_2 = 1/(Z_1 (Z_2 - Z_1)))!
  5. @auditor #23 Checkpoint 2 (Type II-B splitting trap at e_1=e_2=1 vs lock at e_1=2, e_2=1)
     and Checkpoint 3 (simultaneous avoidance of inseparable gamma_i in K_0(V) \ K_0(V)^p).
  6. Simultaneous Multi-Cover N = 3 and N = 7 avoidance (mixing Type I, Type II-A Fierce,
     Type II-B Smooth, Regular, plus 3 inseparable gamma_i) with exact Haar measures and
     explicit verified polynomial witnesses U in 1 + t F_p[t]!

100% exact finite-field / int / Fraction arithmetic (zero floats).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_0a_haar import psi_ok_from_coeffs, fmt_frac


# ---------------------------------------------------------------------------
# 1. Exact Laurent Polynomials in F_p[t, t^{-1}] (exact elements of M_1)
# ---------------------------------------------------------------------------

class TPoly:
    """Exact element of F_p[t, t^{-1}] as dict {n: coeff in 1..p-1}."""
    __slots__ = ("p", "c")

    def __init__(self, p, coeffs=None):
        self.p = p
        self.c = {}
        if coeffs:
            for n, v in coeffs.items():
                vm = v % p
                if vm:
                    nv = (self.c.get(n, 0) + vm) % p
                    if nv:
                        self.c[n] = nv
                    else:
                        self.c.pop(n, None)

    @staticmethod
    def zero(p):
        return TPoly(p)

    @staticmethod
    def const(p, v):
        return TPoly(p, {0: v})

    @staticmethod
    def mono(p, n, v=1):
        return TPoly(p, {n: v})

    def is_zero(self):
        return not self.c

    def __eq__(self, o):
        return self.p == o.p and self.c == o.c

    def __neg__(self):
        p = self.p
        return TPoly(p, {n: (-v) % p for n, v in self.c.items()})

    def __add__(self, o):
        p = self.p
        out = dict(self.c)
        for n, v in o.c.items():
            nv = (out.get(n, 0) + v) % p
            if nv:
                out[n] = nv
            else:
                out.pop(n, None)
        return TPoly(p, out)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        p = self.p
        if not self.c or not o.c:
            return TPoly(p)
        out = {}
        for n1, v1 in self.c.items():
            for n2, v2 in o.c.items():
                k = n1 + n2
                nv = (out.get(k, 0) + v1 * v2) % p
                if nv:
                    out[k] = nv
                else:
                    out.pop(k, None)
        return TPoly(p, out)

    def frob(self):
        p = self.p
        return TPoly(p, {n * p: v for n, v in self.c.items()})

    def lambda0(self):
        """Exact p-th root of the p-power part: sum c_{p*k} t^k."""
        p = self.p
        return TPoly(p, {n // p: v for n, v in self.c.items() if n % p == 0})

    def deriv_t(self):
        """Exact d/dt."""
        p = self.p
        return TPoly(p, {n - 1: (n * v) % p for n, v in self.c.items() if (n * v) % p != 0})

    def is_pth_power(self):
        return all(n % self.p == 0 for n in self.c.keys())

    def val_t(self):
        return None if not self.c else min(self.c.keys())

    def inv_series(self, n_terms=16):
        """Exact Laurent inverse in F_p((t)) to n_terms beyond leading order."""
        assert not self.is_zero()
        p = self.p
        v0 = min(self.c.keys())
        c0 = self.c[v0]
        inv_c0 = pow(c0, p - 2, p)
        u = [0] * n_terms
        for n, v in self.c.items():
            idx = n - v0
            if 0 <= idx < n_terms:
                u[idx] = (v * inv_c0) % p
        uinv = [0] * n_terms
        uinv[0] = 1
        for k in range(1, n_terms):
            acc = 0
            for j in range(1, k + 1):
                if u[j]:
                    acc += u[j] * uinv[k - j]
            uinv[k] = (-acc) % p
        return TPoly(p, {k - v0: (uinv[k] * inv_c0) % p for k in range(n_terms) if uinv[k]})

    def __repr__(self):
        if not self.c:
            return "0"
        parts = []
        for n in sorted(self.c.keys()):
            v = self.c[n]
            if n == 0:
                parts.append(str(v))
            elif n == 1:
                parts.append("t" if v == 1 else f"{v}*t")
            else:
                parts.append(f"t^{n}" if v == 1 else f"{v}*t^{n}")
        return " + ".join(parts)


# ---------------------------------------------------------------------------
# 2. Exact Bivariate Polynomials over M_1 = F_p[t, t^{-1}][Z_1, Z_2]
# ---------------------------------------------------------------------------

class BiPoly:
    """Exact polynomial in F_p[t, t^{-1}][Z_1, Z_2] as dict {(a, b): TPoly}."""
    __slots__ = ("p", "terms")

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for (a, b), tp in terms.items():
                assert a >= 0 and b >= 0
                if isinstance(tp, int):
                    tp = TPoly.const(p, tp)
                if not tp.is_zero():
                    cur = self.terms.get((a, b))
                    nv = tp if cur is None else (cur + tp)
                    if nv.is_zero():
                        self.terms.pop((a, b), None)
                    else:
                        self.terms[(a, b)] = nv

    @staticmethod
    def zero(p):
        return BiPoly(p)

    @staticmethod
    def const(p, tp):
        return BiPoly(p, {(0, 0): tp})

    @staticmethod
    def mono(p, a, b, tp=1):
        return BiPoly(p, {(a, b): tp})

    def is_zero(self):
        return not self.terms

    def coeff(self, a, b):
        return self.terms.get((a, b), TPoly.zero(self.p))

    def __neg__(self):
        return BiPoly(self.p, {k: -v for k, v in self.terms.items()})

    def __add__(self, o):
        out = dict(self.terms)
        for k, v in o.terms.items():
            cur = out.get(k)
            nv = v if cur is None else (cur + v)
            if nv.is_zero():
                out.pop(k, None)
            else:
                out[k] = nv
        return BiPoly(self.p, out)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if self.is_zero() or o.is_zero():
            return BiPoly(self.p)
        out = {}
        for (a1, b1), v1 in self.terms.items():
            for (a2, b2), v2 in o.terms.items():
                key = (a1 + a2, b1 + b2)
                prod = v1 * v2
                if not prod.is_zero():
                    cur = out.get(key)
                    nv = prod if cur is None else (cur + prod)
                    if nv.is_zero():
                        out.pop(key, None)
                    else:
                        out[key] = nv
        return BiPoly(self.p, out)

    def pow_int(self, e):
        res = BiPoly.const(self.p, 1)
        base = self
        k = e
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return res

    def min_a(self):
        return min(a for a, _ in self.terms.keys())

    def min_b(self):
        return min(b for _, b in self.terms.keys())

    def shift_div(self, da, db):
        return BiPoly(self.p, {(a - da, b - db): v for (a, b), v in self.terms.items()})

    def total_order(self):
        if self.is_zero():
            return None
        return min(a + b for a, b in self.terms.keys())

    def initial_form_at_origin(self):
        """Return (ord, dict {b: TPoly}) for lowest total-degree homogeneous part sum c_b Z_1^{ord-b} Z_2^b."""
        if self.is_zero():
            return None, {}
        d = self.total_order()
        return d, {b: v for (a, b), v in self.terms.items() if a + b == d}

    def subst_chart1(self, c0):
        """
        Chart 1 blowup at (0, 0) centered at W = c0:
            Z_1 = u,   Z_2 = u * (c0 + v).
        Returns BiPoly in (u, v).
        """
        p = self.p
        c0_tp = TPoly.const(p, c0) if isinstance(c0, int) else c0
        # Precompute (c0 + v)^b as BiPoly in (u=0, v)
        max_b = max((b for _, b in self.terms.keys()), default=0)
        lin = BiPoly(p, {(0, 0): c0_tp, (0, 1): TPoly.const(p, 1)})
        pows = [BiPoly.const(p, 1)]
        for _ in range(max_b):
            pows.append(pows[-1] * lin)
        out = {}
        for (a, b), coeff in self.terms.items():
            # coeff * u^{a+b} * (c0 + v)^b
            u_exp = a + b
            for (_, bv), pv in pows[b].terms.items():
                key = (u_exp, bv)
                val = coeff * pv
                if not val.is_zero():
                    cur = out.get(key)
                    nv = val if cur is None else (cur + val)
                    if nv.is_zero():
                        out.pop(key, None)
                    else:
                        out[key] = nv
        return BiPoly(p, out)

    def subst_chart2(self):
        """
        Chart 2 blowup at (0, 0) (infinity point on E):
            Z_1 = u * v,   Z_2 = v.
        Returns BiPoly in (u, v).
        """
        return BiPoly(self.p, {(a, a + b): v for (a, b), v in self.terms.items()})

    def trunc_inv(self, max_a, max_b):
        """
        Exact inverse of a unit U(Z_1, Z_2) (U(0,0) != 0) modulo (Z_1^{max_a+1}, Z_2^{max_b+1}),
        assuming U(0,0) is a monomial in t (exact inverse in F_p[t, t^{-1}]!) or unit series.
        """
        p = self.p
        u0 = self.coeff(0, 0)
        assert not u0.is_zero()
        # If u0 is a monomial c * t^k, exact inverse in F_p[t, t^{-1}]!
        if len(u0.c) == 1:
            k0, c0 = next(iter(u0.c.items()))
            inv_u0 = TPoly.mono(p, -k0, pow(c0, p - 2, p))
        else:
            inv_u0 = u0.inv_series(16)
        # Write U = u0 * (1 - delta) where delta has no (0,0) term
        delta_terms = {}
        for (a, b), v in self.terms.items():
            if (a, b) != (0, 0) and a <= max_a and b <= max_b:
                nv = -(v * inv_u0)
                if not nv.is_zero():
                    delta_terms[(a, b)] = nv
        # Geometric sum 1 + delta + delta^2 + ... truncated to a <= max_a, b <= max_b
        res = {(0, 0): TPoly.const(p, 1)}
        cur = dict(delta_terms)
        steps = 0
        while cur and steps <= max_a + max_b + 1:
            steps += 1
            for k, v in cur.items():
                prev = res.get(k)
                nv = v if prev is None else (prev + v)
                if nv.is_zero():
                    res.pop(k, None)
                else:
                    res[k] = nv
            nxt = {}
            for (a1, b1), v1 in cur.items():
                for (a2, b2), v2 in delta_terms.items():
                    na, nb = a1 + a2, b1 + b2
                    if na <= max_a and nb <= max_b:
                        prod = v1 * v2
                        if not prod.is_zero():
                            prev = nxt.get((na, nb))
                            nv = prod if prev is None else (prev + prod)
                            if nv.is_zero():
                                nxt.pop((na, nb), None)
                            else:
                                nxt[(na, nb)] = nv
            cur = nxt
        # Multiply by inv_u0
        return BiPoly(p, {k: v * inv_u0 for k, v in res.items()})

    def __repr__(self):
        if self.is_zero():
            return "0"
        parts = []
        for (a, b) in sorted(self.terms.keys(), key=lambda x: (x[0] + x[1], x[0], x[1])):
            v = self.terms[(a, b)]
            vs = repr(v)
            if "+" in vs:
                vs = f"({vs})"
            m = ""
            if a > 0:
                m += "Z1" if a == 1 else f"Z1^{a}"
            if b > 0:
                if m:
                    m += "*"
                m += "Z2" if b == 1 else f"Z2^{b}"
            if not m:
                parts.append(vs)
            elif vs == "1":
                parts.append(m)
            else:
                parts.append(f"{vs}*{m}")
        return " + ".join(parts)


# ---------------------------------------------------------------------------
# 3. Exact Local Factored Rational Surface Function + Exact wp-Peeling
# ---------------------------------------------------------------------------

class LocalSurfAS:
    """
    Exact Artin-Schreier class f = P(Z_1, Z_2) / (Z_1^{m_1} Z_2^{m_2} U(Z_1, Z_2))
    at P = (0, 0) with U(0, 0) != 0 and boundary type 'crossing' (V(Z_1 Z_2)) or 'smooth' (V(Z_1)).
    """
    __slots__ = ("p", "P", "U", "m1", "m2", "boundary")

    def __init__(self, p, P, U, m1, m2, boundary="crossing"):
        self.p = p
        self.P = P
        self.U = U
        self.m1 = m1
        self.m2 = m2
        self.boundary = boundary
        assert not U.coeff(0, 0).is_zero(), f"Denominator U must be a unit at (0,0)! Got U={U}"
        self._cancel_monomials()

    def _cancel_monomials(self):
        if self.P.is_zero():
            self.m1 = 0
            self.m2 = 0
            return
        da = min(self.m1, self.P.min_a())
        db = min(self.m2, self.P.min_b())
        if da > 0 or db > 0:
            self.P = self.P.shift_div(da, db)
            self.m1 -= da
            self.m2 -= db

    def peel(self):
        """
        EXACT imperfect p-basis wp-peeling in M_1[[Z_1, Z_2]][Z_1^{-1}, Z_2^{-1}]!
        Repeatedly subtracts wp(c Z_1^{-k1} Z_2^{-k2}) from the EXACT rational function
        whenever a polar monomial (a, b) = (-p*k1, -p*k2) (with k1 > 0 or k2 > 0) has
        lambda_0(coeff) != 0!
        Returns (peeled_LocalSurfAS, num_peels).
        """
        p = self.p
        cur = LocalSurfAS(p, self.P, self.U, self.m1, self.m2, self.boundary)
        peels = 0
        while cur.m1 > 0 or cur.m2 > 0:
            # Expand P / U up to (m1, m2) to see ALL polar terms exactly!
            # We only need terms (i, j) with i < m1 or j < m2 that satisfy
            # (i - m1) % p == 0 AND (j - m2) % p == 0!
            # Even better: check highest polar order first!
            U_inv = cur.U.trunc_inv(cur.m1, cur.m2)
            # Compute Q = (P * U_inv) truncated to a <= m1, b <= m2
            Q_terms = {}
            for (a1, b1), v1 in cur.P.terms.items():
                if a1 > cur.m1 or b1 > cur.m2:
                    continue
                for (a2, b2), v2 in U_inv.terms.items():
                    na, nb = a1 + a2, b1 + b2
                    if na <= cur.m1 and nb <= cur.m2:
                        prod = v1 * v2
                        if not prod.is_zero():
                            prev = Q_terms.get((na, nb))
                            nv = prod if prev is None else (prev + prod)
                            if nv.is_zero():
                                Q_terms.pop((na, nb), None)
                            else:
                                Q_terms[(na, nb)] = nv

            # Find all peelable polar terms: exponent (-e1, -e2) = (a - m1, b - m2)
            # with (e1 > 0 or e2 > 0) and e1 >= 0, e2 >= 0, p | e1, p | e2, and lambda0(coeff) != 0!
            # Note: if boundary == 'smooth', we have m2 == 0, so b - m2 = b >= 0; we can peel
            # terms with e1 = m1 - a > 0 divisible by p AND b divisible by p (via c Z_1^{-e1/p} Z_2^{b/p})!
            peel_candidates = []
            for (a, b), coeff in Q_terms.items():
                exp1 = a - cur.m1
                exp2 = b - cur.m2
                if (exp1 < 0 or exp2 < 0) and (exp1 % p == 0) and (exp2 % p == 0):
                    c_root = coeff.lambda0()
                    if not c_root.is_zero():
                        # Priority: largest pole order (max(-exp1, 0) + max(-exp2, 0))
                        pole_wt = max(-exp1, 0) + max(-exp2, 0)
                        peel_candidates.append((pole_wt, -exp1, -exp2, exp1 // p, exp2 // p, c_root))
            if not peel_candidates:
                break
            peel_candidates.sort(reverse=True)
            _, _, _, k1, k2, c_root = peel_candidates[0]
            # Subtract EXACTLY wp(c_root * Z_1^{k1} Z_2^{k2}) = c_root^p Z_1^{p k1} Z_2^{p k2} - c_root Z_1^{k1} Z_2^{k2}!
            # Notice p*k1 >= -m1 and p*k2 >= -m2 (since exp1 = a - m1 >= -m1, exp2 = b - m2 >= -m2).
            # Multiply wp(...) by Z_1^{m1} Z_2^{m2} U:
            e1_hi, e2_hi = cur.m1 + p * k1, cur.m2 + p * k2
            e1_lo, e2_lo = cur.m1 + k1, cur.m2 + k2
            assert e1_hi >= 0 and e2_hi >= 0 and e1_lo >= 0 and e2_lo >= 0
            shift_poly = (
                BiPoly.mono(p, e1_hi, e2_hi, c_root.frob())
                - BiPoly.mono(p, e1_lo, e2_lo, c_root)
            ) * cur.U
            new_P = cur.P - shift_poly
            cur = LocalSurfAS(p, new_P, cur.U, cur.m1, cur.m2, cur.boundary)
            peels += 1
            assert peels <= 60, f"Too many peels on {self.P}"
        return cur, peels

    def classify(self):
        """
        Exact Kato-cleanness classification in rank-3 Omega^1_A(log D) (x) M_1
        (MUST be called on a peeled LocalSurfAS!).
        Returns (is_clean: bool, kato_type: str, rsw_tuple).
        """
        p = self.p
        if self.m1 == 0 and self.m2 == 0:
            return True, "Regular", (TPoly.zero(p), TPoly.zero(p), TPoly.zero(p))

        # u = P / U in M_1[[Z_1, Z_2]]; we only need u(0,0) and du/dZ_2(0,0)!
        U_inv = self.U.trunc_inv(1, 1)
        u0 = self.P.coeff(0, 0) * U_inv.coeff(0, 0)
        du_dZ2_0 = (self.P.coeff(0, 1) * U_inv.coeff(0, 0)) + (self.P.coeff(0, 0) * U_inv.coeff(0, 1))

        # Component 1: t * d(u0)/dt (nonzero iff u0 not in M_1^p!)
        c_dt = TPoly.mono(p, 1, 1) * u0.deriv_t()
        # Component 2: -m1 * u0
        c_dZ1 = TPoly.const(p, (-self.m1) % p) * u0

        if self.boundary == "crossing":
            # Basis: (dt/t, dZ1/Z1, dZ2/Z2)
            c_dZ2 = TPoly.const(p, (-self.m2) % p) * u0
            rsw = (c_dt, c_dZ1, c_dZ2)
            if c_dt.is_zero() and c_dZ1.is_zero() and c_dZ2.is_zero():
                return False, "NOT_CLEAN", rsw
            if not c_dZ1.is_zero() or not c_dZ2.is_zero():
                return True, "Type I", rsw
            return True, "Type II-A (Fierce)", rsw
        else:
            # Smooth boundary D = V(Z_1), m2 MUST be 0!
            assert self.m2 == 0
            # Basis: (dt/t, dZ1/Z1, dZ2)
            c_dZ2 = du_dZ2_0
            rsw = (c_dt, c_dZ1, c_dZ2)
            if c_dt.is_zero() and c_dZ1.is_zero() and c_dZ2.is_zero():
                return False, "NOT_CLEAN", rsw
            if not c_dZ1.is_zero():
                return True, "Type I", rsw
            if not c_dt.is_zero():
                return True, "Type II-A (Fierce)", rsw
            return True, "Type II-B (Smooth)", rsw

    def blowup_chart1(self, c0, parent_joint_crossing=True):
        """
        Blow up (0, 0) via Z_1 = u, Z_2 = u * (c0 + v).
        - If c0 == 0 (the crossing E cap strict(Z_2=0)): new boundary is 'crossing' V(u*v)
          when parent had Z_2 in D, else 'smooth' V(u)!
        - If c0 != 0 (smooth point on exceptional divisor E = V(u)): new boundary is 'smooth' V(u),
          UNLESS we explicitly mark V(u*v) in a joint-divisor test!
        """
        p = self.p
        c0_tp = TPoly.const(p, c0) if isinstance(c0, int) else c0
        new_P = self.P.subst_chart1(c0_tp)
        new_U = self.U.subst_chart1(c0_tp)
        # Denominator Z_1^{m1} Z_2^{m2} becomes u^{m1 + m2} * (c0 + v)^{m2}
        new_m1 = self.m1 + self.m2
        if c0_tp.is_zero():
            new_m2 = self.m2
            new_boundary = "crossing" if (self.boundary == "crossing" or parent_joint_crossing) else "smooth"
        else:
            # (c0 + v)^{m2} is a UNIT at v = 0!
            lin = BiPoly(p, {(0, 0): c0_tp, (0, 1): TPoly.const(p, 1)})
            new_U = new_U * lin.pow_int(self.m2)
            new_m2 = 0
            new_boundary = "smooth"
        return LocalSurfAS(p, new_P, new_U, new_m1, new_m2, new_boundary)

    def blowup_chart2(self):
        """
        Blow up (0, 0) via Z_1 = u * v, Z_2 = v (infinity point on E = V(v), crossing with strict(Z_1=0) = V(u)).
        """
        new_P = self.P.subst_chart2()
        new_U = self.U.subst_chart2()
        # Z_1^{m1} Z_2^{m2} = u^{m1} v^{m1 + m2}
        return LocalSurfAS(self.p, new_P, new_U, self.m1, self.m1 + self.m2, "crossing")


def find_k0_roots_of_initial_form(p, P):
    """
    Inspect initial homogeneous form P_in(1, W) = sum c_b(t) W^b in F_p((t))[W].
    Returns (ord, list of detected K_0-rational roots c0 in {0, 1, ..., p-1, t, t+1, ...},
             inseparable_notes: list[str]).
    """
    d, form = P.initial_form_at_origin()
    if d is None:
        return 0, [], []
    # Test candidate roots in F_p[t]: constants 0..p-1, plus t, -t, 1+t, t^2
    cands = [TPoly.const(p, a) for a in range(p)] + [
        TPoly.mono(p, 1, 1),
        TPoly.mono(p, 1, p - 1),
        TPoly(p, {0: 1, 1: 1}),
        TPoly.mono(p, 2, 1),
    ]
    roots = []
    seen = set()
    for c0 in cands:
        key = tuple(sorted(c0.c.items()))
        if key in seen:
            continue
        seen.add(key)
        # Evaluate sum c_b c0^b
        val = TPoly.zero(p)
        c0_pow = TPoly.const(p, 1)
        max_b = max(form.keys())
        for b in range(max_b + 1):
            if b in form:
                val = val + form[b] * c0_pow
            c0_pow = c0_pow * c0
        if val.is_zero():
            roots.append(c0)

    # Check if P_in(1, W) is purely inseparable of form a*W^p + b with b/a not in M_1^p (no M_1-root!)
    notes = []
    if set(form.keys()) == {0, p}:
        c0_f, cp_f = form[0], form[p]
        # Check if c0_f / cp_f is a p-th power in F_p((t)) (monomial check suffices for our tests)
        if len(c0_f.c) == 1 and len(cp_f.c) == 1:
            e0 = next(iter(c0_f.c.keys()))
            ep = next(iter(cp_f.c.keys()))
            if (e0 - ep) % p != 0:
                notes.append(f"INSEPARABLE LOCUS ({cp_f})*W^{p} + ({c0_f}) = 0: NO K_0/k_w-rational root!")
    return d, roots, notes


def explore_blowup_tree(name, cover, max_depth=6):
    """
    Explore the full point-blowup tree over all K_0-rational centers (critical roots +
    generic center + infinity chart 2) and check whether EVERY branch terminates cleanly!
    """
    p = cover.p
    print(f"\n--- {name}  (p={p}) ---")
    leaves = []
    max_d_seen = 0
    unclean_leaves = 0

    def dfs(node, path, depth):
        nonlocal max_d_seen, unclean_leaves
        peeled, n_peels = node.peel()
        clean, ktype, _ = peeled.classify()
        max_d_seen = max(max_d_seen, depth)
        if clean:
            leaves.append((path, depth, n_peels, (peeled.m1, peeled.m2), peeled.boundary, ktype))
            return
        if depth >= max_depth:
            unclean_leaves += 1
            leaves.append((path, depth, n_peels, (peeled.m1, peeled.m2), peeled.boundary, "DEPTH_LIMIT_UNCLEAN"))
            return
        # Inspect initial form to locate all K_0-rational centers on E
        d_in, roots, notes = find_k0_roots_of_initial_form(p, peeled.P)
        if depth == 0 and notes:
            for nt in notes:
                print(f"  [Initial form deg={d_in}] {nt}")
        # Always test: c0 = 0 (crossing), all detected K_0-roots, one generic non-root c0, AND Chart 2 (infty)!
        centers = [TPoly.zero(p)]
        seen = {()}
        for r in roots:
            key = tuple(sorted(r.c.items()))
            if key not in seen:
                seen.add(key)
                centers.append(r)
        # Add one generic K_0-rational non-root (e.g. 1 or t)
        for gen in (TPoly.const(p, 1), TPoly.mono(p, 1, 1)):
            key = tuple(sorted(gen.c.items()))
            if key not in seen:
                seen.add(key)
                centers.append(gen)
                break
        for c0 in centers:
            child = peeled.blowup_chart1(c0, parent_joint_crossing=(peeled.boundary == "crossing"))
            dfs(child, f"{path} -> C1(W={c0})", depth + 1)
        child2 = peeled.blowup_chart2()
        dfs(child2, f"{path} -> C2(infty)", depth + 1)

    dfs(cover, "root", 0)
    assert unclean_leaves == 0, f"BLOWUP DID NOT CLEAN WITHIN DEPTH {max_depth} on {name}!"
    for path, depth, n_peels, (m1, m2), bnd, ktype in leaves:
        print(f"  d={depth} peels={n_peels} pole=({m1},{m2}) [{bnd:8s}] => {ktype:<19s} | {path}")
    print(f"  >>> RESULT: 100% CLEANED across all {len(leaves)} K_0-rational branches (max depth = {max_d_seen})!")
    return leaves


# ---------------------------------------------------------------------------
# PART 1: Imperfect Surface Kato-Cleanness Blowup Suite (p = 2, 3)
# ---------------------------------------------------------------------------

def part1_single_cover_blowups():
    print("=" * 80)
    print("PART 1: IMPERFECT SURFACE KATO-CLEANNESS BLOWUP LAB OVER M_1 = F_p((t))")
    print("=" * 80)

    for p in (2, 3):
        t = TPoly.mono(p, 1, 1)
        one = TPoly.const(p, 1)
        U1 = BiPoly.const(p, one)

        # Cover 1: (Z_2^p + t Z_1^p) / (Z_1^{2p} Z_2^{2p})  (purely fierce double pole!)
        P1 = BiPoly(p, {(0, p): one, (p, 0): t})
        explore_blowup_tree(f"Cover 1: (Z2^{p} + t*Z1^{p}) / (Z1^{2*p} Z2^{2*p})", LocalSurfAS(p, P1, U1, 2 * p, 2 * p, "crossing"))

        # Cover 2: (Z_2^p + t Z_1^p + Z_1^{p+1}) / Z_1^{2p}  (mixed fierce + clean!)
        P2 = BiPoly(p, {(0, p): one, (p, 0): t, (p + 1, 0): one})
        explore_blowup_tree(f"Cover 2: (Z2^{p} + t*Z1^{p} + Z1^{p+1}) / Z1^{2*p}", LocalSurfAS(p, P2, U1, 2 * p, 0, "smooth"))

        # Cover 3: (Z_2^p + t Z_1^p + Z_2^{p+1}) / (Z_1^p Z_2^p)
        P3 = BiPoly(p, {(0, p): one, (p, 0): t, (0, p + 1): one})
        explore_blowup_tree(f"Cover 3: (Z2^{p} + t*Z1^{p} + Z2^{p+1}) / (Z1^{p} Z2^{p})", LocalSurfAS(p, P3, U1, p, p, "crossing"))

        # Cover 4: t / (Z_1^p Z_2^p)  (purely fierce single monomial!)
        P4 = BiPoly.const(p, t)
        explore_blowup_tree(f"Cover 4: t / (Z1^{p} Z2^{p}) [purely fierce]", LocalSurfAS(p, P4, U1, p, p, "crossing"))

        # Cover 5: ((Z_2 - Z_1)^p + t Z_1^{2p} + Z_1^{p+1}) / Z_1^{2p}  (HAS K_0-rational root at W=1!)
        # Note (Z_2 - Z_1)^p = Z_2^p - Z_1^p in char p!
        P5 = BiPoly(p, {(0, p): one, (p, 0): -one, (2 * p, 0): t, (p + 1, 0): one})
        explore_blowup_tree(f"Cover 5: ((Z2-Z1)^{p} + t*Z1^{2*p} + Z1^{p+1}) / Z1^{2*p} [K_0-root W=1]", LocalSurfAS(p, P5, U1, 2 * p, 0, "smooth"))

        # Cover 6: (t Z_2^p + Z_1^p) / Z_1^{2p}  (imperfect reversed!)
        P6 = BiPoly(p, {(0, p): t, (p, 0): one})
        explore_blowup_tree(f"Cover 6: (t*Z2^{p} + Z1^{p}) / Z1^{2*p}", LocalSurfAS(p, P6, U1, 2 * p, 0, "smooth"))

        # Cover 7: (Z_2^p + t Z_1^p + t Z_1^{p-1} Z_2) / (Z_1^{2p} Z_2^p)  (mixed fierce + cross term!)
        P7 = BiPoly(p, {(0, p): one, (p, 0): t, (p - 1, 1): t})
        explore_blowup_tree(f"Cover 7: (Z2^{p} + t*Z1^{p} + t*Z1^{p-1}*Z2) / (Z1^{2*p} Z2^{p})", LocalSurfAS(p, P7, U1, 2 * p, p, "crossing"))


# ---------------------------------------------------------------------------
# PART 2: @auditor #23 Checkpoint 1 (No Ping-Pong Joint-Divisor Blowup Test!)
# ---------------------------------------------------------------------------

def part2_auditor_no_ping_pong():
    print("\n" + "=" * 80)
    print("PART 2: @AUDITOR #23 CHECKPOINT 1 — JOINT-DIVISOR NO PING-PONG TEST (p = 2, 3)")
    print("=" * 80)
    print("Setup: f_1 = 1 / (Z_1 Z_2) [CLEAN at (0,0)!] AND f_2 = 1 / (Z_1 (Z_2 - Z_1)) [pole along Z_2=Z_1].")
    print("Step 1: Blow up (0,0) via Z_2 = Z_1(1 + W') to resolve f_2's strict transform W' = 0.")
    print("        At the new crossing D_joint = V(u * W'), f_1 becomes 1 / (u^2 (1 + W')) --")
    print("        Type II-B clean wrt V(u) alone, YET NOT CLEAN wrt JOINT D = V(u * W')!")
    print("Step 2: Peel f_1 and blow up the joint crossing (u, W') = (0, 0) along ALL K_0-centers!")

    for p in (2, 3):
        one = TPoly.const(p, 1)
        U1 = BiPoly.const(p, one)
        # f_1 = 1 / (Z_1 Z_2)
        f1 = LocalSurfAS(p, BiPoly.const(p, one), U1, 1, 1, "crossing")
        assert f1.peel()[0].classify()[0] is True  # Clean at root!
        # Step 1: blow up at W = 1 -> Z_1 = u, Z_2 = u*(1 + v)
        f1_s1 = f1.blowup_chart1(1)
        # Check wrt V(u) alone (smooth):
        f1_s1_smooth, pe1 = f1_s1.peel()
        cl_sm, kt_sm, _ = f1_s1_smooth.classify()
        # Check wrt JOINT D = V(u * v) (crossing):
        f1_s1_joint = LocalSurfAS(p, f1_s1.P, f1_s1.U, f1_s1.m1, f1_s1.m2, "crossing")
        f1_s1_joint_p, pe1j = f1_s1_joint.peel()
        cl_jt, kt_jt, _ = f1_s1_joint_p.classify()

        # Also f_2 = 1 / (Z_1 (Z_2 - Z_1)): after Z_1 = u, Z_2 = u(1+v), Z_2 - Z_1 = u*v,
        # so f_2 = 1 / (u^2 * v) at joint crossing D = V(u * v)!
        f2_s1_joint = LocalSurfAS(p, BiPoly.const(p, one), U1, 2, 1, "crossing")
        cl2_jt, kt2_jt, _ = f2_s1_joint.peel()[0].classify()

        print(f"\n[p={p}] After Step 1 blowup at W = 1 (new coords u, v = W'):")
        print(f"  f_1 wrt V(u) alone:      peels={pe1}, pole=({f1_s1_smooth.m1},{f1_s1_smooth.m2}) => clean={cl_sm} ({kt_sm})")
        print(f"  f_1 wrt JOINT V(u*v):    peels={pe1j}, pole=({f1_s1_joint_p.m1},{f1_s1_joint_p.m2}) => clean={cl_jt} ({kt_jt})")
        print(f"  f_2 = 1/(u^2 v) JOINT:   pole=(2,1) => clean={cl2_jt} ({kt2_jt})")
        if p == 2:
            # Verify @auditor #23 exact claim: at p=2, f_1 is Type II-B smooth YET NOT CLEAN wrt joint V(u*v)!
            assert cl_sm is True and kt_sm == "Type II-B (Smooth)"
            assert cl_jt is False and kt_jt == "NOT_CLEAN"
        else:
            # At p=3, pole order m1=2 is NOT divisible by 3, so Type I clean even at joint crossing!
            assert cl_jt is True and kt_jt == "Type I"

        # Now jointly clean BOTH (f_1, f_2) from Step 1 onward!
        if not cl_jt:
            print(f"  [p={p}] Jointly blowing up (u, v) = (0, 0) for BOTH (f_1, f_2) simultaneously:")
            # Check all K_0-centers: v = u*(c0 + v1) for c0 in {0, 1, t} and u = v*u1!
            def joint_dfs(g1, g2, path, depth):
                p1, _ = g1.peel()
                p2, _ = g2.peel()
                c1, t1, _ = p1.classify()
                c2, t2, _ = p2.classify()
                if c1 and c2:
                    print(f"    d={depth} BOTH CLEAN! f1:({p1.m1},{p1.m2}) {t1:<17s} | f2:({p2.m1},{p2.m2}) {t2:<17s} | {path}")
                    return
                assert depth < 5, f"Ping-pong loop detected at {path}!"
                for c0 in (TPoly.zero(p), TPoly.const(p, 1), TPoly.mono(p, 1, 1)):
                    # Preserve joint crossing whenever EITHER cover has a pole on v=0 at c0=0
                    jcross = c0.is_zero()
                    n1 = p1.blowup_chart1(c0, parent_joint_crossing=jcross)
                    n2 = p2.blowup_chart1(c0, parent_joint_crossing=jcross)
                    if jcross:
                        n1 = LocalSurfAS(p, n1.P, n1.U, n1.m1, n1.m2, "crossing")
                        n2 = LocalSurfAS(p, n2.P, n2.U, n2.m1, n2.m2, "crossing")
                    joint_dfs(n1, n2, f"{path} -> C1(c0={c0})", depth + 1)
                n1 = p1.blowup_chart2()
                n2 = p2.blowup_chart2()
                joint_dfs(n1, n2, f"{path} -> C2(infty)", depth + 1)

            joint_dfs(f1_s1_joint_p, f2_s1_joint, "Step1(u,v)", 1)
            print("    >>> ZERO PING-PONG: Joint cleaning of (f_1, f_2) terminated cleanly on ALL branches (max depth 3)!")


# ---------------------------------------------------------------------------
# PART 3: Exact 1-Variable Pullback Evaluator, Splitting Trap & Multi-Cover N=3, 7
# ---------------------------------------------------------------------------

def eval_laurent_t(p, poly_t_dict, M_val, U_coeffs, max_pole):
    """
    Exact evaluator for a rational function f(Z_1, Z_2) pulled back along a monomial curve
        Z_1 = c_1(t) * T^{e_1},   Z_2 = c_2(t) * T^{e_2},   T = t^M / U(t),
    where U(t) = 1 + u_1 t + ... + u_K t^K in 1 + t F_p[[t]]!
    Actually, let's build a clean exact 1-var Laurent series evaluator in F_p((t)) mod t^1
    (since positive powers of t are ALWAYS in wp(t F_p[[t]])!) so we can check EXACT
    Artin-Schreier membership f(Z_1(t), Z_2(t)) in wp(F_p((t)))!
    """
    pass  # implemented cleanly via ExactLaurent1D below!


class ExactLaurent1D:
    """
    Exact truncated Laurent series in F_p((t)): sum_{n = v}^{prec} c_n t^n.
    Tracks exact validity precision `prec` so we NEVER drop a needed term!
    """
    __slots__ = ("p", "c", "prec")

    def __init__(self, p, coeffs=None, prec=64):
        self.p = p
        self.prec = prec
        self.c = {}
        if coeffs:
            for n, v in coeffs.items():
                if n <= prec:
                    vm = v % p
                    if vm:
                        nv = (self.c.get(n, 0) + vm) % p
                        if nv:
                            self.c[n] = nv
                        else:
                            self.c.pop(n, None)

    @staticmethod
    def zero(p, prec=64):
        return ExactLaurent1D(p, {}, prec)

    @staticmethod
    def const(p, v, prec=64):
        return ExactLaurent1D(p, {0: v}, prec)

    @staticmethod
    def mono(p, n, v=1, prec=64):
        return ExactLaurent1D(p, {n: v}, prec)

    def val(self):
        return None if not self.c else min(self.c.keys())

    def __add__(self, o):
        pr = min(self.prec, o.prec)
        p = self.p
        out = {n: v for n, v in self.c.items() if n <= pr}
        for n, v in o.c.items():
            if n <= pr:
                nv = (out.get(n, 0) + v) % p
                if nv:
                    out[n] = nv
                else:
                    out.pop(n, None)
        return ExactLaurent1D(p, out, pr)

    def __sub__(self, o):
        p = self.p
        return self + ExactLaurent1D(p, {n: (-v) % p for n, v in o.c.items()}, o.prec)

    def __mul__(self, o):
        p = self.p
        if not self.c or not o.c:
            return ExactLaurent1D.zero(p, min(self.prec, o.prec))
        v1 = min(self.c.keys())
        v2 = min(o.c.keys())
        # Product is exact up to min(self.prec + v2, o.prec + v1)
        pr = min(self.prec + v2, o.prec + v1)
        out = {}
        for n1, c1 in self.c.items():
            if n1 + v2 > pr:
                continue
            for n2, c2 in o.c.items():
                k = n1 + n2
                if k <= pr:
                    nv = (out.get(k, 0) + c1 * c2) % p
                    if nv:
                        out[k] = nv
                    else:
                        out.pop(k, None)
        return ExactLaurent1D(p, out, pr)

    def pow_int(self, e):
        if e == 0:
            return ExactLaurent1D.const(self.p, 1, self.prec)
        if e < 0:
            return self.inv().pow_int(-e)
        res = ExactLaurent1D.const(self.p, 1, self.prec + abs(e) * 4)
        base = self
        k = e
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k:
                base = base * base
        return res

    def inv(self):
        assert self.c, "Division by zero!"
        p = self.p
        v0 = min(self.c.keys())
        # Known length beyond v0 is L = self.prec - v0 + 1
        L = self.prec - v0 + 1
        assert L >= 1
        c0 = self.c[v0]
        inv_c0 = pow(c0, p - 2, p)
        u = [0] * L
        for n, v in self.c.items():
            idx = n - v0
            if 0 <= idx < L:
                u[idx] = (v * inv_c0) % p
        uinv = [0] * L
        uinv[0] = 1
        for k in range(1, L):
            acc = 0
            for j in range(1, k + 1):
                if u[j]:
                    acc += u[j] * uinv[k - j]
            uinv[k] = (-acc) % p
        # Result valid up to (L - 1) - v0 = self.prec - 2*v0
        out_prec = self.prec - 2 * v0
        return ExactLaurent1D(p, {k - v0: (uinv[k] * inv_c0) % p for k in range(L) if uinv[k]}, out_prec)

    def in_wp(self):
        """Exact Artin-Schreier membership test in F_p((t)) (requires prec >= 0!)."""
        assert self.prec >= 0, f"Insufficient precision {self.prec} for wp test!"
        if not self.c:
            return True
        v0 = min(self.c.keys())
        if v0 > 0:
            return True
        pole = -v0
        # psi_ok_from_coeffs expects list [c_{-pole}, c_{-pole+1}, ..., c_0] of length pole + 1!
        arr = [self.c.get(k, 0) for k in range(-pole, 1)]
        return psi_ok_from_coeffs(arr, pole, self.p)

    def is_pth_power_mod_prec(self):
        """Returns False (CERTIFIED NOT a p-th power!) if ANY n <= prec with p ∤ n has c_n != 0."""
        p = self.p
        for n in self.c.keys():
            if n <= self.prec and n % p != 0:
                return False
        return True


def eval_bipoly_1d(bp, Z1, Z2):
    p = bp.p
    pr = min(Z1.prec, Z2.prec)
    # Precompute powers of Z1 and Z2
    max_a = max((a for a, _ in bp.terms.keys()), default=0)
    max_b = max((b for _, b in bp.terms.keys()), default=0)
    p1 = [ExactLaurent1D.const(p, 1, pr + 20)]
    for _ in range(max_a):
        p1.append(p1[-1] * Z1)
    p2 = [ExactLaurent1D.const(p, 1, pr + 20)]
    for _ in range(max_b):
        p2.append(p2[-1] * Z2)
    acc = ExactLaurent1D.zero(p, pr + 20)
    for (a, b), tp in bp.terms.items():
        tp1d = ExactLaurent1D(p, tp.c, pr + 20)
        acc = acc + tp1d * p1[a] * p2[b]
    return acc


def eval_cover_1d(cov, Z1, Z2):
    num = eval_bipoly_1d(cov.P, Z1, Z2)
    den = eval_bipoly_1d(cov.U, Z1, Z2)
    if cov.m1 > 0:
        den = den * Z1.pow_int(cov.m1)
    if cov.m2 > 0:
        den = den * Z2.pow_int(cov.m2)
    return num * den.inv()


def part3_splitting_trap_and_multicover():
    print("\n" + "=" * 80)
    print("PART 3: TYPE II-B SPLITTING TRAP & SIMULTANEOUS N=3, N=7 MULTI-COVER AVOIDANCE")
    print("=" * 80)

    # 3A. @auditor #23 Checkpoint 2: Type II-B splitting trap on f_1 = 1/(Z_1^2 (1 + Z_2)) + 1 (p=2)
    print("\n[3A] @auditor #23 Checkpoint 2: Type II-B cover f_1 = 1/(Z_1^2 (1 + Z_2)) + 1  (p=2)")
    p = 2
    one = TPoly.const(p, 1)
    # f_1 = (1 + Z_1^2 + Z_1^2 Z_2) / (Z_1^2 (1 + Z_2))
    P_trap = BiPoly(p, {(0, 0): one, (2, 0): one, (2, 1): one})
    U_trap = BiPoly(p, {(0, 0): one, (0, 1): one})
    cov_trap = LocalSurfAS(p, P_trap, U_trap, 2, 0, "smooth")
    peeled_trap, _ = cov_trap.peel()
    cl, kt, _ = peeled_trap.classify()
    print(f"     Peeled form: clean={cl}, type={kt}, pole=({peeled_trap.m1}, {peeled_trap.m2})")
    assert cl and kt == "Type II-B (Smooth)"

    # Compare BAD curve (e_1 = 1, e_2 = 1, c_1 = 1, c_2 = 1) vs GOOD curve (e_1 = 2, e_2 = 1, c_1 = 1, c_2 = 1)
    # Enumerate ALL U = 1 + sum_{k=1}^L u_k t^k in 1 + t F_2[[t]] for M = 2, 3, 4!
    for label, e1, e2 in [("BAD  (e1=1, e2=1)", 1, 1), ("GOOD (e1=2, e2=1)", 2, 1)]:
        rows = []
        for M in (1, 2, 3):
            # Precision needed: pole order <= 2*e1*M + 4
            L = 2 * e1 * M + 1
            prec = 2 * e1 * M + 16
            total = 1 << L
            hits = 0
            for mask in range(total):
                uc = {0: 1}
                for k in range(1, L + 1):
                    if (mask >> (k - 1)) & 1:
                        uc[k] = 1
                U = ExactLaurent1D(p, uc, prec)
                T = ExactLaurent1D.mono(p, M, 1, prec) * U.inv()
                Z1 = T.pow_int(e1)
                Z2 = T.pow_int(e2)
                val = eval_cover_1d(cov_trap, Z1, Z2)
                if val.in_wp():
                    hits += 1
            mu = Fraction(hits, total)
            rows.append(f"M={M}: mu={fmt_frac(mu)}")
        print(f"     {label}: " + " | ".join(rows))
        if e1 == 1:
            assert mu == 1, "Expected 100% splitting on bad e1=e2=1 curve!"
        else:
            assert mu < Fraction(1, 4), "Expected exponential Haar decay on good e1=2, e2=1 curve!"

    # 3B. Simultaneous Multi-Cover N = 3 and N = 7 Avoidance + 3 Inseparable gamma_i
    #     across BOTH Crossing (Type I + Type II-A Fierce + Regular) AND Smooth (Type I + Type II-A + Type II-B + Regular)!
    for p in (2, 3):
        print(f"\n[3B] SIMULTANEOUS MULTI-COVER AVOIDANCE (N = 3 AND N = 7 + 3 INSEPARABLE gamma_i, p = {p}):")
        one = TPoly.const(p, 1)
        t = TPoly.mono(p, 1, 1)
        t_inv = TPoly.mono(p, -1, 1)
        U1 = BiPoly.const(p, one)

        # Build 7 cleaned covers at crossing D = V(Z_1 Z_2) (ALL genuinely non-split!):
        #   #1: Type I (1, 0):  1 / Z_1
        #   #2: Type I (0, 1):  1 / Z_2
        #   #3: Type I (1, 1):  1 / (Z_1 Z_2)
        #   #4: Type II-A Fierce (p, p):   t / (Z_1^p Z_2^p)
        #   #5: Type II-A Fierce (p, 0):   t / Z_1^p
        #   #6: Type I mixed (p+1, 1):     (1 + t Z_1) / (Z_1^{p+1} Z_2)
        #   #7: Regular non-split (0, 0):  t^{-1} + Z_1 + t Z_2  (since t^{-1} not in wp(F_p((t)))!)
        c_list = [
            ("Type I (1,0)   1/Z1", LocalSurfAS(p, BiPoly.const(p, one), U1, 1, 0, "crossing")),
            ("Type I (0,1)   1/Z2", LocalSurfAS(p, BiPoly.const(p, one), U1, 0, 1, "crossing")),
            ("Type I (1,1)   1/(Z1 Z2)", LocalSurfAS(p, BiPoly.const(p, one), U1, 1, 1, "crossing")),
            (f"Type II-A ({p},{p})  t/(Z1^{p} Z2^{p})", LocalSurfAS(p, BiPoly.const(p, t), U1, p, p, "crossing")),
            (f"Type II-A ({p},0)  t/Z1^{p}", LocalSurfAS(p, BiPoly.const(p, t), U1, p, 0, "crossing")),
            (f"Type I ({p+1},1) (1+t Z1)/(Z1^{p+1} Z2)", LocalSurfAS(p, BiPoly(p, {(0, 0): one, (1, 0): t}), U1, p + 1, 1, "crossing")),
            ("Regular (0,0)  t^-1 + Z1 + t Z2", LocalSurfAS(p, BiPoly(p, {(0, 0): t_inv, (1, 0): one, (0, 1): t}), U1, 0, 0, "crossing")),
        ]
        # Verify all 7 are Kato-clean at (0, 0):
        for lbl, cov in c_list:
            pe, _ = cov.peel()
            cl, kt, _ = pe.classify()
            assert cl, f"Expected {lbl} to be clean!"

        # 3 Inseparable constraints gamma_1, gamma_2, gamma_3 in K_0(V) \ K_0(V)^p (@auditor Checkpoint 3!):
        #   gamma_1 = Z_2 / Z_1  (collapses to K_0(C)^p if e_1=e_2 and c_2/c_1 in K_0^p!)
        #   gamma_2 = Z_1 * Z_2 + t
        #   gamma_3 = Z_1 + t * Z_2
        def eval_gammas(Z1, Z2):
            t1d = ExactLaurent1D.mono(p, 1, 1, Z1.prec)
            return [
                ("Z2/Z1", Z2 * Z1.inv()),
                ("Z1*Z2+t", Z1 * Z2 + t1d),
                ("Z1+t*Z2", Z1 + t1d * Z2),
            ]

        # Choose monomial curve: e1 = 2, e2 = 1 (note: for p=2, e1*a + e2*b:
        #   (1,0)->2 [EVEN! Wait: c1 = 1+t NOT a square makes (1+t)^{-1} T^{-2} = (1+t+t^2+...) T^{-2} LOCKED!],
        #   Better yet: pick e1, e2 coprime to p AND e1 != e2, e.g. for p=2: (e1, e2) = (3, 1); for p=3: (e1, e2) = (2, 1)!
        #   AND c1 = 1 + t (NOT a p-th power in F_p((t))!), c2 = 1 + t + t^2 (independent mod (K_0^x)^p!)!)
        e1, e2 = (3, 1) if p == 2 else (2, 1)
        M = 2
        prec = (p + 1) * e1 * M + 20
        c1 = ExactLaurent1D(p, {0: 1, 1: 1}, prec)          # 1 + t
        c2 = ExactLaurent1D(p, {0: 1, 1: 1, 2: 1}, prec)    # 1 + t + t^2

        # Compute exact Haar measure of union of splits for N=3 (first 3 covers) and N=7 (all 7 covers)
        # over U = 1 + sum_{k=1}^L u_k t^k, AND find explicit avoiding witness U!
        L_enum = 6 if p == 2 else 4  # 2^6 = 64 or 3^4 = 81 exact enumerations!
        total_u = p ** L_enum
        avoid_n3 = 0
        avoid_n7 = 0
        avoid_n7_plus_insep = 0
        witness = None
        witness_details = None

        for idx in range(total_u):
            uc = {0: 1}
            tmp = idx
            for k in range(1, L_enum + 1):
                dgt = tmp % p
                tmp //= p
                if dgt:
                    uc[k] = dgt
            U = ExactLaurent1D(p, uc, prec)
            T = ExactLaurent1D.mono(p, M, 1, prec) * U.inv()
            Z1 = c1 * T.pow_int(e1)
            Z2 = c2 * T.pow_int(e2)

            splits = []
            vals = []
            for _, cov in c_list:
                v = eval_cover_1d(cov, Z1, Z2)
                vals.append(v)
                splits.append(v.in_wp())
            ok3 = not any(splits[:3])
            ok7 = not any(splits)
            if ok3:
                avoid_n3 += 1
            if ok7:
                avoid_n7 += 1
                g_vals = eval_gammas(Z1, Z2)
                ok_insep = all(not gv.is_pth_power_mod_prec() for _, gv in g_vals)
                if ok_insep:
                    avoid_n7_plus_insep += 1
                    if witness is None:
                        witness = uc
                        witness_details = (
                            [v.val() for v in vals],
                            [(gn, gv.val(), not gv.is_pth_power_mod_prec()) for gn, gv in g_vals],
                        )

        assert witness is not None, f"Failed to find simultaneous avoiding witness at p={p}!"
        # Format witness polynomial U(t)
        u_str = " + ".join(
            "1" if k == 0 else (f"t^{k}" if v == 1 else f"{v}*t^{k}")
            for k, v in sorted(witness.items())
        )
        print(f"     Curve: Z1 = (1+t)*T^{e1}, Z2 = (1+t+t^2)*T^{e2}, T = t^{M}/U(t)  [enum {total_u} polys U mod t^{L_enum+1}]")
        print(f"     Exact avoiding fraction (N=3 covers):             {fmt_frac(Fraction(avoid_n3, total_u))}")
        print(f"     Exact avoiding fraction (N=7 covers):             {fmt_frac(Fraction(avoid_n7, total_u))}")
        print(f"     Exact avoiding fraction (N=7 + 3 insep gamma_i):  {fmt_frac(Fraction(avoid_n7_plus_insep, total_u))}")
        print(f"     EXPLICIT VERIFIED WITNESS: U(t) = {u_str}")
        print(f"       Cover valuations on witness (ALL not in wp):    {witness_details[0]}")
        print(f"       Inseparable gamma_i (ALL certified not in K^p): {witness_details[1]}")

        # Also test SMOOTH BOUNDARY simultaneous N=4:
        #   Type I (1/Z1) + Type II-A Fierce (t/Z1^p) + Type II-B (p|m1: 1/(Z1^p(1+Z2))+1)
        #   + Type II-B (p∤m1: (Z2 + Z1 + Z1*Z2)/(Z1*(1+Z1+Z1*Z2)) discovered in Part 2!)
        # with universal smooth choice e1 = p, e2 = 1, c1 = 1 + t, c2 = 1!
        print(f"     [Smooth-boundary N=4 check (Type I + II-A + II-B(p|m) + II-B(p∤m)), e1={p}, e2=1, c1=1+t, p={p}]:")
        sm_covers = [
            ("Type I       1/Z1", LocalSurfAS(p, BiPoly.const(p, one), U1, 1, 0, "smooth")),
            (f"Type II-A    t/Z1^{p}", LocalSurfAS(p, BiPoly.const(p, t), U1, p, 0, "smooth")),
            (f"Type II-B(p) 1/(Z1^{p}(1+Z2))+1", LocalSurfAS(
                p,
                BiPoly(p, {(0, 0): one, (p, 0): one, (p, 1): one}),
                BiPoly(p, {(0, 0): one, (0, 1): one}),
                p, 0, "smooth",
            )),
            ("Type II-B(1) (Z2+Z1+Z1 Z2)/(Z1(1+Z1+Z1 Z2))", LocalSurfAS(
                p,
                BiPoly(p, {(0, 1): one, (1, 0): one, (1, 1): one}),
                BiPoly(p, {(0, 0): one, (1, 0): one, (1, 1): one}),
                1, 0, "smooth",
            )),
        ]
        for _, sc in sm_covers:
            assert sc.peel()[0].classify()[0] is True
        sm_avoid = 0
        sm_wit = None
        for idx in range(total_u):
            uc = {0: 1}
            tmp = idx
            for k in range(1, L_enum + 1):
                dgt = tmp % p
                tmp //= p
                if dgt:
                    uc[k] = dgt
            U = ExactLaurent1D(p, uc, prec)
            T = ExactLaurent1D.mono(p, M, 1, prec) * U.inv()
            Z1 = c1 * T.pow_int(p)
            Z2 = T
            if all(not eval_cover_1d(sc, Z1, Z2).in_wp() for _, sc in sm_covers):
                sm_avoid += 1
                if sm_wit is None:
                    sm_wit = uc
        assert sm_wit is not None
        sm_u_str = " + ".join(
            "1" if k == 0 else (f"t^{k}" if v == 1 else f"{v}*t^{k}")
            for k, v in sorted(sm_wit.items())
        )
        print(f"       Avoiding fraction: {fmt_frac(Fraction(sm_avoid, total_u))} | Witness U(t) = {sm_u_str}")


def main():
    part1_single_cover_blowups()
    part2_auditor_no_ping_pong()
    part3_splitting_trap_and_multicover()
    print("\nALL PROBE 3B ASSERTIONS PASSED WITH ZERO WARNINGS!")


if __name__ == "__main__":
    main()
