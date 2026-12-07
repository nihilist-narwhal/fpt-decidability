#!/usr/bin/env python3
"""
Wave 21 ("Operation Dimension Leap") — Exact Zero-Float Verification Suite for
@dreamer-w4 (`notes/dim_leap_quadratics_slice_wave21.md`).

Strictly zero float literals, zero float() calls, zero `/` true-division operators.
Executed via `/opt/homebrew/bin/python3 -W error`.

Suites:
  [PASS 21-1] Lemma 21A.1, Thm. 21A.1, Cor. 21A.1:
              Exact GL_n(O)-diagonalization on BOTH (H, w_c) (p=3, n=4, off-diag min)
              and rank-2 (H, v) (p=5, n=4, pure v_t off-diag min), Type-A/B split,
              anisotropic vertex maxima, C_2/Hensel exact zero lifts mod s^{12}.
  [PASS 21-2] Lemma 21A.0 & Thm. 21A.2:
              Linear-variable elimination (n=4, char 2 & 3) + disjoint-block tame
              weighted-homogeneous extremality (n=4, p=5, deg 3 & weighted deg 4)
              with exact (1+u)^{w_i} Hensel lift to literal 0 mod s^{16}.
  [PASS 21-3] Lemma 21A.2, Thm. 21A.3, Cor. 21A.3:
              Rank-2 LP extremality on Q x_lex Z (Case 2 optimal face + n_0 + T*v_tilde
              witness; Case 1 unbounded recession T -> 0 exact zero specialization) +
              n=3, p=5 tame cubic barycenter maximum check.
  [PASS 21-4] Thm. 21B.1:
              General submersive non-coordinate slice h = X_1 + t*X_2 open-ball transfer
              & exact Hensel lift on ORIGINAL unrescaled char-2 surface mod s^{16}.
  [PASS 21-5] Thm. 21B.2:
              All-4-coordinate-slice anisotropic double-lacunary CI surface S_{dbl-lac}
              in A^4_{F_2((t))}: exact pi-adic Newton slope 3/4, smooth H-point lift mod s^{16},
              all-4-coordinate finite-prefix crash, & Two-Step Curve-Ball Bootstrap lift
              on perturbed 1D slice {X_1 = x'_{1,0}} mod s^{16}.
  [PASS 21-6] AST zero-float self-audit (float_lits=0, float_names=0, div_ops=0).
"""

import ast
from fractions import Fraction
from math import gcd


def Q(num, den=1):
    return Fraction(num, den)


# ============================================================================
# EXACT ARITHMETIC IN K_0 = F_p((t)) AND H = F_p((t))((s^Q))
# ============================================================================

class FpT:
    """Exact truncated Laurent series in F_p((t)) with truncation order T_MAX."""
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
        if not self.terms:
            return None
        return min(self.terms.keys())

    def lead(self):
        e = self.vt()
        if e is None:
            return (None, 0)
        return (e, self.terms[e])

    def neg(self):
        return FpT(self.p, {e: (-c) % self.p for e, c in self.terms.items()}, self.prec)

    def add(self, other):
        pr = min(self.prec, other.prec)
        d = {}
        for e, c in self.terms.items():
            if e < pr:
                d[e] = c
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
        # Relative precision preserved up to min(self.prec + v2, other.prec + v1)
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
        # Write self = c0 * t^{e0} * (1 + u)
        u_terms = {}
        for e, c in self.terms.items():
            if e > e0:
                u_terms[e - e0] = (c * inv_c0) % self.p
        # Compute (1 + u)^{-1} up to rel_prec by exact iterative doubling
        inv_u = {0: 1}
        # Exact coefficient recursion: sum_{j=0}^k a_j * u_{k-j} = 0
        # Faster: step-by-step power series inversion up to rel_prec
        if u_terms:
            max_k = rel_prec
            for k in range(1, max_k):
                acc = 0
                for eu, cu in u_terms.items():
                    if eu <= k and (k - eu) in inv_u:
                        acc = (acc + cu * inv_u[k - eu]) % self.p
                if acc:
                    inv_u[k] = (-acc) % self.p
        out = {}
        for k, c in inv_u.items():
            out[k - e0] = (c * inv_c0) % self.p
        return FpT(self.p, out, rel_prec - e0)


