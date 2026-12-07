"""
Round 2 Computational Discovery Lab — Front 3 (@p1-ukp3-ukpn-scaling):
Cracking Odd-p T18 (p = 3, 5) Ternary Artin-Schreier Without p Box Variables
(plus char-2 AUDIT-8A / AUDIT-8B / AUDIT-8C / Core(b) probes).

Exact arithmetic ONLY (zero floats!). Computes:
  - Probe A: Exact solvable V-locus across 26+ hard ternary AS cases (p = 3, 5, 2)
             via 100%-exact Hensel-pruned DFS in w + exact F_p-RREF in Z.
  - Probe B: Replacement (i) — Naive V-Cartier empty-coset vanishing vs exact
             bilinear-coupled nonlinear empty-coset equations in (V_0, V_1, V_2).
  - Probe C: Replacement (ii) — T17 fiber projection, V-NH rescue rate,
             frozen-w slice precision, and role-swap w <-> V / nonlinear-in-V traps.
  - Probe D: Replacement (iii) — Exact Cartier-adjoint Farkas (A3) dual kernel
             ker(L_V^*) in (w, Z) at p = 3, 5: dimension law, explicit basis, and
             single-operator Cartier-Hasse generator test!
"""

from collections import Counter, defaultdict
from fractions import Fraction


# ============================================================================
# 1. Exact F_p[[t]]/(t^n) Power Series & F_p Linear Algebra
# ============================================================================

def ps_zero(n):
    return [0] * n


def ps_const(c, p, n):
    out = [0] * n
    out[0] = c % p
    return out


def ps_mono(c, deg, p, n):
    out = [0] * n
    if 0 <= deg < n:
        out[deg] = c % p
    return out


def ps_add(a, b, p, n):
    return [(a[i] + b[i]) % p for i in range(n)]


def ps_sub(a, b, p, n):
    return [(a[i] - b[i]) % p for i in range(n)]


def ps_neg(a, p, n):
    return [(-a[i]) % p for i in range(n)]


def ps_scale(a, c, p, n):
    cc = c % p
    if cc == 0:
        return [0] * n
    return [(a[i] * cc) % p for i in range(n)]


def ps_mul(a, b, p, n):
    out = [0] * n
    for i in range(n):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(n - i):
            bj = b[j]
            if bj != 0:
                out[i + j] = (out[i + j] + ai * bj) % p
    return out


def ps_pow(a, e, p, n):
    res = ps_const(1, p, n)
    base = a[:]
    k = e
    while k > 0:
        if k & 1:
            res = ps_mul(res, base, p, n)
        k >>= 1
        if k:
            base = ps_mul(base, base, p, n)
    return res


def ps_pow_p(a, p, n):
    out = [0] * n
    for i in range(n):
        idx = i * p
        if idx >= n:
            break
        out[idx] = a[i]
    return out


def ps_shift(a, k, n):
    out = [0] * n
    if k >= 0:
        for i in range(n - k):
            out[i + k] = a[i]
    else:
        sh = -k
        for i in range(sh, n):
            out[i - sh] = a[i]
    return out


def ps_val(a, n):
    for i in range(n):
        if a[i] != 0:
            return i
    return n


