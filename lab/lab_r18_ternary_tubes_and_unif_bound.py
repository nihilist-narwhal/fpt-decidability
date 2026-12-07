# Round 18 Endgame Surgical YOLO Track 3 Verification Harness
# File: lab/lab_r18_ternary_tubes_and_unif_bound.py
# Worker: p1-degp2-closure (Pillar 1 Track 3 - Ternary+ Tubes & Uniform Chvatal-Rank Bound)
#
# Strict Gate:
#   - Standalone, ZERO imports, ZERO floats, ZERO /, //, %, **, ZERO bad aug-assigns
#   - STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED_DEFS = [], DEAD_LOCALS = {}
#   - /opt/homebrew/bin/python3 -u -W error lab/lab_r18_ternary_tubes_and_unif_bound.py -> EXIT=0
#
# Suites:
#   Exp 1: Ternary+ Anisotropic Hidden-Tube Discovery Engine (FIB-PBASIS-WALL-v5):
#            - 1A: Blind F_3[t] Hessian-Gram kernel-peeling (v5B) on verbatim #286 BOSS-R18-3A-1
#            - 1B: Blind Nested F_9-norm + pure-power lift (v5) on verbatim #286 BOSS-R18-3A-2
#            - 1C: Bonus Blind F_27 ternary cubic norm extraction (v5A) on 71-monomial N_{F_27/F_3}
#            - 1D: Non-diagonal Rank-3 Hessian-Gram identity S == (1/2) V^T H^{-1} V
#   Exp 2: Live Global-L^3 Double Knockout of #286 BOSS-R18-3A-1 & BOSS-R18-3A-2:
#            - 2A: 8-leaf O(1) tournament on BOSS-R18-3A-1 (m = 1..1000) + all 6 walls & 24 active rf_eq
#            - 2B: 16-leaf O(1) tournament on BOSS-R18-3A-2 ((k1,m) = (1,3)..(100,300)) + all 12 walls
#                  & 96 active rf_eq + exact global C2-factored ternary-quartic inverses!
#   Exp 3: Theorem UNIFORM-FIXED-MATRIX-CHVATAL-RANK & Live Knockout of #286 BOSS-R18-3B:
#            - 3A: Fixed-matrix 2D D_CR2(k) across k in {1,10,100,1000} -> constant #cuts=[4,4,4,4], Phi=[7,7,7,7]
#            - 3B: Fixed-matrix 3D D_3D(k)  across k in {1,10,100,1000} -> constant #cuts=[9,9,9,9], Phi=[7,7,7,7]
#            - 3C: Varying-matrix control T_k (k in {1,2,5,10}) -> linear blowup #cuts=[1,3,9,19], q=[2,4,10,20]
#                  + exact Rank-1 q=2k, r=2k-1 rf_eq proof!
#            - 3D: Bonus True Chvatal-Rank>=k spike S_k^{Chv} (k in {1,2,3,5}) -> #cuts=[1,4,7,13] + rf_eq!


# ==============================================================================
# SECTION 0: EXACT ZERO-OP INTEGER & RATIONAL ARITHMETIC (ZERO /, //, %, **)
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


def floordiv_int(a, b):
    if b <= 0:
        raise ValueError("floordiv_int requires b > 0")
    if a >= 0:
        return divmod_nonneg(a, b)[0]
    dm = divmod_nonneg(-a, b)
    if dm[1] == 0:
        return -dm[0]
    return -(dm[0] + 1)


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


def ceil_div_nonneg(a, b):
    return divmod_nonneg(a + b - 1, b)[0]


def pow_int(base, exp):
    r = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            r = r * b
        e = e >> 1
        if e > 0:
            b = b * b
    return r


def pow_mod_p(a, e, p):
    r = 1
    b = mod_p(a, p)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = mod_p(r * b, p)
        ee = ee >> 1
        if ee > 0:
            b = mod_p(b * b, p)
    return r


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise ValueError("zero inverse mod p")
    return pow_mod_p(x, p - 2, p)


def igcd(a, b):
    x = a
    if x < 0:
        x = -x
    y = b
    if y < 0:
        y = -y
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


def q_floor(x):
    return floordiv_int(x[0], x[1])


def q_frac(x):
    return (x[0] - q_floor(x) * x[1], x[1])


# ==============================================================================
# SECTION 1: MULTIVARIATE POLYNOMIALS & RATIONAL FUNCTIONS OVER F_p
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
    out = {}
    for k in a:
        out[k] = mod_p(a[k] * cc, p)
    return out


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


def mp_deriv_var(P, var_idx, p):
    out = {}
    for k in P:
        c = mod_p(P[k] * k[var_idx], p)
        if c != 0:
            nk = list(k)
            nk[var_idx] = nk[var_idx] - 1
            out[tuple(nk)] = c
    return out


def mp_div_var(P, var_idx):
    out = {}
    for k in P:
        if k[var_idx] < 1:
            return None
        nk = list(k)
        nk[var_idx] = nk[var_idx] - 1
        out[tuple(nk)] = P[k]
    return out


def poly_t_layers(poly):
    layers = {}
    for k in poly:
        et = k[0]
        rest = k[1:]
        if et not in layers:
            layers[et] = {}
        layers[et][rest] = poly[k]
    return layers


def poly_eq_sign(A, B, p):
    return A == B or mp_add(A, B, p) == {}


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
    has_pos = False
    for m in mins:
        if m > 0:
            has_pos = True
            break
    if not has_pos:
        return (num, den)
    n2 = {}
    for k in num:
        n2[tuple(k[i] - mins[i] for i in range(nvars))] = num[k]
    d2 = {}
    for k in den:
        d2[tuple(k[i] - mins[i] for i in range(nvars))] = den[k]
    return (n2, d2)


def rf_from_poly(poly, nvars, p):
    return (poly, mp_const(1, nvars, p))


def rf_add(f, g, nvars, p):
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_add(f[0], g[0], p), f[1], nvars)
    num = mp_add(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


def rf_mul(f, g, nvars, p):
    if not f[0] or not g[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[0], p), mp_mul(f[1], g[1], p), nvars)


def rf_div(f, g, nvars, p):
    if not g[0]:
        raise ValueError("rf_div by zero")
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


def monomial_rf_from_exp(d_t, b_vec, nvars, p):
    t_r = rf_from_poly(mp_var(0, nvars), nvars, p)
    res = rf_pow(t_r, d_t, nvars, p)
    for idx in range(len(b_vec)):
        if b_vec[idx] != 0:
            v_r = rf_from_poly(mp_var(idx + 1, nvars), nvars, p)
            res = rf_mul(res, rf_pow(v_r, b_vec[idx], nvars, p), nvars, p)
    return res


# ==============================================================================
# SECTION 2: EXACT ZERO-FLOAT FARKAS SIMPLEX & GOMORY-CHVATAL ENGINE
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
        return ("INFEASIBLE", None, None, None)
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
                return ("UNBOUNDED", ray, None, None)
        return ("OPTIMAL", [(0, 1)] * n, (0, 1), None)
    res2 = simplex_run_core(tab_p2, new_basis, cost, n)
    if res2[0] == "UNBOUNDED":
        return ("UNBOUNDED", res2[1], None, None)
    wt2 = res2[1]
    basis2 = res2[2]
    x_opt = [(0, 1)] * n
    for i in range(len(basis2)):
        x_opt[basis2[i]] = wt2[i][n]
    opt_raw = wt2[len(basis2)][n]
    return ("OPTIMAL", x_opt, (-opt_raw[0], opt_raw[1]), (wt2[:len(basis2)], basis2))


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


def solve_gc_zero_krull(a_orig, c_orig, b_target, d_target, target_min_S, max_cuts):
    m = len(b_target)
    a_all = [list(row) for row in a_orig]
    c_all = list(c_orig)
    W0 = len(a_orig)
    cut_M = []
    cuts = []
    step = 0
    while step <= max_cuts:
        step = step + 1
        fk = solve_farkas_cell(a_all, c_all, b_target, d_target)
        if fk[0] == "EMPTY":
            mu_f = fk[2]
            S_e = fk[3]
            max_orig = max(mu_f[:W0]) if W0 > 0 else 0
            sum_cuts = sum(mu_f[W0 + k] * cut_M[k] for k in range(len(cuts)))
            return ("EMPTY", cuts, mu_f, S_e, max_orig + sum_cuts)
        if fk[0] == "CERT" and fk[3] >= target_min_S:
            q_f = fk[1]
            mu_f = fk[2]
            S_f = fk[3]
            max_orig = max(mu_f[:W0]) if W0 > 0 else 0
            sum_cuts = sum(mu_f[W0 + k] * cut_M[k] for k in range(len(cuts)))
            M_fin = ceil_div_nonneg(max_orig + sum_cuts, q_f)
            return ("CERT", cuts, q_f, mu_f, S_f, M_fin)
        W = len(a_all)
        M_primal = []
        rhs_p = []
        for l in range(W):
            row = (
                [(a_all[l][j], 1) for j in range(m)]
                + [(-a_all[l][j], 1) for j in range(m)]
                + [(1, 1) if k == l else (0, 1) for k in range(W)]
            )
            M_primal.append(row)
            rhs_p.append((c_all[l], 1))
        cost_p = [(b_target[j], 1) for j in range(m)] + [(-b_target[j], 1) for j in range(m)] + [(0, 1)] * W
        pr = simplex_solve_eq(M_primal, rhs_p, cost_p)
        if pr[0] != "OPTIMAL":
            raise AssertionError("primal simplex did not reach optimal vertex")
        wt_p = pr[3][0]
        basis_p = pr[3][1]
        cut_found = False
        for r_idx in range(len(basis_p)):
            bvar = basis_p[r_idx]
            rhs_val = wt_p[r_idx][2 * m + W]
            if bvar < 2 * m and rhs_val[1] > 1:
                y_vec = [wt_p[r_idx][2 * m + l] for l in range(W)]
                lam_vec = [q_frac(yl) for yl in y_vec]
                vc_c = vec_to_int_cert(lam_vec)
                q_c = vc_c[0]
                mu_c = vc_c[1]
                g_vec = []
                for j in range(m):
                    sj = sum(mu_c[l] * a_all[l][j] for l in range(W))
                    g_vec.append(exact_div_int(sj, q_c))
                C_sum = sum(mu_c[l] * c_all[l] for l in range(W))
                c_gc = floordiv_int(C_sum, q_c)
                r_rem = C_sum - q_c * c_gc
                if r_rem < 1 or r_rem >= q_c:
                    raise AssertionError("GC cut remainder out of [1, q-1]")
                max_o = max(mu_c[:W0]) if W0 > 0 else 0
                sum_c = sum(mu_c[W0 + k] * cut_M[k] for k in range(len(cuts)))
                M_new = ceil_div_nonneg(max_o + sum_c, q_c)
                a_all.append(g_vec)
                c_all.append(c_gc)
                cut_M.append(M_new)
                cuts.append((g_vec, c_gc, q_c, mu_c, r_rem, M_new))
                cut_found = True
                break
        if not cut_found:
            raise AssertionError("integer vertex reached before target")
    raise AssertionError("exceeded max_cuts")


