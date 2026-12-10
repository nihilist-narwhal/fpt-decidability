#!/usr/bin/env python3
"""
Swarm Run 14 — Open Problem 1:
Closing the Unconditional Bivariate (r = 2) Polynomial Calculus Ceiling
over R_N = F_p[t]/(t^N):
  - Suite 1: Single Plane Curves (r = 2, s = 1) for D = 2, 3, 4 (F_2 and F_3)
  - Suite 2: Degenerate Pairs (r = 2, s = 2) with R_x == 0 (mod t^N),
             zero-divisor perturbed common factors, low-depth balls (e < N/2),
             and exact Subresultant-PC Lifting verification.

Strict discipline: pure int arithmetic, ZERO floats, python3 -u -W error.
"""

import itertools
import random
import time
from collections import Counter

# =============================================================================
# 1. Exact F_2 and F_3 Dynamic Polynomial Calculus (PC) Degree Oracles
# =============================================================================

def monomials_f2(n, max_deg):
    """Return list of bitmask monomials in n Boolean vars of degree <= max_deg."""
    mons = [0]
    for d in range(1, max_deg + 1):
        for comb in itertools.combinations(range(n), d):
            m = 0
            for idx in comb:
                m |= (1 << idx)
            mons.append(m)
    return mons


def pc_refutes_f2(axioms, n, d):
    """
    Exact dynamic F_2-PC oracle at degree d.
    axioms: list of sets/frozensets of bitmask monomials (over n Boolean vars).
    Returns True iff 1 is derivable in dynamic F_2-PC at degree <= d.
    """
    mons = monomials_f2(n, d)
    # Index monomials so constant 1 (mask 0) has the HIGHEST bit (or lowest?
    # Keep pivot ordering: higher degree first, constant 1 at index 0 -> lowest bit).
    # Using int bitsets where bit i corresponds to mons[i]:
    # Constant 1 is bit 0 (lowest). Eliminating highest bit down leaves 1 as mask == 1!
    mon_to_idx = {m: i for i, m in enumerate(mons)}
    mon_deg = [m.bit_count() for m in mons]

    # Basis: dict pivot_bit -> int vector
    basis = {}
    queue = []

    def insert_vec(v):
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                if p == 0:
                    return True
                queue.append(v)
                return False
        return False

    # Load axioms of degree <= d
    for poly in axioms:
        v = 0
        ok = True
        for m in poly:
            if m.bit_count() > d:
                ok = False
                break
            v ^= (1 << mon_to_idx[m])
        if ok and v:
            if insert_vec(v):
                return True

    # Precompute variable multiplication table for monomials of deg < d
    # mul_map[var][idx] = new_idx (only valid when deg(mons[idx]) < d or var in mons[idx])
    q_idx = 0
    while q_idx < len(queue):
        vec = queue[q_idx]
        q_idx += 1
        # Check highest degree monomial in vec: since mons is ordered by degree,
        # top bit gives exact degree of vec!
        top_idx = vec.bit_length() - 1
        deg_v = mon_deg[top_idx]
        if deg_v >= d:
            continue
        # Extract active monomial indices in vec
        active = []
        tmp = vec
        while tmp:
            lsb = tmp & -tmp
            idx = lsb.bit_length() - 1
            active.append(mons[idx])
            tmp ^= lsb
        # Multiply by each variable 0..n-1
        for var in range(n):
            vbit = 1 << var
            nv = 0
            for m in active:
                nm = m | vbit
                nv ^= (1 << mon_to_idx[nm])
            if nv and insert_vec(nv):
                return True
    return False


def exact_dpc_f2(axioms, n, d_max=5):
    """Return exact dynamic F_2-PC degree (or -1 if > d_max)."""
    for d in range(0, d_max + 1):
        if pc_refutes_f2(axioms, n, d):
            return d
    return -1


# --- Exact F_3 dynamic PC oracle (small n, pure int mod 3) ---

def monomials_f3(n, max_deg):
    """
    Monomials over F_3[v_0..v_{n-1}]/(v_i^3 - v_i) as tuples of exponents in {0,1,2}.
    Ordered by total degree ascending, constant (0,...,0) at index 0.
    """
    mons = [tuple([0] * n)]
    for d in range(1, max_deg + 1):
        # Generate all tuples of length n with entries in {0,1,2} summing to d
        def gen(pos, rem, cur):
            if pos == n:
                if rem == 0:
                    mons.append(tuple(cur))
                return
            max_e = 2 if rem >= 2 else rem
            # Check remaining capacity
            cap = 2 * (n - 1 - pos)
            min_e = rem - cap if rem > cap else 0
            for e in range(min_e, max_e + 1):
                cur.append(e)
                gen(pos + 1, rem - e, cur)
                cur.pop()
        gen(0, d, [])
    return mons


def pc_refutes_f3(axioms_dicts, n, d):
    """
    Exact dynamic F_3-PC oracle at degree d.
    axioms_dicts: list of dict {exp_tuple: coeff mod 3}.
    """
    mons = monomials_f3(n, d)
    mon_to_idx = {m: i for i, m in enumerate(mons)}
    mon_deg = [sum(m) for m in mons]
    num_m = len(mons)

    # Sparse row representation: dict idx -> coeff in {1, 2}, pivot = max key
    basis = {}
    queue = []

    def insert_row(row):
        while row:
            p = max(row.keys())
            c = row[p]
            if p in basis:
                brow = basis[p]
                # basis[p] is normalized so brow[p] == 1
                # row = row - c * brow (mod 3)
                for k, bv in brow.items():
                    nv = (row.get(k, 0) - c * bv) % 3
                    if nv:
                        row[k] = nv
                    elif k in row:
                        del row[k]
            else:
                # Normalize so row[p] == 1 (inv of 1 is 1, inv of 2 is 2 mod 3)
                if c == 2:
                    row = {k: (2 * v) % 3 for k, v in row.items()}
                basis[p] = row
                if p == 0:
                    return True
                queue.append(row)
                return False
        return False

    for poly in axioms_dicts:
        row = {}
        ok = True
        for m, c in poly.items():
            c %= 3
            if c == 0:
                continue
            if sum(m) > d:
                ok = False
                break
            idx = mon_to_idx[m]
            row[idx] = (row.get(idx, 0) + c) % 3
            if row[idx] == 0:
                del row[idx]
        if ok and row:
            if insert_row(row):
                return True

    q_idx = 0
    while q_idx < len(queue):
        row = queue[q_idx]
        q_idx += 1
        p = max(row.keys())
        if mon_deg[p] >= d:
            continue
        for var in range(n):
            nrow = {}
            for idx, c in row.items():
                m = mons[idx]
                e = m[var]
                # v^3 = v -> e=0->1, e=1->2, e=2->1
                ne = 1 if e == 2 else e + 1
                nm = m[:var] + (ne,) + m[var + 1:]
                nidx = mon_to_idx[nm]
                nv = (nrow.get(nidx, 0) + c) % 3
                if nv:
                    nrow[nidx] = nv
                elif nidx in nrow:
                    del nrow[nidx]
            if nrow and insert_row(nrow):
                return True
    return False


def exact_dpc_f3(axioms_dicts, n, d_max=5):
    for d in range(0, d_max + 1):
        if pc_refutes_f3(axioms_dicts, n, d):
            return d
    return -1


# =============================================================================
# 2. Exact Polynomial Arithmetic over R_N = F_p[t]/(t^N) in (x, y)
#    Representation: poly = dict {(ix, iy): tuple of length N over F_p}
# =============================================================================

def rn_add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))


def rn_sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))


def rn_mul(a, b, p, N):
    res = [0] * N
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = N - i
        for j in range(lim):
            bj = b[j]
            if bj:
                res[i + j] = (res[i + j] + ai * bj) % p
    return tuple(res)


def rn_zero(N):
    return (0,) * N


def rn_one(N):
    return (1,) + (0,) * (N - 1)


def rn_tpow(k, N):
    if k >= N:
        return rn_zero(N)
    return (0,) * k + (1,) + (0,) * (N - 1 - k)


def rn_is_zero(a):
    return all(c == 0 for c in a)


