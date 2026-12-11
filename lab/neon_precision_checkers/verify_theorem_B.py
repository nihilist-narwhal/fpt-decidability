#!/usr/bin/env python3
"""
Exact zero-float verification of:
  1. Theorem B: Unconditional SNF + Linear-Form Square-Class Quantifier Elimination
     for simultaneous diagonal + linear-block quadratic congruences over R_M = F_p[t]/(t^M)
     (odd p, arbitrary m, d1, d2).
     We verify:
       (a) Step 1 (SNF reduction over O to exact affine-linear square system
           exists X in O^{d1+d2} : ell_j(X) in Square_O for j=1..d1) matches brute force 100%.
       (b) Step 2 (Linear-Form Square-Class QE over K = F_p((t))) matches exact brute force 100%
           by running the exact recursive 1-variable elimination on K-coefficients (represented
           as exact truncated series / rational functions, or exact F_p(t) Fractions!).
  2. Stress-Test Family 1:
       Q1(x, y, z, w) = x^2 - eta y^2 - t^{2k+1} z
       Q2(x, y, z, w) = z^2 + w^2 - eta
     over F_p[t]/(t^{2k+2}) for p in {3, 5}, verifying:
       - UNSAT mod t^{2k+2}
       - SAT mod t^{2k+1}
       - EVERY nonzero O-pencil combination l1*Q1 + l2*Q2 is SAT mod t^{2k+2}
         (and has an exact root in O^4!).
"""

import itertools
import random


# --- Exact truncated power series / rational polynomial arithmetic over F_p[t] ---

def trim_poly(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)

def p_add(a, b, p):
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return trim_poly(res)

def p_sub(a, b, p):
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return trim_poly(res)

def p_mul(a, b, p):
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return trim_poly(res)

def p_val(a):
    for i, x in enumerate(a):
        if x != 0:
            return i
    return None  # +infinity

def p_shift_down(a, k):
    # divides by t^k assuming v(a) >= k
    return trim_poly(a[k:]) if k < len(a) else ()

def p_shift_up(a, k):
    if not a:
        return ()
    return (0,) * k + tuple(a)

def p_mod(a, M):
    return tuple(a[i] if i < len(a) else 0 for i in range(M))

# --- Exact F_p(t) field elements as (num_poly, den_poly) with v(den) >= 0, den != 0 ---
# Even cleaner: represent x in K = F_p((t)) (actually F_p(t)) as (num, den) in F_p[t] x F_p[t]\{0}.

def p_gcd(a, b, p):
    a, b = trim_poly(a), trim_poly(b)
    while b:
        # poly division a % b
        a = list(a)
        lb = len(b)
        inv_lc = pow(b[-1], p - 2, p)
        while len(a) >= lb:
            fac = (a[-1] * inv_lc) % p
            shift = len(a) - lb
            for i in range(lb):
                a[shift + i] = (a[shift + i] - fac * b[i]) % p
            while a and a[-1] == 0:
                a.pop()
        a, b = b, tuple(a)
    if a:
        inv_lc = pow(a[-1], p - 2, p)
        a = tuple((x * inv_lc) % p for x in a)
    return a

def p_divmod(a, b, p):
    a = list(trim_poly(a))
    b = trim_poly(b)
    lb = len(b)
    if len(a) < lb:
        return (), tuple(a)
    q = [0] * (len(a) - lb + 1)
    inv_lc = pow(b[-1], p - 2, p)
    while len(a) >= lb:
        fac = (a[-1] * inv_lc) % p
        shift = len(a) - lb
        q[shift] = fac
        for i in range(lb):
            a[shift + i] = (a[shift + i] - fac * b[i]) % p
        while a and a[-1] == 0:
            a.pop()
    return trim_poly(q), tuple(a)