# ==============================================================================
# SECTION 3: EXACT F_9 & F_27 ARITHMETIC + FIB-PBASIS-WALL-v5 TUBE EXTRACTORS
# ==============================================================================

def poly_exact_sqrt_signed(P, p):
    if not P or p == 2:
        return None
    nsp = len(next(iter(P)))
    inv2 = inv_mod_p(2, p)
    for v_idx in range(nsp):
        d_max = max(k[v_idx] for k in P)
        if d_max == 0:
            continue
        dm_d = divmod_nonneg(d_max, 2)
        if dm_d[1] != 0:
            continue
        lc_t = {}
        for k in P:
            if k[v_idx] == d_max:
                lc_t[k] = P[k]
        lead_k = tuple(d_max if i == v_idx else 0 for i in range(nsp))
        if len(lc_t) == 1 and lead_k in lc_t:
            c_lc = lc_t[lead_k]
            inv_c = inv_mod_p(c_lc, p)
            P_mon = mp_scale(P, inv_c, p)
            d_half = dm_d[0]
            F = {tuple(d_half if i == v_idx else 0 for i in range(nsp)): 1}
            for step in range(1, d_half + 1):
                diff = mp_sub(P_mon, mp_pow(F, 2, nsp, p), p)
                target_deg = d_max - step
                for k in diff:
                    if k[v_idx] == target_deg:
                        nk_list = list(k)
                        nk_list[v_idx] = nk_list[v_idx] - d_half
                        nk = tuple(nk_list)
                        nf = mod_p(F.get(nk, 0) + diff[k] * inv2, p)
                        if nf == 0:
                            if nk in F:
                                del F[nk]
                        else:
                            F[nk] = nf
            if mp_pow(F, 2, nsp, p) == P_mon:
                return (c_lc, F)
    return None


def find_monic_var(P):
    n = len(next(iter(P)))
    for v_idx in range(n):
        d = max(k[v_idx] for k in P)
        if d == 0:
            continue
        lc_t = {}
        for k in P:
            if k[v_idx] == d:
                lc_t[k] = P[k]
        lead_k = tuple(d if i == v_idx else 0 for i in range(n))
        if len(lc_t) == 1 and lead_k in lc_t:
            return v_idx
    return -1


def poly_divmod_monic_var(A, B, var_idx, p):
    d = max(k[var_idx] for k in B)
    n = len(next(iter(B)))
    lead_k = tuple(d if i == var_idx else 0 for i in range(n))
    inv_lc = inv_mod_p(B[lead_k], p)
    Q = {}
    R = dict(A)
    while R:
        cands = [k for k in R if k[var_idx] >= d]
        if not cands:
            break
        k = max(cands, key=lambda t_key: (t_key[var_idx], t_key))
        v = R[k]
        qk_list = list(k)
        qk_list[var_idx] = qk_list[var_idx] - d
        qk = tuple(qk_list)
        fac = mod_p(v * inv_lc, p)
        nq = mod_p(Q.get(qk, 0) + fac, p)
        if nq == 0:
            if qk in Q:
                del Q[qk]
        else:
            Q[qk] = nq
        for bk in B:
            rk = tuple(qk[i] + bk[i] for i in range(n))
            nv = mod_p(R.get(rk, 0) - fac * B[bk], p)
            if nv == 0:
                if rk in R:
                    del R[rk]
            else:
                R[rk] = nv
    return (Q, R)


# ---- F_9 = F_3[i]/(i^2 + 1) arithmetic (for nested binary-quartic v5) ----

def f9_add(x, y):
    return (mod_p(x[0] + y[0], 3), mod_p(x[1] + y[1], 3))


def f9_sub(x, y):
    return (mod_p(x[0] - y[0], 3), mod_p(x[1] - y[1], 3))


def f9_mul(x, y):
    return (mod_p(x[0] * y[0] - x[1] * y[1], 3), mod_p(x[0] * y[1] + x[1] * y[0], 3))


def f9_conj(x):
    return (x[0], mod_p(-x[1], 3))


def f9_inv(x):
    cx = f9_conj(x)
    nrm = f9_mul(x, cx)[0]
    inv_n = inv_mod_p(nrm, 3)
    return (mod_p(cx[0] * inv_n, 3), mod_p(cx[1] * inv_n, 3))


def u9_trim(P):
    r = list(P)
    while r and r[len(r) - 1] == (0, 0):
        r.pop()
    return r


def u9_sub(A, B):
    n = len(A) if len(A) >= len(B) else len(B)
    return u9_trim([f9_sub(A[i] if i < len(A) else (0, 0), B[i] if i < len(B) else (0, 0)) for i in range(n)])


def u9_mul(A, B):
    if not A or not B:
        return []
    r = [(0, 0)] * (len(A) + len(B) - 1)
    for i in range(len(A)):
        a = A[i]
        if a == (0, 0):
            continue
        for j in range(len(B)):
            b = B[j]
            if b == (0, 0):
                continue
            r[i + j] = f9_add(r[i + j], f9_mul(a, b))
    return u9_trim(r)


def u9_divmod(A, B):
    R = u9_trim(A)
    BB = u9_trim(B)
    dB = len(BB) - 1
    inv_lc = f9_inv(BB[dB])
    if len(R) - 1 < dB:
        return ([], R)
    Q = [(0, 0)] * (len(R) - dB)
    while len(R) - 1 >= dB:
        deg_r = len(R) - 1
        fac = f9_mul(R[deg_r], inv_lc)
        sh = deg_r - dB
        Q[sh] = f9_add(Q[sh], fac)
        for j in range(dB + 1):
            R[sh + j] = f9_sub(R[sh + j], f9_mul(fac, BB[j]))
        R = u9_trim(R)
    return (u9_trim(Q), R)


def u9_monic(A):
    AA = u9_trim(A)
    if not AA:
        return []
    inv_lc = f9_inv(AA[len(AA) - 1])
    return [f9_mul(a, inv_lc) for a in AA]


def u9_gcd(A, B):
    a = u9_trim(A)
    b = u9_trim(B)
    while b:
        dm = u9_divmod(a, b)
        a = b
        b = dm[1]
    return u9_monic(a)


def u9_xgcd(A, B):
    a = u9_trim(A)
    b = u9_trim(B)
    u0 = [(1, 0)]
    u1 = []
    v0 = []
    v1 = [(1, 0)]
    while b:
        dm = u9_divmod(a, b)
        q = dm[0]
        r = dm[1]
        a = b
        b = r
        nu = u9_sub(u0, u9_mul(q, u1))
        u0 = u1
        u1 = nu
        nv = u9_sub(v0, u9_mul(q, v1))
        v0 = v1
        v1 = nv
    inv_lc = f9_inv(a[len(a) - 1])
    return ([f9_mul(x, inv_lc) for x in a], [f9_mul(x, inv_lc) for x in u0], [f9_mul(x, inv_lc) for x in v0])


def u9_powmod(base, e, modP):
    r = [(1, 0)]
    b = u9_divmod(base, modP)[1]
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = u9_divmod(u9_mul(r, b), modP)[1]
        ee = ee >> 1
        if ee > 0:
            b = u9_divmod(u9_mul(b, b), modP)[1]
    return r


def u9_deriv(A):
    return u9_trim([(mod_p(A[i][0] * i, 3), mod_p(A[i][1] * i, 3)) for i in range(1, len(A))])


def u9_conj(A):
    return u9_trim([f9_conj(a) for a in A])


def u9_factor_sqfree(f):
    rem = u9_monic(f)
    irreds = []
    d = 1
    x_poly = [(0, 0), (1, 0)]
    x_pow = x_poly
    while len(rem) - 1 >= 2 * d:
        x_pow = u9_powmod(x_pow, 9, rem)
        g = u9_gcd(u9_sub(x_pow, x_poly), rem)
        if len(g) > 1:
            stack = [g]
            seed = 0
            while stack:
                h = stack.pop()
                if len(h) - 1 == d:
                    irreds.append(h)
                    continue
                split_done = False
                while not split_done:
                    seed = seed + 1
                    dm0 = divmod_nonneg(seed, 3)
                    s0 = dm0[1]
                    dm1 = divmod_nonneg(dm0[0], 3)
                    s1 = dm1[1]
                    dm2 = divmod_nonneg(dm1[0], 3)
                    s2 = dm2[1]
                    s3 = mod_p(dm2[0], 3)
                    T = u9_trim([(s0, s1), (1, s2), (0, s3)])
                    g1 = u9_gcd(T, h)
                    if 1 < len(g1) < len(h):
                        stack.append(g1)
                        stack.append(u9_divmod(h, g1)[0])
                        split_done = True
                        break
                    exp_h = exact_div_int(pow_int(9, d) - 1, 2)
                    g2 = u9_gcd(u9_sub(u9_powmod(T, exp_h, h), [(1, 0)]), h)
                    if 1 < len(g2) < len(h):
                        stack.append(g2)
                        stack.append(u9_divmod(h, g2)[0])
                        split_done = True
            rem = u9_divmod(rem, g)[0]
            x_pow = u9_divmod(x_pow, rem)[1]
        d = d + 1
    if len(rem) > 1:
        irreds.append(rem)
    return irreds


def mp9_add(A, B):
    r = dict(A)
    for k in B:
        nv = f9_add(r.get(k, (0, 0)), B[k])
        if nv == (0, 0):
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp9_sub(A, B):
    r = dict(A)
    for k in B:
        nv = f9_sub(r.get(k, (0, 0)), B[k])
        if nv == (0, 0):
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp9_mul(A, B, max_other_deg, main_idx):
    if not A or not B:
        return {}
    r = {}
    for k1 in A:
        od1 = sum(k1[i] for i in range(len(k1)) if i != main_idx)
        if max_other_deg >= 0 and od1 > max_other_deg:
            continue
        v1 = A[k1]
        for k2 in B:
            if max_other_deg >= 0:
                od2 = sum(k2[i] for i in range(len(k2)) if i != main_idx)
                if od1 + od2 > max_other_deg:
                    continue
            k = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = f9_add(r.get(k, (0, 0)), f9_mul(v1, B[k2]))
            if nv == (0, 0):
                if k in r:
                    del r[k]
            else:
                r[k] = nv
    return r


def mp9_conj(A):
    out = {}
    for k in A:
        out[k] = f9_conj(A[k])
    return out


def shift_poly_f9(P, main_idx, shifts):
    n = len(next(iter(P)))
    res = {}
    for k in P:
        cur = {tuple(k[main_idx] if j == main_idx else 0 for j in range(n)): P[k]}
        for i in range(n):
            if i == main_idx or k[i] == 0:
                continue
            if shifts[i] == 0:
                cur = mp9_mul(cur, {tuple(k[i] if j == i else 0 for j in range(n)): (1, 0)}, -1, main_idx)
            else:
                lin = {tuple(1 if j == i else 0 for j in range(n)): (1, 0), tuple([0] * n): (mod_p(shifts[i], 3), 0)}
                pw_i = 0
                while pw_i < k[i]:
                    cur = mp9_mul(cur, lin, -1, main_idx)
                    pw_i = pw_i + 1
        res = mp9_add(res, cur)
    return res