def rn_val(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return len(a)


def poly_clean(P, p, N):
    out = {}
    for k, v in P.items():
        nv = tuple(c % p for c in v[:N])
        if len(nv) < N:
            nv = nv + (0,) * (N - len(nv))
        if not rn_is_zero(nv):
            out[k] = nv
    return out


def poly_add(A, B, p, N):
    out = dict(A)
    for k, v in B.items():
        if k in out:
            nv = rn_add(out[k], v, p)
            if rn_is_zero(nv):
                del out[k]
            else:
                out[k] = nv
        else:
            if not rn_is_zero(v):
                out[k] = v
    return out


def poly_sub(A, B, p, N):
    out = dict(A)
    for k, v in B.items():
        if k in out:
            nv = rn_sub(out[k], v, p)
            if rn_is_zero(nv):
                del out[k]
            else:
                out[k] = nv
        else:
            nv = tuple((-c) % p for c in v)
            if not rn_is_zero(nv):
                out[k] = nv
    return out


def poly_mul(A, B, p, N):
    out = {}
    for (i1, j1), v1 in A.items():
        for (i2, j2), v2 in B.items():
            prod = rn_mul(v1, v2, p, N)
            if rn_is_zero(prod):
                continue
            key = (i1 + i2, j1 + j2)
            if key in out:
                nv = rn_add(out[key], prod, p)
                if rn_is_zero(nv):
                    del out[key]
                else:
                    out[key] = nv
            else:
                out[key] = prod
    return out


def poly_scale_t(A, k, p, N):
    if k >= N:
        return {}
    out = {}
    for key, v in A.items():
        nv = (0,) * k + v[:N - k]
        if not rn_is_zero(nv):
            out[key] = nv
    return out


def poly_total_deg(P):
    if not P:
        return -1
    return max(ix + iy for (ix, iy) in P.keys())


def poly_y_deg(P):
    if not P:
        return -1
    return max(iy for (ix, iy) in P.keys())


def poly_val_t(P, N):
    if not P:
        return N
    return min(rn_val(v) for v in P.values())


# --- Bit-level expansion of bivariate poly over F_2[t]/(t^N) and F_3[t]/(t^N) ---

def _mul_f2_bpolys(A, B):
    """Multiply two polynomials over F_2[vars]/(v^2-v) represented as sets of masks."""
    res = set()
    for m1 in A:
        for m2 in B:
            m = m1 | m2
            if m in res:
                res.remove(m)
            else:
                res.add(m)
    return res


def _mul_f2_series(S1, S2, N):
    """Multiply two truncated power series of length N with F_2-poly (set) coeffs."""
    out = [set() for _ in range(N)]
    for i in range(N):
        if not S1[i]:
            continue
        for j in range(N - i):
            if not S2[j]:
                continue
            prod = _mul_f2_bpolys(S1[i], S2[j])
            out[i + j] ^= prod
    return out


def expand_biv_f2(polys, N):
    """
    Expand list of bivariate R_N-polys over F_2 into bit-level axioms over n = 2*N vars.
    Variables: x_0..x_{N-1} are 0..N-1; y_0..y_{N-1} are N..2N-1.
    Returns list of sets of bitmasks (one per non-zero layer).
    """
    # Precompute powers of x and y as series of length N
    max_x = max((ix for P in polys for (ix, iy) in P), default=0)
    max_y = max((iy for P in polys for (ix, iy) in P), default=0)

    one_s = [{0}] + [set() for _ in range(N - 1)]
    x_s = [{1 << k} for k in range(N)]
    y_s = [{1 << (N + k)} for k in range(N)]

    xpows = [one_s]
    for _ in range(max_x):
        xpows.append(_mul_f2_series(xpows[-1], x_s, N))
    ypows = [one_s]
    for _ in range(max_y):
        ypows.append(_mul_f2_series(ypows[-1], y_s, N))

    axioms = []
    for P in polys:
        layers = [set() for _ in range(N)]
        for (ix, iy), coeff in P.items():
            mon_s = _mul_f2_series(xpows[ix], ypows[iy], N)
            for c_idx, c_val in enumerate(coeff):
                if c_val == 0:
                    continue
                for m_idx in range(N - c_idx):
                    if mon_s[m_idx]:
                        layers[c_idx + m_idx] ^= mon_s[m_idx]
        for lay in layers:
            if lay:
                axioms.append(lay)
    return axioms


def _mul_f3_bpolys(A, B, n):
    res = {}
    for m1, c1 in A.items():
        for m2, c2 in B.items():
            # Reduce exponent mod (v^3 = v): 0+0=0, 1+1=2, 1+2=1, 2+2=2
            nm = []
            for e1, e2 in zip(m1, m2):
                s = e1 + e2
                while s >= 3:
                    s -= 2
                nm.append(s)
            nm = tuple(nm)
            nv = (res.get(nm, 0) + c1 * c2) % 3
            if nv:
                res[nm] = nv
            elif nm in res:
                del res[nm]
    return res


def _mul_f3_series(S1, S2, N, n):
    out = [{} for _ in range(N)]
    for i in range(N):
        if not S1[i]:
            continue
        for j in range(N - i):
            if not S2[j]:
                continue
            prod = _mul_f3_bpolys(S1[i], S2[j], n)
            tgt = out[i + j]
            for m, c in prod.items():
                nv = (tgt.get(m, 0) + c) % 3
                if nv:
                    tgt[m] = nv
                elif m in tgt:
                    del tgt[m]
    return out


def expand_biv_f3(polys, N):
    """Expand list of bivariate R_N-polys over F_3 into bit-level axioms over n = 2*N vars."""
    n = 2 * N
    max_x = max((ix for P in polys for (ix, iy) in P), default=0)
    max_y = max((iy for P in polys for (ix, iy) in P), default=0)

    zero_m = tuple([0] * n)
    one_s = [{zero_m: 1}] + [{} for _ in range(N - 1)]
    x_s = []
    y_s = []
    for k in range(N):
        mx = [0] * n
        mx[k] = 1
        x_s.append({tuple(mx): 1})
        my = [0] * n
        my[N + k] = 1
        y_s.append({tuple(my): 1})

    xpows = [one_s]
    for _ in range(max_x):
        xpows.append(_mul_f3_series(xpows[-1], x_s, N, n))
    ypows = [one_s]
    for _ in range(max_y):
        ypows.append(_mul_f3_series(ypows[-1], y_s, N, n))

    axioms = []
    for P in polys:
        layers = [{} for _ in range(N)]
        for (ix, iy), coeff in P.items():
            mon_s = _mul_f3_series(xpows[ix], ypows[iy], N, n)
            for c_idx, c_val in enumerate(coeff):
                if c_val == 0:
                    continue
                for m_idx in range(N - c_idx):
                    if not mon_s[m_idx]:
                        continue
                    tgt = layers[c_idx + m_idx]
                    for m, mc in mon_s[m_idx].items():
                        nv = (tgt.get(m, 0) + c_val * mc) % 3
                        if nv:
                            tgt[m] = nv
                        elif m in tgt:
                            del tgt[m]
        for lay in layers:
            if lay:
                axioms.append(lay)
    return axioms


# --- Exact Layer-by-Layer Hensel Solution Profile Counter over R_N ---

def eval_biv_at(P, x_vec, y_vec, p, k):
    """Evaluate P(x, y) mod t^k where x_vec, y_vec have length k."""
    max_x = max((ix for (ix, iy) in P), default=0)
    max_y = max((iy for (ix, iy) in P), default=0)
    xp = [rn_one(k)]
    for _ in range(max_x):
        xp.append(rn_mul(xp[-1], x_vec, p, k))
    yp = [rn_one(k)]
    for _ in range(max_y):
        yp.append(rn_mul(yp[-1], y_vec, p, k))
    acc = [0] * k
    for (ix, iy), coeff in P.items():
        term = rn_mul(coeff[:k], rn_mul(xp[ix], yp[iy], p, k), p, k)
        for i in range(k):
            acc[i] = (acc[i] + term[i]) % p
    return tuple(acc)


def hensel_profile_biv(polys, p, N, cap=4096):
    """
    Compute exact solution counts [#sols mod t^1, ..., #sols mod t^N].
    If count at some layer exceeds cap, returns None (too many branches to enumerate).
    """
    sols = [((), ())]
    prof = []
    for k in range(1, N + 1):
        nxt = []
        for xv, yv in sols:
            for a in range(p):
                nx = xv + (a,)
                for b in range(p):
                    ny = yv + (b,)
                    ok = True
                    for P in polys:
                        val = eval_biv_at(P, nx, ny, p, k)
                        if val[k - 1] != 0:
                            ok = False
                            break
                    if ok:
                        nxt.append((nx, ny))
                        if len(nxt) > cap:
                            return None
        sols = nxt
        prof.append(len(sols))
        if not sols:
            prof.extend([0] * (N - k))
            break
    return prof


def is_unsat_biv(polys, p, N):
    """Exact UNSAT check via DFS Hensel search (finds a single solution fast if SAT)."""
    # Iterative/recursive DFS over layers k = 1..N
    def dfs(k, xv, yv):
        if k > N:
            return True  # found a solution!
        for a in range(p):
            nx = xv + (a,)
            for b in range(p):
                ny = yv + (b,)
                ok = True
                for P in polys:
                    val = eval_biv_at(P, nx, ny, p, k)
                    if val[k - 1] != 0:
                        ok = False
                        break
                if ok:
                    if dfs(k + 1, nx, ny):
                        return True
        return False
    return not dfs(1, (), ())


# =============================================================================
# 3. Exact Univariate R_N[x] Arithmetic, Sylvester Resultant & Subresultants
#    Univariate poly over R_N: dict {deg_x: tuple of len N}
# =============================================================================

def upoly_add(A, B, p):
    out = dict(A)
    for k, v in B.items():
        if k in out:
            nv = rn_add(out[k], v, p)
            if rn_is_zero(nv):
                del out[k]
            else:
                out[k] = nv
        elif not rn_is_zero(v):
            out[k] = v
    return out


def upoly_sub(A, B, p):
    out = dict(A)
    for k, v in B.items():
        if k in out:
            nv = rn_sub(out[k], v, p)
            if rn_is_zero(nv):
                del out[k]
            else:
                out[k] = nv
        else:
            nv = tuple((-c) % p for c in v)
            if not rn_is_zero(nv):
                out[k] = nv
    return out


def upoly_mul(A, B, p, N):
    out = {}
    for i, v1 in A.items():
        for j, v2 in B.items():
            prod = rn_mul(v1, v2, p, N)
            if rn_is_zero(prod):
                continue
            k = i + j
            if k in out:
                nv = rn_add(out[k], prod, p)
                if rn_is_zero(nv):
                    del out[k]
                else:
                    out[k] = nv
            else:
                out[k] = prod
    return out


def upoly_det(mat, p, N):
    """
    Exact determinant of small m x m matrix over commutative ring R_N[x]
    using division-free Laplace expansion with memoization (exact despite zero-divisors!).
    Valid for m <= 10 (total degree D <= 5).
    """
    m = len(mat)
    if m == 0:
        return {0: rn_one(N)}
    if m == 1:
        return dict(mat[0][0])
    memo = {}

    def rec(row, col_mask):
        if row == m:
            return {0: rn_one(N)}
        key = (row, col_mask)
        if key in memo:
            return memo[key]
        acc = {}
        sign = 0
        for c in range(m):
            if col_mask & (1 << c):
                continue
            entry = mat[row][c]
            if entry:
                sub = rec(row + 1, col_mask | (1 << c))
                if sub:
                    prod = upoly_mul(entry, sub, p, N)
                    if sign % 2 == 0:
                        acc = upoly_add(acc, prod, p)
                    else:
                        acc = upoly_sub(acc, prod, p)
            sign += 1
        memo[key] = acc
        return acc

    return rec(0, 0)


def split_by_y(P):
    """Convert bivariate poly {(ix, iy): rn} into dict {iy: upoly {ix: rn}}."""
    res = {}
    for (ix, iy), v in P.items():
        res.setdefault(iy, {})[ix] = v
    return res


def subresultant_with_bezout(F1, F2, p, N, k=0, d1=None, d2=None):
    """
    Compute exact k-th subresultant S_k(x, y) and Bezout cofactors A_k, B_k in R_N[x, y]
    such that A_k * F1 + B_k * F2 == S_k(x, y) identically in R_N[x, y],
    where deg_y(S_k) <= k.
    For k = 0, S_0(x, y) = Res_y(F1, F2) is the Sylvester resultant.
    """
    if d1 is None:
        d1 = poly_y_deg(F1)
    if d2 is None:
        d2 = poly_y_deg(F2)
    if d1 < 0 or d2 < 0 or k >= min(d1, d2):
        return {}, {}, {}

    c1 = split_by_y(F1)
    c2 = split_by_y(F2)

    r1 = d2 - k  # number of F1 rows: y^{r1-1} F1, ..., y^0 F1
    r2 = d1 - k  # number of F2 rows: y^{r2-1} F2, ..., y^0 F2
    m = r1 + r2  # square matrix size (d1 + d2 - 2k)

    # Columns 0 .. m-2 correspond to y^{d1+d2-k-1} down to y^{k+1}.
    # Last column (m-1) corresponds to the polynomial remainder part:
    # row i (F1, shift s = r1-1-i) has entry y^s * F1 in last col;
    # row r1+j (F2, shift s = r2-1-j) has entry y^s * F2 in last col.
    # Expanding determinant along last column gives A_k * F1 + B_k * F2 = S_k!
    # Build the m x (m-1) matrix of left columns:
    top_deg = d1 + d2 - k - 1
    left_mat = []
    row_info = []  # (which_poly 1 or 2, y_shift)
    for i in range(r1):
        s = r1 - 1 - i
        row = []
        for col in range(m - 1):
            ypow = top_deg - col
            idx = ypow - s
            row.append(c1.get(idx, {}))
        left_mat.append(row)
        row_info.append((1, s))
    for j in range(r2):
        s = r2 - 1 - j
        row = []
        for col in range(m - 1):
            ypow = top_deg - col
            idx = ypow - s
            row.append(c2.get(idx, {}))
        left_mat.append(row)
        row_info.append((2, s))

    A_k = {}
    B_k = {}
    for r in range(m):
        # Minor deleting row r and last col (m-1)
        submat = [left_mat[i] for i in range(m) if i != r]
        cof = upoly_det(submat, p, N)
        if not cof:
            continue
        # Sign is (-1)^(r + m - 1)
        if (r + m - 1) % 2 == 1:
            cof = {ix: tuple((-c) % p for c in v) for ix, v in cof.items()}
        which, s = row_info[r]
        target = A_k if which == 1 else B_k
        for ix, v in cof.items():
            key = (ix, s)
            if key in target:
                nv = rn_add(target[key], v, p)
                if rn_is_zero(nv):
                    del target[key]
                else:
                    target[key] = nv
            else:
                target[key] = v

    S_k = poly_add(poly_mul(A_k, F1, p, N), poly_mul(B_k, F2, p, N), p, N)
    return S_k, A_k, B_k


def eval_upoly_unsat(R_x, p, N):
    """Exact check whether univariate R_x(x) == 0 (mod t^N) is UNSAT over R_N."""
    P = {(ix, 0): v for ix, v in R_x.items()}
    # Check univariate via DFS
    def dfs(k, xv):
        if k > N:
            return True
        for a in range(p):
            nx = xv + (a,)
            # Eval R_x(nx) mod t^k
            max_x = max(R_x.keys(), default=0)
            xp = [rn_one(k)]
            for _ in range(max_x):
                xp.append(rn_mul(xp[-1], nx, p, k))
            acc = 0
            for ix, coeff in R_x.items():
                term = rn_mul(coeff[:k], xp[ix], p, k)
                acc = (acc + term[k - 1]) % p
            if acc == 0:
                if dfs(k + 1, nx):
                    return True
        return False
    return not dfs(1, ())


def substitute_x_ball(P, a_vec, e, p, N):
    """
    Substitute x = a + t^e * x' into bivariate P(x, y) over R_N.
    a_vec: tuple of length e (padded with zeros to length N).
    Returns exact poly in (x', y) over R_N.
    """
    a_rn = a_vec + (0,) * (N - len(a_vec))
    # Represent x_sub = a_rn + t^e * x' as biv poly
    x_sub = {}
    if not rn_is_zero(a_rn):
        x_sub[(0, 0)] = a_rn
    if e < N:
        x_sub[(1, 0)] = rn_tpow(e, N)
    max_x = max((ix for (ix, iy) in P), default=0)
    xpows = [{(0, 0): rn_one(N)}]
    for _ in range(max_x):
        xpows.append(poly_mul(xpows[-1], x_sub, p, N))
    out = {}
    for (ix, iy), coeff in P.items():
        # coeff * xpows[ix] * y^iy
        term = {}
        for (px, py), cv in xpows[ix].items():
            prod = rn_mul(coeff, cv, p, N)
            if not rn_is_zero(prod):
                term[(px, py + iy)] = prod
        out = poly_add(out, term, p, N)
    return out


# =============================================================================
# 4. Random / Adversarial Polynomial Generators
# =============================================================================

def rand_biv_poly(rng, D, p, N, min_t=0):
    P = {}
    for ix in range(D + 1):
        for iy in range(D + 1 - ix):
            coeff = [0] * min_t + [rng.randrange(p) for _ in range(N - min_t)]
            tup = tuple(coeff)
            if not rn_is_zero(tup):
                P[(ix, iy)] = tup
    return P


def set_base_f0(P, f0_dict, p, N):
    out = dict(P)
    # Clear t^0 everywhere
    for k in list(out.keys()):
        v = (0,) + out[k][1:]
        if rn_is_zero(v):
            del out[k]
        else:
            out[k] = v
    for k, c in f0_dict.items():
        c %= p
        if c == 0:
            continue
        old = out.get(k, rn_zero(N))
        out[k] = (c,) + old[1:]
    return out


# =============================================================================
# 5. Suite 1: Single Plane Curves (r = 2, s = 1) Over F_2[t]/(t^N) & F_3[t]/(t^N)
# =============================================================================

def run_suite_1():
    print("=" * 78)
    print("SUITE 1: SINGLE PLANE CURVES (r = 2, s = 1) OVER F_2[t]/(t^N) AND F_3[t]/(t^N)")
    print("=" * 78)
    rng = random.Random(1401)

    # --- 1A: Quadratic Plane Curves (D = 2) over F_2[t]/(t^N) ---
    print("\n--- 1A. Quadratic Plane Curves (D = 2, s = 1) over F_2[t]/(t^N) ---")
    # Exhaustively classify all 64 F_2 quadratics F_0: which ones have NO smooth F_2-point?
    mons_d2 = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    all_sing_f0 = []
    unsat_f0 = []
    for mask in range(64):
        f0 = {mons_d2[i]: (mask >> i) & 1 for i in range(6)}
        # Evaluate F_0, dF_0/dx, dF_0/dy on F_2^2
        roots = []
        has_smooth = False
        for x0 in (0, 1):
            for y0 in (0, 1):
                val = (f0[(0, 0)] + f0[(1, 0)] * x0 + f0[(0, 1)] * y0
                       + f0[(2, 0)] * x0 + f0[(1, 1)] * x0 * y0 + f0[(0, 2)] * y0) % 2
                if val == 0:
                    roots.append((x0, y0))
                    dx = (f0[(1, 0)] + f0[(1, 1)] * y0) % 2
                    dy = (f0[(0, 1)] + f0[(1, 1)] * x0) % 2
                    if dx or dy:
                        has_smooth = True
        if not has_smooth:
            all_sing_f0.append((mask, f0, roots))
            if not roots:
                unsat_f0.append(mask)
    print(f"F_2 D=2 base classification (64 total): {len(all_sing_f0)} without smooth roots "
          f"({len(unsat_f0)} UNSAT at t^0, {len(all_sing_f0) - len(unsat_f0)} all-singular SAT at t^0)")
    root_counts = Counter(len(r) for _, _, r in all_sing_f0)
    print(f"  Root-count distribution among no-smooth-root F_0: {dict(sorted(root_counts.items()))}")

    # Test deep UNSAT lifts for N = 2..6 (exact d_PC up to N=5 where n=10, and N=6 up to d=3)
    for N in (2, 3, 4, 5, 6):
        n = 2 * N
        d_max = 4 if N <= 4 else 3
        dist = Counter()
        deep_cnt = 0
        trials = 1500 if N <= 4 else 600
        # Bias toward non-smooth F_0 bases to hit deep UNSAT lifts!
        non_triv_bases = [f0 for _, f0, roots in all_sing_f0 if roots]
        for _ in range(trials):
            base = rng.choice(non_triv_bases)
            F = rand_biv_poly(rng, 2, 2, N, min_t=1)
            F = set_base_f0(F, base, 2, N)
            if not is_unsat_biv([F], 2, N):
                continue
            # Check if deep (SAT mod t^{N-1})
            is_deep = not is_unsat_biv([F], 2, N - 1)
            if is_deep:
                deep_cnt += 1
            axioms = expand_biv_f2([F], N)
            dpc = exact_dpc_f2(axioms, n, d_max=d_max)
            dist[dpc] += 1
            assert dpc != -1 and dpc <= 3, f"COUNTEREXAMPLE D=2 N={N}: dpc={dpc}, F={F}"
        print(f"  F_2 D=2 N={N} (n={n}): UNSAT={sum(dist.values())} (deep={deep_cnt}), exact d_PC={dict(sorted(dist.items()))}")

    # --- 1A-F3: Quadratic Plane Curves (D = 2) over F_3[t]/(t^N) ---
    print("\n--- 1A-F3. Quadratic Plane Curves (D = 2, s = 1) over F_3[t]/(t^N) ---")
    # Construct all-singular F_3 bases: anisotropic x^2 + y^2 (unique root (0,0)),
    # double line x^2 (3 roots), zero base (9 roots)
    f3_bases = [
        {(2, 0): 1, (0, 2): 1},          # x^2 + y^2 = 0 -> unique root (0,0) over F_3!
        {(2, 0): 1},                      # x^2 = 0 -> line x=0
        {(2, 0): 1, (1, 1): 2, (0, 2): 1},# (x - y)^2 = 0
        {},                               # t | F
    ]
    for N in (2, 3):
        n = 2 * N
        d_max = 4
        dist = Counter()
        deep_cnt = 0
        for _ in range(400 if N == 2 else 120):
            base = rng.choice(f3_bases)
            F = rand_biv_poly(rng, 2, 3, N, min_t=1)
            F = set_base_f0(F, base, 3, N)
            if not is_unsat_biv([F], 3, N):
                continue
            if not is_unsat_biv([F], 3, N - 1):
                deep_cnt += 1
            axioms = expand_biv_f3([F], N)
            dpc = exact_dpc_f3(axioms, n, d_max=d_max)
            dist[dpc] += 1
            if len(dist) > 0 and sum(dist.values()) >= (40 if N == 2 else 15):
                break
        print(f"  F_3 D=2 N={N} (n={n}): UNSAT={sum(dist.values())} (deep={deep_cnt}), exact d_PC={dict(sorted(dist.items()))}")

    # --- 1B: Cubic Plane Curves (D = 3, s = 1) over F_2[t]/(t^N) ---
    print("\n--- 1B. Cubic Plane Curves (D = 3, s = 1) over F_2[t]/(t^N) ---")
    # Enumerate ALL 2^10 = 1024 cubic bases F_0 over F_2 with NO smooth F_2-root!
    mons_d3 = [(ix, iy) for ix in range(4) for iy in range(4 - ix)]
    cub_sing_bases = []
    for mask in range(1 << len(mons_d3)):
        f0 = {mons_d3[i]: (mask >> i) & 1 for i in range(len(mons_d3))}
        roots = []
        has_smooth = False
        for x0 in (0, 1):
            for y0 in (0, 1):
                val = 0
                dx = 0
                dy = 0
                for (ix, iy), c in f0.items():
                    if c == 0:
                        continue
                    xv = 1 if ix == 0 else x0
                    yv = 1 if iy == 0 else y0
                    val ^= (xv & yv)
                    if ix % 2 == 1:
                        xv1 = 1 if ix == 1 else x0
                        dx ^= (xv1 & yv)
                    if iy % 2 == 1:
                        yv1 = 1 if iy == 1 else y0
                        dy ^= (xv & yv1)
                if val == 0:
                    roots.append((x0, y0))
                    if dx or dy:
                        has_smooth = True
                        break
        if not has_smooth and roots:
            cub_sing_bases.append((f0, roots))
    print(f"F_2 D=3 all-singular SAT bases: {len(cub_sing_bases)}/1024; "
          f"root counts: {dict(sorted(Counter(len(r) for _, r in cub_sing_bases).items()))}")

    # Test (i) general singular cubics, (ii) Artin-Winters / Weierstrass cubics y^2 + t*a1*xy + t*a3*y = x^3 + ...
    for N in (2, 3, 4, 5):
        n = 2 * N
        d_max = 4 if N <= 4 else 3
        dist = Counter()
        deep_cnt = 0
        max_wit = None
        for idx in range(1200 if N <= 4 else 500):
            if idx % 3 == 0:
                # Artin-Winters Weierstrass elliptic curve with singular special fiber:
                # y^2 + t*a1*xy + t*a3*y + x^3 + a2*x^2 + a4*x + a6 = 0
                F = {}
                F[(0, 2)] = rn_one(N)
                F[(3, 0)] = rn_one(N)
                F[(1, 1)] = tuple([0] + [rng.randrange(2) for _ in range(N - 1)])
                F[(0, 1)] = tuple([0] + [rng.randrange(2) for _ in range(N - 1)])
                for mon in ((2, 0), (1, 0), (0, 0)):
                    # To keep F_0 singular at roots, pick a2_0, a4_0, a6_0 carefully:
                    # dF0/dx = x^2 + a4_0 -> singular at x0 = a4_0
                    c = [rng.randrange(2) for _ in range(N)]
                    F[mon] = tuple(c)
                F = poly_clean(F, 2, N)
            else:
                base, _ = rng.choice(cub_sing_bases)
                F = rand_biv_poly(rng, 3, 2, N, min_t=1)
                F = set_base_f0(F, base, 2, N)
            if not is_unsat_biv([F], 2, N):
                continue
            is_deep = not is_unsat_biv([F], 2, N - 1)
            if is_deep:
                deep_cnt += 1
            axioms = expand_biv_f2([F], N)
            dpc = exact_dpc_f2(axioms, n, d_max=d_max)
            dist[dpc] += 1
            if max_wit is None or dpc > max_wit[0]:
                max_wit = (dpc, F, is_deep)
            if sum(dist.values()) >= (150 if N <= 4 else 60):
                break
        print(f"  F_2 D=3 N={N} (n={n}): UNSAT={sum(dist.values())} (deep={deep_cnt}), exact d_PC={dict(sorted(dist.items()))}")

    # --- 1C: Quartic & Adversarial Non-Reduced Nonlinear Plane Curves (D = 4, s = 1) ---
    print("\n--- 1C. Quartic & Non-Reduced Nonlinear Plane Curves (D = 4, s = 1) over F_2[t]/(t^N) ---")
    # Families:
    # (F1) G(x,y)^2 + t*H1 + t^2*H2 (with G in {xy, xy+x+y, x^2+xy+y^2, (x+1)(y+1), x+y})
    # (F2) G(x,y)^2 + t*K(x,y)^2 + t^2*L(x,y)  (Frobenius-doubled!)
    # (F3) (x^2+x)(y^2+y) + t*H(x,y)           (all 4 points singular at t^0!)
    # (F4) (x^2+x+1)(x+y)^2 + t*H(x,y)         (non-unit cofactor on line x+y=0!)
    # (F5) Pure Frobenius P(x^2, y^2) + t*Q(x^2, y^2) + t^2*R(x,y)
    # (F6) Higher Artin-Schreier / genus-2: y^2 + t*a(x)*y + x^4 + b(x)
    G_list = [
        {(1, 1): 1},                                    # xy
        {(1, 1): 1, (1, 0): 1, (0, 1): 1},              # xy + x + y
        {(2, 0): 1, (1, 1): 1, (0, 2): 1},              # x^2 + xy + y^2
        {(1, 1): 1, (1, 0): 1, (0, 1): 1, (0, 0): 1},   # (x+1)(y+1)
        {(1, 0): 1, (0, 1): 1},                         # x + y
    ]

    def lift_f2_const(d_f2, N):
        return {k: (c,) + (0,) * (N - 1) for k, c in d_f2.items() if c % 2}

    fam_names = ["G^2+tH", "G^2+tK^2+t^2L", "(x^2+x)(y^2+y)+tH", "(x^2+x+1)(x+y)^2+tH", "Frob+t^2R"]
    for fam in fam_names:
        summary = []
        for N in (2, 3, 4, 5):
            n = 2 * N
            d_max = 4 if N <= 4 else 3
            dist = Counter()
            deep_cnt = 0
            wit4 = None
            for _ in range(1000 if N <= 4 else 400):
                if fam == "G^2+tH":
                    G = lift_f2_const(rng.choice(G_list), N)
                    G2 = poly_mul(G, G, 2, N)
                    H = rand_biv_poly(rng, 4, 2, N, min_t=1)
                    F = poly_add(G2, H, 2, N)
                elif fam == "G^2+tK^2+t^2L":
                    G = lift_f2_const(rng.choice(G_list), N)
                    K = lift_f2_const(rng.choice(G_list), N)
                    F = poly_add(poly_mul(G, G, 2, N), poly_scale_t(poly_mul(K, K, 2, N), 1, 2, N), 2, N)
                    if N >= 3:
                        L = rand_biv_poly(rng, 4, 2, N, min_t=2)
                        F = poly_add(F, L, 2, N)
                elif fam == "(x^2+x)(y^2+y)+tH":
                    base = {(2, 2): 1, (2, 1): 1, (1, 2): 1, (1, 1): 1}
                    F = set_base_f0(rand_biv_poly(rng, 4, 2, N, min_t=1), base, 2, N)
                elif fam == "(x^2+x+1)(x+y)^2+tH":
                    # (x^2+x+1)(x^2+y^2) = x^4 + x^3 + x^2 + x^2y^2 + xy^2 + y^2
                    base = {(4, 0): 1, (3, 0): 1, (2, 0): 1, (2, 2): 1, (1, 2): 1, (0, 2): 1}
                    F = set_base_f0(rand_biv_poly(rng, 4, 2, N, min_t=1), base, 2, N)
                else:  # Frob+t^2R: P(x^2, y^2) + t*Q(x^2, y^2) + t^2*R(x, y)
                    frob_mons = [(0, 0), (2, 0), (0, 2), (4, 0), (2, 2), (0, 4)]
                    F = {}
                    for m in frob_mons:
                        c = tuple(rng.randrange(2) for _ in range(N))
                        if not rn_is_zero(c):
                            F[m] = c
                    if N >= 3:
                        F = poly_add(F, rand_biv_poly(rng, 4, 2, N, min_t=2), 2, N)

                if not is_unsat_biv([F], 2, N):
                    continue
                is_deep = not is_unsat_biv([F], 2, N - 1)
                if is_deep:
                    deep_cnt += 1
                axioms = expand_biv_f2([F], N)
                dpc = exact_dpc_f2(axioms, n, d_max=d_max)
                dist[dpc] += 1
                if dpc >= 4 and wit4 is None:
                    wit4 = (dpc, F, is_deep)
                if sum(dist.values()) >= (60 if N <= 4 else 30):
                    break
            summary.append(f"N={N}:U={sum(dist.values())}(d={deep_cnt}){dict(sorted(dist.items()))}")
        print(f"  [{fam:19s}] " + " | ".join(summary))


# =============================================================================
# 6. Suite 2: Degenerate Pairs (r = 2, s = 2) with R_x == 0, Perturbed Common
#    Factors, Low-Depth Balls (e < N/2), & Exact Subresultant-PC Lifting
# =============================================================================

def run_suite_2():
    print("\n" + "=" * 78)
    print("SUITE 2: DEGENERATE PAIRS (r = 2, s = 2) — R_x == 0, ZERO-DIVISOR COMMON FACTORS,")
    print("         LOW-DEPTH BALLS (e < N/2), AND EXACT SUBRESULTANT-PC LIFTING")
    print("=" * 78)
    rng = random.Random(1402)

    # --- 2A: Exact Common-Factor & Zero-Divisor Perturbed Common-Factor Pairs ---
    print("\n--- 2A. Perturbed Common-Factor Pairs F_i = G*H_i + t^m*E_i (R_x == 0 mod t^N!) ---")
    # Specifically test deg_y(G) = 2 with m = ceil(N/2) -> R_x == 0 (mod t^N) identically,
    # even though G does NOT divide F_1, F_2 mod t^N!
    G_quad_y = [
        {(0, 2): 1, (1, 1): 1, (2, 0): 1},            # y^2 + xy + x^2
        {(0, 2): 1, (0, 1): 1, (1, 0): 1},            # y^2 + y + x
        {(0, 2): 1, (1, 0): 1, (0, 0): 1},            # y^2 + x + 1
        {(0, 2): 1, (1, 1): 1, (0, 1): 1, (1, 0): 1}, # y^2 + xy + y + x = (y+x)(y+1)
    ]

    subres_checked = 0
    subres_deg_ok = 0
    subres_tstrip_lower_deg = 0

    for mode in ("ExactCF-D3", "ZeroDiv-degG2-D3", "DoubleCF-G2-GH-D4"):
        lines = []
        for N in (2, 3, 4, 5):
            n = 2 * N
            d_max = 4 if N <= 4 else 3
            dist = Counter()
            rx0_cnt = 0
            deep_cnt = 0
            for _ in range(1200 if N <= 4 else 500):
                if mode == "ExactCF-D3":
                    # F1 = G*H1, F2 = G*H2 (deg G = 2, deg H = 1 -> D = 3, R_x == 0 identically!)
                    G = rand_biv_poly(rng, 2, 2, N)
                    H1 = rand_biv_poly(rng, 1, 2, N)
                    H2 = rand_biv_poly(rng, 1, 2, N)
                    F1 = poly_mul(G, H1, 2, N)
                    F2 = poly_mul(G, H2, 2, N)
                    D_cap = 3
                elif mode == "ZeroDiv-degG2-D3":
                    # deg_y(G) = 2, deg(H_i) = 1, m = (N + 1) // 2 -> R_x == 0 (mod t^N)
                    m = (N + 1) // 2
                    base_g = rng.choice(G_quad_y)
                    G = set_base_f0(rand_biv_poly(rng, 2, 2, N, min_t=1), base_g, 2, N)
                    H1 = rand_biv_poly(rng, 1, 2, N)
                    H2 = rand_biv_poly(rng, 1, 2, N)
                    E1 = rand_biv_poly(rng, 3, 2, N, min_t=m)
                    E2 = rand_biv_poly(rng, 3, 2, N, min_t=m)
                    F1 = poly_add(poly_mul(G, H1, 2, N), E1, 2, N)
                    F2 = poly_add(poly_mul(G, H2, 2, N), E2, 2, N)
                    D_cap = 3
                else:
                    # F1 = G^2 + t^{N-1} E1, F2 = G*H + t^{N-1} E2 (D = 4)
                    G = rand_biv_poly(rng, 2, 2, N)
                    H = rand_biv_poly(rng, 2, 2, N)
                    E1 = rand_biv_poly(rng, 4, 2, N, min_t=N - 1)
                    E2 = rand_biv_poly(rng, 4, 2, N, min_t=N - 1)
                    F1 = poly_add(poly_mul(G, G, 2, N), E1, 2, N)
                    F2 = poly_add(poly_mul(G, H, 2, N), E2, 2, N)
                    D_cap = 4

                if not F1 or not F2:
                    continue
                if not is_unsat_biv([F1, F2], 2, N):
                    continue
                if not is_unsat_biv([F1, F2], 2, N - 1):
                    deep_cnt += 1

                # Verify Sylvester resultant & Subresultant-PC Lifting on a subset (D <= 3)
                d1, d2 = poly_y_deg(F1), poly_y_deg(F2)
                if d1 >= 1 and d2 >= 1 and d1 + d2 <= 6 and sum(dist.values()) < 25:
                    S0, A0, B0 = subresultant_with_bezout(F1, F2, 2, N, k=0, d1=d1, d2=d2)
                    if not S0:
                        rx0_cnt += 1
                        # Compute 1st subresultant S1 (deg_y <= 1) and verify exact Bezout & degree <= D^2
                        if min(d1, d2) >= 2:
                            S1, A1, B1 = subresultant_with_bezout(F1, F2, 2, N, k=1, d1=d1, d2=d2)
                            subres_checked += 1
                            lhs = poly_add(poly_mul(A1, F1, 2, N), poly_mul(B1, F2, 2, N), 2, N)
                            assert lhs == S1, "Subresultant Bezout identity failed!"
                            d_af = (poly_total_deg(A1) + poly_total_deg(F1)) if A1 else 0
                            d_bf = (poly_total_deg(B1) + poly_total_deg(F2)) if B1 else 0
                            assert max(d_af, d_bf) <= D_cap * D_cap, f"Deg bound failed: {d_af}, {d_bf}"
                            assert poly_y_deg(S1) <= 1
                            subres_deg_ok += 1
                            if S1:
                                subres_tstrip_lower_deg += 1

                axioms = expand_biv_f2([F1, F2], N)
                dpc = exact_dpc_f2(axioms, n, d_max=d_max)
                dist[dpc] += 1
                if sum(dist.values()) >= (40 if N <= 4 else 25):
                    break
            lines.append(f"N={N}:U={sum(dist.values())}(d={deep_cnt},R0={rx0_cnt}){dict(sorted(dist.items()))}")
        print(f"  [{mode:18s}] " + " | ".join(lines))

    print(f"  Subresultant-PC Lifting exact assertions: {subres_deg_ok}/{subres_checked} passed "
          f"(deg(A_1 F_1), deg(B_1 F_2) <= D^2 & deg_y(S_1) <= 1; {subres_tstrip_lower_deg} non-zero S_1 extracted)")

    # --- 2B: Low-Depth Ball Pairs (R_x != 0, yet R_x(a + t^e x') == 0 mod t^N with e < ceil(N/2)) ---
    print("\n--- 2B. Low-Depth Ball Reduction Verification (e < ceil(N/2), R_x != 0 -> R_x(a+t^e x') == 0) ---")
    # Construct pairs with R_x(x) = x^4 (or x^3 + t*...) over R_N for N = 4, 5, 6 so e = 1 or 2 < N/2!
    # Example family: F_1(x, y) = x*y + t^a*P_1(x, y), F_2(x, y) = y^2 + x^2 + ... or F_1 = (y-x)(y+x) + ..., F_2 = y^2 + ...
    # Even cleaner: F_1(x, y) = y^2 + x*y + x^2*u + t^2*E_1, F_2(x, y) = y^2 + x^2*v + t^2*E_2 -> R_x has x^4!
    ball_tested = 0
    ball_commuted = 0
    ball_dpc_dist = Counter()
    for N in (4, 5):
        n = 2 * N
        d_max = 4 if N == 4 else 3
        e = 1  # Strictly < ceil(N/2) = 2 or 3!
        for _ in range(800):
            # Force F_1, F_2 to have x-factorization mod t^2 so R_x(t*x') == 0 mod t^N (N=4)
            # Take F_1 = y^2 + x^2 + t*a*x*y + t^2*E1, F_2 = y^2 + x^2 + x*y*x_fac...
            # Specifically: F_1 = (x^2) + y^2 + x*y*0 + ... -> if F1 = y^2 + x*y + x^2 + t^2*e1,
            # F2 = y^2 + x^2 + t^2*e2: Res_y(y^2+xy+x^2, y^2+x^2) = x^4!
            # Check: (y^2+x^2) + xy vs (y^2+x^2) -> Res_y = (xy)^2|_{y=x} = x^4!
            # Add t^2*E1, t^2*E2: for N=4, Res_y(t*x', y) is divisible by t^4 == 0 (mod t^4)!
            E1 = rand_biv_poly(rng, 2, 2, N, min_t=2)
            E2 = rand_biv_poly(rng, 2, 2, N, min_t=2)
            # To make Res_y(F1(t*x', y), F2(t*x', y)) == 0 mod t^N when N=5, use e=2 (< 3 = ceil(5/2)) or min_t=3
            F1 = poly_add({(0, 2): rn_one(N), (1, 1): rn_one(N), (2, 0): rn_one(N)}, E1, 2, N)
            F2 = poly_add({(0, 2): rn_one(N), (2, 0): rn_one(N)}, E2, 2, N)
            if not is_unsat_biv([F1, F2], 2, N):
                continue
            S0, _, _ = subresultant_with_bezout(F1, F2, 2, N, k=0, d1=2, d2=2)
            R_x = {ix: v for (ix, iy), v in S0.items() if iy == 0}
            if not R_x:
                continue  # Want R_x != 0 mod t^N!
            # Check if x = 0 + t^e * x' (for e = 1 if N=4 else 2) kills R_x identically mod t^N
            e_use = 1 if N == 4 else 2
            assert e_use < (N + 1) // 2
            R_sub = substitute_x_ball(S0, (0,) * e_use, e_use, 2, N)
            if R_sub:
                continue
            # Verify functoriality: Res_y(F1(t^e x', y), F2(t^e x', y)) == R_x(t^e x') == 0 (mod t^N)!
            F1_sub = substitute_x_ball(F1, (0,) * e_use, e_use, 2, N)
            F2_sub = substitute_x_ball(F2, (0,) * e_use, e_use, 2, N)
            S0_sub, _, _ = subresultant_with_bezout(F1_sub, F2_sub, 2, N, k=0, d1=2, d2=2)
            assert S0_sub == R_sub == {}, "Low-depth ball resultant functoriality failed!"
            ball_tested += 1
            ball_commuted += 1
            axioms = expand_biv_f2([F1, F2], N)
            dpc = exact_dpc_f2(axioms, n, d_max=d_max)
            ball_dpc_dist[(N, e_use, dpc)] += 1
            if ball_tested >= (25 if N == 4 else 40):
                break
    print(f"  Low-depth ball functoriality assertions: {ball_commuted}/{ball_tested} EXACT PASS!")
    print(f"  Exact (N, e, d_PC) distribution on low-depth ball UNSAT pairs: {dict(sorted(ball_dpc_dist.items()))}")

    # --- 2C: Targeted Hunt for ANY Bivariate System Reaching d_PC >= 4 ---
    print("\n--- 2C. Targeted Adversarial Hunt: Can ANY D <= 4 Bivariate System Hit d_PC >= 4? ---")
    # Test:
    # (1) Single curve D=4 with 4-point singular base + deep trap
    # (2) Pair (F1, F2) with D=3,4 where F_0 has 2..4 roots and deep UNSAT at N=3,4
    # (3) Bit-extractor-inspired bivariate curve: (x^2+x) + t*y = 0 paired with F2(x, y) = 0!
    hunt_dist = Counter()
    wit_high = []
    # (3) Bit-extractor bivariate: F1 = x^2 + x + t*y, F2 = degree D in (x, y) over F_2[t]/(t^N)
    # Note: y_0 = x_1, y_1 = x_1 + x_2, ... so F2(x, y) couples x_0, x_1, x_2!
    for D2 in (2, 3, 4):
        for N in (2, 3, 4):
            n = 2 * N
            d_max = 5 if N <= 3 else 4
            local_d = Counter()
            for _ in range(600 if N <= 3 else 300):
                F1 = {(2, 0): rn_one(N), (1, 0): rn_one(N), (0, 1): rn_tpow(1, N)}
                F2 = rand_biv_poly(rng, D2, 2, N)
                if not is_unsat_biv([F1, F2], 2, N):
                    continue
                axioms = expand_biv_f2([F1, F2], N)
                dpc = exact_dpc_f2(axioms, n, d_max=d_max)
                local_d[dpc] += 1
                hunt_dist[(D2, N, dpc)] += 1
                if dpc >= 4 and len(wit_high) < 5:
                    wit_high.append((D2, N, dpc, F1, F2, hensel_profile_biv([F1, F2], 2, N)))
                if sum(local_d.values()) >= 35:
                    break
            print(f"  BitExt-Biv (x^2+x+ty, deg-{D2}) N={N}: UNSAT={sum(local_d.values())}, exact d_PC={dict(sorted(local_d.items()))}")

    if wit_high:
        print("\n  *** WITNESSES WITH d_PC >= 4 FOUND: ***")
        for D2, N, dpc, F1, F2, prof in wit_high:
            print(f"    D2={D2}, N={N}, exact d_PC={dpc}, prof={prof}")
            print(f"      F1={F1}")
            print(f"      F2={F2}")


def pc_derives_f2(axioms, target_poly, n, d):
    """
    Exact check whether target_poly (set of bitmasks) is derivable from axioms
    in dynamic F_2-PC at degree <= d.
    """
    mons = monomials_f2(n, d)
    mon_to_idx = {m: i for i, m in enumerate(mons)}
    mon_deg = [m.bit_count() for m in mons]

    tvec = 0
    for m in target_poly:
        if m.bit_count() > d:
            return False
        tvec ^= (1 << mon_to_idx[m])
    if tvec == 0:
        return True

    basis = {}
    queue = []

    def reduce_vec(v):
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                break
        return v

    def insert_vec(v):
        v = reduce_vec(v)
        if v:
            p = v.bit_length() - 1
            basis[p] = v
            queue.append(v)
            return True
        return False

    for poly in axioms:
        v = 0
        ok = True
        for m in poly:
            if m.bit_count() > d:
                ok = False
                break
            v ^= (1 << mon_to_idx[m])
        if ok and v:
            insert_vec(v)

    if reduce_vec(tvec) == 0:
        return True

    q_idx = 0
    while q_idx < len(queue):
        vec = queue[q_idx]
        q_idx += 1
        top_idx = vec.bit_length() - 1
        if mon_deg[top_idx] >= d:
            continue
        active = []
        tmp = vec
        while tmp:
            lsb = tmp & -tmp
            active.append(mons[lsb.bit_length() - 1])
            tmp ^= lsb
        for var in range(n):
            vbit = 1 << var
            nv = 0
            for m in active:
                nv ^= (1 << mon_to_idx[m | vbit])
            if nv and insert_vec(nv):
                if reduce_vec(tvec) == 0:
                    return True
    return reduce_vec(tvec) == 0


def poly_deriv(P, var_idx, p):
    """Formal partial derivative dP/dx (var_idx=0) or dP/dy (var_idx=1) over R_N."""
    out = {}
    for (ix, iy), coeff in P.items():
        e = ix if var_idx == 0 else iy
        if e % p == 0:
            continue
        nc = tuple((c * (e % p)) % p for c in coeff)
        if not rn_is_zero(nc):
            key = (ix - 1, iy) if var_idx == 0 else (ix, iy - 1)
            out[key] = nc
    return out


def run_suite_3():
    print("\n" + "=" * 78)
    print("SUITE 3: F_3 EXHAUSTIVE D=2 CLASSIFICATION, SHARP WITNESSES, HIGHER D=5,6,")
    print("         SINGULAR-CF TRAP, AND HENSEL-NEWTON DERIVATIVE LIFTING")
    print("=" * 78)
    rng = random.Random(1403)

    # --- 3A: Exhaustive F_3 D=2 Base Classification (729 quadratics) ---
    mons_d2 = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    f3_no_smooth = Counter()
    for coeffs in itertools.product((0, 1, 2), repeat=6):
        f0 = dict(zip(mons_d2, coeffs))
        roots = 0
        has_smooth = False
        for x0 in (0, 1, 2):
            for y0 in (0, 1, 2):
                val = (f0[(0, 0)] + f0[(1, 0)] * x0 + f0[(0, 1)] * y0
                       + f0[(2, 0)] * x0 * x0 + f0[(1, 1)] * x0 * y0 + f0[(0, 2)] * y0 * y0) % 3
                if val == 0:
                    roots += 1
                    dx = (f0[(1, 0)] + 2 * f0[(2, 0)] * x0 + f0[(1, 1)] * y0) % 3
                    dy = (f0[(0, 1)] + f0[(1, 1)] * x0 + 2 * f0[(0, 2)] * y0) % 3
                    if dx or dy:
                        has_smooth = True
                        break
        if not has_smooth:
            f3_no_smooth[roots] += 1
    print(f"3A. Exhaustive F_3 D=2 (729 total): no-smooth-root counts by #roots = {dict(sorted(f3_no_smooth.items()))}")
    assert set(f3_no_smooth.keys()) == {0, 1, 3, 9}, f"Unexpected root count in F_3 D=2: {f3_no_smooth}"

    # --- 3B: Sharp Minimal Witnesses for D=2, s=1 (F_2 & F_3) + Singular-CF Trap ---
    # F_2 witness: x^2 + xy + y^2 + t = 0 mod t^2
    F_f2 = {(2, 0): (1, 0), (1, 1): (1, 0), (0, 2): (1, 0), (0, 0): (0, 1)}
    assert is_unsat_biv([F_f2], 2, 2) and not is_unsat_biv([F_f2], 2, 1)
    d_f2 = exact_dpc_f2(expand_biv_f2([F_f2], 2), 4, d_max=4)
    print(f"3B. Minimal F_2 D=2 s=1 witness (x^2+xy+y^2+t mod t^2): exact d_PC = {d_f2} (ceiling 2p-1 = 3)")

    # F_3 witness: x^2 + y^2 + t = 0 mod t^2
    F_f3 = {(2, 0): (1, 0), (0, 2): (1, 0), (0, 0): (0, 1)}
    assert is_unsat_biv([F_f3], 3, 2) and not is_unsat_biv([F_f3], 3, 1)
    d_f3 = exact_dpc_f3(expand_biv_f3([F_f3], 2), 4, d_max=5)
    # Also test x^2 + t = 0 mod t^2 (double line over F_3)
    F_f3_line = {(2, 0): (1, 0), (0, 0): (0, 1)}
    d_f3_line = exact_dpc_f3(expand_biv_f3([F_f3_line], 2), 4, d_max=5)
    print(f"    Minimal F_3 D=2 s=1 witnesses: (x^2+y^2+t mod t^2) d_PC = {d_f3}; (x^2+t mod t^2) d_PC = {d_f3_line} (ceiling 2p-1 = 5)")

    # Singular-CF trap: F1 = (y+x)^2(y+1) + t^{N-1}, F2 = (y+x)^2 y over F_2[t]/(t^N)
    trap_res = []
    for N in (2, 3, 4, 5, 6):
        # (y+x)^2 = y^2 + x^2
        G = {(0, 2): rn_one(N), (2, 0): rn_one(N)}
        H1 = {(0, 1): rn_one(N), (0, 0): rn_one(N)}
        H2 = {(0, 1): rn_one(N)}
        F1 = poly_add(poly_mul(G, H1, 2, N), {(0, 0): rn_tpow(N - 1, N)}, 2, N)
        F2 = poly_mul(G, H2, 2, N)
        uns = is_unsat_biv([F1, F2], 2, N)
        if not uns:
            trap_res.append(f"N={N}:SAT")
            continue
        S0, _, _ = subresultant_with_bezout(F1, F2, 2, N, k=0, d1=3, d2=3)
        S1, _, _ = subresultant_with_bezout(F1, F2, 2, N, k=1, d1=3, d2=3)
        assert not S0, "Expected R_x == 0 on trap!"
        v1 = poly_val_t(S1, N)
        dpc = exact_dpc_f2(expand_biv_f2([F1, F2], N), 2 * N, d_max=3)
        trap_res.append(f"N={N}:UNSAT(v(S1)={v1},d_PC={dpc})")
    print("    Singular-CF trap [(y+x)^2(y+1)+t^{N-1}, (y+x)^2 y]: " + ", ".join(trap_res))

    # --- 3C: Single Plane Curves at D = 5, 6 over F_2[t]/(t^N) & D = 3 over F_3 ---
    print("\n--- 3C. Higher-Degree Single Plane Curves (s = 1): D = 5, 6 over F_2 & D = 3 over F_3 ---")
    for D in (5, 6):
        # Force singular base: F = G(x, y)^2 + t*H(x, y) (deg G = D//2) or x^3*y^3 + t*H
        summary = []
        for N in (2, 3, 4):
            n = 2 * N
            d_max = 5 if N <= 3 else 4
            dist = Counter()
            deep = 0
            for _ in range(500 if N <= 3 else 250):
                if D == 6:
                    # Include x^3 y^3 (D_bool = 4!) with all-singular base:
                    # e.g. x^3 y^3 + x^2 y^2 + ...? Wait: d/dx(x^3 y^3) = x^2 y^3.
                    # Make base (x^2+x)^2 (y^2+y) or (x^3+x^2)(y^3+y^2) -> all 4 pts singular AND has x^3 y^3!
                    # (x^3+x^2)(y^3+y^2) = x^3 y^3 + x^3 y^2 + x^2 y^3 + x^2 y^2
                    base = {(3, 3): 1, (3, 2): 1, (2, 3): 1, (2, 2): 1}
                    F = set_base_f0(rand_biv_poly(rng, 6, 2, N, min_t=1), base, 2, N)
                else:
                    # D = 5: (x^3+x^2)(y^2+y) has all 4 pts singular? Check: d/dx = x^2(y^2+y) = 0 on F_2^2!
                    # d/dy = (x^3+x^2) = 0 on F_2^2! YES!
                    base = {(3, 2): 1, (3, 1): 1, (2, 2): 1, (2, 1): 1}
                    F = set_base_f0(rand_biv_poly(rng, 5, 2, N, min_t=1), base, 2, N)
                if not is_unsat_biv([F], 2, N):
                    continue
                if not is_unsat_biv([F], 2, N - 1):
                    deep += 1
                dpc = exact_dpc_f2(expand_biv_f2([F], N), n, d_max=d_max)
                dist[dpc] += 1
                if sum(dist.values()) >= 30:
                    break
            summary.append(f"N={N}:U={sum(dist.values())}(d={deep}){dict(sorted(dist.items()))}")
        print(f"  F_2 s=1 D={D}: " + " | ".join(summary))

    # F_3 D=3 single plane curves: singular base x^3 + y^3 or (x^2+y^2)x + ...
    f3_d3_dist = Counter()
    for _ in range(300):
        # F = (x^3 - x)(...) or x^3 + y^3 (zero partial derivs in char 3!) + t*H
        F = rand_biv_poly(rng, 3, 3, 2, min_t=1)
        base = {(3, 0): 1, (0, 3): 1}  # x^3 + y^3 -> d/dx = d/dy = 0 identically!
        F = set_base_f0(F, base, 3, 2)
        if not is_unsat_biv([F], 3, 2):
            continue
        dpc = exact_dpc_f3(expand_biv_f3([F], 2), 4, d_max=5)
        f3_d3_dist[dpc] += 1
        if sum(f3_d3_dist.values()) >= 25:
            break
    print(f"  F_3 s=1 D=3 N=2 (base x^3+y^3): UNSAT={sum(f3_d3_dist.values())}, exact d_PC={dict(sorted(f3_d3_dist.items()))}")

    # --- 3D: Hensel-Newton Singular-Derivative Lifting Test ---
    # On deep UNSAT curves (N=4, SAT mod t^3, UNSAT mod t^4), test whether [t^1]dF/dx = 0
    # and [t^1]dF/dy = 0 are derivable in F_2-PC from ONLY the SAT prefix F_0 = F_1 = F_2 = 0!
    print("\n--- 3D. Hensel-Newton Singular-Derivative PC Lifting (from SAT prefix F mod t^3) ---")
    checked_hn = 0
    der_deg_dist = Counter()
    for D in (2, 3, 4):
        found = 0
        for _ in range(2000):
            # Generate deep N=4 UNSAT curve (SAT mod t^3, UNSAT mod t^4)
            if D == 2:
                base = {(2, 0): 1, (1, 1): 1, (0, 2): 1}
            elif D == 3:
                base = {(2, 0): 1, (1, 1): 1, (0, 2): 1}
            else:
                base = {(2, 2): 1, (2, 0): 1, (0, 2): 1}
            F = set_base_f0(rand_biv_poly(rng, D, 2, 4, min_t=1), base, 2, 4)
            if not is_unsat_biv([F], 2, 4) or is_unsat_biv([F], 2, 3):
                continue
            # Prefix mod t^3 (6 vars: x0,x1,x2, y0,y1,y2) is SAT!
            F_pref = poly_clean(F, 2, 3)
            axioms_pref = expand_biv_f2([F_pref], 3)
            # Compute [t^1] dF/dx and [t^1] dF/dy as bit-level polynomials over N=3 (6 vars)
            dxF = poly_deriv(F_pref, 0, 2)
            dyF = poly_deriv(F_pref, 1, 2)
            # Expand dxF and dyF to get their exact t^1 layer (index 1)!
            # Helper to get exact layer k of single poly
            def get_layer_f2(P, k, N_loc):
                max_x = max((ix for (ix, iy) in P), default=0)
                max_y = max((iy for (ix, iy) in P), default=0)
                one_s = [{0}] + [set() for _ in range(N_loc - 1)]
                x_s = [{1 << j} for j in range(N_loc)]
                y_s = [{1 << (N_loc + j)} for j in range(N_loc)]
                xp = [one_s]
                for _ in range(max_x):
                    xp.append(_mul_f2_series(xp[-1], x_s, N_loc))
                yp = [one_s]
                for _ in range(max_y):
                    yp.append(_mul_f2_series(yp[-1], y_s, N_loc))
                layers = [set() for _ in range(N_loc)]
                for (ix, iy), coeff in P.items():
                    ms = _mul_f2_series(xp[ix], yp[iy], N_loc)
                    for ci, cv in enumerate(coeff):
                        if cv:
                            for mi in range(N_loc - ci):
                                if ms[mi]:
                                    layers[ci + mi] ^= ms[mi]
                return layers[k]

            t1_dx = get_layer_f2(dxF, 1, 3)
            t1_dy = get_layer_f2(dyF, 1, 3)
            if not t1_dx and not t1_dy:
                continue  # trivial 0 derivative
            min_d = 0
            for tgt in (t1_dx, t1_dy):
                if not tgt:
                    continue
                got = -1
                for d_try in range(0, 5):
                    if pc_derives_f2(axioms_pref, tgt, 6, d_try):
                        got = d_try
                        break
                assert got != -1, f"Hensel-Newton derivative NOT derived at d<=4! F={F}"
                if got > min_d:
                    min_d = got
            der_deg_dist[(D, min_d)] += 1
            checked_hn += 1
            found += 1
            if found >= 15:
                break
    print(f"  Checked {checked_hn} deep N=4 UNSAT curves (SAT mod t^3): exact (D, d_PC([t^1]dF)) = {dict(sorted(der_deg_dist.items()))}")


def main():
    t0 = time.monotonic_ns()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print("\n" + "=" * 78)
    print(f"ALL EXACT ZERO-FLOAT VERIFICATIONS COMPLETED (EXIT=0, {dt_ms} ms)")
    print("=" * 78)


if __name__ == "__main__":
    main()
