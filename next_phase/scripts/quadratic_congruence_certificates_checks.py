#!/usr/bin/env python3
"""
Exact zero-float verification for QUADRATIC_CONGRUENCE_CERTIFICATES_AND_PRECISION_NOGO.md:
  Suite 1 (Theorem 1): Cartier-Residue Duality for simultaneous additive/Frobenius
      congruences over R_M = F_p[t]/(t^M) (240 instances across p in {2,3,5}).
  Suite 2 (Theorem 2): DVR Smith Normal Form + exact recursive Linear-Form Square-Class
      Quantifier Elimination for odd-p simultaneous diagonal + linear-block quadratic
      congruences over R_M (95 instances across p in {3,5}).
  Suite 3 (Proposition 3): Univariate 2-ball ultrametric Helly criterion for d = 1,
      arbitrary m quadratic congruences over R_M (360 instances across p in {2,3,5}).
  Suite 4 (Proposition 5): Self-similar deep stress-test family
      Q1 = x^2 - eta*y^2 - t^{k+1}*z, Q2 = z^2 - eta*w^2 + eta^2*t^{2k} mod t^{2k+2}
      (UNSAT mod t^4, SAT mod t^3, and all 5,832/5,832 primitive pencil members SAT
      mod t^4 at p = 3, k = 1; also UNSAT mod t^4, SAT mod t^3 at p = 5, k = 1).
"""

import itertools
import random


# --- Polynomial arithmetic over R_M = F_p[t]/(t^M) ---

def poly_add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))

def poly_sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))

def poly_mul(a, b, p, M):
    res = [0] * M
    for i, ai in enumerate(a):
        if ai:
            for j in range(M - i):
                bj = b[j]
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return tuple(res)

def poly_pow_p(a, p, M):
    res = [0] * M
    for i, ai in enumerate(a):
        if ai and i * p < M:
            res[i * p] = ai
    return tuple(res)

def poly_val(a):
    for i, x in enumerate(a):
        if x != 0:
            return i
    return None

def poly_is_zero(a):
    return all(x == 0 for x in a)

def all_elems(p, M):
    return list(itertools.product(range(p), repeat=M))


# --- Suite 1: Theorem 1 (Cartier-Residue Duality) ---

def cartier_L_pm1_of_over_tM(g, p, M):
    h = [0] * M
    for n in range(M):
        k = M - 1 - p * n
        if k < 0:
            break
        h[M - 1 - n] = g[k]
    return tuple(h)

def test_theorem_1_instance(p, M, m, d, k, A_list, b):
    elems = all_elems(p, M)
    pows = [[e for e in elems]]
    for _ in range(k):
        pows.append([poly_pow_p(x, p, M) for x in pows[-1]])

    sat_brute = False
    for W_idx in itertools.product(range(len(elems)), repeat=d):
        ok = True
        for i in range(m):
            acc = b[i]
            for l in range(k + 1):
                for j in range(d):
                    acc = poly_add(acc, poly_mul(A_list[l][i][j], pows[l][W_idx[j]], p, M), p)
            if not poly_is_zero(acc):
                ok = False
                break
        if ok:
            sat_brute = True
            break

    num_vars = m * M
    cols_kernel = []
    col_res = []
    for i in range(m):
        for r in range(M):
            lam_i = tuple(1 if idx == r else 0 for idx in range(M))
            vec = []
            for j in range(d):
                acc = (0,) * M
                for l in range(k + 1):
                    cur = poly_mul(lam_i, A_list[l][i][j], p, M)
                    for _ in range(l):
                        cur = cartier_L_pm1_of_over_tM(cur, p, M)
                    acc = poly_add(acc, cur, p)
                vec.extend(acc)
            cols_kernel.append(vec)
            col_res.append(poly_mul(lam_i, b[i], p, M)[M - 1])

    num_eq = d * M + 1
    mat = [[cols_kernel[c][r] for c in range(num_vars)] + [0] for r in range(d * M)]
    mat.append([col_res[c] for c in range(num_vars)] + [1])

    r_piv = 0
    for c in range(num_vars):
        piv = None
        for r_idx in range(r_piv, num_eq):
            if mat[r_idx][c] != 0:
                piv = r_idx
                break
        if piv is None:
            continue
        mat[r_piv], mat[piv] = mat[piv], mat[r_piv]
        inv = pow(mat[r_piv][c], p - 2, p)
        mat[r_piv] = [(val * inv) % p for val in mat[r_piv]]
        for r_idx in range(num_eq):
            if r_idx != r_piv and mat[r_idx][c] != 0:
                fac = mat[r_idx][c]
                mat[r_idx] = [(mat[r_idx][cc] - fac * mat[r_piv][cc]) % p for cc in range(num_vars + 1)]
        r_piv += 1
    dual_unsat = True
    for r_idx in range(num_eq):
        if all(mat[r_idx][c] == 0 for c in range(num_vars)) and mat[r_idx][num_vars] != 0:
            dual_unsat = False
            break
    assert (not sat_brute) == dual_unsat
    return sat_brute

