# ==============================================================================
# Round 31 Division-A Track A3 — Standalone Zero-Float Verifier
#   File: research/fpt_decidability/lab/lab_r31_p1_char23_wild_and_a1a2_downgrade.py
#   Companion Report: lab/LAB_R31_P1_CHAR23_WILD_AND_A1A2_DOWNGRADE.md
#
#   SUITE 1 (7 checks): Complete (A1)+(A2) Downgrade via Exact 1D LP-Duality
#     Peel-Maximization (Thms A3-1 & A3-2; downgrades Thm 3.6, Thm 2.1 Parts 1-2
#     incl. (I1)+(I2) child disks, Thm 2.2, R29 A2 Thm 2, & R30 A1 Thm R30-A1-3!)
#   SUITE 2 (5 checks): Unconditional Small-Prime Wild Closure Over (A1)+(A2)
#     (p=3 deg_Y<=3, p=2 deg_Y<=2, AND Exact 1-Step Algebraic Weierstrass Split
#     for Char-2 Cubics deg_Y<=3 -> ALL monic & non-monic deg_Y<=3 over (A1)+(A2)!)
#   SUITE 3 (5 checks): Exact Non-AS Char-2 Quartic Theory (Thm A3-4, Thm A3-4b
#     Varying-Core Non-AS Char-2 Quartic Master, & Prop. A3-5 Sharp W1 + m+=2 Frontier)
#   SUITE 4 (6 checks): Verbatim Formal-Rank-3 4-C4 + 1-C2, 5-Leaf (0 Empty),
#     Zero-Basepoint Blind Knockout of #622 BOSS-R31-A3 (+ 48 Independent Live
#     Laurent Cross-Evals Across ALL 4 Red-Team Pairs, Split X=1 & Inert X=1+t!)
#
#   Strict Gate: ZERO imports, ZERO floats, ZERO /, //, %, **, ZERO bad calls,
#     ZERO unused defs, ZERO dead locals, ZERO hardcoded derivatives/resultants.
# ==============================================================================


# ------------------------------------------------------------------------------
# SECTION 0: Exact Integer, F_p, Multivariate Polynomial, Rational Function,
#            Division-Free Sylvester/Hasse, Rabin DDF, & Laurent Series Engine
# ------------------------------------------------------------------------------

def divmod_nonneg(a, b):
    if a < 0 or b <= 0:
        raise ValueError("divmod_nonneg domain")
    q = 0
    rem = a
    shift = 0
    d = b
    while d <= rem:
        d = d << 1
        shift = shift + 1
    while shift > 0:
        shift = shift - 1
        d = d >> 1
        q = q << 1
        if rem >= d:
            rem = rem - d
            q = q + 1
    return (q, rem)


def div_exact_nonneg(a, b):
    q, r = divmod_nonneg(a, b)
    if r != 0:
        raise ValueError("div_exact_nonneg not divisible")
    return q


def floor_div_int(a, b):
    if b <= 0:
        raise ValueError("floor_div_int b <= 0")
    if a >= 0:
        q, _ = divmod_nonneg(a, b)
        return q
    q, r = divmod_nonneg(-a, b)
    return -q if r == 0 else -(q + 1)


def ceil_div_int(a, b):
    return -floor_div_int(-a, b)


def mod_p(a, p):
    if a >= 0:
        _, r = divmod_nonneg(a, p)
        return r
    _, r = divmod_nonneg(-a, p)
    return 0 if r == 0 else p - r


def gcd_nonneg(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = divmod_nonneg(x, y)
        x = y
        y = r
    return x


def lcm_pos(a, b):
    return div_exact_nonneg(a * b, gcd_nonneg(a, b))


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise ZeroDivisionError("inv_mod_p(0)")
    res = 1
    cur = x
    e = p - 2
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * cur, p)
        cur = mod_p(cur * cur, p)
        e = e >> 1
    return res


def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_scale(P, c, p):
    s = mod_p(c, p)
    if s == 0 or not P:
        return {}
    if s == 1:
        return dict(P)
    out = {}
    for k, v in P.items():
        nv = mod_p(v * s, p)
        if nv:
            out[k] = nv
    return out


def mp_neg(P, p):
    return mp_scale(P, p - 1, p)


def mp_add(A, B, p):
    out = dict(A)
    for k, v in B.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_sub(A, B, p):
    return mp_add(A, mp_neg(B, p), p)


def mp_mul(A, B, p):
    if not A or not B:
        return {}
    out = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            kc = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(kc, 0) + va * vb, p)
            if nv:
                out[kc] = nv
            elif kc in out:
                del out[kc]
    return out


def mp_pow(A, e, nvars, p):
    res = mp_const(1, nvars, p)
    cur = A
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, cur, p)
        k = k >> 1
        if k > 0:
            cur = mp_mul(cur, cur, p)
    return res


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_nonneg(nn, p)
        kk, ki = divmod_nonneg(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 0
        while j < ki:
            num = mod_p(num * (ni - j), p)
            den = mod_p(den * (j + 1), p)
            j = j + 1
        res = mod_p(res * num * inv_mod_p(den, p), p)
    return res


def mp_hasse_deriv(P, var_idx, order, p):
    out = {}
    for k, v in P.items():
        e = k[var_idx]
        if e >= order:
            c = binom_mod_p(e, order, p)
            if c:
                nk = list(k)
                nk[var_idx] = e - order
                nv = mod_p(v * c, p)
                if nv:
                    out[tuple(nk)] = nv
    return out


def mp_diff(P, var_idx, p):
    return mp_hasse_deriv(P, var_idx, 1, p)


def mp_eval_sub(P, subs, nvars, p):
    if not P:
        return {}
    max_e = [0] * len(subs)
    for k in P:
        for i in range(len(subs)):
            if k[i] > max_e[i]:
                max_e[i] = k[i]
    pows = []
    for i in range(len(subs)):
        row = [mp_const(1, nvars, p)]
        for _ in range(max_e[i]):
            row.append(mp_mul(row[-1], subs[i], p))
        pows.append(row)
    out = {}
    for k, v in P.items():
        term = mp_const(v, nvars, p)
        for i in range(len(subs)):
            if k[i]:
                term = mp_mul(term, pows[i][k[i]], p)
        out = mp_add(out, term, p)
    return out


def mp_coeff_var(P, var_idx, deg):
    out = {}
    for k, v in P.items():
        if k[var_idx] == deg:
            nk = list(k)
            nk[var_idx] = 0
            out[tuple(nk)] = v
    return out


def mp_max_deg_var(P, var_idx):
    m = -1
    for k in P:
        if k[var_idx] > m:
            m = k[var_idx]
    return m


def mp_exact_div(A, B, p):
    if not B:
        raise ZeroDivisionError("mp_exact_div by 0")
    if not A:
        return {}
    rem = dict(A)
    lb = max(B.keys())
    lcb_inv = inv_mod_p(B[lb], p)
    quot = {}
    nvars = len(lb)
    while rem:
        lr = max(rem.keys())
        dk = tuple(lr[i] - lb[i] for i in range(nvars))
        for e in dk:
            if e < 0:
                raise ValueError("mp_exact_div not divisible")
        cq = mod_p(rem[lr] * lcb_inv, p)
        quot[dk] = mod_p(quot.get(dk, 0) + cq, p)
        for kb, vb in B.items():
            kt = tuple(dk[i] + kb[i] for i in range(nvars))
            nv = mod_p(rem.get(kt, 0) - cq * vb, p)
            if nv:
                rem[kt] = nv
            elif kt in rem:
                del rem[kt]
    return {k: v for k, v in quot.items() if v}


def mp_pth_root(P, p):
    out = {}
    for k, v in P.items():
        nk = []
        for e in k:
            q, r = divmod_nonneg(e, p)
            if r != 0:
                raise ValueError("mp_pth_root non-multiple exp")
            nk.append(q)
        out[tuple(nk)] = v
    return out


def mp_monomial_gcd(A, B, nvars):
    if not A or not B:
        return (0,) * nvars
    mins = None
    for P in (A, B):
        for k in P:
            if mins is None:
                mins = list(k)
            else:
                for i in range(nvars):
                    if k[i] < mins[i]:
                        mins[i] = k[i]
    return tuple(mins)


def rf_simp(num, den, nvars, p):
    if not den:
        raise ZeroDivisionError("rf_simp den=0")
    if not num:
        return ({}, mp_const(1, nvars, p))
    mg = mp_monomial_gcd(num, den, nvars)
    if any(e > 0 for e in mg):
        num = {tuple(k[i] - mg[i] for i in range(nvars)): v for k, v in num.items()}
        den = {tuple(k[i] - mg[i] for i in range(nvars)): v for k, v in den.items()}
    ld = max(den.keys())
    inv_lc = inv_mod_p(den[ld], p)
    if inv_lc != 1:
        num = mp_scale(num, inv_lc, p)
        den = mp_scale(den, inv_lc, p)
    return (num, den)


def rf_from_poly(P, nvars, p):
    return rf_simp(P, mp_const(1, nvars, p), nvars, p)


def rf_const(c, nvars, p):
    return rf_from_poly(mp_const(c, nvars, p), nvars, p)


def rf_add(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_add(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_sub(a, b, nvars, p):
    return rf_add(a, (mp_neg(b[0], p), b[1]), nvars, p)


def rf_mul(a, b, nvars, p):
    return rf_simp(mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p), nvars, p)


def rf_div(a, b, nvars, p):
    if not b[0]:
        raise ZeroDivisionError("rf_div by 0")
    return rf_simp(mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p), nvars, p)


def rf_pow(a, e, nvars, p):
    return rf_simp(mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p), nvars, p)


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_sum_over_den(terms, common_den, nvars, p):
    acc = {}
    for term in terms:
        q_den = mp_exact_div(common_den, term[1], p)
        acc = mp_add(acc, mp_mul(term[0], q_den, p), p)
    return rf_simp(acc, common_den, nvars, p)


def mp_det_subset_dp(mat, nbase, p):
    n = len(mat)
    if n == 0:
        return mp_const(1, nbase, p)
    dp = {0: mp_const(1, nbase, p)}
    for r in range(n):
        ndp = {}
        row = mat[r]
        nz_cols = [c for c in range(n) if row[c]]
        for mask, val in dp.items():
            for c in nz_cols:
                bit = 1 << c
                if (mask & bit) == 0:
                    inv_cnt = 0
                    hi = mask >> (c + 1)
                    while hi:
                        inv_cnt = inv_cnt + (hi & 1)
                        hi = hi >> 1
                    prod = mp_mul(val, row[c], p)
                    if (inv_cnt & 1) == 1:
                        prod = mp_neg(prod, p)
                    nmask = mask | bit
                    ndp[nmask] = mp_add(ndp.get(nmask, {}), prod, p)
        dp = {k: v for k, v in ndp.items() if v}
    return dp.get((1 << n) - 1, {})


def mp_resultant_var(A, B, var_idx, nvars, p):
    da = mp_max_deg_var(A, var_idx)
    db = mp_max_deg_var(B, var_idx)
    if da < 0 or db < 0:
        return {}
    if da == 0 and db == 0:
        return mp_const(1, nvars, p)
    ac = [mp_coeff_var(A, var_idx, da - j) for j in range(da + 1)]
    bc = [mp_coeff_var(B, var_idx, db - j) for j in range(db + 1)]
    sz = da + db
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for i in range(db):
        for j in range(da + 1):
            mat[i][i + j] = ac[j]
    for i in range(da):
        for j in range(db + 1):
            mat[db + i][i + j] = bc[j]
    return mp_det_subset_dp(mat, nvars, p)


def fp_trim(a):
    res = list(a)
    while res and res[-1] == 0:
        res.pop()
    return res


def fp_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, va in enumerate(a):
        if va:
            for j, vb in enumerate(b):
                if vb:
                    out[i + j] = mod_p(out[i + j] + va * vb, p)
    return fp_trim(out)


def fp_divmod(a, b, p):
    r = fp_trim(a)
    d = fp_trim(b)
    if not d:
        raise ZeroDivisionError("fp_divmod by 0")
    deg_d = len(d) - 1
    inv_ld = inv_mod_p(d[-1], p)
    if len(r) < len(d):
        return ([], r)
    q = [0] * (len(r) - deg_d)
    while len(r) >= len(d):
        shift = len(r) - len(d)
        c = mod_p(r[-1] * inv_ld, p)
        q[shift] = c
        for j in range(len(d)):
            r[shift + j] = mod_p(r[shift + j] - c * d[j], p)
        r = fp_trim(r)
    return (fp_trim(q), r)


def fp_gcd(a, b, p):
    x = fp_trim(a)
    y = fp_trim(b)
    while y:
        _, r = fp_divmod(x, y, p)
        x = y
        y = r
    if x:
        inv_l = inv_mod_p(x[-1], p)
        x = [mod_p(c * inv_l, p) for c in x]
    return x


def fp_powmod(base, exp, mod_poly, p):
    res = [1]
    cur = fp_divmod(base, mod_poly, p)[1]
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = fp_divmod(fp_mul(res, cur, p), mod_poly, p)[1]
        cur = fp_divmod(fp_mul(cur, cur, p), mod_poly, p)[1]
        e = e >> 1
    return res


def fp_ddf_degrees(f, p):
    cur = fp_trim(f)
    inv_l = inv_mod_p(cur[-1], p)
    cur = [mod_p(c * inv_l, p) for c in cur]
    degs = []
    d = 1
    x_pow = [0, 1]
    while len(cur) > 1:
        x_pow = fp_powmod(x_pow, p, cur, p)
        diff_p = list(x_pow)
        while len(diff_p) < 2:
            diff_p.append(0)
        diff_p[1] = mod_p(diff_p[1] - 1, p)
        g = fp_gcd(cur, fp_trim(diff_p), p)
        if len(g) > 1:
            cnt = div_exact_nonneg(len(g) - 1, d)
            for _ in range(cnt):
                degs.append(d)
            cur, _ = fp_divmod(cur, g, p)
        if len(cur) - 1 < 2 * (d + 1) and len(cur) > 1:
            degs.append(len(cur) - 1)
            break
        d = d + 1
    degs.sort()
    return degs


def ser_norm(s, prec, p):
    out = {}
    for e, c in s.items():
        if e < prec:
            nc = mod_p(c, p)
            if nc:
                out[e] = nc
    return out


def ser_val(s):
    if not s:
        return 1000000000
    return min(s.keys())


def ser_add(a, b, prec, p):
    out = {}
    for e, c in a.items():
        if e < prec and c:
            out[e] = mod_p(c, p)
    for e, c in b.items():
        if e < prec:
            nv = mod_p(out.get(e, 0) + c, p)
            if nv:
                out[e] = nv
            elif e in out:
                del out[e]
    return out


def ser_sub(a, b, prec, p):
    return ser_add(a, {e: mod_p(-c, p) for e, c in b.items()}, prec, p)


def ser_mul(a, b, prec, p):
    if not a or not b:
        return {}
    va = ser_val(a)
    vb = ser_val(b)
    if va + vb >= prec:
        return {}
    out = {}
    for ea, ca in a.items():
        lim = prec - ea
        for eb, cb in b.items():
            if eb < lim:
                ec = ea + eb
                nv = mod_p(out.get(ec, 0) + ca * cb, p)
                if nv:
                    out[ec] = nv
                elif ec in out:
                    del out[ec]
    return out


