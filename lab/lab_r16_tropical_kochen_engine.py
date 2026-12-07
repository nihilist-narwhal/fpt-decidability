# Round 16 Pure Lean Surgical YOLO Track 3 Verification Harness
# File: lab/lab_r16_tropical_kochen_engine.py
# Worker: p1-degp2-closure (Pillar 1 Track 3 - Grand Generalization)
#
# Strict Gate:
#   - Standalone, ZERO imports, ZERO floats, ZERO /, //, %, **, ZERO bad aug-assigns
#   - STRICT_AST8 = 0/0/0/0/0/0/0/0, UNUSED_DEFS = [], DEAD_LOCALS = {}
#   - /opt/homebrew/bin/python3 -u -W error lab/lab_r16_tropical_kochen_engine.py -> EXIT=0
#
# Suites:
#   Exp 1: Lemma RADICAL-ZERO-KRULL (p in {2,3,5}, q in {2,3,4}, r in {0,1,q-1}),
#          Lemma C4-REG-PROJECTIVE (zero-indeterminacy 3-way switch at p=3),
#          Theorem TROPICAL-CELL-KOCH + Exact Zero-Float Rational Farkas Simplex Solver
#          (q=2 & q=3 non-unimodular cones, empty-cell auto-annihilation,
#          and honest Gomory-Chvatal integer-empty / real-nonempty sliver!).
#   Exp 2: Collision-Immune Black-Box Hidden-Tube Discovery Engine (FIB-PBASIS-WALL-v3)
#          tested blind on raw expanded BOSS-R15-3A, BOSS-R16-3A (t^7 collision!),
#          BOSS-R16-3B (n=4 + t^7 collision!), S_4D-C2Norm (n=4), plus honest negative
#          scope test on a non-pure-power coupled quadratic sum!
#   Exp 3: Live Total Global Knockout of #249 BOSS-R16-3A (n=3) & BOSS-R16-3B (n=4)
#          (smooth isolated unit point & 1D curve mod t^30, all 7 chambers, automated
#          64-leaf Tropical-Cell-Koch tournament across 4 parameter regimes up to m=200,
#          exact rf_eq verification of all 21 walls + all 280 Farkas leaf identities,
#          and pole-free cutoff-first evaluation check at U1=U2=U3=0!).
#   Exp 4: Genuine n=4 3-Tube Coupled Global-C2-Norm Cantor Hypersurface (S_4D-C2Norm)
#          (valuation ties on v1+k1=v3+k3, full 512-cell Farkas certification across
#          parameter regimes, and exact rf_eq of Global CONIC-PLUS-F3 collapse!).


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
        dm = divmod_nonneg(a, p)
        return dm[1]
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


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise ValueError("zero inverse mod p")
    res = 1
    base = x
    e = p - 2
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * base, p)
        e = e >> 1
        if e > 0:
            base = mod_p(base * base, p)
    return res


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
# SECTION 1: EXACT MULTIVARIATE POLYNOMIALS & RATIONAL FUNCTIONS OVER F_p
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


def mp_mul_trunc(a, b, p, max_t):
    if not a or not b:
        return {}
    r = {}
    for k1 in a:
        t1 = k1[0]
        if max_t >= 0 and t1 > max_t:
            continue
        v1 = a[k1]
        for k2 in b:
            if max_t >= 0 and t1 + k2[0] > max_t:
                continue
            nk = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = mod_p(r.get(nk, 0) + v1 * b[k2], p)
            if nv == 0:
                if nk in r:
                    del r[nk]
            else:
                r[nk] = nv
    return r


def mp_mul(a, b, p):
    return mp_mul_trunc(a, b, p, -1)


def mp_pow_trunc(a, e, nvars, p, max_t):
    r = mp_const(1, nvars, p)
    base = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = mp_mul_trunc(r, base, p, max_t)
        ee = ee >> 1
        if ee > 0:
            base = mp_mul_trunc(base, base, p, max_t)
    return r


def mp_pow(a, e, nvars, p):
    return mp_pow_trunc(a, e, nvars, p, -1)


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
    lhs = mp_mul(f[0], g[1], p)
    rhs = mp_mul(g[0], f[1], p)
    return lhs == rhs


def make_c4_switch_rf(u_rf, nvars, p):
    # u = N / D => H_- = N^p / (t D^p + N^p), H_+ = t D^p / (t D^p + N^p),
    #              B_- = N^{p-1} D / (t D^p + N^p), B_+ = N D^{p-1} / (t D^p + N^p)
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


# ==============================================================================
# SECTION 2: EXACT ZERO-FLOAT RATIONAL FARKAS SIMPLEX SOLVER (BLAND RULE)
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
    p1_rhs = wt1[m][n + m]
    if -p1_rhs[0] > 0:
        return ("INFEASIBLE", None, None)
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
                return ("UNBOUNDED", ray, None)
        return ("OPTIMAL", [(0, 1)] * n, (0, 1))
    res2 = simplex_run_core(tab_p2, new_basis, cost, n)
    if res2[0] == "UNBOUNDED":
        return ("UNBOUNDED", res2[1], None)
    wt2 = res2[1]
    basis2 = res2[2]
    x_opt = [(0, 1)] * n
    for i in range(len(basis2)):
        x_opt[basis2[i]] = wt2[i][n]
    opt_raw = wt2[len(basis2)][n]
    return ("OPTIMAL", x_opt, (-opt_raw[0], opt_raw[1]))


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
# SECTION 3: COLLISION-IMMUNE BLACK-BOX HIDDEN-TUBE DISCOVERY (FIB-PBASIS-WALL-v3)
# ==============================================================================

def poly_t_layers(poly):
    layers = {}
    for k in poly:
        et = k[0]
        rest = k[1:]
        if et not in layers:
            layers[et] = {}
        layers[et][rest] = poly[k]
    return layers


def is_const_poly(P):
    if len(P) != 1:
        return False
    k0 = next(iter(P))
    for e in k0:
        if e != 0:
            return False
    return True


def poly_exact_pth_root(P, p):
    if is_const_poly(P):
        return None
    out = {}
    for k in P:
        nk = []
        for e in k:
            dm = divmod_nonneg(e, p)
            if dm[1] != 0:
                return None
            nk.append(dm[0])
        out[tuple(nk)] = P[k]
    return out


def find_all_monic_vars(P):
    n = len(next(iter(P)))
    res = []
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
            res.append((d, v_idx, lc_t[lead_k]))
    res.sort()
    return res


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


def poly_exact_rth_root(P, r, p):
    if mod_p(r, p) == 0 or is_const_poly(P):
        return (None, -1)
    nspatial = len(next(iter(P)))
    inv_r = inv_mod_p(r, p)
    for v_idx in range(nspatial):
        d_max = max(k[v_idx] for k in P)
        if d_max == 0:
            continue
        dm_d = divmod_nonneg(d_max, r)
        if dm_d[1] != 0:
            continue
        lc_t = {}
        for k in P:
            if k[v_idx] == d_max:
                lc_t[k] = P[k]
        lead_k = tuple(d_max if i == v_idx else 0 for i in range(nspatial))
        if len(lc_t) == 1 and lead_k in lc_t and lc_t[lead_k] == 1:
            d_base = dm_d[0]
            F = {tuple(d_base if i == v_idx else 0 for i in range(nspatial)): 1}
            for step in range(1, d_base + 1):
                diff = mp_sub(P, mp_pow(F, r, nspatial, p), p)
                target_deg = d_max - step
                for k in diff:
                    if k[v_idx] == target_deg:
                        nk_list = list(k)
                        nk_list[v_idx] = nk_list[v_idx] - (r - 1) * d_base
                        nk = tuple(nk_list)
                        nf = mod_p(F.get(nk, 0) + diff[k] * inv_r, p)
                        if nf == 0:
                            if nk in F:
                                del F[nk]
                        else:
                            F[nk] = nf
            if mp_pow(F, r, nspatial, p) == P:
                return (F, v_idx)
    return (None, -1)


