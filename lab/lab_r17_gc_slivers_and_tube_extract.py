# Round 17 Strategic Hybrid Track Y2 Verification Harness
# File: lab/lab_r17_gc_slivers_and_tube_extract.py
# Worker: p1-degp2-closure (Pillar 1 Track Y2 - GC Slivers & Coupled-Norm Tube Extraction)
#
# Strict Gate:
#   - Standalone, ZERO imports, ZERO floats, ZERO /, //, %, **, ZERO bad aug-assigns
#   - STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED_DEFS = [], DEAD_LOCALS = {}
#   - /opt/homebrew/bin/python3 -u -W error lab/lab_r17_gc_slivers_and_tube_extract.py -> EXIT=0
#
# Suites:
#   Exp 1: Lemma GC-CUT-ZERO-KRULL, Theorem Z-COMPLETE-TROPICAL-CELL-KOCH, & Automated
#          Exact Zero-Float Gomory-Chvatal Cutting-Plane Engine (solve_gc_zero_krull):
#            - RADICAL-ZERO-KRULL Part 2 verified for p in {2,3,5}, q in {2,3,4,6}
#            - Live Knockout of ALL 3 slivers of #267 BOSS-R17-2A (2D mod-2 parity,
#              3D mod-3 cyclic, 2D area-2/9 diamond D_2D) + optimal q=6,r=5 proof!
#            - Bonus Strict Chvatal-Rank-2 Diamond D_CR2 (area 1/2, P^(1)={(1/2,1/2)},
#              P^(2)=empty) + exact closed-form Rank-2 Phi_sigma^2 = t B_{R2,+} B_{R2,-}!
#            - Nonempty Real-Negative(-1)/Integer-Positive(+1) Triangle P_realneg!
#            - Exhaustive symbolic rf_eq verification of every GC cut & final annihilator!
#   Exp 2: Blind Coupled-Norm Hidden-Tube Discovery Engine (FIB-PBASIS-WALL-v4 over F_{p^2}):
#            - Verbatim #267 BOSS-R17-2B (U1^4 + U2^4 + t^3 U1^2 + t^5 U2^2 + t^14, p=3)
#            - Pure sum-of-squares companion U1^2 + U2^2 + t^7 (p=3)
#            - Char-2 anisotropic norm U1^2 + U1 U2 + U2^2 + t^5 over F_4 (p=2)
#            - Char-5 anisotropic norm U1^2 - 2 U2^2 + t^5 over F_25 (p=5)
#            - Honest negative boundary test on irreducible ternary norm U1^2 + U2^2 + U3^2!
#   Exp 3: Live Total Global-L^3 Knockout of #267 BOSS-R17-2B (S^{AnisoQuad}) & S^{PureSOS}:
#            - Dominant even-wall (v1=v2) & odd-wall (v1+k1=v2+k2) ties + global emptiness
#            - Automated 16-leaf binary tournament (10 switches, depth 4, incl. 2:1 diagonal
#              walls) holding strictly O(1) across 4 regimes up to m=300!
#            - Exhaustive symbolic rf_eq of all 10 switches + all empty & active leaves!
#            - Complete end-to-end Frobenius-glued Global-L^3 rf_eq of t^{2m+1}/(U1^2+U2^2+t^{2m+1})!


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

def mp_zero():
    return {}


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
# SECTION 2: EXACT ZERO-FLOAT RATIONAL FARKAS SIMPLEX & GOMORY-CHVATAL ENGINE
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
        if col < len(c_vec):
            val = c_vec[col]
        else:
            val = (0, 1)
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
# SECTION 3: EXACT F_{p^2} ARITHMETIC & BLIND COUPLED-NORM TUBE DISCOVERY (v4)
# ==============================================================================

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
    out = []
    for i in range(n):
        va = A[i] if i < len(A) else (0, 0)
        vb = B[i] if i < len(B) else (0, 0)
        out.append(fp2_add(va, vb, p))
    return u2_trim(out)


def u2_sub(A, B, p):
    n = len(A) if len(A) >= len(B) else len(B)
    out = []
    for i in range(n):
        va = A[i] if i < len(A) else (0, 0)
        vb = B[i] if i < len(B) else (0, 0)
        out.append(fp2_sub(va, vb, p))
    return u2_trim(out)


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
    out = {}
    for k in A:
        out[k] = fp2_conj(A[k], p, c1)
    return out


def shift_poly_fp2(P, main_idx, shifts, p, c1, c0):
    n = len(next(iter(P)))
    res = {}
    for k in P:
        v = P[k]
        cur = {tuple(k[main_idx] if j == main_idx else 0 for j in range(n)): v}
        for i in range(n):
            if i == main_idx or k[i] == 0:
                continue
            if shifts[i] == 0:
                fac = {tuple(k[i] if j == i else 0 for j in range(n)): (1, 0)}
                cur = mp2_mul(cur, fac, p, c1, c0, -1, main_idx)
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