def extract_f9_norm_t1(S_full, e0, max_t_lift):
    nfull = len(next(iter(S_full)))
    nsp = nfull - 1
    layers = poly_t_layers(S_full)
    S0 = layers[e0]
    main_idx = -1
    deg2D = -1
    lc = 1
    for v_idx in range(nsp):
        d = max(k[v_idx] for k in S0)
        if d < 2 or divmod_nonneg(d, 2)[1] != 0:
            continue
        lc_t = {k: S0[k] for k in S0 if k[v_idx] == d}
        lead_k = tuple(d if i == v_idx else 0 for i in range(nsp))
        if len(lc_t) == 1 and lead_k in lc_t:
            main_idx = v_idx
            deg2D = d
            lc = lc_t[lead_k]
            break
    if main_idx == -1:
        return None
    inv_lc = inv_mod_p(lc, 3)
    S_mon0 = {k: (mod_p(S0[k] * inv_lc, 3), 0) for k in S0}
    max_od = max(sum(k[i] for i in range(nsp) if i != main_idx) for k in S_mon0)
    other_vars = [i for i in range(nsp) if i != main_idx]
    pt_found = None
    s_uni = None
    for idx in range(pow_int(3, len(other_vars))):
        a = [0] * nsp
        tmp = idx
        for ov in other_vars:
            dm_t = divmod_nonneg(tmp, 3)
            a[ov] = dm_t[1]
            tmp = dm_t[0]
        u_poly = [(0, 0)] * (deg2D + 1)
        for k in S_mon0:
            prod = S_mon0[k][0]
            for ov in other_vars:
                if k[ov] > 0:
                    prod = mod_p(prod * pow_mod_p(a[ov], k[ov], 3), 3)
            u_poly[k[main_idx]] = f9_add(u_poly[k[main_idx]], (prod, 0))
        u_poly = u9_trim(u_poly)
        if len(u_poly) - 1 == deg2D and len(u9_gcd(u_poly, u9_deriv(u_poly))) == 1:
            pt_found = a
            s_uni = u_poly
            break
    if pt_found is None:
        return None
    irrs = u9_factor_sqfree(s_uni)
    used = [False] * len(irrs)
    pairs = []
    for i in range(len(irrs)):
        if used[i]:
            continue
        ci = u9_conj(irrs[i])
        if ci == irrs[i]:
            return None
        j_hit = -1
        for j in range(i + 1, len(irrs)):
            if not used[j] and irrs[j] == ci:
                j_hit = j
                break
        if j_hit == -1:
            return None
        used[i] = True
        used[j_hit] = True
        pairs.append((irrs[i], irrs[j_hit]))
    S0_sh = shift_poly_f9(S_mon0, main_idx, pt_found)
    neg_pt = [mod_p(-x, 3) for x in pt_found]
    cands = []
    nmasks = 1 << (len(pairs) - 1) if len(pairs) > 1 else 1
    for mask in range(nmasks):
        f0 = [(1, 0)]
        for idx_p in range(len(pairs)):
            side = 0 if idx_p == 0 else ((mask >> (idx_p - 1)) & 1)
            f0 = u9_mul(f0, pairs[idx_p][side])
        xg = u9_xgcd(f0, u9_conj(f0))
        if len(xg[0]) != 1:
            continue
        v_bz = xg[2]
        F_cur = {}
        for e_x in range(len(f0)):
            if f0[e_x] != (0, 0):
                F_cur[tuple(e_x if i == main_idx else 0 for i in range(nsp))] = f0[e_x]
        for deg in range(1, max_od + 1):
            err = mp9_sub(S0_sh, mp9_mul(F_cur, mp9_conj(F_cur), deg, main_idx))
            buckets = {}
            for k in err:
                if sum(k[i] for i in range(nsp) if i != main_idx) == deg:
                    okey = tuple(0 if i == main_idx else k[i] for i in range(nsp))
                    if okey not in buckets:
                        buckets[okey] = [(0, 0)] * (deg2D + 1)
                    buckets[okey][k[main_idx]] = f9_add(buckets[okey][k[main_idx]], err[k])
            for okey in buckets:
                ep = u9_trim(buckets[okey])
                if not ep:
                    continue
                dF = u9_divmod(u9_mul(v_bz, ep), f0)[1]
                for e_x in range(len(dF)):
                    if dF[e_x] != (0, 0):
                        nk_l = list(okey)
                        nk_l[main_idx] = e_x
                        nk = tuple(nk_l)
                        nv = f9_add(F_cur.get(nk, (0, 0)), dF[e_x])
                        if nv == (0, 0):
                            if nk in F_cur:
                                del F_cur[nk]
                        else:
                            F_cur[nk] = nv
        if mp9_mul(F_cur, mp9_conj(F_cur), -1, main_idx) == S0_sh:
            F0_orig = shift_poly_f9(F_cur, main_idx, neg_pt)
            A0 = {k: F0_orig[k][0] for k in F0_orig if F0_orig[k][0] != 0}
            B0 = {k: F0_orig[k][1] for k in F0_orig if F0_orig[k][1] != 0}
            sqA = poly_exact_sqrt_signed(A0, 3)
            sqB = poly_exact_sqrt_signed(B0, 3)
            score = (1 if sqA is not None else 0) + (1 if sqB is not None else 0)
            cands.append((score, F_cur, f0, v_bz))
    if not cands:
        return None
    best = cands[0]
    for item in cands:
        if item[0] > best[0]:
            best = item
    F0_sh = best[1]
    f0_win = best[2]
    v_bz_win = best[3]
    F0_bar_sh = mp9_conj(F0_sh)
    F_layers = {0: F0_sh}
    for j in range(1, max_t_lift + 1):
        Sj_fp = layers.get(e0 + j, {})
        Ej = shift_poly_f9({k: (mod_p(Sj_fp[k] * inv_lc, 3), 0) for k in Sj_fp}, main_idx, pt_found) if Sj_fp else {}
        for a in range(1, j):
            if a in F_layers and (j - a) in F_layers:
                Ej = mp9_sub(Ej, mp9_mul(F_layers[a], mp9_conj(F_layers[j - a]), -1, main_idx))
        if not Ej:
            continue
        Fj = {}
        ej_od = max(sum(k[i] for i in range(nsp) if i != main_idx) for k in Ej)
        max_od_j = max_od if max_od >= ej_od else ej_od
        ok = True
        for deg in range(0, max_od_j + 1):
            lhs_c = mp9_add(mp9_mul(F0_sh, mp9_conj(Fj), deg, main_idx), mp9_mul(F0_bar_sh, Fj, deg, main_idx))
            err = mp9_sub(Ej, lhs_c)
            buckets = {}
            for k in err:
                if sum(k[i] for i in range(nsp) if i != main_idx) == deg:
                    if k[main_idx] >= deg2D:
                        ok = False
                        break
                    okey = tuple(0 if i == main_idx else k[i] for i in range(nsp))
                    if okey not in buckets:
                        buckets[okey] = [(0, 0)] * (deg2D + 1)
                    buckets[okey][k[main_idx]] = f9_add(buckets[okey][k[main_idx]], err[k])
            if not ok:
                break
            for okey in buckets:
                ep = u9_trim(buckets[okey])
                if not ep:
                    continue
                dF = u9_divmod(u9_mul(v_bz_win, ep), f0_win)[1]
                for e_x in range(len(dF)):
                    if dF[e_x] != (0, 0):
                        nk_l = list(okey)
                        nk_l[main_idx] = e_x
                        nk = tuple(nk_l)
                        nv = f9_add(Fj.get(nk, (0, 0)), dF[e_x])
                        if nv == (0, 0):
                            if nk in Fj:
                                del Fj[nk]
                        else:
                            Fj[nk] = nv
        if not ok:
            break
        chk = mp9_add(mp9_mul(F0_sh, mp9_conj(Fj), -1, main_idx), mp9_mul(F0_bar_sh, Fj, -1, main_idx))
        if chk == Ej:
            F_layers[j] = Fj
        else:
            break
    P1 = {}
    P2 = {}
    for j in F_layers:
        Fl_o = shift_poly_f9(F_layers[j], main_idx, neg_pt)
        for k in Fl_o:
            v = Fl_o[k]
            if v[0] != 0:
                P1[(j,) + k] = v[0]
            if v[1] != 0:
                P2[(j,) + k] = v[1]
    return (lc, P1, P2)


# ---- F_27 = F_3[w]/(w^3 + 2w + 1) arithmetic (for ternary cubic norm v5A!) ----

def f27_add(x, y):
    return (mod_p(x[0] + y[0], 3), mod_p(x[1] + y[1], 3), mod_p(x[2] + y[2], 3))


def f27_sub(x, y):
    return (mod_p(x[0] - y[0], 3), mod_p(x[1] - y[1], 3), mod_p(x[2] - y[2], 3))


def f27_mul(x, y):
    # w^3 = w + 2 (mod 3), w^4 = w^2 + 2w
    r0 = x[0] * y[0]
    r1 = x[0] * y[1] + x[1] * y[0]
    r2 = x[0] * y[2] + x[1] * y[1] + x[2] * y[0]
    r3 = x[1] * y[2] + x[2] * y[1]
    r4 = x[2] * y[2]
    r2 = r2 + r4
    r1 = r1 + 2 * r4 + r3
    r0 = r0 + 2 * r3
    return (mod_p(r0, 3), mod_p(r1, 3), mod_p(r2, 3))


def f27_frob(x):
    # sigma(a + b w + c w^2) = a + b(w + 2) + c(w^2 + w + 1)
    return (mod_p(x[0] + 2 * x[1] + x[2], 3), mod_p(x[1] + x[2], 3), x[2])


def f27_tr(x):
    s1 = f27_frob(x)
    s2 = f27_frob(s1)
    return f27_add(f27_add(x, s1), s2)[0]


def f27_inv(x):
    s1 = f27_frob(x)
    s2 = f27_frob(s1)
    cof = f27_mul(s1, s2)
    nrm = f27_mul(x, cof)[0]
    inv_n = inv_mod_p(nrm, 3)
    return (mod_p(cof[0] * inv_n, 3), mod_p(cof[1] * inv_n, 3), mod_p(cof[2] * inv_n, 3))


def u27_trim(P):
    r = list(P)
    while r and r[len(r) - 1] == (0, 0, 0):
        r.pop()
    return r


def u27_sub(A, B):
    n = len(A) if len(A) >= len(B) else len(B)
    return u27_trim([f27_sub(A[i] if i < len(A) else (0, 0, 0), B[i] if i < len(B) else (0, 0, 0)) for i in range(n)])