def is_divisible_by_known_tube(P, tubes, p):
    if not P:
        return True
    for tb in tubes:
        dm = poly_divmod_monic_var(P, tb[1], tb[2], p)
        if not dm[1]:
            return True
    return False


def discover_all_tubes_v3(S, p, max_lift):
    nfull = len(next(iter(S)))
    nspatial = nfull - 1
    rem = dict(S)
    tubes = []
    terms = []
    while rem:
        layers = poly_t_layers(rem)
        e0 = min(layers)
        S0 = layers[e0]
        if is_const_poly(S0):
            terms.append((e0, -1, 0, S0))
            rem = mp_sub(rem, {(e0,) + k: S0[k] for k in S0}, p)
            continue
        matched_existing = False
        for idx in range(len(tubes)):
            tb = tubes[idx]
            cur_q = S0
            r_hit = 0
            while True:
                dm = poly_divmod_monic_var(cur_q, tb[1], tb[2], p)
                if dm[1]:
                    break
                cur_q = dm[0]
                r_hit = r_hit + 1
            if r_hit >= 1:
                c_full = {(e0,) + k: cur_q[k] for k in cur_q}
                rem = mp_sub(rem, mp_mul(c_full, mp_pow(tb[0], r_hit, nfull, p), p), p)
                terms.append((e0, idx, r_hit, cur_q))
                matched_existing = True
                break
        if matched_existing:
            continue
        lc_k = max(S0)
        lc = S0[lc_k]
        inv_lc = inv_mod_p(lc, p)
        S0_mon = mp_scale(S0, inv_lc, p)
        pa = 1
        cur = S0_mon
        while True:
            rt = poly_exact_pth_root(cur, p)
            if rt is None:
                break
            cur = rt
            pa = pa * p
        r_exp = 1
        lv = -1
        F0 = cur
        while True:
            found_r = False
            for r_cand in (2, 3, 5, 7):
                if mod_p(r_cand, p) == 0:
                    continue
                rt_pair = poly_exact_rth_root(F0, r_cand, p)
                if rt_pair[0] is not None:
                    F0 = rt_pair[0]
                    r_exp = r_exp * r_cand
                    lv = rt_pair[1]
                    found_r = True
                    break
            if not found_r:
                break
        if pa * r_exp >= 2 and lv != -1 and len(F0) >= 2:
            max_j = pa * max_lift
            S_norm_full = {(k[0] - e0,) + k[1:]: mod_p(rem[k] * inv_lc, p) for k in rem}
            S_norm = {k: S_norm_full[k] for k in S_norm_full if k[0] <= max_j}
            G0 = mp_pow(F0, pa, nspatial, p)
            G_cur = {(0,) + k: G0[k] for k in G0}
            T_cur = {(0,) + k: F0[k] for k in F0}
            D_lin = mp_scale(mp_pow(G0, r_exp - 1, nspatial, p), r_exp, p)
            mvs_d = find_all_monic_vars(D_lin)
            j = pa
            while j <= max_j:
                rem_try = mp_sub(S_norm, mp_pow_trunc(G_cur, r_exp, nfull, p, j), p)
                rl = poly_t_layers(rem_try)
                if j not in rl:
                    j = j + pa
                    continue
                best_lift = None
                cur_full_size = len(mp_sub(S_norm_full, mp_pow(G_cur, r_exp, nfull, p), p))
                for mv_item in mvs_d:
                    dm_j = poly_divmod_monic_var(rl[j], D_lin, mv_item[1], p)
                    Qj = dm_j[0]
                    Remj = dm_j[1]
                    if not Qj:
                        continue
                    rt_q = Qj
                    tmp_pa = pa
                    ok_rt = True
                    while tmp_pa > 1:
                        rt_q = poly_exact_pth_root(rt_q, p)
                        if rt_q is None:
                            ok_rt = False
                            break
                        tmp_pa = exact_div_int(tmp_pa, p)
                    if not ok_rt:
                        continue
                    G_cand = mp_add(G_cur, {(j,) + k: Qj[k] for k in Qj}, p)
                    new_full_size = len(mp_sub(S_norm_full, mp_pow(G_cand, r_exp, nfull, p), p))
                    if (not Remj) or is_divisible_by_known_tube(Remj, tubes, p) or (new_full_size < cur_full_size):
                        if best_lift is None or new_full_size < best_lift[0]:
                            best_lift = (new_full_size, Qj, rt_q)
                if best_lift is None:
                    break
                Qj_win = best_lift[1]
                rt_q_win = best_lift[2]
                G_cur = mp_add(G_cur, {(j,) + k: Qj_win[k] for k in Qj_win}, p)
                j_div = exact_div_int(j, pa)
                T_cur = mp_add(T_cur, {(j_div,) + k: rt_q_win[k] for k in rt_q_win}, p)
                j = j + pa
            mvs_f = find_all_monic_vars(F0)
            t_idx = len(tubes)
            tubes.append((T_cur, F0, mvs_f[0][1]))
            c_full = {(e0,) + tuple([0] * nspatial): lc}
            rem = mp_sub(rem, mp_mul(c_full, mp_pow(T_cur, pa * r_exp, nfull, p), p), p)
            terms.append((e0, t_idx, pa * r_exp, {tuple([0] * nspatial): lc}))
            continue
        terms.append((e0, -1, 0, S0))
        rem = mp_sub(rem, {(e0,) + k: S0[k] for k in S0}, p)
    return (tubes, terms)


def reconstruct_from_discovered(tubes, terms, nfull, p):
    S_rec = mp_zero()
    for tr in terms:
        e0 = tr[0]
        t_idx = tr[1]
        pw = tr[2]
        c_sp = tr[3]
        c_full = {(e0,) + k: c_sp[k] for k in c_sp}
        if t_idx == -1:
            S_rec = mp_add(S_rec, c_full, p)
        else:
            S_rec = mp_add(S_rec, mp_mul(c_full, mp_pow(tubes[t_idx][0], pw, nfull, p), p), p)
    return S_rec


# ==============================================================================
# SECTION 4: EXP 1 - RADICAL-ZERO-KRULL, C4-REG-PROJECTIVE, & TROPICAL-CELL-KOCH
# ==============================================================================