def poly_t_layers(poly):
    layers = {}
    for k in poly:
        et = k[0]
        rest = k[1:]
        if et not in layers:
            layers[et] = {}
        layers[et][rest] = poly[k]
    return layers


def extract_coupled_norm_tubes_v4(S_full, e0, p, c1, c0, max_t_lift):
    nfull = len(next(iter(S_full)))
    nsp = nfull - 1
    layers = poly_t_layers(S_full)
    S0 = layers[e0]
    main_idx = -1
    deg2D = -1
    lc = 1
    for v_idx in range(nsp):
        d = max(k[v_idx] for k in S0)
        if d < 2:
            continue
        if divmod_nonneg(d, 2)[1] != 0:
            continue
        lc_t = {}
        for k in S0:
            if k[v_idx] == d:
                lc_t[k] = S0[k]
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
    total_pts = pow_int(p, len(other_vars))
    for idx in range(total_pts):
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
        F_cur = {}
        for e_x in range(len(f0)):
            if f0[e_x] != (0, 0):
                F_cur[tuple(e_x if i == main_idx else 0 for i in range(nsp))] = f0[e_x]
        for deg in range(1, max_od + 1):
            prod_cur = mp2_mul(F_cur, mp2_conj(F_cur, p, c1), p, c1, c0, deg, main_idx)
            err = mp2_sub(S0_sh, prod_cur, p)
            buckets = {}
            for k in err:
                if sum(k[i] for i in range(nsp) if i != main_idx) == deg:
                    okey = tuple(0 if i == main_idx else k[i] for i in range(nsp))
                    if okey not in buckets:
                        buckets[okey] = [(0, 0)] * (deg2D + 1)
                    buckets[okey][k[main_idx]] = fp2_add(buckets[okey][k[main_idx]], err[k], p)
            for okey in buckets:
                e_poly = u2_trim(buckets[okey])
                if not e_poly:
                    continue
                dF = u2_divmod(u2_mul(v_bz, e_poly, p, c1, c0), f0, p, c1, c0)[1]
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
            score = 2 if (sqA is not None and sqB is not None) else 1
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
                e_poly = u2_trim(buckets[okey])
                if not e_poly:
                    continue
                dF = u2_divmod(u2_mul(v_bz_win, e_poly, p, c1, c0), f0_win, p, c1, c0)[1]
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
        if Sj_fp:
            Ej = shift_poly_fp2({k: (mod_p(Sj_fp[k] * inv_lc, p), 0) for k in Sj_fp}, main_idx, pt_found, p, c1, c0)
        else:
            Ej = {}
        for a in range(1, j):
            if a in F_layers_sh and (j - a) in F_layers_sh:
                Ej = mp2_sub(Ej, mp2_mul(F_layers_sh[a], mp2_conj(F_layers_sh[j - a], p, c1), p, c1, c0, -1, main_idx), p)
        if not Ej:
            continue
        Fj = lift_one_layer(Ej)
        if Fj is None:
            break
        F_layers_sh[j] = Fj
    U1_full = {}
    U2_full = {}
    for j in F_layers_sh:
        Fl_orig = shift_poly_fp2(F_layers_sh[j], main_idx, neg_pt, p, c1, c0)
        for k in Fl_orig:
            v = Fl_orig[k]
            if v[0] != 0:
                U1_full[(j,) + k] = v[0]
            if v[1] != 0:
                U2_full[(j,) + k] = v[1]
    return (lc, 2, U1_full, U2_full)


def norm_poly_fp(U1, U2, nfull, p, c1, c0):
    t1 = mp_pow(U1, 2, nfull, p)
    t2 = mp_scale(mp_mul(U1, U2, p), c1, p)
    t3 = mp_scale(mp_pow(U2, 2, nfull, p), c0, p)
    return mp_add(mp_add(t1, t2, p), t3, p)


# ==============================================================================
# SECTION 4: EXP 1 - ZERO-KRULL GOMORY-CHVATAL ENGINE & LIVE KNOCKOUT OF BOSS-R17-2A
# ==============================================================================

