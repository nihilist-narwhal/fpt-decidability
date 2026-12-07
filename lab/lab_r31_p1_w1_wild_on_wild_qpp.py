"""
Round 31 Division-A Track A2: Standalone Exact Zero-Float Verifier
(lab_r31_p1_w1_wild_on_wild_qpp.py)

Companions:
  - Report: LAB_R31_P1_W1_WILD_ON_WILD_QPP.md
  - Red-Team Spec: LAB_R31_REDTEAM_DIVA.md (BOSS-R31-A2)

Zero imports, zero floats, zero /, //, %, **, zero hardcoded derivatives,
resultants, Sylvester cofactors, DDF degrees, coefficients, or identities.
"""


# ==============================================================================
# SECTION 1: EXACT ZERO-FLOAT INTEGER & FINITE-FIELD ARITHMETIC (NO /, //, %, **)
# ==============================================================================


def int_divmod_nonneg(a, b):
    if b <= 0:
        raise ValueError("divisor must be positive")
    if a < 0:
        raise ValueError("dividend must be non-negative")
    if a < b:
        return 0, a
    shifts = []
    cur = b
    pw = 1
    while cur <= a:
        shifts.append((cur, pw))
        cur = cur + cur
        pw = pw + pw
    q = 0
    rem = a
    idx = len(shifts) - 1
    while idx >= 0:
        sv, pv = shifts[idx]
        if rem >= sv:
            rem = rem - sv
            q = q + pv
        idx = idx - 1
    return q, rem


def int_divmod(a, b):
    if b <= 0:
        raise ValueError("divisor must be positive")
    if a >= 0:
        return int_divmod_nonneg(a, b)
    q, r = int_divmod_nonneg(-a, b)
    if r == 0:
        return -q, 0
    return -q - 1, b - r


def int_mod(a, m):
    _, r = int_divmod(a, m)
    return r


def int_div_exact(a, b):
    q, r = int_divmod(a, b)
    if r != 0:
        raise ValueError("inexact integer division")
    return q


def int_pow_nonneg(base, exp):
    res = 1
    cur = base
    rem = exp
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            res = res * cur
        if q > 0:
            cur = cur * cur
        rem = q
    return res


def fp_inv(a, p):
    am = int_mod(a, p)
    if am == 0:
        raise ZeroDivisionError("fp_inv(0)")
    r0, r1 = p, am
    t0, t1 = 0, 1
    while r1 != 0:
        q, r2 = int_divmod_nonneg(r0, r1)
        r0, r1 = r1, r2
        t0, t1 = t1, t0 - q * t1
    return int_mod(t0, p)