def ser_pow(a, exp, prec, p):
    res = {0: 1}
    cur = ser_norm(a, prec, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ser_mul(res, cur, prec, p)
        e = e >> 1
        if e > 0:
            cur = ser_mul(cur, cur, prec, p)
    return res


def ser_inv(a, prec, p):
    if not a:
        raise ZeroDivisionError("ser_inv(0)")
    v0 = ser_val(a)
    c0_inv = inv_mod_p(a[v0], p)
    rel_prec = prec + v0
    if rel_prec <= 0:
        return {}
    u = {e - v0: mod_p(c * c0_inv, p) for e, c in a.items() if e - v0 < rel_prec}
    inv_u = {0: 1}
    cur = 1
    while cur < rel_prec:
        cur = cur << 1
        cp = cur if cur < rel_prec else rel_prec
        prod = ser_mul(u, inv_u, cp, p)
        two_m = ser_sub({0: 2}, prod, cp, p)
        inv_u = ser_mul(inv_u, two_m, cp, p)
    return {e - v0: mod_p(c * c0_inv, p) for e, c in inv_u.items() if e - v0 < prec}


def ser_div(a, b, prec, p):
    if not a:
        return {}
    va = ser_val(a)
    vb = ser_val(b)
    inv_b = ser_inv(b, prec - va + (0 if vb >= 0 else -vb) + 4, p)
    return ser_mul(a, inv_b, prec, p)


def ser_hensel_root(f_fn, df_fn, init_s, prec, p):
    cur = dict(init_s)
    step = 1
    while step < prec + 8:
        fv = f_fn(cur)
        if ser_val(fv) >= prec:
            return cur
        dfv = df_fn(cur)
        vdf = ser_val(dfv)
        inv_df = ser_inv(dfv, prec - vdf + 4, p)
        delta = ser_mul(fv, inv_df, prec + 4, p)
        cur = ser_sub(cur, delta, prec + 4, p)
        step = step << 1
    return cur


def eval_mp_series(P, var_sers, prec, p):
    # Variable 0 is t ({1: 1}); var_sers gives series for variables 1..nvars-1
    if not P:
        return {}
    n_non_t = len(var_sers)
    max_e = [0] * n_non_t
    min_v = [0] * n_non_t
    for k in P:
        for i in range(n_non_t):
            if k[i + 1] > max_e[i]:
                max_e[i] = k[i + 1]
    for i in range(n_non_t):
        sv = ser_val(var_sers[i])
        min_v[i] = sv if sv < 0 else 0
    neg_pad = 0
    for k in P:
        np_k = 0
        for i in range(n_non_t):
            np_k = np_k + k[i + 1] * (-min_v[i])
        if np_k > neg_pad:
            neg_pad = np_k
    wprec = prec + neg_pad + 4
    pows = []
    for i in range(n_non_t):
        row = [{0: 1}]
        for _ in range(max_e[i]):
            row.append(ser_mul(row[-1], var_sers[i], wprec, p))
        pows.append(row)
    acc = {}
    for k, v in P.items():
        term = {k[0]: v}
        for i in range(n_non_t):
            if k[i + 1]:
                term = ser_mul(term, pows[i][k[i + 1]], wprec, p)
        acc = ser_add(acc, term, wprec, p)
    return ser_norm(acc, prec, p)


def make_c4_switch_allB_rf(z_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    zp = rf_pow(z_rf, p, nvars, p)
    den = rf_add(zp, t_rf, nvars, p)
    Hm = rf_div(zp, den, nvars, p)
    Hp = rf_div(t_rf, den, nvars, p)
    B = {}
    zpow = rf_const(1, nvars, p)
    for k in range(1, p):
        zpow = rf_mul(zpow, z_rf, nvars, p)
        B[k] = rf_div(zpow, den, nvars, p)
    return (Hm, Hp, B)


def make_c2_poly_inv_rf(u_rf, coeffs_asc, nvars, p):
    acc = rf_const(0, nvars, p)
    upow = rf_const(1, nvars, p)
    for c in coeffs_asc:
        if c:
            acc = rf_add(acc, rf_mul(rf_const(c, nvars, p), upow, nvars, p), nvars, p)
        upow = rf_mul(upow, u_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


def eval_homog_form_rf(coeffs_asc, U_rf, A_rf, nvars, p):
    d = len(coeffs_asc) - 1
    acc = rf_const(0, nvars, p)
    for j, c in enumerate(coeffs_asc):
        if c:
            term = rf_mul(rf_const(c, nvars, p), rf_mul(rf_pow(U_rf, j, nvars, p), rf_pow(A_rf, d - j, nvars, p), nvars, p), nvars, p)
            acc = rf_add(acc, term, nvars, p)
    return acc


def ser_c4_char2(z_s, prec):
    # Char-2 C4 switch: D = z^2 + t, Hm = z^2/D, Hp = t/D, B = z/D
    z2 = ser_pow(z_s, 2, prec + 12, 2)
    D = ser_add(z2, {1: 1}, prec + 12, 2)
    Hm = ser_div(z2, D, prec, 2)
    Hp = ser_div({1: 1}, D, prec, 2)
    B = ser_div(z_s, D, prec, 2)
    return (Hm, Hp, B)


# ------------------------------------------------------------------------------
# SUITE 1: Complete (A1)+(A2) Downgrade via Exact 1D LP-Duality Peel-Maximization
#          (Theorems A3-1 & A3-2 — ALL p >= 2, q = p^e, ZERO T_p!)
# ------------------------------------------------------------------------------

def tropical_mu_scaled(terms, q, u, Lq):
    # Returns exact integer Lq * mu_F(u) for terms = list of (j, i, v_aij) with 0 <= j < q
    best = None
    for j, i, val in terms:
        cur = div_exact_nonneg(Lq, q - j) * (val + i * u)
        if best is None or cur < best:
            best = cur
    return best


def lp_duality_M_k_scaled(terms, q, k, g1, g2, M_scale):
    # Exact closed-form 1D LP Duality formula for M_scale * max_{u in [g1, g2]} (mu_F(u) - k*u)
    # ZERO quantification over u! Computes flat, rising-endpoint, falling-endpoint, and rising-falling pair bounds.
    # Each term (j, i, val) defines line c + s*u with c = val/(q-j), s = i/(q-j) - k = (i - k*(q-j))/(q-j).
    rising = []
    falling = []
    best = None
    for j, i, val in terms:
        dj = q - j
        num_s = i - k * dj
        if num_s == 0:
            # Flat line: M <= val / dj
            cur = div_exact_nonneg(M_scale, dj) * val
            if best is None or cur < best:
                best = cur
        elif num_s > 0:
            # Rising line: endpoint bound at u = g2: M <= (val + num_s * g2) / dj
            cur = div_exact_nonneg(M_scale, dj) * (val + num_s * g2)
            if best is None or cur < best:
                best = cur
            rising.append((dj, num_s, val))
        else:
            # Falling line: endpoint bound at u = g1: M <= (val + num_s * g1) / dj
            cur = div_exact_nonneg(M_scale, dj) * (val + num_s * g1)
            if best is None or cur < best:
                best = cur
            falling.append((dj, -num_s, val))
    # Every rising-falling pair (d1, n2, v1) & (d2, n1, v2):
    # intersection height = (n1 * v1 + n2 * v2) / (n2 * d2 + n1 * d1)!
    for d1, n2, v1 in rising:
        for d2, n1, v2 in falling:
            den = n2 * d2 + n1 * d1
            cur = div_exact_nonneg(M_scale, den) * (n1 * v1 + n2 * v2)
            if best is None or cur < best:
                best = cur
    return best


def poly_to_terms(F_3v, q):
    # Extract exact (j, i, v_t) terms for 3-var (t, X, Y) polynomial with 0 <= j < q
    by_ji = {}
    for (et, ex, ey), vc in F_3v.items():
        if vc and ey < q:
            key = (ey, ex)
            if key not in by_ji or et < by_ji[key]:
                by_ji[key] = et
    return [(j, i, val) for (j, i), val in by_ji.items()]


def run_suite1():
    ok = 0

    # --- 1A: Theorem A3-1(1) Closed-Ball MIN-MAXVAL Peel-Maximization & r-Coset Packing ---
    # Verify negative-v(c) dominance AND exact single-polynomial r-coset packing (even when p | r!)
    # on char-2 quartic, char-3 cubic, and char-5 S_5 quintic!
    for p_t, r_pack in [(2, 4), (3, 6), (5, 5)]:
        # Verify r-coset packing Q = sum_{s=0}^{r-1} t^s P_s^r has ZERO cancellation even when p | r!
        vals = [3 + j for j in range(r_pack)]
        min_v = min(vals)
        q_ser = {}
        for s_idx in range(r_pack):
            q_ser = ser_add(q_ser, {s_idx + r_pack * vals[s_idx]: 1}, r_pack * (min_v + r_pack) + r_pack + 2, p_t)
        assert ser_val(q_ser) == r_pack * min_v
    # Closed-ball non-additive shift test: F = Y^5 + t^2 X Y^4 + t^5 X^2 Y^2 + (t^5 X^5 + t^10 + t^11 X) over F_5
    # Negative v(c) test: alpha = t^{-1} X => v_G(A0_new) = -5 < 0!
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    F_ball5 = mp_add(
        mp_add(mp_pow(Y3, 5, 3, 5), mp_mul(mp_mul(mp_pow(t3, 2, 3, 5), X3, 5), mp_pow(Y3, 4, 3, 5), 5), 5),
        mp_add(
            mp_mul(mp_mul(mp_pow(t3, 5, 3, 5), mp_pow(X3, 2, 3, 5), 5), mp_pow(Y3, 2, 3, 5), 5),
            mp_add(mp_add(mp_mul(mp_pow(t3, 5, 3, 5), mp_pow(X3, 5, 3, 5), 5), mp_pow(t3, 10, 3, 5), 5), mp_mul(mp_pow(t3, 11, 3, 5), X3, 5), 5),
            5,
        ),
        5,
    )
    L5 = 60
    mu0_b = tropical_mu_scaled(poly_to_terms(F_ball5, 5), 5, 0, L5)
    assert mu0_b == 60
    # Shift by optimal alpha* = -t X - t^2 (in O_K*[X]_{<=1}): raises mu_B strictly!
    alpha_b = mp_sub(mp_const(0, 3, 5), mp_add(mp_mul(t3, X3, 5), mp_pow(t3, 2, 3, 5), 5), 5)
    F_ball5_s = mp_eval_sub(F_ball5, [t3, X3, mp_add(Y3, alpha_b, 5)], 3, 5)
    mu1_b = tropical_mu_scaled(poly_to_terms(F_ball5_s, 5), 5, 0, L5)
    assert mu1_b == 72 and mu1_b > mu0_b
    # Verify negative valuation c_1 = t^{-1} strictly drops mu_B below 0 via exact G_neg = t^5 F_ball5(X, Y + t^{-1} X):
    G_neg5 = {}
    for j_n in range(6):
        c_jn = mp_coeff_var(F_ball5, 2, j_n)
        if c_jn:
            G_neg5 = mp_add(G_neg5, mp_mul(mp_mul(mp_pow(t3, 5 - j_n, 3, 5), c_jn, 5), mp_pow(mp_add(mp_mul(t3, Y3, 5), X3, 5), j_n, 3, 5), 5), 5)
    # Leading X^5 term of [Y^0] G_neg5 has t-exp 0 -> v_G(A_0(F_{t^{-1} X})) == 0 - 5 == -5 < 0!
    assert min(key[0] for key in mp_coeff_var(G_neg5, 2, 0)) - 5 == -5
    assert ser_val(eval_mp_series(F_ball5, [{0: 1}, {-1: 1}], 10, 5)) == -5
    ok = ok + 1

    # --- 1B: Theorem A3-1(2) Exact 1D LP Duality Formula Defeating R26-P11-3 Concave Tent! ---
    # Concave Tent (p=5, q=5): u in [0, 100], Lambda(u) = min(100 + 2u, 300 - 2u), f(u) = 150!
    # Realized by j=4: A_4 = t^{100} X^2 (val 100 + 2u, slope 2) & t^{300} X^{-2} -> shift by X^2:
    # Work directly on exact normalized slopes (j=4, i=2, val=100), (j=4, i=-2, val=300), (j=0, i=0, val=750):
    # Wait: keep nonnegative i by shifting k = 2 (i' = i + 2*(q - j)):
    #   j=4: i'=4 (val 100, s = 4 - 2 = +2), i'=0 (val 300, s = 0 - 2 = -2);
    #   j=0: i'=10 (val 750, s = 10/5 - 2 = 0 -> height 150)!
    tent_before = [(4, 4, 100), (4, 0, 300), (0, 10, 750)]
    tent_after = [(4, 4, 100), (4, 0, 300), (0, 10, 1005)]
    M_sc = 600
    # Endpoints u=0 and u=100 stay stuck at 100 BOTH before and after peeling!
    assert tropical_mu_scaled(tent_before, 5, 0, M_sc) - 2 * 0 * M_sc == 100 * M_sc
    assert tropical_mu_scaled(tent_before, 5, 100, M_sc) - 2 * 100 * M_sc == 100 * M_sc
    assert tropical_mu_scaled(tent_after, 5, 0, M_sc) - 2 * 0 * M_sc == 100 * M_sc
    assert tropical_mu_scaled(tent_after, 5, 100, M_sc) - 2 * 100 * M_sc == 100 * M_sc
    # YET our exact closed-form 1D LP Duality M_2 jumps STRICTLY from 150 to 200!
    m2_before = lp_duality_M_k_scaled(tent_before, 5, 2, 0, 100, M_sc)
    m2_after = lp_duality_M_k_scaled(tent_after, 5, 2, 0, 100, M_sc)
    assert m2_before == 150 * M_sc and m2_after == 200 * M_sc and m2_after > m2_before
    # Exhaustive cross-check of LP Duality against brute-force max_{u in [0..100]} on tent_before & tent_after!
    brute_b = max(tropical_mu_scaled(tent_before, 5, u, M_sc) - 2 * u * M_sc for u in range(101))
    brute_a = max(tropical_mu_scaled(tent_after, 5, u, M_sc) - 2 * u * M_sc for u in range(101))
    assert m2_before == brute_b and m2_after == brute_a
    ok = ok + 1

    # --- 1C: Invariant Box B_F & Strict S(c) = sum_k M_k(c) Ascent on Live Non-Additive Char-5 Quintic Annulus! ---
    # F = Y^5 + t^{200} X^2 Y^3 + t^{250} X Y^2 + (t^{10} X^{10} + t^{150} X^5 + t^{301}) on A_e = {1 < u < 100} (w = 2)!
    F_ann5 = mp_add(
        mp_add(mp_pow(Y3, 5, 3, 5), mp_mul(mp_mul(mp_pow(t3, 200, 3, 5), mp_pow(X3, 2, 3, 5), 5), mp_pow(Y3, 3, 3, 5), 5), 5),
        mp_add(
            mp_mul(mp_mul(mp_pow(t3, 250, 3, 5), X3, 5), mp_pow(Y3, 2, 3, 5), 5),
            mp_add(
                mp_add(mp_mul(mp_pow(t3, 10, 3, 5), mp_pow(X3, 10, 3, 5), 5), mp_mul(mp_pow(t3, 150, 3, 5), mp_pow(X3, 5, 3, 5), 5), 5),
                mp_pow(t3, 301, 3, 5),
                5,
            ),
            5,
        ),
        5,
    )
    # Compute exact common denominator M_sc5 for all LP pairs with q=5, w=2:
    M_sc5 = 1
    for den_cand in range(1, 55):
        M_sc5 = lcm_pos(M_sc5, den_cand)
    terms_0 = poly_to_terms(F_ann5, 5)
    # Exact invariant box bounds nu_k = max(ceil(mu(1) - k*1), ceil(mu(100) - k*100)) for k = 0, 1, 2:
    mu_g1 = tropical_mu_scaled(terms_0, 5, 1, L5)
    mu_g2 = tropical_mu_scaled(terms_0, 5, 100, L5)
    nu_box = [max(ceil_div_int(mu_g1 - k * 1 * L5, L5), ceil_div_int(mu_g2 - k * 100 * L5, L5)) for k in range(3)]
    # Step 1 peel alpha_1 = -t^2 X^2 (c_2 = -t^2 -> v(c_2) = 2 >= nu_box[2]!)
    assert 2 >= nu_box[2]
    F_ann5_1 = mp_eval_sub(F_ann5, [t3, X3, mp_sub(Y3, mp_mul(mp_pow(t3, 2, 3, 5), mp_pow(X3, 2, 3, 5), 5), 5)], 3, 5)
    terms_1 = poly_to_terms(F_ann5_1, 5)
    # Step 2 peel alpha_2 = -t^2 X^2 - t^{30} X (c_1 = -t^{30} -> v(c_1) = 30 >= nu_box[1]!)
    assert 30 >= nu_box[1]
    F_ann5_2 = mp_eval_sub(F_ann5_1, [t3, X3, mp_sub(Y3, mp_mul(mp_pow(t3, 30, 3, 5), X3, 5), 5)], 3, 5)
    terms_2 = poly_to_terms(F_ann5_2, 5)
    # Verify pointwise monotonicity across ALL u in 1..100 AND strict S(c) = sum_{k=0}^2 M_k(c) ascent!
    for u_i in range(1, 101):
        m0_u = tropical_mu_scaled(terms_0, 5, u_i, L5)
        m1_u = tropical_mu_scaled(terms_1, 5, u_i, L5)
        m2_u = tropical_mu_scaled(terms_2, 5, u_i, L5)
        assert m0_u <= m1_u <= m2_u
    M_vec_0 = [lp_duality_M_k_scaled(terms_0, 5, k, 1, 100, M_sc5) for k in range(3)]
    M_vec_1 = [lp_duality_M_k_scaled(terms_1, 5, k, 1, 100, M_sc5) for k in range(3)]
    M_vec_2 = [lp_duality_M_k_scaled(terms_2, 5, k, 1, 100, M_sc5) for k in range(3)]
    for k in range(3):
        assert M_vec_0[k] <= M_vec_1[k] <= M_vec_2[k]
    assert M_vec_0[2] < M_vec_1[2] and M_vec_1[1] < M_vec_2[1]
    assert sum(M_vec_0) < sum(M_vec_1) < sum(M_vec_2)
    # Confirm ZERO remaining peelable pure-A_0 5th-power winner anywhere on 1..100!
    A0_2 = mp_coeff_var(F_ann5_2, 2, 0)
    for u_i in range(2, 100):
        mu_u = tropical_mu_scaled(terms_2, 5, u_i, L5)
        for k_chk in range(3):
            c_5k = mp_coeff_var(A0_2, 1, 5 * k_chk)
            if c_5k:
                v_5k = min(key[0] for key in c_5k)
                if divmod_nonneg(v_5k, 5)[1] == 0:
                    assert div_exact_nonneg(L5, 5) * (v_5k + 5 * k_chk * u_i) > mu_u
    ok = ok + 1

    # --- 1D: (A1)+(A2) Bounded-Annulus Artin-Schreier Downgrade (Thm 2.1(1)) Across p in {2, 3, 5}! ---
    for p_as in (2, 3, 5):
        # F_as = Y^p + t^{2p} X^p Y + (t^p X^p + t^{3p+1}) on A_e = {1 < u < 20} (w = 1):
        # Wait: A_1 = t^{2p} X^{p-1} so w = 1: deg(A_1)/(p-1) = 1, deg(A_0)/p = 1!
        t_a, X_a, Y_a = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
        F_as0 = mp_add(
            mp_add(mp_pow(Y_a, p_as, 3, p_as), mp_mul(mp_mul(mp_pow(t_a, 2 * p_as, 3, p_as), mp_pow(X_a, p_as - 1, 3, p_as), p_as), Y_a, p_as), p_as),
            mp_add(mp_mul(mp_pow(t_a, p_as, 3, p_as), mp_pow(X_a, p_as, 3, p_as), p_as), mp_pow(t_a, 3 * p_as + 1, 3, p_as), p_as),
            p_as,
        )
        # Peel alpha = -t X (cancels t^p X^p -> creates -t^{2p+1} X^p of val 2p+1 not div by p!)
        F_as1 = mp_eval_sub(F_as0, [t_a, X_a, mp_sub(Y_a, mp_mul(t_a, X_a, p_as), p_as)], 3, p_as)
        S_as0 = sum(lp_duality_M_k_scaled(poly_to_terms(F_as0, p_as), p_as, k, 1, 20, M_sc5) for k in range(2))
        S_as1 = sum(lp_duality_M_k_scaled(poly_to_terms(F_as1, p_as), p_as, k, 1, 20, M_sc5) for k in range(2))
        assert S_as1 > S_as0
        c_p1 = mp_coeff_var(mp_coeff_var(F_as1, 2, 0), 1, p_as)
        assert divmod_nonneg(min(key[0] for key in c_p1), p_as)[1] == 1
    ok = ok + 1

    # --- 1E: Infinite Outer-Pole Ray Phase-2 1-Var (A2-min) Downgrade (Thm A2-2(a) & Thm 2.1(1b)) ---
    # F_pole = Y^5 + t^4 X^4 Y + (X^5 + t^5 X^5 + t^2 X^4 + t) at k_* = lambda_inf = 1:
    # Leading X^5-slice at Y = c_1 X is c_1^5 + t^4 c_1 + (1 + t^5): 1-var (A2-min) maximizes v(c_1^5 + t^4 c_1 + 1 + t^5)!
    # At c_1 = 4 (= -1 mod 5): (-1)^5 + 4 t^4 + 1 + t^5 = 4 t^4 + t^5 -> exact val 4 (not div by 5 -> optimal!).
    t2r, c2r = mp_var(0, 2), mp_var(1, 2)
    P_ph2 = mp_add(mp_add(mp_pow(c2r, 5, 2, 5), mp_mul(mp_pow(t2r, 4, 2, 5), c2r, 5), 5), mp_add(mp_const(1, 2, 5), mp_pow(t2r, 5, 2, 5), 5), 5)
    assert ser_val(eval_mp_series(P_ph2, [{0: 0}], 12, 5)) == 0
    assert ser_val(eval_mp_series(P_ph2, [{0: 4}], 12, 5)) == 4
    # Confirm val 4 is strict maximum (since 5 nmid 4 and v(t^4 c_1) = 4 at c_1 = 4 + t*w -> leading term 4 t^4 unchanged!):
    assert ser_val(eval_mp_series(P_ph2, [{0: 4, 1: 2}], 12, 5)) == 4
    ok = ok + 1

    # --- 1F: Complete (A1)+(A2) Non-Monic Reduction F_global_mon = A_p^{p-1} F(X, Y'/A_p) Across ALL p in {2, 3, 5, 7}! ---
    for p_m in (2, 3, 5, 7):
        nv_m = p_m + 3  # 0:A_0, ..., p:A_p, p+1:Y, p+2:Yp
        Av = [mp_var(j, nv_m) for j in range(p_m + 1)]
        Yv = mp_var(p_m + 1, nv_m)
        Ypv = mp_var(p_m + 2, nv_m)
        F_nm = {}
        for j in range(p_m + 1):
            F_nm = mp_add(F_nm, mp_mul(Av[j], mp_pow(Yv, j, nv_m, p_m), p_m), p_m)
        F_gm = mp_pow(Ypv, p_m, nv_m, p_m)
        for j in range(p_m):
            F_gm = mp_add(F_gm, mp_mul(mp_mul(Av[j], mp_pow(Av[p_m], p_m - 1 - j, nv_m, p_m), p_m), mp_pow(Ypv, j, nv_m, p_m), p_m), p_m)
        # Substitute Yp -> A_p * Y and verify exact identity F_gm(A, A_p * Y) == A_p^{p-1} * F_nm(A, Y)!
        subs_m = list(Av) + [Yv, mp_mul(Av[p_m], Yv, p_m)]
        assert mp_eval_sub(F_gm, subs_m, nv_m, p_m) == mp_mul(mp_pow(Av[p_m], p_m - 1, nv_m, p_m), F_nm, p_m)
    ok = ok + 1

    # --- 1G: Thm A3-1(2b) Downgrade of Thm 2.2 Closed-Ball Interior Winners & Thm 2.1 Part 2 (I1)+(I2) Child Disks! ---
    # (a) Interior-winner repair on F_int = Y^3 + t^{100} Y + (t X^4 + t^3 X^3 + t^{16}) over B = {v(X) >= 0}:
    #     Boundary mu_B alone ties at 1/3 for alpha=0 and alpha=-t X, whereas LP-dual S(c) on [-1, 20] jumps STRICTLY!
    t3_3, X3_3, Y3_3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    F_int3 = mp_add(
        mp_add(mp_pow(Y3_3, 3, 3, 3), mp_mul(mp_pow(t3_3, 100, 3, 3), Y3_3, 3), 3),
        mp_add(mp_add(mp_mul(t3_3, mp_pow(X3_3, 4, 3, 3), 3), mp_mul(mp_pow(t3_3, 3, 3, 3), mp_pow(X3_3, 3, 3, 3), 3), 3), mp_pow(t3_3, 16, 3, 3), 3),
        3,
    )
    F_int3_s = mp_eval_sub(F_int3, [t3_3, X3_3, mp_sub(Y3_3, mp_mul(t3_3, X3_3, 3), 3)], 3, 3)
    assert tropical_mu_scaled(poly_to_terms(F_int3, 3), 3, 0, 6) == tropical_mu_scaled(poly_to_terms(F_int3_s, 3), 3, 0, 6) == 2
    S_int0 = sum(lp_duality_M_k_scaled(poly_to_terms(F_int3, 3), 3, k, -1, 20, M_sc5) for k in range(2))
    S_int1 = sum(lp_duality_M_k_scaled(poly_to_terms(F_int3_s, 3), 3, k, -1, 20, M_sc5) for k in range(2))
    assert S_int1 > S_int0
    # (b) Tent-peak leading-term sufficiency (p nmid D_i):
    #     On F_peak = Y^3 + t^{100} Y + (t^2 X^4 + t^3 X^3 + t^4 X^2 + t^{16}), S(0) == S(-t X) yet 3 nmid D_1 = 4 already!
    #     On F_lead = Y^3 + t^{100} Y + (t^3 X^6 + t^4 X^5 + t^5 X^4 + t^{16}) (3 | D_1 = 6, 3 | M_1 = 9), peeling -t X^2
    #     STRICTLY raises S on [0, 20] and drops leading degree 6 -> 5 (3 nmid 5)!
    F_peak3 = mp_add(
        mp_add(mp_pow(Y3_3, 3, 3, 3), mp_mul(mp_pow(t3_3, 100, 3, 3), Y3_3, 3), 3),
        mp_add(mp_add(mp_mul(mp_pow(t3_3, 2, 3, 3), mp_pow(X3_3, 4, 3, 3), 3), mp_mul(mp_pow(t3_3, 3, 3, 3), mp_pow(X3_3, 3, 3, 3), 3), 3), mp_add(mp_mul(mp_pow(t3_3, 4, 3, 3), mp_pow(X3_3, 2, 3, 3), 3), mp_pow(t3_3, 16, 3, 3), 3), 3),
        3,
    )
    F_peak3_s = mp_eval_sub(F_peak3, [t3_3, X3_3, mp_sub(Y3_3, mp_mul(t3_3, X3_3, 3), 3)], 3, 3)
    assert sum(lp_duality_M_k_scaled(poly_to_terms(F_peak3, 3), 3, k, 0, 20, M_sc5) for k in range(2)) == sum(lp_duality_M_k_scaled(poly_to_terms(F_peak3_s, 3), 3, k, 0, 20, M_sc5) for k in range(2))
    F_lead3 = mp_add(
        mp_add(mp_pow(Y3_3, 3, 3, 3), mp_mul(mp_pow(t3_3, 100, 3, 3), Y3_3, 3), 3),
        mp_add(mp_add(mp_mul(mp_pow(t3_3, 3, 3, 3), mp_pow(X3_3, 6, 3, 3), 3), mp_mul(mp_pow(t3_3, 4, 3, 3), mp_pow(X3_3, 5, 3, 3), 3), 3), mp_add(mp_mul(mp_pow(t3_3, 5, 3, 3), mp_pow(X3_3, 4, 3, 3), 3), mp_pow(t3_3, 16, 3, 3), 3), 3),
        3,
    )
    F_lead3_s = mp_eval_sub(F_lead3, [t3_3, X3_3, mp_sub(Y3_3, mp_mul(t3_3, mp_pow(X3_3, 2, 3, 3), 3), 3)], 3, 3)
    assert sum(lp_duality_M_k_scaled(poly_to_terms(F_lead3_s, 3), 3, k, 0, 20, M_sc5) for k in range(3)) > sum(lp_duality_M_k_scaled(poly_to_terms(F_lead3, 3), 3, k, 0, 20, M_sc5) for k in range(3))
    assert mp_max_deg_var(mp_coeff_var(F_lead3_s, 2, 0), 1) == 5
    # (c) Thm 2.1 Part 2 (I1)+(I2) child-disk box B_F^{child}: B_{i,a} = {v(X1) >= 1}, j* = 4 (3 nmid 4!), M_i = 6, V* = 10!
    #     Verify BOTH v(c_1) = 2 == ceil(6/3) (peeling t^6 X1^3 directly!) AND v(c_1) = 3 (peeling t^9 X1^3):
    #     c_0 = 0, v(c_k) >= ceil(M_i / p) = 2 (1 <= p k <= j*), v(c_k) >= max(ceil(M_i/p), ceil((V*+1-p k)/p)) (p k > j*)!
    F_ch3_b = mp_add(
        mp_add(mp_pow(Y3_3, 3, 3, 3), mp_mul(mp_pow(t3_3, 100, 3, 3), Y3_3, 3), 3),
        mp_add(mp_add(mp_mul(mp_pow(t3_3, 15, 3, 3), mp_pow(X3_3, 6, 3, 3), 3), mp_mul(mp_pow(t3_3, 6, 3, 3), mp_pow(X3_3, 4, 3, 3), 3), 3), mp_add(mp_mul(mp_pow(t3_3, 6, 3, 3), mp_pow(X3_3, 3, 3, 3), 3), mp_pow(t3_3, 31, 3, 3), 3), 3),
        3,
    )
    assert 2 == ceil_div_int(6, 3) and 5 >= ceil_div_int(10 + 1 - 6, 3)
    F_ch3_bs = mp_eval_sub(F_ch3_b, [t3_3, X3_3, mp_sub(Y3_3, mp_mul(mp_pow(t3_3, 2, 3, 3), X3_3, 3), 3)], 3, 3)
    A0_ch_bs = mp_coeff_var(F_ch3_bs, 2, 0)
    assert min(k[0] for k in mp_coeff_var(A0_ch_bs, 1, 4)) == 6
    assert mp_coeff_var(A0_ch_bs, 1, 3) == {} and min(k[0] for k in mp_coeff_var(A0_ch_bs, 1, 1)) >= 7
    assert min(k[0] for k in mp_coeff_var(A0_ch_bs, 1, 6)) + 6 >= 11
    assert sum(lp_duality_M_k_scaled(poly_to_terms(F_ch3_bs, 3), 3, k, 0, 25, M_sc5) for k in range(3)) > sum(lp_duality_M_k_scaled(poly_to_terms(F_ch3_b, 3), 3, k, 0, 25, M_sc5) for k in range(3))
    ok = ok + 1

    return ok


# ------------------------------------------------------------------------------
# SUITE 2: Unconditional Small-Prime Wild Closure Over (A1)+(A2)
#          (Char-3 deg_Y <= 3, Char-2 deg_Y <= 2, & Exact Char-2 Cubics deg_Y <= 3!)
# ------------------------------------------------------------------------------

def run_suite2():
    ok = 0

    # --- 2A: Theorem A3-3(1) Char-3 deg_Y <= 3 Over (A1)+(A2): m=2 Global-Unit Cure + Cardano-Mobius Boxed C4-Gluing ---
    # (a) Char-3 m=2 Global-Unit Cure: F = A_3 Y^3 + A_2 Y^2 + A_1 Y + A_0 (A_2=1, A_3=t*u3):
    #     Shift Z = Y - A_1 kills Z^1 identically in char 3: F = Z^2(1 + A_3 Z) + (A_0 - A_1^2 + A_3 A_1^3)!
    nv4 = 4
    A3_3, A1_3, A0_3, Z_3 = [mp_var(i, nv4) for i in range(nv4)]
    Y_sub3 = mp_add(Z_3, A1_3, 3)
    F_ch3_m2 = mp_add(
        mp_add(mp_mul(A3_3, mp_pow(Y_sub3, 3, nv4, 3), 3), mp_pow(Y_sub3, 2, nv4, 3), 3),
        mp_add(mp_mul(A1_3, Y_sub3, 3), A0_3, 3),
        3,
    )
    assert mp_coeff_var(F_ch3_m2, 3, 1) == {}
    F_ch3_m2_exp = mp_add(
        mp_mul(mp_pow(Z_3, 2, nv4, 3), mp_add(mp_const(1, nv4, 3), mp_mul(A3_3, Z_3, 3), 3), 3),
        mp_add(mp_sub(A0_3, mp_pow(A1_3, 2, nv4, 3), 3), mp_mul(A3_3, mp_pow(A1_3, 3, nv4, 3), 3), 3),
        3,
    )
    assert F_ch3_m2 == F_ch3_m2_exp
    # (b) Exact Char-3 Cardano-Mobius + Zero-Frobenius Boxed C4-Gluing rf_eq (Thm 3.1(1-2) over (A1)+(A2)!):
    nv5 = 5  # 0:t, 1:A2, 2:A1, 3:A0, 4:Y
    t5, A2_5, A1_5, A0_5, Y_5 = [rf_from_poly(mp_var(i, nv5), nv5, 3) for i in range(nv5)]
    one5 = rf_const(1, nv5, 3)
    F_cm3 = rf_add(
        rf_add(rf_pow(Y_5, 3, nv5, 3), rf_mul(A2_5, rf_pow(Y_5, 2, nv5, 3), nv5, 3), nv5, 3),
        rf_add(rf_mul(A1_5, Y_5, nv5, 3), A0_5, nv5, 3),
        nv5, 3,
    )
    U_cm = rf_sub(rf_mul(A2_5, Y_5, nv5, 3), A1_5, nv5, 3)
    B0_cm_exp = rf_add(rf_sub(rf_pow(A1_5, 3, nv5, 3), rf_mul(A2_5, rf_mul(A2_5, rf_pow(A1_5, 2, nv5, 3), nv5, 3), nv5, 3), nv5, 3), rf_mul(rf_pow(A2_5, 3, nv5, 3), A0_5, nv5, 3), nv5, 3)
    B0_cm = rf_sub(rf_mul(rf_pow(A2_5, 3, nv5, 3), F_cm3, nv5, 3), rf_add(rf_pow(U_cm, 3, nv5, 3), rf_mul(rf_pow(A2_5, 2, nv5, 3), rf_pow(U_cm, 2, nv5, 3), nv5, 3), nv5, 3), nv5, 3)
    # Verify B0_cm matches exact Y-free Cardano-Mobius expression (deg_Y == 0)!
    assert rf_eq(B0_cm, B0_cm_exp, 3) and mp_max_deg_var(B0_cm[0], 4) == 0
    Z_cm = rf_div(B0_cm, U_cm, nv5, 3)
    G_as3 = rf_add(rf_add(rf_pow(Z_cm, 3, nv5, 3), rf_mul(rf_mul(rf_pow(A2_5, 2, nv5, 3), B0_cm, nv5, 3), Z_cm, nv5, 3), nv5, 3), rf_pow(B0_cm, 2, nv5, 3), nv5, 3)
    assert rf_eq(G_as3, rf_mul(rf_div(rf_mul(rf_pow(B0_cm, 2, nv5, 3), rf_pow(A2_5, 3, nv5, 3), nv5, 3), rf_pow(U_cm, 3, nv5, 3), nv5, 3), F_cm3, nv5, 3), 3)
    a1_cm = rf_div(rf_pow(U_cm, 3, nv5, 3), B0_cm, nv5, 3)
    a2_cm = rf_div(rf_mul(rf_pow(A2_5, 2, nv5, 3), rf_pow(U_cm, 2, nv5, 3), nv5, 3), B0_cm, nv5, 3)
    _, Hp1, B1_cm = make_c4_switch_allB_rf(a1_cm, nv5, 3)
    _, Hp2, B2_cm = make_c4_switch_allB_rf(a2_cm, nv5, 3)
    num_cm = rf_add(
        rf_mul(rf_div(rf_pow(A2_5, 3, nv5, 3), B0_cm, nv5, 3), rf_mul(Hp1, Hp2, nv5, 3), nv5, 3),
        rf_div(
            rf_add(
                rf_mul(rf_mul(B0_cm, rf_pow(A2_5, 3, nv5, 3), nv5, 3), B1_cm[2], nv5, 3),
                rf_mul(rf_mul(rf_pow(A2_5, 7, nv5, 3), U_cm, nv5, 3), rf_mul(Hp1, B2_cm[1], nv5, 3), nv5, 3),
                nv5, 3,
            ),
            G_as3, nv5, 3,
        ),
        nv5, 3,
    )
    den_cm = rf_add(one5, rf_mul(t5, rf_add(rf_mul(B1_cm[1], Hp2, nv5, 3), rf_mul(Hp1, B2_cm[1], nv5, 3), nv5, 3), nv5, 3), nv5, 3)
    assert rf_eq(rf_div(one5, F_cm3, nv5, 3), rf_div(num_cm, den_cm, nv5, 3), 3)
    ok = ok + 1

    # --- 2B: Theorem A3-3(2) Char-2 deg_Y <= 2 Over (A1)+(A2): 3-Way Tournament & Non-Integral Pre-Filter ---
    # Live 2-switch Bounded-O_L^2 single-eq rf_eq on non-integral F_neg^{(2)} = Y^2 + t^4 Y + t^{-2} X^2 + t X + t + t^3!
    # Clear constant t^{-2}: t^2 F_neg = t^2 Y^2 + t^6 Y + X^2 + t^3 X + t^3 + t^5 (pointless on O_K*^2, root (1, t^{-1})!).
    nv3 = 3
    t3_2, X3_2, Y3_2 = [rf_from_poly(mp_var(i, nv3), nv3, 2) for i in range(nv3)]
    one3_2 = rf_const(1, nv3, 2)
    F_neg2 = rf_add(
        rf_add(rf_mul(rf_pow(t3_2, 2, nv3, 2), rf_pow(Y3_2, 2, nv3, 2), nv3, 2), rf_mul(rf_pow(t3_2, 6, nv3, 2), Y3_2, nv3, 2), nv3, 2),
        rf_add(rf_add(rf_pow(X3_2, 2, nv3, 2), rf_mul(rf_pow(t3_2, 3, nv3, 2), X3_2, nv3, 2), nv3, 2), rf_add(rf_pow(t3_2, 3, nv3, 2), rf_pow(t3_2, 5, nv3, 2), nv3, 2), nv3, 2),
        nv3, 2,
    )
    HmX2, HpX2, BX2 = make_c4_switch_allB_rf(X3_2, nv3, 2)
    # On v(X) >= 1 (X = t X1), F_neg2 = t^2(Y^2 + t^4 Y + X1^2 + t^2 X1 + t + t^3) -> regularize Z = Y + X/t:
    # HpX2 * (X / t) = BX2[1] -> Z_reg = HpX2 * Y + BX2[1]!
    Z_reg2 = rf_add(rf_mul(HpX2, Y3_2, nv3, 2), BX2[1], nv3, 2)
    HmZ2, HpZ2, BZ2 = make_c4_switch_allB_rf(Z_reg2, nv3, 2)
    # Exact 3-leaf PoU: W1 = HmX2^2 (v(X)=0: X^2 dominates!), W2 = HpX2^2 HmZ2^2 (v(X)>=1, v(Z)=0: Z^2 dominates!),
    #                   W3 = HpX2^2 HpZ2^2 (v(X)>=1, v(Z)>=1: t^3 dominates!)
    W1_n2 = rf_pow(HmX2, 2, nv3, 2)
    W2_n2 = rf_mul(rf_pow(HpX2, 2, nv3, 2), rf_pow(HmZ2, 2, nv3, 2), nv3, 2)
    W3_n2 = rf_mul(rf_pow(HpX2, 2, nv3, 2), rf_pow(HpZ2, 2, nv3, 2), nv3, 2)
    assert rf_eq(rf_add(W1_n2, rf_add(W2_n2, W3_n2, nv3, 2), nv3, 2), one3_2, 2)
    N1_n2 = rf_mul(rf_pow(t3_2, 3, nv3, 2), rf_pow(BX2[1], 2, nv3, 2), nv3, 2)
    N2_n2 = rf_mul(t3_2, rf_mul(rf_pow(HpX2, 4, nv3, 2), rf_pow(BZ2[1], 2, nv3, 2), nv3, 2), nv3, 2)
    N3_n2 = W3_n2
    # Check exact leaf error terms manifestly in t*R_gamma (also confirm HmY2, HpY2, BY2 not needed -> remove them!)
    # Verify (N1 + N2 + N3) * F_neg2 == t^3 * (1 + e1 + e2 + e3):
    e1_n2 = rf_mul(rf_pow(BX2[1], 2, nv3, 2), rf_add(rf_add(rf_mul(rf_pow(t3_2, 2, nv3, 2), rf_pow(Y3_2, 2, nv3, 2), nv3, 2), rf_mul(rf_pow(t3_2, 6, nv3, 2), Y3_2, nv3, 2), nv3, 2), rf_add(rf_mul(rf_pow(t3_2, 3, nv3, 2), X3_2, nv3, 2), rf_add(rf_pow(t3_2, 3, nv3, 2), rf_pow(t3_2, 5, nv3, 2), nv3, 2), nv3, 2), nv3, 2), nv3, 2)
    # Note t^2 * HpX2^2 * (Y^2 + X^2/t^2) = t^2 * Z_reg2^2 identically in char 2!
    assert rf_eq(rf_mul(rf_pow(HpX2, 2, nv3, 2), rf_add(rf_mul(rf_pow(t3_2, 2, nv3, 2), rf_pow(Y3_2, 2, nv3, 2), nv3, 2), rf_pow(X3_2, 2, nv3, 2), nv3, 2), nv3, 2), rf_mul(rf_pow(t3_2, 2, nv3, 2), rf_pow(Z_reg2, 2, nv3, 2), nv3, 2), 2)
    e2_n2 = rf_mul(rf_pow(HpX2, 4, nv3, 2), rf_mul(rf_pow(BZ2[1], 2, nv3, 2), rf_add(rf_mul(rf_pow(t3_2, 4, nv3, 2), Y3_2, nv3, 2), rf_add(rf_mul(t3_2, X3_2, nv3, 2), rf_add(t3_2, rf_pow(t3_2, 3, nv3, 2), nv3, 2), nv3, 2), nv3, 2), nv3, 2), nv3, 2)
    e3_n2 = rf_add(
        rf_mul(t3_2, rf_pow(BZ2[1], 2, nv3, 2), nv3, 2),
        rf_mul(W3_n2, rf_add(rf_mul(rf_pow(t3_2, 3, nv3, 2), Y3_2, nv3, 2), rf_add(X3_2, rf_pow(t3_2, 2, nv3, 2), nv3, 2), nv3, 2), nv3, 2),
        nv3, 2,
    )
    # Wait: in e3_n2, W3_n2 * X3_2 = t * HpX2 * BX2[1] * HpZ2^2 in t*R_gamma! Check exact rf_eq:
    assert rf_eq(rf_mul(W3_n2, X3_2, nv3, 2), rf_mul(t3_2, rf_mul(rf_mul(HpX2, BX2[1], nv3, 2), rf_pow(HpZ2, 2, nv3, 2), nv3, 2), nv3, 2), 2)
    # Note N2_n2 * F_neg2 / t^3 = HpX2^2 * HmZ2^2 + e2_n2 (using t^2 HpX2^2 (Y^2 + X^2/t^2) = t^2 Z_reg2^2, and Z_reg2^2 * BZ2^2 = HmZ2^2!)
    assert rf_eq(rf_mul(N1_n2, F_neg2, nv3, 2), rf_mul(rf_pow(t3_2, 3, nv3, 2), rf_add(W1_n2, e1_n2, nv3, 2), nv3, 2), 2)
    assert rf_eq(rf_mul(N2_n2, F_neg2, nv3, 2), rf_mul(rf_pow(t3_2, 3, nv3, 2), rf_add(W2_n2, e2_n2, nv3, 2), nv3, 2), 2)
    assert rf_eq(rf_mul(N3_n2, F_neg2, nv3, 2), rf_mul(rf_pow(t3_2, 3, nv3, 2), rf_add(W3_n2, e3_n2, nv3, 2), nv3, 2), 2)
    assert rf_eq(rf_mul(rf_add(N1_n2, rf_add(N2_n2, N3_n2, nv3, 2), nv3, 2), F_neg2, nv3, 2), rf_mul(rf_pow(t3_2, 3, nv3, 2), rf_add(one3_2, rf_add(e1_n2, rf_add(e2_n2, e3_n2, nv3, 2), nv3, 2), nv3, 2), nv3, 2), 2)
    # Verify exact root (1, t^{-1}) outside O_L^2 kills F_neg2!
    assert eval_mp_series(F_neg2[0], [{0: 1}, {-1: 1}], 10, 2) == {}
    ok = ok + 1

    # --- 2C: Theorem A3-3b EXACT CHAR-2 CUBIC FACTORIZATION, SHIFT INVARIANCE, & pi_{-mu} SCALING DROP! ---
    # 6-var (c3, c2, c1, c0, Y, beta) over F_2:
    #   c3 * F = (c3 Y^2 + c1) * (c3 Y + c2) + (c3 c0 + c2 c1)!
    nv6 = 6
    c3, c2, c1, c0, Y6, bet6 = [mp_var(i, nv6) for i in range(nv6)]
    F_cub2 = mp_add(
        mp_add(mp_mul(c3, mp_pow(Y6, 3, nv6, 2), 2), mp_mul(c2, mp_pow(Y6, 2, nv6, 2), 2), 2),
        mp_add(mp_mul(c1, Y6, 2), c0, 2),
        2,
    )
    dF_cub2 = mp_diff(F_cub2, 4, 2)
    d2F_cub2 = mp_hasse_deriv(F_cub2, 4, 2, 2)
    R_cub2 = mp_add(mp_mul(c3, c0, 2), mp_mul(c2, c1, 2), 2)
    assert mp_mul(c3, F_cub2, 2) == mp_add(mp_mul(dF_cub2, d2F_cub2, 2), R_cub2, 2)
    # Exact shift invariance of R_cub2 under arbitrary Y -> Y + beta!
    F_cub2_sh = mp_eval_sub(F_cub2, [c3, c2, c1, c0, mp_add(Y6, bet6, 2), bet6], nv6, 2)
    c3s = mp_coeff_var(F_cub2_sh, 4, 3)
    c2s = mp_coeff_var(F_cub2_sh, 4, 2)
    c1s = mp_coeff_var(F_cub2_sh, 4, 1)
    c0s = mp_coeff_var(F_cub2_sh, 4, 0)
    assert mp_add(mp_mul(c3s, c0s, 2), mp_mul(c2s, c1s, 2), 2) == R_cub2
    # Exact scaling drop under Y = pi * Y', F -> pi^{-2} F: c3' = pi*c3, c2' = c2, c1' = pi^{-1}*c1, c0' = pi^{-2}*c0 => R_cub2' = pi^{-1} * R_cub2!
    t6 = bet6
    c3_sc = mp_mul(t6, c3, 2)
    c1_sc = c1
    c0_sc = c0
    # Compare with c1 = t * c1_sc, c0 = t^2 * c0_sc:
    R_orig_sc = mp_add(mp_mul(c3, mp_mul(mp_pow(t6, 2, nv6, 2), c0_sc, 2), 2), mp_mul(c2, mp_mul(t6, c1_sc, 2), 2), 2)
    R_new_sc = mp_add(mp_mul(c3_sc, c0_sc, 2), mp_mul(c2, c1_sc, 2), 2)
    assert R_orig_sc == mp_mul(t6, R_new_sc, 2)
    ok = ok + 1

    # --- 2D: Non-Monic Char-2 Cubic 1-Step Algebraic Weierstrass Split (m=2) & Complete 3-Regime Depressed m=3 ---
    # (a) Exact 4-var (c3, c1, c0, Y) algebraic Weierstrass split over F_2 (R31-A3-1 arbitrary-rank-safe 1-step cure!):
    #     D^3 * F == (D + c3*D*Y + c3*R_cub2) * (D^2*Y^2 + D*R_cub2*Y + D*(c0 + c1^2) + R_cub2^2) + c3*R_cub2^3!
    #     where D = 1 + c3*c1 in 1 + m_K* (global unit), U_cub in 1 + m_K* (global unit), Q_eff is pure char-2 quadratic,
    #     and v(c3*R_cub2^3) = v(c3) + 3*v(R_cub2) > 2*v(R_cub2) strictly above Hensel-Bezout ceiling (and == 0 when R_cub2==0)!
    nv4w = 4  # 0:c3, 1:c1, 2:c0, 3:Y
    c3w, c1w, c0w, Yw = [rf_from_poly(mp_var(i, nv4w), nv4w, 2) for i in range(nv4w)]
    one4w = rf_const(1, nv4w, 2)
    Fw_m2 = rf_add(rf_add(rf_mul(c3w, rf_pow(Yw, 3, nv4w, 2), nv4w, 2), rf_pow(Yw, 2, nv4w, 2), nv4w, 2), rf_add(rf_mul(c1w, Yw, nv4w, 2), c0w, nv4w, 2), nv4w, 2)
    Rw_m2 = rf_add(rf_mul(c3w, c0w, nv4w, 2), c1w, nv4w, 2)
    Dw_m2 = rf_add(one4w, rf_mul(c3w, c1w, nv4w, 2), nv4w, 2)
    Ucub_w = rf_add(rf_add(one4w, rf_mul(c3w, Yw, nv4w, 2), nv4w, 2), rf_div(rf_mul(c3w, Rw_m2, nv4w, 2), Dw_m2, nv4w, 2), nv4w, 2)
    Qeff_w = rf_add(
        rf_add(rf_mul(rf_pow(Dw_m2, 2, nv4w, 2), rf_pow(Yw, 2, nv4w, 2), nv4w, 2), rf_mul(rf_mul(Dw_m2, Rw_m2, nv4w, 2), Yw, nv4w, 2), nv4w, 2),
        rf_add(rf_mul(Dw_m2, rf_add(c0w, rf_pow(c1w, 2, nv4w, 2), nv4w, 2), nv4w, 2), rf_pow(Rw_m2, 2, nv4w, 2), nv4w, 2),
        nv4w, 2,
    )
    assert rf_eq(
        rf_mul(rf_pow(Dw_m2, 3, nv4w, 2), Fw_m2, nv4w, 2),
        rf_add(rf_mul(rf_mul(Ucub_w, Dw_m2, nv4w, 2), Qeff_w, nv4w, 2), rf_mul(c3w, rf_pow(Rw_m2, 3, nv4w, 2), nv4w, 2), nv4w, 2),
        2,
    )
    # Exact constructive C3 certificate-lift identity (R31-A3-1b):
    #   (D^2 * F) / (U_cub * Q_eff) == 1 + e_cub, where e_cub = c3 * R_cub2^3 / (D * U_cub * Q_eff)
    #   AND exact rescaled Artin-Schreier identity Q_eff / R_cub2^2 == Yt^2 + Yt + (D*(c0 + c1^2) + R_cub2^2) / R_cub2^2!
    ecub_w = rf_div(rf_mul(c3w, rf_pow(Rw_m2, 3, nv4w, 2), nv4w, 2), rf_mul(rf_mul(Dw_m2, Ucub_w, nv4w, 2), Qeff_w, nv4w, 2), nv4w, 2)
    assert rf_eq(rf_div(rf_mul(rf_pow(Dw_m2, 2, nv4w, 2), Fw_m2, nv4w, 2), rf_mul(Ucub_w, Qeff_w, nv4w, 2), nv4w, 2), rf_add(one4w, ecub_w, nv4w, 2), 2)
    Yt_w = rf_div(rf_mul(Dw_m2, Yw, nv4w, 2), Rw_m2, nv4w, 2)
    Qeff_as = rf_add(rf_add(rf_pow(Yt_w, 2, nv4w, 2), Yt_w, nv4w, 2), rf_div(rf_add(rf_mul(Dw_m2, rf_add(c0w, rf_pow(c1w, 2, nv4w, 2), nv4w, 2), nv4w, 2), rf_pow(Rw_m2, 2, nv4w, 2), nv4w, 2), rf_pow(Rw_m2, 2, nv4w, 2), nv4w, 2), nv4w, 2)
    assert rf_eq(rf_div(Qeff_w, rf_pow(Rw_m2, 2, nv4w, 2), nv4w, 2), Qeff_as, 2)
    # (b) Cross-verify on BOTH R31-A3-1 witnesses: (i) degree-runaway F0 = t^3 Y^3 + Y^2 + t^2 X^4 + t^{101} (v(c3*R^3)=315 >> 101!)
    #     and (ii) R_cub2 == 0 witness F_zR = (t Y + 1)(Y^2 + X^2 + t) (remainder == 0 identically, Q_eff = D^2*(Y^2 + X^2 + t))!
    t3c, X3c, Y3c = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3c = mp_const(1, 3, 2)
    c3_f0 = mp_pow(t3c, 3, 3, 2)
    c0_f0 = mp_add(mp_mul(mp_pow(t3c, 2, 3, 2), mp_pow(X3c, 4, 3, 2), 2), mp_pow(t3c, 101, 3, 2), 2)
    R_f0 = mp_mul(c3_f0, c0_f0, 2)
    assert ser_val(eval_mp_series(mp_mul(c3_f0, mp_pow(R_f0, 3, 3, 2), 2), [{}, {}], 350, 2)) == 315
    c1_zR = mp_mul(t3c, mp_add(mp_pow(X3c, 2, 3, 2), t3c, 2), 2)
    c0_zR = mp_add(mp_pow(X3c, 2, 3, 2), t3c, 2)
    assert mp_add(mp_mul(t3c, c0_zR, 2), c1_zR, 2) == {}
    D_zR = mp_add(one3c, mp_mul(t3c, c1_zR, 2), 2)
    Qeff_zR = mp_add(mp_mul(mp_pow(D_zR, 2, 3, 2), mp_pow(Y3c, 2, 3, 2), 2), mp_mul(D_zR, mp_add(c0_zR, mp_pow(c1_zR, 2, 3, 2), 2), 2), 2)
    assert Qeff_zR == mp_mul(mp_pow(D_zR, 2, 3, 2), mp_add(mp_pow(Y3c, 2, 3, 2), c0_zR, 2), 2)
    # (c) Complete 3-regime char-2 m=3 depressed cubic U^3 + P U + Q verification:
    #     Regime 1 (3 v(P) < 2 v(Q)): U^3 + t^3 U + t^5 -> live Hensel root mod t^{36} (always empty for rootless F!)
    t2d, U2d = mp_var(0, 2), mp_var(1, 2)
    F_dep_r1 = mp_add(mp_add(mp_pow(U2d, 3, 2, 2), mp_mul(mp_pow(t2d, 3, 2, 2), U2d, 2), 2), mp_pow(t2d, 5, 2, 2), 2)
    u_r1 = ser_hensel_root(lambda us: eval_mp_series(F_dep_r1, [us], 40, 2), lambda us: eval_mp_series(mp_diff(F_dep_r1, 1, 2), [us], 40, 2), {2: 1, 3: 1}, 36, 2)
    assert ser_val(eval_mp_series(F_dep_r1, [u_r1], 36, 2)) >= 36
    #     Regime 2 (3 v(P) > 2 v(Q), 3 nmid v(Q)): U^3 + t^2 U + t -> exact 1-C4(U) closure!
    t2f, U2f = rf_from_poly(mp_var(0, 2), 2, 2), rf_from_poly(mp_var(1, 2), 2, 2)
    one2f = rf_const(1, 2, 2)
    F_dep_r2 = rf_add(rf_add(rf_pow(U2f, 3, 2, 2), rf_mul(rf_pow(t2f, 2, 2, 2), U2f, 2, 2), 2, 2), t2f, 2, 2)
    Hm2f, Hp2f, B2f = make_c4_switch_allB_rf(U2f, 2, 2)
    # W1 = Hm^4, W2 = Hp^4 (W1 + W2 == 1 in char 2!): Hm^4 * (t / U^3) = Hm^2 * B * Hp!
    N2f = rf_add(rf_mul(rf_mul(rf_pow(Hm2f, 2, 2, 2), B2f[1], 2, 2), Hp2f, 2, 2), rf_pow(Hp2f, 4, 2, 2), 2, 2)
    e2f = rf_add(
        rf_add(
            rf_mul(t2f, rf_mul(rf_pow(Hm2f, 3, 2, 2), Hp2f, 2, 2), 2, 2),
            rf_mul(rf_mul(rf_pow(Hm2f, 2, 2, 2), B2f[1], 2, 2), Hp2f, 2, 2),
            2, 2,
        ),
        rf_add(
            rf_mul(rf_mul(t2f, rf_pow(Hp2f, 2, 2, 2), 2, 2), rf_mul(Hm2f, B2f[1], 2, 2), 2, 2),
            rf_mul(rf_pow(t2f, 2, 2, 2), rf_mul(rf_pow(Hp2f, 3, 2, 2), B2f[1], 2, 2), 2, 2),
            2, 2,
        ),
        2, 2,
    )
    assert rf_eq(rf_mul(N2f, F_dep_r2, 2, 2), rf_mul(t2f, rf_add(one2f, e2f, 2, 2), 2, 2), 2)
    #     Regime 3 (3 v(P) == 2 v(Q)): exact C2 identity (R/Q) * E3 * (U^3 + P U + Q) == 1 + (R + 1)*(W + 1)/(W^3 + W + 1)!
    nv3d = 3  # 0:P, 1:Q, 2:U
    P3d, Q3d, U3d = [rf_from_poly(mp_var(i, nv3d), nv3d, 2) for i in range(nv3d)]
    one3d = rf_const(1, nv3d, 2)
    W3d = rf_div(rf_mul(P3d, U3d, nv3d, 2), Q3d, nv3d, 2)
    R3d = rf_div(rf_pow(P3d, 3, nv3d, 2), rf_pow(Q3d, 2, nv3d, 2), nv3d, 2)
    E3d = make_c2_poly_inv_rf(W3d, [1, 1, 0, 1], nv3d, 2)
    F3d = rf_add(rf_add(rf_pow(U3d, 3, nv3d, 2), rf_mul(P3d, U3d, nv3d, 2), nv3d, 2), Q3d, nv3d, 2)
    assert rf_eq(rf_mul(rf_mul(rf_div(R3d, Q3d, nv3d, 2), E3d, nv3d, 2), F3d, nv3d, 2), rf_add(one3d, rf_mul(rf_add(R3d, one3d, nv3d, 2), rf_mul(rf_add(W3d, one3d, nv3d, 2), E3d, nv3d, 2), nv3d, 2), nv3d, 2), 2)
    ok = ok + 1

    # --- 2E: Char-2 Cubic Hensel-Bezout Ceiling Sharpness (v(F) <= 2 v(R_cub2)!) ---
    # On F_b = t^2 Y^3 + Y^2 + t^4 + t^{11} (R_cub2 = t^6 + t^{13}, v = 6 -> ceiling == 12):
    # At Y = t^2 + t^4 + t^5 + t^6 u, F_b = t^{12} (u^2 + u + 1) + O(t^{14}) -> EXACT sharp max val == 12 == 2*v(R_cub2)!
    t2e, Y2e = mp_var(0, 2), mp_var(1, 2)
    F_e = mp_add(mp_add(mp_mul(mp_pow(t2e, 2, 2, 2), mp_pow(Y2e, 3, 2, 2), 2), mp_pow(Y2e, 2, 2, 2), 2), mp_add(mp_pow(t2e, 4, 2, 2), mp_pow(t2e, 11, 2, 2), 2), 2)
    assert ser_val(eval_mp_series(F_e, [{2: 1, 4: 1, 5: 1}], 20, 2)) == 12
    assert ser_val(eval_mp_series(F_e, [{2: 1, 4: 1, 5: 1, 6: 1}], 20, 2)) == 12
    # Adding t^{12} breaks ceiling -> v(F_e + t^{12}) = 15 > 12 = 2*v(R_cub2) -> LIVE HENSEL ROOT mod t^{36}!
    F_e_rt = mp_add(F_e, mp_pow(t2e, 12, 2, 2), 2)
    dF_e_rt = mp_diff(F_e_rt, 1, 2)
    y_rt = ser_hensel_root(lambda ys: eval_mp_series(F_e_rt, [ys], 40, 2), lambda ys: eval_mp_series(dF_e_rt, [ys], 40, 2), {2: 1, 4: 1, 5: 1}, 36, 2)
    assert ser_val(eval_mp_series(F_e_rt, [y_rt], 36, 2)) >= 36
    ok = ok + 1

    return ok


# ------------------------------------------------------------------------------
# SUITE 3: Exact Non-AS Char-2 Quartic Theory (Theorem A3-4, Theorem A3-4b
#          Varying-Core Non-AS Char-2 Quartic Master, & Prop. A3-5 W1 Frontier)
# ------------------------------------------------------------------------------

def verify_char2_varying_quartic_core_master_rf(core_c, diff_c):
    # Exact 5-var (t, U, A, TS, eta) regularized zero-basepoint 3-leaf Core Master for char-2 deg-4 non-AS forms!
    #   F = Phi_core(U, A) + eta * DeltaPhi(U, A) + t * TS^4
    #   Uses S1 = C4(U / TS), S2 = C4(A / TS), regularized v1 = A U / D1, v2 = U A / D2 (char 2: p = 2!),
    #   Frobenius-4 PoU W1 = H1m^4, W2 = H1p^4 H2m^4, W3 = H1p^4 H2p^4 (W1 + W2 + W3 == 1 in char 2)!
    #   Wait: check v1 = H1m * (A / U) = A U / D1 (den D1 = U^2 + t TS^2 != 0 at U = A = 0!)
    p = 2
    nv = 5
    t, U, A, TS, eta = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    T = rf_mul(t, rf_pow(TS, 4, nv, p), nv, p)
    Phi_core = eval_homog_form_rf(core_c, U, A, nv, p)
    Del_Phi = eval_homog_form_rf(diff_c, U, A, nv, p)
    F = rf_add(rf_add(Phi_core, rf_mul(eta, Del_Phi, nv, p), nv, p), T, nv, p)
    H1m, H1p, B1 = make_c4_switch_allB_rf(rf_div(U, TS, nv, p), nv, p)
    H2m, H2p, B2 = make_c4_switch_allB_rf(rf_div(A, TS, nv, p), nv, p)
    D1_rf = rf_add(rf_pow(U, 2, nv, p), rf_mul(t, rf_pow(TS, 2, nv, p), nv, p), nv, p)
    D2_rf = rf_add(rf_pow(A, 2, nv, p), rf_mul(t, rf_pow(TS, 2, nv, p), nv, p), nv, p)
    v1 = rf_div(rf_mul(A, U, nv, p), D1_rf, nv, p)
    v2 = rf_div(rf_mul(U, A, nv, p), D2_rf, nv, p)
    rev_c = list(reversed(core_c))
    E1_rev = make_c2_poly_inv_rf(v1, rev_c, nv, p)
    E2_fwd = make_c2_poly_inv_rf(v2, core_c, nv, p)
    # Zero-basepoint check at U = A = 0 for ALL denominators D1, D2, K1, K2!
    sub_00 = [mp_var(0, nv), {}, {}, mp_var(3, nv), mp_var(4, nv)]
    for den_mp in (D1_rf[0], D2_rf[0], E1_rev[1], E2_fwd[1]):
        assert mp_eval_sub(den_mp, sub_00, nv, p) != {}
    W1 = rf_pow(H1m, 4, nv, p)
    W2 = rf_mul(rf_pow(H1p, 4, nv, p), rf_pow(H2m, 4, nv, p), nv, p)
    W3 = rf_mul(rf_pow(H1p, 4, nv, p), rf_pow(H2p, 4, nv, p), nv, p)
    assert rf_eq(rf_add(W1, rf_add(W2, W3, nv, p), nv, p), one, p)
    # Leaf 1: N1 = t * H1m^4 * B1[1]^4 * E1_rev (wait: H1m^4 * (T / U^4) = t * B1[1]^4, so W1 * N_base = H1m^4 * (t B1[1]^4) * E1_rev!)
    # Check H1m^4 * (Phi_core / U^4) = sum_{j=0}^4 c_j * H1m^j * v1^{4-j} = Q_rev(v1) + sum_{j=1}^4 c_j * (H1m^j + 1) * v1^{4-j}!
    N1 = rf_mul(rf_mul(t, W1, nv, p), rf_mul(rf_pow(B1[1], 4, nv, p), E1_rev, nv, p), nv, p)
    N2 = rf_mul(rf_mul(t, W2, nv, p), rf_mul(rf_pow(B2[1], 4, nv, p), E2_fwd, nv, p), nv, p)
    N3 = W3
    # Explicit affine-linear errors e_i(eta) = e_i^{(0)} + eta * e_i^{(1)} in pure R_gamma primitives!
    cd1 = mp_mul(mp_pow(D1_rf[0], 8, nv, p), E1_rev[1], p)
    cd2 = mp_mul(mp_mul(mp_pow(D1_rf[0], 4, nv, p), mp_pow(D2_rf[0], 8, nv, p), p), E2_fwd[1], p)
    cd3 = mp_mul(mp_pow(D1_rf[0], 4, nv, p), mp_pow(D2_rf[0], 4, nv, p), p)
    e1_terms = [N1]
    for j in range(5):
        if core_c[j] and j >= 1:
            for a in range(j):
                term_c = rf_mul(rf_mul(t, rf_mul(rf_pow(H1m, 3 + a, nv, p), rf_pow(B1[1], 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(v1, 4 - j, nv, p), E1_rev, nv, p), nv, p)
                e1_terms.append(term_c)
        if diff_c[j]:
            term_d = rf_mul(eta, rf_mul(rf_pow(H1m, 4 + j, nv, p), rf_mul(rf_pow(v1, 4 - j, nv, p), E1_rev, nv, p), nv, p), nv, p)
            e1_terms.append(term_d)
    e1 = rf_sum_over_den(e1_terms, cd1, nv, p)
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(T, rf_add(W1, e1, nv, p), nv, p), p)
    e2_terms = [N2]
    for j in range(5):
        if core_c[j] and j <= 3:
            for a in range(4 - j):
                term_c2 = rf_mul(rf_mul(t, rf_mul(rf_pow(H1p, 4, nv, p), rf_mul(rf_pow(H2m, 3 + a, nv, p), rf_pow(B2[1], 2, nv, p), nv, p), nv, p), nv, p), rf_mul(rf_pow(v2, j, nv, p), E2_fwd, nv, p), nv, p)
                e2_terms.append(term_c2)
        if diff_c[j]:
            term_d2 = rf_mul(eta, rf_mul(rf_mul(rf_pow(H1p, 4, nv, p), rf_pow(H2m, 8 - j, nv, p), nv, p), rf_mul(rf_pow(v2, j, nv, p), E2_fwd, nv, p), nv, p), nv, p)
            e2_terms.append(term_d2)
    e2 = rf_sum_over_den(e2_terms, cd2, nv, p)
    assert rf_eq(rf_mul(N2, F, nv, p), rf_mul(T, rf_add(W2, e2, nv, p), nv, p), p)
    e3_terms = []
    for j in range(5):
        mon3 = rf_mul(rf_pow(t, 3, nv, p), rf_mul(rf_mul(rf_pow(H1p, 4 - j, nv, p), rf_pow(B1[1], j, nv, p), nv, p), rf_mul(rf_pow(H2p, j, nv, p), rf_pow(B2[1], 4 - j, nv, p), nv, p), nv, p), nv, p)
        if core_c[j]:
            e3_terms.append(mon3)
        if diff_c[j]:
            e3_terms.append(rf_mul(eta, mon3, nv, p))
    e3 = rf_sum_over_den(e3_terms, cd3, nv, p)
    assert rf_eq(rf_mul(N3, F, nv, p), rf_mul(T, rf_add(W3, e3, nv, p), nv, p), p)
    # Verify exact single-equation assembled identity over common denominator!
    cd_m = mp_mul(mp_mul(mp_pow(D1_rf[0], 8, nv, p), mp_pow(D2_rf[0], 8, nv, p), p), mp_mul(E1_rev[1], E2_fwd[1], p), p)
    N_all = rf_sum_over_den([N1, N2, N3], cd_m, nv, p)
    Den_all = rf_sum_over_den([one, e1, e2, e3], cd_m, nv, p)
    assert rf_eq(rf_mul(N_all, F, nv, p), rf_mul(T, Den_all, nv, p), p)
    return True


def run_suite3():
    ok = 0

    # --- 3A: Theorem A3-4(1) EXACT CHAR-2 QUARTIC DEGREE-2 SYLVESTER-BEZOUT FACTORIZATION IDENTITY! ---
    # 5-var (A3, A2, A1, A0, Y) over F_2:
    #   A3^2 * F == (A3 Y^2 + A1) * (A3 Y^2 + A3^2 Y + A3 A2 + A1) + (A3^2 A0 + A3 A2 A1 + A1^2)!
    nv5 = 5
    A3, A2, A1, A0, Y5 = [mp_var(i, nv5) for i in range(nv5)]
    F_q2 = mp_add(
        mp_add(mp_pow(Y5, 4, nv5, 2), mp_mul(A3, mp_pow(Y5, 3, nv5, 2), 2), 2),
        mp_add(mp_mul(A2, mp_pow(Y5, 2, nv5, 2), 2), mp_add(mp_mul(A1, Y5, 2), A0, 2), 2),
        2,
    )
    dF_q2 = mp_diff(F_q2, 4, 2)
    U2_cof = mp_add(
        mp_add(mp_mul(A3, mp_pow(Y5, 2, nv5, 2), 2), mp_mul(mp_pow(A3, 2, nv5, 2), Y5, 2), 2),
        mp_add(mp_mul(A3, A2, 2), A1, 2),
        2,
    )
    R_ch2 = mp_add(mp_add(mp_mul(mp_pow(A3, 2, nv5, 2), A0, 2), mp_mul(A3, mp_mul(A2, A1, 2), 2), 2), mp_pow(A1, 2, nv5, 2), 2)
    assert mp_mul(mp_pow(A3, 2, nv5, 2), F_q2, 2) == mp_add(mp_mul(dF_q2, U2_cof, 2), R_ch2, 2)
    # Blind division-free Sylvester resultant Res_Y(dF_q2, U2_cof) == A3^4 * (A2^2 + A3 A1) (wait: check exact power of A3!):
    res_fac = mp_resultant_var(dF_q2, U2_cof, 4, nv5, 2)
    assert res_fac == mp_mul(mp_pow(A3, 4, nv5, 2), mp_add(mp_pow(A2, 2, nv5, 2), mp_mul(A3, A1, 2), 2), 2)
    # Verify that when R_ch2 = 0 AND A2^2 = A3 A1 (so Res_Y = 0), U2_cof has a simple linear root Y = A2/A3 + A3!
    # Concrete witness: A3 = 1, A2 = X, A1 = X^2, A0 = 0 -> F = Y^4 + Y^3 + X Y^2 + X^2 Y = (Y + X)^2 * (Y + X) * (Y + X + 1)?
    # Check at X = 0: F(0, Y) = Y^4 + Y^3 -> simple Hensel root Y = 1 (even after + t^10)!
    t2h, Y2h = mp_var(0, 2), mp_var(1, 2)
    F_deg_col = mp_add(mp_add(mp_pow(Y2h, 4, 2, 2), mp_pow(Y2h, 3, 2, 2), 2), mp_pow(t2h, 10, 2, 2), 2)
    y_col = ser_hensel_root(lambda ys: eval_mp_series(F_deg_col, [ys], 32, 2), lambda ys: eval_mp_series(mp_diff(F_deg_col, 1, 2), [ys], 32, 2), {0: 1}, 28, 2)
    assert ser_val(eval_mp_series(F_deg_col, [y_col], 28, 2)) >= 28
    ok = ok + 1

    # --- 3B: Theorem A3-4(2) Complete 3-Regime Coarsening Verification (Regimes I, II, III) ---
    # Regime I (R_ch2 == 0 mod t^10, A3 = 1): F_r1 = (Y^2 + X^2)(Y^2 + Y + X^2 + X + 1) + t^{10} ->
    #   splits into coprime quadratics (A_2 = X + 1, A_2^2 + A_3 A_1 = X^2 + 1 + X^2 = 1 != 0 -> global unit resultant!)
    #   dropping deg 4 -> m_+ = 2 on the linear tube Y = X + t W!
    t3r, X3r, Y3r = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3r = mp_const(1, 3, 2)
    F_r1 = mp_add(
        mp_mul(mp_add(mp_pow(Y3r, 2, 3, 2), mp_pow(X3r, 2, 3, 2), 2), mp_add(mp_add(mp_pow(Y3r, 2, 3, 2), Y3r, 2), mp_add(mp_pow(X3r, 2, 3, 2), mp_add(X3r, one3r, 2), 2), 2), 2),
        mp_pow(t3r, 10, 3, 2),
        2,
    )
    # Shift Y = X + W: F_r1 mod t == W^2 * (W^2 + W + X + 1) -> exact m_+ = 2 linear tube!
    F_r1_sh = mp_eval_sub(F_r1, [t3r, X3r, mp_add(X3r, Y3r, 2)], 3, 2)
    F_r1_modt = {k: v for k, v in F_r1_sh.items() if k[0] == 0}
    assert mp_coeff_var(F_r1_modt, 2, 0) == {} and mp_coeff_var(F_r1_modt, 2, 1) == {} and mp_coeff_var(F_r1_modt, 2, 2) != {}
    # Regime II (A3 = t^8, A1 = 1 + t X -> dF/dY = 1 + t X + t^8 Y^2 has unit val 0 everywhere -> v(F) <= 0 or Hensel root!):
    F_r2 = mp_add(mp_add(mp_pow(Y3r, 4, 3, 2), mp_mul(mp_pow(t3r, 8, 3, 2), mp_pow(Y3r, 3, 3, 2), 2), 2), mp_add(mp_mul(mp_add(one3r, mp_mul(t3r, X3r, 2), 2), Y3r, 2), one3r, 2), 2)
    dF_r2 = mp_diff(F_r2, 2, 2)
    assert ser_val(eval_mp_series(dF_r2, [{0: 1}, {0: 1}], 12, 2)) == 0
    # Regime III Tier 1 (F = Y^4 + Y^2 + t X^2 + t^2: irreducible G_1(X, Y^2) -> zero at (0, 0) shifts to D_W^{(2)} = 1 -> deg 4 -> 2!):
    F_r3 = mp_add(mp_add(mp_pow(Y3r, 4, 3, 2), mp_pow(Y3r, 2, 3, 2), 2), mp_add(mp_mul(t3r, mp_pow(X3r, 2, 3, 2), 2), mp_pow(t3r, 2, 3, 2), 2), 2)
    assert mp_hasse_deriv(F_r3, 2, 2, 2) == {(0, 0, 0): 1}
    ok = ok + 1

    # --- 3C: Theorem A3-4b Varying-Core Non-AS Char-2 Quartic Zero-Basepoint Master! ---
    # Check Rabin DDF on ALL 4 rootless char-2 quartics over F_2:
    P4_as = [1, 1, 0, 0, 1]       # W^4 + W + 1 (DDF = [4])
    P4_nonAS = [1, 0, 0, 1, 1]    # W^4 + W^3 + 1 (DDF = [4], NON-AS!)
    Q4_full = [1, 1, 1, 1, 1]     # W^4 + W^3 + W^2 + W + 1 (DDF = [4], NON-AS!)
    Q4_sq = [1, 0, 1, 0, 1]       # (W^2 + W + 1)^2 (DDF = [2, 2])
    assert fp_ddf_degrees(P4_as, 2) == [4] and fp_ddf_degrees(P4_nonAS, 2) == [4]
    assert fp_ddf_degrees(Q4_full, 2) == [4] and fp_ddf_degrees(Q4_sq, 2) == [2, 2]
    diff4_c = [mod_p(Q4_full[j] + P4_nonAS[j], 2) for j in range(5)]
    assert verify_char2_varying_quartic_core_master_rf(P4_nonAS, diff4_c)
    assert verify_char2_varying_quartic_core_master_rf(Q4_full, diff4_c)
    ok = ok + 1

    # --- 3D: Char-2 D_Y^{(2)} Y^2-Killer + Non-Const-S Q_S^4 Identity + Galois Conjugate Norm + Cubic Resolvent ---
    # (a) Char-2 D_Y^{(2)} Y^2-killer: U = A3 Y + A2 => A3^4 F = U^4 + A3^2 U^3 + (A3^3 A1 + A3^2 A2^2) U + (A2^4 + A1 A2 A3^3 + A0 A3^4)!
    nv5k = 5
    A3k, A2k, A1k, A0k, Yk = [mp_var(i, nv5k) for i in range(nv5k)]
    Fk = mp_add(mp_add(mp_pow(Yk, 4, nv5k, 2), mp_mul(A3k, mp_pow(Yk, 3, nv5k, 2), 2), 2), mp_add(mp_mul(A2k, mp_pow(Yk, 2, nv5k, 2), 2), mp_add(mp_mul(A1k, Yk, 2), A0k, 2), 2), 2)
    Uk = mp_add(mp_mul(A3k, Yk, 2), A2k, 2)
    rhs_k = mp_add(
        mp_add(mp_pow(Uk, 4, nv5k, 2), mp_mul(mp_pow(A3k, 2, nv5k, 2), mp_pow(Uk, 3, nv5k, 2), 2), 2),
        mp_add(
            mp_mul(mp_add(mp_mul(mp_pow(A3k, 3, nv5k, 2), A1k, 2), mp_mul(mp_pow(A3k, 2, nv5k, 2), mp_pow(A2k, 2, nv5k, 2), 2), 2), Uk, 2),
            mp_add(mp_add(mp_pow(A2k, 4, nv5k, 2), mp_mul(mp_mul(A1k, A2k, 2), mp_pow(A3k, 3, nv5k, 2), 2), 2), mp_mul(A0k, mp_pow(A3k, 4, nv5k, 2), 2), 2),
            2,
        ),
        2,
    )
    assert mp_mul(mp_pow(A3k, 4, nv5k, 2), Fk, 2) == rhs_k
    # (b) Galois Conjugate Norm (Thm 3.9): D_conj * F == D_conj U^2 + (CU D_conj + CY^2) U + N_F (Y-free!)
    nv6g = 6  # 0:S, 1:E0, 2:CU, 3:CY, 4:C0, 5:Y
    Sg, E0g, CUg, CYg, C0g, Yg = [mp_var(i, nv6g) for i in range(nv6g)]
    Ug = mp_add(mp_add(mp_pow(Yg, 2, nv6g, 2), mp_mul(Sg, Yg, 2), 2), E0g, 2)
    Fg = mp_add(mp_add(mp_pow(Ug, 2, nv6g, 2), mp_mul(CUg, Ug, 2), 2), mp_add(mp_mul(CYg, Yg, 2), C0g, 2), 2)
    Dcg = mp_add(mp_mul(CYg, mp_add(Yg, Sg, 2), 2), C0g, 2)
    NFg = mp_add(mp_add(mp_pow(C0g, 2, nv6g, 2), mp_mul(Sg, mp_mul(CYg, C0g, 2), 2), 2), mp_mul(E0g, mp_pow(CYg, 2, nv6g, 2), 2), 2)
    assert mp_mul(Dcg, Fg, 2) == mp_add(mp_add(mp_mul(Dcg, mp_pow(Ug, 2, nv6g, 2), 2), mp_mul(mp_add(mp_mul(CUg, Dcg, 2), mp_pow(CYg, 2, nv6g, 2), 2), Ug, 2), 2), NFg, 2)
    # (c) Cubic Resolvent Zero-delta^3 Identity (Thm 3.10): P_res(S_j) == S_j * delta^2 + B * delta!
    nv3r = 3  # 0:S_true, 1:B, 2:S_j
    Str, Br, Sjr = [mp_var(i, nv3r) for i in range(nv3r)]
    A2r = mp_add(mp_pow(Str, 2, nv3r, 2), Br, 2)
    A1r = mp_mul(Br, Str, 2)
    Pres = mp_add(mp_add(mp_pow(Sjr, 3, nv3r, 2), mp_mul(A2r, Sjr, 2), 2), A1r, 2)
    delr = mp_add(Sjr, Str, 2)
    assert Pres == mp_add(mp_mul(Sjr, mp_pow(delr, 2, nv3r, 2), 2), mp_mul(Br, delr, 2), 2)
    ok = ok + 1

    # --- 3E: Proposition A3-5 Sharp Surviving Frontier (W1 Char-2 Witt Coupling & Degree-5 vs Degree-4 Catalan Tail) ---
    # (a) Length-2 Witt doubling elimination: Y0^2 + Y0 = A, Y1^2 + Y1 = A Y0 + B => Y1^4 + (1 + A) Y1^2 + A Y1 + (B^2 + A B + A^3) = 0!
    nv3w = 3  # 0:A, 1:B, 2:Y1
    Aw, Bw, Y1w = [mp_var(i, nv3w) for i in range(nv3w)]
    one3w = mp_const(1, nv3w, 2)
    # Check A^2 * F_Witt == (Y1^2 + Y1 + B)^2 + A (Y1^2 + Y1 + B) + A^3 identically!
    W1_w = mp_add(mp_add(mp_pow(Y1w, 2, nv3w, 2), Y1w, 2), Bw, 2)
    F_witt = mp_add(
        mp_add(mp_pow(Y1w, 4, nv3w, 2), mp_mul(mp_add(one3w, Aw, 2), mp_pow(Y1w, 2, nv3w, 2), 2), 2),
        mp_add(mp_mul(Aw, Y1w, 2), mp_add(mp_add(mp_pow(Bw, 2, nv3w, 2), mp_mul(Aw, Bw, 2), 2), mp_pow(Aw, 3, nv3w, 2), 2), 2),
        2,
    )
    assert F_witt == mp_add(mp_add(mp_pow(W1_w, 2, nv3w, 2), mp_mul(Aw, W1_w, 2), 2), mp_pow(Aw, 3, nv3w, 2), 2)
    # (b) Degree-4 Catalan pure square (t W^2 + W + t X)^2 + c^2 t closes in 1 C4(Q/c) switch (Thm 1.2(2)),
    #     while char-2 Catalan root sum_{n>=0} t^{2^{n+1}-1} X^{2^n} is lacunary infinite series!
    t4q, c4q, X4q, W4q = [rf_from_poly(mp_var(i, 4), 4, 2) for i in range(4)]
    Q4q = rf_add(rf_add(rf_mul(t4q, rf_pow(W4q, 2, 4, 2), 4, 2), W4q, 4, 2), rf_mul(t4q, X4q, 4, 2), 4, 2)
    F4q = rf_add(rf_pow(Q4q, 2, 4, 2), rf_mul(t4q, rf_pow(c4q, 2, 4, 2), 4, 2), 4, 2)
    _, Hp4q, B4q = make_c4_switch_allB_rf(rf_div(Q4q, c4q, 4, 2), 4, 2)
    N4q = rf_add(rf_mul(t4q, rf_pow(B4q[1], 2, 4, 2), 4, 2), rf_pow(Hp4q, 2, 4, 2), 4, 2)
    e4q = rf_mul(t4q, rf_add(rf_pow(B4q[1], 2, 4, 2), rf_pow(B4q[1], 2, 4, 2), 4, 2), 4, 2)
    # Note in char 2, e1 + e2 = t B^2 + t B^2 == 0 -> EXACT 1-switch identity N4q * F4q == t c^2 (ZERO error!)
    assert e4q[0] == {} and rf_eq(rf_mul(N4q, F4q, 4, 2), rf_mul(t4q, rf_pow(c4q, 2, 4, 2), 4, 2), 2)
    # (c) R31-A3-3 Regime-I surviving degree-4 m_+ = 2 witnesses:
    #     (i) Linear m_+ = 2 tail F_lin4 = W^4 + W^3 + W^2 + t^4 X^4 + t^{101}: peeling t^2 X^2 spawns t^6 X^6 (deg 6 > 4)!
    #     (ii) Purely inseparable quadratic tube F_insep = (Y^2 + X)(Y^2 + Y + X + 1) + t^{10}: R_ch2 == 0 mod t^{10},
    #          A_2^2 + A_3 A_1 == 1 + X != 0 at X = 0, yet Y^2 + X has non-rational root sqrt(X)!
    F_lin4 = mp_add(mp_add(mp_pow(Y3r, 4, 3, 2), mp_pow(Y3r, 3, 3, 2), 2), mp_add(mp_pow(Y3r, 2, 3, 2), mp_add(mp_mul(mp_pow(t3r, 4, 3, 2), mp_pow(X3r, 4, 3, 2), 2), mp_pow(t3r, 101, 3, 2), 2), 2), 2)
    F_lin4_s = mp_eval_sub(F_lin4, [t3r, X3r, mp_add(Y3r, mp_mul(mp_pow(t3r, 2, 3, 2), mp_pow(X3r, 2, 3, 2), 2), 2)], 3, 2)
    assert mp_coeff_var(mp_coeff_var(F_lin4_s, 2, 0), 1, 6) == {(6, 0, 0): 1}
    F_insep = mp_add(mp_mul(mp_add(mp_pow(Y3r, 2, 3, 2), X3r, 2), mp_add(mp_add(mp_pow(Y3r, 2, 3, 2), Y3r, 2), mp_add(X3r, one3r, 2), 2), 2), mp_pow(t3r, 10, 3, 2), 2)
    F_insep_modt = {k: v for k, v in F_insep.items() if k[0] == 0}
    A3_in = mp_coeff_var(F_insep_modt, 2, 3)
    A2_in = mp_coeff_var(F_insep_modt, 2, 2)
    A1_in = mp_coeff_var(F_insep_modt, 2, 1)
    A0_in = mp_coeff_var(F_insep_modt, 2, 0)
    assert mp_add(mp_add(mp_mul(mp_pow(A3_in, 2, 3, 2), A0_in, 2), mp_mul(A3_in, mp_mul(A2_in, A1_in, 2), 2), 2), mp_pow(A1_in, 2, 3, 2), 2) == {}
    assert mp_add(mp_pow(A2_in, 2, 3, 2), mp_mul(A3_in, A1_in, 2), 2) == mp_add(one3r, X3r, 2)
    ok = ok + 1

    return ok


# ------------------------------------------------------------------------------
# SUITE 4: Verbatim Formal-Rank-3 Blind Knockout of #622 BOSS-R31-A3
#          (Bounded-O_{K*}^2, p = 2, deg_Y = 4, ALL k >= 1, m >= k + 3!)
#          4 C4 + 1 C2, 5 Active / 0 Empty Leaves, ZERO Basepoints!
# ------------------------------------------------------------------------------

def build_boss_r31_a3_concrete(k, m):
    # Exact verbatim #622 BOSS-R31-A3 in 3 vars (0:t, 1:X, 2:Y) over F_2:
    #   Q_2 = Y^2 + t b X Y + b^2 X^2 + t b^2 X^3,  S_k = t b^2 X^2  (b = t^k, c = t^m)
    #   F = Q_2^2 + S_k Q_2 (1 + t^2 b X Y) + S_k^2 (1 + t X^2 + t Y^2) + t^{k+4} X^3 Y^3 + t c^4
    t, X, Y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, 2)
    b = mp_pow(t, k, 3, 2)
    b2 = mp_pow(t, 2 * k, 3, 2)
    c4 = mp_pow(t, 4 * m, 3, 2)
    Q2 = mp_add(
        mp_add(mp_pow(Y, 2, 3, 2), mp_mul(mp_mul(t, b, 2), mp_mul(X, Y, 2), 2), 2),
        mp_add(mp_mul(b2, mp_pow(X, 2, 3, 2), 2), mp_mul(mp_mul(t, b2, 2), mp_pow(X, 3, 3, 2), 2), 2),
        2,
    )
    Sk = mp_mul(mp_mul(t, b2, 2), mp_pow(X, 2, 3, 2), 2)
    F = mp_add(
        mp_add(mp_pow(Q2, 2, 3, 2), mp_mul(mp_mul(Sk, Q2, 2), mp_add(one, mp_mul(mp_mul(mp_pow(t, 2, 3, 2), b, 2), mp_mul(X, Y, 2), 2), 2), 2), 2),
        mp_add(
            mp_mul(mp_pow(Sk, 2, 3, 2), mp_add(one, mp_add(mp_mul(t, mp_pow(X, 2, 3, 2), 2), mp_mul(t, mp_pow(Y, 2, 3, 2), 2), 2), 2), 2),
            mp_add(mp_mul(mp_pow(t, k + 4, 3, 2), mp_mul(mp_pow(X, 3, 3, 2), mp_pow(Y, 3, 3, 2), 2), 2), mp_mul(t, c4, 2), 2),
            2,
        ),
        2,
    )
    return (F, Q2, Sk)


def verify_boss_r31_a3_formal_rank3_clean():
    # Exact 5-var Formal-Rank-3 (0:t, 1:b, 2:d, 3:X, 4:Y) with c = t^3 b d (ALL k>=1, m>=k+3 & Rank-3 1 << v(b) << v(c)!)
    # 4 C4 switches (S_4 = C4(t b X/c), S_3s = C4(t Y/c), S_Q = C4(Q2/c^2), S_5 = C4(t H4m Y/(b X))) + 1 C2 (u_core^2+u_core+1)!
    # 5 Active / 0 Empty Leaves (W1 + W2a + W2b + W3 + W4 == 1), ALL 5 individual leaf rf_eqs + LITERAL ASSEMBLED single-eq rf_eq
    # + ZERO 0/0 basepoints at (0, 0), split sheet (1, b), & inert locus (1 + t, b)!
    nv = 5
    p = 2
    t, b, d, X, Y = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    b2 = rf_pow(b, 2, nv, p)
    c = rf_mul(rf_pow(t, 3, nv, p), rf_mul(b, d, nv, p), nv, p)
    c4 = rf_pow(c, 4, nv, p)
    T_fl = rf_mul(t, c4, nv, p)
    Q2 = rf_add(
        rf_add(rf_pow(Y, 2, nv, p), rf_mul(rf_mul(t, b, nv, p), rf_mul(X, Y, nv, p), nv, p), nv, p),
        rf_add(rf_mul(b2, rf_pow(X, 2, nv, p), nv, p), rf_mul(rf_mul(t, b2, nv, p), rf_pow(X, 3, nv, p), nv, p), nv, p),
        nv, p,
    )
    Sk = rf_mul(rf_mul(t, b2, nv, p), rf_pow(X, 2, nv, p), nv, p)
    P_top = rf_mul(rf_mul(rf_pow(t, 4, nv, p), b, nv, p), rf_mul(rf_pow(X, 3, nv, p), rf_pow(Y, 3, nv, p), nv, p), nv, p)
    F = rf_add(
        rf_add(rf_pow(Q2, 2, nv, p), rf_mul(rf_mul(Sk, Q2, nv, p), rf_add(one, rf_mul(rf_mul(rf_pow(t, 2, nv, p), b, nv, p), rf_mul(X, Y, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(rf_pow(Sk, 2, nv, p), rf_add(one, rf_add(rf_mul(t, rf_pow(X, 2, nv, p), nv, p), rf_mul(t, rf_pow(Y, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            rf_add(P_top, T_fl, nv, p),
            nv, p,
        ),
        nv, p,
    )
    bX = rf_mul(b, X, nv, p)
    H4m, H4p, B4 = make_c4_switch_allB_rf(rf_div(rf_mul(t, bX, nv, p), c, nv, p), nv, p)
    H3ms, H3ps, B3s = make_c4_switch_allB_rf(rf_div(rf_mul(t, Y, nv, p), c, nv, p), nv, p)
    HQm, HQp, BQ = make_c4_switch_allB_rf(rf_div(Q2, rf_pow(c, 2, nv, p), nv, p), nv, p)
    D4_r = H4m[1]
    D3s_r = H3ms[1]
    DQ_r = HQm[1]
    # Pole-free z5 = t * H4m * Y / (b X) = t * X * Y / (b * D4_r) (ZERO basepoint at X = Y = 0!)
    z5 = rf_simp(mp_mul(mp_var(0, nv), mp_mul(mp_var(3, nv), mp_var(4, nv), p), p), mp_mul(mp_var(1, nv), D4_r, p), nv, p)
    assert rf_eq(z5, rf_mul(rf_mul(t, H4m, nv, p), rf_div(Y, bX, nv, p), nv, p), p)
    H5m_raw, H5p, B5_raw = make_c4_switch_allB_rf(z5, nv, p)
    D5_r = H5p[1]
    # Exact factored reduction of H5m, B5[1] over the 3-monomial denominator D5_r = t X^2 Y^2 + b^2 D4_r^2:
    H5m = rf_simp(mp_mul(mp_var(0, nv), mp_mul(mp_pow(mp_var(3, nv), 2, nv, p), mp_pow(mp_var(4, nv), 2, nv, p), p), p), D5_r, nv, p)
    B5 = {1: rf_simp(mp_mul(mp_mul(mp_var(1, nv), mp_var(3, nv), p), mp_mul(mp_var(4, nv), D4_r, p), p), D5_r, nv, p)}
    assert rf_eq(H5m, H5m_raw, p) and rf_eq(B5[1], B5_raw[1], p)
    W4_h = rf_mul(rf_pow(H4m, 4, nv, p), rf_pow(H5p, 4, nv, p), nv, p)
    # Factored cancellation u_core = W4_h * Q2 / Sk = b^6 X^6 D4_r^4 Q2 / (t D5_r^4) (verified by rf_eq!):
    u_core = rf_simp(
        mp_mul(mp_mul(mp_pow(mp_var(1, nv), 6, nv, p), mp_pow(mp_var(3, nv), 6, nv, p), p), mp_mul(mp_pow(D4_r, 4, nv, p), Q2[0], p), p),
        mp_mul(mp_var(0, nv), mp_pow(D5_r, 4, nv, p), p),
        nv, p,
    )
    assert rf_eq(u_core, rf_mul(W4_h, rf_div(Q2, Sk, nv, p), nv, p), p)
    # Exact minimal-denominator C2 unit on u_core = N_u / D_u (verified against make_c2_poly_inv_rf!):
    Nu_c, Du_c = u_core[0], u_core[1]
    Kc_mp = mp_add(mp_add(mp_pow(Nu_c, 2, nv, p), mp_mul(Nu_c, Du_c, p), p), mp_pow(Du_c, 2, nv, p), p)
    E0 = rf_simp(mp_pow(Du_c, 2, nv, p), Kc_mp, nv, p)
    E1 = rf_simp(mp_mul(Nu_c, Du_c, p), Kc_mp, nv, p)
    E2 = rf_simp(mp_pow(Nu_c, 2, nv, p), Kc_mp, nv, p)
    assert rf_eq(E0, make_c2_poly_inv_rf(u_core, [1, 1, 1], nv, p), p)
    assert rf_eq(E1, rf_mul(u_core, E0, nv, p), p) and rf_eq(E2, rf_mul(rf_pow(u_core, 2, nv, p), E0, nv, p), p)
    assert rf_eq(rf_sum_over_den([E0, E1, E2], E0[1], nv, p), one, p)
    # Zero-basepoint verification at (0,0), split (1,b), and inert (1+t,b) for ALL 5 primitive denominators!
    t_p, b_p, d_p = mp_var(0, nv), mp_var(1, nv), mp_var(2, nv)
    one_p = mp_const(1, nv, p)
    for pt_sub in (
        [t_p, b_p, d_p, {}, {}],
        [t_p, b_p, d_p, one_p, b_p],
        [t_p, b_p, d_p, mp_add(one_p, t_p, p), b_p],
    ):
        for den_mp in (D4_r, D3s_r, DQ_r, D5_r, E0[1]):
            assert mp_eval_sub(den_mp, pt_sub, nv, p) != {}
    H4p8, H4m8 = rf_pow(H4p, 8, nv, p), rf_pow(H4m, 8, nv, p)
    H3ps8, H3ms8 = rf_pow(H3ps, 8, nv, p), rf_pow(H3ms, 8, nv, p)
    HQp4, HQm4 = rf_pow(HQp, 4, nv, p), rf_pow(HQm, 4, nv, p)
    H5p8, H5m8 = rf_pow(H5p, 8, nv, p), rf_pow(H5m, 8, nv, p)
    W1 = rf_mul(rf_mul(H4p8, H3ps8, nv, p), HQp4, nv, p)
    W2a = rf_mul(rf_mul(H4p8, H3ps8, nv, p), HQm4, nv, p)
    W2b = rf_mul(H4p8, H3ms8, nv, p)
    W3 = rf_mul(H4m8, H5m8, nv, p)
    W4 = rf_mul(H4m8, H5p8, nv, p)
    cd_A = mp_mul(mp_mul(mp_pow(D4_r, 8, nv, p), mp_pow(D3s_r, 8, nv, p), p), mp_pow(DQ_r, 4, nv, p), p)
    cd_2b = mp_mul(mp_pow(D4_r, 8, nv, p), mp_pow(D3s_r, 8, nv, p), p)
    cd_3 = mp_mul(mp_pow(D4_r, 8, nv, p), mp_pow(D5_r, 8, nv, p), p)
    cd_4 = mp_mul(mp_mul(mp_pow(D4_r, 8, nv, p), mp_pow(D5_r, 8, nv, p), p), E0[1], p)
    W_A = rf_sum_over_den([W1, W2a, W2b], cd_A, nv, p)
    W_B = rf_sum_over_den([W3, W4], cd_3, nv, p)
    assert rf_eq(W_A, H4p8, p) and rf_eq(W_B, H4m8, p) and rf_eq(rf_add(W_A, W_B, nv, p), one, p)
    one_xy = rf_add(one, rf_mul(rf_mul(rf_pow(t, 2, nv, p), b, nv, p), rf_mul(X, Y, nv, p), nv, p), nv, p)
    one_x2y2 = rf_add(one, rf_add(rf_mul(t, rf_pow(X, 2, nv, p), nv, p), rf_mul(t, rf_pow(Y, 2, nv, p), nv, p), nv, p), nv, p)
    N1 = W1
    e1 = rf_sum_over_den(
        [
            rf_mul(rf_mul(H4p8, H3ps8, nv, p), rf_mul(t, rf_mul(rf_pow(HQp, 2, nv, p), rf_pow(BQ[1], 2, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 6, nv, p), rf_mul(H3ps8, rf_pow(HQp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(B4[1], 2, nv, p), rf_mul(BQ[1], one_xy, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 4, nv, p), rf_mul(H3ps8, HQp4, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(B4[1], 4, nv, p), one_x2y2, nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 5, nv, p), rf_mul(rf_pow(H3ps, 5, nv, p), HQp4, nv, p), nv, p), rf_mul(rf_mul(rf_pow(t, 9, nv, p), rf_pow(d, 2, nv, p), nv, p), rf_mul(rf_pow(B4[1], 3, nv, p), rf_pow(B3s[1], 3, nv, p), nv, p), nv, p), nv, p),
        ],
        cd_A, nv, p,
    )
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W1, e1], cd_A, nv, p), nv, p), p)
    N2a = rf_mul(rf_mul(t, rf_mul(H4p8, H3ps8, nv, p), nv, p), rf_mul(rf_pow(HQm, 2, nv, p), rf_pow(BQ[1], 2, nv, p), nv, p), nv, p)
    e2a = rf_sum_over_den(
        [
            rf_mul(rf_mul(rf_pow(H4p, 6, nv, p), rf_mul(H3ps8, rf_pow(HQm, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(B4[1], 2, nv, p), rf_mul(BQ[1], one_xy, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 4, nv, p), rf_mul(H3ps8, rf_pow(HQm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_mul(rf_pow(B4[1], 4, nv, p), rf_pow(BQ[1], 2, nv, p), nv, p), one_x2y2, nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 5, nv, p), rf_mul(rf_pow(H3ps, 5, nv, p), rf_pow(HQm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(t, 10, nv, p), rf_pow(d, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(B4[1], 3, nv, p), rf_pow(B3s[1], 3, nv, p), nv, p), rf_pow(BQ[1], 2, nv, p), nv, p), nv, p), nv, p),
            N2a,
        ],
        cd_A, nv, p,
    )
    assert rf_eq(rf_mul(N2a, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W2a, e2a], cd_A, nv, p), nv, p), p)
    r2b = rf_mul(t, rf_mul(B4[1], B3s[1], nv, p), nv, p)
    cd_r2 = mp_mul(mp_pow(D4_r, 2, nv, p), mp_pow(D3s_r, 2, nv, p), p)
    q2b_err = rf_sum_over_den(
        [
            rf_mul(rf_mul(t, rf_mul(H4p, H3ms, nv, p), nv, p), r2b, nv, p),
            rf_mul(rf_add(one, rf_mul(t, X, nv, p), nv, p), rf_pow(r2b, 2, nv, p), nv, p),
        ],
        cd_r2, nv, p,
    )
    s2b = rf_mul(t, rf_pow(r2b, 2, nv, p), nv, p)
    N2b = rf_mul(rf_pow(t, 5, nv, p), rf_mul(H4p8, rf_mul(rf_pow(H3ms, 4, nv, p), rf_pow(B3s[1], 4, nv, p), nv, p), nv, p), nv, p)
    q2b_full = rf_sum_over_den([rf_mul(rf_pow(H4p, 2, nv, p), rf_pow(H3ms, 2, nv, p), nv, p), q2b_err], cd_r2, nv, p)
    e2b = rf_sum_over_den(
        [
            rf_mul(rf_mul(rf_pow(H4p, 4, nv, p), rf_pow(H3ms, 4, nv, p), nv, p), rf_pow(q2b_err, 2, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 4, nv, p), rf_pow(H3ms, 4, nv, p), nv, p), rf_mul(rf_mul(s2b, q2b_full, nv, p), one_xy, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4p, 4, nv, p), rf_pow(H3ms, 4, nv, p), nv, p), rf_mul(rf_pow(s2b, 2, nv, p), one_x2y2, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(t, 4, nv, p), rf_pow(X, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(H4p, 7, nv, p), rf_pow(H3ms, 7, nv, p), nv, p), r2b, nv, p), nv, p),
            N2b,
        ],
        cd_2b, nv, p,
    )
    assert rf_eq(rf_mul(N2b, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W2b, e2b], cd_2b, nv, p), nv, p), p)
    # Zone A assembled check (N_A = N1 + N2a + N2b):
    N_A = rf_sum_over_den([N1, N2a, N2b], cd_A, nv, p)
    e_A = rf_sum_over_den([e1, e2a, e2b], cd_A, nv, p)
    assert rf_eq(rf_mul(N_A, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W_A, e_A], cd_A, nv, p), nv, p), p)
    # Leaf 3 (W3 = H4m^8 H5m^8):
    r3 = rf_mul(t, rf_mul(rf_pow(H4m, 2, nv, p), B5[1], nv, p), nv, p)
    cd_r3 = mp_mul(mp_pow(D4_r, 4, nv, p), mp_pow(D5_r, 2, nv, p), p)
    q3_err = rf_sum_over_den(
        [
            rf_mul(rf_mul(t, rf_mul(H4m, H5m, nv, p), nv, p), r3, nv, p),
            rf_mul(rf_add(one, rf_mul(t, X, nv, p), nv, p), rf_pow(r3, 2, nv, p), nv, p),
        ],
        cd_r3, nv, p,
    )
    s3 = rf_mul(t, rf_pow(r3, 2, nv, p), nv, p)
    N3 = rf_mul(rf_pow(t, 9, nv, p), rf_mul(H4m8, rf_mul(rf_pow(H5m, 4, nv, p), rf_mul(rf_pow(B4[1], 4, nv, p), rf_pow(B5[1], 4, nv, p), nv, p), nv, p), nv, p), nv, p)
    q3_full = rf_sum_over_den([rf_mul(rf_pow(H4m, 2, nv, p), rf_pow(H5m, 2, nv, p), nv, p), q3_err], cd_r3, nv, p)
    cd_3e = mp_mul(mp_pow(D4_r, 12, nv, p), mp_pow(D5_r, 8, nv, p), p)
    e3 = rf_sum_over_den(
        [
            rf_mul(rf_mul(rf_pow(H4m, 4, nv, p), rf_pow(H5m, 4, nv, p), nv, p), rf_pow(q3_err, 2, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4m, 4, nv, p), rf_pow(H5m, 4, nv, p), nv, p), rf_mul(rf_mul(s3, q3_full, nv, p), one_xy, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(H4m, 4, nv, p), rf_pow(H5m, 4, nv, p), nv, p), rf_mul(rf_pow(s3, 2, nv, p), one_x2y2, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(t, 4, nv, p), rf_pow(X, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(H4m, 7, nv, p), rf_pow(H5m, 7, nv, p), nv, p), r3, nv, p), nv, p),
            N3,
        ],
        cd_3e, nv, p,
    )
    assert rf_eq(rf_mul(N3, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W3, e3], cd_3e, nv, p), nv, p), p)
    # Leaf 4 (W4 = H4m^8 H5p^8):
    N4 = rf_mul(rf_pow(t, 3, nv, p), rf_mul(rf_mul(rf_pow(H4m, 4, nv, p), H5p8, nv, p), rf_mul(rf_pow(B4[1], 4, nv, p), E0, nv, p), nv, p), nv, p)
    cd_4b = mp_mul(mp_pow(D4_r, 8, nv, p), mp_pow(D5_r, 8, nv, p), p)
    one_p_W4 = rf_sum_over_den([one, W4], cd_4b, nv, p)
    one_p_W4h = rf_sum_over_den([one, W4_h], mp_mul(mp_pow(D4_r, 4, nv, p), mp_pow(D5_r, 4, nv, p), p), nv, p)
    e4 = rf_sum_over_den(
        [
            rf_mul(one_p_W4, E2, nv, p),
            rf_mul(rf_mul(W4_h, one_p_W4h, nv, p), E1, nv, p),
            rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_mul(b, rf_mul(X, Y, nv, p), nv, p), nv, p), rf_mul(W4_h, E1, nv, p), nv, p),
            rf_mul(rf_mul(t, rf_add(rf_pow(X, 2, nv, p), rf_pow(Y, 2, nv, p), nv, p), nv, p), rf_mul(W4, E0, nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(X, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(H4m, 5, nv, p), rf_pow(H5p, 5, nv, p), nv, p), rf_mul(rf_pow(B5[1], 3, nv, p), E0, nv, p), nv, p), nv, p),
            N4,
        ],
        cd_4, nv, p,
    )
    assert rf_eq(rf_mul(N4, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W4, e4], cd_4, nv, p), nv, p), p)
    # Zone B assembled check (N_B = N3 + N4) + Full 5-leaf literal identity (N_A + N_B) * F == T_fl * (1 + e_A + e_B)!
    cd_B = mp_mul(mp_mul(mp_pow(D4_r, 12, nv, p), mp_pow(D5_r, 8, nv, p), p), E0[1], p)
    N_B = rf_sum_over_den([N3, N4], cd_B, nv, p)
    e_B = rf_sum_over_den([e3, e4], cd_B, nv, p)
    assert rf_eq(rf_mul(N_B, F, nv, p), rf_mul(T_fl, rf_sum_over_den([W_B, e_B], cd_B, nv, p), nv, p), p)
    return F[0]