def verify_gc_chain_rf(a_orig, c_orig, b_target, d_target, gc_out, p):
    m = len(b_target)
    nvars = m + 1
    one_rf = rf_from_poly(mp_const(1, nvars, p), nvars, p)
    utilde_all = [monomial_rf_from_exp(c_orig[l], [-x for x in a_orig[l]], nvars, p) for l in range(len(a_orig))]
    cuts = gc_out[1]
    for ct in cuts:
        g_vec = ct[0]
        c_gc = ct[1]
        q_c = ct[2]
        mu_c = ct[3]
        r_rem = ct[4]
        u_new = monomial_rf_from_exp(c_gc, [-x for x in g_vec], nvars, p)
        lhs = rf_mul(monomial_rf_from_exp(r_rem, [0] * m, nvars, p), rf_pow(u_new, q_c, nvars, p), nvars, p)
        rhs = one_rf
        for l in range(len(mu_c)):
            if mu_c[l] > 0:
                rhs = rf_mul(rhs, rf_pow(utilde_all[l], mu_c[l], nvars, p), nvars, p)
        if not rf_eq(lhs, rhs, p):
            raise AssertionError("GC cut rf_eq mismatch")
        utilde_all.append(u_new)
    if gc_out[0] == "EMPTY":
        mu_f = gc_out[2]
        S_e = gc_out[3]
        prod = monomial_rf_from_exp(S_e, [0] * m, nvars, p)
        for l in range(len(mu_f)):
            if mu_f[l] > 0:
                prod = rf_mul(prod, rf_pow(utilde_all[l], mu_f[l], nvars, p), nvars, p)
        if not rf_eq(prod, one_rf, p):
            raise AssertionError("GC final EMPTY annihilation rf_eq mismatch")
    else:
        q_f = gc_out[2]
        mu_f = gc_out[3]
        S_f = gc_out[4]
        prod = monomial_rf_from_exp(S_f, [0] * m, nvars, p)
        for l in range(len(mu_f)):
            if mu_f[l] > 0:
                prod = rf_mul(prod, rf_pow(utilde_all[l], mu_f[l], nvars, p), nvars, p)
        target_q = rf_pow(monomial_rf_from_exp(d_target, b_target, nvars, p), q_f, nvars, p)
        if not rf_eq(prod, target_q, p):
            raise AssertionError("GC final CERT rf_eq mismatch")