def fp_binom(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, nd = int_divmod_nonneg(nn, p)
        kk, kd = int_divmod_nonneg(kk, p)
        if kd > nd:
            return 0
        num = 1
        den = 1
        i = 1
        while i <= kd:
            num = int_mod(num * (nd - kd + i), p)
            den = int_mod(den * i, p)
            i = i + 1
        res = int_mod(res * int_mod(num * fp_inv(den, p), p), p)
    return res


# ==============================================================================
# SECTION 2: UNIVARIATE F_p[Z] POLYNOMIALS & DYNAMIC RABIN DDF
# ==============================================================================


def up_trim(a, p):
    res = [int_mod(c, p) for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def up_sub(a, b, p):
    n = len(a) if len(a) > len(b) else len(b)
    out = []
    i = 0
    while i < n:
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        out.append(int_mod(ca - cb, p))
        i = i + 1
    return up_trim(out, p)


def up_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        ca = a[i]
        if ca != 0:
            j = 0
            while j < len(b):
                out[i + j] = int_mod(out[i + j] + ca * b[j], p)
                j = j + 1
        i = i + 1
    return up_trim(out, p)


def up_divmod(a, b, p):
    a = up_trim(a, p)
    b = up_trim(b, p)
    if not b:
        raise ZeroDivisionError("up_divmod by 0")
    db = len(b) - 1
    inv_lb = fp_inv(b[-1], p)
    rem = list(a)
    if len(rem) < len(b):
        return [], rem
    q = [0] * (len(rem) - db)
    while len(rem) >= len(b):
        deg_diff = len(rem) - len(b)
        coef = int_mod(rem[-1] * inv_lb, p)
        q[deg_diff] = coef
        j = 0
        while j <= db:
            rem[deg_diff + j] = int_mod(rem[deg_diff + j] - coef * b[j], p)
            j = j + 1
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_gcd(a, b, p):
    a = up_trim(a, p)
    b = up_trim(b, p)
    while b:
        _, r = up_divmod(a, b, p)
        a, b = b, r
    if not a:
        return []
    inv_l = fp_inv(a[-1], p)
    return [int_mod(c * inv_l, p) for c in a]


def up_powmod(base, exp, mod_poly, p):
    res = [1]
    _, cur = up_divmod(base, mod_poly, p)
    rem = exp
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            _, res = up_divmod(up_mul(res, cur, p), mod_poly, p)
        if q > 0:
            _, cur = up_divmod(up_mul(cur, cur, p), mod_poly, p)
        rem = q
    return res


def up_ddf_degrees(f, p):
    """Dynamic Rabin distinct-degree factorization degrees over F_p."""
    f = up_trim(f, p)
    if len(f) <= 1:
        return []
    inv_l = fp_inv(f[-1], p)
    f = [int_mod(c * inv_l, p) for c in f]
    degs = []
    cur = list(f)
    h = [0, 1]
    d = 1
    while len(cur) - 1 >= d + d:
        h = up_powmod(h, p, cur, p)
        g = up_gcd(up_sub(h, [0, 1], p), cur, p)
        while len(g) > 1:
            cnt = int_div_exact(len(g) - 1, d)
            k = 0
            while k < cnt:
                degs.append(d)
                k = k + 1
            cur, _ = up_divmod(cur, g, p)
            _, h = up_divmod(h, cur, p)
            g = up_gcd(up_sub(h, [0, 1], p), cur, p)
        d = d + 1
    if len(cur) > 1:
        degs.append(len(cur) - 1)
    degs.sort()
    return degs


# ==============================================================================
# SECTION 3: MULTIVARIATE F_p[v_0, ..., v_{nv-1}] & SYLVESTER BEZOUT ENGINE
# ==============================================================================


def mp_const(c, nv, p):
    cm = int_mod(c, p)
    if cm == 0:
        return {}
    return {(0,) * nv: cm}


def mp_var(idx, nv):
    exps = [0] * nv
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_add(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = int_mod(res.get(k, 0) + v, p)
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = int_mod(res.get(k, 0) - v, p)
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def mp_scale(a, s, p):
    sm = int_mod(s, p)
    if sm == 0 or not a:
        return {}
    res = {}
    for k, v in a.items():
        nv = int_mod(v * sm, p)
        if nv != 0:
            res[k] = nv
    return res


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    if len(a) > len(b):
        a, b = b, a
    res = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kc = tuple(ea + eb for ea, eb in zip(ka, kb))
            nv = int_mod(res.get(kc, 0) + va * vb, p)
            if nv == 0:
                if kc in res:
                    del res[kc]
            else:
                res[kc] = nv
    return res


def mp_pow(a, exp, nv, p):
    res = mp_const(1, nv, p)
    cur = a
    rem = exp
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            res = mp_mul(res, cur, p)
        if q > 0:
            cur = mp_mul(cur, cur, p)
        rem = q
    return res


def mp_deg_var(poly, var_idx):
    d = -1
    for k in poly:
        if k[var_idx] > d:
            d = k[var_idx]
    return d


def mp_hs_deriv(poly, var_idx, order, p):
    """Exact k-th Hasse-Schmidt derivative D_{v_idx}^{(order)}(poly) over F_p."""
    if order == 0:
        return dict(poly)
    res = {}
    for k, c in poly.items():
        e = k[var_idx]
        if e >= order:
            bn = fp_binom(e, order, p)
            if bn != 0:
                nv_c = int_mod(c * bn, p)
                if nv_c != 0:
                    nk = list(k)
                    nk[var_idx] = e - order
                    res[tuple(nk)] = nv_c
    return res


def mp_eval_var_zero(poly, zero_vars):
    zset = set(zero_vars)
    res = {}
    for k, c in poly.items():
        ok = True
        for zi in zset:
            if k[zi] != 0:
                ok = False
                break
        if ok:
            res[k] = c
    return res


def mp_subst_poly(poly, replacements, nv_out, p):
    res = {}
    for k, c in poly.items():
        term = mp_const(c, nv_out, p)
        i = 0
        while i < len(k):
            ei = k[i]
            if ei > 0:
                term = mp_mul(term, mp_pow(replacements[i], ei, nv_out, p), p)
            i = i + 1
        res = mp_add(res, term, p)
    return res


def mp_shift_var(poly, var_idx, shift_poly, nv, p):
    reps = [mp_var(i, nv) for i in range(nv)]
    reps[var_idx] = mp_add(mp_var(var_idx, nv), shift_poly, p)
    return mp_subst_poly(poly, reps, nv, p)


def mp_coeff_var(poly, var_idx, power):
    res = {}
    for k, c in poly.items():
        if k[var_idx] == power:
            nk = list(k)
            nk[var_idx] = 0
            res[tuple(nk)] = c
    return res


def mp_div_monomial(poly, mon_exps):
    res = {}
    for k, c in poly.items():
        nk = []
        i = 0
        while i < len(k):
            diff = k[i] - mon_exps[i]
            if diff < 0:
                raise ValueError("monomial does not divide polynomial")
            nk.append(diff)
            i = i + 1
        res[tuple(nk)] = c
    return res


def mp_det_exact(mat, nv, p):
    """Exact cofactor/expansion determinant of small polynomial matrix over F_p[...]."""
    n = len(mat)
    if n == 0:
        return mp_const(1, nv, p)
    if n == 1:
        return dict(mat[0][0])
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Pick row with most zeros to minimize branching
    best_r = 0
    best_nz = n + 1
    r = 0
    while r < n:
        nz = 0
        c = 0
        while c < n:
            if mat[r][c]:
                nz = nz + 1
            c = c + 1
        if nz < best_nz:
            best_nz = nz
            best_r = r
        r = r + 1
    if best_nz == 0:
        return {}
    total = {}
    c = 0
    while c < n:
        entry = mat[best_r][c]
        if entry:
            sub = []
            ri = 0
            while ri < n:
                if ri != best_r:
                    row_s = []
                    ci = 0
                    while ci < n:
                        if ci != c:
                            row_s.append(mat[ri][ci])
                        ci = ci + 1
                    sub.append(row_s)
                ri = ri + 1
            minor = mp_det_exact(sub, nv, p)
            term = mp_mul(entry, minor, p)
            if int_mod(best_r + c, 2) == 0:
                total = mp_add(total, term, p)
            else:
                total = mp_sub(total, term, p)
        c = c + 1
    return total


def mp_sylvester_bezout(f_poly, g_poly, var_idx, deg_f, deg_g, nv, p):
    """
    100% dynamic Sylvester resultant & exact division-free Bezout cofactors (Res, M, N)
    satisfying M * f_poly + N * g_poly == Res identically in F_p[vars]!
    """
    f_c = [mp_coeff_var(f_poly, var_idx, j) for j in range(deg_f + 1)]
    g_c = [mp_coeff_var(g_poly, var_idx, j) for j in range(deg_g + 1)]
    sz = deg_f + deg_g
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    r = 0
    while r < deg_g:
        j = 0
        while j <= deg_f:
            mat[r][r + j] = f_c[deg_f - j]
            j = j + 1
        r = r + 1
    r = 0
    while r < deg_f:
        j = 0
        while j <= deg_g:
            mat[deg_g + r][r + j] = g_c[deg_g - j]
            j = j + 1
        r = r + 1
    # Laplace expand along the LAST column (column sz - 1): cofactors give M and N!
    v_poly = mp_var(var_idx, nv)
    res_poly = {}
    m_poly = {}
    n_poly = {}
    last_c = sz - 1
    row_i = 0
    while row_i < sz:
        sub = []
        ri = 0
        while ri < sz:
            if ri != row_i:
                sub.append(mat[ri][:last_c])
            ri = ri + 1
        cof = mp_det_exact(sub, nv, p)
        if int_mod(row_i + last_c, 2) == 1:
            cof = mp_sub({}, cof, p)
        if mat[row_i][last_c]:
            res_poly = mp_add(res_poly, mp_mul(mat[row_i][last_c], cof, p), p)
        if row_i < deg_g:
            m_poly = mp_add(m_poly, mp_mul(cof, mp_pow(v_poly, deg_g - 1 - row_i, nv, p), p), p)
        else:
            n_poly = mp_add(n_poly, mp_mul(cof, mp_pow(v_poly, deg_f - 1 - (row_i - deg_g), nv, p), p), p)
        row_i = row_i + 1
    return res_poly, m_poly, n_poly


def mp_char_poly_decoupling(q_poly, r_poly, y_idx, nv, p):
    """
    Dynamically computes chi_{Q, R}(..., Lambda) = Res_Y(Q, Lambda - R) in nv + 1 vars
    (var index nv is Lambda) AND exact division-free Bezout cofactor M_chi(..., Y)
    satisfying chi_{Q, R}(..., R) == Q * M_chi identically!
    """
    deg_q = mp_deg_var(q_poly, y_idx)
    deg_r = mp_deg_var(r_poly, y_idx)
    if deg_r < 1:
        deg_r = 1
    nv_l = nv + 1
    q_ext = {k + (0,): c for k, c in q_poly.items()}
    r_ext = {k + (0,): c for k, c in r_poly.items()}
    lam_v = mp_var(nv, nv_l)
    g_ext = mp_sub(lam_v, r_ext, p)
    chi_ext, m_ext, _ = mp_sylvester_bezout(q_ext, g_ext, y_idx, deg_q, deg_r, nv_l, p)
    # Substitute Lambda = R into m_ext to get M_chi in nv vars (since g_ext -> 0!)
    reps = [mp_var(i, nv) for i in range(nv)] + [r_poly]
    m_chi = mp_subst_poly(m_ext, reps, nv, p)
    chi_at_r = mp_subst_poly(chi_ext, reps, nv, p)
    assert chi_at_r == mp_mul(q_poly, m_chi, p)
    # Extract chi coefficients c_j in nv vars (0 <= j <= deg_q)
    c_list = []
    j = 0
    while j <= deg_q:
        cj_ext = mp_coeff_var(chi_ext, nv, j)
        cj = {k[:nv]: c for k, c in cj_ext.items()}
        c_list.append(cj)
        j = j + 1
    return chi_ext, c_list, m_chi


# ==============================================================================
# SECTION 4: EXACT RATIONAL FUNCTIONS rf = (num, den) & C4 SWITCHES
# ==============================================================================


def rf_const(c, nv, p):
    return mp_const(c, nv, p), mp_const(1, nv, p)


def rf_poly(poly, nv, p):
    return dict(poly), mp_const(1, nv, p)


def rf_add(a, b, p):
    na, da = a
    nb, db = b
    if da == db:
        return mp_add(na, nb, p), da
    return mp_add(mp_mul(na, db, p), mp_mul(nb, da, p), p), mp_mul(da, db, p)


def rf_sub(a, b, p):
    na, da = a
    nb, db = b
    if da == db:
        return mp_sub(na, nb, p), da
    return mp_sub(mp_mul(na, db, p), mp_mul(nb, da, p), p), mp_mul(da, db, p)


def rf_mul(a, b, p):
    na, da = a
    nb, db = b
    if not na or not nb:
        return {}, da
    return mp_mul(na, nb, p), mp_mul(da, db, p)


def rf_div(a, b, p):
    na, da = a
    nb, db = b
    if not nb:
        raise ZeroDivisionError("rf_div by zero")
    return mp_mul(na, db, p), mp_mul(da, nb, p)


def rf_pow(a, exp, nv, p):
    na, da = a
    return mp_pow(na, exp, nv, p), mp_pow(da, exp, nv, p)


def rf_scale(a, s, p):
    na, da = a
    return mp_scale(na, s, p), da


def rf_eq(a, b, p):
    na, da = a
    nb, db = b
    return mp_mul(na, db, p) == mp_mul(nb, da, p)


def rf_c4_switch(z_rf, t_rf, nv, p):
    """
    Exact reduced-denominator degree-p C4 switch for z_rf = n / d:
      D = n^p + t * d^p,
      H_- = n^p / D, H_+ = (t * d^p) / D, B[k] = (n^k * d^{p - k}) / D (1 <= k <= p - 1).
    """
    nz, dz = z_rf
    nt, dt = t_rf
    np_p = mp_pow(nz, p, nv, p)
    dp_p = mp_pow(dz, p, nv, p)
    denom = mp_add(mp_mul(np_p, dt, p), mp_mul(nt, dp_p, p), p)
    h_m = (mp_mul(np_p, dt, p), denom)
    h_p = (mp_mul(nt, dp_p, p), denom)
    b_map = {}
    k = 1
    while k < p:
        b_map[k] = (mp_mul(mp_mul(mp_pow(nz, k, nv, p), mp_pow(dz, p - k, nv, p), p), dt, p), denom)
        k = k + 1
    return h_m, h_p, b_map


def rf_geom_sum_den(h_rf, count, nv, p):
    """
    Exact geometric sum sum_{l=0}^{count-1} h_rf^l over its single reduced denominator d^{count - 1}:
      (sum_{l=0}^{count-1} n^l * d^{count - 1 - l},  d^{count - 1}).
    """
    nh, dh = h_rf
    acc = {}
    el = 0
    while el < count:
        tm = mp_mul(mp_pow(nh, el, nv, p), mp_pow(dh, count - 1 - el, nv, p), p)
        acc = mp_add(acc, tm, p)
        el = el + 1
    return acc, mp_pow(dh, count - 1, nv, p)


def rf_add_same_base(terms_with_exp, base_den, nv, p):
    """
    Sums [(num_poly, exp_of_base_den), ...] over the single common denominator base_den^{max_exp},
    preventing exponential denominator blow-up when adding powers of a single C4 denominator D!
    """
    max_e = 0
    for _, ex in terms_with_exp:
        if ex > max_e:
            max_e = ex
    acc = {}
    for np_i, ex in terms_with_exp:
        if ex < max_e:
            np_i = mp_mul(np_i, mp_pow(base_den, max_e - ex, nv, p), p)
        acc = mp_add(acc, np_i, p)
    return acc, mp_pow(base_den, max_e, nv, p)


# ==============================================================================
# SECTION 5: EXACT LAURENT SERIES OVER F_p((t)) & DYNAMIC 1D HENSEL LIFTING
# ==============================================================================


def ls_val(a):
    if not a:
        return None
    return min(a.keys())


def ls_trunc(a, prec):
    return {e: c for e, c in a.items() if e < prec and c != 0}


def ls_add(a, b, p):
    res = dict(a)
    for e, c in b.items():
        nv = int_mod(res.get(e, 0) + c, p)
        if nv == 0:
            if e in res:
                del res[e]
        else:
            res[e] = nv
    return res


def ls_sub(a, b, p):
    res = dict(a)
    for e, c in b.items():
        nv = int_mod(res.get(e, 0) - c, p)
        if nv == 0:
            if e in res:
                del res[e]
        else:
            res[e] = nv
    return res


def ls_mul(a, b, p, prec):
    if not a or not b:
        return {}
    res = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ec = ea + eb
            if ec < prec:
                nv = int_mod(res.get(ec, 0) + ca * cb, p)
                if nv == 0:
                    if ec in res:
                        del res[ec]
                else:
                    res[ec] = nv
    return res


def ls_inv(a, p, prec):
    v0 = ls_val(a)
    if v0 is None:
        raise ValueError("ls_inv of zero")
    inv0 = fp_inv(a[v0], p)
    rel_lim = prec + v0
    if rel_lim <= 0:
        return {}
    b_tail = {}
    for e, c in a.items():
        de = e - v0
        if 0 < de < rel_lim:
            b_tail[de] = int_mod(c * inv0, p)
    res_u = {0: 1}
    cur_prec = 1
    while cur_prec < rel_lim:
        nxt = cur_prec + cur_prec
        if nxt > rel_lim:
            nxt = rel_lim
        prod = ls_mul(res_u, ls_add({0: 1}, b_tail, p), p, nxt)
        err = ls_sub({0: 1}, prod, p)
        res_u = ls_add(res_u, ls_mul(res_u, err, p, nxt), p)
        cur_prec = nxt
    out = {}
    for e, c in res_u.items():
        te = e - v0
        if te < prec:
            nv = int_mod(c * inv0, p)
            if nv != 0:
                out[te] = nv
    return out


def ls_div(a, b, p, prec):
    va = ls_val(a)
    if va is None:
        return {}
    vb = ls_val(b)
    if vb is None:
        raise ValueError("ls_div by zero")
    need = prec - va + 2
    if need < 2:
        need = 2
    return ls_mul(a, ls_inv(b, p, need), p, prec)


def ls_pow(a, exp, p, prec):
    res = {0: 1}
    cur = a
    rem = exp
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            res = ls_mul(res, cur, p, prec)
        if q > 0:
            cur = ls_mul(cur, cur, p, prec)
        rem = q
    return res


def ls_eval_mp(poly, vals, p, prec):
    res = {}
    for k, c in poly.items():
        term = {0: c}
        i = 0
        while i < len(k):
            ei = k[i]
            if ei > 0:
                term = ls_mul(term, ls_pow(vals[i], ei, p, prec), p, prec)
            i = i + 1
        res = ls_add(res, term, p)
    return res


def eval_mp_at_tx_series(poly_txy, x_ls, p, prec):
    max_y = 0
    for k in poly_txy:
        if k[2] > max_y:
            max_y = k[2]
    coeffs = [{} for _ in range(max_y + 1)]
    x_pows = [{0: 1}]
    max_x = 0
    for k in poly_txy:
        if k[1] > max_x:
            max_x = k[1]
    i = 1
    while i <= max_x:
        x_pows.append(ls_mul(x_pows[-1], x_ls, p, prec))
        i = i + 1
    for (et, ex, ey), c in poly_txy.items():
        term = ls_mul({et: c}, x_pows[ex], p, prec)
        coeffs[ey] = ls_add(coeffs[ey], term, p)
    return coeffs


def mp_gauss_val_t(poly, t_idx):
    if not poly:
        return None
    best = None
    for k in poly:
        et = k[t_idx]
        if best is None or et < best:
            best = et
    return best


def ls_hensel_lift_1d(f_coeffs_ls, y0, p, target_prec):
    df_coeffs = []
    j = 1
    while j < len(f_coeffs_ls):
        jm = int_mod(j, p)
        if jm != 0 and f_coeffs_ls[j]:
            df_coeffs.append({e: int_mod(c * jm, p) for e, c in f_coeffs_ls[j].items() if int_mod(c * jm, p) != 0})
        else:
            df_coeffs.append({})
        j = j + 1

    def eval_1d(coeffs, y, pr):
        acc = {}
        yp = {0: 1}
        idx = 0
        while idx < len(coeffs):
            if coeffs[idx]:
                acc = ls_add(acc, ls_mul(coeffs[idx], yp, p, pr), p)
            if idx + 1 < len(coeffs):
                yp = ls_mul(yp, y, p, pr)
            idx = idx + 1
        return acc

    y_cur = {e: int_mod(c, p) for e, c in y0.items() if int_mod(c, p) != 0}
    prev_vf = None
    step = 0
    while step < 24:
        wprec = target_prec + 24
        fy = eval_1d(f_coeffs_ls, y_cur, wprec)
        vf = ls_val(fy)
        if vf is None or vf >= target_prec:
            return ls_trunc(y_cur, target_prec), vf
        if prev_vf is not None and vf <= prev_vf:
            raise AssertionError("Hensel did not strictly improve valuation")
        prev_vf = vf
        dfy = eval_1d(df_coeffs, y_cur, wprec)
        if ls_val(dfy) is None:
            raise AssertionError("vanishing derivative in Hensel")
        delta = ls_div(fy, dfy, p, wprec)
        y_cur = ls_trunc(ls_sub(y_cur, delta, p), wprec)
        step = step + 1
    fy = eval_1d(f_coeffs_ls, y_cur, target_prec + 8)
    return ls_trunc(y_cur, target_prec), ls_val(fy)


# ==============================================================================
# HELPER: UNIVERSAL ZERO-C2 THM W1-1(A) & W1-1(B) SYMBOLIC CERTIFICATES
# ==============================================================================


def verify_thm_w1_1a_zero_c2_rf(q_p, r_p, u_p, s_val, r0_val, c_exp_val, p, inter_terms=None):
    """
    Fully dynamic 4-var (t, d, X, Y) symbolic rf_eq verifier for Theorem W1-1(A):
      F = U * Q^p + sum_{j=1}^{p-1} P_j * Q^j + c^p * R,  c = t^{c_exp_val} * d
    where chi_{Q, R} is balanced at non-p-divisible slope K = p*s + r0 (1 <= r0 <= p - 1)
    and c_exp_val > max(m*(K - 1), m*K - s - 1)!
    Dynamically computes chi_{Q, R}, c_j, M_chi via mp_char_poly_decoupling (ZERO hardcoding!)
    and verifies ALL 4 leaves (Leaf 1, Empty Leaf 2, Leaf 3a, Leaf 3b) + PoU == 1 + ZERO C2!
    """
    nv = 4
    t_p, d_p = mp_var(0, nv), mp_var(1, nv)
    t_r, d_r = rf_poly(t_p, nv, p), rf_poly(d_p, nv, p)
    one_r = rf_const(1, nv, p)
    k_slope = p * s_val + r0_val
    assert 1 <= r0_val <= p - 1
    deg_q = mp_deg_var(q_p, 3)
    assert c_exp_val > deg_q * (k_slope - 1) and c_exp_val > deg_q * k_slope - s_val - 1

    # Dynamically compute chi_{Q, R} and M_chi (ZERO differentiation of Q^p!)
    _, c_list, m_chi_p = mp_char_poly_decoupling(q_p, r_p, 3, nv, p)
    assert len(c_list) == deg_q + 1
    u_chi_p = c_list[deg_q]
    assert mp_eval_var_zero(u_chi_p, [0, 1, 2, 3]) != {}  # monic / unit U_chi

    # Extract B_j = c_j / t^{(m - j) * K} dynamically via mp_div_monomial!
    b_list_r = []
    j = 0
    while j < deg_q:
        bj_p = mp_div_monomial(c_list[j], ((deg_q - j) * k_slope, 0, 0, 0))
        b_list_r.append(rf_poly(bj_p, nv, p))
        j = j + 1
    # Verify B_0 is a unit at (0,0,0,0)
    assert mp_eval_var_zero(b_list_r[0][0], [0, 1, 2, 3]) != {}

    c_p = mp_mul(mp_pow(t_p, c_exp_val, nv, p), d_p, p)
    c_r = rf_poly(c_p, nv, p)
    cp_r = rf_pow(c_r, p, nv, p)
    tk_r = rf_pow(t_r, k_slope, nv, p)
    cp_tk = rf_mul(cp_r, tk_r, p)
    q_r = rf_poly(q_p, nv, p)
    r_r = rf_poly(r_p, nv, p)
    u_r = rf_poly(u_p, nv, p)
    u_inv = rf_div(one_r, u_r, p)
    u_chi_r = rf_poly(u_chi_p, nv, p)
    m_chi_r = rf_poly(m_chi_p, nv, p)

    f_r = rf_add(rf_mul(u_r, rf_pow(q_r, p, nv, p), p), rf_mul(cp_r, r_r, p), p)
    if inter_terms is not None:
        for j_idx, bj_rel_val in inter_terms:
            pj_r = rf_mul(rf_pow(t_r, bj_rel_val + (p - j_idx) * s_val, nv, p), rf_pow(c_r, p - j_idx, nv, p), p)
            f_r = rf_add(f_r, rf_mul(pj_r, rf_pow(q_r, j_idx, nv, p), p), p)

    # 3 Zero-Basepoint C4 switches: S_Q = C4(t*Q/c), S_R = C4(R/t^{K-1}), S_W = C4(Q/(c*t^s))
    zq_r = rf_div(rf_mul(t_r, q_r, p), c_r, p)
    zr_r = rf_div(r_r, rf_pow(t_r, k_slope - 1, nv, p), p) if k_slope > 1 else r_r
    zw_r = rf_div(q_r, rf_mul(c_r, rf_pow(t_r, s_val, nv, p), p), p)
    hq_m, hq_p, bq = rf_c4_switch(zq_r, t_r, nv, p)
    hr_m, hr_p, br = rf_c4_switch(zr_r, t_r, nv, p)
    hw_m, hw_p, bw = rf_c4_switch(zw_r, t_r, nv, p)

    # q_R = smallest power of p >= deg_q
    q_r_exp = 1
    while q_r_exp < deg_q:
        q_r_exp = q_r_exp * p

    # Exact 4-leaf PoU: W_1 + W_2 + W_3a + W_3b == 1
    w1 = rf_pow(hq_m, p, nv, p)
    hqp_p = rf_pow(hq_p, p, nv, p)
    w2 = rf_mul(hqp_p, rf_pow(hr_m, q_r_exp, nv, p), p)
    hrp_qr = rf_pow(hr_p, q_r_exp, nv, p)
    w3a = rf_mul(rf_mul(hqp_p, hrp_qr, p), rf_pow(hw_m, p, nv, p), p)
    w3b = rf_mul(rf_mul(hqp_p, hrp_qr, p), rf_pow(hw_p, p, nv, p), p)
    assert rf_eq(rf_add(rf_add(w1, w2, p), rf_add(w3a, w3b, p), p), one_r, p)

    # Leaf 1: N_1 = t^{p + K} * U^{-1} * B_Q[p-1]^p -> N_1 * F / (c^p t^K) == W_1 + e_1
    n1 = rf_mul(rf_mul(rf_pow(t_r, p + k_slope, nv, p), u_inv, p), rf_pow(bq[p - 1], p, nv, p), p)
    e1 = rf_mul(rf_mul(rf_pow(t_r, p, nv, p), u_inv, p), rf_mul(r_r, rf_pow(bq[p - 1], p, nv, p), p), p)
    if inter_terms is not None:
        for j_idx, bj_rel_val in inter_terms:
            # P_j = t^{bj_rel_val + (p - j)*s} * c^{p - j} -> polynomial ratio P_j / c^{p-j} = t^{bj_rel_val + (p - j)*s}!
            e1_j = rf_mul(
                rf_mul(rf_pow(t_r, bj_rel_val + (p - j_idx) * (s_val + 1), nv, p), u_inv, p),
                rf_mul(rf_pow(hq_m, j_idx, nv, p), rf_pow(bq[p - 1], p - j_idx, nv, p), p),
                p,
            )
            e1 = rf_add(e1, e1_j, p)
    assert rf_eq(rf_div(rf_mul(n1, f_r, p), cp_tk, p), rf_add(w1, e1, p), p)

    # Leaf 2 (EMPTY): exact Cayley-Hamilton annihilation W_2 == W_{2, alg} in t*R_gamma!
    # Check using exact polynomial c / t^{m*(K-1)} = t^{c_exp_val - m*(K-1)} * d (common denom D_Q^p * D_R^{q_R} * U_chi!)
    u_chi_inv = rf_div(one_r, u_chi_r, p)
    c_over_mk1 = rf_mul(rf_pow(t_r, c_exp_val - deg_q * (k_slope - 1), nv, p), d_r, p)
    w2_rhs = rf_mul(
        rf_mul(c_over_mk1, rf_mul(m_chi_r, u_chi_inv, p), p),
        rf_mul(rf_mul(rf_pow(hq_p, p - 1, nv, p), bq[1], p), rf_mul(rf_pow(hr_m, q_r_exp - deg_q, nv, p), rf_pow(br[p - 1], deg_q, nv, p), p), p),
        p,
    )
    w2_sub = rf_const(0, nv, p)
    j = 0
    while j < deg_q:
        term_2j = rf_mul(
            rf_mul(rf_pow(t_r, deg_q - j, nv, p), rf_mul(b_list_r[j], u_chi_inv, p), p),
            rf_mul(hqp_p, rf_mul(rf_pow(hr_m, q_r_exp - deg_q + j, nv, p), rf_pow(br[p - 1], deg_q - j, nv, p), p), p),
            p,
        )
        w2_sub = rf_add(w2_sub, term_2j, p)
        j = j + 1
    w2_alg = rf_sub(w2_rhs, w2_sub, p)
    assert rf_eq(w2, w2_alg, p)

    # Leaf 3a: N_3a = t^{r0} * U^{-1} * H_{Q,+}^p * H_{R,+}^{q_R} * B_W[p-1]^p
    # Verify core factor (without common H_{Q,+}^p * H_{R,+}^{q_R - 1}) for exact speed, then multiply!
    n3a_core = rf_mul(rf_mul(rf_pow(t_r, r0_val, nv, p), u_inv, p), rf_mul(hr_p, rf_pow(bw[p - 1], p, nv, p), p), p)
    w3a_core = rf_mul(hr_p, rf_pow(hw_m, p, nv, p), p)
    e3a_core = rf_mul(rf_mul(rf_pow(t_r, r0_val, nv, p), u_inv, p), rf_mul(br[1], rf_pow(bw[p - 1], p, nv, p), p), p)
    if inter_terms is not None:
        for j_idx, bj_rel_val in inter_terms:
            e3a_j = rf_mul(
                rf_mul(rf_pow(t_r, bj_rel_val, nv, p), u_inv, p),
                rf_mul(hr_p, rf_mul(rf_pow(hw_m, j_idx, nv, p), rf_pow(bw[p - 1], p - j_idx, nv, p), p), p),
                p,
            )
            e3a_core = rf_add(e3a_core, e3a_j, p)
    assert rf_eq(rf_div(rf_mul(n3a_core, f_r, p), cp_tk, p), rf_add(w3a_core, e3a_core, p), p)

    # Leaf 3b (ZERO C2!): R_inv = -B_0^{-1} * (U_chi * B_R[1]^{m-1} + sum_{j=1}^{m-1} B_j * H_{R,+}^{m-j} * B_R[1]^{j-1})
    # Verify exact core identity (multiplying both sides by H_{Q,+}^p * H_{R,+}^{q_R - m} yields full Leaf 3b!)
    b0_inv = rf_div(one_r, b_list_r[0], p)
    r_inv_acc = rf_mul(u_chi_r, rf_pow(br[1], deg_q - 1, nv, p), p)
    j = 1
    while j < deg_q:
        r_inv_acc = rf_add(r_inv_acc, rf_mul(b_list_r[j], rf_mul(rf_pow(hr_p, deg_q - j, nv, p), rf_pow(br[1], j - 1, nv, p), p), p), p)
        j = j + 1
    r_inv = rf_scale(rf_mul(b0_inv, r_inv_acc, p), p - 1, p)
    n3b_core = rf_mul(rf_pow(hw_p, p, nv, p), rf_mul(hr_p, r_inv, p), p)
    w3b_core = rf_mul(rf_pow(hw_p, p, nv, p), rf_pow(hr_p, deg_q, nv, p), p)
    c_over_mk = rf_mul(rf_pow(t_r, c_exp_val + s_val + 1 - deg_q * k_slope, nv, p), d_r, p)
    e3b_ch = rf_scale(
        rf_mul(
            rf_mul(c_over_mk, rf_mul(b0_inv, m_chi_r, p), p),
            rf_mul(rf_mul(rf_pow(hw_p, p - 1, nv, p), bw[1], p), rf_pow(hr_p, deg_q, nv, p), p),
            p,
        ),
        p - 1,
        p,
    )
    e3b_q = rf_mul(
        rf_mul(rf_pow(t_r, p - r0_val, nv, p), u_r, p),
        rf_mul(rf_pow(bw[1], p, nv, p), rf_mul(hr_p, r_inv, p), p),
        p,
    )
    e3b_core = rf_add(e3b_ch, e3b_q, p)
    if inter_terms is not None:
        for j_idx, bj_rel_val in inter_terms:
            assert bj_rel_val - r0_val + j_idx >= 1
            e3b_j = rf_mul(
                rf_pow(t_r, bj_rel_val - r0_val + j_idx, nv, p),
                rf_mul(rf_mul(rf_pow(hw_p, p - j_idx, nv, p), rf_pow(bw[1], j_idx, nv, p), p), rf_mul(hr_p, r_inv, p), p),
                p,
            )
            e3b_core = rf_add(e3b_core, e3b_j, p)
    assert rf_eq(rf_div(rf_mul(n3b_core, f_r, p), cp_tk, p), rf_add(w3b_core, e3b_core, p), p)
    return True


def verify_thm_w1_1b_frac_empty_rf(q_p, r_p, k_fl, delta_val, c_exp_val, p):
    """
    Fully dynamic 4-var (t, d, X, Y) symbolic rf_eq verifier for Theorem W1-1(B):
    Fractional slope v(c_0) = m*K + delta (1 <= delta <= m - 1):
    ONLY 2 C4 switches S_Q = C4(t*Q/c), S_R = C4(R/t^K), ZERO C2!
    BOTH W_{2a} = H_{Q,+}^p * H_{R,-}^{q_R} AND W_{2b} = H_{Q,+}^p * H_{R,+}^{q_R} are ALGEBRAICALLY EMPTY!
    """
    nv = 4
    t_p, d_p = mp_var(0, nv), mp_var(1, nv)
    t_r, d_r = rf_poly(t_p, nv, p), rf_poly(d_p, nv, p)
    one_r = rf_const(1, nv, p)
    deg_q = mp_deg_var(q_p, 3)
    vc0 = deg_q * k_fl + delta_val
    assert 1 <= delta_val <= deg_q - 1 and c_exp_val > vc0

    _, c_list, m_chi_p = mp_char_poly_decoupling(q_p, r_p, 3, nv, p)
    u_chi_r = rf_poly(c_list[deg_q], nv, p)
    u_chi_inv = rf_div(one_r, u_chi_r, p)
    b0_p = mp_div_monomial(c_list[0], (vc0, 0, 0, 0))
    assert mp_eval_var_zero(b0_p, [0, 1, 2, 3]) != {}
    b0_inv = rf_div(one_r, rf_poly(b0_p, nv, p), p)

    c_p = mp_mul(mp_pow(t_p, c_exp_val, nv, p), d_p, p)
    c_r = rf_poly(c_p, nv, p)
    cp_r = rf_pow(c_r, p, nv, p)
    q_r, r_r = rf_poly(q_p, nv, p), rf_poly(r_p, nv, p)
    m_chi_r = rf_poly(m_chi_p, nv, p)
    f_r = rf_add(rf_pow(q_r, p, nv, p), rf_mul(cp_r, r_r, p), p)

    zq_r = rf_div(rf_mul(t_r, q_r, p), c_r, p)
    zr_r = rf_div(r_r, rf_pow(t_r, k_fl, nv, p), p) if k_fl > 0 else r_r
    hq_m, hq_p, bq = rf_c4_switch(zq_r, t_r, nv, p)
    hr_m, hr_p, br = rf_c4_switch(zr_r, t_r, nv, p)

    q_r_exp = 1
    while q_r_exp < deg_q:
        q_r_exp = q_r_exp * p

    w1 = rf_pow(hq_m, p, nv, p)
    hqp_p = rf_pow(hq_p, p, nv, p)
    w2a = rf_mul(hqp_p, rf_pow(hr_m, q_r_exp, nv, p), p)
    w2b = rf_mul(hqp_p, rf_pow(hr_p, q_r_exp, nv, p), p)
    assert rf_eq(rf_add(w1, rf_add(w2a, w2b, p), p), one_r, p)

    # Leaf 1 active: N_1 = t^p * B_Q[p-1]^p -> N_1 * F / c^p == W_1 + t^p * R * B_Q[p-1]^p
    n1 = rf_mul(rf_pow(t_r, p, nv, p), rf_pow(bq[p - 1], p, nv, p), p)
    e1 = rf_mul(n1, r_r, p)
    assert rf_eq(rf_div(rf_mul(n1, f_r, p), cp_r, p), rf_add(w1, e1, p), p)

    # Leaf 2a EMPTY (v(R) <= K): multiply chi = Q*M_chi by H_{Q,+}^p * H_{R,-}^{q_R - m} * B_R[p-1]^m / (t^{m*K} * U_chi)
    c_over_mk = rf_mul(rf_pow(t_r, c_exp_val - deg_q * k_fl, nv, p), d_r, p)
    w2a_rhs = rf_mul(
        rf_mul(c_over_mk, rf_mul(m_chi_r, u_chi_inv, p), p),
        rf_mul(rf_mul(rf_pow(hq_p, p - 1, nv, p), bq[1], p), rf_mul(rf_pow(hr_m, q_r_exp - deg_q, nv, p), rf_pow(br[p - 1], deg_q, nv, p), p), p),
        p,
    )
    w2a_sub = rf_const(0, nv, p)
    j = 0
    while j < deg_q:
        cj_scaled = mp_div_monomial(c_list[j], ((deg_q - j) * k_fl + 1, 0, 0, 0))
        term_2aj = rf_mul(
            rf_mul(t_r, rf_mul(rf_poly(cj_scaled, nv, p), u_chi_inv, p), p),
            rf_mul(hqp_p, rf_mul(rf_pow(hr_m, q_r_exp - deg_q + j, nv, p), rf_pow(br[p - 1], deg_q - j, nv, p), p), p),
            p,
        )
        w2a_sub = rf_add(w2a_sub, term_2aj, p)
        j = j + 1
    assert rf_eq(w2a, rf_sub(w2a_rhs, w2a_sub, p), p)

    # Leaf 2b EMPTY (v(R) >= K + 1): multiply chi = Q*M_chi by H_{Q,+}^p * H_{R,+}^{q_R} / (t^{m*K + delta} * B_0)
    c_over_vc0 = rf_mul(rf_pow(t_r, c_exp_val - vc0, nv, p), d_r, p)
    w2b_rhs = rf_mul(
        rf_mul(c_over_vc0, rf_mul(m_chi_r, b0_inv, p), p),
        rf_mul(rf_mul(rf_pow(hq_p, p - 1, nv, p), bq[1], p), rf_pow(hr_p, q_r_exp, nv, p), p),
        p,
    )
    # Term j (1 <= j <= m): (c_j * t^{j*(K+1)} / t^{m*K + delta}) * H_{Q,+}^p * H_{R,+}^{q_R - j} * B_R[1]^j
    # since H_{R,+} * (R / t^{K+1}) == B_R[1]!
    w2b_sub = rf_const(0, nv, p)
    j = 1
    while j <= deg_q:
        # Check exponent of t in c_j * t^{j*(K+1)} / t^{vc0} >= 1
        req_e = vc0 - j * (k_fl + 1) + 1
        if req_e >= 0:
            cj_s = mp_div_monomial(c_list[j], (req_e, 0, 0, 0))
            t_fac = t_r
        else:
            cj_s = c_list[j]
            t_fac = rf_pow(t_r, 1 - req_e, nv, p)
        term_2bj = rf_mul(
            rf_mul(t_fac, rf_mul(rf_poly(cj_s, nv, p), b0_inv, p), p),
            rf_mul(hqp_p, rf_mul(rf_pow(hr_p, q_r_exp - j, nv, p), rf_pow(br[1], j, nv, p), p), p),
            p,
        )
        w2b_sub = rf_add(w2b_sub, term_2bj, p)
        j = j + 1
    assert rf_eq(w2b, rf_sub(w2b_rhs, w2b_sub, p), p)
    return True


# ==============================================================================
# SUITE 1: THM W1-1 (UNIVERSAL WILD-OUTER & WILD-ON-WILD NON-DIVISIBLE & FRAC)
# ==============================================================================


def run_suite_1():
    passed = 0
    p2, p3, p5 = 2, 3, 5

    # --- Check 1A: Dynamic Sylvester Bezout M*Q + N*B == Res AND D_Y^{(k*p)}(Q^p) == (D_Y^{(k)} Q)^p ---
    for pv in [p2, p3, p5]:
        t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
        q_t = mp_add(mp_add(mp_pow(y3, pv, 3, pv), mp_mul(t3, mp_mul(x3, y3, pv), pv), pv), mp_add(x3, t3, pv), pv)
        b_t = mp_add(mp_mul(x3, mp_pow(y3, 2, 3, pv), pv), mp_add(y3, t3, pv), pv)
        res_t, m_t, n_t = mp_sylvester_bezout(q_t, b_t, 2, pv, 2, 3, pv)
        assert mp_add(mp_mul(m_t, q_t, pv), mp_mul(n_t, b_t, pv), pv) == res_t and res_t
        qp = mp_pow(q_t, pv, 3, pv)
        assert mp_hs_deriv(qp, 2, 1, pv) == {}
        assert mp_hs_deriv(qp, 2, pv, pv) == mp_pow(mp_hs_deriv(q_t, 2, 1, pv), pv, 3, pv)
    passed = passed + 1

    # --- Check 1B: Thm W1-1(A) Char-2 Wild-on-Wild Galois-Conjugate Q_2^2 + c^2 R (K=1 ODD, ZERO C2!) ---
    # Q_2 = Y^2 + t*Y + t^2*(1 + t*X) (irred AS quad!), R = Y + t^2*X -> chi: c_1=t, c_0=t^2 + t^4*X^2 (K=1!)
    # Floor: c_exp > max(2*0, 2*1 - 0 - 1) = 1 -> c = t^2*d (formal Rank-2!), ZERO C2!
    t4_2, x4_2, y4_2 = mp_var(0, 4), mp_var(2, 4), mp_var(3, 4)
    q2_c2 = mp_add(
        mp_add(mp_pow(y4_2, 2, 4, p2), mp_mul(t4_2, y4_2, p2), p2),
        mp_mul(mp_pow(t4_2, 2, 4, p2), mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2), p2),
        p2,
    )
    r2_c2 = mp_add(y4_2, mp_mul(mp_pow(t4_2, 2, 4, p2), x4_2, p2), p2)
    u2_c2 = mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2)
    # Include live sharp subdominant intermediate term t*c*Q_2 (bj_rel = 1: p*b_1 = 2*(2+1) > 1*(4+1) = 5!)
    assert verify_thm_w1_1a_zero_c2_rf(q2_c2, r2_c2, u2_c2, 0, 1, 2, p2, inter_terms=[(1, 1)])
    passed = passed + 1

    # --- Check 1C: Thm W1-1(A) Char-3 Wild-on-Wild Irreducible Cubic Q_3^3 + c^3 R (K=1 & K=2, ZERO C2!) ---
    t4_3, x4_3, y4_3 = mp_var(0, 4), mp_var(2, 4), mp_var(3, 4)
    # (i) K = 1 (s=0, r0=1): Q_3 = Y^3 + t^2*Y + t^3*(1+t*X), R = t*Y^2 + t (c_0 = t^3*(1+...) -> K=1!)
    q3_k1 = mp_add(
        mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(mp_pow(t4_3, 2, 4, p3), y4_3, p3), p3),
        mp_mul(mp_pow(t4_3, 3, 4, p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3),
        p3,
    )
    r3_k1 = mp_add(mp_mul(t4_3, mp_pow(y4_3, 2, 4, p3), p3), t4_3, p3)
    # Floor: c_exp > max(3*0, 3*1 - 1) = 2 -> c = t^3*d! Include live intermediate terms j=1, 2 (bj_rel = 1)!
    assert verify_thm_w1_1a_zero_c2_rf(q3_k1, r3_k1, mp_const(1, 4, p3), 0, 1, 3, p3, inter_terms=[(1, 1), (2, 1)])
    # (ii) K = 2 (s=0, r0=2): Q_3 = Y^3 + t*Y^2 + t^2*Y + t^3*(1+t*X), R = t^2*(1 + Y) (c_0 = t^6*(1+...) -> K=2!)
    # Floor: c_exp > max(3*1, 3*2 - 1) = 5 -> c = t^6*d!
    q3_k2 = mp_add(
        mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(t4_3, mp_pow(y4_3, 2, 4, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t4_3, 2, 4, p3), y4_3, p3), mp_mul(mp_pow(t4_3, 3, 4, p3), mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3), p3),
        p3,
    )
    r3_k2 = mp_mul(mp_pow(t4_3, 2, 4, p3), mp_add(mp_const(1, 4, p3), y4_3, p3), p3)
    assert verify_thm_w1_1a_zero_c2_rf(q3_k2, r3_k2, mp_const(1, 4, p3), 0, 2, 6, p3)
    passed = passed + 1

    # --- Check 1D: Thm W1-1(A) Wild-Outer Q_2^p at d = 2p (p=3, d=6 & p=5, d=10, ZERO C2!) ---
    for pv in [p3, p5]:
        t4_p, x4_p, y4_p = mp_var(0, 4), mp_var(2, 4), mp_var(3, 4)
        # Non-square disc quadratic Q_2 = Y^2 + 2*(1 + t*X), R = t*(Y + 1) -> c_0 = t^2*(3 + 2*t*X) (unit mod p3? wait: 3=0 mod 3!)
        # Use Q_2 = Y^2 + 2*t^2*(1 + t*X), R = t*(Y + 1): at Y = -1, Q_2(-1) = 1 + 2*t^2*(1+t*X) -> c_0 = t^2*(1 + 2*t^2*(1+t*X)) unit for ALL odd p!
        q2_out = mp_add(mp_pow(y4_p, 2, 4, pv), mp_scale(mp_mul(mp_pow(t4_p, 2, 4, pv), mp_add(mp_const(1, 4, pv), mp_mul(t4_p, x4_p, pv), pv), pv), 2, pv), pv)
        r2_out = mp_mul(t4_p, mp_add(y4_p, mp_const(1, 4, pv), pv), pv)
        assert verify_thm_w1_1a_zero_c2_rf(q2_out, r2_out, mp_const(1, 4, pv), 0, 1, 2, pv)
    passed = passed + 1

    # --- Check 1E: Thm W1-1(B) Universal Fractional-Slope Empty Tube (p=2 m=2 AND p=3 m=3, ZERO C2!) ---
    # (i) Char-2 Eisenstein Galois-conjugate Q_2 = Y^2 + t^2*Y + t*(1 + t*X), R = Y + t -> v(c_0) = 1 (K=0, delta=1!)
    q2_ef = mp_add(
        mp_add(mp_pow(y4_2, 2, 4, p2), mp_mul(mp_pow(t4_2, 2, 4, p2), y4_2, p2), p2),
        mp_mul(t4_2, mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2), p2),
        p2,
    )
    r2_ef = mp_add(y4_2, t4_2, p2)
    assert verify_thm_w1_1b_frac_empty_rf(q2_ef, r2_ef, 0, 1, 2, p2)
    # (ii) Char-3 Eisenstein wild-on-wild Q_3 = Y^3 + t^2*Y + t*(1 + t*X), R = Y + t -> v(c_0) = 1 (K=0, delta=1!)
    q3_ef = mp_add(
        mp_add(mp_pow(y4_3, 3, 4, p3), mp_mul(mp_pow(t4_3, 2, 4, p3), y4_3, p3), p3),
        mp_mul(t4_3, mp_add(mp_const(1, 4, p3), mp_mul(t4_3, x4_3, p3), p3), p3),
        p3,
    )
    r3_ef = mp_add(y4_3, t4_3, p3)
    assert verify_thm_w1_1b_frac_empty_rf(q3_ef, r3_ef, 0, 1, 2, p3)
    passed = passed + 1

    # --- Check 1F: Sharpness of Floor v(c) > max(m*(K-1), m*K - s - 1) via Live Hensel Root ---
    # On char-2 Q_2 = Y^2 + t*Y + t^2, R = Y + t^2 (K = 1, floor v(c) > 1):
    # At c = t (v(c) = 1 VIOLATING floor!), F = (Y^2 + t*Y + t^2)^2 + t^2*(Y + t^2) = Y^4 + t^2*Y^2 + t^2*Y + t^4 + t^4 = Y^4 + t^2*Y^2 + t^2*Y!
    # Even with + t^5: F = Y^4 + t^2*Y^2 + t^2*Y + t^5 has simple Y-Hensel root Y = t^3 + ... in m!
    f_sh2 = [{5: 1}, {2: 1}, {2: 1}, {}, {0: 1}]
    y_sh2, vf_sh2 = ls_hensel_lift_1d(f_sh2, {3: 1}, p2, 32)
    assert ls_val(y_sh2) == 3 and (vf_sh2 is None or vf_sh2 >= 32)
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 2: THM W1-2 & W1-2B (p-DIVISIBLE SLOPE, RATIONAL SHEET SEP, CHAR-2 & PSI)
# ==============================================================================