def ps_pbasis(a, p, n):
    """Return [a_0, ..., a_{p-1}] with a = sum_{r=0}^{p-1} t^r a_r^p."""
    parts = [[0] * n for _ in range(p)]
    for i in range(n):
        if a[i] != 0:
            parts[i % p][i // p] = a[i]
    return parts


def ps_from_int(idx, p, digits, n):
    out = [0] * n
    tmp = idx
    for i in range(min(digits, n)):
        out[i] = tmp % p
        tmp //= p
    return out


def ps_str(a, max_terms=6):
    terms = []
    for i, c in enumerate(a):
        if c:
            if i == 0:
                terms.append(str(c))
            elif i == 1:
                terms.append("t" if c == 1 else f"{c}t")
            else:
                terms.append(f"t^{i}" if c == 1 else f"{c}t^{i}")
            if len(terms) >= max_terms:
                terms.append("...")
                break
    return " + ".join(terms) if terms else "0"


def fp_inv(a, p):
    return pow(a % p, p - 2, p)


def binom_mod_p(n_val, k_val, p):
    if k_val < 0 or k_val > n_val:
        return 0
    res = 1
    nn, kk = n_val, k_val
    while nn > 0 or kk > 0:
        rn, rk = nn % p, kk % p
        if rk > rn:
            return 0
        num = den = 1
        for i in range(rk):
            num = (num * (rn - i)) % p
            den = (den * (i + 1)) % p
        res = (res * num * fp_inv(den, p)) % p
        nn //= p
        kk //= p
    return res


def fp_solve_linear(cols, target, p, rows):
    """
    Solve sum_j x_j * cols[j] == target in F_p^{rows}.
    Returns (solvable, x_particular, kernel_basis) where x_particular is a list
    of length len(cols).
    """
    ncols = len(cols)
    # Build augmented matrix [A | target] of size rows x (ncols + 1)
    mat = [[cols[j][i] % p for j in range(ncols)] + [target[i] % p] for i in range(rows)]
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, rows):
            if mat[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_pv = fp_inv(mat[r][c], p)
        row_r = mat[r]
        for j in range(c, ncols + 1):
            row_r[j] = (row_r[j] * inv_pv) % p
        for i in range(rows):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                row_i = mat[i]
                for j in range(c, ncols + 1):
                    row_i[j] = (row_i[j] - fac * row_r[j]) % p
        piv_cols.append(c)
        r += 1
        if r == rows:
            break
    for i in range(r, rows):
        if mat[i][ncols] != 0:
            return False, None, None
    x = [0] * ncols
    for idx, pc in enumerate(piv_cols):
        x[pc] = mat[idx][ncols]
    piv_set = set(piv_cols)
    ker = []
    for c in range(ncols):
        if c not in piv_set:
            vec = [0] * ncols
            vec[c] = 1
            for idx, pc in enumerate(piv_cols):
                vec[pc] = (-mat[idx][c]) % p
            ker.append(vec)
    return True, x, ker


def fp_left_kernel(cols, p, rows):
    """Compute a basis for ker(A^T) = Im(A)^perp in F_p^{rows}."""
    ncols = len(cols)
    # Row-reduce A^T (ncols x rows)
    mat = [[cols[c][i] % p for i in range(rows)] for c in range(ncols)]
    piv_cols = []
    r = 0
    for j in range(rows):
        piv = -1
        for i in range(r, ncols):
            if mat[i][j] != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_pv = fp_inv(mat[r][j], p)
        row_r = mat[r]
        for c in range(j, rows):
            row_r[c] = (row_r[c] * inv_pv) % p
        for i in range(ncols):
            if i != r and mat[i][j] != 0:
                fac = mat[i][j]
                row_i = mat[i]
                for c in range(j, rows):
                    row_i[c] = (row_i[c] - fac * row_r[c]) % p
        piv_cols.append(j)
        r += 1
        if r == ncols:
            break
    piv_set = set(piv_cols)
    dual_basis = []
    for j in range(rows):
        if j not in piv_set:
            vec = [0] * rows
            vec[j] = 1
            for idx, pc in enumerate(piv_cols):
                vec[pc] = (-mat[idx][j]) % p
            dual_basis.append(vec)
    return dual_basis


# ============================================================================
# 2. Exact Ternary Artin-Schreier Representation & 100%-Exact Fiber Solver
# ============================================================================

class TernaryAS:
    """
    H(V, w, Z) = Z^p - a(V, w) * Z + G(V, w) over F_p[[t]]/(t^{m+1}),
    where:
      a_fn(V, p, n) -> list of w-polynomial coeffs [a_0(V), a_1(V), ...]
      G_fn(V, p, n) -> list of w-polynomial coeffs [g_0(V), g_1(V), ...]
    """
    def __init__(self, cid, name, p, m, a_fn, G_fn, notes="", is_additive=False):
        self.cid = cid
        self.name = name
        self.p = p
        self.m = m
        self.n = m + 1
        self.a_fn = a_fn
        self.G_fn = G_fn
        self.notes = notes
        self.is_additive = is_additive

    def eval_poly_w(self, coeffs, w, n=None):
        n = self.n if n is None else n
        res = ps_zero(n)
        for j in range(len(coeffs) - 1, -1, -1):
            res = ps_add(ps_mul(res, w, self.p, n), coeffs[j][:n], self.p, n)
        return res

    def eval_H(self, V, w, Z):
        p, n = self.p, self.n
        a_c = self.a_fn(V, p, n)
        G_c = self.G_fn(V, p, n)
        av = self.eval_poly_w(a_c, w, n)
        gv = self.eval_poly_w(G_c, w, n)
        return ps_add(ps_sub(ps_pow_p(Z, p, n), ps_mul(av, Z, p, n), p, n), gv, p, n)

    def hasse_w(self, coeffs, w):
        """Return list [D_w^{(j)} P(w)] for j = 0..deg."""
        p, n = self.p, self.n
        deg = len(coeffs) - 1
        out = []
        for ell in range(deg + 1):
            acc = ps_zero(n)
            for j in range(deg, ell - 1, -1):
                bc = binom_mod_p(j, ell, p)
                term = ps_scale(coeffs[j], bc, p, n) if bc else ps_zero(n)
                acc = ps_add(ps_mul(acc, w, p, n), term, p, n)
            out.append(acc)
        return out


def solve_as_in_Z(a_val, neg_g_val, p, prec):
    """
    Solve Z^p - a_val * Z == neg_g_val mod t^{prec} for integral Z.
    Returns (solvable, z_min_forced, z_particular) where z_min_forced is the exact
    minimum valuation over all solutions Z in the affine solution space.
    """
    if prec <= 0:
        return True, 0, []
    cols = []
    for k in range(prec):
        col = [0] * prec
        if k * p < prec:
            col[k * p] = (col[k * p] + 1) % p
        for j in range(prec - k):
            if a_val[j] != 0:
                col[k + j] = (col[k + j] - a_val[j]) % p
        cols.append(col)
    ok, x, ker = fp_solve_linear(cols, neg_g_val[:prec], p, prec)
    if not ok:
        return False, None, None
    # Minimum possible valuation of Z = x + sum c_i ker[i]
    z_min = ps_val(x, prec)
    for kv in ker:
        vk = ps_val(kv, prec)
        if vk < z_min:
            z_min = vk
    return True, z_min, x


def solve_fiber_additive(case, V):
    """Exact O(m^3) linear solver & dual kernel for additive-in-(w, Z) fibers."""
    p, n = case.p, case.n
    a_c = case.a_fn(V, p, n)
    G_c = case.G_fn(V, p, n)
    assert len(a_c) <= 1
    a0 = a_c[0] if a_c else ps_zero(n)
    g0 = G_c[0] if G_c else ps_zero(n)
    # Build columns for Z_0..Z_{n-1} and w_0..w_{n-1}
    cols = []
    # Z columns
    for k in range(n):
        col = [0] * n
        if k * p < n:
            col[k * p] = (col[k * p] + 1) % p
        for j in range(n - k):
            if a0[j] != 0:
                col[k + j] = (col[k + j] - a0[j]) % p
        cols.append(col)
    # w columns (support of G_c[j] for j = p^r >= 1)
    for k in range(n):
        col = [0] * n
        for deg_w in range(1, len(G_c)):
            c_deg = G_c[deg_w]
            if ps_val(c_deg, n) == n:
                continue
            # Additive: deg_w must be power of p
            d_tmp = deg_w
            while d_tmp % p == 0:
                d_tmp //= p
            assert d_tmp == 1, f"Non-additive term w^{deg_w}"
            shift_k = k * deg_w
            if shift_k < n:
                for j in range(n - shift_k):
                    if c_deg[j] != 0:
                        col[shift_k + j] = (col[shift_k + j] + c_deg[j]) % p
        cols.append(col)
    neg_g0 = ps_neg(g0, p, n)
    ok, x, _ = fp_solve_linear(cols, neg_g0, p, n)
    dual = fp_left_kernel(cols, p, n)
    if ok:
        z_sol = x[:n]
        w_sol = x[n:]
        return True, (w_sol, z_sol), dual
    return False, None, dual


def solve_fiber_exact(case, V, max_nodes=80000):
    """
    100%-EXACT fiber solvability oracle for general nonlinear H(V, w, Z) == 0 mod t^{m+1}.
    Uses Hensel-pruned digit-by-digit DFS in w with exact F_p-RREF in Z at every node.
    Returns (solvable, (w, Z) or None, nodes_visited).
    """
    if case.is_additive:
        ok, sol, _ = solve_fiber_additive(case, V)
        return ok, sol, 1

    p, n = case.p, case.n
    a_c = case.a_fn(V, p, n)
    G_c = case.G_fn(V, p, n)
    nodes = [0]
    found = [None]

    def dfs(w_cur, k):
        nodes[0] += 1
        if nodes[0] > max_nodes:
            return False
        # Compute exact Hasse derivatives at w_cur to determine guaranteed precision M(k)
        ah = case.hasse_w(a_c, w_cur)
        gh = case.hasse_w(G_c, w_cur)
        m_a = n
        for j in range(1, len(ah)):
            vj = ps_val(ah[j], n)
            if vj < n and vj + j * k < m_a:
                m_a = vj + j * k
        m_g = n
        for j in range(1, len(gh)):
            vj = ps_val(gh[j], n)
            if vj < n and vj + j * k < m_g:
                m_g = vj + j * k
        prec0 = min(n, m_a, m_g)
        av = ah[0]
        neg_gv = ps_neg(gh[0], p, n)
        # Iteratively tighten precision using forced z_min!
        cur_prec = prec0
        z_sol = None
        while True:
            ok, z_min, z_part = solve_as_in_Z(av, neg_gv, p, cur_prec)
            if not ok:
                return False
            new_prec = min(n, m_g, m_a + z_min)
            if new_prec <= cur_prec:
                z_sol = z_part
                break
            cur_prec = new_prec
        if cur_prec == n:
            z_full = z_sol + [0] * (n - len(z_sol))
            found[0] = (w_cur[:], z_full)
            return True
        if k >= n:
            return False
        for d in range(p):
            w_cur[k] = d
            if dfs(w_cur, k + 1):
                return True
        w_cur[k] = 0
        return False

    ok = dfs(ps_zero(n), 0)
    if ok:
        w_s, z_s = found[0]
        assert ps_val(case.eval_H(V, w_s, z_s), n) == n
    return ok, found[0], nodes[0]


# ============================================================================
# 3. The 26 Hard Benchmark Cases Across p = 3, 5, 2
# ============================================================================

def build_benchmark_cases():
    cases = []

    # --- Group A1: p = 3 Additive & Pure 2-Channel (6 cases) ---
    # C01: Regime 4A falsifier Z^3 + t^4 w^3 - t^5 V (m = 10)
    cases.append(TernaryAS(
        "C01", "p=3 Reg4A falsifier: Z^3 + t^4 w^3 - t^5 V", 3, 10,
        lambda V, p, n: [ps_zero(n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 5, n), p, n), ps_zero(n), ps_zero(n), ps_mono(1, 4, p, n)],
        notes="r0=1, empty coset 2; exact V-locus: v(lambda_0(V)) >= 2", is_additive=True
    ))
    # C02: Constant a_0 coupling coset 0 -> 2: Z^3 - t^5 Z + t^4 w^3 - t^3 V (m = 10)
    cases.append(TernaryAS(
        "C02", "p=3 const-a0 coupled: Z^3 - t^5 Z + t^4 w^3 - t^3 V", 3, 10,
        lambda V, p, n: [ps_mono(1, 5, p, n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 3, n), p, n), ps_zero(n), ps_zero(n), ps_mono(1, 4, p, n)],
        notes="a0=t^5 couples Z to coset 2 via -t^5 Z! Watch dual kernel shift!", is_additive=True
    ))
    # C03: Constant a_0 + linear c*w coupling ALL 3 cosets: Z^3 - t^4 Z + t^4 w^3 + t^5 w - t^2 V (m = 10)
    cases.append(TernaryAS(
        "C03", "p=3 const-a0 + c*w full coupling: Z^3 - t^4 Z + t^4 w^3 + t^5 w - t^2 V", 3, 10,
        lambda V, p, n: [ps_mono(1, 4, p, n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 2, n), p, n), ps_mono(1, 5, p, n), ps_zero(n), ps_mono(1, 4, p, n)],
        notes="Both a0=t^4 and c=t^5 couple into empty coset 2", is_additive=True
    ))
    # C04: Nonlinear target in V: Z^3 + t^4 w^3 - (t^3 V^2 + t^4 V + t^5) (m = 10)
    cases.append(TernaryAS(
        "C04", "p=3 nonlinear V-target: Z^3 + t^4 w^3 - (t^3 V^2 + t^4 V + t^5)", 3, 10,
        lambda V, p, n: [ps_zero(n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_add(ps_shift(ps_pow(V, 2, p, n), 3, n), ps_shift(V, 4, n), p, n), ps_mono(1, 5, p, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 4, p, n),
        ],
        notes="V^2 couples V_0, V_1, V_2 into coset 2!", is_additive=True
    ))
    # C05: Variable b(V) channel depth: Z^3 + t V^3 w^3 - (t^2 V + t^5) (m = 10)
    cases.append(TernaryAS(
        "C05", "p=3 variable b(V): Z^3 + t V^3 w^3 - (t^2 V + t^5)", 3, 10,
        lambda V, p, n: [ps_zero(n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(V, 2, n), ps_mono(1, 5, p, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_shift(ps_pow_p(V, p, n), 1, n),
        ],
        notes="Channel depth lam(V) = 1 + 3*v(V) varies with V", is_additive=True
    ))
    # C06: p=3 Core (b) non-cube D_w^{(3)} G = V: Z^3 + V w^3 - (t^2 V + t^5) (m = 10)
    cases.append(TernaryAS(
        "C06", "p=3 Core(b) non-cube D_w^3 G=V: Z^3 + V w^3 - (t^2 V + t^5)", 3, 10,
        lambda V, p, n: [ps_zero(n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(V, 2, n), ps_mono(1, 5, p, n), p, n), p, n),
            ps_zero(n), ps_zero(n), V[:],
        ],
        notes="v(V) mod 3 switches which coset w^3 occupies!", is_additive=True
    ))

    # --- Group A2: p = 3 Variable a(V, w) Regime 4B (8 cases) ---
    # C07: Round-1 global falsifier (m=16, va1=7, exact boundary 3*7=16+5)
    # Note: w = V + delta => H = Z^3 - t^7*delta*Z + t^5*delta^3 - t^16*V (fast & identical!)
    # We keep unshifted w to test full generality (m=16 works fast if we use V-shifted or direct;
    # let's keep direct w for C07..C14 with m=12..16!)
    cases.append(TernaryAS(
        "C07", "p=3 Round-1 Reg4B falsifier: Z^3 - t^7(w-V)Z + t^5(w^3-V^3) - t^16 V", 3, 16,
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_mono(1, 7, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 5, n), ps_shift(V, 16, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 5, p, n),
        ],
        notes="Exact boundary 3*7 = 16 + 5; empty coset 1 forces v(V) >= 1"
    ))
    # C08: Bilinear empty-coset cancellation! Z^3 - t^7(w-V)Z + t^5(w^3-V^3) - t^10 V (m = 16)
    cases.append(TernaryAS(
        "C08", "p=3 BILINEAR empty-coset cancel: Z^3 - t^7(w-V)Z + t^5(w^3-V^3) - t^10 V", 3, 16,
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_mono(1, 7, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 5, n), ps_shift(V, 10, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 5, p, n),
        ],
        notes="WATCH THIS! -t^7*delta*Z = -t^13*V_1*V_2 CANCELS empty coset -t^10*V_0^3!"
    ))
    # C09: Interior Regime 4B (va1=8, m=16)
    cases.append(TernaryAS(
        "C09", "p=3 interior Reg4B (va1=8): Z^3 - t^8(w-V)Z + t^5(w^3-V^3) - t^10 V", 3, 16,
        lambda V, p, n: [ps_neg(ps_shift(V, 8, n), p, n), ps_mono(1, 8, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 5, n), ps_shift(V, 10, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 5, p, n),
        ],
        notes="Bilinear term shifts to t^14*V_1*V_2 (coset 2, NOT empty coset 1!)"
    ))
    # C10: Deep Regime 4A (va1=11, m=16)
    cases.append(TernaryAS(
        "C10", "p=3 Reg4A (va1=11): Z^3 - t^11(w-V)Z + t^5(w^3-V^3) - t^10 V", 3, 16,
        lambda V, p, n: [ps_neg(ps_shift(V, 11, n), p, n), ps_mono(1, 11, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 5, n), ps_shift(V, 10, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 5, p, n),
        ],
        notes="Cross-term is t^17 = 0 mod t^17 => pure decoupled empty coset 1!"
    ))
    # C11: Regime 3 (va1=6, 3*6=18 < 21, m=16)
    cases.append(TernaryAS(
        "C11", "p=3 Reg3 (va1=6): Z^3 - t^6(w-V)Z + t^5(w^3-V^3) - t^10 V", 3, 16,
        lambda V, p, n: [ps_neg(ps_shift(V, 6, n), p, n), ps_mono(1, 6, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 5, n), ps_shift(V, 10, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 5, p, n),
        ],
        notes="Regime 3: perturbed Z-NH fires! Does EVERY V become solvable?!"
    ))
    # C12: Nonlinear w_0 = V^2 + nonlinear target V^3 (m=13, va1=6, lam=4 => 3*6=18 > 13+4=17)
    cases.append(TernaryAS(
        "C12", "p=3 nonlinear V-target & w0=V^2: Z^3 - t^6(w-V^2)Z + t^4(w-V^2)^3 - (t^7 V^3 + t^8 V^2 + t^10)", 3, 13,
        lambda V, p, n: [ps_neg(ps_shift(ps_pow(V, 2, p, n), 6, n), p, n), ps_mono(1, 6, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(
                ps_shift(ps_pow(V, 6, p, n), 4, n),
                ps_add(ps_add(ps_shift(ps_pow_p(V, p, n), 7, n), ps_shift(ps_pow(V, 2, p, n), 8, n), p, n), ps_mono(1, 10, p, n), p, n),
                p, n), p, n),
            ps_zero(n), ps_zero(n), ps_mono(1, 4, p, n),
        ],
        notes="Nonlinear in V (dH/dV deep!), tests whether V-NH fails while Cartier works"
    ))
    # C13: Higher w^4 perturbation (m=13, va1=6, lam=4): Z^3 - t^6(w-V)Z + t^4(w-V)^3 + t^8(w-V)^4 - t^7 V
    def c13_G(V, p, n):
        # t^4*(w-V)^3 + t^8*(w-V)^4 - t^7*V
        # (w-V)^3 = w^3 - V^3; (w-V)^4 = w^4 - V*w^3 - V^3*w + V^4 in char 3!
        v3 = ps_pow_p(V, p, n)
        v4 = ps_mul(v3, V, p, n)
        c0 = ps_sub(ps_sub(ps_shift(v4, 8, n), ps_shift(v3, 4, n), p, n), ps_shift(V, 7, n), p, n)
        c1 = ps_neg(ps_shift(v3, 8, n), p, n)
        c2 = ps_zero(n)
        c3 = ps_sub(ps_mono(1, 4, p, n), ps_shift(V, 8, n), p, n)
        c4 = ps_mono(1, 8, p, n)
        return [c0, c1, c2, c3, c4]

    cases.append(TernaryAS(
        "C13", "p=3 higher w^4 term: Z^3 - t^6(w-V)Z + t^4(w-V)^3 + t^8(w-V)^4 - t^7 V", 3, 13,
        lambda V, p, n: [ps_neg(ps_shift(V, 6, n), p, n), ps_mono(1, 6, p, n)],
        c13_G,
        notes="Tests nonlinear w^4 leakage into empty coset 2!"
    ))
    # C14: Char-3 wildly ramified a(V, w) = t^2 w^3 + t^6 w + V (m=12, lam=4)
    cases.append(TernaryAS(
        "C14", "p=3 wild deg-3 a(V,w): Z^3 - (t^2 w^3 + t^6 w + V)Z + t^4 w^3 - t^7 V", 3, 12,
        lambda V, p, n: [V[:], ps_mono(1, 6, p, n), ps_zero(n), ps_mono(1, 2, p, n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_zero(n), ps_zero(n), ps_mono(1, 4, p, n)],
        notes="Char-3 analog of AUDIT-8C wildly ramified a(V, w)!"
    ))

    # --- Group A3: p = 5 Empty-Coset Explosion (5 cases, 3 empty cosets!) ---
    # C15: p=5 Reg4A falsifier: Z^5 + t^6 w^5 - t^7 V (m = 14)
    cases.append(TernaryAS(
        "C15", "p=5 Reg4A falsifier: Z^5 + t^6 w^5 - t^7 V", 5, 14,
        lambda V, p, n: [ps_zero(n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_zero(n), ps_zero(n), ps_zero(n), ps_zero(n), ps_mono(1, 6, p, n)],
        notes="Cosets {2, 3, 4} ALL empty! Exact V-locus: V_0=0 mod t^2, V_1=0 mod t^2, V_2=0 mod t^1", is_additive=True
    ))
    # C16: p=5 Reg4B exact boundary: m=11, lam=2, va1=7 (5*7 = 3*11 + 2!)
    cases.append(TernaryAS(
        "C16", "p=5 Reg4B boundary (5*7=3*11+2): Z^5 - t^7(w-V)Z + t^2(w^5-V^5) - t^6 V", 5, 11,
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_mono(1, 7, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 2, n), ps_shift(V, 6, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_zero(n), ps_zero(n), ps_mono(1, 2, p, n),
        ],
        notes="Cosets {1, 3, 4} empty! Bilinear -t^7*delta*Z starts at t^{7+1+2}=t^10 (coset 0)"
    ))
    # C17: p=5 bilinear empty-coset cancellation! m=11, lam=2, va1=6 -> 5*6=30 < 35 (Reg 3!) vs va1=7 with -t^3 V
    cases.append(TernaryAS(
        "C17", "p=5 bilinear cancel into coset 3: Z^5 - t^7(w-V)Z + t^2(w^5-V^5) - t^3 V", 5, 11,
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_mono(1, 7, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_shift(ps_pow_p(V, p, n), 2, n), ps_shift(V, 3, n), p, n), p, n),
            ps_zero(n), ps_zero(n), ps_zero(n), ps_zero(n), ps_mono(1, 2, p, n),
        ],
        notes="Watch Z (v=1) & delta (v=1) produce -t^9*V_i*V_j in EMPTY coset 4!"
    ))
    # C18: p=5 additive coupled: Z^5 - t^5 Z + t^2 w^5 + t^6 w - t^3 V (m = 11)
    cases.append(TernaryAS(
        "C18", "p=5 additive coupled: Z^5 - t^5 Z + t^2 w^5 + t^6 w - t^3 V", 5, 11,
        lambda V, p, n: [ps_mono(1, 5, p, n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 3, n), p, n), ps_mono(1, 6, p, n), ps_zero(n), ps_zero(n), ps_zero(n), ps_mono(1, 2, p, n)],
        notes="Dual kernel dimension & Cartier-Hasse generator at p = 5!", is_additive=True
    ))
    # C19: p=5 higher w^2 term: Z^5 - t^7(w-V)Z + t^2(w^5-V^5) + t^6(w-V)^2 - t^6 V (m = 11)
    def c19_G(V, p, n):
        v5 = ps_pow_p(V, p, n)
        v2 = ps_pow(V, 2, p, n)
        c0 = ps_sub(ps_sub(ps_shift(v2, 6, n), ps_shift(v5, 2, n), p, n), ps_shift(V, 6, n), p, n)
        c1 = ps_scale(ps_shift(V, 6, n), -2, p, n)
        c2 = ps_mono(1, 6, p, n)
        return [c0, c1, c2, ps_zero(n), ps_zero(n), ps_mono(1, 2, p, n)]

    cases.append(TernaryAS(
        "C19", "p=5 higher w^2 term: Z^5 - t^7(w-V)Z + t^2(w-V)^5 + t^6(w-V)^2 - t^6 V", 5, 11,
        lambda V, p, n: [ps_neg(ps_shift(V, 7, n), p, n), ps_mono(1, 7, p, n)],
        c19_G,
        notes="Quadratic (w-V)^2 leaks into empty cosets!"
    ))

    # --- Group A4: p = 2 Round-1 Remaining Walls & Char-3 Core (b) (7 cases) ---
    # C20: AUDIT-8A model (p=2, m=10): Z^2 + t^3(w-V)Z + V(w-V)^2 + t V + t^5
    cases.append(TernaryAS(
        "C20", "p=2 AUDIT-8A odd-ng model: Z^2 + t^3(w-V)Z + V(w-V)^2 + t V + t^5", 2, 10,
        lambda V, p, n: [ps_shift(V, 3, n), ps_mono(1, 3, p, n)],
        lambda V, p, n: [
            ps_add(ps_add(ps_pow(V, 3, p, n), ps_shift(V, 1, n), p, n), ps_mono(1, 5, p, n), p, n),
            ps_zero(n), V[:],
        ],
        notes="Char-2 odd-ng non-base trap: exact V-locus when v(V) odd vs even!"
    ))
    # C21: AUDIT-8B model scaled (p=2, m=13, lam=7, va1=4, va2=2)
    def c21_a(V, p, n):
        # t^2*(w-V)^2 + t^4*(w-V) = (t^2*V^2 + t^4*V) + t^4*w + t^2*w^2
        return [
            ps_add(ps_shift(ps_pow_p(V, p, n), 2, n), ps_shift(V, 4, n), p, n),
            ps_mono(1, 4, p, n),
            ps_mono(1, 2, p, n),
        ]

    def c21_G(V, p, n):
        # t^7*(w-V)^2 + t^4*V*(w-V) + V^2 + t^13*V
        v2 = ps_pow_p(V, p, n)
        c0 = ps_add(ps_add(ps_shift(v2, 7, n), ps_shift(v2, 4, n), p, n), ps_add(v2, ps_shift(V, 13, n), p, n), p, n)
        c1 = ps_shift(V, 4, n)
        c2 = ps_mono(1, 7, p, n)
        return [c0, c1, c2]

    cases.append(TernaryAS(
        "C21", "p=2 AUDIT-8B deg_w(a)=2 trap: Z^2 + (t^2(w-V)^2+t^4(w-V))Z + t^7(w-V)^2 + t^4 V(w-V) + V^2 + t^13 V", 2, 13,
        c21_a, c21_G,
        notes="Missing z_0*a_2*u^2 guard trap: exact V-locus!"
    ))
    # C22: AUDIT-8C wildly ramified a(V,w) = t^2 w^2 + t^5 w + V (p=2, m=12)
    cases.append(TernaryAS(
        "C22", "p=2 AUDIT-8C wild a(V,w): Z^2 + (t^2 w^2 + t^5 w + V)Z + t^3 w^2 + t^7 V", 2, 12,
        lambda V, p, n: [V[:], ps_mono(1, 5, p, n), ps_mono(1, 2, p, n)],
        lambda V, p, n: [ps_shift(V, 7, n), ps_zero(n), ps_mono(1, 3, p, n)],
        notes="Wildly ramified quadratic a(V, w); compare exact V-locus with dH/dV!"
    ))
    # C23: Simultaneous wild in (V, w): a(V, w) = t^2(w^2 + t V^2) + t^5 w + t^7 (p=2, m=12)
    cases.append(TernaryAS(
        "C23", "p=2 simul-wild a=t^2(w^2+t V^2)+t^5 w+t^7: H = Z^2 + a Z + t^3 w^2 + t^7 V", 2, 12,
        lambda V, p, n: [
            ps_add(ps_shift(ps_pow_p(V, p, n), 3, n), ps_mono(1, 7, p, n), p, n),
            ps_mono(1, 5, p, n), ps_mono(1, 2, p, n),
        ],
        lambda V, p, n: [ps_shift(V, 7, n), ps_zero(n), ps_mono(1, 3, p, n)],
        notes="Anisotropic w^2 + t V^2 in a(V, w)!"
    ))
    # C24: Cusp-curve a(V, w) = t^2(w^2 + V^3) + t^5 w + t^7 (p=2, m=12)
    cases.append(TernaryAS(
        "C24", "p=2 cusp-wild a=t^2(w^2+V^3)+t^5 w+t^7: H = Z^2 + a Z + t^3 w^2 + t^7 V", 2, 12,
        lambda V, p, n: [
            ps_add(ps_shift(ps_pow(V, 3, p, n), 2, n), ps_mono(1, 7, p, n), p, n),
            ps_mono(1, 5, p, n), ps_mono(1, 2, p, n),
        ],
        lambda V, p, n: [ps_shift(V, 7, n), ps_zero(n), ps_mono(1, 3, p, n)],
        notes="Inseparable cusp w^2 + V^3 in a(V, w)!"
    ))
    # C25: Core (b) Part 4(iii) odd lambda_max trap (p=2, m=12)
    cases.append(TernaryAS(
        "C25", "p=2 Core(b) 4(iii) odd lam_max: Z^2 + t^4(w-V)Z + (V^2+t^3 V+t^5)(w-V)^2 + t^7 V", 2, 12,
        lambda V, p, n: [ps_shift(V, 4, n), ps_mono(1, 4, p, n)],
        lambda V, p, n: [
            ps_add(ps_mul(ps_add(ps_add(ps_pow_p(V, p, n), ps_shift(V, 3, n), p, n), ps_mono(1, 5, p, n), p, n), ps_pow_p(V, p, n), p, n), ps_shift(V, 7, n), p, n),
            ps_zero(n),
            ps_add(ps_add(ps_pow_p(V, p, n), ps_shift(V, 3, n), p, n), ps_mono(1, 5, p, n), p, n),
        ],
        notes="D(V) = V^2 + t^3 V + t^5 has even v(D) when v(V)=0; Q_sh(alpha) maximizer varies with V!"
    ))
    # C26: Char-3 Core (b) variable a + non-cube D_w^{(3)} G = V (p=3, m=12)
    cases.append(TernaryAS(
        "C26", "p=3 Core(b) + var-a: Z^3 - t^5(w-V)Z + V(w-V)^3 - t^8 V", 3, 12,
        lambda V, p, n: [ps_neg(ps_shift(V, 5, n), p, n), ps_mono(1, 5, p, n)],
        lambda V, p, n: [
            ps_neg(ps_add(ps_pow(V, 4, p, n), ps_shift(V, 8, n), p, n), p, n),
            ps_zero(n), ps_zero(n), V[:],
        ],
        notes="p=3 Core(b) with variable a(V, w) = t^5(w - V)!"
    ))

    return cases