def run_suite_1():
    rng = random.Random(42)
    configs = [
        (2, 2, 2, 2, 1),
        (2, 3, 2, 2, 1),
        (2, 3, 3, 2, 1),
        (2, 4, 2, 2, 1),
        (2, 3, 2, 2, 2),
        (3, 2, 2, 2, 1),
        (3, 2, 3, 2, 1),
        (5, 2, 2, 1, 1),
    ]
    total = 0
    unsat_cnt = 0
    for (p, M, m, d, k) in configs:
        for _ in range(30):
            A_list = [
                [[tuple(rng.randrange(p) for _ in range(M)) for _ in range(d)] for _ in range(m)]
                for _ in range(k + 1)
            ]
            b = [tuple(rng.randrange(p) for _ in range(M)) for _ in range(m)]
            sat = test_theorem_1_instance(p, M, m, d, k, A_list, b)
            total += 1
            if not sat:
                unsat_cnt += 1
    print(f"[Suite 1 / Thm 1] PASS: {total}/{total} additive/Frobenius instances ({unsat_cnt} UNSAT, {total - unsat_cnt} SAT)")


# --- Suite 2: Theorem 2 (SNF + Linear-Form Square-Class QE over F_p(t) subset F_p((t))) ---

def trim_poly(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)

def p_add(a, b, p):
    n = max(len(a), len(b))
    return trim_poly([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])

def p_sub(a, b, p):
    n = max(len(a), len(b))
    return trim_poly([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])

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
    return None