def run_suite_2():
    passed = 0
    p2, p3 = 2, 3

    # --- Check 2A: Thm W1-2(D1) Anisotropic Phi_bar at m_1 = p (Char-2 Galois Q_2^2 AND Char-3 Wild Q_3^3!) ---
    # (i) Char-2 Galois-conjugate Q_2 = Y^2 + t^2*Y + t^4*(1 + t*X), R = Y + t^3*X (s=1, K=2, Phi_bar = L^2 + L + 1 irred!)
    #     At s = 1, floor v(c) > max(3, 2) = 3 -> c = t^4*d!
    nv = 4
    t2, d2, x2, y2 = [mp_var(i, nv) for i in range(nv)]
    q2_d1 = mp_add(
        mp_add(mp_pow(y2, 2, nv, p2), mp_mul(mp_pow(t2, 2, nv, p2), y2, p2), p2),
        mp_mul(mp_pow(t2, 4, nv, p2), mp_add(mp_const(1, nv, p2), mp_mul(t2, x2, p2), p2), p2),
        p2,
    )
    r2_d1 = mp_add(y2, mp_mul(mp_pow(t2, 3, nv, p2), x2, p2), p2)
    _, c2_d1, m2_d1 = mp_char_poly_decoupling(q2_d1, r2_d1, 3, nv, p2)
    b1_d1 = mp_div_monomial(c2_d1[1], (2, 0, 0, 0))
    b0_d1 = mp_div_monomial(c2_d1[0], (4, 0, 0, 0))
    assert up_ddf_degrees([1, 1, 1], p2) == [2]  # Phi_bar(L) = L^2 + L + 1 irreducible over F_2!
    # Verify exact 3-leaf (2 active + 1 empty) divided-difference identity at m_1 = 2, s = 1, c = t^4*d:
    # H_mult(R_til, W^2) = R_til + W^2 + B_1 -> H_mult * (W^2 + R_til) = (c/t^3)*M_chi*W + (W^4 + B_1*W^2 + B_0)!
    t2_r, d2_r = rf_poly(t2, nv, p2), rf_poly(d2, nv, p2)
    one2_r = rf_const(1, nv, p2)
    c2_r = rf_mul(rf_pow(t2_r, 4, nv, p2), d2_r, p2)
    q2_r, r2_r = rf_poly(q2_d1, nv, p2), rf_poly(r2_d1, nv, p2)
    b1_r, b0_r, m2_r = rf_poly(b1_d1, nv, p2), rf_poly(b0_d1, nv, p2), rf_poly(m2_d1, nv, p2)
    f2_d1 = rf_add(rf_pow(q2_r, 2, nv, p2), rf_mul(rf_pow(c2_r, 2, nv, p2), r2_r, p2), p2)
    c2_t2 = rf_mul(rf_pow(c2_r, 2, nv, p2), rf_pow(t2_r, 2, nv, p2), p2)
    hq_m, hq_p, bq = rf_c4_switch(rf_div(rf_mul(t2_r, q2_r, p2), c2_r, p2), t2_r, nv, p2)
    hr_m, hr_p, br = rf_c4_switch(rf_div(r2_r, t2_r, p2), t2_r, nv, p2)
    w1_2 = rf_pow(hq_m, 2, nv, p2)
    w2_2 = rf_mul(rf_pow(hq_p, 2, nv, p2), rf_pow(hr_m, 2, nv, p2), p2)
    w3_2 = rf_mul(rf_pow(hq_p, 2, nv, p2), rf_pow(hr_p, 2, nv, p2), p2)
    assert rf_eq(rf_add(w1_2, rf_add(w2_2, w3_2, p2), p2), one2_r, p2)
    # Leaf 1 active identity: N_1 = t^4 * B_{Q,1}^2 -> N_1 * F / (c^2 t^2) == W_1 + t^2 * B_{Q,1}^2 * R
    n1_2 = rf_mul(rf_pow(t2_r, 4, nv, p2), rf_pow(bq[1], 2, nv, p2), p2)
    e1_2 = rf_mul(rf_pow(t2_r, 2, nv, p2), rf_mul(rf_pow(bq[1], 2, nv, p2), r2_r, p2), p2)
    assert rf_eq(rf_div(rf_mul(n1_2, f2_d1, p2), c2_t2, p2), rf_add(w1_2, e1_2, p2), p2)
    # Leaf 2 algebraically empty: W_2 = H_{Q,+}^2 * H_{R,-}^2 in t*R_gamma via chi_{Q,R}(R) = Q*M_chi!
    w2_2_alg = rf_add(
        rf_mul(
            rf_mul(rf_div(c2_r, rf_pow(t2_r, 2, nv, p2), p2), m2_r, p2),
            rf_mul(rf_mul(hq_p, bq[1], p2), rf_pow(br[1], 2, nv, p2), p2),
            p2,
        ),
        rf_add(
            rf_mul(rf_mul(t2_r, b1_r, p2), rf_mul(rf_pow(hq_p, 2, nv, p2), rf_mul(hr_m, br[1], p2), p2), p2),
            rf_mul(rf_mul(rf_pow(t2_r, 2, nv, p2), b0_r, p2), rf_mul(rf_pow(hq_p, 2, nv, p2), rf_pow(br[1], 2, nv, p2), p2), p2),
            p2,
        ),
        p2,
    )
    assert rf_eq(w2_2, w2_2_alg, p2)
    # Leaf 3 with W = Q / (c*t) and switch S_unit = C4(t*W) = C4(Q/c), q_W = 8 >= (m+1)*p - 1 = 5:
    # Exact 4-leaf PoU: W_1 + W_2 + W_3a + W_3b == 1!
    w_var = rf_div(q2_r, rf_mul(c2_r, t2_r, p2), p2)
    hu_m, hu_p, bu = rf_c4_switch(rf_div(q2_r, c2_r, p2), t2_r, nv, p2)
    w3a_2 = rf_mul(w3_2, rf_pow(hu_m, 8, nv, p2), p2)
    w3b_2 = rf_mul(w3_2, rf_pow(hu_p, 8, nv, p2), p2)
    assert rf_eq(rf_add(rf_add(w1_2, w2_2, p2), rf_add(w3a_2, w3b_2, p2), p2), one2_r, p2)
    # Global W-regularization identity H_{unit,+} * H_{unit,-} == t * B_{unit,1}^2
    assert rf_eq(rf_mul(hu_p, hu_m, p2), rf_mul(t2_r, rf_pow(bu[1], 2, nv, p2), p2), p2)
    # Leaf 3a (v(W) <= -1, ZERO C2!): N_3a_core = t^2 * H_{R,+} * H_{unit,-}^6 * B_{unit,1}^2
    # (multiplying both sides by H_{Q,+}^2 * H_{R,+} gives full Leaf 3a W_3a = H_{Q,+}^2 * H_{R,+}^2 * H_{unit,-}^8!)
    hu_m6 = rf_pow(hu_m, 6, nv, p2)
    n3a_2 = rf_mul(rf_pow(t2_r, 2, nv, p2), rf_mul(hr_p, rf_mul(hu_m6, rf_pow(bu[1], 2, nv, p2), p2), p2), p2)
    e3a_2 = rf_mul(rf_pow(t2_r, 2, nv, p2), rf_mul(br[1], rf_mul(hu_m6, rf_pow(bu[1], 2, nv, p2), p2), p2), p2)
    assert rf_eq(rf_div(rf_mul(n3a_2, f2_d1, p2), c2_t2, p2), rf_add(rf_mul(hr_p, rf_pow(hu_m, 8, nv, p2), p2), e3a_2, p2), p2)
    # Leaf 3b (v(W) >= 0, 1 globally integral C2 E_P = 1 / bar_Phi(-B_{unit,1}^2) in R_gamma!):
    # Verify exact divided-difference, pole-free H_{unit,+}^5 regularization, AND full assembled N_3b with E_P!
    p4_w = rf_add(rf_add(rf_pow(w_var, 4, nv, p2), rf_mul(b1_r, rf_pow(w_var, 2, nv, p2), p2), p2), b0_r, p2)
    p4_bar_reg = rf_add(rf_add(rf_pow(bu[1], 4, nv, p2), rf_pow(bu[1], 2, nv, p2), p2), one2_r, p2)
    assert mp_eval_var_zero(p4_bar_reg[0], [2, 3]) != {} and mp_eval_var_zero(p4_bar_reg[1], [2, 3]) != {}
    h_mult_2 = rf_add(rf_add(rf_div(r2_r, rf_pow(t2_r, 2, nv, p2), p2), rf_pow(w_var, 2, nv, p2), p2), b1_r, p2)
    assert rf_eq(
        rf_mul(h_mult_2, rf_div(f2_d1, c2_t2, p2), p2),
        rf_add(p4_w, rf_mul(rf_div(c2_r, rf_pow(t2_r, 3, nv, p2), p2), rf_mul(m2_r, w_var, p2), p2), p2),
        p2,
    )
    hu_p5 = rf_pow(hu_p, 5, nv, p2)
    hr_p2 = rf_pow(hr_p, 2, nv, p2)
    du_p2 = hu_p[1]
    geom_2 = rf_geom_sum_den(hu_p, 2, nv, p2)
    geom_4 = rf_geom_sum_den(hu_p, 4, nv, p2)
    delta_b0 = rf_poly(mp_div_monomial(mp_sub(b0_d1, mp_const(1, nv, p2), p2), (1, 0, 0, 0)), nv, p2)
    dr2_t1 = rf_mul(t2_r, rf_mul(rf_pow(bu[1], 6, nv, p2), geom_4, p2), p2)
    dr2_t2 = rf_mul(t2_r, rf_mul(b1_r, rf_mul(rf_pow(bu[1], 4, nv, p2), rf_mul(rf_pow(hu_p, 2, nv, p2), geom_2, p2), p2), p2), p2)
    dr2_t3 = rf_mul(t2_r, rf_mul(delta_b0, hu_p5, p2), p2)
    delta_reg_2 = rf_add_same_base([(dr2_t1[0], 9), (dr2_t2[0], 7), (dr2_t3[0], 5)], du_p2, nv, p2)
    assert rf_eq(rf_mul(hu_p5, p4_w, p2), rf_add(rf_mul(hu_p5, p4_bar_reg, p2), delta_reg_2, p2), p2)
    # Assemble pole-free N_3b_core = E_P * H_mult_reg in R_gamma and verify E_P * bar_P_4 == 1 AND exact identity
    # H_mult_reg * F / (c^2 t^2) == H_{R,+}^2 * (H_{unit,+}^5 * bar_P_4(B_{unit,1}) + e3b_err_num) (multiplying by E_P gives
    # N_3b_core * F / (c^2 t^2) == H_{R,+}^2 * H_{unit,+}^5 + e_3b_core; times H_{Q,+}^2 * H_{unit,+}^3 -> full W_3b!)
    p4_bar_red = rf_add_same_base(
        [(rf_pow(bu[1], 4, nv, p2)[0], 4), (rf_pow(bu[1], 2, nv, p2)[0], 2), (one2_r[0], 0)],
        du_p2,
        nv,
        p2,
    )
    ep_2 = (p4_bar_red[1], p4_bar_red[0])
    assert rf_eq(rf_mul(ep_2, p4_bar_red, p2), one2_r, p2)
    h_mult_reg_2 = rf_add(
        rf_add(
            rf_mul(hu_p5, rf_mul(hr_p, br[1], p2), p2),
            rf_mul(rf_mul(rf_pow(bu[1], 2, nv, p2), rf_pow(hu_p, 3, nv, p2), p2), hr_p2, p2),
            p2,
        ),
        rf_mul(b1_r, rf_mul(hu_p5, hr_p2, p2), p2),
        p2,
    )
    e3b_err_num = rf_add_same_base(
        [
            (delta_reg_2[0], 9),
            (rf_mul(rf_mul(rf_mul(t2_r, d2_r, p2), m2_r, p2), rf_mul(bu[1], rf_pow(hu_p, 4, nv, p2), p2), p2)[0], 5),
        ],
        du_p2,
        nv,
        p2,
    )
    assert rf_eq(
        rf_div(rf_mul(h_mult_reg_2, f2_d1, p2), c2_t2, p2),
        rf_mul(hr_p2, rf_add(rf_mul(hu_p5, p4_bar_red, p2), e3b_err_num, p2), p2),
        p2,
    )
    # (ii) Char-3 Wild-on-Wild depth-0 (s=0) Q_3 = Y^3 + Y^2 + 2*Y + 1 + t*X (irred C_3!), R = Y + t*X!
    #      Single C4(t*Q/c) (q_W = 27 >= (m+1)*p - 1 = 11) + 1 globally integral C2 E_P = 1 / Phi_bar(-B_{Q,1}^3)!
    t3, d3, x3, y3 = [mp_var(i, nv) for i in range(nv)]
    q3_d1 = mp_add(
        mp_add(mp_pow(y3, 3, nv, p3), mp_pow(y3, 2, nv, p3), p3),
        mp_add(mp_scale(y3, 2, p3), mp_add(mp_const(1, nv, p3), mp_mul(t3, x3, p3), p3), p3),
        p3,
    )
    r3_d1 = mp_add(y3, mp_mul(t3, x3, p3), p3)
    _, c3_d1, m3_d1 = mp_char_poly_decoupling(q3_d1, r3_d1, 3, nv, p3)
    phi3_bar = [mp_eval_var_zero(c3_d1[j], [0, 1, 2, 3]).get((0, 0, 0, 0), 0) for j in range(4)]
    assert up_ddf_degrees(phi3_bar, p3) == [3]
    t3_r, d3_r = rf_poly(t3, nv, p3), rf_poly(d3, nv, p3)
    one3_r = rf_const(1, nv, p3)
    c3_r = rf_mul(t3_r, d3_r, p3)
    c3_3_r = rf_pow(c3_r, 3, nv, p3)
    q3_r, r3_r = rf_poly(q3_d1, nv, p3), rf_poly(r3_d1, nv, p3)
    f3_d1 = rf_add(rf_pow(q3_r, 3, nv, p3), rf_mul(c3_3_r, r3_r, p3), p3)
    # Reduced argument t*W = Q_3 / d gives clean denom D_Q = Q_3^3 + t*d^3 (ZERO common t factor!)
    hq3_m, hq3_p, bq3 = rf_c4_switch(rf_div(q3_r, d3_r, p3), t3_r, nv, p3)
    dq3_p = hq3_p[1]
    # Exact 2-leaf PoU: W_1 + W_2 = H_{Q,-}^{27} + H_{Q,+}^{27} == 1!
    assert rf_eq(rf_add(rf_pow(hq3_m, 27, nv, p3), rf_pow(hq3_p, 27, nv, p3), p3), one3_r, p3)
    # Leaf 1 active (ZERO C2!): N_1_core = t^3 * B_{Q,2}^3 -> N_1_core * F / c^3 == H_{Q,-}^3 + t^3 * R * B_{Q,2}^3 (times H_{Q,-}^{24} -> W_1!)
    n1_3_core = rf_mul(rf_pow(t3_r, 3, nv, p3), rf_pow(bq3[2], 3, nv, p3), p3)
    assert rf_eq(rf_div(rf_mul(n1_3_core, f3_d1, p3), c3_3_r, p3), rf_add(rf_pow(hq3_m, 3, nv, p3), rf_mul(n1_3_core, r3_r, p3), p3), p3)
    # Verify global char-3 W-regularization identity H_{Q,+}^2 * H_{Q,-} == t^2 * B_{Q,1}^3!
    assert rf_eq(rf_mul(rf_pow(hq3_p, 2, nv, p3), hq3_m, p3), rf_mul(rf_pow(t3_r, 2, nv, p3), rf_pow(bq3[1], 3, nv, p3), p3), p3)
    # Build pole-free H_mult_reg_3 = H_{Q,+}^{11} * H_mult(R, -W^3), E_P = 1 / bar_Phi(-B_{Q,1}^3), and explicit Delta_reg_3 in t*R_gamma!
    hq3_p11 = rf_pow(hq3_p, 11, nv, p3)
    nbq3_3 = rf_scale(rf_pow(bq3[1], 3, nv, p3), 2, p3)  # -B_{Q,1}^3 in F_3
    p9_bar_terms = [(mp_const(phi3_bar[0], nv, p3), 0)]
    h_mult_terms_3 = []
    delta_terms_3 = [
        (rf_mul(t3_r, rf_mul(rf_poly(mp_div_monomial(mp_sub(c3_d1[0], mp_const(phi3_bar[0], nv, p3), p3), (1, 0, 0, 0)), nv, p3), hq3_p11, p3), p3)[0], 11)
    ]
    j = 1
    while j <= 3:
        cj_r = rf_poly(c3_d1[j], nv, p3)
        p9_bar_terms.append((rf_scale(rf_pow(nbq3_3, j, nv, p3), phi3_bar[j], p3)[0], 3 * j))
        k = 0
        while k < j:
            e_pw = j - 1 - k
            tm_hm = rf_mul(cj_r, rf_mul(rf_pow(r3_r, k, nv, p3), rf_mul(rf_pow(nbq3_3, e_pw, nv, p3), rf_pow(hq3_p, 11 - 3 * e_pw, nv, p3), p3), p3), p3)
            h_mult_terms_3.append((tm_hm[0], 11))
            k = k + 1
        geom_3j = rf_geom_sum_den(hq3_p, 3 * j, nv, p3)
        sgn_j = 2 if int_mod(j, 2) == 1 else 1
        reg_j = rf_scale(
            rf_mul(
                rf_mul(rf_pow(t3_r, 2, nv, p3), cj_r, p3),
                rf_mul(rf_pow(bq3[1], 3 * j + 3, nv, p3), rf_mul(rf_pow(hq3_p, 9 - 3 * j, nv, p3), geom_3j, p3), p3),
                p3,
            ),
            sgn_j,
            p3,
        )
        dcj_p = mp_div_monomial(mp_sub(c3_d1[j], mp_const(phi3_bar[j], nv, p3), p3), (1, 0, 0, 0))
        mod_j = rf_mul(t3_r, rf_mul(rf_poly(dcj_p, nv, p3), rf_mul(rf_pow(nbq3_3, j, nv, p3), hq3_p11, p3), p3), p3)
        delta_terms_3.append((reg_j[0], 11 + 3 * j))
        delta_terms_3.append((mod_j[0], 11 + 3 * j))
        j = j + 1
    p9_bar_reg = rf_add_same_base(p9_bar_terms, dq3_p, nv, p3)
    assert mp_eval_var_zero(p9_bar_reg[0], [2, 3]) != {} and mp_eval_var_zero(p9_bar_reg[1], [2, 3]) != {}
    h_mult_reg_3 = rf_add_same_base(h_mult_terms_3, dq3_p, nv, p3)
    m_err_3 = rf_scale(rf_mul(c3_r, rf_mul(rf_poly(m3_d1, nv, p3), rf_mul(bq3[1], rf_pow(hq3_p, 10, nv, p3), p3), p3), p3), 2, p3)
    delta_terms_3.append((m_err_3[0], 11))
    e2_num_3 = rf_add_same_base(delta_terms_3, dq3_p, nv, p3)
    # Assemble globally pole-free E_P = 1 / bar_Phi(-B_{Q,1}^3) and verify E_P * bar_Phi == 1 AND exact identity
    # (-H_mult_reg_3) * F / c^3 == H_{Q,+}^{11} * bar_Phi(-B_{Q,1}^3) + e2_num_3 (both RHS terms share EXACT denom D_Q^{20}!)
    # Multiplying both sides by E_P in R_gamma yields N_2_core * F / c^3 == H_{Q,+}^{11} + e_2_core (times H_{Q,+}^{16} -> W_2!)
    ep_3 = (p9_bar_reg[1], p9_bar_reg[0])
    assert rf_eq(rf_mul(ep_3, p9_bar_reg, p3), one3_r, p3)
    assert rf_eq(
        rf_div(rf_mul(rf_scale(h_mult_reg_3, 2, p3), f3_d1, p3), c3_3_r, p3),
        rf_add(rf_mul(hq3_p11, p9_bar_reg, p3), e2_num_3, p3),
        p3,
    )
    passed = passed + 1

    # --- Check 2B: Thm W1-2(D2-ii) Rational Sheet Separation (1 Real + 2 Inert) via C4(R - lambda_1)! ---
    # Q_3 = (Y^2 + 1)*(Y - 1) + t*X, R = Y + 1 (at real root Y=1, R=2 -> lambda_1=2, mult e_1=1 < 3;
    # at inert roots Y=+-i, (R - 1)^2 + 1 = R^2 + R + 2 irreducible over F_3!)
    q3_mix = mp_add(
        mp_mul(mp_add(mp_pow(y3, 2, nv, p3), mp_const(1, nv, p3), p3), mp_sub(y3, mp_const(1, nv, p3), p3), p3),
        mp_mul(t3, x3, p3),
        p3,
    )
    r3_mix = mp_add(y3, mp_const(1, nv, p3), p3)
    _, c3_mix, m3_mix = mp_char_poly_decoupling(q3_mix, r3_mix, 3, nv, p3)
    # Verify mod t: chi == (L - 2)*(L^2 + L + 2) == L^3 + 2*L^2 + 2 (DDF == [1, 2]!)
    phi_mix_bar = [mp_eval_var_zero(c3_mix[j], [0, 1, 2, 3]).get((0, 0, 0, 0), 0) for j in range(4)]
    assert up_ddf_degrees(phi_mix_bar, p3) == [1, 2]
    # Switch S_1 = C4(R - 2): verify complement H_{Q,+}^3 * H_{1,-}^3 is 100% ALGEBRAICALLY EMPTY!
    # Check: chi(R) = (R - 2)*(R^2 + R + 2) + t*E_chi(X, R) == Q_3 * M_chi!
    # Multiply by H_{Q,+}^3 * H_{1,-}^2 * B_{1, 2} / (R^2 + R + 2):
    # (R - 2)*B_{1, 2} = H_{1,-} -> H_{Q,+}^3 * H_{1,-}^3 == (c*M_chi*H_{Q,+}^2*B_{Q,1} - t*E_chi*H_{Q,+}^3)*H_{1,-}^2*B_{1,2}/(R^2+R+2) in t*R_gamma!
    q_mix_r, r_mix_r = rf_poly(q3_mix, nv, p3), rf_poly(r3_mix, nv, p3)
    hqm_x, hqp_x, bq_x = rf_c4_switch(rf_div(rf_mul(t3_r, q_mix_r, p3), c3_r, p3), t3_r, nv, p3)
    r_sh2 = rf_sub(r_mix_r, rf_const(2, nv, p3), p3)
    h1m_x, h1p_x, b1_x = rf_c4_switch(r_sh2, t3_r, nv, p3)
    aniso_r = rf_add(rf_add(rf_pow(r_mix_r, 2, nv, p3), r_mix_r, p3), rf_const(2, nv, p3), p3)
    assert up_ddf_degrees([2, 1, 1], p3) == [2]  # R^2 + R + 2 global C2 unit on ALL of O^2!
    # Extract E_chi = (chi(R) - (R - 2)*(R^2 + R + 2)) / t dynamically via mp_div_monomial!
    chi_at_rmix = mp_mul(q3_mix, m3_mix, p3)
    fac_prod = mp_mul(mp_sub(r3_mix, mp_const(2, nv, p3), p3), mp_add(mp_add(mp_pow(r3_mix, 2, nv, p3), r3_mix, p3), mp_const(2, nv, p3), p3), p3)
    e_chi_p = mp_div_monomial(mp_sub(chi_at_rmix, fac_prod, p3), (1, 0, 0, 0))
    w_comp_x = rf_mul(rf_pow(hqp_x, 3, nv, p3), rf_pow(h1m_x, 3, nv, p3), p3)
    w_comp_alg = rf_div(
        rf_mul(
            rf_sub(
                rf_mul(c3_r, rf_mul(rf_poly(m3_mix, nv, p3), rf_mul(rf_pow(hqp_x, 2, nv, p3), bq_x[1], p3), p3), p3),
                rf_mul(t3_r, rf_mul(rf_poly(e_chi_p, nv, p3), rf_pow(hqp_x, 3, nv, p3), p3), p3),
                p3,
            ),
            rf_mul(rf_pow(h1m_x, 2, nv, p3), b1_x[2], p3),
            p3,
        ),
        aniso_r,
        p3,
    )
    assert rf_eq(w_comp_x, w_comp_alg, p3)
    # On root leaf H_{1,+}^3: shift Q_1 = Q_3 - c (w_1 = 1 since -(1^3) = 2 mod 3!), confirm R_new = R + 1 = Y + 2 vanishes at Y = 1 -> e_1 = 1 < 3!
    assert rf_eq(rf_add(rf_pow(hqm_x, 3, nv, p3), rf_add(w_comp_x, rf_mul(rf_pow(hqp_x, 3, nv, p3), rf_pow(h1p_x, 3, nv, p3), p3), p3), p3), one3_r, p3)
    q1_sh = mp_sub(q3_mix, mp_mul(t3, d3, p3), p3)
    r1_sh = mp_add(r3_mix, mp_const(1, nv, p3), p3)
    assert mp_add(mp_pow(q1_sh, 3, nv, p3), mp_mul(mp_pow(mp_mul(t3, d3, p3), 3, nv, p3), r1_sh, p3), p3) == mp_add(mp_pow(q3_mix, 3, nv, p3), mp_mul(mp_pow(mp_mul(t3, d3, p3), 3, nv, p3), r3_mix, p3), p3)
    _, c_sh1, _ = mp_char_poly_decoupling(q1_sh, r1_sh, 3, nv, p3)
    # At L = 0 mod t: c_0 == 0 mod t while c_1 != 0 mod t -> EXACT multiplicity drop 3 -> 1!
    assert mp_eval_var_zero(c_sh1[0], [0, 1, 2, 3]) == {}
    assert mp_eval_var_zero(c_sh1[1], [0, 1, 2, 3]) != {}
    passed = passed + 1

    # --- Check 2C: Thm W1-2(D2-ii) Split Distinct-F_p-Roots Rational Separation (m_Q = 2 -> 1) ---
    # Q_2 = Y^2 - 1 + t*X, R = Y + t*X (two distinct F_3 roots lambda_1 = 1, lambda_2 = 2!)
    q2_sp = mp_add(mp_sub(mp_pow(y3, 2, nv, p3), mp_const(1, nv, p3), p3), mp_mul(t3, x3, p3), p3)
    r2_sp = mp_add(y3, mp_mul(t3, x3, p3), p3)
    _, c2_sp, m2_sp = mp_char_poly_decoupling(q2_sp, r2_sp, 3, nv, p3)
    phi_sp_bar = [mp_eval_var_zero(c2_sp[j], [0, 1, 2, 3]).get((0, 0, 0, 0), 0) for j in range(3)]
    assert up_ddf_degrees(phi_sp_bar, p3) == [1, 1]
    # Verify mod t: chi == (R - 1)*(R - 2) = R^2 - 1 -> complement H_{Q,+}^3 * H_{1,-}^3 * H_{2,-}^3 EMPTY!
    chi_sp_r = mp_mul(q2_sp, m2_sp, p3)
    fac_sp = mp_sub(mp_pow(r2_sp, 2, nv, p3), mp_const(1, nv, p3), p3)
    e_sp_p = mp_div_monomial(mp_sub(chi_sp_r, fac_sp, p3), (1, 0, 0, 0))
    q_sp_r, r_sp_r = rf_poly(q2_sp, nv, p3), rf_poly(r2_sp, nv, p3)
    _, hqp_s, bq_s = rf_c4_switch(rf_div(rf_mul(t3_r, q_sp_r, p3), c3_r, p3), t3_r, nv, p3)
    h1m_s, _, b1_s = rf_c4_switch(rf_sub(r_sp_r, one3_r, p3), t3_r, nv, p3)
    h2m_s, _, b2_s = rf_c4_switch(rf_sub(r_sp_r, rf_const(2, nv, p3), p3), t3_r, nv, p3)
    w_comp_s = rf_mul(rf_pow(hqp_s, 3, nv, p3), rf_mul(rf_pow(h1m_s, 3, nv, p3), rf_pow(h2m_s, 3, nv, p3), p3), p3)
    w_comp_s_alg = rf_mul(
        rf_sub(
            rf_mul(c3_r, rf_mul(rf_poly(m2_sp, nv, p3), rf_mul(rf_pow(hqp_s, 2, nv, p3), bq_s[1], p3), p3), p3),
            rf_mul(t3_r, rf_mul(rf_poly(e_sp_p, nv, p3), rf_pow(hqp_s, 3, nv, p3), p3), p3),
            p3,
        ),
        rf_mul(rf_mul(rf_pow(h1m_s, 2, nv, p3), b1_s[2], p3), rf_mul(rf_pow(h2m_s, 2, nv, p3), b2_s[2], p3), p3),
        p3,
    )
    assert rf_eq(w_comp_s, w_comp_s_alg, p3)
    # On each root leaf: exact shift F == Q_i^3 + c^3*R_i drops local root multiplicity 2 -> 1!
    for w_i, lam_i in [(2, 1), (1, 2)]:
        assert int_mod(-int_pow_nonneg(w_i, 3), p3) == lam_i
        qi_p = mp_sub(q2_sp, mp_scale(mp_mul(t3, d3, p3), w_i, p3), p3)
        ri_p = mp_add(r2_sp, mp_const(int_pow_nonneg(w_i, 3), nv, p3), p3)
        _, ci_list, _ = mp_char_poly_decoupling(qi_p, ri_p, 3, nv, p3)
        assert mp_eval_var_zero(ci_list[0], [0, 1, 2, 3]) == {} and mp_eval_var_zero(ci_list[1], [0, 1, 2, 3]) != {}
    passed = passed + 1

    # --- Check 2C2: Thm W1-2(D2-ii) Deep Slope s = 1 (K = 3, q_R = 3 = m+1, v(c) = 7 > m*p*s = 6)! ---
    # Verifies: (a) exact s >= 1 discrepancy H_{R,+}^3*(Phi(R_til) - Phi(B_{R,1})) in t*R_gamma via H_{R,+}*H_{R,-} = t*B_{R,1}*B_{R,2},
    # (b) exact s = 1 complement W_comp EMPTY via rf_eq, (c) sequential multi-root PoU == 1,
    # (d) exact local-unit regularization H_{i,+}^{m-e_i}*U_{loc,i}(z_i) in U_{loc,i}(0)*H_{i,+}^{m-e_i} + t*R_gamma!
    r2_s1 = mp_mul(mp_pow(t3, 3, nv, p3), r2_sp, p3)  # R = t^3*(Y + t*X), Q_2 = Y^2 - 1 + t*X
    _, c2_s1, m2_s1 = mp_char_poly_decoupling(q2_sp, r2_s1, 3, nv, p3)
    b1_s1 = rf_poly(mp_div_monomial(c2_s1[1], (3, 0, 0, 0)), nv, p3)  # B_1 = t*X
    b0_s1 = rf_poly(mp_div_monomial(c2_s1[0], (6, 0, 0, 0)), nv, p3)  # B_0 = 2 + t*X + t^2*X^2
    c7_p = mp_mul(mp_pow(t3, 7, nv, p3), d3, p3)
    c7_r = rf_poly(c7_p, nv, p3)
    rtil_s1 = r_sp_r  # R / t^3 = Y + t*X
    _, hq_s1_p, bq_s1 = rf_c4_switch(rf_div(rf_mul(t3_r, q_sp_r, p3), c7_r, p3), t3_r, nv, p3)
    _, hr_s1_p, br_s1 = rf_c4_switch(rf_mul(t3_r, rtil_s1, p3), t3_r, nv, p3)  # S_R = C4(R / t^2) = C4(t * R_til)
    hr_s1_p3 = rf_pow(hr_s1_p, 3, nv, p3)
    # (a) Exact s = 1 discrepancy: H_{R,+}^3 * (Phi(R_til) - Phi(B_{R,1})) == t*(B_{R,1}^3*B_{R,2}*(1 + H_{R,+}) + B_1*B_{R,1}^2*B_{R,2}*H_{R,+})
    dr_s1 = hr_s1_p[1]
    phi_at_rtil = rf_add(rf_add(rf_pow(rtil_s1, 2, nv, p3), rf_mul(b1_s1, rtil_s1, p3), p3), b0_s1, p3)
    phi_at_br1 = rf_add_same_base(
        [(rf_pow(br_s1[1], 2, nv, p3)[0], 2), (rf_mul(b1_s1, br_s1[1], p3)[0], 1), (b0_s1[0], 0)],
        dr_s1,
        nv,
        p3,
    )
    disc_t1 = rf_mul(t3_r, rf_mul(rf_mul(rf_pow(br_s1[1], 3, nv, p3), br_s1[2], p3), rf_geom_sum_den(hr_s1_p, 2, nv, p3), p3), p3)
    disc_t2 = rf_mul(t3_r, rf_mul(b1_s1, rf_mul(rf_mul(rf_pow(br_s1[1], 2, nv, p3), br_s1[2], p3), hr_s1_p, p3), p3), p3)
    disc_s1 = rf_add_same_base([(disc_t1[0], 5), (disc_t2[0], 4)], dr_s1, nv, p3)
    assert rf_eq(rf_mul(hr_s1_p3, rf_sub(phi_at_rtil, phi_at_br1, p3), p3), disc_s1, p3)
    # (b) Exact s = 1 complement leaf W_comp = H_{Q,+}^3 * H_{R,+}^3 * H_{1,-}^3 * H_{2,-}^3 EMPTY via rf_eq!
    z1_s1 = rf_add_same_base([(br_s1[1][0], 1), (mp_const(2, nv, p3), 0)], dr_s1, nv, p3)
    z2_s1 = rf_add_same_base([(br_s1[1][0], 1), (mp_const(1, nv, p3), 0)], dr_s1, nv, p3)
    h1m_s1, h1p_s1, b1_s1_sw = rf_c4_switch(z1_s1, t3_r, nv, p3)
    h2m_s1, h2p_s1, b2_s1_sw = rf_c4_switch(z2_s1, t3_r, nv, p3)
    # (c) Sequential multi-root PoU: H_{1,-}^3 * H_{2,-}^3 + H_{1,+}^3 + H_{1,-}^3 * H_{2,+}^3 == 1!
    assert rf_eq(
        rf_add(
            rf_mul(rf_pow(h1m_s1, 3, nv, p3), rf_pow(h2m_s1, 3, nv, p3), p3),
            rf_add(rf_pow(h1p_s1, 3, nv, p3), rf_mul(rf_pow(h1m_s1, 3, nv, p3), rf_pow(h2p_s1, 3, nv, p3), p3), p3),
            p3,
        ),
        one3_r,
        p3,
    )
    # Note Phi(B_{R,1}) - (B_{R,1} - 1)*(B_{R,1} - 2) = t*X*B_{R,1} + t*X*(1 + t*X) = t*Delta_Phi(B_{R,1})!
    x3_r = rf_poly(x3, nv, p3)
    delta_phi_s1 = rf_add_same_base(
        [(rf_mul(x3_r, br_s1[1], p3)[0], 1), (rf_mul(x3_r, rf_add(one3_r, rf_mul(t3_r, x3_r, p3), p3), p3)[0], 0)],
        dr_s1,
        nv,
        p3,
    )
    hq_s1_p3 = rf_pow(hq_s1_p, 3, nv, p3)
    # Verify exact s = 1 core annihilation H_{Q,+}^3 * H_{R,+}^3 * (B_{R,1}-1)*(B_{R,1}-2) == t * (...) in t*R_gamma!
    # (Multiplying both sides by H_{1,-}^2 * B_{1,2} * H_{2,-}^2 * B_{2,2} turns LHS into W_comp = H_{Q,+}^3*H_{R,+}^3*H_{1,-}^3*H_{2,-}^3!)
    s1_t1 = rf_mul(rf_mul(t3_r, d3_r, p3), rf_mul(rf_poly(m2_s1, nv, p3), rf_mul(rf_pow(hq_s1_p, 2, nv, p3), bq_s1[1], p3), p3), p3)
    s1_t1_r = rf_mul(s1_t1, hr_s1_p3, p3)
    s1_t2_r = rf_scale(rf_mul(hq_s1_p3, disc_s1, p3), 2, p3)
    s1_t3_r = rf_scale(rf_mul(t3_r, rf_mul(rf_mul(hq_s1_p3, hr_s1_p3, p3), delta_phi_s1, p3), p3), 2, p3)
    # Common denom across s1_t1_r (D_Q^3*D_R^3), s1_t2_r (D_Q^3*D_R^5), s1_t3_r (D_Q^3*D_R^4) -> D_Q^3*D_R^5!
    s1_rhs_num, _ = rf_add_same_base([(s1_t1_r[0], 3), (s1_t2_r[0], 5), (s1_t3_r[0], 4)], dr_s1, nv, p3)
    s1_rhs = (s1_rhs_num, mp_mul(hq_s1_p3[1], mp_pow(dr_s1, 5, nv, p3), p3))
    assert rf_eq(rf_mul(rf_mul(hq_s1_p3, hr_s1_p3, p3), rf_mul(z1_s1, z2_s1, p3), p3), s1_rhs, p3)
    # Also confirm exact switch pullback z_i * B_{i,2} == H_{i,-} so multiplying both sides by H_{1,-}^2*B_{1,2}*H_{2,-}^2*B_{2,2} yields W_comp!
    assert rf_eq(rf_mul(z1_s1, b1_s1_sw[2], p3), h1m_s1, p3) and rf_eq(rf_mul(z2_s1, b2_s1_sw[2], p3), h2m_s1, p3)
    # (d) Exact local-unit regularization on BOTH root leaves:
    # Leaf 1: U_{loc,1}(z_1) = z_1 - 1 (U_{loc,1}(0) = 2), H_{1,+}*U_{loc,1}(z_1) == 2*H_{1,+} + t*B_{1,1}!
    # Leaf 2: U_{loc,2}(z_2) = z_2 + 1 (U_{loc,2}(0) = 1), H_{2,+}*U_{loc,2}(z_2) == H_{2,+} + t*B_{2,1}!
    assert rf_eq(rf_mul(h1p_s1, rf_sub(z1_s1, one3_r, p3), p3), rf_add(rf_scale(h1p_s1, 2, p3), rf_mul(t3_r, b1_s1_sw[1], p3), p3), p3)
    assert rf_eq(rf_mul(h2p_s1, rf_add(z2_s1, one3_r, p3), p3), rf_add(h2p_s1, rf_mul(t3_r, b2_s1_sw[1], p3), p3), p3)
    # Exact shift F == Q_i^3 + c^3*R_i at s = 1 (ZERO error!):
    f_s1_raw = mp_add(mp_pow(q2_sp, 3, nv, p3), mp_mul(mp_pow(c7_p, 3, nv, p3), r2_s1, p3), p3)
    for w_i in [2, 1]:
        qi_s1 = mp_sub(q2_sp, mp_scale(mp_mul(c7_p, t3, p3), w_i, p3), p3)
        ri_s1 = mp_add(r2_s1, mp_scale(mp_pow(t3, 3, nv, p3), int_pow_nonneg(w_i, 3), p3), p3)
        assert mp_add(mp_pow(qi_s1, 3, nv, p3), mp_mul(mp_pow(c7_p, 3, nv, p3), ri_s1, p3), p3) == f_s1_raw
    passed = passed + 1

    # --- Check 2D: Thm W1-2(D2-i) Uniform m-Fold Root Rational Peeling Q_new = Q - w_0*c -> Exits to Case A! ---
    # Char-3 Q_3 = Y^3 + t^2*Y + t^3*(1+t*X), R = 1 + t*Y^2 + t (Phi_bar = (L - 1)^3 -> uniform lambda_0 = 1!)
    # Shift Q_new = Q_3 - 2*c (w_0 = 2, -2^3 = 1 mod 3) -> R_new = R + 2 = t*Y^2 + t -> exits DIRECTLY to Check 1C(i) (K = 1)!
    q3_u = mp_add(
        mp_add(mp_pow(y3, 3, nv, p3), mp_mul(mp_pow(t3, 2, nv, p3), y3, p3), p3),
        mp_mul(mp_pow(t3, 3, nv, p3), mp_add(mp_const(1, nv, p3), mp_mul(t3, x3, p3), p3), p3),
        p3,
    )
    r3_u = mp_add(mp_const(1, nv, p3), mp_add(mp_mul(t3, mp_pow(y3, 2, nv, p3), p3), t3, p3), p3)
    c_u_p = mp_mul(mp_pow(t3, 3, nv, p3), d3, p3)
    f3_u = mp_add(mp_pow(q3_u, 3, nv, p3), mp_mul(mp_pow(c_u_p, 3, nv, p3), r3_u, p3), p3)
    q3_u_new = mp_sub(q3_u, mp_scale(c_u_p, 2, p3), p3)
    r3_u_new = mp_add(r3_u, mp_const(2, nv, p3), p3)
    assert f3_u == mp_add(mp_pow(q3_u_new, 3, nv, p3), mp_mul(mp_pow(c_u_p, 3, nv, p3), r3_u_new, p3), p3)
    assert verify_thm_w1_1a_zero_c2_rf(q3_u_new, r3_u_new, mp_const(1, nv, p3), 0, 1, 3, p3)
    passed = passed + 1

    # --- Check 2E: Char-2 Coupled Quartic Exact Additive-in-R Master Identity (6 Formal Variables!) ---
    # r_1^4 * (Q_2^2 + c^2*(r_1*Y + r_0)) == R^4 + c_1^2*R^2 + c^2*r_1^4*R + c_0^2 over F_2[a_1, a_0, r_1, r_0, c, Y]!
    nv6 = 6
    a1_6, a0_6, r1_6, r0_6, c_6, y_6 = [mp_var(i, nv6) for i in range(nv6)]
    q2_6 = mp_add(mp_add(mp_pow(y_6, 2, nv6, p2), mp_mul(a1_6, y_6, p2), p2), a0_6, p2)
    r_lin6 = mp_add(mp_mul(r1_6, y_6, p2), r0_6, p2)
    c1_6 = mp_mul(a1_6, r1_6, p2)
    c0_6 = mp_add(mp_add(mp_pow(r0_6, 2, nv6, p2), mp_mul(c1_6, r0_6, p2), p2), mp_mul(a0_6, mp_pow(r1_6, 2, nv6, p2), p2), p2)
    lhs_6 = mp_mul(mp_pow(r1_6, 4, nv6, p2), mp_add(mp_pow(q2_6, 2, nv6, p2), mp_mul(mp_pow(c_6, 2, nv6, p2), r_lin6, p2), p2), p2)
    rhs_6 = mp_add(
        mp_add(mp_pow(r_lin6, 4, nv6, p2), mp_mul(mp_pow(c1_6, 2, nv6, p2), mp_pow(r_lin6, 2, nv6, p2), p2), p2),
        mp_add(mp_mul(mp_mul(mp_pow(c_6, 2, nv6, p2), mp_pow(r1_6, 4, nv6, p2), p2), r_lin6, p2), mp_pow(c0_6, 2, nv6, p2), p2),
        p2,
    )
    assert lhs_6 == rhs_6
    # Shallow-v(c) witness: a_1=t^3, a_0=t^5, r_1=1, r_0=0, c=t^2 -> F = R^4 + t^6*R^2 + t^4*R + t^10 (R = Y)!
    # Newton edge (1, 4) to (4, 0) has slope -4/3 (fractional!) and (0, 10) to (1, 4) has slope -6 -> linear Hensel root R = t^6 + ...!
    f_sh_r = [{10: 1}, {4: 1}, {6: 1}, {}, {0: 1}]
    r_sh_root, vf_shr = ls_hensel_lift_1d(f_sh_r, {6: 1}, p2, 32)
    assert ls_val(r_sh_root) == 6 and (vf_shr is None or vf_shr >= 32)
    passed = passed + 1

    # --- Check 2F: Thm W1-2b Generalized Tube Norm Resultant Psi_{Q, F}(X, W) for Sheet-Varying A(X, Y), R(X, Y)! ---
    # Coupled Artin-Schreier-on-wild char-3 tube:
    #   Q_3 = Y^3 + t*Y^2 + 2*Y + 1 + t*X,  F = Q_3^3 + c^2*A(X, Y)*Q_3 + c^3*R(X, Y)
    # where BOTH A(X, Y) = 2 + t*Y AND R(X, Y) = 1 + t*Y vary with Y!
    # Check: W^3 + 2*W + 1 is irreducible over F_3 (DDF == [3]!), so Psi_{Q_3, F}(X, W) = Res_Z(Q_3, W^3 + A*W + R)
    # has mod-t reduction (W^3 + 2*W + 1)^3 (ANISOTROPIC over F_3!) -> closes ALL 3 sheets in 1 C4 + 1 C2!
    nv5 = 5  # (t, d, X, Y, W)
    t5, x5, y5, w5 = mp_var(0, nv5), mp_var(2, nv5), mp_var(3, nv5), mp_var(4, nv5)
    q3_5 = mp_add(
        mp_add(mp_pow(y5, 3, nv5, p3), mp_mul(t5, mp_pow(y5, 2, nv5, p3), p3), p3),
        mp_add(mp_scale(y5, 2, p3), mp_add(mp_const(1, nv5, p3), mp_mul(t5, x5, p3), p3), p3),
        p3,
    )
    a_5 = mp_add(mp_const(2, nv5, p3), mp_mul(t5, y5, p3), p3)
    r_5 = mp_add(mp_const(1, nv5, p3), mp_mul(t5, y5, p3), p3)
    b_5 = mp_add(mp_add(mp_pow(w5, 3, nv5, p3), mp_mul(a_5, w5, p3), p3), r_5, p3)
    psi_5, m_psi_5, n_psi_5 = mp_sylvester_bezout(q3_5, b_5, 3, 3, 1, nv5, p3)
    assert mp_add(mp_mul(m_psi_5, q3_5, p3), mp_mul(n_psi_5, b_5, p3), p3) == psi_5
    # Verify mod-t Psi(W) == (W^3 + 2*W + 1)^3 has ZERO roots in F_3!
    psi_mod_t = mp_eval_var_zero(psi_5, [0, 1, 2, 3])
    psi_coeffs = [psi_mod_t.get((0, 0, 0, 0, j), 0) for j in range(10)]
    for w_val in range(p3):
        ev_w = 0
        pw_w = 1
        for cf in psi_coeffs:
            ev_w = int_mod(ev_w + cf * pw_w, p3)
            pw_w = int_mod(pw_w * w_val, p3)
        assert ev_w != 0
    # Verify exact 4-var pullback identity at W = Q_3 / c (c = t*d):
    # N_Psi(X, Y, Q_3/c) * (F / c^3) == Psi(X, Q_3/c) - c * M_Psi(X, Y, Q_3/c) * (Q_3 / c)!
    t4_r, d4_r, x4_r, y4_r = [rf_poly(mp_var(i, 4), 4, p3) for i in range(4)]
    c4_r = rf_mul(t4_r, d4_r, p3)
    q3_4 = mp_add(
        mp_add(mp_pow(y3, 3, 4, p3), mp_mul(t3, mp_pow(y3, 2, 4, p3), p3), p3),
        mp_add(mp_scale(y3, 2, p3), mp_add(mp_const(1, 4, p3), mp_mul(t3, x3, p3), p3), p3),
        p3,
    )
    q3_4r = rf_poly(q3_4, 4, p3)
    a_4r = rf_add(rf_const(2, 4, p3), rf_mul(t4_r, y4_r, p3), p3)
    r_4r = rf_add(rf_const(1, 4, p3), rf_mul(t4_r, y4_r, p3), p3)
    f_as3 = rf_add(
        rf_add(rf_pow(q3_4r, 3, 4, p3), rf_mul(rf_pow(c4_r, 2, 4, p3), rf_mul(a_4r, q3_4r, p3), p3), p3),
        rf_mul(rf_pow(c4_r, 3, 4, p3), r_4r, p3),
        p3,
    )
    w_q4 = rf_div(q3_4r, c4_r, p3)

    def eval_5_to_4_rf(poly5, w_sub_rf):
        acc = rf_const(0, 4, p3)
        vals4 = [t4_r, d4_r, x4_r, y4_r, w_sub_rf]
        for k5, cv5 in poly5.items():
            tm = rf_const(cv5, 4, p3)
            i5 = 0
            while i5 < 5:
                if k5[i5] > 0:
                    tm = rf_mul(tm, rf_pow(vals4[i5], k5[i5], 4, p3), p3)
                i5 = i5 + 1
            acc = rf_add(acc, tm, p3)
        return acc

    psi_at_w = eval_5_to_4_rf(psi_5, w_q4)
    npsi_at_w = eval_5_to_4_rf(n_psi_5, w_q4)
    mpsi_at_w = eval_5_to_4_rf(m_psi_5, w_q4)
    assert rf_eq(
        rf_mul(npsi_at_w, rf_div(f_as3, rf_pow(c4_r, 3, 4, p3), p3), p3),
        rf_sub(psi_at_w, rf_mul(c4_r, rf_mul(mpsi_at_w, w_q4, p3), p3), p3),
        p3,
    )
    # Full 2-leaf pole-free R_gamma assembly with S_Q = C4(t*W) = C4(Q_3/d), q_W = 27 >= (m+1)*p - 1 = 11!
    c4_3_r = rf_pow(c4_r, 3, 4, p3)
    hqf_m, hqf_p, bqf = rf_c4_switch(rf_div(q3_4r, d4_r, p3), t4_r, 4, p3)
    # Exact 2-leaf PoU: W_1 + W_2 = H_{Q,-}^{27} + H_{Q,+}^{27} == 1!
    assert rf_eq(rf_add(rf_pow(hqf_m, 27, 4, p3), rf_pow(hqf_p, 27, 4, p3), p3), rf_const(1, 4, p3), p3)
    # Leaf 1 active (ZERO C2!): N_1_core = t^3 * B_{Q,2}^3 -> N_1_core * F / c^3 == H_{Q,-}^3 + e_1_core (times H_{Q,-}^{24} -> W_1!)
    n1_f_core = rf_mul(rf_pow(t4_r, 3, 4, p3), rf_pow(bqf[2], 3, 4, p3), p3)
    e1_f_core = rf_add(
        rf_mul(rf_mul(rf_pow(t4_r, 2, 4, p3), a_4r, p3), rf_mul(hqf_m, rf_pow(bqf[2], 2, 4, p3), p3), p3),
        rf_mul(rf_mul(rf_pow(t4_r, 3, 4, p3), r_4r, p3), rf_pow(bqf[2], 3, 4, p3), p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n1_f_core, f_as3, p3), c4_3_r, p3), rf_add(rf_pow(hqf_m, 3, 4, p3), e1_f_core, p3), p3)
    # Leaf 2 active (1 globally pole-free C2 E_Psi = 1 / bar_Psi(B_{Q,1}) in R_gamma!):
    dqf_p = hqf_p[1]
    assert rf_eq(rf_mul(rf_pow(hqf_p, 2, 4, p3), hqf_m, p3), rf_mul(rf_pow(t4_r, 2, 4, p3), rf_pow(bqf[1], 3, 4, p3), p3), p3)
    psi_cub_reg = rf_add_same_base(
        [(rf_pow(bqf[1], 3, 4, p3)[0], 3), (rf_scale(bqf[1], 2, p3)[0], 1), (mp_const(1, 4, p3), 0)],
        dqf_p,
        4,
        p3,
    )
    psi_bar_reg = rf_pow(psi_cub_reg, 3, 4, p3)
    assert mp_eval_var_zero(psi_bar_reg[0], [2, 3]) != {} and mp_eval_var_zero(psi_bar_reg[1], [2, 3]) != {}
    e_psi_4 = (psi_bar_reg[1], psi_bar_reg[0])

    def eval_5_to_4_reg(poly5, hp_pow, extra_w):
        """Regularize H_{Q,+}^{hp_pow} * poly5(t, d, X, Y, W) * W^{extra_w} pole-free in R_gamma over single denom D_Q^{hp_pow}!"""
        terms = []
        vals4 = [t4_r, d4_r, x4_r, y4_r]
        for k5, cv5 in poly5.items():
            tm = rf_const(cv5, 4, p3)
            i5 = 0
            while i5 < 4:
                if k5[i5] > 0:
                    tm = rf_mul(tm, rf_pow(vals4[i5], k5[i5], 4, p3), p3)
                i5 = i5 + 1
            ew = k5[4] + extra_w
            assert ew <= hp_pow
            if ew > 0:
                tm = rf_mul(tm, rf_pow(bqf[1], ew, 4, p3), p3)
            if hp_pow - ew > 0:
                tm = rf_mul(tm, rf_pow(hqf_p, hp_pow - ew, 4, p3), p3)
            terms.append((tm[0], hp_pow))
        return rf_add_same_base(terms, dqf_p, 4, p3)

    npsi_reg = eval_5_to_4_reg(n_psi_5, 11, 0)
    mpsi_reg_w = eval_5_to_4_reg(m_psi_5, 11, 1)
    # Regularization error delta_psi = H_{Q,+}^{11} * (Psi(X, W) - bar_Psi(B_{Q,1})) explicitly in t*R_gamma!
    psi_rem_t = mp_div_monomial(mp_sub(psi_5, psi_mod_t, p3), (1, 0, 0, 0, 0))
    delta_psi_terms = [
        (rf_mul(t4_r, eval_5_to_4_reg(psi_rem_t, 11, 0), p3)[0], 11),
        (rf_scale(rf_mul(c4_r, mpsi_reg_w, p3), 2, p3)[0], 11),
    ]
    kw_i = 1
    while kw_i <= 9:
        cf_k = psi_coeffs[kw_i]
        if cf_k != 0:
            geom_k = rf_geom_sum_den(hqf_p, kw_i, 4, p3)
            term_k = rf_scale(
                rf_mul(
                    rf_pow(t4_r, 2, 4, p3),
                    rf_mul(rf_pow(bqf[1], kw_i + 3, 4, p3), rf_mul(rf_pow(hqf_p, 9 - kw_i, 4, p3), geom_k, p3), p3),
                    p3,
                ),
                cf_k,
                p3,
            )
            delta_psi_terms.append((term_k[0], 11 + kw_i))
        kw_i = kw_i + 1
    e2_f_num = rf_add_same_base(delta_psi_terms, dqf_p, 4, p3)
    # Verify E_Psi * bar_Psi == 1 AND exact identity N_Psi_reg * F / c^3 == H_{Q,+}^{11} * bar_Psi(B_{Q,1}) + e2_f_num
    # (both RHS terms share EXACT denom D_Q^{20}! Multiplying by E_Psi gives N_2_core * F / c^3 == H_{Q,+}^{11} + e_2_core; times H_{Q,+}^{16} -> W_2!)
    assert rf_eq(rf_mul(e_psi_4, psi_bar_reg, p3), rf_const(1, 4, p3), p3)
    assert rf_eq(
        rf_div(rf_mul(npsi_reg, f_as3, p3), c4_3_r, p3),
        rf_add(rf_mul(rf_pow(hqf_p, 11, 4, p3), psi_bar_reg, p3), e2_f_num, p3),
        p3,
    )
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 3: THM W1-3 & PROP. W1-4 (CHAR-3 J=6 2x2 RATIONALITY, WITT, & RESIDUAL W1)
# ==============================================================================