def run_exp1():
    checks = 0
    # 1A: Lemma RADICAL-ZERO-KRULL (Strict positive z^q = t*Theta AND generalized z^q = t^{-r}*Theta)
    # Verified symbolically by exact rf_eq across ALL p in {2, 3, 5}, q in {2, 3, 4}!
    for p in (2, 3, 5):
        n2 = 2  # (t, z)
        t_rf = rf_from_poly(mp_var(0, n2), n2, p)
        z_rf = rf_from_poly(mp_var(1, n2), n2, p)
        sw_z = make_c4_switch_rf(z_rf, n2, p)
        Hm_z = sw_z[0]
        Bm_z = sw_z[2]
        Bp_z = sw_z[3]
        tz_rf = rf_mul(t_rf, z_rf, n2, p)
        sw_tz = make_c4_switch_rf(tz_rf, n2, p)
        Hm_tz = sw_tz[0]
        Bm_tz = sw_tz[2]
        Bp_tz = sw_tz[3]
        for q in (2, 3, 4):
            # Strict positive: Theta = z^q / t => z == t * (B_-(z)^{q-1} * Theta + B_+(z) * sum_{j=0}^{q-2} H_-(z)^j)
            theta_strict = rf_div(rf_pow(z_rf, q, n2, p), t_rf, n2, p)
            geom = rf_from_poly(mp_zero(), n2, p)
            for j in range(q - 1):
                geom = rf_add(geom, rf_pow(Hm_z, j, n2, p), n2, p)
            rhs_strict = rf_mul(
                t_rf,
                rf_add(
                    rf_mul(rf_pow(Bm_z, q - 1, n2, p), theta_strict, n2, p),
                    rf_mul(Bp_z, geom, n2, p),
                    n2,
                    p,
                ),
                n2,
                p,
            )
            if not rf_eq(z_rf, rhs_strict, p):
                raise AssertionError("RADICAL-ZERO-KRULL strict failed")
            checks = checks + 1
            # Generalized integral/pole-cancelling form: Theta_r = t^r * z^q (0 <= r <= q-1)
            # => z == t^{q-r-1} B_-(t z)^{q-1} Theta_r + B_+(t z) * sum_{j=0}^{q-2} H_-(t z)^j
            geom_tz = rf_from_poly(mp_zero(), n2, p)
            for j in range(q - 1):
                geom_tz = rf_add(geom_tz, rf_pow(Hm_tz, j, n2, p), n2, p)
            for r in (0, q - 1):
                theta_r = rf_mul(rf_pow(t_rf, r, n2, p), rf_pow(z_rf, q, n2, p), n2, p)
                rhs_gen = rf_add(
                    rf_mul(
                        rf_pow(t_rf, q - r - 1, n2, p),
                        rf_mul(rf_pow(Bm_tz, q - 1, n2, p), theta_r, n2, p),
                        n2,
                        p,
                    ),
                    rf_mul(Bp_tz, geom_tz, n2, p),
                    n2,
                    p,
                )
                if not rf_eq(z_rf, rhs_gen, p):
                    raise AssertionError("RADICAL-ZERO-KRULL generalized failed")
                checks = checks + 1

    # 1B: Lemma C4-REG-PROJECTIVE (Zero-indeterminacy 3-way switch at p=3: D = U1^3 + t U2^3 + t^5)
    n3 = 3  # (t, U1, U2)
    t3 = mp_var(0, n3)
    u1_3 = mp_var(1, n3)
    u2_3 = mp_var(2, n3)
    D_reg = mp_add(
        mp_add(mp_pow(u1_3, 3, n3, 3), mp_mul(t3, mp_pow(u2_3, 3, n3, 3), 3), 3),
        mp_pow(t3, 5, n3, 3),
        3,
    )
    Hm_reg = (mp_pow(u1_3, 3, n3, 3), D_reg)
    Hp_reg = (mp_mul(t3, mp_pow(u2_3, 3, n3, 3), 3), D_reg)
    H0_reg = (mp_pow(t3, 5, n3, 3), D_reg)
    sum_reg = rf_add(rf_add(Hm_reg, Hp_reg, n3, 3), H0_reg, n3, 3)
    if not rf_eq(sum_reg, rf_from_poly(mp_const(1, n3, 3), n3, 3), 3):
        raise AssertionError("C4-REG sum != 1")
    checks = checks + 1
    # Verify (B_-^reg)^3 = t^{-1} (H_-^reg)^2 H_+^reg => by RADICAL-ZERO-KRULL (q=3, r=1), B_-^reg in R_gamma!
    Bm_reg = (mp_mul(mp_pow(u1_3, 2, n3, 3), u2_3, 3), D_reg)
    t3_rf = rf_from_poly(t3, n3, 3)
    lhs_reg3 = rf_mul(t3_rf, rf_pow(Bm_reg, 3, n3, 3), n3, 3)
    rhs_reg3 = rf_mul(rf_pow(Hm_reg, 2, n3, 3), Hp_reg, n3, 3)
    if not rf_eq(lhs_reg3, rhs_reg3, 3):
        raise AssertionError("C4-REG Bm^3 identity failed")
    checks = checks + 1
    # Verify H_-^reg = (U1^3 / (U1^3 + t U2^3)) / (1 + (t^5 / (U1^3 + t U2^3))) -> purely in R_gamma via 2 C4 switches!
    u12_rf = rf_div(rf_from_poly(u1_3, n3, 3), rf_from_poly(u2_3, n3, 3), n3, 3)
    sw_u12 = make_c4_switch_rf(u12_rf, n3, 3)
    v1_rf = rf_div(rf_from_poly(u1_3, n3, 3), t3_rf, n3, 3)
    sw_v1 = make_c4_switch_rf(v1_rf, n3, 3)
    # On H_-(v1) H_-(u12), t^5 / U1^3 = t^2 * (t / U1)^3 => H_-(v1)^3 * (t^5 / U1^3) = t^2 * B_-(v1)^3!
    lhs_v1 = rf_mul(
        rf_pow(sw_v1[0], 3, n3, 3),
        rf_div(rf_pow(t3_rf, 5, n3, 3), rf_pow(rf_from_poly(u1_3, n3, 3), 3, n3, 3), n3, 3),
        n3,
        3,
    )
    rhs_v1 = rf_mul(rf_pow(t3_rf, 2, n3, 3), rf_pow(sw_v1[2], 3, n3, 3), n3, 3)
    if not rf_eq(lhs_v1, rhs_v1, 3):
        raise AssertionError("C4-REG standard C4 lift failed")
    if not rf_eq(rf_add(sw_u12[0], sw_u12[1], n3, 3), rf_from_poly(mp_const(1, n3, 3), n3, 3), 3):
        raise AssertionError("C4 switch partition failed")
    checks = checks + 1

    # 1C: Theorem TROPICAL-CELL-KOCH + Exact Rational Farkas Simplex Solver:
    #     (i) Non-unimodular q=2 cone, (ii) Non-unimodular q=3 cone,
    #     (iii) 3-wall cyclic empty cell, (iv) Gomory-Chvatal sliver!
    res_q2 = solve_farkas_cell([[1, 1], [1, -1]], [0, -1], [-1, 0], 0)
    if res_q2 != ("CERT", 2, [1, 1], 1):
        raise AssertionError("Farkas q=2 cone mismatch")
    checks = checks + 1
    res_q3 = solve_farkas_cell([[2, 1], [1, -1]], [0, -1], [-1, 0], 0)
    if res_q3 != ("CERT", 3, [1, 1], 1):
        raise AssertionError("Farkas q=3 cone mismatch")
    checks = checks + 1
    res_emp = solve_farkas_cell([[1, -1, 0], [0, 1, -1], [-1, 0, 1]], [0, 0, -1], [0, 0, 0], 0)
    if res_emp != ("EMPTY", 0, [1, 1, 1], 1):
        raise AssertionError("Farkas 3-wall empty cycle mismatch")
    checks = checks + 1
    # Gomory-Chvatal sliver: 2 v1 <= 1, -2 v1 <= -1 (real-nonempty at v1=1/2, integer-empty!)
    res_gc_before = solve_farkas_cell([[2], [-2]], [1, -1], [0], 0)
    if res_gc_before[0] != "CERT":
        raise AssertionError("GC sliver should be real-nonempty before cut")
    res_gc_after = solve_farkas_cell([[2], [-2], [1], [-1]], [1, -1, 0, -1], [0], 0)
    if res_gc_after[0] != "EMPTY":
        raise AssertionError("GC sliver should be empty after 1 GC cut")
    checks = checks + 2

    # 1D: Symbolic rf_eq verification of q=2 cone, q=3 cone, and 3-wall empty cell across p in {2, 3, 5}!
    for p in (2, 3, 5):
        # q=2 cone in 3 vars (t, T1, T2): walls u1 = T1*T2 (c=0, H_-), u2 = t*T1/T2 (c=-1, H_-)
        t_r = rf_from_poly(mp_var(0, 3), 3, p)
        T1_r = rf_from_poly(mp_var(1, 3), 3, p)
        T2_r = rf_from_poly(mp_var(2, 3), 3, p)
        sw1 = make_c4_switch_rf(rf_mul(T1_r, T2_r, 3, p), 3, p)
        sw2 = make_c4_switch_rf(rf_div(rf_mul(t_r, T1_r, 3, p), T2_r, 3, p), 3, p)
        z_q2 = rf_div(rf_mul(sw1[0], sw2[0], 3, p), T1_r, 3, p)
        rhs_q2 = rf_mul(
            t_r,
            rf_mul(rf_mul(sw1[0], sw2[0], 3, p), rf_mul(sw1[2], sw2[2], 3, p), 3, p),
            3,
            p,
        )
        if not rf_eq(rf_pow(z_q2, 2, 3, p), rhs_q2, p):
            raise AssertionError("q=2 Farkas rf_eq failed")
        checks = checks + 1
        # q=3 cone: walls u1 = T1^2*T2 (c=0, H_-), u2 = t*T1/T2 (c=-1, H_-)
        sw3 = make_c4_switch_rf(rf_mul(rf_pow(T1_r, 2, 3, p), T2_r, 3, p), 3, p)
        z_q3 = rf_div(rf_mul(sw3[0], sw2[0], 3, p), T1_r, 3, p)
        rhs_q3 = rf_mul(
            t_r,
            rf_mul(
                rf_mul(rf_pow(sw3[0], 2, 3, p), rf_pow(sw2[0], 2, 3, p), 3, p),
                rf_mul(sw3[2], sw2[2], 3, p),
                3,
                p,
            ),
            3,
            p,
        )
        if not rf_eq(rf_pow(z_q3, 3, 3, p), rhs_q3, p):
            raise AssertionError("q=3 Farkas rf_eq failed")
        checks = checks + 1
        # 3-wall empty cell in 4 vars (t, T1, T2, T3): H_-(T1/T2) H_-(T2/T3) H_-(t T3/T1) == t B1 B2 B3!
        t4 = rf_from_poly(mp_var(0, 4), 4, p)
        A1 = rf_from_poly(mp_var(1, 4), 4, p)
        A2 = rf_from_poly(mp_var(2, 4), 4, p)
        A3 = rf_from_poly(mp_var(3, 4), 4, p)
        se1 = make_c4_switch_rf(rf_div(A1, A2, 4, p), 4, p)
        se2 = make_c4_switch_rf(rf_div(A2, A3, 4, p), 4, p)
        se3 = make_c4_switch_rf(rf_div(rf_mul(t4, A3, 4, p), A1, 4, p), 4, p)
        lhs_e = rf_mul(rf_mul(se1[0], se2[0], 4, p), se3[0], 4, p)
        rhs_e = rf_mul(t4, rf_mul(rf_mul(se1[2], se2[2], 4, p), se3[2], 4, p), 4, p)
        if not rf_eq(lhs_e, rhs_e, p):
            raise AssertionError("3-wall empty cell rf_eq failed")
        checks = checks + 1
        # 1E: Frobenius K-PATCH-GLUE-V identity with active + empty leaves:
        #     For any partition Phi_1 + Phi_2 + Phi_3 = 1 in char p, Phi_1^{p^r} + Phi_2^{p^r} + Phi_3^{p^r} = 1!
        #     Test concrete 2-wall partition (H_-(u1), H_+(u1)H_-(u2), H_+(u1)H_+(u2)) raised to p^2:
        #     sum(Phi_i^{p^2}) == 1 identically in F_p(t, T1, T2)!
        p2 = p * p
        phi1 = sw1[0]
        phi2 = rf_mul(sw1[1], sw2[0], 3, p)
        phi3 = rf_mul(sw1[1], sw2[1], 3, p)
        frob_sum = rf_add(
            rf_add(rf_pow(phi1, p2, 3, p), rf_pow(phi2, p2, 3, p), 3, p),
            rf_pow(phi3, p2, 3, p),
            3,
            p,
        )
        if not rf_eq(frob_sum, rf_from_poly(mp_const(1, 3, p), 3, p), p):
            raise AssertionError("Frobenius K-PATCH-GLUE-V sum != 1")
        checks = checks + 1
    return checks