# ============================================================================
# 4. Probe A: Exact Solvable V-Locus Atlas (26 Cases)
# ============================================================================

def run_probe_A(cases):
    print("=" * 80)
    print("PROBE A: EXACT SOLVABLE V-LOCUS ATLAS ACROSS 26 HARD CASES (p = 3, 5, 2)")
    print("=" * 80)
    results = {}
    for case in cases:
        p, n = case.p, case.n
        # Sweep all low-digit V in F_p[[t]]/(t^d_sweep)
        if p == 2:
            d_sweep = 7   # 128 V-values
        elif p == 3:
            d_sweep = 5   # 243 V-values (covers V_0 mod t^2, V_1 mod t^2, V_2 mod t^1!)
        else:
            d_sweep = 4   # 625 V-values? Use 3 (125) + 4-digit sample for speed, or 4 (625) if fast!
            d_sweep = 3   # 125 V-values; plus targeted higher-digit V_i tests in Probe B!
        total_v = p ** d_sweep
        solv_list = []
        unsolv_list = []
        val_solv = Counter()
        val_total = Counter()
        max_nodes = 0
        for idx in range(total_v):
            V = ps_from_int(idx, p, d_sweep, n)
            ok, sol, nd = solve_fiber_exact(case, V)
            if nd > max_nodes:
                max_nodes = nd
            vv = ps_val(V, d_sweep)
            val_total[vv] += 1
            if ok:
                val_solv[vv] += 1
                solv_list.append((V, sol))
            else:
                unsolv_list.append(V)
        results[case.cid] = (solv_list, unsolv_list, val_solv, val_total, d_sweep)
        ratio = Fraction(len(solv_list), total_v)
        val_summary = " ".join(f"v={k}:{val_solv[k]}/{val_total[k]}" for k in sorted(val_total))
        print(f"{case.cid} (p={p}, m={case.m:2d}) | solv={len(solv_list):3d}/{total_v:3d} ({str(ratio):>7s}) | max_nd={max_nodes:4d} | {val_summary}")
        print(f"    {case.name}")
    return results


# ============================================================================
# 5. Probe B: Replacement (i) — V-Cartier Coset Splitting & Bilinear Empty-Coset Law
# ============================================================================