def u27_mul(A, B):
    if not A or not B:
        return []
    r = [(0, 0, 0)] * (len(A) + len(B) - 1)
    for i in range(len(A)):
        a = A[i]
        if a == (0, 0, 0):
            continue
        for j in range(len(B)):
            b = B[j]
            if b == (0, 0, 0):
                continue
            r[i + j] = f27_add(r[i + j], f27_mul(a, b))
    return u27_trim(r)


def u27_divmod(A, B):
    R = u27_trim(A)
    BB = u27_trim(B)
    dB = len(BB) - 1
    inv_lc = f27_inv(BB[dB])
    if len(R) - 1 < dB:
        return ([], R)
    Q = [(0, 0, 0)] * (len(R) - dB)
    while len(R) - 1 >= dB:
        deg_r = len(R) - 1
        fac = f27_mul(R[deg_r], inv_lc)
        sh = deg_r - dB
        Q[sh] = f27_add(Q[sh], fac)
        for j in range(dB + 1):
            R[sh + j] = f27_sub(R[sh + j], f27_mul(fac, BB[j]))
        R = u27_trim(R)
    return (u27_trim(Q), R)


def u27_monic(A):
    AA = u27_trim(A)
    if not AA:
        return []
    inv_lc = f27_inv(AA[len(AA) - 1])
    return [f27_mul(a, inv_lc) for a in AA]


def u27_gcd(A, B):
    a = u27_trim(A)
    b = u27_trim(B)
    while b:
        dm = u27_divmod(a, b)
        a = b
        b = dm[1]
    return u27_monic(a)


def u27_xgcd(A, B):
    a = u27_trim(A)
    b = u27_trim(B)
    u0 = [(1, 0, 0)]
    u1 = []
    v0 = []
    v1 = [(1, 0, 0)]
    while b:
        dm = u27_divmod(a, b)
        q = dm[0]
        r = dm[1]
        a = b
        b = r
        nu = u27_sub(u0, u27_mul(q, u1))
        u0 = u1
        u1 = nu
        nv = u27_sub(v0, u27_mul(q, v1))
        v0 = v1
        v1 = nv
    inv_lc = f27_inv(a[len(a) - 1])
    return ([f27_mul(x, inv_lc) for x in a], [f27_mul(x, inv_lc) for x in u0], [f27_mul(x, inv_lc) for x in v0])


def u27_powmod(base, e, modP):
    r = [(1, 0, 0)]
    b = u27_divmod(base, modP)[1]
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = u27_divmod(u27_mul(r, b), modP)[1]
        ee = ee >> 1
        if ee > 0:
            b = u27_divmod(u27_mul(b, b), modP)[1]
    return r


def u27_deriv(A):
    return u27_trim([(mod_p(A[i][0] * i, 3), mod_p(A[i][1] * i, 3), mod_p(A[i][2] * i, 3)) for i in range(1, len(A))])


def u27_frob(A):
    return u27_trim([f27_frob(a) for a in A])


def u27_factor_sqfree(f):
    rem = u27_monic(f)
    irreds = []
    d = 1
    x_poly = [(0, 0, 0), (1, 0, 0)]
    x_pow = x_poly
    while len(rem) - 1 >= 2 * d:
        x_pow = u27_powmod(x_pow, 27, rem)
        g = u27_gcd(u27_sub(x_pow, x_poly), rem)
        if len(g) > 1:
            stack = [g]
            seed = 0
            while stack:
                h = stack.pop()
                if len(h) - 1 == d:
                    irreds.append(h)
                    continue
                split_done = False
                while not split_done:
                    seed = seed + 1
                    dm0 = divmod_nonneg(seed, 3)
                    s0 = dm0[1]
                    dm1 = divmod_nonneg(dm0[0], 3)
                    s1 = dm1[1]
                    dm2 = divmod_nonneg(dm1[0], 3)
                    s2 = dm2[1]
                    s3 = mod_p(dm2[0], 3)
                    T = u27_trim([(s0, s1, s2), (1, s3, 0)])
                    g1 = u27_gcd(T, h)
                    if 1 < len(g1) < len(h):
                        stack.append(g1)
                        stack.append(u27_divmod(h, g1)[0])
                        split_done = True
                        break
                    exp_h = exact_div_int(pow_int(27, d) - 1, 2)
                    g2 = u27_gcd(u27_sub(u27_powmod(T, exp_h, h), [(1, 0, 0)]), h)
                    if 1 < len(g2) < len(h):
                        stack.append(g2)
                        stack.append(u27_divmod(h, g2)[0])
                        split_done = True
            rem = u27_divmod(rem, g)[0]
            x_pow = u27_divmod(x_pow, rem)[1]
        d = d + 1
    if len(rem) > 1:
        irreds.append(rem)
    return irreds


def mp27_add(A, B):
    r = dict(A)
    for k in B:
        nv = f27_add(r.get(k, (0, 0, 0)), B[k])
        if nv == (0, 0, 0):
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp27_sub(A, B):
    r = dict(A)
    for k in B:
        nv = f27_sub(r.get(k, (0, 0, 0)), B[k])
        if nv == (0, 0, 0):
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp27_mul(A, B, max_other_deg, main_idx):
    if not A or not B:
        return {}
    r = {}
    for k1 in A:
        od1 = sum(k1[i] for i in range(len(k1)) if i != main_idx)
        if max_other_deg >= 0 and od1 > max_other_deg:
            continue
        v1 = A[k1]
        for k2 in B:
            if max_other_deg >= 0:
                od2 = sum(k2[i] for i in range(len(k2)) if i != main_idx)
                if od1 + od2 > max_other_deg:
                    continue
            k = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = f27_add(r.get(k, (0, 0, 0)), f27_mul(v1, B[k2]))
            if nv == (0, 0, 0):
                if k in r:
                    del r[k]
            else:
                r[k] = nv
    return r


def mp27_frob(A):
    out = {}
    for k in A:
        out[k] = f27_frob(A[k])
    return out


def mp27_norm(F, max_od, main_idx):
    F1 = mp27_frob(F)
    F2 = mp27_frob(F1)
    return mp27_mul(F, mp27_mul(F1, F2, max_od, main_idx), max_od, main_idx)


def shift_poly_f27(P, main_idx, shifts):
    n = len(next(iter(P)))
    res = {}
    for k in P:
        cur = {tuple(k[main_idx] if j == main_idx else 0 for j in range(n)): P[k]}
        for i in range(n):
            if i == main_idx or k[i] == 0:
                continue
            if shifts[i] == 0:
                cur = mp27_mul(cur, {tuple(k[i] if j == i else 0 for j in range(n)): (1, 0, 0)}, -1, main_idx)
            else:
                lin = {tuple(1 if j == i else 0 for j in range(n)): (1, 0, 0), tuple([0] * n): (mod_p(shifts[i], 3), 0, 0)}
                pw_i = 0
                while pw_i < k[i]:
                    cur = mp27_mul(cur, lin, -1, main_idx)
                    pw_i = pw_i + 1
        res = mp27_add(res, cur)
    return res


def extract_f27_ternary_cubic_norm(S_full):
    layers = poly_t_layers(S_full)
    S0 = layers[0]
    S_mon0 = {k: (S0[k], 0, 0) for k in S0}
    pt_found = None
    s_uni = None
    for ay in range(3):
        for az in range(3):
            up = [(0, 0, 0)] * 10
            for k in S_mon0:
                pr = mod_p(S_mon0[k][0] * pow_mod_p(ay, k[1], 3) * pow_mod_p(az, k[2], 3), 3)
                up[k[0]] = f27_add(up[k[0]], (pr, 0, 0))
            up = u27_trim(up)
            if len(up) == 10 and len(u27_gcd(up, u27_deriv(up))) == 1:
                pt_found = [0, ay, az]
                s_uni = up
                break
        if pt_found is not None:
            break
    if pt_found is None:
        return None
    irrs = u27_factor_sqfree(s_uni)
    used = [False] * len(irrs)
    triples = []
    for i in range(len(irrs)):
        if used[i]:
            continue
        s1 = u27_frob(irrs[i])
        s2 = u27_frob(s1)
        j1 = -1
        j2 = -1
        for j in range(len(irrs)):
            if not used[j] and irrs[j] == s1:
                j1 = j
            if not used[j] and irrs[j] == s2:
                j2 = j
        used[i] = True
        used[j1] = True
        used[j2] = True
        triples.append((irrs[i], irrs[j1], irrs[j2]))
    S0_sh = shift_poly_f27(S_mon0, 0, pt_found)
    neg_pt = [mod_p(-x, 3) for x in pt_found]
    F0_sh = None
    f0_win = None
    v_bz_win = None
    nt = len(triples)
    nmasks = pow_int(3, nt - 1) if nt > 1 else 1
    for mask in range(nmasks):
        f0 = [(1, 0, 0)]
        tmp = mask
        for idx_t in range(nt):
            if idx_t == 0:
                side = 0
            else:
                dm_m = divmod_nonneg(tmp, 3)
                side = dm_m[1]
                tmp = dm_m[0]
            f0 = u27_mul(f0, triples[idx_t][side])
        f0_s1 = u27_frob(f0)
        cof0 = u27_mul(f0_s1, u27_frob(f0_s1))
        xg = u27_xgcd(f0, cof0)
        if len(xg[0]) != 1:
            continue
        v_bz = xg[2]
        F_cur = {(e, 0, 0): f0[e] for e in range(len(f0)) if f0[e] != (0, 0, 0)}
        for deg in range(1, 10):
            err = mp27_sub(S0_sh, mp27_norm(F_cur, deg, 0))
            buckets = {}
            for k in err:
                if k[1] + k[2] == deg:
                    okey = (0, k[1], k[2])
                    if okey not in buckets:
                        buckets[okey] = [(0, 0, 0)] * 10
                    buckets[okey][k[0]] = f27_add(buckets[okey][k[0]], err[k])
            for okey in buckets:
                ep = u27_trim(buckets[okey])
                if not ep:
                    continue
                dF = u27_divmod(u27_mul(v_bz, ep), f0)[1]
                for ex in range(len(dF)):
                    if dF[ex] != (0, 0, 0):
                        nk = (ex, okey[1], okey[2])
                        nv = f27_add(F_cur.get(nk, (0, 0, 0)), dF[ex])
                        if nv == (0, 0, 0):
                            if nk in F_cur:
                                del F_cur[nk]
                        else:
                            F_cur[nk] = nv
        if mp27_norm(F_cur, -1, 0) == S0_sh:
            F0_sh = F_cur
            f0_win = f0
            v_bz_win = v_bz
            break
    if F0_sh is None:
        return None
    F0_s1 = mp27_frob(F0_sh)
    cof_sh = mp27_mul(F0_s1, mp27_frob(F0_s1), -1, 0)
    E1 = shift_poly_f27({k: (layers[1][k], 0, 0) for k in layers[1]}, 0, pt_found)
    tr_t = E1.get((9, 0, 0), (0, 0, 0))[0]
    F0_orig = shift_poly_f27(F0_sh, 0, neg_pt)
    best_F = None
    best_diff = -1
    for a0 in range(3):
        for a1 in range(3):
            for a2 in range(3):
                al = (a0, a1, a2)
                if f27_tr(al) != tr_t:
                    continue
                Fj = {(3, 0, 0): al} if al != (0, 0, 0) else {}
                ok = True
                for deg in range(10):
                    t0c = mp27_mul(Fj, cof_sh, deg, 0)
                    t1c = mp27_frob(t0c)
                    t2c = mp27_frob(t1c)
                    err = mp27_sub(E1, mp27_add(mp27_add(t0c, t1c), t2c))
                    buckets = {}
                    for k in err:
                        if k[1] + k[2] == deg:
                            if k[0] >= 9:
                                ok = False
                                break
                            okey = (0, k[1], k[2])
                            if okey not in buckets:
                                buckets[okey] = [(0, 0, 0)] * 10
                            buckets[okey][k[0]] = f27_add(buckets[okey][k[0]], err[k])
                    if not ok:
                        break
                    for okey in buckets:
                        ep = u27_trim(buckets[okey])
                        if not ep:
                            continue
                        dF = u27_divmod(u27_mul(v_bz_win, ep), f0_win)[1]
                        for ex in range(len(dF)):
                            if dF[ex] != (0, 0, 0):
                                nk = (ex, okey[1], okey[2])
                                nv = f27_add(Fj.get(nk, (0, 0, 0)), dF[ex])
                                if nv == (0, 0, 0):
                                    if nk in Fj:
                                        del Fj[nk]
                                else:
                                    Fj[nk] = nv
                if not ok:
                    continue
                t0f = mp27_mul(Fj, cof_sh, -1, 0)
                t1f = mp27_frob(t0f)
                t2f = mp27_frob(t1f)
                if mp27_add(mp27_add(t0f, t1f), t2f) == E1:
                    F_cand = {(0,) + k: F0_orig[k] for k in F0_orig}
                    Fj_orig = shift_poly_f27(Fj, 0, neg_pt)
                    for k in Fj_orig:
                        F_cand[(1,) + k] = Fj_orig[k]
                    N_cand = {k: v[0] for k, v in mp27_norm(F_cand, -1, 1).items() if v[0] != 0}
                    dsz = len(mp_sub(S_full, N_cand, 3))
                    if best_diff == -1 or dsz < best_diff:
                        best_diff = dsz
                        best_F = F_cand
    return best_F