def run_exp1():
    checks = 0
    # 1A: Lemma RADICAL-ZERO-KRULL Part 2 (z^q = t^{-r} Theta => z in R_gamma) across p in {2,3,5}, q in {2,3,4,6}!
    for p in (2, 3, 5):
        t_rf = rf_from_poly(mp_var(0, 2), 2, p)
        z_rf = rf_from_poly(mp_var(1, 2), 2, p)
        sw_tz = make_c4_switch_rf(rf_mul(t_rf, z_rf, 2, p), 2, p)
        Hm_tz = sw_tz[0]
        Bm_tz = sw_tz[2]
        Bp_tz = sw_tz[3]
        for q in (2, 3, 4, 6):
            geom = rf_from_poly(mp_zero(), 2, p)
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

    # 1B: Automated Gomory-Chvatal Zero-Krull Solver + Symbolic rf_eq across ALL p in {2,3,5} on:
    #       (1) BOSS-R17-2A(i):   2D mod-2 parity sliver
    #       (2) BOSS-R17-2A(ii):  3D mod-3 cyclic sliver
    #       (3) BOSS-R17-2A(iii): 2D full-dimensional area-2/9 diamond D_2D
    #       (4) Bonus Strict Chvatal-Rank-2 Diamond D_CR2 (area 1/2, P^(1)={(1/2,1/2)}, P^(2)=empty)
    #       (5) Nonempty Real-Negative(-1)/Integer-Positive(+1) Triangle P_realneg
    benchmarks = (
        ([[1, 1], [-1, -1], [1, -1], [-1, 1]], [1, -1, 0, 0], [0, 0], 0, 1, "EMPTY"),
        ([[1, 1, 1], [-1, -1, -1], [1, -1, 0], [-1, 1, 0], [0, 1, -1], [0, -1, 1]], [1, -1, 0, 0, 0, 0], [0, 0, 0], 0, 1, "EMPTY"),
        ([[3, 3], [-3, -3], [3, -3], [-3, 3]], [4, -2, 1, 1], [0, 0], 0, 1, "EMPTY"),
        ([[2, 2], [-2, 2], [2, -2], [-2, -2]], [3, 1, 1, -1], [0, 0], 0, 1, "EMPTY"),
        ([[2, 1], [-2, 1], [0, -1]], [2, 0, 0], [0, -2], 1, 1, "CERT"),
    )
    for bm in benchmarks:
        A_b = bm[0]
        c_b = bm[1]
        bt = bm[2]
        dt = bm[3]
        tS = bm[4]
        exp_st = bm[5]
        # Verify real-Farkas alone fails to achieve EMPTY / target_min_S!
        fk_raw = solve_farkas_cell(A_b, c_b, bt, dt)
        if fk_raw[0] == "EMPTY" or (exp_st == "CERT" and fk_raw[3] >= tS):
            raise AssertionError("benchmark should require GC cuts beyond real Farkas")
        gc_out = solve_gc_zero_krull(A_b, c_b, bt, dt, tS, 15)
        if gc_out[0] != exp_st or len(gc_out[1]) < 1:
            raise AssertionError("automated GC solver failed benchmark")
        for p in (2, 3, 5):
            verify_gc_chain_rf(A_b, c_b, bt, dt, gc_out, p)
        checks = checks + 1

    # 1C: Full C4-Switch End-to-End rf_eq for Optimal Closed-Form Certificates (ALL p in {2,3,5}):
    #   (i)  BOSS-R17-2A(iii) D_2D: 1-round Rank-1 GC cut (q=6, r=5):
    #        B_1 = Phi * T1^{-1} has B_1^6 = t^{-5} * Phi^5 * (H1 H3 B0 B2) in t^{-5} R_gamma!
    #        B_2 = Phi * t^{-1} T1 has B_2^6 = t^{-5} * Phi^5 * (H0 H2 B1 B3) in t^{-5} R_gamma!
    #        => Phi^2 = t * B_1 * B_2 in t R_gamma!!
    #   (ii) Strict Chvatal-Rank-2 Diamond D_CR2: exact 2-round Rank-2 chain (q=2, r=1 at both rounds!):
    #        Rank 1: B_{R1,i}^2 = t^{-1} * Phi * (H_others * B_i) in t^{-1} R_gamma (i=0..3)
    #        Rank 2: B_{R2,+}^2 = t^{-1} * B_{R1,0} * B_{R1,2}, B_{R2,-}^2 = t^{-1} * B_{R1,1} * B_{R1,3}
    #        => Phi^2 = t * B_{R2,+} * B_{R2,-} in t R_gamma!!
    for p in (2, 3, 5):
        t3 = rf_from_poly(mp_var(0, 3), 3, p)
        T1 = rf_from_poly(mp_var(1, 3), 3, p)
        # (i) D_2D walls (all oriented H_-): u0 = t^{-4} T1^3 T2^3, u1 = t^2 T1^{-3} T2^{-3},
        #     u2 = t^{-1} T1^3 T2^{-3}, u3 = t^{-1} T1^{-3} T2^3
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
        rhs1 = rf_mul(
            rf_pow(Phi_d2, 5, 3, p),
            rf_mul(rf_mul(sw_d2[1][0], sw_d2[3][0], 3, p), rf_mul(sw_d2[0][2], sw_d2[2][2], 3, p), 3, p),
            3,
            p,
        )
        rhs2 = rf_mul(
            rf_pow(Phi_d2, 5, 3, p),
            rf_mul(rf_mul(sw_d2[0][0], sw_d2[2][0], 3, p), rf_mul(sw_d2[1][2], sw_d2[3][2], 3, p), 3, p),
            3,
            p,
        )
        if not rf_eq(rf_mul(rf_pow(t3, 5, 3, p), rf_pow(B1_d2, 6, 3, p), 3, p), rhs1, p):
            raise AssertionError("D_2D optimal q=6,r=5 B1 rf_eq failed")
        if not rf_eq(rf_mul(rf_pow(t3, 5, 3, p), rf_pow(B2_d2, 6, 3, p), 3, p), rhs2, p):
            raise AssertionError("D_2D optimal q=6,r=5 B2 rf_eq failed")
        if not rf_eq(rf_pow(Phi_d2, 2, 3, p), rf_mul(t3, rf_mul(B1_d2, B2_d2, 3, p), 3, p), p):
            raise AssertionError("D_2D Phi^2 = t B1 B2 failed")
        checks = checks + 1

        # (ii) Strict Rank-2 Diamond D_CR2: {2v1+2v2<=3, -2v1+2v2<=1, 2v1-2v2<=1, -2v1-2v2<=-1}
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
            other_H = rf_from_poly(mp_const(1, 3, p), 3, p)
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
# SECTION 5: EXP 2 - BLIND COUPLED-NORM HIDDEN-TUBE DISCOVERY (FIB-PBASIS-WALL-v4)
# ==============================================================================

def poly_eq_sign(A, B, p):
    return A == B or mp_add(A, B, p) == {}