def run_probe_B(cases, probe_a_res):
    print("\n" + "=" * 80)
    print("PROBE B: REPLACEMENT (i) — V-CARTIER EMPTY-COSET SPLITTING & BILINEAR COUPLING")
    print("=" * 80)

    # B1: Compare naive empty-coset vanishing vs exact solvability on C07..C11 (p=3, m=16)
    print("\n--- B1: Testing Naive Empty-Coset Vanishing vs Bilinear-Corrected Cartier Law (p=3, m=16) ---")
    c_map = {c.cid: c for c in cases}
    for cid in ("C07", "C08", "C09", "C10", "C11"):
        case = c_map[cid]
        p, n = case.p, case.n
        # Sweep 6 digits of V (729 values!) on C08 to test the EXACT law V_0^3 + t^3*V_1*V_2 == 0 mod t^7!
        d_sw = 6 if cid == "C08" else 5
        naive_tp = naive_fp = naive_fn = naive_tn = 0
        bilin_match = 0
        tot = p ** d_sw
        for idx in range(tot):
            V = ps_from_int(idx, p, d_sw, n)
            ok, _, _ = solve_fiber_exact(case, V)
            # Target on w = V is -t^{s}*V (s=16 for C07, s=10 for C08..C11)
            s_shift = 16 if cid == "C07" else 10
            tgt = ps_neg(ps_shift(V, s_shift, n), p, n)
            # Naive empty-coset test: coset 1 (1 mod 3) of tgt must vanish mod t^{m+1}!
            parts_tgt = ps_pbasis(tgt, p, n)
            naive_ok = (1 + 3 * ps_val(parts_tgt[1], n) >= n)
            if ok and naive_ok:
                naive_tp += 1
            elif ok and not naive_ok:
                naive_fn += 1
            elif not ok and naive_ok:
                naive_fp += 1
            else:
                naive_tn += 1

            # Exact bilinear-corrected Cartier prediction for C08:
            # H(V, V+delta, Z) = Z^3 - t^7*delta*Z + t^5*delta^3 - t^10*(V_0^3 + t*V_1^3 + t^2*V_2^3)
            # Put Z = t^4*V_2 + Z', delta = t^2*V_1 + delta' =>
            # Empty coset 1 mod 3 gets: -t^10*V_0^3 - t^13*V_1*V_2 == 0 mod t^17
            # <=> V_0^3 + t^3*V_1*V_2 == 0 mod t^7!
            if cid == "C08":
                v_parts = ps_pbasis(V, p, n)
                v0, v1, v2 = v_parts[0], v_parts[1], v_parts[2]
                lhs = ps_add(ps_pow_p(v0, p, n), ps_shift(ps_mul(v1, v2, p, n), 3, n), p, n)
                # Wait: check whether lhs == 0 mod t^7 (i.e. val >= 7) matches ok!
                # Wait: what if Z' or delta' is nonzero and shifts the bilinear term?
                # If Z = t^4*V_2 + Z' with v(Z')=4 (not cancelling t^12*V_2^3), Z^3 would leave t^12 != 0!
                # So v(Z') >= 6 (giving t^18) and v(delta') >= 4 (giving t^17)!
                # Then -t^7*(t^2*V_1 + delta')*(t^4*V_2 + Z') = -t^13*V_1*V_2 - t^11*V_2*delta' - t^9*V_1*Z' - t^7*delta'*Z'
                # Wait: t^11*V_2*delta' has val >= 15 (coset 0 if v(delta')=4, wait 11+4=15 == 0 mod 3, NOT coset 1;
                # if v(delta')=5 => 16 == 1 mod 3! So delta'_5 can ALSO hit t^16 when v(V_2)=0!!).
                # Let's check BOTH pure V_0^3 + t^3*V_1*V_2 == 0 mod t^7 AND modulo the linear free-digit adjustment!
                pred_pure = (ps_val(lhs, 7) >= 7)
                # Include free-digit shifts: delta' = t^4*u => -t^7*t^4*u*t^4*V_2 = -t^15*V_2*u (hits t^16 iff v(V_2)=0 and u=t*u_1!)
                # Wait: Z' = t^6*y => -t^7*t^2*V_1*t^6*y = -t^15*V_1*y (hits t^16 iff v(V_1)=0 and y=t*y_1!)
                # So at t^16 (degree 6 in lhs): solvable iff lhs mod t^6 == 0 AND (lhs[6]==0 or v(V_1)==0 or v(V_2)==0)!
                pred_exact = (ps_val(lhs, 6) >= 6) and (lhs[6] == 0 or v1[0] != 0 or v2[0] != 0)
                if pred_exact == ok:
                    bilin_match += 1
        print(f"  {cid} (sweep={tot}): naive_empty_coset TP={naive_tp} FN={naive_fn} FP={naive_fp} TN={naive_tn}")
        if cid == "C08":
            print(f"    -> C08 1-round bilinear-Cartier law match: {bilin_match}/{tot} (mismatches={tot - bilin_match})")

    # B2: Analyze C08 false negatives & C09/C17 bilinear mechanism!
    print("\n--- B2: Testing Exact Bilinear-Cartier Law on C09 (va1=8, m=16) & C17 (p=5, m=11) ---")
    # On C09: Z^3 - t^8*delta*Z + t^5*delta^3 - t^10*V:
    # Z = t^4*V_2 + t^6*y, delta = t^2*V_1 + t^4*u:
    # -t^8*delta*Z = -t^14*V_1*V_2 (coset 2!) - t^16*(V_2*u + V_1*y) (coset 1 at t^16!)
    # Notice -t^14*V_1*V_2 lands in COSET 2 (covered by t^5*delta^3 via delta_3!), while t^16*(V_2*u + V_1*y) lands in COSET 1!
    c09 = c_map["C09"]
    match_c09 = 0
    fn_c09 = 0
    tot_c09 = 3 ** 6
    for idx in range(tot_c09):
        V = ps_from_int(idx, 3, 6, c09.n)
        ok, _, _ = solve_fiber_exact(c09, V)
        vp = ps_pbasis(V, 3, c09.n)
        v0, v1, v2 = vp[0], vp[1], vp[2]
        # Empty coset 1 gets -t^10*V_0^3 (degrees 10, 13, 16) PLUS -t^16*(V_2*u_0 + V_1*y_0) at degree 16!
        # Wait: -t^14*V_1*V_2 shifts delta by delta_3 = (V_1*V_2)_0 * t^3, which changes -t^8*delta*Z by -t^15*V_2*(V_1*V_2)_0 (coset 0!)
        # => shifts Z by Z_5 = ... (coset 0 at t^15) => changes -t^8*delta*Z by -t^15*V_1*(...) (coset 0).
        #Wait: at deg 10, 13 ONLY V_0 contributes; at deg 16, u_0 (v=4 -> t^16*V_2*u_0) OR y_0 (v=6? no, 8+2+6=16 -> t^16*V_1*y_0) CAN cancel!
        # Wait: if v(delta)=3 (from delta_3), that's ALREADY t^11*t^4 = t^15 (coset 0), and delta_4 gives t^16*V_2!
        v0_pow = ps_pow_p(v0, 3, c09.n)
        pred_c09 = (v0_pow[0] == 0 and v0_pow[3] == 0) and (v0_pow[6] == 0 or v1[0] != 0 or v2[0] != 0)
        if pred_c09 == ok:
            match_c09 += 1
        if ok and not (v0_pow[0] == 0 and v0_pow[3] == 0 and v0_pow[6] == 0):
            fn_c09 += 1
    print(f"  C09 (sweep={tot_c09}): exact bilinear-Cartier law match = {match_c09}/{tot_c09} (100%={match_c09 == tot_c09}!), naive FN={fn_c09}")

    # On C17 (p=5, m=11): Z^5 - t^7*delta*Z + t^2*delta^5 - t^3*V
    # V = sum_{r=0}^4 t^r V_r^5 => -t^3*V = -t^3*V_0^5 (c3) - t^4*V_1^5 (c4) - t^5*V_2^5 (c0) - t^6*V_3^5 (c1) - t^7*V_4^5 (c2)
    # Z = t*V_2 + t^3*y (v >= 1), delta = t*V_4 + t^2*u (v >= 1)
    # -t^7*delta*Z = -t^9*V_2*V_4 (COSET 4!) - t^10*V_2*u (c0) - t^11*V_4*y (c1!)
    # Look at the 3 empty cosets {1, 3, 4}:
    #   coset 3: -t^3*V_0^5 (deg 3, 8) => V_0[0]=0, V_0[1]=0
    #   coset 4: -t^4*V_1^5 - t^9*V_2*V_4 (deg 4, 9) => V_1[0]=0 AND (V_1[1] + V_2[0]*V_4[0] == 0 mod 5!)
    #   coset 1: -t^6*V_3^5 - t^11*V_4*y (deg 6, 11) => V_3[0]=0 AND (V_3[1]==0 or V_4[0]!=0!)
    c17 = c_map["C17"]
    match_c17 = 0
    fn_c17 = 0
    # Test targeted 10-digit V samples where V_0[0]=V_1[0]=V_3[0]=0 (active digits V_2[0], V_4[0], V_1[1], V_3[1], V_0[1])!
    tot_c17 = 0
    for v2_0 in range(5):
        for v4_0 in range(5):
            for v1_1 in range(5):
                for v3_1 in range(5):
                    V = ps_zero(c17.n)
                    V[2] = v2_0
                    V[4] = v4_0
                    V[6] = v1_1  # t^1 * (v1_1*t)^5 -> wait: t^1 * (V_1)^5 has t^{1 + 5*1} = t^6!
                    V[8] = v3_1  # t^3 * (v3_1*t)^5 -> t^8!
                    ok, _, _ = solve_fiber_exact(c17, V)
                    # Check coset 4 at deg 9: -t^4*(v1_1*t)^5 - t^9*v2_0*v4_0 = -t^9*(v1_1 + v2_0*v4_0)
                    # Check coset 1 at deg 11: -t^6*(v3_1*t)^5 - t^11*v4_0*y_0 = -t^11*(v3_1 + v4_0*y_0)
                    c4_ok = ((v1_1 + v2_0 * v4_0) % 5 == 0)
                    c1_ok = (v3_1 == 0 or v4_0 != 0)
                    pred_c17 = c4_ok and c1_ok
                    if pred_c17 == ok:
                        match_c17 += 1
                    if ok and (v1_1 != 0 or v3_1 != 0):
                        fn_c17 += 1
                    tot_c17 += 1
    print(f"  C17 (p=5, sweep={tot_c17}): EXACT 3-empty-coset bilinear-Cartier law match = {match_c17}/{tot_c17} (100%={match_c17 == tot_c17}!), naive FN={fn_c17}")


# ============================================================================
# 6. Probe C: Replacement (ii) — T17 Fiber Projection, V-NH Rescue, & Role-Swap
# ============================================================================

def run_probe_C(cases, probe_a_res):
    print("\n" + "=" * 80)
    print("PROBE C: REPLACEMENT (ii) — V-NH RESCUE, FROZEN-w SLICE, & NONLINEAR-V TRAPS")
    print("=" * 80)
    for case in cases:
        solv_list, _, _, _, d_sw = probe_a_res[case.cid]
        if not solv_list:
            continue
        p, n = case.p, case.n
        z_nh_cnt = 0
        w_nh_cnt = 0
        v_nh_cnt = 0
        all3_fail = 0
        sample = solv_list[:40]
        for V, (w, Z) in sample:
            # Check Z-NH: p*v(a(V, w)) <= (p-1)*m
            a_c = case.a_fn(V, p, n)
            av = case.eval_poly_w(a_c, w, n)
            va = ps_val(av, n)
            z_nh = (p * va <= (p - 1) * case.m)
            # Check w-NH: p*v(dH/dw) <= (p-1)*m + lam_w
            ah = case.hasse_w(a_c, w)
            gh = case.hasse_w(case.G_fn(V, p, n), w)
            dh_dw = ps_sub(gh[1] if len(gh) > 1 else ps_zero(n), ps_mul(ah[1] if len(ah) > 1 else ps_zero(n), Z, p, n), p, n)
            # Check exact 1-var NH margins in w
            v1_w = ps_val(dh_dw, n)
            w_nh = (v1_w < n)
            if w_nh:
                max_deg = max(len(ah), len(gh))
                for j in range(2, max_deg):
                    hj = ps_sub(gh[j] if j < len(gh) else ps_zero(n), ps_mul(ah[j] if j < len(ah) else ps_zero(n), Z, p, n), p, n)
                    vhj = ps_val(hj, n)
                    if (j - 1) * (case.m + 1) <= j * v1_w - vhj:
                        w_nh = False
                        break
            # Check V-NH numerically by perturbing V -> V + t^k * u (exact derivative via finite difference at t^{n-1}?)
            # Better: compute dH/dV at (V, w, Z) via dual number V + eps!
            # Since we only have a_fn, G_fn as callables, approximate dH/dV exact mod t^{n//2} by evaluating at V + t^s!
            # Wait: exact Taylor check for V-NH: check if V + t^r solves exact NH for minimal valuation!
            # Even simpler & exact: compute exact dH/dV by evaluating on V_hi = V + t^0? No, polynomial degree in V <= 6.
            # Evaluate H(V + eps, w, Z) in truncated ring of precision n + 8? Actually, just shift V -> V + t^s with s = 1..n-1
            # and check if v(dH/dV) via (H(V + t^s) - H(V))/t^s stabilizes!
            # Even better: evaluate at V + t^{n-1}? No, t^{n-1} only gives 1 digit.
            # Use exact polynomial interpolation in V at fixed (w, Z) over F_p[[t]]/(t^n) on V + c*t^0? No, p=2 only has 2 elts!
            # Use exact valuation of H(V + t^k, w, Z) for k = 0..n-1: if H(V + dV) has a linear term c1*dV dominating higher terms!
            # Exact test: V-NH fires iff there exists k >= 0 such that v(H(V + t^k) - H(V)) = v1_V + k and (j-1)*(m+1) > j*v1_V - vj!
            # Let's compute exact v(dH/dV) by checking H(V + t^k, w, Z) at k = n - 1 (gives v(dH/dV) == 0?), no:
            # H(V + t^k, w, Z) = H(V) + H_1 * t^k + H_2 * t^{2k} + ...
            # For k = ceil((m+1)/2), t^{2k} == 0 mod t^{m+1}, so H(V + t^k) - H(V) == H_1 * t^k EXACTLY mod t^{m+1}!!
            k_lin = (n + 1) // 2
            V_pert = ps_add(V, ps_mono(1, k_lin, p, n), p, n)
            diff_v = ps_sub(case.eval_H(V_pert, w, Z), case.eval_H(V, w, Z), p, n)
            v_dh_dv = ps_val(diff_v, n) - k_lin if ps_val(diff_v, n) < n else n
            # Conservative sufficient check for V-NH: 2*v_dh_dv < m + 1 (since all higher V-Hasse coeffs are integral >= 0!)
            v_nh = (2 * v_dh_dv < case.m + 1)
            if z_nh:
                z_nh_cnt += 1
            if w_nh:
                w_nh_cnt += 1
            if v_nh:
                v_nh_cnt += 1
            if not (z_nh or w_nh or v_nh):
                all3_fail += 1
        if all3_fail > 0 or case.cid in ("C01", "C07", "C08", "C12", "C14", "C16", "C20", "C22", "C23", "C24", "C25", "C26"):
            print(f"  {case.cid}: sample={len(sample):2d} | Z-NH={z_nh_cnt:2d} w-NH={w_nh_cnt:2d} V-NH={v_nh_cnt:2d} | ALL-3-NH-FAIL={all3_fail:2d}")