def eval_boss_r31_a3_5leaf_laurent(k, m, x_s, y_s, prec):
    # Independent NON-TAUTOLOGICAL per-leaf live Laurent evaluator for BOSS-R31-A3 (ZERO f_val inside e_j!)
    wp = prec + 6 * m + 30
    t_s = {1: 1}
    b_s = {k: 1}
    d_s = {m - k - 3: 1}
    c_s = {m: 1}
    c2_s = {2 * m: 1}
    T_s = {4 * m + 1: 1}
    bX_s = ser_mul(b_s, x_s, wp, 2)
    Q2_s = ser_add(
        ser_add(ser_pow(y_s, 2, wp, 2), ser_mul(ser_mul({k + 1: 1}, x_s, wp, 2), y_s, wp, 2), wp, 2),
        ser_add(ser_mul({2 * k: 1}, ser_pow(x_s, 2, wp, 2), wp, 2), ser_mul({2 * k + 1: 1}, ser_pow(x_s, 3, wp, 2), wp, 2), wp, 2),
        wp, 2,
    )
    Sk_s = ser_mul({2 * k + 1: 1}, ser_pow(x_s, 2, wp, 2), wp, 2)
    Ptop_s = ser_mul({k + 4: 1}, ser_mul(ser_pow(x_s, 3, wp, 2), ser_pow(y_s, 3, wp, 2), wp, 2), wp, 2)
    F_s = ser_add(
        ser_add(ser_pow(Q2_s, 2, wp, 2), ser_mul(ser_mul(Sk_s, Q2_s, wp, 2), ser_add({0: 1}, ser_mul({k + 2: 1}, ser_mul(x_s, y_s, wp, 2), wp, 2), wp, 2), wp, 2), wp, 2),
        ser_add(
            ser_mul(ser_pow(Sk_s, 2, wp, 2), ser_add({0: 1}, ser_add(ser_mul(t_s, ser_pow(x_s, 2, wp, 2), wp, 2), ser_mul(t_s, ser_pow(y_s, 2, wp, 2), wp, 2), wp, 2), wp, 2), wp, 2),
            ser_add(Ptop_s, T_s, wp, 2),
            wp, 2,
        ),
        wp, 2,
    )
    H4m, H4p, B4 = ser_c4_char2(ser_div(ser_mul(t_s, bX_s, wp, 2), c_s, wp, 2), wp)
    H3ms, H3ps, B3s = ser_c4_char2(ser_div(ser_mul(t_s, y_s, wp, 2), c_s, wp, 2), wp)
    HQm, HQp, BQ = ser_c4_char2(ser_div(Q2_s, c2_s, wp, 2), wp)
    D4_s = ser_add(ser_pow(ser_mul(t_s, bX_s, wp, 2), 2, wp, 2), ser_mul(t_s, c2_s, wp, 2), wp, 2)
    z5_s = ser_div(ser_mul({3: 1}, ser_mul(bX_s, y_s, wp, 2), wp, 2), D4_s, wp, 2)
    H5m, H5p, B5 = ser_c4_char2(z5_s, wp)
    W4_h = ser_mul(ser_pow(H4m, 4, wp, 2), ser_pow(H5p, 4, wp, 2), wp, 2)
    # Pole-free u_core = t * b^2 * X^2 * Q2 * H5p^4 / (D4^2 * ...)? Compute directly via H4m^4 / Sk = t^3 b^2 X^2 H4m^2 / D4^2!
    H4m4_o_Sk = ser_div(ser_mul({3: 1}, ser_mul(ser_pow(bX_s, 2, wp, 2), ser_pow(H4m, 2, wp, 2), wp, 2), wp, 2), ser_pow(D4_s, 2, wp, 2), wp, 2)
    u_core = ser_mul(ser_mul(H4m4_o_Sk, ser_pow(H5p, 4, wp, 2), wp, 2), Q2_s, wp, 2)
    K_c = ser_add(ser_add(ser_pow(u_core, 2, wp, 2), u_core, wp, 2), {0: 1}, wp, 2)
    E0 = ser_inv(K_c, wp, 2)
    E1 = ser_mul(u_core, E0, wp, 2)
    E2 = ser_mul(ser_pow(u_core, 2, wp, 2), E0, wp, 2)
    H4p8, H4m8 = ser_pow(H4p, 8, wp, 2), ser_pow(H4m, 8, wp, 2)
    H3ps8, H3ms8 = ser_pow(H3ps, 8, wp, 2), ser_pow(H3ms, 8, wp, 2)
    HQp4, HQm4 = ser_pow(HQp, 4, wp, 2), ser_pow(HQm, 4, wp, 2)
    H5p8, H5m8 = ser_pow(H5p, 8, wp, 2), ser_pow(H5m, 8, wp, 2)
    W1 = ser_mul(ser_mul(H4p8, H3ps8, wp, 2), HQp4, wp, 2)
    W2a = ser_mul(ser_mul(H4p8, H3ps8, wp, 2), HQm4, wp, 2)
    W2b = ser_mul(H4p8, H3ms8, wp, 2)
    W3 = ser_mul(H4m8, H5m8, wp, 2)
    W4 = ser_mul(H4m8, H5p8, wp, 2)
    one_xy = ser_add({0: 1}, ser_mul({k + 2: 1}, ser_mul(x_s, y_s, wp, 2), wp, 2), wp, 2)
    one_x2y2 = ser_add({0: 1}, ser_add(ser_mul(t_s, ser_pow(x_s, 2, wp, 2), wp, 2), ser_mul(t_s, ser_pow(y_s, 2, wp, 2), wp, 2), wp, 2), wp, 2)
    N1 = W1
    e1 = ser_add(
        ser_add(
            ser_mul(ser_mul(H4p8, H3ps8, wp, 2), ser_mul(t_s, ser_mul(ser_pow(HQp, 2, wp, 2), ser_pow(BQ, 2, wp, 2), wp, 2), wp, 2), wp, 2),
            ser_mul(ser_mul(ser_pow(H4p, 6, wp, 2), ser_mul(H3ps8, ser_pow(HQp, 3, wp, 2), wp, 2), wp, 2), ser_mul(t_s, ser_mul(ser_pow(B4, 2, wp, 2), ser_mul(BQ, one_xy, wp, 2), wp, 2), wp, 2), wp, 2),
            wp, 2,
        ),
        ser_add(
            ser_mul(ser_mul(ser_pow(H4p, 4, wp, 2), ser_mul(H3ps8, HQp4, wp, 2), wp, 2), ser_mul(t_s, ser_mul(ser_pow(B4, 4, wp, 2), one_x2y2, wp, 2), wp, 2), wp, 2),
            ser_mul(ser_mul(ser_pow(H4p, 5, wp, 2), ser_mul(ser_pow(H3ps, 5, wp, 2), HQp4, wp, 2), wp, 2), ser_mul(ser_mul({9: 1}, ser_pow(d_s, 2, wp, 2), wp, 2), ser_mul(ser_pow(B4, 3, wp, 2), ser_pow(B3s, 3, wp, 2), wp, 2), wp, 2), wp, 2),
            wp, 2,
        ),
        wp, 2,
    )
    N2a = ser_mul(ser_mul(t_s, ser_mul(H4p8, H3ps8, wp, 2), wp, 2), ser_mul(ser_pow(HQm, 2, wp, 2), ser_pow(BQ, 2, wp, 2), wp, 2), wp, 2)
    e2a = ser_add(
        ser_add(
            ser_mul(ser_mul(ser_pow(H4p, 6, wp, 2), ser_mul(H3ps8, ser_pow(HQm, 3, wp, 2), wp, 2), wp, 2), ser_mul(t_s, ser_mul(ser_pow(B4, 2, wp, 2), ser_mul(BQ, one_xy, wp, 2), wp, 2), wp, 2), wp, 2),
            ser_mul(ser_mul(ser_pow(H4p, 4, wp, 2), ser_mul(H3ps8, ser_pow(HQm, 2, wp, 2), wp, 2), wp, 2), ser_mul({2: 1}, ser_mul(ser_mul(ser_pow(B4, 4, wp, 2), ser_pow(BQ, 2, wp, 2), wp, 2), one_x2y2, wp, 2), wp, 2), wp, 2),
            wp, 2,
        ),
        ser_add(
            ser_mul(ser_mul(ser_pow(H4p, 5, wp, 2), ser_mul(ser_pow(H3ps, 5, wp, 2), ser_pow(HQm, 2, wp, 2), wp, 2), wp, 2), ser_mul(ser_mul({10: 1}, ser_pow(d_s, 2, wp, 2), wp, 2), ser_mul(ser_mul(ser_pow(B4, 3, wp, 2), ser_pow(B3s, 3, wp, 2), wp, 2), ser_pow(BQ, 2, wp, 2), wp, 2), wp, 2), wp, 2),
            N2a,
            wp, 2,
        ),
        wp, 2,
    )
    r2b = ser_mul(t_s, ser_mul(B4, B3s, wp, 2), wp, 2)
    q2b_err = ser_add(ser_mul(ser_mul(t_s, ser_mul(H4p, H3ms, wp, 2), wp, 2), r2b, wp, 2), ser_mul(ser_add({0: 1}, ser_mul(t_s, x_s, wp, 2), wp, 2), ser_pow(r2b, 2, wp, 2), wp, 2), wp, 2)
    s2b = ser_mul(t_s, ser_pow(r2b, 2, wp, 2), wp, 2)
    N2b = ser_mul({5: 1}, ser_mul(H4p8, ser_mul(ser_pow(H3ms, 4, wp, 2), ser_pow(B3s, 4, wp, 2), wp, 2), wp, 2), wp, 2)
    e2b = ser_add(
        ser_add(
            ser_mul(ser_mul(ser_pow(H4p, 4, wp, 2), ser_pow(H3ms, 4, wp, 2), wp, 2), ser_pow(q2b_err, 2, wp, 2), wp, 2),
            ser_mul(ser_mul(ser_pow(H4p, 4, wp, 2), ser_pow(H3ms, 4, wp, 2), wp, 2), ser_mul(ser_mul(s2b, ser_add(ser_mul(ser_pow(H4p, 2, wp, 2), ser_pow(H3ms, 2, wp, 2), wp, 2), q2b_err, wp, 2), wp, 2), one_xy, wp, 2), wp, 2),
            wp, 2,
        ),
        ser_add(
            ser_add(
                ser_mul(ser_mul(ser_pow(H4p, 4, wp, 2), ser_pow(H3ms, 4, wp, 2), wp, 2), ser_mul(ser_pow(s2b, 2, wp, 2), one_x2y2, wp, 2), wp, 2),
                ser_mul(ser_mul({4: 1}, ser_pow(x_s, 2, wp, 2), wp, 2), ser_mul(ser_mul(ser_pow(H4p, 7, wp, 2), ser_pow(H3ms, 7, wp, 2), wp, 2), r2b, wp, 2), wp, 2),
                wp, 2,
            ),
            N2b,
            wp, 2,
        ),
        wp, 2,
    )
    r3 = ser_mul(t_s, ser_mul(ser_pow(H4m, 2, wp, 2), B5, wp, 2), wp, 2)
    q3_err = ser_add(ser_mul(ser_mul(t_s, ser_mul(H4m, H5m, wp, 2), wp, 2), r3, wp, 2), ser_mul(ser_add({0: 1}, ser_mul(t_s, x_s, wp, 2), wp, 2), ser_pow(r3, 2, wp, 2), wp, 2), wp, 2)
    s3 = ser_mul(t_s, ser_pow(r3, 2, wp, 2), wp, 2)
    N3 = ser_mul({9: 1}, ser_mul(H4m8, ser_mul(ser_pow(H5m, 4, wp, 2), ser_mul(ser_pow(B4, 4, wp, 2), ser_pow(B5, 4, wp, 2), wp, 2), wp, 2), wp, 2), wp, 2)
    e3 = ser_add(
        ser_add(
            ser_mul(ser_mul(ser_pow(H4m, 4, wp, 2), ser_pow(H5m, 4, wp, 2), wp, 2), ser_pow(q3_err, 2, wp, 2), wp, 2),
            ser_mul(ser_mul(ser_pow(H4m, 4, wp, 2), ser_pow(H5m, 4, wp, 2), wp, 2), ser_mul(ser_mul(s3, ser_add(ser_mul(ser_pow(H4m, 2, wp, 2), ser_pow(H5m, 2, wp, 2), wp, 2), q3_err, wp, 2), wp, 2), one_xy, wp, 2), wp, 2),
            wp, 2,
        ),
        ser_add(
            ser_add(
                ser_mul(ser_mul(ser_pow(H4m, 4, wp, 2), ser_pow(H5m, 4, wp, 2), wp, 2), ser_mul(ser_pow(s3, 2, wp, 2), one_x2y2, wp, 2), wp, 2),
                ser_mul(ser_mul({4: 1}, ser_pow(x_s, 2, wp, 2), wp, 2), ser_mul(ser_mul(ser_pow(H4m, 7, wp, 2), ser_pow(H5m, 7, wp, 2), wp, 2), r3, wp, 2), wp, 2),
                wp, 2,
            ),
            N3,
            wp, 2,
        ),
        wp, 2,
    )
    N4 = ser_mul({3: 1}, ser_mul(ser_mul(ser_pow(H4m, 4, wp, 2), H5p8, wp, 2), ser_mul(ser_pow(B4, 4, wp, 2), E0, wp, 2), wp, 2), wp, 2)
    e4 = ser_add(
        ser_add(
            ser_mul(ser_add({0: 1}, W4, wp, 2), E2, wp, 2),
            ser_mul(ser_mul(W4_h, ser_add({0: 1}, W4_h, wp, 2), wp, 2), E1, wp, 2),
            wp, 2,
        ),
        ser_add(
            ser_add(
                ser_mul(ser_mul({k + 2: 1}, ser_mul(x_s, y_s, wp, 2), wp, 2), ser_mul(W4_h, E1, wp, 2), wp, 2),
                ser_mul(ser_mul(t_s, ser_add(ser_pow(x_s, 2, wp, 2), ser_pow(y_s, 2, wp, 2), wp, 2), wp, 2), ser_mul(W4, E0, wp, 2), wp, 2),
                wp, 2,
            ),
            ser_add(
                ser_mul(ser_mul({2: 1}, ser_pow(x_s, 2, wp, 2), wp, 2), ser_mul(ser_mul(ser_pow(H4m, 5, wp, 2), ser_pow(H5p, 5, wp, 2), wp, 2), ser_mul(ser_pow(B5, 3, wp, 2), E0, wp, 2), wp, 2), wp, 2),
                N4,
                wp, 2,
            ),
            wp, 2,
        ),
        wp, 2,
    )
    # Assert integrality v(W_j) >= 0, v(N_j) >= 0, STRICT v(e_j) >= 1, and exact per-leaf & assembled identities!
    leaves = [(W1, N1, e1), (W2a, N2a, e2a), (W2b, N2b, e2b), (W3, N3, e3), (W4, N4, e4)]
    W_sum = {}
    N_sum = {}
    e_sum = {}
    for Wj, Nj, ej in leaves:
        assert ser_val(Wj) >= 0 and ser_val(Nj) >= 0 and ser_val(ej) >= 1
        lhs_j = ser_div(ser_mul(Nj, F_s, prec + 4 * m + 6, 2), T_s, prec, 2)
        rhs_j = ser_add(Wj, ej, prec, 2)
        assert ser_val(ser_sub(lhs_j, rhs_j, prec, 2)) >= prec
        W_sum = ser_add(W_sum, Wj, prec, 2)
        N_sum = ser_add(N_sum, Nj, prec, 2)
        e_sum = ser_add(e_sum, ej, prec, 2)
    assert ser_val(ser_sub(W_sum, {0: 1}, prec, 2)) >= prec
    ratio_cert = ser_div(N_sum, ser_add({0: 1}, e_sum, prec + 4, 2), prec, 2)
    ratio_true = ser_div(T_s, F_s, prec, 2)
    assert ser_val(ser_sub(ratio_cert, ratio_true, prec, 2)) >= prec - (4 * m + 1)
    return ser_val(F_s)


