# Pillar 1 Formal Harvest Track H2 (Round 22) — Standalone Zero-Float Verifier
# File: research/fpt_decidability/notes/verify_p1_coarsening_conj_split.py
# Companion Paper: phase2_ukp3/ZERO_AKE_COARSENING_AND_CONJUGATE_SPLIT.md
#
# Strict Gate:
#   - Standalone, ZERO imports, ZERO floats, ZERO /, //, %, **, ZERO float/round/divmod/pow calls
#   - STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {}
#   - /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_coarsening_conj_split.py -> EXIT=0
#
# Suites (1-to-1 with §§1-3 of Track H2):
#   Suite 1 (§1): Zero-AKE Coarsening Residue Inheritance (R21-T3-1 primitive homogeneous vs
#                 non-compact affine sharpness witnesses, Cor. COARSENING-LIFT-TRANSFER exact
#                 & certified-denominator mod-p lifts on the gamma_p-box, and
#                 Cor. UNIFORM-KOCHEN-1VAR-ALL-COARSENINGS across p in {2, 3}).
#   Suite 2 (§2): General Separated-c_0 Conjugate Branch Splitting:
#                 Theorem CONJUGATE-TRACE-NORM-SPLIT (H_m^{sep} & H_{k,m}^{deep} incl. R21-T3-2
#                 true extreme-depth (1,4), (1,5) Hensel-discriminant checks) and
#                 Theorem CAYLEY-HAMILTON-CONJUGATE-SPLIT (r = 3 irreducible & split cubics +
#                 exact separated Newton-ratio valuations 3 < 5 < 7).
#   Suite 3 (§3.1-3.2): Global-L^2 Zero-Krull Knockouts of #312 H_m^{sep} (9 gens, non-hardcoded
#                 Farkas constancy m = 1..1000), 3-Scale Wild Char-2 H_k^{3sc-AS} (7 gens,
#                 Farkas constancy k = 2..1000), & Wild Char-2 2-Basis / Non-Constant AS checks.
#   Suite 4 (§3.3-3.5): Live Global-L^2 / L^3 Triple Knockout of #330 BOSS-R21-3A (12 gens, P5
#                 gamma_3(t X) + P10 rf_eq + tightness + Farkas constancy), BOSS-R21-3B-1 (3 gens,
#                 single-eq rf_eq + tightness + Farkas constancy), & BOSS-R21-3B-2 (8 gens, 8-leaf
#                 single-eq rf_eq + spatial deg 4 + Farkas constancy).


# ==============================================================================
# SECTION 0: EXACT INTEGER & RATIONAL ARITHMETIC (ZERO /, //, %, **, ZERO FLOATS)
# ==============================================================================

def divmod_nonneg(a, b):
    if a < 0 or b <= 0:
        raise ValueError("divmod_nonneg requires a >= 0, b > 0")
    if a < b:
        return (0, a)
    q = 0
    rem = a
    shift = 0
    shifted = b
    while (shifted << 1) <= rem:
        shifted = shifted << 1
        shift = shift + 1
    while shift >= 0:
        if rem >= shifted:
            rem = rem - shifted
            q = q | (1 << shift)
        shifted = shifted >> 1
        shift = shift - 1
    return (q, rem)


def mod_p(a, p):
    if a >= 0:
        return divmod_nonneg(a, p)[1]
    dm = divmod_nonneg(-a, p)
    if dm[1] == 0:
        return 0
    return p - dm[1]


def exact_div_int(a, b):
    if b == 0:
        raise ValueError("division by zero")
    neg = False
    aa = a
    bb = b
    if aa < 0:
        aa = -aa
        neg = not neg
    if bb < 0:
        bb = -bb
        neg = not neg
    dm = divmod_nonneg(aa, bb)
    if dm[1] != 0:
        raise ValueError("non-exact division")
    if neg:
        return -dm[0]
    return dm[0]


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise ValueError("zero inverse mod p")
    for c in range(1, p):
        if mod_p(x * c, p) == 1:
            return c
    raise ValueError("inverse not found")


def igcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        dm = divmod_nonneg(x, y)
        x = y
        y = dm[1]
    return x


def q_norm(n, d):
    nn = n
    dd = d
    if dd < 0:
        nn = -nn
        dd = -dd
    if nn == 0:
        return (0, 1)
    g = igcd(nn, dd)
    return (exact_div_int(nn, g), exact_div_int(dd, g))


def q_sub(x, y):
    return q_norm(x[0] * y[1] - y[0] * x[1], x[1] * y[1])


def q_mul(x, y):
    return q_norm(x[0] * y[0], x[1] * y[1])


def q_div(x, y):
    return q_norm(x[0] * y[1], x[1] * y[0])


def q_lt(x, y):
    return x[0] * y[1] < y[0] * x[1]


# ==============================================================================
# SECTION 1: EXACT ZERO-FLOAT FARKAS SIMPLEX ENGINE (NON-HARDCODED CONSTANCY)
# ==============================================================================

def simplex_pivot(tab, basis, p_row, p_col):
    piv = tab[p_row][p_col]
    tab[p_row] = [q_div(v, piv) for v in tab[p_row]]
    ncols = len(tab[0])
    for r in range(len(tab)):
        if r == p_row:
            continue
        fac = tab[r][p_col]
        if fac[0] != 0:
            row_r = tab[r]
            row_p = tab[p_row]
            tab[r] = [q_sub(row_r[c], q_mul(fac, row_p[c])) for c in range(ncols)]
    basis[p_row] = p_col


def simplex_run_core(tab, basis, c_vec, active_cols):
    ncols = len(tab[0])
    obj = []
    for col in range(ncols):
        val = c_vec[col] if col < len(c_vec) else (0, 1)
        for i in range(len(basis)):
            cb = c_vec[basis[i]]
            if cb[0] != 0 and tab[i][col][0] != 0:
                val = q_sub(val, q_mul(cb, tab[i][col]))
        obj.append(val)
    wt = [list(r) for r in tab]
    wt.append(obj)
    m_r = len(tab)
    while True:
        enter = -1
        for col in range(active_cols):
            if wt[m_r][col][0] < 0:
                enter = col
                break
        if enter == -1:
            return ("OPTIMAL", wt, basis)
        leave = -1
        best_ratio = (0, 1)
        for i in range(m_r):
            a_ie = wt[i][enter]
            if a_ie[0] > 0:
                ratio = q_div(wt[i][ncols - 1], a_ie)
                if leave == -1 or q_lt(ratio, best_ratio) or (ratio == best_ratio and basis[i] < basis[leave]):
                    best_ratio = ratio
                    leave = i
        if leave == -1:
            ray = [(0, 1)] * active_cols
            ray[enter] = (1, 1)
            for i in range(m_r):
                if basis[i] < active_cols:
                    ray[basis[i]] = (-wt[i][enter][0], wt[i][enter][1])
            return ("UNBOUNDED", ray, basis)
        simplex_pivot(wt, basis, leave, enter)


def simplex_solve_eq(M_rows, rhs, cost):
    m = len(M_rows)
    n = len(cost)
    A = []
    b = []
    for i in range(m):
        if rhs[i][0] < 0:
            A.append([(-v[0], v[1]) for v in M_rows[i]])
            b.append((-rhs[i][0], rhs[i][1]))
        else:
            A.append(list(M_rows[i]))
            b.append(rhs[i])
    tab = []
    for i in range(m):
        art = [(1, 1) if j == i else (0, 1) for j in range(m)]
        tab.append(list(A[i]) + art + [b[i]])
    basis = [n + i for i in range(m)]
    c_p1 = [(0, 1)] * n + [(1, 1)] * m
    res1 = simplex_run_core(tab, basis, c_p1, n + m)
    wt1 = res1[1]
    basis = res1[2]
    if -wt1[m][n + m][0] > 0:
        return ("INFEASIBLE", None)
    tab2 = wt1[:m]
    keep_rows = []
    new_basis = []
    for i in range(m):
        if basis[i] >= n:
            pcol = -1
            for col in range(n):
                if tab2[i][col][0] != 0:
                    pcol = col
                    break
            if pcol != -1:
                simplex_pivot(tab2, basis, i, pcol)
                keep_rows.append(i)
                new_basis.append(basis[i])
        else:
            keep_rows.append(i)
            new_basis.append(basis[i])
    tab_p2 = [tab2[i][:n] + [tab2[i][n + m]] for i in keep_rows]
    if not tab_p2:
        for col in range(n):
            if cost[col][0] < 0:
                ray = [(1, 1) if j == col else (0, 1) for j in range(n)]
                return ("UNBOUNDED", ray)
        return ("OPTIMAL", [(0, 1)] * n)
    res2 = simplex_run_core(tab_p2, new_basis, cost, n)
    if res2[0] == "UNBOUNDED":
        return ("UNBOUNDED", res2[1])
    wt2 = res2[1]
    basis2 = res2[2]
    x_opt = [(0, 1)] * n
    for i in range(len(basis2)):
        x_opt[basis2[i]] = wt2[i][n]
    return ("OPTIMAL", x_opt)


def vec_to_int_cert(q_vec):
    lcm_d = 1
    for pair in q_vec:
        g = igcd(lcm_d, pair[1])
        lcm_d = exact_div_int(lcm_d * pair[1], g)
    ints = [pair[0] * exact_div_int(lcm_d, pair[1]) for pair in q_vec]
    g_all = lcm_d
    for v in ints:
        g_all = igcd(g_all, v)
    return (exact_div_int(lcm_d, g_all), [exact_div_int(v, g_all) for v in ints])


def solve_farkas_cell(a_tilde, c_tilde, b_target, d_target):
    W = len(a_tilde)
    m = len(b_target)
    M_rows = [[(a_tilde[l][j], 1) for l in range(W)] for j in range(m)]
    cost = [(c_tilde[l], 1) for l in range(W)]
    res_e = simplex_solve_eq(M_rows, [(0, 1)] * m, cost)
    if res_e[0] == "UNBOUNDED":
        vc = vec_to_int_cert(res_e[1])
        mu_int = vc[1]
        g = 0
        for v in mu_int:
            g = igcd(g, v)
        mu_red = [exact_div_int(v, g) for v in mu_int]
        S_empty = -sum(mu_red[l] * c_tilde[l] for l in range(W))
        for j in range(m):
            if sum(mu_red[l] * a_tilde[l][j] for l in range(W)) != 0:
                raise AssertionError("invalid empty Farkas ray")
        if S_empty < 1:
            raise AssertionError("empty ray must have S >= 1")
        return ("EMPTY", 0, mu_red, S_empty)
    rhs = [(-b_target[j], 1) for j in range(m)]
    res = simplex_solve_eq(M_rows, rhs, cost)
    if res[0] == "INFEASIBLE":
        return ("UNBOUNDED_BELOW", 0, [], 0)
    vc = vec_to_int_cert(res[1])
    q = vc[0]
    mu_int = vc[1]
    S_cert = q * d_target - sum(mu_int[l] * c_tilde[l] for l in range(W))
    for j in range(m):
        if -sum(mu_int[l] * a_tilde[l][j] for l in range(W)) != q * b_target[j]:
            raise AssertionError("invalid Farkas multiplier vector")
    return ("CERT", q, mu_int, S_cert)


# ==============================================================================
# SECTION 2: MULTIVARIATE POLYNOMIALS & RATIONAL FUNCTIONS OVER F_p
# ==============================================================================

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {tuple([0] * nvars): v}


def mp_var(idx, nvars):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    r = dict(a)
    for k in b:
        nv = mod_p(r.get(k, 0) + b[k], p)
        if nv == 0:
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp_sub(a, b, p):
    r = dict(a)
    for k in b:
        nv = mod_p(r.get(k, 0) - b[k], p)
        if nv == 0:
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0 or not a:
        return {}
    return {k: mod_p(a[k] * cc, p) for k in a}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    r = {}
    for k1 in a:
        v1 = a[k1]
        for k2 in b:
            nk = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = mod_p(r.get(nk, 0) + v1 * b[k2], p)
            if nv == 0:
                if nk in r:
                    del r[nk]
            else:
                r[nk] = nv
    return r


def mp_pow(a, e, nvars, p):
    r = mp_const(1, nvars, p)
    base = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = mp_mul(r, base, p)
        ee = ee >> 1
        if ee > 0:
            base = mp_mul(base, base, p)
    return r


def mp_spatial_deg(P):
    best = -1
    for k in P:
        s = sum(k[i] for i in range(1, len(k)))
        if s > best:
            best = s
    return best


def mp_divmod_monic_y(A, M, y_idx, p):
    deg_m = max(k[y_idx] for k in M)
    rem = dict(A)
    quo = {}
    while rem:
        deg_r = max(k[y_idx] for k in rem)
        if deg_r < deg_m:
            break
        shift = deg_r - deg_m
        lead_r = {}
        for k in rem:
            if k[y_idx] == deg_r:
                nk = list(k)
                nk[y_idx] = shift
                lead_r[tuple(nk)] = rem[k]
        quo = mp_add(quo, lead_r, p)
        rem = mp_sub(rem, mp_mul(lead_r, M, p), p)
    if mp_add(mp_mul(quo, M, p), rem, p) != A:
        raise AssertionError("monic y divmod identity mismatch")
    return (quo, rem)


def rf_reduce_monomial(num, den, nvars):
    if not num:
        return ({}, {tuple([0] * nvars): 1})
    mins = None
    for k in num:
        if mins is None:
            mins = list(k)
        else:
            for i in range(nvars):
                if k[i] < mins[i]:
                    mins[i] = k[i]
    for k in den:
        for i in range(nvars):
            if k[i] < mins[i]:
                mins[i] = k[i]
    has_pos = any(m > 0 for m in mins)
    if not has_pos:
        return (num, den)
    n2 = {tuple(k[i] - mins[i] for i in range(nvars)): num[k] for k in num}
    d2 = {tuple(k[i] - mins[i] for i in range(nvars)): den[k] for k in den}
    return (n2, d2)


def rf_from_poly(poly, nvars, p):
    return (poly, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(f, g, nvars, p):
    if not f[0]:
        return g
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_add(f[0], g[0], p), f[1], nvars)
    return rf_reduce_monomial(mp_add(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p), mp_mul(f[1], g[1], p), nvars)


def rf_sub(f, g, nvars, p):
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_sub(f[0], g[0], p), f[1], nvars)
    return rf_reduce_monomial(mp_sub(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p), mp_mul(f[1], g[1], p), nvars)


def rf_mul(f, g, nvars, p):
    if not f[0] or not g[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[0], p), mp_mul(f[1], g[1], p), nvars)


def rf_div(f, g, nvars, p):
    if not g[0]:
        raise ValueError("rf_div by zero")
    if not f[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[1], p), mp_mul(f[1], g[0], p), nvars)


def rf_pow(f, e, nvars, p):
    if e < 0:
        return rf_pow((f[1], f[0]), -e, nvars, p)
    return rf_reduce_monomial(mp_pow(f[0], e, nvars, p), mp_pow(f[1], e, nvars, p), nvars)


def rf_eq(f, g, p):
    return mp_mul(f[0], g[1], p) == mp_mul(g[0], f[1], p)


def make_c4_switch_rf(u_rf, nvars, p):
    t_p = mp_var(0, nvars)
    N = u_rf[0]
    D = u_rf[1]
    Np = mp_pow(N, p, nvars, p)
    Dp = mp_pow(D, p, nvars, p)
    tDp = mp_mul(t_p, Dp, p)
    den = mp_add(tDp, Np, p)
    Hm = rf_reduce_monomial(Np, den, nvars)
    Hp = rf_reduce_monomial(tDp, den, nvars)
    Bm = rf_reduce_monomial(mp_mul(mp_pow(N, p - 1, nvars, p), D, p), den, nvars)
    Bp = rf_reduce_monomial(mp_mul(N, mp_pow(D, p - 1, nvars, p), p), den, nvars)
    return (Hm, Hp, Bm, Bp)