def mat3_inv_mod_p(M, p):
    A = [list(M[i]) + [1 if j == i else 0 for j in range(3)] for i in range(3)]
    for col in range(3):
        piv = -1
        for r in range(col, 3):
            if mod_p(A[r][col], p) != 0:
                piv = r
                break
        if piv == -1:
            return None
        tmp = A[col]
        A[col] = A[piv]
        A[piv] = tmp
        inv_pv = inv_mod_p(A[col][col], p)
        A[col] = [mod_p(v * inv_pv, p) for v in A[col]]
        for r in range(3):
            if r == col:
                continue
            fac = A[r][col]
            if fac != 0:
                A[r] = [mod_p(A[r][c] - fac * A[col][c], p) for c in range(6)]
    return [row[3:] for row in A]


# ==============================================================================
# SECTION 4: EXP 1 - TERNARY+ ANISOTROPIC TUBE DISCOVERY (FIB-PBASIS-WALL-v5)
# ==============================================================================

def run_exp1():
    checks = 0
    t4 = mp_var(0, 4)
    X = mp_var(1, 4)
    Y = mp_var(2, 4)
    Z = mp_var(3, 4)
    U1 = mp_sub(mp_add(mp_pow(X, 3, 4, 3), mp_mul(t4, mp_pow(Y, 3, 4, 3), 3), 3), mp_pow(Z, 2, 4, 3), 3)
    U2 = mp_sub(mp_add(mp_pow(Y, 3, 4, 3), mp_mul(t4, mp_pow(Z, 3, 4, 3), 3), 3), mp_pow(X, 2, 4, 3), 3)
    U3 = mp_sub(mp_add(mp_pow(Z, 3, 4, 3), mp_mul(t4, mp_pow(X, 3, 4, 3), 3), 3), mp_pow(Y, 2, 4, 3), 3)

    # 1A: Blind F_3[t] Hessian-Gram Kernel-Peeling (v5B) on verbatim #286 BOSS-R18-3A-1 (42 mons)!
    V1_t = mp_add(U1, U2, 3)
    V2_t = mp_add(mp_sub(U1, U2, 3), U3, 3)
    V3_t = mp_add(U3, U1, 3)
    S_3A1 = mp_add(
        mp_add(mp_pow(V1_t, 2, 4, 3), mp_pow(V2_t, 2, 4, 3), 3),
        mp_mul(t4, mp_add(mp_pow(V3_t, 2, 4, 3), mp_pow(t4, 6, 4, 3), 3), 3),
        3,
    )
    Vs = [mp_div_var(mp_deriv_var(S_3A1, k, 3), k) for k in (1, 2, 3)]
    H0 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    H1 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            dv = mp_div_var(mp_deriv_var(Vs[i], j + 1, 3), j + 1)
            for k in dv:
                if k[1:] != (0, 0, 0):
                    raise AssertionError("Hessian entry must be spatial constant")
                if k[0] == 0:
                    H0[i][j] = dv[k]
                elif k[0] == 1:
                    H1[i][j] = dv[k]
    w3 = None
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if a == 0 and b == 0 and c == 0:
                    continue
                v = [a, b, c]
                ok_k = True
                for r in range(3):
                    if mod_p(H0[r][0] * v[0] + H0[r][1] * v[1] + H0[r][2] * v[2], 3) != 0:
                        ok_k = False
                        break
                if ok_k:
                    w3 = v
                    break
            if w3 is not None:
                break
        if w3 is not None:
            break
    if w3 is None:
        raise AssertionError("kernel of H0 not found")
    w3V = {}
    for i in range(3):
        if w3[i] != 0:
            w3V = mp_add(w3V, mp_scale(Vs[i], w3[i], 3), 3)
    W3 = mp_div_var(w3V, 0)
    if W3 is None or not poly_eq_sign(W3, V3_t, 3):
        raise AssertionError("BOSS-R18-3A-1 blind W3 extraction failed")
    denom3 = 0
    for i in range(3):
        for j in range(3):
            denom3 = mod_p(denom3 + w3[i] * H1[i][j] * w3[j], 3)
    c3 = inv_mod_p(2 * denom3, 3)
    S_after_3 = mp_sub(S_3A1, mp_mul(t4, mp_scale(mp_pow(W3, 2, 4, 3), c3, 3), 3), 3)
    Vs2 = [mp_div_var(mp_deriv_var(S_after_3, k, 3), k) for k in (1, 2, 3)]
    i0 = 0
    i1 = 1
    det2 = mod_p(H0[0][0] * H0[1][1] - H0[0][1] * H0[1][0], 3)
    inv_2det = inv_mod_p(2 * det2, 3)
    q00 = mod_p(inv_2det * H0[i1][i1], 3)
    q01 = mod_p(inv_2det * (-H0[i0][i1]), 3)
    q11 = mod_p(inv_2det * H0[i0][i0], 3)
    shift = mod_p(q01 * inv_mod_p(q00, 3), 3)
    W1 = mp_add(Vs2[i0], mp_scale(Vs2[i1], shift, 3), 3)
    W2 = Vs2[i1]
    d1 = q00
    d2 = mod_p(q11 - q01 * shift, 3)
    if mod_p(-d1 * d2, 3) != 2:
        raise AssertionError("Recovered binary form not anisotropic mod 3")
    S_ev_rec = mp_add(mp_scale(mp_pow(W1, 2, 4, 3), d1, 3), mp_scale(mp_pow(W2, 2, 4, 3), d2, 3), 3)
    if mp_sub(S_after_3, S_ev_rec, 3) != mp_pow(t4, 7, 4, 3):
        raise AssertionError("BOSS-R18-3A-1 blind full residual != t^7")
    checks = checks + 4

    # 1B: Blind Nested F_9-norm + pure-power lift (v5) on verbatim #286 BOSS-R18-3A-2 (76 mons)!
    A12 = mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3)
    S_3A2 = mp_add(
        mp_add(mp_pow(A12, 2, 4, 3), mp_pow(U3, 4, 4, 3), 3),
        mp_add(mp_mul(mp_pow(t4, 3, 4, 3), A12, 3), mp_pow(t4, 14, 4, 3), 3),
        3,
    )
    res_L1 = extract_f9_norm_t1(S_3A2, 0, 1)
    if res_L1 is None:
        raise AssertionError("BOSS-R18-3A-2 Level-1 F_9 extraction failed")
    P_cand = (res_L1[1], res_L1[2])
    U3_rec = None
    for P_try in P_cand:
        ly_p = poly_t_layers(P_try)
        sq_p = poly_exact_sqrt_signed(ly_p[0], 3)
        if sq_p is not None:
            cB = sq_p[0]
            U3_0 = sq_p[1]
            dm3 = poly_divmod_monic_var(ly_p[1], U3_0, find_monic_var(U3_0), 3)
            if not dm3[1]:
                inv_2cB = inv_mod_p(2 * cB, 3)
                U3_rec = {(0,) + k: U3_0[k] for k in U3_0}
                for k in dm3[0]:
                    U3_rec[(1,) + k] = mod_p(dm3[0][k] * inv_2cB, 3)
                break
    if U3_rec is None or not poly_eq_sign(U3_rec, U3, 3):
        raise AssertionError("BOSS-R18-3A-2 blind U3 recovery failed")
    S_rem = mp_sub(S_3A2, mp_pow(U3_rec, 4, 4, 3), 3)
    sqA = poly_exact_sqrt_signed(poly_t_layers(S_rem)[0], 3)
    if sqA is None or sqA[0] != 1:
        raise AssertionError("BOSS-R18-3A-2 A12^2 square root failed")
    A12_0 = sqA[1]
    lv_a = find_monic_var(A12_0)
    A12_rec = {(0,) + k: A12_0[k] for k in A12_0}
    for j in (1, 2):
        r_try = mp_sub(S_rem, mp_pow(A12_rec, 2, 4, 3), 3)
        lr = poly_t_layers(r_try)
        if j not in lr:
            continue
        dmj = poly_divmod_monic_var(lr[j], A12_0, lv_a, 3)
        if dmj[1]:
            raise AssertionError("A12 t-adic lift non-exact")
        for k in dmj[0]:
            A12_rec[(j,) + k] = mod_p(dmj[0][k] * 2, 3)
    if not poly_eq_sign(A12_rec, A12, 3):
        raise AssertionError("BOSS-R18-3A-2 full A12 recovery failed")
    S_after_A = mp_sub(S_rem, mp_pow(A12_rec, 2, 4, 3), 3)
    if mp_sub(S_after_A, mp_mul(mp_pow(t4, 3, 4, 3), A12_rec, 3), 3) != mp_pow(t4, 14, 4, 3):
        raise AssertionError("BOSS-R18-3A-2 residual != t^14")
    res_L2 = extract_f9_norm_t1(A12_rec, 0, 2)
    if res_L2 is None:
        raise AssertionError("BOSS-R18-3A-2 Level-2 split of A12 failed")
    if not ((poly_eq_sign(res_L2[1], U1, 3) and poly_eq_sign(res_L2[2], U2, 3)) or (poly_eq_sign(res_L2[1], U2, 3) and poly_eq_sign(res_L2[2], U1, 3))):
        raise AssertionError("BOSS-R18-3A-2 Level-2 (U1, U2) mismatch")
    checks = checks + 4

    # 1C: Bonus Blind F_27 Ternary Cubic Norm Extraction (v5A) + 26/26 anisotropy verification!
    cnt_aniso = 0
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if a == 0 and b == 0 and c == 0:
                    continue
                cnt_aniso = cnt_aniso + 1
                x = (a, b, c)
                s1 = f27_frob(x)
                nrm = f27_mul(x, f27_mul(s1, f27_frob(s1)))
                if nrm[1] != 0 or nrm[2] != 0 or nrm[0] == 0:
                    raise AssertionError("F_27 norm not anisotropic")
    if cnt_aniso != 26:
        raise AssertionError("expected 26 nonzero F_3^3 vectors")
    F_true = {}
    for k in U1:
        F_true[k] = f27_add(F_true.get(k, (0, 0, 0)), (U1[k], 0, 0))
    for k in U2:
        F_true[k] = f27_add(F_true.get(k, (0, 0, 0)), (0, U2[k], 0))
    for k in U3:
        F_true[k] = f27_add(F_true.get(k, (0, 0, 0)), (0, 0, U3[k]))
    N_true_fp = {k: v[0] for k, v in mp27_norm(F_true, -1, 1).items() if v[0] != 0}
    S_tern = mp_add(N_true_fp, mp_pow(t4, 7, 4, 3), 3)
    F_rec = extract_f27_ternary_cubic_norm(S_tern)
    if F_rec is None:
        raise AssertionError("F_27 blind ternary cubic norm extraction failed")
    N_rec_fp = {k: v[0] for k, v in mp27_norm(F_rec, -1, 1).items() if v[0] != 0}
    if mp_sub(S_tern, N_rec_fp, 3) != mp_pow(t4, 7, 4, 3):
        raise AssertionError("F_27 ternary cubic norm residual != t^7")
    checks = checks + 2

    # 1D: Non-diagonal Rank-3 Char-3 Hessian-Gram identity S == (1/2) V^T H^{-1} V!
    S_quad = mp_add(
        mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3),
        mp_add(mp_pow(U3, 2, 4, 3), mp_add(mp_mul(U1, U2, 3), mp_scale(mp_mul(U2, U3, 3), 2, 3), 3), 3),
        3,
    )
    Vq = [mp_div_var(mp_deriv_var(S_quad, k, 3), k) for k in (1, 2, 3)]
    Hq = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            dv = mp_div_var(mp_deriv_var(Vq[i], j + 1, 3), j + 1)
            Hq[i][j] = dv.get((0, 0, 0, 0), 0)
    Hinv = mat3_inv_mod_p(Hq, 3)
    S_qrec = {}
    for i in range(3):
        for j in range(3):
            cij = mod_p(2 * Hinv[i][j], 3)
            if cij != 0:
                S_qrec = mp_add(S_qrec, mp_scale(mp_mul(Vq[i], Vq[j], 3), cij, 3), 3)
    if S_qrec != S_quad:
        raise AssertionError("Rank-3 Hessian-Gram identity failed")
    checks = checks + 1

    # 1D-2: n = 4 > m = 3 (A = [I_3 | e_1], R18-T3-1 witness) — ker(H0) \ ker(H1) recovery!
    t5 = mp_var(0, 5)
    X5 = mp_var(1, 5)
    Y5 = mp_var(2, 5)
    Z5 = mp_var(3, 5)
    W5 = mp_var(4, 5)
    U1_5 = mp_add(mp_add(mp_pow(X5, 3, 5, 3), mp_mul(t5, mp_pow(Y5, 3, 5, 3), 3), 3), mp_add(mp_pow(X5, 2, 5, 3), mp_pow(W5, 2, 5, 3), 3), 3)
    U2_5 = mp_add(mp_add(mp_pow(Y5, 3, 5, 3), mp_mul(t5, mp_pow(Z5, 3, 5, 3), 3), 3), mp_pow(Y5, 2, 5, 3), 3)
    U3_5 = mp_add(mp_add(mp_pow(Z5, 3, 5, 3), mp_mul(t5, mp_pow(W5, 3, 5, 3), 3), 3), mp_pow(Z5, 2, 5, 3), 3)
    V1_5 = mp_add(U1_5, U2_5, 3)
    V2_5 = mp_add(mp_sub(U1_5, U2_5, 3), U3_5, 3)
    V3_5 = mp_add(U3_5, U1_5, 3)
    S_4v = mp_add(
        mp_add(mp_pow(V1_5, 2, 5, 3), mp_pow(V2_5, 2, 5, 3), 3),
        mp_mul(t5, mp_add(mp_pow(V3_5, 2, 5, 3), mp_pow(t5, 6, 5, 3), 3), 3),
        3,
    )
    Vs4 = [mp_div_var(mp_deriv_var(S_4v, k, 3), k) for k in (1, 2, 3, 4)]
    H0_4 = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    H1_4 = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    for i in range(4):
        for j in range(4):
            dv = mp_div_var(mp_deriv_var(Vs4[i], j + 1, 3), j + 1)
            for k in dv:
                if k[1:] != (0, 0, 0, 0):
                    raise AssertionError("n=4 Hessian entry not spatial constant")
                if k[0] == 0:
                    H0_4[i][j] = dv[k]
                elif k[0] == 1:
                    H1_4[i][j] = dv[k]
    w_bad = [1, 0, 0, 2]
    for r in range(4):
        if mod_p(H0_4[r][0] * w_bad[0] + H0_4[r][1] * w_bad[1] + H0_4[r][2] * w_bad[2] + H0_4[r][3] * w_bad[3], 3) != 0:
            raise AssertionError("w_bad should lie in ker(H0)")
    bad_q = 0
    for i in range(4):
        for j in range(4):
            bad_q = mod_p(bad_q + w_bad[i] * H1_4[i][j] * w_bad[j], 3)
    if bad_q != 0:
        raise AssertionError("w_bad should satisfy w^T H1 w == 0")
    checks = checks + 1
    w_good = None
    good_q = 0
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    if a == 0 and b == 0 and c == 0 and d == 0:
                        continue
                    v = [a, b, c, d]
                    in_k0 = True
                    for r in range(4):
                        if mod_p(H0_4[r][0] * v[0] + H0_4[r][1] * v[1] + H0_4[r][2] * v[2] + H0_4[r][3] * v[3], 3) != 0:
                            in_k0 = False
                            break
                    if not in_k0:
                        continue
                    qv = 0
                    for i in range(4):
                        for j in range(4):
                            qv = mod_p(qv + v[i] * H1_4[i][j] * v[j], 3)
                    if qv != 0:
                        w_good = v
                        good_q = qv
                        break
                if w_good is not None:
                    break
            if w_good is not None:
                break
        if w_good is not None:
            break
    if w_good is None:
        raise AssertionError("ker(H0) \\ ker(H1) vector not found for n=4, m=3")
    wgV = {}
    for i in range(4):
        if w_good[i] != 0:
            wgV = mp_add(wgV, mp_scale(Vs4[i], w_good[i], 3), 3)
    W3_5 = mp_div_var(wgV, 0)
    if W3_5 is None or not poly_eq_sign(W3_5, V3_5, 3):
        raise AssertionError("n=4, m=3 blind W3 extraction failed")
    c3_5 = inv_mod_p(2 * good_q, 3)
    S4_after = mp_sub(S_4v, mp_mul(t5, mp_scale(mp_pow(W3_5, 2, 5, 3), c3_5, 3), 3), 3)
    Vs4_2 = [mp_div_var(mp_deriv_var(S4_after, k, 3), k) for k in (1, 2, 3, 4)]
    p0 = -1
    p1 = -1
    det4 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            dt = mod_p(H0_4[i][i] * H0_4[j][j] - H0_4[i][j] * H0_4[j][i], 3)
            if dt != 0 and H0_4[j][j] != 0:
                p0 = i
                p1 = j
                det4 = dt
                break
        if p0 != -1:
            break
    if p0 == -1:
        raise AssertionError("invertible 2x2 principal minor of H0 not found for n=4")
    inv_2d4 = inv_mod_p(2 * det4, 3)
    r00 = mod_p(inv_2d4 * H0_4[p1][p1], 3)
    r01 = mod_p(inv_2d4 * (-H0_4[p0][p1]), 3)
    r11 = mod_p(inv_2d4 * H0_4[p0][p0], 3)
    sh4 = mod_p(r01 * inv_mod_p(r00, 3), 3)
    W1_5 = mp_add(Vs4_2[p0], mp_scale(Vs4_2[p1], sh4, 3), 3)
    W2_5 = Vs4_2[p1]
    e1_5 = r00
    e2_5 = mod_p(r11 - r01 * sh4, 3)
    if mod_p(-e1_5 * e2_5, 3) != 2:
        raise AssertionError("n=4 recovered binary form not anisotropic mod 3")
    S4_ev = mp_add(mp_scale(mp_pow(W1_5, 2, 5, 3), e1_5, 3), mp_scale(mp_pow(W2_5, 2, 5, 3), e2_5, 3), 3)
    if mp_sub(S4_after, S4_ev, 3) != mp_pow(t5, 7, 5, 3):
        raise AssertionError("n=4, m=3 blind full residual != t^7")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 5: EXP 2 - LIVE GLOBAL-L^3 KNOCKOUT OF #286 BOSS-R18-3A-1 & 3A-2