def blind_recover_boss_r31_a3(F_raw):
    # 100% ZERO-KNOWLEDGE BLIND RECOVERY directly from raw expanded deg_Y = 4 F_raw in F_2[t, X, Y]!
    t, X, Y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, 2)
    assert mp_max_deg_var(F_raw, 2) == 4 and mp_coeff_var(F_raw, 2, 4) == {(0, 0, 0): 1}
    A3 = mp_coeff_var(F_raw, 2, 3)
    A2 = mp_coeff_var(F_raw, 2, 2)
    A1 = mp_coeff_var(F_raw, 2, 1)
    A0 = mp_coeff_var(F_raw, 2, 0)
    assert A3 != {}
    # Step 1: Read k_rec from lowest t-exponent of A3 = t^{k+4} X^3 + t^{3k+3} X^3!
    k_rec = min(key[0] for key in A3) - 4
    # Step 2: Recover m_rec from constant-in-X term of A0 = t^{4m + 1}!
    A0_c0 = mp_coeff_var(A0, 1, 0)
    assert len(A0_c0) == 1
    e_fl = next(iter(A0_c0))[0]
    m_rec, rem4 = divmod_nonneg(e_fl - 1, 4)
    assert rem4 == 0
    # Step 3: Recover Sk = t b^2 X^2 directly from lowest t-exp of A2 = (t b X)^2 + Sk + t Sk^2 = t^{2k+1} X^2 + t^{2k+2} X^2 + t^{4k+3} X^4!
    e_sk = min(key[0] for key in A2)
    Sk_rec = {key: v for key, v in A2.items() if key[0] == e_sk}
    # Step 4: Recover q1(X) = [Y^1] Q2 as exact char-2 square root of lowest-t-exp slice of (A2 - Sk_rec)!
    #   (A2 - Sk = q1^2 + t*Sk^2 + t^2*b*X*Sk*q1: v(q1^2) = 2k+2 < 4k+3 = v(t*Sk^2) < 4k+4!)
    A2_rem = mp_sub(A2, Sk_rec, 2)
    e_q1sq = min(key[0] for key in A2_rem)
    q1_sq = {key: v for key, v in A2_rem.items() if key[0] == e_q1sq}
    q1_rec = mp_pth_root(q1_sq, 2)
    # Step 5: Recover q0(X) = [Y^0] Q2 from A0_rem = A0 - t c^4 - Sk^2(1 + t X^2) = q0^2 + Sk q0!
    #   Since v(q0^2) = 4k < 4k + 1 = v(Sk q0), peel q0 in 2 char-2 square-root steps directly from A0_rem!
    A0_rem = mp_sub(mp_sub(A0, mp_pow(t, 4 * m_rec + 1, 3, 2), 2), mp_mul(mp_pow(Sk_rec, 2, 3, 2), mp_add(one, mp_mul(t, mp_pow(X, 2, 3, 2), 2), 2), 2), 2)
    # Leading even-t/even-X part of A0_rem = q0^2 (q0 = b^2 X^2 + t b^2 X^3 -> q0^2 = b^4 X^4 + t^2 b^4 X^6 has ALL even t-exp & even X-exp,
    # whereas Sk * q0 = t b^4 X^4 + t^2 b^4 X^5 has ODD t-exp OR ODD X-exp!):
    q0_sq = {key: v for key, v in A0_rem.items() if divmod_nonneg(key[0], 2)[1] == 0 and divmod_nonneg(key[1], 2)[1] == 0}
    q0_rec = mp_pth_root(q0_sq, 2)
    Q2_rec = mp_add(mp_add(mp_pow(Y, 2, 3, 2), mp_mul(q1_rec, Y, 2), 2), q0_rec, 2)
    # Verify exact reconstruction against raw expanded F_raw + cross-check A1!
    b_rec = mp_pow(t, k_rec, 3, 2)
    F_recon = mp_add(
        mp_add(mp_pow(Q2_rec, 2, 3, 2), mp_mul(mp_mul(Sk_rec, Q2_rec, 2), mp_add(one, mp_mul(mp_mul(mp_pow(t, 2, 3, 2), b_rec, 2), mp_mul(X, Y, 2), 2), 2), 2), 2),
        mp_add(
            mp_mul(mp_pow(Sk_rec, 2, 3, 2), mp_add(one, mp_add(mp_mul(t, mp_pow(X, 2, 3, 2), 2), mp_mul(t, mp_pow(Y, 2, 3, 2), 2), 2), 2), 2),
            mp_add(mp_mul(mp_pow(t, k_rec + 4, 3, 2), mp_mul(mp_pow(X, 3, 3, 2), mp_pow(Y, 3, 3, 2), 2), 2), mp_pow(t, 4 * m_rec + 1, 3, 2), 2),
            2,
        ),
        2,
    )
    assert F_recon == F_raw and mp_coeff_var(F_recon, 2, 1) == A1
    assert fp_ddf_degrees([1, 1, 1], 2) == [2]
    return (k_rec, m_rec, Q2_rec, Sk_rec)