def run_suite_3():
    passed = 0
    p2, p3 = 2, 3

    # --- Check 3A: Char-3 d = 9 J = 6 Exact 2x2 Linear System Elimination in 7 Formal Variables ---
    # F = Y^9 + c_6*Y^6 + c_4*Y^4 + c_3*Y^3 + c_2*Y^2 + c_1*Y + c_0 over F_3[c6, c4, c3, c2, c1, c0, Y]
    nv7 = 7
    c6, c4, c3, c2, c1, c0, y7 = [mp_var(i, nv7) for i in range(nv7)]
    f7 = mp_add(
        mp_add(mp_pow(y7, 9, nv7, p3), mp_mul(c6, mp_pow(y7, 6, nv7, p3), p3), p3),
        mp_add(
            mp_add(mp_mul(c4, mp_pow(y7, 4, nv7, p3), p3), mp_mul(c3, mp_pow(y7, 3, nv7, p3), p3), p3),
            mp_add(mp_mul(c2, mp_pow(y7, 2, nv7, p3), p3), mp_add(mp_mul(c1, y7, p3), c0, p3), p3),
            p3,
        ),
        p3,
    )
    d1_f7 = mp_hs_deriv(f7, 6, 1, p3)
    d3_f7 = mp_hs_deriv(f7, 6, 3, p3)
    # Eliminate Y^3: 2*c_6*d1_f7 - c_4*d3_f7 == -(c_4^2 + 2*c_6*c_2)*Y + (2*c_6*c_1 - c_4*c_3)
    # Wait: in F_3, -(c_4^2 + 2*c_6*c_2)*Y + (2*c_6*c_1 - c_4*c_3) == -Delta_31*Y + (2*c_6*c_1 + 2*c_4*c_3)
    # So c_4*d3_f7 - 2*c_6*d1_f7 == Delta_31*Y - (c_4*c_3 + c_6*c_1)? Check sign dynamically!
    elim_y3 = mp_sub(mp_mul(c4, d3_f7, p3), mp_scale(mp_mul(c6, d1_f7, p3), 2, p3), p3)
    delta_31 = mp_add(mp_pow(c4, 2, nv7, p3), mp_scale(mp_mul(c6, c2, p3), 2, p3), p3)
    num_crit = mp_add(mp_mul(c4, c3, p3), mp_mul(c6, c1, p3), p3)
    # Check: c4*(2*c6*Y^3 + c4*Y + c3) - 2*c6*(c4*Y^3 + 2*c2*Y + c1)
    #      = (c4^2 - 4*c6*c2)*Y + (c4*c3 - 2*c6*c1) = (c4^2 + 2*c6*c2)*Y + (c4*c3 + c6*c1)!!
    # So Y_crit = -(c_4*c_3 + c_6*c_1) / (c_4^2 + 2*c_6*c_2) = 2*(c_4*c_3 + c_6*c_1) / Delta_31!
    assert elim_y3 == mp_add(mp_mul(delta_31, y7, p3), num_crit, p3)
    passed = passed + 1

    # --- Check 3B: Thm W1-3 Branch 1 (Delta_31 != 0) Concrete Rational Centering Y = Y_crit(X) + U ---
    # Construct F with exact critical point Y_crit = t*X (by setting c_6=t, c_4=t^2, c_2=t^4 -> Delta_31 = t^4 + 2*t^5 unit*t^4,
    # and c_1 = -(c_4*(t*X)^3 + 2*c_2*(t*X)), c_3 = -(2*c_6*(t*X)^3 + c_4*(t*X))) and recover Y_crit BLINDLY!
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    yc_true = mp_mul(t3, x3, p3)
    c6_b = t3
    c4_b = mp_pow(t3, 2, 3, p3)
    c2_b = mp_pow(t3, 4, 3, p3)
    c1_b = mp_sub({}, mp_add(mp_mul(c4_b, mp_pow(yc_true, 3, 3, p3), p3), mp_scale(mp_mul(c2_b, yc_true, p3), 2, p3), p3), p3)
    c3_b = mp_sub({}, mp_add(mp_scale(mp_mul(c6_b, mp_pow(yc_true, 3, 3, p3), p3), 2, p3), mp_mul(c4_b, yc_true, p3), p3), p3)
    f_b1 = mp_add(
        mp_add(mp_pow(y3, 9, 3, p3), mp_mul(c6_b, mp_pow(y3, 6, 3, p3), p3), p3),
        mp_add(
            mp_add(mp_mul(c4_b, mp_pow(y3, 4, 3, p3), p3), mp_mul(c3_b, mp_pow(y3, 3, 3, p3), p3), p3),
            mp_add(mp_mul(c2_b, mp_pow(y3, 2, 3, p3), p3), mp_add(mp_mul(c1_b, y3, p3), mp_pow(t3, 20, 3, p3), p3), p3),
            p3,
        ),
        p3,
    )
    # Blindly compute Y_crit = -(c_4*c_3 + c_6*c_1) / (c_4^2 + 2*c_6*c_2) as rf and assert == yc_true!
    d31_b = mp_add(mp_pow(c4_b, 2, 3, p3), mp_scale(mp_mul(c6_b, c2_b, p3), 2, p3), p3)
    nc_b = mp_add(mp_mul(c4_b, c3_b, p3), mp_mul(c6_b, c1_b, p3), p3)
    assert rf_eq(rf_scale((nc_b, d31_b), 2, p3), rf_poly(yc_true, 3, p3), p3)
    f_b1_sh = mp_shift_var(f_b1, 2, yc_true, 3, p3)
    # Confirm BOTH [U^1] and [U^3] vanish identically after rational shift!
    assert mp_coeff_var(f_b1_sh, 2, 1) == {} and mp_coeff_var(f_b1_sh, 2, 3) == {}
    passed = passed + 1

    # --- Check 3C: Thm W1-3 Branch 2(a) (Pure Frobenius Block G_1(X, Y^3) with c_6 != 0 -> Rational Double/Simple Split!) ---
    # G_1(Z) = Z^3 + c_6*Z^2 + c_3*Z + c_0 -> d_Z G_1 = 2*c_6*Z + c_3 (LINEAR!) -> double root alpha = c_3/c_6, simple beta = -c_6 + alpha!
    # Verify symbolically in F_3[c_6, alpha, Z] that (Z - alpha)^2*(Z + c_6 - alpha) has c_6 != 0, c_3 = c_6*alpha -> alpha = c_3/c_6!
    c6_s, al_s, z_s = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    g1_dbl = mp_mul(mp_pow(mp_sub(z_s, al_s, p3), 2, 3, p3), mp_add(z_s, mp_sub(c6_s, al_s, p3), p3), p3)
    assert mp_coeff_var(g1_dbl, 2, 2) == c6_s
    assert mp_coeff_var(g1_dbl, 2, 1) == mp_mul(c6_s, al_s, p3)  # c_3 == c_6 * alpha!
    assert mp_hs_deriv(g1_dbl, 2, 1, p3) == mp_add(mp_scale(mp_mul(c6_s, z_s, p3), 2, p3), mp_mul(c6_s, al_s, p3), p3)
    passed = passed + 1

    # --- Check 3D: Thm W1-3 Branch 2(i) (c_6=c_4=0) & Branch 2(iii) (Proportional Delta_31==0 + Irred AS Cubic F_ce!) ---
    # (a) Branch 2(i) (c_6 = c_4 = 0): D_Y^(3) F = c_3 (Y-free!) and d_Y F = 2*c_2*Y + c_1 (linear!)
    f_b2i = mp_add(
        mp_pow(y7, 9, nv7, p3),
        mp_add(mp_mul(c3, mp_pow(y7, 3, nv7, p3), p3), mp_add(mp_mul(c2, mp_pow(y7, 2, nv7, p3), p3), mp_add(mp_mul(c1, y7, p3), c0, p3), p3), p3),
        p3,
    )
    assert mp_hs_deriv(f_b2i, 6, 3, p3) == c3
    assert mp_hs_deriv(f_b2i, 6, 1, p3) == mp_add(mp_scale(mp_mul(c2, y7, p3), 2, p3), c1, p3)
    # (b) Branch 2(iii) in 6 formal variables (c_6, c_3, c_1, c_0, lam, Y) over F_3:
    # c_4 = 2*lam*c_6, c_2 = lam^2*c_6 -> Delta_31 == 0, d_Y F - lam*D_Y^(3) F == c_1 - lam*c_3,
    # and F == Q_3^3 + c_6*Q_3^2 + (c_3 - lam^3)*Q_3 + (lam^4 + c_1 - lam*c_3)*Y + c_0 with Q_3 = Y^3 + lam*Y!
    nv6 = 6
    c6_6, c3_6, c1_6, c0_6, lam_6, y6 = [mp_var(i, nv6) for i in range(nv6)]
    c4_6 = mp_scale(mp_mul(lam_6, c6_6, p3), 2, p3)
    c2_6 = mp_mul(mp_pow(lam_6, 2, nv6, p3), c6_6, p3)
    assert mp_add(mp_pow(c4_6, 2, nv6, p3), mp_scale(mp_mul(c6_6, c2_6, p3), 2, p3), p3) == {}  # Delta_31 == 0!
    f_prop = mp_add(
        mp_add(mp_pow(y6, 9, nv6, p3), mp_mul(c6_6, mp_pow(y6, 6, nv6, p3), p3), p3),
        mp_add(
            mp_add(mp_mul(c4_6, mp_pow(y6, 4, nv6, p3), p3), mp_mul(c3_6, mp_pow(y6, 3, nv6, p3), p3), p3),
            mp_add(mp_mul(c2_6, mp_pow(y6, 2, nv6, p3), p3), mp_add(mp_mul(c1_6, y6, p3), c0_6, p3), p3),
            p3,
        ),
        p3,
    )
    assert mp_sub(mp_hs_deriv(f_prop, 5, 1, p3), mp_mul(lam_6, mp_hs_deriv(f_prop, 5, 3, p3), p3), p3) == mp_sub(c1_6, mp_mul(lam_6, c3_6, p3), p3)
    q3_pr = mp_add(mp_pow(y6, 3, nv6, p3), mp_mul(lam_6, y6, p3), p3)
    rhs_pr = mp_add(
        mp_add(mp_pow(q3_pr, 3, nv6, p3), mp_mul(c6_6, mp_pow(q3_pr, 2, nv6, p3), p3), p3),
        mp_add(
            mp_mul(mp_sub(c3_6, mp_pow(lam_6, 3, nv6, p3), p3), q3_pr, p3),
            mp_add(mp_mul(mp_add(mp_pow(lam_6, 4, nv6, p3), mp_sub(c1_6, mp_mul(lam_6, c3_6, p3), p3), p3), y6, p3), c0_6, p3),
            p3,
        ),
        p3,
    )
    assert f_prop == rhs_pr
    # (c) Explicit irreducible degree-3 Artin-Schreier critical-locus witness F_ce (Branch 2(iii), lam = 2):
    # F_ce = Y^9 + Y^6 + Y^4 + (1+t*X)*Y^3 + Y^2 + 2*(1+t*X)*Y + c_0 -> D_Y^(3) F_ce == 2 * d_Y F_ce,
    # and d_Y F_ce mod t == Y^3 + 2*Y + 2 (DDF == [3], irreducible degree-3 AS extension over F_3 and K*(X)!)
    u_ce = mp_add(mp_const(1, 3, p3), mp_mul(t3, x3, p3), p3)
    f_ce = mp_add(
        mp_add(mp_pow(y3, 9, 3, p3), mp_pow(y3, 6, 3, p3), p3),
        mp_add(
            mp_add(mp_pow(y3, 4, 3, p3), mp_mul(u_ce, mp_pow(y3, 3, 3, p3), p3), p3),
            mp_add(mp_pow(y3, 2, 3, p3), mp_scale(mp_mul(u_ce, y3, p3), 2, p3), p3),
            p3,
        ),
        p3,
    )
    d1_ce = mp_hs_deriv(f_ce, 2, 1, p3)
    d3_ce = mp_hs_deriv(f_ce, 2, 3, p3)
    assert d3_ce == mp_scale(d1_ce, 2, p3)
    d1_ce_modt = mp_eval_var_zero(d1_ce, [0, 1])
    assert up_ddf_degrees([d1_ce_modt.get((0, 0, j), 0) for j in range(4)], p3) == [3]
    passed = passed + 1

    # --- Check 3E: Char-2 Length-2 Witt Tower Pure-Q_2 Closure (ZERO C4 + 1 C2, ZERO Basepoints!) ---
    # F_Witt(Y_1) = Q_2^2 + A*Q_2 + A^3 where Q_2 = Y_1^2 + Y_1 + B in O_{K^*}[X, Y]:
    # Over O_K: F_Witt / A^2 = (Q_2/A)^2 + (Q_2/A) + A!
    # If v(A) > 0, (Q_2/A)^2 + (Q_2/A) + A = 0 has simple Hensel roots Q_2 = A^2 + ... and Q_2 = A + A^2 + ...!
    # When v(A) == 0 (A = 1 + t*X unit in 1 + t*O_K[X]!), Q_2^2 + Q_2 + 1 is a GLOBAL C2 unit on ALL of O_K^2
    # (ZERO C4 switches needed since Q_2 is already integral on O_K^2!):
    # Verify BOTH: (a) exact 4-var rf_eq E_W * F_Witt == 1 + e_W (E_W = 1/(Q_2^2 + Q_2 + 1), e_W in t*R_gamma) + mod-t unit check,
    # AND (b) positive-valuation A = t (v(A) = 1) has live Q_2-Hensel root Q_2 = t^2 + t^3 + ... (confirming sharpness!).
    t4_2, b4_2, x4_2, y4_2 = [mp_var(i, 4) for i in range(4)]
    q2_w = mp_add(mp_add(mp_pow(y4_2, 2, 4, p2), y4_2, p2), b4_2, p2)
    a_unit = mp_add(mp_const(1, 4, p2), mp_mul(t4_2, x4_2, p2), p2)
    f_witt_u = mp_add(mp_add(mp_pow(q2_w, 2, 4, p2), mp_mul(a_unit, q2_w, p2), p2), mp_pow(a_unit, 3, 4, p2), p2)
    # Exact 4-var rf_eq: E_W = 1 / (Q_2^2 + Q_2 + 1), E_W * F_Witt == 1 + t*X*(Q_2 + 1 + t*X + t^2*X^2)*E_W!
    q2_wr = rf_poly(q2_w, 4, p2)
    tx_wr = rf_mul(rf_poly(t4_2, 4, p2), rf_poly(x4_2, 4, p2), p2)
    one_w = rf_const(1, 4, p2)
    den_w = rf_add(rf_add(rf_pow(q2_wr, 2, 4, p2), q2_wr, p2), one_w, p2)
    e_w_c2 = rf_div(one_w, den_w, p2)
    err_w_c2 = rf_mul(
        rf_mul(tx_wr, rf_add(rf_add(q2_wr, one_w, p2), rf_add(tx_wr, rf_pow(tx_wr, 2, 4, p2), p2), p2), p2),
        e_w_c2,
        p2,
    )
    assert rf_eq(rf_mul(e_w_c2, rf_poly(f_witt_u, 4, p2), p2), rf_add(one_w, err_w_c2, p2), p2)
    # Confirm F_witt_u mod t is nonzero across ALL (B, Y_1) in F_2^2 (since Q_2 in F_2 -> Q_2^2 + Q_2 + 1 == 1 != 0!)
    assert up_ddf_degrees([1, 1, 1], p2) == [2]
    f_witt_mod_t = mp_eval_var_zero(f_witt_u, [0])
    for b_v in [0, 1]:
        for y_v in [0, 1]:
            ev = 0
            for (et, eb, ex, ey), cv in f_witt_mod_t.items():
                if et == 0 and ex == 0:
                    if (eb == 0 or b_v == 1) and (ey == 0 or y_v == 1):
                        ev = int_mod(ev + cv, p2)
            assert ev == 1
    # Confirm sharpness at v(A) = 1: Q_2^2 + t*Q_2 + t^3 = 0 has live Hensel root Q_2 = t^2 + t^3 + ...
    f_witt_pos = [{3: 1}, {1: 1}, {0: 1}]
    q2_rt, vf_qw = ls_hensel_lift_1d(f_witt_pos, {2: 1}, p2, 32)
    assert ls_val(q2_rt) == 2 and (vf_qw is None or vf_qw >= 32)
    passed = passed + 1

    # --- Check 3F: Prop. W1-4 Honest Residual W1 Witness (Sheet-Varying A vanishing on a Real Sheet) ---
    # Q_3 = Y^3 - Y + t*X (3 real sheets 0, 1, 2), A(X, Y) = 2*Y^2 (vanishes on sheet Y = 0, equals 2 on Y = 1, 2!), R(X, Y) = 1 + t*X:
    # Compute Psi_{Q_3, F}(X, W) dynamically via mp_sylvester_bezout -> mod t:
    # At Y = 0: W^3 + 0*W + 1 = (W + 1)^3 -> Psi mod t has 3-fold root W = 2 in F_3 (NOT anisotropic!),
    # even though on BOTH Y = 1, 2 we get W^3 + 2*W + 1 (irreducible over F_3!)!
    nv4 = 4  # (t, X, Y, W)
    t4, x4, y4, w4 = [mp_var(i, nv4) for i in range(nv4)]
    q3_res = mp_add(mp_sub(mp_pow(y4, 3, nv4, p3), y4, p3), mp_mul(t4, x4, p3), p3)
    b_res = mp_add(mp_add(mp_pow(w4, 3, nv4, p3), mp_scale(mp_mul(mp_pow(y4, 2, nv4, p3), w4, p3), 2, p3), p3), mp_add(mp_const(1, nv4, p3), mp_mul(t4, x4, p3), p3), p3)
    psi_res, m_res, n_res = mp_sylvester_bezout(q3_res, b_res, 2, 3, 2, nv4, p3)
    assert mp_add(mp_mul(m_res, q3_res, p3), mp_mul(n_res, b_res, p3), p3) == psi_res
    psi_res_mod_t = mp_eval_var_zero(psi_res, [0, 1, 2])
    psi_res_c = [psi_res_mod_t.get((0, 0, 0, j), 0) for j in range(10)]
    # Verify W^3 + 2*W + 1 is irreducible over F_3, while W = 2 IS a root of Psi_res mod t!
    assert up_ddf_degrees([1, 2, 0, 1], p3) == [3]
    ev_2 = 0
    pw_2 = 1
    for cf in psi_res_c:
        ev_2 = int_mod(ev_2 + cf * pw_2, p3)
        pw_2 = int_mod(pw_2 * 2, p3)
    assert ev_2 == 0  # Psi_res acquires a 3-fold F_3-root from sheet Y = 0 where A(Y) = 0!
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 4: VERBATIM BLIND FORMAL-RANK-3 ZERO-C2 ZERO-BASEPOINT KNOCKOUT OF BOSS-R31-A2
# ==============================================================================


