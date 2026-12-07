"""Standalone zero-import, zero-float exact verifier for:
  phase2_ukp3/UNCONDITIONAL_PHI2_2P_SMALLP_AND_WILD_FRONTIER.md

Consolidates and hardens ALL 5 sealed Round 30-31 Division-A Pillar-1 results,
ALL 20 sealed red-team catch regressions, and ALL 5 verbatim formal-Rank-3
blind Boss knockouts (BOSS-R30-A1, BOSS-R30-A2, BOSS-R31-A1, BOSS-R31-A2,
BOSS-R31-A3) with ZERO stripped checks, ZERO floats, ZERO /, //, %, **, and
ZERO external imports.
"""

# ============================================================================
# Section 0: Pure-Integer, F_p[Y], Multivariate, Rational & Laurent Engine
# ============================================================================


def divmod_nonneg(a, b):
    if b <= 0:
        raise ValueError("non-positive divisor")
    q = 0
    r = a
    if r < 0:
        raise ValueError("negative dividend in divmod_nonneg")
    shift = 0
    while (b << (shift + 1)) <= r:
        shift = shift + 1
    while shift >= 0:
        sub = b << shift
        if r >= sub:
            r = r - sub
            q = q + (1 << shift)
        shift = shift - 1
    return q, r


def divmod_int(a, b):
    if b <= 0:
        raise ValueError("non-positive divisor")
    if a >= 0:
        return divmod_nonneg(a, b)
    qa, ra = divmod_nonneg(-a, b)
    if ra == 0:
        return -qa, 0
    return -qa - 1, b - ra


def mod_p(a, p):
    _, r = divmod_int(a, p)
    return r


def div_exact(a, b):
    q, r = divmod_int(a, b)
    if r != 0:
        raise ValueError("non-exact division")
    return q


def ceil_div_int(a, b):
    q, r = divmod_int(a, b)
    return q if r == 0 else q + 1


def gcd_int(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod_nonneg(x, y)
        x = y
        y = r
    return x


def egcd_int(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q, rem = divmod_int(old_r, r)
        old_r, r = r, rem
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def lcm_pos(a, b):
    return div_exact(a, gcd_int(a, b)) * b


def pow_int(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e = e >> 1
    return res


def inv_p(a, p):
    a_m = mod_p(a, p)
    if a_m == 0:
        raise ZeroDivisionError("zero inverse mod p")
    g, s, _ = egcd_int(a_m, p)
    if g != 1:
        raise ZeroDivisionError("non-unit mod p")
    return mod_p(s, p)


def fp_binom(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, rn = divmod_nonneg(nn, p)
        kk, rk = divmod_nonneg(kk, p)
        if rk > rn:
            return 0
        num = 1
        den = 1
        i = 0
        while i < rk:
            num = mod_p(num * (rn - i), p)
            den = mod_p(den * (i + 1), p)
            i = i + 1
        res = mod_p(res * mod_p(num * inv_p(den, p), p), p)
    return res


def vp_int(n, p):
    cnt = 0
    cur = n
    while cur > 0:
        q, r = divmod_nonneg(cur, p)
        if r != 0:
            break
        cnt = cnt + 1
        cur = q
    return cnt


def base_p_digit_sum(n, p):
    s = 0
    cur = n
    while cur > 0:
        cur, r = divmod_nonneg(cur, p)
        s = s + r
    return s


# --- Univariate polynomials over F_p + Rabin DDF ---


def up_trim(a, p):
    res = [mod_p(c, p) for c in a]
    while len(res) > 0 and res[-1] == 0:
        res.pop()
    return res


def up_sub(a, b, p):
    n = len(a) if len(a) > len(b) else len(b)
    out = []
    i = 0
    while i < n:
        av = a[i] if i < len(a) else 0
        bv = b[i] if i < len(b) else 0
        out.append(mod_p(av - bv, p))
        i = i + 1
    return up_trim(out, p)


def up_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        if av == 0:
            continue
        for j, bv in enumerate(b):
            if bv != 0:
                out[i + j] = mod_p(out[i + j] + av * bv, p)
    return up_trim(out, p)


def up_divmod(a, b, p):
    r = up_trim(a, p)
    b_t = up_trim(b, p)
    if len(b_t) == 0:
        raise ZeroDivisionError("up_divmod by 0")
    db = len(b_t) - 1
    inv_lb = inv_p(b_t[-1], p)
    if len(r) <= db:
        return [], r
    q = [0] * (len(r) - db)
    while len(r) > db:
        deg_r = len(r) - 1
        shift = deg_r - db
        fac = mod_p(r[-1] * inv_lb, p)
        q[shift] = fac
        i = 0
        while i <= db:
            r[shift + i] = mod_p(r[shift + i] - fac * b_t[i], p)
            i = i + 1
        r = up_trim(r, p)
    return up_trim(q, p), r


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while len(y) > 0:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if len(x) > 0:
        il = inv_p(x[-1], p)
        x = [mod_p(c * il, p) for c in x]
    return x


def up_powmod(base, exp, mod_poly, p):
    res = [1]
    b = up_divmod(base, mod_poly, p)[1]
    e = exp
    while e > 0:
        if e & 1:
            res = up_divmod(up_mul(res, b, p), mod_poly, p)[1]
        b = up_divmod(up_mul(b, b, p), mod_poly, p)[1]
        e = e >> 1
    return res


def up_eval(poly, x_val, p):
    acc = 0
    pw = 1
    for c in poly:
        acc = mod_p(acc + c * pw, p)
        pw = mod_p(pw * x_val, p)
    return acc


def up_hasse(poly, k, p):
    out = []
    i = k
    while i < len(poly):
        out.append(mod_p(poly[i] * fp_binom(i, k, p), p))
        i = i + 1
    return up_trim(out, p)


def up_ddf_degrees(poly, p):
    f = up_trim(poly, p)
    if len(f) <= 1:
        return []
    il = inv_p(f[-1], p)
    f = [mod_p(c * il, p) for c in f]
    degs = []
    # Squarefree decomposition first so repeated irreducible factors are counted with multiplicity!
    df = up_hasse(f, 1, p)
    if len(df) == 0:
        # Pure p-th power in F_p[Y]
        root_f = [f[i] for i in range(0, len(f), p)]
        sub = up_ddf_degrees(root_f, p)
        out = []
        for d in sub:
            for _ in range(p):
                out.append(d)
        out.sort()
        return out
    g = up_gcd(f, df, p)
    if len(g) > 1:
        q_sf, _ = up_divmod(f, g, p)
        d1 = up_ddf_degrees(q_sf, p)
        d2 = up_ddf_degrees(g, p)
        out = d1 + d2
        out.sort()
        return out
    h = [0, 1]
    d = 1
    cur = f
    while len(cur) > 1:
        h = up_powmod(h, p, cur, p)
        gd = up_gcd(up_sub(h, [0, 1], p), cur, p)
        if len(gd) > 1:
            cnt = div_exact(len(gd) - 1, d)
            for _ in range(cnt):
                degs.append(d)
            cur, _ = up_divmod(cur, gd, p)
            h = up_divmod(h, cur, p)[1]
        d = d + 1
    degs.sort()
    return degs


# --- Multivariate Polynomials mod p: dict[tuple[int, ...], int] ---


def mp_const(c, nv, p):
    cv = mod_p(c, p)
    if cv == 0:
        return {}
    return {(0,) * nv: cv}


def mp_var(idx, nv):
    ex = [0] * nv
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) + v, p)
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) - v, p)
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def mp_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0 or len(a) == 0:
        return {}
    if sm == 1:
        return dict(a)
    return {k: mod_p(v * sm, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    if len(a) > len(b):
        a, b = b, a
    res = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kc = tuple(x + y for x, y in zip(ka, kb))
            nv = mod_p(res.get(kc, 0) + va * vb, p)
            if nv == 0:
                res.pop(kc, None)
            else:
                res[kc] = nv
    return res


def mp_pow(a, e, nv, p):
    if e == 0:
        return mp_const(1, nv, p)
    if len(a) == 0:
        return {}
    res = mp_const(1, nv, p)
    base = a
    exp = e
    while exp > 0:
        if exp & 1:
            res = mp_mul(res, base, p)
        exp = exp >> 1
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deg_in(a, var_idx):
    if len(a) == 0:
        return -1
    return max(ex[var_idx] for ex in a)


def mp_min_val_in(a, var_idx):
    if len(a) == 0:
        return None
    return min(ex[var_idx] for ex in a)


def mp_coeff_in(a, var_idx, deg):
    res = {}
    for ex, c in a.items():
        if ex[var_idx] == deg:
            lst = list(ex)
            lst[var_idx] = 0
            res[tuple(lst)] = c
    return res


def mp_hasse(a, var_idx, order, p):
    res = {}
    for ex, c in a.items():
        d = ex[var_idx]
        if d >= order:
            bc = fp_binom(d, order, p)
            if bc != 0:
                lst = list(ex)
                lst[var_idx] = d - order
                nv = mod_p(c * bc, p)
                if nv != 0:
                    res[tuple(lst)] = nv
    return res


def mp_subst_dict(a, subs, nv, p):
    if len(a) == 0:
        return {}
    max_e = {}
    for vi in subs:
        m = 0
        for ex in a:
            if ex[vi] > m:
                m = ex[vi]
        max_e[vi] = m
    pows = {}
    for vi, sp in subs.items():
        plist = [mp_const(1, nv, p)]
        i = 1
        while i <= max_e[vi]:
            plist.append(mp_mul(plist[-1], sp, p))
            i = i + 1
        pows[vi] = plist
    res = {}
    for ex, c in a.items():
        rem = list(ex)
        for vi in subs:
            rem[vi] = 0
        term = {tuple(rem): c}
        for vi, plist in pows.items():
            if ex[vi] > 0:
                term = mp_mul(term, plist[ex[vi]], p)
        res = mp_add(res, term, p)
    return res


def mp_subst_list(a, subs_list, out_nv, p):
    if len(a) == 0:
        return {}
    in_nv = len(subs_list)
    max_e = [0] * in_nv
    for ex in a:
        i = 0
        while i < in_nv:
            if ex[i] > max_e[i]:
                max_e[i] = ex[i]
            i = i + 1
    pows = []
    i = 0
    while i < in_nv:
        plist = [mp_const(1, out_nv, p)]
        j = 1
        while j <= max_e[i]:
            plist.append(mp_mul(plist[-1], subs_list[i], p))
            j = j + 1
        pows.append(plist)
        i = i + 1
    res = {}
    for ex, c in a.items():
        term = mp_const(c, out_nv, p)
        i = 0
        while i < in_nv:
            if ex[i] > 0:
                term = mp_mul(term, pows[i][ex[i]], p)
                if len(term) == 0:
                    break
            i = i + 1
        if len(term) > 0:
            res = mp_add(res, term, p)
    return res


def mp_shift_var(a, var_idx, delta_poly, nv, p):
    return mp_subst_dict(a, {var_idx: mp_add(mp_var(var_idx, nv), delta_poly, p)}, nv, p)


def mp_eval_at_zero(a, var_indices):
    res = {}
    for ex, c in a.items():
        ok = True
        for vi in var_indices:
            if ex[vi] != 0:
                ok = False
                break
        if ok:
            res[ex] = c
    return res


def mp_div_monomial(a, mon_ex):
    res = {}
    for ex, c in a.items():
        nex = tuple(x - y for x, y in zip(ex, mon_ex))
        for e in nex:
            if e < 0:
                raise ValueError("monomial does not divide polynomial")
        res[nex] = c
    return res


def mp_div_var_pow(a, var_idx, k):
    res = {}
    for ex, c in a.items():
        if ex[var_idx] < k:
            raise ValueError("var power does not divide polynomial")
        lst = list(ex)
        lst[var_idx] = lst[var_idx] - k
        res[tuple(lst)] = c
    return res


def mp_pth_root(a, p):
    res = {}
    for ex, c in a.items():
        nex = tuple(div_exact(e, p) for e in ex)
        res[nex] = c
    return res


def mp_trunc_var(a, var_idx, cap):
    return {ex: c for ex, c in a.items() if ex[var_idx] < cap}


def mp_divmod_monic_var(num, mon_p, var_idx, nv, p):
    deg_p = mp_deg_in(mon_p, var_idx)
    if deg_p < 0:
        raise ZeroDivisionError("monic division by 0")
    if mp_coeff_in(mon_p, var_idx, deg_p) != {(0,) * nv: 1}:
        raise AssertionError("divisor is not monic")
    rem = dict(num)
    quot = {}
    v_var = mp_var(var_idx, nv)
    while len(rem) > 0:
        deg_r = mp_deg_in(rem, var_idx)
        if deg_r < deg_p:
            break
        lc_r = mp_coeff_in(rem, var_idx, deg_r)
        term = mp_mul(lc_r, mp_pow(v_var, deg_r - deg_p, nv, p), p)
        quot = mp_add(quot, term, p)
        rem = mp_sub(rem, mp_mul(term, mon_p, p), p)
    return quot, rem


def mp_poly_det(mat, nv, p):
    n = len(mat)
    if n == 0:
        return mp_const(1, nv, p)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Laplace expansion along row with fewest nonzeros (fast & division-free!)
    best_r = 0
    best_nz = n + 1
    r = 0
    while r < n:
        nz = sum(1 for c in mat[r] if len(c) > 0)
        if nz < best_nz:
            best_nz = nz
            best_r = r
        r = r + 1
    if best_nz == 0:
        return {}
    acc = {}
    c_idx = 0
    while c_idx < n:
        entry = mat[best_r][c_idx]
        if len(entry) > 0:
            sub_m = [row[:c_idx] + row[c_idx + 1:] for ri, row in enumerate(mat) if ri != best_r]
            minor = mp_poly_det(sub_m, nv, p)
            if len(minor) > 0:
                term = mp_mul(entry, minor, p)
                if ((best_r + c_idx) & 1) == 0:
                    acc = mp_add(acc, term, p)
                else:
                    acc = mp_sub(acc, term, p)
        c_idx = c_idx + 1
    return acc


def mp_sylvester_resultant(f_p, g_p, var_idx, nv, p, deg_f_opt=None, deg_g_opt=None):
    df = mp_deg_in(f_p, var_idx) if deg_f_opt is None else deg_f_opt
    dg = mp_deg_in(g_p, var_idx) if deg_g_opt is None else deg_g_opt
    if df < 0 or dg < 0:
        return {}
    if df == 0 and dg == 0:
        return mp_const(1, nv, p)
    if df == 0:
        return mp_pow(mp_coeff_in(f_p, var_idx, 0), dg, nv, p)
    if dg == 0:
        return mp_pow(mp_coeff_in(g_p, var_idx, 0), df, nv, p)
    fc = [mp_coeff_in(f_p, var_idx, j) for j in range(df + 1)]
    gc = [mp_coeff_in(g_p, var_idx, j) for j in range(dg + 1)]
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    i = 0
    while i < dg:
        j = 0
        while j <= df:
            mat[i][i + j] = fc[df - j]
            j = j + 1
        i = i + 1
    i = 0
    while i < df:
        j = 0
        while j <= dg:
            mat[dg + i][i + j] = gc[dg - j]
            j = j + 1
        i = i + 1
    return mp_poly_det(mat, nv, p)


def mp_sylvester_bezout(f_p, g_p, var_idx, df, dg, nv, p):
    fc = [mp_coeff_in(f_p, var_idx, j) for j in range(df + 1)]
    gc = [mp_coeff_in(g_p, var_idx, j) for j in range(dg + 1)]
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    i = 0
    while i < dg:
        j = 0
        while j <= df:
            mat[i][i + j] = fc[df - j]
            j = j + 1
        i = i + 1
    i = 0
    while i < df:
        j = 0
        while j <= dg:
            mat[dg + i][i + j] = gc[dg - j]
            j = j + 1
        i = i + 1
    res_p = mp_poly_det(mat, nv, p)
    y_v = mp_var(var_idx, nv)
    m_p = {}
    i = 0
    while i < dg:
        sub_m = [row[:sz - 1] for ri, row in enumerate(mat) if ri != i]
        cof = mp_poly_det(sub_m, nv, p)
        if ((i + sz - 1) & 1) == 1:
            cof = mp_scale(cof, p - 1, p)
        m_p = mp_add(m_p, mp_mul(cof, mp_pow(y_v, dg - 1 - i, nv, p), p), p)
        i = i + 1
    n_p = {}
    i = 0
    while i < df:
        sub_m = [row[:sz - 1] for ri, row in enumerate(mat) if ri != dg + i]
        cof = mp_poly_det(sub_m, nv, p)
        if ((dg + i + sz - 1) & 1) == 1:
            cof = mp_scale(cof, p - 1, p)
        n_p = mp_add(n_p, mp_mul(cof, mp_pow(y_v, df - 1 - i, nv, p), p), p)
        i = i + 1
    return res_p, m_p, n_p


def mp_char_poly_decoupling(q_p, r_p, var_idx, nv, p):
    dq = mp_deg_in(q_p, var_idx)
    dr = mp_deg_in(r_p, var_idx)
    nv_ext = nv + 1
    l_var = mp_var(nv, nv_ext)
    q_ext = {ex + (0,): cv for ex, cv in q_p.items()}
    r_ext = {ex + (0,): cv for ex, cv in r_p.items()}
    l_minus_r = mp_sub(l_var, r_ext, p)
    deg_g = dr if dr >= 1 else 0
    if deg_g == 0:
        chi_ext = mp_pow(l_minus_r, dq, nv_ext, p)
        m_ext = {}
    else:
        chi_ext, m_ext, _ = mp_sylvester_bezout(q_ext, l_minus_r, var_idx, dq, deg_g, nv_ext, p)
    c_list = []
    j = 0
    while j <= dq:
        cj_ext = mp_coeff_in(chi_ext, nv, j)
        c_list.append({ex[:nv]: cv for ex, cv in cj_ext.items()})
        j = j + 1
    sub_list = [mp_var(i, nv) for i in range(nv)] + [r_p]
    m_chi_p = mp_subst_list(m_ext, sub_list, nv, p)
    return chi_ext, c_list, m_chi_p


# --- Factored-Denominator Rational Functions: (num_mp, {den_name: exp}) ---


def frf_from_mp(poly):
    return (poly, {})


def frf_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0 or len(a[0]) == 0:
        return ({}, {})
    return (mp_scale(a[0], sm, p), dict(a[1]))


def frf_mul(a, b, p):
    if len(a[0]) == 0 or len(b[0]) == 0:
        return ({}, {})
    den = dict(a[1])
    for k, v in b[1].items():
        den[k] = den.get(k, 0) + v
    return (mp_mul(a[0], b[0], p), den)


def frf_pow(a, e, nv, p):
    if e == 0:
        return (mp_const(1, nv, p), {})
    if len(a[0]) == 0:
        return ({}, {})
    return (mp_pow(a[0], e, nv, p), {k: v * e for k, v in a[1].items()})


def frf_add(a, b, reg, p):
    if len(a[0]) == 0:
        return (dict(b[0]), dict(b[1]))
    if len(b[0]) == 0:
        return (dict(a[0]), dict(a[1]))
    cd = dict(a[1])
    for k, v in b[1].items():
        if v > cd.get(k, 0):
            cd[k] = v
    na = a[0]
    nb = b[0]
    for k, exp_max in cd.items():
        ea = a[1].get(k, 0)
        eb = b[1].get(k, 0)
        if exp_max > ea:
            na = mp_mul(na, mp_pow(reg[k], exp_max - ea, len(next(iter(na))), p), p)
        if exp_max > eb:
            nb = mp_mul(nb, mp_pow(reg[k], exp_max - eb, len(next(iter(nb))), p), p)
    ns = mp_add(na, nb, p)
    if len(ns) == 0:
        return ({}, {})
    return (ns, cd)


def frf_sub(a, b, reg, p):
    return frf_add(a, frf_scale(b, p - 1, p), reg, p)


def frf_eq(a, b, reg, p):
    diff = frf_sub(a, b, reg, p)
    return len(diff[0]) == 0


def frf_make_c4(name, num_z, den_z, t_mp, reg, nv, p):
    z_p = mp_pow(num_z, p, nv, p)
    td_p = mp_mul(t_mp, mp_pow(den_z, p, nv, p), p)
    d_poly = mp_add(z_p, td_p, p)
    reg[name] = d_poly
    hm = (z_p, {name: 1})
    hp = (td_p, {name: 1})
    bm = {}
    bp = {}
    k = 1
    while k < p:
        bm[k] = (mp_mul(mp_pow(num_z, p - k, nv, p), mp_pow(den_z, k, nv, p), p), {name: 1})
        bp[k] = (mp_mul(mp_pow(num_z, k, nv, p), mp_pow(den_z, p - k, nv, p), p), {name: 1})
        k = k + 1
    return {"D": d_poly, "Hm": hm, "Hp": hp, "Bm": bm, "Bp": bp}


# --- Direct Rational Functions: (num_mp, den_mp) ---


def rf_from_mp(poly, nv, p):
    return (poly, mp_const(1, nv, p))


def rf_const(c, nv, p):
    return (mp_const(c, nv, p), mp_const(1, nv, p))


def rf_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0 or len(a[0]) == 0:
        return ({}, a[1])
    return (mp_scale(a[0], sm, p), a[1])


def rf_add(a, b, p):
    if len(a[0]) == 0:
        return b
    if len(b[0]) == 0:
        return a
    if a[1] == b[1]:
        return (mp_add(a[0], b[0], p), a[1])
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    return rf_add(a, rf_scale(b, p - 1, p), p)


def rf_mul(a, b, p):
    if len(a[0]) == 0 or len(b[0]) == 0:
        return ({}, a[1])
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    if len(b[0]) == 0:
        raise ZeroDivisionError("rf_div by 0")
    if len(a[0]) == 0:
        return ({}, b[0])
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_pow(a, e, nv, p):
    if e == 0:
        return rf_const(1, nv, p)
    if len(a[0]) == 0:
        return ({}, mp_const(1, nv, p))
    return (mp_pow(a[0], e, nv, p), mp_pow(a[1], e, nv, p))


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_c4_switch(z_rf, t_rf, nv, p):
    num_z, den_z = z_rf
    t_mp = t_rf[0]
    zp = mp_pow(num_z, p, nv, p)
    tdp = mp_mul(t_mp, mp_pow(den_z, p, nv, p), p)
    d_mp = mp_add(zp, tdp, p)
    hm = (zp, d_mp)
    hp = (tdp, d_mp)
    b_dict = {}
    k = 1
    while k < p:
        b_dict[k] = (mp_mul(mp_pow(num_z, k, nv, p), mp_pow(den_z, p - k, nv, p), p), d_mp)
        k = k + 1
    return hm, hp, b_dict


def rf_c2_poly_inv(u_rf, coeffs, nv, p):
    nu, du = u_rf
    deg = len(coeffs) - 1
    k_mp = {}
    j = 0
    while j <= deg:
        if coeffs[j] != 0:
            term = mp_scale(mp_mul(mp_pow(nu, j, nv, p), mp_pow(du, deg - j, nv, p), p), coeffs[j], p)
            k_mp = mp_add(k_mp, term, p)
        j = j + 1
    return (mp_pow(du, deg, nv, p), k_mp)


def rf_add_same_base(num_exp_list, base_d, nv, p):
    max_e = max(e for _, e in num_exp_list)
    acc = {}
    for nm, e in num_exp_list:
        if len(nm) == 0:
            continue
        if max_e > e:
            nm = mp_mul(nm, mp_pow(base_d, max_e - e, nv, p), p)
        acc = mp_add(acc, nm, p)
    return (acc, mp_pow(base_d, max_e, nv, p))


def rf_geom_sum_den(h_rf, n_terms, nv, p):
    num_h, den_h = h_rf
    acc = {}
    i = 0
    while i < n_terms:
        term = mp_mul(mp_pow(num_h, i, nv, p), mp_pow(den_h, n_terms - 1 - i, nv, p), p)
        acc = mp_add(acc, term, p)
        i = i + 1
    return (acc, mp_pow(den_h, n_terms - 1, nv, p))


# --- Sparse Laurent Series over F_p((t)): dict[int, int] ---


def ls_val(s):
    if len(s) == 0:
        return None
    return min(s)


def ls_trim(s, prec):
    return {e: c for e, c in s.items() if e < prec and c != 0}


def ls_trim_rel(s, rel_prec):
    v = ls_val(s)
    if v is None:
        return {}
    cap = v + rel_prec
    return {e: c for e, c in s.items() if e < cap and c != 0}


def ls_add(a, b, p, prec=None):
    res = dict(a)
    for e, c in b.items():
        if prec is not None and e >= prec:
            continue
        nv = mod_p(res.get(e, 0) + c, p)
        if nv == 0:
            res.pop(e, None)
        else:
            res[e] = nv
    if prec is not None:
        res = ls_trim(res, prec)
    return res


def ls_sub(a, b, p, prec=None):
    res = dict(a)
    for e, c in b.items():
        if prec is not None and e >= prec:
            continue
        nv = mod_p(res.get(e, 0) - c, p)
        if nv == 0:
            res.pop(e, None)
        else:
            res[e] = nv
    if prec is not None:
        res = ls_trim(res, prec)
    return res


def ls_scale(a, sc, p):
    sm = mod_p(sc, p)
    if sm == 0 or len(a) == 0:
        return {}
    return {e: mod_p(c * sm, p) for e, c in a.items()}


def ls_mul(a, b, p, prec):
    if len(a) == 0 or len(b) == 0:
        return {}
    res = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ec = ea + eb
            if ec < prec:
                nv = mod_p(res.get(ec, 0) + ca * cb, p)
                if nv == 0:
                    res.pop(ec, None)
                else:
                    res[ec] = nv
    return res


def ls_mul_rel(a, b, p, rel_prec):
    va = ls_val(a)
    vb = ls_val(b)
    if va is None or vb is None:
        return {}
    return ls_mul(a, b, p, va + vb + rel_prec)


def ls_inv(a, p, rel_prec):
    v = ls_val(a)
    if v is None:
        raise ZeroDivisionError("ls_inv of 0")
    inv_c0 = inv_p(a[v], p)
    # Normalize a = t^v * c0 * (1 + u) where u has val >= 1
    u = {}
    for e, c in a.items():
        if e > v and e - v < rel_prec:
            u[e - v] = mod_p(c * inv_c0, p)
    # Newton iteration for (1 + u)^{-1} mod t^{rel_prec}
    inv_u = {0: 1}
    cur_p = 1
    while cur_p < rel_prec:
        nxt_p = cur_p + cur_p
        if nxt_p > rel_prec:
            nxt_p = rel_prec
        u_tr = ls_trim(u, nxt_p)
        prod = ls_mul(inv_u, ls_add({0: 1}, u_tr, p, nxt_p), p, nxt_p)
        err = ls_sub({0: 1}, prod, p, nxt_p)
        inv_u = ls_add(inv_u, ls_mul(inv_u, err, p, nxt_p), p, nxt_p)
        cur_p = nxt_p
    return {e - v: mod_p(c * inv_c0, p) for e, c in inv_u.items()}


def ls_div(a, b, p, prec):
    va = ls_val(a)
    vb = ls_val(b)
    if vb is None:
        raise ZeroDivisionError("ls_div by 0")
    if va is None:
        return {}
    rel_p = prec - (va - vb) + 4
    if rel_p < 4:
        rel_p = 4
    return ls_mul(a, ls_inv(b, p, rel_p), p, prec)


def ls_div_rel(a, b, p, rel_prec):
    va = ls_val(a)
    vb = ls_val(b)
    if vb is None:
        raise ZeroDivisionError("ls_div_rel by 0")
    if va is None:
        return {}
    return ls_mul_rel(a, ls_inv(b, p, rel_prec + 2), p, rel_prec)


def ls_pow(a, e, p, prec):
    if e == 0:
        return {0: 1} if prec > 0 else {}
    if len(a) == 0:
        return {}
    va = ls_val(a)
    rel_p = prec - va * e + 4
    if rel_p < 4:
        rel_p = 4
    res = {0: 1}
    base = a
    exp = e
    while exp > 0:
        if exp & 1:
            res = ls_mul_rel(res, base, p, rel_p)
        exp = exp >> 1
        if exp > 0:
            base = ls_mul_rel(base, base, p, rel_p)
    return ls_trim(res, prec)


def ls_pow_rel(a, e, p, rel_prec):
    if e == 0:
        return {0: 1}
    if len(a) == 0:
        return {}
    res = {0: 1}
    base = a
    exp = e
    while exp > 0:
        if exp & 1:
            res = ls_mul_rel(res, base, p, rel_prec)
        exp = exp >> 1
        if exp > 0:
            base = ls_mul_rel(base, base, p, rel_prec)
    return ls_trim_rel(res, rel_prec)


def ls_c4_eval(num_s, den_s, p, prec):
    rp = prec + 24
    zp = ls_pow_rel(num_s, p, p, rp)
    tdp = ls_mul_rel({1: 1}, ls_pow_rel(den_s, p, p, rp), p, rp)
    d_s = ls_trim_rel(ls_add(zp, tdp, p), rp)
    hm = ls_trim(ls_div_rel(zp, d_s, p, rp), prec)
    hp = ls_trim(ls_div_rel(tdp, d_s, p, rp), prec)
    bm = {}
    bp = {}
    k = 1
    while k < p:
        bm[k] = ls_trim(ls_div_rel(ls_mul_rel(ls_pow_rel(num_s, p - k, p, rp), ls_pow_rel(den_s, k, p, rp), p, rp), d_s, p, rp), prec)
        bp[k] = ls_trim(ls_div_rel(ls_mul_rel(ls_pow_rel(num_s, k, p, rp), ls_pow_rel(den_s, p - k, p, rp), p, rp), d_s, p, rp), prec)
        k = k + 1
    return {"Hm": hm, "Hp": hp, "Bm": bm, "Bp": bp}


def pow_mod(base, exp, p):
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        if e & 1:
            res = mod_p(res * b, p)
        b = mod_p(b * b, p)
        e = e >> 1
    return res


def ls_eval_mp(poly, vals, p, prec):
    if len(poly) == 0:
        return {}
    nv = len(vals)
    max_e = [0] * nv
    for ex in poly:
        i = 0
        while i < nv:
            if ex[i] > max_e[i]:
                max_e[i] = ex[i]
            i = i + 1
    neg_pad = 0
    i = 0
    while i < nv:
        vi = ls_val(vals[i])
        if vi is not None and vi < 0:
            neg_pad = neg_pad + (-vi) * max_e[i]
        i = i + 1
    rel_p = prec + neg_pad + 24
    pows = []
    i = 0
    while i < nv:
        vi = ls_val(vals[i])
        plist = [{0: 1}]
        j = 1
        while j <= max_e[i]:
            if vi is None:
                plist.append({})
            else:
                plist.append(ls_mul_rel(plist[-1], vals[i], p, rel_p))
            j = j + 1
        pows.append(plist)
        i = i + 1
    acc = {}
    for ex, c in poly.items():
        term = {0: c}
        i = 0
        while i < nv:
            if ex[i] > 0:
                term = ls_mul_rel(term, pows[i][ex[i]], p, rel_p)
                if len(term) == 0:
                    break
            i = i + 1
        if len(term) > 0:
            acc = ls_add(acc, term, p, prec)
    return ls_trim(acc, prec)


def ls_eval_mp_rel(poly, vals, p, rel_prec, pcache):
    if len(poly) == 0:
        return {}
    nv = len(vals)
    val_vs = [ls_val(v) for v in vals]
    mono_info = []
    multi_vars = []
    for idx in range(nv):
        v = vals[idx]
        if len(v) == 0:
            mono_info.append((None, 0))
        elif len(v) == 1:
            e0 = next(iter(v))
            mono_info.append((e0, v[e0]))
        else:
            mono_info.append(None)
            multi_vars.append(idx)
    grouped = {}
    min_mv = None
    for ex, c in poly.items():
        mv = 0
        m_exp = 0
        m_cf = c
        is_z = False
        for idx in range(nv):
            ev = ex[idx]
            if ev == 0:
                continue
            vi = val_vs[idx]
            if vi is None:
                is_z = True
                break
            mv = mv + ev * vi
            mi = mono_info[idx]
            if mi is not None:
                m_exp = m_exp + ev * mi[0]
                if mi[1] != 1:
                    m_cf = mod_p(m_cf * pow_mod(mi[1], ev, p), p)
        if is_z or m_cf == 0:
            continue
        if min_mv is None or mv < min_mv:
            min_mv = mv
        mkey = tuple(ex[idx] for idx in multi_vars)
        gd = grouped.get(mkey)
        if gd is None:
            gd = {}
            grouped[mkey] = gd
        nv_c = mod_p(gd.get(m_exp, 0) + m_cf, p)
        if nv_c == 0:
            gd.pop(m_exp, None)
        else:
            gd[m_exp] = nv_c
    if min_mv is None:
        return {}
    abs_cut = min_mv + rel_prec + 8
    if len(multi_vars) == 0:
        return ls_trim(grouped.get((), {}), abs_cut)
    for idx in multi_vars:
        if idx not in pcache:
            pcache[idx] = {0: {0: 1}, 1: vals[idx]}

    def get_pow(idx, e):
        d = pcache[idx]
        if e in d:
            return d[e]
        q, r = divmod_nonneg(e, 2)
        half = get_pow(idx, q)
        sq = ls_mul_rel(half, half, p, rel_prec + 8)
        val = ls_mul_rel(sq, d[1], p, rel_prec + 8) if r == 1 else sq
        d[e] = val
        return val

    acc = {}
    for mkey, cf_ls in grouped.items():
        if len(cf_ls) == 0:
            continue
        term = cf_ls
        for pos, idx in enumerate(multi_vars):
            ev = mkey[pos]
            if ev > 0:
                term = ls_mul_rel(term, get_pow(idx, ev), p, rel_prec + 8)
        acc = ls_add(acc, term, p, abs_cut)
    return ls_trim(acc, abs_cut)


def ls_eval_frf(frf_val, reg, vals, p, rel_prec, dcache, pcache):
    num_mp, den_map = frf_val
    nv_s = ls_eval_mp_rel(num_mp, vals, p, rel_prec + 6, pcache)
    if len(nv_s) == 0:
        return {}
    den_s = {0: 1}
    for dname, dexp in den_map.items():
        if dname not in dcache:
            dcache[dname] = ls_eval_mp_rel(reg[dname], vals, p, rel_prec + 6, pcache)
        den_s = ls_mul_rel(den_s, ls_pow_rel(dcache[dname], dexp, p, rel_prec + 6), p, rel_prec + 6)
    return ls_div_rel(nv_s, den_s, p, rel_prec)


def ls_eval_univar(coeffs, y_s, p, prec):
    acc = {}
    yp = {0: 1}
    for cj in coeffs:
        if len(cj) > 0:
            acc = ls_add(acc, ls_mul(cj, yp, p, prec), p, prec)
        yp = ls_mul(yp, y_s, p, prec)
    return acc


def ls_eval_mp_poly_y(poly_3, x_s, p, prec):
    dy = mp_deg_in(poly_3, 2)
    coeffs = [{} for _ in range(dy + 1)]
    xpows = [{0: 1}]
    dx = mp_deg_in(poly_3, 1)
    i = 1
    while i <= dx:
        xpows.append(ls_mul_rel(xpows[-1], x_s, p, prec + 24))
        i = i + 1
    for (et, ex, ey), cv in poly_3.items():
        tm = ls_mul_rel({et: cv}, xpows[ex], p, prec + 24)
        coeffs[ey] = ls_add(coeffs[ey], tm, p, prec)
    return coeffs


def ls_hensel_1d(coeffs, y0, p, prec):
    # Quadratic Newton-Hensel lift of simple root of sum coeffs[j] Y^j = 0
    dcoeffs = []
    j = 1
    while j < len(coeffs):
        dcoeffs.append(ls_scale(coeffs[j], j, p))
        j = j + 1
    y = dict(y0)
    wprec = prec + 20
    step = 0
    while step < 12:
        fv = ls_eval_univar(coeffs, y, p, wprec)
        vf = ls_val(fv)
        if vf is None or vf >= prec:
            return ls_trim(y, prec), vf
        dfv = ls_eval_univar(dcoeffs, y, p, wprec)
        y = ls_sub(y, ls_div(fv, dfv, p, wprec), p, wprec)
        step = step + 1
    fv = ls_eval_univar(coeffs, y, p, wprec)
    return ls_trim(y, prec), ls_val(fv)


def ls_hensel_fn(f_fn, df_fn, y0, prec, p):
    y = dict(y0)
    wprec = prec + 24
    step = 0
    while step < 12:
        fv = f_fn(y)
        vf = ls_val(fv)
        if vf is None or vf >= prec:
            return ls_trim(y, prec)
        dfv = df_fn(y)
        y = ls_sub(y, ls_div(fv, dfv, p, wprec), p, wprec)
        step = step + 1
    return ls_trim(y, prec)


# --- Tropical Envelope, 1D LP Duality & Rank-3 Lex Tuples ---


def poly_to_terms(poly_3, q):
    out = []
    for (et, ex, ey), cv in poly_3.items():
        if cv != 0 and ey < q:
            out.append((ey, ex, et))
    return out


def tropical_mu_scaled(terms, q, u_val, scale_m):
    best = None
    for j, i_x, v_t in terms:
        mult = div_exact(scale_m, q - j)
        cand = mult * (v_t + i_x * u_val)
        if best is None or cand < best:
            best = cand
    return best


def lp_duality_mk_scaled(terms, q, k, g1, g2, scale_m):
    rising = []
    falling = []
    best = None
    for j, i_x, v_t in terms:
        dj = q - j
        s_num = i_x - k * dj
        mult = div_exact(scale_m, dj)
        if s_num == 0:
            cand = mult * v_t
        elif s_num > 0:
            cand = mult * (v_t + s_num * g2)
            rising.append((v_t, s_num, dj))
        else:
            cand = mult * (v_t + s_num * g1)
            falling.append((v_t, -s_num, dj))
        if best is None or cand < best:
            best = cand
    for v1, n2, dj1 in rising:
        for v2, n1, dj2 in falling:
            cand = div_exact(scale_m * (n1 * v1 + n2 * v2), n2 * dj2 + n1 * dj1)
            if best is None or cand < best:
                best = cand
    return best


def eval_env_ld(poly_3, d, l_d, u_val):
    best = None
    for ex in poly_3:
        j = ex[2]
        if j >= d:
            continue
        cand = div_exact(l_d, d - j) * (ex[0] + ex[1] * u_val)
        if best is None or cand < best:
            best = cand
    return best


def rat_lt(n1, d1, n2, d2):
    return n1 * d2 < n2 * d1


def eval_lp_dual_rat(poly_3, d, k, g1, g2):
    rising = []
    falling = []
    best_n = None
    best_d = 1
    for ex, coeff in poly_3.items():
        if coeff == 0 or ex[2] >= d:
            continue
        dj = d - ex[2]
        v_t = ex[0]
        s_num = ex[1] - k * dj
        if s_num == 0:
            cn, cd = v_t, dj
        elif s_num > 0:
            cn, cd = v_t + s_num * g2, dj
            rising.append((v_t, s_num, dj))
        else:
            cn, cd = v_t + s_num * g1, dj
            falling.append((v_t, -s_num, dj))
        if best_n is None or rat_lt(cn, cd, best_n, best_d):
            best_n, best_d = cn, cd
    for v1, n2, dj1 in rising:
        for v2, n1, dj2 in falling:
            cn = n1 * v1 + n2 * v2
            cd = n2 * dj2 + n1 * dj1
            if best_n is None or rat_lt(cn, cd, best_n, best_d):
                best_n, best_d = cn, cd
    return best_n, best_d


def is_pure_mp_winner(poly_3, m_val, p, qt, qx, c_alpha, u_val, l_d):
    d = m_val * p
    mu_u = qt + qx * u_val
    if eval_env_ld(poly_3, d, l_d, u_val) != l_d * mu_u:
        return False
    neg_cp = mod_p(-c_alpha, p)
    for j in range(d):
        qj, rj = divmod_nonneg(j, p)
        target_v = (d - j) * mu_u
        sum_t = 0
        for ex, coeff in poly_3.items():
            if ex[2] != j:
                continue
            val = ex[0] + ex[1] * u_val
            if val < target_v:
                return False
            if val == target_v:
                sum_t = mod_p(sum_t + coeff, p)
        if rj != 0:
            if sum_t != 0:
                return False
        else:
            exp_pow = m_val - qj
            b_c = fp_binom(m_val, qj, p)
            pw = 1
            for _ in range(exp_pow):
                pw = mod_p(pw * neg_cp, p)
            want = mod_p(b_c * pw, p)
            if poly_3.get((exp_pow * p * qt, exp_pow * p * qx, j), 0) != want or sum_t != want:
                return False
    return True


def lex_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def lex_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def lex_scale(a, n):
    return (a[0] * n, a[1] * n, a[2] * n)


def lex_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if v < best:
            best = v
    return best


def lex_c4_char2(vz):
    vt = (0, 0, 1)
    v2z = lex_scale(vz, 2)
    vd = lex_min([v2z, vt])
    return (lex_sub(v2z, vd), lex_sub(vt, vd), lex_sub(vz, vd))


# ============================================================================
# Section 1: Suite 1 — Pure (A1)+(A2) Downgrade, Small-Prime Wild (p = 2, 3),
#            Char-2 Cubics, & Char-2 Quartics (Thms 1.1-1.4 + R31-A3 Catches)
# ============================================================================


def verify_char2_varying_quartic_core_master_frf(core_c, diff_c):
    """Thm 1.4: Exact 5-var (t, U, A, TS, eta) zero-basepoint 3-leaf Core Master
    using factored denominators (D1, D2, K1, K2) over F_2."""
    p = 2
    nv = 5
    t_m, u_m, a_m, ts_m, _ = [mp_var(i, nv) for i in range(nv)]
    one_m = mp_const(1, nv, p)
    t, u, a, ts, eta = [frf_from_mp(mp_var(i, nv)) for i in range(nv)]
    one = frf_from_mp(one_m)
    t_fl = frf_mul(t, frf_pow(ts, 4, nv, p), p)

    def eval_hom_frf(cc):
        acc = frf_from_mp({})
        j = 0
        while j <= 4:
            if cc[j]:
                acc = frf_add(acc, frf_mul(frf_pow(u, j, nv, p), frf_pow(a, 4 - j, nv, p), p), {}, p)
            j = j + 1
        return acc

    f_rf = frf_add(frf_add(eval_hom_frf(core_c), frf_mul(eta, eval_hom_frf(diff_c), p), {}, p), t_fl, {}, p)
    reg = {}
    s1 = frf_make_c4("D1", u_m, ts_m, t_m, reg, nv, p)
    s2 = frf_make_c4("D2", a_m, ts_m, t_m, reg, nv, p)
    # Regularized v1 = A U / D1, v2 = U A / D2
    au_m = mp_mul(a_m, u_m, p)
    v1 = (au_m, {"D1": 1})
    v2 = (au_m, {"D2": 1})
    rev_c = list(reversed(core_c))
    k1_m = {}
    k2_m = {}
    j = 0
    while j <= 4:
        if rev_c[j]:
            k1_m = mp_add(k1_m, mp_mul(mp_pow(au_m, j, nv, p), mp_pow(reg["D1"], 4 - j, nv, p), p), p)
        if core_c[j]:
            k2_m = mp_add(k2_m, mp_mul(mp_pow(au_m, j, nv, p), mp_pow(reg["D2"], 4 - j, nv, p), p), p)
        j = j + 1
    reg["K1"] = k1_m
    reg["K2"] = k2_m
    e1_rev = (mp_pow(reg["D1"], 4, nv, p), {"K1": 1})
    e2_fwd = (mp_pow(reg["D2"], 4, nv, p), {"K2": 1})
    for dname in ("D1", "D2", "K1", "K2"):
        assert mp_eval_at_zero(reg[dname], [1, 2]) != {}
    h1m, h1p, b1 = s1["Hm"], s1["Hp"], s1["Bp"][1]
    h2m, h2p, b2 = s2["Hm"], s2["Hp"], s2["Bp"][1]
    w1 = frf_pow(h1m, 4, nv, p)
    w2 = frf_mul(frf_pow(h1p, 4, nv, p), frf_pow(h2m, 4, nv, p), p)
    w3 = frf_mul(frf_pow(h1p, 4, nv, p), frf_pow(h2p, 4, nv, p), p)
    assert frf_eq(frf_add(w1, frf_add(w2, w3, reg, p), reg, p), one, reg, p)
    n1 = frf_mul(frf_mul(t, w1, p), frf_mul(frf_pow(b1, 4, nv, p), e1_rev, p), p)
    n2 = frf_mul(frf_mul(t, w2, p), frf_mul(frf_pow(b2, 4, nv, p), e2_fwd, p), p)
    n3 = w3
    e1 = n1
    for j in range(5):
        if core_c[j] and j >= 1:
            for a_i in range(j):
                tm = frf_mul(frf_mul(t, frf_mul(frf_pow(h1m, 3 + a_i, nv, p), frf_pow(b1, 2, nv, p), p), p), frf_mul(frf_pow(v1, 4 - j, nv, p), e1_rev, p), p)
                e1 = frf_add(e1, tm, reg, p)
        if diff_c[j]:
            td = frf_mul(eta, frf_mul(frf_pow(h1m, 4 + j, nv, p), frf_mul(frf_pow(v1, 4 - j, nv, p), e1_rev, p), p), p)
            e1 = frf_add(e1, td, reg, p)
    assert frf_eq(frf_mul(n1, f_rf, p), frf_mul(t_fl, frf_add(w1, e1, reg, p), p), reg, p)
    e2 = n2
    for j in range(5):
        if core_c[j] and j <= 3:
            for a_i in range(4 - j):
                tm2 = frf_mul(frf_mul(t, frf_mul(frf_pow(h1p, 4, nv, p), frf_mul(frf_pow(h2m, 3 + a_i, nv, p), frf_pow(b2, 2, nv, p), p), p), p), frf_mul(frf_pow(v2, j, nv, p), e2_fwd, p), p)
                e2 = frf_add(e2, tm2, reg, p)
        if diff_c[j]:
            td2 = frf_mul(eta, frf_mul(frf_mul(frf_pow(h1p, 4, nv, p), frf_pow(h2m, 8 - j, nv, p), p), frf_mul(frf_pow(v2, j, nv, p), e2_fwd, p), p), p)
            e2 = frf_add(e2, td2, reg, p)
    assert frf_eq(frf_mul(n2, f_rf, p), frf_mul(t_fl, frf_add(w2, e2, reg, p), p), reg, p)
    e3 = frf_from_mp({})
    for j in range(5):
        mon3 = frf_mul(frf_pow(t, 3, nv, p), frf_mul(frf_mul(frf_pow(h1p, 4 - j, nv, p), frf_pow(b1, j, nv, p), p), frf_mul(frf_pow(h2p, j, nv, p), frf_pow(b2, 4 - j, nv, p), p), p), p)
        if core_c[j]:
            e3 = frf_add(e3, mon3, reg, p)
        if diff_c[j]:
            e3 = frf_add(e3, frf_mul(eta, mon3, p), reg, p)
    assert frf_eq(frf_mul(n3, f_rf, p), frf_mul(t_fl, frf_add(w3, e3, reg, p), p), reg, p)
    n_all = frf_add(frf_add(n1, n2, reg, p), n3, reg, p)
    e_all = frf_add(frf_add(e1, e2, reg, p), e3, reg, p)
    assert frf_eq(frf_mul(n_all, f_rf, p), frf_mul(t_fl, frf_add(one, e_all, reg, p), p), reg, p)
    return True


def run_suite1_a1a2_smallp_char2():
    ok = 0

    # --- 1A: Thm 1.1(1) Closed-Ball MIN-MAXVAL & r-Coset Packing ---
    for p_t, r_pack in [(2, 4), (3, 6), (5, 5)]:
        vals = [3 + j for j in range(r_pack)]
        min_v = min(vals)
        q_ser = {}
        for s_idx in range(r_pack):
            q_ser = ls_add(q_ser, {s_idx + r_pack * vals[s_idx]: 1}, p_t, r_pack * (min_v + r_pack) + r_pack + 2)
        assert ls_val(q_ser) == r_pack * min_v
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_ball5 = mp_add(
        mp_add(mp_pow(y3, 5, 3, 5), mp_mul(mp_mul(mp_pow(t3, 2, 3, 5), x3, 5), mp_pow(y3, 4, 3, 5), 5), 5),
        mp_add(
            mp_mul(mp_mul(mp_pow(t3, 5, 3, 5), mp_pow(x3, 2, 3, 5), 5), mp_pow(y3, 2, 3, 5), 5),
            mp_add(mp_add(mp_mul(mp_pow(t3, 5, 3, 5), mp_pow(x3, 5, 3, 5), 5), mp_pow(t3, 10, 3, 5), 5), mp_mul(mp_pow(t3, 11, 3, 5), x3, 5), 5),
            5,
        ),
        5,
    )
    l5 = 60
    assert tropical_mu_scaled(poly_to_terms(f_ball5, 5), 5, 0, l5) == 60
    alpha_b = mp_sub({}, mp_add(mp_mul(t3, x3, 5), mp_pow(t3, 2, 3, 5), 5), 5)
    f_ball5_s = mp_shift_var(f_ball5, 2, alpha_b, 3, 5)
    assert tropical_mu_scaled(poly_to_terms(f_ball5_s, 5), 5, 0, l5) == 72
    assert ls_val(ls_eval_mp(f_ball5, [{1: 1}, {0: 1}, {-1: 1}], 5, 10)) == -5
    ok = ok + 1

    # --- 1B: Thm 1.1(2) Exact 1D LP Duality Defeating R26-P11-3 Concave Tent ---
    tent_b = [(4, 4, 100), (4, 0, 300), (0, 10, 750)]
    tent_a = [(4, 4, 100), (4, 0, 300), (0, 10, 1005)]
    m_sc = 600
    assert tropical_mu_scaled(tent_b, 5, 0, m_sc) == 100 * m_sc and tropical_mu_scaled(tent_a, 5, 0, m_sc) == 100 * m_sc
    assert tropical_mu_scaled(tent_b, 5, 100, m_sc) - 200 * m_sc == 100 * m_sc
    assert tropical_mu_scaled(tent_a, 5, 100, m_sc) - 200 * m_sc == 100 * m_sc
    m2_b = lp_duality_mk_scaled(tent_b, 5, 2, 0, 100, m_sc)
    m2_a = lp_duality_mk_scaled(tent_a, 5, 2, 0, 100, m_sc)
    assert m2_b == 150 * m_sc and m2_a == 200 * m_sc
    assert m2_b == max(tropical_mu_scaled(tent_b, 5, u, m_sc) - 2 * u * m_sc for u in range(101))
    assert m2_a == max(tropical_mu_scaled(tent_a, 5, u, m_sc) - 2 * u * m_sc for u in range(101))
    ok = ok + 1

    # --- 1C: Thm 1.1(2) Invariant Box B_F & Strict S(c) Ascent on Live Char-5 Annulus ---
    f_ann5 = mp_add(
        mp_add(mp_pow(y3, 5, 3, 5), mp_mul(mp_mul(mp_pow(t3, 200, 3, 5), mp_pow(x3, 2, 3, 5), 5), mp_pow(y3, 3, 3, 5), 5), 5),
        mp_add(
            mp_mul(mp_mul(mp_pow(t3, 250, 3, 5), x3, 5), mp_pow(y3, 2, 3, 5), 5),
            mp_add(mp_add(mp_mul(mp_pow(t3, 10, 3, 5), mp_pow(x3, 10, 3, 5), 5), mp_mul(mp_pow(t3, 150, 3, 5), mp_pow(x3, 5, 3, 5), 5), 5), mp_pow(t3, 301, 3, 5), 5),
            5,
        ),
        5,
    )
    m_sc5 = 1
    for dc in range(1, 55):
        m_sc5 = lcm_pos(m_sc5, dc)
    t0 = poly_to_terms(f_ann5, 5)
    mu_1 = tropical_mu_scaled(t0, 5, 1, l5)
    mu_100 = tropical_mu_scaled(t0, 5, 100, l5)
    nu_box = [max(ceil_div_int(mu_1 - k * l5, l5), ceil_div_int(mu_100 - k * 100 * l5, l5)) for k in range(3)]
    assert 2 >= nu_box[2] and 30 >= nu_box[1]
    f_ann5_1 = mp_shift_var(f_ann5, 2, mp_scale(mp_mul(mp_pow(t3, 2, 3, 5), mp_pow(x3, 2, 3, 5), 5), 4, 5), 3, 5)
    f_ann5_2 = mp_shift_var(f_ann5_1, 2, mp_scale(mp_mul(mp_pow(t3, 30, 3, 5), x3, 5), 4, 5), 3, 5)
    t1, t2 = poly_to_terms(f_ann5_1, 5), poly_to_terms(f_ann5_2, 5)
    for ui in range(1, 101):
        assert tropical_mu_scaled(t0, 5, ui, l5) <= tropical_mu_scaled(t1, 5, ui, l5) <= tropical_mu_scaled(t2, 5, ui, l5)
    mv0 = [lp_duality_mk_scaled(t0, 5, k, 1, 100, m_sc5) for k in range(3)]
    mv1 = [lp_duality_mk_scaled(t1, 5, k, 1, 100, m_sc5) for k in range(3)]
    mv2 = [lp_duality_mk_scaled(t2, 5, k, 1, 100, m_sc5) for k in range(3)]
    assert mv0[2] < mv1[2] and mv1[1] < mv2[1] and sum(mv0) < sum(mv1) < sum(mv2)
    ok = ok + 1

    # --- 1D: (A1)+(A2) AS Downgrade (p=2,3,5) + Outer-Pole Phase-2 + Non-Monic Reduction (p=2,3,5,7) ---
    for p_as in (2, 3, 5):
        ta, xa, ya = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
        f_as0 = mp_add(
            mp_add(mp_pow(ya, p_as, 3, p_as), mp_mul(mp_mul(mp_pow(ta, 2 * p_as, 3, p_as), mp_pow(xa, p_as - 1, 3, p_as), p_as), ya, p_as), p_as),
            mp_add(mp_mul(mp_pow(ta, p_as, 3, p_as), mp_pow(xa, p_as, 3, p_as), p_as), mp_pow(ta, 3 * p_as + 1, 3, p_as), p_as),
            p_as,
        )
        f_as1 = mp_shift_var(f_as0, 2, mp_scale(mp_mul(ta, xa, p_as), p_as - 1, p_as), 3, p_as)
        assert sum(lp_duality_mk_scaled(poly_to_terms(f_as1, p_as), p_as, k, 1, 20, m_sc5) for k in range(2)) > sum(lp_duality_mk_scaled(poly_to_terms(f_as0, p_as), p_as, k, 1, 20, m_sc5) for k in range(2))
        cp1 = mp_coeff_in(mp_coeff_in(f_as1, 2, 0), 1, p_as)
        assert mod_p(mp_min_val_in(cp1, 0), p_as) == 1
    t2r, c2r = mp_var(0, 2), mp_var(1, 2)
    p_ph2 = mp_add(mp_add(mp_pow(c2r, 5, 2, 5), mp_mul(mp_pow(t2r, 4, 2, 5), c2r, 5), 5), mp_add(mp_const(1, 2, 5), mp_pow(t2r, 5, 2, 5), 5), 5)
    assert ls_val(ls_eval_mp(p_ph2, [{1: 1}, {}], 5, 12)) == 0
    assert ls_val(ls_eval_mp(p_ph2, [{1: 1}, {0: 4}], 5, 12)) == 4
    assert ls_val(ls_eval_mp(p_ph2, [{1: 1}, {0: 4, 1: 2}], 5, 12)) == 4
    for p_m in (2, 3, 5, 7):
        nv_m = p_m + 3
        av = [mp_var(j, nv_m) for j in range(p_m + 1)]
        yv, ypv = mp_var(p_m + 1, nv_m), mp_var(p_m + 2, nv_m)
        f_nm = {}
        for j in range(p_m + 1):
            f_nm = mp_add(f_nm, mp_mul(av[j], mp_pow(yv, j, nv_m, p_m), p_m), p_m)
        f_gm = mp_pow(ypv, p_m, nv_m, p_m)
        for j in range(p_m):
            f_gm = mp_add(f_gm, mp_mul(mp_mul(av[j], mp_pow(av[p_m], p_m - 1 - j, nv_m, p_m), p_m), mp_pow(ypv, j, nv_m, p_m), p_m), p_m)
        assert mp_subst_list(f_gm, av + [yv, mp_mul(av[p_m], yv, p_m)], nv_m, p_m) == mp_mul(mp_pow(av[p_m], p_m - 1, nv_m, p_m), f_nm, p_m)
    ok = ok + 1

    # --- 1E: R31-A3-2+2b Regression (Interior-Winner, Tent-Peak Leading-Term, & Child-Disk Box B_F^child) ---
    f_int3 = mp_add(
        mp_add(mp_pow(y3, 3, 3, 3), mp_mul(mp_pow(t3, 100, 3, 3), y3, 3), 3),
        mp_add(mp_add(mp_mul(t3, mp_pow(x3, 4, 3, 3), 3), mp_mul(mp_pow(t3, 3, 3, 3), mp_pow(x3, 3, 3, 3), 3), 3), mp_pow(t3, 16, 3, 3), 3),
        3,
    )
    f_int3_s = mp_shift_var(f_int3, 2, mp_scale(mp_mul(t3, x3, 3), 2, 3), 3, 3)
    assert tropical_mu_scaled(poly_to_terms(f_int3, 3), 3, 0, 6) == tropical_mu_scaled(poly_to_terms(f_int3_s, 3), 3, 0, 6) == 2
    assert sum(lp_duality_mk_scaled(poly_to_terms(f_int3_s, 3), 3, k, -1, 20, m_sc5) for k in range(2)) > sum(lp_duality_mk_scaled(poly_to_terms(f_int3, 3), 3, k, -1, 20, m_sc5) for k in range(2))
    f_peak3 = mp_add(
        mp_add(mp_pow(y3, 3, 3, 3), mp_mul(mp_pow(t3, 100, 3, 3), y3, 3), 3),
        mp_add(mp_add(mp_mul(mp_pow(t3, 2, 3, 3), mp_pow(x3, 4, 3, 3), 3), mp_mul(mp_pow(t3, 3, 3, 3), mp_pow(x3, 3, 3, 3), 3), 3), mp_add(mp_mul(mp_pow(t3, 4, 3, 3), mp_pow(x3, 2, 3, 3), 3), mp_pow(t3, 16, 3, 3), 3), 3),
        3,
    )
    f_peak3_s = mp_shift_var(f_peak3, 2, mp_scale(mp_mul(t3, x3, 3), 2, 3), 3, 3)
    assert sum(lp_duality_mk_scaled(poly_to_terms(f_peak3, 3), 3, k, 0, 20, m_sc5) for k in range(2)) == sum(lp_duality_mk_scaled(poly_to_terms(f_peak3_s, 3), 3, k, 0, 20, m_sc5) for k in range(2))
    f_lead3 = mp_add(
        mp_add(mp_pow(y3, 3, 3, 3), mp_mul(mp_pow(t3, 100, 3, 3), y3, 3), 3),
        mp_add(mp_add(mp_mul(mp_pow(t3, 3, 3, 3), mp_pow(x3, 6, 3, 3), 3), mp_mul(mp_pow(t3, 4, 3, 3), mp_pow(x3, 5, 3, 3), 3), 3), mp_add(mp_mul(mp_pow(t3, 5, 3, 3), mp_pow(x3, 4, 3, 3), 3), mp_pow(t3, 16, 3, 3), 3), 3),
        3,
    )
    f_lead3_s = mp_shift_var(f_lead3, 2, mp_scale(mp_mul(t3, mp_pow(x3, 2, 3, 3), 3), 2, 3), 3, 3)
    assert sum(lp_duality_mk_scaled(poly_to_terms(f_lead3_s, 3), 3, k, 0, 20, m_sc5) for k in range(3)) > sum(lp_duality_mk_scaled(poly_to_terms(f_lead3, 3), 3, k, 0, 20, m_sc5) for k in range(3))
    assert mp_deg_in(mp_coeff_in(f_lead3_s, 2, 0), 1) == 5
    f_ch3_b = mp_add(
        mp_add(mp_pow(y3, 3, 3, 3), mp_mul(mp_pow(t3, 100, 3, 3), y3, 3), 3),
        mp_add(mp_add(mp_mul(mp_pow(t3, 15, 3, 3), mp_pow(x3, 6, 3, 3), 3), mp_mul(mp_pow(t3, 6, 3, 3), mp_pow(x3, 4, 3, 3), 3), 3), mp_add(mp_mul(mp_pow(t3, 6, 3, 3), mp_pow(x3, 3, 3, 3), 3), mp_pow(t3, 31, 3, 3), 3), 3),
        3,
    )
    assert ceil_div_int(6, 3) == 2 and 5 >= ceil_div_int(11 - 6, 3)
    f_ch3_bs = mp_shift_var(f_ch3_b, 2, mp_scale(mp_mul(mp_pow(t3, 2, 3, 3), x3, 3), 2, 3), 3, 3)
    a0_ch = mp_coeff_in(f_ch3_bs, 2, 0)
    assert mp_min_val_in(mp_coeff_in(a0_ch, 1, 4), 0) == 6 and mp_coeff_in(a0_ch, 1, 3) == {}
    assert mp_min_val_in(mp_coeff_in(a0_ch, 1, 1), 0) >= 7 and mp_min_val_in(mp_coeff_in(a0_ch, 1, 6), 0) + 6 >= 11
    assert sum(lp_duality_mk_scaled(poly_to_terms(f_ch3_bs, 3), 3, k, 0, 25, m_sc5) for k in range(3)) > sum(lp_duality_mk_scaled(poly_to_terms(f_ch3_b, 3), 3, k, 0, 25, m_sc5) for k in range(3))
    ok = ok + 1

    # --- 1F: Thm 1.2(1) Char-3 m=2 Global-Unit Cure + Cardano-Mobius Boxed C4-Gluing ---
    a3_3, a1_3, a0_3, z_3 = [mp_var(i, 4) for i in range(4)]
    y_sub3 = mp_add(z_3, a1_3, 3)
    f_ch3_m2 = mp_add(mp_add(mp_mul(a3_3, mp_pow(y_sub3, 3, 4, 3), 3), mp_pow(y_sub3, 2, 4, 3), 3), mp_add(mp_mul(a1_3, y_sub3, 3), a0_3, 3), 3)
    assert mp_coeff_in(f_ch3_m2, 3, 1) == {}
    assert f_ch3_m2 == mp_add(mp_mul(mp_pow(z_3, 2, 4, 3), mp_add(mp_const(1, 4, 3), mp_mul(a3_3, z_3, 3), 3), 3), mp_add(mp_sub(a0_3, mp_pow(a1_3, 2, 4, 3), 3), mp_mul(a3_3, mp_pow(a1_3, 3, 4, 3), 3), 3), 3)
    t5, a2_5, a1_5, a0_5, y_5 = [rf_from_mp(mp_var(i, 5), 5, 3) for i in range(5)]
    one5 = rf_const(1, 5, 3)
    f_cm3 = rf_add(rf_add(rf_pow(y_5, 3, 5, 3), rf_mul(a2_5, rf_pow(y_5, 2, 5, 3), 3), 3), rf_add(rf_mul(a1_5, y_5, 3), a0_5, 3), 3)
    u_cm = rf_sub(rf_mul(a2_5, y_5, 3), a1_5, 3)
    b0_cm = rf_add(rf_sub(rf_pow(a1_5, 3, 5, 3), rf_mul(rf_pow(a2_5, 2, 5, 3), rf_pow(a1_5, 2, 5, 3), 3), 3), rf_mul(rf_pow(a2_5, 3, 5, 3), a0_5, 3), 3)
    assert rf_eq(rf_sub(rf_mul(rf_pow(a2_5, 3, 5, 3), f_cm3, 3), rf_add(rf_pow(u_cm, 3, 5, 3), rf_mul(rf_pow(a2_5, 2, 5, 3), rf_pow(u_cm, 2, 5, 3), 3), 3), 3), b0_cm, 3)
    z_cm = rf_div(b0_cm, u_cm, 3)
    g_as3 = rf_add(rf_add(rf_pow(z_cm, 3, 5, 3), rf_mul(rf_mul(rf_pow(a2_5, 2, 5, 3), b0_cm, 3), z_cm, 3), 3), rf_pow(b0_cm, 2, 5, 3), 3)
    _, hp1, b1_cm = rf_c4_switch(rf_div(rf_pow(u_cm, 3, 5, 3), b0_cm, 3), t5, 5, 3)
    _, hp2, b2_cm = rf_c4_switch(rf_div(rf_mul(rf_pow(a2_5, 2, 5, 3), rf_pow(u_cm, 2, 5, 3), 3), b0_cm, 3), t5, 5, 3)
    num_cm = rf_add(rf_mul(rf_div(rf_pow(a2_5, 3, 5, 3), b0_cm, 3), rf_mul(hp1, hp2, 3), 3), rf_div(rf_add(rf_mul(rf_mul(b0_cm, rf_pow(a2_5, 3, 5, 3), 3), b1_cm[2], 3), rf_mul(rf_mul(rf_pow(a2_5, 7, 5, 3), u_cm, 3), rf_mul(hp1, b2_cm[1], 3), 3), 3), g_as3, 3), 3)
    den_cm = rf_add(one5, rf_mul(t5, rf_add(rf_mul(b1_cm[1], hp2, 3), rf_mul(hp1, b2_cm[1], 3), 3), 3), 3)
    assert rf_eq(rf_div(one5, f_cm3, 3), rf_div(num_cm, den_cm, 3), 3)
    ok = ok + 1

    # --- 1G: Thm 1.2(2) Char-2 deg_Y <= 2 Non-Integral 3-Leaf rf_eq + Live Root (1, t^{-1}) ---
    t3_2, x3_2, y3_2 = [rf_from_mp(mp_var(i, 3), 3, 2) for i in range(3)]
    one3_2 = rf_const(1, 3, 2)
    f_neg2 = rf_add(
        rf_add(rf_mul(rf_pow(t3_2, 2, 3, 2), rf_pow(y3_2, 2, 3, 2), 2), rf_mul(rf_pow(t3_2, 6, 3, 2), y3_2, 2), 2),
        rf_add(rf_add(rf_pow(x3_2, 2, 3, 2), rf_mul(rf_pow(t3_2, 3, 3, 2), x3_2, 2), 2), rf_add(rf_pow(t3_2, 3, 3, 2), rf_pow(t3_2, 5, 3, 2), 2), 2),
        2,
    )
    hmx2, hpx2, bx2 = rf_c4_switch(x3_2, t3_2, 3, 2)
    z_reg2 = rf_add(rf_mul(hpx2, y3_2, 2), bx2[1], 2)
    hmz2, hpz2, bz2 = rf_c4_switch(z_reg2, t3_2, 3, 2)
    w1_n2 = rf_pow(hmx2, 2, 3, 2)
    w2_n2 = rf_mul(rf_pow(hpx2, 2, 3, 2), rf_pow(hmz2, 2, 3, 2), 2)
    w3_n2 = rf_mul(rf_pow(hpx2, 2, 3, 2), rf_pow(hpz2, 2, 3, 2), 2)
    n1_n2 = rf_mul(rf_pow(t3_2, 3, 3, 2), rf_pow(bx2[1], 2, 3, 2), 2)
    n2_n2 = rf_mul(t3_2, rf_mul(rf_pow(hpx2, 4, 3, 2), rf_pow(bz2[1], 2, 3, 2), 2), 2)
    n3_n2 = w3_n2
    e1_n2 = rf_mul(rf_pow(bx2[1], 2, 3, 2), rf_add(rf_add(rf_mul(rf_pow(t3_2, 2, 3, 2), rf_pow(y3_2, 2, 3, 2), 2), rf_mul(rf_pow(t3_2, 6, 3, 2), y3_2, 2), 2), rf_add(rf_mul(rf_pow(t3_2, 3, 3, 2), x3_2, 2), rf_add(rf_pow(t3_2, 3, 3, 2), rf_pow(t3_2, 5, 3, 2), 2), 2), 2), 2)
    e2_n2 = rf_mul(rf_pow(hpx2, 4, 3, 2), rf_mul(rf_pow(bz2[1], 2, 3, 2), rf_add(rf_mul(rf_pow(t3_2, 4, 3, 2), y3_2, 2), rf_add(rf_mul(t3_2, x3_2, 2), rf_add(t3_2, rf_pow(t3_2, 3, 3, 2), 2), 2), 2), 2), 2)
    e3_n2 = rf_add(rf_mul(t3_2, rf_pow(bz2[1], 2, 3, 2), 2), rf_mul(w3_n2, rf_add(rf_mul(rf_pow(t3_2, 3, 3, 2), y3_2, 2), rf_add(x3_2, rf_pow(t3_2, 2, 3, 2), 2), 2), 2), 2)
    t3_cube = rf_pow(t3_2, 3, 3, 2)
    assert rf_eq(rf_mul(n1_n2, f_neg2, 2), rf_mul(t3_cube, rf_add(w1_n2, e1_n2, 2), 2), 2)
    assert rf_eq(rf_mul(n2_n2, f_neg2, 2), rf_mul(t3_cube, rf_add(w2_n2, e2_n2, 2), 2), 2)
    assert rf_eq(rf_mul(n3_n2, f_neg2, 2), rf_mul(t3_cube, rf_add(w3_n2, e3_n2, 2), 2), 2)
    assert rf_eq(rf_add(w1_n2, rf_add(w2_n2, w3_n2, 2), 2), one3_2, 2)
    assert ls_eval_mp(f_neg2[0], [{1: 1}, {0: 1}, {-1: 1}], 2, 10) == {}
    ok = ok + 1

    # --- 1H: Thm 1.2(3) Char-2 Cubic Factorization, Shift Invariance, Scaling Drop, & Sharp Ceiling ---
    c3, c2, c1, c0, y6, bet6 = [mp_var(i, 6) for i in range(6)]
    f_cub2 = mp_add(mp_add(mp_mul(c3, mp_pow(y6, 3, 6, 2), 2), mp_mul(c2, mp_pow(y6, 2, 6, 2), 2), 2), mp_add(mp_mul(c1, y6, 2), c0, 2), 2)
    r_cub2 = mp_add(mp_mul(c3, c0, 2), mp_mul(c2, c1, 2), 2)
    assert mp_mul(c3, f_cub2, 2) == mp_add(mp_mul(mp_hasse(f_cub2, 4, 1, 2), mp_hasse(f_cub2, 4, 2, 2), 2), r_cub2, 2)
    f_cub2_sh = mp_shift_var(f_cub2, 4, bet6, 6, 2)
    assert mp_add(mp_mul(mp_coeff_in(f_cub2_sh, 4, 3), mp_coeff_in(f_cub2_sh, 4, 0), 2), mp_mul(mp_coeff_in(f_cub2_sh, 4, 2), mp_coeff_in(f_cub2_sh, 4, 1), 2), 2) == r_cub2
    assert mp_add(mp_mul(c3, mp_mul(mp_pow(bet6, 2, 6, 2), c0, 2), 2), mp_mul(c2, mp_mul(bet6, c1, 2), 2), 2) == mp_mul(bet6, mp_add(mp_mul(mp_mul(bet6, c3, 2), c0, 2), mp_mul(c2, c1, 2), 2), 2)
    t2e, y2e = mp_var(0, 2), mp_var(1, 2)
    f_e = mp_add(mp_add(mp_mul(mp_pow(t2e, 2, 2, 2), mp_pow(y2e, 3, 2, 2), 2), mp_pow(y2e, 2, 2, 2), 2), mp_add(mp_pow(t2e, 4, 2, 2), mp_pow(t2e, 11, 2, 2), 2), 2)
    assert ls_val(ls_eval_mp(f_e, [{1: 1}, {2: 1, 4: 1, 5: 1}], 2, 20)) == 12
    assert ls_val(ls_eval_mp(f_e, [{1: 1}, {2: 1, 4: 1, 5: 1, 6: 1}], 2, 20)) == 12
    f_e_rt = mp_add(f_e, mp_pow(t2e, 12, 2, 2), 2)
    df_e_rt = mp_hasse(f_e_rt, 1, 1, 2)
    y_rt = ls_hensel_fn(lambda ys: ls_eval_mp(f_e_rt, [{1: 1}, ys], 2, 40), lambda ys: ls_eval_mp(df_e_rt, [{1: 1}, ys], 2, 40), {2: 1, 4: 1, 5: 1}, 36, 2)
    ev_yrt = ls_val(ls_eval_mp(f_e_rt, [{1: 1}, y_rt], 2, 36))
    assert ev_yrt is None or ev_yrt >= 36
    ok = ok + 1

    # --- 1I: R31-A3-1+1b Regression (1-Step Weierstrass Split, C3 Lift, F_0/F_zR, & 3-Regime m=3) ---
    c3w, c1w, c0w, yw = [rf_from_mp(mp_var(i, 4), 4, 2) for i in range(4)]
    one4w = rf_const(1, 4, 2)
    fw_m2 = rf_add(rf_add(rf_mul(c3w, rf_pow(yw, 3, 4, 2), 2), rf_pow(yw, 2, 4, 2), 2), rf_add(rf_mul(c1w, yw, 2), c0w, 2), 2)
    rw_m2 = rf_add(rf_mul(c3w, c0w, 2), c1w, 2)
    dw_m2 = rf_add(one4w, rf_mul(c3w, c1w, 2), 2)
    ucub_w = rf_add(rf_add(one4w, rf_mul(c3w, yw, 2), 2), rf_div(rf_mul(c3w, rw_m2, 2), dw_m2, 2), 2)
    qeff_w = rf_add(rf_add(rf_mul(rf_pow(dw_m2, 2, 4, 2), rf_pow(yw, 2, 4, 2), 2), rf_mul(rf_mul(dw_m2, rw_m2, 2), yw, 2), 2), rf_add(rf_mul(dw_m2, rf_add(c0w, rf_pow(c1w, 2, 4, 2), 2), 2), rf_pow(rw_m2, 2, 4, 2), 2), 2)
    assert rf_eq(rf_mul(rf_pow(dw_m2, 3, 4, 2), fw_m2, 2), rf_add(rf_mul(rf_mul(ucub_w, dw_m2, 2), qeff_w, 2), rf_mul(c3w, rf_pow(rw_m2, 3, 4, 2), 2), 2), 2)
    ecub_w = rf_div(rf_mul(c3w, rf_pow(rw_m2, 3, 4, 2), 2), rf_mul(rf_mul(dw_m2, ucub_w, 2), qeff_w, 2), 2)
    assert rf_eq(rf_div(rf_mul(rf_pow(dw_m2, 2, 4, 2), fw_m2, 2), rf_mul(ucub_w, qeff_w, 2), 2), rf_add(one4w, ecub_w, 2), 2)
    yt_w = rf_div(rf_mul(dw_m2, yw, 2), rw_m2, 2)
    assert rf_eq(rf_div(qeff_w, rf_pow(rw_m2, 2, 4, 2), 2), rf_add(rf_add(rf_pow(yt_w, 2, 4, 2), yt_w, 2), rf_div(rf_add(rf_mul(dw_m2, rf_add(c0w, rf_pow(c1w, 2, 4, 2), 2), 2), rf_pow(rw_m2, 2, 4, 2), 2), rf_pow(rw_m2, 2, 4, 2), 2), 2), 2)
    c3_f0 = mp_pow(t3, 3, 3, 2)
    r_f0 = mp_mul(c3_f0, mp_add(mp_mul(mp_pow(t3, 2, 3, 2), mp_pow(x3, 4, 3, 2), 2), mp_pow(t3, 101, 3, 2), 2), 2)
    assert ls_val(ls_eval_mp(mp_mul(c3_f0, mp_pow(r_f0, 3, 3, 2), 2), [{1: 1}, {}, {}], 2, 350)) == 315
    c0_zr = mp_add(mp_pow(x3, 2, 3, 2), t3, 2)
    c1_zr = mp_mul(t3, c0_zr, 2)
    d_zr = mp_add(mp_const(1, 3, 2), mp_mul(t3, c1_zr, 2), 2)
    assert mp_add(mp_mul(mp_pow(d_zr, 2, 3, 2), mp_pow(y3, 2, 3, 2), 2), mp_mul(d_zr, mp_add(c0_zr, mp_pow(c1_zr, 2, 3, 2), 2), 2), 2) == mp_mul(mp_pow(d_zr, 2, 3, 2), mp_add(mp_pow(y3, 2, 3, 2), c0_zr, 2), 2)
    # Complete 3-regime depressed char-2 m = 3:
    f_dep_r1 = mp_add(mp_add(mp_pow(y2e, 3, 2, 2), mp_mul(mp_pow(t2e, 3, 2, 2), y2e, 2), 2), mp_pow(t2e, 5, 2, 2), 2)
    u_r1 = ls_hensel_fn(lambda us: ls_eval_mp(f_dep_r1, [{1: 1}, us], 2, 40), lambda us: ls_eval_mp(mp_hasse(f_dep_r1, 1, 1, 2), [{1: 1}, us], 2, 40), {2: 1, 3: 1}, 36, 2)
    ev_r1 = ls_val(ls_eval_mp(f_dep_r1, [{1: 1}, u_r1], 2, 36))
    assert ev_r1 is None or ev_r1 >= 36
    t2f, u2f = rf_from_mp(mp_var(0, 2), 2, 2), rf_from_mp(mp_var(1, 2), 2, 2)
    one2f = rf_const(1, 2, 2)
    f_dep_r2 = rf_add(rf_add(rf_pow(u2f, 3, 2, 2), rf_mul(rf_pow(t2f, 2, 2, 2), u2f, 2), 2), t2f, 2)
    hm2f, hp2f, b2f = rf_c4_switch(u2f, t2f, 2, 2)
    n2f = rf_add(rf_mul(rf_mul(rf_pow(hm2f, 2, 2, 2), b2f[1], 2), hp2f, 2), rf_pow(hp2f, 4, 2, 2), 2)
    e2f = rf_add(rf_add(rf_mul(t2f, rf_mul(rf_pow(hm2f, 3, 2, 2), hp2f, 2), 2), rf_mul(rf_mul(rf_pow(hm2f, 2, 2, 2), b2f[1], 2), hp2f, 2), 2), rf_add(rf_mul(rf_mul(t2f, rf_pow(hp2f, 2, 2, 2), 2), rf_mul(hm2f, b2f[1], 2), 2), rf_mul(rf_pow(t2f, 2, 2, 2), rf_mul(rf_pow(hp2f, 3, 2, 2), b2f[1], 2), 2), 2), 2)
    assert rf_eq(rf_mul(n2f, f_dep_r2, 2), rf_mul(t2f, rf_add(one2f, e2f, 2), 2), 2)
    p3d, q3d, u3d = [rf_from_mp(mp_var(i, 3), 3, 2) for i in range(3)]
    w3d = rf_div(rf_mul(p3d, u3d, 2), q3d, 2)
    r3d = rf_div(rf_pow(p3d, 3, 3, 2), rf_pow(q3d, 2, 3, 2), 2)
    e3d = rf_c2_poly_inv(w3d, [1, 1, 0, 1], 3, 2)
    f3d = rf_add(rf_add(rf_pow(u3d, 3, 3, 2), rf_mul(p3d, u3d, 2), 2), q3d, 2)
    assert rf_eq(rf_mul(rf_mul(rf_div(r3d, q3d, 2), e3d, 2), f3d, 2), rf_add(rf_const(1, 3, 2), rf_mul(rf_add(r3d, rf_const(1, 3, 2), 2), rf_mul(rf_add(w3d, rf_const(1, 3, 2), 2), e3d, 2), 2), 2), 2)
    ok = ok + 1

    # --- 1J: Thm 1.3 Char-2 Quartic Sylvester-Bezout Factorization & 3-Regime Coarsening ---
    a3, a2, a1, a0, y5 = [mp_var(i, 5) for i in range(5)]
    f_q2 = mp_add(mp_add(mp_pow(y5, 4, 5, 2), mp_mul(a3, mp_pow(y5, 3, 5, 2), 2), 2), mp_add(mp_mul(a2, mp_pow(y5, 2, 5, 2), 2), mp_add(mp_mul(a1, y5, 2), a0, 2), 2), 2)
    df_q2 = mp_hasse(f_q2, 4, 1, 2)
    u2_cof = mp_add(mp_add(mp_mul(a3, mp_pow(y5, 2, 5, 2), 2), mp_mul(mp_pow(a3, 2, 5, 2), y5, 2), 2), mp_add(mp_mul(a3, a2, 2), a1, 2), 2)
    r_ch2 = mp_add(mp_add(mp_mul(mp_pow(a3, 2, 5, 2), a0, 2), mp_mul(a3, mp_mul(a2, a1, 2), 2), 2), mp_pow(a1, 2, 5, 2), 2)
    assert mp_mul(mp_pow(a3, 2, 5, 2), f_q2, 2) == mp_add(mp_mul(df_q2, u2_cof, 2), r_ch2, 2)
    assert mp_sylvester_resultant(df_q2, u2_cof, 4, 5, 2) == mp_mul(mp_pow(a3, 4, 5, 2), mp_add(mp_pow(a2, 2, 5, 2), mp_mul(a3, a1, 2), 2), 2)
    one3_p2 = mp_const(1, 3, 2)
    f_r1 = mp_add(mp_mul(mp_add(mp_pow(y3, 2, 3, 2), mp_pow(x3, 2, 3, 2), 2), mp_add(mp_add(mp_pow(y3, 2, 3, 2), y3, 2), mp_add(mp_pow(x3, 2, 3, 2), mp_add(x3, one3_p2, 2), 2), 2), 2), mp_pow(t3, 10, 3, 2), 2)
    f_r1_modt = mp_eval_at_zero(mp_shift_var(f_r1, 2, x3, 3, 2), [0])
    assert mp_coeff_in(f_r1_modt, 2, 0) == {} and mp_coeff_in(f_r1_modt, 2, 1) == {} and mp_coeff_in(f_r1_modt, 2, 2) != {}
    f_r2 = mp_add(mp_add(mp_pow(y3, 4, 3, 2), mp_mul(mp_pow(t3, 8, 3, 2), mp_pow(y3, 3, 3, 2), 2), 2), mp_add(mp_mul(mp_add(one3_p2, mp_mul(t3, x3, 2), 2), y3, 2), one3_p2, 2), 2)
    assert ls_val(ls_eval_mp(mp_hasse(f_r2, 2, 1, 2), [{1: 1}, {0: 1}, {0: 1}], 2, 12)) == 0
    f_r3 = mp_add(mp_add(mp_pow(y3, 4, 3, 2), mp_pow(y3, 2, 3, 2), 2), mp_add(mp_mul(t3, mp_pow(x3, 2, 3, 2), 2), mp_pow(t3, 2, 3, 2), 2), 2)
    assert mp_hasse(f_r3, 2, 2, 2) == {(0, 0, 0): 1}
    ok = ok + 1

    # --- 1K: Thm 1.4 Varying-Core Non-AS Char-2 Quartic Master + Structural Identities ---
    p4_nonas = [1, 0, 0, 1, 1]
    q4_full = [1, 1, 1, 1, 1]
    assert up_ddf_degrees([1, 1, 0, 0, 1], 2) == [4] and up_ddf_degrees(p4_nonas, 2) == [4]
    assert up_ddf_degrees(q4_full, 2) == [4] and up_ddf_degrees([1, 0, 1, 0, 1], 2) == [2, 2]
    diff4 = [mod_p(q4_full[j] + p4_nonas[j], 2) for j in range(5)]
    assert verify_char2_varying_quartic_core_master_frf(p4_nonas, diff4)
    assert verify_char2_varying_quartic_core_master_frf(q4_full, diff4)
    # D_Y^(2) Y^2-killer, Galois conjugate norm, and cubic resolvent zero-delta^3 identity:
    uk = mp_add(mp_mul(a3, y5, 2), a2, 2)
    assert mp_mul(mp_pow(a3, 4, 5, 2), f_q2, 2) == mp_add(mp_add(mp_pow(uk, 4, 5, 2), mp_mul(mp_pow(a3, 2, 5, 2), mp_pow(uk, 3, 5, 2), 2), 2), mp_add(mp_mul(mp_add(mp_mul(mp_pow(a3, 3, 5, 2), a1, 2), mp_mul(mp_pow(a3, 2, 5, 2), mp_pow(a2, 2, 5, 2), 2), 2), uk, 2), mp_add(mp_add(mp_pow(a2, 4, 5, 2), mp_mul(mp_mul(a1, a2, 2), mp_pow(a3, 3, 5, 2), 2), 2), mp_mul(a0, mp_pow(a3, 4, 5, 2), 2), 2), 2), 2)
    sg, e0g, cug, cyg, c0g, yg = [mp_var(i, 6) for i in range(6)]
    ug = mp_add(mp_add(mp_pow(yg, 2, 6, 2), mp_mul(sg, yg, 2), 2), e0g, 2)
    fg = mp_add(mp_add(mp_pow(ug, 2, 6, 2), mp_mul(cug, ug, 2), 2), mp_add(mp_mul(cyg, yg, 2), c0g, 2), 2)
    dcg = mp_add(mp_mul(cyg, mp_add(yg, sg, 2), 2), c0g, 2)
    nfg = mp_add(mp_add(mp_pow(c0g, 2, 6, 2), mp_mul(sg, mp_mul(cyg, c0g, 2), 2), 2), mp_mul(e0g, mp_pow(cyg, 2, 6, 2), 2), 2)
    assert mp_mul(dcg, fg, 2) == mp_add(mp_add(mp_mul(dcg, mp_pow(ug, 2, 6, 2), 2), mp_mul(mp_add(mp_mul(cug, dcg, 2), mp_pow(cyg, 2, 6, 2), 2), ug, 2), 2), nfg, 2)
    s_tr, b_r, s_jr = [mp_var(i, 3) for i in range(3)]
    pres = mp_add(mp_add(mp_pow(s_jr, 3, 3, 2), mp_mul(mp_add(mp_pow(s_tr, 2, 3, 2), b_r, 2), s_jr, 2), 2), mp_mul(b_r, s_tr, 2), 2)
    delr = mp_add(s_jr, s_tr, 2)
    assert pres == mp_add(mp_mul(s_jr, mp_pow(delr, 2, 3, 2), 2), mp_mul(b_r, delr, 2), 2)
    ok = ok + 1

    # --- 1L: R31-A3-3 Regression (Witt Doubling, Catalan Square, & Surviving Degree-4 m_+=2 Witnesses) ---
    aw, bw, y1w = [mp_var(i, 3) for i in range(3)]
    w1_w = mp_add(mp_add(mp_pow(y1w, 2, 3, 2), y1w, 2), bw, 2)
    assert mp_add(mp_add(mp_pow(y1w, 4, 3, 2), mp_mul(mp_add(one3_p2, aw, 2), mp_pow(y1w, 2, 3, 2), 2), 2), mp_add(mp_mul(aw, y1w, 2), mp_add(mp_add(mp_pow(bw, 2, 3, 2), mp_mul(aw, bw, 2), 2), mp_pow(aw, 3, 3, 2), 2), 2), 2) == mp_add(mp_add(mp_pow(w1_w, 2, 3, 2), mp_mul(aw, w1_w, 2), 2), mp_pow(aw, 3, 3, 2), 2)
    t4q, c4q, x4q, w4q = [rf_from_mp(mp_var(i, 4), 4, 2) for i in range(4)]
    q4q = rf_add(rf_add(rf_mul(t4q, rf_pow(w4q, 2, 4, 2), 2), w4q, 2), rf_mul(t4q, x4q, 2), 2)
    f4q = rf_add(rf_pow(q4q, 2, 4, 2), rf_mul(t4q, rf_pow(c4q, 2, 4, 2), 2), 2)
    _, hp4q, b4q = rf_c4_switch(rf_div(q4q, c4q, 2), t4q, 4, 2)
    assert rf_eq(rf_mul(rf_add(rf_mul(t4q, rf_pow(b4q[1], 2, 4, 2), 2), rf_pow(hp4q, 2, 4, 2), 2), f4q, 2), rf_mul(t4q, rf_pow(c4q, 2, 4, 2), 2), 2)
    # Surviving Regime-I degree-4 m_+=2 witnesses F_lin4 & F_insep (R31-A3-3):
    f_lin4 = mp_add(mp_add(mp_pow(y3, 4, 3, 2), mp_pow(y3, 3, 3, 2), 2), mp_add(mp_pow(y3, 2, 3, 2), mp_add(mp_mul(mp_pow(t3, 4, 3, 2), mp_pow(x3, 4, 3, 2), 2), mp_pow(t3, 101, 3, 2), 2), 2), 2)
    f_lin4_s = mp_shift_var(f_lin4, 2, mp_mul(mp_pow(t3, 2, 3, 2), mp_pow(x3, 2, 3, 2), 2), 3, 2)
    assert mp_coeff_in(mp_coeff_in(f_lin4_s, 2, 0), 1, 6) == {(6, 0, 0): 1}
    f_insep = mp_add(mp_mul(mp_add(mp_pow(y3, 2, 3, 2), x3, 2), mp_add(mp_add(mp_pow(y3, 2, 3, 2), y3, 2), mp_add(x3, one3_p2, 2), 2), 2), mp_pow(t3, 10, 3, 2), 2)
    fi_m = mp_eval_at_zero(f_insep, [0])
    a3i, a2i, a1i, a0i = mp_coeff_in(fi_m, 2, 3), mp_coeff_in(fi_m, 2, 2), mp_coeff_in(fi_m, 2, 1), mp_coeff_in(fi_m, 2, 0)
    assert mp_add(mp_add(mp_mul(mp_pow(a3i, 2, 3, 2), a0i, 2), mp_mul(a3i, mp_mul(a2i, a1i, 2), 2), 2), mp_pow(a1i, 2, 3, 2), 2) == {}
    assert mp_add(mp_pow(a2i, 2, 3, 2), mp_mul(a3i, a1i, 2), 2) == mp_add(one3_p2, x3, 2)
    ok = ok + 1

    return ok


# ============================================================================
# Section 2: Suite 2 — All-Tame 1 <= m < p Toric Catalan-Tower & Colliding
#            Tubes (Lemma 2.1, Thms 2.2 & 2.4, Prop. 2.3 + ALL 4 R30-A1 Catches)
# ============================================================================


def run_suite2_allp_tame_catalan():
    ok = 0

    # --- 2A: Thm 2.2 Depressed Ceiling <= m - 2, Case A -> B Transition, & Open-Annulus Non-Tie ---
    for p, m in [(5, 4), (7, 4), (7, 5)]:
        tot = pow_int(p, m - 1)
        idx = 1
        while idx < tot:
            tmp = idx
            coeffs = []
            j = 0
            while j < m - 1:
                tmp, cj = divmod_nonneg(tmp, p)
                coeffs.append(cj)
                j = j + 1
            coeffs.append(0)
            coeffs.append(1)
            has_s = False
            max_m = 0
            for r in range(p):
                if up_eval(coeffs, r, p) == 0:
                    mult = 1
                    while mult <= m and up_eval(up_hasse(coeffs, mult, p), r, p) == 0:
                        mult = mult + 1
                    if mult == 1:
                        has_s = True
                        break
                    if mult > max_m:
                        max_m = mult
            assert has_s or max_m <= m - 2
            idx = idx + 1
    p = 7
    t5, pi5, c5, u5, v5 = [mp_var(i, 5) for i in range(5)]
    inner4 = mp_add(mp_add(mp_pow(v5, 2, 5, p), mp_scale(mp_mul(mp_pow(pi5, 2, 5, p), mp_pow(u5, 2, 5, p), p), 3, p), p), mp_scale(mp_mul(t5, mp_pow(u5, 4, 5, p), p), 3, p), p)
    g_asym4 = mp_add(mp_add(mp_pow(inner4, 2, 5, p), mp_mul(t5, mp_pow(u5, 10, 5, p), p), p), mp_mul(t5, mp_pow(c5, 4, 5, p), p), p)
    g_bin = mp_subst_dict(g_asym4, {3: mp_mul(pi5, u5, p), 4: mp_mul(mp_pow(pi5, 2, 5, p), v5, p)}, 5, p)
    assert mp_coeff_in(g_bin, 1, 8) == mp_pow(mp_add(mp_add(mp_pow(v5, 2, 5, p), mp_scale(mp_pow(u5, 2, 5, p), 3, p), p), mp_scale(mp_mul(t5, mp_pow(u5, 4, 5, p), p), 3, p), p), 2, 5, p)
    for vx in range(13):
        for vw in range(13):
            assert 6 * vw != 1 + 3 * vx + 3 * vw and 6 * vw != 2 + 6 * vx and 1 + 3 * vx + 3 * vw != 2 + 6 * vx
    ok = ok + 1

    # --- 2B: R30-A1-1 & R30-A1-3(2) Total Tower Derivative vs Partial (val 2 vs 10), Iterated chi_0, Case (a) q_0 & H-J ---
    c4, x4, w4, w1_4 = [mp_var(i, 4) for i in range(4)]
    one4 = mp_const(1, 4, p)
    u_fac = mp_scale(mp_add(one4, c4, p), 4, p)
    g_poly = mp_add(mp_add(mp_mul(u_fac, mp_add(mp_pow(w1_4, 2, 4, p), mp_mul(w4, w1_4, p), p), p), mp_pow(x4, 2, 4, p), p), mp_mul(u_fac, mp_pow(c4, 10, 4, p), p), p)
    h1_rel = mp_sub(mp_add(w4, x4, p), mp_mul(c4, w1_4, p), p)
    dg_dw1 = mp_hasse(g_poly, 3, 1, p)
    g_tot_d1 = mp_add(dg_dw1, mp_mul(c4, mp_hasse(g_poly, 2, 1, p), p), p)
    prec = 20
    c_ls = {1: 1}
    one_ls = {0: 1}
    u_ls = ls_mul({0: 4}, ls_add(one_ls, c_ls, p, prec), p, prec)
    w1_part = ls_inv(ls_add({0: 2}, c_ls, p, prec), p, prec)
    w_part = ls_sub(ls_mul(c_ls, w1_part, p, prec), one_ls, p, prec)
    g_part_v = ls_div(ls_eval_mp(g_poly, [c_ls, one_ls, w_part, w1_part], p, prec), u_ls, p, prec)
    assert ls_val(g_part_v) == 2 and [g_part_v.get(2 + j, 0) for j in range(4)] == [4, 6, 4, 1]
    w1_tot = ls_inv(ls_mul({0: 2}, ls_add(one_ls, c_ls, p, prec), p, prec), p, prec)
    w_tot = ls_sub(ls_mul(c_ls, w1_tot, p, prec), one_ls, p, prec)
    g_tot_v = ls_div(ls_eval_mp(g_poly, [c_ls, one_ls, w_tot, w1_tot], p, prec), u_ls, p, prec)
    assert ls_val(g_tot_v) == 10 and g_tot_v.get(10, 0) == 1
    z_5 = mp_var(4, 5)
    lift5 = lambda poly: {ex + (0,): cv for ex, cv in poly.items()}
    g_no_w = mp_sylvester_resultant(lift5(h1_rel), lift5(g_poly), 2, 5, p)
    gt_no_w = mp_sylvester_resultant(lift5(h1_rel), lift5(g_tot_d1), 2, 5, p)
    chi0 = mp_sylvester_resultant(gt_no_w, mp_sub(mp_mul(z_5, lift5(u_fac), p), g_no_w, p), 3, 5, p)
    assert mp_deg_in(chi0, 4) == 1
    z0_ls = ls_eval_mp(mp_coeff_in(chi0, 4, 0), [c_ls, one_ls, {}, {}, {}], p, prec)
    z1_ls = ls_eval_mp(mp_coeff_in(chi0, 4, 1), [c_ls, one_ls, {}, {}, {}], p, prec)
    z_root = ls_div(ls_scale(z0_ls, p - 1, p), z1_ls, p, prec)
    assert ls_val(z_root) == 10 and z_root.get(10, 0) == 1
    # Case (a) q_0 = 1 zero-gap switch vs naive q_0 = 0 + 3-line H-J unimodular drop:
    for vx in range(16):
        for vw in range(16):
            assert 6 * vw != 3 + 2 * vx and (3 * vw <= 1 + vx) == (6 * vw < 3 + 2 * vx)
    assert not (3 <= 2) and (6 < 7)
    for b1, a1, b2, a2 in [(2, 1, 1, 1), (3, 2, 1, 1), (3, 1, 2, 1), (2, 3, 1, 2)]:
        assert b1 * a2 - a1 * b2 == 1
        et_min = b1 * 2 + a1 * 4
        ez_min = b2 * 2 + a2 * 4
        q_bd, _ = divmod_nonneg(4, b1)
        for j in range(7):
            al_j = ceil_div_int(et_min - a1 * j, b1)
            ez_j = b2 * al_j + a2 * j
            if j > 4:
                assert ez_j > ez_min
            elif j < 4:
                assert ez_min - ez_j <= q_bd
    ok = ok + 1

    # --- 2C: R30-A1-2 Regression (Lemma 2.1 CATALAN-CLEARING & Formal-Rank-2 Catalan Newton) ---
    t3, x3, w3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    h_hat = mp_add(mp_add(mp_mul(mp_mul(t3, x3, p), mp_pow(w3, 2, 3, p), p), w3, p), one3, p)
    assert mp_add(w3, one3, p) == mp_sub(h_hat, mp_mul(mp_mul(t3, x3, p), mp_pow(w3, 2, 3, p), p), p)
    tx3 = mp_mul(t3, x3, p)
    assert mp_add(mp_mul(mp_sub(one3, tx3, p), w3, p), one3, p) == mp_add(mp_mul(mp_sub(one3, mp_mul(tx3, w3, p), p), h_hat, p), mp_mul(mp_pow(tx3, 2, 3, p), mp_pow(w3, 3, 3, p), p), p)
    h0 = mp_add(mp_add(mp_mul(t3, mp_pow(w3, 2, 3, p), p), w3, p), x3, p)
    q0 = mp_add(mp_mul(mp_pow(t3, 3, 3, p), mp_pow(w3, 3, 3, p), p), mp_const(2, 3, p), p)
    assert mp_min_val_in(mp_sylvester_resultant(q0, h0, 2, 3, p), 0) == 3
    q_bad = mp_add(mp_add(one3, mp_mul(t3, w3, p), p), mp_mul(mp_mul(t3, x3, p), mp_pow(w3, 2, 3, p), p), p)
    res_bad = mp_sylvester_resultant(q_bad, h0, 2, 3, p)
    assert len(res_bad) > 0 and mp_eval_at_zero(res_bad, [1]) == {}
    t4c, pi4c, x4c, w4c = [mp_var(i, 4) for i in range(4)]
    q0_4 = mp_add(mp_mul(mp_pow(t4c, 3, 4, p), mp_pow(w4c, 3, 4, p), p), mp_const(2, 4, p), p)
    h0_4 = mp_add(mp_add(mp_mul(t4c, mp_pow(w4c, 2, 4, p), p), w4c, p), x4c, p)
    h1_4 = mp_add(h0_4, mp_mul(pi4c, mp_pow(x4c, 2, 4, p), p), p)
    g_pert = mp_add(mp_mul(q0_4, mp_pow(h1_4, 2, 4, p), p), mp_mul(mp_pow(pi4c, 4, 4, p), t4c, p), p)
    assert mp_min_val_in(mp_sub(g_pert, mp_mul(q0_4, mp_pow(h0_4, 2, 4, p), p), p), 1) == 1
    assert mp_min_val_in(mp_sub(g_pert, mp_mul(q0_4, mp_pow(h1_4, 2, 4, p), p), p), 1) == 4
    ok = ok + 1

    # --- 2D: Prop. 2.3 & R30-A1-3(3) (All-p >= 5 delta_AB+1 Separation & Sharp SL2Z m_+(W_1) <= e) ---
    u3 = mp_add(mp_pow(w3, 3, 3, p), mp_scale(mp_pow(t3, 3, 3, p), 2, p), p)
    q2 = mp_add(mp_sub(mp_pow(w3, 2, 3, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 2, 3, p), p), p), mp_pow(t3, 3, 3, p), p)
    assert mp_min_val_in(mp_eval_at_zero(mp_sylvester_resultant(u3, q2, 2, 3, p), [1]), 0) == 6
    f_core = mp_mul(u3, mp_pow(q2, 2, 3, p), p)
    f_zx1 = mp_subst_dict(f_core, {1: one3, 2: mp_mul(t3, mp_add(one3, w3, p), p)}, 3, p)
    mt1 = mp_min_val_in(f_zx1, 0)
    assert min(ex[2] for ex in f_zx1 if ex[0] == mt1) == 2
    g_pr, sig_pr, m0 = 2, 1, 1
    gv, q0_sl, neg_p0 = egcd_int(g_pr, sig_pr)
    p0_sl = -neg_p0
    while q0_sl <= 0 or p0_sl <= 0:
        q0_sl = q0_sl + sig_pr
        p0_sl = p0_sl + g_pr
    assert gv == 1 and g_pr * q0_sl - sig_pr * p0_sl == 1
    x_sl = mp_mul(mp_mul(mp_pow(t3, p0_sl * m0, 3, p), mp_pow(x3, g_pr, 3, p), p), mp_pow(w3, p0_sl, 3, p), p)
    y_sl = mp_mul(mp_mul(mp_pow(t3, q0_sl * m0, 3, p), mp_pow(x3, sig_pr, 3, p), p), mp_pow(w3, q0_sl, 3, p), p)
    assert mp_pow(y_sl, g_pr, 3, p) == mp_mul(mp_mul(w3, mp_pow(t3, m0, 3, p), p), mp_pow(x_sl, sig_pr, 3, p), p)
    assert mp_pow(x_sl, q0_sl, 3, p) == mp_mul(x3, mp_pow(y_sl, p0_sl, 3, p), p)
    f_ann = mp_mul(mp_pow(w3, 3, 3, p), mp_pow(mp_sub(mp_pow(w3, 2, 3, p), mp_mul(t3, x3, p), p), 2, 3, p), p)
    z_1w = mp_add(one3, w3, p)
    f_slw = mp_subst_dict(f_ann, {1: mp_mul(mp_mul(mp_pow(t3, p0_sl, 3, p), mp_pow(x3, g_pr, 3, p), p), mp_pow(z_1w, p0_sl, 3, p), p), 2: mp_mul(mp_mul(mp_pow(t3, q0_sl, 3, p), mp_pow(x3, sig_pr, 3, p), p), mp_pow(z_1w, q0_sl, 3, p), p)}, 3, p)
    assert mp_min_val_in(f_slw, 2) == 2
    # R30-A1-3(3) sharpness: perturbed drops strictly below e = 2 to m_+(W_1) = 0!
    f_ann2 = mp_add(f_ann, mp_mul(mp_mul(mp_pow(t3, 4, 3, p), mp_pow(x3, 3, 3, p), p), w3, p), p)
    z_1tw = mp_add(one3, mp_mul(t3, w3, p), p)
    f_sltw = mp_subst_dict(f_ann2, {1: mp_mul(mp_mul(mp_pow(t3, p0_sl, 3, p), mp_pow(x3, g_pr, 3, p), p), mp_pow(z_1tw, p0_sl, 3, p), p), 2: mp_mul(mp_mul(mp_pow(t3, q0_sl, 3, p), mp_pow(x3, sig_pr, 3, p), p), mp_pow(z_1tw, q0_sl, 3, p), p)}, 3, p)
    mt_s2 = mp_min_val_in(f_sltw, 0)
    assert mp_deg_in({(0, ex[1], ex[2]): cv for ex, cv in f_sltw.items() if ex[0] == mt_s2}, 2) == 0
    ok = ok + 1

    # --- 2E: Tame Depressed Quartic Double-Root 4 -> 2 Zero-Basepoint rf_eq (p = 7) ---
    # F = (Y^2 + 3 t^2 X^2)^2 + t^3 X^4 + t c^4 over F_7[t, c, X, Y]: closes cleanly via C4(Q/c^2)!
    t4, c4_r, x4_r, y4_r = [mp_var(i, 4) for i in range(4)]
    q_d4 = mp_add(mp_pow(y4_r, 2, 4, p), mp_scale(mp_mul(mp_pow(t4, 2, 4, p), mp_pow(x4_r, 2, 4, p), p), 3, p), p)
    f_d4 = mp_add(mp_pow(q_d4, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4_r, 4, 4, p), p), 3, p), p)
    reg_d4 = {}
    sw_d4 = frf_make_c4("Dd4", q_d4, mp_pow(c4_r, 2, 4, p), t4, reg_d4, 4, p)
    assert mp_eval_at_zero(reg_d4["Dd4"], [2, 3]) != {}
    hm_d4, hp_d4 = sw_d4["Hm"], sw_d4["Hp"]
    bm2_d4, bp2_d4 = sw_d4["Bm"][2], sw_d4["Bp"][2]
    one4_f = frf_from_mp(mp_const(1, 4, p))
    w1_d4 = frf_pow(hm_d4, 7, 4, p)
    w2_d4 = frf_pow(hp_d4, 7, 4, p)
    assert frf_eq(frf_add(w1_d4, w2_d4, reg_d4, p), one4_f, reg_d4, p)
    # N1 = 3 t Hm^6 Bm[2], N2 = Hp^7 -> (N1 + N2)*F / (3 t c^4) == 1 + e!
    n1_d4 = frf_scale(frf_mul(frf_from_mp(t4), frf_mul(frf_pow(hm_d4, 6, 4, p), bm2_d4, p), p), 3, p)
    e2_d4 = frf_scale(frf_mul(frf_from_mp(t4), frf_mul(frf_pow(hp_d4, 5, 4, p), frf_pow(sw_d4["Bp"][1], 2, 4, p), p), p), inv_p(3, p), p)
    assert frf_eq(frf_mul(frf_add(n1_d4, w2_d4, reg_d4, p), frf_from_mp(f_d4), p), frf_mul(frf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4_r, 4, 4, p), p), 3, p)), frf_add(one4_f, frf_add(n1_d4, e2_d4, reg_d4, p), reg_d4, p), p), reg_d4, p)
    assert mp_deg_in(bp2_d4[0], 3) == 4
    ok = ok + 1

    return ok


# ============================================================================
# Section 3: Suite 3 — Smashing Wall W2, WEIER-STRIP, & Unconditional <= 2p-1
#            + d in {2p, 2p+1} Mod W1 (Lemma 3.1, Thms 3.2-3.4 + ALL 7 R31-A1)
# ============================================================================


def run_suite3_w2_below_2p():
    ok = 0
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p)
    t4, c4, x4, y4 = [mp_var(i, 4) for i in range(4)]
    one4_f = frf_from_mp(mp_const(1, 4, p))

    # --- 3A: Thm 3.2 Case 1 (Separable Q, Asymmetric Grid (3, 2) vs (2, 2), & 4-var rf_eq) ---
    q5 = mp_add(mp_pow(y3, 5, 3, p), mp_add(mp_mul(t3, mp_mul(x3, mp_pow(y3, 4, 3, p), p), p), mp_add(mp_mul(mp_pow(x3, 3, 3, p), mp_pow(y3, 2, 3, p), p), mp_add(mp_scale(mp_mul(mp_pow(x3, 4, 3, p), y3, p), 2, p), mp_add(mp_pow(x3, 5, 3, p), mp_mul(t3, mp_pow(x3, 4, 3, p), p), p), p), p), p), p)
    r_y = mp_sylvester_resultant(q5, mp_hasse(q5, 2, 1, p), 2, 3, p)
    assert mp_min_val_in(mp_subst_dict(r_y, {1: one3}, 3, p), 0) <= 4 and up_ddf_degrees([1, 2, 1, 0, 0, 1], p) == [1, 4]
    q_asym = mp_sub(mp_add(mp_pow(y3, 5, 3, p), mp_mul(t3, y3, p), p), x3, p)
    assert mp_min_val_in(mp_hasse(q_asym, 2, 1, p), 0) == 1
    q_sym = mp_subst_dict(q_asym, {1: mp_mul(mp_pow(t3, 2, 3, p), x3, p), 2: mp_mul(mp_pow(t3, 2, 3, p), y3, p)}, 3, p)
    assert mp_deg_in(mp_eval_at_zero(mp_div_var_pow(q_sym, 0, mp_min_val_in(q_sym, 0)), [0]), 2) == 0
    q_box = mp_subst_dict(q_asym, {1: mp_mul(mp_pow(t3, 3, 3, p), x3, p), 2: mp_mul(mp_pow(t3, 2, 3, p), y3, p)}, 3, p)
    q_box_mod = mp_eval_at_zero(mp_div_var_pow(q_box, 0, mp_min_val_in(q_box, 0)), [0])
    assert mp_min_val_in(q_box, 0) == 3 and mp_deg_in(q_box_mod, 2) == 1 and mp_deg_in(mp_pow(q_box_mod, 2, 3, p), 2) == 2
    q5_4 = mp_add(mp_pow(y4, 5, 4, p), mp_add(mp_mul(t4, mp_pow(y4, 4, 4, p), p), mp_add(mp_pow(y4, 2, 4, p), mp_add(mp_scale(y4, 2, p), mp_add(mp_const(1, 4, p), mp_mul(t4, x4, p), p), p), p), p), p)
    f_1a = mp_add(mp_pow(q5_4, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p), p)
    reg1a = {}
    sw1a = frf_make_c4("D1a", q5_4, c4, t4, reg1a, 4, p)
    assert mp_eval_at_zero(sw1a["D"], [2, 3]) != {}
    g1m_1a = frf_add(one4_f, frf_scale(sw1a["Hp"], 2, p), reg1a, p)
    g1p_1a = frf_sub(frf_from_mp(mp_const(3, 4, p)), frf_scale(sw1a["Hp"], 2, p), reg1a, p)
    w2_1a = frf_mul(frf_pow(sw1a["Hp"], 2, 4, p), g1p_1a, p)
    n_1a = frf_add(frf_mul(frf_from_mp(mp_scale(t4, 2, p)), frf_mul(g1m_1a, frf_pow(sw1a["Bm"][1], 2, 4, p), p), p), w2_1a, reg1a, p)
    e_1a = frf_add(frf_scale(frf_mul(g1m_1a, frf_pow(sw1a["Bm"][1], 2, 4, p), p), 2, p), frf_scale(frf_mul(g1p_1a, frf_pow(sw1a["Bp"][1], 2, 4, p), p), 3, p), reg1a, p)
    assert frf_eq(frf_mul(n_1a, frf_from_mp(f_1a), p), frf_mul(frf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p)), frf_add(one4_f, frf_mul(frf_from_mp(t4), e_1a, p), reg1a, p), p), reg1a, p)
    ok = ok + 1

    # --- 3B: Thm 3.2 Case 2 (d_Y Q == 0, d_X Q != 0 Swap Dropping m_Y=10 -> m_X=2 at D_X=14) ---
    q2_c2 = mp_sub(mp_pow(y3, 5, 3, p), mp_add(x3, mp_add(mp_pow(x3, 2, 3, p), mp_mul(t3, mp_pow(x3, 7, 3, p), p), p), p), p)
    assert mp_hasse(q2_c2, 2, 1, p) == {} and mp_min_val_in(mp_eval_at_zero(mp_hasse(q2_c2, 1, 1, p), [1, 2]), 0) == 0
    q2_sub = mp_subst_dict(q2_c2, {1: mp_mul(t3, x3, p), 2: mp_mul(t3, y3, p)}, 3, p)
    f_sub = mp_pow(mp_div_var_pow(q2_sub, 0, mp_min_val_in(q2_sub, 0)), 2, 3, p)
    f_sub_m = mp_eval_at_zero(f_sub, [0])
    assert mp_deg_in(f_sub, 1) == 14 and mp_deg_in(f_sub_m, 1) == 2 and mp_deg_in(f_sub_m, 2) == 0
    q2_4 = mp_sub(mp_pow(y4, 5, 4, p), mp_add(x4, mp_pow(x4, 2, 4, p), p), p)
    f_1b = mp_add(mp_pow(q2_4, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p), p)
    reg1b = {}
    sw1b = frf_make_c4("D1b", q2_4, c4, t4, reg1b, 4, p)
    g1m_b = frf_add(one4_f, frf_scale(sw1b["Hp"], 2, p), reg1b, p)
    g1p_b = frf_sub(frf_from_mp(mp_const(3, 4, p)), frf_scale(sw1b["Hp"], 2, p), reg1b, p)
    n_1b = frf_add(frf_mul(frf_from_mp(mp_scale(t4, 2, p)), frf_mul(g1m_b, frf_pow(sw1b["Bm"][1], 2, 4, p), p), p), frf_mul(frf_pow(sw1b["Hp"], 2, 4, p), g1p_b, p), reg1b, p)
    e_1b = frf_add(frf_scale(frf_mul(g1m_b, frf_pow(sw1b["Bm"][1], 2, 4, p), p), 2, p), frf_scale(frf_mul(g1p_b, frf_pow(sw1b["Bp"][1], 2, 4, p), p), 3, p), reg1b, p)
    assert frf_eq(frf_mul(n_1b, frf_from_mp(f_1b), p), frf_mul(frf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p)), frf_add(one4_f, frf_mul(frf_from_mp(t4), e_1b, p), reg1b, p), p), reg1b, p)
    ok = ok + 1

    # --- 3C: Thm 3.2 Case 3 + R31-A1-1(1b) G_ce2 + R31-A1-3, 3b (r != 0 B_1 Tschirnhaus L-Squeeze & W1 Exit) ---
    a0_x = mp_add(mp_mul(t3, mp_pow(x3, 10, 3, p), p), mp_add(mp_mul(mp_pow(t3, 10, 3, p), mp_pow(x3, 5, 3, p), p), mp_mul(mp_pow(t3, 21, 3, p), mp_pow(x3, 5, 3, p), p), p), p)
    f_c3 = mp_pow(mp_add(mp_pow(y3, 5, 3, p), a0_x, p), 2, 3, p)
    assert mp_hasse(f_c3, 1, 1, p) == {} and mp_hasse(f_c3, 2, 1, p) == {}
    a5_rec = mp_scale(mp_coeff_in(mp_hasse(f_c3, 2, 5, p), 2, 0), inv_p(2, p), p)
    assert a5_rec == a0_x
    peel_c3 = {(div_exact(ex[0], p), div_exact(ex[1], p), 0): cv for ex, cv in a5_rec.items() if mod_p(ex[0], p) == 0 and mod_p(ex[1], p) == 0 and ex[1] >= p}
    assert peel_c3 == {(2, 1, 0): 1}
    f_c3_p = mp_shift_var(f_c3, 2, mp_scale(peel_c3, p - 1, p), 3, p)
    f_c3_j = mp_subst_dict(f_c3_p, {1: mp_mul(mp_pow(t3, 4, 3, p), x3, p), 2: mp_mul(mp_pow(t3, 8, 3, p), y3, p)}, 3, p)
    assert mp_min_val_in(f_c3_j, 0) == 80
    a5_j = mp_scale(mp_coeff_in(mp_hasse(mp_div_var_pow(f_c3_j, 0, 80), 2, 5, p), 2, 0), inv_p(2, p), p)
    assert mp_min_val_in(mp_coeff_in(a5_j, 1, 5), 0) == 1
    # Delta_Z peel-invariance + r_1 = 2 (d = 20):
    z3 = mp_pow(y3, 5, 3, p)
    g1_f = mp_add(mp_pow(z3, 2, 3, p), mp_add(mp_mul(mp_scale(mp_mul(t3, mp_pow(x3, 5, 3, p), p), 2, p), z3, p), mp_add(mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 10, 3, p), p), mp_mul(mp_pow(t3, 3, 3, p), mp_pow(x3, 5, 3, p), p), p), p), p)
    g1_sh = mp_shift_var(g1_f, 2, mp_scale(mp_add(mp_mul(t3, x3, p), mp_scale(mp_pow(x3, 2, 3, p), 3, p), p), p - 1, p), 3, p)
    assert mp_sub(mp_pow(mp_coeff_in(g1_f, 2, 5), 2, 3, p), mp_scale(mp_coeff_in(g1_f, 2, 0), 4, p), p) == mp_sub(mp_pow(mp_coeff_in(g1_sh, 2, 5), 2, 3, p), mp_scale(mp_coeff_in(g1_sh, 2, 0), 4, p), p)
    # R31-A1-1(1b) G_ce2 witness:
    g_ce2 = mp_add(mp_pow(mp_sub(mp_pow(y3, 5, 3, p), mp_pow(x3, 2, 3, p), p), 2, 3, p), mp_add(mp_scale(mp_mul(t3, mp_pow(mp_sub(x3, mp_pow(t3, 5, 3, p), p), 4, 3, p), p), 2, p), mp_scale(mp_pow(t3, 25, 3, p), 2, p), p), p)
    assert mp_hasse(g_ce2, 2, 1, p) == {} and mp_hasse(g_ce2, 1, 1, p) != {}
    g_ce2_l = mp_add(mp_pow(mp_sub(mp_pow(y3, 5, 3, p), mp_pow(x3, 2, 3, p), p), 2, 3, p), mp_scale(mp_mul(t3, mp_pow(x3, 4, 3, p), p), 2, p), p)
    sl_ce2 = mp_subst_dict(g_ce2_l, {1: mp_mul(mp_pow(x3, 5, 3, p), mp_pow(y3, 2, 3, p), p), 2: mp_mul(mp_pow(x3, 2, 3, p), y3, p)}, 3, p)
    assert mp_coeff_in(sl_ce2, 1, 20) == mp_mul(mp_pow(y3, 8, 3, p), mp_add(mp_pow(mp_sub(y3, one3, p), 2, 3, p), mp_scale(t3, 2, p), p), p)
    q_ce2_sh = mp_subst_dict(mp_sub(mp_pow(y3, 5, 3, p), mp_pow(x3, 2, 3, p), p), {1: mp_add(one3, x3, p), 2: mp_add(one3, y3, p)}, 3, p)
    assert mp_min_val_in(mp_coeff_in(q_ce2_sh, 2, 0), 1) == 1 and mp_coeff_in(q_ce2_sh, 2, 0).get((0, 1, 0), 0) == 3
    # R31-A1-3 & 3b: r != 0 B_1 = -2 t U^5 Tschirnhaus L-squeeze + b=1 factorization + W1 exit!
    u5_c = mp_pow(x3, 5, 3, p)
    l_r1 = mp_sub(y3, mp_mul(t3, u5_c, p), p)
    h1_rn0 = mp_add(mp_pow(l_r1, 2, 3, p), mp_scale(mp_mul(mp_pow(t3, 3, 3, p), mp_pow(u5_c, 2, 3, p), p), 2, p), p)
    b1_rn0 = mp_coeff_in(h1_rn0, 2, 1)
    assert b1_rn0 == mp_scale(mp_mul(t3, u5_c, p), 3, p) and mp_add(y3, mp_scale(b1_rn0, inv_p(2, p), p), p) == l_r1
    u_m1_5 = mp_pow(mp_sub(x3, one3, p), 5, 3, p)
    l_fac = mp_sub(y3, mp_mul(t3, mp_sub(u5_c, one3, p), p), p)
    assert mp_sub(mp_pow(l_fac, 2, 3, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(u_m1_5, 2, 3, p), p), p) == mp_mul(mp_sub(l_fac, mp_mul(t3, u_m1_5, p), p), mp_add(l_fac, mp_mul(t3, u_m1_5, p), p), p)
    assert mp_sub(mp_pow(mp_sub(mp_pow(y3, 5, 3, p), one3, p), 2, 3, p), u_m1_5, p) == mp_pow(mp_sub(mp_pow(mp_sub(y3, one3, p), 2, 3, p), mp_sub(x3, one3, p), p), 5, 3, p)
    ok = ok + 1

    # --- 3D: Lemma 3.1 (WEIER-P) & R31-A1-1(1a) Gold-Framed Disc Sum + Generalized Thm 1(1) ---
    for d_tot in range(2, 25):
        for m1 in range(2, d_tot + 1):
            assert (2 * d_tot - 2) - 2 * m1 - 2 * (d_tot - m1 - 1) == 0
    res_bv = mp_sylvester_resultant(mp_sub(mp_pow(y3, 5, 3, p), mp_mul(t3, mp_pow(x3, 5, 3, p), p), p), mp_pow(mp_sub(mp_mul(t3, y3, p), one3, p), 2, 3, p), 2, 3, p)
    assert mp_eval_at_zero(res_bv, [0]) == one3
    t2, y2 = mp_var(0, 2), mp_var(1, 2)
    f_r7 = mp_add(mp_mul(mp_sub(mp_pow(y2, 5, 2, p), t2, p), mp_add(mp_pow(y2, 2, 2, p), mp_const(2, 2, p), p), p), mp_add(mp_mul(mp_pow(t2, 2, 2, p), mp_pow(y2, 6, 2, p), p), mp_pow(t2, 27, 2, p), p), p)
    assert mp_min_val_in(mp_sylvester_resultant(f_r7, mp_hasse(f_r7, 1, 1, p), 1, 2, p), 0) == 15
    p5_sep = mp_sub(mp_sub(mp_pow(y2, 5, 2, p), mp_mul(mp_pow(t2, 2, 2, p), y2, p), p), t2, p)
    assert mp_min_val_in(mp_sylvester_resultant(p5_sep, mp_hasse(p5_sep, 1, 1, p), 1, 2, p), 0) == 10
    g_unb = mp_mul(p5_sep, mp_add(mp_pow(mp_sub(mp_mul(t2, y2, p), mp_const(1, 2, p), p), 2, 2, p), mp_mul(mp_pow(t2, 8, 2, p), mp_pow(y2, 2, 2, p), p), p), p)
    res_unb = mp_sylvester_resultant(g_unb, mp_hasse(g_unb, 1, 1, p), 1, 2, p)
    v_cd_u = mp_min_val_in(mp_coeff_in(g_unb, 1, 7), 0)
    assert v_cd_u == 2 and mp_min_val_in(res_unb, 0) - v_cd_u == 18
    y_st, vf_st = ls_hensel_1d([{12: 1}, {}, {}, {}, {2: 1}, {0: 1}, {1: 2}, {1: 1}], {2: 4}, p, 40)
    assert ls_val(y_st) == 2 and (vf_st is None or vf_st >= 38)
    ok = ok + 1

    # --- 3E: Thm 3.3 p nmid m_1 Tschirnhaus & D > m_1 Valuation Jump ---
    for pv, ds in [(5, [6, 7, 8, 9]), (7, [8, 9, 10, 11, 12, 13])]:
        for dv in ds:
            for z0 in range(1, pv):
                assert mod_p(-dv * z0, pv) != 0
            a_dm1 = mp_add(mp_mul(t3, x3, pv), mp_scale(mp_pow(x3, 2, 3, pv), 2, pv), pv)
            fp = mp_add(mp_pow(y3, dv, 3, pv), mp_add(mp_mul(a_dm1, mp_pow(y3, dv - 1, 3, pv), pv), mp_add(mp_mul(mp_pow(t3, 2, 3, pv), mp_mul(mp_pow(x3, 3, 3, pv), y3, pv), pv), mp_pow(t3, 3, 3, pv), pv), pv), pv)
            dtp = mp_hasse(fp, 2, dv - 1, pv)
            sh = mp_scale(mp_coeff_in(dtp, 2, 0), mod_p(-inv_p(mp_coeff_in(dtp, 2, 1)[(0, 0, 0)], pv), pv), pv)
            assert mp_coeff_in(mp_shift_var(fp, 2, sh, 3, pv), 2, dv - 1) == {}
    g_nm = mp_add(mp_mul(t3, mp_pow(y3, 8, 3, p), p), mp_add(mp_mul(t3, mp_pow(y3, 7, 3, p), p), mp_add(mp_pow(y3, 6, 3, p), mp_add(mp_mul(mp_pow(t3, 2, 3, p), mp_mul(x3, mp_pow(y3, 5, 3, p), p), p), mp_pow(t3, 15, 3, p), p), p), p), p)
    g_nm_s = mp_shift_var(g_nm, 2, mp_scale(mp_coeff_in(g_nm, 2, 5), mod_p(-inv_p(6, p), p), p), 3, p)
    assert mp_min_val_in(mp_coeff_in(g_nm_s, 2, 5), 0) >= 5
    ok = ok + 1

    # --- 3F: R31-A1-1(1c), 2(2b) Composite-mp Peel, 1D LP Duality, & WEIER-STRIP (G_N, G_strip7, G_laur) ---
    for pv, ms in [(5, [2, 3, 4]), (7, [2, 3, 4, 5, 6])]:
        for mv in ms:
            assert fp_binom(mv * pv, (mv - 1) * pv, pv) == mv
        assert fp_binom(pv * pv, (pv - 1) * pv, pv) == 0
    l_d = 2520
    f_nonpure = mp_add(mp_pow(y3, 10, 3, p), mp_add(mp_scale(mp_mul(mp_pow(t3, 5, 3, p), mp_mul(mp_pow(x3, 5, 3, p), mp_pow(y3, 5, 3, p), p), p), 2, p), mp_pow(t3, 100, 3, p), p), p)
    assert not is_pure_mp_winner(f_nonpure, 2, p, 1, 1, 4, 1, l_d)
    assert eval_env_ld(mp_shift_var(f_nonpure, 2, mp_scale(mp_mul(t3, x3, p), 4, p), 3, p), 10, l_d, 1) == eval_env_ld(f_nonpure, 10, l_d, 1)
    alpha_tr = mp_add(mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 2, 3, p), p), mp_mul(mp_pow(t3, 12, 3, p), x3, p), p)
    f_cur = mp_add(mp_pow(mp_sub(y3, alpha_tr, p), 10, 3, p), mp_add(mp_mul(mp_pow(t3, 35, 3, p), mp_mul(mp_pow(x3, 15, 3, p), mp_pow(y3, 3, 3, p), p), p), mp_add(mp_mul(mp_pow(t3, 75, 3, p), mp_mul(mp_pow(x3, 12, 3, p), mp_pow(y3, 2, 3, p), p), p), mp_mul(mp_pow(t3, 130, 3, p), mp_pow(x3, 10, 3, p), p), p), p), p)
    u_grid = list(range(1, 41))
    alpha_acc = {}
    for _ in range(10):
        env_b = [eval_env_ld(f_cur, 10, l_d, u) for u in u_grid]
        lp_b = [eval_lp_dual_rat(f_cur, 10, klp, 1, 40) for klp in [0, 1, 2]]
        neg_a5 = mp_scale(mp_coeff_in(mp_hasse(f_cur, 2, 5, p), 2, 0), mod_p(-inv_p(2, p), p), p)
        peel_pc = {}
        peel_ks = []
        for ex, cf in neg_a5.items():
            qt, rt = divmod_nonneg(ex[0], p)
            qx, rx = divmod_nonneg(ex[1], p)
            if rt == 0 and rx == 0 and any(is_pure_mp_winner(f_cur, 2, p, qt, qx, cf, u, l_d) for u in u_grid):
                peel_pc[(qt, qx, 0)] = cf
                peel_ks.append(qx)
        if len(peel_pc) == 0:
            break
        f_nxt = mp_shift_var(f_cur, 2, peel_pc, 3, p)
        env_a = [eval_env_ld(f_nxt, 10, l_d, u) for u in u_grid]
        lp_a = [eval_lp_dual_rat(f_nxt, 10, klp, 1, 40) for klp in [0, 1, 2]]
        assert all(env_a[i] >= env_b[i] for i in range(len(u_grid))) and any(env_a[i] > env_b[i] for i in range(len(u_grid)))
        for klp in [0, 1, 2]:
            assert not rat_lt(lp_a[klp][0], lp_a[klp][1], lp_b[klp][0], lp_b[klp][1])
        for k0 in peel_ks:
            assert rat_lt(lp_b[k0][0], lp_b[k0][1], lp_a[k0][0], lp_a[k0][1])
        alpha_acc = mp_add(alpha_acc, peel_pc, p)
        f_cur = f_nxt
    assert alpha_acc == alpha_tr
    # WEIER-STRIP Step B runaway killer G_N:
    u5 = mp_mul(mp_pow(t3, 5, 3, p), mp_pow(x3, 5, 3, p), p)
    p0_gn = mp_add(mp_pow(y3, 5, 3, p), one3, p)
    u0_gn = mp_add(one3, mp_mul(u5, y3, p), p)
    e0_gn = mp_scale(mp_mul(mp_pow(t3, 50, 3, p), mp_pow(x3, 5, 3, p), p), p - 1, p)
    g_n10 = mp_add(mp_mul(p0_gn, u0_gn, p), e0_gn, p)
    a_bez = one3
    u5y_pw = one3
    for j in range(1, 5):
        u5y_pw = mp_mul(u5y_pw, mp_mul(u5, y3, p), p)
        a_bez = mp_add(a_bez, mp_scale(u5y_pw, 1 if mod_p(j, 2) == 0 else p - 1, p), p)
    u5_5 = mp_pow(u5, 5, 3, p)
    inv_res_tr = mp_add(one3, mp_add(u5_5, mp_pow(u5_5, 2, 3, p), p), p)
    _, dp0_gn = mp_divmod_monic_var(mp_mul(mp_mul(e0_gn, a_bez, p), inv_res_tr, p), p0_gn, 2, 3, p)
    q_rem_gn, _ = mp_divmod_monic_var(mp_mul(u0_gn, dp0_gn, p), p0_gn, 2, 3, p)
    p1_gn, u1_gn = mp_add(p0_gn, dp0_gn, p), mp_sub(u0_gn, q_rem_gn, p)
    assert mp_deg_in(p1_gn, 2) == 5 and mp_min_val_in(mp_sub(g_n10, mp_mul(p1_gn, u1_gn, p), p), 0) >= 125
    # WEIER-STRIP Step A X-adic quadratic Hensel-Weierstrass on G_strip7:
    g_strip7 = mp_add(mp_mul(mp_mul(t3, x3, p), mp_pow(y3, 7, 3, p), p), mp_add(mp_mul(mp_mul(mp_pow(t3, 2, 3, p), x3, p), mp_pow(y3, 6, 3, p), p), mp_add(mp_pow(y3, 5, 3, p), mp_add(mp_mul(mp_mul(t3, mp_pow(x3, 2, 3, p), p), y3, p), mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 3, 3, p), p), p), p), p), p)
    pk, uk, sk, tk, cap_x = mp_pow(y3, 5, 3, p), one3, {}, one3, 1
    for _ in range(3):
        nc = cap_x + cap_x
        ek = mp_trunc_var(mp_sub(g_strip7, mp_mul(pk, uk, p), p), 1, nc)
        qa, dpk = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 1, nc), pk, 2, 3, p)
        pk = mp_trunc_var(mp_add(pk, dpk, p), 1, nc)
        uk = mp_trunc_var(mp_add(uk, mp_trunc_var(mp_add(mp_mul(sk, ek, p), mp_mul(qa, uk, p), p), 1, nc), p), 1, nc)
        res_k = mp_sub(g_strip7, mp_mul(pk, uk, p), p)
        assert mp_deg_in(pk, 2) == 5 and mp_coeff_in(uk, 1, 0) == one3 and (len(res_k) == 0 or mp_min_val_in(res_k, 1) >= nc)
        bk = mp_trunc_var(mp_sub(mp_add(mp_mul(sk, pk, p), mp_mul(tk, uk, p), p), one3, p), 1, nc)
        qb, rb = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, bk, p), 1, nc), pk, 2, 3, p)
        tk = mp_trunc_var(mp_sub(tk, rb, p), 1, nc)
        sk = mp_trunc_var(mp_sub(sk, mp_add(mp_mul(sk, bk, p), mp_mul(qb, uk, p), p), p), 1, nc)
        cap_x = nc
    # R31-A1-1(1c) Laurent eta_cut = 3 on G_laur:
    t4l, x4l, x2l, y4l = [mp_var(i, 4) for i in range(4)]
    g_laur = mp_add(mp_mul(mp_mul(t4l, x2l, p), mp_pow(y4l, 6, 4, p), p), mp_add(mp_pow(y4l, 5, 4, p), mp_add(mp_mul(x4l, y4l, p), mp_scale(mp_mul(t4l, mp_pow(x4l, 6, 4, p), p), 2, p), p), p), p)
    g_lp = mp_coeff_in(g_laur, 2, 0)
    assert mp_sylvester_resultant(g_lp, mp_hasse(g_lp, 3, 1, p), 3, 4, p) == mp_pow(x4l, 5, 4, p)
    assert divmod_nonneg(500, 153)[0] == 3
    assert mp_coeff_in(g_laur, 1, 0) == mp_mul(mp_pow(y4l, 5, 4, p), mp_add(mp_const(1, 4, p), mp_mul(t4l, mp_mul(x2l, y4l, p), p), p), p)
    ok = ok + 1

    # --- 3G: Thm 3.3 SL2Z b_1 = p Chart (Rootless, Live Z-Hensel Root, & Multiple-Root Drop 10 -> 2) ---
    x_sub = mp_mul(mp_pow(x3, 5, 3, p), mp_pow(y3, 4, 3, p), p)
    y_sub = mp_mul(x3, y3, p)
    f_bp = mp_add(mp_pow(y_sub, 10, 3, p), mp_add(mp_mul(x_sub, mp_pow(y_sub, 5, 3, p), p), mp_scale(mp_pow(x_sub, 2, 3, p), 2, p), p), p)
    assert mp_div_var_pow(mp_div_var_pow(f_bp, 1, 10), 2, 8) == mp_add(mp_pow(y3, 2, 3, p), mp_add(y3, mp_const(2, 3, p), p), p) and up_ddf_degrees([2, 1, 1], p) == [2]
    cz = [{} for _ in range(21)]
    cz[8], cz[9], cz[10], cz[20] = {0: 3}, {0: 4}, {0: 1}, {35: 1}
    z_st, _ = ls_hensel_1d(cz, {0: 2}, p, 50)
    x_st, y_st2 = ls_mul({5: 1}, ls_pow(z_st, 4, p, 60), p, 60), ls_mul({1: 1}, z_st, p, 60)
    v_orig = ls_val(ls_add(ls_sub(ls_sub(ls_pow(y_st2, 10, p, 60), ls_mul(x_st, ls_pow(y_st2, 5, p, 60), p, 60), p, 60), ls_scale(ls_pow(x_st, 2, p, 60), 2, p), p, 60), ls_mul({20: 1}, ls_pow(x_st, 5, p, 60), p, 60), p, 60))
    assert v_orig is None or v_orig >= 55
    f_dbl = mp_div_var_pow(mp_add(mp_pow(mp_add(mp_pow(y_sub, 5, 3, p), x_sub, p), 2, 3, p), mp_mul(mp_pow(t3, 20, 3, p), mp_pow(x_sub, 5, 3, p), p), p), 1, 10)
    f_dbl_w = mp_subst_dict(f_dbl, {2: mp_add(mp_const(4, 3, p), mp_mul(t3, y3, p), p)}, 3, p)
    assert mp_min_val_in(f_dbl_w, 0) == 2 and mp_deg_in(mp_eval_at_zero(mp_div_var_pow(f_dbl_w, 0, 2), [0]), 2) == 2
    ok = ok + 1

    # --- 3H: Thm 3.3 Multi-Edge 10 -> {6, 4} & Case (a) Weighted Switch S_wt = C4(Y^2 / (t X)) rf_eq ---
    for u in range(1, 12):
        assert 10 * (1 + u) == 4 + 4 * u + 6 * (1 + u) < 16 + 10 * u
        assert 4 + 4 * u + 6 * (2 + u) == 16 + 10 * u < 10 * (2 + u)
    for vx in range(16):
        for vy in range(16):
            assert 10 * vy != 7 + 5 * vx and (2 * vy <= 1 + vx) == (10 * vy < 7 + 5 * vx)
    f_ca = mp_add(mp_pow(y3, 10, 3, p), mp_mul(mp_pow(t3, 7, 3, p), mp_pow(x3, 5, 3, p), p), p)
    reg_ca = {}
    sw_ca = frf_make_c4("Dca", mp_pow(y3, 2, 3, p), mp_mul(t3, x3, p), t3, reg_ca, 3, p)
    one3_f = frf_from_mp(one3)
    hp_ca = sw_ca["Hp"]
    s3_ca = frf_add(one3_f, frf_add(hp_ca, frf_pow(hp_ca, 2, 3, p), reg_ca, p), reg_ca, p)
    n_ca = frf_add(frf_mul(frf_from_mp(t3), frf_mul(hp_ca, s3_ca, p), p), frf_pow(hp_ca, 3, 3, p), reg_ca, p)
    e_ca = frf_add(frf_mul(hp_ca, s3_ca, p), frf_mul(frf_pow(sw_ca["Bp"][1], 2, 3, p), sw_ca["Bm"][2], p), reg_ca, p)
    assert frf_eq(frf_mul(n_ca, frf_from_mp(f_ca), p), frf_mul(frf_from_mp(mp_mul(mp_pow(t3, 7, 3, p), mp_pow(x3, 5, 3, p), p)), frf_add(one3_f, frf_mul(frf_from_mp(t3), e_ca, p), reg_ca, p), p), reg_ca, p)
    ok = ok + 1

    # --- 3I: Thm 3.4 Unconditional <= 2p-1 Witnesses, Repeated-Power Census, & Sharp W1/Unbounded Contrast ---
    f7_b = mp_subst_dict(mp_add(mp_mul(mp_add(mp_pow(y3, 2, 3, p), mp_const(2, 3, p), p), mp_pow(mp_sub(y3, x3, p), 5, 3, p), p), mp_pow(t3, 10, 3, p), p), {1: mp_mul(t3, x3, p), 2: mp_mul(t3, y3, p)}, 3, p)
    assert mp_deg_in(mp_eval_at_zero(mp_div_var_pow(f7_b, 0, mp_min_val_in(f7_b, 0)), [0]), 2) == 5
    q3b = mp_add(mp_mul(mp_sub(y3, one3, p), mp_add(mp_pow(y3, 2, 3, p), mp_const(2, 3, p), p), p), mp_mul(t3, x3, p), p)
    f6_b = mp_subst_dict(mp_pow(q3b, 2, 3, p), {1: mp_mul(t3, x3, p), 2: mp_add(one3, mp_mul(t3, y3, p), p)}, 3, p)
    assert mp_deg_in(mp_eval_at_zero(mp_div_var_pow(f6_b, 0, mp_min_val_in(f6_b, 0)), [0]), 2) == 2
    for pc in [5, 7, 11]:
        w1_b2p = []
        w1_bp2 = []
        for dc in range(2, pc * pc):
            for ec in range(2, dc + 1):
                for r1c in range(1, dc + 1):
                    if ec * r1c <= dc and mod_p(ec, pc) == 0 and r1c >= 2:
                        if dc <= 2 * pc - 1:
                            w1_b2p.append((dc, ec, r1c))
                        else:
                            w1_bp2.append((dc, ec, r1c))
        assert len(w1_b2p) == 0 and w1_bp2[0] == (2 * pc, pc, 2)
    q2_5 = mp_pow(mp_add(mp_sub(mp_pow(y3, 2, 3, p), mp_pow(x3, 2, 3, p), p), t3, p), 5, 3, p)
    for j in range(1, 5):
        assert mp_hasse(q2_5, 2, j, p) == {}
    assert mp_hasse(q2_5, 2, 5, p) == mp_scale(mp_pow(y3, 5, 3, p), 2, p)
    f_esc = mp_add(q2_5, mp_add(mp_mul(mp_pow(t3, 10, 3, p), mp_mul(mp_pow(x3, 6, 3, p), mp_pow(y3, 9, 3, p), p), p), mp_scale(mp_pow(t3, 26, 3, p), 2, p), p), p)
    c_esc = [{} for _ in range(11)]
    for (et, ex, ey), cf in f_esc.items():
        nt = et - 3 * ex - 8 * ey + 80
        assert nt >= 0
        if nt < 70:
            c_esc[ey][nt] = mod_p(c_esc[ey].get(nt, 0) + cf, p)
            if c_esc[ey][nt] == 0:
                c_esc[ey].pop(nt, None)
    z_esc, _ = ls_hensel_1d(c_esc, {0: 4}, p, 70)
    y_esc = ls_mul({-8: 1}, z_esc, p, 62)
    vf_esc = ls_val(ls_eval_mp(f_esc, [{1: 1}, {-3: 1}, y_esc], p, 200))
    assert ls_val(y_esc) == -8 and (vf_esc is None or vf_esc >= -15)
    ok = ok + 1

    return ok


# ============================================================================
# Section 4: Suite 4 — Multi-Tier Wild d = 2p / p^2, Universal All-p^e Master,
#            & Wall W1 Tier-1 Closure (Thms 4.1-4.8, Lem 4.5 + R30-A2/R31-A2)
# ============================================================================


def verify_thm_w1_1a_zero_c2(q_p, r_p, u_p, s_val, r0_val, c_exp_val, p, inter_terms=None):
    """Thm 4.4(A): Dynamic 4-var (t, d, X, Y) symbolic rf_eq verifier with ZERO C2."""
    nv = 4
    t_p, d_p = mp_var(0, nv), mp_var(1, nv)
    t_r, d_r = rf_from_mp(t_p, nv, p), rf_from_mp(d_p, nv, p)
    one_r = rf_const(1, nv, p)
    k_slope = p * s_val + r0_val
    deg_q = mp_deg_in(q_p, 3)
    assert 1 <= r0_val <= p - 1 and c_exp_val > deg_q * (k_slope - 1) and c_exp_val > deg_q * k_slope - s_val - 1
    _, c_list, m_chi_p = mp_char_poly_decoupling(q_p, r_p, 3, nv, p)
    u_chi_p = c_list[deg_q]
    assert mp_eval_at_zero(u_chi_p, [0, 1, 2, 3]) != {}
    b_list_r = [rf_from_mp(mp_div_monomial(c_list[j], ((deg_q - j) * k_slope, 0, 0, 0)), nv, p) for j in range(deg_q)]
    assert mp_eval_at_zero(b_list_r[0][0], [0, 1, 2, 3]) != {}
    c_r = rf_from_mp(mp_mul(mp_pow(t_p, c_exp_val, nv, p), d_p, p), nv, p)
    cp_r = rf_pow(c_r, p, nv, p)
    cp_tk = rf_mul(cp_r, rf_pow(t_r, k_slope, nv, p), p)
    q_r, r_r, u_r = rf_from_mp(q_p, nv, p), rf_from_mp(r_p, nv, p), rf_from_mp(u_p, nv, p)
    u_inv, u_chi_r, m_chi_r = rf_div(one_r, u_r, p), rf_from_mp(u_chi_p, nv, p), rf_from_mp(m_chi_p, nv, p)
    f_r = rf_add(rf_mul(u_r, rf_pow(q_r, p, nv, p), p), rf_mul(cp_r, r_r, p), p)
    if inter_terms is not None:
        for j_idx, bj_rel in inter_terms:
            pj_r = rf_mul(rf_pow(t_r, bj_rel + (p - j_idx) * s_val, nv, p), rf_pow(c_r, p - j_idx, nv, p), p)
            f_r = rf_add(f_r, rf_mul(pj_r, rf_pow(q_r, j_idx, nv, p), p), p)
    hq_m, hq_p, bq = rf_c4_switch(rf_div(rf_mul(t_r, q_r, p), c_r, p), t_r, nv, p)
    zr_r = rf_div(r_r, rf_pow(t_r, k_slope - 1, nv, p), p) if k_slope > 1 else r_r
    hr_m, hr_p, br = rf_c4_switch(zr_r, t_r, nv, p)
    hw_m, hw_p, bw = rf_c4_switch(rf_div(q_r, rf_mul(c_r, rf_pow(t_r, s_val, nv, p), p), p), t_r, nv, p)
    q_r_exp = 1
    while q_r_exp < deg_q:
        q_r_exp = q_r_exp * p
    w1 = rf_pow(hq_m, p, nv, p)
    hqp_p = rf_pow(hq_p, p, nv, p)
    w2 = rf_mul(hqp_p, rf_pow(hr_m, q_r_exp, nv, p), p)
    hrp_qr = rf_pow(hr_p, q_r_exp, nv, p)
    w3a = rf_mul(rf_mul(hqp_p, hrp_qr, p), rf_pow(hw_m, p, nv, p), p)
    w3b = rf_mul(rf_mul(hqp_p, hrp_qr, p), rf_pow(hw_p, p, nv, p), p)
    assert rf_eq(rf_add(rf_add(w1, w2, p), rf_add(w3a, w3b, p), p), one_r, p)
    # Leaf 1:
    n1 = rf_mul(rf_mul(rf_pow(t_r, p + k_slope, nv, p), u_inv, p), rf_pow(bq[p - 1], p, nv, p), p)
    e1 = rf_mul(rf_mul(rf_pow(t_r, p, nv, p), u_inv, p), rf_mul(r_r, rf_pow(bq[p - 1], p, nv, p), p), p)
    if inter_terms is not None:
        for j_idx, bj_rel in inter_terms:
            e1 = rf_add(e1, rf_mul(rf_mul(rf_pow(t_r, bj_rel + (p - j_idx) * (s_val + 1), nv, p), u_inv, p), rf_mul(rf_pow(hq_m, j_idx, nv, p), rf_pow(bq[p - 1], p - j_idx, nv, p), p), p), p)
    assert rf_eq(rf_div(rf_mul(n1, f_r, p), cp_tk, p), rf_add(w1, e1, p), p)
    # Leaf 2 (EMPTY):
    u_chi_inv = rf_div(one_r, u_chi_r, p)
    w2_rhs = rf_mul(rf_mul(rf_mul(rf_pow(t_r, c_exp_val - deg_q * (k_slope - 1), nv, p), d_r, p), rf_mul(m_chi_r, u_chi_inv, p), p), rf_mul(rf_mul(rf_pow(hq_p, p - 1, nv, p), bq[1], p), rf_mul(rf_pow(hr_m, q_r_exp - deg_q, nv, p), rf_pow(br[p - 1], deg_q, nv, p), p), p), p)
    w2_sub = rf_const(0, nv, p)
    for j in range(deg_q):
        w2_sub = rf_add(w2_sub, rf_mul(rf_mul(rf_pow(t_r, deg_q - j, nv, p), rf_mul(b_list_r[j], u_chi_inv, p), p), rf_mul(hqp_p, rf_mul(rf_pow(hr_m, q_r_exp - deg_q + j, nv, p), rf_pow(br[p - 1], deg_q - j, nv, p), p), p), p), p)
    assert rf_eq(w2, rf_sub(w2_rhs, w2_sub, p), p)
    # Leaf 3a & Leaf 3b (ZERO C2!):
    n3a_c = rf_mul(rf_mul(rf_pow(t_r, r0_val, nv, p), u_inv, p), rf_mul(hr_p, rf_pow(bw[p - 1], p, nv, p), p), p)
    e3a_c = rf_mul(rf_mul(rf_pow(t_r, r0_val, nv, p), u_inv, p), rf_mul(br[1], rf_pow(bw[p - 1], p, nv, p), p), p)
    if inter_terms is not None:
        for j_idx, bj_rel in inter_terms:
            e3a_c = rf_add(e3a_c, rf_mul(rf_mul(rf_pow(t_r, bj_rel, nv, p), u_inv, p), rf_mul(hr_p, rf_mul(rf_pow(hw_m, j_idx, nv, p), rf_pow(bw[p - 1], p - j_idx, nv, p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(n3a_c, f_r, p), cp_tk, p), rf_add(rf_mul(hr_p, rf_pow(hw_m, p, nv, p), p), e3a_c, p), p)
    b0_inv = rf_div(one_r, b_list_r[0], p)
    r_inv_acc = rf_mul(u_chi_r, rf_pow(br[1], deg_q - 1, nv, p), p)
    for j in range(1, deg_q):
        r_inv_acc = rf_add(r_inv_acc, rf_mul(b_list_r[j], rf_mul(rf_pow(hr_p, deg_q - j, nv, p), rf_pow(br[1], j - 1, nv, p), p), p), p)
    r_inv = rf_scale(rf_mul(b0_inv, r_inv_acc, p), p - 1, p)
    n3b_c = rf_mul(rf_pow(hw_p, p, nv, p), rf_mul(hr_p, r_inv, p), p)
    e3b_c = rf_add(rf_scale(rf_mul(rf_mul(rf_mul(rf_pow(t_r, c_exp_val + s_val + 1 - deg_q * k_slope, nv, p), d_r, p), rf_mul(b0_inv, m_chi_r, p), p), rf_mul(rf_mul(rf_pow(hw_p, p - 1, nv, p), bw[1], p), rf_pow(hr_p, deg_q, nv, p), p), p), p - 1, p), rf_mul(rf_mul(rf_pow(t_r, p - r0_val, nv, p), u_r, p), rf_mul(rf_pow(bw[1], p, nv, p), rf_mul(hr_p, r_inv, p), p), p), p)
    if inter_terms is not None:
        for j_idx, bj_rel in inter_terms:
            e3b_c = rf_add(e3b_c, rf_mul(rf_pow(t_r, bj_rel - r0_val + j_idx, nv, p), rf_mul(rf_mul(rf_pow(hw_p, p - j_idx, nv, p), rf_pow(bw[1], j_idx, nv, p), p), rf_mul(hr_p, r_inv, p), p), p), p)
    assert rf_eq(rf_div(rf_mul(n3b_c, f_r, p), cp_tk, p), rf_add(rf_mul(rf_pow(hw_p, p, nv, p), rf_pow(hr_p, deg_q, nv, p), p), e3b_c, p), p)
    return True


def verify_thm_w1_1b_frac_empty(q_p, r_p, k_fl, delta_val, c_exp_val, p):
    """Thm 4.4(B): Fractional-slope empty tube with 2 C4 switches, ZERO C2."""
    nv = 4
    t_p, d_p = mp_var(0, nv), mp_var(1, nv)
    t_r, d_r, one_r = rf_from_mp(t_p, nv, p), rf_from_mp(d_p, nv, p), rf_const(1, nv, p)
    deg_q = mp_deg_in(q_p, 3)
    vc0 = deg_q * k_fl + delta_val
    _, c_list, m_chi_p = mp_char_poly_decoupling(q_p, r_p, 3, nv, p)
    u_chi_inv = rf_div(one_r, rf_from_mp(c_list[deg_q], nv, p), p)
    b0_inv = rf_div(one_r, rf_from_mp(mp_div_monomial(c_list[0], (vc0, 0, 0, 0)), nv, p), p)
    c_r = rf_from_mp(mp_mul(mp_pow(t_p, c_exp_val, nv, p), d_p, p), nv, p)
    cp_r = rf_pow(c_r, p, nv, p)
    q_r, r_r, m_chi_r = rf_from_mp(q_p, nv, p), rf_from_mp(r_p, nv, p), rf_from_mp(m_chi_p, nv, p)
    f_r = rf_add(rf_pow(q_r, p, nv, p), rf_mul(cp_r, r_r, p), p)
    hq_m, hq_p, bq = rf_c4_switch(rf_div(rf_mul(t_r, q_r, p), c_r, p), t_r, nv, p)
    hr_m, hr_p, br = rf_c4_switch(rf_div(r_r, rf_pow(t_r, k_fl, nv, p), p) if k_fl > 0 else r_r, t_r, nv, p)
    q_r_exp = 1
    while q_r_exp < deg_q:
        q_r_exp = q_r_exp * p
    w1, hqp_p = rf_pow(hq_m, p, nv, p), rf_pow(hq_p, p, nv, p)
    w2a, w2b = rf_mul(hqp_p, rf_pow(hr_m, q_r_exp, nv, p), p), rf_mul(hqp_p, rf_pow(hr_p, q_r_exp, nv, p), p)
    assert rf_eq(rf_add(w1, rf_add(w2a, w2b, p), p), one_r, p)
    n1 = rf_mul(rf_pow(t_r, p, nv, p), rf_pow(bq[p - 1], p, nv, p), p)
    assert rf_eq(rf_div(rf_mul(n1, f_r, p), cp_r, p), rf_add(w1, rf_mul(n1, r_r, p), p), p)
    w2a_rhs = rf_mul(rf_mul(rf_mul(rf_pow(t_r, c_exp_val - deg_q * k_fl, nv, p), d_r, p), rf_mul(m_chi_r, u_chi_inv, p), p), rf_mul(rf_mul(rf_pow(hq_p, p - 1, nv, p), bq[1], p), rf_mul(rf_pow(hr_m, q_r_exp - deg_q, nv, p), rf_pow(br[p - 1], deg_q, nv, p), p), p), p)
    w2a_sub = rf_const(0, nv, p)
    for j in range(deg_q):
        cj_s = mp_div_monomial(c_list[j], ((deg_q - j) * k_fl + 1, 0, 0, 0))
        w2a_sub = rf_add(w2a_sub, rf_mul(rf_mul(t_r, rf_mul(rf_from_mp(cj_s, nv, p), u_chi_inv, p), p), rf_mul(hqp_p, rf_mul(rf_pow(hr_m, q_r_exp - deg_q + j, nv, p), rf_pow(br[p - 1], deg_q - j, nv, p), p), p), p), p)
    assert rf_eq(w2a, rf_sub(w2a_rhs, w2a_sub, p), p)
    w2b_rhs = rf_mul(rf_mul(rf_mul(rf_pow(t_r, c_exp_val - vc0, nv, p), d_r, p), rf_mul(m_chi_r, b0_inv, p), p), rf_mul(rf_mul(rf_pow(hq_p, p - 1, nv, p), bq[1], p), rf_pow(hr_p, q_r_exp, nv, p), p), p)
    w2b_sub = rf_const(0, nv, p)
    for j in range(1, deg_q + 1):
        req_e = vc0 - j * (k_fl + 1) + 1
        cj_s = mp_div_monomial(c_list[j], (req_e, 0, 0, 0)) if req_e >= 0 else c_list[j]
        tf = t_r if req_e >= 0 else rf_pow(t_r, 1 - req_e, nv, p)
        w2b_sub = rf_add(w2b_sub, rf_mul(rf_mul(tf, rf_mul(rf_from_mp(cj_s, nv, p), b0_inv, p), p), rf_mul(hqp_p, rf_mul(rf_pow(hr_p, q_r_exp - j, nv, p), rf_pow(br[1], j, nv, p), p), p), p), p)
    assert rf_eq(w2b, rf_sub(w2b_rhs, w2b_sub, p), p)
    return True


def run_suite4_wild_2p_p2_and_w1():
    ok = 0
    p2, p3, p5 = 2, 3, 5
    t3, u3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)

    # --- 4A: Thm 4.1 Width-1 Hensel Lift, Char-2 Coupled F_S4 rf_eq, Coarsening Dichotomy, & Disc Scaling ---
    for pv, dv in [(2, 4), (3, 6), (3, 9), (5, 10)]:
        ft = [{} for _ in range(dv + 1)]
        ft[0], ft[2], ft[dv - 1], ft[dv] = {2: 1}, {1: 1}, {0: 1}, {0: 1}
        zr, vf = ls_hensel_1d(ft, {0: pv - 1}, pv, 32)
        assert zr.get(0, 0) == pv - 1 and (vf is None or vf >= 32)
    t4_r, c4_r, x4_r, y4_r = [rf_from_mp(mp_var(i, 4), 4, p2) for i in range(4)]
    q_c2 = rf_add(rf_add(rf_pow(y4_r, 2, 4, p2), rf_mul(t4_r, y4_r, p2), p2), rf_mul(rf_pow(t4_r, 3, 4, p2), x4_r, p2), p2)
    c2_t = rf_mul(rf_pow(c4_r, 2, 4, p2), t4_r, p2)
    y_p1 = rf_add(y4_r, rf_const(1, 4, p2), p2)
    f_s4_2 = rf_add(rf_pow(q_c2, 2, 4, p2), rf_mul(c2_t, y_p1, p2), p2)
    _, hp_q2, b_q2 = rf_c4_switch(rf_div(q_c2, c4_r, p2), t4_r, 4, p2)
    hym_1, hyp_1, by_1 = rf_c4_switch(y_p1, t4_r, 4, p2)
    na_s4 = rf_mul(c2_t, rf_pow(hyp_1, 4, 4, p2), p2)
    nb_s4 = rf_add(rf_mul(rf_pow(hym_1, 4, 4, p2), rf_mul(t4_r, rf_pow(b_q2[1], 2, 4, p2), p2), p2), rf_mul(rf_mul(rf_pow(hym_1, 3, 4, p2), by_1[1], p2), rf_pow(hp_q2, 2, 4, p2), p2), p2)
    q_tl = rf_add(rf_pow(y4_r, 2, 4, p2), rf_mul(rf_pow(t4_r, 4, 4, p2), rf_pow(x4_r, 2, 4, p2), p2), p2)
    e_s4 = rf_add(rf_add(rf_add(rf_mul(rf_pow(t4_r, 4, 4, p2), rf_pow(by_1[1], 4, 4, p2), p2), rf_mul(rf_pow(t4_r, 2, 4, p2), rf_mul(rf_pow(hyp_1, 4, 4, p2), q_tl, p2), p2), p2), rf_mul(na_s4, y_p1, p2), p2), rf_add(rf_mul(rf_pow(hym_1, 4, 4, p2), rf_mul(rf_mul(t4_r, rf_pow(b_q2[1], 2, 4, p2), p2), y_p1, p2), p2), rf_mul(rf_mul(rf_pow(hym_1, 3, 4, p2), by_1[1], p2), rf_mul(t4_r, rf_pow(b_q2[1], 2, 4, p2), p2), p2), p2), p2)
    assert rf_eq(rf_div(rf_mul(rf_add(na_s4, nb_s4, p2), f_s4_2, p2), c2_t, p2), rf_add(rf_const(1, 4, p2), e_s4, p2), p2)
    h_in2 = mp_add(mp_add(mp_pow(y3, 4, 3, p2), mp_mul(t3, mp_pow(u3, 2, 3, p2), p2), p2), mp_pow(t3, 3, 3, p2), p2)
    assert mp_hasse(h_in2, 1, 1, p2) == {} and mp_hasse(h_in2, 2, 1, p2) == {} and h_in2 == mp_add(mp_pow(mp_pow(y3, 2, 3, p2), 2, 3, p2), mp_mul(t3, mp_pow(mp_add(u3, t3, p2), 2, 3, p2), p2), p2)
    f_d4 = mp_add(mp_add(mp_pow(y3, 4, 3, p2), mp_mul(t3, mp_mul(u3, mp_pow(y3, 3, 3, p2), p2), p2), p2), mp_add(mp_add(mp_mul(mp_pow(t3, 2, 3, p2), mp_pow(y3, 2, 3, p2), p2), mp_mul(mp_pow(t3, 3, 3, p2), y3, p2), p2), mp_mul(mp_pow(t3, 4, 3, p2), mp_add(u3, t3, p2), p2), p2), p2)
    r4_0 = mp_sylvester_resultant(f_d4, mp_hasse(f_d4, 2, 1, p2), 2, 3, p2, 4, 3)
    f_d4_sc = mp_div_monomial(mp_subst_dict(f_d4, {2: mp_mul(t3, y3, p2)}, 3, p2), (4, 0, 0))
    assert mp_mul(mp_sylvester_resultant(f_d4_sc, mp_hasse(f_d4_sc, 2, 1, p2), 2, 3, p2, 4, 3), mp_pow(t3, 12, 3, p2), p2) == r4_0
    ok = ok + 1

    # --- 4B: Thm 4.2 + R30-A2-2, 3 (Multi-Tier Wild d=2p & p^2, Exhaustive 4-Case Tier-2, & R_Z != 0) ---
    inner6 = mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_mul(t3, mp_pow(u3, 6, 3, p3), p3), p3), mp_add(mp_mul(mp_pow(t3, 14, 3, p3), mp_pow(u3, 3, 3, p3), p3), mp_pow(t3, 35, 3, p3), p3), p3)
    f_2p_j = mp_div_monomial(mp_subst_dict(mp_add(mp_pow(inner6, 2, 3, p3), mp_pow(t3, 71, 3, p3), p3), {1: mp_mul(mp_pow(t3, 5, 3, p3), u3, p3), 2: mp_mul(mp_pow(t3, 9, 3, p3), y3, p3)}, 3, p3), (54, 0, 0))
    assert mp_coeff_in(f_2p_j, 2, 0).get((4, 6, 0), 0) == 1
    for pv in [p3, p5]:
        tp_r, xp_r, yp_r = [rf_from_mp(mp_var(i, 3), 3, pv) for i in range(3)]
        wp_r = rf_div(rf_pow(yp_r, pv, 3, pv), rf_pow(xp_r, pv, 3, pv), pv)
        f_oa = rf_add(rf_add(rf_pow(yp_r, 2 * pv, 3, pv), rf_scale(rf_pow(xp_r, 2 * pv, 3, pv), 2, pv), pv), rf_mul(tp_r, rf_mul(rf_pow(xp_r, pv, 3, pv), rf_pow(yp_r, pv, 3, pv), pv), pv), pv)
        e0_w = rf_div(rf_const(1, 3, pv), rf_add(rf_pow(wp_r, 2, 3, pv), rf_const(2, 3, pv), pv), pv)
        assert rf_eq(rf_div(rf_mul(e0_w, f_oa, pv), rf_pow(xp_r, 2 * pv, 3, pv), pv), rf_add(rf_const(1, 3, pv), rf_mul(tp_r, rf_mul(wp_r, e0_w, pv), pv), pv), pv)
    # Tier-2 4-case regressions: F_4 root, F_5 & F_{3a} & F_bad4 zero-basepoint rf_eqs, F_bad1 root, k_win 9->7, & R_Z != 0!
    w4_r, vf4 = ls_hensel_1d([{88: 1}, {}, {}, {0: 1}, {0: 1}], {0: 2}, p3, 60)
    assert w4_r.get(0, 0) == 2 and (vf4 is None or vf4 >= 60)
    t4_3r, c4_3r, u4_3r, y4_3r = [rf_from_mp(mp_var(i, 4), 4, p3) for i in range(4)]
    one4_3 = rf_const(1, 4, p3)
    c9_t2 = rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(c4_3r, 9, 4, p3), p3)
    # F_{3a} = Y^9 + t U^3 + t^2 c^9:
    f3a = rf_add(rf_add(rf_pow(y4_3r, 9, 4, p3), rf_mul(t4_3r, rf_pow(u4_3r, 3, 4, p3), p3), p3), c9_t2, p3)
    a3a, b3a = rf_div(rf_pow(y4_3r, 3, 4, p3), rf_pow(c4_3r, 3, 4, p3), p3), rf_div(u4_3r, rf_pow(c4_3r, 3, 4, p3), p3)
    hqm_3a, hqp_3a, bq_3a = rf_c4_switch(a3a, t4_3r, 4, p3)
    hum_3a, hup_3a, bu_3a = rf_c4_switch(b3a, t4_3r, 4, p3)
    e_3a = rf_div(one4_3, rf_add(one4_3, rf_mul(t4_3r, rf_pow(rf_mul(b3a, bq_3a[2], p3), 3, 4, p3), p3), p3), p3)
    assert mp_eval_at_zero(e_3a[1], [2, 3]) != {}
    w1_3a, w2_3a, w3_3a = rf_pow(hqm_3a, 3, 4, p3), rf_mul(rf_pow(hqp_3a, 3, 4, p3), rf_pow(hum_3a, 3, 4, p3), p3), rf_mul(rf_pow(hqp_3a, 3, 4, p3), rf_pow(hup_3a, 3, 4, p3), p3)
    n1_3a = rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), w1_3a, p3), rf_mul(rf_pow(bq_3a[2], 3, 4, p3), e_3a, p3), p3)
    n2_3a = rf_mul(rf_mul(t4_3r, w2_3a, p3), rf_pow(bu_3a[2], 3, 4, p3), p3)
    assert rf_eq(rf_div(rf_mul(n1_3a, f3a, p3), c9_t2, p3), rf_add(w1_3a, rf_add(rf_mul(rf_mul(w1_3a, rf_sub(rf_pow(hqm_3a, 3, 4, p3), one4_3, p3), p3), e_3a, p3), n1_3a, p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(n2_3a, f3a, p3), c9_t2, p3), rf_add(w2_3a, rf_add(rf_add(rf_mul(w2_3a, rf_sub(rf_pow(hum_3a, 3, 4, p3), one4_3, p3), p3), rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(bq_3a[1], 3, 4, p3), p3), rf_mul(rf_pow(hum_3a, 3, 4, p3), rf_pow(bu_3a[2], 3, 4, p3), p3), p3), p3), n2_3a, p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(w3_3a, f3a, p3), c9_t2, p3), rf_add(w3_3a, rf_add(rf_mul(rf_mul(t4_3r, rf_pow(bq_3a[1], 3, 4, p3), p3), rf_pow(hup_3a, 3, 4, p3), p3), rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(hqp_3a, 3, 4, p3), p3), rf_pow(bu_3a[1], 3, 4, p3), p3), p3), p3), p3)
    # F_bad1 root vs F_bad4 3-leaf rf_eq + colliding R_Z != 0:
    ub1, vfb1 = ls_hensel_1d([{9: 1, 100: 1}, {1: 1}], {8: 2}, p3, 105)
    assert ub1 == {8: 2, 99: 2} and vfb1 is None
    t3_b4, u3_b4, y3_b4 = [rf_from_mp(mp_var(i, 3), 3, p3) for i in range(3)]
    t6_b4 = rf_pow(t3_b4, 6, 3, p3)
    f_b4 = rf_add(rf_add(rf_pow(y3_b4, 9, 3, p3), rf_mul(t3_b4, rf_pow(u3_b4, 2, 3, p3), p3), p3), t6_b4, p3)
    hym_b4, hyp_b4, by_b4 = rf_c4_switch(y3_b4, t3_b4, 3, p3)
    hum_b4, hup_b4, bu_b4 = rf_c4_switch(rf_div(u3_b4, rf_pow(t3_b4, 2, 3, p3), p3), t3_b4, 3, p3)
    w0_b4, win_b4 = rf_pow(hym_b4, 9, 3, p3), rf_pow(hyp_b4, 9, 3, p3)
    w1_b4, w2_b4 = rf_mul(win_b4, rf_pow(hum_b4, 3, 3, p3), p3), rf_mul(win_b4, rf_pow(hup_b4, 3, 3, p3), p3)
    n0_b4 = rf_mul(t6_b4, rf_pow(by_b4[2], 9, 3, p3), p3)
    n1_b4 = rf_mul(rf_mul(t3_b4, win_b4, p3), rf_mul(rf_pow(hum_b4, 2, 3, p3), bu_b4[1], p3), p3)
    assert rf_eq(rf_div(rf_mul(n0_b4, f_b4, p3), t6_b4, p3), rf_add(w0_b4, rf_add(rf_mul(rf_mul(t3_b4, rf_pow(u3_b4, 2, 3, p3), p3), rf_pow(by_b4[2], 9, 3, p3), p3), n0_b4, p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(n1_b4, f_b4, p3), t6_b4, p3), rf_add(w1_b4, rf_add(n1_b4, rf_mul(rf_mul(rf_pow(t3_b4, 4, 3, p3), rf_pow(by_b4[1], 9, 3, p3), p3), rf_mul(rf_pow(hum_b4, 2, 3, p3), bu_b4[1], p3), p3), p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(w2_b4, f_b4, p3), t6_b4, p3), rf_add(w2_b4, rf_add(rf_mul(rf_mul(t3_b4, win_b4, p3), rf_mul(hup_b4, rf_pow(bu_b4[1], 2, 3, p3), p3), p3), rf_mul(rf_mul(rf_pow(t3_b4, 3, 3, p3), rf_pow(by_b4[1], 9, 3, p3), p3), rf_pow(hup_b4, 3, 3, p3), p3), p3), p3), p3)
    assert 3 + 9 * 3 < 11 + 7 * 3 and 11 + 7 * 5 < 3 + 9 * 5
    f_coll = mp_mul(mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_mul(t3, mp_pow(u3, 3, 3, p3), p3), p3), mp_pow(t3, 5, 3, p3), p3), mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_scale(mp_mul(t3, mp_pow(u3, 3, 3, p3), p3), 2, p3), p3), mp_pow(t3, 5, 3, p3), p3), p3)
    assert mp_hasse(f_coll, 2, 1, p3) == {}
    g1_c = {(et, ex, div_exact(ey, 3)): cv for (et, ex, ey), cv in f_coll.items()}
    assert mp_min_val_in(mp_sylvester_resultant(g1_c, mp_hasse(g1_c, 2, 1, p3), 2, 3, p3, 2, 1), 0) == 2
    ok = ok + 1

    # --- 4C: Thm 4.3 + R30-A2-1 (Universal All-p^e Single-C4 Symbolic (U, V) Master, 6-var Cubic, S_5-on-Quad, & Lucas) ---
    for pv, ev, s_list in [(p2, 2, [1, 2, 3]), (p3, 1, [1, 2]), (p3, 2, [1, 4, 8])]:
        d_pe = pow_int(pv, ev)
        t5_r, c5_r, q5_r, u5_r, v5_r = [rf_from_mp(mp_var(i, 5), 5, pv) for i in range(5)]
        one5 = rf_const(1, 5, pv)
        u_inv, v_inv = rf_div(one5, u5_r, pv), rf_div(one5, v5_r, pv)
        hm_r, hp_r, b_r = rf_c4_switch(rf_div(q5_r, c5_r, pv), t5_r, 5, pv)
        for sv in s_list:
            ts_cd = rf_mul(rf_pow(t5_r, sv, 5, pv), rf_pow(c5_r, d_pe, 5, pv), pv)
            f_pe = rf_add(rf_mul(u5_r, rf_pow(q5_r, d_pe, 5, pv), pv), rf_mul(ts_cd, v5_r, pv), pv)
            n_tot = rf_add(rf_mul(rf_mul(rf_pow(t5_r, sv, 5, pv), u_inv, pv), rf_pow(b_r[pv - 1], d_pe, 5, pv), pv), rf_mul(v_inv, rf_pow(hp_r, d_pe, 5, pv), pv), pv)
            e_pe = rf_add(rf_mul(rf_mul(rf_pow(t5_r, sv, 5, pv), rf_mul(u_inv, v5_r, pv), pv), rf_pow(b_r[pv - 1], d_pe, 5, pv), pv), rf_mul(rf_mul(rf_pow(t5_r, d_pe - sv, 5, pv), rf_mul(v_inv, u5_r, pv), pv), rf_pow(b_r[1], d_pe, 5, pv), pv), pv)
            for j in range(1, d_pe):
                bj_rel = divmod_nonneg((d_pe - j) * sv, d_pe)[0] + 1
                f_pe = rf_add(f_pe, rf_mul(rf_pow(t5_r, bj_rel, 5, pv), rf_mul(rf_pow(c5_r, d_pe - j, 5, pv), rf_pow(q5_r, j, 5, pv), pv), pv), pv)
                e_pe = rf_add(e_pe, rf_add(rf_mul(rf_mul(rf_pow(t5_r, bj_rel, 5, pv), u_inv, pv), rf_mul(rf_pow(hm_r, j, 5, pv), rf_pow(b_r[pv - 1], d_pe - j, 5, pv), pv), pv), rf_mul(rf_mul(rf_pow(t5_r, bj_rel - sv + j, 5, pv), v_inv, pv), rf_mul(rf_pow(hp_r, d_pe - j, 5, pv), rf_pow(b_r[1], j, 5, pv), pv), pv), pv), pv)
            assert rf_eq(rf_div(rf_mul(n_tot, f_pe, pv), ts_cd, pv), rf_add(one5, e_pe, pv), pv)
    # 6-var Wild-on-Wild Cubic Master + S_5-on-Quadratic + Lucas Top-Down Order:
    t6_m, cf6_m, h6_m, s6_m = [mp_var(i, 6) for i in range(4)]
    t6_r, cf6_r, h6_r, s6_r, ah6_r, as6_r = [rf_from_mp(mp_var(i, 6), 6, p3) for i in range(6)]
    one6 = rf_const(1, 6, p3)
    t_cf3 = rf_mul(t6_r, rf_pow(cf6_r, 3, 6, p3), p3)
    f_mc3 = rf_add(rf_add(rf_mul(rf_pow(h6_r, 3, 6, p3), rf_add(one6, ah6_r, p3), p3), rf_add(rf_mul(s6_r, rf_pow(h6_r, 2, 6, p3), p3), rf_scale(rf_mul(rf_pow(s6_r, 2, 6, p3), h6_r, p3), 2, p3), p3), p3), rf_add(rf_mul(rf_pow(s6_r, 3, 6, p3), rf_add(one6, as6_r, p3), p3), t_cf3, p3), p3)
    d1_6 = mp_add(mp_pow(h6_m, 3, 6, p3), mp_mul(t6_m, mp_pow(cf6_m, 3, 6, p3), p3), p3)
    d2_6 = mp_add(mp_pow(s6_m, 3, 6, p3), mp_mul(t6_m, mp_pow(cf6_m, 3, 6, p3), p3), p3)
    u1_n6 = mp_mul(s6_m, mp_pow(h6_m, 2, 6, p3), p3)
    k1_6 = mp_add(mp_add(mp_pow(d1_6, 3, 6, p3), mp_mul(u1_n6, mp_pow(d1_6, 2, 6, p3), p3), p3), mp_add(mp_scale(mp_mul(mp_pow(u1_n6, 2, 6, p3), d1_6, p3), 2, p3), mp_pow(u1_n6, 3, 6, p3), p3), p3)
    assert mp_eval_at_zero(k1_6, [2, 3]) != {}
    h1m_6, h1p_6 = (mp_pow(h6_m, 3, 6, p3), d1_6), (mp_mul(t6_m, mp_pow(cf6_m, 3, 6, p3), p3), d1_6)
    b1_1_6, b1_2_6 = (mp_mul(h6_m, mp_pow(cf6_m, 2, 6, p3), p3), d1_6), (mp_mul(mp_pow(h6_m, 2, 6, p3), cf6_m, p3), d1_6)
    h2m_6, h2p_6 = (mp_pow(s6_m, 3, 6, p3), d2_6), (mp_mul(t6_m, mp_pow(cf6_m, 3, 6, p3), p3), d2_6)
    b2_1_6, b2_2_6 = (mp_mul(s6_m, mp_pow(cf6_m, 2, 6, p3), p3), d2_6), (mp_mul(mp_pow(s6_m, 2, 6, p3), cf6_m, p3), d2_6)
    e1_6, u1_e1_6, u1sq_e1_6, u1cu_e1_6 = (mp_pow(d1_6, 3, 6, p3), k1_6), (mp_mul(u1_n6, mp_pow(d1_6, 2, 6, p3), p3), k1_6), (mp_mul(mp_pow(u1_n6, 2, 6, p3), d1_6, p3), k1_6), (mp_pow(u1_n6, 3, 6, p3), k1_6)
    w1_6, w2_6, w3_6 = rf_pow(h1m_6, 3, 6, p3), rf_mul(rf_pow(h1p_6, 3, 6, p3), rf_pow(h2m_6, 3, 6, p3), p3), rf_mul(rf_pow(h1p_6, 3, 6, p3), rf_pow(h2p_6, 3, 6, p3), p3)
    n1_6 = rf_mul(rf_mul(t6_r, w1_6, p3), rf_mul(rf_pow(b1_2_6, 3, 6, p3), e1_6, p3), p3)
    n2_6 = rf_mul(rf_mul(t6_r, w2_6, p3), rf_pow(b2_2_6, 3, 6, p3), p3)
    w1_mh1p = rf_scale(rf_mul(rf_mul(t6_r, rf_pow(h1m_6, 2, 6, p3), p3), rf_mul(b1_2_6, b1_1_6, p3), p3), 2, p3)
    e1_6t = rf_add(rf_add(rf_mul(w1_mh1p, rf_add(rf_add(rf_mul(rf_add(rf_add(one6, h1m_6, p3), rf_pow(h1m_6, 2, 6, p3), p3), e1_6, p3), rf_mul(rf_add(one6, h1m_6, p3), u1_e1_6, p3), p3), rf_scale(u1sq_e1_6, 2, p3), p3), p3), n1_6, p3), rf_add(rf_mul(rf_mul(w1_6, rf_mul(rf_pow(h1m_6, 3, 6, p3), e1_6, p3), p3), ah6_r, p3), rf_mul(rf_mul(w1_6, u1cu_e1_6, p3), as6_r, p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(n1_6, f_mc3, p3), t_cf3, p3), rf_add(w1_6, e1_6t, p3), p3)
    e2_6t = rf_add(rf_add(rf_mul(w2_6, rf_sub(rf_pow(h2m_6, 3, 6, p3), one6, p3), p3), rf_add(rf_mul(rf_mul(rf_pow(t6_r, 3, 6, p3), rf_mul(rf_pow(h2m_6, 3, 6, p3), rf_mul(rf_pow(b1_1_6, 3, 6, p3), rf_pow(b2_2_6, 3, 6, p3), p3), p3), p3), rf_add(one6, ah6_r, p3), p3), rf_add(rf_mul(rf_pow(t6_r, 2, 6, p3), rf_mul(rf_mul(h1p_6, rf_pow(h2m_6, 4, 6, p3), p3), rf_mul(rf_pow(b1_1_6, 2, 6, p3), rf_pow(b2_2_6, 2, 6, p3), p3), p3), p3), rf_scale(rf_mul(t6_r, rf_mul(rf_mul(rf_pow(h1p_6, 2, 6, p3), rf_pow(h2m_6, 5, 6, p3), p3), rf_mul(b1_1_6, b2_2_6, p3), p3), p3), 2, p3), p3), p3), p3), rf_add(rf_mul(rf_mul(w2_6, rf_pow(h2m_6, 3, 6, p3), p3), as6_r, p3), n2_6, p3), p3)
    assert rf_eq(rf_div(rf_mul(n2_6, f_mc3, p3), t_cf3, p3), rf_add(w2_6, e2_6t, p3), p3)
    e3_6t = rf_mul(rf_pow(t6_r, 2, 6, p3), rf_add(rf_add(rf_mul(rf_mul(rf_pow(b1_1_6, 3, 6, p3), rf_pow(h2p_6, 3, 6, p3), p3), rf_add(one6, ah6_r, p3), p3), rf_mul(rf_mul(rf_pow(b1_1_6, 2, 6, p3), h1p_6, p3), rf_mul(b2_1_6, rf_pow(h2p_6, 2, 6, p3), p3), p3), p3), rf_add(rf_scale(rf_mul(rf_mul(b1_1_6, rf_pow(h1p_6, 2, 6, p3), p3), rf_mul(rf_pow(b2_1_6, 2, 6, p3), h2p_6, p3), p3), 2, p3), rf_mul(rf_mul(rf_pow(h1p_6, 3, 6, p3), rf_pow(b2_1_6, 3, 6, p3), p3), rf_add(one6, as6_r, p3), p3), p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(w3_6, f_mc3, p3), t_cf3, p3), rf_add(w3_6, e3_6t, p3), p3)
    assert up_ddf_degrees([2, 4, 0, 0, 0, 1], p5) == [5]
    for pv, ev, ecnt in [(p2, 2, 1), (p2, 3, 4), (p3, 2, 6), (p5, 2, 22)]:
        d_pe = pow_int(pv, ev)
        npw = sorted([j for j in range(1, d_pe) if base_p_digit_sum(j, pv) >= 2], key=lambda j: (-base_p_digit_sum(j, pv), -j))
        assert len(npw) == ecnt
        seen = set()
        for ji in npw:
            rj = vp_int(ji, pv)
            kj = ji - pow_int(pv, rj)
            allowed = {kj} | {kj + pow_int(pv, ti) for ti in range(rj + 1)}
            for mi in range(kj, d_pe):
                if fp_binom(mi, kj, pv) != 0:
                    assert (mi in seen) or (mi in allowed)
            seen.add(ji)
    ok = ok + 1

    # --- 4D: Thm 4.4 (W1-1(A-B)) Universal ZERO-C2 Non-Divisible & Fractional Slope + Sharpness ---
    t4_2, x4_2, y4_2 = mp_var(0, 4), mp_var(2, 4), mp_var(3, 4)
    q2_c2 = mp_add(mp_add(mp_pow(y4_2, 2, 4, p2), mp_mul(t4_2, y4_2, p2), p2), mp_mul(mp_pow(t4_2, 2, 4, p2), mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2), p2), p2)
    assert verify_thm_w1_1a_zero_c2(q2_c2, mp_add(y4_2, mp_mul(mp_pow(t4_2, 2, 4, p2), x4_2, p2), p2), mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2), 0, 1, 2, p2, inter_terms=[(1, 1)])
    t4_3, x4_3, y4_3 = mp_var(0, 4), mp_var(2, 4), mp_var(3, 4)
    q3_k1 = mp_add(mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(mp_pow(t4_3, 2, 4, p3), y4_3, p3), p3), mp_mul(mp_pow(t4_3, 3, 4, p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3), p3)
    assert verify_thm_w1_1a_zero_c2(q3_k1, mp_add(mp_mul(t4_3, mp_pow(y4_3, 2, 4, p3), p3), t4_3, p3), mp_const(1, 4, p3), 0, 1, 3, p3, inter_terms=[(1, 1), (2, 1)])
    q3_k2 = mp_add(mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(t4_3, mp_pow(y4_3, 2, 4, p3), p3), p3), mp_add(mp_mul(mp_pow(t4_3, 2, 4, p3), y4_3, p3), mp_mul(mp_pow(t4_3, 3, 4, p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3), p3), p3)
    assert verify_thm_w1_1a_zero_c2(q3_k2, mp_mul(mp_pow(t4_3, 2, 4, p3), mp_add(mp_const(1, 4, p3), y4_3, p3), p3), mp_const(1, 4, p3), 0, 2, 6, p3)
    for pv in [p3, p5]:
        t4_p, x4_p, y4_p = mp_var(0, 4), mp_var(2, 4), mp_var(3, 4)
        assert verify_thm_w1_1a_zero_c2(mp_add(mp_pow(y4_p, 2, 4, pv), mp_scale(mp_mul(mp_pow(t4_p, 2, 4, pv), mp_add(mp_const(1, 4, pv), mp_mul(t4_p, x4_p, pv), pv), pv), 2, pv), pv), mp_mul(t4_p, mp_add(y4_p, mp_const(1, 4, pv), pv), pv), mp_const(1, 4, pv), 0, 1, 2, pv)
    assert verify_thm_w1_1b_frac_empty(mp_add(mp_add(mp_pow(y4_2, 2, 4, p2), mp_mul(mp_pow(t4_2, 2, 4, p2), y4_2, p2), p2), mp_mul(t4_2, mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2), p2), p2), mp_add(y4_2, t4_2, p2), 0, 1, 2, p2)
    assert verify_thm_w1_1b_frac_empty(mp_add(mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(mp_pow(t4_3, 2, 4, p3), y4_3, p3), p3), mp_mul(t4_3, mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3), p3), mp_add(y4_3, t4_3, p3), 0, 1, 2, p3)
    y_sh2, vf_sh2 = ls_hensel_1d([{5: 1}, {2: 1}, {2: 1}, {}, {0: 1}], {3: 1}, p2, 32)
    assert ls_val(y_sh2) == 3 and (vf_sh2 is None or vf_sh2 >= 32)
    ok = ok + 1

    # --- 4E: Lem 4.5 & Thm 4.6(D1) + R31-A2-3 (Globally Pole-Free W-Reg, q_W=8, 27, & Assembled E_P) ---
    d4_2 = mp_var(1, 4)
    q2_d1 = mp_add(mp_add(mp_pow(y4_2, 2, 4, p2), mp_mul(mp_pow(t4_2, 2, 4, p2), y4_2, p2), p2), mp_mul(mp_pow(t4_2, 4, 4, p2), mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2), p2), p2)
    r2_d1 = mp_add(y4_2, mp_mul(mp_pow(t4_2, 3, 4, p2), x4_2, p2), p2)
    _, c2_d1, m2_d1 = mp_char_poly_decoupling(q2_d1, r2_d1, 3, 4, p2)
    b1_d1, b0_d1 = mp_div_monomial(c2_d1[1], (2, 0, 0, 0)), mp_div_monomial(c2_d1[0], (4, 0, 0, 0))
    t2_r, d2_r, one2_r = rf_from_mp(t4_2, 4, p2), rf_from_mp(d4_2, 4, p2), rf_const(1, 4, p2)
    c2_r = rf_mul(rf_pow(t2_r, 4, 4, p2), d2_r, p2)
    q2_r, r2_r, b1_r = rf_from_mp(q2_d1, 4, p2), rf_from_mp(r2_d1, 4, p2), rf_from_mp(b1_d1, 4, p2)
    f2_d1 = rf_add(rf_pow(q2_r, 2, 4, p2), rf_mul(rf_pow(c2_r, 2, 4, p2), r2_r, p2), p2)
    c2_t2 = rf_mul(rf_pow(c2_r, 2, 4, p2), rf_pow(t2_r, 2, 4, p2), p2)
    _, hr_p, br = rf_c4_switch(rf_div(r2_r, t2_r, p2), t2_r, 4, p2)
    hu_m, hu_p, bu = rf_c4_switch(rf_div(q2_r, c2_r, p2), t2_r, 4, p2)
    assert rf_eq(rf_mul(hu_p, hu_m, p2), rf_mul(t2_r, rf_pow(bu[1], 2, 4, p2), p2), p2)
    du_p2 = hu_p[1]
    p4_bar = rf_add_same_base([(rf_pow(bu[1], 4, 4, p2)[0], 4), (rf_pow(bu[1], 2, 4, p2)[0], 2), (one2_r[0], 0)], du_p2, 4, p2)
    ep_2 = (p4_bar[1], p4_bar[0])
    assert mp_eval_at_zero(p4_bar[0], [2, 3]) != {} and rf_eq(rf_mul(ep_2, p4_bar, p2), one2_r, p2)
    hu_p5, hr_p2 = rf_pow(hu_p, 5, 4, p2), rf_pow(hr_p, 2, 4, p2)
    delta_b0 = rf_from_mp(mp_div_monomial(mp_sub(b0_d1, mp_const(1, 4, p2), p2), (1, 0, 0, 0)), 4, p2)
    dreg_2 = rf_add_same_base([(rf_mul(t2_r, rf_mul(rf_pow(bu[1], 6, 4, p2), rf_geom_sum_den(hu_p, 4, 4, p2), p2), p2)[0], 9), (rf_mul(t2_r, rf_mul(b1_r, rf_mul(rf_pow(bu[1], 4, 4, p2), rf_mul(rf_pow(hu_p, 2, 4, p2), rf_geom_sum_den(hu_p, 2, 4, p2), p2), p2), p2), p2)[0], 7), (rf_mul(t2_r, rf_mul(delta_b0, hu_p5, p2), p2)[0], 5)], du_p2, 4, p2)
    hmult_2 = rf_add(rf_add(rf_mul(hu_p5, rf_mul(hr_p, br[1], p2), p2), rf_mul(rf_mul(rf_pow(bu[1], 2, 4, p2), rf_pow(hu_p, 3, 4, p2), p2), hr_p2, p2), p2), rf_mul(b1_r, rf_mul(hu_p5, hr_p2, p2), p2), p2)
    e3b_n = rf_add_same_base([(dreg_2[0], 9), (rf_mul(rf_mul(rf_mul(t2_r, d2_r, p2), rf_from_mp(m2_d1, 4, p2), p2), rf_mul(bu[1], rf_pow(hu_p, 4, 4, p2), p2), p2)[0], 5)], du_p2, 4, p2)
    assert rf_eq(rf_div(rf_mul(hmult_2, f2_d1, p2), c2_t2, p2), rf_mul(hr_p2, rf_add(rf_mul(hu_p5, p4_bar, p2), e3b_n, p2), p2), p2)
    # Char-3 depth-0 (q_W = 27) assembled E_P:
    d4_3 = mp_var(1, 4)
    q3_d1 = mp_add(mp_add(mp_pow(y4_3, 3, 4, p3), mp_pow(y4_3, 2, 4, p3), p3), mp_add(mp_scale(y4_3, 2, p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3), p3)
    r3_d1 = mp_add(y4_3, mp_mul(t4_3, x4_3, p3), p3)
    _, c3_d1, m3_d1 = mp_char_poly_decoupling(q3_d1, r3_d1, 3, 4, p3)
    phi3_bar = [mp_eval_at_zero(c3_d1[j], [0, 1, 2, 3]).get((0, 0, 0, 0), 0) for j in range(4)]
    assert up_ddf_degrees(phi3_bar, p3) == [3]
    t3_r, d3_r, one3_r = rf_from_mp(t4_3, 4, p3), rf_from_mp(d4_3, 4, p3), rf_const(1, 4, p3)
    c3_r = rf_mul(t3_r, d3_r, p3)
    c3_3_r = rf_pow(c3_r, 3, 4, p3)
    q3_r, r3_r = rf_from_mp(q3_d1, 4, p3), rf_from_mp(r3_d1, 4, p3)
    f3_d1 = rf_add(rf_pow(q3_r, 3, 4, p3), rf_mul(c3_3_r, r3_r, p3), p3)
    hq3_m, hq3_p, bq3 = rf_c4_switch(rf_div(q3_r, d3_r, p3), t3_r, 4, p3)
    dq3_p = hq3_p[1]
    assert rf_eq(rf_add(rf_pow(hq3_m, 27, 4, p3), rf_pow(hq3_p, 27, 4, p3), p3), one3_r, p3)
    assert rf_eq(rf_mul(rf_pow(hq3_p, 2, 4, p3), hq3_m, p3), rf_mul(rf_pow(t3_r, 2, 4, p3), rf_pow(bq3[1], 3, 4, p3), p3), p3)
    hq3_p11 = rf_pow(hq3_p, 11, 4, p3)
    nbq3_3 = rf_scale(rf_pow(bq3[1], 3, 4, p3), 2, p3)
    p9_t = [(mp_const(phi3_bar[0], 4, p3), 0)]
    hm3_t = []
    d3_t = [(rf_mul(t3_r, rf_mul(rf_from_mp(mp_div_monomial(mp_sub(c3_d1[0], mp_const(phi3_bar[0], 4, p3), p3), (1, 0, 0, 0)), 4, p3), hq3_p11, p3), p3)[0], 11)]
    for j in range(1, 4):
        cj_r = rf_from_mp(c3_d1[j], 4, p3)
        p9_t.append((rf_scale(rf_pow(nbq3_3, j, 4, p3), phi3_bar[j], p3)[0], 3 * j))
        for k in range(j):
            epw = j - 1 - k
            hm3_t.append((rf_mul(cj_r, rf_mul(rf_pow(r3_r, k, 4, p3), rf_mul(rf_pow(nbq3_3, epw, 4, p3), rf_pow(hq3_p, 11 - 3 * epw, 4, p3), p3), p3), p3)[0], 11))
        sgn_j = 2 if mod_p(j, 2) == 1 else 1
        d3_t.append((rf_scale(rf_mul(rf_mul(rf_pow(t3_r, 2, 4, p3), cj_r, p3), rf_mul(rf_pow(bq3[1], 3 * j + 3, 4, p3), rf_mul(rf_pow(hq3_p, 9 - 3 * j, 4, p3), rf_geom_sum_den(hq3_p, 3 * j, 4, p3), p3), p3), p3), sgn_j, p3)[0], 11 + 3 * j))
        d3_t.append((rf_mul(t3_r, rf_mul(rf_from_mp(mp_div_monomial(mp_sub(c3_d1[j], mp_const(phi3_bar[j], 4, p3), p3), (1, 0, 0, 0)), 4, p3), rf_mul(rf_pow(nbq3_3, j, 4, p3), hq3_p11, p3), p3), p3)[0], 11 + 3 * j))
    d3_t.append((rf_scale(rf_mul(c3_r, rf_mul(rf_from_mp(m3_d1, 4, p3), rf_mul(bq3[1], rf_pow(hq3_p, 10, 4, p3), p3), p3), p3), 2, p3)[0], 11))
    p9_bar = rf_add_same_base(p9_t, dq3_p, 4, p3)
    ep_3 = (p9_bar[1], p9_bar[0])
    assert rf_eq(rf_mul(ep_3, p9_bar, p3), one3_r, p3)
    assert rf_eq(rf_div(rf_mul(rf_scale(rf_add_same_base(hm3_t, dq3_p, 4, p3), 2, p3), f3_d1, p3), c3_3_r, p3), rf_add(rf_mul(hq3_p11, p9_bar, p3), rf_add_same_base(d3_t, dq3_p, 4, p3), p3), p3)
    ok = ok + 1

    # --- 4F: Thm 4.6(D2-ii, D2-i) + R31-A2-2 (s=0 & Deep s=1 Discrepancy, Complement, Sequential PoU & Local-Unit Reg) ---
    q2_sp = mp_add(mp_sub(mp_pow(y4_3, 2, 4, p3), mp_const(1, 4, p3), p3), mp_mul(t4_3, x4_3, p3), p3)
    r2_sp = mp_add(y4_3, mp_mul(t4_3, x4_3, p3), p3)
    r2_s1 = mp_mul(mp_pow(t4_3, 3, 4, p3), r2_sp, p3)
    _, c2_s1, m2_s1 = mp_char_poly_decoupling(q2_sp, r2_s1, 3, 4, p3)
    b1_s1 = rf_from_mp(mp_div_monomial(c2_s1[1], (3, 0, 0, 0)), 4, p3)
    b0_s1 = rf_from_mp(mp_div_monomial(c2_s1[0], (6, 0, 0, 0)), 4, p3)
    c7_p = mp_mul(mp_pow(t4_3, 7, 4, p3), d4_3, p3)
    c7_r, q_sp_r, r_sp_r = rf_from_mp(c7_p, 4, p3), rf_from_mp(q2_sp, 4, p3), rf_from_mp(r2_sp, 4, p3)
    _, hq_s1_p, bq_s1 = rf_c4_switch(rf_div(rf_mul(t3_r, q_sp_r, p3), c7_r, p3), t3_r, 4, p3)
    _, hr_s1_p, br_s1 = rf_c4_switch(rf_mul(t3_r, r_sp_r, p3), t3_r, 4, p3)
    hr_s1_p3, dr_s1 = rf_pow(hr_s1_p, 3, 4, p3), hr_s1_p[1]
    phi_rtil = rf_add(rf_add(rf_pow(r_sp_r, 2, 4, p3), rf_mul(b1_s1, r_sp_r, p3), p3), b0_s1, p3)
    phi_br1 = rf_add_same_base([(rf_pow(br_s1[1], 2, 4, p3)[0], 2), (rf_mul(b1_s1, br_s1[1], p3)[0], 1), (b0_s1[0], 0)], dr_s1, 4, p3)
    disc_s1 = rf_add_same_base([(rf_mul(t3_r, rf_mul(rf_mul(rf_pow(br_s1[1], 3, 4, p3), br_s1[2], p3), rf_geom_sum_den(hr_s1_p, 2, 4, p3), p3), p3)[0], 5), (rf_mul(t3_r, rf_mul(b1_s1, rf_mul(rf_mul(rf_pow(br_s1[1], 2, 4, p3), br_s1[2], p3), hr_s1_p, p3), p3), p3)[0], 4)], dr_s1, 4, p3)
    assert rf_eq(rf_mul(hr_s1_p3, rf_sub(phi_rtil, phi_br1, p3), p3), disc_s1, p3)
    z1_s1 = rf_add_same_base([(br_s1[1][0], 1), (mp_const(2, 4, p3), 0)], dr_s1, 4, p3)
    z2_s1 = rf_add_same_base([(br_s1[1][0], 1), (mp_const(1, 4, p3), 0)], dr_s1, 4, p3)
    h1m_s1, h1p_s1, b1_sw = rf_c4_switch(z1_s1, t3_r, 4, p3)
    h2m_s1, h2p_s1, b2_sw = rf_c4_switch(z2_s1, t3_r, 4, p3)
    assert rf_eq(rf_add(rf_mul(rf_pow(h1m_s1, 3, 4, p3), rf_pow(h2m_s1, 3, 4, p3), p3), rf_add(rf_pow(h1p_s1, 3, 4, p3), rf_mul(rf_pow(h1m_s1, 3, 4, p3), rf_pow(h2p_s1, 3, 4, p3), p3), p3), p3), one3_r, p3)
    x3_r = rf_from_mp(x4_3, 4, p3)
    dphi_s1 = rf_add_same_base([(rf_mul(x3_r, br_s1[1], p3)[0], 1), (rf_mul(x3_r, rf_add(one3_r, rf_mul(t3_r, x3_r, p3), p3), p3)[0], 0)], dr_s1, 4, p3)
    hq_s1_p3 = rf_pow(hq_s1_p, 3, 4, p3)
    s1_t1 = rf_mul(rf_mul(rf_mul(t3_r, d3_r, p3), rf_mul(rf_from_mp(m2_s1, 4, p3), rf_mul(rf_pow(hq_s1_p, 2, 4, p3), bq_s1[1], p3), p3), p3), hr_s1_p3, p3)
    s1_t2 = rf_scale(rf_mul(hq_s1_p3, disc_s1, p3), 2, p3)
    s1_t3 = rf_scale(rf_mul(t3_r, rf_mul(rf_mul(hq_s1_p3, hr_s1_p3, p3), dphi_s1, p3), p3), 2, p3)
    s1_rhs = (rf_add_same_base([(s1_t1[0], 3), (s1_t2[0], 5), (s1_t3[0], 4)], dr_s1, 4, p3)[0], mp_mul(hq_s1_p3[1], mp_pow(dr_s1, 5, 4, p3), p3))
    assert rf_eq(rf_mul(rf_mul(hq_s1_p3, hr_s1_p3, p3), rf_mul(z1_s1, z2_s1, p3), p3), s1_rhs, p3)
    assert rf_eq(rf_mul(h1p_s1, rf_sub(z1_s1, one3_r, p3), p3), rf_add(rf_scale(h1p_s1, 2, p3), rf_mul(t3_r, b1_sw[1], p3), p3), p3)
    assert rf_eq(rf_mul(h2p_s1, rf_add(z2_s1, one3_r, p3), p3), rf_add(h2p_s1, rf_mul(t3_r, b2_sw[1], p3), p3), p3)
    # Uniform D2-i shift exiting to W1-1(A):
    r3_u = mp_add(mp_const(1, 4, p3), mp_add(mp_mul(t4_3, mp_pow(y4_3, 2, 4, p3), p3), t4_3, p3), p3)
    c_u = mp_mul(mp_pow(t4_3, 3, 4, p3), d4_3, p3)
    assert verify_thm_w1_1a_zero_c2(mp_sub(q3_k1, mp_scale(c_u, 2, p3), p3), mp_add(r3_u, mp_const(2, 4, p3), p3), mp_const(1, 4, p3), 0, 1, 3, p3)
    ok = ok + 1

    # --- 4G: Char-2 Additive-in-R Master + Thm 4.7 (W1-2b) Tube Norm Resultant Psi_{Q, F} (q_W=27, E_Psi!) ---
    a1_6, a0_6, r1_6, r0_6, c_6, y_6 = [mp_var(i, 6) for i in range(6)]
    q2_6 = mp_add(mp_add(mp_pow(y_6, 2, 6, p2), mp_mul(a1_6, y_6, p2), p2), a0_6, p2)
    rl6 = mp_add(mp_mul(r1_6, y_6, p2), r0_6, p2)
    c1_6 = mp_mul(a1_6, r1_6, p2)
    c0_6 = mp_add(mp_add(mp_pow(r0_6, 2, 6, p2), mp_mul(c1_6, r0_6, p2), p2), mp_mul(a0_6, mp_pow(r1_6, 2, 6, p2), p2), p2)
    assert mp_mul(mp_pow(r1_6, 4, 6, p2), mp_add(mp_pow(q2_6, 2, 6, p2), mp_mul(mp_pow(c_6, 2, 6, p2), rl6, p2), p2), p2) == mp_add(mp_add(mp_pow(rl6, 4, 6, p2), mp_mul(mp_pow(c1_6, 2, 6, p2), mp_pow(rl6, 2, 6, p2), p2), p2), mp_add(mp_mul(mp_mul(mp_pow(c_6, 2, 6, p2), mp_pow(r1_6, 4, 6, p2), p2), rl6, p2), mp_pow(c0_6, 2, 6, p2), p2), p2)
    t5, x5, y5, w5 = mp_var(0, 5), mp_var(2, 5), mp_var(3, 5), mp_var(4, 5)
    q3_5 = mp_add(mp_add(mp_pow(y5, 3, 5, p3), mp_mul(t5, mp_pow(y5, 2, 5, p3), p3), p3), mp_add(mp_scale(y5, 2, p3), mp_add(mp_const(1, 5, p3), mp_mul(t5, x5, p3), p3), p3), p3)
    b_5 = mp_add(mp_add(mp_pow(w5, 3, 5, p3), mp_mul(mp_add(mp_const(2, 5, p3), mp_mul(t5, y5, p3), p3), w5, p3), p3), mp_add(mp_const(1, 5, p3), mp_mul(t5, y5, p3), p3), p3)
    psi_5, m_psi, n_psi = mp_sylvester_bezout(q3_5, b_5, 3, 3, 1, 5, p3)
    assert mp_add(mp_mul(m_psi, q3_5, p3), mp_mul(n_psi, b_5, p3), p3) == psi_5
    psi_mt = mp_eval_at_zero(psi_5, [0, 1, 2, 3])
    psi_c = [psi_mt.get((0, 0, 0, 0, j), 0) for j in range(10)]
    for wv in range(p3):
        assert up_eval(psi_c, wv, p3) != 0
    q3_4 = mp_add(mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(t4_3, mp_pow(y4_3, 2, 4, p3), p3), p3), mp_add(mp_scale(y4_3, 2, p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3), p3)
    q3_4r = rf_from_mp(q3_4, 4, p3)
    a_4r, r_4r = rf_add(rf_const(2, 4, p3), rf_mul(t3_r, rf_from_mp(y4_3, 4, p3), p3), p3), rf_add(one3_r, rf_mul(t3_r, rf_from_mp(y4_3, 4, p3), p3), p3)
    f_as3 = rf_add(rf_add(rf_pow(q3_4r, 3, 4, p3), rf_mul(rf_pow(c3_r, 2, 4, p3), rf_mul(a_4r, q3_4r, p3), p3), p3), rf_mul(c3_3_r, r_4r, p3), p3)
    hqf_m, hqf_p, bqf = rf_c4_switch(rf_div(q3_4r, d3_r, p3), t3_r, 4, p3)
    dqf_p = hqf_p[1]
    assert rf_eq(rf_add(rf_pow(hqf_m, 27, 4, p3), rf_pow(hqf_p, 27, 4, p3), p3), one3_r, p3)
    psi_bar = rf_pow(rf_add_same_base([(rf_pow(bqf[1], 3, 4, p3)[0], 3), (rf_scale(bqf[1], 2, p3)[0], 1), (mp_const(1, 4, p3), 0)], dqf_p, 4, p3), 3, 4, p3)
    e_psi = (psi_bar[1], psi_bar[0])
    assert rf_eq(rf_mul(e_psi, psi_bar, p3), one3_r, p3)
    vals4_reg = [t3_r, d3_r, x3_r, rf_from_mp(y4_3, 4, p3)]

    def eval_5_to_4_reg(poly5, hp_pw, ex_w):
        tms = []
        for k5, cv5 in poly5.items():
            tm = rf_const(cv5, 4, p3)
            for i5 in range(4):
                if k5[i5] > 0:
                    tm = rf_mul(tm, rf_pow(vals4_reg[i5], k5[i5], 4, p3), p3)
            ew = k5[4] + ex_w
            if ew > 0:
                tm = rf_mul(tm, rf_pow(bqf[1], ew, 4, p3), p3)
            if hp_pw - ew > 0:
                tm = rf_mul(tm, rf_pow(hqf_p, hp_pw - ew, 4, p3), p3)
            tms.append((tm[0], hp_pw))
        return rf_add_same_base(tms, dqf_p, 4, p3)

    npsi_reg = eval_5_to_4_reg(n_psi, 11, 0)
    mpsi_reg = eval_5_to_4_reg(m_psi, 11, 1)
    dpsi_t = [(rf_mul(t3_r, eval_5_to_4_reg(mp_div_monomial(mp_sub(psi_5, psi_mt, p3), (1, 0, 0, 0, 0)), 11, 0), p3)[0], 11), (rf_scale(rf_mul(c3_r, mpsi_reg, p3), 2, p3)[0], 11)]
    for kwi in range(1, 10):
        if psi_c[kwi] != 0:
            dpsi_t.append((rf_scale(rf_mul(rf_pow(t3_r, 2, 4, p3), rf_mul(rf_pow(bqf[1], kwi + 3, 4, p3), rf_mul(rf_pow(hqf_p, 9 - kwi, 4, p3), rf_geom_sum_den(hqf_p, kwi, 4, p3), p3), p3), p3), psi_c[kwi], p3)[0], 11 + kwi))
    assert rf_eq(rf_div(rf_mul(npsi_reg, f_as3, p3), c3_3_r, p3), rf_add(rf_mul(rf_pow(hqf_p, 11, 4, p3), psi_bar, p3), rf_add_same_base(dpsi_t, dqf_p, 4, p3), p3), p3)
    ok = ok + 1

    # --- 4H: Thm 4.8 + R31-A2-1 (4-Branch Char-3 J=6 + Irred AS Witness F_ce, Char-2 Witt, & W1-Obs-1) ---
    c6, c4, c3, c2, c1, c0, y7 = [mp_var(i, 7) for i in range(7)]
    f7 = mp_add(mp_add(mp_pow(y7, 9, 7, p3), mp_mul(c6, mp_pow(y7, 6, 7, p3), p3), p3), mp_add(mp_add(mp_mul(c4, mp_pow(y7, 4, 7, p3), p3), mp_mul(c3, mp_pow(y7, 3, 7, p3), p3), p3), mp_add(mp_mul(c2, mp_pow(y7, 2, 7, p3), p3), mp_add(mp_mul(c1, y7, p3), c0, p3), p3), p3), p3)
    delta_31 = mp_add(mp_pow(c4, 2, 7, p3), mp_scale(mp_mul(c6, c2, p3), 2, p3), p3)
    assert mp_sub(mp_mul(c4, mp_hasse(f7, 6, 3, p3), p3), mp_scale(mp_mul(c6, mp_hasse(f7, 6, 1, p3), p3), 2, p3), p3) == mp_add(mp_mul(delta_31, y7, p3), mp_add(mp_mul(c4, c3, p3), mp_mul(c6, c1, p3), p3), p3)
    # Branch 2(iii) proportional + irreducible degree-3 AS witness F_ce (R31-A2-1):
    c6_6, c3_6, c1_6, c0_6, lam_6, y6_3 = [mp_var(i, 6) for i in range(6)]
    c4_6, c2_6 = mp_scale(mp_mul(lam_6, c6_6, p3), 2, p3), mp_mul(mp_pow(lam_6, 2, 6, p3), c6_6, p3)
    f_prop = mp_add(mp_add(mp_pow(y6_3, 9, 6, p3), mp_mul(c6_6, mp_pow(y6_3, 6, 6, p3), p3), p3), mp_add(mp_add(mp_mul(c4_6, mp_pow(y6_3, 4, 6, p3), p3), mp_mul(c3_6, mp_pow(y6_3, 3, 6, p3), p3), p3), mp_add(mp_mul(c2_6, mp_pow(y6_3, 2, 6, p3), p3), mp_add(mp_mul(c1_6, y6_3, p3), c0_6, p3), p3), p3), p3)
    q3_pr = mp_add(mp_pow(y6_3, 3, 6, p3), mp_mul(lam_6, y6_3, p3), p3)
    assert f_prop == mp_add(mp_add(mp_pow(q3_pr, 3, 6, p3), mp_mul(c6_6, mp_pow(q3_pr, 2, 6, p3), p3), p3), mp_add(mp_mul(mp_sub(c3_6, mp_pow(lam_6, 3, 6, p3), p3), q3_pr, p3), mp_add(mp_mul(mp_add(mp_pow(lam_6, 4, 6, p3), mp_sub(c1_6, mp_mul(lam_6, c3_6, p3), p3), p3), y6_3, p3), c0_6, p3), p3), p3)
    u_ce = mp_add(mp_const(1, 3, p3), mp_mul(t3, u3, p3), p3)
    f_ce = mp_add(mp_add(mp_pow(y3, 9, 3, p3), mp_pow(y3, 6, 3, p3), p3), mp_add(mp_add(mp_pow(y3, 4, 3, p3), mp_mul(u_ce, mp_pow(y3, 3, 3, p3), p3), p3), mp_add(mp_pow(y3, 2, 3, p3), mp_scale(mp_mul(u_ce, y3, p3), 2, p3), p3), p3), p3)
    d1_ce = mp_hasse(f_ce, 2, 1, p3)
    assert mp_hasse(f_ce, 2, 3, p3) == mp_scale(d1_ce, 2, p3)
    d1_ce_m = mp_eval_at_zero(d1_ce, [0, 1])
    assert up_ddf_degrees([d1_ce_m.get((0, 0, j), 0) for j in range(4)], p3) == [3]
    # Char-2 pure-Q_2 length-2 Witt (ZERO C4 + 1 C2) + W1-Obs-1 witness:
    q2_w = mp_add(mp_add(mp_pow(y4_2, 2, 4, p2), y4_2, p2), d4_2, p2)
    a_un = mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2)
    f_witt_u = mp_add(mp_add(mp_pow(q2_w, 2, 4, p2), mp_mul(a_un, q2_w, p2), p2), mp_pow(a_un, 3, 4, p2), p2)
    q2_wr, tx_wr = rf_from_mp(q2_w, 4, p2), rf_mul(t2_r, rf_from_mp(x4_2, 4, p2), p2)
    e_wc2 = rf_div(one2_r, rf_add(rf_add(rf_pow(q2_wr, 2, 4, p2), q2_wr, p2), one2_r, p2), p2)
    assert rf_eq(rf_mul(e_wc2, rf_from_mp(f_witt_u, 4, p2), p2), rf_add(one2_r, rf_mul(rf_mul(tx_wr, rf_add(rf_add(q2_wr, one2_r, p2), rf_add(tx_wr, rf_pow(tx_wr, 2, 4, p2), p2), p2), p2), e_wc2, p2), p2), p2)
    q3_rs = mp_add(mp_sub(mp_pow(x4_3, 3, 4, p3), x4_3, p3), mp_mul(t4_3, d4_3, p3), p3)
    b_rs = mp_add(mp_add(mp_pow(y4_3, 3, 4, p3), mp_scale(mp_mul(mp_pow(x4_3, 2, 4, p3), y4_3, p3), 2, p3), p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, d4_3, p3), p3), p3)
    psi_rs, _, _ = mp_sylvester_bezout(q3_rs, b_rs, 2, 3, 2, 4, p3)
    psi_rs_m = mp_eval_at_zero(psi_rs, [0, 1, 2])
    assert up_eval([psi_rs_m.get((0, 0, 0, j), 0) for j in range(10)], 2, p3) == 0
    ok = ok + 1

    return ok


# ============================================================================
# Section 5: Suite 5 — Verbatim Round-30 Formal-Rank-3 Boss Knockouts
#            (BOSS-R30-A1 & BOSS-R30-A2 — ZERO Stripped Checks!)
# ============================================================================


def build_boss_r30_a1_raw(k_val, m_val):
    p = 7
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    u3 = mp_add(mp_pow(y, 3, 3, p), mp_scale(mp_pow(t, 6 * k_val, 3, p), 2, p), p)
    q2 = mp_add(mp_add(mp_pow(y, 2, 3, p), mp_mul(mp_mul(mp_pow(t, 2 * k_val + 1, 3, p), x, p), y, p), p), mp_add(mp_mul(mp_pow(t, 4 * k_val + 2, 3, p), mp_pow(x, 2, 3, p), p), mp_mul(mp_pow(t, 4 * k_val + 3, 3, p), mp_pow(x, 3, 3, p), p), p), p)
    return mp_add(mp_add(mp_mul(u3, mp_pow(q2, 2, 3, p), p), mp_scale(mp_mul(mp_pow(t, 14 * k_val + 6, 3, p), mp_pow(x, 4, 3, p), p), 2, p), p), mp_pow(t, 14 * m_val + 1, 3, p), p)


def verify_boss_r30_a1_formal_rank3():
    p = 7
    # Part 1: Universal 5-var Anisotropic Cone Master (t, c, A, B, AQ)
    t, c, a_v, b_v, aq = [mp_var(i, 5) for i in range(5)]
    one = mp_const(1, 5, p)
    tc2 = mp_mul(t, mp_pow(c, 2, 5, p), p)
    f_cone = mp_add(mp_scale(mp_add(mp_mul(mp_add(one, aq, p), mp_pow(a_v, 2, 5, p), p), mp_pow(b_v, 2, 5, p), p), 2, p), tc2, p)
    reg = {}
    sa = frf_make_c4("DA", a_v, c, t, reg, 5, p)
    sb = frf_make_c4("DB", b_v, c, t, reg, 5, p)
    num_ab = mp_mul(mp_mul(t, mp_pow(a_v, 6, 5, p), p), b_v, p)
    sab = frf_make_c4("DAB", num_ab, reg["DA"], t, reg, 5, p)
    zab_n = mp_mul(num_ab, mp_pow(reg["DA"], 6, 5, p), p)
    reg["K2"] = mp_add(mp_pow(reg["DAB"], 2, 5, p), mp_pow(zab_n, 2, 5, p), p)
    inv_k2 = (mp_pow(reg["DAB"], 2, 5, p), {"K2": 1})
    for dn, dp in reg.items():
        assert mp_eval_at_zero(dp, [2, 3, 4]) != {}, dn
    ham7, hap7 = frf_pow(sa["Hm"], 7, 5, p), frf_pow(sa["Hp"], 7, 5, p)
    hbm7, hbp7 = frf_pow(sb["Hm"], 7, 5, p), frf_pow(sb["Hp"], 7, 5, p)
    habm7, habp7 = frf_pow(sab["Hm"], 7, 5, p), frf_pow(sab["Hp"], 7, 5, p)
    w3, w4, w5, w6 = frf_mul(hap7, hbp7, p), frf_mul(hap7, hbm7, p), frf_mul(ham7, habm7, p), frf_mul(ham7, habp7, p)
    assert frf_eq(frf_add(frf_add(w3, w4, reg, p), frf_add(w5, w6, reg, p), reg, p), frf_from_mp(one), reg, p)
    t_rf, f_rf, tc2_rf, one_aq, aq_rf = frf_from_mp(t), frf_from_mp(f_cone), frf_from_mp(tc2), frf_from_mp(mp_add(one, aq, p)), frf_from_mp(aq)
    n3 = w3
    e3 = frf_add(frf_scale(frf_mul(one_aq, frf_mul(frf_pow(sa["Hp"], 5, 5, p), frf_mul(t_rf, frf_mul(frf_pow(sa["Bp"][1], 2, 5, p), hbp7, p), p), p), p), 2, p), frf_scale(frf_mul(hap7, frf_mul(frf_pow(sb["Hp"], 5, 5, p), frf_mul(t_rf, frf_pow(sb["Bp"][1], 2, 5, p), p), p), p), 2, p), reg, p)
    n4 = frf_scale(frf_mul(t_rf, frf_mul(hap7, frf_mul(frf_pow(sb["Hm"], 6, 5, p), sb["Bm"][2], p), p), p), 4, p)
    e4 = frf_add(n4, frf_mul(one_aq, frf_mul(frf_pow(sa["Hp"], 5, 5, p), frf_mul(frf_pow(t_rf, 2, 5, p), frf_mul(frf_pow(sa["Bp"][1], 2, 5, p), frf_mul(frf_pow(sb["Hm"], 6, 5, p), sb["Bm"][2], p), p), p), p), p), reg, p)
    n5 = frf_scale(frf_mul(frf_pow(t_rf, 3, 5, p), frf_mul(frf_pow(sa["Hm"], 8, 5, p), frf_mul(frf_pow(sab["Hm"], 6, 5, p), frf_mul(sa["Bm"][2], sab["Bm"][2], p), p), p), p), 4, p)
    e5 = frf_add(n5, frf_mul(one_aq, frf_mul(frf_pow(t_rf, 2, 5, p), frf_mul(frf_pow(sa["Hm"], 9, 5, p), frf_mul(frf_pow(sab["Hm"], 6, 5, p), sab["Bm"][2], p), p), p), p), reg, p)
    n6 = frf_scale(frf_mul(t_rf, frf_mul(frf_pow(sa["Hm"], 8, 5, p), frf_mul(frf_pow(sab["Hp"], 9, 5, p), frf_mul(sa["Bm"][2], inv_k2, p), p), p), p), 4, p)
    e6 = frf_add(frf_add(n6, frf_mul(aq_rf, frf_mul(frf_pow(sa["Hm"], 9, 5, p), frf_mul(frf_pow(sab["Hp"], 9, 5, p), inv_k2, p), p), p), reg, p), frf_add(frf_scale(frf_mul(frf_mul(frf_pow(sa["Hm"], 6, 5, p), habp7, p), frf_mul(frf_mul(t_rf, frf_mul(sa["Bm"][1], sa["Bp"][1], p), p), frf_mul(frf_add(frf_from_mp(one), sa["Hm"], reg, p), inv_k2, p), p), p), 6, p), frf_scale(frf_mul(frf_mul(frf_pow(sa["Hm"], 9, 5, p), frf_pow(sab["Hp"], 6, 5, p), p), frf_mul(frf_mul(t_rf, frf_mul(sab["Bp"][1], sab["Bm"][1], p), p), frf_mul(frf_add(frf_from_mp(one), sab["Hp"], reg, p), inv_k2, p), p), p), 6, p), reg, p), reg, p)
    for nl, wl, el in [(n3, w3, e3), (n4, w4, e4), (n5, w5, e5), (n6, w6, e6)]:
        assert frf_eq(frf_mul(nl, f_rf, p), frf_mul(tc2_rf, frf_add(wl, el, reg, p), p), reg, p)
    assert frf_eq(frf_mul(frf_add(frf_add(n3, n4, reg, p), frf_add(n5, n6, reg, p), reg, p), f_rf, p), frf_mul(tc2_rf, frf_add(frf_from_mp(one), frf_add(frf_add(e3, e4, reg, p), frf_add(e5, e6, reg, p), reg, p), reg, p), p), reg, p)

    # Part 2: 5-var (t, b, d, X, Y) Leaves 1 & 2 + Exact Pullback Identity
    t5, b5, d5, x5, y5 = [mp_var(i, 5) for i in range(5)]
    one5 = mp_const(1, 5, p)
    b2, b4, b6, b7, b14 = mp_pow(b5, 2, 5, p), mp_pow(b5, 4, 5, p), mp_pow(b5, 6, 5, p), mp_pow(b5, 7, 5, p), mp_pow(b5, 14, 5, p)
    tc5_sq = mp_mul(t5, mp_pow(mp_mul(b7, d5, p), 2, 5, p), p)
    td2 = mp_mul(t5, mp_pow(d5, 2, 5, p), p)
    u3_5 = mp_add(mp_pow(y5, 3, 5, p), mp_scale(b6, 2, p), p)
    q2_5 = mp_add(mp_add(mp_pow(y5, 2, 5, p), mp_mul(mp_mul(mp_mul(t5, b2, p), x5, p), y5, p), p), mp_add(mp_mul(mp_mul(mp_pow(t5, 2, 5, p), b4, p), mp_pow(x5, 2, 5, p), p), mp_mul(mp_mul(mp_pow(t5, 3, 5, p), b4, p), mp_pow(x5, 3, 5, p), p), p), p)
    f_boss = mp_add(mp_add(mp_mul(u3_5, mp_pow(q2_5, 2, 5, p), p), mp_scale(mp_mul(mp_mul(mp_pow(t5, 6, 5, p), b14, p), mp_pow(x5, 4, 5, p), p), 2, p), p), tc5_sq, p)
    reg5 = {}
    sy2 = frf_make_c4("DY2", mp_mul(t5, y5, p), b2, t5, reg5, 5, p)
    sy1 = frf_make_c4("DY1", y5, b2, t5, reg5, 5, p)
    reg5["K3"] = mp_add(mp_pow(mp_mul(mp_mul(t5, y5, p), mp_pow(b2, 6, 5, p), p), 3, 5, p), mp_scale(mp_pow(reg5["DY2"], 3, 5, p), 2, p), p)
    inv_k3 = (mp_pow(reg5["DY2"], 3, 5, p), {"K3": 1})
    for dn, dp in reg5.items():
        assert mp_eval_at_zero(dp, [3, 4]) != {}, dn
    w1, w2, w_in = frf_pow(sy2["Hm"], 7, 5, p), frf_mul(frf_pow(sy2["Hp"], 7, 5, p), frf_pow(sy1["Hm"], 7, 5, p), p), frf_mul(frf_pow(sy2["Hp"], 7, 5, p), frf_pow(sy1["Hp"], 7, 5, p), p)
    assert frf_eq(frf_add(frf_add(w1, w2, reg5, p), w_in, reg5, p), frf_from_mp(one5), reg5, p)
    t5_rf, f5_rf, tc5_rf, td2_rf = frf_from_mp(t5), frf_from_mp(f_boss), frf_from_mp(tc5_sq), frf_from_mp(td2)
    n1 = frf_mul(frf_mul(frf_pow(t5_rf, 6, 5, p), td2_rf, p), frf_mul(frf_pow(sy2["Hm"], 6, 5, p), sy2["Hp"], p), p)
    tz, dz, xz, zv = [mp_var(i, 4) for i in range(4)]
    f_oy7 = mp_add(mp_add(mp_mul(mp_add(mp_const(1, 4, p), mp_scale(mp_pow(zv, 3, 4, p), 2, p), p), mp_pow(mp_add(mp_add(mp_const(1, 4, p), mp_mul(mp_mul(tz, xz, p), zv, p), p), mp_mul(mp_mul(mp_pow(tz, 2, 4, p), mp_pow(xz, 2, 4, p), p), mp_mul(mp_add(mp_const(1, 4, p), mp_mul(tz, xz, p), p), mp_pow(zv, 2, 4, p), p), p), p), 2, 4, p), p), mp_scale(mp_mul(mp_mul(mp_pow(tz, 6, 4, p), mp_pow(xz, 4, 4, p), p), mp_pow(zv, 7, 4, p), p), 2, p), p), mp_mul(mp_mul(tz, mp_pow(dz, 2, 4, p), p), mp_pow(zv, 7, 4, p), p), p)
    e1 = frf_from_mp({})
    hy2m6 = frf_pow(sy2["Hm"], 6, 5, p)
    for rd in range(1, 8):
        cz = mp_coeff_in(f_oy7, 3, rd)
        if len(cz) > 0:
            cl = {(ex[0], 0, ex[1], ex[2], 0): cv for ex, cv in cz.items()}
            zrf = frf_mul(frf_pow(t5_rf, rd, 5, p), sy2["Bm"][rd], p) if rd <= 6 else frf_mul(frf_pow(t5_rf, 6, 5, p), sy2["Hp"], p)
            e1 = frf_add(e1, frf_mul(frf_from_mp(cl), frf_mul(hy2m6, zrf, p), p), reg5, p)
    assert frf_eq(frf_mul(n1, f5_rf, p), frf_mul(tc5_rf, frf_add(w1, e1, reg5, p), p), reg5, p)
    n2 = frf_mul(td2_rf, frf_mul(frf_pow(sy2["Hp"], 10, 5, p), frf_mul(frf_pow(sy1["Hm"], 6, 5, p), frf_mul(sy1["Bm"][4], inv_k3, p), p), p), p)
    s3_y2p = frf_add(frf_add(frf_from_mp(one5), sy2["Hp"], reg5, p), frf_pow(sy2["Hp"], 2, 5, p), reg5, p)
    e2_a = frf_scale(frf_mul(frf_mul(frf_pow(sy2["Hp"], 6, 5, p), frf_pow(sy1["Hm"], 7, 5, p), p), frf_mul(frf_mul(t5_rf, frf_mul(sy2["Bp"][1], sy2["Bm"][1], p), p), frf_mul(s3_y2p, inv_k3, p), p), p), 5, p)
    tw, xw, ww = [mp_var(i, 3) for i in range(3)]
    cross_w = mp_mul(mp_add(mp_pow(ww, 3, 3, p), mp_const(2, 3, p), p), mp_sub(mp_pow(mp_add(mp_add(mp_pow(ww, 2, 3, p), mp_mul(mp_mul(tw, xw, p), ww, p), p), mp_mul(mp_mul(mp_pow(tw, 2, 3, p), mp_pow(xw, 2, 3, p), p), mp_add(mp_const(1, 3, p), mp_mul(tw, xw, p), p), p), p), 2, 3, p), mp_pow(ww, 4, 3, p), p), p)
    e2_b = frf_from_mp({})
    hy1m6, hy1m7 = frf_pow(sy1["Hm"], 6, 5, p), frf_pow(sy1["Hm"], 7, 5, p)
    for jd in range(7):
        cj = mp_coeff_in(cross_w, 2, jd)
        if len(cj) > 0:
            assert mp_min_val_in(cj, 0) >= 1
            cjl = {(ex[0], 0, 0, ex[1], 0): cv for ex, cv in cj.items()}
            if jd < 4:
                fr = frf_mul(frf_pow(sy2["Hp"], 10, 5, p), frf_mul(hy1m6, sy1["Bm"][4 - jd], p), p)
            elif jd == 4:
                fr = frf_mul(frf_pow(sy2["Hp"], 10, 5, p), hy1m7, p)
            else:
                fr = frf_mul(frf_pow(sy2["Hp"], 10 - (jd - 4), 5, p), frf_mul(hy1m7, frf_pow(sy2["Bp"][1], jd - 4, 5, p), p), p)
            e2_b = frf_add(e2_b, frf_mul(frf_from_mp(cjl), frf_mul(fr, inv_k3, p), p), reg5, p)
    e2_c = frf_mul(frf_from_mp(mp_add(mp_scale(mp_mul(mp_pow(t5, 6, 5, p), mp_pow(x5, 4, 5, p), p), 2, p), td2, p)), frf_mul(frf_pow(sy2["Hp"], 10, 5, p), frf_mul(hy1m6, frf_mul(sy1["Bm"][4], inv_k3, p), p), p), p)
    assert frf_eq(frf_mul(n2, f5_rf, p), frf_mul(tc5_rf, frf_add(w2, frf_add(frf_add(e2_a, e2_b, reg5, p), e2_c, reg5, p), reg5, p), p), reg5, p)
    b_pull = mp_mul(mp_mul(mp_pow(t5, 3, 5, p), b7, p), mp_pow(x5, 2, 5, p), p)
    assert mp_add(mp_scale(mp_add(mp_mul(mp_add(b6, mp_scale(mp_pow(y5, 3, 5, p), 4, p), p), mp_pow(q2_5, 2, 5, p), p), mp_pow(b_pull, 2, 5, p), p), 2, p), tc5_sq, p) == f_boss
    assert frf_eq(frf_mul(frf_pow(sy1["Hp"], 3, 5, p), frf_scale(frf_from_mp(mp_pow(y5, 3, 5, p)), 4, p), p), frf_mul(frf_from_mp(b6), frf_scale(frf_mul(frf_pow(t5_rf, 3, 5, p), frf_pow(sy1["Bp"][1], 3, 5, p), p), 4, p), p), reg5, p)
    return f_oy7, cross_w


def eval_boss_r30_a1_6leaf_laurent(k_val, m_val, x_ls, y_ls, f_oy7, cross_w, prec):
    p = 7
    wprec = prec + 14 * m_val + 30
    t_ls = {1: 1}
    b2_ls, b3_ls, b4_ls, b6_ls, b7_ls = {2 * k_val: 1}, {3 * k_val: 1}, {4 * k_val: 1}, {6 * k_val: 1}, {7 * k_val: 1}
    c_ls, d_ls = {7 * m_val: 1}, {7 * (m_val - k_val): 1}
    td2_ls, tc2_ls, one_ls = {14 * (m_val - k_val) + 1: 1}, {14 * m_val + 1: 1}, {0: 1}
    u3_v = ls_add(ls_pow(y_ls, 3, p, wprec), ls_scale(b6_ls, 2, p), p, wprec)
    q2_v = ls_add(ls_add(ls_pow(y_ls, 2, p, wprec), ls_mul(ls_mul(ls_mul(t_ls, b2_ls, p, wprec), x_ls, p, wprec), y_ls, p, wprec), p, wprec), ls_add(ls_mul(ls_mul({2: 1}, b4_ls, p, wprec), ls_pow(x_ls, 2, p, wprec), p, wprec), ls_mul(ls_mul({3: 1}, b4_ls, p, wprec), ls_pow(x_ls, 3, p, wprec), p, wprec), p, wprec), p, wprec)
    f_val = ls_add(ls_add(ls_mul(u3_v, ls_pow(q2_v, 2, p, wprec), p, wprec), ls_mul({14 * k_val + 6: 2}, ls_pow(x_ls, 4, p, wprec), p, wprec), p, wprec), tc2_ls, p, wprec)
    assert ls_val(f_val) is not None and ls_val(f_val) <= 14 * m_val + 1
    sy2 = ls_c4_eval(ls_mul(t_ls, y_ls, p, wprec), b2_ls, p, wprec)
    sy1 = ls_c4_eval(y_ls, b2_ls, p, wprec)
    w1 = ls_pow(sy2["Hm"], 7, p, wprec)
    hy2p7, hy1m7, hy1p7 = ls_pow(sy2["Hp"], 7, p, wprec), ls_pow(sy1["Hm"], 7, p, wprec), ls_pow(sy1["Hp"], 7, p, wprec)
    w2, w_in = ls_mul(hy2p7, hy1m7, p, wprec), ls_mul(hy2p7, hy1p7, p, wprec)
    n1 = ls_mul(ls_mul({6: 1}, td2_ls, p, wprec), ls_mul(ls_pow(sy2["Hm"], 6, p, wprec), sy2["Hp"], p, wprec), p, wprec)
    e1 = {}
    hy2m6 = ls_pow(sy2["Hm"], 6, p, wprec)
    for rd in range(1, 8):
        cz = mp_coeff_in(f_oy7, 3, rd)
        if len(cz) > 0:
            czv = ls_eval_mp(cz, [t_ls, d_ls, x_ls, one_ls], p, wprec)
            zls = ls_mul({rd: 1}, sy2["Bm"][rd], p, wprec) if rd <= 6 else ls_mul({6: 1}, sy2["Hp"], p, wprec)
            e1 = ls_add(e1, ls_mul(czv, ls_mul(hy2m6, zls, p, wprec), p, wprec), p, wprec)
    inv_k3 = ls_inv(ls_add(ls_pow(sy2["Bp"][1], 3, p, wprec), {0: 2}, p, wprec), p, wprec)
    n2 = ls_mul(td2_ls, ls_mul(ls_pow(sy2["Hp"], 10, p, wprec), ls_mul(ls_pow(sy1["Hm"], 6, p, wprec), ls_mul(sy1["Bm"][4], inv_k3, p, wprec), p, wprec), p, wprec), p, wprec)
    s3_y2p = ls_add(ls_add(one_ls, sy2["Hp"], p, wprec), ls_pow(sy2["Hp"], 2, p, wprec), p, wprec)
    e2_a = ls_scale(ls_mul(ls_mul(ls_pow(sy2["Hp"], 6, p, wprec), hy1m7, p, wprec), ls_mul(ls_mul(t_ls, ls_mul(sy2["Bp"][1], sy2["Bm"][1], p, wprec), p, wprec), ls_mul(s3_y2p, inv_k3, p, wprec), p, wprec), p, wprec), 5, p)
    e2_b = {}
    hy1m6 = ls_pow(sy1["Hm"], 6, p, wprec)
    for jd in range(7):
        cj = mp_coeff_in(cross_w, 2, jd)
        if len(cj) > 0:
            cjv = ls_eval_mp(cj, [t_ls, x_ls, one_ls], p, wprec)
            if jd < 4:
                fls = ls_mul(ls_pow(sy2["Hp"], 10, p, wprec), ls_mul(hy1m6, sy1["Bm"][4 - jd], p, wprec), p, wprec)
            elif jd == 4:
                fls = ls_mul(ls_pow(sy2["Hp"], 10, p, wprec), hy1m7, p, wprec)
            else:
                fls = ls_mul(ls_pow(sy2["Hp"], 10 - (jd - 4), p, wprec), ls_mul(hy1m7, ls_pow(sy2["Bp"][1], jd - 4, p, wprec), p, wprec), p, wprec)
            e2_b = ls_add(e2_b, ls_mul(cjv, ls_mul(fls, inv_k3, p, wprec), p, wprec), p, wprec)
    e2 = ls_add(ls_add(e2_a, e2_b, p, wprec), ls_mul(ls_add(ls_mul({6: 2}, ls_pow(x_ls, 4, p, wprec), p, wprec), td2_ls, p, wprec), ls_mul(ls_pow(sy2["Hp"], 10, p, wprec), ls_mul(hy1m6, ls_mul(sy1["Bm"][4], inv_k3, p, wprec), p, wprec), p, wprec), p, wprec), p, wprec)
    a_v = ls_mul(b3_ls, q2_v, p, wprec)
    b_sc = ls_mul(ls_mul({3: 1}, b7_ls, p, wprec), ls_pow(x_ls, 2, p, wprec), p, wprec)
    sa = ls_c4_eval(a_v, c_ls, p, wprec)
    sb = ls_c4_eval(b_sc, c_ls, p, wprec)
    sab = ls_c4_eval(ls_mul(t_ls, ls_mul(sa["Bm"][1], b_sc, p, wprec), p, wprec), c_ls, p, wprec)
    inv_k2 = ls_inv(ls_add(one_ls, ls_pow(sab["Bp"][1], 2, p, wprec), p, wprec), p, wprec)
    win_aq = ls_mul(hy2p7, ls_scale(ls_mul({3: 1}, ls_mul(ls_pow(sy1["Hp"], 4, p, wprec), ls_pow(sy1["Bp"][1], 3, p, wprec), p, wprec), p, wprec), 4, p), p, wprec)
    win_1_aq = ls_add(w_in, win_aq, p, wprec)
    ham7, hap7, hbm7, hbp7, habm7, habp7 = ls_pow(sa["Hm"], 7, p, wprec), ls_pow(sa["Hp"], 7, p, wprec), ls_pow(sb["Hm"], 7, p, wprec), ls_pow(sb["Hp"], 7, p, wprec), ls_pow(sab["Hm"], 7, p, wprec), ls_pow(sab["Hp"], 7, p, wprec)
    w3, w4, w5, w6 = ls_mul(w_in, ls_mul(hap7, hbp7, p, wprec), p, wprec), ls_mul(w_in, ls_mul(hap7, hbm7, p, wprec), p, wprec), ls_mul(w_in, ls_mul(ham7, habm7, p, wprec), p, wprec), ls_mul(w_in, ls_mul(ham7, habp7, p, wprec), p, wprec)
    n3 = w3
    e3 = ls_add(ls_scale(ls_mul(win_1_aq, ls_mul(ls_pow(sa["Hp"], 5, p, wprec), ls_mul(t_ls, ls_mul(ls_pow(sa["Bp"][1], 2, p, wprec), hbp7, p, wprec), p, wprec), p, wprec), p, wprec), 2, p), ls_scale(ls_mul(w_in, ls_mul(hap7, ls_mul(ls_pow(sb["Hp"], 5, p, wprec), ls_mul(t_ls, ls_pow(sb["Bp"][1], 2, p, wprec), p, wprec), p, wprec), p, wprec), p, wprec), 2, p), p, wprec)
    n4 = ls_mul(w_in, ls_scale(ls_mul(t_ls, ls_mul(hap7, ls_mul(ls_pow(sb["Hm"], 6, p, wprec), sb["Bm"][2], p, wprec), p, wprec), p, wprec), 4, p), p, wprec)
    e4 = ls_add(n4, ls_mul(win_1_aq, ls_mul(ls_pow(sa["Hp"], 5, p, wprec), ls_mul({2: 1}, ls_mul(ls_pow(sa["Bp"][1], 2, p, wprec), ls_mul(ls_pow(sb["Hm"], 6, p, wprec), sb["Bm"][2], p, wprec), p, wprec), p, wprec), p, wprec), p, wprec), p, wprec)
    n5 = ls_mul(w_in, ls_scale(ls_mul({3: 1}, ls_mul(ls_pow(sa["Hm"], 8, p, wprec), ls_mul(ls_pow(sab["Hm"], 6, p, wprec), ls_mul(sa["Bm"][2], sab["Bm"][2], p, wprec), p, wprec), p, wprec), p, wprec), 4, p), p, wprec)
    e5 = ls_add(n5, ls_mul(win_1_aq, ls_mul({2: 1}, ls_mul(ls_pow(sa["Hm"], 9, p, wprec), ls_mul(ls_pow(sab["Hm"], 6, p, wprec), sab["Bm"][2], p, wprec), p, wprec), p, wprec), p, wprec), p, wprec)
    n6 = ls_mul(w_in, ls_scale(ls_mul(t_ls, ls_mul(ls_pow(sa["Hm"], 8, p, wprec), ls_mul(ls_pow(sab["Hp"], 9, p, wprec), ls_mul(sa["Bm"][2], inv_k2, p, wprec), p, wprec), p, wprec), p, wprec), 4, p), p, wprec)
    e6 = ls_add(ls_add(n6, ls_mul(win_aq, ls_mul(ls_pow(sa["Hm"], 9, p, wprec), ls_mul(ls_pow(sab["Hp"], 9, p, wprec), inv_k2, p, wprec), p, wprec), p, wprec), p, wprec), ls_add(ls_mul(w_in, ls_scale(ls_mul(ls_mul(ls_pow(sa["Hm"], 6, p, wprec), habp7, p, wprec), ls_mul(ls_mul(t_ls, ls_mul(sa["Bm"][1], sa["Bp"][1], p, wprec), p, wprec), ls_mul(ls_add(one_ls, sa["Hm"], p, wprec), inv_k2, p, wprec), p, wprec), p, wprec), 6, p), p, wprec), ls_mul(w_in, ls_scale(ls_mul(ls_mul(ls_pow(sa["Hm"], 9, p, wprec), ls_pow(sab["Hp"], 6, p, wprec), p, wprec), ls_mul(ls_mul(t_ls, ls_mul(sab["Bp"][1], sab["Bm"][1], p, wprec), p, wprec), ls_mul(ls_add(one_ls, sab["Hp"], p, wprec), inv_k2, p, wprec), p, wprec), p, wprec), 6, p), p, wprec), p, wprec), p, wprec)
    n_tot, e_tot, w_tot = {}, {}, {}
    for wl, nl, el in [(w1, n1, e1), (w2, n2, e2), (w3, n3, e3), (w4, n4, e4), (w5, n5, e5), (w6, n6, e6)]:
        assert ls_val(nl) is None or ls_val(nl) >= 0
        assert ls_val(el) is None or ls_val(el) >= 1
        assert ls_trim(ls_div(ls_mul(nl, f_val, p, wprec), tc2_ls, p, wprec), 20) == ls_trim(ls_add(wl, el, p, wprec), 20)
        w_tot = ls_add(w_tot, wl, p, wprec)
        n_tot = ls_add(n_tot, nl, p, wprec)
        e_tot = ls_add(e_tot, el, p, wprec)
    assert ls_trim(w_tot, 20) == one_ls
    assert ls_trim(ls_div(n_tot, ls_add(one_ls, e_tot, p, wprec), p, 24), 20) == ls_trim(ls_div(tc2_ls, f_val, p, 24), 20)


def blind_recover_boss_r30_a1(f_raw):
    p = 7
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    assert mp_deg_in(f_raw, 2) == 7 and mp_coeff_in(f_raw, 2, 7) == mp_const(1, 3, p)
    c6 = mp_coeff_in(f_raw, 2, 6)
    ex6, cv6 = next(iter(c6.items()))
    assert cv6 == 2 and ex6[1] == 1
    k_rec = div_exact(ex6[0] - 1, 2)
    f_00 = mp_eval_at_zero(f_raw, [1, 2])
    m_rec = div_exact(next(iter(f_00))[0] - 1, 14)
    u3_rec = {(ex[0], 0, ex[2] - 4): cv for ex, cv in mp_sub(mp_eval_at_zero(f_raw, [1]), f_00, p).items()}
    u3_z = mp_subst_dict(u3_rec, {2: mp_mul(mp_pow(t, 2 * k_rec, 3, p), y, p)}, 3, p)
    u3_up = [0] * 4
    for ex, cv in u3_z.items():
        u3_up[ex[2]] = cv
    assert up_ddf_degrees(u3_up, p) == [3]
    q1_rec = mp_scale(c6, 4, p)
    q0_rec = mp_scale(mp_sub(mp_coeff_in(f_raw, 2, 5), mp_pow(q1_rec, 2, 3, p), p), 4, p)
    q2_rec = mp_add(mp_add(mp_pow(y, 2, 3, p), mp_mul(q1_rec, y, p), p), q0_rec, p)
    assert mp_sub(mp_sub(f_raw, mp_mul(u3_rec, mp_pow(q2_rec, 2, 3, p), p), p), f_00, p) == mp_scale(mp_mul(mp_pow(t, 14 * k_rec + 6, 3, p), mp_pow(x, 4, 3, p), p), 2, p)
    dq2 = mp_hasse(q2_rec, 2, 1, p)
    res_q2 = mp_sylvester_resultant(q2_rec, dq2, 2, 3, p)
    assert mod_p(mp_deg_in(res_q2, 1), 2) == 1
    # Live colliding branches across ALL 6/6 F_7^* + live unbounded root (5 t^{-5}, 6 t^{2k-6} + ...)
    for xi in range(1, p):
        q2_x = ls_eval_mp_poly_y(q2_rec, {0: xi}, p, 26)
        b1, _ = ls_hensel_1d(q2_x, {2 * k_rec + 1: mod_p(2 * xi, p)}, p, 26)
        b2, _ = ls_hensel_1d(q2_x, {2 * k_rec + 1: mod_p(4 * xi, p)}, p, 26)
        assert b1 != b2 and ls_val(ls_eval_mp(f_raw, [{1: 1}, {0: xi}, b1], p, 14 * k_rec + 14)) == 14 * k_rec + 6
        assert ls_val(ls_eval_mp(f_raw, [{1: 1}, {0: xi}, b2], p, 14 * k_rec + 14)) == 14 * k_rec + 6
    prec_u = 64
    x_unb = {-5: 5}
    y_q2 = ls_hensel_fn(lambda ys: ls_eval_mp(q2_rec, [{1: 1}, x_unb, ys], p, prec_u), lambda ys: ls_eval_mp(dq2, [{1: 1}, x_unb, ys], p, prec_u), {2 * k_rec - 6: 6}, prec_u - 10, p)
    u3_u = ls_eval_mp(u3_rec, [{1: 1}, x_unb, y_q2], p, prec_u)
    dq2_u = ls_eval_mp(dq2, [{1: 1}, x_unb, y_q2], p, prec_u)
    f_at_q2 = ls_eval_mp(f_raw, [{1: 1}, x_unb, y_q2], p, prec_u)
    rhs_d2 = ls_div_rel(ls_scale(f_at_q2, p - 1, p), ls_mul_rel(u3_u, ls_pow_rel(dq2_u, 2, p, 30), p, 30), p, 30)
    e_del = div_exact(ls_val(rhs_d2), 2)
    c_del = next(r for r in range(1, p) if mod_p(r * r, p) == rhs_d2[ls_val(rhs_d2)])
    df_raw = mp_hasse(f_raw, 2, 1, p)
    y_unb = ls_hensel_fn(lambda ys: ls_eval_mp(f_raw, [{1: 1}, x_unb, ys], p, prec_u), lambda ys: ls_eval_mp(df_raw, [{1: 1}, x_unb, ys], p, prec_u), ls_add(y_q2, {e_del: c_del}, p, prec_u), prec_u - 10, p)
    fv_fin = ls_val(ls_eval_mp(f_raw, [{1: 1}, x_unb, y_unb], p, prec_u))
    assert ls_val(y_unb) == 2 * k_rec - 6 and y_unb[2 * k_rec - 6] == 6 and (fv_fin is None or fv_fin >= (14 * k_rec - 14) + 20)
    return k_rec, m_rec


def build_boss_r30_a2_formal(p3):
    t, ck, d, x, y = [mp_var(i, 5) for i in range(5)]
    h_p = mp_add(mp_add(mp_pow(y, 3, 5, p3), mp_mul(mp_mul(t, ck, p3), mp_mul(x, mp_pow(y, 2, 5, p3), p3), p3), p3), mp_add(mp_scale(mp_mul(mp_pow(ck, 2, 5, p3), mp_mul(mp_pow(x, 2, 5, p3), y, p3), p3), 2, p3), mp_mul(mp_mul(t, mp_pow(ck, 3, 5, p3), p3), mp_pow(x, 4, 5, p3), p3), p3), p3)
    s_p = mp_mul(mp_mul(mp_pow(t, 2, 5, p3), mp_pow(ck, 3, 5, p3), p3), mp_pow(x, 2, 5, p3), p3)
    cfl_p = mp_mul(mp_pow(t, 9, 5, p3), mp_mul(mp_pow(ck, 6, 5, p3), mp_pow(d, 3, 5, p3), p3), p3)
    p_top = mp_mul(mp_mul(mp_pow(t, 7, 5, p3), mp_pow(ck, 4, 5, p3), p3), mp_mul(mp_pow(x, 7, 5, p3), mp_pow(y, 8, 5, p3), p3), p3)
    phi_c3 = mp_add(mp_add(mp_pow(h_p, 3, 5, p3), mp_mul(s_p, mp_pow(h_p, 2, 5, p3), p3), p3), mp_add(mp_scale(mp_mul(mp_pow(s_p, 2, 5, p3), h_p, p3), 2, p3), mp_pow(s_p, 3, 5, p3), p3), p3)
    t_cfl3 = mp_mul(t, mp_pow(cfl_p, 3, 5, p3), p3)
    return mp_add(mp_add(phi_c3, p_top, p3), t_cfl3, p3), h_p, s_p, cfl_p, p_top, t_cfl3


def build_boss_r30_a2_concrete(k_val, m_val, p3):
    f_5, _, _, _, _, _ = build_boss_r30_a2_formal(p3)
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    return mp_subst_list(f_5, [t3, mp_pow(t3, k_val, 3, p3), mp_pow(t3, m_val - 2 * k_val - 3, 3, p3), x3, y3], 3, p3)


def verify_boss_r30_a2_formal_rank3():
    p3 = 3
    f_p, h_p, s_p, cfl_p, p_top, t_cfl3_p = build_boss_r30_a2_formal(p3)
    t, ck, y = mp_var(0, 5), mp_var(1, 5), mp_var(4, 5)
    t_r, ck_r, d_r, x_r, _ = [rf_from_mp(mp_var(i, 5), 5, p3) for i in range(5)]
    one, f_r, t_cfl3_r = rf_const(1, 5, p3), rf_from_mp(f_p, 5, p3), rf_from_mp(t_cfl3_p, 5, p3)
    dy_p = mp_add(mp_mul(mp_pow(t, 2, 5, p3), mp_pow(y, 3, 5, p3), p3), mp_pow(ck, 3, 5, p3), p3)
    d1_p = mp_add(mp_pow(h_p, 3, 5, p3), t_cfl3_p, p3)
    d2_p = mp_add(mp_pow(s_p, 3, 5, p3), t_cfl3_p, p3)
    u1_num = mp_mul(s_p, mp_pow(h_p, 2, 5, p3), p3)
    k1_p = mp_add(mp_add(mp_pow(d1_p, 3, 5, p3), mp_mul(u1_num, mp_pow(d1_p, 2, 5, p3), p3), p3), mp_add(mp_scale(mp_mul(mp_pow(u1_num, 2, 5, p3), d1_p, p3), 2, p3), mp_pow(u1_num, 3, 5, p3), p3), p3)
    assert mp_eval_at_zero(dy_p, [3, 4]) != {} and mp_eval_at_zero(d1_p, [3, 4]) != {} and mp_eval_at_zero(d2_p, [3, 4]) != {} and mp_eval_at_zero(k1_p, [3, 4]) != {}
    hym, hyp = (mp_mul(mp_pow(t, 2, 5, p3), mp_pow(y, 3, 5, p3), p3), dy_p), (mp_pow(ck, 3, 5, p3), dy_p)
    by1, by2 = (mp_mul(y, mp_pow(ck, 2, 5, p3), p3), dy_p), (mp_mul(t, mp_mul(mp_pow(y, 2, 5, p3), ck, p3), p3), dy_p)
    h1m, h1p, b1_1, b1_2 = (mp_pow(h_p, 3, 5, p3), d1_p), (t_cfl3_p, d1_p), (mp_mul(h_p, mp_pow(cfl_p, 2, 5, p3), p3), d1_p), (mp_mul(mp_pow(h_p, 2, 5, p3), cfl_p, p3), d1_p)
    h2m, h2p, b2_1, b2_2 = (mp_pow(s_p, 3, 5, p3), d2_p), (t_cfl3_p, d2_p), (mp_mul(s_p, mp_pow(cfl_p, 2, 5, p3), p3), d2_p), (mp_mul(mp_pow(s_p, 2, 5, p3), cfl_p, p3), d2_p)
    w0, w_in = rf_pow(hym, 9, 5, p3), rf_pow(hyp, 9, 5, p3)
    w1 = rf_mul(w_in, rf_pow(h1m, 3, 5, p3), p3)
    w2_q = rf_mul(rf_pow(h1p, 3, 5, p3), rf_pow(h2m, 3, 5, p3), p3)
    w2, w3 = rf_mul(w_in, w2_q, p3), rf_mul(w_in, rf_mul(rf_pow(h1p, 3, 5, p3), rf_pow(h2p, 3, 5, p3), p3), p3)
    assert rf_eq(rf_add(rf_add(w0, w1, p3), rf_add(w2, w3, p3), p3), one, p3)
    # Leaf 0:
    n0 = rf_mul(rf_mul(rf_pow(t_r, 37, 5, p3), rf_mul(rf_pow(ck_r, 9, 5, p3), rf_pow(d_r, 9, 5, p3), p3), p3), rf_pow(by2, 9, 5, p3), p3)
    d_h0 = rf_add(rf_add(rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), x_r, p3), rf_mul(rf_pow(hym, 2, 5, p3), by2, p3), p3), rf_scale(rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_pow(x_r, 2, 5, p3), p3), rf_mul(hym, rf_pow(by2, 2, 5, p3), p3), p3), 2, p3), p3), rf_mul(rf_mul(rf_pow(t_r, 4, 5, p3), rf_pow(x_r, 4, 5, p3), p3), rf_pow(by2, 3, 5, p3), p3), p3)
    h3_y3, s3_y3 = rf_add(rf_pow(hym, 3, 5, p3), d_h0, p3), rf_mul(rf_mul(rf_pow(t_r, 5, 5, p3), rf_pow(x_r, 2, 5, p3), p3), rf_pow(by2, 3, 5, p3), p3)
    e0_top = rf_mul(rf_mul(rf_pow(t_r, 8, 5, p3), rf_mul(rf_pow(ck_r, 3, 5, p3), rf_pow(x_r, 7, 5, p3), p3), p3), rf_mul(rf_pow(hym, 8, 5, p3), by2, p3), p3)
    e0 = rf_add(rf_add(rf_pow(d_h0, 3, 5, p3), rf_add(rf_mul(s3_y3, rf_pow(h3_y3, 2, 5, p3), p3), rf_add(rf_scale(rf_mul(rf_pow(s3_y3, 2, 5, p3), h3_y3, p3), 2, p3), rf_pow(s3_y3, 3, 5, p3), p3), p3), p3), rf_add(e0_top, n0, p3), p3)
    assert rf_eq(rf_div(rf_mul(n0, f_r, p3), t_cfl3_r, p3), rf_add(w0, e0, p3), p3)
    # Leaf 1 direct 5-var numerator identity over D_Y^9 * D_1^6 * K_1:
    w_in_as = rf_mul(rf_mul(t_r, rf_mul(rf_pow(ck_r, 3, 5, p3), x_r, p3), p3), rf_mul(hyp, rf_pow(by1, 8, 5, p3), p3), p3)
    assert rf_eq(rf_mul(w_in, rf_div(rf_from_mp(p_top, 5, p3), rf_pow(rf_from_mp(s_p, 5, p3), 3, 5, p3), p3), p3), w_in_as, p3)
    ck27, h3_p, h6_p, h9_p, h15_p = mp_pow(ck, 27, 5, p3), mp_pow(h_p, 3, 5, p3), mp_pow(h_p, 6, 5, p3), mp_pow(h_p, 9, 5, p3), mp_pow(h_p, 15, 5, p3)
    d1_2, d1_3 = mp_pow(d1_p, 2, 5, p3), mp_pow(d1_p, 3, 5, p3)
    br_l1 = mp_add(mp_mul(mp_add(mp_add(d1_2, mp_mul(h3_p, d1_p, p3), p3), h6_p, p3), d1_3, p3), mp_add(mp_mul(mp_mul(mp_add(d1_p, h3_p, p3), u1_num, p3), d1_3, p3), mp_scale(mp_mul(mp_pow(u1_num, 2, 5, p3), d1_3, p3), 2, p3), p3), p3)
    assert mp_mul(mp_mul(ck27, h15_p, p3), mp_mul(d1_3, f_p, p3), p3) == mp_add(mp_add(mp_mul(mp_mul(ck27, h9_p, p3), mp_mul(d1_3, k1_p, p3), p3), mp_scale(mp_mul(mp_mul(ck27, mp_mul(t_cfl3_p, h9_p, p3), p3), br_l1, p3), 2, p3), p3), mp_add(mp_mul(mp_mul(ck27, h15_p, p3), mp_mul(t_cfl3_p, d1_3, p3), p3), mp_mul(mp_mul(w_in_as[0], h9_p, p3), mp_mul(d1_3, mp_pow(u1_num, 3, 5, p3), p3), p3), p3), p3)
    # Leaf 2 (ZERO C2!) & Leaf 3:
    n2 = rf_mul(rf_mul(t_r, w2, p3), rf_pow(b2_2, 3, 5, p3), p3)
    w2_rec = rf_scale(rf_mul(rf_mul(t_r, rf_mul(rf_pow(h1p, 3, 5, p3), rf_pow(h2m, 2, 5, p3), p3), p3), rf_mul(rf_mul(b2_2, b2_1, p3), rf_add(rf_add(one, h2m, p3), rf_pow(h2m, 2, 5, p3), p3), p3), p3), 2, p3)
    e2_c = rf_add(w2_rec, rf_add(rf_mul(rf_pow(t_r, 3, 5, p3), rf_mul(rf_pow(h2m, 3, 5, p3), rf_mul(rf_pow(b1_1, 3, 5, p3), rf_pow(b2_2, 3, 5, p3), p3), p3), p3), rf_add(rf_mul(rf_pow(t_r, 2, 5, p3), rf_mul(rf_mul(h1p, rf_pow(h2m, 4, 5, p3), p3), rf_mul(rf_pow(b1_1, 2, 5, p3), rf_pow(b2_2, 2, 5, p3), p3), p3), p3), rf_scale(rf_mul(t_r, rf_mul(rf_mul(rf_pow(h1p, 2, 5, p3), rf_pow(h2m, 5, 5, p3), p3), rf_mul(b1_1, b2_2, p3), p3), p3), 2, p3), p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(n2, f_r, p3), t_cfl3_r, p3), rf_add(w2, rf_add(rf_add(rf_mul(w_in, e2_c, p3), n2, p3), rf_mul(rf_mul(w2_q, rf_pow(h2m, 3, 5, p3), p3), w_in_as, p3), p3), p3), p3)
    e3_c = rf_mul(rf_pow(t_r, 2, 5, p3), rf_add(rf_add(rf_mul(rf_pow(b1_1, 3, 5, p3), rf_pow(h2p, 3, 5, p3), p3), rf_mul(rf_mul(rf_pow(b1_1, 2, 5, p3), h1p, p3), rf_mul(b2_1, rf_pow(h2p, 2, 5, p3), p3), p3), p3), rf_add(rf_scale(rf_mul(rf_mul(b1_1, rf_pow(h1p, 2, 5, p3), p3), rf_mul(rf_pow(b2_1, 2, 5, p3), h2p, p3), p3), 2, p3), rf_mul(rf_pow(h1p, 3, 5, p3), rf_pow(b2_1, 3, 5, p3), p3), p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(w3, f_r, p3), t_cfl3_r, p3), rf_add(w3, rf_add(rf_mul(w_in, e3_c, p3), rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_mul(rf_pow(h1p, 3, 5, p3), rf_pow(b2_1, 3, 5, p3), p3), p3), w_in_as, p3), p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(t_r, rf_pow(b1_2, 3, 5, p3), p3), t_cfl3_r, p3), rf_div(rf_pow(h1m, 3, 5, p3), rf_pow(rf_from_mp(h_p, 5, p3), 3, 5, p3), p3), p3)


def eval_boss_r30_a2_4leaf_laurent(k_val, m_val, x_ls, y_ls, prec):
    p3 = 3
    t, one, ck, d_ls, cfl, t_cfl3 = {1: 1}, {0: 1}, {k_val: 1}, {m_val - 2 * k_val - 3: 1}, {3 * m_val: 1}, {9 * m_val + 1: 1}
    wprec = prec + 9 * m_val + 30
    f_val = ls_eval_mp(build_boss_r30_a2_concrete(k_val, m_val, p3), [t, x_ls, y_ls], p3, wprec)
    h_v = ls_add(ls_add(ls_pow(y_ls, 3, p3, wprec), ls_mul({k_val + 1: 1}, ls_mul(x_ls, ls_pow(y_ls, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_mul({2 * k_val: 2}, ls_mul(ls_pow(x_ls, 2, p3, wprec), y_ls, p3, wprec), p3, wprec), ls_mul({3 * k_val + 1: 1}, ls_pow(x_ls, 4, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    s_v = ls_mul({3 * k_val + 2: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec)
    dy_v = ls_add(ls_mul({2: 1}, ls_pow(y_ls, 3, p3, wprec), p3, wprec), ls_pow(ck, 3, p3, wprec), p3, wprec)
    d1_v = ls_add(ls_pow(h_v, 3, p3, wprec), t_cfl3, p3, wprec)
    d2_v = ls_add(ls_pow(s_v, 3, p3, wprec), t_cfl3, p3, wprec)
    hym, hyp = ls_div(ls_mul({2: 1}, ls_pow(y_ls, 3, p3, wprec), p3, wprec), dy_v, p3, wprec), ls_div(ls_pow(ck, 3, p3, wprec), dy_v, p3, wprec)
    by1, by2 = ls_div(ls_mul(y_ls, ls_pow(ck, 2, p3, wprec), p3, wprec), dy_v, p3, wprec), ls_div(ls_mul(t, ls_mul(ls_pow(y_ls, 2, p3, wprec), ck, p3, wprec), p3, wprec), dy_v, p3, wprec)
    h1m, h1p, b1_1, b1_2 = ls_div(ls_pow(h_v, 3, p3, wprec), d1_v, p3, wprec), ls_div(t_cfl3, d1_v, p3, wprec), ls_div(ls_mul(h_v, ls_pow(cfl, 2, p3, wprec), p3, wprec), d1_v, p3, wprec), ls_div(ls_mul(ls_pow(h_v, 2, p3, wprec), cfl, p3, wprec), d1_v, p3, wprec)
    h2m, h2p, b2_1, b2_2 = ls_div(ls_pow(s_v, 3, p3, wprec), d2_v, p3, wprec), ls_div(t_cfl3, d2_v, p3, wprec), ls_div(ls_mul(s_v, ls_pow(cfl, 2, p3, wprec), p3, wprec), d2_v, p3, wprec), ls_div(ls_mul(ls_pow(s_v, 2, p3, wprec), cfl, p3, wprec), d2_v, p3, wprec)
    u1_v = ls_div(ls_mul(s_v, ls_pow(h_v, 2, p3, wprec), p3, wprec), d1_v, p3, wprec)
    e1_v = ls_inv(ls_add(ls_add(one, u1_v, p3, wprec), ls_add(ls_scale(ls_pow(u1_v, 2, p3, wprec), 2, p3), ls_pow(u1_v, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    w0, w_in = ls_pow(hym, 9, p3, wprec), ls_pow(hyp, 9, p3, wprec)
    w1_q, w2_q, w3_q = ls_pow(h1m, 3, p3, wprec), ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(h2m, 3, p3, wprec), p3, wprec), ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(h2p, 3, p3, wprec), p3, wprec)
    w1, w2, w3 = ls_mul(w_in, w1_q, p3, wprec), ls_mul(w_in, w2_q, p3, wprec), ls_mul(w_in, w3_q, p3, wprec)
    n0 = ls_mul(ls_mul({37 + 9 * k_val: 1}, ls_pow(d_ls, 9, p3, wprec), p3, wprec), ls_pow(by2, 9, p3, wprec), p3, wprec)
    d_h0 = ls_add(ls_add(ls_mul(ls_mul({2: 1}, x_ls, p3, wprec), ls_mul(ls_pow(hym, 2, p3, wprec), by2, p3, wprec), p3, wprec), ls_mul(ls_mul({2: 2}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_mul(hym, ls_pow(by2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({4: 1}, ls_pow(x_ls, 4, p3, wprec), p3, wprec), ls_pow(by2, 3, p3, wprec), p3, wprec), p3, wprec)
    h3_y3, s3_y3 = ls_add(ls_pow(hym, 3, p3, wprec), d_h0, p3, wprec), ls_mul(ls_mul({5: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_pow(by2, 3, p3, wprec), p3, wprec)
    e0 = ls_add(ls_add(ls_pow(d_h0, 3, p3, wprec), ls_add(ls_mul(s3_y3, ls_pow(h3_y3, 2, p3, wprec), p3, wprec), ls_add(ls_scale(ls_mul(ls_pow(s3_y3, 2, p3, wprec), h3_y3, p3, wprec), 2, p3), ls_pow(s3_y3, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_mul(ls_mul({8 + 3 * k_val: 1}, ls_pow(x_ls, 7, p3, wprec), p3, wprec), ls_mul(ls_pow(hym, 8, p3, wprec), by2, p3, wprec), p3, wprec), n0, p3, wprec), p3, wprec)
    w_in_as = ls_mul(ls_mul({1 + 3 * k_val: 1}, x_ls, p3, wprec), ls_mul(hyp, ls_pow(by1, 8, p3, wprec), p3, wprec), p3, wprec)
    n1 = ls_mul(ls_mul(t, w1, p3, wprec), ls_mul(ls_pow(b1_2, 3, p3, wprec), e1_v, p3, wprec), p3, wprec)
    e1 = ls_add(ls_add(ls_mul(w_in, ls_mul(ls_mul({1: 2}, ls_mul(ls_pow(h1m, 2, p3, wprec), ls_mul(b1_2, b1_1, p3, wprec), p3, wprec), p3, wprec), ls_add(ls_add(ls_mul(ls_add(ls_add(one, h1m, p3, wprec), ls_pow(h1m, 2, p3, wprec), p3, wprec), e1_v, p3, wprec), ls_mul(ls_add(one, h1m, p3, wprec), ls_mul(u1_v, e1_v, p3, wprec), p3, wprec), p3, wprec), ls_scale(ls_mul(ls_pow(u1_v, 2, p3, wprec), e1_v, p3, wprec), 2, p3), p3, wprec), p3, wprec), p3, wprec), n1, p3, wprec), ls_mul(ls_mul(w1_q, ls_mul(ls_pow(u1_v, 3, p3, wprec), e1_v, p3, wprec), p3, wprec), w_in_as, p3, wprec), p3, wprec)
    n2 = ls_mul(ls_mul(t, w2, p3, wprec), ls_pow(b2_2, 3, p3, wprec), p3, wprec)
    e2_cq = ls_add(ls_mul(ls_pow(h2m, 3, p3, wprec), ls_mul({3: 1}, ls_mul(ls_pow(b1_1, 3, p3, wprec), ls_pow(b2_2, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_mul({2: 1}, ls_mul(ls_mul(h1p, ls_pow(h2m, 4, p3, wprec), p3, wprec), ls_mul(ls_pow(b1_1, 2, p3, wprec), ls_pow(b2_2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul({1: 2}, ls_mul(ls_mul(ls_pow(h1p, 2, p3, wprec), ls_pow(h2m, 5, p3, wprec), p3, wprec), ls_mul(b1_1, b2_2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    e2 = ls_add(ls_add(ls_mul(w2, ls_sub(ls_pow(h2m, 3, p3, wprec), one, p3, wprec), p3, wprec), ls_mul(w_in, e2_cq, p3, wprec), p3, wprec), ls_add(ls_mul(ls_mul(w2_q, ls_pow(h2m, 3, p3, wprec), p3, wprec), w_in_as, p3, wprec), n2, p3, wprec), p3, wprec)
    n3 = w3
    e3 = ls_add(ls_mul(w_in, ls_mul({2: 1}, ls_add(ls_add(ls_mul(ls_pow(b1_1, 3, p3, wprec), ls_pow(h2p, 3, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(b1_1, 2, p3, wprec), h1p, p3, wprec), ls_mul(b2_1, ls_pow(h2p, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_scale(ls_mul(ls_mul(b1_1, ls_pow(h1p, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(b2_1, 2, p3, wprec), h2p, p3, wprec), p3, wprec), 2, p3), ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(b2_1, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({2: 1}, ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(b2_1, 3, p3, wprec), p3, wprec), p3, wprec), w_in_as, p3, wprec), p3, wprec)
    for nj, ej, wj in [(n0, e0, w0), (n1, e1, w1), (n2, e2, w2), (n3, e3, w3)]:
        assert ls_val(nj) is None or ls_val(nj) >= 0
        assert ls_val(ej) is None or ls_val(ej) >= 1
        assert ls_trim(ls_div(ls_mul(nj, f_val, p3, wprec), t_cfl3, p3, wprec), prec) == ls_trim(ls_add(wj, ej, p3, wprec), prec)
    n_tot = ls_add(ls_add(n0, n1, p3, prec + 12), ls_add(n2, n3, p3, prec + 12), p3, prec + 12)
    e_tot = ls_add(ls_add(e0, e1, p3, prec + 12), ls_add(e2, e3, p3, prec + 12), p3, prec + 12)
    assert ls_trim(ls_div(n_tot, ls_add(one, e_tot, p3, prec + 12), p3, prec + 6), prec) == ls_trim(ls_div(t_cfl3, f_val, p3, prec + 6), prec)
    return ls_val(f_val)


def blind_recover_boss_r30_a2(f_raw):
    p3 = 3
    t3, y3 = mp_var(0, 3), mp_var(2, 3)
    f_00 = mp_eval_at_zero(f_raw, [1, 2])
    m_rec = div_exact(mp_min_val_in(f_00, 0) - 1, 9)
    y8_c = mp_coeff_in(f_raw, 2, 8)
    k_rec = div_exact(mp_min_val_in(y8_c, 0) - 7, 4)
    p_top_rec = mp_mul(y8_c, mp_pow(y3, 8, 3, p3), p3)
    f_clean = mp_sub(mp_sub(f_raw, p_top_rec, p3), f_00, p3)

    def cbrt_mon(ex_x, ex_y):
        found = sorted([(et, c) for (et, ex, ey), c in f_clean.items() if ex == ex_x and ey == ex_y])
        et, c = found[0]
        return {(div_exact(et, 3), div_exact(ex_x, 3), 0): c}

    h_rec = mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_mul(cbrt_mon(3, 6), mp_pow(y3, 2, 3, p3), p3), p3), mp_add(mp_mul(cbrt_mon(6, 3), y3, p3), cbrt_mon(12, 0), p3), p3)
    q1, a0_p = mp_divmod_monic_var(f_clean, h_rec, 2, 3, p3)
    q2, a1_p = mp_divmod_monic_var(q1, h_rec, 2, 3, p3)
    a3_p, a2_p = mp_divmod_monic_var(q2, h_rec, 2, 3, p3)
    assert a3_p == mp_const(1, 3, p3)
    s_rec = a2_p
    c3_c = [0, 0, 0, 1]
    for jc, aj in [(2, a2_p), (1, a1_p), (0, a0_p)]:
        spw = mp_pow(s_rec, 3 - jc, 3, p3)
        c3_c[jc] = next(vc for vc in range(p3) if mp_scale(spw, vc, p3) == aj)
    assert up_ddf_degrees(c3_c, p3) == [3] and c3_c == [1, 2, 1, 1]
    f_rec = mp_add(mp_add(mp_add(mp_pow(h_rec, 3, 3, p3), mp_scale(mp_mul(s_rec, mp_pow(h_rec, 2, 3, p3), p3), c3_c[2], p3), p3), mp_add(mp_scale(mp_mul(mp_pow(s_rec, 2, 3, p3), h_rec, p3), c3_c[1], p3), mp_scale(mp_pow(s_rec, 3, 3, p3), c3_c[0], p3), p3), p3), mp_add(p_top_rec, mp_pow(t3, 9 * m_rec + 1, 3, p3), p3), p3)
    assert f_rec == f_raw
    return k_rec, m_rec, h_rec


def run_suite5_r30_bosses():
    ok = 0

    # --- 5A: Verbatim BOSS-R30-A1 (Formal-Rank-3 6-Leaf + 24 Live Laurent + 4 Blind Pairs + Rank-3 Lex) ---
    f_oy7, cross_w = verify_boss_r30_a1_formal_rank3()
    for kv, mv in [(1, 4), (2, 6)]:
        q2_x1 = ls_eval_mp_poly_y(mp_add(mp_add(mp_pow(mp_var(2, 3), 2, 3, 7), mp_mul(mp_mul(mp_pow(mp_var(0, 3), 2 * kv + 1, 3, 7), mp_var(1, 3), 7), mp_var(2, 3), 7), 7), mp_add(mp_mul(mp_pow(mp_var(0, 3), 4 * kv + 2, 3, 7), mp_pow(mp_var(1, 3), 2, 3, 7), 7), mp_mul(mp_pow(mp_var(0, 3), 4 * kv + 3, 3, 7), mp_pow(mp_var(1, 3), 3, 3, 7), 7), 7), 7), {0: 1}, 7, 80)
        q2_x3 = ls_eval_mp_poly_y(mp_add(mp_add(mp_pow(mp_var(2, 3), 2, 3, 7), mp_mul(mp_mul(mp_pow(mp_var(0, 3), 2 * kv + 1, 3, 7), mp_var(1, 3), 7), mp_var(2, 3), 7), 7), mp_add(mp_mul(mp_pow(mp_var(0, 3), 4 * kv + 2, 3, 7), mp_pow(mp_var(1, 3), 2, 3, 7), 7), mp_mul(mp_pow(mp_var(0, 3), 4 * kv + 3, 3, 7), mp_pow(mp_var(1, 3), 3, 3, 7), 7), 7), 7), {0: 3}, 7, 80)
        b1_x1, _ = ls_hensel_1d(q2_x1, {2 * kv + 1: 2}, 7, 80)
        b2_x1, _ = ls_hensel_1d(q2_x1, {2 * kv + 1: 4}, 7, 80)
        b1_x3, _ = ls_hensel_1d(q2_x3, {2 * kv + 1: 6}, 7, 80)
        pts_a1 = [({0: 1}, {0: 2}), ({0: 1}, {2 * kv - 1: 1}), ({0: 1}, {2 * kv: 3}), ({0: 1}, {2 * kv + 1: 1}), ({0: 1}, b1_x1), ({0: 1}, b2_x1), ({0: 3}, b1_x3), ({1: 1}, {2 * kv + 2: 1}), ({2: 2}, {2 * kv + 3: 5}), ({2 * mv: 1}, {}), ({}, {3 * mv + 2: 1}), ({}, {})]
        for xl, yl in pts_a1:
            eval_boss_r30_a1_6leaf_laurent(kv, mv, xl, yl, f_oy7, cross_w, 80)
    for kv, mv in [(1, 4), (1, 6), (2, 6), (2, 8)]:
        kr, mr = blind_recover_boss_r30_a1(build_boss_r30_a1_raw(kv, mv))
        assert kr == kv and mr == mv
    vt, _, vc = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vfl_a1 = lex_add(vt, lex_scale(vc, 2))
    for vx, vy, evf in [((0, 0, 0), (0, 1, 0), (0, 7, 0)), ((0, 0, 0), (0, 2, 0), (0, 14, 0)), ((0, 0, 0), (0, 2, 1), (0, 14, 4)), ((0, 0, 1), (0, 3, 0), (0, 14, 8)), ((1, 0, 0), (1, 0, 0), (2, 0, 1))]:
        vu3 = lex_min([lex_scale(vy, 3), (0, 6, 0)])
        vq2 = lex_min([lex_scale(vy, 2), lex_add((0, 2, 1), lex_add(vx, vy)), lex_add((0, 4, 2), lex_scale(vx, 2)), lex_add((0, 4, 3), lex_scale(vx, 3))])
        assert lex_min([lex_add(vu3, lex_scale(vq2, 2)), lex_add((0, 14, 6), lex_scale(vx, 4)), vfl_a1]) == evf
    assert (0, 14, 6) < vfl_a1
    ok = ok + 1

    # --- 5B: Verbatim BOSS-R30-A2 (Formal-Rank-3 4-Leaf + 26 Live Laurent + 4 Blind Pairs + Rank-3 Lex) ---
    verify_boss_r30_a2_formal_rank3()
    for kv, mv, prv in [(1, 5, 56), (2, 7, 74)]:
        f_raw = build_boss_r30_a2_concrete(kv, mv, 3)
        _, _, h_rec = blind_recover_boss_r30_a2(f_raw)
        h_1 = ls_eval_mp_poly_y(h_rec, {0: 1}, 3, prv + 20)
        shs = [ls_hensel_1d(h_1, {kv: sr} if sr != 0 else {}, 3, prv + 12)[0] for sr in [0, 1, 2]]
        pts_a2 = [({0: 1}, {0: 1}, 0), ({}, {0: 1}, 0), ({0: 1}, {}, 9 * kv + 3), ({0: 1}, {kv: 1}, 9 * kv + 3), ({0: 1}, shs[0], 9 * kv + 6), ({0: 1}, shs[1], 9 * kv + 6), ({0: 1}, shs[2], 9 * kv + 6), ({1: 1}, {kv + 1: 1}, 9 * kv + 12), ({2: 1}, {kv + 2: 1}, 9 * kv + 18), ({1: 1}, {kv + 3: 1}, 9 * kv + 12), ({mv: 1}, {}, min(9 * kv + 6 + 6 * mv, 9 * mv + 1)), ({2 * mv: 1}, {}, 9 * mv + 1), ({}, {}, 9 * mv + 1)]
        for xp, yp, ev in pts_a2:
            assert eval_boss_r30_a2_4leaf_laurent(kv, mv, xp, yp, prv) == ev
    for kv, mv in [(1, 5), (1, 7), (2, 7), (2, 9)]:
        f_raw = build_boss_r30_a2_concrete(kv, mv, 3)
        kr, mr, h_rec = blind_recover_boss_r30_a2(f_raw)
        assert kr == kv and mr == mv
        for xu in [1, 2]:
            hx = ls_eval_mp_poly_y(h_rec, {0: xu}, 3, 9 * mv + 20)
            fx = ls_eval_mp_poly_y(f_raw, {0: xu}, 3, 9 * mv + 20)
            for sr in [0, 1, 2]:
                ay, vhy = ls_hensel_1d(hx, {kv: sr} if sr != 0 else {}, 3, 3 * kv + 12)
                assert vhy is None or vhy >= 3 * kv + 12
                for zu in [0, 1, 2]:
                    assert ls_val(ls_eval_univar(fx, ls_add(ay, {kv + 2: zu} if zu != 0 else {}, 3, 9 * kv + 10), 3, 9 * kv + 10)) == 9 * kv + 6
        f_unb = ls_eval_mp_poly_y(f_raw, {-(kv + 1): 1}, 3, 32)
        f_uz = [{e + 27 * kv - 3 * kv * ju: c for e, c in f_unb[ju].items() if e + 27 * kv - 3 * kv * ju < 28} for ju in range(len(f_unb))]
        zu, vfu = ls_hensel_1d(f_uz, {0: 2}, 3, 24)
        assert zu.get(0, 0) == 2 and (vfu is None or vfu >= 24)
    # Formal Rank-3 lex valuation profile on BOSS-R30-A2:
    vfl_a2 = (9, 18, 28)
    for u_l, y_l, vh_ov, exp_l in [((0, 0, 0), (0, 0, 0), None, (0, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 3, 2), (0, 9, 6)), ((0, 0, 1), (0, 1, 3), (0, 3, 9), (0, 9, 12)), ((1, 0, 0), (1, 2, 0), (3, 6, 0), (6, 9, 6)), ((2, 0, 0), (4, 0, 0), (12, 0, 0), vfl_a2)]:
        vs_l = lex_add((0, 3, 2), lex_scale(u_l, 2))
        vh_l = vh_ov if vh_ov is not None else lex_min([lex_scale(y_l, 3), lex_add((0, 1, 1), lex_add(u_l, lex_scale(y_l, 2))), lex_add((0, 2, 0), lex_add(lex_scale(u_l, 2), y_l)), lex_add((0, 3, 1), lex_scale(u_l, 4))])
        vp_l = lex_scale(lex_min([vh_l, vs_l]), 3)
        vtop_l = lex_add((0, 4, 7), lex_add(lex_scale(u_l, 7), lex_scale(y_l, 8)))
        assert vtop_l > lex_min([vp_l, vfl_a2]) and lex_min([vp_l, vfl_a2]) == exp_l
    ok = ok + 1

    return ok


# ============================================================================
# Section 6: Suite 6 — Verbatim Round-31 Formal-Rank-3 Boss Knockouts
#            (BOSS-R31-A1, BOSS-R31-A2, & BOSS-R31-A3 — ZERO Stripped Checks!)
# ============================================================================


def build_boss_r31_a1_raw(k, m):
    p = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    b, c = mp_pow(t3, k, 3, p), mp_pow(t3, m, 3, p)
    b3, b4, b5, b10 = mp_pow(b, 3, 3, p), mp_pow(b, 4, 3, p), mp_pow(b, 5, 3, p), mp_pow(b, 10, 3, p)
    q5 = mp_add(mp_pow(y3, 5, 3, p), mp_add(mp_mul(mp_mul(t3, b, p), mp_mul(x3, mp_pow(y3, 4, 3, p), p), p), mp_add(mp_mul(b3, mp_mul(mp_pow(x3, 3, 3, p), mp_pow(y3, 2, 3, p), p), p), mp_add(mp_scale(mp_mul(b4, mp_mul(mp_pow(x3, 4, 3, p), y3, p), p), 2, p), mp_add(mp_mul(b5, mp_pow(x3, 5, 3, p), p), mp_mul(mp_mul(t3, b5, p), mp_pow(x3, 4, 3, p), p), p), p), p), p), p)
    r0 = mp_add(mp_const(1, 3, p), mp_mul(t3, mp_add(mp_pow(y3, 2, 3, p), mp_mul(x3, y3, p), p), p), p)
    t2_t = mp_scale(mp_mul(mp_mul(mp_pow(t3, 2, 3, p), b10, p), mp_mul(mp_pow(x3, 8, 3, p), r0, p), p), 2, p)
    pcross = mp_mul(mp_mul(mp_pow(t3, k + 2, 3, p), c, p), mp_mul(mp_mul(x3, mp_pow(y3, 4, 3, p), p), q5, p), p)
    ptop = mp_mul(mp_pow(t3, 5 * k + 8, 3, p), mp_mul(mp_pow(x3, 6, 3, p), mp_pow(y3, 9, 3, p), p), p)
    t3_t = mp_scale(mp_mul(t3, mp_pow(c, 2, 3, p), p), 2, p)
    return mp_add(mp_pow(q5, 2, 3, p), mp_add(t2_t, mp_add(pcross, mp_add(ptop, t3_t, p), p), p), p), q5


def build_boss_r31_a1_formal_rank3_cert():
    p = 5
    nv = 5
    t, b, d, x, y = [mp_var(i, nv) for i in range(nv)]
    one_mp = mp_const(1, nv, p)
    one = frf_from_mp(one_mp)
    b3, b4, b5 = mp_pow(b, 3, nv, p), mp_pow(b, 4, nv, p), mp_pow(b, 5, nv, p)
    bx = mp_mul(b, x, p)
    sx = mp_mul(mp_mul(t, b5, p), mp_pow(x, 4, nv, p), p)
    c_rel = mp_mul(mp_pow(t, 9, nv, p), d, p)
    c = mp_mul(mp_mul(t, b5, p), c_rel, p)
    two_t_c2 = mp_scale(mp_mul(t, mp_pow(c, 2, nv, p), p), 2, p)
    q5 = mp_add(mp_pow(y, 5, nv, p), mp_add(mp_mul(mp_mul(t, bx, p), mp_pow(y, 4, nv, p), p), mp_add(mp_mul(b3, mp_mul(mp_pow(x, 3, nv, p), mp_pow(y, 2, nv, p), p), p), mp_add(mp_scale(mp_mul(b4, mp_mul(mp_pow(x, 4, nv, p), y, p), p), 2, p), mp_add(mp_mul(b5, mp_pow(x, 5, nv, p), p), sx, p), p), p), p), p)
    r0_tail = mp_add(mp_pow(y, 2, nv, p), mp_mul(x, y, p), p)
    r0 = mp_add(one_mp, mp_mul(t, r0_tail, p), p)
    p_cross = mp_mul(mp_mul(mp_mul(mp_pow(t, 2, nv, p), b, p), c, p), mp_mul(mp_mul(x, mp_pow(y, 4, nv, p), p), q5, p), p)
    p_top = mp_mul(mp_mul(mp_pow(t, 8, nv, p), b5, p), mp_mul(mp_pow(x, 6, nv, p), mp_pow(y, 9, nv, p), p), p)
    f_main = mp_add(mp_pow(q5, 2, nv, p), mp_add(mp_scale(mp_mul(mp_pow(sx, 2, nv, p), r0, p), 2, p), mp_add(p_cross, two_t_c2, p), p), p)
    f_5 = mp_add(f_main, p_top, p)
    reg = {}
    sw1 = frf_make_c4("D1", mp_pow(x, 4, nv, p), c_rel, t, reg, nv, p)
    sw2 = frf_make_c4("D2", q5, c, t, reg, nv, p)
    sx5, q5_5, c5 = mp_pow(sx, 5, nv, p), mp_pow(q5, 5, nv, p), mp_pow(c, 5, nv, p)
    d3 = mp_add(sx5, mp_add(mp_mul(t, q5_5, p), mp_mul(mp_pow(t, 2, nv, p), c5, p), p), p)
    reg["D3"] = d3
    h3_0, h3_1, h3_2 = (sx5, {"D3": 1}), (mp_mul(t, q5_5, p), {"D3": 1}), (mp_mul(mp_pow(t, 2, nv, p), c5, p), {"D3": 1})
    u3, v3 = (mp_mul(q5, mp_pow(sx, 4, nv, p), p), {"D3": 1}), (mp_mul(sx, mp_pow(q5, 4, nv, p), p), {"D3": 1})
    reg["K_quad"] = mp_add(mp_pow(mp_mul(q5, mp_pow(sx, 4, nv, p), p), 2, nv, p), mp_scale(mp_pow(d3, 2, nv, p), 2, p), p)
    e_quad = (mp_pow(d3, 2, nv, p), {"K_quad": 1})
    bx5, y5 = mp_pow(bx, 5, nv, p), mp_pow(y, 5, nv, p)
    d4 = mp_add(bx5, mp_add(mp_mul(t, y5, p), mp_mul(mp_pow(t, 2, nv, p), c5, p), p), p)
    reg["D4"] = d4
    h4_0, h4_1, h4_2 = (bx5, {"D4": 1}), (mp_mul(t, y5, p), {"D4": 1}), (mp_mul(mp_pow(t, 2, nv, p), c5, p), {"D4": 1})
    theta4 = (mp_mul(bx, mp_pow(y, 4, nv, p), p), {"D4": 1})
    bxy4, ty5 = mp_mul(bx, mp_pow(y, 4, nv, p), p), mp_mul(t, y5, p)
    reg["K_U1"] = mp_add(mp_pow(d4, 5, nv, p), mp_add(mp_mul(mp_pow(t, 2, nv, p), mp_mul(bxy4, mp_pow(ty5, 4, nv, p), p), p), mp_add(mp_mul(mp_pow(t, 3, nv, p), mp_mul(mp_pow(bxy4, 3, nv, p), mp_pow(ty5, 2, nv, p), p), p), mp_add(mp_scale(mp_mul(mp_pow(t, 4, nv, p), mp_mul(mp_pow(bxy4, 4, nv, p), ty5, p), p), 2, p), mp_mul(mp_pow(t, 5, nv, p), mp_pow(bxy4, 5, nv, p), p), p), p), p), p)
    g_u1_inv = (mp_pow(d4, 5, nv, p), {"K_U1": 1})
    for dn in ["D1", "D2", "D3", "D4", "K_quad", "K_U1"]:
        assert mp_eval_at_zero(reg[dn], [3, 4]) != {}, dn
    h1m, h1p, b1m, b1p = sw1["Hm"], sw1["Hp"], sw1["Bm"][1], sw1["Bp"][1]
    h2m, h2p, b2m, b2p = sw2["Hm"], sw2["Hp"], sw2["Bm"][1], sw2["Bp"][1]
    g1m, g1p = frf_add(one, frf_scale(h1p, 2, p), reg, p), frf_sub(frf_from_mp(mp_const(3, nv, p)), frf_scale(h1p, 2, p), reg, p)
    s1_m, s1_p = frf_mul(frf_pow(h1m, 2, nv, p), g1m, p), frf_mul(frf_pow(h1p, 2, nv, p), g1p, p)
    h3_02 = frf_add(h3_0, h3_2, reg, p)
    g3_02, g3_1 = frf_add(one, frf_scale(h3_1, 2, p), reg, p), frf_sub(frf_from_mp(mp_const(3, nv, p)), frf_scale(h3_1, 2, p), reg, p)
    s3_02, s3_1 = frf_mul(frf_pow(h3_02, 2, nv, p), g3_02, p), frf_mul(frf_pow(h3_1, 2, nv, p), g3_1, p)
    g2m, g2p = frf_add(one, frf_scale(h2p, 2, p), reg, p), frf_sub(frf_from_mp(mp_const(3, nv, p)), frf_scale(h2p, 2, p), reg, p)
    s2_m, s2_p = frf_mul(frf_pow(h2m, 2, nv, p), g2m, p), frf_mul(frf_pow(h2p, 2, nv, p), g2p, p)
    w1, w2, w3, w4 = frf_mul(s1_m, s3_02, p), frf_mul(s1_m, s3_1, p), frf_mul(s1_p, s2_m, p), frf_mul(s1_p, s2_p, p)
    assert frf_eq(frf_add(frf_add(w1, w2, reg, p), frf_add(w3, w4, reg, p), reg, p), one, reg, p)
    a4 = frf_add(h4_0, h4_2, reg, p)
    o2a4 = frf_add(one, frf_scale(a4, 2, p), reg, p)
    h41p = [one]
    for _ in range(10):
        h41p.append(frf_mul(h41p[-1], h4_1, p))
    p5_h41 = frf_add(frf_add(one, h41p[1], reg, p), frf_add(frf_add(h41p[2], h41p[3], reg, p), h41p[4], reg, p), reg, p)
    gu1_2 = frf_pow(g_u1_inv, 2, nv, p)
    wh41 = frf_mul(h41p[1], o2a4, p)
    alpha_a2 = frf_add(frf_add(one, frf_scale(h41p[1], 2, p), reg, p), frf_mul(frf_mul(h41p[2], o2a4, p), frf_mul(gu1_2, frf_pow(p5_h41, 2, nv, p), p), p), reg, p)
    alpha_qs2 = frf_mul(frf_mul(wh41, gu1_2, p), frf_mul(h41p[10], frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 8, nv, p), b4, p), mp_pow(x, 5, nv, p), p)), theta4, p), p), p)
    mid_b = frf_scale(frf_mul(frf_mul(wh41, gu1_2, p), frf_mul(h41p[5], p5_h41, p), p), 2, p)
    alpha_qss = frf_mul(mid_b, frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 6, nv, p), b4, p), mp_pow(x, 6, nv, p), p)), frf_mul(theta4, h41p[1], p), p), p)
    alpha_qsc = frf_mul(mid_b, frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 9, nv, p), b4, p), mp_mul(mp_pow(x, 5, nv, p), mp_pow(c, 4, nv, p), p), p)), frf_mul(theta4, h41p[1], p), p), p)
    qs_d, ptop_rf, t_rf = frf_from_mp(mp_sub(q5, sx, p)), frf_from_mp(p_top), frf_from_mp(t)
    assert frf_eq(ptop_rf, frf_add(frf_mul(frf_mul(alpha_a2, frf_pow(a4, 2, nv, p), p), ptop_rf, p), frf_mul(t_rf, frf_add(frf_mul(alpha_qs2, frf_pow(qs_d, 2, nv, p), p), frf_add(frf_mul(alpha_qss, frf_mul(qs_d, frf_from_mp(sx), p), p), frf_mul(alpha_qsc, frf_mul(qs_d, frf_from_mp(c), p), p), reg, p), reg, p), p), reg, p), reg, p)
    h41_th4 = frf_mul(h41p[1], theta4, p)
    ptop_h40 = frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 4, nv, p), b4, p), mp_pow(x, 7, nv, p), p)), h41_th4, p)
    h1m2_pt = frf_mul(frf_pow(frf_add(h1m, frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 6, nv, p), mp_pow(b, 20, nv, p), p), mp_pow(x, 15, nv, p), p)), h1p, p), reg, p), 2, nv, p), ptop_h40, p)
    h1p2_pt = frf_add(frf_mul(frf_scale(frf_mul(t_rf, frf_pow(b1p, 2, nv, p), p), 3, p), ptop_h40, p), frf_mul(frf_pow(h1p, 2, nv, p), frf_add(frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 7, nv, p), mp_pow(b, 9, nv, p), p), mp_mul(mp_pow(x, 10, nv, p), mp_pow(c, 3, nv, p), p), p)), h41_th4, p), frf_mul(frf_from_mp(mp_scale(mp_mul(mp_mul(mp_pow(t, 9, nv, p), b4, p), mp_mul(mp_pow(x, 5, nv, p), mp_pow(c, 8, nv, p), p), p), 3, p)), h41_th4, p), reg, p), p), reg, p)
    a4sq_pt, qsd2, qsdsx, qsdc = frf_mul(frf_pow(a4, 2, nv, p), ptop_rf, p), frf_pow(qs_d, 2, nv, p), frf_mul(qs_d, frf_from_mp(sx), p), frf_mul(qs_d, frf_from_mp(c), p)
    ttc2_rf, tt2c2_rf, fm_rf = frf_from_mp(two_t_c2), frf_mul(t_rf, frf_from_mp(two_t_c2), p), frf_from_mp(f_main)
    # Leaf 1:
    n1 = frf_mul(frf_from_mp(mp_scale(t, 2, p)), frf_mul(frf_pow(b1m, 2, nv, p), frf_mul(g1m, frf_mul(s3_02, e_quad, p), p), p), p)
    h1_t = frf_add(h1m, frf_mul(t_rf, h1p, p), reg, p)
    b3_23 = (mp_mul(mp_pow(q5, 2, nv, p), mp_pow(sx, 3, nv, p), p), {"D3": 1})
    e1_m = frf_add(frf_add(frf_mul(frf_mul(e_quad, frf_mul(g1m, g3_02, p), p), frf_mul(frf_sub(frf_from_mp(mp_const(2, nv, p)), frf_add(h3_1, h3_2, reg, p), reg, p), frf_add(frf_mul(frf_pow(h1_t, 2, nv, p), frf_mul(frf_mul(u3, v3, p), b3_23, p), p), frf_mul(frf_mul(h1_t, frf_mul(h1p, h3_02, p), p), frf_pow(u3, 2, nv, p), p), reg, p), p), p), frf_scale(frf_mul(frf_mul(e_quad, w1, p), frf_from_mp(r0_tail), p), 2, p), reg, p), frf_add(frf_scale(frf_mul(frf_mul(e_quad, frf_mul(g1m, s3_02, p), p), frf_pow(b1m, 2, nv, p), p), 2, p), frf_mul(e_quad, frf_mul(frf_from_mp(mp_mul(mp_mul(t, b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)), frf_mul(frf_mul(g1m, g3_02, p), frf_mul(frf_mul(b1m, h3_02, p), frf_mul(h1_t, u3, p), p), p), p), p), reg, p), reg, p)
    l1_qs = frf_sub(frf_mul(h1_t, u3, p), frf_mul(h1m, h3_02, p), reg, p)
    l1_f = frf_mul(e_quad, frf_mul(g1m, g3_02, p), p)
    r1 = [frf_mul(frf_mul(e_quad, frf_mul(g1m, s3_02, p), p), h1m2_pt, p), frf_mul(l1_f, frf_pow(l1_qs, 2, nv, p), p), frf_mul(l1_f, frf_mul(l1_qs, frf_mul(h1m, h3_02, p), p), p), frf_mul(l1_f, frf_mul(l1_qs, frf_mul(b1m, h3_02, p), p), p)]
    # Leaf 2:
    b1m_v3 = frf_mul(b1m, v3, p)
    n2 = frf_mul(frf_from_mp(mp_scale(mp_pow(t, 3, nv, p), 2, p)), frf_mul(frf_mul(g1m, g3_1, p), frf_pow(b1m_v3, 2, nv, p), p), p)
    e2_m = frf_add(frf_add(frf_scale(frf_mul(t_rf, frf_mul(s1_m, frf_mul(g3_1, frf_mul(frf_pow(v3, 2, nv, p), frf_from_mp(r0), p), p), p), p), 2, p), frf_scale(frf_mul(frf_from_mp(mp_pow(t, 2, nv, p)), frf_mul(frf_mul(g1m, g3_1, p), frf_pow(b1m_v3, 2, nv, p), p), p), 2, p), reg, p), frf_mul(frf_from_mp(mp_mul(mp_mul(mp_pow(t, 2, nv, p), b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)), frf_mul(frf_mul(g1m, g3_1, p), frf_mul(frf_mul(h1m, h3_1, p), b1m_v3, p), p), p), reg, p)
    l2_sx = frf_mul(t_rf, frf_mul(h1m, v3, p), p)
    l2_qs = frf_sub(frf_mul(h1m, h3_1, p), l2_sx, reg, p)
    l2_f = frf_mul(g1m, g3_1, p)
    r2 = [frf_mul(frf_from_mp(mp_pow(t, 2, nv, p)), frf_mul(l2_f, frf_mul(frf_pow(v3, 2, nv, p), h1m2_pt, p), p), p), frf_mul(l2_f, frf_pow(l2_qs, 2, nv, p), p), frf_mul(l2_f, frf_mul(l2_qs, l2_sx, p), p), frf_mul(l2_f, frf_mul(l2_qs, frf_mul(t_rf, b1m_v3, p), p), p)]
    # Leaf 3:
    n3 = frf_mul(frf_from_mp(mp_scale(t, 2, p)), frf_mul(s1_p, frf_mul(g2m, frf_pow(b2m, 2, nv, p), p), p), p)
    b1p_b2m = frf_mul(b1p, b2m, p)
    e3_m = frf_add(frf_add(frf_scale(frf_mul(t_rf, frf_mul(frf_mul(g1p, g2m, p), frf_mul(frf_pow(b1p_b2m, 2, nv, p), frf_from_mp(r0), p), p), p), 2, p), frf_scale(frf_mul(s1_p, frf_mul(g2m, frf_pow(b2m, 2, nv, p), p), p), 2, p), reg, p), frf_mul(frf_from_mp(mp_mul(mp_mul(t, b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)), frf_mul(s1_p, frf_mul(g2m, frf_mul(h2m, b2m, p), p), p), p), reg, p)
    l3_sx = frf_mul(t_rf, b1p_b2m, p)
    l3_qs = frf_sub(frf_mul(h1p, h2m, p), l3_sx, reg, p)
    l3_f = frf_mul(g1p, g2m, p)
    r3 = [frf_scale(frf_mul(t_rf, frf_mul(l3_f, frf_mul(frf_pow(b2m, 2, nv, p), h1p2_pt, p), p), p), 2, p), frf_mul(l3_f, frf_pow(l3_qs, 2, nv, p), p), frf_mul(l3_f, frf_mul(l3_qs, l3_sx, p), p), frf_mul(l3_f, frf_mul(l3_qs, frf_mul(h1p, b2m, p), p), p)]
    # Leaf 4:
    n4 = w4
    e4_m = frf_add(frf_add(frf_scale(frf_mul(s1_p, frf_mul(g2p, frf_pow(b2p, 2, nv, p), p), p), 3, p), frf_mul(g1p, frf_mul(s2_p, frf_mul(frf_pow(b1p, 2, nv, p), frf_from_mp(r0), p), p), p), reg, p), frf_scale(frf_mul(frf_from_mp(mp_mul(mp_mul(t, b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)), frf_mul(s1_p, frf_mul(g2p, frf_mul(h2p, b2p, p), p), p), p), 3, p), reg, p)
    l4_sx = frf_mul(h2p, b1p, p)
    l4_qs = frf_sub(frf_mul(h1p, b2p, p), l4_sx, reg, p)
    l4_f = frf_scale(frf_mul(g1p, g2p, p), 3, p)
    r4 = [frf_mul(frf_mul(g1p, s2_p, p), h1p2_pt, p), frf_mul(t_rf, frf_mul(l4_f, frf_pow(l4_qs, 2, nv, p), p), p), frf_mul(t_rf, frf_mul(l4_f, frf_mul(l4_qs, l4_sx, p), p), p), frf_mul(l4_f, frf_mul(l4_qs, frf_mul(h1p, h2p, p), p), p)]
    for nj, wj, emj, rj in [(n1, w1, e1_m, r1), (n2, w2, e2_m, r2), (n3, w3, e3_m, r3), (n4, w4, e4_m, r4)]:
        assert frf_eq(frf_mul(nj, fm_rf, p), frf_mul(ttc2_rf, frf_add(wj, frf_mul(t_rf, emj, p), reg, p), p), reg, p)
        assert frf_eq(frf_mul(nj, a4sq_pt, p), frf_mul(tt2c2_rf, rj[0], p), reg, p)
        assert frf_eq(frf_mul(nj, qsd2, p), frf_mul(ttc2_rf, rj[1], p), reg, p)
        assert frf_eq(frf_mul(nj, qsdsx, p), frf_mul(ttc2_rf, rj[2], p), reg, p)
        assert frf_eq(frf_mul(nj, qsdc, p), frf_mul(ttc2_rf, rj[3], p), reg, p)
    # Subtree A + Subtree B combined 5-var rf_eqs!
    assert frf_eq(frf_mul(frf_add(n1, n2, reg, p), fm_rf, p), frf_mul(ttc2_rf, frf_add(s1_m, frf_mul(t_rf, frf_add(e1_m, e2_m, reg, p), p), reg, p), p), reg, p)
    assert frf_eq(frf_mul(frf_add(n3, n4, reg, p), fm_rf, p), frf_mul(ttc2_rf, frf_add(s1_p, frf_mul(t_rf, frf_add(e3_m, e4_m, reg, p), p), reg, p), p), reg, p)
    assert up_ddf_degrees([2, 0, 1], p) == [2]
    return {"F": f_5, "two_t_c2": two_t_c2, "reg": reg, "W": [w1, w2, w3, w4], "N": [n1, n2, n3, n4], "E_main": [e1_m, e2_m, e3_m, e4_m], "R_bridges": [r1, r2, r3, r4], "alphas": [alpha_a2, alpha_qs2, alpha_qss, alpha_qsc]}


def lift_boss_r31_a1_sheet(k, x0_int, prec):
    p = 5
    w_st, _ = ls_hensel_1d([{0: 1, 1: inv_p(x0_int, p)}, {0: 2}, {0: 1}, {}, {1: 1}, {0: 1}], {0: 1}, p, prec)
    return ls_mul({k: x0_int}, w_st, p, prec + k)


def verify_boss_r31_a1_full():
    p = 5
    cert = build_boss_r31_a1_formal_rank3_cert()
    reg, w_l, n_l, em_l, rb_l, al_l, f_5 = cert["reg"], cert["W"], cert["N"], cert["E_main"], cert["R_bridges"], cert["alphas"], cert["F"]
    t_ls = {1: 1}
    # 56 per-leaf live Laurent cross-evals across ALL 4 pairs + 3 arbitrary-unit points = 59 points!
    for k, m in [(1, 15), (1, 17), (2, 20), (2, 22)]:
        b_ls, d_ls, c_ls = {k: 1}, {m - 5 * k - 10: 1}, {m: 1}
        f_raw, q5_tr = build_boss_r31_a1_raw(k, m)
        pt_rel = max(95, 5 * m + 41 - 25 * k)
        y_shs = [lift_boss_r31_a1_sheet(k, x0, pt_rel + 10) for x0 in [1, 2, 3, 4]]
        q_bnd = divmod_nonneg(m - 5 * k - 1, 4)[0]
        aprec, cprec = 2 * m + 55, 2 * m + 28
        pts = [({0: 1}, y_shs[0], 0, 10 * k + 2), ({0: 2}, y_shs[1], 0, 10 * k + 2), ({0: 3}, y_shs[2], 0, 10 * k + 2), ({0: 4}, y_shs[3], 0, 10 * k + 2), ({0: 1}, {k: 1, k + 1: 1}, 0, 10 * k + 2), ({1: 1}, {k + 1: 1}, 0, 10 * k + 10), ({2: 1}, {k + 2: 1}, 0, 10 * k + 18), ({q_bnd: 1}, {k + q_bnd + 1: 1}, 0, 10 * k + 2 + 8 * q_bnd), ({0: 1}, {0: 1}, 1, 0), ({0: 1}, {k: 2}, 1, 10 * k), ({}, {0: 1}, 2, 0), ({m: 1}, {k + 2: 1}, 2, 10 * (k + 2)), ({}, {}, 3, 2 * m + 1), (c_ls, c_ls, 3, 2 * m + 1)]
        hits = [0, 0, 0, 0]
        for xl, yl, exp_l, exp_vf in pts:
            vals5 = [t_ls, b_ls, d_ls, xl, yl]
            fv_r = ls_eval_mp(f_raw, [t_ls, xl, yl], p, aprec)
            assert fv_r == ls_eval_mp(f_5, vals5, p, aprec) and ls_val(fv_r) == exp_vf
            dc, pc = {}, {}
            for dn in ["D1", "D2", "D3", "D4", "K_quad", "K_U1"]:
                dc[dn] = ls_eval_mp_rel(reg[dn], vals5, p, pt_rel, pc)
                assert ls_val(dc[dn]) is not None
            alv = [ls_eval_frf(ar, reg, vals5, p, pt_rel, dc, pc) for ar in al_l]
            w_s, n_s, e_s = {}, {}, {}
            for li in range(4):
                wv = ls_eval_frf(w_l[li], reg, vals5, p, pt_rel, dc, pc)
                w_s = ls_add(w_s, wv, p, pt_rel)
                if li == exp_l:
                    assert wv.get(0, 0) == 1 and ls_val(wv) == 0
                else:
                    assert ls_val(wv) is None or ls_val(wv) >= 1
                nj = ls_eval_frf(n_l[li], reg, vals5, p, pt_rel, dc, pc)
                ej = ls_eval_frf(em_l[li], reg, vals5, p, pt_rel, dc, pc)
                assert (ls_val(nj) is None or ls_val(nj) >= 0) and (ls_val(ej) is None or ls_val(ej) >= 0)
                for ri in range(4):
                    rj = ls_eval_frf(rb_l[li][ri], reg, vals5, p, pt_rel, dc, pc)
                    assert ls_val(rj) is None or ls_val(rj) >= 0
                    ej = ls_add(ej, ls_mul_rel(alv[ri], rj, p, pt_rel), p, pt_rel)
                assert ls_trim(ls_mul(nj, fv_r, p, cprec), cprec) == ls_trim(ls_mul({2 * m + 1: 2}, ls_add(wv, ls_mul(t_ls, ej, p, pt_rel), p, pt_rel), p, cprec), cprec)
                n_s, e_s = ls_add(n_s, nj, p, pt_rel), ls_add(e_s, ej, p, pt_rel)
            assert ls_sub(w_s, {0: 1}, p, 35) == {}
            assert ls_trim(ls_mul(n_s, fv_r, p, cprec), cprec) == ls_trim(ls_mul({2 * m + 1: 2}, ls_add({0: 1}, ls_mul(t_ls, e_s, p, pt_rel), p, pt_rel), p, cprec), cprec)
            hits[exp_l] = hits[exp_l] + 1
        assert all(h > 0 for h in hits)
        # 100% blind recovery + X-Newton (5, 4) + mod-t DDF [1, 4] + live unbounded root!
        m_rec = div_exact(mp_min_val_in(mp_eval_at_zero(f_raw, [1, 2]), 0) - 1, 2)
        k_rec = mp_min_val_in(mp_coeff_in(f_raw, 2, 9), 0) - 1
        assert k_rec == k and m_rec == m
        inv2 = inv_p(2, p)
        qc = [{} for _ in range(6)]
        qc[5] = mp_const(1, 3, p)
        j = 4
        while j >= 0:
            cr = {}
            for a_i in range(j + 1, 5):
                bi = 5 + j - a_i
                if j < bi <= 4:
                    cr = mp_add(cr, mp_mul(qc[a_i], qc[bi], p), p)
            qc[j] = {ex: mod_p(cf * inv2, p) for ex, cf in mp_sub(mp_coeff_in(f_raw, 2, 5 + j), cr, p).items() if ex[0] < 5 * k_rec + 2}
            j = j - 1
        q5_rec = {}
        for ji in range(6):
            q5_rec = mp_add(q5_rec, mp_mul(qc[ji], mp_pow(mp_var(2, 3), ji, 3, p), p), p)
        assert q5_rec == q5_tr and up_ddf_degrees([qc[ji].get(((5 - ji) * k_rec, 5 - ji, 0), 0) for ji in range(6)], p) == [1, 4]
        # Live unbounded root (t^{-(k+2)}, 4 t^{-(k+4)} + ...)
        cz_u = [{} for _ in range(11)]
        for (et, exd, eyd), cf in f_raw.items():
            nt = et - (k + 2) * exd - (k + 4) * eyd + 10 * (k + 4)
            assert nt >= 0
            if nt < 70:
                cz_u[eyd][nt] = mod_p(cz_u[eyd].get(nt, 0) + cf, p)
                if cz_u[eyd][nt] == 0:
                    cz_u[eyd].pop(nt, None)
        zu, _ = ls_hensel_1d(cz_u, {0: 4}, p, 70)
        v_unb = ls_val(ls_eval_mp(f_raw, [t_ls, {-(k + 2): 1}, ls_mul({-(k + 4): 1}, zu, p, 70 - (k + 4))], p, 200))
        assert zu.get(0, 0) == 4 and (v_unb is None or v_unb >= 70 - 10 * (k + 4) - 2)
    # 3 arbitrary-unit stress points:
    b_un, d_un = {1: 2, 2: 3}, {0: 4, 1: 1}
    for ux, uy, uel in [({0: 1}, {0: 1}, 1), ({0: 1}, b_un, 0), ({}, {}, 3)]:
        uv = [t_ls, b_un, d_un, ux, uy]
        udc, upc = {}, {}
        for dn in ["D1", "D2", "D3", "D4", "K_quad", "K_U1"]:
            udc[dn] = ls_eval_mp_rel(reg[dn], uv, p, 95, upc)
        ufv, uc2 = ls_eval_mp_rel(f_5, uv, p, 95, upc), ls_eval_mp_rel(cert["two_t_c2"], uv, p, 95, upc)
        ual = [ls_eval_frf(ar, reg, uv, p, 95, udc, upc) for ar in al_l]
        un_t, ue_t = {}, {}
        for li in range(4):
            wv = ls_eval_frf(w_l[li], reg, uv, p, 95, udc, upc)
            if li == uel:
                assert wv.get(0, 0) == 1 and ls_val(wv) == 0
            nj = ls_eval_frf(n_l[li], reg, uv, p, 95, udc, upc)
            ej = ls_eval_frf(em_l[li], reg, uv, p, 95, udc, upc)
            for ri in range(4):
                ej = ls_add(ej, ls_mul_rel(ual[ri], ls_eval_frf(rb_l[li][ri], reg, uv, p, 95, udc, upc), p, 95), p, 95)
            un_t, ue_t = ls_add(un_t, nj, p, 95), ls_add(ue_t, ej, p, 95)
        assert ls_trim(ls_mul(un_t, ufv, p, 60), 60) == ls_trim(ls_mul(uc2, ls_add({0: 1}, ls_mul(t_ls, ue_t, p, 95), p, 95), p, 60), 60)
    # Formal Rank-3 lex valuation profile on BOSS-R31-A1:
    v_fl = (2, 10, 21)
    for vx, vy, vq5 in [((0, 0, 0), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 5, 0)), ((0, 0, 0), (0, 1, 0), (5, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 5, 1)), ((0, 0, 1), (0, 1, 1), (0, 5, 5)), ((0, 1, 0), (0, 2, 0), (0, 10, 0)), ((1, 5, 10), (1, 5, 10), (5, 25, 50))]:
        vc_m = lex_min([lex_scale(vq5, 2), lex_scale(lex_add((0, 5, 1), lex_scale(vx, 4)), 2), v_fl])
        assert vc_m < lex_add((1, 6, 12), lex_add(vx, lex_add(lex_scale(vy, 4), vq5)))
        assert vc_m < lex_add((0, 5, 8), lex_add(lex_scale(vx, 6), lex_scale(vy, 9)))


def build_boss_r31_a2_formal(p3):
    t, b, d, x, y = [mp_var(i, 5) for i in range(5)]
    s_p = mp_mul(mp_pow(b, 3, 5, p3), mp_pow(x, 2, 5, p3), p3)
    q3_p = mp_add(mp_add(mp_pow(y, 3, 5, p3), mp_mul(b, mp_mul(x, mp_pow(y, 2, 5, p3), p3), p3), p3), mp_add(mp_mul(mp_pow(b, 2, 5, p3), mp_mul(mp_pow(x, 2, 5, p3), y, p3), p3), mp_mul(t, s_p, p3), p3), p3)
    c_p = mp_mul(mp_pow(t, 4, 5, p3), mp_mul(mp_pow(b, 3, 5, p3), d, p3), p3)
    t2_c3 = mp_mul(mp_pow(t, 2, 5, p3), mp_pow(c_p, 3, 5, p3), p3)
    s1_p = mp_mul(mp_mul(t, mp_pow(s_p, 3, 5, p3), p3), mp_add(mp_const(1, 5, p3), mp_mul(t, mp_pow(y, 2, 5, p3), p3), p3), p3)
    p_j6 = mp_mul(mp_mul(mp_pow(t, 2, 5, p3), mp_pow(b, 5, 5, p3), p3), mp_mul(mp_pow(x, 4, 5, p3), mp_pow(y, 4, 5, p3), p3), p3)
    p_top = mp_mul(mp_mul(mp_pow(t, 6, 5, p3), mp_pow(b, 3, 5, p3), p3), mp_mul(mp_pow(x, 5, 5, p3), mp_pow(y, 8, 5, p3), p3), p3)
    return mp_add(mp_add(mp_pow(q3_p, 3, 5, p3), s1_p, p3), mp_add(mp_add(p_j6, p_top, p3), t2_c3, p3), p3), q3_p, s_p, c_p, t2_c3


def build_boss_r31_a2_concrete(k_val, m_val, p3):
    f_5, _, _, _, _ = build_boss_r31_a2_formal(p3)
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    return mp_subst_list(f_5, [t3, mp_pow(t3, k_val, 3, p3), mp_pow(t3, m_val - 3 * k_val - 4, 3, p3), x3, y3], 3, p3)


def verify_boss_r31_a2_full():
    p3 = 3
    f_p, q3_p, s_p, c_p, t2_c3_p = build_boss_r31_a2_formal(p3)
    t, b, y = mp_var(0, 5), mp_var(1, 5), mp_var(4, 5)
    t_r, b_r, d_r, x_r, y_r = [rf_from_mp(mp_var(i, 5), 5, p3) for i in range(5)]
    one, f_r, t2_c3_r = rf_const(1, 5, p3), rf_from_mp(f_p, 5, p3), rf_from_mp(t2_c3_p, 5, p3)
    t_c3_p = mp_mul(t, mp_pow(c_p, 3, 5, p3), p3)
    dout_p = mp_add(mp_mul(mp_pow(t, 2, 5, p3), mp_pow(y, 3, 5, p3), p3), mp_pow(b, 3, 5, p3), p3)
    d2_p = mp_add(mp_pow(s_p, 3, 5, p3), t_c3_p, p3)
    dy_p = mp_add(mp_pow(y, 9, 5, p3), t_c3_p, p3)
    uys_n = mp_mul(mp_pow(y, 3, 5, p3), mp_pow(s_p, 2, 5, p3), p3)
    dys_p = mp_add(mp_mul(mp_pow(t, 2, 5, p3), mp_pow(uys_n, 3, 5, p3), p3), mp_pow(d2_p, 3, 5, p3), p3)
    uqs_n = mp_mul(q3_p, mp_pow(s_p, 2, 5, p3), p3)
    dqs_p = mp_add(mp_pow(uqs_n, 3, 5, p3), mp_mul(t, mp_pow(d2_p, 3, 5, p3), p3), p3)
    for dp in (dout_p, d2_p, dy_p, dys_p, dqs_p):
        assert mp_eval_at_zero(dp, [3, 4]) != {}
    hout_m, hout_p = (mp_mul(mp_pow(t, 2, 5, p3), mp_pow(y, 3, 5, p3), p3), dout_p), (mp_pow(b, 3, 5, p3), dout_p)
    bout_1, bout_2 = (mp_mul(y, mp_pow(b, 2, 5, p3), p3), dout_p), (mp_mul(t, mp_mul(mp_pow(y, 2, 5, p3), b, p3), p3), dout_p)
    h2m, h2p, b2_1, b2_2 = (mp_pow(s_p, 3, 5, p3), d2_p), (t_c3_p, d2_p), (mp_mul(s_p, mp_pow(c_p, 2, 5, p3), p3), d2_p), (mp_mul(mp_pow(s_p, 2, 5, p3), c_p, p3), d2_p)
    hym, hyp, by_1, by_2 = (mp_pow(y, 9, 5, p3), dy_p), (t_c3_p, dy_p), (mp_mul(mp_pow(y, 3, 5, p3), mp_pow(c_p, 2, 5, p3), p3), dy_p), (mp_mul(mp_pow(y, 6, 5, p3), c_p, p3), dy_p)
    hysm, hysp, bys_1, bys_2 = (mp_mul(mp_pow(t, 2, 5, p3), mp_pow(uys_n, 3, 5, p3), p3), dys_p), (mp_pow(d2_p, 3, 5, p3), dys_p), (mp_mul(uys_n, mp_pow(d2_p, 2, 5, p3), p3), dys_p), (mp_mul(t, mp_mul(mp_pow(uys_n, 2, 5, p3), d2_p, p3), p3), dys_p)
    e_qs = (mp_mul(t, mp_pow(d2_p, 3, 5, p3), p3), dqs_p)
    w0, w_in = rf_pow(hout_m, 9, 5, p3), rf_pow(hout_p, 9, 5, p3)
    h2p_3, h2m_3 = rf_pow(h2p, 3, 5, p3), rf_pow(h2m, 3, 5, p3)
    w1, w2 = rf_mul(w_in, rf_mul(h2p_3, rf_pow(hym, 3, 5, p3), p3), p3), rf_mul(w_in, rf_mul(h2p_3, rf_pow(hyp, 3, 5, p3), p3), p3)
    w3, w4 = rf_mul(w_in, rf_mul(h2m_3, rf_pow(hysm, 3, 5, p3), p3), p3), rf_mul(w_in, rf_mul(h2m_3, rf_pow(hysp, 3, 5, p3), p3), p3)
    assert rf_eq(rf_add(w0, w_in, p3), one, p3) and rf_eq(rf_add(h2p_3, h2m_3, p3), one, p3)
    # All 5 formal-Rank-3 ZERO-C2 leaf rf_eqs!
    n0 = rf_mul(rf_mul(rf_pow(t_r, 23, 5, p3), rf_pow(d_r, 3, 5, p3), p3), rf_pow(bout_2, 9, 5, p3), p3)
    d_q0 = rf_add(rf_add(rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_pow(hout_m, 2, 5, p3), bout_2, p3), p3), rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_pow(x_r, 2, 5, p3), p3), rf_mul(hout_m, rf_pow(bout_2, 2, 5, p3), p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 4, 5, p3), rf_pow(x_r, 2, 5, p3), p3), rf_pow(bout_2, 3, 5, p3), p3), p3)
    e0 = rf_add(rf_add(rf_pow(d_q0, 3, 5, p3), rf_mul(rf_mul(rf_pow(t_r, 10, 5, p3), rf_pow(x_r, 6, 5, p3), p3), rf_mul(rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, 5, p3), p3), p3), rf_pow(bout_2, 9, 5, p3), p3), p3), p3), rf_add(rf_add(rf_mul(rf_mul(rf_pow(t_r, 7, 5, p3), rf_pow(x_r, 4, 5, p3), p3), rf_mul(rf_pow(hout_m, 4, 5, p3), rf_pow(bout_2, 5, 5, p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 7, 5, p3), rf_mul(rf_pow(b_r, 2, 5, p3), rf_pow(x_r, 5, 5, p3), p3), p3), rf_mul(rf_pow(hout_m, 8, 5, p3), bout_2, p3), p3), p3), n0, p3), p3)
    assert rf_eq(rf_div(rf_mul(n0, f_r, p3), t2_c3_r, p3), rf_add(w0, e0, p3), p3)
    n1 = rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_mul(w_in, h2p_3, p3), p3), rf_pow(by_2, 3, 5, p3), p3)
    e1 = rf_add(rf_add(rf_mul(w_in, rf_add(rf_add(rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_mul(rf_pow(h2p, 2, 5, p3), b2_1, p3), rf_mul(rf_pow(hym, 2, 5, p3), by_2, p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_pow(x_r, 2, 5, p3), p3), rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, 5, p3), p3), rf_mul(hym, rf_pow(by_2, 2, 5, p3), p3), p3), p3), p3), rf_mul(rf_pow(t_r, 6, 5, p3), rf_mul(rf_pow(b2_1, 3, 5, p3), rf_pow(by_2, 3, 5, p3), p3), p3), p3), p3), rf_mul(w_in, rf_mul(rf_mul(rf_pow(t_r, 4, 5, p3), rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, 5, p3), p3), p3), p3), rf_mul(rf_pow(b2_1, 3, 5, p3), rf_pow(by_2, 3, 5, p3), p3), p3), p3), p3), rf_add(rf_add(rf_mul(rf_mul(rf_pow(t_r, 4, 5, p3), rf_mul(rf_pow(hout_p, 8, 5, p3), bout_1, p3), p3), rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, 5, p3), p3), rf_mul(hym, rf_pow(by_2, 2, 5, p3), p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 7, 5, p3), rf_mul(rf_pow(b_r, 2, 5, p3), rf_pow(x_r, 3, 5, p3), p3), p3), rf_mul(rf_mul(rf_pow(hout_p, 7, 5, p3), rf_pow(bout_1, 2, 5, p3), p3), rf_mul(rf_mul(rf_pow(h2p, 2, 5, p3), b2_1, p3), rf_mul(rf_pow(hym, 2, 5, p3), by_2, p3), p3), p3), p3), p3), n1, p3), p3)
    assert rf_eq(rf_div(rf_mul(n1, f_r, p3), t2_c3_r, p3), rf_add(w1, e1, p3), p3)
    e2 = rf_add(rf_add(rf_mul(w_in, rf_add(rf_add(rf_mul(t_r, rf_mul(h2p_3, rf_pow(by_1, 3, 5, p3), p3), p3), rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_mul(rf_pow(h2p, 2, 5, p3), b2_1, p3), rf_mul(hyp, rf_pow(by_1, 2, 5, p3), p3), p3), p3), p3), rf_add(rf_mul(rf_mul(t_r, rf_pow(x_r, 2, 5, p3), p3), rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, 5, p3), p3), rf_mul(rf_pow(hyp, 2, 5, p3), by_1, p3), p3), p3), rf_mul(rf_pow(t_r, 4, 5, p3), rf_mul(rf_pow(b2_1, 3, 5, p3), rf_pow(hyp, 3, 5, p3), p3), p3), p3), p3), p3), rf_mul(w_in, rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, 5, p3), p3), p3), p3), rf_mul(rf_pow(b2_1, 3, 5, p3), rf_pow(hyp, 3, 5, p3), p3), p3), p3), p3), rf_add(rf_mul(rf_mul(rf_pow(t_r, 3, 5, p3), rf_mul(rf_pow(hout_p, 8, 5, p3), bout_1, p3), p3), rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, 5, p3), p3), rf_mul(rf_pow(hyp, 2, 5, p3), by_1, p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 7, 5, p3), rf_mul(rf_pow(b_r, 2, 5, p3), rf_pow(x_r, 3, 5, p3), p3), p3), rf_mul(rf_mul(rf_pow(hout_p, 7, 5, p3), rf_pow(bout_1, 2, 5, p3), p3), rf_mul(rf_mul(rf_pow(h2p, 2, 5, p3), b2_1, p3), rf_mul(hyp, rf_pow(by_1, 2, 5, p3), p3), p3), p3), p3), p3), p3)
    assert rf_eq(rf_div(rf_mul(w2, f_r, p3), t2_c3_r, p3), rf_add(w2, e2, p3), p3)
    n3 = rf_mul(rf_mul(rf_pow(t_r, 5, 5, p3), rf_mul(w_in, h2m_3, p3), p3), rf_mul(rf_pow(b2_2, 3, 5, p3), rf_pow(bys_2, 3, 5, p3), p3), p3)
    e3 = rf_add(rf_add(rf_mul(w_in, rf_add(rf_add(rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_pow(h2m, 4, 5, p3), rf_mul(rf_pow(hysm, 2, 5, p3), bys_2, p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 2, 5, p3), rf_pow(x_r, 2, 5, p3), p3), rf_mul(rf_pow(h2m, 5, 5, p3), rf_mul(hysm, rf_pow(bys_2, 2, 5, p3), p3), p3), p3), p3), rf_mul(rf_pow(t_r, 6, 5, p3), rf_mul(rf_pow(h2m, 6, 5, p3), rf_pow(bys_2, 3, 5, p3), p3), p3), p3), p3), rf_mul(w_in, rf_mul(rf_mul(rf_pow(t_r, 4, 5, p3), rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, 5, p3), p3), p3), p3), rf_mul(rf_pow(h2m, 6, 5, p3), rf_pow(bys_2, 3, 5, p3), p3), p3), p3), p3), rf_add(rf_add(rf_mul(rf_mul(rf_pow(t_r, 4, 5, p3), rf_mul(rf_pow(hout_p, 8, 5, p3), bout_1, p3), p3), rf_mul(rf_pow(h2m, 5, 5, p3), rf_mul(hysm, rf_pow(bys_2, 2, 5, p3), p3), p3), p3), rf_mul(rf_mul(rf_pow(t_r, 7, 5, p3), rf_mul(rf_pow(b_r, 2, 5, p3), rf_pow(x_r, 3, 5, p3), p3), p3), rf_mul(rf_mul(rf_pow(hout_p, 7, 5, p3), rf_pow(bout_1, 2, 5, p3), p3), rf_mul(rf_pow(h2m, 4, 5, p3), rf_mul(rf_pow(hysm, 2, 5, p3), bys_2, p3), p3), p3), p3), p3), n3, p3), p3)
    assert rf_eq(rf_div(rf_mul(n3, f_r, p3), t2_c3_r, p3), rf_add(w3, e3, p3), p3)
    n4 = rf_mul(rf_mul(t_r, w4, p3), rf_mul(rf_pow(b2_2, 3, 5, p3), e_qs, p3), p3)
    w4_rec = rf_scale(rf_mul(rf_mul(t_r, rf_mul(w_in, rf_mul(rf_pow(h2m, 2, 5, p3), rf_pow(hysp, 3, 5, p3), p3), p3), p3), rf_mul(rf_mul(rf_mul(b2_2, b2_1, p3), rf_add(rf_add(one, h2m, p3), rf_pow(h2m, 2, 5, p3), p3), p3), e_qs, p3), p3), 2, p3)
    e4 = rf_add(rf_add(w4_rec, rf_mul(rf_mul(t_r, rf_pow(y_r, 2, 5, p3), p3), rf_mul(rf_mul(w_in, rf_mul(rf_pow(h2m, 6, 5, p3), rf_pow(hysp, 3, 5, p3), p3), p3), e_qs, p3), p3), p3), rf_add(rf_add(rf_mul(rf_mul(t_r, rf_mul(rf_pow(hout_p, 8, 5, p3), bout_1, p3), p3), rf_mul(rf_mul(rf_pow(h2m, 5, 5, p3), rf_mul(rf_pow(hysp, 2, 5, p3), bys_1, p3), p3), e_qs, p3), p3), rf_mul(rf_mul(rf_pow(t_r, 5, 5, p3), rf_mul(rf_pow(b_r, 2, 5, p3), rf_pow(x_r, 3, 5, p3), p3), p3), rf_mul(rf_mul(rf_pow(hout_p, 7, 5, p3), rf_pow(bout_1, 2, 5, p3), p3), rf_mul(rf_mul(rf_pow(h2m, 4, 5, p3), rf_mul(hysp, rf_pow(bys_1, 2, 5, p3), p3), p3), e_qs, p3), p3), p3), p3), n4, p3), p3)
    assert rf_eq(rf_div(rf_mul(n4, f_r, p3), t2_c3_r, p3), rf_add(w4, e4, p3), p3)

    # 56 non-tautological per-leaf live Laurent evals + 4 blind recoveries + J=6 Eisenstein + unbounded root!
    t3_m, y3_m = mp_var(0, 3), mp_var(2, 3)
    for kv, mv, prv in [(1, 7, 36), (1, 9, 42), (2, 10, 44), (2, 12, 50)]:
        f_raw = build_boss_r31_a2_concrete(kv, mv, p3)
        # 100% blind recovery:
        f_00 = mp_eval_at_zero(f_raw, [1, 2])
        m_rec = div_exact(mp_min_val_in(f_00, 0) - 2, 3)
        y8_c = mp_coeff_in(f_raw, 2, 8)
        k_rec = div_exact(mp_min_val_in(y8_c, 0) - 6, 3)
        assert k_rec == kv and m_rec == mv
        y2_c = mp_coeff_in(f_raw, 2, 2)
        s1_r = mp_add(mp_div_monomial(y2_c, (1, 0, 0)), mp_mul(y2_c, mp_pow(y3_m, 2, 3, p3), p3), p3)
        f_cb = mp_sub(mp_sub(mp_sub(mp_sub(f_raw, f_00, p3), mp_mul(y8_c, mp_pow(y3_m, 8, 3, p3), p3), p3), mp_mul(mp_coeff_in(f_raw, 2, 4), mp_pow(y3_m, 4, 3, p3), p3), p3), s1_r, p3)
        q3_rec = mp_pth_root(f_cb, p3)
        assert mp_pow(q3_rec, 3, 3, p3) == f_cb
        # Blind D_Y^(3) J=6 Eisenstein (3, 2) core:
        d3_f = mp_hasse(f_raw, 2, 3, p3)
        d3_c = mp_div_monomial(mp_subst_list(d3_f, [t3_m, mp_const(1, 3, p3), mp_mul(mp_pow(t3_m, kv, 3, p3), mp_add(mp_const(1, 3, p3), y3_m, p3), p3)], 3, p3), (6 * kv, 0, 0))
        assert d3_c.get((0, 0, 3), 0) == 2 and d3_c.get((2, 0, 1), 0) == 1 and d3_c.get((2, 0, 0), 0) == 1
        # Lift live real sheets at x = 1, 2:
        yr1, vq1 = ls_hensel_1d(ls_eval_mp_poly_y(q3_rec, {0: 1}, p3, prv + 16), {kv + 1: 2}, p3, prv + 10)
        yr2, vq2 = ls_hensel_1d(ls_eval_mp_poly_y(q3_rec, {0: 2}, p3, prv + 16), {kv + 1: 2}, p3, prv + 10)
        assert (vq1 is None or vq1 >= prv + 10) and (vq2 is None or vq2 >= prv + 10)
        pts = [({0: 1}, {0: 1}, 0), ({}, {0: 1}, 0), ({mv: 1}, {kv: 1}, 9 * kv), ({}, {kv: 1}, 9 * kv), ({mv: 1}, {kv + 1: 1}, 9 * kv + 9), ({mv: 1}, {}, 3 * mv + 2), ({}, {}, 3 * mv + 2), ({1: 1}, {kv: 1}, 9 * kv), ({2: 1}, {kv + 1: 1}, 9 * kv + 9), ({0: 1}, yr1, 9 * kv + 1), ({0: 2}, yr2, 9 * kv + 1), ({0: 1}, {kv: 1}, 9 * kv + 1), ({1: 1}, {kv + 1: 1}, 9 * kv + 7), ({2: 1}, {kv + 2: 1}, 9 * kv + 13)]
        seen_l = set()
        wprec = prv + 10 * mv + 36
        t_ls, one_ls, b_ls, d_ls, c_ls, tc3_ls, t2c3_ls = {1: 1}, {0: 1}, {kv: 1}, {mv - 3 * kv - 4: 1}, {mv: 1}, {3 * mv + 1: 1}, {3 * mv + 2: 1}
        for xp, yp, ev in pts:
            fv = ls_eval_mp(f_raw, [t_ls, xp, yp], p3, wprec)
            assert ls_val(fv) == ev
            sv = ls_mul({3 * kv: 1}, ls_pow(xp, 2, p3, wprec), p3, wprec)
            q3v = ls_add(ls_add(ls_pow(yp, 3, p3, wprec), ls_mul({kv: 1}, ls_mul(xp, ls_pow(yp, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_mul({2 * kv: 1}, ls_mul(ls_pow(xp, 2, p3, wprec), yp, p3, wprec), p3, wprec), ls_mul(t_ls, sv, p3, wprec), p3, wprec), p3, wprec)
            y3v = ls_pow(yp, 3, p3, wprec)
            dov = ls_add(ls_mul({2: 1}, y3v, p3, wprec), ls_pow(b_ls, 3, p3, wprec), p3, wprec)
            d2v = ls_add(ls_pow(sv, 3, p3, wprec), tc3_ls, p3, wprec)
            dyv = ls_add(ls_pow(yp, 9, p3, wprec), tc3_ls, p3, wprec)
            uysv = ls_mul(y3v, ls_pow(sv, 2, p3, wprec), p3, wprec)
            dysv = ls_add(ls_mul({2: 1}, ls_pow(uysv, 3, p3, wprec), p3, wprec), ls_pow(d2v, 3, p3, wprec), p3, wprec)
            dqsv = ls_add(ls_pow(ls_mul(q3v, ls_pow(sv, 2, p3, wprec), p3, wprec), 3, p3, wprec), ls_mul(t_ls, ls_pow(d2v, 3, p3, wprec), p3, wprec), p3, wprec)
            hom, hop, bo1, bo2 = ls_div(ls_mul({2: 1}, y3v, p3, wprec), dov, p3, wprec), ls_div(ls_pow(b_ls, 3, p3, wprec), dov, p3, wprec), ls_div(ls_mul(yp, ls_pow(b_ls, 2, p3, wprec), p3, wprec), dov, p3, wprec), ls_div(ls_mul(t_ls, ls_mul(ls_pow(yp, 2, p3, wprec), b_ls, p3, wprec), p3, wprec), dov, p3, wprec)
            h2mv, h2pv, b21v, b22v = ls_div(ls_pow(sv, 3, p3, wprec), d2v, p3, wprec), ls_div(tc3_ls, d2v, p3, wprec), ls_div(ls_mul(sv, ls_pow(c_ls, 2, p3, wprec), p3, wprec), d2v, p3, wprec), ls_div(ls_mul(ls_pow(sv, 2, p3, wprec), c_ls, p3, wprec), d2v, p3, wprec)
            hymv, hypv, by1v, by2v = ls_div(ls_pow(yp, 9, p3, wprec), dyv, p3, wprec), ls_div(tc3_ls, dyv, p3, wprec), ls_div(ls_mul(y3v, ls_pow(c_ls, 2, p3, wprec), p3, wprec), dyv, p3, wprec), ls_div(ls_mul(ls_pow(yp, 6, p3, wprec), c_ls, p3, wprec), dyv, p3, wprec)
            hysmv, hyspv, bys1v, bys2v = ls_div(ls_mul({2: 1}, ls_pow(uysv, 3, p3, wprec), p3, wprec), dysv, p3, wprec), ls_div(ls_pow(d2v, 3, p3, wprec), dysv, p3, wprec), ls_div(ls_mul(uysv, ls_pow(d2v, 2, p3, wprec), p3, wprec), dysv, p3, wprec), ls_div(ls_mul(t_ls, ls_mul(ls_pow(uysv, 2, p3, wprec), d2v, p3, wprec), p3, wprec), dysv, p3, wprec)
            eqsv = ls_div(ls_mul(t_ls, ls_pow(d2v, 3, p3, wprec), p3, wprec), dqsv, p3, wprec)
            w0v, winv, h2p3v, h2m3v = ls_pow(hom, 9, p3, wprec), ls_pow(hop, 9, p3, wprec), ls_pow(h2pv, 3, p3, wprec), ls_pow(h2mv, 3, p3, wprec)
            w1v, w2v, w3v, w4v = ls_mul(winv, ls_mul(h2p3v, ls_pow(hymv, 3, p3, wprec), p3, wprec), p3, wprec), ls_mul(winv, ls_mul(h2p3v, ls_pow(hypv, 3, p3, wprec), p3, wprec), p3, wprec), ls_mul(winv, ls_mul(h2m3v, ls_pow(hysmv, 3, p3, wprec), p3, wprec), p3, wprec), ls_mul(winv, ls_mul(h2m3v, ls_pow(hyspv, 3, p3, wprec), p3, wprec), p3, wprec)
            oty2, b2x3 = ls_add(one_ls, ls_mul(t_ls, ls_pow(yp, 2, p3, wprec), p3, wprec), p3, wprec), ls_mul({2 * kv: 1}, ls_pow(xp, 3, p3, wprec), p3, wprec)
            n0v = ls_mul(ls_mul({23: 1}, ls_pow(d_ls, 3, p3, wprec), p3, wprec), ls_pow(bo2, 9, p3, wprec), p3, wprec)
            dq0v = ls_add(ls_add(ls_mul(ls_mul(t_ls, xp, p3, wprec), ls_mul(ls_pow(hom, 2, p3, wprec), bo2, p3, wprec), p3, wprec), ls_mul(ls_mul({2: 1}, ls_pow(xp, 2, p3, wprec), p3, wprec), ls_mul(hom, ls_pow(bo2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({4: 1}, ls_pow(xp, 2, p3, wprec), p3, wprec), ls_pow(bo2, 3, p3, wprec), p3, wprec), p3, wprec)
            e0v = ls_add(ls_add(ls_pow(dq0v, 3, p3, wprec), ls_mul(ls_mul({10: 1}, ls_pow(xp, 6, p3, wprec), p3, wprec), ls_mul(oty2, ls_pow(bo2, 9, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_add(ls_mul(ls_mul({7: 1}, ls_pow(xp, 4, p3, wprec), p3, wprec), ls_mul(ls_pow(hom, 4, p3, wprec), ls_pow(bo2, 5, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({7 + 2 * kv: 1}, ls_pow(xp, 5, p3, wprec), p3, wprec), ls_mul(ls_pow(hom, 8, p3, wprec), bo2, p3, wprec), p3, wprec), p3, wprec), n0v, p3, wprec), p3, wprec)
            n1v = ls_mul(ls_mul({2: 1}, ls_mul(winv, h2p3v, p3, wprec), p3, wprec), ls_pow(by2v, 3, p3, wprec), p3, wprec)
            e1v = ls_add(ls_add(ls_mul(winv, ls_add(ls_add(ls_mul(ls_mul(t_ls, xp, p3, wprec), ls_mul(ls_mul(ls_pow(h2pv, 2, p3, wprec), b21v, p3, wprec), ls_mul(ls_pow(hymv, 2, p3, wprec), by2v, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({2: 1}, ls_pow(xp, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(h2pv, ls_pow(b21v, 2, p3, wprec), p3, wprec), ls_mul(hymv, ls_pow(by2v, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul({6: 1}, ls_mul(ls_pow(b21v, 3, p3, wprec), ls_pow(by2v, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(winv, ls_mul(ls_mul({4: 1}, oty2, p3, wprec), ls_mul(ls_pow(b21v, 3, p3, wprec), ls_pow(by2v, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_add(ls_mul(ls_mul({4: 1}, ls_mul(ls_pow(hop, 8, p3, wprec), bo1, p3, wprec), p3, wprec), ls_mul(ls_mul(h2pv, ls_pow(b21v, 2, p3, wprec), p3, wprec), ls_mul(hymv, ls_pow(by2v, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({7: 1}, b2x3, p3, wprec), ls_mul(ls_mul(ls_pow(hop, 7, p3, wprec), ls_pow(bo1, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2pv, 2, p3, wprec), b21v, p3, wprec), ls_mul(ls_pow(hymv, 2, p3, wprec), by2v, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), n1v, p3, wprec), p3, wprec)
            n2v = w2v
            e2v = ls_add(ls_add(ls_mul(winv, ls_add(ls_add(ls_mul(t_ls, ls_mul(h2p3v, ls_pow(by1v, 3, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul(t_ls, xp, p3, wprec), ls_mul(ls_mul(ls_pow(h2pv, 2, p3, wprec), b21v, p3, wprec), ls_mul(hypv, ls_pow(by1v, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_mul(ls_mul(t_ls, ls_pow(xp, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(h2pv, ls_pow(b21v, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(hypv, 2, p3, wprec), by1v, p3, wprec), p3, wprec), p3, wprec), ls_mul({4: 1}, ls_mul(ls_pow(b21v, 3, p3, wprec), ls_pow(hypv, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(winv, ls_mul(ls_mul({2: 1}, oty2, p3, wprec), ls_mul(ls_pow(b21v, 3, p3, wprec), ls_pow(hypv, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_mul(ls_mul({3: 1}, ls_mul(ls_pow(hop, 8, p3, wprec), bo1, p3, wprec), p3, wprec), ls_mul(ls_mul(h2pv, ls_pow(b21v, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(hypv, 2, p3, wprec), by1v, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({7: 1}, b2x3, p3, wprec), ls_mul(ls_mul(ls_pow(hop, 7, p3, wprec), ls_pow(bo1, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2pv, 2, p3, wprec), b21v, p3, wprec), ls_mul(hypv, ls_pow(by1v, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec)
            n3v = ls_mul(ls_mul({5: 1}, ls_mul(winv, h2m3v, p3, wprec), p3, wprec), ls_mul(ls_pow(b22v, 3, p3, wprec), ls_pow(bys2v, 3, p3, wprec), p3, wprec), p3, wprec)
            e3v = ls_add(ls_add(ls_mul(winv, ls_add(ls_add(ls_mul(ls_mul(t_ls, xp, p3, wprec), ls_mul(ls_pow(h2mv, 4, p3, wprec), ls_mul(ls_pow(hysmv, 2, p3, wprec), bys2v, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({2: 1}, ls_pow(xp, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(h2mv, 5, p3, wprec), ls_mul(hysmv, ls_pow(bys2v, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul({6: 1}, ls_mul(ls_pow(h2mv, 6, p3, wprec), ls_pow(bys2v, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(winv, ls_mul(ls_mul({4: 1}, oty2, p3, wprec), ls_mul(ls_pow(h2mv, 6, p3, wprec), ls_pow(bys2v, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_add(ls_add(ls_mul(ls_mul({4: 1}, ls_mul(ls_pow(hop, 8, p3, wprec), bo1, p3, wprec), p3, wprec), ls_mul(ls_pow(h2mv, 5, p3, wprec), ls_mul(hysmv, ls_pow(bys2v, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul({7: 1}, b2x3, p3, wprec), ls_mul(ls_mul(ls_pow(hop, 7, p3, wprec), ls_pow(bo1, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(h2mv, 4, p3, wprec), ls_mul(ls_pow(hysmv, 2, p3, wprec), bys2v, p3, wprec), p3, wprec), p3, wprec), p3, wprec), p3, wprec), n3v, p3, wprec), p3, wprec)
            n4v = ls_mul(ls_mul(t_ls, w4v, p3, wprec), ls_mul(ls_pow(b22v, 3, p3, wprec), eqsv, p3, wprec), p3, wprec)
            e4v = ls_add(ls_add(ls_mul({1: 2}, ls_mul(ls_mul(winv, ls_mul(ls_pow(h2mv, 2, p3, wprec), ls_pow(hyspv, 3, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul(ls_mul(b22v, b21v, p3, wprec), ls_add(ls_add(one_ls, h2mv, p3, wprec), ls_pow(h2mv, 2, p3, wprec), p3, wprec), p3, wprec), eqsv, p3, wprec), p3, wprec), p3, wprec), ls_mul(ls_mul(t_ls, ls_pow(yp, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(winv, ls_mul(ls_pow(h2mv, 6, p3, wprec), ls_pow(hyspv, 3, p3, wprec), p3, wprec), p3, wprec), eqsv, p3, wprec), p3, wprec), p3, wprec), ls_add(ls_add(ls_mul(ls_mul(t_ls, ls_mul(ls_pow(hop, 8, p3, wprec), bo1, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2mv, 5, p3, wprec), ls_mul(ls_pow(hyspv, 2, p3, wprec), bys1v, p3, wprec), p3, wprec), eqsv, p3, wprec), p3, wprec), ls_mul(ls_mul({5: 1}, b2x3, p3, wprec), ls_mul(ls_mul(ls_pow(hop, 7, p3, wprec), ls_pow(bo1, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2mv, 4, p3, wprec), ls_mul(hyspv, ls_pow(bys1v, 2, p3, wprec), p3, wprec), p3, wprec), eqsv, p3, wprec), p3, wprec), p3, wprec), p3, wprec), n4v, p3, wprec), p3, wprec)
            for idx_l, (nj, ej, wj) in enumerate([(n0v, e0v, w0v), (n1v, e1v, w1v), (n2v, e2v, w2v), (n3v, e3v, w3v), (n4v, e4v, w4v)]):
                assert (ls_val(nj) is None or ls_val(nj) >= 0) and (ls_val(ej) is None or ls_val(ej) >= 1)
                assert ls_trim(ls_div(ls_mul(nj, fv, p3, wprec), t2c3_ls, p3, wprec), prv) == ls_trim(ls_add(wj, ej, p3, wprec), prv)
                if ls_val(wj) == 0:
                    seen_l.add(idx_l)
            ntot = ls_add(ls_add(ls_add(n0v, n1v, p3, prv + 12), ls_add(n2v, n3v, p3, prv + 12), p3, prv + 12), n4v, p3, prv + 12)
            etot = ls_add(ls_add(ls_add(e0v, e1v, p3, prv + 12), ls_add(e2v, e3v, p3, prv + 12), p3, prv + 12), e4v, p3, prv + 12)
            assert ls_trim(ls_div(ntot, ls_add(one_ls, etot, p3, prv + 12), p3, prv + 6), prv) == ls_trim(ls_div(t2c3_ls, fv, p3, prv + 6), prv)
        assert seen_l == {0, 1, 2, 3, 4}
        # Live unbounded Hensel root (t^{-(k+2)}, 2 t^{-(2k+4)} + ...)
        f_ub = ls_eval_mp_poly_y(f_raw, {-(kv + 2): 1}, p3, 32)
        f_uz = [{e + (18 * kv + 36) - (2 * kv + 4) * ju: c for e, c in f_ub[ju].items() if e + (18 * kv + 36) - (2 * kv + 4) * ju < 28} for ju in range(len(f_ub))]
        zu, vfu = ls_hensel_1d(f_uz, {0: 2}, p3, 24)
        assert zu.get(0, 0) == 2 and (vfu is None or vfu >= 24)
    # Formal Rank-3 lex valuation profile on BOSS-R31-A2:
    vfl_b2 = (3, 9, 14)
    for vx, vy, vqo, exp_v in [((0, 0, 0), (0, 0, 0), None, (0, 0, 0)), ((1, 3, 4), (0, 1, 0), None, (0, 9, 0)), ((1, 3, 4), (1, 4, 0), None, vfl_b2), ((0, 0, 1), (0, 1, 0), None, (0, 9, 0)), ((0, 0, 0), (0, 1, 1), (10, 0, 0), (0, 9, 1)), ((0, 0, 0), (0, 1, 0), (0, 3, 1), (0, 9, 1)), ((0, 1, 0), (0, 2, 0), None, (0, 15, 1))]:
        vs = lex_add((0, 3, 0), lex_scale(vx, 2))
        vq = vqo if vqo is not None else lex_min([lex_scale(vy, 3), lex_add((0, 1, 0), lex_add(vx, lex_scale(vy, 2))), lex_add((0, 2, 0), lex_add(lex_scale(vx, 2), vy)), lex_add((0, 0, 1), vs)])
        cm = lex_min([lex_scale(vq, 3), lex_add((0, 0, 1), lex_scale(vs, 3)), vfl_b2])
        assert lex_add((0, 5, 2), lex_add(lex_scale(vx, 4), lex_scale(vy, 4))) > cm and lex_add((0, 3, 6), lex_add(lex_scale(vx, 5), lex_scale(vy, 8))) > cm and cm == exp_v


def build_boss_r31_a3_concrete(k, m):
    t, x, y = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one = mp_const(1, 3, 2)
    b, b2, c4 = mp_pow(t, k, 3, 2), mp_pow(t, 2 * k, 3, 2), mp_pow(t, 4 * m, 3, 2)
    q2 = mp_add(mp_add(mp_pow(y, 2, 3, 2), mp_mul(mp_mul(t, b, 2), mp_mul(x, y, 2), 2), 2), mp_add(mp_mul(b2, mp_pow(x, 2, 3, 2), 2), mp_mul(mp_mul(t, b2, 2), mp_pow(x, 3, 3, 2), 2), 2), 2)
    sk = mp_mul(mp_mul(t, b2, 2), mp_pow(x, 2, 3, 2), 2)
    f_p = mp_add(mp_add(mp_pow(q2, 2, 3, 2), mp_mul(mp_mul(sk, q2, 2), mp_add(one, mp_mul(mp_mul(mp_pow(t, 2, 3, 2), b, 2), mp_mul(x, y, 2), 2), 2), 2), 2), mp_add(mp_mul(mp_pow(sk, 2, 3, 2), mp_add(one, mp_add(mp_mul(t, mp_pow(x, 2, 3, 2), 2), mp_mul(t, mp_pow(y, 2, 3, 2), 2), 2), 2), 2), mp_add(mp_mul(mp_pow(t, k + 4, 3, 2), mp_mul(mp_pow(x, 3, 3, 2), mp_pow(y, 3, 3, 2), 2), 2), mp_mul(t, c4, 2), 2), 2), 2)
    return f_p, q2, sk


def verify_boss_r31_a3_full():
    # Part 1: Full 5-var Formal-Rank-3 5-Leaf (0 Empty) Master Certificate (factored reg -> ultra-fast!)
    p = 2
    nv = 5
    t_m, b_m, d_m, x_m, y_m = [mp_var(i, nv) for i in range(nv)]
    one_m = mp_const(1, nv, p)
    t, b, d, x, y = [frf_from_mp(mp_var(i, nv)) for i in range(nv)]
    one = frf_from_mp(one_m)
    b2_m = mp_pow(b_m, 2, nv, p)
    c_m = mp_mul(mp_pow(t_m, 3, nv, p), mp_mul(b_m, d_m, p), p)
    tfl_m = mp_mul(t_m, mp_pow(c_m, 4, nv, p), p)
    q2_m = mp_add(mp_add(mp_pow(y_m, 2, nv, p), mp_mul(mp_mul(t_m, b_m, p), mp_mul(x_m, y_m, p), p), p), mp_add(mp_mul(b2_m, mp_pow(x_m, 2, nv, p), p), mp_mul(mp_mul(t_m, b2_m, p), mp_pow(x_m, 3, nv, p), p), p), p)
    sk_m = mp_mul(mp_mul(t_m, b2_m, p), mp_pow(x_m, 2, nv, p), p)
    ptop_m = mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), b_m, p), mp_mul(mp_pow(x_m, 3, nv, p), mp_pow(y_m, 3, nv, p), p), p)
    o_xy_m = mp_add(one_m, mp_mul(mp_mul(mp_pow(t_m, 2, nv, p), b_m, p), mp_mul(x_m, y_m, p), p), p)
    o_x2y2_m = mp_add(one_m, mp_add(mp_mul(t_m, mp_pow(x_m, 2, nv, p), p), mp_mul(t_m, mp_pow(y_m, 2, nv, p), p), p), p)
    f5_m = mp_add(mp_add(mp_pow(q2_m, 2, nv, p), mp_mul(mp_mul(sk_m, q2_m, p), o_xy_m, p), p), mp_add(mp_mul(mp_pow(sk_m, 2, nv, p), o_x2y2_m, p), mp_add(ptop_m, tfl_m, p), p), p)
    reg = {}
    # Reduced-denominator switches matching exact factored denominators D4_r, D3s_r, DQ_r, D5_r, Kc:
    # t b X / c = X / (t^2 d), t Y / c = Y / (t^2 b d)
    d4_r = mp_add(mp_pow(x_m, 2, nv, p), mp_mul(mp_pow(t_m, 5, nv, p), mp_pow(d_m, 2, nv, p), p), p)
    d3s_r = mp_add(mp_pow(y_m, 2, nv, p), mp_mul(mp_pow(t_m, 5, nv, p), mp_mul(b2_m, mp_pow(d_m, 2, nv, p), p), p), p)
    dq_r = mp_add(mp_pow(q2_m, 2, nv, p), mp_mul(t_m, mp_pow(c_m, 4, nv, p), p), p)
    d5_r = mp_add(mp_mul(t_m, mp_mul(mp_pow(x_m, 2, nv, p), mp_pow(y_m, 2, nv, p), p), p), mp_mul(b2_m, mp_pow(d4_r, 2, nv, p), p), p)
    reg["D4"], reg["D3s"], reg["DQ"], reg["D5"] = d4_r, d3s_r, dq_r, d5_r
    h4m, h4p, b4_1 = (mp_pow(x_m, 2, nv, p), {"D4": 1}), (mp_mul(mp_pow(t_m, 5, nv, p), mp_pow(d_m, 2, nv, p), p), {"D4": 1}), (mp_mul(mp_mul(mp_pow(t_m, 2, nv, p), d_m, p), x_m, p), {"D4": 1})
    h3ms, h3ps, b3s_1 = (mp_pow(y_m, 2, nv, p), {"D3s": 1}), (mp_mul(mp_pow(t_m, 5, nv, p), mp_mul(b2_m, mp_pow(d_m, 2, nv, p), p), p), {"D3s": 1}), (mp_mul(mp_mul(mp_pow(t_m, 2, nv, p), mp_mul(b_m, d_m, p), p), y_m, p), {"D3s": 1})
    hqm, hqp, bq_1 = (mp_pow(q2_m, 2, nv, p), {"DQ": 1}), (mp_mul(t_m, mp_pow(c_m, 4, nv, p), p), {"DQ": 1}), (mp_mul(q2_m, mp_pow(c_m, 2, nv, p), p), {"DQ": 1})
    h5m, h5p, b5_1 = (mp_mul(t_m, mp_mul(mp_pow(x_m, 2, nv, p), mp_pow(y_m, 2, nv, p), p), p), {"D5": 1}), (mp_mul(b2_m, mp_pow(d4_r, 2, nv, p), p), {"D5": 1}), (mp_mul(mp_mul(b_m, x_m, p), mp_mul(y_m, d4_r, p), p), {"D5": 1})
    # u_core = b^6 X^6 D4^4 Q2 / (t D5^4) -> Nu = b^6 X^6 D4^4 Q2, Du = t D5^4!
    nu_c = mp_mul(mp_mul(mp_pow(b_m, 6, nv, p), mp_pow(x_m, 6, nv, p), p), mp_mul(mp_pow(d4_r, 4, nv, p), q2_m, p), p)
    du_c = mp_mul(t_m, mp_pow(d5_r, 4, nv, p), p)
    kc_m = mp_add(mp_add(mp_pow(nu_c, 2, nv, p), mp_mul(nu_c, du_c, p), p), mp_pow(du_c, 2, nv, p), p)
    reg["Kc"] = kc_m
    e0, e1_c, e2_c = (mp_pow(du_c, 2, nv, p), {"Kc": 1}), (mp_mul(nu_c, du_c, p), {"Kc": 1}), (mp_pow(nu_c, 2, nv, p), {"Kc": 1})
    assert frf_eq(frf_add(frf_add(e0, e1_c, reg, p), e2_c, reg, p), one, reg, p)
    # Zero-basepoint verification at (0,0), split (1,b), and inert (1+t,b) for ALL 5 denominators!
    for pt_s in ([t_m, b_m, d_m, {}, {}], [t_m, b_m, d_m, one_m, b_m], [t_m, b_m, d_m, mp_add(one_m, t_m, p), b_m]):
        for dmp in (d4_r, d3s_r, dq_r, d5_r, kc_m):
            assert mp_subst_list(dmp, pt_s, nv, p) != {}
    h4p8, h4m8 = frf_pow(h4p, 8, nv, p), frf_pow(h4m, 8, nv, p)
    h3ps8, h3ms8 = frf_pow(h3ps, 8, nv, p), frf_pow(h3ms, 8, nv, p)
    hqp4, hqm4 = frf_pow(hqp, 4, nv, p), frf_pow(hqm, 4, nv, p)
    h5p8, h5m8 = frf_pow(h5p, 8, nv, p), frf_pow(h5m, 8, nv, p)
    w1, w2a, w2b = frf_mul(frf_mul(h4p8, h3ps8, p), hqp4, p), frf_mul(frf_mul(h4p8, h3ps8, p), hqm4, p), frf_mul(h4p8, h3ms8, p)
    w3, w4 = frf_mul(h4m8, h5m8, p), frf_mul(h4m8, h5p8, p)
    w4_h = frf_mul(frf_pow(h4m, 4, nv, p), frf_pow(h5p, 4, nv, p), p)
    w_a, w_b = frf_add(frf_add(w1, w2a, reg, p), w2b, reg, p), frf_add(w3, w4, reg, p)
    assert frf_eq(w_a, h4p8, reg, p) and frf_eq(w_b, h4m8, reg, p) and frf_eq(frf_add(w_a, w_b, reg, p), one, reg, p)
    f_rf, tfl_rf, o_xy, o_x2y2 = frf_from_mp(f5_m), frf_from_mp(tfl_m), frf_from_mp(o_xy_m), frf_from_mp(o_x2y2_m)
    n1 = w1
    e1 = frf_add(frf_add(frf_mul(frf_mul(h4p8, h3ps8, p), frf_mul(t, frf_mul(frf_pow(hqp, 2, nv, p), frf_pow(bq_1, 2, nv, p), p), p), p), frf_mul(frf_mul(frf_pow(h4p, 6, nv, p), frf_mul(h3ps8, frf_pow(hqp, 3, nv, p), p), p), frf_mul(t, frf_mul(frf_pow(b4_1, 2, nv, p), frf_mul(bq_1, o_xy, p), p), p), p), reg, p), frf_add(frf_mul(frf_mul(frf_pow(h4p, 4, nv, p), frf_mul(h3ps8, hqp4, p), p), frf_mul(t, frf_mul(frf_pow(b4_1, 4, nv, p), o_x2y2, p), p), p), frf_mul(frf_mul(frf_pow(h4p, 5, nv, p), frf_mul(frf_pow(h3ps, 5, nv, p), hqp4, p), p), frf_mul(frf_mul(frf_pow(t, 9, nv, p), frf_pow(d, 2, nv, p), p), frf_mul(frf_pow(b4_1, 3, nv, p), frf_pow(b3s_1, 3, nv, p), p), p), p), reg, p), reg, p)
    n2a = frf_mul(frf_mul(t, frf_mul(h4p8, h3ps8, p), p), frf_mul(frf_pow(hqm, 2, nv, p), frf_pow(bq_1, 2, nv, p), p), p)
    e2a = frf_add(frf_add(frf_mul(frf_mul(frf_pow(h4p, 6, nv, p), frf_mul(h3ps8, frf_pow(hqm, 3, nv, p), p), p), frf_mul(t, frf_mul(frf_pow(b4_1, 2, nv, p), frf_mul(bq_1, o_xy, p), p), p), p), frf_mul(frf_mul(frf_pow(h4p, 4, nv, p), frf_mul(h3ps8, frf_pow(hqm, 2, nv, p), p), p), frf_mul(frf_pow(t, 2, nv, p), frf_mul(frf_mul(frf_pow(b4_1, 4, nv, p), frf_pow(bq_1, 2, nv, p), p), o_x2y2, p), p), p), reg, p), frf_add(frf_mul(frf_mul(frf_pow(h4p, 5, nv, p), frf_mul(frf_pow(h3ps, 5, nv, p), frf_pow(hqm, 2, nv, p), p), p), frf_mul(frf_mul(frf_pow(t, 10, nv, p), frf_pow(d, 2, nv, p), p), frf_mul(frf_mul(frf_pow(b4_1, 3, nv, p), frf_pow(b3s_1, 3, nv, p), p), frf_pow(bq_1, 2, nv, p), p), p), p), n2a, reg, p), reg, p)
    r2b = frf_mul(t, frf_mul(b4_1, b3s_1, p), p)
    q2b_err = frf_add(frf_mul(frf_mul(t, frf_mul(h4p, h3ms, p), p), r2b, p), frf_mul(frf_add(one, frf_mul(t, x, p), reg, p), frf_pow(r2b, 2, nv, p), p), reg, p)
    s2b = frf_mul(t, frf_pow(r2b, 2, nv, p), p)
    n2b = frf_mul(frf_pow(t, 5, nv, p), frf_mul(h4p8, frf_mul(frf_pow(h3ms, 4, nv, p), frf_pow(b3s_1, 4, nv, p), p), p), p)
    q2b_f = frf_add(frf_mul(frf_pow(h4p, 2, nv, p), frf_pow(h3ms, 2, nv, p), p), q2b_err, reg, p)
    e2b = frf_add(frf_add(frf_mul(frf_mul(frf_pow(h4p, 4, nv, p), frf_pow(h3ms, 4, nv, p), p), frf_pow(q2b_err, 2, nv, p), p), frf_mul(frf_mul(frf_pow(h4p, 4, nv, p), frf_pow(h3ms, 4, nv, p), p), frf_mul(frf_mul(s2b, q2b_f, p), o_xy, p), p), reg, p), frf_add(frf_add(frf_mul(frf_mul(frf_pow(h4p, 4, nv, p), frf_pow(h3ms, 4, nv, p), p), frf_mul(frf_pow(s2b, 2, nv, p), o_x2y2, p), p), frf_mul(frf_mul(frf_pow(t, 4, nv, p), frf_pow(x, 2, nv, p), p), frf_mul(frf_mul(frf_pow(h4p, 7, nv, p), frf_pow(h3ms, 7, nv, p), p), r2b, p), p), reg, p), n2b, reg, p), reg, p)
    r3 = frf_mul(t, frf_mul(frf_pow(h4m, 2, nv, p), b5_1, p), p)
    q3_err = frf_add(frf_mul(frf_mul(t, frf_mul(h4m, h5m, p), p), r3, p), frf_mul(frf_add(one, frf_mul(t, x, p), reg, p), frf_pow(r3, 2, nv, p), p), reg, p)
    s3 = frf_mul(t, frf_pow(r3, 2, nv, p), p)
    n3 = frf_mul(frf_pow(t, 9, nv, p), frf_mul(h4m8, frf_mul(frf_pow(h5m, 4, nv, p), frf_mul(frf_pow(b4_1, 4, nv, p), frf_pow(b5_1, 4, nv, p), p), p), p), p)
    q3_f = frf_add(frf_mul(frf_pow(h4m, 2, nv, p), frf_pow(h5m, 2, nv, p), p), q3_err, reg, p)
    e3 = frf_add(frf_add(frf_mul(frf_mul(frf_pow(h4m, 4, nv, p), frf_pow(h5m, 4, nv, p), p), frf_pow(q3_err, 2, nv, p), p), frf_mul(frf_mul(frf_pow(h4m, 4, nv, p), frf_pow(h5m, 4, nv, p), p), frf_mul(frf_mul(s3, q3_f, p), o_xy, p), p), reg, p), frf_add(frf_add(frf_mul(frf_mul(frf_pow(h4m, 4, nv, p), frf_pow(h5m, 4, nv, p), p), frf_mul(frf_pow(s3, 2, nv, p), o_x2y2, p), p), frf_mul(frf_mul(frf_pow(t, 4, nv, p), frf_pow(x, 2, nv, p), p), frf_mul(frf_mul(frf_pow(h4m, 7, nv, p), frf_pow(h5m, 7, nv, p), p), r3, p), p), reg, p), n3, reg, p), reg, p)
    n4 = frf_mul(frf_pow(t, 3, nv, p), frf_mul(frf_mul(frf_pow(h4m, 4, nv, p), h5p8, p), frf_mul(frf_pow(b4_1, 4, nv, p), e0, p), p), p)
    e4 = frf_add(frf_add(frf_mul(frf_add(one, w4, reg, p), e2_c, p), frf_mul(frf_mul(w4_h, frf_add(one, w4_h, reg, p), p), e1_c, p), reg, p), frf_add(frf_add(frf_mul(frf_mul(frf_pow(t, 2, nv, p), frf_mul(b, frf_mul(x, y, p), p), p), frf_mul(w4_h, e1_c, p), p), frf_mul(frf_mul(t, frf_add(frf_pow(x, 2, nv, p), frf_pow(y, 2, nv, p), reg, p), p), frf_mul(w4, e0, p), p), reg, p), frf_add(frf_mul(frf_mul(frf_pow(t, 2, nv, p), frf_pow(x, 2, nv, p), p), frf_mul(frf_mul(frf_pow(h4m, 5, nv, p), frf_pow(h5p, 5, nv, p), p), frf_mul(frf_pow(b5_1, 3, nv, p), e0, p), p), p), n4, reg, p), reg, p), reg, p)
    for nl, wl, el in [(n1, w1, e1), (n2a, w2a, e2a), (n2b, w2b, e2b), (n3, w3, e3), (n4, w4, e4)]:
        assert frf_eq(frf_mul(nl, f_rf, p), frf_mul(tfl_rf, frf_add(wl, el, reg, p), p), reg, p)
    # Zone A & Zone B assembled rf_eqs!
    assert frf_eq(frf_mul(frf_add(frf_add(n1, n2a, reg, p), n2b, reg, p), f_rf, p), frf_mul(tfl_rf, frf_add(w_a, frf_add(frf_add(e1, e2a, reg, p), e2b, reg, p), reg, p), p), reg, p)
    assert frf_eq(frf_mul(frf_add(n3, n4, reg, p), f_rf, p), frf_mul(tfl_rf, frf_add(w_b, frf_add(e3, e4, reg, p), reg, p), p), reg, p)

    # Part 2: 48 Non-Tautological Per-Leaf Live Laurent Evals + 4 Blind Recoveries + ALL 5 Live Locks + Formal Specialization!
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    for kv, mv in ((1, 4), (1, 6), (2, 5), (2, 7)):
        f_con, q2_tr, sk_tr = build_boss_r31_a3_concrete(kv, mv)
        # Formal -> concrete specialization check:
        assert mp_subst_list(f5_m, [t3, mp_pow(t3, kv, 3, 2), mp_pow(t3, mv - kv - 3, 3, 2), x3, y3], 3, 2) == f_con
        # 100% blind recovery:
        a3_r, a2_r, a0_r = mp_coeff_in(f_con, 2, 3), mp_coeff_in(f_con, 2, 2), mp_coeff_in(f_con, 2, 0)
        k_rec = mp_min_val_in(a3_r, 0) - 4
        m_rec = div_exact(mp_min_val_in(mp_coeff_in(a0_r, 1, 0), 0) - 1, 4)
        e_sk = mp_min_val_in(a2_r, 0)
        sk_rec = {key: v for key, v in a2_r.items() if key[0] == e_sk}
        a2_rem = mp_sub(a2_r, sk_rec, 2)
        e_q1 = mp_min_val_in(a2_rem, 0)
        q1_rec = mp_pth_root({key: v for key, v in a2_rem.items() if key[0] == e_q1}, 2)
        a0_rem = mp_sub(mp_sub(a0_r, mp_pow(t3, 4 * m_rec + 1, 3, 2), 2), mp_mul(mp_pow(sk_rec, 2, 3, 2), mp_add(mp_const(1, 3, 2), mp_mul(t3, mp_pow(x3, 2, 3, 2), 2), 2), 2), 2)
        q0_rec = mp_pth_root({key: v for key, v in a0_rem.items() if mod_p(key[0], 2) == 0 and mod_p(key[1], 2) == 0}, 2)
        q2_rec = mp_add(mp_add(mp_pow(y3, 2, 3, 2), mp_mul(q1_rec, y3, 2), 2), q0_rec, 2)
        assert k_rec == kv and m_rec == mv and q2_rec == q2_tr and sk_rec == sk_tr and up_ddf_degrees([1, 1, 1], 2) == [2]
        # Live split real sheets + inert locus + Lock A3-5 unbounded root!
        dq2_tr, df_tr = mp_hasse(q2_tr, 2, 1, 2), mp_hasse(f_con, 2, 1, 2)
        a1_s = ls_hensel_fn(lambda ys: ls_eval_mp(q2_tr, [{1: 1}, {0: 1}, ys], 2, 70), lambda ys: ls_eval_mp(dq2_tr, [{1: 1}, {0: 1}, ys], 2, 70), {kv: 1}, 64, 2)
        a2_s = ls_hensel_fn(lambda ys: ls_eval_mp(q2_tr, [{1: 1}, {0: 1}, ys], 2, 70), lambda ys: ls_eval_mp(dq2_tr, [{1: 1}, {0: 1}, ys], 2, 70), {kv: 1, kv + 1: 1}, 64, 2)
        assert a1_s != a2_s
        x_ub = {-(kv + 3): 1}
        y_ub = ls_hensel_fn(lambda ys: ls_eval_mp(f_con, [{1: 1}, x_ub, ys], 2, 110), lambda ys: ls_eval_mp(df_tr, [{1: 1}, x_ub, ys], 2, 110), {-(2 * kv + 5): 1}, 76, 2)
        vf_ub = ls_val(ls_eval_mp(f_con, [{1: 1}, x_ub, y_ub], 2, 44))
        assert ls_val(y_ub) == -(2 * kv + 5) and (vf_ub is None or vf_ub >= 44)
        # 12 non-tautological per-leaf live Laurent cross-evals for this pair!
        pts_a3 = [({0: 1}, {0: 1}, 0), ({mv: 1}, {0: 1}, 0), ({mv - kv: 1}, {mv: 1, mv + 1: 1}, 4 * mv + 1), ({mv - kv: 1}, {mv + 1: 1}, 4 * mv), ({0: 1}, {kv - 1: 1} if kv > 1 else {0: 1}, 4 * (kv - 1) if kv > 1 else 0), ({0: 1}, a1_s, 4 * kv + 2), ({0: 1}, a2_s, 4 * kv + 2), ({0: 1, 1: 1}, {kv: 1}, 4 * kv + 2), ({0: 1, 1: 1}, {kv: 1, kv + 1: 1}, 4 * kv + 2), ({1: 1}, {kv + 1: 1}, 4 * kv + 6), ({2: 1}, {kv + 2: 1}, 4 * kv + 10), ({}, {}, 4 * mv + 1)]
        prec_a3 = 56
        wp = prec_a3 + 6 * mv + 30
        ts, bs, ds, cs, c2s, tfls = {1: 1}, {kv: 1}, {mv - kv - 3: 1}, {mv: 1}, {2 * mv: 1}, {4 * mv + 1: 1}
        for xs, ys, ev in pts_a3:
            fs = ls_eval_mp(f_con, [ts, xs, ys], 2, wp)
            assert ls_val(fs) == ev
            bxs = ls_mul(bs, xs, 2, wp)
            q2s = ls_eval_mp(q2_tr, [ts, xs, ys], 2, wp)
            s4 = ls_c4_eval(ls_mul(ts, bxs, 2, wp), cs, 2, wp)
            s3s = ls_c4_eval(ls_mul(ts, ys, 2, wp), cs, 2, wp)
            sq = ls_c4_eval(q2s, c2s, 2, wp)
            d4s = ls_add(ls_pow(ls_mul(ts, bxs, 2, wp), 2, 2, wp), ls_mul(ts, c2s, 2, wp), 2, wp)
            s5 = ls_c4_eval(ls_mul({3: 1}, ls_mul(bxs, ys, 2, wp), 2, wp), d4s, 2, wp)
            h4ms, h4ps, b4s = s4["Hm"], s4["Hp"], s4["Bp"][1]
            h3mss, h3pss, b3ss = s3s["Hm"], s3s["Hp"], s3s["Bp"][1]
            hqms, hqps, bqs = sq["Hm"], sq["Hp"], sq["Bp"][1]
            h5ms, h5ps, b5s = s5["Hm"], s5["Hp"], s5["Bp"][1]
            w4hs = ls_mul(ls_pow(h4ms, 4, 2, wp), ls_pow(h5ps, 4, 2, wp), 2, wp)
            ucs = ls_mul(ls_mul(ls_div(ls_mul({3: 1}, ls_mul(ls_pow(bxs, 2, 2, wp), ls_pow(h4ms, 2, 2, wp), 2, wp), 2, wp), ls_pow(d4s, 2, 2, wp), 2, wp), ls_pow(h5ps, 4, 2, wp), 2, wp), q2s, 2, wp)
            e0s = ls_inv(ls_add(ls_add(ls_pow(ucs, 2, 2, wp), ucs, 2, wp), {0: 1}, 2, wp), 2, wp)
            e1s, e2s = ls_mul(ucs, e0s, 2, wp), ls_mul(ls_pow(ucs, 2, 2, wp), e0s, 2, wp)
            h4p8s, h4m8s, h3p8s, h3m8s, hqp4s, hqm4s, h5p8s, h5m8s = ls_pow(h4ps, 8, 2, wp), ls_pow(h4ms, 8, 2, wp), ls_pow(h3pss, 8, 2, wp), ls_pow(h3mss, 8, 2, wp), ls_pow(hqps, 4, 2, wp), ls_pow(hqms, 4, 2, wp), ls_pow(h5ps, 8, 2, wp), ls_pow(h5ms, 8, 2, wp)
            w1s, w2as, w2bs, w3s, w4s = ls_mul(ls_mul(h4p8s, h3p8s, 2, wp), hqp4s, 2, wp), ls_mul(ls_mul(h4p8s, h3p8s, 2, wp), hqm4s, 2, wp), ls_mul(h4p8s, h3m8s, 2, wp), ls_mul(h4m8s, h5m8s, 2, wp), ls_mul(h4m8s, h5p8s, 2, wp)
            oxys = ls_add({0: 1}, ls_mul({kv + 2: 1}, ls_mul(xs, ys, 2, wp), 2, wp), 2, wp)
            ox2y2s = ls_add({0: 1}, ls_add(ls_mul(ts, ls_pow(xs, 2, 2, wp), 2, wp), ls_mul(ts, ls_pow(ys, 2, 2, wp), 2, wp), 2, wp), 2, wp)
            n1s = w1s
            e1_ls = ls_add(ls_add(ls_mul(ls_mul(h4p8s, h3p8s, 2, wp), ls_mul(ts, ls_mul(ls_pow(hqps, 2, 2, wp), ls_pow(bqs, 2, 2, wp), 2, wp), 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ps, 6, 2, wp), ls_mul(h3p8s, ls_pow(hqps, 3, 2, wp), 2, wp), 2, wp), ls_mul(ts, ls_mul(ls_pow(b4s, 2, 2, wp), ls_mul(bqs, oxys, 2, wp), 2, wp), 2, wp), 2, wp), 2, wp), ls_add(ls_mul(ls_mul(ls_pow(h4ps, 4, 2, wp), ls_mul(h3p8s, hqp4s, 2, wp), 2, wp), ls_mul(ts, ls_mul(ls_pow(b4s, 4, 2, wp), ox2y2s, 2, wp), 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ps, 5, 2, wp), ls_mul(ls_pow(h3pss, 5, 2, wp), hqp4s, 2, wp), 2, wp), ls_mul(ls_mul({9: 1}, ls_pow(ds, 2, 2, wp), 2, wp), ls_mul(ls_pow(b4s, 3, 2, wp), ls_pow(b3ss, 3, 2, wp), 2, wp), 2, wp), 2, wp), 2, wp), 2, wp)
            n2as = ls_mul(ls_mul(ts, ls_mul(h4p8s, h3p8s, 2, wp), 2, wp), ls_mul(ls_pow(hqms, 2, 2, wp), ls_pow(bqs, 2, 2, wp), 2, wp), 2, wp)
            e2a_ls = ls_add(ls_add(ls_mul(ls_mul(ls_pow(h4ps, 6, 2, wp), ls_mul(h3p8s, ls_pow(hqms, 3, 2, wp), 2, wp), 2, wp), ls_mul(ts, ls_mul(ls_pow(b4s, 2, 2, wp), ls_mul(bqs, oxys, 2, wp), 2, wp), 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ps, 4, 2, wp), ls_mul(h3p8s, ls_pow(hqms, 2, 2, wp), 2, wp), 2, wp), ls_mul({2: 1}, ls_mul(ls_mul(ls_pow(b4s, 4, 2, wp), ls_pow(bqs, 2, 2, wp), 2, wp), ox2y2s, 2, wp), 2, wp), 2, wp), 2, wp), ls_add(ls_mul(ls_mul(ls_pow(h4ps, 5, 2, wp), ls_mul(ls_pow(h3pss, 5, 2, wp), ls_pow(hqms, 2, 2, wp), 2, wp), 2, wp), ls_mul(ls_mul({10: 1}, ls_pow(ds, 2, 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(b4s, 3, 2, wp), ls_pow(b3ss, 3, 2, wp), 2, wp), ls_pow(bqs, 2, 2, wp), 2, wp), 2, wp), 2, wp), n2as, 2, wp), 2, wp)
            r2bs = ls_mul(ts, ls_mul(b4s, b3ss, 2, wp), 2, wp)
            q2bes = ls_add(ls_mul(ls_mul(ts, ls_mul(h4ps, h3mss, 2, wp), 2, wp), r2bs, 2, wp), ls_mul(ls_add({0: 1}, ls_mul(ts, xs, 2, wp), 2, wp), ls_pow(r2bs, 2, 2, wp), 2, wp), 2, wp)
            s2bs = ls_mul(ts, ls_pow(r2bs, 2, 2, wp), 2, wp)
            n2bs = ls_mul({5: 1}, ls_mul(h4p8s, ls_mul(ls_pow(h3mss, 4, 2, wp), ls_pow(b3ss, 4, 2, wp), 2, wp), 2, wp), 2, wp)
            e2b_ls = ls_add(ls_add(ls_mul(ls_mul(ls_pow(h4ps, 4, 2, wp), ls_pow(h3mss, 4, 2, wp), 2, wp), ls_pow(q2bes, 2, 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ps, 4, 2, wp), ls_pow(h3mss, 4, 2, wp), 2, wp), ls_mul(ls_mul(s2bs, ls_add(ls_mul(ls_pow(h4ps, 2, 2, wp), ls_pow(h3mss, 2, 2, wp), 2, wp), q2bes, 2, wp), 2, wp), oxys, 2, wp), 2, wp), 2, wp), ls_add(ls_add(ls_mul(ls_mul(ls_pow(h4ps, 4, 2, wp), ls_pow(h3mss, 4, 2, wp), 2, wp), ls_mul(ls_pow(s2bs, 2, 2, wp), ox2y2s, 2, wp), 2, wp), ls_mul(ls_mul({4: 1}, ls_pow(xs, 2, 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ps, 7, 2, wp), ls_pow(h3mss, 7, 2, wp), 2, wp), r2bs, 2, wp), 2, wp), 2, wp), n2bs, 2, wp), 2, wp)
            r3s = ls_mul(ts, ls_mul(ls_pow(h4ms, 2, 2, wp), b5s, 2, wp), 2, wp)
            q3es = ls_add(ls_mul(ls_mul(ts, ls_mul(h4ms, h5ms, 2, wp), 2, wp), r3s, 2, wp), ls_mul(ls_add({0: 1}, ls_mul(ts, xs, 2, wp), 2, wp), ls_pow(r3s, 2, 2, wp), 2, wp), 2, wp)
            s3s_v = ls_mul(ts, ls_pow(r3s, 2, 2, wp), 2, wp)
            n3s = ls_mul({9: 1}, ls_mul(h4m8s, ls_mul(ls_pow(h5ms, 4, 2, wp), ls_mul(ls_pow(b4s, 4, 2, wp), ls_pow(b5s, 4, 2, wp), 2, wp), 2, wp), 2, wp), 2, wp)
            e3_ls = ls_add(ls_add(ls_mul(ls_mul(ls_pow(h4ms, 4, 2, wp), ls_pow(h5ms, 4, 2, wp), 2, wp), ls_pow(q3es, 2, 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ms, 4, 2, wp), ls_pow(h5ms, 4, 2, wp), 2, wp), ls_mul(ls_mul(s3s_v, ls_add(ls_mul(ls_pow(h4ms, 2, 2, wp), ls_pow(h5ms, 2, 2, wp), 2, wp), q3es, 2, wp), 2, wp), oxys, 2, wp), 2, wp), 2, wp), ls_add(ls_add(ls_mul(ls_mul(ls_pow(h4ms, 4, 2, wp), ls_pow(h5ms, 4, 2, wp), 2, wp), ls_mul(ls_pow(s3s_v, 2, 2, wp), ox2y2s, 2, wp), 2, wp), ls_mul(ls_mul({4: 1}, ls_pow(xs, 2, 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ms, 7, 2, wp), ls_pow(h5ms, 7, 2, wp), 2, wp), r3s, 2, wp), 2, wp), 2, wp), n3s, 2, wp), 2, wp)
            n4s = ls_mul({3: 1}, ls_mul(ls_mul(ls_pow(h4ms, 4, 2, wp), h5p8s, 2, wp), ls_mul(ls_pow(b4s, 4, 2, wp), e0s, 2, wp), 2, wp), 2, wp)
            e4_ls = ls_add(ls_add(ls_mul(ls_add({0: 1}, w4s, 2, wp), e2s, 2, wp), ls_mul(ls_mul(w4hs, ls_add({0: 1}, w4hs, 2, wp), 2, wp), e1s, 2, wp), 2, wp), ls_add(ls_add(ls_mul(ls_mul({kv + 2: 1}, ls_mul(xs, ys, 2, wp), 2, wp), ls_mul(w4hs, e1s, 2, wp), 2, wp), ls_mul(ls_mul(ts, ls_add(ls_pow(xs, 2, 2, wp), ls_pow(ys, 2, 2, wp), 2, wp), 2, wp), ls_mul(w4s, e0s, 2, wp), 2, wp), 2, wp), ls_add(ls_mul(ls_mul({2: 1}, ls_pow(xs, 2, 2, wp), 2, wp), ls_mul(ls_mul(ls_pow(h4ms, 5, 2, wp), ls_pow(h5ps, 5, 2, wp), 2, wp), ls_mul(ls_pow(b5s, 3, 2, wp), e0s, 2, wp), 2, wp), 2, wp), n4s, 2, wp), 2, wp), 2, wp)
            ws_t, ns_t, es_t = {}, {}, {}
            for wj, nj, ej in [(w1s, n1s, e1_ls), (w2as, n2as, e2a_ls), (w2bs, n2bs, e2b_ls), (w3s, n3s, e3_ls), (w4s, n4s, e4_ls)]:
                assert (ls_val(nj) is None or ls_val(nj) >= 0) and (ls_val(ej) is None or ls_val(ej) >= 1)
                assert ls_trim(ls_div(ls_mul(nj, fs, 2, prec_a3 + 4 * mv + 6), tfls, 2, prec_a3), prec_a3) == ls_trim(ls_add(wj, ej, 2, prec_a3), prec_a3)
                ws_t, ns_t, es_t = ls_add(ws_t, wj, 2, prec_a3), ls_add(ns_t, nj, 2, prec_a3), ls_add(es_t, ej, 2, prec_a3)
            assert ls_trim(ws_t, prec_a3) == {0: 1}
            assert ls_trim(ls_div(ns_t, ls_add({0: 1}, es_t, 2, prec_a3 + 4), 2, prec_a3), prec_a3 - (4 * mv + 1)) == ls_trim(ls_div(tfls, fs, 2, prec_a3), prec_a3 - (4 * mv + 1))
    # Formal Rank-3 lex valuation audit on BOSS-R31-A3 (10 regimes):
    vt, vb, vd, vc = (0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 3)
    for vx, vy, vq in [((0, 0, 0), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 2, 0)), ((0, 0, 0), (0, 1, 0), (0, 2, 1)), ((0, 0, 0), (0, 1, 0), (5, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 2, 2)), ((0, 0, 1), (0, 1, 1), (0, 2, 3)), ((1, 0, 3), (0, 0, 0), (0, 0, 0)), ((1, 0, 3), (1, 1, 4), (2, 2, 6)), ((1, 0, 3), (1, 1, 3), (2, 2, 7)), ((5, 0, 0), (5, 0, 0), (10, 0, 0))]:
        vbx = lex_add(vb, vx)
        vsk = lex_add(vt, lex_scale(vbx, 2))
        vh4m, vh4p, vb4 = lex_c4_char2(lex_sub(lex_add(vt, vbx), vc))
        vh3ms, vh3ps, vb3s = lex_c4_char2(lex_sub(lex_add(vt, vy), vc))
        vhqm, vhqp, vbq = lex_c4_char2(lex_sub(vq, lex_scale(vc, 2)))
        vh5m, vh5p, vb5 = lex_c4_char2(lex_sub(lex_add(lex_add(vt, vh4m), vy), vbx))
        vw4h = lex_add(lex_scale(vh4m, 4), lex_scale(vh5p, 4))
        vuc = lex_sub(lex_add(vw4h, vq), vsk)
        vkc = lex_min([lex_scale(vuc, 2), vuc, (0, 0, 0)])
        ve0, ve1, ve2 = lex_sub((0, 0, 0), vkc), lex_sub(vuc, vkc), lex_sub(lex_scale(vuc, 2), vkc)
        assert lex_add(lex_min([lex_scale(vh4p, 8), lex_add(lex_scale(vh4m, 8), lex_scale(vh5m, 8))]), ve2) >= vt
        assert lex_add(lex_add(vw4h, lex_min([lex_scale(vh4p, 4), lex_add(lex_scale(vh4m, 4), lex_scale(vh5m, 4))])), ve1) >= vt
        assert lex_add(lex_scale(vt, 2), lex_add(lex_scale(vx, 2), lex_add(lex_scale(vh4m, 5), lex_add(lex_scale(vh5p, 5), lex_add(lex_scale(vb5, 3), ve0))))) >= vt
        assert lex_add(lex_add(lex_scale(vh4p, 8), lex_scale(vh3ps, 8)), lex_scale(vhqp, 4)) >= (0, 0, 0)
        assert lex_add(lex_add(vt, lex_add(lex_scale(vh4p, 8), lex_scale(vh3ps, 8))), lex_add(lex_scale(vhqm, 2), lex_scale(vbq, 2))) >= vt
        assert lex_add(lex_scale(vt, 5), lex_add(lex_scale(vh4p, 8), lex_add(lex_scale(vh3ms, 4), lex_scale(vb3s, 4)))) >= vt
        assert lex_add(lex_scale(vt, 9), lex_add(lex_scale(vh4m, 8), lex_add(lex_scale(vh5m, 4), lex_add(lex_scale(vb4, 4), lex_scale(vb5, 4))))) >= vt
        assert lex_add(lex_scale(vt, 3), lex_add(lex_scale(vh4m, 4), lex_add(lex_scale(vh5p, 8), lex_add(lex_scale(vb4, 4), ve0)))) >= vt
        assert lex_add(lex_add(lex_scale(vt, 9), lex_scale(vd, 2)), lex_add(lex_scale(vb4, 3), lex_scale(vb3s, 3))) >= vt


def run_suite6_r31_bosses():
    ok = 0
    verify_boss_r31_a1_full()
    ok = ok + 1
    verify_boss_r31_a2_full()
    ok = ok + 1
    verify_boss_r31_a3_full()
    ok = ok + 1
    return ok


def main():
    s1 = run_suite1_a1a2_smallp_char2()
    s2 = run_suite2_allp_tame_catalan()
    s3 = run_suite3_w2_below_2p()
    s4 = run_suite4_wild_2p_p2_and_w1()
    s5 = run_suite5_r30_bosses()
    s6 = run_suite6_r31_bosses()
    total = s1 + s2 + s3 + s4 + s5 + s6
    print(
        "VERIFY_P1_PHI2_2P_SMALLP_WILD_PASS"
        + " s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " s5=" + str(s5)
        + " s6=" + str(s6)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