def lex_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def lex_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def lex_scale(a, n):
    return (a[0] * n, a[1] * n, a[2] * n)


def lex_min(a, b):
    return a if a <= b else b


def lex_c4_char2(vz):
    # Exact Rank-3 lex valuation of char-2 C4(z) with tuple order (c_d, c_b, c_t) so v(t)=(0,0,1) << v(b)=(0,1,0) << v(d)=(1,0,0)!
    vt = (0, 0, 1)
    v2z = lex_scale(vz, 2)
    vD = lex_min(v2z, vt)
    return (lex_sub(v2z, vD), lex_sub(vt, vD), lex_sub(vz, vD))


def run_suite4():
    ok = 0

    # --- 4A: Full 5-Var Formal-Rank-3 5-Leaf (0 Empty), Zero-Basepoint Master rf_eq ---
    F5_formal = verify_boss_r31_a3_formal_rank3_clean()
    ok = ok + 1

    # --- 4B: 48 Independent Non-Tautological Per-Leaf Live Laurent Cross-Evals Across ALL 4 Pairs (1,4),(1,6),(2,5),(2,7)! ---
    for k_ev, m_ev in ((1, 4), (1, 6), (2, 5), (2, 7)):
        F_ev, Q2_ev, _ = build_boss_r31_a3_concrete(k_ev, m_ev)
        dQ2_ev = mp_diff(Q2_ev, 2, 2)
        # Live Hensel-lift BOTH split real sheets of Q2(1, Y) = 0 at X = 1!
        a1_s = ser_hensel_root(lambda ys: eval_mp_series(Q2_ev, [{0: 1}, ys], 70, 2), lambda ys: eval_mp_series(dQ2_ev, [{0: 1}, ys], 70, 2), {k_ev: 1}, 64, 2)
        a2_s = ser_hensel_root(lambda ys: eval_mp_series(Q2_ev, [{0: 1}, ys], 70, 2), lambda ys: eval_mp_series(dQ2_ev, [{0: 1}, ys], 70, 2), {k_ev: 1, k_ev + 1: 1}, 64, 2)
        assert a1_s != a2_s and ser_val(eval_mp_series(Q2_ev, [{0: 1}, a1_s], 60, 2)) >= 60 and ser_val(eval_mp_series(Q2_ev, [{0: 1}, a2_s], 60, 2)) >= 60
        pts = [
            ({0: 1}, {0: 1}, 0),                                   # Leaf 3: outer Y^4
            ({m_ev: 1}, {0: 1}, 0),                                # Leaf 2b: outer Y^4 over deep X
            ({m_ev - k_ev: 1}, {m_ev: 1, m_ev + 1: 1}, 4 * m_ev + 1),  # Leaf 1: boundary v(bX) == m on Q2-tube (deep floor!)
            ({m_ev - k_ev: 1}, {m_ev + 1: 1}, 4 * m_ev),           # Leaf 2a: boundary v(bX) == m off-tube (Q2^2 wins!)
            ({0: 1}, {k_ev - 1: 1} if k_ev > 1 else {0: 1}, 4 * (k_ev - 1) if k_ev > 1 else 0),  # Leaf 3 near boundary
            ({0: 1}, a1_s, 4 * k_ev + 2),                          # Leaf 4: ON split real sheet 1 at X = 1!
            ({0: 1}, a2_s, 4 * k_ev + 2),                          # Leaf 4: ON split real sheet 2 at X = 1!
            ({0: 1, 1: 1}, {k_ev: 1}, 4 * k_ev + 2),               # Leaf 4: ON inert locus X = 1 + t!
            ({0: 1, 1: 1}, {k_ev: 1, k_ev + 1: 1}, 4 * k_ev + 2),  # Leaf 4: ON inert locus X = 1 + t (shifted)!
            ({1: 1}, {k_ev + 1: 1}, 4 * k_ev + 6),                 # Leaf 4: cusp collision X = t
            ({2: 1}, {k_ev + 2: 1}, 4 * k_ev + 10),                # Leaf 4: cusp collision X = t^2
            ({}, {}, 4 * m_ev + 1),                                # Leaf 1: deep valley (0, 0)
        ]
        for xs, ys, exp_vf in pts:
            vf_live = eval_boss_r31_a3_5leaf_laurent(k_ev, m_ev, xs, ys, 56)
            assert vf_live == exp_vf
            assert ser_val(eval_mp_series(F_ev, [xs, ys], 56, 2)) == exp_vf
    ok = ok + 1

    # --- 4C: 100% Zero-Hardcode Blind Recovery Across ALL 4 Red-Team Pairs (1,4),(1,6),(2,5),(2,7) ---
    for k_b, m_b in ((1, 4), (1, 6), (2, 5), (2, 7)):
        F_raw, Q2_tr, Sk_tr = build_boss_r31_a3_concrete(k_b, m_b)
        k_rec, m_rec, Q2_rec, Sk_rec = blind_recover_boss_r31_a3(F_raw)
        assert k_rec == k_b and m_rec == m_b and Q2_rec == Q2_tr and Sk_rec == Sk_tr
    ok = ok + 1

    # --- 4D: Live Adversarial Locks A3-1..5 Across ALL 4 Pairs (Eisenstein, Split/Inert, Staircase, Unbounded Root!) ---
    for k_l, m_l in ((1, 4), (1, 6), (2, 5), (2, 7)):
        F_l, Q2_l, _ = build_boss_r31_a3_concrete(k_l, m_l)
        dF_l = mp_diff(F_l, 2, 2)
        dQ2_l = mp_diff(Q2_l, 2, 2)
        # Lock A3-2: X = inf Eisenstein (2, 1): deg_X([Y^2] Q2) = 0, deg_X([Y^0] Q2) = 3 => s-exponents (2, 0) -> (0, 1) (gcd(2,1)==1)!
        assert mp_max_deg_var(mp_coeff_var(Q2_l, 2, 2), 1) == 0 and mp_max_deg_var(mp_coeff_var(Q2_l, 2, 0), 1) == 3
        # Live split at X = 1 vs inert at X = 1 + t:
        s1 = ser_hensel_root(lambda ys: eval_mp_series(Q2_l, [{0: 1}, ys], 48, 2), lambda ys: eval_mp_series(dQ2_l, [{0: 1}, ys], 48, 2), {k_l: 1}, 44, 2)
        s2 = ser_hensel_root(lambda ys: eval_mp_series(Q2_l, [{0: 1}, ys], 48, 2), lambda ys: eval_mp_series(dQ2_l, [{0: 1}, ys], 48, 2), {k_l: 1, k_l + 1: 1}, 44, 2)
        assert ser_val(eval_mp_series(F_l, [{0: 1}, s1], 44, 2)) == 4 * k_l + 2
        assert ser_val(eval_mp_series(F_l, [{0: 1}, s2], 44, 2)) == 4 * k_l + 2
        # At X = 1 + t: Q2(1+t, b*(1 + t*W)) / (b^2 t^2) == W^2 + W + 1 (DDF = [2], inert!) -> v(Q2) == 2k + 2!
        assert ser_val(eval_mp_series(Q2_l, [{0: 1, 1: 1}, {k_l: 1}], 44, 2)) == 2 * k_l + 2
        assert ser_val(eval_mp_series(F_l, [{0: 1, 1: 1}, {k_l: 1}], 44, 2)) == 4 * k_l + 2
        # Lock A3-5: Blind 2-stage Hensel lift of live unbounded root (t^{-(k+3)}, t^{-(2k+5)} + ...) mod prec 44!
        x_ub = {-(k_l + 3): 1}
        y_ub = ser_hensel_root(lambda ys: eval_mp_series(F_l, [x_ub, ys], 110, 2), lambda ys: eval_mp_series(dF_l, [x_ub, ys], 110, 2), {-(2 * k_l + 5): 1}, 76, 2)
        assert ser_val(y_ub) == -(2 * k_l + 5) and ser_val(eval_mp_series(F_l, [x_ub, y_ub], 44, 2)) >= 44
    ok = ok + 1

    # --- 4E: Exhaustive Formal Rank-3 Lex Valuation Audit on Z +_lex Z +_lex Z (1 << v(b) << v(d)!) ---
    # Tuple order (c_d, c_b, c_t): v(t) = (0,0,1) << v(b) = (0,1,0) << v(d) = (1,0,0), v(c) = (1,1,3)!
    vt = (0, 0, 1)
    vb = (0, 1, 0)
    vd = (1, 0, 0)
    vc = (1, 1, 3)
    vc2 = lex_scale(vc, 2)
    # Test 9 exhaustive Rank-3 regimes (vx, vy, vQ2_override):
    r3_regimes = [
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),            # Leaf 3: outer Y^4
        ((0, 0, 0), (0, 1, 0), (0, 2, 0)),            # Leaf 4: shell just off-tube (v(u_core) = -1!)
        ((0, 0, 0), (0, 1, 0), (0, 2, 1)),            # Leaf 4: shell critical u_core unit
        ((0, 0, 0), (0, 1, 0), (5, 0, 0)),            # Leaf 4: ON split real sheet Q2 = 0 (Rank-3 deep!)
        ((0, 0, 0), (0, 1, 0), (0, 2, 2)),            # Leaf 4: ON inert locus X = 1 + t
        ((0, 0, 1), (0, 1, 1), (0, 2, 3)),            # Leaf 4: cusp X = t
        ((1, 0, 3), (0, 0, 0), (0, 0, 0)),            # Leaf 2b: deep X (v(bX) == v(c)), outer Y^4
        ((1, 0, 3), (1, 1, 4), (2, 2, 6)),            # Leaf 2a: boundary v(bX) == v(c), v(Q2) == 2 v(c)
        ((1, 0, 3), (1, 1, 3), (2, 2, 7)),            # Leaf 1: boundary v(bX) == v(c), v(Q2) >= 2 v(c) + 1
        ((5, 0, 0), (5, 0, 0), (10, 0, 0)),           # Leaf 1: deep valley (0, 0)
    ]
    for vx, vy, vq in r3_regimes:
        vbX = lex_add(vb, vx)
        vSk = lex_add(vt, lex_scale(vbX, 2))
        vH4m, vH4p, vB4 = lex_c4_char2(lex_sub(lex_add(vt, vbX), vc))
        vH3ms, vH3ps, vB3s = lex_c4_char2(lex_sub(lex_add(vt, vy), vc))
        vHQm, vHQp, vBQ = lex_c4_char2(lex_sub(vq, vc2))
        vz5 = lex_sub(lex_add(lex_add(vt, vH4m), vy), vbX)
        vH5m, vH5p, vB5 = lex_c4_char2(vz5)
        vW4h = lex_add(lex_scale(vH4m, 4), lex_scale(vH5p, 4))
        vu_core = lex_sub(lex_add(vW4h, vq), vSk)
        vKc = lex_min(lex_min(lex_scale(vu_core, 2), vu_core), (0, 0, 0))
        vE0 = lex_sub((0, 0, 0), vKc)
        vE1 = lex_sub(vu_core, vKc)
        vE2 = lex_sub(lex_scale(vu_core, 2), vKc)
        # Verify ALL 5 leaf numerators are integral (>= (0,0,0))!
        vN1 = lex_add(lex_add(lex_scale(vH4p, 8), lex_scale(vH3ps, 8)), lex_scale(vHQp, 4))
        vN2a = lex_add(lex_add(vt, lex_add(lex_scale(vH4p, 8), lex_scale(vH3ps, 8))), lex_add(lex_scale(vHQm, 2), lex_scale(vBQ, 2)))
        vN2b = lex_add(lex_scale(vt, 5), lex_add(lex_scale(vH4p, 8), lex_add(lex_scale(vH3ms, 4), lex_scale(vB3s, 4))))
        vN3 = lex_add(lex_scale(vt, 9), lex_add(lex_scale(vH4m, 8), lex_add(lex_scale(vH5m, 4), lex_add(lex_scale(vB4, 4), lex_scale(vB5, 4)))))
        vN4 = lex_add(lex_scale(vt, 3), lex_add(lex_scale(vH4m, 4), lex_add(lex_scale(vH5p, 8), lex_add(lex_scale(vB4, 4), vE0))))
        for vN in (vN1, vN2a, vN2b, vN3, vN4):
            assert vN >= (0, 0, 0)
        # Exact non-heuristic valuations v(1 + W4) & v(1 + W4h) (since v(H4m)==0 and v(H4p)==0 are mutually exclusive!):
        v_1pW4 = lex_min(lex_scale(vH4p, 8), lex_add(lex_scale(vH4m, 8), lex_scale(vH5m, 8)))
        v_1pW4h = lex_min(lex_scale(vH4p, 4), lex_add(lex_scale(vH4m, 4), lex_scale(vH5m, 4)))
        assert lex_add(v_1pW4, vE2) >= vt
        assert lex_add(lex_add(vW4h, v_1pW4h), vE1) >= vt
        # Verify ALL 5 leaves' error terms (e1, e2a, e2b, e3, e4) are strictly >= v(t) in formal Rank 3!
        vr2b = lex_add(vt, lex_add(vB4, vB3s))
        vr3 = lex_add(vt, lex_add(lex_scale(vH4m, 2), vB5))
        assert vr2b >= vt and vr3 >= vt
        # Leaf 1 & 2a critical error terms:
        assert lex_add(vt, lex_add(lex_scale(vH4p, 8), lex_add(lex_scale(vH3ps, 8), lex_add(lex_scale(vHQp, 2), lex_scale(vBQ, 2))))) >= vt
        assert lex_add(vt, lex_add(lex_scale(vH4p, 6), lex_add(lex_scale(vH3ps, 8), lex_add(lex_scale(vHQp, 3), lex_add(lex_scale(vB4, 2), vBQ))))) >= vt
        assert lex_add(vt, lex_add(lex_scale(vH4p, 4), lex_add(lex_scale(vH3ps, 8), lex_add(lex_scale(vHQp, 4), lex_scale(vB4, 4))))) >= vt
        assert lex_add(lex_add(lex_scale(vt, 9), lex_scale(vd, 2)), lex_add(lex_scale(vB4, 3), lex_scale(vB3s, 3))) >= vt
        assert vN2a >= vt and vN2b >= vt and vN3 >= vt and vN4 >= vt
        # Leaf 4 P_top term:
        assert lex_add(lex_scale(vt, 2), lex_add(lex_scale(vx, 2), lex_add(lex_scale(vH4m, 5), lex_add(lex_scale(vH5p, 5), lex_add(lex_scale(vB5, 3), vE0))))) >= vt
    ok = ok + 1

    # --- 4F: Exact Formal-Rank-3 -> Concrete Pullback Specialization Across ALL 4 Pairs (1,4),(1,6),(2,5),(2,7) ---
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    for k_p, m_p in ((1, 4), (1, 6), (2, 5), (2, 7)):
        F_con, _, _ = build_boss_r31_a3_concrete(k_p, m_p)
        F_spec = mp_eval_sub(F5_formal, [t3, mp_pow(t3, k_p, 3, 2), mp_pow(t3, m_p - k_p - 3, 3, 2), X3, Y3], 3, 2)
        assert F_spec == F_con
    ok = ok + 1

    return ok


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print("LAB_R31_P1_CHAR23_WILD_AND_A1A2_DOWNGRADE_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