def p_gcd(a, b, p):
    a, b = trim_poly(a), trim_poly(b)
    while b:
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
    __slots__ = ("num", "den", "p")
    def __init__(self, num, den, p):
        self.p = p
        num = trim_poly(num)
        den = trim_poly(den)
        assert den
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
        return (self.num[p_val(self.num)] * pow(self.den[p_val(self.den)], self.p - 2, self.p)) % self.p

    def sq_class(self):
        if self.is_zero():
            return None
        return (self.val() & 1, pow(self.lead_coeff(), (self.p - 1) // 2, self.p) == 1)

def dvr_snf(mat, p):
    m = len(mat)
    N = len(mat[0])
    A = [[x for x in row] for row in mat]
    P = [[Rat.from_int(1 if i == j else 0, p) for j in range(m)] for i in range(m)]
    Q = [[Rat.from_int(1 if i == j else 0, p) for j in range(N)] for i in range(N)]
    for k in range(min(m, N)):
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
        if bi != k:
            A[k], A[bi] = A[bi], A[k]
            P[k], P[bi] = P[bi], P[k]
        if bj != k:
            for r in range(m):
                A[r][k], A[r][bj] = A[r][bj], A[r][k]
            for r in range(N):
                Q[r][k], Q[r][bj] = Q[r][bj], Q[r][k]
        piv = A[k][k]
        for i in range(k + 1, m):
            if not A[i][k].is_zero():
                fac = A[i][k] / piv
                for j in range(k, N):
                    A[i][j] = A[i][j] - fac * A[k][j]
                for j in range(m):
                    P[i][j] = P[i][j] - fac * P[k][j]
        for j in range(k + 1, N):
            if not A[k][j].is_zero():
                fac = A[k][j] / piv
                for i in range(k, m):
                    A[i][j] = A[i][j] - fac * A[i][k]
                for i in range(N):
                    Q[i][j] = Q[i][j] - fac * Q[i][k]
    return P, Q, [A[i][i] for i in range(min(m, N))]

def sub_last_var(f, r):
    k = len(r) - 1
    a = f[k]
    if a.is_zero():
        return f[:k] + (f[k + 1],)
    return tuple(f[i] + a * r[i] for i in range(k)) + (f[k + 1] + a * r[k],)

def scale_form(f, c):
    return tuple(x * c for x in f)

def sub_forms(f1, f2):
    return tuple(x - y for x, y in zip(f1, f2))

def mul_sq_class(c1, c2):
    return (c1[0] ^ c2[0], c1[1] == c2[1])

def is_const_form(f):
    return all(x.is_zero() for x in f[:-1])

def form_key(f):
    return tuple((x.num, x.den) for x in f)

def lin_qe_sat(k, eq_z, neq_z, val_le, val_lt, sq_req, p):
    f_eq, seen_eq = [], set()
    for f in eq_z:
        if is_const_form(f):
            if not f[-1].is_zero():
                return False
            continue
        fk = form_key(f)
        if fk not in seen_eq:
            seen_eq.add(fk); f_eq.append(f)

    f_neq, seen_neq = [], set()
    for f in neq_z:
        if is_const_form(f):
            if f[-1].is_zero():
                return False
            continue
        fk = form_key(f)
        if fk not in seen_neq:
            seen_neq.add(fk); f_neq.append(f)

    f_le, seen_le = [], set()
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
            continue
        if c1 and f1[-1].is_zero():
            fk = form_key(f2)
            if fk not in seen_eq:
                seen_eq.add(fk); f_eq.append(f2)
            continue
        pk = (form_key(f1), form_key(f2))
        if pk[0] != pk[1] and pk not in seen_le:
            seen_le.add(pk); f_le.append((f1, f2))

    f_lt, seen_lt = [], set()
    for f1, f2 in val_lt:
        c1, c2 = is_const_form(f1), is_const_form(f2)
        if c1 and c2:
            v1, v2 = f1[-1].val(), f2[-1].val()
            if v1 is None or (v2 is not None and v1 >= v2):
                return False
            continue
        if c1 and f1[-1].is_zero():
            return False
        if c2 and f2[-1].is_zero():
            fk = form_key(f1)
            if fk not in seen_neq:
                seen_neq.add(fk); f_neq.append(f1)
            continue
        pk = (form_key(f1), form_key(f2))
        if pk[0] == pk[1]:
            return False
        if pk not in seen_lt:
            seen_lt.add(pk); f_lt.append((f1, f2))

    f_sq, seen_sq = [], {}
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
        seen_sq[fk] = cls; f_sq.append((f, cls))

    eq_z, neq_z, val_le, val_lt, sq_req = f_eq, f_neq, f_le, f_lt, f_sq
    if k == 0:
        return True

    for idx, f in enumerate(eq_z):
        a = f[k - 1]
        if not a.is_zero():
            inv_a = Rat.from_int(1, p) / a
            r = tuple((-f[i]) * inv_a for i in range(k - 1)) + ((-f[k]) * inv_a,)
            return lin_qe_sat(
                k - 1,
                [sub_last_var(g, r) for i, g in enumerate(eq_z) if i != idx],
                [sub_last_var(g, r) for g in neq_z],
                [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_le],
                [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_lt],
                [(sub_last_var(g, r), cls) for g, cls in sq_req],
                p,
            )

    base_eq = [f[:k - 1] + (f[k],) for f in eq_z]
    dep_forms, seen = [], set()
    def reg_dep(f):
        if not f[k - 1].is_zero():
            fk = form_key(f)
            if fk not in seen:
                seen.add(fk); dep_forms.append(f)

    for f in neq_z: reg_dep(f)
    for f1, f2 in val_le: reg_dep(f1); reg_dep(f2)
    for f1, f2 in val_lt: reg_dep(f1); reg_dep(f2)
    for f, _ in sq_req: reg_dep(f)

    if not dep_forms:
        return lin_qe_sat(
            k - 1, base_eq,
            [f[:k - 1] + (f[k],) for f in neq_z],
            [(f1[:k - 1] + (f1[k],), f2[:k - 1] + (f2[k],)) for f1, f2 in val_le],
            [(f1[:k - 1] + (f1[k],), f2[:k - 1] + (f2[k],)) for f1, f2 in val_lt],
            [(f[:k - 1] + (f[k],), cls) for f, cls in sq_req],
            p,
        )

    unique_roots, root_map, form_root_idx, a_list = [], {}, [], []
    for f in dep_forms:
        a = f[k - 1]
        inv_a = Rat.from_int(1, p) / a
        r = tuple((-f[i]) * inv_a for i in range(k - 1)) + ((-f[k]) * inv_a,)
        rk = form_key(r)
        if rk not in root_map:
            root_map[rk] = len(unique_roots); unique_roots.append(r)
        form_root_idx.append(root_map[rk]); a_list.append(a)

    for r in unique_roots:
        if lin_qe_sat(
            k - 1, base_eq,
            [sub_last_var(g, r) for g in neq_z],
            [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_le],
            [(sub_last_var(g1, r), sub_last_var(g2, r)) for g1, g2 in val_lt],
            [(sub_last_var(g, r), cls) for g, cls in sq_req],
            p,
        ):
            return True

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

    if k == 1:
        for u0 in range(U_cnt):
            r0 = unique_roots[u0][0]
            d_vals = [r0 - unique_roots[u][0] for u in range(U_cnt)]
            crit_vs = sorted({d_vals[u].val() for u in range(U_cnt) if u != u0})
            for gval in crit_vs:
                eq_idx = [u for u in range(U_cnt) if u != u0 and d_vals[u].val() == gval]
                d_ref = d_vals[eq_idx[0]]
                c_map = {j: (d_vals[j] / d_ref).lead_coeff() for j in eq_idx}
                for bar_u in range(1, p):
                    if any((bar_u + c_map[j]) % p == 0 for j in eq_idx):
                        continue
                    def eff_c(tag):
                        if tag[0] == 'indep':
                            return tag[1][0]
                        fi = tag[1]; u = form_root_idx[fi]
                        if u == u0 or d_vals[u].val() > gval:
                            return a_list[fi] * d_ref * Rat.from_int(bar_u, p)
                        if d_vals[u].val() < gval:
                            return a_list[fi] * d_vals[u]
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
            bounds = [None] + crit_vs + [None]
            for bi in range(len(bounds) - 1):
                lo, hi = bounds[bi], bounds[bi + 1]
                st_gt = [u == u0 or (hi is not None and d_vals[u].val() >= hi) for u in range(U_cnt)]
                req_cls_y, ok = None, True
                for tag, cls in c_sq:
                    if tag[0] == 'indep':
                        if tag[1][0].sq_class() != cls: ok = False; break
                    else:
                        fi = tag[1]; u = form_root_idx[fi]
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
                        if v1 is None: ok = False; break
                        lb = v1 - a_list[t2[1]].val() + (1 if is_strict else 0)
                        if A is None or lb > A: A = lb
                if not ok: continue
                if A is not None and B is not None:
                    if A > B or (req_cls_y is not None and A == B and (A & 1) != req_cls_y[0]):
                        continue
                return True
        return False

    for u0 in range(U_cnt):
        d_forms = [sub_forms(unique_roots[u0], unique_roots[u]) for u in range(U_cnt)]
        choices = [['gt'] if u == u0 else ['lt', 'eq', 'gt'] for u in range(U_cnt)]
        for status in itertools.product(*choices):
            eq_idx = [u for u in range(U_cnt) if status[u] == 'eq']
            lt_idx = [u for u in range(U_cnt) if status[u] == 'lt']
            gt_idx = [u for u in range(U_cnt) if status[u] == 'gt']
            if eq_idx:
                j1 = eq_idx[0]; d_ref = d_forms[j1]; other_eq = eq_idx[1:]
                for c_tuple in itertools.product(range(1, p), repeat=len(other_eq)):
                    c_map = {j1: 1, **{j: cj for j, cj in zip(other_eq, c_tuple)}}
                    for bar_u in range(1, p):
                        if any((bar_u + c_map[j]) % p == 0 for j in eq_idx):
                            continue
                        n_neq = list(indep_neq) + [d_ref]
                        n_lt = []
                        for u in lt_idx:
                            n_neq.append(d_forms[u]); n_lt.append((d_forms[u], d_ref))
                        for u in gt_idx:
                            if u != u0: n_lt.append((d_ref, d_forms[u]))
                        for j in other_eq:
                            n_lt.append((d_ref, sub_forms(d_forms[j], scale_form(d_ref, Rat.from_int(c_map[j], p)))))
                        def eff_form(tag):
                            if tag[0] == 'indep': return tag[1]
                            fi = tag[1]; u = form_root_idx[fi]; st = status[u]
                            if st == 'lt': return scale_form(d_forms[u], a_list[fi])
                            if st == 'gt': return scale_form(d_ref, a_list[fi] * Rat.from_int(bar_u, p))
                            return scale_form(d_ref, a_list[fi] * Rat.from_int((bar_u + c_map[u]) % p, p))
                        n_le = [(eff_form(t1), eff_form(t2)) for t1, t2 in c_val_le]
                        n_lt += [(eff_form(t1), eff_form(t2)) for t1, t2 in c_val_lt]
                        n_sq = [(eff_form(t1), cls) for t1, cls in c_sq]
                        if lin_qe_sat(k - 1, list(base_eq), n_neq, n_le, n_lt, n_sq, p):
                            return True
            else:
                req_cls_y, compat, indep_sq = None, True, []
                for tag, cls in c_sq:
                    if tag[0] == 'indep':
                        indep_sq.append((tag[1], cls))
                    else:
                        fi = tag[1]; u = form_root_idx[fi]
                        if status[u] == 'lt':
                            indep_sq.append((scale_form(d_forms[u], a_list[fi]), cls))
                        else:
                            need = mul_sq_class(cls, a_list[fi].sq_class())
                            if req_cls_y is None: req_cls_y = need
                            elif req_cls_y != need: compat = False; break
                if not compat: continue
                par_choices = [req_cls_y[0]] if req_cls_y is not None else [0, 1]
                n_neq, n_le, n_lt, n_sq = list(indep_neq), [], [], list(indep_sq)
                lowers, uppers, seen_low, seen_up = [], [], set(), set()
                def add_low(F, s):
                    if is_const_form(F) and F[-1].is_zero(): return False
                    key = (form_key(F), s)
                    if key not in seen_low: seen_low.add(key); lowers.append((F, s))
                    return True
                def add_up(F, s):
                    if is_const_form(F) and F[-1].is_zero(): return
                    key = (form_key(F), s)
                    if key not in seen_up: seen_up.add(key); uppers.append((F, s))
                impossible = False
                for u in lt_idx:
                    n_neq.append(d_forms[u])
                    if not add_low(d_forms[u], True): impossible = True; break
                for u in gt_idx:
                    if u != u0: add_up(d_forms[u], True)
                def is_y_dom(tag):
                    return tag[0] == 'dep' and status[form_root_idx[tag[1]]] == 'gt'
                def fixed_form(tag):
                    return tag[1] if tag[0] == 'indep' else scale_form(d_forms[form_root_idx[tag[1]]], a_list[tag[1]])
                if not impossible:
                    for (t1, t2), is_strict in [(pair, False) for pair in c_val_le] + [(pair, True) for pair in c_val_lt]:
                        y1, y2 = is_y_dom(t1), is_y_dom(t2)
                        if y1 and y2:
                            v1, v2 = a_list[t1[1]].val(), a_list[t2[1]].val()
                            if (is_strict and not (v1 < v2)) or ((not is_strict) and not (v1 <= v2)):
                                impossible = True; break
                        elif (not y1) and (not y2):
                            (n_lt if is_strict else n_le).append((fixed_form(t1), fixed_form(t2)))
                        elif y1 and (not y2):
                            add_up(scale_form(fixed_form(t2), one_rat / a_list[t1[1]]), is_strict)
                        else:
                            F = fixed_form(t1); n_neq.append(F)
                            if not add_low(scale_form(F, one_rat / a_list[t2[1]]), is_strict):
                                impossible = True; break
                if impossible: continue
                const_low_A, var_lowers = None, []
                for L, sL in lowers:
                    if is_const_form(L):
                        A = L[-1].val() + (1 if sL else 0)
                        if const_low_A is None or A > const_low_A: const_low_A = A
                    else: var_lowers.append((L, sL))
                const_up_B, var_uppers = None, []
                for U, sU in uppers:
                    if is_const_form(U):
                        B = U[-1].val() - (1 if sU else 0)
                        if const_up_B is None or B < const_up_B: const_up_B = B
                    else: var_uppers.append((U, sU))
                if const_low_A is not None:
                    cL = (Rat.from_int(0, p),) * (k - 1) + (Rat.from_poly((0,) * const_low_A + (1,), p) if const_low_A >= 0 else Rat((1,), (0,) * (-const_low_A) + (1,), p),)
                    var_lowers.append((cL, False))
                if const_up_B is not None:
                    cU = (Rat.from_int(0, p),) * (k - 1) + (Rat.from_poly((0,) * const_up_B + (1,), p) if const_up_B >= 0 else Rat((1,), (0,) * (-const_up_B) + (1,), p),)
                    var_uppers.append((cU, False))
                pairs = list(itertools.product(var_lowers, var_uppers))
                for par_y in par_choices:
                    if const_low_A is not None and const_up_B is not None:
                        if const_low_A > const_up_B or (const_low_A == const_up_B and (const_low_A & 1) != par_y):
                            continue
                    def solve_pairs(idx, cur_le, cur_lt, cur_sq):
                        if idx == len(pairs):
                            return lin_qe_sat(k - 1, list(base_eq), n_neq, cur_le, cur_lt, cur_sq, p)
                        (L, sL), (U, sU) = pairs[idx]
                        gap = (1 if sL else 0) + (1 if sU else 0)
                        t_gap_p1 = Rat.from_poly((0,) * (gap + 1) + (1,), p)
                        if solve_pairs(idx + 1, cur_le + [(scale_form(L, t_gap_p1), U)], cur_lt, cur_sq):
                            return True
                        t_gap = Rat.from_poly((0,) * gap + (1,), p)
                        L_shifted = scale_form(L, t_gap)
                        need_par = par_y ^ (1 if sL else 0)
                        for is_sq_flag in (True, False):
                            if solve_pairs(idx + 1, cur_le + [(L_shifted, U), (U, L_shifted)], cur_lt, cur_sq + [(L, (need_par, is_sq_flag))]):
                                return True
                        return False
                    if solve_pairs(0, n_le, n_lt, n_sq):
                        return True
    return False

def run_suite_2():
    rng = random.Random(2026)
    configs = [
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
        elems = all_elems(p, M)
        sq_unique = list({poly_mul(e, e, p, M) for e in elems})
        for _ in range(trials):
            A = [[tuple(rng.randrange(p) for _ in range(M)) for _ in range(d1)] for _ in range(m)]
            B = [[tuple(rng.randrange(p) for _ in range(M)) for _ in range(d2)] for _ in range(m)]
            gam = [tuple(rng.randrange(p) for _ in range(M)) for _ in range(m)]

            sat_brute = False
            for W2 in itertools.product(sq_unique, repeat=d1):
                for V in itertools.product(elems, repeat=d2):
                    ok = True
                    for i in range(m):
                        acc = gam[i]
                        for j in range(d1):
                            acc = poly_add(acc, poly_mul(A[i][j], W2[j], p, M), p)
                        for r in range(d2):
                            acc = poly_add(acc, poly_mul(B[i][r], V[r], p, M), p)
                        if not poly_is_zero(acc):
                            ok = False; break
                    if ok:
                        sat_brute = True; break
                if sat_brute: break

            s_rat = Rat.from_poly((0,) * M + (1,), p)
            zero_rat, one_rat = Rat.from_int(0, p), Rat.from_int(1, p)
            C = [
                [Rat.from_poly(A[i][j], p) for j in range(d1)]
                + [Rat.from_poly(B[i][r], p) for r in range(d2)]
                + [s_rat if i == col else zero_rat for col in range(m)]
                for i in range(m)
            ]
            P, Q, pis = dvr_snf(C, p)
            gam_rat = [Rat.from_poly(gam[i], p) for i in range(m)]
            w = []
            for i in range(m):
                acc = zero_rat
                for j in range(m):
                    acc = acc - P[i][j] * gam_rat[j]
                w.append(acc)

            div_ok, y_vec = True, []
            for i in range(m):
                if w[i].is_zero():
                    y_vec.append(zero_rat)
                else:
                    if pis[i].is_zero() or pis[i].val() > w[i].val():
                        div_ok = False; break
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
                    ells.append(tuple(Q[j][m + r] for r in range(k)) + (const,))
                one_form = (zero_rat,) * k + (one_rat,)
                base_le = [(one_form, tuple(one_rat if idx == r else zero_rat for idx in range(k)) + (zero_rat,)) for r in range(k)]
                sat_qe = False
                for zmask in itertools.product((False, True), repeat=d1):
                    eq_z, val_le, sq_req = [], list(base_le), []
                    for j, is_z in enumerate(zmask):
                        if is_z: eq_z.append(ells[j])
                        else: val_le.append((one_form, ells[j])); sq_req.append((ells[j], (0, True)))
                    if lin_qe_sat(k, eq_z, [], val_le, [], sq_req, p):
                        sat_qe = True; break
            assert sat_brute == sat_qe
            total += 1
            if not sat_brute:
                unsat_cnt += 1
    print(f"[Suite 2 / Thm 2] PASS: {total}/{total} diagonal+linear-block instances ({unsat_cnt} UNSAT, {total - unsat_cnt} SAT)")


# --- Suite 3: Proposition 3 (d = 1, arbitrary m, 2-ball ultrametric Helly) ---

def solve_univariate_quad_balls(a, b, c, p, M):
    elems = all_elems(p, M)
    roots = [w for w in elems if poly_is_zero(poly_add(poly_add(poly_mul(a, poly_mul(w, w, p, M), p, M), poly_mul(b, w, p, M), p), c, p))]
    if not roots:
        return [], set()
    r0 = roots[0]
    delta = poly_add(poly_mul(tuple((2 * x) % p for x in a), r0, p, M), b, p)
    va = M if poly_val(a) is None else poly_val(a)
    vd = M if poly_val(delta) is None else poly_val(delta)
    if vd < va or M <= 2 * vd - va:
        rad = max(0, M - vd) if vd < va else max(0, (M - va + 1) // 2)
        balls = [(r0, rad)]
    else:
        a_unit = a[va:] + (0,) * va
        rem = list(delta[va:] + (0,) * va)
        q = [0] * M
        inv_a0 = pow(a_unit[0], p - 2, p)
        for i in range(M - va):
            qi = (rem[i] * inv_a0) % p
            q[i] = qi
            for j in range(M - va - i):
                rem[i + j] = (rem[i + j] - qi * a_unit[j]) % p
        r0_prime = poly_sub(r0, tuple(q), p)
        rad = max(0, M - vd)
        balls = [(r0, rad), (r0_prime, rad)]
    recon = set()
    for ctr, rad in balls:
        for w in elems:
            vd_diff = poly_val(poly_sub(w, ctr, p))
            if vd_diff is None or vd_diff >= rad:
                recon.add(w)
    assert recon == set(roots)
    return balls, set(roots)

def run_suite_3():
    rng = random.Random(123)
    total = 0
    unsat_cnt = 0
    for p, M_list in [(2, [2, 3, 4]), (3, [2, 3]), (5, [2])]:
        for M in M_list:
            for _ in range(60):
                m = rng.choice([2, 3, 4])
                all_balls = []
                common = set(all_elems(p, M))
                for _i in range(m):
                    a = tuple(rng.randrange(p) for _ in range(M))
                    b = tuple(rng.randrange(p) for _ in range(M))
                    c = tuple(rng.randrange(p) for _ in range(M))
                    balls, rset = solve_univariate_quad_balls(a, b, c, p, M)
                    all_balls.append(balls); common &= rset
                if any(len(bs) == 0 for bs in all_balls):
                    helly_unsat = True
                else:
                    helly_unsat = True
                    for choice in itertools.product(*all_balls):
                        ok = True
                        for i in range(m):
                            for j in range(i + 1, m):
                                vd = poly_val(poly_sub(choice[i][0], choice[j][0], p))
                                if vd is not None and vd < min(choice[i][1], choice[j][1]):
                                    ok = False; break
                            if not ok: break
                        if ok:
                            helly_unsat = False; break
                assert (len(common) == 0) == helly_unsat
                total += 1
                if not common:
                    unsat_cnt += 1
    print(f"[Suite 3 / Prop 3] PASS: {total}/{total} univariate multi-quadratic systems ({unsat_cnt} UNSAT)")


# --- Suite 4: Proposition 5 (Self-Similar Deep Stress-Test Family) ---

def run_suite_4():
    for (p, eta, k, check_pencils) in [(3, 2, 1, True), (5, 2, 1, False)]:
        M = 2 * k + 2
        elems = all_elems(p, M)
        sq = {e: poly_mul(e, e, p, M) for e in elems}
        neg_eta = ((-eta) % p,) + (0,) * (M - 1)
        eta2_t2k = (0,) * (2 * k) + ((eta * eta) % p,) + (0,) * (M - 2 * k - 1)
        tkp1 = (0,) * (k + 1) + (1,) + (0,) * (M - k - 2)
        neg_tkp1 = (0,) * (k + 1) + (p - 1,) + (0,) * (M - k - 2)

        norm_vals = {poly_add(sq[x], poly_mul(neg_eta, sq[y], p, M), p) for x in elems for y in elems}
        z_ok = set()
        for z in elems:
            for w in elems:
                if poly_is_zero(poly_add(poly_add(sq[z], poly_mul(neg_eta, sq[w], p, M), p), eta2_t2k, p)):
                    z_ok.add(z); break
        assert len(z_ok) > 0 and all(z[0] == 0 for z in z_ok)
        assert norm_vals.isdisjoint({poly_mul(tkp1, z, p, M) for z in z_ok})
        assert any(all(c == 0 for c in poly_mul(tkp1, z, p, M)[:M - 1]) for z in z_ok)

        if check_pencils:
            q2_vals_by_z = {z: {poly_add(poly_add(sq[z], poly_mul(neg_eta, sq[w], p, M), p), eta2_t2k, p) for w in elems} for z in elems}
            checked = 0
            for l1 in elems:
                for l2 in elems:
                    if l1[0] == 0 and l2[0] == 0:
                        continue
                    l1_norms = {poly_mul(l1, nv, p, M) for nv in norm_vals}
                    hit = False
                    for z in elems:
                        tz = poly_mul(l1, poly_mul(neg_tkp1, z, p, M), p, M)
                        for q2v in q2_vals_by_z[z]:
                            neg_zw = tuple((-c) % p for c in poly_add(poly_mul(l2, q2v, p, M), tz, p))
                            if neg_zw in l1_norms:
                                hit = True; break
                        if hit: break
                    assert hit
                    checked += 1
            print(f"[Suite 4 / Prop 5 p={p}, k={k}] PASS: UNSAT mod t^{M}, SAT mod t^{M-1}, ALL {checked}/{checked} primitive pencils SAT mod t^{M}")
        else:
            print(f"[Suite 4 / Prop 5 p={p}, k={k}] PASS: UNSAT mod t^{M}, SAT mod t^{M-1}")


if __name__ == "__main__":
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