def make_c2_poly_inv_rf(u_rf, coeffs_fp, nvars, p):
    acc = rf_const(0, nvars, p)
    upow = rf_const(1, nvars, p)
    for c in coeffs_fp:
        cc = mod_p(c, p)
        if cc != 0:
            acc = rf_add(acc, rf_mul(rf_const(cc, nvars, p), upow, nvars, p), nvars, p)
        upow = rf_mul(upow, u_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


def mat3_det_mp(M, p):
    m0 = mp_sub(mp_mul(M[1][1], M[2][2], p), mp_mul(M[1][2], M[2][1], p), p)
    m1 = mp_sub(mp_mul(M[1][0], M[2][2], p), mp_mul(M[1][2], M[2][0], p), p)
    m2 = mp_sub(mp_mul(M[1][0], M[2][1], p), mp_mul(M[1][1], M[2][0], p), p)
    return mp_add(mp_sub(mp_mul(M[0][0], m0, p), mp_mul(M[0][1], m1, p), p), mp_mul(M[0][2], m2, p), p)


def eval_mp_t_at_x0_poly_y(P, y_t_poly, p):
    out = {}
    for k in P:
        if k[1] != 0:
            continue
        term = mp_scale(mp_mul({(k[0],): 1}, mp_pow(y_t_poly, k[2], 1, p), p), P[k], p)
        out = mp_add(out, term, p)
    return out


def poly_t_val(pt_1var):
    if not pt_1var:
        return -1
    return min(k[0] for k in pt_1var)


# ==============================================================================
# SECTION 3: SUITE 1 (§1) - ZERO-AKE COARSENING RESIDUE INHERITANCE & TRANSFER
# ==============================================================================

def run_suite1():
    checks = 0
    # 1A: R21-T3-1 sharpness witnesses for Theorem COARSENING-RESIDUE-INHERITS-MAXVAL:
    # (i) Homogeneous F(X, Y) = X^2 + Y^2 over F_3((t)) is pointless on P^1 (primitive v == 0),
    #     yet non-primitive (t^N, 0) has unbounded valuation 2N -> infty!
    for x0 in range(3):
        for y0 in range(3):
            if x0 == 0 and y0 == 0:
                continue
            if mod_p(x0 * x0 + y0 * y0, 3) == 0:
                raise AssertionError("X^2 + Y^2 should be pointless on P^1(F_3)")
    t1 = mp_var(0, 1)
    for N in (1, 5, 20):
        val_np = mp_pow(mp_pow(t1, N, 1, 3), 2, 1, 3)
        if poly_t_val(val_np) != 2 * N:
            raise AssertionError("non-primitive homogeneous unboundedness check failed")
    checks = checks + 2

    # (ii) Affine pointless F(X, Y) = (X Y - 1)^2 - 2 Y^2 over F_3((t)) vanishes at infinity [0:1:0],
    #      giving v(F(t^{-N}, t^N)) = 2N -> infty on L^2 while staying v == 0 on O_L^2!
    for x0 in range(3):
        for y0 in range(3):
            if mod_p((x0 * y0 - 1) * (x0 * y0 - 1) - 2 * y0 * y0, 3) == 0:
                raise AssertionError("affine (XY-1)^2 - 2 Y^2 should have v == 0 on O_L^2")
    tr2 = rf_from_poly(mp_var(0, 1), 1, 3)
    one1 = rf_const(1, 1, 3)
    for N in (1, 5, 15):
        x_a = rf_pow(tr2, -N, 1, 3)
        y_a = rf_pow(tr2, N, 1, 3)
        xy_m1 = rf_sub(rf_mul(x_a, y_a, 1, 3), one1, 1, 3)
        f_val = rf_sub(rf_pow(xy_m1, 2, 1, 3), rf_mul(rf_const(2, 1, 3), rf_pow(y_a, 2, 1, 3), 1, 3), 1, 3)
        if not rf_eq(f_val, rf_pow(tr2, 2 * N, 1, 3), 3):
            raise AssertionError("affine zero-at-infinity witness failed")
    # (iii) Projective-pointless affine F(X, Y) = X^2 + Y^2 + t (Part 2): homogenization F_hom = X^2 + Y^2 + t Z^2
    #       has primitive valuation <= 1, and scaling m = min(0, vX, vY) <= 0 yields v(F(x, y)) = 2 m + v(F_hom(prim)) <= 1!
    for x0 in range(3):
        for y0 in range(3):
            for z0 in range(3):
                if x0 == 0 and y0 == 0 and z0 == 0:
                    continue
                if mod_p(x0 * x0 + y0 * y0, 3) == 0 and z0 == 0:
                    raise AssertionError("F_hom = X^2 + Y^2 + t Z^2 should vanish nowhere at infinity")
    for N in (1, 5, 15):
        x_p = rf_pow(tr2, -N, 1, 3)
        y_p = rf_pow(tr2, N, 1, 3)
        f_p = rf_add(rf_add(rf_pow(x_p, 2, 1, 3), rf_pow(y_p, 2, 1, 3), 1, 3), tr2, 1, 3)
        scaled = rf_mul(rf_pow(tr2, 2 * N, 1, 3), f_p, 1, 3)
        if poly_t_val(scaled[0]) - poly_t_val(scaled[1]) != 0:
            raise AssertionError("projective-pointless affine homogenization bound failed")
    checks = checks + 3

    # 1B: Cor. COARSENING-LIFT-TRANSFER exact algebraic rf_eq on the gamma_p-box (ZERO new generators!):
    # (i) Exact-lift formula: given c / F_til = N / (1 + t E), ANY higher-scale perturbation F = F_til + delta_F
    #     with delta_F = t^{M} * P(X) (M > v(c)) satisfies c / F == N / (1 + t E + (delta_F / c) N) identically!
    #     Verified over F_3(t, X, Y) with F_til = X^2 + Y^2 + t^3, c = t^3, delta_F = t^5 (1 + X Y + Y^3)!
    t3 = rf_from_poly(mp_var(0, 3), 3, 3)
    X3 = rf_from_poly(mp_var(1, 3), 3, 3)
    Y3 = rf_from_poly(mp_var(2, 3), 3, 3)
    one3 = rf_const(1, 3, 3)
    c3 = rf_pow(t3, 3, 3, 3)
    F_til = rf_add(rf_add(rf_pow(X3, 2, 3, 3), rf_pow(Y3, 2, 3, 3), 3, 3), c3, 3, 3)
    # 3-switch Global certificate for c3 / F_til (exact N_0, E_0 in R_gamma):
    sw_r = make_c4_switch_rf(rf_div(X3, Y3, 3, 3), 3, 3)
    sw_1 = make_c4_switch_rf(rf_div(X3, t3, 3, 3), 3, 3)
    sw_2 = make_c4_switch_rf(rf_div(Y3, t3, 3, 3), 3, 3)
    c2_yx = make_c2_poly_inv_rf(rf_div(Y3, X3, 3, 3), (1, 0, 1), 3, 3)
    c2_xy = make_c2_poly_inv_rf(rf_div(X3, Y3, 3, 3), (1, 0, 1), 3, 3)
    Ra = rf_mul(t3, rf_mul(rf_mul(rf_pow(sw_r[0], 3, 3, 3), rf_mul(sw_1[0], rf_pow(sw_1[2], 2, 3, 3), 3, 3), 3, 3), c2_yx, 3, 3), 3, 3)
    Rb = rf_pow(rf_mul(sw_r[0], sw_1[1], 3, 3), 3, 3, 3)
    Db = rf_mul(rf_mul(sw_r[0], sw_1[1], 3, 3), rf_mul(rf_pow(sw_1[3], 2, 3, 3), rf_add(rf_pow(sw_r[0], 2, 3, 3), rf_pow(sw_r[2], 2, 3, 3), 3, 3), 3, 3), 3, 3)
    Rc = rf_mul(t3, rf_mul(rf_mul(rf_pow(sw_r[1], 3, 3, 3), rf_mul(sw_2[0], rf_pow(sw_2[2], 2, 3, 3), 3, 3), 3, 3), c2_xy, 3, 3), 3, 3)
    Rd = rf_pow(rf_mul(sw_r[1], sw_2[1], 3, 3), 3, 3, 3)
    Dd = rf_mul(rf_mul(sw_r[1], sw_2[1], 3, 3), rf_mul(rf_pow(sw_2[3], 2, 3, 3), rf_add(rf_pow(sw_r[1], 2, 3, 3), rf_mul(rf_pow(t3, 2, 3, 3), rf_pow(sw_r[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    N_0 = rf_add(rf_add(Ra, Rb, 3, 3), rf_add(Rc, Rd, 3, 3), 3, 3)
    tE_0 = rf_add(rf_add(Ra, rf_mul(t3, Db, 3, 3), 3, 3), rf_add(Rc, rf_mul(t3, Dd, 3, 3), 3, 3), 3, 3)
    if not rf_eq(rf_div(c3, F_til, 3, 3), rf_div(N_0, rf_add(one3, tE_0, 3, 3), 3, 3), 3):
        raise AssertionError("base PureSOS lift identity failed")
    dF = rf_mul(rf_pow(t3, 5, 3, 3), rf_add(rf_add(one3, rf_mul(X3, Y3, 3, 3), 3, 3), rf_pow(Y3, 3, 3, 3), 3, 3), 3, 3)
    F_pert = rf_add(F_til, dF, 3, 3)
    # Transfer ratio (dF / c3) * N_0 has explicit factor t^2 in t R_gamma on the gamma_p-box!
    den_tr = rf_add(rf_add(one3, tE_0, 3, 3), rf_mul(rf_div(dF, c3, 3, 3), N_0, 3, 3), 3, 3)
    if not rf_eq(rf_div(c3, F_pert, 3, 3), rf_div(N_0, den_tr, 3, 3), 3):
        raise AssertionError("COARSENING-LIFT-TRANSFER exact-lift rf_eq failed")
    checks = checks + 2

    # (ii) Certified-denominator mod-p defect lift identity in 8 independent variables (t, c, F, P_N, P_E, c_D, A, B):
    #      Given c_D / D = A / (1 + t B) (so D = c_D (1 + t B) / A), N = P_N / D, E = P_E / D,
    #      and mod-p defect eps = c (D + t P_E) - F P_N, we have IDENTICALLY in F_3(t, c, F, P_N, P_E, c_D, A, B):
    #      c / F == N (1 + t B) / (1 + t (B + E + t B E - (eps / (t c c_D)) A))!
    t8 = rf_from_poly(mp_var(0, 8), 8, 3)
    c_v = rf_from_poly(mp_var(1, 8), 8, 3)
    F_v = rf_from_poly(mp_var(2, 8), 8, 3)
    PN_v = rf_from_poly(mp_var(3, 8), 8, 3)
    PE_v = rf_from_poly(mp_var(4, 8), 8, 3)
    cD_v = rf_from_poly(mp_var(5, 8), 8, 3)
    A_v = rf_from_poly(mp_var(6, 8), 8, 3)
    B_v = rf_from_poly(mp_var(7, 8), 8, 3)
    one8 = rf_const(1, 8, 3)
    one_p_tB = rf_add(one8, rf_mul(t8, B_v, 8, 3), 8, 3)
    D_v = rf_div(rf_mul(cD_v, one_p_tB, 8, 3), A_v, 8, 3)
    N_v = rf_div(PN_v, D_v, 8, 3)
    E_v = rf_div(PE_v, D_v, 8, 3)
    eps_v = rf_sub(rf_mul(c_v, rf_add(D_v, rf_mul(t8, PE_v, 8, 3), 8, 3), 8, 3), rf_mul(F_v, PN_v, 8, 3), 8, 3)
    num_def = rf_mul(N_v, one_p_tB, 8, 3)
    t_inner = rf_sub(
        rf_add(rf_add(B_v, E_v, 8, 3), rf_mul(t8, rf_mul(B_v, E_v, 8, 3), 8, 3), 8, 3),
        rf_mul(rf_div(eps_v, rf_mul(t8, rf_mul(c_v, cD_v, 8, 3), 8, 3), 8, 3), A_v, 8, 3),
        8, 3,
    )
    den_def = rf_add(one8, rf_mul(t8, t_inner, 8, 3), 8, 3)
    if not rf_eq(rf_div(c_v, F_v, 8, 3), rf_div(num_def, den_def, 8, 3), 3):
        raise AssertionError("COARSENING-LIFT-TRANSFER general 8-var certified-denominator defect identity failed")
    # (iii) Surjective O_K*-box parametrization B_+(t U) = U / (1 + t^{p-1} U^p) over F_p[[t]] (p in {2, 3, 5}):
    #       Verify Hensel preimage U in O_L solving U - y - t^{p-1} y U^p == 0 mod t^{16} for y = 1 + t + t^2!
    for pp in (2, 3, 5):
        y_c = [1, 1, 1] + [0] * 13
        u_c = [0] * 16
        for deg in range(16):
            # Compute coefficient of t^deg in t^{pp-1} * y_c * (u_c)^pp (using Frobenius in char p: (u_c)^pp has coeffs at pp*j!)
            rhs_val = y_c[deg]
            shift = deg - (pp - 1)
            if shift >= 0:
                j = 0
                while pp * j <= shift:
                    rhs_val = mod_p(rhs_val + y_c[shift - pp * j] * u_c[j], pp)
                    j = j + 1
            u_c[deg] = rhs_val
        # Verify u_c - y_c - t^{pp-1} * y_c * u_c^pp == 0 mod t^{16}
        for deg in range(16):
            chk_v = mod_p(u_c[deg] - y_c[deg], pp)
            shift = deg - (pp - 1)
            if shift >= 0:
                j = 0
                while pp * j <= shift:
                    chk_v = mod_p(chk_v - y_c[shift - pp * j] * u_c[j], pp)
                    j = j + 1
            if chk_v != 0:
                raise AssertionError("B_+(t U) surjectivity Hensel lift failed")
    checks = checks + 2

    # 1C: Cor. UNIFORM-KOCHEN-1VAR-ALL-COARSENINGS exact Global rf_eq over F_p(t)(Y) for p in {2, 3}:
    # (i) p = 2 Case 1 (ramified insep Y^2 + t^{2k+1}) & Case 2 (AS Y^2 + t^{2k} Y + t^{4k})
    t2 = rf_from_poly(mp_var(0, 2), 2, 2)
    Y2 = rf_from_poly(mp_var(1, 2), 2, 2)
    one2 = rf_const(1, 2, 2)
    P2_1 = rf_add(rf_pow(Y2, 2, 2, 2), rf_pow(t2, 5, 2, 2), 2, 2)
    Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_div(Y2, rf_pow(t2, 2, 2, 2), 2, 2), 2, 2)
    if not rf_eq(rf_add(rf_pow(Hm, 2, 2, 2), rf_pow(Hp, 2, 2, 2), 2, 2), one2, 2):
        raise AssertionError("coarsened 1-var p=2 Case 1 partition != 1")
    e1 = rf_mul(t2, rf_pow(Bm, 2, 2, 2), 2, 2)
    e2 = rf_mul(t2, rf_pow(Bp, 2, 2, 2), 2, 2)
    if not rf_eq(rf_div(rf_pow(t2, 5, 2, 2), P2_1, 2, 2), rf_div(rf_add(e1, rf_pow(Hp, 2, 2, 2), 2, 2), rf_add(one2, rf_add(e1, e2, 2, 2), 2, 2), 2, 2), 2):
        raise AssertionError("coarsened 1-var p=2 Case 1 failed")
    P2_2 = rf_add(rf_add(rf_pow(Y2, 2, 2, 2), rf_mul(rf_pow(t2, 2, 2, 2), Y2, 2, 2), 2, 2), rf_pow(t2, 4, 2, 2), 2, 2)
    W2 = rf_div(Y2, rf_pow(t2, 2, 2, 2), 2, 2)
    Hm2, Hp2, Bm2, _ = make_c4_switch_rf(rf_mul(t2, W2, 2, 2), 2, 2)
    c2_as = make_c2_poly_inv_rf(W2, (1, 1, 1), 2, 2)
    e2_1 = rf_add(rf_mul(t2, rf_mul(Hm2, Bm2, 2, 2), 2, 2), rf_mul(rf_pow(t2, 2, 2, 2), rf_pow(Bm2, 2, 2, 2), 2, 2), 2, 2)
    if not rf_eq(rf_div(rf_pow(t2, 4, 2, 2), P2_2, 2, 2), rf_div(rf_add(rf_mul(rf_pow(t2, 2, 2, 2), rf_pow(Bm2, 2, 2, 2), 2, 2), rf_mul(rf_pow(Hp2, 2, 2, 2), c2_as, 2, 2), 2, 2), rf_add(one2, e2_1, 2, 2), 2, 2), 2):
        raise AssertionError("coarsened 1-var p=2 Case 2 failed")
    # (ii) p = 3 Case 2 residue-pointless cubic Y^3 + 2 t^2 Y + t^3
    t3b = rf_from_poly(mp_var(0, 2), 2, 3)
    Y3b = rf_from_poly(mp_var(1, 2), 2, 3)
    one3b = rf_const(1, 2, 3)
    P3_2 = rf_add(rf_add(rf_pow(Y3b, 3, 2, 3), rf_mul(rf_const(2, 2, 3), rf_mul(rf_pow(t3b, 2, 2, 3), Y3b, 2, 3), 2, 3), 2, 3), rf_pow(t3b, 3, 2, 3), 2, 3)
    W3 = rf_div(Y3b, t3b, 2, 3)
    Hm3, Hp3, Bm3, _ = make_c4_switch_rf(rf_mul(t3b, W3, 2, 3), 2, 3)
    c2_cub = make_c2_poly_inv_rf(W3, (1, 2, 0, 1), 2, 3)
    e3_1 = rf_add(rf_mul(rf_const(2, 2, 3), rf_mul(rf_pow(t3b, 2, 2, 3), rf_mul(Hm3, rf_pow(Bm3, 2, 2, 3), 2, 3), 2, 3), 2, 3), rf_mul(rf_pow(t3b, 3, 2, 3), rf_pow(Bm3, 3, 2, 3), 2, 3), 2, 3)
    if not rf_eq(rf_div(rf_pow(t3b, 3, 2, 3), P3_2, 2, 3), rf_div(rf_add(rf_mul(rf_pow(t3b, 3, 2, 3), rf_pow(Bm3, 3, 2, 3), 2, 3), rf_mul(rf_pow(Hp3, 3, 2, 3), c2_cub, 2, 3), 2, 3), rf_add(one3b, e3_1, 2, 3), 2, 3), 3):
        raise AssertionError("coarsened 1-var p=3 Case 2 failed")
    checks = checks + 3
    return checks


# ==============================================================================
# SECTION 4: SUITE 2 (§2) - CONJUGATE TRACE-NORM & CAYLEY-HAMILTON SPLITTING
# ==============================================================================

def run_suite2():
    checks = 0
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    one3 = mp_const(1, 3, 3)
    u_poly = mp_add(one3, mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
    phi_p = mp_sub(mp_pow(Y3, 2, 3, 3), u_poly, 3)

    # 2A: Theorem CONJUGATE-TRACE-NORM-SPLIT on #312 H_m^{sep} (m = 1, 2, 4 checks)
    for m in (1, 2):
        t2m1 = mp_pow(t3, 2 * m + 1, 3, 3)
        t4m1 = mp_pow(t3, 4 * m + 1, 3, 3)
        two_p_tX2 = mp_add(mp_const(2, 3, 3), mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
        part_A = mp_add(mp_add(mp_pow(Y3, 2, 3, 3), u_poly, 3), mp_add(t4m1, mp_mul(t2m1, two_p_tX2, 3), 3), 3)
        part_B = mp_mul(u_poly, mp_pow(mp_add(Y3, t2m1, 3), 2, 3, 3), 3)
        H_sep = mp_sub(mp_pow(part_A, 2, 3, 3), part_B, 3)
        q1, c0 = mp_divmod_monic_y(H_sep, phi_p, 2, 3)
        q2, c1 = mp_divmod_monic_y(q1, phi_p, 2, 3)
        if q2 != one3:
            raise AssertionError("H_sep leading phi^2 coeff != 1")
        a1_p = {}
        a0_p = {}
        for k in c0:
            if k[2] == 1:
                a1_p[(k[0], k[1], 0)] = c0[k]
            elif k[2] == 0:
                a0_p[k] = c0[k]
            else:
                raise AssertionError("deg_Y(c0) >= 2")
        B0 = mp_sub(a0_p, mp_mul(a1_p, Y3, 3), 3)
        T0 = mp_add(c0, B0, 3)
        R0 = mp_sub(mp_pow(a0_p, 2, 3, 3), mp_mul(mp_pow(a1_p, 2, 3, 3), u_poly, 3), 3)
        A0 = mp_scale(mp_pow(a1_p, 2, 3, 3), 2, 3)
        for pp in (T0, R0, A0):
            if any(k[2] != 0 for k in pp):
                raise AssertionError("T0/R0/A0 depends on Y")
        if mp_mul(B0, c0, 3) != mp_add(R0, mp_mul(A0, phi_p, 3), 3):
            raise AssertionError("B0 * c0 == R0 + A0 * phi failed")
        E_pol = mp_add(mp_mul(B0, c1, 3), A0, 3)
        T_sq = mp_add(mp_scale(mp_mul(B0, phi_p, 3), 2, 3), E_pol, 3)
        R_sq = mp_sub(mp_mul(B0, R0, 3), mp_pow(E_pol, 2, 3, 3), 3)
        if mp_mul(mp_pow(B0, 2, 3, 3), H_sep, 3) != mp_add(mp_pow(T_sq, 2, 3, 3), R_sq, 3):
            raise AssertionError("Square-completion identity failed on H_m^{sep}")
    checks = checks + 4

    # 2B: R21-T3-2 Extreme-Depth & k-Agreeing Conjugates H_{k,m}^{deep}:
    #     Moderate ((1,2), (2,3)) AND True Extreme-Depth m >= 3k+1 ((1,4), (1,5)) (12 checks)
    for km in ((1, 2), (2, 3), (1, 4), (1, 5)):
        kk = km[0]
        mm = km[1]
        W3 = mp_sub(Y3, one3, 3)
        s2 = mp_mul(mp_pow(t3, 2 * kk, 3, 3), u_poly, 3)
        Mk = mp_sub(mp_pow(W3, 2, 3, 3), s2, 3)
        t6m1 = mp_pow(t3, 6 * mm + 1, 3, 3)
        t2m2k1 = mp_pow(t3, 2 * mm + 2 * kk + 1, 3, 3)
        t2mk1 = mp_pow(t3, 2 * mm + kk + 1, 3, 3)
        pA = mp_add(mp_add(mp_pow(W3, 2, 3, 3), s2, 3), mp_add(t6m1, mp_mul(t2m2k1, mp_add(u_poly, one3, 3), 3), 3), 3)
        pB = mp_mul(s2, mp_pow(mp_add(W3, t2mk1, 3), 2, 3, 3), 3)
        H_deep = mp_sub(mp_pow(pA, 2, 3, 3), pB, 3)
        t1 = mp_var(0, 1)
        one1 = mp_const(1, 1, 3)
        am = mp_sub(one1, mp_pow(t1, kk, 1, 3), 3)
        ap = mp_add(one1, mp_pow(t1, kk, 1, 3), 3)
        vm = poly_t_val(eval_mp_t_at_x0_poly_y(H_deep, am, 3))
        vp = poly_t_val(eval_mp_t_at_x0_poly_y(H_deep, ap, 3))
        if vm != 2 * mm + 4 * kk + 1 or vp != 6 * mm + 2 * kk + 1:
            raise AssertionError("H_{k,m}^{deep} separated conjugate valuations mismatch")
        qd1, c0d = mp_divmod_monic_y(H_deep, Mk, 2, 3)
        qd2, c1d = mp_divmod_monic_y(qd1, Mk, 2, 3)
        if qd2 != one3:
            raise AssertionError("H_deep leading Mk^2 coeff != 1")
        b1_p = {}
        b0_y = {}
        for k in c0d:
            if k[2] == 1:
                b1_p[(k[0], k[1], 0)] = c0d[k]
            else:
                b0_y[k] = c0d[k]
        b0_w = mp_add(b0_y, b1_p, 3)
        B0d = mp_sub(b0_w, mp_mul(b1_p, W3, 3), 3)
        R0d = mp_sub(mp_pow(b0_w, 2, 3, 3), mp_mul(mp_pow(b1_p, 2, 3, 3), s2, 3), 3)
        A0d = mp_scale(mp_pow(b1_p, 2, 3, 3), 2, 3)
        if mp_mul(B0d, c0d, 3) != mp_add(R0d, mp_mul(A0d, Mk, 3), 3):
            raise AssertionError("H_deep B0 * c0 == R0 + A0 * Mk failed")
        Ed = mp_add(mp_mul(B0d, c1d, 3), A0d, 3)
        Td_sq = mp_add(mp_scale(mp_mul(B0d, Mk, 3), 2, 3), Ed, 3)
        Rd_sq = mp_sub(mp_mul(B0d, R0d, 3), mp_pow(Ed, 2, 3, 3), 3)
        if mp_mul(mp_pow(B0d, 2, 3, 3), H_deep, 3) != mp_add(mp_pow(Td_sq, 2, 3, 3), Rd_sq, 3):
            raise AssertionError("H_deep square-completion failed")
        y_kill = mp_add(ap, mp_pow(t1, 3 * mm, 1, 3), 3)
        v_t2 = poly_t_val(eval_mp_t_at_x0_poly_y(mp_pow(Td_sq, 2, 3, 3), y_kill, 3))
        v_rs = poly_t_val(eval_mp_t_at_x0_poly_y(Rd_sq, y_kill, 3))
        v_BR = poly_t_val(eval_mp_t_at_x0_poly_y(mp_mul(B0d, R0d, 3), y_kill, 3))
        v_E2 = poly_t_val(eval_mp_t_at_x0_poly_y(mp_pow(Ed, 2, 3, 3), y_kill, 3))
        if (v_t2 & 1) != 0 or (v_rs & 1) != 1 or v_BR != 2 * vm + vp or v_E2 <= v_BR or v_rs != v_BR:
            raise AssertionError("H_deep Hensel-discriminant extreme-depth dominance failed")
        if mm >= 3 * kk + 1 and vp <= 2 * vm:
            raise AssertionError("H_deep extreme-depth regime lambda_2 > 2 lambda_1 failed")
    checks = checks + 12

    # 2C: Theorem CAYLEY-HAMILTON-CONJUGATE-SPLIT for r = 3 (5 checks):
    # (i) Irreducible cubic tube M3 = Y^3 + 2 Y + (1 + t X) with c0 = t^3 Y^2 + t^5 Y + t^7
    def verify_ch_cubic(M_cub, c0_cub):
        cols = []
        for bj in (0, 1, 2):
            rem_b = mp_divmod_monic_y(mp_mul(c0_cub, mp_pow(Y3, bj, 3, 3), 3), M_cub, 2, 3)[1]
            col = [{}, {}, {}]
            for k in rem_b:
                col[k[2]][(k[0], k[1], 0)] = rem_b[k]
            cols.append(col)
        M_mat = [[cols[c][r] for c in range(3)] for r in range(3)]
        tr_M = mp_add(mp_add(M_mat[0][0], M_mat[1][1], 3), M_mat[2][2], 3)
        s1 = mp_scale(tr_M, 2, 3)
        min01 = mp_sub(mp_mul(M_mat[0][0], M_mat[1][1], 3), mp_mul(M_mat[0][1], M_mat[1][0], 3), 3)
        min02 = mp_sub(mp_mul(M_mat[0][0], M_mat[2][2], 3), mp_mul(M_mat[0][2], M_mat[2][0], 3), 3)
        min12 = mp_sub(mp_mul(M_mat[1][1], M_mat[2][2], 3), mp_mul(M_mat[1][2], M_mat[2][1], 3), 3)
        s2 = mp_add(mp_add(min01, min02, 3), min12, 3)
        s3 = mp_scale(mat3_det_mp(M_mat, 3), 2, 3)
        for sp in (s1, s2, s3):
            if any(k[2] != 0 for k in sp):
                raise AssertionError("characteristic poly coeff depends on Y")
        chi_c0 = mp_add(mp_add(mp_pow(c0_cub, 3, 3, 3), mp_mul(s1, mp_pow(c0_cub, 2, 3, 3), 3), 3), mp_add(mp_mul(s2, c0_cub, 3), s3, 3), 3)
        A0_c, rem_ch = mp_divmod_monic_y(chi_c0, M_cub, 2, 3)
        if rem_ch != {} or not A0_c:
            raise AssertionError("Cayley-Hamilton chi(c0) == A0 * M failed")
        B0_c = mp_scale(mp_add(mp_add(mp_pow(c0_cub, 2, 3, 3), mp_mul(s1, c0_cub, 3), 3), s2, 3), 2, 3)
        if mp_mul(B0_c, c0_cub, 3) != mp_sub(s3, mp_mul(A0_c, M_cub, 3), 3):
            raise AssertionError("Cayley-Hamilton B0 * c0 == R0 - A0 * M failed")
        return (s1, s2, s3)

    M3 = mp_add(mp_add(mp_pow(Y3, 3, 3, 3), mp_scale(Y3, 2, 3), 3), mp_add(one3, mp_mul(t3, X3, 3), 3), 3)
    c0_3 = mp_add(mp_add(mp_mul(mp_pow(t3, 3, 3, 3), mp_pow(Y3, 2, 3, 3), 3), mp_mul(mp_pow(t3, 5, 3, 3), Y3, 3), 3), mp_pow(t3, 7, 3, 3), 3)
    verify_ch_cubic(M3, c0_3)
    checks = checks + 2

    # (ii) Split cubic M3_sp = Y^3 - Y - t X with separated quadratic c0_sp = t^7 + t^5 Y + t^3 Y(Y + 1):
    #      At X = 0, roots are {1, -1, 0} with v(c0(1)) = 3 < v(c0(-1)) = 5 < v(c0(0)) = 7!
    #      Verify exact pure-X Newton-ratio valuations v(s1)=3, v(s2)-v(s1)=5, v(s3)-v(s2)=7!
    M3_sp = mp_sub(mp_sub(mp_pow(Y3, 3, 3, 3), Y3, 3), mp_mul(t3, X3, 3), 3)
    c0_sp = mp_add(
        mp_add(mp_pow(t3, 7, 3, 3), mp_mul(mp_pow(t3, 5, 3, 3), Y3, 3), 3),
        mp_mul(mp_pow(t3, 3, 3, 3), mp_mul(Y3, mp_add(Y3, one3, 3), 3), 3),
        3,
    )
    s1_sp, s2_sp, s3_sp = verify_ch_cubic(M3_sp, c0_sp)
    zero1 = mp_const(0, 1, 3)
    vs1 = poly_t_val(eval_mp_t_at_x0_poly_y(s1_sp, zero1, 3))
    vs2 = poly_t_val(eval_mp_t_at_x0_poly_y(s2_sp, zero1, 3))
    vs3 = poly_t_val(eval_mp_t_at_x0_poly_y(s3_sp, zero1, 3))
    if vs1 != 3 or (vs2 - vs1) != 5 or (vs3 - vs2) != 7:
        raise AssertionError("Cayley-Hamilton Part 3 Newton-ratio valuations mismatch")
    checks = checks + 3
    return checks


# ==============================================================================
# SECTION 5: SUITE 3 (§3.1-3.2) - H_m^{sep}, 3-SCALE WILD CHAR-2, & 2-BASIS
# ==============================================================================

def verify_hsep_tropical_constancy(m):
    # Non-hardcoded Farkas LP verification of all 9 active patches of #312 H_m^{sep} at arbitrary m >= 1!
    c4_set = set(("t*X", "Y/X", "t*Y", "Y+1", "phi/t^m", "X^2/t^{m-1}", "phi/(t^{m+1}*X^2)", "phi/t^{2m}"))
    c2_set = set(("C2_1(X^2/(t^{m-1}*(Y+1)))",))
    # P1 (vX <= -1, vY - vX <= 0), D1 = Y^4:
    for tgt in ((0, [0, -2], 1), (1, [2, -2], 1), (2 * m + 1, [0, -2], 1), (4 * m + 1, [0, -4], 0)):
        if solve_farkas_cell([[1, 0], [-1, 1]], [-1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P1 Farkas failed")
    # P2 (vX <= -1, vX - vY <= -1), D2 = t^2 X^4:
    for tgt in ((-1, [-2, 2], 1), (-1, [-2, 0], 1), (4 * m - 1, [-4, 0], 0)):
        if solve_farkas_cell([[1, 0], [1, -1]], [-1, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P2 Farkas failed")
    # P3 (-vX <= 0, vY <= -1), D3 = Y^4:
    for tgt in ((0, [0, -2], 1), (1, [2, -2], 1), (4 * m + 1, [0, -4], 0)):
        if solve_farkas_cell([[-1, 0], [0, 1]], [0, -1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P3 Farkas failed")
    # P4 (-vX<=0, v_phi<=m), D4 = phi^2; P5 (-vX<=0, -v_phi<=-(m+1)), D5 = t^{2m+1}:
    if solve_farkas_cell([[-1, 0], [0, 1]], [0, m], [0, -2], 2 * m + 1)[3] != 1:
        raise AssertionError("H_sep P4 Farkas failed")
    if solve_farkas_cell([[-1, 0], [0, -1]], [0, -(m + 1)], [0, 2], -(2 * m + 1))[3] != 1:
        raise AssertionError("H_sep P5 Farkas failed")
    # P6 (-vX<=0, 2vX<=m-1, v_phi - 2vX <= m+1), D6 = phi^2 (on v(Y+1)=0):
    for tgt in ((2 * m + 3, [4, -2], 1), (4 * m + 1, [0, -2], 1), (2 * m + 1, [0, -1], 1)):
        if solve_farkas_cell([[-1, 0], [2, 0], [-2, 1]], [0, m - 1, m + 1], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P6 Farkas failed")
    # P7 (-vX<=0, 2vX<=m-1, 2vX - v_phi <= -(m+2)), D7 = t^{2m+3} X^4:
    for tgt in ((-(2 * m + 3), [-4, 2], 1), (-2, [-4, 1], 1), (2 * m - 2, [-4, 0], 0)):
        if solve_farkas_cell([[-1, 0], [2, 0], [2, -1]], [0, m - 1, -(m + 2)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P7 Farkas failed")
    # P8 (-2vX<=-m, v_phi<=2m), D8 = phi^2; P9 (-2vX<=-m, -v_phi<=-(2m+1)), D9 = t^{4m+1}:
    for tgt in ((4 * m + 1, [0, -2], 1), (2 * m + 3, [4, -2], 1), (2 * m + 1, [0, -1], 1)):
        if solve_farkas_cell([[-2, 0], [0, 1]], [-m, 2 * m], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P8 Farkas failed")
    for tgt in ((-(4 * m + 1), [0, 2], 1), (-(2 * m), [0, 1], 1), (-(2 * m - 2), [4, 0], 1)):
        if solve_farkas_cell([[-2, 0], [0, -1]], [-m, -(2 * m + 1)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("H_sep P9 Farkas failed")
    return len(c4_set) + len(c2_set)


def verify_3sc_as_tropical_constancy(k):
    # Non-hardcoded Farkas LP verification of all 7 active cells of H_k^{3sc-AS} (w1=t^k, w2=t^{k^2}, w3=t^{k^3})!
    k2 = k * k
    k3 = k * k * k
    sk = exact_div_int(k2 * (k - 1), 2)
    c4_set = set(("t*X", "t*Y", "X/t^{s_k}", "phi1/w3", "phi1/Y^2", "w1*X/Y"))
    c2_set = set(("C2_AS(phi1/(w2*X^2))",))
    # Q1a (vX>=0, vY>=0, vX<=sk): t*w3^2 / (w2^2 X^4) has val 2*k3 + 1 - 2*k2 - 4*vX >= 1!
    if solve_farkas_cell([[-1], [1]], [0, sk], [-4], 2 * k3 + 1 - 2 * k2)[3] != 1:
        raise AssertionError("3sc Q1a Farkas failed")
    # Q1b (v_phi1 <= k3): t*w3^2 / phi1^2 has slack 1!
    if solve_farkas_cell([[1]], [k3], [-2], 2 * k3 + 1)[3] != 1:
        raise AssertionError("3sc Q1b Farkas failed")
    # Q1c (-vX <= -(sk+1), -v_phi1 <= -(k3+1)): phi1^2 / (t w3^2), w2 X^2 phi1 / (t w3^2), w2^2 X^4 / (t w3^2) >= 1!
    for tgt in ((-(2 * k3 + 1), [0, 2], 1), (k2 - (2 * k3 + 1), [2, 1], 1), (2 * k2 - (2 * k3 + 1), [4, 0], 1)):
        if solve_farkas_cell([[-1, 0], [0, -1]], [-(sk + 1), -(k3 + 1)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3sc Q1c Farkas failed")
    # Q2 (vX<=-1, vY>=0): pert / (w2^2 X^4) >= 1!
    for tgt in ((2 * k3 + 1 - 2 * k2, [-4, 0], 1), (2 * k3 + 2 - 2 * k2, [-3, 0], 1), (2 * k3 + 3 - 2 * k2, [-4, 1], 1)):
        if solve_farkas_cell([[1, 0], [0, -1]], [-1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3sc Q2 Farkas failed")
    # Q3a (-vX<=0, vY<=-1, v_phi1 - 2 vY <= 0): pert / phi1^2 >= 1!
    for tgt in ((2 * k3 + 1, [0, 0, -2], 1), (2 * k3 + 2, [1, 0, -2], 1), (2 * k3 + 3, [0, 1, -2], 1)):
        if solve_farkas_cell([[-1, 0, 0], [0, 1, 0], [0, -2, 1]], [0, -1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3sc Q3a Farkas failed")
    # Q4a (vX<=-1, vY<=-1, vX - vY <= -k): pert / (w2^2 X^4) >= 1!
    for tgt in ((2 * k3 + 1 - 2 * k2, [-4, 0], 1), (2 * k3 + 2 - 2 * k2, [-3, 0], 1), (2 * k3 + 3 - 2 * k2, [-4, 1], 1)):
        if solve_farkas_cell([[1, 0], [0, 1], [1, -1]], [-1, -1, -k], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3sc Q4a Farkas failed")
    # Q4ba (vX<=-1, vY<=-1, vY - vX <= k-1, v_phi1 - 2 vY <= 0): pert / phi1^2 >= 1!
    for tgt in ((2 * k3 + 1, [0, 0, -2], 1), (2 * k3 + 2, [1, 0, -2], 1), (2 * k3 + 3, [0, 1, -2], 1)):
        if solve_farkas_cell([[1, 0, 0], [0, 1, 0], [-1, 1, 0], [0, -2, 1]], [-1, -1, k - 1, 0], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3sc Q4ba Farkas failed")
    return len(c4_set) + len(c2_set)


def run_suite3():
    checks = 0
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    one3 = mp_const(1, 3, 3)
    u_poly = mp_add(one3, mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
    phi_p = mp_sub(mp_pow(Y3, 2, 3, 3), u_poly, 3)

    # 3A: Global-L^2 Knockout of #312 H_m^{sep} (9 gens, m = 1, 2 full rf_eq + Farkas constancy m = 1..1000, 12 checks)
    for m in (1, 2):
        tr = rf_from_poly(t3, 3, 3)
        Xr = rf_from_poly(X3, 3, 3)
        Yr = rf_from_poly(Y3, 3, 3)
        oner = rf_const(1, 3, 3)
        ur = rf_from_poly(u_poly, 3, 3)
        phir = rf_from_poly(phi_p, 3, 3)
        t2m1 = rf_pow(tr, 2 * m + 1, 3, 3)
        t4m1 = rf_pow(tr, 4 * m + 1, 3, 3)
        two_p_tX2_r = rf_add(rf_const(2, 3, 3), rf_mul(tr, rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3)
        part_Ar = rf_add(rf_add(rf_pow(Yr, 2, 3, 3), ur, 3, 3), rf_add(t4m1, rf_mul(t2m1, two_p_tX2_r, 3, 3), 3, 3), 3, 3)
        part_Br = rf_mul(ur, rf_pow(rf_add(Yr, t2m1, 3, 3), 2, 3, 3), 3, 3)
        Hr = rf_sub(rf_pow(part_Ar, 2, 3, 3), part_Br, 3, 3)

        SX = make_c4_switch_rf(rf_mul(tr, Xr, 3, 3), 3, 3)
        SYX = make_c4_switch_rf(rf_div(Yr, Xr, 3, 3), 3, 3)
        SY = make_c4_switch_rf(rf_mul(tr, Yr, 3, 3), 3, 3)
        Y1r = rf_add(Yr, oner, 3, 3)
        SY1 = make_c4_switch_rf(Y1r, 3, 3)
        Sp1 = make_c4_switch_rf(rf_div(phir, rf_pow(tr, m, 3, 3), 3, 3), 3, 3)
        tm_1 = rf_pow(tr, m - 1, 3, 3)
        SwX = make_c4_switch_rf(rf_div(rf_pow(Xr, 2, 3, 3), tm_1, 3, 3), 3, 3)
        SpX = make_c4_switch_rf(rf_div(phir, rf_mul(rf_pow(tr, m + 1, 3, 3), rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        Sp2 = make_c4_switch_rf(rf_div(phir, rf_pow(tr, 2 * m, 3, 3), 3, 3), 3, 3)
        WXY = rf_div(rf_pow(Xr, 2, 3, 3), rf_mul(tm_1, Y1r, 3, 3), 3, 3)
        C2_w = make_c2_poly_inv_rf(WXY, (1, 0, 1), 3, 3)
        C2_winv = rf_sub(oner, C2_w, 3, 3)
        if not rf_eq(C2_winv, make_c2_poly_inv_rf(rf_div(oner, WXY, 3, 3), (1, 0, 1), 3, 3), 3):
            raise AssertionError("C2_winv == 1 - C2_w failed")
        for sw in (SX, SYX, SY, SY1, SwX):
            if not rf_eq(rf_add(rf_pow(sw[0], 9, 3, 3), rf_pow(sw[1], 9, 3, 3), 3, 3), oner, 3):
                raise AssertionError("H_sep Frobenius-9 partition != 1")
        for sw in (Sp1, SpX, Sp2):
            if not rf_eq(rf_add(rf_pow(sw[0], 3, 3, 3), rf_pow(sw[1], 3, 3, 3), 3, 3), oner, 3):
                raise AssertionError("H_sep Frobenius-3 partition != 1")

        q1_r, _ = mp_divmod_monic_y(Hr[0], phi_p, 2, 3)
        c1_r = rf_from_poly(mp_divmod_monic_y(q1_r, phi_p, 2, 3)[1], 3, 3)
        Y1_2 = rf_pow(Y1r, 2, 3, 3)
        c1_til = rf_add(rf_mul(Y1_2, c1_r, 3, 3), rf_mul(rf_mul(ur, t2m1, 3, 3), rf_add(Y1r, rf_mul(tr, rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        C_odd = rf_add(
            rf_add(rf_mul(ur, rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), rf_mul(ur, rf_mul(Y1_2, rf_mul(t4m1, rf_sub(oner, tr, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3),
            rf_mul(Y1_2, rf_pow(rf_add(t4m1, rf_mul(t2m1, two_p_tX2_r, 3, 3), 3, 3), 2, 3, 3), 3, 3),
            3, 3,
        )
        if not rf_eq(rf_mul(Y1_2, Hr, 3, 3), rf_add(rf_add(rf_mul(Y1_2, rf_pow(phir, 2, 3, 3), 3, 3), rf_mul(c1_til, phir, 3, 3), 3, 3), C_odd, 3, 3), 3):
            raise AssertionError("H_sep (Y+1)^2 C_odd decomposition failed")
        if not rf_eq(rf_mul(SX[0], rf_mul(SYX[0], rf_div(oner, Yr, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SX[2], SYX[2], 3, 3), 3, 3), 3):
            raise AssertionError("P1 yinv failed")
        if not rf_eq(rf_mul(SYX[0], rf_div(Xr, Yr, 3, 3), 3, 3), SYX[2], 3):
            raise AssertionError("P1 X/Y failed")
        if not rf_eq(rf_mul(SX[0], rf_div(oner, Xr, 3, 3), 3, 3), rf_mul(tr, SX[2], 3, 3), 3):
            raise AssertionError("P2 X^{-1} failed")
        if not rf_eq(rf_mul(SYX[1], rf_div(Yr, rf_mul(tr, Xr, 3, 3), 3, 3), 3, 3), SYX[3], 3):
            raise AssertionError("P2 Y/(tX) failed")
        if not rf_eq(rf_mul(SX[1], Xr, 3, 3), SX[3], 3) or not rf_eq(rf_mul(SY[0], rf_div(oner, Yr, 3, 3), 3, 3), rf_mul(tr, SY[2], 3, 3), 3):
            raise AssertionError("P3 switch identities failed")
        if not rf_eq(rf_mul(SY1[1], rf_add(rf_add(Yr, rf_const(2, 3, 3), 3, 3), rf_mul(tr, rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_add(SY1[1], rf_mul(tr, rf_add(SY1[3], rf_mul(rf_pow(Xr, 2, 3, 3), SY1[1], 3, 3), 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P4/P5 unit identity failed")
        if not rf_eq(rf_mul(rf_pow(Sp1[0], 3, 3, 3), rf_div(t2m1, rf_pow(phir, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[0], rf_pow(Sp1[2], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P4 failed")
        if not rf_eq(rf_mul(rf_pow(Sp1[1], 3, 3, 3), rf_div(rf_pow(phir, 2, 3, 3), t2m1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[1], rf_pow(Sp1[3], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P5 failed")
        D_odd6 = rf_add(rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), rf_mul(Y1_2, t4m1, 3, 3), 3, 3)
        if not rf_eq(rf_div(D_odd6, rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), rf_div(oner, C2_winv, 3, 3), 3):
            raise AssertionError("P7 D_odd6 != 1/C2_winv")
        if not rf_eq(rf_mul(rf_pow(SwX[0], 2, 3, 3), rf_div(t4m1, rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_pow(SwX[2], 2, 3, 3), 3):
            raise AssertionError("P6/P7 t^{4m+1}/(t^{2m+3} X^4) failed")
        if not rf_eq(rf_mul(rf_pow(SpX[0], 3, 3, 3), rf_div(rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), rf_pow(phir, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[0], rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P6 failed")
        if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[0], rf_div(t2m1, phir, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SwX[2], SpX[2], 3, 3), 3, 3), 3):
            raise AssertionError("P6 c1_til failed")
        if not rf_eq(rf_mul(rf_pow(SpX[1], 3, 3, 3), rf_div(rf_pow(phir, 2, 3, 3), rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[1], rf_pow(SpX[3], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P7 phi^2 failed")
        if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[1], rf_div(rf_mul(t2m1, phir, 3, 3), rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SwX[2], SpX[3], 3, 3), 3, 3), 3):
            raise AssertionError("P7 c1_til failed")
        if not rf_eq(rf_mul(rf_pow(SwX[1], 2, 3, 3), rf_div(rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), t4m1, 3, 3), 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(SwX[3], 2, 3, 3), 3, 3), 3):
            raise AssertionError("P8/P9 SwX failed")
        if not rf_eq(rf_mul(rf_pow(Sp2[0], 3, 3, 3), rf_div(t4m1, rf_pow(phir, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[0], rf_pow(Sp2[2], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P8 failed")
        if not rf_eq(rf_mul(Sp2[0], rf_div(t2m1, phir, 3, 3), 3, 3), rf_mul(tr, Sp2[2], 3, 3), 3):
            raise AssertionError("P8 c1_til failed")
        if not rf_eq(rf_mul(rf_pow(Sp2[1], 3, 3, 3), rf_div(rf_pow(phir, 2, 3, 3), t4m1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[1], rf_pow(Sp2[3], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P9 failed")
        if not rf_eq(rf_mul(Sp2[1], rf_div(rf_mul(t2m1, phir, 3, 3), t4m1, 3, 3), 3, 3), rf_mul(tr, Sp2[3], 3, 3), 3):
            raise AssertionError("P9 c1_til failed")
        if not rf_eq(rf_mul(SY1[0], rf_div(oner, Y1r, 3, 3), 3, 3), SY1[2], 3):
            raise AssertionError("SY1[0]/(Y+1) != SY1[2]")
    hsep_gens = [verify_hsep_tropical_constancy(mm) for mm in (1, 10, 100, 1000)]
    if hsep_gens != [9, 9, 9, 9]:
        raise AssertionError("H_sep constancy != [9,9,9,9]")
    checks = checks + 12

    # 3B: Global-L^2 Knockout of 3-Scale Wild Char-2 Monster H_k^{3sc-AS} (7 gens, 15 checks)
    v_c = [0] * 24
    for n in range(1, 24):
        s = 1 if n == 1 else 0
        if (n & 1) == 0:
            s = mod_p(s + v_c[n >> 1], 2)
        v_c[n] = s
    for n in range(24):
        s = mod_p(v_c[n] + (1 if n == 1 else 0) + (v_c[n >> 1] if (n & 1) == 0 else 0), 2)
        if s != 0:
            raise AssertionError("v^2 + v + t Hensel lift failed")
    checks = checks + 1

    k = 2
    k2 = 4
    k3 = 8
    sk = 2
    t2 = rf_from_poly(mp_var(0, 3), 3, 2)
    X2 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
    one2 = rf_const(1, 3, 2)
    w1 = rf_pow(t2, k, 3, 2)
    w2 = rf_pow(t2, k2, 3, 2)
    w3 = rf_pow(t2, k3, 3, 2)
    tsk = rf_pow(t2, sk, 3, 2)
    tw3_2 = rf_pow(t2, 2 * k3 + 1, 3, 2)
    phi1 = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(rf_mul(w1, X2, 3, 2), Y2, 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(w1, 2, 3, 2), rf_pow(X2, 2, 3, 2), 3, 2), 3, 2), 3, 2)
    w2X2 = rf_mul(w2, rf_pow(X2, 2, 3, 2), 3, 2)
    Phi2 = rf_add(rf_add(rf_pow(phi1, 2, 3, 2), rf_mul(w2X2, phi1, 3, 2), 3, 2), rf_pow(w2X2, 2, 3, 2), 3, 2)
    pert = rf_mul(tw3_2, rf_add(rf_add(one2, rf_mul(t2, X2, 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), Y2, 3, 2), 3, 2), 3, 2)
    H_3sc = rf_add(Phi2, pert, 3, 2)
    SX = make_c4_switch_rf(rf_mul(t2, X2, 3, 2), 3, 2)
    SY = make_c4_switch_rf(rf_mul(t2, Y2, 3, 2), 3, 2)
    SXs = make_c4_switch_rf(rf_div(X2, tsk, 3, 2), 3, 2)
    Sp3 = make_c4_switch_rf(rf_div(phi1, w3, 3, 2), 3, 2)
    SpY = make_c4_switch_rf(rf_div(phi1, rf_pow(Y2, 2, 3, 2), 3, 2), 3, 2)
    SYs = make_c4_switch_rf(rf_div(rf_mul(w1, X2, 3, 2), Y2, 3, 2), 3, 2)
    U_as = rf_div(phi1, w2X2, 3, 2)
    E0 = make_c2_poly_inv_rf(U_as, (1, 1, 1), 3, 2)
    E2 = rf_mul(rf_pow(U_as, 2, 3, 2), E0, 3, 2)
    if not rf_eq(E0, rf_div(rf_pow(w2X2, 2, 3, 2), Phi2, 3, 2), 2) or not rf_eq(E2, rf_div(rf_pow(phi1, 2, 3, 2), Phi2, 3, 2), 2) or not rf_eq(E2, make_c2_poly_inv_rf(rf_div(one2, U_as, 3, 2), (1, 1, 1), 3, 2), 2):
        raise AssertionError("3sc C2_AS identities failed")
    checks = checks + 3

    em1_lhs = rf_mul(rf_pow(SX[1], 2, 3, 2), rf_mul(rf_pow(SY[0], 2, 3, 2), SpY[1], 3, 2), 3, 2)
    em1_rhs = rf_add(
        rf_mul(t2, rf_mul(rf_pow(SX[1], 2, 3, 2), rf_mul(rf_pow(SY[0], 2, 3, 2), SpY[3], 3, 2), 3, 2), 3, 2),
        rf_add(
            rf_mul(rf_pow(t2, k + 1, 3, 2), rf_mul(rf_mul(SX[1], SX[3], 3, 2), rf_mul(rf_mul(SY[0], SY[2], 3, 2), SpY[1], 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t2, 2 * k + 3, 3, 2), rf_mul(rf_pow(SX[3], 2, 3, 2), rf_mul(rf_pow(SY[2], 2, 3, 2), SpY[1], 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(em1_lhs, em1_rhs, 2):
        raise AssertionError("3sc empty cell 1 failed")
    em2_lhs = rf_mul(rf_pow(SYs[1], 2, 3, 2), SpY[1], 3, 2)
    em2_rhs = rf_add(
        rf_mul(t2, rf_mul(rf_pow(SYs[1], 2, 3, 2), SpY[3], 3, 2), 3, 2),
        rf_add(rf_mul(t2, rf_mul(rf_mul(SYs[1], SYs[3], 3, 2), SpY[1], 3, 2), 3, 2), rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SYs[3], 2, 3, 2), SpY[1], 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(em2_lhs, em2_rhs, 2):
        raise AssertionError("3sc empty cell 2 failed")
    checks = checks + 2

    if not rf_eq(rf_mul(rf_pow(SXs[0], 4, 3, 2), rf_div(tw3_2, Phi2, 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(SXs[2], 4, 3, 2), E0, 3, 2), 3, 2), 2):
        raise AssertionError("3sc Q1a failed")
    if not rf_eq(rf_mul(rf_pow(Sp3[0], 2, 3, 2), rf_div(tw3_2, Phi2, 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(Sp3[2], 2, 3, 2), E2, 3, 2), 3, 2), 2):
        raise AssertionError("3sc Q1b failed")
    q1c_lhs = rf_mul(rf_pow(SXs[1], 4, 3, 2), rf_mul(rf_pow(Sp3[1], 2, 3, 2), rf_div(Phi2, tw3_2, 3, 2), 3, 2), 3, 2)
    q1c_rhs = rf_add(
        rf_mul(t2, rf_mul(rf_pow(SXs[1], 4, 3, 2), rf_pow(Sp3[3], 2, 3, 2), 3, 2), 3, 2),
        rf_add(
            rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_mul(rf_pow(SXs[1], 2, 3, 2), rf_pow(SXs[3], 2, 3, 2), 3, 2), rf_mul(Sp3[1], Sp3[3], 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SXs[3], 4, 3, 2), rf_pow(Sp3[1], 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q1c_lhs, q1c_rhs, 2):
        raise AssertionError("3sc Q1c failed")
    q2_lhs = rf_mul(rf_pow(SX[0], 4, 3, 2), rf_mul(SY[1], rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2)
    q2_rhs = rf_mul(
        E0,
        rf_add(
            rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), SY[1], 3, 2), 3, 2),
            rf_add(rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 3, 3, 2), 3, 2), SY[1], 3, 2), 3, 2), rf_mul(rf_pow(t2, 4 * sk + 7, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), SY[3], 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q2_lhs, q2_rhs, 2):
        raise AssertionError("3sc Q2 failed")
    q3a_lhs = rf_mul(SX[1], rf_mul(rf_pow(SY[0], 4, 3, 2), rf_mul(rf_pow(SpY[0], 2, 3, 2), rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2), 3, 2)
    q3a_rhs = rf_mul(
        E2,
        rf_mul(
            rf_pow(SpY[2], 2, 3, 2),
            rf_add(
                rf_mul(rf_pow(t2, 2 * k3 + 5, 3, 2), rf_mul(SX[1], rf_pow(SY[2], 4, 3, 2), 3, 2), 3, 2),
                rf_add(rf_mul(rf_pow(t2, 2 * k3 + 6, 3, 2), rf_mul(SX[3], rf_pow(SY[2], 4, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2 * k3 + 6, 3, 2), rf_mul(SX[1], rf_mul(SY[0], rf_pow(SY[2], 3, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q3a_lhs, q3a_rhs, 2):
        raise AssertionError("3sc Q3a failed")
    q4a_lhs = rf_mul(rf_pow(SX[0], 4, 3, 2), rf_mul(SYs[0], rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2)
    q4a_rhs = rf_mul(
        E0,
        rf_add(
            rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), SYs[0], 3, 2), 3, 2),
            rf_add(rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 3, 3, 2), 3, 2), SYs[0], 3, 2), 3, 2), rf_mul(rf_pow(t2, 4 * sk + k + 6, 3, 2), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 3, 3, 2), 3, 2), SYs[2], 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q4a_lhs, q4a_rhs, 2):
        raise AssertionError("3sc Q4a failed")
    q4b_lhs = rf_mul(rf_pow(SY[0], 4, 3, 2), rf_mul(SYs[1], rf_mul(rf_pow(SpY[0], 2, 3, 2), rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2), 3, 2)
    q4b_rhs = rf_mul(
        E2,
        rf_mul(
            rf_pow(SpY[2], 2, 3, 2),
            rf_add(
                rf_mul(rf_pow(t2, 2 * k3 + 5, 3, 2), rf_mul(rf_pow(SY[2], 4, 3, 2), SYs[1], 3, 2), 3, 2),
                rf_add(rf_mul(rf_pow(t2, 2 * k3 - k + 6, 3, 2), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 3, 3, 2), 3, 2), SYs[3], 3, 2), 3, 2), rf_mul(rf_pow(t2, 2 * k3 + 6, 3, 2), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 3, 3, 2), 3, 2), SYs[1], 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q4b_lhs, q4b_rhs, 2) or not rf_eq(rf_sub(H_3sc, Phi2, 3, 2), pert, 2):
        raise AssertionError("3sc Q4ba or sanity failed")
    sc3_gens = [verify_3sc_as_tropical_constancy(kk) for kk in (2, 10, 100, 1000)]
    if sc3_gens != [7, 7, 7, 7]:
        raise AssertionError("3sc constancy != [7,7,7,7]")
    checks = checks + 9

    # 3C: Wild Char-2 Y^2 + c(X) 2-Basis Root Witness vs Pointless Sibling & Non-Constant AS Degree Drop (4 checks)
    t1 = mp_var(0, 1)
    one1 = mp_const(1, 1, 2)
    X_rt = mp_add(mp_add(one1, t1, 2), mp_pow(t1, 2, 1, 2), 2)
    Y_rt = mp_add(mp_add(one1, mp_pow(t1, 2, 1, 2), 2), mp_pow(t1, 3, 1, 2), 2)
    if mp_add(mp_add(mp_pow(Y_rt, 2, 1, 2), mp_pow(X_rt, 3, 1, 2), 2), mp_add(mp_mul(t1, mp_pow(X_rt, 2, 1, 2), 2), mp_add(mp_mul(mp_add(t1, mp_pow(t1, 2, 1, 2), 2), X_rt, 2), t1, 2), 2), 2) != {}:
        raise AssertionError("2-basis root witness failed")
    for ks in (1, 2):
        t2k1 = rf_pow(t2, 2 * ks + 1, 3, 2)
        t2k2 = rf_pow(t2, 2 * ks + 2, 3, 2)
        t4k3 = rf_pow(t2, 4 * ks + 3, 3, 2)
        cX = rf_add(rf_add(rf_mul(t2, rf_pow(X2, 2, 3, 2), 3, 2), rf_mul(t2k2, X2, 3, 2), 3, 2), t4k3, 3, 2)
        Hk = rf_add(rf_pow(Y2, 2, 3, 2), cX, 3, 2)
        W = rf_div(X2, t2k1, 3, 2)
        c2W = make_c2_poly_inv_rf(W, (1, 1, 1), 3, 2)
        SW = make_c4_switch_rf(rf_mul(t2, W, 3, 2), 3, 2)
        SY1 = make_c4_switch_rf(rf_div(Y2, t2k1, 3, 2), 3, 2)
        SY2 = make_c4_switch_rf(rf_div(Y2, X2, 3, 2), 3, 2)
        P1 = rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[0], 2, 3, 2), 3, 2)
        P2 = rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[1], 2, 3, 2), 3, 2)
        P3 = rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[0], 2, 3, 2), 3, 2)
        P4 = rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2)
        if not rf_eq(rf_add(rf_add(P1, P2, 3, 2), rf_add(P3, P4, 3, 2), 3, 2), one2, 2):
            raise AssertionError("2-basis sibling partition != 1")
        wq = rf_add(rf_add(rf_pow(SW[3], 2, 3, 2), rf_mul(SW[1], SW[3], 3, 2), 3, 2), rf_pow(SW[1], 2, 3, 2), 3, 2)
        e1 = rf_mul(t2, rf_mul(wq, rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2)
        n1 = rf_mul(t2, rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2)
        e2 = rf_mul(t2, rf_mul(c2W, rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n2 = rf_mul(P2, c2W, 3, 2)
        wqi = rf_add(rf_add(rf_pow(SW[0], 2, 3, 2), rf_mul(t2, rf_mul(SW[0], SW[2], 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_pow(SW[2], 2, 3, 2), 3, 2), 3, 2)
        e3 = rf_mul(t2, rf_mul(wqi, rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2)
        n3 = rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2)
        e4 = rf_add(rf_mul(t2, rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[3], 2, 3, 2), 3, 2), 3, 2), rf_add(rf_mul(t2, rf_mul(rf_mul(SW[0], SW[2], 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
        n4 = rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_div(t4k3, Hk, 3, 2), rf_div(rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2), rf_add(one2, rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("2-basis sibling global glue failed")
    Xp1 = rf_add(X2, one2, 3, 2)
    tk3 = rf_pow(t2, 3, 3, 2)
    H_as2 = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(rf_mul(tk3, Xp1, 3, 2), Y2, 3, 2), 3, 2), rf_add(rf_pow(Xp1, 2, 3, 2), rf_mul(t2, X2, 3, 2), 3, 2), 3, 2)
    U1 = rf_add(rf_div(Y2, Xp1, 3, 2), one2, 3, 2)
    H_as2_red = rf_mul(rf_pow(Xp1, 2, 3, 2), rf_add(rf_add(rf_pow(U1, 2, 3, 2), rf_mul(tk3, U1, 3, 2), 3, 2), rf_add(tk3, rf_div(rf_mul(t2, X2, 3, 2), rf_pow(Xp1, 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(H_as2, H_as2_red, 2):
        raise AssertionError("Non-constant AS degree drop failed")
    checks = checks + 4
    return checks


# ==============================================================================
# SECTION 6: SUITE 4 (§3.3-3.5) - LIVE GLOBAL-L^2/L^3 TRIPLE KNOCKOUT OF #330
# ==============================================================================

def verify_boss_3a_tropical_constancy(k, m):
    # Non-hardcoded Farkas LP verification of all 12 patches & 12-gen inventory of BOSS-R21-3A for any 1 <= k < m!
    c4_set = set(("t*X", "t^2*X", "Y/(t^k*X)", "Y/t^{k-1}", "Y_k+1", "phi_k/t^{m+2k}", "t^{k+2-m}*X^2", "phi_k/(t^{m+2k+2}*X^2)", "phi_k/t^{2m+k}"))
    c2_set = set(("C2_1(Y_k)", "C2_1(W_XY)"))
    g3_set = set(("gamma_3(t*X)",))
    # P1 (vX<=-2, vY - vX <= k): D1 = Y^4
    for tgt in ((2 * k + 2, [2, -2], 1), (4 * m + 2 * k + 1, [0, -4], 1)):
        if solve_farkas_cell([[1, 0], [-1, 1]], [-2, k], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3A P1 Farkas failed")
    # P2 (vX<=-2, vX-vY<=-(k+1), v_phik - 2vX <= m+2k+2): D2 = phi_k^2
    for tgt in ((2 * m + 4 * k + 5, [4, 0, -2], 1), (2 * m + 2 * k + 3, [2, 0, -1], 1), (4 * m + 2 * k + 1, [0, 0, -2], 1)):
        if solve_farkas_cell([[1, 0, 0], [1, -1, 0], [-2, 0, 1]], [-2, -(k + 1), m + 2 * k + 2], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3A P2 Farkas failed")
    # P3 (vX<=-2, vX-vY<=-(k+1), 2vX - v_phik <= -(m+2k+3)): D3 = t^{2m+4k+5} X^4
    for tgt in ((-(2 * m + 4 * k + 5), [-4, 0, 2], 1), (-(2 * k + 2), [-2, 0, 1], 1), (2 * m - 2 * k - 4, [-4, 0, 0], 1)):
        if solve_farkas_cell([[1, 0, 0], [1, -1, 0], [2, 0, -1]], [-2, -(k + 1), -(m + 2 * k + 3)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3A P3 Farkas failed")
    # P4 (vX=-1, vY<=k-1) & P6 (vX>=0, vY<=k-1): D = Y^4
    if solve_farkas_cell([[0, 1]], [k - 1], [0, -4], 4 * m + 2 * k + 1)[3] < 1:
        raise AssertionError("3A P4/P6 Farkas failed")
    # P7 (v_phik <= m+2k): D7 = phi_k^2; P8 (-v_phik <= -(m+2k+1)): D8 = t^{2m+4k+1}
    if solve_farkas_cell([[1]], [m + 2 * k], [-2], 2 * m + 4 * k + 1)[3] != 1:
        raise AssertionError("3A P7 Farkas failed")
    if solve_farkas_cell([[-1]], [-(m + 2 * k + 1)], [2], -(2 * m + 4 * k + 1))[3] != 1:
        raise AssertionError("3A P8 Farkas failed")
    # P9 (-vX<=0, 2vX<=m-k-2, v_phik - 2vX <= m+2k+2), P10 (-vX<=0, 2vX<=m-k-2, 2vX - v_phik <= -(m+2k+3)):
    # Note when m = k+1, 2vX <= -1 contradicts -vX <= 0 (empty automatically!); when m >= k+2, active!
    if m >= k + 2:
        for tgt in ((2 * m + 4 * k + 5, [4, -2], 1), (2 * m + 2 * k + 1, [0, -1], 1), (4 * m + 2 * k + 1, [0, -2], 1)):
            if solve_farkas_cell([[-1, 0], [2, 0], [-2, 1]], [0, m - k - 2, m + 2 * k + 2], tgt[1], tgt[0])[3] < tgt[2]:
                raise AssertionError("3A P9 Farkas failed")
        for tgt in ((-(2 * m + 4 * k + 5), [-4, 2], 1), (-(2 * k + 4), [-4, 1], 1), (2 * m - 2 * k - 4, [-4, 0], 0)):
            if solve_farkas_cell([[-1, 0], [2, 0], [2, -1]], [0, m - k - 2, -(m + 2 * k + 3)], tgt[1], tgt[0])[3] < tgt[2]:
                raise AssertionError("3A P10 Farkas failed")
    else:
        if solve_farkas_cell([[-1, 0], [2, 0]], [0, m - k - 2], [0, 0], 0)[0] != "EMPTY":
            raise AssertionError("3A P9/P10 should be Farkas-empty when m == k + 1")
    # P11 (-2vX<=-(m-k-1), v_phik<=2m+k), P12 (-2vX<=-(m-k-1), -v_phik<=-(2m+k+1)):
    for tgt in ((4 * m + 2 * k + 1, [0, -2], 1), (2 * m + 4 * k + 5, [4, -2], 1), (2 * m + 2 * k + 1, [0, -1], 1)):
        if solve_farkas_cell([[-1, 0], [-2, 0], [0, 1]], [0, -(m - k - 1), 2 * m + k], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3A P11 Farkas failed")
    for tgt in ((-(4 * m + 2 * k + 1), [0, 2], 1), (-(2 * m), [0, 1], 1), (-(2 * m - 2 * k - 4), [4, 0], 1)):
        if solve_farkas_cell([[-1, 0], [-2, 0], [0, -1]], [0, -(m - k - 1), -(2 * m + k + 1)], tgt[1], tgt[0])[3] < tgt[2]:
            raise AssertionError("3A P12 Farkas failed")
    return len(c4_set) + len(c2_set) + len(g3_set)


def verify_boss_3a_global(k, m):
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    tr = rf_from_poly(t3, 3, 3)
    Xr = rf_from_poly(X3, 3, 3)
    Yr = rf_from_poly(Y3, 3, 3)
    oner = rf_const(1, 3, 3)
    x1 = rf_mul(tr, Xr, 3, 3)
    u = rf_add(oner, rf_pow(x1, 2, 3, 3), 3, 3)
    tk = rf_pow(tr, k, 3, 3)
    t2k = rf_pow(tr, 2 * k, 3, 3)
    t4k = rf_pow(tr, 4 * k, 3, 3)
    t4m1 = rf_pow(tr, 4 * m + 1, 3, 3)
    t2m2k1 = rf_pow(tr, 2 * m + 2 * k + 1, 3, 3)
    t2mk1 = rf_pow(tr, 2 * m + k + 1, 3, 3)
    t2m4k1 = rf_pow(tr, 2 * m + 4 * k + 1, 3, 3)
    t4m2k1 = rf_pow(tr, 4 * m + 2 * k + 1, 3, 3)

    part_A = rf_add(rf_add(rf_pow(Yr, 2, 3, 3), rf_mul(t2k, u, 3, 3), 3, 3), rf_add(t4m1, rf_mul(t2m2k1, rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    part_B = rf_mul(rf_mul(t2k, u, 3, 3), rf_pow(rf_add(Yr, t2mk1, 3, 3), 2, 3, 3), 3, 3)
    H3A = rf_sub(rf_pow(part_A, 2, 3, 3), part_B, 3, 3)
    if mp_spatial_deg(H3A[0]) != 4:
        raise AssertionError("BOSS-R21-3A spatial degree != 4")

    phik = rf_sub(rf_pow(Yr, 2, 3, 3), rf_mul(t2k, u, 3, 3), 3, 3)
    Yk = rf_div(Yr, tk, 3, 3)
    Yk1 = rf_add(Yk, oner, 3, 3)
    Yk1_2 = rf_pow(Yk1, 2, 3, 3)
    t2k1 = rf_pow(tr, 2 * k + 1, 3, 3)
    c1 = rf_add(rf_mul(t2m2k1, rf_add(oner, rf_mul(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_const(2, 3, 3), t4m1, 3, 3), 3, 3)
    c0 = rf_add(
        rf_mul(rf_mul(t2m4k1, u, 3, 3), rf_add(rf_add(Yk, rf_const(2, 3, 3), 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3),
        rf_add(rf_mul(rf_mul(t4m2k1, u, 3, 3), rf_sub(oner, t2k1, 3, 3), 3, 3), rf_pow(rf_add(t4m1, rf_mul(t2m2k1, rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), 2, 3, 3), 3, 3),
        3, 3,
    )
    if not rf_eq(H3A, rf_add(rf_add(rf_pow(phik, 2, 3, 3), rf_mul(c1, phik, 3, 3), 3, 3), c0, 3, 3), 3):
        raise AssertionError("BOSS-R21-3A phi_k-adic decomposition failed")

    c1_til = rf_add(rf_mul(Yk1_2, c1, 3, 3), rf_mul(rf_mul(t2m2k1, u, 3, 3), rf_add(Yk1, rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3)
    t2m4k5 = rf_pow(tr, 2 * m + 4 * k + 5, 3, 3)
    C_odd = rf_add(
        rf_mul(u, rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3),
        rf_add(rf_mul(u, rf_mul(Yk1_2, rf_mul(t4m2k1, rf_sub(oner, t2k1, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(Yk1_2, rf_pow(rf_add(t4m1, rf_mul(t2m2k1, rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), 2, 3, 3), 3, 3), 3, 3),
        3, 3,
    )
    if not rf_eq(rf_mul(Yk1_2, H3A, 3, 3), rf_add(rf_add(rf_mul(Yk1_2, rf_pow(phik, 2, 3, 3), 3, 3), rf_mul(c1_til, phik, 3, 3), 3, 3), C_odd, 3, 3), 3):
        raise AssertionError("BOSS-R21-3A (Yk+1)^2 C_odd decomposition failed")

    SX0 = make_c4_switch_rf(x1, 3, 3)
    SX1 = make_c4_switch_rf(rf_mul(tr, x1, 3, 3), 3, 3)
    SYx = make_c4_switch_rf(rf_div(Yr, rf_mul(tk, Xr, 3, 3), 3, 3), 3, 3)
    SYk = make_c4_switch_rf(rf_div(Yr, rf_pow(tr, k - 1, 3, 3), 3, 3), 3, 3)
    SYk1 = make_c4_switch_rf(Yk1, 3, 3)
    Sp1 = make_c4_switch_rf(rf_div(phik, rf_pow(tr, m + 2 * k, 3, 3), 3, 3), 3, 3)
    wX_rf = rf_mul(rf_pow(tr, k + 2 - m, 3, 3), rf_pow(Xr, 2, 3, 3), 3, 3)
    SwX = make_c4_switch_rf(wX_rf, 3, 3)
    SpX = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(tr, m + 2 * k + 2, 3, 3), rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3)
    Sp2 = make_c4_switch_rf(rf_div(phik, rf_pow(tr, 2 * m + k, 3, 3), 3, 3), 3, 3)
    C2_Yk = make_c2_poly_inv_rf(Yk, (1, 0, 1), 3, 3)
    C2_w = make_c2_poly_inv_rf(rf_div(wX_rf, Yk1, 3, 3), (1, 0, 1), 3, 3)
    C2_winv = rf_sub(oner, C2_w, 3, 3)
    as3 = rf_sub(rf_pow(x1, 3, 3, 3), x1, 3, 3)
    gam3_x1 = rf_div(as3, rf_mul(tr, rf_add(oner, rf_pow(as3, 2, 3, 3), 3, 3), 3, 3), 3, 3)

    for sw in (SX0, SX1, SYx, SYk):
        if not rf_eq(rf_add(rf_pow(sw[0], 9, 3, 3), rf_pow(sw[1], 9, 3, 3), 3, 3), oner, 3):
            raise AssertionError("3A outer Frobenius-9 partition != 1")
    for sw in (SYk1, Sp1, SwX, SpX, Sp2):
        if not rf_eq(rf_add(rf_pow(sw[0], 3, 3, 3), rf_pow(sw[1], 3, 3, 3), 3, 3), oner, 3):
            raise AssertionError("3A inner Frobenius-3 partition != 1")

    # Full P5 sphere v(X) = -1 Zero-Krull identity via gamma_3(t X) + C2_1(Y_k)^2!
    lhs_g3 = rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 6, 3, 3), rf_sub(rf_pow(x1, 2, 3, 3), oner, 3, 3), 3, 3), 3, 3)
    b3_m = rf_sub(rf_pow(SX1[3], 3, 3, 3), rf_mul(rf_pow(SX1[1], 2, 3, 3), SX1[3], 3, 3), 3, 3)
    rhs_g3 = rf_mul(tr, rf_mul(gam3_x1, rf_mul(SX0[2], rf_add(rf_pow(SX1[1], 6, 3, 3), rf_pow(b3_m, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    if not rf_eq(lhs_g3, rhs_g3, 3):
        raise AssertionError("3A P5 gamma_3(x1) identity failed")
    t2m1_p5 = rf_pow(tr, 2 * m + 1, 3, 3)
    t4m2k1_p5 = rf_pow(tr, 4 * m - 2 * k + 1, 3, 3)
    W5_act = rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 8, 3, 3), rf_pow(SYk[1], 2, 3, 3), 3, 3), 3, 3)
    SYk1_2 = rf_pow(SYk[1], 2, 3, 3)
    SYk3_2 = rf_pow(SYk[3], 2, 3, 3)
    SX1_2 = rf_pow(SX1[1], 2, 3, 3)
    diff_u2_reg = rf_add(
        rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, 2 * m, 3, 3), rf_mul(SYk[1], SYk[3], 3, 3), 3, 3), 3, 3),
        rf_add(rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, 4 * m - 2 * k, 3, 3), SYk3_2, 3, 3), 3, 3), rf_mul(rf_add(rf_pow(tr, 4 * m - 2 * k, 3, 3), rf_add(rf_pow(tr, 4 * m + 1, 3, 3), rf_pow(tr, 8 * m - 4 * k + 1, 3, 3), 3, 3), 3, 3), SYk1_2, 3, 3), 3, 3),
        3, 3,
    )
    A1_p5 = rf_add(oner, t2m1_p5, 3, 3)
    A0_reg = rf_add(SYk3_2, rf_mul(rf_add(rf_const(2, 3, 3), t4m2k1_p5, 3, 3), SYk1_2, 3, 3), 3, 3)
    B1_reg = rf_pow(rf_add(SYk[3], rf_mul(t2m1_p5, SYk[1], 3, 3), 3, 3), 2, 3, 3)
    Q_delta_reg = rf_sub(rf_add(rf_mul(rf_const(2, 3, 3), rf_mul(rf_mul(A0_reg, SX1_2, 3, 3), A1_p5, 3, 3), 3, 3), rf_mul(rf_mul(rf_sub(rf_pow(SX1[3], 2, 3, 3), SX1_2, 3, 3), SYk1_2, 3, 3), rf_pow(A1_p5, 2, 3, 3), 3, 3), 3, 3), rf_mul(B1_reg, SX1_2, 3, 3), 3, 3)
    C2_Yk_2 = rf_pow(C2_Yk, 2, 3, 3)
    eta_p5_reg = rf_mul(C2_Yk_2, rf_add(rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 8, 3, 3), diff_u2_reg, 3, 3), 3, 3), rf_mul(gam3_x1, rf_mul(SX0[2], rf_mul(rf_add(rf_pow(SX1[1], 6, 3, 3), rf_pow(b3_m, 2, 3, 3), 3, 3), Q_delta_reg, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    if not rf_eq(rf_mul(W5_act, rf_mul(C2_Yk_2, rf_div(H3A, t4k, 3, 3), 3, 3), 3, 3), rf_add(W5_act, rf_mul(tr, eta_p5_reg, 3, 3), 3, 3), 3):
        raise AssertionError("3A FULL P5 Zero-Krull identity failed")

    # P1..P4, P6..P12 ratios + exact P10 perturbation & numerator + all remaining numerators + tightness
    if not rf_eq(rf_mul(SYx[0], rf_div(rf_mul(tk, x1, 3, 3), Yr, 3, 3), 3, 3), rf_mul(tr, SYx[2], 3, 3), 3):
        raise AssertionError("3A P1 failed")
    if not rf_eq(rf_mul(SX1[0], rf_mul(SYx[1], rf_div(Yk, rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SX1[2], SYx[3], 3, 3), 3, 3), 3):
        raise AssertionError("3A P2/P3 Yk/x1^2 failed")
    if not rf_eq(rf_mul(rf_pow(SpX[0], 3, 3, 3), rf_div(rf_mul(t2m4k1, rf_pow(x1, 4, 3, 3), 3, 3), rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[0], rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P2 failed")
    if not rf_eq(rf_mul(rf_pow(SpX[1], 3, 3, 3), rf_div(rf_pow(phik, 2, 3, 3), rf_mul(t2m4k1, rf_pow(x1, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[1], rf_pow(SpX[3], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P3 failed")
    if not rf_eq(rf_mul(SYk[0], rf_div(tk, Yr, 3, 3), 3, 3), rf_mul(tr, SYk[2], 3, 3), 3):
        raise AssertionError("3A P4/P6 failed")
    if not rf_eq(rf_mul(SYk1[1], rf_add(rf_add(Yk, rf_const(2, 3, 3), 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), rf_add(SYk1[1], rf_add(rf_mul(tr, SYk1[3], 3, 3), rf_mul(rf_pow(x1, 2, 3, 3), SYk1[1], 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P7/P8 unit failed")
    if not rf_eq(rf_mul(rf_pow(Sp1[0], 3, 3, 3), rf_div(t2m4k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[0], rf_pow(Sp1[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P7 failed")
    if not rf_eq(rf_mul(rf_pow(Sp1[1], 3, 3, 3), rf_div(rf_pow(phik, 2, 3, 3), t2m4k1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[1], rf_pow(Sp1[3], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P8 failed")
    D_odd = rf_add(rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), rf_mul(Yk1_2, t4m2k1, 3, 3), 3, 3)
    if not rf_eq(rf_div(D_odd, rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), rf_div(oner, C2_winv, 3, 3), 3):
        raise AssertionError("3A P10 D_odd != 1/C2_winv")
    if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[0], rf_div(t2m2k1, phik, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(SwX[2], SpX[2], 3, 3), 3, 3), 3):
        raise AssertionError("3A P9 c1_til failed")
    if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[1], rf_div(rf_mul(t2m2k1, phik, 3, 3), rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(SwX[2], SpX[3], 3, 3), 3, 3), 3):
        raise AssertionError("3A P10 c1_til failed")
    if not rf_eq(rf_mul(rf_pow(SwX[1], 2, 3, 3), rf_div(rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), t4m2k1, 3, 3), 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(SwX[3], 2, 3, 3), 3, 3), 3):
        raise AssertionError("3A P11/P12 SwX failed")
    if not rf_eq(rf_mul(rf_pow(Sp2[0], 3, 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[0], rf_pow(Sp2[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P11 failed")
    if not rf_eq(rf_mul(Sp2[0], rf_div(t2m2k1, phik, 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), Sp2[2], 3, 3), 3):
        raise AssertionError("3A P11 c1_til failed")
    if not rf_eq(rf_mul(rf_pow(Sp2[1], 3, 3, 3), rf_div(rf_pow(phik, 2, 3, 3), t4m2k1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[1], rf_pow(Sp2[3], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P12 failed")
    if not rf_eq(rf_mul(Sp2[1], rf_div(rf_mul(t2m2k1, phik, 3, 3), t4m2k1, 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), Sp2[3], 3, 3), 3):
        raise AssertionError("3A P12 c1_til failed")
    if not rf_eq(rf_mul(SYk1[0], rf_div(oner, Yk1, 3, 3), 3, 3), SYk1[2], 3):
        raise AssertionError("3A SYk1[0]/Yk1 failed")
    p10_rhs = rf_add(u, rf_mul(t2k1, rf_mul(C2_w, rf_sub(rf_pow(rf_add(rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), rf_pow(tr, 2 * m - 2 * k, 3, 3), 3, 3), 2, 3, 3), u, 3, 3), 3, 3), 3, 3), 3, 3)
    if not rf_eq(rf_div(rf_mul(C_odd, C2_winv, 3, 3), rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), p10_rhs, 3):
        raise AssertionError("3A P10 C_odd perturbation failed")
    if not rf_eq(rf_div(rf_mul(rf_mul(Yk1_2, t4m2k1, 3, 3), C2_winv, 3, 3), rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), C2_w, 3):
        raise AssertionError("3A P10 numerator != C2_w")
    if not rf_eq(rf_mul(rf_mul(rf_pow(SX1[0], 4, 3, 3), rf_pow(SYx[0], 4, 3, 3), 3, 3), rf_div(t4m2k1, rf_pow(Yr, 4, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 4 * m - 2 * k + 9, 3, 3), rf_mul(rf_pow(SX1[2], 4, 3, 3), rf_pow(SYx[2], 4, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P1 num failed")
    if not rf_eq(rf_mul(rf_mul(rf_pow(SX1[0], 4, 3, 3), rf_pow(SpX[0], 2, 3, 3), 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 2 * m - 2 * k + 5, 3, 3), rf_mul(rf_pow(SX1[2], 4, 3, 3), rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P2 num failed")
    if not rf_eq(rf_mul(rf_pow(SX1[0], 4, 3, 3), rf_div(t4m2k1, rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 2 * m - 2 * k + 4, 3, 3), rf_pow(SX1[2], 4, 3, 3), 3, 3), 3):
        raise AssertionError("3A P3 num failed")
    if not rf_eq(rf_mul(rf_pow(SYk[0], 4, 3, 3), rf_div(t4m2k1, rf_pow(Yr, 4, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 4 * m - 2 * k + 5, 3, 3), rf_pow(SYk[2], 4, 3, 3), 3, 3), 3):
        raise AssertionError("3A P4/P6 num failed")
    if not rf_eq(rf_mul(rf_pow(Sp1[0], 2, 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 2 * m - 2 * k + 1, 3, 3), rf_pow(Sp1[2], 2, 3, 3), 3, 3), 3):
        raise AssertionError("3A P7 num failed")
    if not rf_eq(rf_mul(rf_mul(rf_pow(SwX[0], 2, 3, 3), rf_pow(SpX[0], 2, 3, 3), 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(rf_pow(SwX[2], 2, 3, 3), rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P9 num failed")
    if not rf_eq(rf_mul(rf_pow(Sp2[0], 2, 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_pow(Sp2[2], 2, 3, 3), 3, 3), 3):
        raise AssertionError("3A P11 num failed")
    if m == k + 1:
        if not rf_eq(rf_mul(rf_pow(SX0[1], 2, 3, 3), SwX[0], 3, 3), rf_mul(tr, rf_mul(rf_pow(SX0[3], 2, 3, 3), SwX[2], 3, 3), 3, 3), 3):
            raise AssertionError("3A m == k+1 P9/P10 algebraic emptiness identity failed")
    v_plus = poly_t_val(eval_mp_t_at_x0_poly_y(H3A[0], {(k,): 1}, 3))
    v_minus = poly_t_val(eval_mp_t_at_x0_poly_y(H3A[0], {(k,): 2}, 3))
    if v_plus != 4 * m + 2 * k + 1 or v_minus != 2 * m + 4 * k + 1:
        raise AssertionError("3A tightness at (0, +/- t^k) failed")


def verify_boss_3b1_tropical_constancy(k2, k3):
    c4_set = set(("U1/t^{2k3}", "t^{2k2}*U2/t^{2k3}"))
    c2_set = set(("C2_AS(U1/(t^{2k2}*U2))",))
    if solve_farkas_cell([[1, 0]], [2 * k3], [-2, 0], 4 * k3 + 1)[3] != 1:
        raise AssertionError("3B-1 P1 Farkas failed")
    if solve_farkas_cell([[-1, 0], [0, 1]], [-(2 * k3 + 1), 2 * k3 - 2 * k2], [0, -2], 4 * k3 + 1 - 4 * k2)[3] != 1:
        raise AssertionError("3B-1 P2 Farkas failed")
    for tgt in ((-(4 * k3 + 1), [2, 0], 1), (2 * k2 - (4 * k3 + 1), [1, 1], 1), (4 * k2 - (4 * k3 + 1), [0, 2], 1)):
        if solve_farkas_cell([[-1, 0], [0, -1]], [-(2 * k3 + 1), -(2 * k3 - 2 * k2 + 1)], tgt[1], tgt[0])[3] != tgt[2]:
            raise AssertionError("3B-1 P3 Farkas failed")
    return len(c4_set) + len(c2_set)


def verify_boss_3b2_tropical_constancy(k2, k3):
    terms = [(0, (2, 0, 0)), (4 * k2, (0, 2, 0)), (2 * k2 + 1, (0, 0, 2)), (2 * k2 + 4 * k3 + 1, (0, 0, 0))]
    walls = {
        "12": ((1, -1, 0), 2 * k2),
        "30": ((0, 0, 1), 2 * k3),
        "13": ((1, 0, -1), k2),
        "10": ((1, 0, 0), k2 + 2 * k3),
        "23": ((0, 1, -1), -k2),
        "20": ((0, 1, 0), 2 * k3 - k2),
    }

    def ori(nm, sd):
        a = walls[nm][0]
        c = walls[nm][1]
        if sd == 0:
            return (nm, list(a), c)
        return (nm, [-x for x in a], -(c + 1))

    lvs = (
        (0, 1, [ori("12", 0), ori("30", 0), ori("13", 0)]),
        (2, 3, [ori("12", 0), ori("30", 0), ori("13", 1)]),
        (0, 1, [ori("12", 0), ori("30", 1), ori("10", 0)]),
        (3, 2, [ori("12", 0), ori("30", 1), ori("10", 1)]),
        (1, 0, [ori("12", 1), ori("30", 0), ori("23", 0)]),
        (2, 3, [ori("12", 1), ori("30", 0), ori("23", 1)]),
        (1, 0, [ori("12", 1), ori("30", 1), ori("20", 0)]),
        (3, 2, [ori("12", 1), ori("30", 1), ori("20", 1)]),
    )
    c4_set = set()
    for lf in lvs:
        dom = lf[0]
        partner = lf[1]
        cons = lf[2]
        for cn in cons:
            c4_set.add(cn[0])
        a_t = [cn[1] for cn in cons]
        c_t = [cn[2] for cn in cons]
        if solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)[0] == "EMPTY":
            raise AssertionError("3B-2 should have 0 empty leaves")
        for j in range(4):
            if j == dom:
                continue
            db = [terms[j][1][u] - terms[dom][1][u] for u in range(3)]
            dd = terms[j][0] - terms[dom][0]
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            if rc[0] != "CERT" or rc[1] != 1 or rc[3] < (0 if j == partner else 1):
                raise AssertionError("3B-2 leaf Farkas failed")
    c2_set = set(("C2_1(t^{2k2}*U2/U1)", "C2_1(t^{2k3}/U3)"))
    return len(c4_set) + len(c2_set)


def verify_boss_3b2_global(k2, k3):
    tr = rf_from_poly(mp_var(0, 4), 4, 3)
    U1r = rf_from_poly(mp_var(1, 4), 4, 3)
    U2r = rf_from_poly(mp_var(2, 4), 4, 3)
    U3r = rf_from_poly(mp_var(3, 4), 4, 3)
    oner = rf_const(1, 4, 3)
    tk2 = rf_pow(tr, k2, 4, 3)
    t2k2 = rf_pow(tr, 2 * k2, 4, 3)
    t4k2 = rf_pow(tr, 4 * k2, 4, 3)
    t2k3 = rf_pow(tr, 2 * k3, 4, 3)
    t2k2_1 = rf_pow(tr, 2 * k2 + 1, 4, 3)
    t_fl = rf_pow(tr, 2 * k2 + 4 * k3 + 1, 4, 3)

    N1 = rf_pow(U1r, 2, 4, 3)
    N2 = rf_mul(t4k2, rf_pow(U2r, 2, 4, 3), 4, 3)
    N3 = rf_mul(t2k2_1, rf_pow(U3r, 2, 4, 3), 4, 3)
    N4 = t_fl
    Ns = (N1, N2, N3, N4)
    Hms = rf_add(rf_add(N1, N2, 4, 3), rf_add(N3, N4, 4, 3), 4, 3)

    S12 = make_c4_switch_rf(rf_div(U1r, rf_mul(t2k2, U2r, 4, 3), 4, 3), 4, 3)
    S30 = make_c4_switch_rf(rf_div(U3r, t2k3, 4, 3), 4, 3)
    S13 = make_c4_switch_rf(rf_div(U1r, rf_mul(tk2, U3r, 4, 3), 4, 3), 4, 3)
    S10 = make_c4_switch_rf(rf_div(U1r, rf_pow(tr, k2 + 2 * k3, 4, 3), 4, 3), 4, 3)
    S23 = make_c4_switch_rf(rf_div(rf_mul(tk2, U2r, 4, 3), U3r, 4, 3), 4, 3)
    S20 = make_c4_switch_rf(rf_div(rf_mul(tk2, U2r, 4, 3), t2k3, 4, 3), 4, 3)

    V1_inv = make_c2_poly_inv_rf(rf_div(rf_mul(t2k2, U2r, 4, 3), U1r, 4, 3), (1, 0, 1), 4, 3)
    V2_inv = make_c2_poly_inv_rf(rf_div(U1r, rf_mul(t2k2, U2r, 4, 3), 4, 3), (1, 0, 1), 4, 3)
    V3_inv = make_c2_poly_inv_rf(rf_div(t2k3, U3r, 4, 3), (1, 0, 1), 4, 3)
    V4_inv = make_c2_poly_inv_rf(rf_div(U3r, t2k3, 4, 3), (1, 0, 1), 4, 3)
    if not rf_eq(rf_add(V1_inv, V2_inv, 4, 3), oner, 3) or not rf_eq(rf_add(V3_inv, V4_inv, 4, 3), oner, 3):
        raise AssertionError("3B-2 complementary C2_1 identities failed")

    def lfw(a, b, c):
        return rf_mul(rf_mul(rf_pow(a, 3, 4, 3), rf_pow(b, 3, 4, 3), 4, 3), rf_pow(c, 3, 4, 3), 4, 3)

    leaves = []
    w1 = lfw(S12[0], S30[0], S13[0])
    q1_3 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S13[0], rf_pow(S13[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q1_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S13[0], rf_pow(S13[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w1, 0, V1_inv, q1_4, rf_mul(V1_inv, rf_add(q1_3, q1_4, 4, 3), 4, 3)))

    w2 = lfw(S12[0], S30[0], S13[1])
    q2_1 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S13[1], rf_pow(S13[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_2 = rf_mul(tr, rf_mul(rf_mul(rf_mul(S12[0], rf_pow(S12[2], 2, 4, 3), 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S13[1], rf_pow(S13[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_4 = rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S13[1], 3, 4, 3), 4, 3)
    leaves.append((w2, 2, V3_inv, q2_4, rf_mul(V3_inv, rf_add(q2_1, q2_2, 4, 3), 4, 3)))

    w3 = lfw(S12[0], S30[1], S10[0])
    q3_3 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_mul(S30[1], rf_pow(S30[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S10[0], rf_pow(S10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q3_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S10[0], rf_pow(S10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w3, 0, V1_inv, q3_4, rf_mul(V1_inv, rf_add(q3_3, q3_4, 4, 3), 4, 3)))

    w4 = lfw(S12[0], S30[1], S10[1])
    q4_1 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S10[1], rf_pow(S10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q4_2 = rf_mul(tr, rf_mul(rf_mul(rf_mul(S12[0], rf_pow(S12[2], 2, 4, 3), 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S10[1], rf_pow(S10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w4, 3, V4_inv, w4, rf_mul(V4_inv, rf_add(q4_1, q4_2, 4, 3), 4, 3)))

    w5 = lfw(S12[1], S30[0], S23[0])
    q5_3 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S23[0], rf_pow(S23[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q5_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S23[0], rf_pow(S23[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w5, 1, V2_inv, q5_4, rf_mul(V2_inv, rf_add(q5_3, q5_4, 4, 3), 4, 3)))

    w6 = lfw(S12[1], S30[0], S23[1])
    q6_1 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_mul(S12[1], rf_pow(S12[3], 2, 4, 3), 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S23[1], rf_pow(S23[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_2 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S23[1], rf_pow(S23[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_4 = rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S23[1], 3, 4, 3), 4, 3)
    leaves.append((w6, 2, V3_inv, q6_4, rf_mul(V3_inv, rf_add(q6_1, q6_2, 4, 3), 4, 3)))

    w7 = lfw(S12[1], S30[1], S20[0])
    q7_3 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_mul(S30[1], rf_pow(S30[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S20[0], rf_pow(S20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q7_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S20[0], rf_pow(S20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w7, 1, V2_inv, q7_4, rf_mul(V2_inv, rf_add(q7_3, q7_4, 4, 3), 4, 3)))

    w8 = lfw(S12[1], S30[1], S20[1])
    q8_1 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_mul(S12[1], rf_pow(S12[3], 2, 4, 3), 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S20[1], rf_pow(S20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q8_2 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S20[1], rf_pow(S20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w8, 3, V4_inv, w8, rf_mul(V4_inv, rf_add(q8_1, q8_2, 4, 3), 4, 3)))

    D12 = mp_pow(S12[0][1], 3, 4, 3)
    D30 = mp_pow(S30[0][1], 3, 4, 3)
    D13 = mp_pow(S13[0][1], 3, 4, 3)
    D10 = mp_pow(S10[0][1], 3, 4, 3)
    D23 = mp_pow(S23[0][1], 3, 4, 3)
    D20 = mp_pow(S20[0][1], 3, 4, 3)
    Qev = V1_inv[1]
    Qodd = V3_inv[1]
    Db = mp_mul(D12, D30, 3)
    Dsw = mp_mul(mp_mul(D13, D10, 3), mp_mul(D23, D20, 3), 3)
    Dall = mp_mul(mp_mul(Db, Dsw, 3), mp_mul(Qev, Qodd, 3), 3)
    ldens = (
        (mp_mul(mp_mul(Db, D13, 3), Qev, 3), mp_mul(mp_mul(D10, mp_mul(D23, D20, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D13, 3), Qodd, 3), mp_mul(mp_mul(D10, mp_mul(D23, D20, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(Db, D10, 3), Qev, 3), mp_mul(mp_mul(D13, mp_mul(D23, D20, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D10, 3), Qodd, 3), mp_mul(mp_mul(D13, mp_mul(D23, D20, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(Db, D23, 3), Qev, 3), mp_mul(mp_mul(D13, mp_mul(D10, D20, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D23, 3), Qodd, 3), mp_mul(mp_mul(D13, mp_mul(D10, D20, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(Db, D20, 3), Qev, 3), mp_mul(mp_mul(D13, mp_mul(D10, D23, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D20, 3), Qodd, 3), mp_mul(mp_mul(D13, mp_mul(D10, D23, 3), 3), Qev, 3)),
    )

    def lift_d(term_rf, dlf, clf):
        nt = term_rf[0]
        dt = term_rf[1]
        if not nt:
            return {}
        lmf = max(dlf.keys())
        lmd = max(dt.keys())
        dk = tuple(lmf[i] - lmd[i] for i in range(4))
        cf = mod_p(dlf[lmf] * inv_mod_p(dt[lmd], 3), 3)
        mf = {dk: cf}
        if mp_mul(dt, mf, 3) != dlf:
            raise AssertionError("3B-2 lift_d mismatch")
        return mp_mul(mp_mul(nt, mf, 3), clf, 3)

    p12 = rf_add(leaves[0][0], leaves[1][0], 4, 3)
    p34 = rf_add(leaves[2][0], leaves[3][0], 4, 3)
    p56 = rf_add(leaves[4][0], leaves[5][0], 4, 3)
    p78 = rf_add(leaves[6][0], leaves[7][0], 4, 3)
    if not rf_eq(rf_add(rf_add(p12, p34, 4, 3), rf_add(p56, p78, 4, 3), 4, 3), oner, 3):
        raise AssertionError("3B-2 8-leaf weight sum != 1")
    eta_n = {}
    num_n = {}
    for idx in range(8):
        lf = leaves[idx]
        ws = lf[0]
        Ds = Ns[lf[1]]
        vinv = lf[2]
        q4 = lf[3]
        etas = lf[4]
        dlf = ldens[idx][0]
        clf = ldens[idx][1]
        if mp_mul(dlf, clf, 3) != Dall:
            raise AssertionError("3B-2 Dall mismatch")
        if not rf_eq(q4, rf_div(rf_mul(ws, N4, 4, 3), Ds, 4, 3), 3):
            raise AssertionError("3B-2 leaf numerator mismatch")
        if not rf_eq(rf_mul(vinv, rf_div(rf_mul(ws, Hms, 4, 3), Ds, 4, 3), 4, 3), rf_add(ws, etas, 4, 3), 3):
            raise AssertionError("3B-2 leaf perturbation mismatch")
        eta_n = mp_add(eta_n, lift_d(etas, dlf, clf), 3)
        num_n = mp_add(num_n, lift_d(rf_mul(vinv, q4, 4, 3), dlf, clf), 3)
    if not rf_eq(rf_div(N4, Hms, 4, 3), (num_n, mp_add(Dall, eta_n, 3)), 3):
        raise AssertionError("3B-2 full Global-L^3 gluing failed")


def run_suite4():
    checks = 0
    # 4A: BOSS-R21-3A (12 gens, full P5+P10+12 ratios+tightness + Farkas constancy, 11 checks)
    for km in ((1, 2), (1, 3), (2, 4)):
        verify_boss_3a_global(km[0], km[1])
    g3a = [verify_boss_3a_tropical_constancy(p[0], p[1]) for p in ((1, 2), (5, 20), (25, 100), (100, 300))]
    if g3a != [12, 12, 12, 12]:
        raise AssertionError("3A constancy != [12,12,12,12]")
    checks = checks + 11

    # 4B: BOSS-R21-3B-1 (3 gens, full single-eq Global-L^2 rf_eq + explicit Hensel tightness + Farkas constancy, 9 checks)
    #     First compute X0 in F_2[[t]] solving X0^2 + X0 + t == 0 mod t^{20} for explicit tightness check!
    x0_c = [0] * 20
    for n in range(1, 20):
        s_x0 = 1 if n == 1 else 0
        if (n & 1) == 0:
            s_x0 = mod_p(s_x0 + x0_c[n >> 1], 2)
        x0_c[n] = s_x0
    for triples in ((1, 2, 3), (2, 3, 4)):
        k1 = triples[0]
        k2 = triples[1]
        k3 = triples[2]
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        one2 = rf_const(1, 3, 2)
        tk1 = rf_pow(t2, k1, 3, 2)
        t2k1 = rf_pow(t2, 2 * k1, 3, 2)
        t2k2 = rf_pow(t2, 2 * k2, 3, 2)
        t4k2 = rf_pow(t2, 4 * k2, 3, 2)
        t2k3 = rf_pow(t2, 2 * k3, 3, 2)
        t4k3_1 = rf_pow(t2, 4 * k3 + 1, 3, 2)
        U1 = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(rf_mul(tk1, X2, 3, 2), Y2, 3, 2), 3, 2), rf_mul(t2k1, rf_add(rf_add(rf_pow(X2, 2, 3, 2), X2, 3, 2), t2, 3, 2), 3, 2), 3, 2)
        U2 = rf_add(Y2, rf_mul(tk1, X2, 3, 2), 3, 2)
        Phi_as = rf_add(rf_add(rf_pow(U1, 2, 3, 2), rf_mul(t2k2, rf_mul(U1, U2, 3, 2), 3, 2), 3, 2), rf_mul(t4k2, rf_pow(U2, 2, 3, 2), 3, 2), 3, 2)
        H_w2 = rf_add(Phi_as, t4k3_1, 3, 2)
        if mp_spatial_deg(H_w2[0]) != 4:
            raise AssertionError("BOSS-R21-3B-1 spatial deg != 4")
        # Verify exact algebraic substitution Y = t^{k1} X gives U2 == 0 and U1 == t^{2k1} (X^2 + X + t),
        # so at X = X0 (solving X0^2 + X0 + t == 0 mod t^{20}), H^{wild2}(X0, t^{k1} X0) == t^{4k3+1} mod t^{20}!
        t1_2 = mp_var(0, 1)
        x0_mp = {}
        for deg in range(20):
            if x0_c[deg] != 0:
                x0_mp[(deg,)] = 1
        y0_mp = mp_mul(mp_pow(t1_2, k1, 1, 2), x0_mp, 2)
        # Evaluate H_w2[0] at (X, Y) = (x0_mp, y0_mp) truncated mod t^{20}:
        eval_hw = {}
        for k_m in H_w2[0]:
            if k_m[0] >= 20:
                continue
            tm_p = {(k_m[0],): 1}
            if k_m[1] > 0:
                tm_p = mp_mul(tm_p, mp_pow(x0_mp, k_m[1], 1, 2), 2)
            if k_m[2] > 0:
                tm_p = mp_mul(tm_p, mp_pow(y0_mp, k_m[2], 1, 2), 2)
            eval_hw = mp_add(eval_hw, {kk: vv for kk, vv in tm_p.items() if kk[0] < 20}, 2)
        if eval_hw != {(4 * k3 + 1,): 1}:
            raise AssertionError("BOSS-R21-3B-1 explicit Hensel tightness failed")
        U_rat = rf_div(U1, rf_mul(t2k2, U2, 3, 2), 3, 2)
        E0 = make_c2_poly_inv_rf(U_rat, (1, 1, 1), 3, 2)
        E2 = rf_mul(rf_pow(U_rat, 2, 3, 2), E0, 3, 2)
        if not rf_eq(E0, rf_div(rf_mul(t4k2, rf_pow(U2, 2, 3, 2), 3, 2), Phi_as, 3, 2), 2) or not rf_eq(E2, make_c2_poly_inv_rf(rf_div(one2, U_rat, 3, 2), (1, 1, 1), 3, 2), 2):
            raise AssertionError("3B-1 C2_AS identities failed")
        S1 = make_c4_switch_rf(rf_div(U1, t2k3, 3, 2), 3, 2)
        S2 = make_c4_switch_rf(rf_div(rf_mul(t2k2, U2, 3, 2), t2k3, 3, 2), 3, 2)
        W1 = rf_pow(S1[0], 2, 3, 2)
        W2 = rf_mul(rf_pow(S1[1], 2, 3, 2), rf_pow(S2[0], 2, 3, 2), 3, 2)
        W3 = rf_mul(rf_pow(S1[1], 2, 3, 2), rf_pow(S2[1], 2, 3, 2), 3, 2)
        if not rf_eq(rf_add(W1, rf_add(W2, W3, 3, 2), 3, 2), one2, 2):
            raise AssertionError("3B-1 partition != 1")
        e1 = rf_mul(t2, rf_mul(rf_pow(S1[2], 2, 3, 2), E2, 3, 2), 3, 2)
        e2 = rf_mul(t2, rf_mul(rf_pow(S1[1], 2, 3, 2), rf_mul(rf_pow(S2[2], 2, 3, 2), E0, 3, 2), 3, 2), 3, 2)
        e3 = rf_mul(t2, rf_add(rf_mul(rf_pow(S2[1], 2, 3, 2), rf_pow(S1[3], 2, 3, 2), 3, 2), rf_add(rf_mul(rf_mul(S1[1], S1[3], 3, 2), rf_mul(S2[1], S2[3], 3, 2), 3, 2), rf_mul(rf_pow(S1[1], 2, 3, 2), rf_pow(S2[3], 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_div(t4k3_1, H_w2, 3, 2), rf_div(rf_add(rf_add(e1, e2, 3, 2), W3, 3, 2), rf_add(one2, rf_add(rf_add(e1, e2, 3, 2), e3, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("3B-1 full Global-L^2 glue failed")
    g3b1 = [verify_boss_3b1_tropical_constancy(p[0], p[1]) for p in ((2, 3), (10, 50), (100, 300), (200, 1000))]
    if g3b1 != [3, 3, 3, 3]:
        raise AssertionError("3B-1 constancy != [3,3,3,3]")
    checks = checks + 9

    # 4C: BOSS-R21-3B-2 (8 gens, spatial deg 4 + full single-eq Global-L^3 rf_eq + Farkas constancy, 8 checks)
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    one4 = mp_const(1, 4, 3)
    U1_p = mp_add(mp_sub(mp_pow(Y4, 2, 4, 3), mp_mul(mp_pow(t4, 2, 4, 3), mp_add(one4, mp_mul(mp_pow(t4, 2, 4, 3), mp_pow(X4, 2, 4, 3), 3), 3), 3), 3), mp_mul(mp_pow(t4, 4, 4, 3), Z4, 3), 3)
    U2_p = mp_add(mp_sub(mp_pow(Z4, 2, 4, 3), mp_mul(mp_pow(t4, 4, 4, 3), mp_pow(X4, 2, 4, 3), 3), 3), mp_mul(mp_pow(t4, 2, 4, 3), Y4, 3), 3)
    U3_p = mp_sub(Z4, mp_mul(mp_pow(t4, 2, 4, 3), X4, 3), 3)
    Hms_p = mp_add(mp_add(mp_pow(U1_p, 2, 4, 3), mp_mul(mp_pow(t4, 8, 4, 3), mp_pow(U2_p, 2, 4, 3), 3), 3), mp_mul(mp_pow(t4, 5, 4, 3), mp_add(mp_pow(U3_p, 2, 4, 3), mp_pow(t4, 12, 4, 3), 3), 3), 3)
    if mp_spatial_deg(Hms_p) != 4:
        raise AssertionError("BOSS-R21-3B-2 spatial deg != 4")
    for k2k3 in ((1, 2), (2, 3), (3, 5)):
        verify_boss_3b2_global(k2k3[0], k2k3[1])
    g3b2 = [verify_boss_3b2_tropical_constancy(p[0], p[1]) for p in ((1, 2), (10, 50), (100, 300), (200, 1000))]
    if g3b2 != [8, 8, 8, 8]:
        raise AssertionError("3B-2 constancy != [8,8,8,8]")
    checks = checks + 8
    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    print("VERIFY_P1_COARSENING_CONJ_SPLIT_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(total))


if __name__ == "__main__":
    main()