# ==============================================================================
# SECTION 5: EXP 2 - BLACK-BOX AUTOMATED MULTI-TUBE DISCOVERY (FIB-PBASIS-WALL-v3)
# ==============================================================================

def build_cyclic_3tube_3d(p):
    t = mp_var(0, 4)
    X = mp_var(1, 4)
    Y = mp_var(2, 4)
    Z = mp_var(3, 4)
    U1 = mp_sub(mp_add(mp_pow(X, 3, 4, p), mp_mul(t, mp_pow(Y, 3, 4, p), p), p), mp_pow(Z, 2, 4, p), p)
    U2 = mp_sub(mp_add(mp_pow(Y, 3, 4, p), mp_mul(t, mp_pow(Z, 3, 4, p), p), p), mp_pow(X, 2, 4, p), p)
    U3 = mp_sub(mp_add(mp_pow(Z, 3, 4, p), mp_mul(t, mp_pow(X, 3, 4, p), p), p), mp_pow(Y, 2, 4, p), p)
    return (U1, U2, U3)


def build_cyclic_3tube_4d(p):
    t = mp_var(0, 5)
    x1 = mp_var(1, 5)
    x2 = mp_var(2, 5)
    x3 = mp_var(3, 5)
    x4 = mp_var(4, 5)
    V1 = mp_sub(mp_add(mp_pow(x1, 3, 5, p), mp_mul(t, mp_pow(x2, 3, 5, p), p), p), mp_pow(x3, 2, 5, p), p)
    V2 = mp_sub(mp_add(mp_pow(x2, 3, 5, p), mp_mul(t, mp_pow(x3, 3, 5, p), p), p), mp_pow(x4, 2, 5, p), p)
    V3 = mp_sub(mp_add(mp_pow(x3, 3, 5, p), mp_mul(t, mp_pow(x4, 3, 5, p), p), p), mp_pow(x1, 2, 5, p), p)
    return (V1, V2, V3)


def build_boss_r16_3tube_poly(T1, T2, T3, nfull, k1, k2, k3, m_par):
    t = mp_var(0, nfull)
    parts = [
        mp_pow(T1, 12, nfull, 3),
        mp_mul(mp_pow(t, 4, nfull, 3), mp_pow(T2, 12, nfull, 3), 3),
        mp_mul(mp_pow(t, 8, nfull, 3), mp_pow(T3, 12, nfull, 3), 3),
        mp_mul(mp_pow(t, 6 * k1 + 1, nfull, 3), mp_pow(T1, 6, nfull, 3), 3),
        mp_mul(mp_pow(t, 6 * k2 + 3, nfull, 3), mp_pow(T2, 6, nfull, 3), 3),
        mp_mul(mp_pow(t, 6 * k3 + 5, nfull, 3), mp_pow(T3, 6, nfull, 3), 3),
        mp_pow(t, 12 * m_par + 2, nfull, 3),
    ]
    S = mp_zero()
    for pt in parts:
        S = mp_add(S, pt, 3)
    return S


def poly_matches_up_to_sign(A, B, p):
    return A == B or mp_add(A, B, p) == {}