def run_exp2():
    checks = 0
    t4 = mp_var(0, 4)
    X = mp_var(1, 4)
    Y = mp_var(2, 4)
    Z = mp_var(3, 4)
    # 2A: Verbatim #267 BOSS-R17-2B (U1^4 + U2^4 + t^3 U1^2 + t^5 U2^2 + t^{14}, p=3)!
    U1 = mp_sub(mp_add(mp_pow(X, 3, 4, 3), mp_mul(t4, mp_pow(Y, 3, 4, 3), 3), 3), mp_pow(Z, 2, 4, 3), 3)
    U2 = mp_sub(mp_add(mp_pow(Y, 3, 4, 3), mp_mul(t4, mp_pow(Z, 3, 4, 3), 3), 3), mp_pow(X, 2, 4, 3), 3)
    U3 = mp_sub(mp_add(mp_pow(Z, 3, 4, 3), mp_mul(t4, mp_pow(X, 3, 4, 3), 3), 3), mp_pow(Y, 2, 4, 3), 3)
    S_2B = mp_add(
        mp_add(mp_pow(U1, 4, 4, 3), mp_pow(U2, 4, 4, 3), 3),
        mp_add(
            mp_mul(mp_pow(t4, 3, 4, 3), mp_pow(U1, 2, 4, 3), 3),
            mp_add(mp_mul(mp_pow(t4, 5, 4, 3), mp_pow(U2, 2, 4, 3), 3), mp_pow(t4, 14, 4, 3), 3),
            3,
        ),
        3,
    )
    res_2B = extract_coupled_norm_tubes_v4(S_2B, 0, 3, 0, 1, 4)
    if res_2B is None or res_2B[1] != 4:
        raise AssertionError("BOSS-R17-2B blind coupled-norm extraction failed")
    A_2B = res_2B[2]
    B_2B = res_2B[3]
    if not ((poly_eq_sign(A_2B, U1, 3) and poly_eq_sign(B_2B, U2, 3)) or (poly_eq_sign(A_2B, U2, 3) and poly_eq_sign(B_2B, U1, 3))):
        raise AssertionError("BOSS-R17-2B exact t-adic tube mismatch")
    # Peel U1^4 + U2^4 and verify clean existing-tube absorption of t^3 U1^2, t^5 U2^2, and t^{14}!
    rem_2B = mp_sub(S_2B, mp_add(mp_pow(A_2B, 4, 4, 3), mp_pow(B_2B, 4, 4, 3), 3), 3)
    tubes_2B = [A_2B, B_2B]
    peeled_terms = []
    while rem_2B:
        ly = poly_t_layers(rem_2B)
        e_min = min(ly)
        S_min = ly[e_min]
        if len(S_min) == 1 and (0, 0, 0) in S_min:
            peeled_terms.append((e_min, -1, 0))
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
                peeled_terms.append((e_min, t_idx, r_h))
                hit = True
                break
        if not hit:
            raise AssertionError("BOSS-R17-2B residual peeling stalled")
    if len(peeled_terms) != 3 or peeled_terms[0][0] != 3 or peeled_terms[1][0] != 5 or peeled_terms[2][0] != 14:
        raise AssertionError("BOSS-R17-2B peeled term exponents mismatch")
    checks = checks + 4

    # 2B: Pure sum-of-squares companion S = U1^2 + U2^2 + t^7 (p=3)!
    S_sos = mp_add(mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3), mp_pow(t4, 7, 4, 3), 3)
    res_sos = extract_coupled_norm_tubes_v4(S_sos, 0, 3, 0, 1, 4)
    if res_sos is None or res_sos[1] != 2:
        raise AssertionError("PureSOS blind extraction failed")
    if mp_sub(S_sos, norm_poly_fp(res_sos[2], res_sos[3], 4, 3, 0, 1), 3) != mp_pow(t4, 7, 4, 3):
        raise AssertionError("PureSOS residual != t^7")
    checks = checks + 2

    # 2C: Char-2 anisotropic norm U1^2 + U1 U2 + U2^2 + t^5 over F_4 (w^2 + w + 1 = 0)!
    U1_2 = mp_add(mp_add(mp_pow(X, 2, 4, 2), mp_mul(t4, mp_pow(Y, 2, 4, 2), 2), 2), Z, 2)
    U2_2 = mp_add(mp_add(mp_pow(Y, 2, 4, 2), mp_mul(t4, mp_pow(Z, 2, 4, 2), 2), 2), X, 2)
    S_c2 = mp_add(norm_poly_fp(U1_2, U2_2, 4, 2, 1, 1), mp_pow(t4, 5, 4, 2), 2)
    res_c2 = extract_coupled_norm_tubes_v4(S_c2, 0, 2, 1, 1, 4)
    if res_c2 is None or res_c2[1] != 2:
        raise AssertionError("Char-2 blind norm extraction failed")
    if mp_sub(S_c2, norm_poly_fp(res_c2[2], res_c2[3], 4, 2, 1, 1), 2) != mp_pow(t4, 5, 4, 2):
        raise AssertionError("Char-2 residual != t^5")
    checks = checks + 2

    # 2D: Char-5 anisotropic norm U1^2 - 2 U2^2 + t^5 over F_25 (w^2 + 3 = 0)!
    U1_5 = mp_sub(mp_add(mp_pow(X, 3, 4, 5), mp_mul(t4, mp_pow(Y, 3, 4, 5), 5), 5), mp_pow(Z, 2, 4, 5), 5)
    U2_5 = mp_sub(mp_add(mp_pow(Y, 3, 4, 5), mp_mul(t4, mp_pow(Z, 3, 4, 5), 5), 5), mp_pow(X, 2, 4, 5), 5)
    S_c5 = mp_add(norm_poly_fp(U1_5, U2_5, 4, 5, 0, 3), mp_pow(t4, 5, 4, 5), 5)
    res_c5 = extract_coupled_norm_tubes_v4(S_c5, 0, 5, 0, 3, 4)
    if res_c5 is None or res_c5[1] != 2:
        raise AssertionError("Char-5 blind norm extraction failed")
    if mp_sub(S_c5, norm_poly_fp(res_c5[2], res_c5[3], 4, 5, 0, 3), 5) != mp_pow(t4, 5, 4, 5):
        raise AssertionError("Char-5 residual != t^5")
    checks = checks + 2

    # 2E: Honest negative scope boundary test: ternary sum of 3 squares U1^2 + U2^2 + U3^2 (p=3)
    #     is genuinely irreducible over F_9[X,Y,Z] (NOT a binary F_9-norm) -> returns None cleanly!
    S_tern = mp_add(mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3), mp_pow(U3, 2, 4, 3), 3)
    res_tern = extract_coupled_norm_tubes_v4(S_tern, 0, 3, 0, 1, 3)
    if res_tern is not None:
        raise AssertionError("Ternary 3-square sum should not factor as binary F_9-norm")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 6: EXP 3 - LIVE GLOBAL-L^3 KNOCKOUT OF #267 BOSS-R17-2B & PURE-SOS