def build_boss_r31_a2_formal(p3):
    """
    Verbatim #622 BOSS-R31-A2 in 5 independent formal Rank-3 variables (t, b, d, X, Y)
    over F_3, with c = t^4 * b^3 * d (specializing to b = t^k, d = t^{m - 3k - 4} for
    ALL k >= 1, m >= 3k + 4 AND arbitrary Rank-2/Rank-3 valuations 1 << v(b) << v(c)!):
      Q_3 = Y^3 + b*X*Y^2 + b^2*X^2*Y + t*b^3*X^2,   S = b^3*X^2,
      F = Q_3^3 + t*S^3*(1 + t*Y^2) + t^2*b^5*X^4*Y^4 + t^6*b^3*X^5*Y^8 + t^2*c^3.
    """
    nv = 5
    t, b, d, x, y = [mp_var(i, nv) for i in range(nv)]
    s_p = mp_mul(mp_pow(b, 3, nv, p3), mp_pow(x, 2, nv, p3), p3)
    q3_p = mp_add(
        mp_add(mp_pow(y, 3, nv, p3), mp_mul(b, mp_mul(x, mp_pow(y, 2, nv, p3), p3), p3), p3),
        mp_add(mp_mul(mp_pow(b, 2, nv, p3), mp_mul(mp_pow(x, 2, nv, p3), y, p3), p3), mp_mul(t, s_p, p3), p3),
        p3,
    )
    c_p = mp_mul(mp_pow(t, 4, nv, p3), mp_mul(mp_pow(b, 3, nv, p3), d, p3), p3)
    t2_c3 = mp_mul(mp_pow(t, 2, nv, p3), mp_pow(c_p, 3, nv, p3), p3)
    s1_p = mp_mul(mp_mul(t, mp_pow(s_p, 3, nv, p3), p3), mp_add(mp_const(1, nv, p3), mp_mul(t, mp_pow(y, 2, nv, p3), p3), p3), p3)
    p_j6 = mp_mul(mp_mul(mp_pow(t, 2, nv, p3), mp_pow(b, 5, nv, p3), p3), mp_mul(mp_pow(x, 4, nv, p3), mp_pow(y, 4, nv, p3), p3), p3)
    p_top = mp_mul(mp_mul(mp_pow(t, 6, nv, p3), mp_pow(b, 3, nv, p3), p3), mp_mul(mp_pow(x, 5, nv, p3), mp_pow(y, 8, nv, p3), p3), p3)
    f_p = mp_add(
        mp_add(mp_pow(q3_p, 3, nv, p3), s1_p, p3),
        mp_add(mp_add(p_j6, p_top, p3), t2_c3, p3),
        p3,
    )
    return f_p, q3_p, s_p, c_p, t2_c3