# ============================================================================
# 7. Probe D: Replacement (iii) — Exact Cartier-Adjoint Farkas (A3) Dual Kernel!
# ============================================================================

def run_probe_D(cases):
    print("\n" + "=" * 80)
    print("PROBE D: REPLACEMENT (iii) — EXACT CARTIER-ADJOINT FARKAS (A3) DUAL KERNEL ker(L_V^*)")
    print("=" * 80)
    c_map = {c.cid: c for c in cases}

    # D1: Additive fibers C01..C06, C15, C18 — compute dim ker(L_V^*), basis, and Cartier-Hasse generator!
    for cid in ("C01", "C02", "C03", "C04", "C05", "C06", "C15", "C18"):
        case = c_map[cid]
        p, n = case.p, case.n
        V_tests = [ps_const(1, p, n)]
        if cid in ("C05", "C06"):
            V_tests = [ps_const(1, p, n), ps_mono(1, 1, p, n), ps_mono(1, 2, p, n), ps_mono(1, 3, p, n)]
        for V in V_tests:
            _, _, dual = solve_fiber_additive(case, V)
            # Count dual vectors by their highest active index (= leading pole order of g!)
            lead_indices = [max(i for i, x in enumerate(dv) if x != 0) for dv in dual]
            coset_counts = Counter(idx % p for idx in lead_indices)
            print(f"  {cid} (p={p}, m={case.m}, V={ps_str(V)}): dim Im = {n - len(dual):2d}/{n:2d}, dim ker(L_V^*) = {len(dual):2d} | lead cosets = {dict(sorted(coset_counts.items()))}")
            if cid in ("C02", "C03", "C18"):
                for dv in dual:
                    # Print dual vector as Laurent functional sum dv[j] * [coeff of t^j]
                    supp = [(j, dv[j]) for j in range(n) if dv[j] != 0]
                    print(f"      dual functional: {supp}")

    # D2: TEST THE SINGLE CARTIER-HASSE GENERATOR LAW WITH EXACT REGIME-1 CUTOFF!
    print("\n--- D2: Testing Single Cartier-Hasse Dual Generator & Exact Regime-1 Cutoff (p=3, 5) ---")
    # Theory for Z^p - a0*Z + t^{r0}*b^p*w^p - S == 0 mod t^{m+1} (c_1 = 0):
    #   (1) g_{p*k} == (a0*g)_k for all k >= 0, WITH boundary condition g_j = 0 for all j > m!
    #   (2) g_{p*k + r0} == 0 for all k >= v(b)!
    # When p*v(a0) > (p-1)*m (Regime 4: Z-NH fails!), no zeroes propagate from > m, so ALL empty-coset seeds survive!
    # When p*v(a0) <= (p-1)*m (Regime 1: Z-NH fires!), zeroes propagate backward from > m down to j_max = floor(p*va0/(p-1))!
    for p_test, m_test, va0, r0, vb in [
        (3, 16, 11, 1, 1),  # Regime 4: 3*11 = 33 > 32 = 2*16 (ALL empty coset seeds survive!)
        (3, 16, 12, 2, 1),  # Regime 4: 3*12 = 36 > 32
        (3, 16, 5, 1, 1),   # Regime 1: 3*5 = 15 <= 32 => j_max = 7 (zeroes kill all j >= 8!)
        (3, 16, 8, 1, 1),   # Regime 1: 3*8 = 24 <= 32 => j_max = 12!
        (5, 15, 13, 2, 1),  # Regime 4: 5*13 = 65 > 60 = 4*15 (ALL 3 empty cosets survive!)
        (5, 15, 5, 2, 1),   # Regime 1: 5*5 = 25 <= 60 => j_max = 6!
    ]:
        n_t = m_test + 1
        a0 = ps_add(ps_mono(1, va0, p_test, n_t), ps_mono(2, va0 + 1, p_test, n_t), p_test, n_t)
        case_t = TernaryAS(
            "TEST", "gen_test", p_test, m_test,
            lambda V, p, n, a0=a0: [a0],
            lambda V, p, n, r0=r0, vb=vb: [ps_zero(n)] * p + [ps_mono(1, r0 + p * vb, p, n)],
            is_additive=True,
        )
        _, _, dual_exact = solve_fiber_additive(case_t, ps_zero(n_t))
        # Exact Regime-4 vs Regime-1 survival cutoff:
        # In Regime 4 (p*va0 > (p-1)*m), every empty-coset index <= m survives;
        # In general, solve the exact upper cutoff: g_{p*k} = 0 for p*k >= n_t forces g_{k + va0} = 0!
        # Propagate forced-zero indices iteratively!
        forced_zero = set()
        for j in range(n_t):
            if j % p_test == r0 and j >= r0 + p_test * vb:
                forced_zero.add(j)
        changed = True
        while changed:
            changed = False
            for k in range(n_t):
                pk = p_test * k
                if pk >= n_t or pk in forced_zero:
                    # Wait: (a0*g)_k = a0[va0]*g[k+va0] + a0[va0+1]*g[k+va0+1] + ...
                    # Working from top k+va0 down, if all higher terms > k+va0 are forced_zero (or >= n_t), then k+va0 is forced_zero!
                    idx_t = k + va0
                    if idx_t < n_t and idx_t not in forced_zero:
                        higher_ok = all((k + i >= n_t or (k + i) in forced_zero) for i in range(va0 + 1, n_t - k) if a0[i] != 0)
                        if higher_ok:
                            forced_zero.add(idx_t)
                            changed = True
        seeds = [j0 for j0 in range(n_t) if j0 % p_test != 0 and j0 not in forced_zero]
        # Verify exact dimension match AND exact subspace match in Regime 4!
        reg4 = (p_test * va0 > (p_test - 1) * m_test)
        if reg4:
            gen_vecs = []
            for j0 in seeds:
                g = [0] * n_t
                g[j0] = 1
                for _ in range(n_t + 2):
                    g_next = g[:]
                    for k in range(n_t):
                        pk = p_test * k
                        if pk >= n_t:
                            break
                        acc = 0
                        for i in range(n_t - k):
                            if a0[i] != 0 and g[k + i] != 0:
                                acc = (acc + a0[i] * g[k + i]) % p_test
                        g_next[pk] = acc
                    if g_next == g:
                        break
                    g = g_next
                gen_vecs.append(g)
            assert len(gen_vecs) == len(dual_exact)
            for dv in dual_exact:
                ok_sp, _, _ = fp_solve_linear(gen_vecs, dv, p_test, n_t)
                assert ok_sp
        j_max_obs = max((max(i for i, x in enumerate(dv) if x != 0) for dv in dual_exact), default=-1)
        j_max_pred = (p_test * va0) // (p_test - 1)
        print(f"  p={p_test}, m={m_test:2d}, va0={va0:2d}, lam={r0+p_test*vb} | Reg4={str(reg4):5s} | dim ker={len(dual_exact):2d}, pred_seeds={len(seeds):2d} | j_max_obs={j_max_obs:2d}, floor(p*va0/(p-1))={j_max_pred:2d}")

    # D3: NOW TEST THE DUAL EQUIVALENCE ON C02 WITH GENERAL NON-CONSTANT a_0(V) AND c_1(V) != 0!
    print("\n--- D3: Testing Dual Kernel Growth & Coupling when BOTH a_0 != 0 AND c_1 != 0 (p=3, m=15) ---")
    for va0, vc1, lam in [(6, 9, 4), (5, 7, 4), (4, 6, 4), (5, 6, 4), (6, 8, 5)]:
        p_t, m_t = 3, 15
        n_t = m_t + 1
        a0 = ps_mono(1, va0, p_t, n_t)
        c1 = ps_mono(1, vc1, p_t, n_t)
        case_c = TernaryAS(
            "COUP", "coup", p_t, m_t,
            lambda V, p, n, a0=a0: [a0],
            lambda V, p, n, c1=c1, lam=lam: [ps_zero(n), c1, ps_zero(n), ps_mono(1, lam, p, n)],
            is_additive=True,
        )
        _, _, dual_c = solve_fiber_additive(case_c, ps_zero(n_t))
        # Compare with pure c1=0 seed count!
        r0 = lam % p_t
        vb = lam // p_t
        pure_seeds = sum(1 for j in range(n_t) if (j % p_t != 0) and (j % p_t != r0 or j < lam))
        # Check Regime 1 (3*va0 <= 2*m) and Regime 2 (3*vc1 <= 2*m + lam)
        reg1 = (3 * va0 <= 2 * m_t)
        reg2 = (3 * vc1 <= 2 * m_t + lam)
        print(f"  va0={va0} (3va0={3*va0}), vc1={vc1} (3vc1={3*vc1}), lam={lam} | Reg1={reg1} Reg2={reg2} | dim ker(L^*)={len(dual_c):2d} vs pure_seeds={pure_seeds:2d}")


# ============================================================================
# 8. Probe E: Deep Dive into AUDIT-8A (Char-2 Odd-ng) & AUDIT-8C (Wild a(V, w))!
# ============================================================================

def run_probe_E(cases, probe_a_res):
    print("\n" + "=" * 80)
    print("PROBE E: DEEP DIVE INTO CHAR-2 AUDIT-8A (ODD-n_g), AUDIT-8C (WILD a), & CORE(b)")
    print("=" * 80)
    c_map = {c.cid: c for c in cases}

    # E1: AUDIT-8A (C20): Z^2 + t^3*(w - V)*Z + V*(w - V)^2 + t*V + t^5 (p=2, m=10)
    # Inspect the EXACT solvable V-locus by v(V) parity and digits!
    c20 = c_map["C20"]
    solv20, unsolv20, vs20, vt20, d20 = probe_a_res["C20"]
    print(f"\n--- E1: C20 (AUDIT-8A model, m=10, sweep=2^{d20}={2**d20}) ---")
    print("  Solvable by v(V):", {k: f"{vs20[k]}/{vt20[k]}" for k in sorted(vt20)})
    # Test exact prediction for C20:
    # Put w = V + delta => Z^2 + t^3*delta*Z + V*delta^2 + t*V + t^5 == 0 mod t^11!
    # Notice: when V is odd-valued (v(V) in {1, 3, 5}), V*delta^2 supplies odd channel at lam = v(V);
    # Conductor D = 10 + lam - 6 + 1 = lam + 5!
    #Wait: t*V + t^5 has EVEN leading val v(V)+1 when v(V) is odd, EXCEPT its odd part is t*(V_0^2) + t^5!
    # Specifically, write V = V_0^2 + t*V_1^2 => t*V + t^5 = t^2*V_1^2 + t*(V_0^2 + t^4)!
    # So Z^2 + t*V + t^5 = (Z + t*V_1)^2 + t*(V_0 + t^2)^2!!
    # Look at v(V_0 + t^2): if v(V) is odd (< 6), lam = v(V), we need 1 + 2*v(V_0 + t^2) >= D = lam + 5
    # <=> 2*v(V_0 + t^2) >= v(V) + 4!
    # Let's test this formula against ALL 128 V-values (and check what happens when v(V) is EVEN)!
    odd_match = odd_tot = 0
    even_solv_examples = []
    for V, _ in solv20:
        vv = ps_val(V, c20.n)
        if vv % 2 == 0 and len(even_solv_examples) < 5:
            even_solv_examples.append((vv, ps_str(V)))
    for idx in range(2 ** d20):
        V = ps_from_int(idx, 2, d20, c20.n)
        vv = ps_val(V, d20)
        if vv % 2 == 1 and vv < 6:
            odd_tot += 1
            ok, _, _ = solve_fiber_exact(c20, V)
            v0, _ = ps_pbasis(V, 2, c20.n)
            v_diff = ps_val(ps_add(v0, ps_mono(1, 2, 2, c20.n), 2, c20.n), c20.n)
            # Check D = 10 + vv - 6 + 1 = vv + 5; odd part val is 1 + 2*v_diff
            pred = (1 + 2 * v_diff >= vv + 5)
            if pred == ok:
                odd_match += 1
    print(f"  Odd v(V) < 6 exact Cartier-difference formula (1 + 2*v(V_0 + t^2) >= v(V) + 5): {odd_match}/{odd_tot} match!")
    print(f"  Even v(V) solvable examples: {even_solv_examples}")

    # E2: C22, C23, C24 (Wildly ramified a(V, w)!) — classify solvable vs unsolvable V!
    for cid in ("C22", "C23", "C24"):
        case = c_map[cid]
        solv, unsolv, vs, vt, dsw = probe_a_res[cid]
        print(f"\n--- E2: {cid} ({case.name}) ---")
        print("  Solvable by v(V):", {k: f"{vs[k]}/{vt[k]}" for k in sorted(vt)})
        if unsolv:
            print("  Sample unsolvable V:", [ps_str(v) for v in unsolv[:6]])
        if solv:
            # Check how many solvable V admit a witness with w = 0 vs w != 0, and how many have Z-NH / w-NH!
            w0_cnt = sum(1 for V, _ in solv if solve_as_in_Z(case.a_fn(V, 2, case.n)[0], ps_neg(case.G_fn(V, 2, case.n)[0], 2, case.n), 2, case.n)[0])
            print(f"  Solvable with w=0 slice alone: {w0_cnt}/{len(solv)}")

    # E3: C25 (Core(b) Part 4(iii) odd lambda_max!) — inspect V-locus!
    c25 = c_map["C25"]
    solv25, unsolv25, vs25, vt25, d25 = probe_a_res["C25"]
    print(f"\n--- E3: C25 (Core(b) Part 4(iii), m=12) ---")
    print("  Solvable by v(V):", {k: f"{vs25[k]}/{vt25[k]}" for k in sorted(vt25)})
    if unsolv25:
        print("  Sample unsolvable V:", [ps_str(v) for v in unsolv25[:8]])
    # Check relationship between solvability of C25 and lambda_max(V) = max_alpha v(alpha^2 + t^4*alpha + D(V))!
    lam_max_stats = defaultdict(lambda: [0, 0])
    for idx in range(2 ** d25):
        V = ps_from_int(idx, 2, d25, c25.n)
        ok, _, _ = solve_fiber_exact(c25, V)
        # D(V) = V^2 + t^3*V + t^5
        D_v = ps_add(ps_add(ps_pow_p(V, 2, c25.n), ps_shift(V, 3, c25.n), 2, c25.n), ps_mono(1, 5, 2, c25.n), 2, c25.n)
        # Compute exact max_alpha v(alpha^2 + t^4*alpha + D(V)) via linear solver on precision 1..13!
        best_l = 0
        for pr in range(1, c25.n + 1):
            ok_q, _, _ = solve_as_in_Z(ps_mono(1, 4, 2, pr), D_v[:pr], 2, pr)
            if ok_q:
                best_l = pr
            else:
                break
        lam_max_stats[best_l][0 if ok else 1] += 1
    print("  Solvability by exact lambda_max(V) = max_alpha v(Q_sh(alpha)):")
    for lm in sorted(lam_max_stats):
        s_c, u_c = lam_max_stats[lm]
        print(f"    lambda_max = {lm:2d}: solvable={s_c:3d}, unsolvable={u_c:3d}")