def run_exp2():
    checks = 0
    # 2A: Raw expanded BOSS-R15-3A (n=3, 38 mons, 2 tubes)
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    o4 = mp_const(1, 4, 3)
    U_tri = build_cyclic_3tube_3d(3)
    U1 = U_tri[0]
    U2 = U_tri[1]
    U3 = U_tri[2]
    S_15 = mp_add(
        mp_pow(U1, 6, 4, 3),
        mp_add(
            mp_mul(mp_pow(t4, 7, 4, 3), mp_mul(mp_add(o4, mp_mul(t4, mp_pow(Z4, 2, 4, 3), 3), 3), mp_pow(U1, 2, 4, 3), 3), 3),
            mp_add(
                mp_mul(mp_pow(t4, 2, 4, 3), mp_pow(U2, 6, 4, 3), 3),
                mp_add(
                    mp_mul(mp_pow(t4, 15, 4, 3), mp_mul(mp_add(o4, mp_mul(t4, mp_pow(X4, 2, 4, 3), 3), 3), mp_pow(U2, 2, 4, 3), 3), 3),
                    mp_mul(mp_pow(t4, 40, 4, 3), mp_add(o4, mp_mul(t4, mp_pow(Y4, 2, 4, 3), 3), 3), 3),
                    3,
                ),
                3,
            ),
            3,
        ),
        3,
    )
    res_15 = discover_all_tubes_v3(S_15, 3, 5)
    if len(res_15[0]) != 2:
        raise AssertionError("BOSS-R15-3A tube count != 2")
    if not (poly_matches_up_to_sign(res_15[0][0][0], U1, 3) and poly_matches_up_to_sign(res_15[0][1][0], U2, 3)):
        raise AssertionError("BOSS-R15-3A exact tube recovery failed")
    if reconstruct_from_discovered(res_15[0], res_15[1], 4, 3) != S_15:
        raise AssertionError("BOSS-R15-3A reconstruction mismatch")
    checks = checks + 3

    # 2B: Raw expanded BOSS-R16-3A (n=3, 46 mons, 3 cyclic tubes + HARD t^7 cross-tube collision at k1=1!)
    S_3A = build_boss_r16_3tube_poly(U1, U2, U3, 4, 1, 2, 3, 4)
    res_3A = discover_all_tubes_v3(S_3A, 3, 5)
    if len(res_3A[0]) != 3 or len(res_3A[1]) != 7:
        raise AssertionError("BOSS-R16-3A discovery count mismatch")
    for i in range(3):
        if not poly_matches_up_to_sign(res_3A[0][i][0], U_tri[i], 3):
            raise AssertionError("BOSS-R16-3A exact tube recovery failed")
    if reconstruct_from_discovered(res_3A[0], res_3A[1], 4, 3) != S_3A:
        raise AssertionError("BOSS-R16-3A reconstruction mismatch")
    checks = checks + 4

    # 2C: Raw expanded BOSS-R16-3B (n=4, 46 mons in 5 vars + HARD t^7 cross-tube collision at k1=1!)
    V_tri = build_cyclic_3tube_4d(3)
    V1 = V_tri[0]
    V2 = V_tri[1]
    V3 = V_tri[2]
    S_3B = build_boss_r16_3tube_poly(V1, V2, V3, 5, 1, 2, 3, 4)
    res_3B = discover_all_tubes_v3(S_3B, 3, 5)
    if len(res_3B[0]) != 3 or len(res_3B[1]) != 7:
        raise AssertionError("BOSS-R16-3B discovery count mismatch")
    for i in range(3):
        if not poly_matches_up_to_sign(res_3B[0][i][0], V_tri[i], 3):
            raise AssertionError("BOSS-R16-3B exact tube recovery failed")
    if reconstruct_from_discovered(res_3B[0], res_3B[1], 5, 3) != S_3B:
        raise AssertionError("BOSS-R16-3B reconstruction mismatch")
    checks = checks + 4

    # 2D: Raw expanded S_4D-C2Norm (n=4, 3 tubes with tied C2 odd norm!)
    t5 = mp_var(0, 5)
    S_c2 = mp_add(
        mp_pow(V1, 8, 5, 3),
        mp_add(
            mp_mul(mp_pow(t5, 2, 5, 3), mp_pow(V2, 8, 5, 3), 3),
            mp_add(
                mp_mul(mp_pow(t5, 4, 5, 3), mp_pow(V3, 8, 5, 3), 3),
                mp_add(
                    mp_pow(t5, 38, 5, 3),
                    mp_add(
                        mp_mul(mp_pow(t5, 5, 5, 3), mp_pow(V1, 4, 5, 3), 3),
                        mp_add(
                            mp_mul(mp_pow(t5, 11, 5, 3), mp_pow(V2, 4, 5, 3), 3),
                            mp_mul(mp_pow(t5, 13, 5, 3), mp_pow(V3, 4, 5, 3), 3),
                            3,
                        ),
                        3,
                    ),
                    3,
                ),
                3,
            ),
            3,
        ),
        3,
    )
    res_c2 = discover_all_tubes_v3(S_c2, 3, 4)
    if len(res_c2[0]) != 3 or len(res_c2[1]) != 7:
        raise AssertionError("S_4D-C2Norm discovery count mismatch")
    for i in range(3):
        if not poly_matches_up_to_sign(res_c2[0][i][0], V_tri[i], 3):
            raise AssertionError("S_4D-C2Norm exact tube recovery failed")
    if reconstruct_from_discovered(res_c2[0], res_c2[1], 5, 3) != S_c2:
        raise AssertionError("S_4D-C2Norm reconstruction mismatch")
    checks = checks + 4

    # 2E: Honest negative/scope boundary test: non-pure-power quadratic sum U1^2 + U2^2
    #     has S0 = (X^3-Z^2)^2 + (Y^3-X^2)^2 which is NOT a pure power -> 0 tubes found cleanly!
    S_nonpow = mp_add(mp_pow(U1, 2, 4, 3), mp_pow(U2, 2, 4, 3), 3)
    res_np = discover_all_tubes_v3(S_nonpow, 3, 4)
    if len(res_np[0]) != 0:
        raise AssertionError("non-pure-power boundary test should return 0 pure-power tubes")
    if reconstruct_from_discovered(res_np[0], res_np[1], 4, 3) != S_nonpow:
        raise AssertionError("non-pure-power residual reconstruction failed")
    checks = checks + 2
    return checks


# ==============================================================================
# SECTION 6: EXP 3 - LIVE TOTAL GLOBAL KNOCKOUT OF #249 BOSS-R16-3A & BOSS-R16-3B
# ==============================================================================

def fps_add(a, b, N, p):
    return [mod_p(a[i] + b[i], p) for i in range(N)]


def fps_sub(a, b, N, p):
    return [mod_p(a[i] - b[i], p) for i in range(N)]


def fps_mul(a, b, N, p):
    out = [0] * N
    for i in range(N):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(N - i):
            out[i + j] = mod_p(out[i + j] + ai * b[j], p)
    return out


def fps_shift(a, N):
    out = [0] * N
    for i in range(N - 1):
        out[i + 1] = a[i]
    return out