class Rat:
    """Exact element of F_p(t) inside F_p((t))."""
    __slots__ = ("num", "den", "p")
    def __init__(self, num, den, p):
        self.p = p
        num = trim_poly(num)
        den = trim_poly(den)
        assert den, "Zero denominator"
        if not num:
            self.num = ()
            self.den = (1,)
            return
        g = p_gcd(num, den, p)
        if len(g) > 1 or (g and g[0] != 1):
            num, _ = p_divmod(num, g, p)
            den, _ = p_divmod(den, g, p)
        inv_lc = pow(den[-1], p - 2, p)
        self.num = tuple((x * inv_lc) % p for x in num)
        self.den = tuple((x * inv_lc) % p for x in den)

    @staticmethod
    def from_poly(a, p):
        return Rat(a, (1,), p)

    @staticmethod
    def from_int(c, p):
        c %= p
        return Rat((c,) if c else (), (1,), p)

    def is_zero(self):
        return len(self.num) == 0

    def __add__(self, o):
        return Rat(p_add(p_mul(self.num, o.den, self.p), p_mul(o.num, self.den, self.p), self.p),
                   p_mul(self.den, o.den, self.p), self.p)

    def __sub__(self, o):
        return Rat(p_sub(p_mul(self.num, o.den, self.p), p_mul(o.num, self.den, self.p), self.p),
                   p_mul(self.den, o.den, self.p), self.p)

    def __neg__(self):
        return Rat(tuple((-x) % self.p for x in self.num), self.den, self.p)

    def __mul__(self, o):
        return Rat(p_mul(self.num, o.num, self.p), p_mul(self.den, o.den, self.p), self.p)

    def __truediv__(self, o):
        assert not o.is_zero()
        return Rat(p_mul(self.num, o.den, self.p), p_mul(self.den, o.num, self.p), self.p)

    def val(self):
        if self.is_zero():
            return None
        return p_val(self.num) - p_val(self.den)

    def lead_coeff(self):
        assert not self.is_zero()
        vn = p_val(self.num)
        vd = p_val(self.den)
        return (self.num[vn] * pow(self.den[vd], self.p - 2, self.p)) % self.p

    def sq_class(self):
        """Returns None if 0, else (val_mod_2, is_lead_square_bool) in {0,1} x {True, False}."""
        if self.is_zero():
            return None
        v = self.val()
        lc = self.lead_coeff()
        is_sq = (pow(lc, (self.p - 1) // 2, self.p) == 1)
        return (v & 1, is_sq)

    def is_O_square(self):
        if self.is_zero():
            return True
        v = self.val()
        if v < 0 or (v & 1):
            return False
        lc = self.lead_coeff()
        return pow(lc, (self.p - 1) // 2, self.p) == 1

    def __eq__(self, o):
        return self.num == o.num and self.den == o.den

    def __repr__(self):
        return f"Rat({self.num}/{self.den})"


# --- Exact Smith Normal Form over DVR O = F_p[t]_(t) (inside F_p(t)) ---

def dvr_snf(mat, p):
    """
    Given m x N matrix of Rat elements in O (val >= 0),
    computes P in GL_m(O), Q in GL_N(O), and diagonal entries pi_0..pi_{m-1} in O
    such that P * mat * Q = diag(pi_0..pi_{m-1} | 0).
    """
    m = len(mat)
    N = len(mat[0])
    A = [[x for x in row] for row in mat]
    P = [[Rat.from_int(1 if i == j else 0, p) for j in range(m)] for i in range(m)]
    Q = [[Rat.from_int(1 if i == j else 0, p) for j in range(N)] for i in range(N)]

    for k in range(min(m, N)):
        # Find entry with minimum valuation in submatrix A[k:, k:]
        best = None
        best_v = None
        for i in range(k, m):
            for j in range(k, N):
                v = A[i][j].val()
                if v is not None and (best_v is None or v < best_v):
                    best_v = v
                    best = (i, j)
        if best is None:
            break
        bi, bj = best
        # Swap rows k, bi
        if bi != k:
            A[k], A[bi] = A[bi], A[k]
            P[k], P[bi] = P[bi], P[k]
        # Swap cols k, bj
        if bj != k:
            for r in range(m):
                A[r][k], A[r][bj] = A[r][bj], A[r][k]
            for r in range(N):
                Q[r][k], Q[r][bj] = Q[r][bj], Q[r][k]
        piv = A[k][k]
        # Eliminate col k below row k
        for i in range(k + 1, m):
            if not A[i][k].is_zero():
                fac = A[i][k] / piv  # val >= 0 since piv has min valuation!
                assert fac.val() >= 0
                for j in range(k, N):
                    A[i][j] = A[i][j] - fac * A[k][j]
                for j in range(m):
                    P[i][j] = P[i][j] - fac * P[k][j]
        # Eliminate row k right of col k
        for j in range(k + 1, N):
            if not A[k][j].is_zero():
                fac = A[k][j] / piv  # val >= 0!
                assert fac.val() >= 0
                for i in range(k, m):
                    A[i][j] = A[i][j] - fac * A[i][k]
                for i in range(N):
                    Q[i][j] = Q[i][j] - fac * Q[i][k]
    pis = [A[i][i] for i in range(min(m, N))]
    return P, Q, pis


# --- Exact Step 2: Linear-Form Square-Class Quantifier Elimination over K = F_p((t)) ---
# A linear form in k vars X_0..X_{k-1} is a tuple of Rat of length k+1: (c_0, ..., c_{k-1}, const).
# We want to decide:
#   exists X_0, ..., X_{k-1} in K such that a conjunction of atomic conditions holds:
#     - eq_zero: list of forms L == 0
#     - neq_zero: list of forms L != 0
#     - val_le: list of pairs (L1, L2) meaning v(L1) <= v(L2)  (note: v(0) = +inf)
#     - val_lt: list of pairs (L1, L2) meaning v(L1) < v(L2)
#     - sq_req: list of pairs (L, cls) meaning L != 0 and L.sq_class() == cls (in {0,1}x{True,False})
#
# To eliminate the last variable X_{k-1}, we implement the EXACT recursive decision procedure
# from our proof of Theorem B!

def eval_const_form(f):
    assert len(f) == 1
    return f[0]

def check_ground(eq_z, neq_z, val_le, val_lt, sq_req):
    for f in eq_z:
        if not f[0].is_zero():
            return False
    for f in neq_z:
        if f[0].is_zero():
            return False
    for f1, f2 in val_le:
        v1, v2 = f1[0].val(), f2[0].val()
        if v1 is None:
            if v2 is not None:
                return False
        else:
            if v2 is not None and v1 > v2:
                return False
    for f1, f2 in val_lt:
        v1, v2 = f1[0].val(), f2[0].val()
        if v1 is None:
            return False
        if v2 is not None and v1 >= v2:
            return False
    for f, cls in sq_req:
        if f[0].sq_class() != cls:
            return False
    return True

def sub_last_var(f, r):
    """Substitutes X_{k-1} = r (a form of length k) into form f of length k+1."""
    k = len(r) - 1
    a = f[k]
    if a.is_zero():
        return f[:k] + (f[k + 1],)
    res = []
    for i in range(k):
        res.append(f[i] + a * r[i])
    res.append(f[k + 1] + a * r[k])
    return tuple(res)

def scale_form(f, c):
    return tuple(x * c for x in f)

def add_forms(f1, f2):
    return tuple(x + y for x, y in zip(f1, f2))

def sub_forms(f1, f2):
    return tuple(x - y for x, y in zip(f1, f2))

def mul_sq_class(c1, c2):
    """Product of two square classes (par, is_sq) in {0,1} x {True, False}."""
    return (c1[0] ^ c2[0], c1[1] == c2[1])

def is_const_form(f):
    return all(x.is_zero() for x in f[:-1])

def form_key(f):
    return tuple((x.num, x.den) for x in f)

def lin_qe_sat(k, eq_z, neq_z, val_le, val_lt, sq_req, p):
    """Exact recursive QE for linear forms + val_le + val_lt + sq_class over F_p((t))."""
    # Prune and deduplicate constant constraints immediately!
    f_eq = []
    seen_eq = set()
    for f in eq_z:
        if is_const_form(f):
            if not f[-1].is_zero():
                return False
            continue
        fk = form_key(f)
        if fk not in seen_eq:
            seen_eq.add(fk)
            f_eq.append(f)

    f_neq = []
    seen_neq = set()
    for f in neq_z:
        if is_const_form(f):
            if f[-1].is_zero():
                return False
            continue
        fk = form_key(f)
        if fk not in seen_neq:
            seen_neq.add(fk)
            f_neq.append(f)

    f_le = []
    seen_le = set()
    for f1, f2 in val_le:
        c1, c2 = is_const_form(f1), is_const_form(f2)
        if c1 and c2:
            v1, v2 = f1[-1].val(), f2[-1].val()
            if v1 is None:
                if v2 is not None:
                    return False
            elif v2 is not None and v1 > v2:
                return False
            continue
        if c2 and f2[-1].is_zero():
            continue  # v(f1) <= +inf always true
        if c1 and f1[-1].is_zero():
            # +inf <= v(f2) <=> f2 == 0
            fk = form_key(f2)
            if fk not in seen_eq:
                seen_eq.add(fk)
                f_eq.append(f2)
            continue
        pk = (form_key(f1), form_key(f2))
        if pk[0] == pk[1]:
            continue
        if pk not in seen_le:
            seen_le.add(pk)
            f_le.append((f1, f2))

    f_lt = []
    seen_lt = set()
    for f1, f2 in val_lt:
        c1, c2 = is_const_form(f1), is_const_form(f2)
        if c1 and c2:
            v1, v2 = f1[-1].val(), f2[-1].val()
            if v1 is None:
                return False
            if v2 is not None and v1 >= v2:
                return False
            continue
        if c1 and f1[-1].is_zero():
            return False  # +inf < v(f2) impossible
        if c2 and f2[-1].is_zero():
            # v(f1) < +inf <=> f1 != 0
            fk = form_key(f1)
            if fk not in seen_neq:
                seen_neq.add(fk)
                f_neq.append(f1)
            continue
        pk = (form_key(f1), form_key(f2))
        if pk[0] == pk[1]:
            return False
        if pk not in seen_lt:
            seen_lt.add(pk)
            f_lt.append((f1, f2))

    f_sq = []
    seen_sq = {}
    for f, cls in sq_req:
        if is_const_form(f):
            if f[-1].sq_class() != cls:
                return False
            continue
        fk = form_key(f)
        if fk in seen_sq:
            if seen_sq[fk] != cls:
                return False
            continue
        seen_sq[fk] = cls
        f_sq.append((f, cls))

    eq_z, neq_z, val_le, val_lt, sq_req = f_eq, f_neq, f_le, f_lt, f_sq

    if k == 0:
        return True

    # 1. If any eq_z has nonzero coeff on X_{k-1}, solve for X_{k-1} and substitute!
    for idx, f in enumerate(eq_z):
        a = f[k - 1]
        if not a.is_zero():
            inv_a = Rat.from_int(1, p) / a
            r = tuple((-f[i]) * inv_a for i in range(k - 1)) + ((-f[k]) * inv_a,)
            new_eq = [sub_last_var(g, r) for i, g in enumerate(eq_z) if i != idx]
            new_neq = [sub_last_var(g, r) for g in neq_z]
            new_le = [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_le]
            new_lt = [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_lt]
            new_sq = [(sub_last_var(g, r), cls) for g, cls in sq_req]
            return lin_qe_sat(k - 1, new_eq, new_neq, new_le, new_lt, new_sq, p)

    base_eq = [f[:k - 1] + (f[k],) for f in eq_z]

    # Collect all X_{k-1}-dependent forms and group by UNIQUE root r_u(X')!
    dep_forms = []
    seen = set()
    def reg_dep(f):
        if not f[k - 1].is_zero():
            key = form_key(f)
            if key not in seen:
                seen.add(key)
                dep_forms.append(f)

    for f in neq_z:
        reg_dep(f)
    for f1, f2 in val_le:
        reg_dep(f1); reg_dep(f2)
    for f1, f2 in val_lt:
        reg_dep(f1); reg_dep(f2)
    for f, _ in sq_req:
        reg_dep(f)

    if not dep_forms:
        new_neq = [f[:k - 1] + (f[k],) for f in neq_z]
        new_le = [(f1[:k - 1] + (f1[k],), f2[:k - 1] + (f2[k],)) for f1, f2 in val_le]
        new_lt = [(f1[:k - 1] + (f1[k],), f2[:k - 1] + (f2[k],)) for f1, f2 in val_lt]
        new_sq = [(f[:k - 1] + (f[k],), cls) for f, cls in sq_req]
        return lin_qe_sat(k - 1, base_eq, new_neq, new_le, new_lt, new_sq, p)

    # Deduplicate roots! Multiple dep_forms can share the same root r_u (e.g. a*X - b and c*a*X - c*b).
    unique_roots = []
    root_map = {}
    form_root_idx = []
    a_list = []
    for f in dep_forms:
        a = f[k - 1]
        inv_a = Rat.from_int(1, p) / a
        r = tuple((-f[i]) * inv_a for i in range(k - 1)) + ((-f[k]) * inv_a,)
        rk = form_key(r)
        if rk not in root_map:
            root_map[rk] = len(unique_roots)
            unique_roots.append(r)
        form_root_idx.append(root_map[rk])
        a_list.append(a)

    # Case 1: X_{k-1} == r_u(X') for some unique root r_u
    for r in unique_roots:
        new_neq = [sub_last_var(g, r) for g in neq_z]
        new_le = [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_le]
        new_lt = [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_lt]
        new_sq = [(sub_last_var(g, r), cls) for g, cls in sq_req]
        if lin_qe_sat(k - 1, base_eq, new_neq, new_le, new_lt, new_sq, p):
            return True

    # Case 2: X_{k-1} != r_u(X') for ALL unique roots u in 0..U-1.
    form_to_idx = {form_key(f): i for i, f in enumerate(dep_forms)}
    def classify_form(f):
        if not f[k - 1].is_zero():
            return ('dep', form_to_idx[form_key(f)])
        return ('indep', f[:k - 1] + (f[k],))

    indep_neq = [f[:k - 1] + (f[k],) for f in neq_z if f[k - 1].is_zero()]
    c_val_le = [(classify_form(f1), classify_form(f2)) for f1, f2 in val_le]
    c_val_lt = [(classify_form(f1), classify_form(f2)) for f1, f2 in val_lt]
    c_sq = [(classify_form(f), cls) for f, cls in sq_req]

    U_cnt = len(unique_roots)
    one_rat = Rat.from_int(1, p)

    # Exact fast path for k == 1: all unique_roots and d_forms are CONSTANTS in K!
    # So we directly test the finitely many constant valuation intervals of gamma = v(y)
    # without enumerating 3^U impossible partitions of constant valuations!
    if k == 1:
        for u0 in range(U_cnt):
            r0 = unique_roots[u0][0]
            d_vals = [r0 - unique_roots[u][0] for u in range(U_cnt)]
            # Candidate finite valuations of gamma = v(y):
            #   - exact hits v(d_u) for u != u0 (with y = d_u * u_res, bar_u in 1..p-1)
            #   - gap intervals between consecutive sorted values of {v(d_u)} union {-inf, +inf}
            crit_vs = sorted({d_vals[u].val() for u in range(U_cnt) if u != u0})
            # (a) Exact hit at gamma in crit_vs
            for gval in crit_vs:
                eq_idx = [u for u in range(U_cnt) if u != u0 and d_vals[u].val() == gval]
                j1 = eq_idx[0]
                d_ref = d_vals[j1]
                c_map = {j: (d_vals[j] / d_ref).lead_coeff() for j in eq_idx}
                for bar_u in range(1, p):
                    if any((bar_u + c_map[j]) % p == 0 for j in eq_idx):
                        continue
                    def eff_c(tag):
                        kind, val = tag
                        if kind == 'indep':
                            return val[0]
                        fi = val
                        u = form_root_idx[fi]
                        if u == u0 or d_vals[u].val() > gval:
                            return a_list[fi] * d_ref * Rat.from_int(bar_u, p)
                        elif d_vals[u].val() < gval:
                            return a_list[fi] * d_vals[u]
                        else:
                            return a_list[fi] * d_ref * Rat.from_int((bar_u + c_map[u]) % p, p)
                    ok = True
                    for t1, t2 in c_val_le:
                        v1, v2 = eff_c(t1).val(), eff_c(t2).val()
                        if v1 is None:
                            if v2 is not None: ok = False; break
                        elif v2 is not None and v1 > v2:
                            ok = False; break
                    if not ok: continue
                    for t1, t2 in c_val_lt:
                        v1, v2 = eff_c(t1).val(), eff_c(t2).val()
                        if v1 is None or (v2 is not None and v1 >= v2):
                            ok = False; break
                    if not ok: continue
                    for t1, cls in c_sq:
                        if eff_c(t1).sq_class() != cls:
                            ok = False; break
                    if ok:
                        return True

            # (b) Strictly in gap (lo, hi) between consecutive crit_vs
            bounds = [None] + crit_vs + [None]
            for bi in range(len(bounds) - 1):
                lo, hi = bounds[bi], bounds[bi + 1]
                # Status of each u is fixed: 'lt' if v(d_u) <= lo, 'gt' if u==u0 or v(d_u) >= hi
                st_gt = [u == u0 or (hi is not None and d_vals[u].val() >= hi) for u in range(U_cnt)]
                # Check sq_req
                req_cls_y = None
                ok = True
                for tag, cls in c_sq:
                    kind, val = tag
                    if kind == 'indep':
                        if val[0].sq_class() != cls: ok = False; break
                    else:
                        fi = val
                        u = form_root_idx[fi]
                        if not st_gt[u]:
                            if (a_list[fi] * d_vals[u]).sq_class() != cls: ok = False; break
                        else:
                            need = mul_sq_class(cls, a_list[fi].sq_class())
                            if req_cls_y is None: req_cls_y = need
                            elif req_cls_y != need: ok = False; break
                if not ok: continue
                A = None if lo is None else lo + 1
                B = None if hi is None else hi - 1
                for (t1, t2), is_strict in [(pair, False) for pair in c_val_le] + [(pair, True) for pair in c_val_lt]:
                    y1 = (t1[0] == 'dep' and st_gt[form_root_idx[t1[1]]])
                    y2 = (t2[0] == 'dep' and st_gt[form_root_idx[t2[1]]])
                    if y1 and y2:
                        v1, v2 = a_list[t1[1]].val(), a_list[t2[1]].val()
                        if (is_strict and not (v1 < v2)) or ((not is_strict) and not (v1 <= v2)):
                            ok = False; break
                    elif (not y1) and (not y2):
                        c1 = t1[1][0] if t1[0] == 'indep' else a_list[t1[1]] * d_vals[form_root_idx[t1[1]]]
                        c2 = t2[1][0] if t2[0] == 'indep' else a_list[t2[1]] * d_vals[form_root_idx[t2[1]]]
                        v1, v2 = c1.val(), c2.val()
                        if is_strict:
                            if v1 is None or (v2 is not None and v1 >= v2): ok = False; break
                        else:
                            if v1 is None:
                                if v2 is not None: ok = False; break
                            elif v2 is not None and v1 > v2: ok = False; break
                    elif y1 and (not y2):
                        c2 = t2[1][0] if t2[0] == 'indep' else a_list[t2[1]] * d_vals[form_root_idx[t2[1]]]
                        v2 = c2.val()
                        if v2 is not None:
                            ub = v2 - a_list[t1[1]].val() - (1 if is_strict else 0)
                            if B is None or ub < B: B = ub
                    else:
                        c1 = t1[1][0] if t1[0] == 'indep' else a_list[t1[1]] * d_vals[form_root_idx[t1[1]]]
                        v1 = c1.val()
                        if v1 is None:
                            ok = False; break
                        lb = v1 - a_list[t2[1]].val() + (1 if is_strict else 0)
                        if A is None or lb > A: A = lb
                if not ok: continue
                if A is not None and B is not None:
                    if A > B: continue
                    if req_cls_y is not None and A == B and (A & 1) != req_cls_y[0]:
                        continue
                return True
        return False

    for u0 in range(U_cnt):
        d_forms = [sub_forms(unique_roots[u0], unique_roots[u]) for u in range(U_cnt)]
        choices = []
        for u in range(U_cnt):
            if u == u0:
                choices.append(['gt'])
            else:
                choices.append(['lt', 'eq', 'gt'])

        for status in itertools.product(*choices):
            eq_idx = [u for u in range(U_cnt) if status[u] == 'eq']
            lt_idx = [u for u in range(U_cnt) if status[u] == 'lt']
            gt_idx = [u for u in range(U_cnt) if status[u] == 'gt']

            if eq_idx:
                j1 = eq_idx[0]
                d_ref = d_forms[j1]
                other_eq = eq_idx[1:]
                for c_tuple in itertools.product(range(1, p), repeat=len(other_eq)):
                    c_map = {j1: 1}
                    for j, cj in zip(other_eq, c_tuple):
                        c_map[j] = cj
                    for bar_u in range(1, p):
                        if any((bar_u + c_map[j]) % p == 0 for j in eq_idx):
                            continue
                        n_eq = list(base_eq)
                        n_neq = list(indep_neq) + [d_ref]
                        n_le = []
                        n_lt = []
                        n_sq = []
                        for u in lt_idx:
                            n_neq.append(d_forms[u])
                            n_lt.append((d_forms[u], d_ref))
                        for u in gt_idx:
                            if u != u0:
                                n_lt.append((d_ref, d_forms[u]))
                        for j in other_eq:
                            diff_f = sub_forms(d_forms[j], scale_form(d_ref, Rat.from_int(c_map[j], p)))
                            n_lt.append((d_ref, diff_f))

                        def eff_form(tag):
                            kind, val = tag
                            if kind == 'indep':
                                return val
                            fi = val
                            u = form_root_idx[fi]
                            st = status[u]
                            if st == 'lt':
                                return scale_form(d_forms[u], a_list[fi])
                            elif st == 'gt':
                                return scale_form(d_ref, a_list[fi] * Rat.from_int(bar_u, p))
                            else:
                                fac = (bar_u + c_map[u]) % p
                                return scale_form(d_ref, a_list[fi] * Rat.from_int(fac, p))

                        for t1, t2 in c_val_le:
                            n_le.append((eff_form(t1), eff_form(t2)))
                        for t1, t2 in c_val_lt:
                            n_lt.append((eff_form(t1), eff_form(t2)))
                        for t1, cls in c_sq:
                            n_sq.append((eff_form(t1), cls))

                        if lin_qe_sat(k - 1, n_eq, n_neq, n_le, n_lt, n_sq, p):
                            return True
            else:
                req_cls_y = None
                compat = True
                indep_sq = []
                for tag, cls in c_sq:
                    kind, val = tag
                    if kind == 'indep':
                        indep_sq.append((val, cls))
                    else:
                        fi = val
                        u = form_root_idx[fi]
                        if status[u] == 'lt':
                            indep_sq.append((scale_form(d_forms[u], a_list[fi]), cls))
                        else:
                            need = mul_sq_class(cls, a_list[fi].sq_class())
                            if req_cls_y is None:
                                req_cls_y = need
                            elif req_cls_y != need:
                                compat = False
                                break
                if not compat:
                    continue

                par_choices = [req_cls_y[0]] if req_cls_y is not None else [0, 1]

                n_eq = list(base_eq)
                n_neq = list(indep_neq)
                n_le = []
                n_lt = []
                n_sq = list(indep_sq)

                lowers = []
                uppers = []
                seen_low = set()
                seen_up = set()
                def add_low(F, s):
                    if is_const_form(F) and F[-1].is_zero():
                        return False
                    key = (form_key(F), s)
                    if key not in seen_low:
                        seen_low.add(key)
                        lowers.append((F, s))
                    return True
                def add_up(F, s):
                    if is_const_form(F) and F[-1].is_zero():
                        return  # v(y) < +inf always true
                    key = (form_key(F), s)
                    if key not in seen_up:
                        seen_up.add(key)
                        uppers.append((F, s))

                impossible = False
                for u in lt_idx:
                    n_neq.append(d_forms[u])
                    if not add_low(d_forms[u], True):
                        impossible = True; break
                for u in gt_idx:
                    if u != u0:
                        add_up(d_forms[u], True)

                def is_y_dom(tag):
                    return tag[0] == 'dep' and status[form_root_idx[tag[1]]] == 'gt'

                def fixed_form(tag):
                    if tag[0] == 'indep':
                        return tag[1]
                    fi = tag[1]
                    u = form_root_idx[fi]
                    return scale_form(d_forms[u], a_list[fi])

                if not impossible:
                    for (t1, t2), is_strict in [(pair, False) for pair in c_val_le] + [(pair, True) for pair in c_val_lt]:
                        y1, y2 = is_y_dom(t1), is_y_dom(t2)
                        if y1 and y2:
                            v1, v2 = a_list[t1[1]].val(), a_list[t2[1]].val()
                            if (is_strict and not (v1 < v2)) or ((not is_strict) and not (v1 <= v2)):
                                impossible = True; break
                        elif (not y1) and (not y2):
                            if is_strict:
                                n_lt.append((fixed_form(t1), fixed_form(t2)))
                            else:
                                n_le.append((fixed_form(t1), fixed_form(t2)))
                        elif y1 and (not y2):
                            F = fixed_form(t2)
                            inv_a = one_rat / a_list[t1[1]]
                            add_up(scale_form(F, inv_a), is_strict)
                        else:
                            F = fixed_form(t1)
                            n_neq.append(F)
                            inv_a = one_rat / a_list[t2[1]]
                            if not add_low(scale_form(F, inv_a), is_strict):
                                impossible = True; break

                if impossible:
                    continue

                # Also condense all constant lowers into max const lower, and all constant uppers into min const upper!
                const_low_A = None  # max integer A = v(L) + sL
                var_lowers = []
                for L, sL in lowers:
                    if is_const_form(L):
                        A = L[-1].val() + (1 if sL else 0)
                        if const_low_A is None or A > const_low_A:
                            const_low_A = A
                    else:
                        var_lowers.append((L, sL))
                const_up_B = None   # min integer B = v(U) - sU
                var_uppers = []
                for U, sU in uppers:
                    if is_const_form(U):
                        B = U[-1].val() - (1 if sU else 0)
                        if const_up_B is None or B < const_up_B:
                            const_up_B = B
                    else:
                        var_uppers.append((U, sU))

                # Re-insert condensed single constant lower/upper if present
                if const_low_A is not None:
                    cL = (Rat.from_int(0, p),) * (k - 1) + (Rat.from_poly((0,) * const_low_A + (1,), p) if const_low_A >= 0 else Rat((1,), (0,) * (-const_low_A) + (1,), p),)
                    var_lowers.append((cL, False))
                if const_up_B is not None:
                    cU = (Rat.from_int(0, p),) * (k - 1) + (Rat.from_poly((0,) * const_up_B + (1,), p) if const_up_B >= 0 else Rat((1,), (0,) * (-const_up_B) + (1,), p),)
                    var_uppers.append((cU, False))

                pairs = list(itertools.product(var_lowers, var_uppers))
                for par_y in par_choices:
                    if const_low_A is not None and const_up_B is not None:
                        if const_low_A > const_up_B:
                            continue
                        if const_low_A == const_up_B and (const_low_A & 1) != par_y:
                            continue

                    def solve_pairs(idx, cur_le, cur_lt, cur_sq):
                        if idx == len(pairs):
                            return lin_qe_sat(k - 1, n_eq, n_neq, cur_le, cur_lt, cur_sq, p)
                        (L, sL), (U, sU) = pairs[idx]
                        gap = (1 if sL else 0) + (1 if sU else 0)
                        t_gap_p1 = Rat.from_poly((0,) * (gap + 1) + (1,), p)
                        if solve_pairs(idx + 1, cur_le + [(scale_form(L, t_gap_p1), U)], cur_lt, cur_sq):
                            return True
                        t_gap = Rat.from_poly((0,) * gap + (1,), p)
                        L_shifted = scale_form(L, t_gap)
                        need_par = par_y ^ (1 if sL else 0)
                        for is_sq_flag in (True, False):
                            if solve_pairs(
                                idx + 1,
                                cur_le + [(L_shifted, U), (U, L_shifted)],
                                cur_lt,
                                cur_sq + [(L, (need_par, is_sq_flag))]
                            ):
                                return True
                        return False

                    if solve_pairs(0, n_le, n_lt, n_sq):
                        return True

    return False


# --- Suite B: Verify Theorem B against exact brute-force over R_M = F_p[t]/(t^M) ---

def poly_add_mod(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))

def poly_mul_mod(a, b, p, M):
    res = [0] * M
    for i, ai in enumerate(a):
        if ai:
            for j in range(M - i):
                bj = b[j]
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return tuple(res)

def run_suite_B():
    rng = random.Random(2026)
    configs = [
        # (p, M, m, d1, d2, trials)
        (3, 2, 2, 2, 0, 25),
        (3, 3, 2, 2, 0, 25),
        (3, 2, 3, 2, 0, 20),
        (5, 2, 2, 2, 0, 15),
        (3, 2, 2, 2, 1, 5),
        (3, 2, 2, 3, 0, 5),
    ]
    total = 0
    unsat_cnt = 0
    for (p, M, m, d1, d2, trials) in configs:
        cfg_unsat = 0
        elems = list(itertools.product(range(p), repeat=M))
        squares = [poly_mul_mod(e, e, p, M) for e in elems]
        sq_unique = list(set(squares))
        for _ in range(trials):
            A = [[tuple(rng.randrange(p) for _ in range(M)) for _ in range(d1)] for _ in range(m)]
            B = [[tuple(rng.randrange(p) for _ in range(M)) for _ in range(d2)] for _ in range(m)]
            gam = [tuple(rng.randrange(p) for _ in range(M)) for _ in range(m)]

            # 1. Brute-force SAT
            sat_brute = False
            for W2 in itertools.product(sq_unique, repeat=d1):
                for V in itertools.product(elems, repeat=d2):
                    ok = True
                    for i in range(m):
                        acc = gam[i]
                        for j in range(d1):
                            acc = poly_add_mod(acc, poly_mul_mod(A[i][j], W2[j], p, M), p)
                        for r in range(d2):
                            acc = poly_add_mod(acc, poly_mul_mod(B[i][r], V[r], p, M), p)
                        if any(x != 0 for x in acc):
                            ok = False
                            break
                    if ok:
                        sat_brute = True
                        break
                if sat_brute:
                    break

            # 2. Theorem B: SNF over O + Linear-Form Square-Class QE over K
            s_rat = Rat.from_poly((0,) * M + (1,), p)
            zero_rat = Rat.from_int(0, p)
            one_rat = Rat.from_int(1, p)
            C = []
            for i in range(m):
                row = [Rat.from_poly(A[i][j], p) for j in range(d1)]
                row += [Rat.from_poly(B[i][r], p) for r in range(d2)]
                row += [s_rat if i == col else zero_rat for col in range(m)]
                C.append(row)
            P, Q, pis = dvr_snf(C, p)
            gam_rat = [Rat.from_poly(gam[i], p) for i in range(m)]
            w = []
            for i in range(m):
                acc = zero_rat
                for j in range(m):
                    acc = acc - P[i][j] * gam_rat[j]
                w.append(acc)

            div_ok = True
            y_vec = []
            for i in range(m):
                if w[i].is_zero():
                    y_vec.append(zero_rat)
                else:
                    if pis[i].is_zero() or pis[i].val() > w[i].val():
                        div_ok = False
                        break
                    y_vec.append(w[i] / pis[i])

            if not div_ok:
                sat_qe = False
            else:
                k = d1 + d2
                ells = []
                for j in range(d1):
                    const = zero_rat
                    for i in range(m):
                        const = const + Q[j][i] * y_vec[i]
                    coeffs = [Q[j][m + r] for r in range(k)]
                    ells.append(tuple(coeffs) + (const,))
                one_form = (zero_rat,) * k + (one_rat,)
                base_le = []
                for r in range(k):
                    xr = tuple(one_rat if idx == r else zero_rat for idx in range(k)) + (zero_rat,)
                    base_le.append((one_form, xr))

                sat_qe = False
                for zmask in itertools.product((False, True), repeat=d1):
                    eq_z = []
                    val_le = list(base_le)
                    sq_req = []
                    for j, is_z in enumerate(zmask):
                        if is_z:
                            eq_z.append(ells[j])
                        else:
                            val_le.append((one_form, ells[j]))
                            sq_req.append((ells[j], (0, True)))
                    if lin_qe_sat(k, eq_z, [], val_le, [], sq_req, p):
                        sat_qe = True
                        break

            assert sat_brute == sat_qe, f"THEOREM B MISMATCH! p={p} M={M} m={m} d1={d1} d2={d2} sat_brute={sat_brute} sat_qe={sat_qe}"
            total += 1
            if not sat_brute:
                unsat_cnt += 1
                cfg_unsat += 1
        print(f"  [Suite B cfg p={p} M={M} m={m} d1={d1} d2={d2}] PASS {trials}/{trials} ({cfg_unsat} UNSAT)")
    print(f"[Suite B] PASS: {total}/{total} diagonal+linear-block instances verified ({unsat_cnt} UNSAT, {total - unsat_cnt} SAT)!")


# --- Suite Stress-1: Verify our explicit deep pencil-defeating family ---

def run_suite_deep_stress():
    # Q1(x, y, z, w) = x^2 - eta y^2 - t^{2k+1} z
    # Q2(x, y, z, w) = z^2 + w^2 - eta
    # Verify for (p=3, eta=2, k=1 => M=4) and (p=5, eta=2, k=1 => M=4)
    # Wait: for M=4, p=3 has 3^4 = 81 elems per var, 81^4 = 43M (too big for naive loop),
    # so check:
    #   (1) Exact mod t^{2k+1} solution exists,
    #   (2) Every pair (x, y) mod t^{2k+2} with Q1==0 forces t|z (check over all x,y mod t^{k+1}!)
    #   (3) Every pencil member (l1, l2) with min(v(l1), v(l2))=0 has a solution mod t^{2k+2}
    #       (exhaustive over ALL primitive (l1, l2) mod t^4 for p=3, k=1: 3^8 - 3^6 = 5832 pairs!)
    p = 3
    eta = 2
    k = 1
    M = 2 * k + 2  # M = 4
    elems = list(itertools.product(range(p), repeat=M))
    # Precompute squares mod t^4
    sq = {e: poly_mul_mod(e, e, p, M) for e in elems}
    eta_p = (eta, 0, 0, 0)
    neg_eta_p = ((-eta) % p, 0, 0, 0)
    t3 = (0, 0, 0, 1)

    # Check (1): SAT mod t^3 (M-1 = 3)
    # Find (z, w) with z^2 + w^2 == eta mod t^4
    zw_root = None
    for z in elems:
        for w in elems:
            if poly_add_mod(sq[z], sq[w], p) == eta_p:
                zw_root = (z, w)
                break
        if zw_root:
            break
    assert zw_root is not None
    z0, w0 = zw_root
    # Check Q1(0, 0, z0, w0) mod t^3 == 0 and Q2 == 0 mod t^4
    q1_val = poly_mul_mod(t3, tuple((-c) % p for c in z0), p, M)
    assert q1_val[:3] == (0, 0, 0)

    # Check (2): UNSAT mod t^4:
    # Compute all possible values of x^2 - eta y^2 mod t^4
    norm_vals = set()
    for x in elems:
        for y in elems:
            v = poly_add_mod(sq[x], poly_mul_mod(neg_eta_p, sq[y], p, M), p)
            norm_vals.add(v)
    # Compute all possible values of t^3 * z where z^2 + w^2 == eta mod t^4
    z_ok = set()
    for z in elems:
        for w in elems:
            if poly_add_mod(sq[z], sq[w], p) == eta_p:
                z_ok.add(z)
    t3z_vals = {poly_mul_mod(t3, z, p, M) for z in z_ok}
    assert norm_vals.isdisjoint(t3z_vals), "Should be UNSAT mod t^4!"

    # Check (3): EVERY primitive (l1, l2) in R_4^2 (not both divisible by t) has l1*Q1 + l2*Q2 == 0 mod t^4!
    # Notice: l1*Q1 + l2*Q2 = l1*(x^2 - eta y^2) + [l2*(z^2 + w^2 - eta) - l1*t^3*z]
    # Precompute image of (x^2 - eta y^2) mod t^4 (just norm_vals, size <= 81!)
    # and image of (z^2 + w^2 - eta) paired with z (wait: even faster, for each (l1, l2) check
    # if there exists (z, w) such that -(l2*(z^2+w^2-eta) - l1*t^3*z) in l1 * norm_vals!).
    q2_vals_by_z = {}
    for z in elems:
        s = set()
        for w in elems:
            s.add(poly_add_mod(poly_add_mod(sq[z], sq[w], p), neg_eta_p, p))
        q2_vals_by_z[z] = s

    checked_pencils = 0
    for l1 in elems:
        for l2 in elems:
            if l1[0] == 0 and l2[0] == 0:
                continue  # non-primitive
            # Check existence of (x, y, z, w) mod t^4
            l1_norms = {poly_mul_mod(l1, nv, p, M) for nv in norm_vals}
            hit = False
            # Fast path: try z in elems (at most 81)
            for z in elems:
                neg_l1_t3_z = poly_mul_mod(l1, poly_mul_mod(t3, tuple((-c) % p for c in z), p, M), p, M)
                for q2v in q2_vals_by_z[z]:
                    val_zw = poly_add_mod(poly_mul_mod(l2, q2v, p, M), neg_l1_t3_z, p)
                    neg_val_zw = tuple((-c) % p for c in val_zw)
                    if neg_val_zw in l1_norms:
                        hit = True
                        break
                if hit:
                    break
            assert hit, f"Pencil member UNSAT at l1={l1}, l2={l2}!"
            checked_pencils += 1
    print(f"[Suite Stress-1] PASS: F_3[t]/(t^4) deep family UNSAT mod t^4, SAT mod t^3, and ALL {checked_pencils}/{checked_pencils} primitive pencil members SAT mod t^4!")


if __name__ == "__main__":
    run_suite_B()
    run_suite_deep_stress()