# ==============================================================================

def build_boss_r17_2b_tournament(k1, k2, m_par):
    # 5 monomial terms of BOSS-R17-2B:
    #   0: U1^4          (d=0, b=(4,0))   [group E0]
    #   1: U2^4          (d=0, b=(0,4))   [group E0]
    #   2: t^{4m+2}      (d=4m+2, b=(0,0))[group E2]
    #   3: t^{2k1+1}U1^2 (d=2k1+1,b=(2,0))[group O1]
    #   4: t^{2k2+1}U2^2 (d=2k2+1,b=(0,2))[group O1]
    terms = [
        (0, (4, 0)),
        (0, (0, 4)),
        (4 * m_par + 2, (0, 0)),
        (2 * k1 + 1, (2, 0)),
        (2 * k2 + 1, (0, 2)),
    ]
    # Exact wall separating term i <= term j (for tied pairs E0, O1) or i < term j (disjoint groups):
    #   (0 vs 1): v1 <= v2          -> a=(1,-1), c=0
    #   (3 vs 4): v1+k1 <= v2+k2    -> a=(1,-1), c=k2-k1
    #   (0 vs 2): v1 <= m           -> a=(1,0),  c=m
    #   (1 vs 2): v2 <= m           -> a=(0,1),  c=m
    #   (0 vs 3): 4v1 < 2v1+2k1+1   -> v1 <= k1            -> a=(1,0),  c=k1
    #   (0 vs 4): 4v1 < 2v2+2k2+1   -> 2v1 - v2 <= k2      -> a=(2,-1), c=k2  [DIAGONAL 2:1!]
    #   (1 vs 3): 4v2 < 2v1+2k1+1   -> -v1 + 2v2 <= k1     -> a=(-1,2), c=k1  [DIAGONAL 2:1!]
    #   (1 vs 4): 4v2 < 2v2+2k2+1   -> v2 <= k2            -> a=(0,1),  c=k2
    #   (2 vs 3): 4m+2 < 2v1+2k1+1  -> -v1 <= -(2m-k1+1)   -> a=(-1,0), c=-(2m-k1+1)
    #   (2 vs 4): 4m+2 < 2v2+2k2+1  -> -v2 <= -(2m-k2+1)   -> a=(0,-1), c=-(2m-k2+1)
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
        a_l = (exact_div_int(diff_b[0], g), exact_div_int(diff_b[1], g))
        c_l = floordiv_int(dj - di - 1, g)
        return (a_l, c_l)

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