# ==============================================================================

def build_3a1_tournament(m_par):
    terms = [(0, (2, 0, 0)), (0, (0, 2, 0)), (1, (0, 0, 2)), (2 * m_par + 1, (0, 0, 0))]

    def wall_for(i, j):
        if (i, j) == (0, 1):
            return ((1, -1, 0), 0)
        if (i, j) == (2, 3):
            return ((0, 0, 1), m_par)
        di = terms[i][0]
        bi = terms[i][1]
        dj = terms[j][0]
        bj = terms[j][1]
        db = [bi[u] - bj[u] for u in range(3)]
        g = igcd(igcd(db[0], db[1]), db[2])
        return ((exact_div_int(db[0], g), exact_div_int(db[1], g), exact_div_int(db[2], g)), floordiv_int(dj - di - 1, g))

    def ori(wl, sd):
        a = wl[0]
        c = wl[1]
        if sd == 0:
            return (wl, 0, list(a), c)
        return (wl, 1, [-x for x in a], -(c + 1))

    leaves = []
    wset = set()
    for s01 in (0, 1):
        ew = 0 if s01 == 0 else 1
        for s23 in (0, 1):
            ow = 2 if s23 == 0 else 3
            for seo in (0, 1):
                dom = ew if seo == 0 else ow
                cons = [ori(wall_for(0, 1), s01), ori(wall_for(2, 3), s23), ori(wall_for(ew, ow), seo)]
                for cn in cons:
                    wset.add(cn[0])
                leaves.append((dom, cons))
    return (terms, leaves, sorted(wset))