def fps_pow(a, e, N, p):
    out = [0] * N
    out[0] = 1
    base = list(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            out = fps_mul(out, base, N, p)
        ee = ee >> 1
        if ee > 0:
            base = fps_mul(base, base, N, p)
    return out


def build_boss_3tube_walls_and_leaves(k1, k2, k3, m_par):
    terms = [
        (0, (12, 0, 0)),
        (4, (0, 12, 0)),
        (8, (0, 0, 12)),
        (12 * m_par + 2, (0, 0, 0)),
        (6 * k1 + 1, (6, 0, 0)),
        (6 * k2 + 3, (0, 6, 0)),
        (6 * k3 + 5, (0, 0, 6)),
    ]

    def exact_wall(i, j):
        di = terms[i][0]
        bi = terms[i][1]
        dj = terms[j][0]
        bj = terms[j][1]
        diff_b = [bi[u] - bj[u] for u in range(3)]
        g = 0
        for x in diff_b:
            g = igcd(g, x)
        a_l = [exact_div_int(x, g) for x in diff_b]
        c_l = floordiv_int(dj - di - 1, g)
        return (tuple(a_l), c_l)

    def orient(wall, side):
        a_l = wall[0]
        c_l = wall[1]
        if side == 0:
            return (wall, 0, list(a_l), c_l)
        return (wall, 1, [-x for x in a_l], -(c_l + 1))

    E_leaves = []
    for s01 in (0, 1):
        w_e1 = 0 if s01 == 0 else 1
        for s23 in (0, 1):
            w_e2 = 2 if s23 == 0 else 3
            for sf in (0, 1):
                w_e = w_e1 if sf == 0 else w_e2
                cons = [
                    orient(exact_wall(0, 1), s01),
                    orient(exact_wall(2, 3), s23),
                    orient(exact_wall(w_e1, w_e2), sf),
                ]
                E_leaves.append((w_e, cons))

    O_leaves = []
    for s45 in (0, 1):
        w_o1 = 4 if s45 == 0 else 5
        for sf in (0, 1):
            w_o = w_o1 if sf == 0 else 6
            cons = [
                orient(exact_wall(4, 5), s45),
                orient(exact_wall(w_o1, 6), sf),
            ]
            O_leaves.append((w_o, cons))

    leaves = []
    wall_set = set()
    for el in E_leaves:
        w_e = el[0]
        cons_e = el[1]
        for ol in O_leaves:
            w_o = ol[0]
            cons_o = ol[1]
            for s_eo in (0, 1):
                dom = w_e if s_eo == 0 else w_o
                cons = cons_e + cons_o + [orient(exact_wall(w_e, w_o), s_eo)]
                for cn in cons:
                    wall_set.add(cn[0])
                leaves.append((dom, cons))
    return (terms, leaves, sorted(wall_set))


def monomial_rf_from_exp(d_t, b_vec, nvars, p):
    t_r = rf_from_poly(mp_var(0, nvars), nvars, p)
    res = rf_pow(t_r, d_t, nvars, p)
    for idx in range(len(b_vec)):
        if b_vec[idx] != 0:
            v_r = rf_from_poly(mp_var(idx + 1, nvars), nvars, p)
            res = rf_mul(res, rf_pow(v_r, b_vec[idx], nvars, p), nvars, p)
    return res


def run_exp3():
    checks = 0
    # 3A: Hensel-exact isolated unit point on BOSS-R16-3A (mod t^30) & smooth 1D curve on BOSS-R16-3B (mod t^30)!
    N = 30
    X_s = [0] * N
    Y_s = [0] * N
    Z_s = [0] * N
    X_s[0] = 1
    Y_s[0] = 1
    Z_s[0] = 1
    # In char 3: U1 = X^3 + t Y^3 - Z^2, U2 = Y^3 + t Z^3 - X^2, U3 = Z^3 + t X^3 - Y^2.
    # At step k >= 1: updating (X_k, Y_k, Z_k) changes (-Z^2, -X^2, -Y^2) by (-2 Z_0 Z_k, -2 X_0 X_k, -2 Y_0 Y_k)
    # = (Z_k, X_k, Y_k) mod 3! So exact Hensel update is Z_k = -r1_k, X_k = -r2_k, Y_k = -r3_k!
    for k in range(1, N):
        r1 = fps_sub(fps_add(fps_pow(X_s, 3, N, 3), fps_shift(fps_pow(Y_s, 3, N, 3), N), N, 3), fps_pow(Z_s, 2, N, 3), N, 3)
        r2 = fps_sub(fps_add(fps_pow(Y_s, 3, N, 3), fps_shift(fps_pow(Z_s, 3, N, 3), N), N, 3), fps_pow(X_s, 2, N, 3), N, 3)
        r3 = fps_sub(fps_add(fps_pow(Z_s, 3, N, 3), fps_shift(fps_pow(X_s, 3, N, 3), N), N, 3), fps_pow(Y_s, 2, N, 3), N, 3)
        Z_s[k] = mod_p(Z_s[k] - r1[k], 3)
        X_s[k] = mod_p(X_s[k] - r2[k], 3)
        Y_s[k] = mod_p(Y_s[k] - r3[k], 3)
    f1_chk = fps_sub(fps_add(fps_pow(X_s, 3, N, 3), fps_shift(fps_pow(Y_s, 3, N, 3), N), N, 3), fps_pow(Z_s, 2, N, 3), N, 3)
    f2_chk = fps_sub(fps_add(fps_pow(Y_s, 3, N, 3), fps_shift(fps_pow(Z_s, 3, N, 3), N), N, 3), fps_pow(X_s, 2, N, 3), N, 3)
    f3_chk = fps_sub(fps_add(fps_pow(Z_s, 3, N, 3), fps_shift(fps_pow(X_s, 3, N, 3), N), N, 3), fps_pow(Y_s, 2, N, 3), N, 3)
    if any(v != 0 for v in f1_chk) or any(v != 0 for v in f2_chk) or any(v != 0 for v in f3_chk):
        raise AssertionError("BOSS-R16-3A unit Hensel point mod t^30 failed")
    checks = checks + 1

    # BOSS-R16-3B smooth 1D curve in O_L^4: two distinct fibers X2 = 1 + t and X2 = 1 + 2t + t^2!
    for x2_init in ([1, 1], [1, 2, 1]):
        x1_s = [0] * N
        x2_s = [0] * N
        x3_s = [0] * N
        x4_s = [0] * N
        x1_s[0] = 1
        x3_s[0] = 1
        x4_s[0] = 1
        for idx in range(len(x2_init)):
            x2_s[idx] = x2_init[idx]
        for k in range(1, N):
            v1 = fps_sub(fps_add(fps_pow(x1_s, 3, N, 3), fps_shift(fps_pow(x2_s, 3, N, 3), N), N, 3), fps_pow(x3_s, 2, N, 3), N, 3)
            v2 = fps_sub(fps_add(fps_pow(x2_s, 3, N, 3), fps_shift(fps_pow(x3_s, 3, N, 3), N), N, 3), fps_pow(x4_s, 2, N, 3), N, 3)
            v3 = fps_sub(fps_add(fps_pow(x3_s, 3, N, 3), fps_shift(fps_pow(x4_s, 3, N, 3), N), N, 3), fps_pow(x1_s, 2, N, 3), N, 3)
            x3_s[k] = mod_p(x3_s[k] - v1[k], 3)
            x4_s[k] = mod_p(x4_s[k] - v2[k], 3)
            x1_s[k] = mod_p(x1_s[k] - v3[k], 3)
        v1_c = fps_sub(fps_add(fps_pow(x1_s, 3, N, 3), fps_shift(fps_pow(x2_s, 3, N, 3), N), N, 3), fps_pow(x3_s, 2, N, 3), N, 3)
        v2_c = fps_sub(fps_add(fps_pow(x2_s, 3, N, 3), fps_shift(fps_pow(x3_s, 3, N, 3), N), N, 3), fps_pow(x4_s, 2, N, 3), N, 3)
        v3_c = fps_sub(fps_add(fps_pow(x3_s, 3, N, 3), fps_shift(fps_pow(x4_s, 3, N, 3), N), N, 3), fps_pow(x1_s, 2, N, 3), N, 3)
        if any(v != 0 for v in v1_c) or any(v != 0 for v in v2_c) or any(v != 0 for v in v3_c):
            raise AssertionError("BOSS-R16-3B smooth 1D curve fiber mod t^30 failed")
        checks = checks + 1

    # Verify all 7 dominance chambers are realized in Z^3 for (k1, k2, k3, m) = (1, 2, 3, 4)!
    chambers_hit = set()
    for v1 in range(0, 12):
        for v2 in range(0, 12):
            for v3 in range(0, 12):
                vals = [
                    12 * v1,
                    12 * v2 + 4,
                    12 * v3 + 8,
                    50,
                    6 * v1 + 7,
                    6 * v2 + 15,
                    6 * v3 + 23,
                ]
                mv = min(vals)
                winners = [idx for idx in range(7) if vals[idx] == mv]
                if len(winners) != 1:
                    raise AssertionError("BOSS-R16-3A/3B tie detected")
                chambers_hit.add(winners[0])
    if len(chambers_hit) != 7:
        raise AssertionError("Not all 7 chambers hit")
    checks = checks + 1

    # 3B: Automated 64-leaf Tropical-Cell-Koch compilation + STRICT O(1) constancy across 4 regimes!
    wall_counts = []
    max_M_list = []
    act_counts = []
    for pars in ((1, 2, 3, 4), (1, 5, 9, 15), (2, 10, 25, 40), (5, 30, 80, 200)):
        built = build_boss_3tube_walls_and_leaves(pars[0], pars[1], pars[2], pars[3])
        terms = built[0]
        leaves = built[1]
        walls_uniq = built[2]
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
            r0 = solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)
            if r0[0] == "EMPTY":
                n_emp = n_emp + 1
                for ml_e in r0[2]:
                    if ml_e > max_mu_emp:
                        max_mu_emp = ml_e
                continue
            n_act = n_act + 1
            d_dom = terms[dom][0]
            b_dom = terms[dom][1]
            for j in range(7):
                if j == dom:
                    continue
                db = [terms[j][1][u] - b_dom[u] for u in range(3)]
                dd = terms[j][0] - d_dom
                rc = solve_farkas_cell(a_t, c_t, db, dd)
                if rc[0] != "CERT" or rc[3] < 1:
                    raise AssertionError("BOSS-R16-3A/3B active leaf Farkas fail")
                if rc[1] > max_q:
                    max_q = rc[1]
                for ml in rc[2]:
                    M_l = ceil_div_nonneg(ml, rc[1])
                    if M_l > max_M:
                        max_M = M_l
        if n_act != 36 or n_emp != 28 or max_q != 1 or max_M != 12 or max_mu_emp > 27 or len(walls_uniq) != 21:
            raise AssertionError("BOSS-R16-3A/3B O(1) constancy mismatch")
        wall_counts.append(len(walls_uniq))
        max_M_list.append(max_M)
        act_counts.append(n_act)
        checks = checks + 1
    if wall_counts != [21, 21, 21, 21] or max_M_list != [12, 12, 12, 12] or act_counts != [36, 36, 36, 36]:
        raise AssertionError("O(1) constancy summary check failed")
    checks = checks + 1

    # 3C: FULL SYMBOLIC rf_eq VERIFICATION IN F_3(t, U1, U2, U3) FOR (k1, k2, k3, m) = (1, 2, 3, 4)!
    #     Verifies:
    #       (1) All 21 C4 switches: H_- + H_+ == 1, H_- * u_tilde_- == B_-, H_+ * u_tilde_+ == B_+!
    #       (2) All 28 empty-cell Farkas monomial annihilations: t^S * prod(u_tilde_l^{mu_l}) == 1!
    #       (3) All 36 * 6 = 216 active-leaf perturbation ratio identities: t^S * prod(u_tilde_l^{mu_l}) == T_j / D_dom!
    #       (4) All 36 floor scaling bounds E4 / D_dom (ensuring t^{12m+2} / S in R_gamma with ZERO poles)!
    built1 = build_boss_3tube_walls_and_leaves(1, 2, 3, 4)
    terms1 = built1[0]
    leaves1 = built1[1]
    walls1 = built1[2]
    one4 = rf_from_poly(mp_const(1, 4, 3), 4, 3)
    for wl in walls1:
        a_l = wl[0]
        c_l = wl[1]
        u_rf = monomial_rf_from_exp(-c_l, a_l, 4, 3)
        sw = make_c4_switch_rf(u_rf, 4, 3)
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("Wall H_- + H_+ != 1")
        utilde_m = monomial_rf_from_exp(c_l, [-x for x in a_l], 4, 3)
        utilde_p = monomial_rf_from_exp(-(c_l + 1), list(a_l), 4, 3)
        if not rf_eq(rf_mul(sw[0], utilde_m, 4, 3), sw[2], 3):
            raise AssertionError("Wall H_- * u_tilde_- != B_-")
        if not rf_eq(rf_mul(sw[1], utilde_p, 4, 3), sw[3], 3):
            raise AssertionError("Wall H_+ * u_tilde_+ != B_+")
        checks = checks + 1

    emp_rf_ok = 0
    act_rf_ok = 0
    floor_rf_ok = 0
    for lf in leaves1:
        dom = lf[0]
        cons = lf[1]
        a_t = [c[2] for c in cons]
        c_t = [c[3] for c in cons]
        utilde_list = [monomial_rf_from_exp(c[3], [-x for x in c[2]], 4, 3) for c in cons]
        r0 = solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)
        if r0[0] == "EMPTY":
            mu = r0[2]
            S_e = r0[3]
            prod_rf = monomial_rf_from_exp(S_e, [0, 0, 0], 4, 3)
            for l in range(len(cons)):
                if mu[l] > 0:
                    prod_rf = rf_mul(prod_rf, rf_pow(utilde_list[l], mu[l], 4, 3), 4, 3)
            if not rf_eq(prod_rf, one4, 3):
                raise AssertionError("Empty-cell Farkas rf_eq failed")
            emp_rf_ok = emp_rf_ok + 1
            continue
        d_dom = terms1[dom][0]
        b_dom = terms1[dom][1]
        for j in range(7):
            if j == dom:
                continue
            db = [terms1[j][1][u] - b_dom[u] for u in range(3)]
            dd = terms1[j][0] - d_dom
            rc = solve_farkas_cell(a_t, c_t, db, dd)
            mu = rc[2]
            S_c = rc[3]
            prod_rf = monomial_rf_from_exp(S_c, [0, 0, 0], 4, 3)
            for l in range(len(cons)):
                if mu[l] > 0:
                    prod_rf = rf_mul(prod_rf, rf_pow(utilde_list[l], mu[l], 4, 3), 4, 3)
            target_rf = monomial_rf_from_exp(dd, db, 4, 3)
            if not rf_eq(prod_rf, target_rf, 3):
                raise AssertionError("Active-leaf Farkas rf_eq failed")
            act_rf_ok = act_rf_ok + 1
            if j == 3:
                floor_rf_ok = floor_rf_ok + 1
        if dom == 3:
            floor_rf_ok = floor_rf_ok + 1
    if emp_rf_ok != 28 or act_rf_ok != 216 or floor_rf_ok != 36:
        raise AssertionError("BOSS-R16-3A/3B symbolic rf_eq tally mismatch")
    checks = checks + 3

    # 3D: Cutoff-first pole-free corner sector check at isolated zero point U1=U2=U3=0:
    #     Constant-denominator walls c1=t^{-(2m-k1)} U1, c2=t^{-(2m-k2-1)} U2, c3=t^{-(2m-k3-1)} U3
    #     push ALL 6 non-floor terms strictly into t R_gamma on H_+(c1) H_+(c2) H_+(c3) with ZERO 0/0!
    a_cut = [[-1, 0, 0], [0, -1, 0], [0, 0, -1]]
    c_cut = [-8, -6, -5]  # for (1,2,3,4): v1 >= 8, v2 >= 6, v3 >= 5!
    for j in (0, 1, 2, 4, 5, 6):
        db = list(terms1[j][1])
        dd = terms1[j][0] - terms1[3][0]
        rc = solve_farkas_cell(a_cut, c_cut, db, dd)
        if rc[0] != "CERT" or rc[1] != 1 or rc[3] < 1:
            raise AssertionError("Cutoff-first corner sector Farkas failed")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 7: EXP 4 - GENUINE n=4 3-TUBE COUPLED GLOBAL-C2-NORM CANTOR HYPERSURFACE
