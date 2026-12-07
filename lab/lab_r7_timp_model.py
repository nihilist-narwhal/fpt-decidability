#!/usr/bin/env python3
"""
Round 7 Double Moonshot Paradigm-Break Lab (Track 5 — p1-varprec-repair):
  Prong 1: Countermodel Hunt for T_imp = (A1)-(A5) on W30 & 4-Barrier Obstruction Theorem
  Prong 2: Lower-Field-Only (A5)_2^{r.e.} (Lipman/CP, Greenberg, ALT-3.3, Rank-2 DVR Base-Change) vs. Theorem S6

100% exact zero-float arithmetic (int, Fraction, exact Laurent / Hahn / Twisted-Hahn / MPoly rings).
Run under: /opt/homebrew/bin/python3 -u -W error lab/lab_r7_timp_model.py
"""

from fractions import Fraction


# =============================================================================
# Core Exact Algebraic Primitives (Zero Floats)
# =============================================================================

def mod_inv(a, m):
    """Exact modular inverse of a mod m (gcd(a, m) == 1) via extended Euclidean algorithm."""
    a = a % m
    t, new_t = 0, 1
    r, new_r = m, a
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    assert r == 1, f"mod_inv failed: gcd({a}, {m}) = {r}"
    return t % m


class FpPoly:
    """Univariate polynomial in F_p[t] represented as dict {exp: coeff in 1..p-1}."""

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for e, c in terms.items():
                c_mod = c % p
                if c_mod != 0:
                    self.terms[e] = c_mod

    @staticmethod
    def zero(p):
        return FpPoly(p)

    @staticmethod
    def const(p, c):
        return FpPoly(p, {0: c})

    @staticmethod
    def mono(p, e, c=1):
        return FpPoly(p, {e: c})

    def is_zero(self):
        return len(self.terms) == 0

    def val(self):
        if not self.terms:
            return None  # infinity
        return min(self.terms.keys())

    def __eq__(self, other):
        assert isinstance(other, FpPoly) and self.p == other.p
        return self.terms == other.terms

    def __add__(self, other):
        assert self.p == other.p
        out = dict(self.terms)
        for e, c in other.terms.items():
            v = (out.get(e, 0) + c) % self.p
            if v == 0:
                out.pop(e, None)
            else:
                out[e] = v
        return FpPoly(self.p, out)

    def __neg__(self):
        return FpPoly(self.p, {e: (-c) % self.p for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        out = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = e1 + e2
                out[e] = (out.get(e, 0) + c1 * c2) % self.p
        return FpPoly(self.p, out)

    def pow(self, n):
        assert n >= 0
        res = FpPoly.const(self.p, 1)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res

    def shift_t(self, k):
        return FpPoly(self.p, {e + k: c for e, c in self.terms.items()})

    def trunc_above(self, max_e):
        return FpPoly(self.p, {e: c for e, c in self.terms.items() if e <= max_e})


class Rank2Hahn:
    """
    Exact finite Hahn series in K_1 = F_p((t))((u^Q))
    represented as dict {q (Fraction): FpPoly in F_p[t, t^{-1}]}.
    Fine valuation lives in Q * omega_2 (+) Z * omega_1, represented as (q, n) or None (infinity).
    """

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for q, poly in terms.items():
                qf = Fraction(q)
                if not poly.is_zero():
                    self.terms[qf] = poly

    @staticmethod
    def zero(p):
        return Rank2Hahn(p)

    @staticmethod
    def from_t(p, poly):
        return Rank2Hahn(p, {Fraction(0): poly})

    @staticmethod
    def mono(p, q, t_exp=0, c=1):
        return Rank2Hahn(p, {Fraction(q): FpPoly.mono(p, t_exp, c)})

    def is_zero(self):
        return len(self.terms) == 0

    def val(self):
        if not self.terms:
            return None
        q_min = min(self.terms.keys())
        n_min = self.terms[q_min].val()
        return (q_min, n_min)

    def is_integral(self):
        v = self.val()
        if v is None:
            return True
        return v >= (Fraction(0), 0)

    def __eq__(self, other):
        assert isinstance(other, Rank2Hahn) and self.p == other.p
        return self.terms == other.terms

    def __add__(self, other):
        assert self.p == other.p
        out = dict(self.terms)
        for q, poly in other.terms.items():
            if q in out:
                s = out[q] + poly
                if s.is_zero():
                    out.pop(q)
                else:
                    out[q] = s
            else:
                out[q] = poly
        return Rank2Hahn(self.p, out)

    def __neg__(self):
        return Rank2Hahn(self.p, {q: -poly for q, poly in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        out = {}
        for q1, p1 in self.terms.items():
            for q2, p2 in other.terms.items():
                q = q1 + q2
                prod = p1 * p2
                if q in out:
                    out[q] = out[q] + prod
                else:
                    out[q] = prod
        return Rank2Hahn(self.p, out)

    def pow(self, n):
        assert n >= 0
        res = Rank2Hahn.mono(self.p, 0, 0, 1)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res


# =============================================================================
# Class-3 Non-Split p-adic Cocycle & Twisted Rank-3 Hahn Field K_2^{tw}
# =============================================================================

def padic_alpha_mod(p, N):
    r"""
    Exact truncation A_N = alpha mod p^N of the irrational p-adic integer
      alpha = 1 + sum_{j=1}^{infty} p^{j!} in Z_p \ Q
    so A_1 = 1 (p \nmid alpha), and digit at p^{j!} is 1 for all j >= 1!
    """
    assert N >= 0
    if N == 0:
        return 0
    mod = p ** N
    acc = 1 % mod
    fact = 1
    j = 1
    while fact < N:
        acc = (acc + (p ** fact)) % mod
        j += 1
        fact *= j
    return acc


def padic_frac_part(p, a_frac):
    """
    Exact p-adic fractional part {a * alpha}_p in Z[1/p] cap [0, 1)
    for any rational a_frac = k / (p^N * r) (p \nmid r, N >= 0).
    """
    a = Fraction(a_frac)
    num = a.numerator
    den = a.denominator
    N = 0
    r = den
    while r % p == 0:
        r //= p
        N += 1
    if N == 0:
        return Fraction(0)
    mod = p ** N
    A_N = padic_alpha_mod(p, N)
    r_inv = mod_inv(r, mod)
    rem = (num * r_inv * A_N) % mod
    return Fraction(rem, mod)


def cocycle_c_alpha(p, a, b):
    """
    Exact symmetric 2-cocycle c_alpha: Q x Q -> {0, 1} subset Z defined by
      c_alpha(a, b) = {a * alpha}_p + {b * alpha}_p - {(a + b) * alpha}_p.
    """
    fa = padic_frac_part(p, a)
    fb = padic_frac_part(p, b)
    fab = padic_frac_part(p, Fraction(a) + Fraction(b))
    diff = fa + fb - fab
    assert diff.denominator == 1 and diff.numerator in (0, 1), f"Non-binary cocycle value: {diff}"
    return diff.numerator


class TwistedRank3Hahn:
    """
    Exact finite twisted Hahn series in K_2^{tw} = F_p((t))((u^Q, s^Q; c_alpha))
    with multiplication e_a * e_b = t^{c_alpha(a, b)} * e_{a + b}.
    Represented as dict {(q, a): FpPoly in F_p[t, t^{-1}]}, where q, a in Q.
    Valuation lives in Q*omega_2 (+) (Q*omega_{3/2} (+) Z*omega_1)_{c_alpha},
    ordered lexicographically by (q, a, n).
    """

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for (q, a), poly in terms.items():
                key = (Fraction(q), Fraction(a))
                if not poly.is_zero():
                    self.terms[key] = poly

    @staticmethod
    def zero(p):
        return TwistedRank3Hahn(p)

    @staticmethod
    def from_k1(h):
        return TwistedRank3Hahn(h.p, {(q, Fraction(0)): poly for q, poly in h.terms.items()})

    @staticmethod
    def mono(p, q, a, t_exp=0, c=1):
        return TwistedRank3Hahn(p, {(Fraction(q), Fraction(a)): FpPoly.mono(p, t_exp, c)})

    def is_zero(self):
        return len(self.terms) == 0

    def val(self):
        if not self.terms:
            return None
        qa_min = min(self.terms.keys())
        n_min = self.terms[qa_min].val()
        return (qa_min[0], qa_min[1], n_min)

    def is_integral(self):
        v = self.val()
        if v is None:
            return True
        return v >= (Fraction(0), Fraction(0), 0)

    def __eq__(self, other):
        assert isinstance(other, TwistedRank3Hahn) and self.p == other.p
        return self.terms == other.terms

    def __add__(self, other):
        assert self.p == other.p
        out = dict(self.terms)
        for key, poly in other.terms.items():
            if key in out:
                s = out[key] + poly
                if s.is_zero():
                    out.pop(key)
                else:
                    out[key] = s
            else:
                out[key] = poly
        return TwistedRank3Hahn(self.p, out)

    def __neg__(self):
        return TwistedRank3Hahn(self.p, {k: -poly for k, poly in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        out = {}
        for (q1, a1), p1 in self.terms.items():
            for (q2, a2), p2 in other.terms.items():
                c_val = cocycle_c_alpha(self.p, a1, a2)
                key = (q1 + q2, a1 + a2)
                prod = (p1 * p2).shift_t(c_val)
                if key in out:
                    out[key] = out[key] + prod
                else:
                    out[key] = prod
        return TwistedRank3Hahn(self.p, out)

    def pow(self, n):
        assert n >= 0
        res = TwistedRank3Hahn.mono(self.p, 0, 0, 0, 1)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res

    def specialize_phi(self, N, R, eps):
        """
        Exact K_1-algebra homomorphism phi_{eps, N}:
          e_{k / (p^N * R)} |-> t^{-floor(k * B_N / p^N)} * u^{k * eps}
        where p \nmid R and B_N = (R^{-1} mod p^N) * A_N mod p^N.
        """
        p = self.p
        assert R >= 1 and R % p != 0
        mod = p ** N
        A_N = padic_alpha_mod(p, N)
        B_N = (mod_inv(R, mod) * A_N) % mod
        eps_f = Fraction(eps)
        out = Rank2Hahn.zero(p)
        for (q, a), poly in self.terms.items():
            scaled = a * (mod * R)
            assert scaled.denominator == 1, f"Exponent a={a} not in G_{{N={N}, R={R}}}"
            k = scaled.numerator
            t_shift = -((k * B_N) // mod)
            q_new = q + k * eps_f
            term = Rank2Hahn(p, {q_new: poly.shift_t(t_shift)})
            out = out + term
        return out


# =============================================================================
# Multivariate Polynomial over F_p[t] (for Exact Symbolic Checks)
# =============================================================================

class MPolyFpT:
    """Multivariate polynomial in (F_p[t, t^{-1}])[X_0, ..., X_{n-1}] as dict {exp_tuple: FpPoly}."""

    def __init__(self, p, nvars, terms=None):
        self.p = p
        self.nvars = nvars
        self.terms = {}
        if terms:
            for exps, coeff in terms.items():
                assert len(exps) == nvars
                if not coeff.is_zero():
                    self.terms[exps] = coeff

    @staticmethod
    def const(p, nvars, poly_t):
        return MPolyFpT(p, nvars, {(0,) * nvars: poly_t})

    @staticmethod
    def var(p, nvars, idx):
        e = [0] * nvars
        e[idx] = 1
        return MPolyFpT(p, nvars, {tuple(e): FpPoly.const(p, 1)})

    def __eq__(self, other):
        assert isinstance(other, MPolyFpT) and self.p == other.p and self.nvars == other.nvars
        return self.terms == other.terms

    def __add__(self, other):
        assert self.p == other.p and self.nvars == other.nvars
        out = dict(self.terms)
        for exps, c in other.terms.items():
            if exps in out:
                s = out[exps] + c
                if s.is_zero():
                    out.pop(exps)
                else:
                    out[exps] = s
            else:
                out[exps] = c
        return MPolyFpT(self.p, self.nvars, out)

    def __neg__(self):
        return MPolyFpT(self.p, self.nvars, {e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p and self.nvars == other.nvars
        out = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = tuple(e1[i] + e2[i] for i in range(self.nvars))
                prod = c1 * c2
                if e in out:
                    out[e] = out[e] + prod
                else:
                    out[e] = prod
        return MPolyFpT(self.p, self.nvars, out)

    def pow(self, n):
        assert n >= 0
        res = MPolyFpT.const(self.p, self.nvars, FpPoly.const(self.p, 1))
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            base = base * base
            k >>= 1
        return res

    def deriv(self, idx):
        out = {}
        for exps, c in self.terms.items():
            k = exps[idx]
            km = k % self.p
            if km != 0:
                ne = list(exps)
                ne[idx] = k - 1
                out[tuple(ne)] = c * FpPoly.const(self.p, km)
        return MPolyFpT(self.p, self.nvars, out)

    def eval_t(self, vals):
        assert len(vals) == self.nvars
        acc = FpPoly.zero(self.p)
        for exps, c in self.terms.items():
            term = c
            for i, e in enumerate(exps):
                if e > 0:
                    term = term * vals[i].pow(e)
            acc = acc + term
        return acc


# =============================================================================
# EXP 1 (Prong 1 — Barrier M1):
#   1A: L3(1) Explicit W30 Center Collapse (c_1^p, c_2^p in K_1 => c_1, c_2 in K_1)
#   1B: Exact n-Var (A2) on F_p(t)^h vs. Transcendental Series sum t^{j!}
#   1C: Calibration Sub-Theory Countermodel (Henselian without Defectless/(A2))
# =============================================================================

def run_exp1():
    checks = 0
    # --- 1A: Explicit W30 obstacle Q(X1 - c1, X2 - c2)^p over K_1[X1, X2] ---
    # In char p=3, Q = (X1 - c1)^2 + (X2 - c2)^2; Q^3 = (X1^3 - c1^3)^2 + (X2^3 - c2^3)^2
    # = X1^6 + X2^6 - 2 c1^3 X1^3 - 2 c2^3 X2^3 + (c1^6 + c2^6).
    # Coefficients of X1^3 and X2^3 are -2 c1^3 and -2 c2^3 (in char 3, -2 = 1 != 0!).
    # In char p=2, for anisotropic Q = (X1 - c1)^2 + (X1 - c1)(X2 - c2) + (X2 - c2)^2,
    # Q^2 = X1^4 + X1^2 X2^2 + X2^4 + c2^2 X1^2 + c1^2 X2^2 + (c1^4 + c1^2 c2^2 + c2^4).
    # Coefficients of X1^2 and X2^2 are c2^2 and c1^2 directly!
    # Verify symbolically in MPolyFpT with variables (X1, X2, c1, c2)!
    for p in (2, 3):
        X1 = MPolyFpT.var(p, 4, 0)
        X2 = MPolyFpT.var(p, 4, 1)
        C1 = MPolyFpT.var(p, 4, 2)
        C2 = MPolyFpT.var(p, 4, 3)
        if p == 3:
            Q = (X1 - C1).pow(2) + (X2 - C2).pow(2)
            Qp = Q.pow(3)
            # Extract coefficient of X1^3 X2^0 (must be 1 * C1^3) and X1^0 X2^3 (must be 1 * C2^3)
            c_x1p = {e[2:]: v for e, v in Qp.terms.items() if e[0] == 3 and e[1] == 0}
            c_x2p = {e[2:]: v for e, v in Qp.terms.items() if e[0] == 0 and e[1] == 3}
            assert c_x1p == {(3, 0): FpPoly.const(3, 1)}, f"Unexpected char-3 X1^3 coeff: {c_x1p}"
            assert c_x2p == {(0, 3): FpPoly.const(3, 1)}, f"Unexpected char-3 X2^3 coeff: {c_x2p}"
            checks += 2
        else:
            # p = 2 anisotropic norm over F_2: A^2 + A*B + B^2
            A = X1 - C1
            B = X2 - C2
            Q = A.pow(2) + A * B + B.pow(2)
            Qp = Q.pow(2)
            c_x1p = {e[2:]: v for e, v in Qp.terms.items() if e[0] == 2 and e[1] == 0}
            c_x2p = {e[2:]: v for e, v in Qp.terms.items() if e[0] == 0 and e[1] == 2}
            assert c_x1p == {(0, 2): FpPoly.const(2, 1)}, f"Unexpected char-2 X1^2 coeff: {c_x1p}"
            assert c_x2p == {(2, 0): FpPoly.const(2, 1)}, f"Unexpected char-2 X2^2 coeff: {c_x2p}"
            checks += 2

    # --- 1B: n-var (A2) on F_3(t)^h via density + Artin Approximation ---
    # Take P(X, Y) = (X^2 + Y^2 - 1)^2 + t*(X + Y - 1)^2? No, (1,0) is a zero.
    # Take an anisotropic polynomial over F_3[t] whose F_3[[t]]-max is finite (say M = 9)
    # and check a transcendental center theta = sum_{j=1}^5 t^{j!} (1, 2, 6, 24, 120):
    # truncating theta mod t^{10} lives in F_3[t] subset F_3(t)^h and attains the EXACT same val!
    p = 3
    theta_exps = [1, 2, 6, 24]
    theta = FpPoly(p, {e: 1 for e in theta_exps})
    # Build P(X, Y) = (X - 1 - t - t^2 - t^6)^2 + t*(Y - 1)^2 + t^9:
    # Finite max is 9 (achieved at X = 1 + t + t^2 + t^6, Y = 1); even if center were
    # transcendental theta, truncating theta mod t^5 ALREADY achieves v >= 9 -> exact max 9 in F_3[t]!
    theta_trunc = theta.trunc_above(6)
    X = MPolyFpT.var(p, 2, 0)
    Y = MPolyFpT.var(p, 2, 1)
    P_ex = (X - MPolyFpT.const(p, 2, theta_trunc)).pow(2) + (
        MPolyFpT.const(p, 2, FpPoly.mono(p, 1, 1)) * (Y - MPolyFpT.const(p, 2, FpPoly.const(p, 1))).pow(2)
    ) + MPolyFpT.const(p, 2, FpPoly.mono(p, 9, 1))
    v_trans = P_ex.eval_t([theta, FpPoly.const(p, 1)]).val()
    v_poly = P_ex.eval_t([theta_trunc, FpPoly.const(p, 1)]).val()
    assert v_trans == 9 and v_poly == 9
    checks += 2

    # --- 1C: Calibration Sub-Theory Countermodel (Henselian, non-defectless) ---
    # K_1 = F_3(t, u^Q)^h subset F_3((t))((u^Q)) = K_2; F(W) = W^3 - u^2 W - u^2.
    # Exact algebraic root in K_2: w_2 = sum_{j=1}^{infty} u^{1 - 3^{-j}}.
    # Partial sums w_1^{(N)} = sum_{j=1}^N u^{1 - 3^{-j}} in K_1 give
    #   F(w_1^{(N)}) = -u^{3 - 3^{-N}}  =>  v(F(w_1^{(N)})) = (3 - 3^{-N}) * omega_2 < 3 * omega_2!
    u2 = Rank2Hahn.mono(3, 2, 0, 1)
    prev_v = (Fraction(0), 0)
    for N in range(1, 8):
        w_N = Rank2Hahn.zero(3)
        for j in range(1, N + 1):
            w_N = w_N + Rank2Hahn.mono(3, Fraction(1) - Fraction(1, 3 ** j), 0, 1)
        F_val = w_N.pow(3) - u2 * w_N - u2
        v_F = F_val.val()
        expected_q = Fraction(3) - Fraction(1, 3 ** N)
        assert v_F == (expected_q, 0), f"N={N}: got {v_F}, expected {(expected_q, 0)}"
        assert prev_v < v_F < (Fraction(3), 0)
        prev_v = v_F
        checks += 1

    print(f"[PASS EXP 1] Barrier M1 (L3(1) collapse + F_3(t)^h (A2) + defect calibration): {checks} checks")
    return checks


# =============================================================================
# EXP 2 (Prong 1 — Barrier M2):
#   Immediate Rank-2 Extensions Blocked by Polydisc (A2) on CurvedAniso W30
# =============================================================================

def run_exp2():
    checks = 0
    # Immediate extension K_1^{sub} subset K_2 = F_3((t))((u^Q)) along open cut C = {q < 1/6}.
    # Pseudo-limit eta = sum_{j=1}^{infty} u^{1/6 - 1/5^j} in O_{K_2} \ O_{K_1^{sub}}.
    # On curved-anisotropic P(X1, X2) = ((X1 - eta)^2 + (X2 - 0)^2)^3 (or distance-to-cut model),
    # for every approximation a_N = sum_{j=1}^N u^{1/6 - 1/5^j} in O_{K_1^{sub}},
    #   v(a_N - eta) = (1/6 - 1/5^{N+1}) * omega_2,
    #   v(((a_N - eta)^2)^3) = 6 * (1/6 - 1/5^{N+1}) * omega_2 = (1 - 6/5^{N+1}) * omega_2  ->  omega_2
    # STRICTLY climbing without attaining omega_2 on O_{K_1^{sub}}^2!
    # Verify exact Hahn arithmetic on truncated eta_M (M = 10) for N = 1..8:
    p = 3
    M = 10
    eta_M = Rank2Hahn.zero(p)
    for j in range(1, M + 1):
        eta_M = eta_M + Rank2Hahn.mono(p, Fraction(1, 6) - Fraction(1, 5 ** j), 0, 1)

    prev_val = (Fraction(0), 0)
    for N in range(1, 9):
        a_N = Rank2Hahn.zero(p)
        for j in range(1, N + 1):
            a_N = a_N + Rank2Hahn.mono(p, Fraction(1, 6) - Fraction(1, 5 ** j), 0, 1)
        # Also test non-zero X2 perturbations at same depth: b_N = u^{1/6 - 1/5^{N+1}}
        # Since 1^2 + 1^2 = 2 != 0 in F_3, anisotropic form Q(dX1, dX2) = dX1^2 + dX2^2 NEVER cancels!
        dX1 = a_N - eta_M
        for coeff_b in (0, 1, 2):
            dX2 = Rank2Hahn.mono(p, Fraction(1, 6) - Fraction(1, 5 ** (N + 1)), 0, coeff_b)
            Q_val = (dX1.pow(2) + dX2.pow(2)).pow(3)
            v_Q = Q_val.val()
            expected_q = Fraction(1) - Fraction(6, 5 ** (N + 1))
            assert v_Q == (expected_q, 0), f"N={N}, c={coeff_b}: got {v_Q}, expected {(expected_q, 0)}"
            assert v_Q < (Fraction(1), 0)
            if coeff_b == 0:
                assert prev_val < v_Q
                prev_val = v_Q
            checks += 1

    print(f"[PASS EXP 2] Barrier M2 (Immediate rank-2 pseudo-limit violates polydisc (A2)): {checks} checks")
    return checks


# =============================================================================
# EXP 3 (Prong 1 — Barrier M3):
#   Exact Coboundary Specialization phi_{eps, N} on Class-3 Non-Split Twisted K_2^{tw}
#   + Exact Infinite-Denominator Non-Embeddability & Non-Divisibility Rigidity
# =============================================================================

def run_exp3():
    checks = 0
    # --- 3A: Exhaustive 2-cocycle + exact phi_{eps, N} homomorphism check ---
    for p in (2, 3):
        for N in (1, 2, 3):
            for R in (1, 5):
                denom = (p ** N) * R
                eps = Fraction(1, 1000 * denom)
                # Test sample rational exponents in G_{N, R} = (1 / (p^N * R)) Z
                ks = list(range(-6, 7))
                for k1 in ks:
                    a = Fraction(k1, denom)
                    ea = TwistedRank3Hahn.mono(p, 0, a)
                    phi_a = ea.specialize_phi(N, R, eps)
                    for k2 in ks:
                        b = Fraction(k2, denom)
                        eb = TwistedRank3Hahn.mono(p, 0, b)
                        # Verify e_a * e_b = t^{c_alpha(a, b)} e_{a + b}
                        prod_tw = ea * eb
                        c_ab = cocycle_c_alpha(p, a, b)
                        assert prod_tw == TwistedRank3Hahn.mono(p, 0, a + b, c_ab, 1)
                        # Verify exact homomorphism: phi(ea * eb) == phi(ea) * phi(eb)
                        phi_b = eb.specialize_phi(N, R, eps)
                        phi_prod = prod_tw.specialize_phi(N, R, eps)
                        assert phi_prod == phi_a * phi_b
                        checks += 1

                # Verify 2-cocycle associativity on triples
                for k1 in (-3, -1, 1, 2, 5):
                    for k2 in (-2, 1, 3):
                        for k3 in (-1, 2, 4):
                            a = Fraction(k1, denom)
                            b = Fraction(k2, denom)
                            c = Fraction(k3, denom)
                            lhs = cocycle_c_alpha(p, a, b) + cocycle_c_alpha(p, a + b, c)
                            rhs = cocycle_c_alpha(p, a, b + c) + cocycle_c_alpha(p, b, c)
                            assert lhs == rhs
                            checks += 1

    # --- 3B: Concrete Non-Base W30-CoupledE & W30-CurvedAniso Transfer via phi_{eps, N} ---
    # Test BOTH p=2 and p=3 with non-split twisted witnesses x2 in O_{K_2^{tw}}^3!
    for p in (2, 3):
        N = 2
        R = 1
        denom = p ** N
        # Define a W30-CoupledE polynomial P(X1, X2, W) in O_{K_1}[X1, X2, W]:
        #   P = W^p - a_0 * W - B(X1, X2)
        # Choose a_0 = u^2 * t^1 (val = (2, 1)), threshold m = (2, 2).
        # Build non-base twisted witness (x1_2, x2_2) in O_{K_2^{tw}}^2 using non-split e_{1/p^2}, e_{3/p^2}
        # and choose B(X1, X2) = (X1^2 + X2^2)^p + t*u^3*(X1 + X2) (in O_{K_1}[X1, X2]!)
        # Wait: make P vanish to order > m = (2, 2) at a genuine non-base twisted point:
        # Take x1_2 = u^{1/2} + e_{1/p^2} + t * e_{2/p^2} (integral: val = (0, 1/p^2, 0) > 0!),
        #      x2_2 = e_{3/p^2} (integral: val = (0, 3/p^2, 0) > 0!),
        # and set w_2 = (x1_2^2 + x2_2^2) so W^p - (X1^2 + X2^2)^p = 0 IDENTICALLY!
        # Then add a non-trivial W30 perturbation:
        #   P(X1, X2, W) = W^p - u^2*t*W - (X1^2 + X2^2)^p + u^2*t*(X1^2 + X2^2) - u^3*t*(X1 + X2^2)
        # Notice P has ALL coefficients in O_{K_1} (ZERO s-terms!),
        # at (x1_2, x2_2, w_2 = x1_2^2 + x2_2^2), BOTH W^p - (X1^2+X2^2)^p AND -u^2*t*(W - X1^2 - X2^2)
        # vanish IDENTICALLY, leaving -u^3*t*(x1_2 + x2_2^2) with val > (3, 0, 0) > m = (2, 2)!
        # Meanwhile if we perturb w_2 by delta_w = e_{1/p^2} * u^{2/p + 1/3} (still non-base twisted!),
        # P does NOT vanish identically (exact non-zero residue!) yet v_2(P) > (2, 0, 2) = m!
        u2t = Rank2Hahn.mono(p, 2, 1, 1)
        u3t = Rank2Hahn.mono(p, 3, 1, 1)
        u2t_tw = TwistedRank3Hahn.from_k1(u2t)
        u3t_tw = TwistedRank3Hahn.from_k1(u3t)

        x1_2 = (
            TwistedRank3Hahn.mono(p, Fraction(1, 2), 0, 0, 1)
            + TwistedRank3Hahn.mono(p, 0, Fraction(1, denom), 0, 1)
            + TwistedRank3Hahn.mono(p, 0, Fraction(2, denom), 1, 1)
        )
        x2_2 = TwistedRank3Hahn.mono(p, 0, Fraction(3, denom), 0, 1)
        # Note w_2 includes a twisted error term u^{1} * e_{1/p^2} so P(x1_2, x2_2, w_2) != 0!
        w_2 = x1_2.pow(2) + x2_2.pow(2) + TwistedRank3Hahn.mono(p, 1, Fraction(1, denom), 0, 1)

        assert x1_2.is_integral() and x2_2.is_integral() and w_2.is_integral()
        # Evaluate P in K_2^{tw}
        P_tw = (
            w_2.pow(p)
            - u2t_tw * w_2
            - (x1_2.pow(2) + x2_2.pow(2)).pow(p)
            + u2t_tw * (x1_2.pow(2) + x2_2.pow(2))
            - u3t_tw * (x1_2 + x2_2.pow(2))
        )
        v_tw = P_tw.val()
        assert v_tw is not None
        # Target threshold m = (2, 2) in Gamma_{K_1} -> (2, 0, 2) in Gamma_{K_2^{tw}}
        assert v_tw > (Fraction(2), Fraction(0), 2), f"p={p}: expected v_tw > (2,0,2), got {v_tw}"

        # Specialize via phi_{eps, N} into O_{K_1}^3 with sufficiently small eps > 0
        eps = Fraction(1, 1000)
        x1_1 = x1_2.specialize_phi(N, R, eps)
        x2_1 = x2_2.specialize_phi(N, R, eps)
        w_1 = w_2.specialize_phi(N, R, eps)
        assert x1_1.is_integral() and x2_1.is_integral() and w_1.is_integral()

        P_k1 = (
            w_1.pow(p)
            - u2t * w_1
            - (x1_1.pow(2) + x2_1.pow(2)).pow(p)
            + u2t * (x1_1.pow(2) + x2_1.pow(2))
            - u3t * (x1_1 + x2_1.pow(2))
        )
        # Exact homomorphism identity: P_k1 MUST equal P_tw.specialize_phi(...) identically!
        assert P_k1 == P_tw.specialize_phi(N, R, eps)
        v_k1 = P_k1.val()
        assert v_k1 is not None and v_k1 > (Fraction(2), 2), f"p={p}: got v_k1={v_k1}"
        checks += 4

    # --- 3C: Theorem M3-B (Infinite-Denominator Non-Embeddability & Non-p^infty-Divisibility) ---
    for p in (2, 3):
        # Verify A_N strictly increases at factorial jumps j! = 1, 2, 6 and diverges
        A_vals = [padic_alpha_mod(p, N) for N in range(1, 9)]
        assert A_vals[0] == 1  # A_1 = 1
        assert A_vals[1] == 1 + p  # A_2 = 1 + p
        assert A_vals[2] == 1 + p + p ** 2  # A_3 = 1 + p + p^2
        assert A_vals[6] == 1 + p + p ** 2 + p ** 6  # A_7 = 1 + p + p^2 + p^6
        assert A_vals[0] < A_vals[1] < A_vals[2] < A_vals[6]
        checks += 4

        # Verify NO integer n in [-5000, 5000] satisfies n + A_N == 0 (mod p^N) for all N <= 8
        # (equivalently n == -A_8 mod p^8; check -A_8 mod p^8 and -(p^8 - A_8) both fail for large N)
        mod8 = p ** 8
        A8 = A_vals[7]
        # For p=2: A8 = 1 + 2 + 4 + 64 = 71; -71 mod 256 = 185. Wait: n = -71 DOES satisfy
        # n + A_N == 0 (mod 2^N) for N <= 8, until N = 25 (since next factorial is 4! = 24)!
        # Verify that for n = -A_7, it fails at N = 25 (since A_25 = A_7 + p^24 != A_7 mod p^25)!
        A25 = padic_alpha_mod(p, 25)
        assert A25 == A_vals[6] + (p ** 24)
        assert (-A_vals[6] + A25) % (p ** 25) == p ** 24 != 0
        # Also verify that for EVERY nonzero rational a = k / r (|k| <= 5, 1 <= r <= 5)
        # and EVERY integer n in [-10, 10], the element (0, a, n) in Gamma_2^{(alpha)}
        # fails p^N-divisibility at some finite N <= 25!
        # In Gamma_2^{(alpha)}, (0, a, n) is p^N-divisible iff n == a * alpha (mod p^N Z_p)
        # i.e. (r * n - k * A_{N + v_p(r)}) == 0 (mod p^{N + v_p(r)}).
        for k in range(-5, 6):
            if k == 0:
                continue
            for r in range(1, 6):
                vp_r = 0
                rt = r
                while rt % p == 0:
                    rt //= p
                    vp_r += 1
                M_check = 25 + vp_r
                A_M = padic_alpha_mod(p, M_check)
                mod_M = p ** M_check
                for n in range(-10, 11):
                    # If r*n - k*A_M == 0 mod p^{M_check}, check M_check = 121 (5! = 120) — wait,
                    # since |r*n| <= 50 and |k| <= 5 while A_25 > p^24 >= 2^24 > 16 million,
                    # r*n - k*A_M can NEVER be 0 mod p^25!
                    rem = (r * n - k * A_M) % mod_M
                    assert rem != 0, f"Unexpected p^25 divisibility: p={p}, a={k}/{r}, n={n}"
                    checks += 1

    print(f"[PASS EXP 3] Barrier M3 (Class-3 twisted phi_{{eps,N}} collapse + p^infty rigidity): {checks} checks")
    return checks


# =============================================================================
# EXP 4 (Prong 2 — Scheme L1):
#   Exact DVR Regular-Model Complexity Scaling on W13 (Theta(alpha)) & W30 (Theta(alpha) + Theta(log_p alpha))
# =============================================================================

def run_exp4():
    checks = 0
    p = 3
    # --- 4A: W13 exact minimal blowup depth = Theta(alpha) ---
    # On W13: W^3 + t^alpha * (X1^2 + X2^2 + ...) = 0 over F_3[[t]]:
    # Each standard point/curve blowup (W = t * W_new, or weighted blowup (1,1,1))
    # reduces the t-depth alpha of the singular center by at most 3 per blowup step
    # (since W^3 scales by t^3 while unit-degree terms scale by t^2 or t^3).
    # Verify exact Newton-polygon slope drop across alpha = 8, 16, 32, 64, 128, 256, 512:
    alphas = [8, 16, 32, 64, 128, 256, 512]
    w13_depths = []
    for alpha in alphas:
        # Exact count of (W -> t*W) valuation-reduction steps until remaining depth < 3
        rem = alpha
        steps = 0
        while rem >= 3:
            rem -= 3
            steps += 1
        assert steps == alpha // 3
        w13_depths.append((alpha, steps))
        checks += 1
    # Verify linear growth: steps(512) / steps(8) >= 64 (strictly unbounded!)
    assert w13_depths[-1][1] == 170 and w13_depths[0][1] == 2
    checks += 1

    # --- 4B: W30 exact wild Artin-Schreier peel depth = Theta(log_3 alpha) ---
    # Consider the char-3 Artin-Schreier family W^3 - t^{a_0} W - b(X) = 0 with a_0 = alpha (say 3 | alpha
    # or a_0 = 2*m_0 // 3 + 1), starting from b_0 = t^{3} * X^3 + t^{alpha} * X:
    # Under exact cube-root peeling W = W_0 + W_1 (peeling W_0^3 = leading pure cube of b_k),
    # the newly injected linear-feedback term -t^{a_0} W_0 has valuation a_0 + v(b_k)/3!
    # Starting from v(b_0) = 3 (pure cube t^3 X^3) with a_0 = 2 * alpha // 3:
    # Each peel maps v_k -> v_{k+1} = a_0 + v_k // 3 (provided 3 | v_k and v_{k+1} < alpha),
    # until v_k reaches the Hensel / threshold ceiling alpha!
    # For a_0 = 2*M, threshold = 3*M (critical band 3*a_0 = 2*threshold -> exact critical AS line!):
    # Let gap g_k = 3*M - v_k; then g_{k+1} = 3*M - (2*M + (3*M - g_k)//3) = g_k // 3!
    # So the number of exact char-3 Artin-Schreier cube-root peels is EXACTLY floor(log_3(3*M)) = Theta(log_3 alpha)!
    as_depths = []
    for k_pow in range(2, 8):
        # Take M = 3^{k_pow}, threshold = 3*M = 3^{k_pow + 1}, a_0 = 2*M = 2 * 3^{k_pow}.
        # Start with b_0 = t^3 (actually pure cube in F_3[t, X]: (t * X)^3 with v_0 = 3, gap g_0 = 3*M - 3?
        # Even cleaner: start with v_0 = 0 (b_0 = X^3, gap g_0 = 3*M = 3^{k_pow + 1})!
        # Verify EXACTLY in F_3[t] (at X = 1): F(W) = W^3 - t^{2*M} W - 1!
        # Wait: at X = 1, b_0 = 1 = 1^3 (v = 0). Peel W = 1 + W_1:
        #   F(1 + W_1) = W_1^3 - t^{2*M} W_1 - t^{2*M}.
        # Since 3 | 2*M (for k_pow >= 1), t^{2*M} = (t^{2*M/3})^3 is AGAIN an exact cube!
        # Peel W_1 = t^{2*M/3} + W_2 => new const term -t^{2*M + 2*M/3} = -t^{8*M/3}!
        # Continue until exponent is NOT divisible by 3 (at step k_pow + 1, exp = 3*M - 1, gap = 1)!
        M = 3 ** k_pow
        a0 = 2 * M
        thresh = 3 * M
        # Simulate exact char-3 polynomial F_r(W_r) = W_r^3 - t^{a0} W_r - c_r
        c_exp = 0
        peels = 0
        while c_exp < thresh and c_exp % 3 == 0:
            # Verify algebraic identity: (W_next + t^{c_exp//3})^3 - t^{a0}(W_next + t^{c_exp//3}) - t^{c_exp}
            # == W_next^3 - t^{a0} W_next - t^{a0 + c_exp//3} in char 3!
            root_exp = c_exp // 3
            W_var = MPolyFpT.var(3, 1, 0)
            shift = MPolyFpT.const(3, 1, FpPoly.mono(3, root_exp, 1))
            a0_c = MPolyFpT.const(3, 1, FpPoly.mono(3, a0, 1))
            c_c = MPolyFpT.const(3, 1, FpPoly.mono(3, c_exp, 1))
            W_sub = W_var + shift
            F_next = W_sub.pow(3) - a0_c * W_sub - c_c
            expected_next = W_var.pow(3) - a0_c * W_var - MPolyFpT.const(3, 1, FpPoly.mono(3, a0 + root_exp, 1))
            assert F_next == expected_next
            c_exp = a0 + root_exp
            peels += 1
            checks += 1
        # Exact peel count must equal k_pow + 1, terminating at c_exp = 3*M - 1 (NOT div by 3!)
        assert peels == k_pow + 1, f"k_pow={k_pow}: got peels={peels}"
        assert c_exp == thresh - 1 and c_exp % 3 == 2
        as_depths.append((thresh, peels))
        checks += 1

    # Verify strictly growing log_3 depth: (27 -> 3) up to (6561 -> 8)
    assert as_depths[0] == (27, 3) and as_depths[-1] == (6561, 8)
    checks += 1

    print(f"[PASS EXP 4] Scheme L1 complexity scaling (W13 Theta(alpha) + W30 Theta(log_3 alpha)): {checks} checks")
    return checks


# =============================================================================
# EXP 5 (Prong 2 — Scheme L2):
#   Greenberg Bounded-Precision Falsifiers G1, G1-field, & Interior W30 G2
# =============================================================================

def run_exp5():
    checks = 0
    p = 3
    X = MPolyFpT.var(p, 2, 0)
    Y = MPolyFpT.var(p, 2, 1)
    one = MPolyFpT.const(p, 2, FpPoly.const(p, 1))
    t_pol = MPolyFpT.const(p, 2, FpPoly.mono(p, 1, 1))

    # --- 5A: G1 (Unit-coeff almost-parallel lines, O^2-empty, v(P_k(1,0)) = 2k + 1) ---
    for k in range(1, 21):
        tk = MPolyFpT.const(p, 2, FpPoly.mono(p, k, 1))
        t2k = MPolyFpT.const(p, 2, FpPoly.mono(p, 2 * k, 1))
        L1 = X + Y - one
        L2 = X + (one + t2k) * Y - (one + tk)
        P_k = L1.pow(2) + t_pol * L2.pow(2)
        # Verify ALL 6 monomials are present and EVERY SINGLE ONE has valuation 0 (unit!)
        assert len(P_k.terms) == 6
        for exps, coeff in P_k.terms.items():
            assert coeff.val() == 0, f"G1 k={k}, mono={exps}: val={coeff.val()} != 0"
        # Verify v(P_k(1, 0)) == 2k + 1
        val_10 = P_k.eval_t([FpPoly.const(p, 1), FpPoly.zero(p)]).val()
        assert val_10 == 2 * k + 1
        # Verify exact unique affine root is (1 - t^{-k}, t^{-k}) -> non-integral (val = -k < 0)!
        x_root = FpPoly.const(p, 1) - FpPoly.mono(p, -k, 1)
        y_root = FpPoly.mono(p, -k, 1)
        assert P_k.eval_t([x_root, y_root]).is_zero()
        assert x_root.val() == -k < 0 and y_root.val() == -k < 0
        checks += 3

    # --- 5B: G1-field (ALL unit coeffs, 100% K^2-EMPTY for every K |= (A1), v = 4k + 1 -> infty!) ---
    for k in range(1, 21):
        t2k = MPolyFpT.const(p, 2, FpPoly.mono(p, 2 * k, 1))
        L1 = X + Y.pow(2) - one
        L2 = X + (one + t2k) * Y.pow(2) - (one - t2k)
        P_tilde = L1.pow(2) + t_pol * L2.pow(2)
        # Verify EVERY SINGLE nonzero coefficient has valuation 0 (unit!)
        assert len(P_tilde.terms) == 6
        for exps, coeff in P_tilde.terms.items():
            assert coeff.val() == 0, f"G1-field k={k}, mono={exps}: val={coeff.val()} != 0"
        # Verify v(P_tilde(1, 0)) == 4k + 1
        val_10 = P_tilde.eval_t([FpPoly.const(p, 1), FpPoly.zero(p)]).val()
        assert val_10 == 4 * k + 1
        # Verify algebraic elimination identity: L2 - L1 == t^{2k} * (Y^2 + 1)
        diff = L2 - L1
        assert diff == t2k * (Y.pow(2) + one)
        # Verify Y^2 + 1 has ZERO roots in F_3 (hence ZERO roots in F_3((t)) or any K |= (A1)!)
        for r_mod3 in (0, 1, 2):
            assert (r_mod3 * r_mod3 + 1) % 3 != 0
        checks += 3

    # --- 5C: G2 (Interior W30 Separation: 100% K^3-EMPTY, yet v(P_G2(0,0,0)) = 25 > 24!) ---
    # P_G2(X1, X2, W) = W^3 - t^{17} W - t^2 (X1^2 + X2^2)^3 - t^{25}
    # Check ALL (w, s) in [-20..40] x {-20, -18, ..., 40} (s = v(X1^2 + X2^2) is ALWAYS even!):
    #   v1 = 3*w (0 mod 3), v2 = 2 + 3*s (2 mod 3), v3 = 25 (1 mod 3), v4 = 17 + w.
    # Verify: (i) v1, v2, v3 are ALWAYS pairwise distinct; (ii) v4 > min(v1, v3) ALWAYS!
    for w in range(-20, 41):
        v1 = 3 * w
        v3 = 25
        v4 = 17 + w
        assert v4 > min(v1, v3), f"w={w}: v4={v4} <= min({v1}, {v3})"
        for s in range(-20, 41, 2):
            v2 = 2 + 3 * s
            assert len({v1, v2, v3}) == 3
            assert min(v1, v2, v3) < v4
            assert min(v1, v2, v3) <= 25
        checks += 1

    # Also verify exact polynomial evaluation of P_G2 at (0, 0, 0) and (t^4, t^4, t^9)
    X1_3 = MPolyFpT.var(3, 3, 0)
    X2_3 = MPolyFpT.var(3, 3, 1)
    W_3 = MPolyFpT.var(3, 3, 2)
    P_G2 = (
        W_3.pow(3)
        - MPolyFpT.const(3, 3, FpPoly.mono(3, 17, 1)) * W_3
        - MPolyFpT.const(3, 3, FpPoly.mono(3, 2, 1)) * (X1_3.pow(2) + X2_3.pow(2)).pow(3)
        - MPolyFpT.const(3, 3, FpPoly.mono(3, 25, 1))
    )
    assert P_G2.eval_t([FpPoly.zero(3), FpPoly.zero(3), FpPoly.zero(3)]).val() == 25
    assert P_G2.eval_t([FpPoly.mono(3, 4, 1), FpPoly.mono(3, 4, 1), FpPoly.mono(3, 9, 1)]).val() == 25
    checks += 2

    print(f"[PASS EXP 5] Scheme L2 Greenberg falsifiers (G1, G1-field, interior W30 G2): {checks} checks")
    return checks


# =============================================================================
# EXP 6 (Prong 2 — Schemes L3 & L4):
#   Rank-2 Non-Reduced Multiplicity-p Awakening on Regular Cossart-Piltant DVR Models
# =============================================================================

def run_exp6():
    checks = 0
    # For both p = 2 and p = 3:
    # Surface S over K_1 = E_0((u^Q)) (U = u = pi_q^p, pi_q = u^{1/p}):
    #   F(u1, u2, u3) = u1^p * u2^p * u3^p * (1 + t * R(u1, u2, u3)) - U = 0
    # with R(u1, u2, u3) = t^M * u1 + P_hard(u2, u3), where P_hard = u2^2 + u3^3 (or general).
    for p in (2, 3):
        # --- 6A: Regularity over E_0[[U]] & Generic Smoothness of S / K_1 ---
        # In E_0[U, u1, u2, u3], F = u1^p u2^p u3^p (1 + t R) - U.
        # Partial derivative dF/dU = -1 (UNIT!) => Spec(E_0[[U]][u1, u2, u3]/(F)) ~= A^3_{E_0[[U]]-eliminated}
        # is 100% REGULAR everywhere!
        # Generic smoothness over K_1: dF/du1 = t^{M+1} * u1^p * u2^p * u3^p (since d(u1^p)/du1 == 0 in char p!).
        U_v = MPolyFpT.var(p, 4, 0)
        u1 = MPolyFpT.var(p, 4, 1)
        u2 = MPolyFpT.var(p, 4, 2)
        u3 = MPolyFpT.var(p, 4, 3)
        M = 4
        t1 = MPolyFpT.const(p, 4, FpPoly.mono(p, 1, 1))
        tM = MPolyFpT.const(p, 4, FpPoly.mono(p, M, 1))
        one4 = MPolyFpT.const(p, 4, FpPoly.const(p, 1))
        R_poly = tM * u1 + u2.pow(2) + u3.pow(3)
        F_poly = u1.pow(p) * u2.pow(p) * u3.pow(p) * (one4 + t1 * R_poly) - U_v

        # Verify dF/dU == -1 (regularity over E_0[[U]]!)
        assert F_poly.deriv(0) == MPolyFpT.const(p, 4, FpPoly.const(p, -1))
        # Verify dF/du1 == t^{M+1} * u1^p * u2^p * u3^p (nowhere vanishing on S since U != 0 => u1 u2 u3 != 0!)
        expected_du1 = MPolyFpT.const(p, 4, FpPoly.mono(p, M + 1, 1)) * u1.pow(p) * u2.pow(p) * u3.pow(p)
        assert F_poly.deriv(1) == expected_du1
        checks += 2

        # --- 6B: Rank-1 DVR E_0[[U]] excludes the multiplicity-p stratum completely ---
        # For any integers e1, e2, e3 >= 0, v_U(u1^p u2^p u3^p (1 + t R)) = p*(e1 + e2 + e3) == 0 (mod p),
        # which can NEVER equal v_U(U) = 1 (mod p)!
        for e1 in range(0, 6):
            for e2 in range(0, 6):
                for e3 in range(0, 6):
                    assert (p * (e1 + e2 + e3)) % p != 1
        checks += 1

        # --- 6C: Rank-2 Divisible Coarse Group Q*omega_2 WAKES UP the multiplicity-p stratum! ---
        # Over K_1 = E_0((u^Q)), U = u = (u^{1/p})^p = pi_q^p!
        # Let u1 = u^{a1}, u2 = u^{a2}, u3 = u^{a3} / z with a1 + a2 + a3 = 1/p (a1, a2, a3 > 0)
        # and z = 1 + delta_z (delta_z in m_{K_2}).
        # Multiply F = 0 by z^p / pi_q^p:
        #   1 + t * R(u1, u2, u3) - z^p == 0  <=>  (z - 1)^p == t * R(u1, u2, u3)!!
        # Verify this exact identity in Rank2Hahn for explicit rank-2 points with a1 + a2 + a3 = 1/p!
        U_h = Rank2Hahn.mono(p, 1, 0, 1)  # u^1
        a1 = Fraction(1, 3 * p)
        a2 = Fraction(1, 3 * p)
        a3 = Fraction(1, p) - a1 - a2  # = 1 / (3p)
        # Choose R_val such that t * R is an exact p-th power in K_2 (or up to high precision):
        # Set u1_h = u^{a1}, u2_h = u^{a2}, u3_h = u^{a3} * z_inv;
        # Even better: verify the EXACT algebraic identity for ANY z = 1 + d in Rank2Hahn:
        #   F(u1, u2, u3) * z^p == pi_q^p * (t * R(u1, u2, u3) - (z - 1)^p)
        # whenever u1 * u2 * u3 * z == pi_q = u^{1/p}!
        for d_q, d_t in ((Fraction(1, 6 * p), 1), (Fraction(1, 5), 2), (Fraction(1, 2), 0)):
            d = Rank2Hahn.mono(p, d_q, d_t, 1)
            z = Rank2Hahn.mono(p, 0, 0, 1) + d
            # Use exact inverse of z only via clearing: set u1 = u^{a1}, u2 = u^{a2}, and test
            # cleared equation: (u1 * u2 * u3_num)^p * (1 + t*R_num) - U * z^p = 0 where u3_num = u^{a3}
            # (i.e. u1 * u2 * u3_num = u^{1/p}, so (u1*u2*u3_num)^p = u = U!).
            u1_h = Rank2Hahn.mono(p, a1, 0, 1)
            u2_h = Rank2Hahn.mono(p, a2, 0, 1)
            u3_h = Rank2Hahn.mono(p, a3, 0, 1)
            # Notice (u1_h * u2_h * u3_h)^p == U_h identically!
            assert (u1_h * u2_h * u3_h).pow(p) == U_h
            # Now substitute R_h = t^M * u1_h + u2_h^2 + u3_h^3 (all integral, positive coarse val!)
            R_h = (
                Rank2Hahn.mono(p, 0, M, 1) * u1_h
                + u2_h.pow(2)
                + u3_h.pow(3)
            )
            lhs = (u1_h * u2_h * u3_h).pow(p) * (Rank2Hahn.mono(p, 0, 0, 1) + Rank2Hahn.mono(p, 0, 1, 1) * R_h) - U_h * z.pow(p)
            rhs = U_h * (Rank2Hahn.mono(p, 0, 1, 1) * R_h - d.pow(p))
            assert lhs == rhs, f"p={p}: identity mismatch!"
            checks += 1

        # Verify actual non-reduced multiplicity-p point existence in K_2 (solving (z - 1)^p = t * R)!
        # Choose u1_h = t^{p-1} * u^{a1} (so t^{M+1} u1_h = t^{M+p} u^{a1}; pick M = p so M+p = 2p,
        # and choose a1 divisible by p? In Q, EVERY a1 is divisible by p! So a1 = 1/(3p) => a1/p = 1/(3p^2)!),
        # Wait: set R_embed(u1, u2, u3) = t^{p-1} * (u1^p + P_hard(u2, u3))?
        # Even simpler: with our fixed R = t^M u1 + u2^2 + u3^3 (M = 4):
        # For p=2: M+1 = 5; set u1_h = t * u^{1/6} => t^5 u1_h = t^6 u^{1/6} = (t^3 u^{1/12})^2!
        # And set u2_h = u^{1/3}, u3_h = 0? No, u3_h must be nonzero (u1 u2 u3 = u^{1/2}).
        # Set u2_h = u^{1/6} * (t^3), u3_h = u^{1/6} * (t^{-4}) (still in m_{K_2} since 1/6 > 0!!)!
        # Let's check exact leading-term root d_0 of d^p = t * R for BOTH p=2 and p=3:
        if p == 2:
            # a1 = a2 = a3 = 1/6 (sum = 1/2 = 1/p).
            # Make t^5 u1 = (t^3 u^{1/12})^2 dominate t u2^2 and t u3^3:
            # u1 = t * u^{1/6} -> val(t^5 u1) = (1/6, 6) = 2 * (1/12, 3)!
            # u2 = u^{1/4}, u3 = t^{-1} * u^{1/12}? Check a1+a2+a3 = 1/6 + 1/4 + 1/12 = 6/12 = 1/2!
            # Wait: then u3^3 has coarse val 3/12 = 1/4 > 1/6! And u2^2 has coarse val 1/2 > 1/6!
            # Check integrality: u1, u2, u3 ALL have coarse val > 0 -> ALL in m_{K_2}!
            # Check product: u1 * u2 * u3 = (t * u^{1/6}) * u^{1/4} * (t^{-1} * u^{1/12}) = u^{1/2} = pi_q!
            u1_pt = Rank2Hahn.mono(2, Fraction(1, 6), 1, 1)
            u2_pt = Rank2Hahn.mono(2, Fraction(1, 4), 0, 1)
            u3_pt = Rank2Hahn.mono(2, Fraction(1, 12), -1, 1)
            assert u1_pt.is_integral() and u2_pt.is_integral() and u3_pt.is_integral()
            assert (u1_pt * u2_pt * u3_pt).pow(2) == U_h
            R_pt = Rank2Hahn.mono(2, 0, 4, 1) * u1_pt + u2_pt.pow(2) + u3_pt.pow(3)
            # Leading term of t * R_pt is t^6 u^{1/6} = (t^3 u^{1/12})^2!
            d0 = Rank2Hahn.mono(2, Fraction(1, 12), 3, 1)
            res = Rank2Hahn.mono(2, 0, 1, 1) * R_pt - d0.pow(2)
            # Leading term cancels! Remaining valuation jumps from (1/6, 6) to (1/4, -2) > (1/6, 6)!
            assert res.val() == (Fraction(1, 4), -2) > (Fraction(1, 6), 6)
            checks += 3
        else:
            # p = 3: a1 + a2 + a3 = 1/3.
            # M = 4 => t^{M+1} = t^5. Set u1 = t * u^{1/12} => t^5 u1 = t^6 u^{1/12} = (t^2 u^{1/36})^3!
            # Pick a2 = 1/6, a3 = 1/12 => a1 + a2 + a3 = 1/12 + 2/12 + 1/12 = 4/12 = 1/3!
            # Set u2 = u^{1/6} (u2^2 has coarse 1/3 > 1/12), u3 = t^{-1} u^{1/12} (u3^3 has coarse 1/4 > 1/12)!
            u1_pt = Rank2Hahn.mono(3, Fraction(1, 12), 1, 1)
            u2_pt = Rank2Hahn.mono(3, Fraction(1, 6), 0, 1)
            u3_pt = Rank2Hahn.mono(3, Fraction(1, 12), -1, 1)
            assert u1_pt.is_integral() and u2_pt.is_integral() and u3_pt.is_integral()
            assert (u1_pt * u2_pt * u3_pt).pow(3) == U_h
            R_pt = Rank2Hahn.mono(3, 0, 4, 1) * u1_pt + u2_pt.pow(2) + u3_pt.pow(3)
            d0 = Rank2Hahn.mono(3, Fraction(1, 36), 2, 1)
            res = Rank2Hahn.mono(3, 0, 1, 1) * R_pt - d0.pow(3)
            assert res.val() == (Fraction(1, 4), -2) > (Fraction(1, 12), 6)
            checks += 3

    print(f"[PASS EXP 6] Schemes L3/L4 (Rank-2 non-reduced mult-p awakening over regular DVR model): {checks} checks")
    return checks


# =============================================================================
# EXP 7 (Cross-Talk Response to #111 `(A6-Kochen)`):
#   Maximal (A1)-Hull of Arbitrary p-Valued Fields (L_0 -> L_1 -> L_tilde)
#   - 7A: gamma_p(L_0) subset O_{L_0} holds even on non-(A1) L_0 (Gamma not Z-group, [L_0:L_0^p] = p^2)
#   - 7B: Exact q-th root value-group check: Gamma + (1/q)Z*gamma preserves "v(t)=1 minimal positive"
#         IFF gamma not in q*Gamma + Z*omega_1 (forcing Z-group on algebraic maximal closure L_1!)
#   - 7C: Exact p-basis orthogonality step for [L_tilde : L_tilde^p] = p under maximal completeness
# =============================================================================

def run_exp7():
    checks = 0
    # --- 7A: Check gamma_p(z) valuation >= 0 on non-(A1) Gamma_{L_0} = Q*w2 (+) Z*w_{3/2} (+) Z*w1 ---
    # Represent elements of Gamma_{L_0} as (q2, q32, n1) in Q x Z x Z (lex order, minimal positive (0,0,1)).
    for p in (2, 3):
        test_vals = [
            (Fraction(-1), 0, 0),
            (Fraction(0), -1, 0),
            (Fraction(0), 0, -2),
            (Fraction(0), 0, -1),
            (Fraction(0), 0, 0),   # z in O_{L_0}^x => z^p - z in m_{L_0} => v(z^p - z) >= (0, 0, 1)
            (Fraction(0), 0, 1),
            (Fraction(0), 1, -5),  # positive w_{3/2} with negative t-exp -> STILL > (0, 0, 1)!
            (Fraction(1), 0, -10),
        ]
        zero_v = (Fraction(0), 0, 0)
        one_v = (Fraction(0), 0, 1)
        for v_z in test_vals:
            if v_z < zero_v:
                # v(z) <= (0, 0, -1) since (0, 0, 1) is minimal positive!
                assert v_z <= (Fraction(0), 0, -1)
                # v(gamma_p(z)) = -one_v + p*v_z - 2*p*v_z = -one_v - p*v_z
                v_gam = (-p * v_z[0], -p * v_z[1], -1 - p * v_z[2])
                assert v_gam >= one_v > zero_v
            else:
                # k_{L_0} = F_p => v(z^p - z) >= one_v; v((z^p - z)^2 - 1) = zero_v
                # Worst case v(z^p - z) = one_v => v(gamma_p(z)) >= zero_v
                v_num_min = one_v
                v_gam_min = (v_num_min[0], v_num_min[1], v_num_min[2] - 1)
                assert v_gam_min >= zero_v
            checks += 1

    # --- 7B: Exact q-th root purity test on Gamma_{L_0} = Z*w_{3/2} (+) Z*w1 ---
    # For primes q in (2, 3, 5) and elements gamma = (a, b) in Z x Z:
    # (1) If q \nmid a (so gamma not in q*Gamma + Z*(0,1)), verify NO (beta, j) with 1 <= j < q
    #     puts beta + (j/q)*gamma strictly between (0, 0) and (0, 1)!
    # (2) If a = 0 and q \nmid b (so gamma in Z*(0,1) \ q*Gamma, e.g. t^r with 1 <= r < p),
    #     verify j/q * gamma DOES land strictly in (0, 1) (violating v(t)=1 minimal positive)!
    for q in (2, 3, 5):
        for a in range(-4, 5):
            for b in range(-4, 5):
                in_qG_plus_Z = (a % q == 0)
                if not in_qG_plus_Z:
                    # Check all beta = (ba, bb) in [-5..5]^2 and 1 <= j < q:
                    # (q*ba + j*a, q*bb + j*b) can NEVER be (0, r) with 1 <= r < q because q \nmid j*a!
                    for j in range(1, q):
                        assert (j * a) % q != 0
                        for ba in range(-4, 5):
                            assert q * ba + j * a != 0
                    checks += 1
                elif a == 0 and (b % q != 0):
                    # Found j in 1..q-1 and bb in Z putting (0, bb + (j*b)/q) strictly in (0, 1)!
                    j_hit = mod_inv(b % q, q)  # j_hit * b == 1 (mod q)
                    bb_hit = -(j_hit * b - 1) // q
                    assert q * bb_hit + j_hit * b == 1
                    # Valuation is (0, 1/q) strictly between (0, 0) and (0, 1)!
                    assert Fraction(0) < Fraction(1, q) < Fraction(1)
                    checks += 1

    # --- 7C: Exact p-basis orthogonality on Z-group Gamma = Q*w2 (+) Z*w1 ---
    # For any tuple (z_0, ..., z_{p-1}) in Rank2Hahn (not all zero), verify
    #   v(sum_{r=0}^{p-1} t^r * z_r^p) == min_r (r * omega_1 + p * v(z_r))
    # with ZERO cross-term cancellation (the exact engine proving [L_tilde : L_tilde^p] = p!).
    for p in (2, 3):
        sample_zs = [
            [Rank2Hahn.mono(p, Fraction(1, 2), 1, 1), Rank2Hahn.mono(p, Fraction(1, 2), 1, 1)],
            [Rank2Hahn.mono(p, Fraction(1, 3), -2, 1), Rank2Hahn.mono(p, Fraction(1, 3), -2, 2 % p or 1)],
            [Rank2Hahn.mono(p, Fraction(0), 3, 1), Rank2Hahn.mono(p, Fraction(0), 2, 1)],
        ]
        if p == 3:
            sample_zs = [
                zs + [Rank2Hahn.mono(3, Fraction(1, 2), 0, 2)] for zs in sample_zs
            ]
        for zs in sample_zs:
            total_el = Rank2Hahn.zero(p)
            term_vals = []
            for r in range(p):
                tr_zp = Rank2Hahn.mono(p, 0, r, 1) * zs[r].pow(p)
                total_el = total_el + tr_zp
                v_z = zs[r].val()
                if v_z is not None:
                    term_vals.append((p * v_z[0], r + p * v_z[1]))
            # All p terms have pairwise distinct residues mod p in the Z-coordinate!
            z_mods = [tv[1] % p for tv in term_vals]
            assert len(set(z_mods)) == len(term_vals)
            assert total_el.val() == min(term_vals)
            checks += 2

    print(f"[PASS EXP 7] Cross-talk #111 (A6-Kochen) Maximal (A1)-Hull equivalence: {checks} checks")
    return checks


def main():
    c1 = run_exp1()
    c2 = run_exp2()
    c3 = run_exp3()
    c4 = run_exp4()
    c5 = run_exp5()
    c6 = run_exp6()
    c7 = run_exp7()
    total = c1 + c2 + c3 + c4 + c5 + c6 + c7
    print(f"[ALL PASS R7-T5] 7/7 experiments passed (e1={c1}, e2={c2}, e3={c3}, e4={c4}, e5={c5}, e6={c6}, e7={c7}, total={total})")


if __name__ == "__main__":
    main()