def build_3a2_tournament(k1, m_par):
    terms = [
        (0, (4, 0, 0)),
        (0, (0, 4, 0)),
        (0, (2, 2, 0)),
        (0, (0, 0, 4)),
        (4 * m_par + 2, (0, 0, 0)),
        (2 * k1 + 1, (2, 0, 0)),
        (2 * k1 + 1, (0, 2, 0)),
    ]

    def wall_for(i, j):
        if (i, j) == (0, 1):
            return ((1, -1, 0), 0)
        if (i, j) == (0, 3):
            return ((1, 0, -1), 0)
        if (i, j) == (1, 3):
            return ((0, 1, -1), 0)
        di = terms[i][0]
        bi = terms[i][1]
        dj = terms[j][0]
        bj = terms[j][1]
        db = [bi[u] - bj[u] for u in range(3)]
        g = igcd(igcd(db[0], db[1]), db[2])
        return ((exact_div_int(db[0], g), exact_div_int(db[1], g), exact_div_int(db[2], g)), floordiv_int(dj - di - 1, g))

    def ori(wl, sd):
        a = wl[0]
        c = wl[1]
        if sd == 0:
            return (wl, 0, list(a), c)
        return (wl, 1, [-x for x in a], -(c + 1))

    leaves = []
    wset = set()
    for s12 in (0, 1):
        m12 = 0 if s12 == 0 else 1
        o_dom = 5 if s12 == 0 else 6
        for sm3 in (0, 1):
            e_win = m12 if sm3 == 0 else 3
            for sef in (0, 1):
                E_dom = e_win if sef == 0 else 4
                for seo in (0, 1):
                    dom = E_dom if seo == 0 else o_dom
                    cons = [
                        ori(wall_for(0, 1), s12),
                        ori(wall_for(m12, 3), sm3),
                        ori(wall_for(e_win, 4), sef),
                        ori(wall_for(E_dom, o_dom), seo),
                    ]
                    for cn in cons:
                        wset.add(cn[0])
                    leaves.append((dom, cons))
    return (terms, leaves, sorted(wset))


def run_exp2():
    checks = 0
    # 2A: BOSS-R18-3A-1 (S_m^{TernQuad}) O(1) constancy across m in {1, 10, 100, 1000} + full rf_eq!
    for m_par in (1, 10, 100, 1000):
        built = build_3a1_tournament(m_par)
        terms = built[0]
        leaves = built[1]
        w_u = built[2]
        n_act = 0
        max_q = 1
        max_M = 0
        for lf in leaves:
            dom = lf[0]
            cons = lf[1]
            a_t = [c[2] for c in cons]
            c_t = [c[3] for c in cons]
            r0 = solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)
            if r0[0] == "EMPTY":
                raise AssertionError("3A-1 has zero empty leaves")
            n_act = n_act + 1
            partner = 1 if dom == 0 else (0 if dom == 1 else (3 if dom == 2 else 2))
            for j in range(4):
                if j == dom:
                    continue
                db = [terms[j][1][u] - terms[dom][1][u] for u in range(3)]
                dd = terms[j][0] - terms[dom][0]
                rc = solve_farkas_cell(a_t, c_t, db, dd)
                if rc[0] != "CERT" or rc[3] < (0 if j == partner else 1):
                    raise AssertionError("3A-1 leaf Farkas failed")
                if rc[1] > max_q:
                    max_q = rc[1]
                for ml in rc[2]:
                    M_l = ceil_div_nonneg(ml, rc[1])
                    if M_l > max_M:
                        max_M = M_l
        if n_act != 8 or len(w_u) != 6 or max_q != 1 or max_M != 2:
            raise AssertionError("3A-1 O(1) constancy mismatch")
        checks = checks + 1

    # Symbolic rf_eq of all 6 switches + all 24 active ratios on BOSS-R18-3A-1 (m=1) in F_3(t, V1, V2, V3)!
    built1 = build_3a1_tournament(1)
    terms1 = built1[0]
    leaves1 = built1[1]
    one4 = rf_from_poly(mp_const(1, 4, 3), 4, 3)
    for wl in built1[2]:
        u_rf = monomial_rf_from_exp(-wl[1], wl[0], 4, 3)
        sw = make_c4_switch_rf(u_rf, 4, 3)
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("3A-1 switch sum != 1")
        if not rf_eq(rf_mul(sw[0], monomial_rf_from_exp(wl[1], [-x for x in wl[0]], 4, 3), 4, 3), sw[2], 3):
            raise AssertionError("3A-1 H_- u_tilde_- != B_-")
        if not rf_eq(rf_mul(sw[1], monomial_rf_from_exp(-(wl[1] + 1), list(wl[0]), 4, 3), 4, 3), sw[3], 3):
            raise AssertionError("3A-1 H_+ u_tilde_+ != B_+")
        checks = checks + 1
    act1_ok = 0
    for lf in leaves1:
        dom = lf[0]
        cons = lf[1]
        a_t = [c[2] for c in cons]
        c_t = [c[3] for c in cons]
        ut_l = [monomial_rf_from_exp(c[3], [-x for x in c[2]], 4, 3) for c in cons]
        for j in range(4):
            if j == dom:
                continue
            db = [terms1[j][1][u] - terms1[dom][1][u] for u in range(3)]
            dd = terms1[j][0] - terms1[dom][0]
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            prod = monomial_rf_from_exp(rc[3], [0, 0, 0], 4, 3)
            for l in range(3):
                if rc[2][l] > 0:
                    prod = rf_mul(prod, rf_pow(ut_l[l], rc[2][l], 4, 3), 4, 3)
            if not rf_eq(prod, monomial_rf_from_exp(dd, db, 4, 3), 3):
                raise AssertionError("3A-1 active ratio rf_eq failed")
            act1_ok = act1_ok + 1
    if act1_ok != 24:
        raise AssertionError("3A-1 active ratio count != 24")
    checks = checks + 1

    # 2B: BOSS-R18-3A-2 (S_{k1,m}^{TernQuart}) O(1) constancy across 4 regimes + full rf_eq!
    for pars in ((1, 3), (5, 20), (25, 100), (100, 300)):
        built2 = build_3a2_tournament(pars[0], pars[1])
        terms2 = built2[0]
        leaves2 = built2[1]
        w_u2 = built2[2]
        n_act = 0
        max_q = 1
        max_M = 0
        for lf in leaves2:
            dom = lf[0]
            cons = lf[1]
            a_t = [c[2] for c in cons]
            c_t = [c[3] for c in cons]
            r0 = solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)
            if r0[0] == "EMPTY":
                raise AssertionError("3A-2 has zero empty leaves")
            n_act = n_act + 1
            grp = (0, 1, 2, 3) if dom in (0, 1, 3) else ((4,) if dom == 4 else (5, 6))
            for j in range(7):
                if j == dom:
                    continue
                db = [terms2[j][1][u] - terms2[dom][1][u] for u in range(3)]
                dd = terms2[j][0] - terms2[dom][0]
                rc = solve_farkas_cell(a_t, c_t, db, dd)
                if rc[0] != "CERT" or rc[3] < (0 if j in grp else 1):
                    raise AssertionError("3A-2 leaf Farkas failed")
                if rc[1] > max_q:
                    max_q = rc[1]
                for ml in rc[2]:
                    M_l = ceil_div_nonneg(ml, rc[1])
                    if M_l > max_M:
                        max_M = M_l
        if n_act != 16 or len(w_u2) != 12 or max_q != 1 or max_M != 4:
            raise AssertionError("3A-2 O(1) constancy mismatch")
        checks = checks + 1

    # Symbolic rf_eq of all 12 switches + all 96 active ratios on BOSS-R18-3A-2 (k1=1, m=3)!
    built2a = build_3a2_tournament(1, 3)
    terms2a = built2a[0]
    leaves2a = built2a[1]
    for wl in built2a[2]:
        u_rf = monomial_rf_from_exp(-wl[1], wl[0], 4, 3)
        sw = make_c4_switch_rf(u_rf, 4, 3)
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("3A-2 switch sum != 1")
        if not rf_eq(rf_mul(sw[0], monomial_rf_from_exp(wl[1], [-x for x in wl[0]], 4, 3), 4, 3), sw[2], 3):
            raise AssertionError("3A-2 H_- u_tilde_- != B_-")
        if not rf_eq(rf_mul(sw[1], monomial_rf_from_exp(-(wl[1] + 1), list(wl[0]), 4, 3), 4, 3), sw[3], 3):
            raise AssertionError("3A-2 H_+ u_tilde_+ != B_+")
        checks = checks + 1
    act2_ok = 0
    for lf in leaves2a:
        dom = lf[0]
        cons = lf[1]
        a_t = [c[2] for c in cons]
        c_t = [c[3] for c in cons]
        ut_l = [monomial_rf_from_exp(c[3], [-x for x in c[2]], 4, 3) for c in cons]
        for j in range(7):
            if j == dom:
                continue
            db = [terms2a[j][1][u] - terms2a[dom][1][u] for u in range(3)]
            dd = terms2a[j][0] - terms2a[dom][0]
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            prod = monomial_rf_from_exp(rc[3], [0, 0, 0], 4, 3)
            for l in range(4):
                if rc[2][l] > 0:
                    prod = rf_mul(prod, rf_pow(ut_l[l], rc[2][l], 4, 3), 4, 3)
            if not rf_eq(prod, monomial_rf_from_exp(dd, db, 4, 3), 3):
                raise AssertionError("3A-2 active ratio rf_eq failed")
            act2_ok = act2_ok + 1
    if act2_ok != 96:
        raise AssertionError("3A-2 active ratio count != 96")
    checks = checks + 1

    # Exact global C2-factored ternary-quartic inverse rf_eq against EXPANDED forms in F_3(a, b):
    #   (1 + 2*a^2 + a^4 + b^4)^{-1} == C2_1(a)^2 * C2_1(b^2 * C2_1(a))
    #   (1 + a^4 + 2*a^2*b^2 + b^4)^{-1} == C2_1(a^2 + b^2)  (and nonzero on all 9 pts of F_3^2!)
    a_r = rf_from_poly(mp_var(0, 2), 2, 3)
    b_r = rf_from_poly(mp_var(1, 2), 2, 3)
    one2 = rf_from_poly(mp_const(1, 2, 3), 2, 3)
    two2 = rf_from_poly(mp_const(2, 2, 3), 2, 3)
    a2_r = rf_pow(a_r, 2, 2, 3)
    b2_r = rf_pow(b_r, 2, 2, 3)
    a4_r = rf_pow(a_r, 4, 2, 3)
    b4_r = rf_pow(b_r, 4, 2, 3)
    one_p_a2 = rf_add(one2, a2_r, 2, 3)
    c2_a = rf_div(one2, one_p_a2, 2, 3)
    u_fac = rf_mul(b2_r, c2_a, 2, 3)
    c2_u = rf_div(one2, rf_add(one2, rf_pow(u_fac, 2, 2, 3), 2, 3), 2, 3)
    U1_exp = rf_add(rf_add(one2, rf_mul(two2, a2_r, 2, 3), 2, 3), rf_add(a4_r, b4_r, 2, 3), 2, 3)
    if not rf_eq(rf_div(one2, U1_exp, 2, 3), rf_mul(rf_pow(c2_a, 2, 2, 3), c2_u, 2, 3), 3):
        raise AssertionError("Global C2-factored ternary-quartic inverse U1^{-1} failed")
    a2_p_b2 = rf_add(a2_r, b2_r, 2, 3)
    U3_exp = rf_add(rf_add(one2, a4_r, 2, 3), rf_add(rf_mul(two2, rf_mul(a2_r, b2_r, 2, 3), 2, 3), b4_r, 2, 3), 2, 3)
    if not rf_eq(rf_div(one2, U3_exp, 2, 3), rf_div(one2, rf_add(one2, rf_pow(a2_p_b2, 2, 2, 3), 2, 3), 2, 3), 3):
        raise AssertionError("Global C2 ternary-quartic inverse U3^{-1} failed")
    for av in range(3):
        for bv in range(3):
            if mod_p(1 + pow_int(av * av + bv * bv, 2), 3) == 0:
                raise AssertionError("U3_form vanished mod 3")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 6: EXP 3 - UNIFORM FIXED-MATRIX CHVATAL RANK & KNOCKOUT OF BOSS-R18-3B