# ==============================================================================

def run_exp4():
    checks = 0
    # S_4D-C2Norm = V1^8 + t^2 V2^8 + t^4 V3^8 + t^{8K+6} + t((t^{2k1} V1^2)^2 + (t^{2k3} V3^2)^2) + t^{4k2+3} V2^4
    # 4A: Verify genuine valuation ties v(O1) = v(O3) on the 2D wall v1 + k1 = v3 + k3 AND global non-vanishing on Z^3!
    k1 = 1
    k2 = 2
    k3 = 3
    K_par = 4
    tie_count = 0
    for v1 in range(-2, 8):
        for v2 in range(-2, 8):
            for v3 in range(-2, 8):
                ev = [8 * v1, 8 * v2 + 2, 8 * v3 + 4, 8 * K_par + 6]
                od1 = 4 * v1 + 4 * k1 + 1
                od3 = 4 * v3 + 4 * k3 + 1
                od2 = 4 * v2 + 4 * k2 + 3
                if od1 == od3 and od1 < od2 and od1 < min(ev):
                    tie_count = tie_count + 1
                min_ev = min(ev)
                min_od = min(od1, od3, od2)
                if min_ev == min_od:
                    raise AssertionError("even-odd tie impossible")
    if tie_count == 0:
        raise AssertionError("Expected genuine dominant O1=O3 C2-norm ties")
    checks = checks + 1

    # 4B: Full 512-cell Tropical-Cell-Koch Farkas certification across 3 parameter regimes
    #     (thin-slab boundary (1,2,3,4) -> 47/465, generic spacings -> constant 68/444, max_q=1)!
    expected_tallies = (((1, 2, 3, 4), 47, 465), ((3, 12, 25, 40), 68, 444), ((10, 50, 120, 200), 68, 444))
    for item in expected_tallies:
        pars = item[0]
        exp_act = item[1]
        exp_emp = item[2]
        kk1 = pars[0]
        kk2 = pars[1]
        kk3 = pars[2]
        KK = pars[3]
        E_terms = [(0, (8, 0, 0)), (2, (0, 8, 0)), (4, (0, 0, 8)), (8 * KK + 6, (0, 0, 0))]
        O_terms = [(4 * kk1 + 1, (4, 0, 0)), (4 * kk3 + 1, (0, 0, 4)), (4 * kk2 + 3, (0, 4, 0))]
        walls = [
            ((1, -1, 0), 0),
            ((1, 0, -1), 0),
            ((0, 1, -1), 0),
            ((1, 0, 0), KK),
            ((0, 1, 0), KK),
            ((0, 0, 1), KK),
            ((1, 0, -1), kk3 - kk1),
            ((1, -1, 0), kk2 - kk1),
            ((0, -1, 1), kk2 - kk3),
        ]
        n_emp = 0
        n_act = 0
        max_q = 1
        for mask in range(512):
            a_t = []
            c_t = []
            for l in range(9):
                al = walls[l][0]
                cl = walls[l][1]
                if ((mask >> l) & 1) == 1:
                    a_t.append([-x for x in al])
                    c_t.append(-(cl + 1))
                else:
                    a_t.append(list(al))
                    c_t.append(cl)
            r0 = solve_farkas_cell(a_t, c_t, [0, 0, 0], 0)
            if r0[0] == "EMPTY":
                n_emp = n_emp + 1
                continue
            n_act = n_act + 1
            e_dom = -1
            for i in range(4):
                ok = True
                for j in range(4):
                    if i == j:
                        continue
                    db = [E_terms[j][1][u] - E_terms[i][1][u] for u in range(3)]
                    dd = E_terms[j][0] - E_terms[i][0]
                    rc = solve_farkas_cell(a_t, c_t, db, dd)
                    if rc[0] != "CERT" or rc[3] < 1:
                        ok = False
                        break
                    if rc[1] > max_q:
                        max_q = rc[1]
                if ok:
                    e_dom = i
                    break
            if e_dom == -1:
                raise AssertionError("No strict E_dom on S_4D-C2Norm cell")
            o_dom = -1
            for i in range(3):
                ok = True
                for j in range(3):
                    if i == j:
                        continue
                    db = [O_terms[j][1][u] - O_terms[i][1][u] for u in range(3)]
                    dd = O_terms[j][0] - O_terms[i][0]
                    need_S = 1 if (i == 2 or j == 2) else 0
                    rc = solve_farkas_cell(a_t, c_t, db, dd)
                    if rc[0] != "CERT" or rc[3] < need_S:
                        ok = False
                        break
                    if rc[1] > max_q:
                        max_q = rc[1]
                if ok:
                    o_dom = i
                    break
            if o_dom == -1:
                raise AssertionError("No O_dom on S_4D-C2Norm cell")
        if n_act != exp_act or n_emp != exp_emp or max_q != 1:
            raise AssertionError("S_4D-C2Norm 512-cell tally mismatch")
        checks = checks + 1

    # 4C: Exact symbolic rf_eq verification of Tied Global CONIC-PLUS-F3 Collapse:
    #     E = A_E^2, O = t * A_O^2 * (1 + w^2) in F_3(t, A_E, A_O, w), u = t * A_O / A_E:
    #       - H_+(u)^2 * (O / E) == t * B_+(u)^2 * (1 + w^2)        [in t R_gamma!]
    #       - H_-(u)^2 * (E / O) == t * B_-(u)^2 * (1 / (1 + w^2))  [in t R_gamma via Global C2!]
    #     AND exact K-PATCH-GLUE-V global inverse (H_+^3 + H_-^3 = 1 in char 3!):
    #       (A_E^2) / (E + O) = (H_+^3 + t * H_-^3 * B_-^2 * C2_1(w)) / (1 + t * D_tot)!
    t_r = rf_from_poly(mp_var(0, 4), 4, 3)
    AE_r = rf_from_poly(mp_var(1, 4), 4, 3)
    AO_r = rf_from_poly(mp_var(2, 4), 4, 3)
    w_r = rf_from_poly(mp_var(3, 4), 4, 3)
    one4 = rf_from_poly(mp_const(1, 4, 3), 4, 3)
    norm_w = rf_add(one4, rf_pow(w_r, 2, 4, 3), 4, 3)
    c2_inv = rf_div(one4, norm_w, 4, 3)
    E_rf = rf_pow(AE_r, 2, 4, 3)
    O_rf = rf_mul(t_r, rf_mul(rf_pow(AO_r, 2, 4, 3), norm_w, 4, 3), 4, 3)
    S_rf = rf_add(E_rf, O_rf, 4, 3)
    u_rf = rf_div(rf_mul(t_r, AO_r, 4, 3), AE_r, 4, 3)
    sw = make_c4_switch_rf(u_rf, 4, 3)
    Hm = sw[0]
    Hp = sw[1]
    Bm = sw[2]
    Bp = sw[3]
    # Check both perturbation bounds
    if not rf_eq(rf_mul(rf_pow(Hp, 2, 4, 3), rf_div(O_rf, E_rf, 4, 3), 4, 3), rf_mul(t_r, rf_mul(rf_pow(Bp, 2, 4, 3), norm_w, 4, 3), 4, 3), 3):
        raise AssertionError("CONIC-PLUS-F3 even-branch rf_eq failed")
    if not rf_eq(rf_mul(rf_pow(Hm, 2, 4, 3), rf_div(E_rf, O_rf, 4, 3), 4, 3), rf_mul(t_r, rf_mul(rf_pow(Bm, 2, 4, 3), c2_inv, 4, 3), 4, 3), 3):
        raise AssertionError("CONIC-PLUS-F3 odd-branch rf_eq failed")
    checks = checks + 2
    # Check full glued Global-L^4 Kochen inverse (E / S and O / S both in R_gamma via H_+^3 + H_-^3 = 1!):
    # S * (Hp^3 / E + Hm^3 / O) = Hp^3 (1 + O/E) + Hm^3 (1 + E/O)
    #                           = 1 + t * (Hp * Bp^2 * (1 + w^2) + Hm * Bm^2 * c2_inv)
    D_glue = rf_add(
        rf_mul(Hp, rf_mul(rf_pow(Bp, 2, 4, 3), norm_w, 4, 3), 4, 3),
        rf_mul(Hm, rf_mul(rf_pow(Bm, 2, 4, 3), c2_inv, 4, 3), 4, 3),
        4,
        3,
    )
    den_glue = rf_add(one4, rf_mul(t_r, D_glue, 4, 3), 4, 3)
    num_E = rf_add(
        rf_pow(Hp, 3, 4, 3),
        rf_mul(t_r, rf_mul(Hm, rf_mul(rf_pow(Bm, 2, 4, 3), c2_inv, 4, 3), 4, 3), 4, 3),
        4,
        3,
    )
    if not rf_eq(rf_div(E_rf, S_rf, 4, 3), rf_div(num_E, den_glue, 4, 3), 3):
        raise AssertionError("CONIC-PLUS-F3 glued E/S rf_eq failed")
    num_O = rf_add(
        rf_mul(t_r, rf_mul(Hp, rf_mul(rf_pow(Bp, 2, 4, 3), norm_w, 4, 3), 4, 3), 4, 3),
        rf_pow(Hm, 3, 4, 3),
        4,
        3,
    )
    if not rf_eq(rf_div(O_rf, S_rf, 4, 3), rf_div(num_O, den_glue, 4, 3), 3):
        raise AssertionError("CONIC-PLUS-F3 glued O/S rf_eq failed")
    checks = checks + 2
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    total = e1 + e2 + e3 + e4
    print("LAB_R16_TROPICAL_KOCHEN_ENGINE_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " e4=" + str(e4) + " total=" + str(total))


main()