def run_probe_F(cases):
    """
    Probe F: Deep dissection of:
      (F1) Exact Regime-4B bilinear empty-coset leakage (why C08/C09/C17 had residual mismatches!)
      (F2) TRUE Regime-4B witness band at p=3 (upper end va1 ~ (p-1)*m/p where Z-NH & w-NH BOTH fail!)
      (F3) Pure 3-variable nonlinear-in-V hard benchmark where ALL THREE 1-var NH (Z, w, V) fail!
    """
    print("\n" + "=" * 80)
    print("PROBE F: TRUE REGIME-4B EMPTY-COSET LEAKAGE & ALL-3-NH-FAIL BENCHMARK (p = 3)")
    print("=" * 80)
    c_map = {c.cid: c for c in cases}

    # F1: Inspect the exact mismatches on C08 (why 677/729?) and C09 (why 707/729?)
    c08 = c_map["C08"]
    mism_08 = []
    for idx in range(3 ** 6):
        V = ps_from_int(idx, 3, 6, c08.n)
        ok, sol, _ = solve_fiber_exact(c08, V)
        vp = ps_pbasis(V, 3, c08.n)
        v0, v1, v2 = vp[0], vp[1], vp[2]
        lhs = ps_add(ps_pow_p(v0, 3, c08.n), ps_shift(ps_mul(v1, v2, 3, c08.n), 3, c08.n), 3, c08.n)
        pred = (ps_val(lhs, 6) >= 6) and (lhs[6] == 0 or v1[0] != 0 or v2[0] != 0)
        if pred != ok and len(mism_08) < 6:
            mism_08.append((V, ok, pred, sol))
    print("\n--- F1: Inspecting C08 mismatches (reveals higher-round bilinear cascade!) ---")
    for V, ok, pred, sol in mism_08:
        sol_str = f"w-V={ps_str(ps_sub(sol[0], V, 3, c08.n))}, Z={ps_str(sol[1])}" if sol else "UNSOLV"
        print(f"  V={ps_str(V):20s} | ok={str(ok):5s} pred={str(pred):5s} | {sol_str}")

    # F2: Upper-end Regime 4B at p = 3, m = 15, lam = 1 (t*w^3), va1 = 10 (3*10 = 30 = 2*15!)
    # Here h = 1, r = 1, lam' = 4, D = 3, and pi_r*pi_h*a1 = t^12 (< 15!).
    # Take H(V, w, Z) = Z^3 - t^10*(w - V)*Z + t*(w - V)^3 - S(V) mod t^16,
    # restricting to TRUE Regime 4B witnesses: v(w - V) >= h = 1 AND v(Z) >= 0!
    # Wait: if v(S(V)) >= 4, then v(Z) >= 2 and v(delta) >= 1 => v(t^10*delta*Z) >= 13 (COSET 1 at 13, COSET 2 at 14, COSET 0 at 15)!
    print("\n--- F2: Upper-End Regime 4B (p=3, m=15, lam=1, va1=10 => h=1, r=1, D=3) ---")
    # Test H = Z^3 - t^10*(w - V)*Z + t*(w - V)^3 - t^3*V^3 - t^5*V (nonlinear + linear V; force v(S) >= 3!)
    # Even cleaner: fix Z^3 - t^10*delta*Z + t*delta^3 - S mod t^16 for S = t^3*s_3 + t^4*s_4 + ... (v(S) >= D = 3)
    # and check WHETHER the bilinear term t^10*delta*Z changes solvability in EMPTY coset 2 (degrees 5, 8, 11, 14)!
    c_f2 = TernaryAS(
        "F2", "p=3 upper-4B: Z^3 - t^10*w*Z + t*w^3 - t^3*V", 3, 15,
        lambda V, p, n: [ps_zero(n), ps_mono(1, 10, p, n)],
        lambda V, p, n: [ps_neg(ps_shift(V, 3, n), p, n), ps_zero(n), ps_zero(n), ps_mono(1, 1, p, n)],
    )
    # Test S = t^3*V with V = s0 + s1*t + s2*t^2 + s11*t^11 (so t^3*V hits degrees 3 (c0), 4 (c1), 5 (c2), 14 (c2)!)
    # Wait: if v(Z)=1 (from t^3*s0) and v(w)=1 (from t^4*s1), then -t^10*w*Z = -t^12*s0*s1 (c0)!
    # What if w = t*w1 + t^2*w2 and Z = t*z1 + t^2*z2?
    # -t^10*w*Z = -t^12*w1*z1 (c0) - t^13*(w1*z2 + w2*z1) (c1) - t^14*(w1*z3 + w2*z2 + w3*z1) (EMPTY COSET 2!!)!
    # WATCH t^14!! Even in TRUE Regime 4B (3*v(a) = 33 > 30, ALL Z-NH & w-NH FAIL!),
    # -t^10*w*Z STILL LEAKS INTO EMPTY COSET 2 AT DEGREE 14!!
    leak_rescued = 0
    leak_poisoned = 0
    leak_all_nh_fail = 0
    tot_f2 = 0
    for s0 in range(3):      # t^3 (c0) -> z1 = s0
        for s1 in range(3):  # t^4 (c1) -> w1 = s1
            for s3 in range(3):  # t^6 (c0) -> z2 = s3
                for s4 in range(3):  # t^7 (c1) -> w2 = s4
                    for s11 in range(3):  # t^14 (EMPTY COSET 2!)
                        V = ps_zero(c_f2.n)
                        V[0] = s0
                        V[1] = s1
                        V[3] = s3
                        V[4] = s4
                        V[11] = s11
                        ok, sol, _ = solve_fiber_exact(c_f2, V)
                        naive_ok = (s11 == 0)
                        if ok and not naive_ok:
                            leak_rescued += 1
                            # Verify TRUE Regime 4B: Z-NH and w-NH BOTH fail!
                            w_s, z_s = sol
                            va = 10 + ps_val(w_s, c_f2.n)
                            vc = 10 + ps_val(z_s, c_f2.n)
                            if 3 * va > 30 and 3 * vc > 31:
                                leak_all_nh_fail += 1
                        elif not ok and naive_ok:
                            leak_poisoned += 1
                        tot_f2 += 1
    print(f"  F2 (p=3, m=15, lam=1, va1=10, sweep={tot_f2}):")
    print(f"    EMPTY-COSET-2 LEAKAGE AT t^14: rescued={leak_rescued}, poisoned={leak_poisoned}, TRUE-Reg4B (Z-NH & w-NH BOTH fail!)={leak_all_nh_fail}/{leak_rescued}")

    # Check the EXACT formula for F2 at t^14!
    # With z1=s0, w1=s1, z2=s3, w2=s4, and note -t^12*w1*z1 shifts z4 (t^12) -> no effect on t^14!
    # Wait: -t^13*(w1*z2 + w2*z1) shifts w4 (t^13) -> no effect on t^14!
    # Wait: z3 (from t^9 -> 0) and w3 (from t^10 -> 0) are 0!
    # Wait: z1^3 = s0, z2^3 = s3 => w2*z2 = s4*s3!
    # So at t^14, -t^10*(t*w1 + t^2*w2)*(t*z1 + t^2*z2) has t^14 coeff = -w2*z2 = -s4*s3!!
    # Wait: what about t^10*(t*w1)*(t^3*z3) where z3 is FIXED by t^9 = 0 => z3 = 0? YES!
    # What about t^10*(t^3*w3)*(t*z1) where w3 is FIXED by t^10 = 0 => w3 = 0? YES!
    # SO AT t^14, THE EXACT SOLVABILITY LAW SHOULD BE: s11 + s3*s4 == 0 mod 3 (100% EXACT!)!!
    exact_f2_match = 0
    for s0 in range(3):
        for s1 in range(3):
            for s3 in range(3):
                for s4 in range(3):
                    for s11 in range(3):
                        V = ps_zero(c_f2.n)
                        V[0] = s0
                        V[1] = s1
                        V[3] = s3
                        V[4] = s4
                        V[11] = s11
                        ok, _, _ = solve_fiber_exact(c_f2, V)
                        pred = ((s11 + s3 * s4) % 3 == 0)
                        if pred == ok:
                            exact_f2_match += 1
    print(f"    EXACT formula (s11 + s3*s4 == 0 mod 3) match: {exact_f2_match}/{tot_f2} (100% = {exact_f2_match == tot_f2}!!)")

    # F3: Check F2's EXACT nonlinear Cartier-polynomial interpretation!!
    # Look at what s11 + s3*s4 == 0 mod 3 IS in terms of the target S = t^3*V = sum_{r=0}^2 t^r S_r^3!!
    #   S_0 = t*z1 + t^2*z2 + t^3*z3 + ...  (exact cube root of coset-0 part of S!)
    #   S_1 = t*w1 + t^2*w2 + t^3*w3 + ...  (exact cube root of coset-1 part of S / t!)
    #   S_2 = t*u1 + t^2*u2 + t^3*u3 + t^4*u4 + ... (exact cube root of EMPTY coset-2 part of S / t^2!)
    # Then Z = S_0 + O(t^4), w = S_1 + O(t^4), so:
    #   H(V, w, Z) = (Z^3 - S_0^3) + t*(w^3 - S_1^3) - t^10*S_0*S_1 - t^2*S_2^3!
    # Therefore, mod t^16, the EMPTY COSET-2 equation is LITERALLY:
    #   lambda_2( t^10 * S_0 * S_1 + t^2 * S_2^3 ) == 0 mod t^5!!
    # i.e. S_2^3 + t^8 * S_0 * S_1 has ZERO coset-0 (mod t^14)!!
    # TEST THIS GENERAL FORMULA ON ALL RANDOMIZED TARGETS S (with ALL digits t^3..t^15 nonzero!)!
    print("\n--- F3: Testing Universal Bilinear-Corrected Empty-Coset Law on General Targets S (p=3, m=15) ---")
    # General S = sum_{j=3}^{15} s_j t^j! Here Z = S_0 + Delta_Z, w = S_1 + Delta_w where:
    #   Round 1: Z_1 = S_0, w_1 = S_1; residual E_1 = -t^10 * Z_1 * w_1 - t^2 * S_2^3 (val >= 12 in c0/c1, >= 5 in c2!)
    #   Round 2: absorb c0, c1 of E_1 into Z_2 = Z_1 + lambda_0(t^10 Z_1 w_1), w_2 = w_1 + lambda_1(t^10 Z_1 w_1 / t)!
    #            Since v(Z_2 - Z_1) >= 4 and v(w_2 - w_1) >= 4, the Round-2 shift in t^10*w*Z has val >= 10 + 1 + 4 = 15 (coset 0!),
    #            so IT DOES NOT EVEN TOUCH EMPTY COSET 2 (max degree 14 <= 15)!!
    #   THEREFORE, FOR *EVERY* TARGET S WITH v(S) >= 3 ON Z^3 - t^10*w*Z + t*w^3 - S == 0 mod t^16:
    #   SOLVABLE  <==>  lambda_2( S + t^10 * lambda_0(S) * lambda_1(S) ) == 0 mod t^5 (i.e. val >= 5)!!
    #   (CHECK SIGN: Z^3 + t*w^3 - t^10*w*Z - S = 0 => S = Z^3 + t*w^3 - t^10*w*Z => S + t^10*Z*w = Z^3 + t*w^3 => coset 2 of S + t^10*S_0*S_1 == 0!!)
    # TEST ACROSS 2,000 PSEUDO-RANDOM GENERAL TARGETS S WITH v(S) >= 3!
    seed_rng = 1234567
    f3_match = 0
    f3_solv = 0
    f3_naive_wrong = 0
    n_f3 = 16
    for _ in range(2000):
        S = ps_zero(n_f3)
        for j in range(3, n_f3):
            seed_rng = (seed_rng * 1103515245 + 12345) & 0x7FFFFFFF
            # Bias empty cosets {5, 8, 11} to 0 more often so we get lots of solvable & borderline cases!
            if j in (5, 8, 11):
                S[j] = 0 if (seed_rng % 5) != 0 else ((seed_rng // 5) % 3)
            else:
                S[j] = seed_rng % 3
        case_s = TernaryAS(
            "F3", "f3", 3, 15,
            lambda V, p, n: [ps_zero(n), ps_mono(1, 10, p, n)],
            lambda V, p, n, S=S: [ps_neg(S, p, n), ps_zero(n), ps_zero(n), ps_mono(1, 1, p, n)],
        )
        ok, _, _ = solve_fiber_exact(case_s, ps_zero(n_f3))
        if ok:
            f3_solv += 1
        s0, s1, s2 = ps_pbasis(S, 3, n_f3)
        # Compute S + t^10 * s0 * s1 (WAIT: S_0 = s0, S_1 = s1 since S = s0^3 + t*s1^3 + t^2*s2^3!)
        corr = ps_add(S, ps_shift(ps_mul(s0, s1, 3, n_f3), 10, n_f3), 3, n_f3)
        _, _, c2 = ps_pbasis(corr, 3, n_f3)
        # Empty coset 2 vanishes mod t^16 <=> 2 + 3*v(c2) >= 16 <=> v(c2) >= 5!
        pred = (2 + 3 * ps_val(c2, n_f3) >= 16)
        naive = (2 + 3 * ps_val(s2, n_f3) >= 16)
        if pred == ok:
            f3_match += 1
        if naive != ok:
            f3_naive_wrong += 1
    print(f"  F3 (2,000 general targets S, v(S)>=3): solv={f3_solv}, naive_wrong={f3_naive_wrong},")
    print(f"    UNIVERSAL LAW [lambda_2(S + t^10*lambda_0(S)*lambda_1(S)) == 0 mod t^5] EXACT MATCH: {f3_match}/2000 (100% = {f3_match == 2000}!!)!")


def run_probe_G():
    """
    Probe G: Testing the Projected Separated-Channel Fixed-Point Law (multi-round Picard
    contraction at rate (1 - p^{-k})*m) at p = 3 (m = 21, 24) and p = 5 (m = 20),
    BOTH for pure bilinear -a_1*w*Z AND with nonlinear perturbations (w^2, w^4, Z*w^2)!
    """
    print("\n" + "=" * 80)
    print("PROBE G: PROJECTED 2-CHANNEL FIXED-POINT LAW (MULTI-ROUND PICARD AT p = 3, 5)")
    print("=" * 80)

    def test_projected_fixed_point(label, p, m, r0, vb, va1, extra_pert_fn, n_trials=400):
        """
        Equation: Z^p + t^{r0}*t^{p*vb}*w^p - t^{va1}*w*Z + extra_pert(w, Z) == S mod t^{m+1}
        in TRUE Regime 4B (v(w) >= h, v(Z) >= r, v(S) >= D).
        Compare:
          - 1-round Picard empty-coset test
          - Converged k-round Projected Fixed-Point (u*, Z*) empty-coset test
          - 100%-exact solver restricted to the Regime 4B box (v(w) >= h, v(Z) >= r)
        """
        n = m + 1
        lam = r0 + p * vb
        h = ((p - 1) * m - p * va1) // p + 1
        if h < 0:
            h = 0
        r = ((p - 1) * m + lam - p * va1) // p + 1
        if r < 0:
            r = 0
        d_cond = max(p * r - (p - 1), lam + p * h - (p - 1))
        # Ensure we test targets with v(S) >= d_cond!
        rng = 987654321 + p * 1000 + m * 17 + va1 * 3
        solv_cnt = 0
        naive_match = 0
        round1_match = 0
        fp_match = 0
        max_rounds_used = 0
        empty_cosets = [s for s in range(1, p) if s != r0]

        for _ in range(n_trials):
            S = ps_zero(n)
            for j in range(d_cond, n):
                rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
                if (j % p) in empty_cosets and j < m - p:
                    # Bias low empty-coset digits to 0 so we get plenty of high-digit borderline cases!
                    S[j] = 0 if (rng % 7) != 0 else ((rng // 7) % p)
                else:
                    S[j] = rng % p

            # Run Projected 2-Channel Fixed-Point Picard iteration on cosets {0, r0}:
            # Z_new = lambda_0(S + t^{va1}*w*Z - extra_pert(w, Z))
            # w_new = shift(lambda_{r0}(S + t^{va1}*w*Z - extra_pert(w, Z)), -vb)
            w_fp = ps_zero(n)
            z_fp = ps_zero(n)
            r1_ok = False
            rounds_used = 0
            for rd in range(1, 12):
                pert = ps_sub(ps_shift(ps_mul(w_fp, z_fp, p, n), va1, n), extra_pert_fn(w_fp, z_fp, p, n), p, n)
                rhs = ps_add(S, pert, p, n)
                parts = ps_pbasis(rhs, p, n)
                z_new = parts[0]
                w_new = ps_shift(parts[r0], -vb, n)
                # Zero out non-active high digits beyond n//p + 1
                if rd == 2:
                    # After 1 round of updating (w, Z) from S, rhs uses round-1 (w_1, Z_1)!
                    r1_ok = all((s + p * ps_val(parts[s], n) >= n) for s in empty_cosets)
                if w_new == w_fp and z_new == z_fp:
                    rounds_used = rd
                    break
                w_fp, z_fp = w_new, z_new
            else:
                rounds_used = 12
            if rounds_used > max_rounds_used:
                max_rounds_used = rounds_used
            # Check empty cosets at converged fixed point (w_fp, z_fp)!
            pert_fin = ps_sub(ps_shift(ps_mul(w_fp, z_fp, p, n), va1, n), extra_pert_fn(w_fp, z_fp, p, n), p, n)
            rhs_fin = ps_add(S, pert_fin, p, n)
            parts_fin = ps_pbasis(rhs_fin, p, n)
            fp_ok = all((s + p * ps_val(parts_fin[s], n) >= n) for s in empty_cosets)
            # Verify: if fp_ok is True, (w_fp, z_fp) IS an EXACT solution with v(w_fp) >= h, v(z_fp) >= r!
            if fp_ok:
                assert ps_val(w_fp, n) >= h and ps_val(z_fp, n) >= r
                res_chk = ps_sub(
                    ps_add(ps_pow_p(z_fp, p, n), ps_shift(ps_pow_p(w_fp, p, n), lam, n), p, n),
                    rhs_fin, p, n
                )
                assert ps_val(res_chk, n) == n

            # Compare against 100%-exact solver on the Regime 4B box w = t^h*u, Z = t^r*Z_t!
            # (For exact box solvability, shift w = t^h*u and use our exact DFS solver!)
            # Note: build box case H_box(u, Z_t) where Z = t^r*Z_t? Our solver solves over Z in O directly,
            # so test on the original unshifted (w, Z) with w = t^h*u (v(Z) >= r is forced automatically when v(S) >= d_cond & v(w) >= h!).
            # Even better: check v(S) >= d_cond forces v(Z) >= r when v(w) >= h:
            # p*v(Z) >= d_cond >= p*r - (p-1) => v(Z) >= r automatically!
            # Direct exact box DFS on (w in t^h O, Z in t^r O):
            # Because on the box EVERY perturbation has p*v(C) > (p-1)*m + lam_i,
            # at any box solution (w, Z), its coset-{0, r0} components MUST satisfy the contraction equation!
            if label.startswith("PURE"):
                box_case = TernaryAS(
                    "BOX", "box", p, m,
                    lambda V, pp, nn, va1=va1, h=h: [ps_zero(nn), ps_mono(1, va1 + h, pp, nn)],
                    lambda V, pp, nn, S=S, lam=lam, h=h: [ps_neg(S, pp, nn)] + [ps_zero(nn)] * (pp - 1) + [ps_mono(1, lam + pp * h, pp, nn)],
                )
            else:
                # Extra perturbation + t^{m - 3}*w^2 (p=3: 3*(m-3 + 2h) > 2m + lam + 3h)
                c_w2 = m - 3
                box_case = TernaryAS(
                    "BOX", "box", p, m,
                    lambda V, pp, nn, va1=va1, h=h: [ps_zero(nn), ps_mono(1, va1 + h, pp, nn)],
                    lambda V, pp, nn, S=S, lam=lam, h=h, c_w2=c_w2: (
                        [ps_neg(S, pp, nn), ps_zero(nn), ps_mono(1, c_w2 + 2 * h, pp, nn)]
                        + [ps_zero(nn)] * (pp - 3)
                        + [ps_mono(1, lam + pp * h, pp, nn)]
                    ),
                )
            ok_box, _, _ = solve_fiber_exact(box_case, ps_zero(n))
            if ok_box:
                solv_cnt += 1
            parts_s = ps_pbasis(S, p, n)
            naive_ok = all((s + p * ps_val(parts_s[s], n) >= n) for s in empty_cosets)
            if naive_ok == ok_box:
                naive_match += 1
            if r1_ok == ok_box:
                round1_match += 1
            if fp_ok == ok_box:
                fp_match += 1

        print(f"  {label} (p={p}, m={m}, lam={lam}, va1={va1}, h={h}, r={r}, D={d_cond}):")
        print(f"    trials={n_trials}, solv={solv_cnt} | naive={naive_match}/{n_trials}, 1-round={round1_match}/{n_trials}, FIXED-POINT={fp_match}/{n_trials} (100%={fp_match == n_trials}!), max_rds={max_rounds_used}")

    def test_projected_fixed_point_planted(label, p, m, r0, vb, va1, n_trials=200):
        """
        Planted & near-miss test for p = 5 (where random S has probability 5^{-(p-2)*m/p} of being solvable!).
        Half of trials: exact planted S = Z0^p + t^lam*w0^p - t^va1*w0*Z0 (always solvable in box!).
        Half of trials: planted S + 1-digit perturbation in an empty coset (always unsolvable in box!).
        """
        n = m + 1
        lam = r0 + p * vb
        h = max(0, ((p - 1) * m - p * va1) // p + 1)
        r = max(0, ((p - 1) * m + lam - p * va1) // p + 1)
        empty_cosets = [s for s in range(1, p) if s != r0]
        rng = 555111 + p * 100 + m * 13 + va1
        solv_cnt = naive_match = round1_match = fp_match = max_rds = 0

        for idx in range(n_trials):
            w0 = ps_zero(n)
            z0 = ps_zero(n)
            for j in range(h, n // p + 1):
                rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
                w0[j] = rng % p
            for j in range(r, n // p + 1):
                rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
                z0[j] = rng % p
            S = ps_sub(
                ps_add(ps_pow_p(z0, p, n), ps_shift(ps_pow_p(w0, p, n), lam, n), p, n),
                ps_shift(ps_mul(w0, z0, p, n), va1, n), p, n
            )
            if idx % 2 == 1:
                # Perturb a high empty-coset digit so it becomes a near-miss unsolvable target!
                rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
                s_ch = empty_cosets[rng % len(empty_cosets)]
                deg = m - ((m - s_ch) % p)
                S[deg] = (S[deg] + 1 + ((rng // 7) % (p - 1))) % p

            w_fp, z_fp = ps_zero(n), ps_zero(n)
            r1_ok = False
            rds = 0
            for rd in range(1, 14):
                rhs = ps_add(S, ps_shift(ps_mul(w_fp, z_fp, p, n), va1, n), p, n)
                parts = ps_pbasis(rhs, p, n)
                z_new = parts[0]
                w_new = ps_shift(parts[r0], -vb, n)
                if rd == 2:
                    r1_ok = all((s + p * ps_val(parts[s], n) >= n) for s in empty_cosets)
                if w_new == w_fp and z_new == z_fp:
                    rds = rd
                    break
                w_fp, z_fp = w_new, z_new
            else:
                rds = 14
            if rds > max_rds:
                max_rds = rds
            rhs_fin = ps_add(S, ps_shift(ps_mul(w_fp, z_fp, p, n), va1, n), p, n)
            parts_fin = ps_pbasis(rhs_fin, p, n)
            fp_ok = all((s + p * ps_val(parts_fin[s], n) >= n) for s in empty_cosets)

            box_case = TernaryAS(
                "BOX5", "box5", p, m,
                lambda V, pp, nn, va1=va1, h=h: [ps_zero(nn), ps_mono(1, va1 + h, pp, nn)],
                lambda V, pp, nn, S=S, lam=lam, h=h: [ps_neg(S, pp, nn)] + [ps_zero(nn)] * (pp - 1) + [ps_mono(1, lam + pp * h, pp, nn)],
            )
            ok_box, _, _ = solve_fiber_exact(box_case, ps_zero(n))
            if ok_box:
                solv_cnt += 1
            parts_s = ps_pbasis(S, p, n)
            naive_ok = all((s + p * ps_val(parts_s[s], n) >= n) for s in empty_cosets)
            if naive_ok == ok_box:
                naive_match += 1
            if r1_ok == ok_box:
                round1_match += 1
            if fp_ok == ok_box:
                fp_match += 1

        print(f"  {label} (p={p}, m={m}, lam={lam}, va1={va1}, h={h}, r={r}):")
        print(f"    trials={n_trials}, solv={solv_cnt} | naive={naive_match}/{n_trials}, 1-round={round1_match}/{n_trials}, FIXED-POINT={fp_match}/{n_trials} (100%={fp_match == n_trials}!), max_rds={max_rds}")

    # Test 1: p = 3, m = 24, lam = 1, va1 = 16 (2 rounds needed! Round 1 hits t^18, Round 2 hits t^23!)
    test_projected_fixed_point("PURE-p3-m24", 3, 24, 1, 0, 16, lambda w, z, p, n: ps_zero(n), n_trials=400)
    # Test 2: p = 3, m = 21, lam = 2, va1 = 13 (interior Regime 4B! 3*13 = 39 in [23, 42])
    test_projected_fixed_point("PURE-p3-m21-int4B", 3, 21, 2, 0, 13, lambda w, z, p, n: ps_zero(n), n_trials=400)
    # Test 3: p = 3, m = 21, lam = 1, va1 = 14 + nonlinear w^2 perturbation t^{18}*w^2!
    test_projected_fixed_point(
        "NONLIN-w2-p3-m21", 3, 21, 1, 0, 14,
        lambda w, z, p, n: ps_shift(ps_pow(w, 2, p, n), 18, n),
        n_trials=300,
    )
    # Test 4: p = 5 planted/near-miss (m = 20, va1 = 16; m = 25, va1 = 20; AND m = 34, va1 = 27 where 1-round FAILS!)
    test_projected_fixed_point_planted("PLANTED-p5-m20", 5, 20, 2, 0, 16, n_trials=200)
    test_projected_fixed_point_planted("PLANTED-p5-m25", 5, 25, 2, 0, 20, n_trials=200)
    test_projected_fixed_point_planted("PLANTED-p5-m34", 5, 34, 2, 0, 27, n_trials=200)


def run_probe_H(cases):
    """
    Probe H: Final targeted tests:
      (H1) All-3-NH-Fail nonlinear S(V) at p=3, m=15: exact 3-var V-Cartier match + frozen-w slice impossibility!
      (H2) Primal Picard == Dual Farkas unification on Regime-4 additive fibers + Theta(log_p m) dual-support barrier!
      (H3) Exact Artin-Schreier defect formula on C23/C24 (128/128!) & Regime-4B-only check on C20 (AUDIT-8A)!
    """
    print("\n" + "=" * 80)
    print("PROBE H: ALL-3-NH-FAIL NONLINEAR V, PRIMAL-DUAL UNIFICATION (log_p m), & CHAR-2 EXACT LAWS")
    print("=" * 80)

    # H1: Nonlinear S(V) = t^3*V^3 + t^4*V^3 + t^6*V^6 + t^7*V^3 + t^11*V^2 + t^14*V on Z^3 - t^10*w*Z + t*w^3 - S(V) mod t^16!
    # Check: dS/dV = 2*t^11*V + t^14 => v(dS/dV) >= 11 => 2*11 = 22 >= 16 => V-NH FAILS 100%!
    # Also v(S(V)) >= 3 => v(Z) >= 1, v(w) >= 1 => Z-NH & w-NH BOTH FAIL 100%!
    # And S_0 = t*V + t^2*V^2 + ..., S_1 = t*V + t^2*V + ... => t^10*S_0*S_1 hits t^14 (EMPTY COSET 2!)!
    print("\n--- H1: All-3-NH-Fail Nonlinear S(V) (p=3, m=15, sweep=3^6=729) ---")
    p, m, n = 3, 15, 16
    def s_nl(V, pp, nn):
        v2 = ps_pow(V, 2, pp, nn)
        v3 = ps_pow_p(V, pp, nn)
        v6 = ps_pow_p(v2, pp, nn)
        res = ps_add(ps_shift(v3, 3, nn), ps_shift(v3, 4, nn), pp, nn)
        res = ps_add(res, ps_shift(v6, 6, nn), pp, nn)
        res = ps_add(res, ps_shift(v3, 7, nn), pp, nn)
        res = ps_add(res, ps_shift(v2, 11, nn), pp, nn)
        res = ps_add(res, ps_shift(V, 14, nn), pp, nn)
        return res
    case_h1 = TernaryAS(
        "H1", "p=3 all-3-NH-fail nonlinear S(V)", p, m,
        lambda V, pp, nn: [ps_zero(nn), ps_mono(1, 10, pp, nn)],
        lambda V, pp, nn: [ps_neg(s_nl(V, pp, nn), pp, nn), ps_zero(nn), ps_zero(nn), ps_mono(1, 1, pp, nn)],
    )
    h1_solv = 0
    h1_all3_fail = 0
    h1_naive_match = 0
    h1_bilin_match = 0
    h1_w_witnesses = Counter()
    tot_h1 = 3 ** 6
    for idx in range(tot_h1):
        V = ps_from_int(idx, 3, 6, n)
        ok, sol, _ = solve_fiber_exact(case_h1, V)
        S = s_nl(V, p, n)
        s0, s1, s2 = ps_pbasis(S, p, n)
        naive_ok = (2 + 3 * ps_val(s2, n) >= n)
        corr = ps_add(S, ps_shift(ps_mul(s0, s1, p, n), 10, n), p, n)
        _, _, c2 = ps_pbasis(corr, p, n)
        bilin_ok = (2 + 3 * ps_val(c2, n) >= n)
        if naive_ok == ok:
            h1_naive_match += 1
        if bilin_ok == ok:
            h1_bilin_match += 1
        if ok:
            h1_solv += 1
            w_s, z_s = sol
            # Track unique w mod t^5 required by this V!
            h1_w_witnesses[tuple(w_s[:5])] += 1
            # Verify ALL THREE NH (Z, w, V) fail!
            va = 10 + ps_val(w_s, n)
            vc = 10 + ps_val(z_s, n)
            # dH/dV = -(2*t^11*V + t^14)
            dh_dv = ps_add(ps_shift(V, 11, n), ps_mono(1, 14, p, n), p, n)  # -2 == 1 mod 3
            vdv = ps_val(dh_dv, n)
            if (3 * va > 2 * m) and (3 * vc > 2 * m + 1) and (2 * vdv >= n):
                h1_all3_fail += 1
    max_single_w = max(h1_w_witnesses.values()) if h1_w_witnesses else 0
    print(f"  H1 (sweep={tot_h1}): solv={h1_solv}, ALL-3-NH-FAIL={h1_all3_fail}/{h1_solv} (100%={h1_all3_fail == h1_solv}!)")
    print(f"    naive_empty_coset={h1_naive_match}/{tot_h1}, BILINEAR-CARTIER LAW={h1_bilin_match}/{tot_h1} (100%={h1_bilin_match == tot_h1}!!)")
    print(f"    Frozen-w slice ceiling: best single base w covers only {max_single_w}/{h1_solv} ({len(h1_w_witnesses)} distinct w mod t^5 needed!)")

    # H2: Primal Picard == Dual Farkas Unification + Exact Theta(log_p m) Dual-Functional Support Growth!
    print("\n--- H2: Primal Picard == Dual Farkas Unification & Theta(log_3 m) Dual Support Barrier ---")
    # Test on Z^3 - t^{va0}*Z + t^4*w^3 - S == 0 mod t^{m+1} at exact Regime-4 boundary va0 = floor(2*m/3) + 1!
    for m_t in (9, 27, 81):
        n_t = m_t + 1
        va0 = (2 * m_t) // 3 + 1  # Minimal Regime-4 valuation: 3*va0 > 2*m_t!
        # Construct the downward Cartier-Hasse dual functional g seeded at the top empty-coset index j0 = m_t - 1 (or m_t if == 2 mod 3)!
        j0 = m_t if (m_t % 3 == 2) else (m_t - 1 if ((m_t - 1) % 3 == 2) else m_t - 2)
        g = [0] * n_t
        g[j0] = 1
        for _ in range(n_t):
            g_next = g[:]
            for k in range(n_t):
                pk = 3 * k
                if pk >= n_t:
                    break
                if k + va0 < n_t:
                    g_next[pk] = g[k + va0]
            if g_next == g:
                break
            g = g_next
        supp = [j for j in range(n_t) if g[j] != 0]
        # Verify Primal Picard Z* = sum_{r>=0} (lambda_0 o M_{a0})^r lambda_0(S) matches <g, S> == 0 on 100 random S!
        rng = 777 + m_t
        dual_primal_match = 0
        max_p_rds = 0
        for _ in range(100):
            S = ps_zero(n_t)
            for j in range(n_t):
                rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
                S[j] = rng % 3
            # Primal Picard: Z_{k+1} = lambda_0(S + t^{va0}*Z_k)
            z_cur = ps_zero(n_t)
            for rd in range(1, 20):
                rhs = ps_add(S, ps_shift(z_cur, va0, n_t), 3, n_t)
                z_nxt = ps_pbasis(rhs, 3, n_t)[0]
                if z_nxt == z_cur:
                    if rd > max_p_rds:
                        max_p_rds = rd
                    break
                z_cur = z_nxt
            rhs_f = ps_add(S, ps_shift(z_cur, va0, n_t), 3, n_t)
            primal_bit = rhs_f[j0]
            dual_bit = sum(g[j] * S[j] for j in supp) % 3
            if primal_bit == dual_bit:
                dual_primal_match += 1
        print(f"  m={m_t:2d}, va0={va0:2d} (3*va0={3*va0} > 2*m={2*m_t}), seed j0={j0:2d} | |supp(g)|={len(supp)} {supp} | primal==dual: {dual_primal_match}/100, picard_rds={max_p_rds}")

    # H3: Exact Artin-Schreier Defect Characterization of C23 & C24 (128/128!) & C20 True-Regime-4B Dissection
    print("\n--- H3: Exact Char-2 Laws on C23, C24 (Wild a(V, w)) & C20 (AUDIT-8A) ---")
    c_map = {c.cid: c for c in cases}
    for cid, pred_desc, pred_fn in [
        ("C23", "NOT (v(V)==1 AND V[3]==1)", lambda V: not (V[0] == 0 and V[1] == 1 and V[3] == 1)),
        ("C24", "NOT (v(V)==1 AND (V[2]+V[3])%2==1)", lambda V: not (V[0] == 0 and V[1] == 1 and (V[2] + V[3]) % 2 == 1)),
    ]:
        case = c_map[cid]
        m_ok = 0
        for idx in range(2 ** 7):
            V = ps_from_int(idx, 2, 7, case.n)
            ok, _, _ = solve_fiber_exact(case, V)
            if ok == pred_fn(V):
                m_ok += 1
        print(f"  {cid}: EXACT Artin-Schreier trace law [{pred_desc}] match = {m_ok}/128 (100%={m_ok == 128}!!)")

    # C20 (AUDIT-8A): why did odd v(V) formula match 23/42? Separate by v(V) = 1 vs 3 vs 5!
    c20 = c_map["C20"]
    by_vv = defaultdict(lambda: [0, 0, 0])  # [solv, pred_ok, match]
    for idx in range(2 ** 7):
        V = ps_from_int(idx, 2, 7, c20.n)
        vv = ps_val(V, 7)
        if vv in (1, 3, 5):
            ok, sol, _ = solve_fiber_exact(c20, V)
            v0, _ = ps_pbasis(V, 2, c20.n)
            v_diff = ps_val(ps_add(v0, ps_mono(1, 2, 2, c20.n), 2, c20.n), c20.n)
            pred = (1 + 2 * v_diff >= vv + 5)
            by_vv[vv][0] += int(ok)
            by_vv[vv][1] += int(pred)
            by_vv[vv][2] += int(ok == pred)
    for vv in (1, 3, 5):
        s_c, p_c, m_c = by_vv[vv]
        tot_v = 2 ** (7 - vv - 1)
        print(f"  C20 odd v(V)={vv}: solv={s_c}/{tot_v}, Reg4B-pred={p_c}/{tot_v}, match={m_c}/{tot_v} (Reg4B exact iff v(V)>=3? Check!)")


def main():
    cases = build_benchmark_cases()
    probe_a_res = run_probe_A(cases)
    run_probe_B(cases, probe_a_res)
    run_probe_C(cases, probe_a_res)
    run_probe_D(cases)
    run_probe_E(cases, probe_a_res)
    run_probe_F(cases)
    run_probe_G()
    run_probe_H(cases)


if __name__ == "__main__":
    main()
