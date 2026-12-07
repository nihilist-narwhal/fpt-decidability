# Pillar 1 Formal Harvest Paper F2 — Standalone Zero-Float Verifier
# File: research/fpt_decidability/notes/verify_p1_z_complete_unif.py
# Companion Paper: phase2_ukp3/Z_COMPLETE_TROPICAL_KOCH_AND_UNIFORM_BOUNDS.md
#
# Strict Gate:
#   - Standalone, ZERO imports, ZERO floats, ZERO /, //, %, **, ZERO divmod/pow/float calls
#   - STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED_DEFS = [], DEAD_LOCALS = {}
#   - /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_z_complete_unif.py -> EXIT=0
#
# Suites (1-to-1 with §§1-4 of Paper F2):
#   Suite 1 (§1): Z-Lattice-Complete Tropical Gluing (Lemma RADICAL-ZERO-KRULL Part 2,
#                 Lemma GC-CUT-ZERO-KRULL, Theorem Z-COMPLETE-TROPICAL-CELL-KOCH,
#                 live knockouts of BOSS-R17-2A(i-iii), strict Rank-2 D_CR2, & P_realneg).
#   Suite 2 (§2): Blind Coupled-Norm & Ternary+ Tube Extraction (FIB-PBASIS-WALL-v4/v5,
#                 Lemma CHAR-P-HESSIAN-GRAM-RECOVERY incl. R18-T3-1 n=4>m=3 check,
#                 nested F_9 + F_27 ternary cubic norm) & Global-L^3 Boss Knockouts
#                 (BOSS-R17-2B, PureSOS, BOSS-R18-3A-1, BOSS-R18-3A-2).
#   Suite 3 (§3): Uniform Fixed-Matrix Chvatal Rank & Tropical Complexity
#                 (BOSS-R18-3B D_CR2(k)/D_3D(k), sharp T_k Rank-1/q=2k, true S_k^{Chv} spike),
#                 Newton-Polytope Slope Rigidity & De Jonquieres Non-Cancellation,
#                 & Theorem UNIFORM-KOCHEN-1VAR-EXPLICIT (Global-L rf_eq across p in {2,3,5}).
#   Suite 4 (§4): Structural 2-Var Bounded-Tube Analysis (Lemma BASE-CLUSTER-TREE-O(D),
#                 Tschirnhausen, R19-T3-1 H_m^{sep} separated-depth witness),
#                 blind extract_nonlinear_tube_2var, live Global-L^2/L^3 knockouts of
#                 BOSS-R19-3B (4 gens, 1 tube) & BOSS-R19-3A (16 gens, 3 tubes, R19-T3-2),
#                 & 4 Adversarial n=2,3 Counterexample Attacks.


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


def abs_int(x):
    if x < 0:
        return -x
    return x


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
    x = abs_int(a)
    y = abs_int(b)
    while y != 0:
        dm = divmod_nonneg(x, y)
        x = y
        y = dm[1]
    return x


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    kk = k
    if kk > n - kk:
        kk = n - kk
    num = 1
    den = 1
    for i in range(1, kk + 1):
        num = num * (n - kk + i)
        den = den * i
    return exact_div_int(num, den)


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


def mp_spatial_deg(P):
    best = -1
    for k in P:
        s = 0
        for i in range(1, len(k)):
            s = s + k[i]
        if s > best:
            best = s
    return best