def run_exp3():
    checks = 0
    # 3A: Verify BOTH dominant even ties (v1=v2) & dominant odd ties (v1+k1=v2+k2) + global emptiness!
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

    # 3B: Automated 16-leaf Tropical-Cell-Koch compilation across 4 regimes (up to m=300!)
    #     Verify strict O(1) constancy!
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
            # Partner index for tied C2 norm (0<->1 for E0, 3<->4 for O1, -1 for E2)
            partner = 1 if dom == 0 else (0 if dom == 1 else (4 if dom == 3 else (3 if dom == 4 else -1)))
            for j in range(5):
                if j == dom:
                    continue
                db = [terms[j][1][u] - b_dom[u] for u in range(2)]
                dd = terms[j][0] - d_dom
                need_S = 0 if j == partner else 1
                rc = solve_farkas_cell(a_t, c_t, db, dd)
                if rc[0] != "CERT" or rc[3] < need_S:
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

    # 3C: Full symbolic rf_eq in F_3(t, U1, U2) for ALL 10 switches + ALL 5 empty + ALL 44 active ratios!
    built1 = build_boss_r17_2b_tournament(1, 2, 3)
    terms1 = built1[0]
    leaves1 = built1[1]
    walls1 = built1[2]
    one3 = rf_from_poly(mp_const(1, 3, 3), 3, 3)
    for wl in walls1:
        a_l = wl[0]
        c_l = wl[1]
        u_rf = monomial_rf_from_exp(-c_l, a_l, 3, 3)
        sw = make_c4_switch_rf(u_rf, 3, 3)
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
            mu = r0[2]
            S_e = r0[3]
            prod = monomial_rf_from_exp(S_e, [0, 0], 3, 3)
            for l in range(4):
                if mu[l] > 0:
                    prod = rf_mul(prod, rf_pow(ut_list[l], mu[l], 3, 3), 3, 3)
            if not rf_eq(prod, one3, 3):
                raise AssertionError("BOSS-R17-2B empty leaf rf_eq failed")
            emp_ok = emp_ok + 1
            continue
        d_dom = terms1[dom][0]
        b_dom = terms1[dom][1]
        for j in range(5):
            if j == dom:
                continue
            db = [terms1[j][1][u] - b_dom[u] for u in range(2)]
            dd = terms1[j][0] - d_dom
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            mu = rc[2]
            S_c = rc[3]
            prod = monomial_rf_from_exp(S_c, [0, 0], 3, 3)
            for l in range(4):
                if mu[l] > 0:
                    prod = rf_mul(prod, rf_pow(ut_list[l], mu[l], 3, 3), 3, 3)
            if not rf_eq(prod, monomial_rf_from_exp(dd, db, 3, 3), 3):
                raise AssertionError("BOSS-R17-2B active ratio rf_eq failed")
            act_ok = act_ok + 1
    if emp_ok != 4 or act_ok != 48:
        raise AssertionError("BOSS-R17-2B rf_eq tally mismatch")
    checks = checks + 2

    # 3D: Complete End-to-End Frobenius-Glued Global-L^3 rf_eq for S_m^{PureSOS} = U1^2 + U2^2 + t^{2m+1} (m=1):
    #     3 C4 switches: w_r = U1/U2, w_1 = t^{-1} U1, w_2 = t^{-1} U2 -> 4 leaves summing to 1!
    #     Raise to p^1 = 3: sum_{i=1}^4 Phi_i^3 == 1 (ZERO cross terms!),
    #     and check t^3 / (U1^2 + U2^2 + t^3) == N_tot / (1 + t * D_tot) identically in F_3(t, U1, U2)!!
    t_r = rf_from_poly(mp_var(0, 3), 3, 3)
    U1_r = rf_from_poly(mp_var(1, 3), 3, 3)
    U2_r = rf_from_poly(mp_var(2, 3), 3, 3)
    t3_r = rf_pow(t_r, 3, 3, 3)
    S_sos_rf = rf_add(rf_add(rf_pow(U1_r, 2, 3, 3), rf_pow(U2_r, 2, 3, 3), 3, 3), t3_r, 3, 3)
    sw_r = make_c4_switch_rf(rf_div(U1_r, U2_r, 3, 3), 3, 3)
    sw_1 = make_c4_switch_rf(rf_div(U1_r, t_r, 3, 3), 3, 3)
    sw_2 = make_c4_switch_rf(rf_div(U2_r, t_r, 3, 3), 3, 3)
    phi_a = rf_mul(sw_r[0], sw_1[0], 3, 3)  # v1 <= v2, v1 <= 1 -> D = U1^2, U_sig = 1 + (U2/U1)^2
    phi_b = rf_mul(sw_r[0], sw_1[1], 3, 3)  # v1 <= v2, v1 >= 2 -> D = t^3,  U_sig = 1
    phi_c = rf_mul(sw_r[1], sw_2[0], 3, 3)  # v2 < v1,  v2 <= 1 -> D = U2^2, U_sig = 1 + (U1/U2)^2
    phi_d = rf_mul(sw_r[1], sw_2[1], 3, 3)  # v2 < v1,  v2 >= 2 -> D = t^3,  U_sig = 1
    frob_pou = rf_add(
        rf_add(rf_pow(phi_a, 3, 3, 3), rf_pow(phi_b, 3, 3, 3), 3, 3),
        rf_add(rf_pow(phi_c, 3, 3, 3), rf_pow(phi_d, 3, 3, 3), 3, 3),
        3,
        3,
    )
    if not rf_eq(frob_pou, one3, 3):
        raise AssertionError("PureSOS Frobenius partition of unity != 1")
    checks = checks + 1
    c2_21 = rf_div(one3, rf_add(one3, rf_pow(rf_div(U2_r, U1_r, 3, 3), 2, 3, 3), 3, 3), 3, 3)
    c2_12 = rf_div(one3, rf_add(one3, rf_pow(rf_div(U1_r, U2_r, 3, 3), 2, 3, 3), 3, 3), 3, 3)
    # Explicit R_gamma expressions for each leaf's numerator R_i and perturbation t*D_i (exponent 3!):
    # Leaf a: Phi_a^3 * (t^3 / U1^2) * c2_21 = t * (H_{r,-}^3 * H_{1,-} * B_{1,-}^2) * c2_21 in t R_gamma!
    Ra = rf_mul(t_r, rf_mul(rf_mul(rf_pow(sw_r[0], 3, 3, 3), rf_mul(sw_1[0], rf_pow(sw_1[2], 2, 3, 3), 3, 3), 3, 3), c2_21, 3, 3), 3, 3)
    # Leaf b: Phi_b^3 * 1 in R_gamma; delta_b = (U1^2+U2^2)/t^3 => Phi_b^3 * delta_b:
    #   H_{1,+}^2 * (U1^2/t^3) = t * B_{1,+}^2, and H_{r,-}^2 * H_{1,+}^2 * (U2^2/t^3) = t * B_{r,-}^2 * B_{1,+}^2!
    Rb = rf_pow(phi_b, 3, 3, 3)
    Db = rf_mul(
        rf_mul(sw_r[0], sw_1[1], 3, 3),
        rf_mul(rf_pow(sw_1[3], 2, 3, 3), rf_add(rf_pow(sw_r[0], 2, 3, 3), rf_pow(sw_r[2], 2, 3, 3), 3, 3), 3, 3),
        3,
        3,
    )
    # Leaf c: Phi_c^3 * (t^3 / U2^2) * c2_12 = t * (H_{r,+}^3 * H_{2,-} * B_{2,-}^2) * c2_12 in t R_gamma!
    Rc = rf_mul(t_r, rf_mul(rf_mul(rf_pow(sw_r[1], 3, 3, 3), rf_mul(sw_2[0], rf_pow(sw_2[2], 2, 3, 3), 3, 3), 3, 3), c2_12, 3, 3), 3, 3)
    # Leaf d: Phi_d^3 * 1 in R_gamma; H_{2,+}^2 * (U2^2/t^3) = t * B_{2,+}^2,
    #   and H_{r,+}^2 * H_{2,+}^2 * (U1^2/t^3) = t^3 * B_{r,+}^2 * B_{2,+}^2!
    Rd = rf_pow(phi_d, 3, 3, 3)
    Dd = rf_mul(
        rf_mul(sw_r[1], sw_2[1], 3, 3),
        rf_mul(
            rf_pow(sw_2[3], 2, 3, 3),
            rf_add(rf_pow(sw_r[1], 2, 3, 3), rf_mul(rf_pow(t_r, 2, 3, 3), rf_pow(sw_r[3], 2, 3, 3), 3, 3), 3, 3),
            3,
            3,
        ),
        3,
        3,
    )
    # Notice Da = Ra / t and Dc = Rc / t!
    N_tot = rf_add(rf_add(Ra, Rb, 3, 3), rf_add(Rc, Rd, 3, 3), 3, 3)
    D_tot = rf_add(rf_add(Ra, rf_mul(t_r, Db, 3, 3), 3, 3), rf_add(Rc, rf_mul(t_r, Dd, 3, 3), 3, 3), 3, 3)
    if not rf_eq(rf_div(t3_r, S_sos_rf, 3, 3), rf_div(N_tot, rf_add(one3, D_tot, 3, 3), 3, 3), 3):
        raise AssertionError("PureSOS full glued Global-L^3 rf_eq failed")
    checks = checks + 1
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    total = e1 + e2 + e3
    print("LAB_R17_GC_SLIVERS_AND_TUBE_EXTRACT_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " total=" + str(total))


main()