# ==============================================================================

def verify_gc_chain_rf(a_orig, c_orig, b_target, d_target, gc_out, p):
    m = len(b_target)
    nvars = m + 1
    one_rf = rf_from_poly(mp_const(1, nvars, p), nvars, p)
    utilde_all = [monomial_rf_from_exp(c_orig[l], [-x for x in a_orig[l]], nvars, p) for l in range(len(a_orig))]
    for ct in gc_out[1]:
        u_new = monomial_rf_from_exp(ct[1], [-x for x in ct[0]], nvars, p)
        lhs = rf_mul(monomial_rf_from_exp(ct[4], [0] * m, nvars, p), rf_pow(u_new, ct[2], nvars, p), nvars, p)
        rhs = one_rf
        for l in range(len(ct[3])):
            if ct[3][l] > 0:
                rhs = rf_mul(rhs, rf_pow(utilde_all[l], ct[3][l], nvars, p), nvars, p)
        if not rf_eq(lhs, rhs, p):
            raise AssertionError("GC cut rf_eq failed")
        utilde_all.append(u_new)
    if gc_out[0] == "EMPTY":
        prod = monomial_rf_from_exp(gc_out[3], [0] * m, nvars, p)
        for l in range(len(gc_out[2])):
            if gc_out[2][l] > 0:
                prod = rf_mul(prod, rf_pow(utilde_all[l], gc_out[2][l], nvars, p), nvars, p)
        if not rf_eq(prod, one_rf, p):
            raise AssertionError("GC EMPTY final rf_eq failed")
    else:
        prod = monomial_rf_from_exp(gc_out[4], [0] * m, nvars, p)
        for l in range(len(gc_out[3])):
            if gc_out[3][l] > 0:
                prod = rf_mul(prod, rf_pow(utilde_all[l], gc_out[3][l], nvars, p), nvars, p)
        if not rf_eq(prod, rf_pow(monomial_rf_from_exp(d_target, b_target, nvars, p), gc_out[2], nvars, p), p):
            raise AssertionError("GC CERT final rf_eq failed")


def run_exp3():
    checks = 0
    # 3A: BOSS-R18-3B Fixed-Matrix 2D Shifted Diamond D_CR2(k) across k in {1, 10, 100, 1000}!
    A_2d = [[2, 2], [-2, 2], [2, -2], [-2, -2]]
    c_2d_0 = [3, 1, 1, -1]
    cuts_2d = []
    exps_2d = []
    for k in (1, 10, 100, 1000):
        c_k = [4 * k + 3, 1, 1, -4 * k - 1]
        # Verify exact integer translation invariance c(k) == c(0) + A * (k, k)!
        for r in range(4):
            if c_k[r] != c_2d_0[r] + A_2d[r][0] * k + A_2d[r][1] * k:
                raise AssertionError("D_CR2(k) shift invariance check failed")
        out = solve_gc_zero_krull(A_2d, c_k, [0, 0], 0, 1, 15)
        if out[0] != "EMPTY":
            raise AssertionError("D_CR2(k) not EMPTY")
        cuts_2d.append(len(out[1]))
        exps_2d.append(out[4])
        if k in (1, 10):
            for p in (2, 3, 5):
                verify_gc_chain_rf(A_2d, c_k, [0, 0], 0, out, p)
        checks = checks + 1
    if cuts_2d != [4, 4, 4, 4] or exps_2d != [7, 7, 7, 7]:
        raise AssertionError("D_CR2(k) uniform constancy failed")
    checks = checks + 1

    # 3B: BOSS-R18-3B Fixed-Matrix 3D Shifted Sliver D_3D(k) across k in {1, 10, 100, 1000}!
    A_3d = [[2, 2, 0], [-2, -2, 0], [2, -2, 0], [-2, 2, 0], [0, 2, -2], [0, -2, 2]]
    c_3d_0 = [3, -1, 1, 1, 1, 1]
    cuts_3d = []
    exps_3d = []
    for k in (1, 10, 100, 1000):
        c_k = [4 * k + 3, -4 * k - 1, 1, 1, 1, 1]
        for r in range(6):
            if c_k[r] != c_3d_0[r] + A_3d[r][0] * k + A_3d[r][1] * k + A_3d[r][2] * k:
                raise AssertionError("D_3D(k) shift invariance check failed")
        out = solve_gc_zero_krull(A_3d, c_k, [0, 0, 0], 0, 1, 15)
        if out[0] != "EMPTY":
            raise AssertionError("D_3D(k) not EMPTY")
        cuts_3d.append(len(out[1]))
        exps_3d.append(out[4])
        if k in (1, 10):
            for p in (2, 3, 5):
                verify_gc_chain_rf(A_3d, c_k, [0, 0, 0], 0, out, p)
        checks = checks + 1
    if cuts_3d != [9, 9, 9, 9] or exps_3d != [7, 7, 7, 7]:
        raise AssertionError("D_3D(k) uniform constancy failed")
    checks = checks + 1

    # 3C: Varying-Matrix Control T_k = {2k v1+v2<=2k, -2k v1+v2<=0, -v2<=-1} (k in {1, 2, 5, 10}):
    #     1) Automated solver exhibits linear blowup #cuts=[1,3,9,19], max_q=[2,4,10,20], Phi_exp=[3,5,11,21]!
    #     2) Sharp optimal Rank-1 discovery: (L0+L2)/(2k) => v1<=0, (L1+L2)/(2k) => -v1<=-1 kills T_k at
    #        Chvatal rank 1 YET still forces GC denominator q=2k -> infty (rf_eq-verified for k=1,2,5)!
    t_cuts = []
    t_maxq = []
    t_exps = []
    for k in (1, 2, 5, 10):
        A_tk = [[2 * k, 1], [-2 * k, 1], [0, -1]]
        c_tk = [2 * k, 0, -1]
        out = solve_gc_zero_krull(A_tk, c_tk, [0, 0], 0, 1, 25)
        if out[0] != "EMPTY":
            raise AssertionError("T_k not EMPTY")
        t_cuts.append(len(out[1]))
        t_maxq.append(max(ct[2] for ct in out[1]))
        t_exps.append(out[4])
        if k in (1, 2, 5):
            # Exact Rank-1 q=2k, r=2k-1 rf_eq check in F_3(t, T1, T2):
            #   u0 = t^{2k} T1^{-2k} T2^{-1}, u1 = T1^{2k} T2^{-1}, u2 = t^{-1} T2
            #   u0 * u2 = t^{2k-1} T1^{-2k} = t^{2k-1} * (T1^{-1})^{2k}
            #   u1 * u2 = t^{-1} T1^{2k}    = t^{2k-1} * (t^{-1} T1)^{2k}
            u0_r = monomial_rf_from_exp(2 * k, [-2 * k, -1], 3, 3)
            u1_r = monomial_rf_from_exp(0, [2 * k, -1], 3, 3)
            u2_r = monomial_rf_from_exp(-1, [0, 1], 3, 3)
            t_pow = monomial_rf_from_exp(2 * k - 1, [0, 0], 3, 3)
            if not rf_eq(rf_mul(u0_r, u2_r, 3, 3), rf_mul(t_pow, rf_pow(monomial_rf_from_exp(0, [-1, 0], 3, 3), 2 * k, 3, 3), 3, 3), 3):
                raise AssertionError("T_k Rank-1 q=2k cut 1 failed")
            if not rf_eq(rf_mul(u1_r, u2_r, 3, 3), rf_mul(t_pow, rf_pow(monomial_rf_from_exp(-1, [1, 0], 3, 3), 2 * k, 3, 3), 3, 3), 3):
                raise AssertionError("T_k Rank-1 q=2k cut 2 failed")
        checks = checks + 1
    if t_cuts != [1, 3, 9, 19] or t_maxq != [2, 4, 10, 20] or t_exps != [3, 5, 11, 21]:
        raise AssertionError("T_k linear blowup profile mismatch")
    checks = checks + 1

    # 3D: Bonus True Chvatal-Rank>=k Varying-Matrix Spike S_k^{Chv} = {2k v1+v2<=2k, -2k v1+v2<=0, -v2<=0}:
    #     Target 1 - v2 >= 1 (real min = 1 - k < 0, integer min = +1 on {(0,0), (1,0)}!):
    #     Automated solver produces strictly growing #cuts = [1, 4, 7, 13] (= 3k - 2) for k in {1, 2, 3, 5}!
    s_cuts = []
    for k in (1, 2, 3, 5):
        A_sk = [[2 * k, 1], [-2 * k, 1], [0, -1]]
        c_sk = [2 * k, 0, 0]
        out = solve_gc_zero_krull(A_sk, c_sk, [0, -1], 1, 1, 25)
        if out[0] != "CERT":
            raise AssertionError("S_k^Chv CERT failed")
        s_cuts.append(len(out[1]))
        if k in (1, 2, 3):
            verify_gc_chain_rf(A_sk, c_sk, [0, -1], 1, out, 3)
        checks = checks + 1
    if s_cuts != [1, 4, 7, 13]:
        raise AssertionError("S_k^Chv growing cut count mismatch")
    checks = checks + 1
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    total = e1 + e2 + e3
    print("LAB_R18_TERNARY_TUBES_AND_UNIF_BOUND_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " total=" + str(total))


main()