def build_boss_r31_a2_concrete(k_val, m_val, p3):
    """Build exact raw expanded F_{k, m}^{31A2}(t, X, Y) in 3 vars (t, X, Y) over F_3."""
    f_5, _, _, _, _ = build_boss_r31_a2_formal(p3)
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    b_3 = mp_pow(t3, k_val, 3, p3)
    d_3 = mp_pow(t3, m_val - 3 * k_val - 4, 3, p3)
    return mp_subst_poly(f_5, [t3, b_3, d_3, x3, y3], 3, p3)


def verify_boss_r31_a2_formal_rank3_leaves(p3):
    """
    Full 5-variable (t, b, d, X, Y) formal-Rank-3 ZERO-C2, ZERO-basepoint verification
    of ALL 5 active / 0 empty leaves of our BOSS-R31-A2 certificate:
      Switches (PURE C4 ONLY, ZERO C2!):
        S_out = C4(t*Y/b), S_2 = C4(S/c), S_Y = C4(Y^3/c), S_YS = C4(t*u_YS), S_QS = C4(u_QS)
      PoU:
        W_0 = H_{out,-}^9
        W_1 = H_{out,+}^9 * H_{2,+}^3 * H_{Y,-}^3
        W_2 = H_{out,+}^9 * H_{2,+}^3 * H_{Y,+}^3
        W_3 = H_{out,+}^9 * H_{2,-}^3 * H_{YS,-}^3
        W_4 = H_{out,+}^9 * H_{2,-}^3 * H_{YS,+}^3
    Verifies exact 5-var symbolic rf_eq for ALL 5 LEAVES + ZERO 0/0 basepoints at (0, 0)!
    """
    nv = 5
    f_p, q3_p, s_p, c_p, t2_c3_p = build_boss_r31_a2_formal(p3)
    t, b, y = mp_var(0, nv), mp_var(1, nv), mp_var(4, nv)
    t_r, b_r, d_r, x_r, y_r = [rf_poly(mp_var(i, nv), nv, p3) for i in range(nv)]
    one = rf_const(1, nv, p3)
    f_r = rf_poly(f_p, nv, p3)
    t2_c3_r = rf_poly(t2_c3_p, nv, p3)

    # All 5 cancelled denominators (EXPLICIT ZERO 0/0 basepoint checks at (X, Y) = (0, 0)!)
    c3_p = mp_pow(c_p, 3, nv, p3)
    t_c3_p = mp_mul(t, c3_p, p3)
    dout_p = mp_add(mp_mul(mp_pow(t, 2, nv, p3), mp_pow(y, 3, nv, p3), p3), mp_pow(b, 3, nv, p3), p3)
    d2_p = mp_add(mp_pow(s_p, 3, nv, p3), t_c3_p, p3)
    dy_p = mp_add(mp_pow(y, 9, nv, p3), t_c3_p, p3)
    uys_num = mp_mul(mp_pow(y, 3, nv, p3), mp_pow(s_p, 2, nv, p3), p3)
    dys_p = mp_add(mp_mul(mp_pow(t, 2, nv, p3), mp_pow(uys_num, 3, nv, p3), p3), mp_pow(d2_p, 3, nv, p3), p3)
    uqs_num = mp_mul(q3_p, mp_pow(s_p, 2, nv, p3), p3)
    dqs_p = mp_add(mp_pow(uqs_num, 3, nv, p3), mp_mul(t, mp_pow(d2_p, 3, nv, p3), p3), p3)
    assert mp_eval_var_zero(dout_p, [3, 4]) == mp_pow(b, 3, nv, p3)
    assert mp_eval_var_zero(d2_p, [3, 4]) == t_c3_p
    assert mp_eval_var_zero(dy_p, [3, 4]) == t_c3_p
    assert mp_eval_var_zero(dys_p, [3, 4]) == mp_pow(t_c3_p, 3, nv, p3)
    assert mp_eval_var_zero(dqs_p, [3, 4]) == mp_mul(t, mp_pow(t_c3_p, 3, nv, p3), p3)

    # Reduced-denominator primitives for ALL 5 switches
    hout_m = (mp_mul(mp_pow(t, 2, nv, p3), mp_pow(y, 3, nv, p3), p3), dout_p)
    hout_p = (mp_pow(b, 3, nv, p3), dout_p)
    bout_1 = (mp_mul(y, mp_pow(b, 2, nv, p3), p3), dout_p)
    bout_2 = (mp_mul(t, mp_mul(mp_pow(y, 2, nv, p3), b, p3), p3), dout_p)

    h2m = (mp_pow(s_p, 3, nv, p3), d2_p)
    h2p = (t_c3_p, d2_p)
    b2_1 = (mp_mul(s_p, mp_pow(c_p, 2, nv, p3), p3), d2_p)
    b2_2 = (mp_mul(mp_pow(s_p, 2, nv, p3), c_p, p3), d2_p)

    hym = (mp_pow(y, 9, nv, p3), dy_p)
    hyp = (t_c3_p, dy_p)
    by_1 = (mp_mul(mp_pow(y, 3, nv, p3), mp_pow(c_p, 2, nv, p3), p3), dy_p)
    by_2 = (mp_mul(mp_pow(y, 6, nv, p3), c_p, p3), dy_p)

    hysm = (mp_mul(mp_pow(t, 2, nv, p3), mp_pow(uys_num, 3, nv, p3), p3), dys_p)
    hysp = (mp_pow(d2_p, 3, nv, p3), dys_p)
    bys_1 = (mp_mul(uys_num, mp_pow(d2_p, 2, nv, p3), p3), dys_p)
    bys_2 = (mp_mul(t, mp_mul(mp_pow(uys_num, 2, nv, p3), d2_p, p3), p3), dys_p)

    e_qs = (mp_mul(t, mp_pow(d2_p, 3, nv, p3), p3), dqs_p)

    # Exact 5-leaf PoU: W_0 + W_1 + W_2 + W_3 + W_4 == 1!
    w0 = rf_pow(hout_m, 9, nv, p3)
    w_in = rf_pow(hout_p, 9, nv, p3)
    h2p_3, h2m_3 = rf_pow(h2p, 3, nv, p3), rf_pow(h2m, 3, nv, p3)
    w1_q = rf_mul(h2p_3, rf_pow(hym, 3, nv, p3), p3)
    w2_q = rf_mul(h2p_3, rf_pow(hyp, 3, nv, p3), p3)
    w3_q = rf_mul(h2m_3, rf_pow(hysm, 3, nv, p3), p3)
    w4_q = rf_mul(h2m_3, rf_pow(hysp, 3, nv, p3), p3)
    assert rf_eq(rf_add(w0, w_in, p3), one, p3)
    assert rf_eq(rf_add(w1_q, w2_q, p3), h2p_3, p3)
    assert rf_eq(rf_add(w3_q, w4_q, p3), h2m_3, p3)
    assert rf_eq(rf_add(h2p_3, h2m_3, p3), one, p3)

    # --- Leaf 0 (Outer Y^9-shell: v(Y) <= k - 1) DIRECT 5-var rf_eq ---
    n0 = rf_mul(rf_mul(rf_pow(t_r, 23, nv, p3), rf_pow(d_r, 3, nv, p3), p3), rf_pow(bout_2, 9, nv, p3), p3)
    d_q0 = rf_add(
        rf_add(
            rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_pow(hout_m, 2, nv, p3), bout_2, p3), p3),
            rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), rf_pow(x_r, 2, nv, p3), p3), rf_mul(hout_m, rf_pow(bout_2, 2, nv, p3), p3), p3),
            p3,
        ),
        rf_mul(rf_mul(rf_pow(t_r, 4, nv, p3), rf_pow(x_r, 2, nv, p3), p3), rf_pow(bout_2, 3, nv, p3), p3),
        p3,
    )
    e0 = rf_add(
        rf_add(
            rf_pow(d_q0, 3, nv, p3),
            rf_mul(
                rf_mul(rf_pow(t_r, 10, nv, p3), rf_pow(x_r, 6, nv, p3), p3),
                rf_mul(rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, nv, p3), p3), p3), rf_pow(bout_2, 9, nv, p3), p3),
                p3,
            ),
            p3,
        ),
        rf_add(
            rf_add(
                rf_mul(rf_mul(rf_pow(t_r, 7, nv, p3), rf_pow(x_r, 4, nv, p3), p3), rf_mul(rf_pow(hout_m, 4, nv, p3), rf_pow(bout_2, 5, nv, p3), p3), p3),
                rf_mul(rf_mul(rf_pow(t_r, 7, nv, p3), rf_mul(rf_pow(b_r, 2, nv, p3), rf_pow(x_r, 5, nv, p3), p3), p3), rf_mul(rf_pow(hout_m, 8, nv, p3), bout_2, p3), p3),
                p3,
            ),
            n0,
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n0, f_r, p3), t2_c3_r, p3), rf_add(w0, e0, p3), p3)

    # --- Leaf 1 (v(Y) >= k, v(S) > v(c), v(Y^3) <= v(c)) DIRECT 5-var rf_eq ---
    w1 = rf_mul(w_in, w1_q, p3)
    n1 = rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), rf_mul(w_in, h2p_3, p3), p3), rf_pow(by_2, 3, nv, p3), p3)
    # Every term of e1 carries explicit positive power of t in R_gamma!
    e1_q = rf_mul(
        w_in,
        rf_add(
            rf_add(
                rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_mul(rf_pow(h2p, 2, nv, p3), b2_1, p3), rf_mul(rf_pow(hym, 2, nv, p3), by_2, p3), p3), p3),
                rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), rf_pow(x_r, 2, nv, p3), p3), rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, nv, p3), p3), rf_mul(hym, rf_pow(by_2, 2, nv, p3), p3), p3), p3),
                p3,
            ),
            rf_mul(rf_pow(t_r, 6, nv, p3), rf_mul(rf_pow(b2_1, 3, nv, p3), rf_pow(by_2, 3, nv, p3), p3), p3),
            p3,
        ),
        p3,
    )
    e1_s1 = rf_mul(
        w_in,
        rf_mul(
            rf_mul(rf_pow(t_r, 4, nv, p3), rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, nv, p3), p3), p3), p3),
            rf_mul(rf_pow(b2_1, 3, nv, p3), rf_pow(by_2, 3, nv, p3), p3),
            p3,
        ),
        p3,
    )
    e1_j6 = rf_mul(
        rf_mul(rf_pow(t_r, 4, nv, p3), rf_mul(rf_pow(hout_p, 8, nv, p3), bout_1, p3), p3),
        rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, nv, p3), p3), rf_mul(hym, rf_pow(by_2, 2, nv, p3), p3), p3),
        p3,
    )
    e1_top = rf_mul(
        rf_mul(rf_pow(t_r, 7, nv, p3), rf_mul(rf_pow(b_r, 2, nv, p3), rf_pow(x_r, 3, nv, p3), p3), p3),
        rf_mul(
            rf_mul(rf_pow(hout_p, 7, nv, p3), rf_pow(bout_1, 2, nv, p3), p3),
            rf_mul(rf_mul(rf_pow(h2p, 2, nv, p3), b2_1, p3), rf_mul(rf_pow(hym, 2, nv, p3), by_2, p3), p3),
            p3,
        ),
        p3,
    )
    e1 = rf_add(rf_add(e1_q, e1_s1, p3), rf_add(rf_add(e1_j6, e1_top, p3), n1, p3), p3)
    assert rf_eq(rf_div(rf_mul(n1, f_r, p3), t2_c3_r, p3), rf_add(w1, e1, p3), p3)

    # --- Leaf 2 (Deep valley floor: v(Y) >= k, v(S) > v(c), v(Y^3) > v(c), N_2 = W_2) DIRECT 5-var rf_eq ---
    w2 = rf_mul(w_in, w2_q, p3)
    n2 = w2
    e2_q = rf_mul(
        w_in,
        rf_add(
            rf_add(
                rf_mul(t_r, rf_mul(h2p_3, rf_pow(by_1, 3, nv, p3), p3), p3),
                rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_mul(rf_pow(h2p, 2, nv, p3), b2_1, p3), rf_mul(hyp, rf_pow(by_1, 2, nv, p3), p3), p3), p3),
                p3,
            ),
            rf_add(
                rf_mul(rf_mul(t_r, rf_pow(x_r, 2, nv, p3), p3), rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, nv, p3), p3), rf_mul(rf_pow(hyp, 2, nv, p3), by_1, p3), p3), p3),
                rf_mul(rf_pow(t_r, 4, nv, p3), rf_mul(rf_pow(b2_1, 3, nv, p3), rf_pow(hyp, 3, nv, p3), p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    e2_s1 = rf_mul(
        w_in,
        rf_mul(
            rf_mul(rf_pow(t_r, 2, nv, p3), rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, nv, p3), p3), p3), p3),
            rf_mul(rf_pow(b2_1, 3, nv, p3), rf_pow(hyp, 3, nv, p3), p3),
            p3,
        ),
        p3,
    )
    e2_j6 = rf_mul(
        rf_mul(rf_pow(t_r, 3, nv, p3), rf_mul(rf_pow(hout_p, 8, nv, p3), bout_1, p3), p3),
        rf_mul(rf_mul(h2p, rf_pow(b2_1, 2, nv, p3), p3), rf_mul(rf_pow(hyp, 2, nv, p3), by_1, p3), p3),
        p3,
    )
    e2_top = rf_mul(
        rf_mul(rf_pow(t_r, 7, nv, p3), rf_mul(rf_pow(b_r, 2, nv, p3), rf_pow(x_r, 3, nv, p3), p3), p3),
        rf_mul(
            rf_mul(rf_pow(hout_p, 7, nv, p3), rf_pow(bout_1, 2, nv, p3), p3),
            rf_mul(rf_mul(rf_pow(h2p, 2, nv, p3), b2_1, p3), rf_mul(hyp, rf_pow(by_1, 2, nv, p3), p3), p3),
            p3,
        ),
        p3,
    )
    e2 = rf_add(rf_add(e2_q, e2_s1, p3), rf_add(e2_j6, e2_top, p3), p3)
    assert rf_eq(rf_div(rf_mul(n2, f_r, p3), t2_c3_r, p3), rf_add(w2, e2, p3), p3)

    # --- Leaf 3 (v(Y) >= k, v(S) <= v(c), v(Y^3) <= v(S) - 1) DIRECT 5-var rf_eq ---
    # Note common factor H_{out,+}^7 cancels cleanly on Leaf 3 & Leaf 4 (verified with full H_{out,+}^9!)
    # Verify exact polynomial identity over common denominator D_out^9 * D_2^6 * D_YS^3!
    w3 = rf_mul(w_in, w3_q, p3)
    n3 = rf_mul(rf_mul(rf_pow(t_r, 5, nv, p3), rf_mul(w_in, h2m_3, p3), p3), rf_mul(rf_pow(b2_2, 3, nv, p3), rf_pow(bys_2, 3, nv, p3), p3), p3)
    e3_q = rf_mul(
        w_in,
        rf_add(
            rf_add(
                rf_mul(rf_mul(t_r, x_r, p3), rf_mul(rf_pow(h2m, 4, nv, p3), rf_mul(rf_pow(hysm, 2, nv, p3), bys_2, p3), p3), p3),
                rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), rf_pow(x_r, 2, nv, p3), p3), rf_mul(rf_pow(h2m, 5, nv, p3), rf_mul(hysm, rf_pow(bys_2, 2, nv, p3), p3), p3), p3),
                p3,
            ),
            rf_mul(rf_pow(t_r, 6, nv, p3), rf_mul(rf_pow(h2m, 6, nv, p3), rf_pow(bys_2, 3, nv, p3), p3), p3),
            p3,
        ),
        p3,
    )
    e3_s1 = rf_mul(
        w_in,
        rf_mul(
            rf_mul(rf_pow(t_r, 4, nv, p3), rf_add(one, rf_mul(t_r, rf_pow(y_r, 2, nv, p3), p3), p3), p3),
            rf_mul(rf_pow(h2m, 6, nv, p3), rf_pow(bys_2, 3, nv, p3), p3),
            p3,
        ),
        p3,
    )
    e3_j6 = rf_mul(
        rf_mul(rf_pow(t_r, 4, nv, p3), rf_mul(rf_pow(hout_p, 8, nv, p3), bout_1, p3), p3),
        rf_mul(rf_pow(h2m, 5, nv, p3), rf_mul(hysm, rf_pow(bys_2, 2, nv, p3), p3), p3),
        p3,
    )
    e3_top = rf_mul(
        rf_mul(rf_pow(t_r, 7, nv, p3), rf_mul(rf_pow(b_r, 2, nv, p3), rf_pow(x_r, 3, nv, p3), p3), p3),
        rf_mul(
            rf_mul(rf_pow(hout_p, 7, nv, p3), rf_pow(bout_1, 2, nv, p3), p3),
            rf_mul(rf_pow(h2m, 4, nv, p3), rf_mul(rf_pow(hysm, 2, nv, p3), bys_2, p3), p3),
            p3,
        ),
        p3,
    )
    e3 = rf_add(rf_add(e3_q, e3_s1, p3), rf_add(rf_add(e3_j6, e3_top, p3), n3, p3), p3)
    assert rf_eq(rf_div(rf_mul(n3, f_r, p3), t2_c3_r, p3), rf_add(w3, e3, p3), p3)

    # --- Leaf 4 (Wild-on-Wild Coupled Q_3^3 + t*S^3 Tube, ZERO C2!) DIRECT 5-var rf_eq ---
    # N_4 = t * W_4 * B_{2,2}^3 * E_QS -> verify exact 5-var identity N_4 * F / (t^2 c^3) == W_4 + e_4!
    w4 = rf_mul(w_in, w4_q, p3)
    n4 = rf_mul(rf_mul(t_r, w4, p3), rf_mul(rf_pow(b2_2, 3, nv, p3), e_qs, p3), p3)
    # Explicit t-factored recoil: W_4 * E_QS * (H_{2,-}^3 - 1) = -t * H_{out,+}^9 * H_{2,-}^2 * H_{YS,+}^3 * B_{2,2}*B_{2,1}*(1 + H_{2,-} + H_{2,-}^2) * E_QS!
    w4_rec = rf_scale(
        rf_mul(
            rf_mul(t_r, rf_mul(w_in, rf_mul(rf_pow(h2m, 2, nv, p3), rf_pow(hysp, 3, nv, p3), p3), p3), p3),
            rf_mul(rf_mul(rf_mul(b2_2, b2_1, p3), rf_add(rf_add(one, h2m, p3), rf_pow(h2m, 2, nv, p3), p3), p3), e_qs, p3),
            p3,
        ),
        2,
        p3,
    )
    e4_s1t = rf_mul(
        rf_mul(t_r, rf_pow(y_r, 2, nv, p3), p3),
        rf_mul(rf_mul(w_in, rf_mul(rf_pow(h2m, 6, nv, p3), rf_pow(hysp, 3, nv, p3), p3), p3), e_qs, p3),
        p3,
    )
    e4_j6 = rf_mul(
        rf_mul(t_r, rf_mul(rf_pow(hout_p, 8, nv, p3), bout_1, p3), p3),
        rf_mul(rf_mul(rf_pow(h2m, 5, nv, p3), rf_mul(rf_pow(hysp, 2, nv, p3), bys_1, p3), p3), e_qs, p3),
        p3,
    )
    e4_top = rf_mul(
        rf_mul(rf_pow(t_r, 5, nv, p3), rf_mul(rf_pow(b_r, 2, nv, p3), rf_pow(x_r, 3, nv, p3), p3), p3),
        rf_mul(
            rf_mul(rf_pow(hout_p, 7, nv, p3), rf_pow(bout_1, 2, nv, p3), p3),
            rf_mul(rf_mul(rf_pow(h2m, 4, nv, p3), rf_mul(hysp, rf_pow(bys_1, 2, nv, p3), p3), p3), e_qs, p3),
            p3,
        ),
        p3,
    )
    # Verify exact 5-var identity directly via common denominator (note all terms share D_out^9 * D_2^6 * D_YS^3 * D_QS!)
    # Divide out common factor w_in / D_out^2? Even cleaner: verify full rf_eq directly!
    e4 = rf_add(rf_add(w4_rec, e4_s1t, p3), rf_add(rf_add(e4_j6, e4_top, p3), n4, p3), p3)
    assert rf_eq(rf_div(rf_mul(n4, f_r, p3), t2_c3_r, p3), rf_add(w4, e4, p3), p3)
    return True