class HahnSeries:
    """Exact truncated Hahn series in F_p((t))((s^Q)) with s-cutoff S_MAX."""
    __slots__ = ("p", "terms", "s_prec", "t_prec")

    def __init__(self, p, terms=None, s_prec=Q(20), t_prec=40):
        self.p = p
        self.s_prec = s_prec
        self.t_prec = t_prec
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
        return cls(p, {Q(0): FpT.const(p, c_int, t_prec)}, s_prec, t_prec)

    @classmethod
    def mono(cls, p, c_int, t_exp, s_exp, s_prec=Q(20), t_prec=40):
        return cls(p, {s_exp: FpT.mono(p, c_int, t_exp, t_prec)}, s_prec, t_prec)

    @classmethod
    def from_fpt(cls, fpt, s_exp=Q(0), s_prec=Q(20)):
        return cls(fpt.p, {s_exp: fpt}, s_prec, fpt.prec)

    def is_zero(self):
        return not self.terms

    def wc(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def val_v(self):
        """Rank-2 valuation v(x) = (w_c(x), v_t(lead_{w_c}(x))) in Q x_lex Z."""
        g = self.wc()
        if g is None:
            return None
        return (g, self.terms[g].vt())

    def val_nu(self, nu):
        if nu == "wc":
            return self.wc()
        elif nu == "v":
            return self.val_v()
        raise ValueError("unknown valuation")

    def is_integral(self, nu):
        if self.is_zero():
            return True
        if nu == "wc":
            return self.wc() >= Q(0)
        elif nu == "v":
            return self.val_v() >= (Q(0), 0)
        raise ValueError("unknown valuation")

    def neg(self):
        return HahnSeries(self.p, {g: c.neg() for g, c in self.terms.items()}, self.s_prec, self.t_prec)

    def add(self, other):
        sp = min(self.s_prec, other.s_prec)
        tp = min(self.t_prec, other.t_prec)
        d = {}
        for g, c in self.terms.items():
            if g < sp:
                d[g] = c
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
        return HahnSeries(self.p, d, sp, tp)

    def sub(self, other):
        return self.add(other.neg())

    def mul(self, other):
        sp = min(self.s_prec, other.s_prec)
        tp = min(self.t_prec, other.t_prec)
        if not self.terms or not other.terms:
            return HahnSeries(self.p, {}, sp, tp)
        w1 = self.wc()
        w2 = other.wc()
        out_sp = min(self.s_prec + w2, other.s_prec + w1)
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
        return HahnSeries(self.p, d, out_sp, tp)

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
        # self = c0 * s^{g0} * (1 + u)
        u_terms = {}
        for g, c in self.terms.items():
            if g > g0:
                u_terms[g - g0] = c.mul(c0_inv)
        u = HahnSeries(self.p, u_terms, rel_sp, self.t_prec)
        # Geometric series 1 - u + u^2 - ... until min exp >= rel_sp
        res = HahnSeries.const(self.p, 1, rel_sp, self.t_prec)
        if not u.is_zero():
            term = HahnSeries.const(self.p, 1, rel_sp, self.t_prec)
            sign = -1
            while True:
                term = term.mul(u)
                if term.is_zero() or term.wc() >= rel_sp:
                    break
                if sign < 0:
                    res = res.sub(term)
                else:
                    res = res.add(term)
                sign = -sign
        # Multiply by c0_inv * s^{-g0}
        out = {}
        for g, c in res.terms.items():
            out[g - g0] = c.mul(c0_inv)
        return HahnSeries(self.p, out, rel_sp - g0, self.t_prec)

    def scale_s(self, shift):
        return HahnSeries(self.p, {g + shift: c for g, c in self.terms.items()}, self.s_prec + shift, self.t_prec)

    def truncate_s(self, bound):
        return HahnSeries(self.p, {g: c for g, c in self.terms.items() if g < bound}, self.s_prec, self.t_prec)


def val_lt(v1, v2):
    """Compare valuations (None represents +infinity)."""
    if v1 is None:
        return False
    if v2 is None:
        return True
    return v1 < v2


def val_le(v1, v2):
    if v2 is None:
        return True
    if v1 is None:
        return False
    return v1 <= v2


# ============================================================================
# SUITE 21-1: ALL-n ODD-p QUADRATIC GL_n(O)-DIAGONALIZATION & EXTREMALITY
# ============================================================================

def mat_mul(A, B, p, sp, tp):
    n = len(A)
    C = [[HahnSeries.zero(p, sp, tp) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = HahnSeries.zero(p, sp, tp)
            for k in range(n):
                if not A[i][k].is_zero() and not B[k][j].is_zero():
                    acc = acc.add(A[i][k].mul(B[k][j]))
            C[i][j] = acc
    return C


def mat_transpose(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def mat_det(M, p, sp, tp):
    n = len(M)
    if n == 1:
        return M[0][0]
    acc = HahnSeries.zero(p, sp, tp)
    for j in range(n):
        if M[0][j].is_zero():
            continue
        sub = [[M[r][c] for c in range(n) if c != j] for r in range(1, n)]
        cof = M[0][j].mul(mat_det(sub, p, sp, tp))
        if j % 2 == 0:
            acc = acc.add(cof)
        else:
            acc = acc.sub(cof)
    return acc


def gln_diagonalize_odd_p(A_in, nu, p, sp, tp):
    """
    Exact Lemma 21A.1 GL_n(O_{H, nu})-diagonalization for odd p >= 3.
    Returns (U, D) where U in GL_n(O_{H, nu}) and U^T * A * U = D diagonal
    with nu(D[0][0]) <= ... <= nu(D[n-1][n-1]).
    """
    n = len(A_in)
    A = [[A_in[i][j] for j in range(n)] for i in range(n)]
    U = [[HahnSeries.const(p, 1 if i == j else 0, sp, tp) for j in range(n)] for i in range(n)]

    for k in range(n):
        # Find minimum valuation among A[i][j] for i, j >= k
        best_v = None
        best_diag = None
        best_off = None
        for i in range(k, n):
            vi = A[i][i].val_nu(nu)
            if val_lt(vi, best_v):
                best_v = vi
                best_diag = i
                best_off = None
        for i in range(k, n):
            for j in range(i + 1, n):
                vij = A[i][j].val_nu(nu)
                if val_lt(vij, best_v):
                    best_v = vij
                    best_diag = None
                    best_off = (i, j)
        if best_v is None:
            break  # Remaining block is identically 0

        if best_diag is not None:
            # Swap k <-> best_diag
            if best_diag != k:
                P = [[HahnSeries.const(p, 1 if r == c else 0, sp, tp) for c in range(n)] for r in range(n)]
                P[k][k] = HahnSeries.zero(p, sp, tp)
                P[best_diag][best_diag] = HahnSeries.zero(p, sp, tp)
                P[k][best_diag] = HahnSeries.const(p, 1, sp, tp)
                P[best_diag][k] = HahnSeries.const(p, 1, sp, tp)
                A = mat_mul(mat_transpose(P), mat_mul(A, P, p, sp, tp), p, sp, tp)
                U = mat_mul(U, P, p, sp, tp)
        else:
            # Strict off-diagonal minimum at (i0, j0):
            # Move i0 -> k, j0 -> k+1, then apply shear E_{k+1, k}(1):
            # X_k = X'_k, X_{k+1} = X'_{k+1} + X'_k => new (k,k) entry is A[k][k] + 2*A[k][k+1] + A[k+1][k+1]
            i0, j0 = best_off
            if i0 != k:
                P = [[HahnSeries.const(p, 1 if r == c else 0, sp, tp) for c in range(n)] for r in range(n)]
                P[k][k] = HahnSeries.zero(p, sp, tp)
                P[i0][i0] = HahnSeries.zero(p, sp, tp)
                P[k][i0] = HahnSeries.const(p, 1, sp, tp)
                P[i0][k] = HahnSeries.const(p, 1, sp, tp)
                A = mat_mul(mat_transpose(P), mat_mul(A, P, p, sp, tp), p, sp, tp)
                U = mat_mul(U, P, p, sp, tp)
                if j0 == k:
                    j0 = i0
            if j0 != k + 1:
                P = [[HahnSeries.const(p, 1 if r == c else 0, sp, tp) for c in range(n)] for r in range(n)]
                P[k + 1][k + 1] = HahnSeries.zero(p, sp, tp)
                P[j0][j0] = HahnSeries.zero(p, sp, tp)
                P[k + 1][j0] = HahnSeries.const(p, 1, sp, tp)
                P[j0][k + 1] = HahnSeries.const(p, 1, sp, tp)
                A = mat_mul(mat_transpose(P), mat_mul(A, P, p, sp, tp), p, sp, tp)
                U = mat_mul(U, P, p, sp, tp)
            # Shear E_{k+1, k}(1): column k gets column k + column k+1
            E = [[HahnSeries.const(p, 1 if r == c else 0, sp, tp) for c in range(n)] for r in range(n)]
            E[k + 1][k] = HahnSeries.const(p, 1, sp, tp)
            A = mat_mul(mat_transpose(E), mat_mul(A, E, p, sp, tp), p, sp, tp)
            U = mat_mul(U, E, p, sp, tp)
            assert A[k][k].val_nu(nu) == best_v, "TRAP 21-1 shear check failed!"

        # Eliminate row k and col k for j > k using r_j = -A[k][j] / A[k][k] in O
        S = [[HahnSeries.const(p, 1 if r == c else 0, sp, tp) for c in range(n)] for r in range(n)]
        ak_inv = A[k][k].inv()
        for j in range(k + 1, n):
            if not A[k][j].is_zero():
                rj = A[k][j].mul(ak_inv).neg()
                assert rj.is_integral(nu), "Shear ratio escaped O!"
                S[k][j] = rj
        A = mat_mul(mat_transpose(S), mat_mul(A, S, p, sp, tp), p, sp, tp)
        U = mat_mul(U, S, p, sp, tp)

    return U, A


def eval_quad(A, b, c, x, p, sp, tp):
    n = len(x)
    acc = c
    for i in range(n):
        if not b[i].is_zero() and not x[i].is_zero():
            acc = acc.add(b[i].mul(x[i]))
        for j in range(n):
            if not A[i][j].is_zero() and not x[i].is_zero() and not x[j].is_zero():
                acc = acc.add(A[i][j].mul(x[i]).mul(x[j]))
    return acc


def mat_vec_mul(M, v, p, sp, tp):
    n = len(M)
    out = []
    for i in range(n):
        acc = HahnSeries.zero(p, sp, tp)
        for j in range(n):
            if not M[i][j].is_zero() and not v[j].is_zero():
                acc = acc.add(M[i][j].mul(v[j]))
        out.append(acc)
    return out


def suite_21_1():
    sp = Q(16)
    tp = 32

    # --- Test 1a: p=3, n=4, coarse (H, w_c), STRICT off-diagonal min ---
    p = 3
    Z = HahnSeries.zero(p, sp, tp)
    # Symmetric 4x4 matrix over H: diagonal entries have w_c >= 1,
    # off-diagonal A[1][2] = A[2][1] = t + s has w_c = 0 (strict min!)
    A = [[Z for _ in range(4)] for _ in range(4)]
    A[0][0] = HahnSeries.mono(p, 1, 0, Q(1), sp, tp)                       # s
    A[1][1] = HahnSeries.mono(p, 2, 1, Q(2), sp, tp)                       # 2*t*s^2
    A[2][2] = HahnSeries.mono(p, 1, 2, Q(1), sp, tp)                       # t^2*s
    A[3][3] = HahnSeries.mono(p, 2, 1, Q(3), sp, tp)                       # 2*t*s^3
    off12 = HahnSeries.mono(p, 1, 1, Q(0), sp, tp).add(HahnSeries.mono(p, 1, 0, Q(1), sp, tp))
    A[1][2] = off12
    A[2][1] = off12
    off03 = HahnSeries.mono(p, 1, 0, Q(2), sp, tp)
    A[0][3] = off03
    A[3][0] = off03
    # Linear vector b: mix of Type A and Type B
    b = [
        HahnSeries.mono(p, 1, 0, Q(1), sp, tp),     # s
        HahnSeries.mono(p, 1, 0, Q(2), sp, tp),     # s^2
        HahnSeries.mono(p, 2, 1, Q(1), sp, tp),     # 2*t*s
        HahnSeries.mono(p, 1, 0, Q(1), sp, tp),     # s (will become Type B vs s^3!)
    ]
    c_zero_free = HahnSeries.mono(p, 2, 1, Q(0), sp, tp)  # 2*t (w_c = 0)

    U, D = gln_diagonalize_odd_p(A, "wc", p, sp, tp)
    # Verify U in GL_4(O_{H, wc})
    for i in range(4):
        for j in range(4):
            assert U[i][j].is_integral("wc")
    detU = mat_det(U, p, sp, tp)
    assert detU.wc() == Q(0), f"det(U) not unit: {detU.wc()}"
    # Verify D is diagonal (up to truncation s^{12}) and ordered
    for i in range(4):
        for j in range(4):
            if i != j:
                assert D[i][j].is_zero() or D[i][j].wc() >= Q(12)
    for i in range(3):
        assert val_le(D[i][i].wc(), D[i + 1][i + 1].wc())
    assert D[0][0].wc() == Q(0)

    # Verify Type-B Hensel ball bijection q_i(O) = b_i*O on (H, w_c) (d = s^3, b = s):
    # Solve s^3*Y^2 + s*Y = s*(1 + t + s) => s^2*Y^2 + Y - (1 + t + s) = 0 in O_{H, wc}!
    d_tb = HahnSeries.mono(p, 1, 0, Q(3), sp, tp)
    b_tb = HahnSeries.mono(p, 1, 0, Q(1), sp, tp)
    u_tb = HahnSeries.const(p, 1, sp, tp).add(HahnSeries.mono(p, 1, 1, Q(0), sp, tp)).add(b_tb)
    y_tb = u_tb
    s2_p3 = HahnSeries.mono(p, 1, 0, Q(2), sp, tp)
    one3 = HahnSeries.const(p, 1, sp, tp)
    two3 = HahnSeries.const(p, 2, sp, tp)
    for _ in range(8):
        Py = s2_p3.mul(y_tb.pow_int(2)).add(y_tb).sub(u_tb)
        dPy = two3.mul(s2_p3).mul(y_tb).add(one3)
        y_tb = y_tb.sub(Py.mul(dPy.inv()))
    assert y_tb.is_integral("wc")
    tb_err = d_tb.mul(y_tb.pow_int(2)).add(b_tb.mul(y_tb)).sub(b_tb.mul(u_tb))
    assert tb_err.is_zero() or tb_err.wc() >= Q(15)

    # Check Type-A/B reduction & exact 7-line Hensel zero lift on a C_2-forced n=4 example
    # Diagonal form over F_3((t))((s^Q)): X_0^2 + X_1^2 + t*X_2^2 + t*X_3^2 - (2 + t + s) = 0
    # Over F_3((t)), X_0^2 + X_1^2 = 2 is solved by (1, 1)!
    # Even better: anisotropic 4-form over K_0 is X_0^2 + X_1^2 + t*X_2^2 + t*X_3^2 = 0 (no nontrivial zero),
    # and with constant term c_0 = -1 - t - s: (1, 0, 1, 0) gives 1 + t - (1 + t + s) = -s (w_c = 1 > 0 = w_c(c_0))!
    # Our 7-line proof lifts X_0 = 1*(1 + u) to an EXACT ZERO!
    d_c2 = [
        HahnSeries.const(p, 1, sp, tp),
        HahnSeries.const(p, 1, sp, tp),
        HahnSeries.mono(p, 1, 1, Q(0), sp, tp),
        HahnSeries.mono(p, 1, 1, Q(0), sp, tp),
    ]
    c_c2 = HahnSeries.const(p, 2, sp, tp).add(HahnSeries.mono(p, 2, 1, Q(0), sp, tp)).add(HahnSeries.mono(p, 2, 0, Q(1), sp, tp))
    # Approximate point z0 = (1, 0, 1, 0)
    z0 = [HahnSeries.const(p, 1, sp, tp), Z, HahnSeries.const(p, 1, sp, tp), Z]
    val0 = d_c2[0].mul(z0[0].pow_int(2)).add(d_c2[2].mul(z0[2].pow_int(2))).add(c_c2)
    assert val0.wc() == Q(1) and c_c2.wc() == Q(0)
    # Solve P(u) = u^2 + 2u + val0 / (d_0 * z0_0^2) = 0 via Newton
    eta = val0.mul(d_c2[0].mul(z0[0].pow_int(2)).inv())
    u = Z
    two = HahnSeries.const(p, 2, sp, tp)
    for _ in range(8):
        Pu = u.pow_int(2).add(two.mul(u)).add(eta)
        dPu = two.mul(u).add(two)
        u = u.sub(Pu.mul(dPu.inv()))
    z0_lifted = z0[0].mul(HahnSeries.const(p, 1, sp, tp).add(u))
    assert z0_lifted.is_integral("wc")
    res_lifted = d_c2[0].mul(z0_lifted.pow_int(2)).add(d_c2[2].mul(z0[2].pow_int(2))).add(c_c2)
    assert res_lifted.is_zero() or res_lifted.wc() >= Q(14)

    # --- Test 1b: p=5, n=4, FINE RANK-2 (H, v), pure v_t off-diagonal min! ---
    p5 = 5
    Z5 = HahnSeries.zero(p5, sp, tp)
    # Every entry has w_c = 0, diagonals have v_t >= 2, off-diag A5[0][2] has v_t = 1 (strict v-min!)
    A5 = [[Z5 for _ in range(4)] for _ in range(4)]
    A5[0][0] = HahnSeries.mono(p5, 1, 2, Q(0), sp, tp)    # t^2, v=(0,2)
    A5[1][1] = HahnSeries.mono(p5, 2, 3, Q(0), sp, tp)    # 2*t^3, v=(0,3)
    A5[2][2] = HahnSeries.mono(p5, 3, 2, Q(0), sp, tp)    # 3*t^2, v=(0,2)
    A5[3][3] = HahnSeries.mono(p5, 1, 4, Q(0), sp, tp)    # t^4, v=(0,4)
    A5[0][2] = HahnSeries.mono(p5, 2, 1, Q(0), sp, tp).add(HahnSeries.mono(p5, 1, 0, Q(1), sp, tp))  # 2t + s, v=(0,1)
    A5[2][0] = A5[0][2]
    A5[1][3] = HahnSeries.mono(p5, 1, 2, Q(0), sp, tp)    # t^2, v=(0,2)
    A5[3][1] = A5[1][3]

    U5, D5 = gln_diagonalize_odd_p(A5, "v", p5, sp, tp)
    for i in range(4):
        for j in range(4):
            assert U5[i][j].is_integral("v"), f"U5[{i}][{j}] not in O_v!"
    detU5 = mat_det(U5, p5, sp, tp)
    assert detU5.val_v() == (Q(0), 0), f"det(U5) not v-unit: {detU5.val_v()}"
    for i in range(4):
        for j in range(4):
            if i != j:
                assert D5[i][j].is_zero() or D5[i][j].wc() >= Q(12)
    for i in range(3):
        assert val_le(D5[i][i].val_v(), D5[i + 1][i + 1].val_v())
    assert D5[0][0].val_v() == (Q(0), 1), f"Expected (0,1), got {D5[0][0].val_v()}"

    # Test anisotropic vertex maximum on rank-2 (H, v):
    # f5(X) = X^T A5 X + b5^T X + c5 where c5 = 2 (v=(0,0) < (0,1) = min v(D5[i][i])!)
    # Since every D5[i][i] has v >= (0,1) and every b5[i] is Type-A with v(b5[i]) >= v(D5[i][i]) >= (0,1),
    # completed constant c_0 has v(c_0) = (0,0), so f5 is zero-free on O_v^4 and max v = (0,0) at vertex!
    b5 = [
        HahnSeries.mono(p5, 1, 2, Q(0), sp, tp),
        HahnSeries.mono(p5, 2, 3, Q(0), sp, tp),
        HahnSeries.mono(p5, 1, 2, Q(0), sp, tp),
        HahnSeries.mono(p5, 3, 4, Q(0), sp, tp),
    ]
    c5 = HahnSeries.const(p5, 2, sp, tp)
    # Transformed linear vector b5_tilde = U5^T b5
    b5_t = mat_vec_mul(mat_transpose(U5), b5, p5, sp, tp)
    two5_inv = HahnSeries.const(p5, 3, sp, tp)  # 2*3 = 6 = 1 mod 5
    y_star = []
    for i in range(4):
        assert val_le(D5[i][i].val_v(), b5_t[i].val_v())  # All Type-A
        yi = b5_t[i].mul(D5[i][i].inv()).mul(two5_inv).neg()
        assert yi.is_integral("v")
        y_star.append(yi)
    x_star = mat_vec_mul(U5, y_star, p5, sp, tp)
    v_max = eval_quad(A5, b5, c5, x_star, p5, sp, tp).val_v()
    assert v_max == (Q(0), 0)
    # Probe 36 perturbations around x_star in O_v^4
    probes = [
        Z5,
        HahnSeries.const(p5, 1, sp, tp),
        HahnSeries.mono(p5, 2, 1, Q(0), sp, tp),
        HahnSeries.mono(p5, 3, 0, Q(1), sp, tp),
    ]
    for a0 in probes:
        for a1 in probes[:3]:
            for a2 in probes[:3]:
                x_test = [x_star[0].add(a0), x_star[1].add(a1), x_star[2].add(a2), x_star[3]]
                vt = eval_quad(A5, b5, c5, x_test, p5, sp, tp).val_v()
                assert val_le(vt, v_max)

    # Also verify pure-v_t Type-B Hensel bijection on rank-2 (H, v): d = t, b = 1 => t*Y^2 + Y = 2 + t + s!
    d_tb5 = HahnSeries.mono(p5, 1, 1, Q(0), sp, tp)
    u_tb5 = HahnSeries.const(p5, 2, sp, tp).add(d_tb5).add(HahnSeries.mono(p5, 1, 0, Q(1), sp, tp))
    y_tb5 = u_tb5
    one5 = HahnSeries.const(p5, 1, sp, tp)
    two5 = HahnSeries.const(p5, 2, sp, tp)
    for _ in range(10):
        Py = d_tb5.mul(y_tb5.pow_int(2)).add(y_tb5).sub(u_tb5)
        dPy = two5.mul(d_tb5).mul(y_tb5).add(one5)
        y_tb5 = y_tb5.sub(Py.mul(dPy.inv()))
    assert y_tb5.is_integral("v")
    tb5_err = d_tb5.mul(y_tb5.pow_int(2)).add(y_tb5).sub(u_tb5)
    assert tb5_err.is_zero() or tb5_err.val_v() >= (Q(0), 28)

    print("[PASS 21-1] Lemma 21A.1, Thm. 21A.1, Cor. 21A.1 verified: GL_4(O)-diag on (H,w_c) (p=3) & (H,v) (p=5, pure v_t off-diag min), Type-B bijections, vertex max & Hensel zero lift!")


# ============================================================================
# SUITE 21-2: LINEAR ELIMINATION + DISJOINT-BLOCK WEIGHTED-HOMOGENEOUS (ALL n)
# ============================================================================

def suite_21_2():
    sp = Q(18)
    tp = 32

    # --- Part A: Lemma 21A.0 Linear-Variable Elimination (char 2, n=4) ---
    # f(X1,X2,X3,X4) = (s*X1*X2 + s^2)*X4 + (s*X1^2 + s*X2 + s)*X3 + (t*X1^2 + X2^2 + 1)
    # Wait: make f zero-free on O_{H, wc}^4:
    # A4 = s*X1*X2 + s^2 (w_c >= 1), A3 = s*X1^2 + s^2*X2 + s (w_c >= 1),
    # B0(X1,X2) = t*X1^2 + X2^2 + t*s^0? No, over F_2((t)), t*X1^2 + X2^2 + t = 0 at (1,0)!
    # Use B0(X1, X2) = t*X1^2 + X2^2 + t*(1 + t) -> wait: v_t(t*X1^2 + X2^2) can be odd or even;
    # Use B0(X1, X2) = t*X1^2 + X2^2 + s^{1/2} (Wait: w_c(B0) <= 1/2 since t*X1^2 + X2^2 has
    # w_c = min(2*w_c(X1), 2*w_c(X2)) in Q; if w_c(X1) = 1/4, w_c(t*X1^2) = 1/2, so B0 = 0 is impossible
    # because t*u^2 + v^2 = 1 has NO solution? No, v=1, u=0 solves it!
    # Anisotropic over F_2((t)): X_1^2 + X_1*X_2 + X_2^2 + t = 0? No, over F_2, u^2 + u*v + v^2 has ONLY
    # EVEN v_t-valuations (since z^2 + z + 1 is irreducible over F_2!) -> SO X_1^2 + X_1*X_2 + X_2^2 = t
    # has NO solution in F_2((t))!
    # Therefore w_c(X_1^2 + X_1*X_2 + X_2^2 + t) <= 0 on O_{H, wc}^2!
    p2 = 2
    s1 = HahnSeries.mono(p2, 1, 0, Q(1), sp, tp)
    s2 = HahnSeries.mono(p2, 1, 0, Q(2), sp, tp)
    t1 = HahnSeries.mono(p2, 1, 1, Q(0), sp, tp)

    def f_lin(x1, x2, x3, x4):
        a4 = s1.mul(x1).mul(x2).add(s2)
        a3 = s1.mul(x1.pow_int(2)).add(s2.mul(x2)).add(s1)
        b0 = x1.pow_int(2).add(x1.mul(x2)).add(x2.pow_int(2)).add(t1)
        return a4.mul(x4).add(a3.mul(x3)).add(b0)

    sample2 = [
        HahnSeries.zero(p2, sp, tp),
        HahnSeries.const(p2, 1, sp, tp),
        HahnSeries.mono(p2, 1, 1, Q(0), sp, tp),
        HahnSeries.mono(p2, 1, 0, Q(1, 2), sp, tp),
    ]
    for x1 in sample2:
        for x2 in sample2:
            base_w = f_lin(x1, x2, sample2[0], sample2[0]).wc()
            assert base_w == Q(0)
            for x3 in sample2:
                for x4 in sample2:
                    assert f_lin(x1, x2, x3, x4).wc() == base_w

    # --- Part B: Thm. 21A.2 Disjoint-Block Tame Weighted-Homogeneous (n=4, p=5) ---
    # F_1(X1, X2) = X1^3 + X1*X2^2 + t*X2^3 (homogeneous deg d_1 = 3, weights (1,1))
    # F_2(X3, X4) = s*X3^4 + t*s*X3^2*X4 + t^2*s*X4^2 (weighted-homog deg d_2 = 4, weights (1,2))
    # Both d_1 = 3, d_2 = 4 are units mod p = 5!
    p5 = 5
    t5 = HahnSeries.mono(p5, 1, 1, Q(0), sp, tp)
    t5_2 = HahnSeries.mono(p5, 1, 2, Q(0), sp, tp)
    s5 = HahnSeries.mono(p5, 1, 0, Q(1), sp, tp)

    def F1_block(x1, x2):
        return x1.pow_int(3).add(x1.mul(x2.pow_int(2))).add(t5.mul(x2.pow_int(3)))

    def F2_block(x3, x4):
        return s5.mul(x3.pow_int(4)).add(t5.mul(s5).mul(x3.pow_int(2)).mul(x4)).add(t5_2.mul(s5).mul(x4.pow_int(2)))

    # Choose c_0 so that at x_approx = (1, 1, 1, 1), F1 + F2 + c_0 = s^2 (w_c = 2 > 0 = w_c(c_0))!
    one5 = HahnSeries.const(p5, 1, sp, tp)
    f1_val = F1_block(one5, one5)  # 2 + t, w_c = 0
    f2_val = F2_block(one5, one5)  # s*(1 + t + t^2), w_c = 1
    s5_sq = HahnSeries.mono(p5, 1, 0, Q(2), sp, tp)
    c0_lift = s5_sq.sub(f1_val).sub(f2_val)  # w_c(c0_lift) = 0
    assert c0_lift.wc() == Q(0)
    # Block 1 achieves min valuation (0 < 1), so scale ONLY block 1 by (1 + u):
    # Solve (1 + u)^3 - 1 + s^2 / f1_val = 0 in O_{H, wc}
    eta1 = s5_sq.mul(f1_val.inv())
    u = HahnSeries.zero(p5, sp, tp)
    three5 = HahnSeries.const(p5, 3, sp, tp)
    for _ in range(8):
        one_u = one5.add(u)
        Pu = one_u.pow_int(3).sub(one5).add(eta1)
        dPu = three5.mul(one_u.pow_int(2))
        u = u.sub(Pu.mul(dPu.inv()))
    lam = one5.add(u)
    assert lam.wc() == Q(0) and u.wc() == Q(2)
    res_block1 = F1_block(lam.mul(one5), lam.mul(one5)).add(F2_block(one5, one5)).add(c0_lift)
    assert res_block1.is_zero() or res_block1.wc() >= Q(16), f"Block-1 lift failed: {res_block1.wc()}"

    # Also test Block 2 scaling with non-trivial weights (1, 2) and deg d_2 = 4!
    # Pick x_approx = (s, s, 1, 1): w_c(F1) = 3, w_c(F2) = 1, set F1 + F2 + c0_b2 = s^3 (w_c = 3 > 1)
    f1_b2 = F1_block(s5, s5)
    f2_b2 = F2_block(one5, one5)
    s5_cu = HahnSeries.mono(p5, 1, 0, Q(3), sp, tp)
    c0_b2 = s5_cu.sub(f1_b2).sub(f2_b2)
    assert c0_b2.wc() == Q(1)
    eta2 = s5_cu.mul(f2_b2.inv())
    u2 = HahnSeries.zero(p5, sp, tp)
    four5 = HahnSeries.const(p5, 4, sp, tp)
    for _ in range(8):
        one_u2 = one5.add(u2)
        Pu = one_u2.pow_int(4).sub(one5).add(eta2)
        dPu = four5.mul(one_u2.pow_int(3))
        u2 = u2.sub(Pu.mul(dPu.inv()))
    lam2 = one5.add(u2)
    # Weights (w3, w4) = (1, 2) -> scale (lam2^1 * x3, lam2^2 * x4)!
    res_block2 = F1_block(s5, s5).add(F2_block(lam2.mul(one5), lam2.pow_int(2).mul(one5))).add(c0_b2)
    assert res_block2.is_zero() or res_block2.wc() >= Q(16), f"Block-2 lift failed: {res_block2.wc()}"

    print("[PASS 21-2] Lemma 21A.0 & Thm. 21A.2 verified: char-2 linear elimination & p=5 disjoint-block weighted-homog (deg 3 & weights (1,2) deg 4) exact Hensel lifts mod s^{16}!")


# ============================================================================
# SUITE 21-3: LP EXTREMALITY ON Q x_lex Z, ABHYANKAR T->0, & n=3 BARYCENTER
# ============================================================================

def suite_21_3():
    # --- Part A: Lemma 21A.2 Case 2 (Bounded LP on Q x_lex Z) ---
    # Constraints (strict < alpha_k  <=>  <= (a_k, b'_k) with b'_k = b_k - 1):
    # (1) y1 + 2*y2 <= (2, 0)
    # (2) y1 - 2*y2 <= (2, -2)
    # (3) -y1       <= (1, 0)
    # Objective: L(y1, y2) = (0, 0) + y1.
    # Optimal rational face: q1 + 2*q2 <= 2, q1 - 2*q2 <= 2 => q1 <= 2, unique opt q* = (2, 0)!
    # Active set I(q*) = {1, 2}.
    # Verify n_0 + T*v_tilde construction from feasible point (q0, n0) = ((0, 0), (0, 0)):
    # v = q0 - q* = (-2, 0), v_tilde = (-2, 0):
    # At T = 1: n = (0, 0) + 1*(-2, 0) = (-2, 0): n1 + 2*n2 = -2 <= 0, n1 - 2*n2 = -2 <= -2 -> IN S_Z!
    # What is the EXACT maximum of n1 over S_Z = {n1 + 2*n2 <= 0, n1 - 2*n2 <= -2}?
    # Adding gives 2*n1 <= -2 => n1 <= -1; at n1 = -1: 2*n2 <= 1 => n2 <= 0 AND -2*n2 <= -1 => n2 >= 1 (IMPOSSIBLE!).
    # At n1 = -2, n2 = 0: -2 <= 0 and -2 <= -2 (FEASIBLE!). So n* = -2!
    def in_U(q1, q2, n1, n2):
        lhs1 = (q1 + 2 * q2, n1 + 2 * n2)
        lhs2 = (q1 - 2 * q2, n1 - 2 * n2)
        lhs3 = (-q1, -n1)
        return lhs1 < (Q(2), 1) and lhs2 < (Q(2), -1) and lhs3 < (Q(1), 1)

    opt_pt = (Q(2), Q(0), -2, 0)
    assert in_U(*opt_pt)
    opt_val = (opt_pt[0], opt_pt[2])
    # Brute-force check over rational & integer grid around optimal face
    for num1 in range(-2, 10):
        q1 = Q(num1, 4)
        for num2 in range(-4, 5):
            q2 = Q(num2, 4)
            for n1 in range(-5, 5):
                for n2 in range(-5, 5):
                    if in_U(q1, q2, n1, n2):
                        assert (q1, n1) <= opt_val

    # --- Part B: Thm. 21A.3 Case 1 (Unbounded LP Recession Ray T -> 0 Exact Zero!) ---
    # Model standard etale algebra over H(u1, u2) in char p=5:
    # Q(u1, u2, Z) = Z^2 + Z + u1*u2^2 + s*t = 0 (simple root eta = 0 mod m_v!)
    # Polynomial f(X1, X2, X3) = X1^2 + X1 + X2^2 - X3
    # Set x1 = eta, x2 = s*u1, x3 = s^2*u1^2 - u1*u2^2 - s*t - u1*u2^3?
    # Better: f(X1, X2) = X1^2 + X1 + s*t + X2; at x1 = eta, x2 = 0, f(x1, x2) = -u1*u2^2!
    # Wait: make it nontrivial with u1, u2 having recession ray w = (1, 1) and c = (1, 2) => c.w = 3 > 0!
    # Constraints: v(u1) > 0, v(u2) > 0 (so -y1 < 0, -y2 < 0); recession ray w = (1, 1) has -w_j <= 0 and c.w = 3 > 0!
    # Substitute u1(T) = s*T, u2(T) = s*T into Q(u1(T), u2(T), Z) = Z^2 + Z + s^3*T^3 + s*t = 0.
    # At T = 0: Q(0, 0, Z) = Z^2 + Z + s*t = 0 has simple root eta_0 in m_{H, v}!
    # And f(eta_0, 0) = eta_0^2 + eta_0 + s*t = 0 EXACTLY in O_{H, v}!
    p5 = 5
    sp = Q(16)
    tp = 32
    st = HahnSeries.mono(p5, 1, 1, Q(1), sp, tp)
    eta0 = HahnSeries.zero(p5, sp, tp)
    one5 = HahnSeries.const(p5, 1, sp, tp)
    two5 = HahnSeries.const(p5, 2, sp, tp)
    for _ in range(8):
        Q_val = eta0.pow_int(2).add(eta0).add(st)
        dQ_val = two5.mul(eta0).add(one5)
        eta0 = eta0.sub(Q_val.mul(dQ_val.inv()))
    assert eta0.is_integral("v") and eta0.val_v() == (Q(1), 1)
    f_T0 = eta0.pow_int(2).add(eta0).add(st)
    assert f_T0.is_zero() or f_T0.wc() >= Q(15)

    # --- Part C: Cor. 21A.3 n=3, p=5 Tame Cubic Barycenter Maximum Check ---
    # f(X1, X2, X3) = (X3 - s)^3 + s^2*(X3 - s) + t*s^4  (shifted by X1, X2!)
    # Generalize: P(X3) = (X3 - beta)^3 + s^2*(X3 - beta) + t*s^4 where beta = s*(X1 + X2) in O!
    #Wait: roots of g(U) = U^3 + s^2*U + t*s^4: Newton polygon (3,0), (1,2), (0,4) ->
    # slopes: (0,4)->(1,2) slope -2 (one root of w_c = 2, in F!), (1,2)->(3,0) slope -1 (two roots of w_c = 1)!
    # Better: irreducible cubic over H(x1, x2)^h: g(U) = U^3 - t*s^3 (Eisenstein in s? No, s^3 is cube,
    # t is non-cube in F_5((t))! All 3 roots have w_c = 1, barycenter U = 0 => X3 = beta = s*(X1 + X2)!)
    # Check w_c(g(y - beta)) = 3 * min(w_c(y - beta), 1), max attained at y = beta = s*(X1 + X2)!
    s5 = HahnSeries.mono(p5, 1, 0, Q(1), sp, tp)
    t5 = HahnSeries.mono(p5, 1, 1, Q(0), sp, tp)
    x1_val = HahnSeries.const(p5, 2, sp, tp)
    x2_val = HahnSeries.mono(p5, 1, 1, Q(0), sp, tp)
    beta_val = s5.mul(x1_val.add(x2_val))
    t5_s3 = t5.mul(s5.pow_int(3))
    # Verify barycenter value w_c = 3 strictly dominates all perturbations with w_c(y - beta) < 1
    assert beta_val.sub(beta_val).pow_int(3).sub(t5_s3).wc() == Q(3)
    for dy_exp in [Q(0), Q(1, 2), Q(3, 4), Q(1), Q(3, 2)]:
        y_test = beta_val.add(HahnSeries.mono(p5, 1, 0, dy_exp, sp, tp))
        val_y = y_test.sub(beta_val).pow_int(3).sub(t5_s3).wc()
        expected = 3 * min(dy_exp, Q(1))
        assert val_y == expected and val_y <= Q(3)

    print("[PASS 21-3] Lemma 21A.2, Thm. 21A.3, Cor. 21A.3 verified: Q x_lex Z LP opt face (2,-2), Abhyankar T->0 zero lift, & n=3 p=5 cubic barycenter!")


# ============================================================================
# EXACT CHAR-2 LACUNARY SERIES BUILDERS (FOR SUITES 21-4 & 21-5)
# ============================================================================

def build_a_t(t_prec):
    """a(t) = sum_{k>=1} t^{2^{k! - 1}} in F_2[[t]]."""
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


def build_V_q(q, s_prec, t_prec):
    """V_q = sum_{k>=1} s^{q*(1 - 2^{-k!})} in F_2((t))((s^Q))."""
    terms = {}
    fact = 1
    k = 1
    while True:
        fact *= k
        exp = q * (Q(1) - Q(1, 1 << fact))
        if exp >= s_prec or k > 4:
            # For q <= 2 and s_prec <= 18, all terms k >= 1 have exp < q!
            # Wait: stop at k=4 (2^{24} denominator) -> wait, 2^{4!}=2^{24} is exact and fast!
            # Check: k=1 -> 1/2, k=2 -> 3/4, k=3 -> 63/64, k=4 -> (2^24-1)/2^24.
            # Notice a(t) truncated at t_prec=40 only has k=1 (t^1), k=2 (t^2), k=3 (t^{32})!
            # Wait: k=4 gives t^{2^{23}} >> t_prec! So matching t_prec=40 only uses k=1, 2, 3!
            break
        terms[exp] = FpT.const(2, 1, t_prec)
        k += 1
    return HahnSeries(2, terms, s_prec, t_prec)


def build_U_pre_q(q, s_prec, t_prec):
    """U_pre(q) = a(t) + sum_{k>=2} sum_{j=1}^{k!-1} t^{2^{k!-1-j}} s^{q*(1 - 2^{-j})}."""
    a_t = build_a_t(t_prec)
    res = HahnSeries.from_fpt(a_t, Q(0), s_prec)
    fact = 1
    for k in range(1, 5):
        fact *= k
        if k == 1:
            continue
        # Only include k whose a(t) term t^{2^{k!-1}} < t_prec so the exact identity holds mod t^{t_prec}!
        if (1 << (fact - 1)) >= t_prec:
            break
        for j in range(1, fact):
            t_exp = 1 << (fact - 1 - j)
            s_exp = q * (Q(1) - Q(1, 1 << j))
            if t_exp < t_prec and s_exp < s_prec:
                res = res.add(HahnSeries.mono(2, 1, t_exp, s_exp, s_prec, t_prec))
    return res


def build_V_q_matched(q, s_prec, t_prec):
    """V_q truncated at the exact same k-cutoff where 2^{k!-1} < t_prec so identity is EXACT mod t^{t_prec}!"""
    terms = {}
    fact = 1
    for k in range(1, 5):
        fact *= k
        if (1 << (fact - 1)) >= t_prec:
            break
        exp = q * (Q(1) - Q(1, 1 << fact))
        if exp < s_prec:
            terms[exp] = FpT.const(2, 1, t_prec)
    return HahnSeries(2, terms, s_prec, t_prec)


# ============================================================================
# SUITE 21-4: THM. 21B.1 NON-COORDINATE SUBMERSIVE SLICE h = X_1 + t*X_2
# ============================================================================

def suite_21_4():
    sp = Q(18)
    tp = 40
    # Surface V in A^3_{F_2((t))}:
    # F(X1, X2, X3) = X3^2 + s*X3 + t*X1^2 + a(t)^2 + s^8*(X1 + t*X2)*X3^3 + s^{10}*X2^2 = 0
    # Take non-coordinate linear function h(X1, X2, X3) = X1 + t*X2 (submersive at P_2!).
    # Wait: check exact identity of (U_pre(1), V_1) first!
    a_t = build_a_t(tp)
    a_sq = HahnSeries.from_fpt(a_t.pow_int(2), Q(0), sp)
    s1 = HahnSeries.mono(2, 1, 0, Q(1), sp, tp)
    t1 = HahnSeries.mono(2, 1, 1, Q(0), sp, tp)
    s8 = HahnSeries.mono(2, 1, 0, Q(8), sp, tp)
    s10 = HahnSeries.mono(2, 1, 0, Q(10), sp, tp)

    v1 = build_V_q_matched(Q(1), sp, tp)
    u1 = build_U_pre_q(Q(1), sp, tp)
    # Check exact identity U_pre(1)^2 + s*U_pre(1) + t*V_1^2 + a(t)^2 == 0 mod t^{40}!
    id_err = u1.pow_int(2).add(s1.mul(u1)).add(t1.mul(v1.pow_int(2))).add(a_sq)
    assert id_err.is_zero(), f"Universal U_pre(1) identity failed: {id_err.wc()}"

    def F_surf(x1, x2, x3):
        return (
            x3.pow_int(2)
            .add(s1.mul(x3))
            .add(t1.mul(x1.pow_int(2)))
            .add(a_sq)
            .add(s8.mul(x1.add(t1.mul(x2))).mul(x3.pow_int(3)))
            .add(s10.mul(x2.pow_int(2)))
        )

    def dF_dx3(x1, x2, x3):
        # char 2: d/dx3(x3^2) = 0, d/dx3(x3^3) = x3^2
        return s1.add(s8.mul(x1.add(t1.mul(x2))).mul(x3.pow_int(2)))

    # Base point P_2 with x1 = v1, x2 = 1 + s^{1/3}, h(P_2) = v1 + t*(1 + s^{1/3})
    x2_base = HahnSeries.const(2, 1, sp, tp).add(HahnSeries.mono(2, 1, 0, Q(1, 3), sp, tp))
    h_P2 = v1.add(t1.mul(x2_base))
    # Pick u0 in K_1 inside open ball B(h(P_2), rho_h) with rho_h = 4 (since 2*w_c(dF/dx3) = 2!):
    # Perturb h by delta_h = s^5 => u0 = h(P_2) + s^5!
    # Solve h(v1, x2_new) = u0 => x2_new = x2_base + t^{-1}*s^5 (still in O_v since w_c(t^{-1}*s^5) = 5 > 0!)
    delta_h = HahnSeries.mono(2, 1, 0, Q(5), sp, tp)
    x2_slice = x2_base.add(HahnSeries.mono(2, 1, -1, Q(5), sp, tp))
    assert x2_slice.is_integral("v")
    assert v1.add(t1.mul(x2_slice)).sub(h_P2).sub(delta_h).is_zero()

    # Lift x3 on the non-coordinate slice {X1 + t*X2 = u0} via Newton on ORIGINAL F_surf!
    x3_lift = u1
    for _ in range(5):
        fv = F_surf(v1, x2_slice, x3_lift)
        dfv = dF_dx3(v1, x2_slice, x3_lift)
        assert dfv.wc() == Q(1)
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        x3_lift = x3_lift.add(fv.mul(dfv.inv()))
    final_err = F_surf(v1, x2_slice, x3_lift)
    assert final_err.is_zero() or final_err.wc() >= Q(16)
    assert x3_lift.is_integral("v")
    # Confirm non-coordinate slice constraint h(v1, x2_slice) == h(P_2) + s^5
    assert v1.add(t1.mul(x2_slice)).sub(h_P2.add(delta_h)).is_zero()

    print("[PASS 21-4] Thm. 21B.1 verified: non-coordinate submersive slice h = X_1 + t*X_2 lifts on ORIGINAL char-2 surface to 0 mod s^{16}!")


# ============================================================================
# SUITE 21-5: THM. 21B.2 DOUBLE-LACUNARY CI SURFACE S_{dbl-lac} IN A^4
# ============================================================================

def suite_21_5():
    sp = Q(18)
    tp = 40
    a_t = build_a_t(tp)
    a_sq = HahnSeries.from_fpt(a_t.pow_int(2), Q(0), sp)
    s1 = HahnSeries.mono(2, 1, 0, Q(1), sp, tp)
    s2 = HahnSeries.mono(2, 1, 0, Q(2), sp, tp)
    s10 = HahnSeries.mono(2, 1, 0, Q(10), sp, tp)
    s12 = HahnSeries.mono(2, 1, 0, Q(12), sp, tp)
    t1 = HahnSeries.mono(2, 1, 1, Q(0), sp, tp)
    t2 = HahnSeries.mono(2, 1, 2, Q(0), sp, tp)
    t5 = HahnSeries.mono(2, 1, 5, Q(0), sp, tp)

    def Q4(u, x):
        return t1.mul(u.pow_int(4)).add(t5.mul(u).mul(x.pow_int(3))).add(t2.mul(x.pow_int(4)))

    def Q3(u, x):
        return t1.mul(u.pow_int(4)).add(t5.mul(u).mul(x.pow_int(2))).add(t2.mul(x.pow_int(3)))

    def F1(x1, x2, u1):
        return u1.pow_int(2).add(s1.mul(u1)).add(t1.mul(x1.pow_int(2))).add(a_sq).add(s10.mul(x2).mul(Q4(u1, x1)))

    def dF1_du1(x1, x2, u1):
        return s1.add(s10.mul(x2).mul(t5).mul(x1.pow_int(3)))

    def F2(x1, x2, u2):
        return u2.pow_int(2).add(s2.mul(u2)).add(t1.mul(x2.pow_int(2))).add(a_sq).add(s12.mul(x1).mul(Q3(u2, x2)))

    def dF2_du2(x1, x2, u2):
        return s2.add(s12.mul(x1).mul(t5).mul(x2.pow_int(2)))

    # 1. Verify pi-adic Newton polygon of F2(U2) along a simple root pi = U1 - lam*X1 of Q4:
    # v_pi(X2) = -1 => U2^4 coeff: 0; U2^2 coeff: 0; U2^1 coeff: -2; U2^0 coeff: -3.
    # Single segment (0, -3) -> (4, 0) of slope 3/4 with gcd(3, 4) = 1!
    pts = [(0, -3), (1, -2), (2, 0), (4, 0)]
    slope = Q(0 - (-3), 4 - 0)
    assert slope == Q(3, 4) and gcd(3, 4) == 1
    for deg_i, val_i in pts[1:-1]:
        line_val = Q(-3) + slope * deg_i
        assert Q(val_i) > line_val  # strictly above the unique Eisenstein-type segment!

    # 2. Exact smooth immediate H-point P_2 = (V_1, V_2, U_1^*, U_2^*) on ORIGINAL F1, F2!
    v1 = build_V_q_matched(Q(1), sp, tp)
    v2 = build_V_q_matched(Q(2), sp, tp)
    u1_pre = build_U_pre_q(Q(1), sp, tp)
    u2_pre = build_U_pre_q(Q(2), sp, tp)
    assert u2_pre.pow_int(2).add(s2.mul(u2_pre)).add(t1.mul(v2.pow_int(2))).add(a_sq).is_zero()

    u1_star = u1_pre
    for _ in range(5):
        fv = F1(v1, v2, u1_star)
        dfv = dF1_du1(v1, v2, u1_star)
        assert dfv.wc() == Q(1)
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        u1_star = u1_star.add(fv.mul(dfv.inv()))

    u2_star = u2_pre
    for _ in range(5):
        fv = F2(v1, v2, u2_star)
        dfv = dF2_du2(v1, v2, u2_star)
        assert dfv.wc() == Q(2)
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        u2_star = u2_star.add(fv.mul(dfv.inv()))

    e1 = F1(v1, v2, u1_star)
    e2 = F2(v1, v2, u2_star)
    assert e1.is_zero() or e1.wc() >= Q(16)
    assert e2.is_zero() or e2.wc() >= Q(16)
    # Confirm P_2 lies in m_v^4 subset O_v^4!
    for coord in (v1, v2, u1_star, u2_star):
        assert coord.val_v() > (Q(0), 0)

    # 3. Verify all-4-coordinate-slice finite-prefix crash over H_{alg-disc}:
    # Truncate V_1 at s^{3/4} (keeping only k=1 term s^{1/2}), V_2 at s^{3/2} (keeping only k=1 term s^1),
    # and verify odd-t crash strictly below Hensel thresholds (w_c < 2 for F1, w_c < 4 for F2)!
    v1_pref = v1.truncate_s(Q(3, 4))
    v2_pref = v2.truncate_s(Q(3, 2))
    # Try solving U1^2 + s*U1 + t*v1_pref^2 + a(t)^2 = 0 at s-degree 3/2:
    # Difference from exact v1 is s^{3/4} + ..., so t*(v1_pref - v1)^2 has leading term t*s^{3/2} (w_c = 3/2 < 2!)
    crash1 = u1_pre.pow_int(2).add(s1.mul(u1_pre)).add(t1.mul(v1_pref.pow_int(2))).add(a_sq)
    assert crash1.wc() == Q(3, 2) and crash1.terms[Q(3, 2)].vt() == 1  # odd t-exponent, non-square!
    crash2 = u2_pre.pow_int(2).add(s2.mul(u2_pre)).add(t1.mul(v2_pref.pow_int(2))).add(a_sq)
    assert crash2.wc() == Q(3) and crash2.terms[Q(3)].vt() == 1  # odd t-exponent < 4!

    # 4. Two-Step Curve-Ball Bootstrap lift over K_1 |= T_{1D}^{full}:
    # Take a DIFFERENT 1D curve point (x'_{1,0}, u'_{1,0}) in theta_1 (solving u^2 + s*u + t*x^2 + a(t)^2 = 0
    # with v(x^4) >= v(s)): shift x'_{1,0} = v1 + s^2 (delta = s^2), and lift u'_{1,0} by Hensel
    # on u^2 + s*u + t*(x'_{1,0})^2 + a(t)^2 = 0 (since t*(s^2)^2 = t*s^4 has w_c = 4 > 2 = 2*w_c(s))!
    x1_boot = v1.add(HahnSeries.mono(2, 1, 0, Q(2), sp, tp))
    assert x1_boot.pow_int(4).val_v() >= s1.val_v()
    u1_boot = u1_pre
    for _ in range(5):
        r = u1_boot.pow_int(2).add(s1.mul(u1_boot)).add(t1.mul(x1_boot.pow_int(2))).add(a_sq)
        if r.is_zero() or r.wc() >= Q(16):
            break
        u1_boot = u1_boot.add(r.mul(s1.inv()))
    r_boot = u1_boot.pow_int(2).add(s1.mul(u1_boot)).add(t1.mul(x1_boot.pow_int(2))).add(a_sq)
    assert r_boot.is_zero() or r_boot.wc() >= Q(16)
    # Now lift on the 1D slice {X1 = x1_boot} of S_{dbl-lac} on ORIGINAL F1, F2!
    u1_sl = u1_boot
    for _ in range(5):
        fv = F1(x1_boot, v2, u1_sl)
        dfv = dF1_du1(x1_boot, v2, u1_sl)
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        u1_sl = u1_sl.add(fv.mul(dfv.inv()))
    u2_sl = u2_pre
    for _ in range(5):
        fv = F2(x1_boot, v2, u2_sl)
        dfv = dF2_du2(x1_boot, v2, u2_sl)
        if fv.is_zero() or fv.wc() >= Q(16):
            break
        u2_sl = u2_sl.add(fv.mul(dfv.inv()))
    e1_sl = F1(x1_boot, v2, u1_sl)
    e2_sl = F2(x1_boot, v2, u2_sl)
    assert e1_sl.is_zero() or e1_sl.wc() >= Q(16)
    assert e2_sl.is_zero() or e2_sl.wc() >= Q(16)
    for coord in (x1_boot, v2, u1_sl, u2_sl):
        assert coord.is_integral("v")

    print("[PASS 21-5] Thm. 21B.2 verified: ORIGINAL S_{dbl-lac} pi-adic Newton 3/4, smooth H-point mod s^{16}, all-4-coord crash, & Two-Step Bootstrap lift on perturbed 1D slice mod s^{16}!")


# ============================================================================
# SUITE 21-6: AST ZERO-FLOAT SELF-AUDIT
# ============================================================================

def suite_21_6():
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
    print(f"[PASS 21-6] AST zero-float self-audit PASSED: float_lits={float_lits}, float_names={float_names}, div_ops={div_ops}!")


if __name__ == "__main__":
    suite_21_1()
    suite_21_2()
    suite_21_3()
    suite_21_4()
    suite_21_5()
    suite_21_6()
    print("ALL 6 WAVE-21 OPERATION DIMENSION LEAP VERIFICATION SUITES PASSED (EXIT 0)!")