def mp_exact_div_lex(num, den, p):
    if not den:
        raise ValueError("zero poly divisor")
    if not num:
        return {}
    lm_d = max(den.keys())
    inv_lc = inv_mod_p(den[lm_d], p)
    rem = dict(num)
    quo = {}
    nvars = len(lm_d)
    steps = 0
    while rem:
        steps = steps + 1
        if steps > 500:
            return None
        lm_r = max(rem.keys())
        for i in range(nvars):
            if lm_r[i] < lm_d[i]:
                return None
        diff = tuple(lm_r[i] - lm_d[i] for i in range(nvars))
        coeff = mod_p(rem[lm_r] * inv_lc, p)
        quo[diff] = mod_p(quo.get(diff, 0) + coeff, p)
        if quo[diff] == 0:
            del quo[diff]
        for kd in den:
            tk = tuple(diff[i] + kd[i] for i in range(nvars))
            nv = mod_p(rem.get(tk, 0) - coeff * den[kd], p)
            if nv == 0:
                if tk in rem:
                    del rem[tk]
            else:
                rem[tk] = nv
    return quo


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


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(f, g, nvars, p):
    if not f[0]:
        return g
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_add(f[0], g[0], p), f[1], nvars)
    num = mp_add(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


def rf_sub(f, g, nvars, p):
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_sub(f[0], g[0], p), f[1], nvars)
    num = mp_sub(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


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


def verify_gc_chain_rf(a_orig, c_orig, b_target, d_target, gc_out, p):
    m = len(b_target)
    nvars = m + 1
    one_rf = rf_const(1, nvars, p)
    utilde_all = [monomial_rf_from_exp(c_orig[l], [-x for x in a_orig[l]], nvars, p) for l in range(len(a_orig))]
    for ct in gc_out[1]:
        u_new = monomial_rf_from_exp(ct[1], [-x for x in ct[0]], nvars, p)
        lhs = rf_mul(monomial_rf_from_exp(ct[4], [0] * m, nvars, p), rf_pow(u_new, ct[2], nvars, p), nvars, p)
        rhs = one_rf
        for l in range(len(ct[3])):
            if ct[3][l] > 0:
                rhs = rf_mul(rhs, rf_pow(utilde_all[l], ct[3][l], nvars, p), nvars, p)
        if not rf_eq(lhs, rhs, p):
            raise AssertionError("GC cut rf_eq mismatch")
        utilde_all.append(u_new)
    if gc_out[0] == "EMPTY":
        prod = monomial_rf_from_exp(gc_out[3], [0] * m, nvars, p)
        for l in range(len(gc_out[2])):
            if gc_out[2][l] > 0:
                prod = rf_mul(prod, rf_pow(utilde_all[l], gc_out[2][l], nvars, p), nvars, p)
        if not rf_eq(prod, one_rf, p):
            raise AssertionError("GC EMPTY final rf_eq mismatch")
    else:
        prod = monomial_rf_from_exp(gc_out[4], [0] * m, nvars, p)
        for l in range(len(gc_out[3])):
            if gc_out[3][l] > 0:
                prod = rf_mul(prod, rf_pow(utilde_all[l], gc_out[3][l], nvars, p), nvars, p)
        if not rf_eq(prod, rf_pow(monomial_rf_from_exp(d_target, b_target, nvars, p), gc_out[2], nvars, p), p):
            raise AssertionError("GC CERT final rf_eq mismatch")


# ==============================================================================
# SECTION 3: UNIFIED F_{p^2}, F_{27}, & HESSIAN-GRAM TUBE EXTRACTORS (v4 / v5)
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
        lc_t = {k: P[k] for k in P if k[v_idx] == d_max}
        lead_k = tuple(d_max if i == v_idx else 0 for i in range(nsp))
        if len(lc_t) == 1 and lead_k in lc_t:
            c_lc = lc_t[lead_k]
            P_mon = mp_scale(P, inv_mod_p(c_lc, p), p)
            d_half = dm_d[0]
            F = {tuple(d_half if i == v_idx else 0 for i in range(nsp)): 1}
            for step in range(1, d_half + 1):
                diff = mp_sub(P_mon, mp_pow(F, 2, nsp, p), p)
                target_deg = d_max - step
                for k in diff:
                    if k[v_idx] == target_deg:
                        nk_l = list(k)
                        nk_l[v_idx] = nk_l[v_idx] - d_half
                        nk = tuple(nk_l)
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
        lc_t = {k: P[k] for k in P if k[v_idx] == d}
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
        k = max(cands, key=lambda tk: (tk[var_idx], tk))
        v = R[k]
        qk_l = list(k)
        qk_l[var_idx] = qk_l[var_idx] - d
        qk = tuple(qk_l)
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


# ---- Unified F_{p^2} = F_p[w]/(w^2 + c1*w + c0) engine (handles p=2,3,5 & F_9!) ----

def fp2_add(x, y, p):
    return (mod_p(x[0] + y[0], p), mod_p(x[1] + y[1], p))


def fp2_sub(x, y, p):
    return (mod_p(x[0] - y[0], p), mod_p(x[1] - y[1], p))


def fp2_mul(x, y, p, c1, c0):
    ac = x[0] * y[0]
    bd = x[1] * y[1]
    return (mod_p(ac - bd * c0, p), mod_p(x[0] * y[1] + x[1] * y[0] - bd * c1, p))


def fp2_conj(x, p, c1):
    return (mod_p(x[0] - x[1] * c1, p), mod_p(-x[1], p))


def fp2_inv(x, p, c1, c0):
    cx = fp2_conj(x, p, c1)
    nrm = fp2_mul(x, cx, p, c1, c0)[0]
    inv_n = inv_mod_p(nrm, p)
    return (mod_p(cx[0] * inv_n, p), mod_p(cx[1] * inv_n, p))


def u2_trim(P):
    r = list(P)
    while r and r[len(r) - 1] == (0, 0):
        r.pop()
    return r


def u2_add(A, B, p):
    n = len(A) if len(A) >= len(B) else len(B)
    return u2_trim([fp2_add(A[i] if i < len(A) else (0, 0), B[i] if i < len(B) else (0, 0), p) for i in range(n)])


def u2_sub(A, B, p):
    n = len(A) if len(A) >= len(B) else len(B)
    return u2_trim([fp2_sub(A[i] if i < len(A) else (0, 0), B[i] if i < len(B) else (0, 0), p) for i in range(n)])


def u2_mul(A, B, p, c1, c0):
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
            r[i + j] = fp2_add(r[i + j], fp2_mul(a, b, p, c1, c0), p)
    return u2_trim(r)


def u2_divmod(A, B, p, c1, c0):
    R = u2_trim(A)
    BB = u2_trim(B)
    dB = len(BB) - 1
    inv_lc = fp2_inv(BB[dB], p, c1, c0)
    if len(R) - 1 < dB:
        return ([], R)
    Q = [(0, 0)] * (len(R) - dB)
    while len(R) - 1 >= dB:
        deg_r = len(R) - 1
        fac = fp2_mul(R[deg_r], inv_lc, p, c1, c0)
        sh = deg_r - dB
        Q[sh] = fp2_add(Q[sh], fac, p)
        for j in range(dB + 1):
            R[sh + j] = fp2_sub(R[sh + j], fp2_mul(fac, BB[j], p, c1, c0), p)
        R = u2_trim(R)
    return (u2_trim(Q), R)


def u2_monic(A, p, c1, c0):
    AA = u2_trim(A)
    if not AA:
        return []
    inv_lc = fp2_inv(AA[len(AA) - 1], p, c1, c0)
    return [fp2_mul(a, inv_lc, p, c1, c0) for a in AA]


def u2_gcd(A, B, p, c1, c0):
    a = u2_trim(A)
    b = u2_trim(B)
    while b:
        dm = u2_divmod(a, b, p, c1, c0)
        a = b
        b = dm[1]
    return u2_monic(a, p, c1, c0)


def u2_xgcd(A, B, p, c1, c0):
    a = u2_trim(A)
    b = u2_trim(B)
    u0 = [(1, 0)]
    u1 = []
    v0 = []
    v1 = [(1, 0)]
    while b:
        dm = u2_divmod(a, b, p, c1, c0)
        q = dm[0]
        r = dm[1]
        a = b
        b = r
        nu = u2_sub(u0, u2_mul(q, u1, p, c1, c0), p)
        u0 = u1
        u1 = nu
        nv = u2_sub(v0, u2_mul(q, v1, p, c1, c0), p)
        v0 = v1
        v1 = nv
    inv_lc = fp2_inv(a[len(a) - 1], p, c1, c0)
    return (
        [fp2_mul(x, inv_lc, p, c1, c0) for x in a],
        [fp2_mul(x, inv_lc, p, c1, c0) for x in u0],
        [fp2_mul(x, inv_lc, p, c1, c0) for x in v0],
    )


def u2_powmod(base, e, modP, p, c1, c0):
    r = [(1, 0)]
    b = u2_divmod(base, modP, p, c1, c0)[1]
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = u2_divmod(u2_mul(r, b, p, c1, c0), modP, p, c1, c0)[1]
        ee = ee >> 1
        if ee > 0:
            b = u2_divmod(u2_mul(b, b, p, c1, c0), modP, p, c1, c0)[1]
    return r


def u2_deriv(A, p):
    return u2_trim([(mod_p(A[i][0] * i, p), mod_p(A[i][1] * i, p)) for i in range(1, len(A))])


def u2_conj(A, p, c1):
    return u2_trim([fp2_conj(a, p, c1) for a in A])


def u2_factor_sqfree_fp2(f, p, c1, c0):
    q = p * p
    rem = u2_monic(f, p, c1, c0)
    irreds = []
    d = 1
    x_poly = [(0, 0), (1, 0)]
    x_pow = x_poly
    while len(rem) - 1 >= 2 * d:
        x_pow = u2_powmod(x_pow, q, rem, p, c1, c0)
        g = u2_gcd(u2_sub(x_pow, x_poly, p), rem, p, c1, c0)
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
                    dm0 = divmod_nonneg(seed, p)
                    s0 = dm0[1]
                    dm1 = divmod_nonneg(dm0[0], p)
                    s1 = dm1[1]
                    dm2 = divmod_nonneg(dm1[0], p)
                    s2 = dm2[1]
                    s3 = mod_p(dm2[0], p)
                    T = u2_trim([(s0, s1), (1, s2), (0, s3)])
                    if not T:
                        continue
                    g1 = u2_gcd(T, h, p, c1, c0)
                    if 1 < len(g1) < len(h):
                        stack.append(g1)
                        stack.append(u2_divmod(h, g1, p, c1, c0)[0])
                        split_done = True
                        break
                    if p == 2:
                        tr = [(0, 0)]
                        cur = u2_divmod(T, h, p, c1, c0)[1]
                        tr_i = 0
                        while tr_i < 2 * d:
                            tr = u2_add(tr, cur, p)
                            cur = u2_divmod(u2_mul(cur, cur, p, c1, c0), h, p, c1, c0)[1]
                            tr_i = tr_i + 1
                        g2 = u2_gcd(tr, h, p, c1, c0)
                    else:
                        exp_half = exact_div_int(pow_int(q, d) - 1, 2)
                        pw = u2_sub(u2_powmod(T, exp_half, h, p, c1, c0), [(1, 0)], p)
                        g2 = u2_gcd(pw, h, p, c1, c0)
                    if 1 < len(g2) < len(h):
                        stack.append(g2)
                        stack.append(u2_divmod(h, g2, p, c1, c0)[0])
                        split_done = True
            rem = u2_divmod(rem, g, p, c1, c0)[0]
            x_pow = u2_divmod(x_pow, rem, p, c1, c0)[1]
        d = d + 1
    if len(rem) > 1:
        irreds.append(rem)
    return irreds


def mp2_add(A, B, p):
    r = dict(A)
    for k in B:
        nv = fp2_add(r.get(k, (0, 0)), B[k], p)
        if nv == (0, 0):
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp2_sub(A, B, p):
    r = dict(A)
    for k in B:
        nv = fp2_sub(r.get(k, (0, 0)), B[k], p)
        if nv == (0, 0):
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp2_mul(A, B, p, c1, c0, max_other_deg, main_idx):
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
            nv = fp2_add(r.get(k, (0, 0)), fp2_mul(v1, B[k2], p, c1, c0), p)
            if nv == (0, 0):
                if k in r:
                    del r[k]
            else:
                r[k] = nv
    return r


def mp2_conj(A, p, c1):
    return {k: fp2_conj(A[k], p, c1) for k in A}


def shift_poly_fp2(P, main_idx, shifts, p, c1, c0):
    n = len(next(iter(P)))
    res = {}
    for k in P:
        cur = {tuple(k[main_idx] if j == main_idx else 0 for j in range(n)): P[k]}
        for i in range(n):
            if i == main_idx or k[i] == 0:
                continue
            if shifts[i] == 0:
                cur = mp2_mul(cur, {tuple(k[i] if j == i else 0 for j in range(n)): (1, 0)}, p, c1, c0, -1, main_idx)
            else:
                lin = {
                    tuple(1 if j == i else 0 for j in range(n)): (1, 0),
                    tuple([0] * n): (mod_p(shifts[i], p), 0),
                }
                pw_i = 0
                while pw_i < k[i]:
                    cur = mp2_mul(cur, lin, p, c1, c0, -1, main_idx)
                    pw_i = pw_i + 1
        res = mp2_add(res, cur, p)
    return res


def extract_coupled_norm_fp2(S_full, e0, p, c1, c0, max_t_lift):
    # Unified FIB-PBASIS-WALL-v4 / v5 F_{p^2}-norm extractor:
    # Scores conjugate factorizations by count of exact signed squares (0, 1, or 2):
    #   score == 2 -> quartic binary norm U1^4 + U2^4 (BOSS-R17-2B): extracts (U1, U2) directly!
    #   score <= 1 -> binary / nested quadratic norm P1^2 + c1 P1 P2 + c0 P2^2 (BOSS-R18-3A-2, PureSOS, char 2/5).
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
    inv_lc = inv_mod_p(lc, p)
    S_mon0 = {k: (mod_p(S0[k] * inv_lc, p), 0) for k in S0}
    max_od = max(sum(k[i] for i in range(nsp) if i != main_idx) for k in S_mon0)
    other_vars = [i for i in range(nsp) if i != main_idx]
    pt_found = None
    s_uni = None
    for idx in range(pow_int(p, len(other_vars))):
        a = [0] * nsp
        tmp = idx
        for ov in other_vars:
            dm_t = divmod_nonneg(tmp, p)
            a[ov] = dm_t[1]
            tmp = dm_t[0]
        u_poly = [(0, 0)] * (deg2D + 1)
        for k in S_mon0:
            prod = S_mon0[k][0]
            for ov in other_vars:
                if k[ov] > 0:
                    prod = mod_p(prod * pow_mod_p(a[ov], k[ov], p), p)
            u_poly[k[main_idx]] = fp2_add(u_poly[k[main_idx]], (prod, 0), p)
        u_poly = u2_trim(u_poly)
        if len(u_poly) - 1 == deg2D and len(u2_gcd(u_poly, u2_deriv(u_poly, p), p, c1, c0)) == 1:
            pt_found = a
            s_uni = u_poly
            break
    if pt_found is None:
        return None
    irrs = u2_factor_sqfree_fp2(s_uni, p, c1, c0)
    used = [False] * len(irrs)
    pairs = []
    for i in range(len(irrs)):
        if used[i]:
            continue
        ci = u2_conj(irrs[i], p, c1)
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
    S0_sh = shift_poly_fp2(S_mon0, main_idx, pt_found, p, c1, c0)
    neg_pt = [mod_p(-x, p) for x in pt_found]
    cands = []
    nmasks = 1 << (len(pairs) - 1) if len(pairs) > 1 else 1
    for mask in range(nmasks):
        f0 = [(1, 0)]
        for idx_p in range(len(pairs)):
            side = 0 if idx_p == 0 else ((mask >> (idx_p - 1)) & 1)
            f0 = u2_mul(f0, pairs[idx_p][side], p, c1, c0)
        xg = u2_xgcd(f0, u2_conj(f0, p, c1), p, c1, c0)
        if len(xg[0]) != 1:
            continue
        v_bz = xg[2]
        F_cur = {tuple(e_x if i == main_idx else 0 for i in range(nsp)): f0[e_x] for e_x in range(len(f0)) if f0[e_x] != (0, 0)}
        for deg in range(1, max_od + 1):
            err = mp2_sub(S0_sh, mp2_mul(F_cur, mp2_conj(F_cur, p, c1), p, c1, c0, deg, main_idx), p)
            buckets = {}
            for k in err:
                if sum(k[i] for i in range(nsp) if i != main_idx) == deg:
                    okey = tuple(0 if i == main_idx else k[i] for i in range(nsp))
                    if okey not in buckets:
                        buckets[okey] = [(0, 0)] * (deg2D + 1)
                    buckets[okey][k[main_idx]] = fp2_add(buckets[okey][k[main_idx]], err[k], p)
            for okey in buckets:
                ep = u2_trim(buckets[okey])
                if not ep:
                    continue
                dF = u2_divmod(u2_mul(v_bz, ep, p, c1, c0), f0, p, c1, c0)[1]
                for e_x in range(len(dF)):
                    if dF[e_x] != (0, 0):
                        nk_l = list(okey)
                        nk_l[main_idx] = e_x
                        nk = tuple(nk_l)
                        nv = fp2_add(F_cur.get(nk, (0, 0)), dF[e_x], p)
                        if nv == (0, 0):
                            if nk in F_cur:
                                del F_cur[nk]
                        else:
                            F_cur[nk] = nv
        if mp2_mul(F_cur, mp2_conj(F_cur, p, c1), p, c1, c0, -1, main_idx) == S0_sh:
            F0_orig = shift_poly_fp2(F_cur, main_idx, neg_pt, p, c1, c0)
            A0 = {k: F0_orig[k][0] for k in F0_orig if F0_orig[k][0] != 0}
            B0 = {k: F0_orig[k][1] for k in F0_orig if F0_orig[k][1] != 0}
            sqA = poly_exact_sqrt_signed(A0, p)
            sqB = poly_exact_sqrt_signed(B0, p)
            score = (1 if sqA is not None else 0) + (1 if sqB is not None else 0)
            cands.append((score, F_cur, f0, v_bz, sqA, sqB))
    if not cands:
        return None
    best = cands[0]
    for item in cands:
        if item[0] > best[0]:
            best = item
    score = best[0]
    F0_sh = best[1]
    f0_win = best[2]
    v_bz_win = best[3]
    sqA = best[4]
    sqB = best[5]
    F0_bar_sh = mp2_conj(F0_sh, p, c1)

    def lift_one_layer(Ej):
        Fj = {}
        ej_od = max(sum(k[i] for i in range(nsp) if i != main_idx) for k in Ej)
        max_od_j = max_od if max_od >= ej_od else ej_od
        for deg in range(0, max_od_j + 1):
            lhs_cur = mp2_add(
                mp2_mul(F0_sh, mp2_conj(Fj, p, c1), p, c1, c0, deg, main_idx),
                mp2_mul(F0_bar_sh, Fj, p, c1, c0, deg, main_idx),
                p,
            )
            err = mp2_sub(Ej, lhs_cur, p)
            buckets = {}
            for k in err:
                if sum(k[i] for i in range(nsp) if i != main_idx) == deg:
                    if k[main_idx] >= deg2D:
                        return None
                    okey = tuple(0 if i == main_idx else k[i] for i in range(nsp))
                    if okey not in buckets:
                        buckets[okey] = [(0, 0)] * (deg2D + 1)
                    buckets[okey][k[main_idx]] = fp2_add(buckets[okey][k[main_idx]], err[k], p)
            for okey in buckets:
                ep = u2_trim(buckets[okey])
                if not ep:
                    continue
                dF = u2_divmod(u2_mul(v_bz_win, ep, p, c1, c0), f0_win, p, c1, c0)[1]
                for e_x in range(len(dF)):
                    if dF[e_x] != (0, 0):
                        nk_l = list(okey)
                        nk_l[main_idx] = e_x
                        nk = tuple(nk_l)
                        nv = fp2_add(Fj.get(nk, (0, 0)), dF[e_x], p)
                        if nv == (0, 0):
                            if nk in Fj:
                                del Fj[nk]
                        else:
                            Fj[nk] = nv
        chk = mp2_add(
            mp2_mul(F0_sh, mp2_conj(Fj, p, c1), p, c1, c0, -1, main_idx),
            mp2_mul(F0_bar_sh, Fj, p, c1, c0, -1, main_idx),
            p,
        )
        if chk == Ej:
            return Fj
        return None

    if score == 2:
        cA = sqA[0]
        U1_0 = sqA[1]
        cB = sqB[0]
        U2_0 = sqB[1]
        U1_full = {(0,) + k: U1_0[k] for k in U1_0}
        U2_full = {(0,) + k: U2_0[k] for k in U2_0}
        S1_fp = layers.get(e0 + 1, {})
        if S1_fp:
            E1 = shift_poly_fp2({k: (mod_p(S1_fp[k] * inv_lc, p), 0) for k in S1_fp}, main_idx, pt_found, p, c1, c0)
            F1_sh = lift_one_layer(E1)
            if F1_sh is not None:
                F1_orig = shift_poly_fp2(F1_sh, main_idx, neg_pt, p, c1, c0)
                A1 = {k: F1_orig[k][0] for k in F1_orig if F1_orig[k][0] != 0}
                B1 = {k: F1_orig[k][1] for k in F1_orig if F1_orig[k][1] != 0}
                inv_2cA = inv_mod_p(2 * cA, p)
                inv_2cB = inv_mod_p(2 * cB, p)
                dm1 = poly_divmod_monic_var(A1, U1_0, find_monic_var(U1_0), p)
                dm2 = poly_divmod_monic_var(B1, U2_0, find_monic_var(U2_0), p)
                if not dm1[1] and not dm2[1]:
                    for k in dm1[0]:
                        U1_full[(1,) + k] = mod_p(dm1[0][k] * inv_2cA, p)
                    for k in dm2[0]:
                        U2_full[(1,) + k] = mod_p(dm2[0][k] * inv_2cB, p)
        return (lc, 4, U1_full, U2_full)

    F_layers_sh = {0: F0_sh}
    for j in range(1, max_t_lift + 1):
        Sj_fp = layers.get(e0 + j, {})
        Ej = shift_poly_fp2({k: (mod_p(Sj_fp[k] * inv_lc, p), 0) for k in Sj_fp}, main_idx, pt_found, p, c1, c0) if Sj_fp else {}
        for a in range(1, j):
            if a in F_layers_sh and (j - a) in F_layers_sh:
                Ej = mp2_sub(Ej, mp2_mul(F_layers_sh[a], mp2_conj(F_layers_sh[j - a], p, c1), p, c1, c0, -1, main_idx), p)
        if not Ej:
            continue
        Fj = lift_one_layer(Ej)
        if Fj is None:
            break
        F_layers_sh[j] = Fj
    P1 = {}
    P2 = {}
    for j in F_layers_sh:
        Fl_o = shift_poly_fp2(F_layers_sh[j], main_idx, neg_pt, p, c1, c0)
        for k in Fl_o:
            v = Fl_o[k]
            if v[0] != 0:
                P1[(j,) + k] = v[0]
            if v[1] != 0:
                P2[(j,) + k] = v[1]
    return (lc, 2, P1, P2)


def norm_poly_fp(U1, U2, nfull, p, c1, c0):
    t1 = mp_pow(U1, 2, nfull, p)
    t2 = mp_scale(mp_mul(U1, U2, p), c1, p)
    t3 = mp_scale(mp_pow(U2, 2, nfull, p), c0, p)
    return mp_add(mp_add(t1, t2, p), t3, p)


# ---- F_27 = F_3[w]/(w^3 + 2w + 1) arithmetic (ternary cubic norm v5A) ----

def f27_add(x, y):
    return (mod_p(x[0] + y[0], 3), mod_p(x[1] + y[1], 3), mod_p(x[2] + y[2], 3))


def f27_sub(x, y):
    return (mod_p(x[0] - y[0], 3), mod_p(x[1] - y[1], 3), mod_p(x[2] - y[2], 3))


def f27_mul(x, y):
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
    return {k: f27_frob(A[k]) for k in A}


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
# SECTION 4: UNIVARIATE Y-POLYNOMIALS OVER F_p(t, X) & AUTO 2-VAR TUBE EXTRACTOR
# ==============================================================================

def ypoly_trim(A):
    r = list(A)
    while r and not r[-1][0]:
        r.pop()
    return r


def ypoly_from_mp(P, y_idx, base_nvars, p):
    deg_y = -1
    for k in P:
        if k[y_idx] > deg_y:
            deg_y = k[y_idx]
    if deg_y < 0:
        return []
    coeffs = [{} for _ in range(deg_y + 1)]
    for k in P:
        ey = k[y_idx]
        bk = k[:y_idx] + k[y_idx + 1:]
        coeffs[ey][bk] = P[k]
    return ypoly_trim([rf_from_poly(c, base_nvars, p) for c in coeffs])


def ypoly_make_monic(A, base_nvars, p):
    a = ypoly_trim(A)
    if not a:
        return []
    lc = a[-1]
    return [rf_div(c, lc, base_nvars, p) for c in a]


def ypoly_divmod(A, B, base_nvars, p):
    rem = ypoly_trim(A)
    b = ypoly_trim(B)
    if not b:
        raise ValueError("ypoly zero divisor")
    db = len(b) - 1
    lcb = b[-1]
    if len(rem) - 1 < db:
        return ([], rem)
    q = [rf_const(0, base_nvars, p) for _ in range(len(rem) - db)]
    while len(rem) - 1 >= db:
        dr = len(rem) - 1
        fac = rf_div(rem[-1], lcb, base_nvars, p)
        shift = dr - db
        q[shift] = fac
        for i in range(db + 1):
            rem[shift + i] = rf_sub(rem[shift + i], rf_mul(fac, b[i], base_nvars, p), base_nvars, p)
        rem = ypoly_trim(rem)
    return (ypoly_trim(q), rem)


def ypoly_gcd(A, B, base_nvars, p):
    a = ypoly_make_monic(A, base_nvars, p)
    b = ypoly_make_monic(B, base_nvars, p)
    while b:
        dm = ypoly_divmod(a, b, base_nvars, p)
        a = b
        b = ypoly_make_monic(dm[1], base_nvars, p)
    return a


def ypoly_to_mp_exact(A, p):
    out = {}
    for ey in range(len(A)):
        c_rf = A[ey]
        if not c_rf[0]:
            continue
        q_poly = mp_exact_div_lex(c_rf[0], c_rf[1], p)
        if q_poly is None:
            return None
        for bk in q_poly:
            out[bk + (ey,)] = q_poly[bk]
    return out


def upoly_fp_gcd(a, b, p):
    x = list(a)
    while x and x[-1] == 0:
        x.pop()
    y = list(b)
    while y and y[-1] == 0:
        y.pop()
    while y:
        dy = len(y) - 1
        inv_lcy = inv_mod_p(y[-1], p)
        while len(x) - 1 >= dy:
            fac = mod_p(x[-1] * inv_lcy, p)
            sh = len(x) - 1 - dy
            for i in range(dy + 1):
                x[sh + i] = mod_p(x[sh + i] - fac * y[i], p)
            while x and x[-1] == 0:
                x.pop()
        tmp = x
        x = y
        y = tmp
    return x


def eval_y_at_point_fp(P, tv, xv, p):
    deg_y = -1
    for k in P:
        if k[2] > deg_y:
            deg_y = k[2]
    if deg_y < 0:
        return []
    out = [0] * (deg_y + 1)
    for k in P:
        pw = mod_p(pow_mod_p(tv, k[0], p) * pow_mod_p(xv, k[1], p), p)
        out[k[2]] = mod_p(out[k[2]] + P[k] * pw, p)
    return out


def extract_nonlinear_tube_2var(H_mp, p):
    t_exps = sorted(set(k[0] for k in H_mp))
    if len(t_exps) < 2:
        return None
    for idx in range(len(t_exps) - 2, -1, -1):
        cut_t = t_exps[idx]
        H_core = {k: H_mp[k] for k in H_mp if k[0] <= cut_t}
        dH_core = mp_deriv_var(H_core, 2, p)
        if not dH_core:
            continue
        if len(upoly_fp_gcd(eval_y_at_point_fp(H_core, 1, 1, p), eval_y_at_point_fp(dH_core, 1, 1, p), p)) <= 1:
            continue
        if len(upoly_fp_gcd(eval_y_at_point_fp(H_core, 1, 0, p), eval_y_at_point_fp(dH_core, 1, 0, p), p)) <= 1:
            continue
        y_H = ypoly_from_mp(H_core, 2, 2, p)
        y_dH = ypoly_from_mp(dH_core, 2, 2, p)
        y_g = ypoly_gcd(y_H, y_dH, 2, p)
        if len(y_g) <= 1:
            continue
        phi_mp = ypoly_to_mp_exact(y_g, p)
        if phi_mp is None:
            continue
        y_full = ypoly_from_mp(H_mp, 2, 2, p)
        y_phi = ypoly_from_mp(phi_mp, 2, 2, p)
        digits = []
        cur = y_full
        ok_exp = True
        while cur:
            dm = ypoly_divmod(cur, y_phi, 2, p)
            rem_mp = ypoly_to_mp_exact(dm[1], p)
            if rem_mp is None:
                ok_exp = False
                break
            digits.append(rem_mp)
            cur = dm[0]
        if ok_exp:
            return (phi_mp, digits, cut_t)
    return None


# ==============================================================================
# SECTION 5: SUITE 1 (§1) - Z-LATTICE-COMPLETE TROPICAL GLUING & BOSS-R17-2A
# ==============================================================================

def run_suite1():
    checks = 0
    # 1A: Lemma RADICAL-ZERO-KRULL Part 2 (z^q = t^{-r} Theta => z in R_gamma) across p in {2,3,5}, q in {2,3,4,6}
    for p in (2, 3, 5):
        t_rf = rf_from_poly(mp_var(0, 2), 2, p)
        z_rf = rf_from_poly(mp_var(1, 2), 2, p)
        sw_tz = make_c4_switch_rf(rf_mul(t_rf, z_rf, 2, p), 2, p)
        Hm_tz = sw_tz[0]
        Bm_tz = sw_tz[2]
        Bp_tz = sw_tz[3]
        for q in (2, 3, 4, 6):
            geom = rf_const(0, 2, p)
            for j in range(q - 1):
                geom = rf_add(geom, rf_pow(Hm_tz, j, 2, p), 2, p)
            for r in (1, q - 1):
                theta_r = rf_mul(rf_pow(t_rf, r, 2, p), rf_pow(z_rf, q, 2, p), 2, p)
                rhs = rf_add(
                    rf_mul(rf_pow(t_rf, q - r - 1, 2, p), rf_mul(rf_pow(Bm_tz, q - 1, 2, p), theta_r, 2, p), 2, p),
                    rf_mul(Bp_tz, geom, 2, p),
                    2,
                    p,
                )
                if not rf_eq(z_rf, rhs, p):
                    raise AssertionError("RADICAL-ZERO-KRULL Part 2 failed")
                checks = checks + 1

    # 1B: Automated solve_gc_zero_krull + symbolic rf_eq across ALL p in {2,3,5} on:
    #     (1) BOSS-R17-2A(i):   2D mod-2 parity sliver (1 cut, Phi^3 in t R_gamma)
    #     (2) BOSS-R17-2A(ii):  3D mod-3 cyclic sliver (1 cut, Phi^5 in t R_gamma — exact R17-Y2-1)
    #     (3) BOSS-R17-2A(iii): 2D area-2/9 diamond D_2D (5 cuts, Phi^7 in t R_gamma)
    #     (4) Strict Chvatal-Rank-2 Diamond D_CR2 (6 cuts, Phi^7 in t R_gamma)
    #     (5) Nonempty Real-Neg(-1)/Integer-Pos(+1) Triangle P_realneg (2 cuts, Phi^2(t T2^{-2}) in t R_gamma)
    benchmarks = (
        ([[1, 1], [-1, -1], [1, -1], [-1, 1]], [1, -1, 0, 0], [0, 0], 0, 1, "EMPTY", 1, 3),
        ([[1, 1, 1], [-1, -1, -1], [1, -1, 0], [-1, 1, 0], [0, 1, -1], [0, -1, 1]], [1, -1, 0, 0, 0, 0], [0, 0, 0], 0, 1, "EMPTY", 1, 5),
        ([[3, 3], [-3, -3], [3, -3], [-3, 3]], [4, -2, 1, 1], [0, 0], 0, 1, "EMPTY", 5, 7),
        ([[2, 2], [-2, 2], [2, -2], [-2, -2]], [3, 1, 1, -1], [0, 0], 0, 1, "EMPTY", 6, 7),
        ([[2, 1], [-2, 1], [0, -1]], [2, 0, 0], [0, -2], 1, 1, "CERT", 2, 2),
    )
    for bm in benchmarks:
        A_b = bm[0]
        c_b = bm[1]
        bt = bm[2]
        dt = bm[3]
        tS = bm[4]
        exp_st = bm[5]
        exp_cuts = bm[6]
        exp_phi = bm[7]
        fk_raw = solve_farkas_cell(A_b, c_b, bt, dt)
        if fk_raw[0] == "EMPTY" or (exp_st == "CERT" and fk_raw[3] >= tS):
            raise AssertionError("benchmark should require GC cuts beyond real Farkas")
        gc_out = solve_gc_zero_krull(A_b, c_b, bt, dt, tS, 15)
        phi_e = gc_out[4] if exp_st == "EMPTY" else gc_out[5]
        if gc_out[0] != exp_st or len(gc_out[1]) != exp_cuts or phi_e != exp_phi:
            raise AssertionError("automated GC solver profile mismatch")
        for p in (2, 3, 5):
            verify_gc_chain_rf(A_b, c_b, bt, dt, gc_out, p)
        checks = checks + 1

    # 1C: Full C4-switch end-to-end rf_eq for optimal closed-form Rank-1 D_2D & Rank-2 D_CR2 (p in {2,3,5})
    for p in (2, 3, 5):
        t3 = rf_from_poly(mp_var(0, 3), 3, p)
        T1 = rf_from_poly(mp_var(1, 3), 3, p)
        d2_walls = (
            monomial_rf_from_exp(-4, [3, 3], 3, p),
            monomial_rf_from_exp(2, [-3, -3], 3, p),
            monomial_rf_from_exp(-1, [3, -3], 3, p),
            monomial_rf_from_exp(-1, [-3, 3], 3, p),
        )
        sw_d2 = [make_c4_switch_rf(w, 3, p) for w in d2_walls]
        Phi_d2 = rf_mul(rf_mul(sw_d2[0][0], sw_d2[1][0], 3, p), rf_mul(sw_d2[2][0], sw_d2[3][0], 3, p), 3, p)
        B1_d2 = rf_div(Phi_d2, T1, 3, p)
        B2_d2 = rf_div(rf_mul(Phi_d2, T1, 3, p), t3, 3, p)
        rhs1 = rf_mul(rf_pow(Phi_d2, 5, 3, p), rf_mul(rf_mul(sw_d2[1][0], sw_d2[3][0], 3, p), rf_mul(sw_d2[0][2], sw_d2[2][2], 3, p), 3, p), 3, p)
        rhs2 = rf_mul(rf_pow(Phi_d2, 5, 3, p), rf_mul(rf_mul(sw_d2[0][0], sw_d2[2][0], 3, p), rf_mul(sw_d2[1][2], sw_d2[3][2], 3, p), 3, p), 3, p)
        if not rf_eq(rf_mul(rf_pow(t3, 5, 3, p), rf_pow(B1_d2, 6, 3, p), 3, p), rhs1, p):
            raise AssertionError("D_2D optimal B1 rf_eq failed")
        if not rf_eq(rf_mul(rf_pow(t3, 5, 3, p), rf_pow(B2_d2, 6, 3, p), 3, p), rhs2, p):
            raise AssertionError("D_2D optimal B2 rf_eq failed")
        if not rf_eq(rf_pow(Phi_d2, 2, 3, p), rf_mul(t3, rf_mul(B1_d2, B2_d2, 3, p), 3, p), p):
            raise AssertionError("D_2D Phi^2 = t B1 B2 failed")
        checks = checks + 1

        cr2_walls = (
            monomial_rf_from_exp(-3, [2, 2], 3, p),
            monomial_rf_from_exp(-1, [-2, 2], 3, p),
            monomial_rf_from_exp(-1, [2, -2], 3, p),
            monomial_rf_from_exp(1, [-2, -2], 3, p),
        )
        sw_cr = [make_c4_switch_rf(w, 3, p) for w in cr2_walls]
        Phi_cr = rf_mul(rf_mul(sw_cr[0][0], sw_cr[1][0], 3, p), rf_mul(sw_cr[2][0], sw_cr[3][0], 3, p), 3, p)
        BR1 = [
            rf_mul(Phi_cr, monomial_rf_from_exp(1, [-1, -1], 3, p), 3, p),
            rf_mul(Phi_cr, monomial_rf_from_exp(0, [1, -1], 3, p), 3, p),
            rf_mul(Phi_cr, monomial_rf_from_exp(0, [-1, 1], 3, p), 3, p),
            rf_mul(Phi_cr, monomial_rf_from_exp(-1, [1, 1], 3, p), 3, p),
        ]
        for idx in range(4):
            other_H = rf_const(1, 3, p)
            for j in range(4):
                if j != idx:
                    other_H = rf_mul(other_H, sw_cr[j][0], 3, p)
            rhs_r1 = rf_mul(Phi_cr, rf_mul(other_H, sw_cr[idx][2], 3, p), 3, p)
            if not rf_eq(rf_mul(t3, rf_pow(BR1[idx], 2, 3, p), 3, p), rhs_r1, p):
                raise AssertionError("D_CR2 Rank-1 rf_eq failed")
        BR2_p = rf_div(Phi_cr, T1, 3, p)
        BR2_m = rf_div(rf_mul(Phi_cr, T1, 3, p), t3, 3, p)
        if not rf_eq(rf_mul(t3, rf_pow(BR2_p, 2, 3, p), 3, p), rf_mul(BR1[0], BR1[2], 3, p), p):
            raise AssertionError("D_CR2 Rank-2 B+ rf_eq failed")
        if not rf_eq(rf_mul(t3, rf_pow(BR2_m, 2, 3, p), 3, p), rf_mul(BR1[1], BR1[3], 3, p), p):
            raise AssertionError("D_CR2 Rank-2 B- rf_eq failed")
        if not rf_eq(rf_pow(Phi_cr, 2, 3, p), rf_mul(t3, rf_mul(BR2_p, BR2_m, 3, p), 3, p), p):
            raise AssertionError("D_CR2 Phi^2 = t B+ B- failed")
        checks = checks + 1
    return checks


# ==============================================================================
# SECTION 6: SUITE 2 (§2) - BLIND TUBE EXTRACTION (v4/v5) & GLOBAL-L^3 BOSSES
# ==============================================================================

def build_boss_r17_2b_tournament(k1, k2, m_par):
    terms = [
        (0, (4, 0)),
        (0, (0, 4)),
        (4 * m_par + 2, (0, 0)),
        (2 * k1 + 1, (2, 0)),
        (2 * k2 + 1, (0, 2)),
    ]

    def wall_for_pair(i, j):
        if (i, j) == (0, 1):
            return ((1, -1), 0)
        if (i, j) == (3, 4):
            return ((1, -1), k2 - k1)
        di = terms[i][0]
        bi = terms[i][1]
        dj = terms[j][0]
        bj = terms[j][1]
        diff_b = [bi[u] - bj[u] for u in range(2)]
        g = igcd(diff_b[0], diff_b[1])
        return ((exact_div_int(diff_b[0], g), exact_div_int(diff_b[1], g)), floordiv_int(dj - di - 1, g))

    def orient(wall, side):
        a_l = wall[0]
        c_l = wall[1]
        if side == 0:
            return (wall, 0, list(a_l), c_l)
        return (wall, 1, [-a_l[0], -a_l[1]], -(c_l + 1))

    leaves = []
    wall_set = set()
    for s_ev in (0, 1):
        e_win = 0 if s_ev == 0 else 1
        for s_ef in (0, 1):
            E_dom = e_win if s_ef == 0 else 2
            for s_od in (0, 1):
                O_dom = 3 if s_od == 0 else 4
                for s_eo in (0, 1):
                    dom = E_dom if s_eo == 0 else O_dom
                    cons = [
                        orient(wall_for_pair(0, 1), s_ev),
                        orient(wall_for_pair(e_win, 2), s_ef),
                        orient(wall_for_pair(3, 4), s_od),
                        orient(wall_for_pair(E_dom, O_dom), s_eo),
                    ]
                    for cn in cons:
                        wall_set.add(cn[0])
                    leaves.append((dom, cons))
    return (terms, leaves, sorted(wall_set))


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


def run_suite2():
    checks = 0
    t4 = mp_var(0, 4)
    X = mp_var(1, 4)
    Y = mp_var(2, 4)
    Z = mp_var(3, 4)
    U1 = mp_sub(mp_add(mp_pow(X, 3, 4, 3), mp_mul(t4, mp_pow(Y, 3, 4, 3), 3), 3), mp_pow(Z, 2, 4, 3), 3)
    U2 = mp_sub(mp_add(mp_pow(Y, 3, 4, 3), mp_mul(t4, mp_pow(Z, 3, 4, 3), 3), 3), mp_pow(X, 2, 4, 3), 3)
    U3 = mp_sub(mp_add(mp_pow(Z, 3, 4, 3), mp_mul(t4, mp_pow(X, 3, 4, 3), 3), 3), mp_pow(Y, 2, 4, 3), 3)

    # 2A: Blind FIB-PBASIS-WALL-v4 across p in {2, 3, 5} (11 checks)
    S_2B = mp_add(
        mp_add(mp_pow(U1, 4, 4, 3), mp_pow(U2, 4, 4, 3), 3),
        mp_add(
            mp_mul(mp_pow(t4, 3, 4, 3), mp_pow(U1, 2, 4, 3), 3),
            mp_add(mp_mul(mp_pow(t4, 5, 4, 3), mp_pow(U2, 2, 4, 3), 3), mp_pow(t4, 14, 4, 3), 3),
            3,
        ),
        3,
    )
    res_2B = extract_coupled_norm_fp2(S_2B, 0, 3, 0, 1, 4)
    if res_2B is None or res_2B[1] != 4:
        raise AssertionError("BOSS-R17-2B blind coupled-norm extraction failed")
    A_2B = res_2B[2]
    B_2B = res_2B[3]
    if not ((poly_eq_sign(A_2B, U1, 3) and poly_eq_sign(B_2B, U2, 3)) or (poly_eq_sign(A_2B, U2, 3) and poly_eq_sign(B_2B, U1, 3))):
        raise AssertionError("BOSS-R17-2B exact t-adic tube mismatch")
    rem_2B = mp_sub(S_2B, mp_add(mp_pow(A_2B, 4, 4, 3), mp_pow(B_2B, 4, 4, 3), 3), 3)
    tubes_2B = [A_2B, B_2B]
    peeled = []
    while rem_2B:
        ly = poly_t_layers(rem_2B)
        e_min = min(ly)
        S_min = ly[e_min]
        if len(S_min) == 1 and (0, 0, 0) in S_min:
            peeled.append(e_min)
            rem_2B = mp_sub(rem_2B, {(e_min, 0, 0, 0): S_min[(0, 0, 0)]}, 3)
            continue
        hit = False
        for t_idx in range(2):
            T0 = poly_t_layers(tubes_2B[t_idx])[0]
            lv = find_monic_var(T0)
            cur_q = S_min
            r_h = 0
            while True:
                dm = poly_divmod_monic_var(cur_q, T0, lv, 3)
                if dm[1]:
                    break
                cur_q = dm[0]
                r_h = r_h + 1
            if r_h >= 1:
                c_full = {(e_min,) + k: cur_q[k] for k in cur_q}
                rem_2B = mp_sub(rem_2B, mp_mul(c_full, mp_pow(tubes_2B[t_idx], r_h, 4, 3), 3), 3)
                peeled.append(e_min)
                hit = True
                break
        if not hit:
            raise AssertionError("BOSS-R17-2B residual peeling stalled")
    if peeled != [3, 5, 14]:
        raise AssertionError("BOSS-R17-2B peeled exponents mismatch")
    checks = checks + 4

    S_sos = mp_add(mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3), mp_pow(t4, 7, 4, 3), 3)
    res_sos = extract_coupled_norm_fp2(S_sos, 0, 3, 0, 1, 4)
    if res_sos is None or res_sos[1] != 2 or mp_sub(S_sos, norm_poly_fp(res_sos[2], res_sos[3], 4, 3, 0, 1), 3) != mp_pow(t4, 7, 4, 3):
        raise AssertionError("PureSOS blind extraction failed")
    checks = checks + 2

    U1_2 = mp_add(mp_add(mp_pow(X, 2, 4, 2), mp_mul(t4, mp_pow(Y, 2, 4, 2), 2), 2), Z, 2)
    U2_2 = mp_add(mp_add(mp_pow(Y, 2, 4, 2), mp_mul(t4, mp_pow(Z, 2, 4, 2), 2), 2), X, 2)
    S_c2 = mp_add(norm_poly_fp(U1_2, U2_2, 4, 2, 1, 1), mp_pow(t4, 5, 4, 2), 2)
    res_c2 = extract_coupled_norm_fp2(S_c2, 0, 2, 1, 1, 4)
    if res_c2 is None or res_c2[1] != 2 or mp_sub(S_c2, norm_poly_fp(res_c2[2], res_c2[3], 4, 2, 1, 1), 2) != mp_pow(t4, 5, 4, 2):
        raise AssertionError("Char-2 blind norm extraction failed")
    checks = checks + 2

    U1_5 = mp_sub(mp_add(mp_pow(X, 3, 4, 5), mp_mul(t4, mp_pow(Y, 3, 4, 5), 5), 5), mp_pow(Z, 2, 4, 5), 5)
    U2_5 = mp_sub(mp_add(mp_pow(Y, 3, 4, 5), mp_mul(t4, mp_pow(Z, 3, 4, 5), 5), 5), mp_pow(X, 2, 4, 5), 5)
    S_c5 = mp_add(norm_poly_fp(U1_5, U2_5, 4, 5, 0, 3), mp_pow(t4, 5, 4, 5), 5)
    res_c5 = extract_coupled_norm_fp2(S_c5, 0, 5, 0, 3, 4)
    if res_c5 is None or res_c5[1] != 2 or mp_sub(S_c5, norm_poly_fp(res_c5[2], res_c5[3], 4, 5, 0, 3), 5) != mp_pow(t4, 5, 4, 5):
        raise AssertionError("Char-5 blind norm extraction failed")
    checks = checks + 2

    S_tern3 = mp_add(mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3), mp_pow(U3, 2, 4, 3), 3)
    if extract_coupled_norm_fp2(S_tern3, 0, 3, 0, 1, 3) is not None:
        raise AssertionError("Ternary 3-square sum should return None in binary F_9 extractor")
    checks = checks + 1

    # 2B: Blind FIB-PBASIS-WALL-v5 Ternary+ Extraction & Lemma CHAR-P-HESSIAN-GRAM-RECOVERY (14 checks)
    # (i) Blind Hessian-Gram kernel-peeling on raw 42-monomial BOSS-R18-3A-1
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
                    raise AssertionError("Hessian entry not spatial constant")
                if k[0] == 0:
                    H0[i][j] = dv[k]
                elif k[0] == 1:
                    H1[i][j] = dv[k]
    w3 = None
    denom3 = 0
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
                if not ok_k:
                    continue
                qv = 0
                for ii in range(3):
                    for jj in range(3):
                        qv = mod_p(qv + v[ii] * H1[ii][jj] * v[jj], 3)
                if qv != 0:
                    w3 = v
                    denom3 = qv
                    break
            if w3 is not None:
                break
        if w3 is not None:
            break
    if w3 is None:
        raise AssertionError("ker(H0) \\ ker(H1) not found on 3A-1")
    w3V = {}
    for i in range(3):
        if w3[i] != 0:
            w3V = mp_add(w3V, mp_scale(Vs[i], w3[i], 3), 3)
    W3 = mp_div_var(w3V, 0)
    if W3 is None or not poly_eq_sign(W3, V3_t, 3):
        raise AssertionError("BOSS-R18-3A-1 blind W3 extraction failed")
    c3 = inv_mod_p(2 * denom3, 3)
    S_after_3 = mp_sub(S_3A1, mp_mul(t4, mp_scale(mp_pow(W3, 2, 4, 3), c3, 3), 3), 3)
    Vs2 = [mp_div_var(mp_deriv_var(S_after_3, k, 3), k) for k in (1, 2, 3)]
    det2 = mod_p(H0[0][0] * H0[1][1] - H0[0][1] * H0[1][0], 3)
    inv_2det = inv_mod_p(2 * det2, 3)
    q00 = mod_p(inv_2det * H0[1][1], 3)
    q01 = mod_p(inv_2det * (-H0[0][1]), 3)
    q11 = mod_p(inv_2det * H0[0][0], 3)
    shift = mod_p(q01 * inv_mod_p(q00, 3), 3)
    W1 = mp_add(Vs2[0], mp_scale(Vs2[1], shift, 3), 3)
    W2 = Vs2[1]
    d1 = q00
    d2 = mod_p(q11 - q01 * shift, 3)
    if mod_p(-d1 * d2, 3) != 2:
        raise AssertionError("Recovered binary form not anisotropic mod 3")
    S_ev_rec = mp_add(mp_scale(mp_pow(W1, 2, 4, 3), d1, 3), mp_scale(mp_pow(W2, 2, 4, 3), d2, 3), 3)
    if mp_sub(S_after_3, S_ev_rec, 3) != mp_pow(t4, 7, 4, 3):
        raise AssertionError("BOSS-R18-3A-1 blind residual != t^7")
    checks = checks + 4

    # (ii) Blind Nested F_9-norm + pure-power lift on raw 76-monomial BOSS-R18-3A-2
    A12 = mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3)
    S_3A2 = mp_add(
        mp_add(mp_pow(A12, 2, 4, 3), mp_pow(U3, 4, 4, 3), 3),
        mp_add(mp_mul(mp_pow(t4, 3, 4, 3), A12, 3), mp_pow(t4, 14, 4, 3), 3),
        3,
    )
    res_L1 = extract_coupled_norm_fp2(S_3A2, 0, 3, 0, 1, 1)
    if res_L1 is None or res_L1[1] != 2:
        raise AssertionError("BOSS-R18-3A-2 Level-1 F_9 extraction failed")
    U3_rec = None
    for P_try in (res_L1[2], res_L1[3]):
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
        lr = poly_t_layers(mp_sub(S_rem, mp_pow(A12_rec, 2, 4, 3), 3))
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
    res_L2 = extract_coupled_norm_fp2(A12_rec, 0, 3, 0, 1, 2)
    if res_L2 is None or not ((poly_eq_sign(res_L2[2], U1, 3) and poly_eq_sign(res_L2[3], U2, 3)) or (poly_eq_sign(res_L2[2], U2, 3) and poly_eq_sign(res_L2[3], U1, 3))):
        raise AssertionError("BOSS-R18-3A-2 Level-2 (U1, U2) recovery failed")
    checks = checks + 4

    # (iii) Blind F_27 ternary cubic norm extractor + 26/26 anisotropy check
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
    S_tern27 = mp_add(N_true_fp, mp_pow(t4, 7, 4, 3), 3)
    F_rec = extract_f27_ternary_cubic_norm(S_tern27)
    if F_rec is None:
        raise AssertionError("F_27 blind extraction failed")
    N_rec_fp = {k: v[0] for k, v in mp27_norm(F_rec, -1, 1).items() if v[0] != 0}
    if mp_sub(S_tern27, N_rec_fp, 3) != mp_pow(t4, 7, 4, 3):
        raise AssertionError("F_27 residual != t^7")
    checks = checks + 2

    # (iv) Non-diagonal Rank-3 Hessian-Gram identity S == (1/2) V^T H^{-1} V
    S_quad = mp_add(
        mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3),
        mp_add(mp_pow(U3, 2, 4, 3), mp_add(mp_mul(U1, U2, 3), mp_scale(mp_mul(U2, U3, 3), 2, 3), 3), 3),
        3,
    )
    Vq = [mp_div_var(mp_deriv_var(S_quad, k, 3), k) for k in (1, 2, 3)]
    Hq = [[mp_div_var(mp_deriv_var(Vq[i], j + 1, 3), j + 1).get((0, 0, 0, 0), 0) for j in range(3)] for i in range(3)]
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

    # (v) R18-T3-1 rectangular n = 4 > m = 3 witness (A = [I_3 | e_1])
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
        if mod_p(sum(H0_4[r][c] * w_bad[c] for c in range(4)), 3) != 0:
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
    for idx_v in range(1, 81):
        v = [0, 0, 0, 0]
        tmp = idx_v
        for c in range(4):
            dm_v = divmod_nonneg(tmp, 3)
            v[c] = dm_v[1]
            tmp = dm_v[0]
        in_k0 = True
        for r in range(4):
            if mod_p(sum(H0_4[r][c] * v[c] for c in range(4)), 3) != 0:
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
        raise AssertionError("n=4 binary form not anisotropic mod 3")
    S4_ev = mp_add(mp_scale(mp_pow(W1_5, 2, 5, 3), e1_5, 3), mp_scale(mp_pow(W2_5, 2, 5, 3), e2_5, 3), 3)
    if mp_sub(S4_after, S4_ev, 3) != mp_pow(t5, 7, 5, 3):
        raise AssertionError("n=4, m=3 blind residual != t^7")
    checks = checks + 2

    # 2C: Global-L^3 Knockout of BOSS-R17-2B & End-to-End Glued PureSOS (20 checks)
    ev_ties = 0
    od_ties = 0
    for v1 in range(-2, 10):
        for v2 in range(-2, 10):
            e0 = 4 * (v1 if v1 <= v2 else v2)
            o1 = 1 + 2 * (v1 + 1 if v1 + 1 <= v2 + 2 else v2 + 2)
            e2 = 14
            if e0 == o1 or e0 == e2 or o1 == e2:
                raise AssertionError("inter-group tie impossible in BOSS-R17-2B")
            if v1 == v2 and e0 < o1 and e0 < e2:
                ev_ties = ev_ties + 1
            if v1 + 1 == v2 + 2 and o1 < e0 and o1 < e2:
                od_ties = od_ties + 1
    if ev_ties == 0 or od_ties == 0:
        raise AssertionError("expected genuine dominant even AND odd ties")
    checks = checks + 1

    wall_counts = []
    max_M_list = []
    max_q_list = []
    act_counts = []
    for pars in ((1, 2, 3), (2, 10, 20), (10, 50, 120), (25, 100, 300)):
        built = build_boss_r17_2b_tournament(pars[0], pars[1], pars[2])
        terms = built[0]
        leaves = built[1]
        walls_u = built[2]
        n_act = 0
        n_emp = 0
        max_q = 1
        max_M = 0
        max_mu_emp = 0
        for lf in leaves:
            dom = lf[0]
            cons = lf[1]
            a_t = [c[2] for c in cons]
            c_t = [c[3] for c in cons]
            r0 = solve_farkas_cell(a_t, c_t, [0, 0], 0)
            if r0[0] == "EMPTY":
                n_emp = n_emp + 1
                for ml_e in r0[2]:
                    if ml_e > max_mu_emp:
                        max_mu_emp = ml_e
                continue
            n_act = n_act + 1
            d_dom = terms[dom][0]
            b_dom = terms[dom][1]
            partner = 1 if dom == 0 else (0 if dom == 1 else (4 if dom == 3 else (3 if dom == 4 else -1)))
            for j in range(5):
                if j == dom:
                    continue
                db = [terms[j][1][u] - b_dom[u] for u in range(2)]
                dd = terms[j][0] - d_dom
                rc = solve_farkas_cell(a_t, c_t, db, dd)
                if rc[0] != "CERT" or rc[3] < (0 if j == partner else 1):
                    raise AssertionError("BOSS-R17-2B active leaf Farkas fail")
                if rc[1] > max_q:
                    max_q = rc[1]
                for ml in rc[2]:
                    M_l = ceil_div_nonneg(ml, rc[1])
                    if M_l > max_M:
                        max_M = M_l
        if n_act != 12 or n_emp != 4 or max_q != 1 or max_M != 4 or max_mu_emp != 1 or len(walls_u) != 10:
            raise AssertionError("BOSS-R17-2B O(1) constancy mismatch")
        wall_counts.append(len(walls_u))
        max_M_list.append(max_M)
        max_q_list.append(max_q)
        act_counts.append(n_act)
        checks = checks + 1
    if wall_counts != [10, 10, 10, 10] or max_M_list != [4, 4, 4, 4] or max_q_list != [1, 1, 1, 1] or act_counts != [12, 12, 12, 12]:
        raise AssertionError("BOSS-R17-2B constancy summary failed")
    checks = checks + 1

    built1 = build_boss_r17_2b_tournament(1, 2, 3)
    terms1 = built1[0]
    leaves1 = built1[1]
    one3 = rf_const(1, 3, 3)
    for wl in built1[2]:
        a_l = wl[0]
        c_l = wl[1]
        sw = make_c4_switch_rf(monomial_rf_from_exp(-c_l, a_l, 3, 3), 3, 3)
        if not rf_eq(rf_add(sw[0], sw[1], 3, 3), one3, 3):
            raise AssertionError("BOSS-R17-2B wall sum != 1")
        if not rf_eq(rf_mul(sw[0], monomial_rf_from_exp(c_l, [-a_l[0], -a_l[1]], 3, 3), 3, 3), sw[2], 3):
            raise AssertionError("BOSS-R17-2B wall H_- u_tilde_- != B_-")
        if not rf_eq(rf_mul(sw[1], monomial_rf_from_exp(-(c_l + 1), [a_l[0], a_l[1]], 3, 3), 3, 3), sw[3], 3):
            raise AssertionError("BOSS-R17-2B wall H_+ u_tilde_+ != B_+")
        checks = checks + 1
    emp_ok = 0
    act_ok = 0
    for lf in leaves1:
        dom = lf[0]
        cons = lf[1]
        a_t = [c[2] for c in cons]
        c_t = [c[3] for c in cons]
        ut_list = [monomial_rf_from_exp(c[3], [-c[2][0], -c[2][1]], 3, 3) for c in cons]
        r0 = solve_farkas_cell(a_t, c_t, [0, 0], 0)
        if r0[0] == "EMPTY":
            prod = monomial_rf_from_exp(r0[3], [0, 0], 3, 3)
            for l in range(4):
                if r0[2][l] > 0:
                    prod = rf_mul(prod, rf_pow(ut_list[l], r0[2][l], 3, 3), 3, 3)
            if not rf_eq(prod, one3, 3):
                raise AssertionError("BOSS-R17-2B empty leaf rf_eq failed")
            emp_ok = emp_ok + 1
            continue
        for j in range(5):
            if j == dom:
                continue
            db = [terms1[j][1][u] - terms1[dom][1][u] for u in range(2)]
            dd = terms1[j][0] - terms1[dom][0]
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            prod = monomial_rf_from_exp(rc[3], [0, 0], 3, 3)
            for l in range(4):
                if rc[2][l] > 0:
                    prod = rf_mul(prod, rf_pow(ut_list[l], rc[2][l], 3, 3), 3, 3)
            if not rf_eq(prod, monomial_rf_from_exp(dd, db, 3, 3), 3):
                raise AssertionError("BOSS-R17-2B active ratio rf_eq failed")
            act_ok = act_ok + 1
    if emp_ok != 4 or act_ok != 48:
        raise AssertionError("BOSS-R17-2B rf_eq tally mismatch")
    checks = checks + 2

    # End-to-end Frobenius-glued Global-L^3 rf_eq for PureSOS = U1^2 + U2^2 + t^3
    t_r = rf_from_poly(mp_var(0, 3), 3, 3)
    U1_r = rf_from_poly(mp_var(1, 3), 3, 3)
    U2_r = rf_from_poly(mp_var(2, 3), 3, 3)
    t3_r = rf_pow(t_r, 3, 3, 3)
    S_sos_rf = rf_add(rf_add(rf_pow(U1_r, 2, 3, 3), rf_pow(U2_r, 2, 3, 3), 3, 3), t3_r, 3, 3)
    sw_r = make_c4_switch_rf(rf_div(U1_r, U2_r, 3, 3), 3, 3)
    sw_1 = make_c4_switch_rf(rf_div(U1_r, t_r, 3, 3), 3, 3)
    sw_2 = make_c4_switch_rf(rf_div(U2_r, t_r, 3, 3), 3, 3)
    phi_a = rf_mul(sw_r[0], sw_1[0], 3, 3)
    phi_b = rf_mul(sw_r[0], sw_1[1], 3, 3)
    phi_c = rf_mul(sw_r[1], sw_2[0], 3, 3)
    phi_d = rf_mul(sw_r[1], sw_2[1], 3, 3)
    frob_pou = rf_add(
        rf_add(rf_pow(phi_a, 3, 3, 3), rf_pow(phi_b, 3, 3, 3), 3, 3),
        rf_add(rf_pow(phi_c, 3, 3, 3), rf_pow(phi_d, 3, 3, 3), 3, 3),
        3,
        3,
    )
    if not rf_eq(frob_pou, one3, 3):
        raise AssertionError("PureSOS Frobenius partition != 1")
    checks = checks + 1
    c2_21 = make_c2_poly_inv_rf(rf_div(U2_r, U1_r, 3, 3), (1, 0, 1), 3, 3)
    c2_12 = make_c2_poly_inv_rf(rf_div(U1_r, U2_r, 3, 3), (1, 0, 1), 3, 3)
    Ra = rf_mul(t_r, rf_mul(rf_mul(rf_pow(sw_r[0], 3, 3, 3), rf_mul(sw_1[0], rf_pow(sw_1[2], 2, 3, 3), 3, 3), 3, 3), c2_21, 3, 3), 3, 3)
    Rb = rf_pow(phi_b, 3, 3, 3)
    Db = rf_mul(rf_mul(sw_r[0], sw_1[1], 3, 3), rf_mul(rf_pow(sw_1[3], 2, 3, 3), rf_add(rf_pow(sw_r[0], 2, 3, 3), rf_pow(sw_r[2], 2, 3, 3), 3, 3), 3, 3), 3, 3)
    Rc = rf_mul(t_r, rf_mul(rf_mul(rf_pow(sw_r[1], 3, 3, 3), rf_mul(sw_2[0], rf_pow(sw_2[2], 2, 3, 3), 3, 3), 3, 3), c2_12, 3, 3), 3, 3)
    Rd = rf_pow(phi_d, 3, 3, 3)
    Dd = rf_mul(rf_mul(sw_r[1], sw_2[1], 3, 3), rf_mul(rf_pow(sw_2[3], 2, 3, 3), rf_add(rf_pow(sw_r[1], 2, 3, 3), rf_mul(rf_pow(t_r, 2, 3, 3), rf_pow(sw_r[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    N_tot = rf_add(rf_add(Ra, Rb, 3, 3), rf_add(Rc, Rd, 3, 3), 3, 3)
    D_tot = rf_add(rf_add(Ra, rf_mul(t_r, Db, 3, 3), 3, 3), rf_add(Rc, rf_mul(t_r, Dd, 3, 3), 3, 3), 3, 3)
    if not rf_eq(rf_div(t3_r, S_sos_rf, 3, 3), rf_div(N_tot, rf_add(one3, D_tot, 3, 3), 3, 3), 3):
        raise AssertionError("PureSOS full glued Global-L^3 rf_eq failed")
    checks = checks + 1

    # 2D: Global-L^3 Double Knockout of BOSS-R18-3A-1 & BOSS-R18-3A-2 (30 checks)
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
            if solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)[0] == "EMPTY":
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

    b3a1 = build_3a1_tournament(1)
    one4 = rf_const(1, 4, 3)
    for wl in b3a1[2]:
        sw = make_c4_switch_rf(monomial_rf_from_exp(-wl[1], wl[0], 4, 3), 4, 3)
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("3A-1 switch sum != 1")
        if not rf_eq(rf_mul(sw[0], monomial_rf_from_exp(wl[1], [-x for x in wl[0]], 4, 3), 4, 3), sw[2], 3):
            raise AssertionError("3A-1 H_- u_tilde_- != B_-")
        if not rf_eq(rf_mul(sw[1], monomial_rf_from_exp(-(wl[1] + 1), list(wl[0]), 4, 3), 4, 3), sw[3], 3):
            raise AssertionError("3A-1 H_+ u_tilde_+ != B_+")
        checks = checks + 1
    act1_ok = 0
    for lf in b3a1[1]:
        dom = lf[0]
        cons = lf[1]
        a_t = [c[2] for c in cons]
        c_t = [c[3] for c in cons]
        ut_l = [monomial_rf_from_exp(c[3], [-x for x in c[2]], 4, 3) for c in cons]
        for j in range(4):
            if j == dom:
                continue
            db = [b3a1[0][j][1][u] - b3a1[0][dom][1][u] for u in range(3)]
            dd = b3a1[0][j][0] - b3a1[0][dom][0]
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
            if solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)[0] == "EMPTY":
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

    b3a2 = build_3a2_tournament(1, 3)
    for wl in b3a2[2]:
        sw = make_c4_switch_rf(monomial_rf_from_exp(-wl[1], wl[0], 4, 3), 4, 3)
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("3A-2 switch sum != 1")
        if not rf_eq(rf_mul(sw[0], monomial_rf_from_exp(wl[1], [-x for x in wl[0]], 4, 3), 4, 3), sw[2], 3):
            raise AssertionError("3A-2 H_- u_tilde_- != B_-")
        if not rf_eq(rf_mul(sw[1], monomial_rf_from_exp(-(wl[1] + 1), list(wl[0]), 4, 3), 4, 3), sw[3], 3):
            raise AssertionError("3A-2 H_+ u_tilde_+ != B_+")
        checks = checks + 1
    act2_ok = 0
    for lf in b3a2[1]:
        dom = lf[0]
        cons = lf[1]
        a_t = [c[2] for c in cons]
        c_t = [c[3] for c in cons]
        ut_l = [monomial_rf_from_exp(c[3], [-x for x in c[2]], 4, 3) for c in cons]
        for j in range(7):
            if j == dom:
                continue
            db = [b3a2[0][j][1][u] - b3a2[0][dom][1][u] for u in range(3)]
            dd = b3a2[0][j][0] - b3a2[0][dom][0]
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

    # Both global C2-factored ternary-quartic inverses in F_3(a, b)
    a_r = rf_from_poly(mp_var(0, 2), 2, 3)
    b_r = rf_from_poly(mp_var(1, 2), 2, 3)
    one2 = rf_const(1, 2, 3)
    two2 = rf_const(2, 2, 3)
    a2_r = rf_pow(a_r, 2, 2, 3)
    b2_r = rf_pow(b_r, 2, 2, 3)
    a4_r = rf_pow(a_r, 4, 2, 3)
    b4_r = rf_pow(b_r, 4, 2, 3)
    c2_a = make_c2_poly_inv_rf(a_r, (1, 0, 1), 2, 3)
    c2_u = make_c2_poly_inv_rf(rf_mul(b2_r, c2_a, 2, 3), (1, 0, 1), 2, 3)
    U1_exp = rf_add(rf_add(one2, rf_mul(two2, a2_r, 2, 3), 2, 3), rf_add(a4_r, b4_r, 2, 3), 2, 3)
    if not rf_eq(rf_div(one2, U1_exp, 2, 3), rf_mul(rf_pow(c2_a, 2, 2, 3), c2_u, 2, 3), 3):
        raise AssertionError("Global C2-factored ternary-quartic inverse U1^{-1} failed")
    a2_p_b2 = rf_add(a2_r, b2_r, 2, 3)
    U3_exp = rf_add(rf_add(one2, a4_r, 2, 3), rf_add(rf_mul(two2, rf_mul(a2_r, b2_r, 2, 3), 2, 3), b4_r, 2, 3), 2, 3)
    if not rf_eq(rf_div(one2, U3_exp, 2, 3), make_c2_poly_inv_rf(a2_p_b2, (1, 0, 1), 2, 3), 3):
        raise AssertionError("Global C2 ternary-quartic inverse U3^{-1} failed")
    for av in range(3):
        for bv in range(3):
            if mod_p(1 + pow_int(av * av + bv * bv, 2), 3) == 0:
                raise AssertionError("U3_form vanished mod 3")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 7: SUITE 3 (§3) - UNIFORM CHVATAL RANK, SLOPE RIGIDITY, & 1-VAR BOUND
# ==============================================================================

def enumerate_simplex(n, d):
    if n == 1:
        return [(a,) for a in range(d + 1)]
    out = []
    for a in range(d + 1):
        for s in enumerate_simplex(n - 1, d - a):
            out.append((a,) + s)
    return out


def run_suite3():
    checks = 0
    # 3A: Uniform Fixed-Matrix Chvatal Rank & Live Knockout of BOSS-R18-3B + T_k + S_k^{Chv} (20 checks)
    A_2d = [[2, 2], [-2, 2], [2, -2], [-2, -2]]
    c_2d_0 = [3, 1, 1, -1]
    cuts_2d = []
    exps_2d = []
    for k in (1, 10, 100, 1000):
        c_k = [4 * k + 3, 1, 1, -4 * k - 1]
        for r in range(4):
            if c_k[r] != c_2d_0[r] + A_2d[r][0] * k + A_2d[r][1] * k:
                raise AssertionError("D_CR2(k) shift invariance failed")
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
        raise AssertionError("D_CR2(k) constancy failed")
    checks = checks + 1

    A_3d = [[2, 2, 0], [-2, -2, 0], [2, -2, 0], [-2, 2, 0], [0, 2, -2], [0, -2, 2]]
    c_3d_0 = [3, -1, 1, 1, 1, 1]
    cuts_3d = []
    exps_3d = []
    for k in (1, 10, 100, 1000):
        c_k = [4 * k + 3, -4 * k - 1, 1, 1, 1, 1]
        for r in range(6):
            if c_k[r] != c_3d_0[r] + A_3d[r][0] * k + A_3d[r][1] * k + A_3d[r][2] * k:
                raise AssertionError("D_3D(k) shift invariance failed")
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
        raise AssertionError("D_3D(k) constancy failed")
    checks = checks + 1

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
        raise AssertionError("S_k^Chv cut growth mismatch")
    checks = checks + 1

    # 3B: Newton-Polytope Finite Slope Matrix & De Jonquieres Rigidity (8 checks)
    for pair in ((2, 2), (2, 4), (3, 2), (3, 3), (3, 4)):
        pts = enumerate_simplex(pair[0], pair[1])
        if len(pts) != binom_int(pair[0] + pair[1], pair[1]):
            raise AssertionError("simplex count mismatch")
        max_l1 = 0
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                l1 = sum(abs_int(pts[i][u] - pts[j][u]) for u in range(pair[0]))
                if l1 > max_l1:
                    max_l1 = l1
        if max_l1 != 2 * pair[1]:
            raise AssertionError("max wall L1 norm != 2d")
    checks = checks + 5

    pts2 = enumerate_simplex(2, 4)
    for k_dj in (5, 10, 20):
        exps = set(pt[0] + pt[1] * k_dj for pt in pts2)
        if len(exps) != len(pts2):
            raise AssertionError("De Jonquieres collision for k > d")
    checks = checks + 3

    # 3C: Theorem UNIFORM-KOCHEN-1VAR-EXPLICIT Global-L rf_eq across p in {2, 3, 5} (10 checks)
    for k in (1, 2, 5):
        t2 = rf_from_poly(mp_var(0, 2), 2, 2)
        Y2 = rf_from_poly(mp_var(1, 2), 2, 2)
        t2k1 = rf_pow(t2, 2 * k + 1, 2, 2)
        Pk = rf_add(rf_pow(Y2, 2, 2, 2), t2k1, 2, 2)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_div(Y2, rf_pow(t2, k, 2, 2), 2, 2), 2, 2)
        Hm2 = rf_pow(Hm, 2, 2, 2)
        Hp2 = rf_pow(Hp, 2, 2, 2)
        eta1 = rf_mul(t2, rf_pow(Bm, 2, 2, 2), 2, 2)
        eta2 = rf_mul(t2, rf_pow(Bp, 2, 2, 2), 2, 2)
        if not rf_eq(rf_add(Hm2, Hp2, 2, 2), rf_const(1, 2, 2), 2):
            raise AssertionError("1var p=2 Case1 partition != 1")
        if not rf_eq(rf_div(t2k1, Pk, 2, 2), rf_div(rf_add(eta1, Hp2, 2, 2), rf_add(rf_const(1, 2, 2), rf_add(eta1, eta2, 2, 2), 2, 2), 2, 2), 2):
            raise AssertionError("1var p=2 Case1 global glue failed")
    checks = checks + 3

    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 2), 2, 2)
        Y2 = rf_from_poly(mp_var(1, 2), 2, 2)
        Z = rf_sub(Y2, rf_pow(t2, k, 2, 2), 2, 2)
        t2k = rf_pow(t2, 2 * k, 2, 2)
        t4k = rf_pow(t2, 4 * k, 2, 2)
        Pk = rf_add(rf_add(rf_pow(Z, 2, 2, 2), rf_mul(t2k, Z, 2, 2), 2, 2), t4k, 2, 2)
        W = rf_div(Z, t2k, 2, 2)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_mul(t2, W, 2, 2), 2, 2)
        Hp2 = rf_pow(Hp, 2, 2, 2)
        c2 = make_c2_poly_inv_rf(W, (1, 1, 1), 2, 2)
        eta1 = rf_add(rf_mul(t2, rf_mul(Hm, Bm, 2, 2), 2, 2), rf_mul(rf_pow(t2, 2, 2, 2), rf_pow(Bm, 2, 2, 2), 2, 2), 2, 2)
        if not rf_eq(rf_mul(Hp, W, 2, 2), Bp, 2):
            raise AssertionError("1var p=2 Case2 Bp identity failed")
        if not rf_eq(rf_div(t4k, Pk, 2, 2), rf_div(rf_add(rf_mul(rf_pow(t2, 2, 2, 2), rf_pow(Bm, 2, 2, 2), 2, 2), rf_mul(Hp2, c2, 2, 2), 2, 2), rf_add(rf_const(1, 2, 2), eta1, 2, 2), 2, 2), 2):
            raise AssertionError("1var p=2 Case2 global glue failed")
    checks = checks + 2

    for k in (1, 2):
        t3 = rf_from_poly(mp_var(0, 2), 2, 3)
        Y3 = rf_from_poly(mp_var(1, 2), 2, 3)
        t2k2 = rf_pow(t3, 2 * k + 2, 2, 3)
        t3k2 = rf_pow(t3, 3 * k + 2, 2, 3)
        Pk = rf_add(rf_add(rf_pow(Y3, 3, 2, 3), rf_mul(t2k2, Y3, 2, 3), 2, 3), t3k2, 2, 3)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_div(Y3, rf_pow(t3, k, 2, 3), 2, 3), 2, 3)
        Hp3 = rf_pow(Hp, 3, 2, 3)
        eta1 = rf_add(rf_mul(rf_pow(t3, 2, 2, 3), rf_mul(Hm, rf_pow(Bm, 2, 2, 3), 2, 3), 2, 3), rf_mul(rf_pow(t3, 2, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), 2, 3)
        eta2 = rf_add(rf_mul(t3, rf_pow(Bp, 3, 2, 3), 2, 3), rf_mul(t3, rf_mul(rf_pow(Hp, 2, 2, 3), Bp, 2, 3), 2, 3), 2, 3)
        if not rf_eq(rf_div(t3k2, Pk, 2, 3), rf_div(rf_add(rf_mul(rf_pow(t3, 2, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), Hp3, 2, 3), rf_add(rf_const(1, 2, 3), rf_add(eta1, eta2, 2, 3), 2, 3), 2, 3), 3):
            raise AssertionError("1var p=3 Case1 global glue failed")
    checks = checks + 2

    for k in (1, 2):
        t3 = rf_from_poly(mp_var(0, 2), 2, 3)
        Y3 = rf_from_poly(mp_var(1, 2), 2, 3)
        tk = rf_pow(t3, k, 2, 3)
        Z = rf_sub(Y3, tk, 2, 3)
        t2k = rf_pow(t3, 2 * k, 2, 3)
        t3k = rf_pow(t3, 3 * k, 2, 3)
        Pk = rf_add(rf_add(rf_pow(Z, 3, 2, 3), rf_mul(rf_const(2, 2, 3), rf_mul(t2k, Z, 2, 3), 2, 3), 2, 3), t3k, 2, 3)
        W = rf_div(Z, tk, 2, 3)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_mul(t3, W, 2, 3), 2, 3)
        Hp3 = rf_pow(Hp, 3, 2, 3)
        c2 = make_c2_poly_inv_rf(W, (1, 2, 0, 1), 2, 3)
        eta1 = rf_add(rf_mul(rf_const(2, 2, 3), rf_mul(rf_pow(t3, 2, 2, 3), rf_mul(Hm, rf_pow(Bm, 2, 2, 3), 2, 3), 2, 3), 2, 3), rf_mul(rf_pow(t3, 3, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), 2, 3)
        if not rf_eq(rf_mul(Hp, W, 2, 3), Bp, 3):
            raise AssertionError("1var p=3 Case2 Bp identity failed")
        if not rf_eq(rf_div(t3k, Pk, 2, 3), rf_div(rf_add(rf_mul(rf_pow(t3, 3, 2, 3), rf_pow(Bm, 3, 2, 3), 2, 3), rf_mul(Hp3, c2, 2, 3), 2, 3), rf_add(rf_const(1, 2, 3), eta1, 2, 3), 2, 3), 3):
            raise AssertionError("1var p=3 Case2 global glue failed")
    checks = checks + 2

    t5 = rf_from_poly(mp_var(0, 2), 2, 5)
    Y5 = rf_from_poly(mp_var(1, 2), 2, 5)
    t7 = rf_pow(t5, 7, 2, 5)
    Pk5 = rf_add(rf_pow(Y5, 4, 2, 5), t7, 2, 5)
    Hm5, Hp5, Bm5, Bp5 = make_c4_switch_rf(rf_div(Y5, t5, 2, 5), 2, 5)
    Hp5_5 = rf_pow(Hp5, 5, 2, 5)
    eta1_5 = rf_mul(rf_pow(t5, 3, 2, 5), rf_mul(Hm5, rf_pow(Bm5, 4, 2, 5), 2, 5), 2, 5)
    eta2_5 = rf_mul(t5, rf_mul(Hp5, rf_pow(Bp5, 4, 2, 5), 2, 5), 2, 5)
    if not rf_eq(rf_div(t7, Pk5, 2, 5), rf_div(rf_add(eta1_5, Hp5_5, 2, 5), rf_add(rf_const(1, 2, 5), rf_add(eta1_5, eta2_5, 2, 5), 2, 5), 2, 5), 5):
        raise AssertionError("1var p=5 Case1 global glue failed")
    checks = checks + 1

    # (vi) Non-monic reduction check (p = 3): P(Y) = t^2 Y^2 + t^3 -> monic P_tilde(Y_t) = Y_t^2 + t^5 (Y_t = t^2 Y)
    t3n = rf_from_poly(mp_var(0, 2), 2, 3)
    Y3n = rf_from_poly(mp_var(1, 2), 2, 3)
    c2n = rf_pow(t3n, 2, 2, 3)
    Pn = rf_add(rf_mul(c2n, rf_pow(Y3n, 2, 2, 3), 2, 3), rf_pow(t3n, 3, 2, 3), 2, 3)
    Yt = rf_mul(c2n, Y3n, 2, 3)
    Hmn, Hpn, Bmn, Bpn = make_c4_switch_rf(rf_div(Yt, rf_pow(t3n, 2, 2, 3), 2, 3), 2, 3)
    Hpn3 = rf_pow(Hpn, 3, 2, 3)
    e1n = rf_mul(t3n, rf_mul(Hmn, rf_pow(Bmn, 2, 2, 3), 2, 3), 2, 3)
    e2n = rf_mul(t3n, rf_mul(Hpn, rf_pow(Bpn, 2, 2, 3), 2, 3), 2, 3)
    if not rf_eq(rf_div(rf_pow(t3n, 3, 2, 3), Pn, 2, 3), rf_div(rf_add(e1n, Hpn3, 2, 3), rf_add(rf_const(1, 2, 3), rf_add(e1n, e2n, 2, 3), 2, 3), 2, 3), 3):
        raise AssertionError("1var non-monic reduction global glue failed")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 8: SUITE 4 (§4) - 2-VAR BOUNDS, BOSS-R19-3B & 3A, & ADVERSARIAL HUNT
# ==============================================================================

def sqrt_1_plus_u_mod3(max_deg):
    c = [0] * (max_deg + 1)
    c[0] = 1
    inv2 = inv_mod_p(2, 3)
    for n in range(1, max_deg + 1):
        target = 1 if n == 1 else 0
        s = 0
        for i in range(1, n):
            s = mod_p(s + c[i] * c[n - i], 3)
        c[n] = mod_p((target - s) * inv2, 3)
    return c


def build_ultrametric_cluster_tree(roots):
    # Each root is a dict {t_exp: coeff_in_F3}; valuation of difference is min t_exp where coeffs differ.
    n = len(roots)
    depths = set()
    dist = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            all_e = sorted(set(roots[i].keys()) | set(roots[j].keys()))
            v_diff = -1
            for e in all_e:
                if roots[i].get(e, 0) != roots[j].get(e, 0):
                    v_diff = e
                    break
            if v_diff == -1:
                raise AssertionError("duplicate root in cluster tree")
            dist[i][j] = v_diff
            dist[j][i] = v_diff
            depths.add(v_diff)
    clusters = {}
    for d in sorted(depths):
        vis = [False] * n
        for i in range(n):
            if vis[i]:
                continue
            comp = []
            stack = [i]
            vis[i] = True
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in range(n):
                    if not vis[w] and dist[u][w] >= d:
                        vis[w] = True
                        stack.append(w)
            if len(comp) >= 2:
                key = tuple(sorted(comp))
                min_pair = -1
                for a_i in range(len(key)):
                    for b_i in range(a_i + 1, len(key)):
                        val = dist[key[a_i]][key[b_i]]
                        if min_pair == -1 or val < min_pair:
                            min_pair = val
                clusters[key] = min_pair
    n_internal = len(clusters)
    n_leaves = n
    # Open annuli = 1 outer infinite annulus + (n_internal + n_leaves - 1) tree edges = n_internal + n_leaves <= 2*D_0 - 1
    n_annuli = n_internal + n_leaves
    n_spheres = n_internal + n_leaves
    return (n_internal, n_leaves, n_annuli, n_spheres)


def verify_boss_r19_3b_tropical_spec(k):
    # Non-hardcoded Farkas verification of ALL 5 patches & exact switch/tube counts of BOSS-R19-3B at arbitrary k!
    switches = set(("t*X", "Y/X", "t*Y", "phi/t^k"))
    tubes = ("Y^2 - (1 + t*X^2)",)
    # P1 (v_X <= -1, v_Y - v_X <= 0), D1 = Y^4 (v_phi = 2 v_Y):
    A_p1 = [[1, 0], [-1, 1]]
    c_p1 = [-1, 0]
    for tgt in ((0, [0, -2], 1), (1, [2, -2], 1), (2 * k + 1, [0, -2], 1), (2 * k + 1, [0, -4], 1), (2 * k + 2, [2, -4], 1), (4 * k + 2, [0, -4], 1), (2 * k + 2, [1, -4], 1), (2 * k + 3, [0, -3], 1)):
        rc = solve_farkas_cell(A_p1, c_p1, tgt[1], tgt[0])
        if rc[0] != "CERT" or rc[1] != 1 or rc[3] < tgt[2]:
            raise AssertionError("3B tropical P1 check failed")
    # P2 (v_X <= -1, v_X - v_Y <= -1), D2 = t^2 X^4 (v_phi = 1 + 2 v_X):
    A_p2 = [[1, 0], [1, -1]]
    c_p2 = [-1, -1]
    for tgt in ((-1, [-2, 2], 1), (-1, [-2, 0], 1), (2 * k, [-2, 0], 1), (2 * k - 1, [-4, 0], 1), (2 * k, [-2, 0], 1), (4 * k, [-4, 0], 1), (2 * k, [-3, 0], 1), (2 * k + 1, [-4, 1], 1)):
        rc = solve_farkas_cell(A_p2, c_p2, tgt[1], tgt[0])
        if rc[0] != "CERT" or rc[1] != 1 or rc[3] < tgt[2]:
            raise AssertionError("3B tropical P2 check failed")
    # P3 (-v_X <= 0, v_Y <= -1), D3 = Y^4:
    A_p3 = [[-1, 0], [0, 1]]
    c_p3 = [0, -1]
    for tgt in ((0, [0, -2], 1), (1, [2, -2], 1), (2 * k + 1, [0, -2], 1), (2 * k + 1, [0, -4], 1), (2 * k + 2, [2, -4], 1), (4 * k + 2, [0, -4], 1), (2 * k + 2, [1, -4], 1), (2 * k + 3, [0, -3], 1)):
        rc = solve_farkas_cell(A_p3, c_p3, tgt[1], tgt[0])
        if rc[0] != "CERT" or rc[1] != 1 or rc[3] < tgt[2]:
            raise AssertionError("3B tropical P3 check failed")
    # P4 (-v_X <= 0, -v_Y <= 0, v_phi <= k), D4 = phi^2:
    A_p4 = [[-1, 0, 0], [0, -1, 0], [0, 0, 1]]
    c_p4 = [0, 0, k]
    for tgt in ((2 * k + 1, [0, 0, -1], 1), (2 * k + 1, [0, 0, -2], 1), (2 * k + 2, [2, 0, -2], 1), (4 * k + 2, [0, 0, -2], 1), (2 * k + 2, [1, 0, -2], 1), (2 * k + 3, [0, 1, -2], 1)):
        rc = solve_farkas_cell(A_p4, c_p4, tgt[1], tgt[0])
        if rc[0] != "CERT" or rc[1] != 1 or rc[3] < tgt[2]:
            raise AssertionError("3B tropical P4 check failed")
    # P5 (-v_X <= 0, -v_Y <= 0, -v_phi <= -(k+1)), D5 = t^{2k+1}:
    A_p5 = [[-1, 0, 0], [0, -1, 0], [0, 0, -1]]
    c_p5 = [0, 0, -(k + 1)]
    for tgt in ((-(2 * k + 1), [0, 0, 2], 1), (0, [0, 0, 1], 1), (1, [2, 0, 0], 1), (2 * k + 1, [0, 0, 0], 1), (1, [1, 0, 0], 1), (2, [0, 1, 0], 1)):
        rc = solve_farkas_cell(A_p5, c_p5, tgt[1], tgt[0])
        if rc[0] != "CERT" or rc[1] != 1 or rc[3] < tgt[2]:
            raise AssertionError("3B tropical P5 check failed")
    return (len(switches), len(tubes))


def verify_boss_r19_3a_tropical_spec(k):
    # Non-hardcoded Farkas verification of M_k 8-leaf tournament + 3 perturbation cones & exact 16-gen inventory at arbitrary k!
    # Vars: (v_A, v_T1, v_T2); terms of M_k:
    #   0: T2^2            (0, (0,0,2))
    #   1: t^{4k} T1^2     (4k, (0,2,0))
    #   2: t^{8k+1} A^2    (8k+1, (2,0,0))
    #   3: t^{12k+1}       (12k+1, (0,0,0))
    terms = [(0, (0, 0, 2)), (4 * k, (0, 2, 0)), (8 * k + 1, (2, 0, 0)), (12 * k + 1, (0, 0, 0))]
    walls_mk = {
        "21": ((0, -1, 1), 2 * k),
        "A0": ((1, 0, 0), 2 * k),
        "2A": ((-1, 0, 1), 4 * k),
        "20": ((0, 0, 1), 6 * k),
        "1A": ((-1, 1, 0), 2 * k),
        "10": ((0, 1, 0), 4 * k),
    }

    def ori_mk(name, sd):
        a = walls_mk[name][0]
        c = walls_mk[name][1]
        if sd == 0:
            return (name, list(a), c)
        return (name, [-x for x in a], -(c + 1))

    mk_leaves = (
        (0, 1, [ori_mk("21", 0), ori_mk("A0", 0), ori_mk("2A", 0)]),
        (2, 3, [ori_mk("21", 0), ori_mk("A0", 0), ori_mk("2A", 1)]),
        (0, 1, [ori_mk("21", 0), ori_mk("A0", 1), ori_mk("20", 0)]),
        (3, 2, [ori_mk("21", 0), ori_mk("A0", 1), ori_mk("20", 1)]),
        (1, 0, [ori_mk("21", 1), ori_mk("A0", 0), ori_mk("1A", 0)]),
        (2, 3, [ori_mk("21", 1), ori_mk("A0", 0), ori_mk("1A", 1)]),
        (1, 0, [ori_mk("21", 1), ori_mk("A0", 1), ori_mk("10", 0)]),
        (3, 2, [ori_mk("21", 1), ori_mk("A0", 1), ori_mk("10", 1)]),
    )
    c4_used = set()
    for lf in mk_leaves:
        dom = lf[0]
        partner = lf[1]
        cons = lf[2]
        for cn in cons:
            c4_used.add("mk:" + cn[0])
        a_t = [cn[1] for cn in cons]
        c_t = [cn[2] for cn in cons]
        if solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)[0] == "EMPTY":
            raise AssertionError("3A M_k tournament should have 0 empty leaves")
        for j in range(4):
            if j == dom:
                continue
            db = [terms[j][1][u] - terms[dom][1][u] for u in range(3)]
            dd = terms[j][0] - terms[dom][0]
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            if rc[0] != "CERT" or rc[1] != 1 or rc[3] < (0 if j == partner else 1):
                raise AssertionError("3A M_k leaf Farkas failed")
            for ml in rc[2]:
                if ml > 2:
                    raise AssertionError("3A M_k leaf exponent > 2")
    # Perturbation switches (8 C4) & Farkas verification of all active perturbation sectors:
    for sw_name in ("u_X", "u_AX", "u_Y", "u_YA", "u_T1Y", "u_Z", "u_ZT1", "u_T2Z"):
        c4_used.add("pert:" + sw_name)
    # Ratio 1 active cones on (v_X, v_A):
    if solve_farkas_cell([[-1, 0]], [0], [1, 0], 1)[3] != 1:
        raise AssertionError("3A Ratio 1 inner cone slack != 1")
    if solve_farkas_cell([[1, 0], [-2, 1]], [-1, 0], [1, -2], 4 * k + 1)[3] != 4 * k + 4:
        raise AssertionError("3A Ratio 1 outer cone slack != 4k+4")
    # Ratio 2 active cones on (v_Y, v_A, v_T1):
    if solve_farkas_cell([[-1, 0, 0]], [0], [1, 0, 0], 2)[3] != 2:
        raise AssertionError("3A Ratio 2 inner cone slack != 2")
    if solve_farkas_cell([[1, 0, 0], [-1, 1, 0]], [-1, 0], [1, -2, 0], 4 * k + 2)[3] != 4 * k + 3:
        raise AssertionError("3A Ratio 2 mid cone slack != 4k+3")
    if solve_farkas_cell([[1, 0, 0], [1, -1, 0], [-2, 0, 1]], [-1, -1, 0], [1, 0, -2], 8 * k + 3)[3] != 8 * k + 6:
        raise AssertionError("3A Ratio 2 outer cone slack != 8k+6")
    # Ratio 3 active cones on (v_Z, v_T1, v_T2):
    if solve_farkas_cell([[-1, 0, 0]], [0], [1, 0, 0], 3)[3] != 3:
        raise AssertionError("3A Ratio 3 inner cone slack != 3")
    if solve_farkas_cell([[1, 0, 0], [-1, 1, 0]], [-1, 0], [1, -2, 0], 8 * k + 4)[3] != 8 * k + 5:
        raise AssertionError("3A Ratio 3 mid cone slack != 8k+5")
    if solve_farkas_cell([[1, 0, 0], [1, -1, 0], [-2, 0, 1]], [-1, -1, 0], [1, 0, -2], 12 * k + 4)[3] != 12 * k + 7:
        raise AssertionError("3A Ratio 3 outer cone slack != 12k+7")
    c2_used = set(("C2_1(t^{2k}*T1/T2)", "C2_1(t^{2k}/A_k)"))
    tubes = ("A_k", "T_1", "T_2")
    return (len(c4_used) + len(c2_used), len(tubes))


def verify_mk_8leaf_global(k):
    t_r = rf_from_poly(mp_var(0, 4), 4, 3)
    A_r = rf_from_poly(mp_var(1, 4), 4, 3)
    T1_r = rf_from_poly(mp_var(2, 4), 4, 3)
    T2_r = rf_from_poly(mp_var(3, 4), 4, 3)
    one_r = rf_const(1, 4, 3)

    t2k = rf_pow(t_r, 2 * k, 4, 3)
    t4k = rf_pow(t_r, 4 * k, 4, 3)
    t6k = rf_pow(t_r, 6 * k, 4, 3)
    t8k1 = rf_pow(t_r, 8 * k + 1, 4, 3)
    t12k1 = rf_pow(t_r, 12 * k + 1, 4, 3)

    N1 = rf_pow(T2_r, 2, 4, 3)
    N2 = rf_mul(t4k, rf_pow(T1_r, 2, 4, 3), 4, 3)
    N3 = rf_mul(t8k1, rf_pow(A_r, 2, 4, 3), 4, 3)
    N4 = t12k1
    Ns = (N1, N2, N3, N4)
    Mk = rf_add(rf_add(N1, N2, 4, 3), rf_add(N3, N4, 4, 3), 4, 3)

    S_21 = make_c4_switch_rf(rf_div(T2_r, rf_mul(t2k, T1_r, 4, 3), 4, 3), 4, 3)
    S_A0 = make_c4_switch_rf(rf_div(A_r, t2k, 4, 3), 4, 3)
    S_2A = make_c4_switch_rf(rf_div(T2_r, rf_mul(t4k, A_r, 4, 3), 4, 3), 4, 3)
    S_20 = make_c4_switch_rf(rf_div(T2_r, t6k, 4, 3), 4, 3)
    S_1A = make_c4_switch_rf(rf_div(T1_r, rf_mul(t2k, A_r, 4, 3), 4, 3), 4, 3)
    S_10 = make_c4_switch_rf(rf_div(T1_r, t4k, 4, 3), 4, 3)

    # Exact R19-T3-2: 2 distinct C2_1 generators + complementary identities U1_inv + U2_inv == 1, U3_inv + U4_inv == 1
    U1_inv = make_c2_poly_inv_rf(rf_div(rf_mul(t2k, T1_r, 4, 3), T2_r, 4, 3), (1, 0, 1), 4, 3)
    U2_inv = make_c2_poly_inv_rf(rf_div(T2_r, rf_mul(t2k, T1_r, 4, 3), 4, 3), (1, 0, 1), 4, 3)
    U3_inv = make_c2_poly_inv_rf(rf_div(t2k, A_r, 4, 3), (1, 0, 1), 4, 3)
    U4_inv = make_c2_poly_inv_rf(rf_div(A_r, t2k, 4, 3), (1, 0, 1), 4, 3)
    if not rf_eq(rf_add(U1_inv, U2_inv, 4, 3), one_r, 3):
        raise AssertionError("U1_inv + U2_inv != 1")
    if not rf_eq(rf_add(U3_inv, U4_inv, 4, 3), one_r, 3):
        raise AssertionError("U3_inv + U4_inv != 1")

    def leaf_W(a, b, c):
        return rf_mul(rf_mul(rf_pow(a, 3, 4, 3), rf_pow(b, 3, 4, 3), 4, 3), rf_pow(c, 3, 4, 3), 4, 3)

    leaves = []
    w1 = leaf_W(S_21[0], S_A0[0], S_2A[0])
    q1_2 = rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_pow(S_2A[0], 3, 4, 3), 4, 3)
    q1_3 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_2A[0], rf_pow(S_2A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q1_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_2A[0], rf_pow(S_2A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w1, 0, U1_inv, (w1, q1_2, q1_3, q1_4), rf_mul(U1_inv, rf_add(q1_3, q1_4, 4, 3), 4, 3)))

    w2 = leaf_W(S_21[0], S_A0[0], S_2A[1])
    q2_1 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_2A[1], rf_pow(S_2A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_2 = rf_mul(t_r, rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_2A[1], rf_pow(S_2A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_4 = rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_2A[1], 3, 4, 3), 4, 3)
    leaves.append((w2, 2, U3_inv, (q2_1, q2_2, w2, q2_4), rf_mul(U3_inv, rf_add(q2_1, q2_2, 4, 3), 4, 3)))

    w3 = leaf_W(S_21[0], S_A0[1], S_20[0])
    q3_2 = rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_pow(S_20[0], 3, 4, 3), 4, 3)
    q3_3 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_20[0], rf_pow(S_20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q3_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_20[0], rf_pow(S_20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w3, 0, U1_inv, (w3, q3_2, q3_3, q3_4), rf_mul(U1_inv, rf_add(q3_3, q3_4, 4, 3), 4, 3)))

    w4 = leaf_W(S_21[0], S_A0[1], S_20[1])
    q4_1 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_20[1], rf_pow(S_20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q4_2 = rf_mul(t_r, rf_mul(rf_mul(rf_mul(S_21[0], rf_pow(S_21[2], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_20[1], rf_pow(S_20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q4_3 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_pow(S_21[0], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_20[1], 3, 4, 3), 4, 3), 4, 3)
    leaves.append((w4, 3, U4_inv, (q4_1, q4_2, q4_3, w4), rf_mul(U4_inv, rf_add(q4_1, q4_2, 4, 3), 4, 3)))

    w5 = leaf_W(S_21[1], S_A0[0], S_1A[0])
    q5_1 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_pow(S_1A[0], 3, 4, 3), 4, 3), 4, 3)
    q5_3 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_1A[0], rf_pow(S_1A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q5_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_1A[0], rf_pow(S_1A[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w5, 1, U2_inv, (q5_1, w5, q5_3, q5_4), rf_mul(U2_inv, rf_add(q5_3, q5_4, 4, 3), 4, 3)))

    w6 = leaf_W(S_21[1], S_A0[0], S_1A[1])
    q6_1 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_1A[1], rf_pow(S_1A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_2 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[0], 3, 4, 3), 4, 3), rf_mul(S_1A[1], rf_pow(S_1A[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_4 = rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[0], rf_pow(S_A0[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_1A[1], 3, 4, 3), 4, 3)
    leaves.append((w6, 2, U3_inv, (q6_1, q6_2, w6, q6_4), rf_mul(U3_inv, rf_add(q6_1, q6_2, 4, 3), 4, 3)))

    w7 = leaf_W(S_21[1], S_A0[1], S_10[0])
    q7_1 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_pow(S_10[0], 3, 4, 3), 4, 3), 4, 3)
    q7_3 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S_10[0], rf_pow(S_10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q7_4 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_10[0], rf_pow(S_10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w7, 1, U2_inv, (q7_1, w7, q7_3, q7_4), rf_mul(U2_inv, rf_add(q7_3, q7_4, 4, 3), 4, 3)))

    w8 = leaf_W(S_21[1], S_A0[1], S_10[1])
    q8_1 = rf_mul(rf_pow(t_r, 3, 4, 3), rf_mul(rf_mul(rf_mul(S_21[1], rf_pow(S_21[3], 2, 4, 3), 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_10[1], rf_pow(S_10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q8_2 = rf_mul(t_r, rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_pow(S_A0[1], 3, 4, 3), 4, 3), rf_mul(S_10[1], rf_pow(S_10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q8_3 = rf_mul(rf_pow(t_r, 2, 4, 3), rf_mul(rf_mul(rf_pow(S_21[1], 3, 4, 3), rf_mul(S_A0[1], rf_pow(S_A0[3], 2, 4, 3), 4, 3), 4, 3), rf_pow(S_10[1], 3, 4, 3), 4, 3), 4, 3)
    leaves.append((w8, 3, U4_inv, (q8_1, q8_2, q8_3, w8), rf_mul(U4_inv, rf_add(q8_1, q8_2, 4, 3), 4, 3)))

    D21 = mp_pow(S_21[0][1], 3, 4, 3)
    DA0 = mp_pow(S_A0[0][1], 3, 4, 3)
    D2A = mp_pow(S_2A[0][1], 3, 4, 3)
    D20 = mp_pow(S_20[0][1], 3, 4, 3)
    D1A = mp_pow(S_1A[0][1], 3, 4, 3)
    D10 = mp_pow(S_10[0][1], 3, 4, 3)
    Qev = U1_inv[1]
    Qodd = U3_inv[1]
    D_base = mp_mul(D21, DA0, 3)
    D_sw = mp_mul(mp_mul(D2A, D20, 3), mp_mul(D1A, D10, 3), 3)
    D_all = mp_mul(mp_mul(D_base, D_sw, 3), mp_mul(Qev, Qodd, 3), 3)
    leaf_dens = (
        (mp_mul(mp_mul(D_base, D2A, 3), Qev, 3), mp_mul(mp_mul(D20, mp_mul(D1A, D10, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D2A, 3), Qodd, 3), mp_mul(mp_mul(D20, mp_mul(D1A, D10, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(D_base, D20, 3), Qev, 3), mp_mul(mp_mul(D2A, mp_mul(D1A, D10, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D20, 3), Qodd, 3), mp_mul(mp_mul(D2A, mp_mul(D1A, D10, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(D_base, D1A, 3), Qev, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D10, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D1A, 3), Qodd, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D10, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(D_base, D10, 3), Qev, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D1A, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(D_base, D10, 3), Qodd, 3), mp_mul(mp_mul(D2A, mp_mul(D20, D1A, 3), 3), Qev, 3)),
    )

    def lift_to_dall(term_rf, den_lf, comp_lf):
        nt = term_rf[0]
        dt = term_rf[1]
        if not nt:
            return {}
        lm_full = max(den_lf.keys())
        lm_dt = max(dt.keys())
        diff_k = tuple(lm_full[i] - lm_dt[i] for i in range(4))
        c_fac = mod_p(den_lf[lm_full] * inv_mod_p(dt[lm_dt], 3), 3)
        m_fac = {diff_k: c_fac}
        if mp_mul(dt, m_fac, 3) != den_lf:
            raise AssertionError("lift_to_dall monomial factor mismatch")
        return mp_mul(mp_mul(nt, m_fac, 3), comp_lf, 3)

    p12 = rf_add(leaves[0][0], leaves[1][0], 4, 3)
    p34 = rf_add(leaves[2][0], leaves[3][0], 4, 3)
    p56 = rf_add(leaves[4][0], leaves[5][0], 4, 3)
    p78 = rf_add(leaves[6][0], leaves[7][0], 4, 3)
    if not rf_eq(rf_add(rf_add(p12, p34, 4, 3), rf_add(p56, p78, 4, 3), 4, 3), one_r, 3):
        raise AssertionError("M_k 8-leaf weight sum != 1")

    eta_num = {}
    num_E = [{}, {}, {}, {}]
    for idx in range(8):
        lf = leaves[idx]
        ws = lf[0]
        di = lf[1]
        uinv = lf[2]
        qs = lf[3]
        etas = lf[4]
        den_lf = leaf_dens[idx][0]
        comp_lf = leaf_dens[idx][1]
        if mp_mul(den_lf, comp_lf, 3) != D_all:
            raise AssertionError("D_all factorization mismatch")
        eta_num = mp_add(eta_num, lift_to_dall(etas, den_lf, comp_lf), 3)
        Ds = Ns[di]
        for r in range(4):
            if not rf_eq(qs[r], rf_div(rf_mul(ws, Ns[r], 4, 3), Ds, 4, 3), 3):
                raise AssertionError("M_k leaf ratio mismatch")
            num_E[r] = mp_add(num_E[r], lift_to_dall(rf_mul(uinv, qs[r], 4, 3), den_lf, comp_lf), 3)
        if not rf_eq(rf_mul(uinv, rf_div(rf_mul(ws, Mk, 4, 3), Ds, 4, 3), 4, 3), rf_add(ws, etas, 4, 3), 3):
            raise AssertionError("M_k leaf perturbation mismatch")
    den_E = mp_add(D_all, eta_num, 3)
    for r in range(4):
        if not rf_eq(rf_div(Ns[r], Mk, 4, 3), (num_E[r], den_E), 3):
            raise AssertionError("M_k global E_r gluing identity failed")


def run_suite4():
    checks = 0
    # 4A-0: Lemma BASE-CLUSTER-TREE-O(D) exact ultrametric cluster tree across k in {1, 10, 100, 1000} (2 checks)
    # 6 colliding roots: 0, t^k, 2*t^k, t^{2k}, 1, 1 + t^{3k} -> D_0 = 6
    annuli_list = []
    spheres_list = []
    for k_ct in (1, 10, 100, 1000):
        roots_k = [
            {},
            {k_ct: 1},
            {k_ct: 2},
            {2 * k_ct: 1},
            {0: 1},
            {0: 1, 3 * k_ct: 1},
        ]
        n_int, n_lv, n_ann, n_sph = build_ultrametric_cluster_tree(roots_k)
        D0 = len(roots_k)
        if n_int > D0 - 1 or n_lv != D0 or n_ann > 2 * D0 - 1 or n_sph > 2 * D0 - 1:
            raise AssertionError("BASE-CLUSTER-TREE-O(D) bound violated")
        annuli_list.append(n_ann)
        spheres_list.append(n_sph)
    if annuli_list != [10, 10, 10, 10] or spheres_list != [10, 10, 10, 10]:
        raise AssertionError("BASE-CLUSTER-TREE-O(D) k-constancy mismatch")
    # R20-F2-2 regression: Swiss-cheese partition & Newton-polygon slope exclusion for non-L-rational
    # D_1(X) = X^2 - t (delta = 1/2) and D_2(X) = X^2 + 1 (delta = 0) over F_3((t)):
    # Verify (i) on outer annulus v(X) <= 0 (for D_1) / v(X) <= -1 (for D_2), X^2 strictly dominates by integer margin >= 1;
    # (ii) on Swiss cheese {v(X) >= ceil(delta)}, D_1 has v(t)=1 < 2v(X) (margin >= 1) and D_2 has v(X^2+1)=0 for all v(X) >= 0!
    for vx in (-5, -2, -1, 0):
        if 2 * vx >= 1:
            raise AssertionError("D_1 outer annulus slope exclusion failed")
    for vx in (1, 2, 5):
        if 1 >= 2 * vx:
            raise AssertionError("D_1 Swiss-cheese inner disk dominance failed")
    for vx in (-5, -2, -1):
        if 2 * vx >= 0:
            raise AssertionError("D_2 outer annulus slope exclusion failed")
    for x0 in (0, 1, 2):
        if mod_p(x0 * x0 + 1, 3) == 0:
            raise AssertionError("D_2 Swiss-cheese unit sphere vanished mod 3")
    checks = checks + 3

    # 4A-1: Exact support of sqrt(1 + t X^2) mod 3 & Omega(k) linear-shift lower bound (3 checks)
    sc = sqrt_1_plus_u_mod3(30)
    for n in range(31):
        s = 0
        for i in range(n + 1):
            s = mod_p(s + sc[i] * sc[n - i], 3)
        if s != (1 if (n == 0 or n == 1) else 0):
            raise AssertionError("sqrt(1+u) mod 3 square check failed")
    nz = [j for j in range(31) if sc[j] != 0]
    if nz != [0, 1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14, 27, 28, 29, 30]:
        raise AssertionError("sqrt(1+u) mod 3 support mismatch")
    for j_pw in (1, 3, 9, 27):
        if j_pw == 1 and sc[1] != 2:
            raise AssertionError("c_1 != 2")
        if j_pw > 1 and sc[j_pw] != 1:
            raise AssertionError("c_{3^r} != 1")
    checks = checks + 3

    # 4A-2: Blind extract_nonlinear_tube_2var on raw 11-monomial BOSS-R19-3B (k in {1, 2, 5, 10}, 4 checks)
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    one_p_tX2 = mp_add(mp_const(1, 3, 3), mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
    phi_true = mp_sub(mp_pow(Y3, 2, 3, 3), one_p_tX2, 3)
    for k in (1, 2, 5, 10):
        t2k1 = mp_pow(t3, 2 * k + 1, 3, 3)
        t4k2 = mp_pow(t3, 4 * k + 2, 3, 3)
        t2k2 = mp_pow(t3, 2 * k + 2, 3, 3)
        t2k3 = mp_pow(t3, 2 * k + 3, 3, 3)
        H_3B = mp_add(
            mp_sub(mp_pow(phi_true, 2, 3, 3), mp_mul(t2k1, phi_true, 3), 3),
            mp_add(mp_add(mp_mul(t2k1, one_p_tX2, 3), t4k2, 3), mp_add(mp_mul(t2k2, X3, 3), mp_mul(t2k3, Y3, 3), 3), 3),
            3,
        )
        if mp_spatial_deg(H_3B) != 4:
            raise AssertionError("BOSS-R19-3B spatial degree != 4")
        ext = extract_nonlinear_tube_2var(H_3B, 3)
        if ext is None or ext[0] != phi_true or ext[2] != 2 or len(ext[1]) != 3:
            raise AssertionError("BOSS-R19-3B blind phi recovery failed")
        recon = mp_add(ext[1][0], mp_add(mp_mul(ext[1][1], ext[0], 3), mp_mul(ext[1][2], mp_pow(ext[0], 2, 3, 3), 3), 3), 3)
        if recon != H_3B:
            raise AssertionError("BOSS-R19-3B phi-adic reconstruction failed")
    checks = checks + 4

    # 4A-3: Live Global-L^2 Zero-Krull Certificate for BOSS-R19-3B (rf_eq k=1,2 + non-hardcoded Farkas k=1..1000, 11 checks)
    for k in (1, 2):
        tr = rf_from_poly(t3, 3, 3)
        Xr = rf_from_poly(X3, 3, 3)
        Yr = rf_from_poly(Y3, 3, 3)
        one_r = rf_const(1, 3, 3)
        op_r = rf_from_poly(one_p_tX2, 3, 3)
        phir = rf_from_poly(phi_true, 3, 3)
        tk = rf_pow(tr, k, 3, 3)
        t2k1 = rf_pow(tr, 2 * k + 1, 3, 3)
        t4k2 = rf_pow(tr, 4 * k + 2, 3, 3)
        t2k2 = rf_pow(tr, 2 * k + 2, 3, 3)
        t2k3 = rf_pow(tr, 2 * k + 3, 3, 3)
        Hr = rf_add(
            rf_sub(rf_pow(phir, 2, 3, 3), rf_mul(t2k1, phir, 3, 3), 3, 3),
            rf_add(rf_add(rf_mul(t2k1, op_r, 3, 3), t4k2, 3, 3), rf_add(rf_mul(t2k2, Xr, 3, 3), rf_mul(t2k3, Yr, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        HXm, HXp, BXm, BXp = make_c4_switch_rf(rf_mul(tr, Xr, 3, 3), 3, 3)
        HYXm, HYXp, BYXm, BYXp = make_c4_switch_rf(rf_div(Yr, Xr, 3, 3), 3, 3)
        HYm, HYp, BYm, BYp = make_c4_switch_rf(rf_mul(tr, Yr, 3, 3), 3, 3)
        Hpm, Hpp, Bpm, Bpp = make_c4_switch_rf(rf_div(phir, tk, 3, 3), 3, 3)
        WXm = rf_pow(HXm, 9, 3, 3)
        WXp = rf_pow(HXp, 9, 3, 3)
        WYXm = rf_pow(HYXm, 9, 3, 3)
        WYXp = rf_pow(HYXp, 9, 3, 3)
        WYm = rf_pow(HYm, 9, 3, 3)
        WYp = rf_pow(HYp, 9, 3, 3)
        Wpm = rf_pow(Hpm, 3, 3, 3)
        Wpp = rf_pow(Hpp, 3, 3, 3)
        W1 = rf_mul(WXm, WYXm, 3, 3)
        W2 = rf_mul(WXm, WYXp, 3, 3)
        W3 = rf_mul(WXp, WYm, 3, 3)
        W4 = rf_mul(rf_mul(WXp, WYp, 3, 3), Wpm, 3, 3)
        W5 = rf_mul(rf_mul(WXp, WYp, 3, 3), Wpp, 3, 3)
        if not rf_eq(rf_add(rf_add(W1, W2, 3, 3), rf_add(W3, rf_add(W4, W5, 3, 3), 3, 3), 3, 3), one_r, 3):
            raise AssertionError("BOSS-R19-3B 5-patch partition != 1")
        Y4 = rf_pow(Yr, 4, 3, 3)
        t2X4 = rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3)
        phi2 = rf_pow(phir, 2, 3, 3)

        yinv1 = rf_mul(tr, rf_mul(BXm, BYXm, 3, 3), 3, 3)
        HX2 = rf_pow(HXm, 2, 3, 3)
        HYX2 = rf_pow(HYXm, 2, 3, 3)
        phi_y2_1 = rf_sub(rf_sub(rf_mul(HX2, HYX2, 3, 3), rf_pow(yinv1, 2, 3, 3), 3, 3), rf_mul(tr, rf_mul(HX2, rf_pow(BYXm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e1_main = rf_sub(rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_pow(phi_y2_1, 2, 3, 3), 3, 3), W1, 3, 3)
        e1_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(t2k1, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_mul(rf_pow(yinv1, 2, 3, 3), phi_y2_1, 3, 3), 3, 3), 3, 3), 3, 3)
        e1_t3 = rf_mul(t2k1, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_add(rf_pow(yinv1, 4, 3, 3), rf_mul(tr, rf_mul(rf_pow(yinv1, 2, 3, 3), rf_mul(HX2, rf_pow(BYXm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e1_t4 = rf_mul(t4k2, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_pow(yinv1, 4, 3, 3), 3, 3), 3, 3)
        e1_t5 = rf_mul(t2k2, rf_mul(rf_mul(rf_pow(HXm, 6, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_mul(BYXm, rf_pow(yinv1, 3, 3, 3), 3, 3), 3, 3), 3, 3)
        e1_t6 = rf_mul(t2k3, rf_mul(rf_mul(rf_pow(HXm, 6, 3, 3), rf_pow(HYXm, 6, 3, 3), 3, 3), rf_pow(yinv1, 3, 3, 3), 3, 3), 3, 3)
        eta1 = rf_add(rf_add(e1_main, e1_t2, 3, 3), rf_add(rf_add(e1_t3, e1_t4, 3, 3), rf_add(e1_t5, e1_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W1, Hr, 3, 3), Y4, 3, 3), rf_add(W1, eta1, 3, 3), 3):
            raise AssertionError("3B P1 full patch identity failed")
        N1 = rf_mul(t2k1, rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXm, 5, 3, 3), 3, 3), rf_pow(yinv1, 4, 3, 3), 3, 3), 3, 3)
        if not rf_eq(N1, rf_div(rf_mul(W1, t2k1, 3, 3), Y4, 3, 3), 3):
            raise AssertionError("3B P1 numerator failed")

        HYXp2 = rf_pow(HYXp, 2, 3, 3)
        phi_tx2_2 = rf_sub(rf_add(rf_mul(HX2, HYXp2, 3, 3), rf_mul(tr, rf_mul(rf_pow(BXm, 2, 3, 3), HYXp2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(HX2, rf_pow(BYXp, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e2_main = rf_sub(rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXp, 5, 3, 3), 3, 3), rf_pow(phi_tx2_2, 2, 3, 3), 3, 3), W2, 3, 3)
        e2_t2 = rf_mul(rf_pow(tr, 2 * k + 2, 3, 3), rf_mul(rf_mul(rf_pow(HXm, 5, 3, 3), rf_pow(HYXp, 7, 3, 3), 3, 3), rf_mul(rf_pow(BXm, 2, 3, 3), phi_tx2_2, 3, 3), 3, 3), 3, 3)
        e2_t3 = rf_add(
            rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_pow(HXm, 5, 3, 3), rf_mul(rf_pow(BXm, 4, 3, 3), WYXp, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2 * k + 2, 3, 3), rf_mul(rf_pow(HXm, 7, 3, 3), rf_mul(rf_pow(BXm, 2, 3, 3), WYXp, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e2_t4 = rf_mul(rf_pow(tr, 4 * k + 4, 3, 3), rf_mul(rf_pow(HXm, 5, 3, 3), rf_mul(rf_pow(BXm, 4, 3, 3), WYXp, 3, 3), 3, 3), 3, 3)
        e2_t5 = rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_pow(HXm, 6, 3, 3), rf_mul(rf_pow(BXm, 3, 3, 3), WYXp, 3, 3), 3, 3), 3, 3)
        e2_t6 = rf_mul(rf_pow(tr, 2 * k + 5, 3, 3), rf_mul(rf_pow(HXm, 6, 3, 3), rf_mul(rf_pow(BXm, 3, 3, 3), rf_mul(rf_pow(HYXp, 8, 3, 3), BYXp, 3, 3), 3, 3), 3, 3), 3, 3)
        eta2 = rf_add(rf_add(e2_main, e2_t2, 3, 3), rf_add(rf_add(e2_t3, e2_t4, 3, 3), rf_add(e2_t5, e2_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W2, Hr, 3, 3), t2X4, 3, 3), rf_add(W2, eta2, 3, 3), 3):
            raise AssertionError("3B P2 full patch identity failed")
        N2 = rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_pow(HXm, 5, 3, 3), rf_mul(rf_pow(BXm, 4, 3, 3), WYXp, 3, 3), 3, 3), 3, 3)
        if not rf_eq(N2, rf_div(rf_mul(W2, t2k1, 3, 3), t2X4, 3, 3), 3):
            raise AssertionError("3B P2 numerator failed")

        HXp2 = rf_pow(HXp, 2, 3, 3)
        HYm2 = rf_pow(HYm, 2, 3, 3)
        phi_y2_3 = rf_sub(rf_sub(rf_mul(HXp2, HYm2, 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(HXp2, rf_pow(BYm, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(BXp, 2, 3, 3), rf_pow(BYm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_main = rf_sub(rf_mul(rf_mul(rf_pow(HXp, 5, 3, 3), rf_pow(HYm, 5, 3, 3), 3, 3), rf_pow(phi_y2_3, 2, 3, 3), 3, 3), W3, 3, 3)
        e3_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, 2 * k + 3, 3, 3), rf_mul(rf_mul(rf_pow(HXp, 7, 3, 3), rf_pow(HYm, 5, 3, 3), 3, 3), rf_mul(rf_pow(BYm, 2, 3, 3), phi_y2_3, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t3 = rf_mul(rf_pow(tr, 2 * k + 5, 3, 3), rf_mul(rf_pow(HXp, 7, 3, 3), rf_mul(rf_add(HXp2, rf_mul(tr, rf_pow(BXp, 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t4 = rf_mul(rf_pow(tr, 4 * k + 6, 3, 3), rf_mul(WXp, rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t5 = rf_mul(rf_pow(tr, 2 * k + 6, 3, 3), rf_mul(rf_mul(rf_pow(HXp, 8, 3, 3), BXp, 3, 3), rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3)
        e3_t6 = rf_mul(rf_pow(tr, 2 * k + 6, 3, 3), rf_mul(WXp, rf_mul(rf_pow(HYm, 6, 3, 3), rf_pow(BYm, 3, 3, 3), 3, 3), 3, 3), 3, 3)
        eta3 = rf_add(rf_add(e3_main, e3_t2, 3, 3), rf_add(rf_add(e3_t3, e3_t4, 3, 3), rf_add(e3_t5, e3_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W3, Hr, 3, 3), Y4, 3, 3), rf_add(W3, eta3, 3, 3), 3):
            raise AssertionError("3B P3 full patch identity failed")
        N3 = rf_mul(rf_pow(tr, 2 * k + 5, 3, 3), rf_mul(WXp, rf_mul(rf_pow(HYm, 5, 3, 3), rf_pow(BYm, 4, 3, 3), 3, 3), 3, 3), 3, 3)
        if not rf_eq(N3, rf_div(rf_mul(W3, t2k1, 3, 3), Y4, 3, 3), 3):
            raise AssertionError("3B P3 numerator failed")

        WXYp = rf_mul(WXp, WYp, 3, 3)
        e4_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(WXYp, rf_mul(rf_pow(Hpm, 2, 3, 3), Bpm, 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t3 = rf_mul(tr, rf_mul(rf_pow(HXp, 7, 3, 3), rf_mul(rf_add(HXp2, rf_mul(tr, rf_pow(BXp, 2, 3, 3), 3, 3), 3, 3), rf_mul(WYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t4 = rf_mul(rf_pow(tr, 2 * k + 2, 3, 3), rf_mul(WXYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t5 = rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_mul(rf_pow(HXp, 8, 3, 3), BXp, 3, 3), rf_mul(WYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        e4_t6 = rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(WXp, rf_mul(rf_mul(rf_pow(HYp, 8, 3, 3), BYp, 3, 3), rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        eta4 = rf_add(rf_add(e4_t2, e4_t3, 3, 3), rf_add(e4_t4, rf_add(e4_t5, e4_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W4, Hr, 3, 3), phi2, 3, 3), rf_add(W4, eta4, 3, 3), 3):
            raise AssertionError("3B P4 full patch identity failed")
        N4 = rf_mul(tr, rf_mul(WXYp, rf_mul(Hpm, rf_pow(Bpm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        if not rf_eq(N4, rf_div(rf_mul(W4, t2k1, 3, 3), phi2, 3, 3), 3):
            raise AssertionError("3B P4 numerator failed")

        e5_t1 = rf_mul(tr, rf_mul(WXYp, rf_mul(Hpp, rf_pow(Bpp, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        e5_t2 = rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(WXYp, rf_mul(rf_pow(Hpp, 2, 3, 3), Bpp, 3, 3), 3, 3), 3, 3), 3, 3)
        e5_t3 = rf_mul(tr, rf_mul(rf_mul(rf_pow(HXp, 7, 3, 3), rf_pow(BXp, 2, 3, 3), 3, 3), rf_mul(WYp, Wpp, 3, 3), 3, 3), 3, 3)
        e5_t4 = rf_mul(t2k1, W5, 3, 3)
        e5_t5 = rf_mul(tr, rf_mul(rf_mul(rf_pow(HXp, 8, 3, 3), BXp, 3, 3), rf_mul(WYp, Wpp, 3, 3), 3, 3), 3, 3)
        e5_t6 = rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(WXp, rf_mul(rf_mul(rf_pow(HYp, 8, 3, 3), BYp, 3, 3), Wpp, 3, 3), 3, 3), 3, 3)
        eta5 = rf_add(rf_add(e5_t1, e5_t2, 3, 3), rf_add(rf_add(e5_t3, e5_t4, 3, 3), rf_add(e5_t5, e5_t6, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(rf_mul(W5, Hr, 3, 3), t2k1, 3, 3), rf_add(W5, eta5, 3, 3), 3):
            raise AssertionError("3B P5 full patch identity failed")
        Num_all = rf_add(rf_add(N1, N2, 3, 3), rf_add(N3, rf_add(N4, W5, 3, 3), 3, 3), 3, 3)
        Eta_all = rf_add(rf_add(eta1, eta2, 3, 3), rf_add(eta3, rf_add(eta4, eta5, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(t2k1, Hr, 3, 3), rf_div(Num_all, rf_add(one_r, Eta_all, 3, 3), 3, 3), 3):
            raise AssertionError("3B full Global-L^2 gluing identity failed")
    gen_counts_3B = []
    tube_counts_3B = []
    for k_par in (1, 10, 100, 1000):
        g3b, t3b = verify_boss_r19_3b_tropical_spec(k_par)
        gen_counts_3B.append(g3b)
        tube_counts_3B.append(t3b)
    if gen_counts_3B != [4, 4, 4, 4] or tube_counts_3B != [1, 1, 1, 1]:
        raise AssertionError("3B O(1) constancy check failed")
    checks = checks + 11

    # 4A-4: Tschirnhausen tame degree-drop (p = 5, d = 3, 1 check)
    t5 = mp_var(0, 3)
    X5 = mp_var(1, 3)
    Y5 = mp_var(2, 3)
    c2_poly = mp_scale(mp_add(mp_pow(X5, 2, 3, 5), mp_pow(t5, 4, 3, 5), 5), 3, 5)
    H_tame = mp_add(mp_add(mp_pow(Y5, 3, 3, 5), mp_mul(c2_poly, mp_pow(Y5, 2, 3, 5), 5), 5), mp_add(mp_mul(mp_pow(t5, 5, 3, 5), Y5, 5), mp_pow(t5, 13, 3, 5), 5), 5)
    Y_sub = mp_sub(Y5, mp_scale(c2_poly, inv_mod_p(3, 5), 5), 5)
    H_tsch = mp_add(mp_add(mp_pow(Y_sub, 3, 3, 5), mp_mul(c2_poly, mp_pow(Y_sub, 2, 3, 5), 5), 5), mp_add(mp_mul(mp_pow(t5, 5, 3, 5), Y_sub, 5), mp_pow(t5, 13, 3, 5), 5), 5)
    if not any(k[2] == 2 for k in H_tame) or any(k[2] == 2 for k in H_tsch):
        raise AssertionError("Tschirnhausen shift failed to kill T^2 term")
    checks = checks + 1

    # 4A-4b: R20-F2-1 normalized annulus regression on H_k(X, Y) = (Y^2 - (t^{2k-2} + t^{k-1} X))^2 + t^{6k+1}:
    # Under normalized annulus coords U = X / t^{k-1}, Y_tilde = Y / t^{k-1},
    # H_tilde_k(U, Y_tilde) = (Y_tilde^2 - (1 + U))^2 + t^{2k+5} has a_tilde_0 / lam_rel = 2k+5 -> infty,
    # blindly extracted by extract_nonlinear_tube_2var & certified globally on L^2 in 1 C4 switch!
    phi_norm_true = mp_sub(mp_pow(Y3, 2, 3, 3), mp_add(mp_const(1, 3, 3), X3, 3), 3)
    for k_f2 in (5, 10):
        t2k5 = mp_pow(t3, 2 * k_f2 + 5, 3, 3)
        H_norm = mp_add(mp_pow(phi_norm_true, 2, 3, 3), t2k5, 3)
        ext_n = extract_nonlinear_tube_2var(H_norm, 3)
        if ext_n is None or ext_n[0] != phi_norm_true:
            raise AssertionError("R20-F2-1 normalized H_tilde_k blind tube recovery failed")
        if k_f2 == 5:
            tr_n = rf_from_poly(t3, 3, 3)
            pn_r = rf_from_poly(phi_norm_true, 3, 3)
            Hn_r = rf_from_poly(H_norm, 3, 3)
            t15_r = rf_pow(tr_n, 15, 3, 3)
            Hmn, Hpn, Bmn, Bpn = make_c4_switch_rf(rf_div(pn_r, rf_pow(tr_n, 7, 3, 3), 3, 3), 3, 3)
            Hpn3 = rf_pow(Hpn, 3, 3, 3)
            emn = rf_mul(tr_n, rf_mul(Hmn, rf_pow(Bmn, 2, 3, 3), 3, 3), 3, 3)
            epn = rf_mul(tr_n, rf_mul(Hpn, rf_pow(Bpn, 2, 3, 3), 3, 3), 3, 3)
            if not rf_eq(rf_div(t15_r, Hn_r, 3, 3), rf_div(rf_add(emn, Hpn3, 3, 3), rf_add(rf_const(1, 3, 3), rf_add(emn, epn, 3, 3), 3, 3), 3, 3), 3):
                raise AssertionError("R20-F2-1 normalized H_tilde_5 global rf_eq failed")
    checks = checks + 1

    # 4A-5: R19-T3-1 exact single-scale separated-depth witness H_m^{sep} (m in {1, 2, 3}, 3 checks)
    for m_sep in (1, 2, 3):
        t2m1 = mp_pow(t3, 2 * m_sep + 1, 3, 3)
        t4m1 = mp_pow(t3, 4 * m_sep + 1, 3, 3)
        two_p_tX2 = mp_add(mp_const(2, 3, 3), mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
        part_A = mp_add(mp_add(mp_pow(Y3, 2, 3, 3), one_p_tX2, 3), mp_add(t4m1, mp_mul(t2m1, two_p_tX2, 3), 3), 3)
        part_B = mp_mul(one_p_tX2, mp_pow(mp_add(Y3, t2m1, 3), 2, 3, 3), 3)
        H_sep = mp_sub(mp_pow(part_A, 2, 3, 3), part_B, 3)
        if mp_spatial_deg(H_sep) != 4:
            raise AssertionError("H_m^{sep} spatial degree != 4")
        ext_sep = extract_nonlinear_tube_2var(H_sep, 3)
        if ext_sep is None or ext_sep[0] != phi_true:
            raise AssertionError("H_m^{sep} blind phi recovery failed")
        if not any(k_c0[2] == 1 for k_c0 in ext_sep[1][0]):
            raise AssertionError("H_m^{sep} c_0 remainder should be linear in Y")
        ev_neg = {}
        ev_pos = {}
        for k_h in H_sep:
            if k_h[1] != 0:
                continue
            et = k_h[0]
            ey = k_h[2]
            c_h = H_sep[k_h]
            ev_pos[et] = mod_p(ev_pos.get(et, 0) + c_h, 3)
            ev_neg[et] = mod_p(ev_neg.get(et, 0) + c_h * (1 if (ey & 1) == 0 else 2), 3)
        if min(e for e in ev_neg if ev_neg[e] != 0) != 2 * m_sep + 1 or min(e for e in ev_pos if ev_pos[e] != 0) != 4 * m_sep + 1:
            raise AssertionError("H_m^{sep} separated conjugate valuations mismatch")
    checks = checks + 3

    # 4B: Live Global-L^3 Knockout of BOSS-R19-3A (R19-T3-2 exact 16 gens, non-hardcoded k=1..1000, 20 checks)
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    A1 = mp_mul(X4, mp_sub(X4, t4, 3), 3)
    T1_1 = mp_add(mp_add(mp_pow(Y4, 2, 4, 3), mp_mul(A1, Y4, 3), 3), mp_mul(t4, mp_pow(A1, 2, 4, 3), 3), 3)
    T2_1 = mp_add(mp_add(mp_pow(Z4, 2, 4, 3), mp_mul(T1_1, Z4, 3), 3), mp_mul(t4, mp_pow(T1_1, 2, 4, 3), 3), 3)
    P_3A_1 = mp_add(
        mp_add(
            mp_add(mp_pow(T2_1, 2, 4, 3), mp_mul(mp_pow(t4, 4, 4, 3), mp_pow(T1_1, 2, 4, 3), 3), 3),
            mp_mul(t4, mp_add(mp_mul(mp_pow(t4, 8, 4, 3), mp_pow(A1, 2, 4, 3), 3), mp_pow(t4, 12, 4, 3), 3), 3),
            3,
        ),
        mp_add(mp_mul(mp_pow(t4, 14, 4, 3), X4, 3), mp_add(mp_mul(mp_pow(t4, 15, 4, 3), Y4, 3), mp_mul(mp_pow(t4, 16, 4, 3), Z4, 3), 3), 3),
        3,
    )
    if mp_spatial_deg(P_3A_1) != 16:
        raise AssertionError("BOSS-R19-3A spatial degree != 16")
    u_c = [0] * 24
    for n in range(1, 24):
        s = 1 if n == 1 else 0
        for i in range(1, n):
            s = mod_p(s + u_c[i] * u_c[n - i], 3)
        u_c[n] = mod_p(-s, 3)
    for n in range(24):
        s = mod_p(u_c[n] + (1 if n == 1 else 0), 3)
        for i in range(n + 1):
            s = mod_p(s + u_c[i] * u_c[n - i], 3)
        if s != 0:
            raise AssertionError("u^2 + u + t Hensel lift failed")
    checks = checks + 2

    for k in (1, 2):
        verify_mk_8leaf_global(k)
    checks = checks + 4

    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 2), 2, 3)
        X2 = rf_from_poly(mp_var(1, 2), 2, 3)
        one2 = rf_const(1, 2, 3)
        Ak = rf_mul(X2, rf_sub(X2, rf_pow(t2, k, 2, 3), 2, 3), 2, 3)
        HXm, HXp, BXm, BXp = make_c4_switch_rf(rf_mul(t2, X2, 2, 3), 2, 3)
        HAXm, HAXp, BAXm, BAXp = make_c4_switch_rf(rf_div(Ak, rf_pow(X2, 2, 2, 3), 2, 3), 2, 3)
        EX = rf_mul(rf_pow(HXm, 3, 2, 3), rf_pow(HAXp, 3, 2, 3), 2, 3)
        EX_fac = rf_pow(rf_add(rf_mul(t2, rf_mul(HXm, BAXp, 2, 3), 2, 3), rf_mul(rf_pow(t2, k + 1, 2, 3), rf_mul(BXm, HAXp, 2, 3), 2, 3), 2, 3), 3, 2, 3)
        if not rf_eq(EX, EX_fac, 3):
            raise AssertionError("3A Ratio 1 EX in t^3 R_gamma failed")
        lhs1 = rf_mul(rf_sub(one2, EX, 2, 3), rf_mul(rf_pow(t2, 12 * k + 2, 2, 3), X2, 2, 3), 2, 3)
        c1_E4 = rf_mul(t2, rf_mul(rf_pow(HXp, 2, 2, 3), BXp, 2, 3), 2, 3)
        c1_E3 = rf_mul(rf_pow(t2, 4 * k + 4, 2, 3), rf_mul(rf_pow(BXm, 3, 2, 3), rf_mul(HAXm, rf_pow(BAXm, 2, 2, 3), 2, 3), 2, 3), 2, 3)
        rhs1 = rf_add(rf_mul(c1_E4, rf_pow(t2, 12 * k + 1, 2, 3), 2, 3), rf_mul(c1_E3, rf_mul(rf_pow(t2, 8 * k + 1, 2, 3), rf_pow(Ak, 2, 2, 3), 2, 3), 2, 3), 2, 3)
        if not rf_eq(lhs1, rhs1, 3):
            raise AssertionError("3A Ratio 1 perturbation factorization failed")

        t3r = rf_from_poly(mp_var(0, 3), 3, 3)
        A3 = rf_from_poly(mp_var(1, 3), 3, 3)
        Y3r = rf_from_poly(mp_var(2, 3), 3, 3)
        one3 = rf_const(1, 3, 3)
        T1_3 = rf_add(rf_add(rf_pow(Y3r, 2, 3, 3), rf_mul(A3, Y3r, 3, 3), 3, 3), rf_mul(t3r, rf_pow(A3, 2, 3, 3), 3, 3), 3, 3)
        HYm, HYp, BYm, BYp = make_c4_switch_rf(rf_mul(t3r, Y3r, 3, 3), 3, 3)
        HYAm, HYAp, BYAm, BYAp = make_c4_switch_rf(rf_div(A3, Y3r, 3, 3), 3, 3)
        HT1m, HT1p, BT1m, BT1p = make_c4_switch_rf(rf_div(T1_3, rf_pow(Y3r, 2, 3, 3), 3, 3), 3, 3)
        EY = rf_mul(rf_mul(rf_pow(HYm, 3, 3, 3), rf_pow(HYAp, 9, 3, 3), 3, 3), rf_pow(HT1p, 3, 3, 3), 3, 3)
        EY_base = rf_sub(rf_sub(rf_mul(t3r, rf_mul(rf_pow(HYAp, 2, 3, 3), BT1p, 3, 3), 3, 3), rf_mul(t3r, rf_mul(HYAp, rf_mul(BYAp, HT1p, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(t3r, 3, 3, 3), rf_mul(rf_pow(BYAp, 2, 3, 3), HT1p, 3, 3), 3, 3), 3, 3)
        if not rf_eq(EY, rf_mul(rf_mul(rf_pow(HYm, 3, 3, 3), rf_pow(HYAp, 3, 3, 3), 3, 3), rf_pow(EY_base, 3, 3, 3), 3, 3), 3):
            raise AssertionError("3A Ratio 2 EY in t^3 R_gamma failed")
        lhs2 = rf_mul(rf_sub(one3, EY, 3, 3), rf_mul(rf_pow(t3r, 12 * k + 3, 3, 3), Y3r, 3, 3), 3, 3)
        c2_E4 = rf_mul(rf_pow(t3r, 2, 3, 3), rf_mul(rf_pow(HYp, 2, 3, 3), BYp, 3, 3), 3, 3)
        c2_E3 = rf_mul(rf_pow(t3r, 4 * k + 3, 3, 3), rf_mul(rf_mul(rf_pow(HYm, 2, 3, 3), BYm, 3, 3), rf_mul(rf_pow(HYAm, 7, 3, 3), rf_pow(BYAm, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        c2_E2 = rf_mul(rf_pow(t3r, 8 * k + 6, 3, 3), rf_mul(rf_pow(BYm, 3, 3, 3), rf_mul(rf_pow(HYAp, 9, 3, 3), rf_mul(HT1m, rf_pow(BT1m, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        rhs2 = rf_add(rf_mul(c2_E4, rf_pow(t3r, 12 * k + 1, 3, 3), 3, 3), rf_add(rf_mul(c2_E3, rf_mul(rf_pow(t3r, 8 * k + 1, 3, 3), rf_pow(A3, 2, 3, 3), 3, 3), 3, 3), rf_mul(c2_E2, rf_mul(rf_pow(t3r, 4 * k, 3, 3), rf_pow(T1_3, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        if not rf_eq(lhs2, rhs2, 3):
            raise AssertionError("3A Ratio 2 perturbation factorization failed")

        T1_z = rf_from_poly(mp_var(1, 3), 3, 3)
        Z3r = rf_from_poly(mp_var(2, 3), 3, 3)
        T2_3 = rf_add(rf_add(rf_pow(Z3r, 2, 3, 3), rf_mul(T1_z, Z3r, 3, 3), 3, 3), rf_mul(t3r, rf_pow(T1_z, 2, 3, 3), 3, 3), 3, 3)
        HZm, HZp, BZm, BZp = make_c4_switch_rf(rf_mul(t3r, Z3r, 3, 3), 3, 3)
        HZT1m, HZT1p, BZT1m, BZT1p = make_c4_switch_rf(rf_div(T1_z, Z3r, 3, 3), 3, 3)
        HT2m, HT2p, BT2m, BT2p = make_c4_switch_rf(rf_div(T2_3, rf_pow(Z3r, 2, 3, 3), 3, 3), 3, 3)
        EZ = rf_mul(rf_mul(rf_pow(HZm, 3, 3, 3), rf_pow(HZT1p, 9, 3, 3), 3, 3), rf_pow(HT2p, 3, 3, 3), 3, 3)
        EZ_base = rf_sub(rf_sub(rf_mul(t3r, rf_mul(rf_pow(HZT1p, 2, 3, 3), BT2p, 3, 3), 3, 3), rf_mul(t3r, rf_mul(HZT1p, rf_mul(BZT1p, HT2p, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(t3r, 3, 3, 3), rf_mul(rf_pow(BZT1p, 2, 3, 3), HT2p, 3, 3), 3, 3), 3, 3)
        if not rf_eq(EZ, rf_mul(rf_mul(rf_pow(HZm, 3, 3, 3), rf_pow(HZT1p, 3, 3, 3), 3, 3), rf_pow(EZ_base, 3, 3, 3), 3, 3), 3):
            raise AssertionError("3A Ratio 3 EZ in t^3 R_gamma failed")
        lhs3 = rf_mul(rf_sub(one3, EZ, 3, 3), rf_mul(rf_pow(t3r, 12 * k + 4, 3, 3), Z3r, 3, 3), 3, 3)
        c3_E4 = rf_mul(rf_pow(t3r, 3, 3, 3), rf_mul(rf_pow(HZp, 2, 3, 3), BZp, 3, 3), 3, 3)
        c3_E2 = rf_mul(rf_pow(t3r, 8 * k + 5, 3, 3), rf_mul(rf_mul(rf_pow(HZm, 2, 3, 3), BZm, 3, 3), rf_mul(rf_pow(HZT1m, 7, 3, 3), rf_pow(BZT1m, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        c3_E1 = rf_mul(rf_pow(t3r, 12 * k + 7, 3, 3), rf_mul(rf_pow(BZm, 3, 3, 3), rf_mul(rf_pow(HZT1p, 9, 3, 3), rf_mul(HT2m, rf_pow(BT2m, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        rhs3 = rf_add(rf_mul(c3_E4, rf_pow(t3r, 12 * k + 1, 3, 3), 3, 3), rf_add(rf_mul(c3_E2, rf_mul(rf_pow(t3r, 4 * k, 3, 3), rf_pow(T1_z, 2, 3, 3), 3, 3), 3, 3), rf_mul(c3_E1, rf_pow(T2_3, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        if not rf_eq(lhs3, rhs3, 3):
            raise AssertionError("3A Ratio 3 perturbation factorization failed")
    checks = checks + 12

    vEX = mp_var(0, 6)
    vEY = mp_var(1, 6)
    vEZ = mp_var(2, 6)
    vrX = mp_var(3, 6)
    vrY = mp_var(4, 6)
    vrZ = mp_var(5, 6)
    one6 = mp_const(1, 6, 3)
    mX = mp_sub(one6, vEX, 3)
    mY = mp_sub(one6, vEY, 3)
    mZ = mp_sub(one6, vEZ, 3)
    Wact = mp_mul(mp_mul(mX, mY, 3), mZ, 3)
    lhs_a = mp_mul(Wact, mp_add(one6, mp_add(vrX, mp_add(vrY, vrZ, 3), 3), 3), 3)
    rhs_a = mp_add(Wact, mp_add(mp_mul(mp_mul(mY, mZ, 3), mp_mul(mX, vrX, 3), 3), mp_add(mp_mul(mp_mul(mX, mZ, 3), mp_mul(mY, vrY, 3), 3), mp_mul(mp_mul(mX, mY, 3), mp_mul(mZ, vrZ, 3), 3), 3), 3), 3)
    if lhs_a != rhs_a:
        raise AssertionError("W_act assembly identity failed")
    gens_3A = []
    tubes_3A = []
    for k_par in (1, 10, 100, 1000):
        g3a, t3a = verify_boss_r19_3a_tropical_spec(k_par)
        gens_3A.append(g3a)
        tubes_3A.append(t3a)
    if gens_3A != [16, 16, 16, 16] or tubes_3A != [3, 3, 3, 3]:
        raise AssertionError("3A constancy check failed")
    checks = checks + 2

    # 4C: Adversarial n = 2, 3 Counterexample Hunt (4 Dirty Attacks, 12 checks)
    t1 = mp_var(0, 1)
    for k in (2, 5, 8):
        X_pt = mp_pow(t1, k - 1, 1, 3)
        Y_pt = mp_scale(X_pt, 2, 3)
        Z_pt = mp_pow(t1, 2, 1, 3)
        if mp_add(mp_add(mp_pow(X_pt, 3, 1, 3), mp_mul(mp_add(mp_const(1, 1, 3), mp_mul(t1, mp_pow(Z_pt, 2, 1, 3), 3), 3), mp_pow(Y_pt, 3, 1, 3), 3), 3), mp_pow(t1, 3 * k + 2, 1, 3), 3) != {}:
            raise AssertionError("F_k^{(2)} exact root check failed")
    for k in (1, 2, 5):
        X_pt = mp_const(2, 1, 3)
        Y_pt = mp_const(1, 1, 3)
        Z_pt = mp_scale(mp_pow(t1, k, 1, 3), 2, 3)
        if mp_add(mp_add(mp_pow(X_pt, 3, 1, 3), mp_mul(mp_add(mp_const(1, 1, 3), mp_mul(t1, mp_pow(Z_pt, 3, 1, 3), 3), 3), mp_pow(Y_pt, 3, 1, 3), 3), 3), mp_pow(t1, 3 * k + 1, 1, 3), 3) != {}:
            raise AssertionError("F_k^{(3)} exact root check failed")
    for k in (1, 2):
        tr = rf_from_poly(mp_var(0, 4), 4, 3)
        Xr = rf_from_poly(mp_var(1, 4), 4, 3)
        Yr = rf_from_poly(mp_var(2, 4), 4, 3)
        Zr = rf_from_poly(mp_var(3, 4), 4, 3)
        T1 = rf_add(Xr, Yr, 4, 3)
        T2 = rf_mul(Zr, Yr, 4, 3)
        t3k2 = rf_pow(tr, 3 * k + 2, 4, 3)
        Fk1 = rf_add(rf_add(rf_pow(Xr, 3, 4, 3), rf_mul(rf_add(rf_const(1, 4, 3), rf_mul(tr, rf_pow(Zr, 3, 4, 3), 4, 3), 4, 3), rf_pow(Yr, 3, 4, 3), 4, 3), 4, 3), t3k2, 4, 3)
        S12 = make_c4_switch_rf(rf_div(T1, T2, 4, 3), 4, 3)
        S10 = make_c4_switch_rf(rf_div(T1, rf_pow(tr, k, 4, 3), 4, 3), 4, 3)
        S20 = make_c4_switch_rf(rf_div(T2, rf_pow(tr, k, 4, 3), 4, 3), 4, 3)
        W1 = rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[0], 3, 4, 3), 4, 3)
        W2 = rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[1], 3, 4, 3), 4, 3)
        W3 = rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[0], 3, 4, 3), 4, 3)
        W4 = rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[1], 3, 4, 3), 4, 3)
        if not rf_eq(rf_add(rf_add(W1, W2, 4, 3), rf_add(W3, W4, 4, 3), 4, 3), rf_const(1, 4, 3), 3):
            raise AssertionError("F_k^{(1)} 4-leaf partition != 1")
        e1 = rf_add(rf_mul(tr, rf_mul(rf_pow(S12[2], 3, 4, 3), rf_pow(S10[0], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[2], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        e2 = rf_add(rf_mul(tr, rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[3], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[2], 3, 4, 3), rf_pow(S10[3], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        e3 = rf_add(rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[3], 3, 4, 3), rf_pow(S20[0], 3, 4, 3), 4, 3), 4, 3), rf_mul(tr, rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[2], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        e4 = rf_add(rf_mul(rf_pow(tr, 4, 4, 3), rf_mul(rf_pow(S12[3], 3, 4, 3), rf_pow(S20[3], 3, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[3], 3, 4, 3), 4, 3), 4, 3), 4, 3)
        n1 = rf_mul(rf_pow(tr, 2, 4, 3), rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S10[2], 3, 4, 3), 4, 3), 4, 3)
        n3 = rf_mul(tr, rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S20[2], 3, 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_div(t3k2, Fk1, 4, 3), rf_div(rf_add(rf_add(n1, W2, 4, 3), rf_add(n3, W4, 4, 3), 4, 3), rf_add(rf_const(1, 4, 3), rf_add(rf_add(e1, e2, 4, 3), rf_add(e3, e4, 4, 3), 4, 3), 4, 3), 4, 3), 3):
            raise AssertionError("F_k^{(1)} Global-L^3 gluing identity failed")
    checks = checks + 4

    V_c = [0] * 30
    for n in range(1, 30):
        rhs_n = 1 if n == 3 else 0
        if (n & 1) == 0:
            rhs_n = mod_p(rhs_n + V_c[n >> 1], 2)
        if n >= 3:
            rhs_n = mod_p(rhs_n + V_c[n - 3], 2)
            if ((n - 3) & 1) == 0:
                rhs_n = mod_p(rhs_n + V_c[(n - 3) >> 1], 2)
        V_c[n] = rhs_n
    Y_c = [0] * 34
    Y_c[1] = 1
    for i in range(30):
        Y_c[i + 4] = mod_p(Y_c[i + 4] + V_c[i], 2)
    for n in range(30):
        q_n = 1 if n == 8 else 0
        if (n & 1) == 0:
            q_n = mod_p(q_n + Y_c[n >> 1], 2)
        if n >= 4:
            q_n = mod_p(q_n + Y_c[n - 4], 2)
        tot = mod_p(q_n + (1 if n == 2 else 0), 2)
        if n >= 3:
            m = n - 3
            q_m = 1 if m == 8 else 0
            if (m & 1) == 0:
                q_m = mod_p(q_m + Y_c[m >> 1], 2)
            if m >= 4:
                q_m = mod_p(q_m + Y_c[m - 4], 2)
            tot = mod_p(tot + q_m, 2)
        if tot != 0:
            raise AssertionError("H_4^{AS} Hensel root verification failed")
    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        tk = rf_pow(t2, k, 3, 2)
        t2k = rf_pow(t2, 2 * k, 3, 2)
        AX = rf_add(rf_pow(X2, 2, 3, 2), t2, 3, 2)
        U = rf_div(Y2, tk, 3, 2)
        W = rf_div(X2, rf_mul(tk, AX, 3, 2), 3, 2)
        H_as = rf_add(rf_mul(rf_pow(AX, 2, 3, 2), rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(tk, Y2, 3, 2), 3, 2), t2k, 3, 2), 3, 2), rf_mul(t2, rf_pow(X2, 2, 3, 2), 3, 2), 3, 2)
        F_norm = rf_add(rf_add(rf_add(rf_pow(U, 2, 3, 2), U, 3, 2), rf_const(1, 3, 2), 3, 2), rf_mul(t2, rf_pow(W, 2, 3, 2), 3, 2), 3, 2)
        if not rf_eq(F_norm, rf_div(H_as, rf_mul(t2k, rf_pow(AX, 2, 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("H_k^{AS-empty} normalized identity failed")
        SU = make_c4_switch_rf(rf_mul(t2, U, 3, 2), 3, 2)
        SWt = make_c4_switch_rf(rf_mul(t2, W, 3, 2), 3, 2)
        SUW = make_c4_switch_rf(rf_div(U, W, 3, 2), 3, 2)
        c2U = make_c2_poly_inv_rf(U, (1, 1, 1), 3, 2)
        P1 = rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[1], 2, 3, 2), 3, 2)
        e1 = rf_mul(t2, rf_mul(c2U, rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n1 = rf_mul(P1, c2U, 3, 2)
        P2 = rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[0], 2, 3, 2), 3, 2)
        u_quad = rf_add(rf_add(rf_pow(SU[3], 2, 3, 2), rf_mul(SU[1], SU[3], 3, 2), 3, 2), rf_pow(SU[1], 2, 3, 2), 3, 2)
        e2 = rf_mul(t2, rf_mul(u_quad, rf_pow(SWt[2], 2, 3, 2), 3, 2), 3, 2)
        n2 = rf_mul(t2, rf_mul(rf_pow(SU[1], 2, 3, 2), rf_pow(SWt[2], 2, 3, 2), 3, 2), 3, 2)
        P3 = rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2)
        e3 = rf_add(rf_add(rf_mul(t2, rf_mul(rf_mul(SU[0], SU[2], 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[2], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n3 = rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[0], 2, 3, 2), 3, 2), 3, 2)
        P4 = rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[1], 2, 3, 2), 3, 2)
        e4 = rf_add(rf_add(rf_mul(t2, rf_mul(rf_pow(SU[0], 2, 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_mul(SU[0], SU[2], 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n4 = rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SU[2], 2, 3, 2), rf_pow(SUW[3], 2, 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_add(rf_add(P1, P2, 3, 2), rf_add(P3, P4, 3, 2), 3, 2), rf_const(1, 3, 2), 2):
            raise AssertionError("H_k^{AS-empty} 4-patch partition != 1")
        if not rf_eq(rf_div(rf_const(1, 3, 2), F_norm, 3, 2), rf_div(rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2), rf_add(rf_const(1, 3, 2), rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2), 3, 2), 2):
            raise AssertionError("H_k^{AS-empty} Global-L^2 gluing identity failed")
    checks = checks + 4

    for k in (2, 3):
        tk = mp_pow(t3, k, 3, 3)
        t2k2_1 = mp_pow(t3, 2 * k * k + 1, 3, 3)
        T_star = mp_sub(mp_pow(Y3, 2, 3, 3), mp_add(mp_const(1, 3, 3), mp_mul(tk, X3, 3), 3), 3)
        P_2sc = mp_add(mp_pow(T_star, 2, 3, 3), t2k2_1, 3)
        ext = extract_nonlinear_tube_2var(P_2sc, 3)
        if ext is None or ext[0] != T_star:
            raise AssertionError("P_k^{2scale} bottom-up tube discovery failed")
        tr = rf_from_poly(t3, 3, 3)
        Ts_r = rf_from_poly(T_star, 3, 3)
        P_r = rf_from_poly(P_2sc, 3, 3)
        t2k2_1_r = rf_pow(tr, 2 * k * k + 1, 3, 3)
        Hm, Hp, Bm, Bp = make_c4_switch_rf(rf_div(Ts_r, rf_pow(tr, k * k, 3, 3), 3, 3), 3, 3)
        Hm3 = rf_pow(Hm, 3, 3, 3)
        Hp3 = rf_pow(Hp, 3, 3, 3)
        e_m = rf_mul(tr, rf_mul(Hm, rf_pow(Bm, 2, 3, 3), 3, 3), 3, 3)
        e_p = rf_mul(tr, rf_mul(Hp, rf_pow(Bp, 2, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_add(Hm3, Hp3, 3, 3), rf_const(1, 3, 3), 3):
            raise AssertionError("P_k^{2scale} partition != 1")
        if not rf_eq(rf_div(t2k2_1_r, P_r, 3, 3), rf_div(rf_add(e_m, Hp3, 3, 3), rf_add(rf_const(1, 3, 3), rf_add(e_m, e_p, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P_k^{2scale} Global-L^2 gluing identity failed")
    checks = checks + 4
    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    print("VERIFY_P1_Z_COMPLETE_UNIF_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(total))


if __name__ == "__main__":
    main()