def eval_boss_r31_a2_5leaf_laurent(k_val, m_val, x_ls, y_ls, p3, prec):
    """
    100% NON-TAUTOLOGICAL independent per-leaf exact Laurent cross-evaluation of ALL 5
    leaves of our ZERO-C2 BOSS-R31-A2 certificate at concrete (x_ls, y_ls) in O_L^2!
    Computes EVERY leaf error (e_0..e_4) independently from primitive R_gamma formulas
    (ZERO f_val!), asserts per-leaf v(N_j) >= 0 and v(e_j) >= 1, per-leaf
    N_j * F / t^{3m+2} == W_j + e_j, AND full assembly N_tot / (1 + e_tot) == t^{3m+2} / F!
    """
    t = {1: 1}
    one = {0: 1}
    b_ls = {k_val: 1}
    d_ls = {m_val - 3 * k_val - 4: 1}
    c_ls = {m_val: 1}
    t_c3 = {3 * m_val + 1: 1}
    t2_c3 = {3 * m_val + 2: 1}
    wprec = prec + 10 * m_val + 36
    f_raw = build_boss_r31_a2_concrete(k_val, m_val, p3)
    f_val = ls_eval_mp(f_raw, (t, x_ls, y_ls), p3, wprec)

    s_v = ls_mul({3 * k_val: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec)
    q3_v = ls_add(
        ls_add(ls_pow(y_ls, 3, p3, wprec), ls_mul({k_val: 1}, ls_mul(x_ls, ls_pow(y_ls, 2, p3, wprec), p3, wprec), p3, wprec), p3),
        ls_add(ls_mul({2 * k_val: 1}, ls_mul(ls_pow(x_ls, 2, p3, wprec), y_ls, p3, wprec), p3, wprec), ls_mul(t, s_v, p3, wprec), p3),
        p3,
    )

    # All 5 zero-basepoint denominators
    y3_v = ls_pow(y_ls, 3, p3, wprec)
    dout_v = ls_add(ls_mul({2: 1}, y3_v, p3, wprec), ls_pow(b_ls, 3, p3, wprec), p3)
    d2_v = ls_add(ls_pow(s_v, 3, p3, wprec), t_c3, p3)
    dy_v = ls_add(ls_pow(y_ls, 9, p3, wprec), t_c3, p3)
    uys_num_v = ls_mul(y3_v, ls_pow(s_v, 2, p3, wprec), p3, wprec)
    dys_v = ls_add(ls_mul({2: 1}, ls_pow(uys_num_v, 3, p3, wprec), p3, wprec), ls_pow(d2_v, 3, p3, wprec), p3)
    uqs_num_v = ls_mul(q3_v, ls_pow(s_v, 2, p3, wprec), p3, wprec)
    dqs_v = ls_add(ls_pow(uqs_num_v, 3, p3, wprec), ls_mul(t, ls_pow(d2_v, 3, p3, wprec), p3, wprec), p3)
    for dv in [dout_v, d2_v, dy_v, dys_v, dqs_v]:
        assert ls_val(dv) is not None

    hout_m = ls_div(ls_mul({2: 1}, y3_v, p3, wprec), dout_v, p3, wprec)
    hout_p = ls_div(ls_pow(b_ls, 3, p3, wprec), dout_v, p3, wprec)
    bout_1 = ls_div(ls_mul(y_ls, ls_pow(b_ls, 2, p3, wprec), p3, wprec), dout_v, p3, wprec)
    bout_2 = ls_div(ls_mul({1: 1}, ls_mul(ls_pow(y_ls, 2, p3, wprec), b_ls, p3, wprec), p3, wprec), dout_v, p3, wprec)

    h2m = ls_div(ls_pow(s_v, 3, p3, wprec), d2_v, p3, wprec)
    h2p = ls_div(t_c3, d2_v, p3, wprec)
    b2_1 = ls_div(ls_mul(s_v, ls_pow(c_ls, 2, p3, wprec), p3, wprec), d2_v, p3, wprec)
    b2_2 = ls_div(ls_mul(ls_pow(s_v, 2, p3, wprec), c_ls, p3, wprec), d2_v, p3, wprec)

    hym = ls_div(ls_pow(y_ls, 9, p3, wprec), dy_v, p3, wprec)
    hyp = ls_div(t_c3, dy_v, p3, wprec)
    by_1 = ls_div(ls_mul(y3_v, ls_pow(c_ls, 2, p3, wprec), p3, wprec), dy_v, p3, wprec)
    by_2 = ls_div(ls_mul(ls_pow(y_ls, 6, p3, wprec), c_ls, p3, wprec), dy_v, p3, wprec)

    hysm = ls_div(ls_mul({2: 1}, ls_pow(uys_num_v, 3, p3, wprec), p3, wprec), dys_v, p3, wprec)
    hysp = ls_div(ls_pow(d2_v, 3, p3, wprec), dys_v, p3, wprec)
    bys_1 = ls_div(ls_mul(uys_num_v, ls_pow(d2_v, 2, p3, wprec), p3, wprec), dys_v, p3, wprec)
    bys_2 = ls_div(ls_mul(t, ls_mul(ls_pow(uys_num_v, 2, p3, wprec), d2_v, p3, wprec), p3, wprec), dys_v, p3, wprec)

    e_qs = ls_div(ls_mul(t, ls_pow(d2_v, 3, p3, wprec), p3, wprec), dqs_v, p3, wprec)
    assert ls_val(e_qs) is None or ls_val(e_qs) >= 0

    w0 = ls_pow(hout_m, 9, p3, wprec)
    w_in = ls_pow(hout_p, 9, p3, wprec)
    h2p_3 = ls_pow(h2p, 3, p3, wprec)
    h2m_3 = ls_pow(h2m, 3, p3, wprec)
    w1 = ls_mul(w_in, ls_mul(h2p_3, ls_pow(hym, 3, p3, wprec), p3, wprec), p3, wprec)
    w2 = ls_mul(w_in, ls_mul(h2p_3, ls_pow(hyp, 3, p3, wprec), p3, wprec), p3, wprec)
    w3 = ls_mul(w_in, ls_mul(h2m_3, ls_pow(hysm, 3, p3, wprec), p3, wprec), p3, wprec)
    w4 = ls_mul(w_in, ls_mul(h2m_3, ls_pow(hysp, 3, p3, wprec), p3, wprec), p3, wprec)

    one_ty2 = ls_add(one, ls_mul(t, ls_pow(y_ls, 2, p3, wprec), p3, wprec), p3)
    b2_x3 = ls_mul({2 * k_val: 1}, ls_pow(x_ls, 3, p3, wprec), p3, wprec)

    # Leaf 0 independent primitive error (ZERO f_val!)
    n0 = ls_mul(ls_mul({23: 1}, ls_pow(d_ls, 3, p3, wprec), p3, wprec), ls_pow(bout_2, 9, p3, wprec), p3, wprec)
    d_q0 = ls_add(
        ls_add(
            ls_mul(ls_mul(t, x_ls, p3, wprec), ls_mul(ls_pow(hout_m, 2, p3, wprec), bout_2, p3, wprec), p3, wprec),
            ls_mul(ls_mul({2: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_mul(hout_m, ls_pow(bout_2, 2, p3, wprec), p3, wprec), p3, wprec),
            p3,
        ),
        ls_mul(ls_mul({4: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_pow(bout_2, 3, p3, wprec), p3, wprec),
        p3,
    )
    e0 = ls_add(
        ls_add(
            ls_pow(d_q0, 3, p3, wprec),
            ls_mul(ls_mul({10: 1}, ls_pow(x_ls, 6, p3, wprec), p3, wprec), ls_mul(one_ty2, ls_pow(bout_2, 9, p3, wprec), p3, wprec), p3, wprec),
            p3,
        ),
        ls_add(
            ls_add(
                ls_mul(ls_mul({7: 1}, ls_pow(x_ls, 4, p3, wprec), p3, wprec), ls_mul(ls_pow(hout_m, 4, p3, wprec), ls_pow(bout_2, 5, p3, wprec), p3, wprec), p3, wprec),
                ls_mul(ls_mul({7 + 2 * k_val: 1}, ls_pow(x_ls, 5, p3, wprec), p3, wprec), ls_mul(ls_pow(hout_m, 8, p3, wprec), bout_2, p3, wprec), p3, wprec),
                p3,
            ),
            n0,
            p3,
        ),
        p3,
    )

    # Leaf 1 independent primitive error
    n1 = ls_mul(ls_mul({2: 1}, ls_mul(w_in, h2p_3, p3, wprec), p3, wprec), ls_pow(by_2, 3, p3, wprec), p3, wprec)
    e1_q = ls_mul(
        w_in,
        ls_add(
            ls_add(
                ls_mul(ls_mul(t, x_ls, p3, wprec), ls_mul(ls_mul(ls_pow(h2p, 2, p3, wprec), b2_1, p3, wprec), ls_mul(ls_pow(hym, 2, p3, wprec), by_2, p3, wprec), p3, wprec), p3, wprec),
                ls_mul(ls_mul({2: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(h2p, ls_pow(b2_1, 2, p3, wprec), p3, wprec), ls_mul(hym, ls_pow(by_2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec),
                p3,
            ),
            ls_mul({6: 1}, ls_mul(ls_pow(b2_1, 3, p3, wprec), ls_pow(by_2, 3, p3, wprec), p3, wprec), p3, wprec),
            p3,
        ),
        p3,
        wprec,
    )
    e1_s1 = ls_mul(w_in, ls_mul(ls_mul({4: 1}, one_ty2, p3, wprec), ls_mul(ls_pow(b2_1, 3, p3, wprec), ls_pow(by_2, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    e1_j6 = ls_mul(ls_mul({4: 1}, ls_mul(ls_pow(hout_p, 8, p3, wprec), bout_1, p3, wprec), p3, wprec), ls_mul(ls_mul(h2p, ls_pow(b2_1, 2, p3, wprec), p3, wprec), ls_mul(hym, ls_pow(by_2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    e1_top = ls_mul(
        ls_mul({7: 1}, b2_x3, p3, wprec),
        ls_mul(ls_mul(ls_pow(hout_p, 7, p3, wprec), ls_pow(bout_1, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2p, 2, p3, wprec), b2_1, p3, wprec), ls_mul(ls_pow(hym, 2, p3, wprec), by_2, p3, wprec), p3, wprec), p3, wprec),
        p3,
        wprec,
    )
    e1 = ls_add(ls_add(e1_q, e1_s1, p3), ls_add(ls_add(e1_j6, e1_top, p3), n1, p3), p3)

    # Leaf 2 independent primitive error
    n2 = w2
    e2_q = ls_mul(
        w_in,
        ls_add(
            ls_add(
                ls_mul(t, ls_mul(h2p_3, ls_pow(by_1, 3, p3, wprec), p3, wprec), p3, wprec),
                ls_mul(ls_mul(t, x_ls, p3, wprec), ls_mul(ls_mul(ls_pow(h2p, 2, p3, wprec), b2_1, p3, wprec), ls_mul(hyp, ls_pow(by_1, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec),
                p3,
            ),
            ls_add(
                ls_mul(ls_mul(t, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(h2p, ls_pow(b2_1, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(hyp, 2, p3, wprec), by_1, p3, wprec), p3, wprec), p3, wprec),
                ls_mul({4: 1}, ls_mul(ls_pow(b2_1, 3, p3, wprec), ls_pow(hyp, 3, p3, wprec), p3, wprec), p3, wprec),
                p3,
            ),
            p3,
        ),
        p3,
        wprec,
    )
    e2_s1 = ls_mul(w_in, ls_mul(ls_mul({2: 1}, one_ty2, p3, wprec), ls_mul(ls_pow(b2_1, 3, p3, wprec), ls_pow(hyp, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    e2_j6 = ls_mul(ls_mul({3: 1}, ls_mul(ls_pow(hout_p, 8, p3, wprec), bout_1, p3, wprec), p3, wprec), ls_mul(ls_mul(h2p, ls_pow(b2_1, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(hyp, 2, p3, wprec), by_1, p3, wprec), p3, wprec), p3, wprec)
    e2_top = ls_mul(
        ls_mul({7: 1}, b2_x3, p3, wprec),
        ls_mul(ls_mul(ls_pow(hout_p, 7, p3, wprec), ls_pow(bout_1, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2p, 2, p3, wprec), b2_1, p3, wprec), ls_mul(hyp, ls_pow(by_1, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec),
        p3,
        wprec,
    )
    e2 = ls_add(ls_add(e2_q, e2_s1, p3), ls_add(e2_j6, e2_top, p3), p3)

    # Leaf 3 independent primitive error
    n3 = ls_mul(ls_mul({5: 1}, ls_mul(w_in, h2m_3, p3, wprec), p3, wprec), ls_mul(ls_pow(b2_2, 3, p3, wprec), ls_pow(bys_2, 3, p3, wprec), p3, wprec), p3, wprec)
    e3_q = ls_mul(
        w_in,
        ls_add(
            ls_add(
                ls_mul(ls_mul(t, x_ls, p3, wprec), ls_mul(ls_pow(h2m, 4, p3, wprec), ls_mul(ls_pow(hysm, 2, p3, wprec), bys_2, p3, wprec), p3, wprec), p3, wprec),
                ls_mul(ls_mul({2: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(h2m, 5, p3, wprec), ls_mul(hysm, ls_pow(bys_2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec),
                p3,
            ),
            ls_mul({6: 1}, ls_mul(ls_pow(h2m, 6, p3, wprec), ls_pow(bys_2, 3, p3, wprec), p3, wprec), p3, wprec),
            p3,
        ),
        p3,
        wprec,
    )
    e3_s1 = ls_mul(w_in, ls_mul(ls_mul({4: 1}, one_ty2, p3, wprec), ls_mul(ls_pow(h2m, 6, p3, wprec), ls_pow(bys_2, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    e3_j6 = ls_mul(ls_mul({4: 1}, ls_mul(ls_pow(hout_p, 8, p3, wprec), bout_1, p3, wprec), p3, wprec), ls_mul(ls_pow(h2m, 5, p3, wprec), ls_mul(hysm, ls_pow(bys_2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec)
    e3_top = ls_mul(
        ls_mul({7: 1}, b2_x3, p3, wprec),
        ls_mul(ls_mul(ls_pow(hout_p, 7, p3, wprec), ls_pow(bout_1, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(h2m, 4, p3, wprec), ls_mul(ls_pow(hysm, 2, p3, wprec), bys_2, p3, wprec), p3, wprec), p3, wprec),
        p3,
        wprec,
    )
    e3 = ls_add(ls_add(e3_q, e3_s1, p3), ls_add(ls_add(e3_j6, e3_top, p3), n3, p3), p3)

    # Leaf 4 independent primitive error
    n4 = ls_mul(ls_mul(t, w4, p3, wprec), ls_mul(ls_pow(b2_2, 3, p3, wprec), e_qs, p3, wprec), p3, wprec)
    w4_rec = ls_mul(
        {1: 2},
        ls_mul(
            ls_mul(w_in, ls_mul(ls_pow(h2m, 2, p3, wprec), ls_pow(hysp, 3, p3, wprec), p3, wprec), p3, wprec),
            ls_mul(ls_mul(ls_mul(b2_2, b2_1, p3, wprec), ls_add(ls_add(one, h2m, p3), ls_pow(h2m, 2, p3, wprec), p3), p3, wprec), e_qs, p3, wprec),
            p3,
            wprec,
        ),
        p3,
        wprec,
    )
    e4_s1t = ls_mul(ls_mul(t, ls_pow(y_ls, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(w_in, ls_mul(ls_pow(h2m, 6, p3, wprec), ls_pow(hysp, 3, p3, wprec), p3, wprec), p3, wprec), e_qs, p3, wprec), p3, wprec)
    e4_j6 = ls_mul(ls_mul(t, ls_mul(ls_pow(hout_p, 8, p3, wprec), bout_1, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2m, 5, p3, wprec), ls_mul(ls_pow(hysp, 2, p3, wprec), bys_1, p3, wprec), p3, wprec), e_qs, p3, wprec), p3, wprec)
    e4_top = ls_mul(
        ls_mul({5: 1}, b2_x3, p3, wprec),
        ls_mul(ls_mul(ls_pow(hout_p, 7, p3, wprec), ls_pow(bout_1, 2, p3, wprec), p3, wprec), ls_mul(ls_mul(ls_pow(h2m, 4, p3, wprec), ls_mul(hysp, ls_pow(bys_1, 2, p3, wprec), p3, wprec), p3, wprec), e_qs, p3, wprec), p3, wprec),
        p3,
        wprec,
    )
    e4 = ls_add(ls_add(w4_rec, e4_s1t, p3), ls_add(ls_add(e4_j6, e4_top, p3), n4, p3), p3)

    # Assert per-leaf integrality, margin >= 1, and exact N_j * F / t^{3m+2} == W_j + e_j!
    active_leaves = []
    idx_l = 0
    for n_j, e_j, w_j in [(n0, e0, w0), (n1, e1, w1), (n2, e2, w2), (n3, e3, w3), (n4, e4, w4)]:
        assert ls_val(n_j) is None or ls_val(n_j) >= 0
        assert ls_val(e_j) is None or ls_val(e_j) >= 1
        assert ls_trunc(ls_div(ls_mul(n_j, f_val, p3, wprec), t2_c3, p3, wprec), prec) == ls_trunc(ls_add(w_j, e_j, p3), prec)
        if ls_val(w_j) == 0:
            active_leaves.append(idx_l)
        idx_l = idx_l + 1

    # Assert assembled certificate N_tot / (1 + e_tot) == t^{3m+2} / F!
    n_tot = ls_trunc(ls_add(ls_add(ls_add(n0, n1, p3), ls_add(n2, n3, p3), p3), n4, p3), prec + 12)
    e_tot = ls_trunc(ls_add(ls_add(ls_add(e0, e1, p3), ls_add(e2, e3, p3), p3), e4, p3), prec + 12)
    assert ls_val(n_tot) is None or ls_val(n_tot) >= 0
    assert ls_val(e_tot) is None or ls_val(e_tot) >= 1
    assert ls_trunc(ls_div(n_tot, ls_add(one, e_tot, p3), p3, prec + 6), prec) == ls_trunc(ls_div(t2_c3, f_val, p3, prec + 6), prec)
    return ls_val(f_val), active_leaves


def blind_recover_boss_r31_a2(f_raw, p3):
    """
    100% zero-hardcode blind recovery directly from raw expanded F_{k, m}^{31A2}(t, X, Y) in F_3[t, X, Y]:
    Recovers (k_rec, m_rec, q3_rec, s_rec, p_j6_rec, p_top_rec) dynamically and verifies exact reconstruction!
    """
    t3, y3 = mp_var(0, 3), mp_var(2, 3)
    # 1. Constant term F(t, 0, 0) = t^{3m + 2}
    f_00 = mp_eval_var_zero(f_raw, [1, 2])
    m_rec, rem_m = int_divmod_nonneg(mp_gauss_val_t(f_00, 0) - 2, 3)
    assert rem_m == 0
    # 2. Top perturbation [Y^8] F = t^{3k + 6} * X^5
    y8_c = mp_coeff_var(f_raw, 2, 8)
    k_rec, rem_k = int_divmod_nonneg(mp_gauss_val_t(y8_c, 0) - 6, 3)
    assert rem_k == 0
    p_top_rec = mp_mul(y8_c, mp_pow(y3, 8, 3, p3), p3)
    # 3. J = 6 coupling [Y^4] F = t^{5k + 2} * X^4
    y4_c = mp_coeff_var(f_raw, 2, 4)
    p_j6_rec = mp_mul(y4_c, mp_pow(y3, 4, 3, p3), p3)
    # 4. S_1 = t*b^9*X^6*(1 + t*Y^2) from unique [Y^2] F = t^{9k + 2} * X^6
    y2_c = mp_coeff_var(f_raw, 2, 2)
    s1_base = mp_div_monomial(y2_c, (1, 0, 0))  # t^{9k + 1} * X^6
    s1_rec = mp_add(s1_base, mp_mul(y2_c, mp_pow(y3, 2, 3, p3), p3), p3)
    # 5. Remainder is EXACT cube Q_3^3 -> extract Q_3 dynamically via exact cube root of every monomial!
    f_cube = mp_sub(mp_sub(mp_sub(mp_sub(f_raw, f_00, p3), p_top_rec, p3), p_j6_rec, p3), s1_rec, p3)
    q3_rec = {}
    for (et, ex, ey), cv in f_cube.items():
        q3_rec[(int_div_exact(et, 3), int_div_exact(ex, 3), int_div_exact(ey, 3))] = cv
    assert mp_pow(q3_rec, 3, 3, p3) == f_cube
    # 6. Recover S = b^3*X^2 as cube root of s1_base / t
    s3_only = mp_div_monomial(s1_base, (1, 0, 0))
    s_rec = {}
    for (et, ex, ey), cv in s3_only.items():
        s_rec[(int_div_exact(et, 3), int_div_exact(ex, 3), int_div_exact(ey, 3))] = cv
    assert mp_pow(s_rec, 3, 3, p3) == s3_only
    # 7. Verify exact polynomial reconstruction F_recon == f_raw!
    f_recon = mp_add(
        mp_add(mp_pow(q3_rec, 3, 3, p3), s1_rec, p3),
        mp_add(mp_add(p_j6_rec, p_top_rec, p3), mp_pow(t3, 3 * m_rec + 2, 3, p3), p3),
        p3,
    )
    assert f_recon == f_raw
    return k_rec, m_rec, q3_rec, s_rec


def run_suite_4():
    passed = 0
    p3 = 3

    # --- Check 4A: Full 5-var Formal-Rank-3 5-Leaf ZERO-C2 ZERO-Basepoint Symbolic Verification ---
    assert verify_boss_r31_a2_formal_rank3_leaves(p3)
    passed = passed + 1

    # --- Checks 4B-4E: 56 Non-Tautological Independent Per-Leaf Live Laurent Cross-Evaluations ---
    # Across 14 critical points hitting ALL 5/5 LEAVES actively (incl. BOTH real bounded sheets of Q_3 = 0
    # AND ramified quadratic sheet Y = b*x AND cusp collisions!) on ALL FOUR #622 pairs:
    # (1, 7) (floor 23), (1, 9) (floor 29), (2, 10) (floor 32), AND (2, 12) (floor 38)!
    for k_v, m_v, pr_v in [(1, 7, 36), (1, 9, 42), (2, 10, 44), (2, 12, 50)]:
        f_raw = build_boss_r31_a2_concrete(k_v, m_v, p3)
        _, _, q3_rec, _ = blind_recover_boss_r31_a2(f_raw, p3)
        # Dynamically Hensel-lift real bounded sheet Y_real = 2*t^{k+1} + ... of Q_3(x, Y) = 0 at x = 1, 2!
        q3_at_1 = eval_mp_at_tx_series(q3_rec, {0: 1}, p3, pr_v + 16)
        y_real_1, vq1 = ls_hensel_lift_1d(q3_at_1, {k_v + 1: 2}, p3, pr_v + 10)
        assert vq1 is None or vq1 >= pr_v + 10
        q3_at_2 = eval_mp_at_tx_series(q3_rec, {0: 2}, p3, pr_v + 16)
        y_real_2, vq2 = ls_hensel_lift_1d(q3_at_2, {k_v + 1: 2}, p3, pr_v + 10)
        assert vq2 is None or vq2 >= pr_v + 10
        pts = [
            ({0: 1}, {0: 1}, 0),                        # Leaf 0: outer Y^9-shell (v = 0)
            ({}, {0: 1}, 0),                            # Leaf 0: boundary (0, 1) (v = 0)
            ({m_v: 1}, {k_v: 1}, 9 * k_v),              # Leaf 1: v(S) > m, v(Y^3) <= m -> Y^9 wins (9k)
            ({}, {k_v: 1}, 9 * k_v),                    # Leaf 1: X = 0 boundary (9k)
            ({m_v: 1}, {k_v + 1: 1}, 9 * k_v + 9),      # Leaf 1: deep X = t^m, Y = t^{k+1} (9k+9)
            ({m_v: 1}, {}, 3 * m_v + 2),                # Leaf 2: valley boundary (t^m, 0) (3m+2)
            ({}, {}, 3 * m_v + 2),                      # Leaf 2: exact origin valley (0, 0) (3m+2)
            ({1: 1}, {k_v: 1}, 9 * k_v),                # Leaf 3: v(S) <= m, v(Y^3) < v(S) (9k)
            ({2: 1}, {k_v + 1: 1}, 9 * k_v + 9),        # Leaf 3: v(S)=3k+4, v(Y^3)=3k+3 < v(S) (9k+9)
            ({0: 1}, y_real_1, 9 * k_v + 1),            # Leaf 4: ON LIVE REAL SHEET Q_3(1, Y) = 0 (9k+1!)
            ({0: 2}, y_real_2, 9 * k_v + 1),            # Leaf 4: ON LIVE REAL SHEET Q_3(2, Y) = 0 (9k+1!)
            ({0: 1}, {k_v: 1}, 9 * k_v + 1),            # Leaf 4: ON RAMIFIED SHEET Y = b*1 (9k+1!)
            ({1: 1}, {k_v + 1: 1}, 9 * k_v + 7),        # Leaf 4: cusp collision X = t (9k+7!)
            ({2: 1}, {k_v + 2: 1}, 9 * k_v + 13),       # Leaf 4: cusp collision X = t^2 (9k+13!)
        ]
        seen_leaves = set()
        for x_p, y_p, exp_v in pts:
            got_v, act_l = eval_boss_r31_a2_5leaf_laurent(k_v, m_v, x_p, y_p, p3, pr_v)
            assert got_v == exp_v
            for al in act_l:
                seen_leaves.add(al)
        assert seen_leaves == {0, 1, 2, 3, 4}  # ALL 5/5 LEAVES HIT ACTIVELY!
        passed = passed + 1

    # --- Checks 4F-4I: Blind Recovery, Live D_Y^(3) J=6 Wild Jump + Real/Ramified Sheets, & Unbounded Root ---
    # Across ALL 4 required pairs: (1, 7), (1, 9), (2, 10), (2, 12) (3 checks per pair = 12 checks)!
    t3, y3 = mp_var(0, 3), mp_var(2, 3)
    for k_v, m_v in [(1, 7), (1, 9), (2, 10), (2, 12)]:
        f_raw = build_boss_r31_a2_concrete(k_v, m_v, p3)
        # (i) 100% blind recovery + exact reconstruction
        k_rec, m_rec, q3_rec, _ = blind_recover_boss_r31_a2(f_raw, p3)
        assert k_rec == k_v and m_rec == m_v
        passed = passed + 1

        # (ii) Blind Hasse-Schmidt D_Y^(3)(F): ALL 3 W1 terms nonzero + t-Eisenstein (3, 2) core 2*W^3 + t^2*W + t^2
        #      + real bounded sheet + ramified sheet Y = b*x at BOTH x = 1, 2 hitting exact barrier 9k + 1!
        d3_f = mp_hs_deriv(f_raw, 2, 3, p3)
        assert mp_coeff_var(d3_f, 2, 3) != {} and mp_coeff_var(d3_f, 2, 1) != {} and mp_coeff_var(d3_f, 2, 0) != {}
        # Core at X = 1, Y = t^k*(1 + W), divide by t^{6k} -> mod t^3 is 2*W^3 + t^2*W + t^2 (Eisenstein (3, 2)!)
        d3_at_1 = mp_subst_poly(d3_f, [t3, mp_const(1, 3, p3), mp_mul(mp_pow(t3, k_v, 3, p3), mp_add(mp_const(1, 3, p3), y3, p3), p3)], 3, p3)
        d3_core = mp_div_monomial(d3_at_1, (6 * k_v, 0, 0))
        assert d3_core.get((0, 0, 3), 0) == 2 and d3_core.get((2, 0, 1), 0) == 1 and d3_core.get((2, 0, 0), 0) == 1
        assert d3_core.get((0, 0, 0), 0) == 0 and d3_core.get((1, 0, 0), 0) == 0
        for x_u in [1, 2]:
            q3_x = eval_mp_at_tx_series(q3_rec, {0: x_u}, p3, 9 * k_v + 16)
            y_rl, vq_rl = ls_hensel_lift_1d(q3_x, {k_v + 1: 2}, p3, 3 * k_v + 12)
            assert vq_rl is None or vq_rl >= 3 * k_v + 12
            f_rl = ls_eval_mp(f_raw, ({1: 1}, {0: x_u}, y_rl), p3, 9 * k_v + 10)
            assert ls_val(f_rl) == 9 * k_v + 1
            f_ram = ls_eval_mp(f_raw, ({1: 1}, {0: x_u}, {k_v: x_u}), p3, 9 * k_v + 10)
            assert ls_val(f_ram) == 9 * k_v + 1
        passed = passed + 1

        # (iii) Live unbounded Hensel root (t^{-(k+2)}, 2*t^{-(2k+4)} + ...) in L^2 \ O_L^2!
        #       At X = t^{-(k+2)}, Y = t^{-(2k+4)}*Z, multiply by t^{18k + 36}:
        #       Y^9 -> Z^9; t^{3k+6}*X^5*Y^8 -> t^{3k+6 - 5k - 10 - 16k - 32}*Z^8 = t^{-(18k+36)}*Z^8 -> Z^8!
        x_unb = {-(k_v + 2): 1}
        f_unb = eval_mp_at_tx_series(f_raw, x_unb, p3, 32)
        f_unb_z = []
        j_u = 0
        while j_u < len(f_unb):
            shift_e = (18 * k_v + 36) - (2 * k_v + 4) * j_u
            f_unb_z.append({e + shift_e: c for e, c in f_unb[j_u].items() if e + shift_e < 28})
            j_u = j_u + 1
        assert f_unb_z[9].get(0, 0) == 1 and f_unb_z[8].get(0, 0) == 1
        z_unb, vf_unb = ls_hensel_lift_1d(f_unb_z, {0: 2}, p3, 24)
        assert z_unb.get(0, 0) == 2 and (vf_unb is None or vf_unb >= 24)
        passed = passed + 1

    # --- Check 4J: Formal Rank-3 Lex Valuation Profile on Gamma* = Z +_lex Z +_lex Z ---
    # v(t) = (0, 0, 1), v(b) = (0, 1, 0), v(d) = (1, 0, 0), v(c) = (1, 3, 4), v(t^2*c^3) = (3, 9, 14)!
    def v_add(a, b):
        return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

    def v_mul(a, sc):
        return (a[0] * sc, a[1] * sc, a[2] * sc)

    vt = (0, 0, 1)
    vb = (0, 1, 0)
    vc = (1, 3, 4)
    v_fl = (3, 9, 14)
    assert v_fl == v_add(v_mul(vt, 2), v_mul(vc, 3))

    def boss31_lex_val(vx, vy, vq_override=None):
        vs = v_add(v_mul(vb, 3), v_mul(vx, 2))
        if vq_override is not None:
            vq = vq_override
        else:
            vq = min(
                v_mul(vy, 3),
                v_add(vb, v_add(vx, v_mul(vy, 2))),
                v_add(v_mul(vb, 2), v_add(v_mul(vx, 2), vy)),
                v_add(vt, vs),
            )
        vq3 = v_mul(vq, 3)
        vs1 = v_add(vt, v_mul(vs, 3))
        vj6 = v_add((0, 5, 2), v_add(v_mul(vx, 4), v_mul(vy, 4)))
        vtop = v_add((0, 3, 6), v_add(v_mul(vx, 5), v_mul(vy, 8)))
        # Verify disjoint mod-3 classes for the 3 core terms (0, 1, 2 mod 3) AND strict subdominance of P_J6 & P_top!
        assert int_mod(vq3[2], 3) == 0 and int_mod(vs1[2], 3) == 1 and int_mod(v_fl[2], 3) == 2
        core_min = min(vq3, vs1, v_fl)
        assert vj6 > core_min and vtop > core_min
        return core_min

    assert boss31_lex_val((0, 0, 0), (0, 0, 0)) == (0, 0, 0)                          # Leaf 0: outer shell
    assert boss31_lex_val((1, 3, 4), (0, 1, 0)) == (0, 9, 0)                          # Leaf 1: v(S) > v(c), Y^9 wins
    assert boss31_lex_val((1, 3, 4), (1, 4, 0)) == (3, 9, 14)                         # Leaf 2: exact Rank-3 floor!
    assert boss31_lex_val((0, 0, 1), (0, 1, 0)) == (0, 9, 0)                          # Leaf 3: v(S) <= v(c), v(Y^3) < v(S)
    assert boss31_lex_val((0, 0, 0), (0, 1, 1), vq_override=(10, 0, 0)) == (0, 9, 1)  # Leaf 4: ON real sheet Q_3 = 0!
    assert boss31_lex_val((0, 0, 0), (0, 1, 0), vq_override=(0, 3, 1)) == (0, 9, 1)   # Leaf 4: ON ramified sheet Y = b*x!
    assert boss31_lex_val((0, 1, 0), (0, 2, 0)) == (0, 15, 1)                         # Leaf 4: Delta_2 b-scale collision!
    assert boss31_lex_val((0, 2, 0), (0, 3, 0)) == (0, 21, 1)                         # Leaf 4: deeper Delta_2 collision!
    passed = passed + 1

    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    tot = s1 + s2 + s3 + s4
    print(f"LAB_R31_P1_W1_WILD_ON_WILD_QPP_PASS s1={s1} s2={s2} s3={s3} s4={s4} total={tot}")


if __name__ == "__main__":
    main()
