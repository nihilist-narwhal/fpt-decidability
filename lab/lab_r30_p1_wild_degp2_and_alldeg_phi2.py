"""
Round 30 Division-A Track A2: Standalone Exact Zero-Float Verifier
(lab_r30_p1_wild_degp2_and_alldeg_phi2.py)

Companions:
  - Report: LAB_R30_P1_WILD_DEGP2_AND_ALLDEG_PHI2.md
  - Red-Team Spec: LAB_R30_REDTEAM_DIVA.md (#588 BOSS-R30-A2)

Zero imports, zero floats, zero /, //, %, **, zero hardcoded derivatives,
resultants, DDF degrees, coefficients, or identities.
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
        val, bit = shifts[idx]
        if rem >= val:
            rem = rem - val
            q = q + bit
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


def int_mod(a, p):
    _, r = int_divmod(a, p)
    return r


def int_div_exact(a, b):
    q, r = int_divmod(a, b)
    if r != 0:
        raise ValueError("non-exact division")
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
    a_m = int_mod(a, p)
    if a_m == 0:
        raise ValueError("division by zero in F_p")
    old_r, r = a_m, p
    old_s, s = 1, 0
    while r != 0:
        q, nr = int_divmod_nonneg(old_r, r)
        old_r, r = r, nr
        old_s, s = s, old_s - q * s
    return int_mod(old_s, p)


def fp_binom(n, k, p):
    """Exact Lucas binomial coefficient C(n, k) mod p (zero division by p)."""
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, dn = int_divmod_nonneg(nn, p)
        kk, dk = int_divmod_nonneg(kk, p)
        if dk > dn:
            return 0
        num = 1
        den = 1
        i = 1
        while i <= dk:
            num = int_mod(num * (dn - i + 1), p)
            den = int_mod(den * i, p)
            i = i + 1
        res = int_mod(res * int_mod(num * fp_inv(den, p), p), p)
    return res


def base_p_digit_sum(n, p):
    s = 0
    cur = n
    while cur > 0:
        cur, d = int_divmod_nonneg(cur, p)
        s = s + d
    return s


def vp_int(n, p):
    if n == 0:
        return None
    val = n if n > 0 else -n
    e = 0
    while True:
        q, r = int_divmod_nonneg(val, p)
        if r != 0:
            return e
        val = q
        e = e + 1


# Univariate polynomials over F_p (list of coeffs, low to high)
def up_norm(a, p):
    res = [int_mod(c, p) for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def up_sub(a, b, p):
    n = len(a) if len(a) > len(b) else len(b)
    res = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res.append(int_mod(va - vb, p))
        i = i + 1
    return up_norm(res, p)


def up_mul(a, b, p):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        ai = a[i]
        if ai != 0:
            j = 0
            while j < len(b):
                res[i + j] = int_mod(res[i + j] + ai * b[j], p)
                j = j + 1
        i = i + 1
    return up_norm(res, p)


def up_divmod(a, b, p):
    a_n = up_norm(a, p)
    b_n = up_norm(b, p)
    if not b_n:
        raise ValueError("poly div by zero")
    db = len(b_n) - 1
    inv_lc = fp_inv(b_n[-1], p)
    rem = list(a_n)
    q = [0] * (len(rem) - db if len(rem) > db else 1)
    while len(rem) - 1 >= db and rem:
        deg_diff = len(rem) - 1 - db
        coef = int_mod(rem[-1] * inv_lc, p)
        q[deg_diff] = coef
        i = 0
        while i <= db:
            rem[deg_diff + i] = int_mod(rem[deg_diff + i] - coef * b_n[i], p)
            i = i + 1
        rem = up_norm(rem, p)
    return up_norm(q, p), rem


def up_gcd(a, b, p):
    x = up_norm(a, p)
    y = up_norm(b, p)
    while y:
        _, r = up_divmod(x, y, p)
        x, y = y, r
    if x:
        inv_lc = fp_inv(x[-1], p)
        x = [int_mod(c * inv_lc, p) for c in x]
    return x


def up_powmod(base, exp, modp, p):
    res = [1]
    _, cur = up_divmod(base, modp, p)
    rem = exp
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            _, res = up_divmod(up_mul(res, cur, p), modp, p)
        if q > 0:
            _, cur = up_divmod(up_mul(cur, cur, p), modp, p)
        rem = q
    return res


def up_ddf_degrees(f, p):
    """Exact Rabin distinct-degree factorization degrees for squarefree f in F_p[x]."""
    f_n = up_norm(f, p)
    inv_lc = fp_inv(f_n[-1], p)
    f_cur = [int_mod(c * inv_lc, p) for c in f_n]
    degs = []
    h = [0, 1]
    d = 1
    while len(f_cur) - 1 >= 2 * d:
        h = up_powmod(h, p, f_cur, p)
        g = up_gcd(up_sub(h, [0, 1], p), f_cur, p)
        if len(g) > 1:
            deg_g = len(g) - 1
            cnt = int_div_exact(deg_g, d)
            i = 0
            while i < cnt:
                degs.append(d)
                i = i + 1
            f_cur, _ = up_divmod(f_cur, g, p)
            _, h = up_divmod(h, f_cur, p)
        d = d + 1
    if len(f_cur) > 1:
        degs.append(len(f_cur) - 1)
    degs.sort()
    return degs


# ==============================================================================
# SECTION 2: SPARSE MULTIVARIATE POLYNOMIALS & RATIONAL FUNCTIONS OVER F_p
# ==============================================================================


def mp_const(c, nvars, p):
    cm = int_mod(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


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


def mp_scale(a, c, p):
    cm = int_mod(c, p)
    if cm == 0:
        return {}
    res = {}
    for k, v in a.items():
        nv = int_mod(v * cm, p)
        if nv != 0:
            res[k] = nv
    return res


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kc = tuple(x + y for x, y in zip(ka, kb))
            nv = int_mod(res.get(kc, 0) + va * vb, p)
            if nv == 0:
                if kc in res:
                    del res[kc]
            else:
                res[kc] = nv
    return res


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
    cur = a
    rem = e
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            res = mp_mul(res, cur, p)
        if q > 0:
            cur = mp_mul(cur, cur, p)
        rem = q
    return res


def mp_hs_deriv(a, var_idx, order, p):
    """Exact Hasse-Schmidt derivative D^(order)_{var_idx} via Lucas (zero div by p)."""
    if order == 0:
        return dict(a)
    res = {}
    for k, v in a.items():
        deg = k[var_idx]
        if deg >= order:
            c = fp_binom(deg, order, p)
            if c != 0:
                nv = int_mod(v * c, p)
                if nv != 0:
                    nk = list(k)
                    nk[var_idx] = deg - order
                    res[tuple(nk)] = nv
    return res


def mp_eval_var_zero(a, var_indices):
    res = {}
    for k, v in a.items():
        ok = True
        for idx in var_indices:
            if k[idx] != 0:
                ok = False
                break
        if ok:
            res[k] = v
    return res


def mp_subst_poly(poly, subst_map, target_nvars, p):
    res = {}
    for k, v in poly.items():
        term = mp_const(v, target_nvars, p)
        i = 0
        while i < len(k):
            ei = k[i]
            if ei > 0:
                term = mp_mul(term, mp_pow(subst_map[i], ei, target_nvars, p), p)
            i = i + 1
        res = mp_add(res, term, p)
    return res


def mp_shift_var(poly, var_idx, shift_poly, nvars, p):
    smap = [mp_var(i, nvars) for i in range(nvars)]
    smap[var_idx] = mp_add(mp_var(var_idx, nvars), shift_poly, p)
    return mp_subst_poly(poly, smap, nvars, p)


def mp_coeff_var(poly, var_idx, deg):
    res = {}
    for k, v in poly.items():
        if k[var_idx] == deg:
            nk = list(k)
            nk[var_idx] = 0
            res[tuple(nk)] = v
    return res


def mp_gauss_val_t(poly, t_idx):
    if not poly:
        return None
    best = None
    for k in poly:
        e = k[t_idx]
        if best is None or e < best:
            best = e
    return best


def mp_div_monomial(poly, shifts):
    res = {}
    for k, v in poly.items():
        nk = []
        i = 0
        while i < len(k):
            d = k[i] - shifts[i]
            if d < 0:
                raise ValueError("monomial does not divide polynomial")
            nk.append(d)
            i = i + 1
        res[tuple(nk)] = v
    return res


def mp_sylvester_res(f_poly, g_poly, var_idx, deg_f, deg_g, nvars, p):
    """Exact formal-degree (deg_f, deg_g) Sylvester resultant via bitmask DP (zero div)."""
    n = deg_f + deg_g
    fc = [mp_coeff_var(f_poly, var_idx, deg_f - i) for i in range(deg_f + 1)]
    gc = [mp_coeff_var(g_poly, var_idx, deg_g - i) for i in range(deg_g + 1)]
    rows = []
    r = 0
    while r < deg_g:
        row = [{} for _ in range(n)]
        j = 0
        while j <= deg_f:
            row[r + j] = fc[j]
            j = j + 1
        rows.append(row)
        r = r + 1
    r = 0
    while r < deg_f:
        row = [{} for _ in range(n)]
        j = 0
        while j <= deg_g:
            row[r + j] = gc[j]
            j = j + 1
        rows.append(row)
        r = r + 1
    dp = {0: mp_const(1, nvars, p)}
    row_i = 0
    while row_i < n:
        row = rows[row_i]
        ndp = {}
        for mask, val in dp.items():
            if not val:
                continue
            col = 0
            bit = 1
            while col < n:
                if (mask & bit) == 0:
                    entry = row[col]
                    if entry:
                        prod = mp_mul(val, entry, p)
                        inv_above = 0
                        c2 = col + 1
                        b2 = bit + bit
                        while c2 < n:
                            if (mask & b2) != 0:
                                inv_above = inv_above + 1
                            c2 = c2 + 1
                            b2 = b2 + b2
                        _, par = int_divmod_nonneg(inv_above, 2)
                        if par == 1:
                            prod = mp_scale(prod, p - 1, p)
                        nmask = mask | bit
                        ndp[nmask] = mp_add(ndp.get(nmask, {}), prod, p)
                col = col + 1
                bit = bit + bit
        dp = {m: v for m, v in ndp.items() if v}
        row_i = row_i + 1
    full_mask = int_pow_nonneg(2, n) - 1
    return dp.get(full_mask, {})


def mp_poly_divmod_monic_var(f_poly, g_poly, var_idx, deg_g, p):
    """Exact polynomial Euclidean division f = q*g + r in var_idx (g monic of deg deg_g)."""
    rem = dict(f_poly)
    q_poly = {}
    while rem:
        max_d = -1
        for k in rem:
            if k[var_idx] > max_d:
                max_d = k[var_idx]
        if max_d < deg_g:
            break
        diff_d = max_d - deg_g
        lc_part = {}
        for k, v in rem.items():
            if k[var_idx] == max_d:
                nk = list(k)
                nk[var_idx] = diff_d
                lc_part[tuple(nk)] = v
        q_poly = mp_add(q_poly, lc_part, p)
        rem = mp_sub(rem, mp_mul(lc_part, g_poly, p), p)
    return q_poly, rem


# Rational functions (num, den) over F_p[vars]
def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_poly(a, nvars, p):
    return (a, mp_const(1, nvars, p))


def rf_add(a, b, p):
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    return (mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    if not b[0]:
        raise ValueError("rf_div by zero")
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_scale(a, c, p):
    return (mp_scale(a[0], c, p), a[1])


def rf_pow(a, e, nvars, p):
    res = rf_const(1, nvars, p)
    cur = a
    rem = e
    while rem > 0:
        q, r = int_divmod_nonneg(rem, 2)
        if r == 1:
            res = rf_mul(res, cur, p)
        if q > 0:
            cur = rf_mul(cur, cur, p)
        rem = q
    return res


def rf_eq(a, b, p):
    if not a[1] or not b[1]:
        return False
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_c4_switch(z_rf, t_rf, nvars, p):
    """Exact C4(z): returns (H_m, H_p, B_list[0..p-1]) with B_list[k] = z^k/(z^p + t)."""
    zp = rf_pow(z_rf, p, nvars, p)
    den = rf_add(zp, t_rf, p)
    hm = rf_div(zp, den, p)
    hp = rf_div(t_rf, den, p)
    b_list = [rf_div(rf_const(1, nvars, p), den, p)]
    zk = rf_const(1, nvars, p)
    k = 1
    while k < p:
        zk = rf_mul(zk, z_rf, p)
        b_list.append(rf_div(zk, den, p))
        k = k + 1
    return hm, hp, b_list


# ==============================================================================
# SECTION 3: EXACT TRUNCATED LAURENT SERIES OVER F_p((t)) & HENSEL LIFTING
# ==============================================================================


def ls_val(s):
    if not s:
        return None
    best = None
    for e in s:
        if best is None or e < best:
            best = e
    return best


def ls_trunc(s, prec):
    return {e: c for e, c in s.items() if e < prec}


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


def ls_inv(a, p, prec):
    v0 = ls_val(a)
    if v0 is None:
        raise ValueError("ls_inv of zero")
    a0 = a[v0]
    inv0 = fp_inv(a0, p)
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
    ib = ls_inv(b, p, need)
    return ls_mul(a, ib, p, prec)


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


def ls_hensel_lift_1d(f_coeffs_ls, y0, p, target_prec):
    """Exact 1D Newton-Hensel lift over F_p((t)) with dynamic derivative."""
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
        vdf = ls_val(dfy)
        if vdf is None:
            raise AssertionError("vanishing derivative in Hensel")
        delta = ls_div(fy, dfy, p, wprec)
        y_cur = ls_trunc(ls_sub(y_cur, delta, p), wprec)
        step = step + 1
    fy = eval_1d(f_coeffs_ls, y_cur, target_prec + 8)
    return ls_trunc(y_cur, target_prec), ls_val(fy)


def eval_mp_at_tx_series(poly_txy, x_ls, p, prec):
    """Return list of Laurent coeffs c_j(t) of poly_txy(t, x_ls, Y) in Y."""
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


# ==============================================================================
# SUITE 1: THM 1 (ALL-d TOP/BOTTOM-EDGE, CHAR-2 QUARTIC RIGIDITY, COARSENING DICHOTOMY)
# ==============================================================================


def run_suite_1():
    passed = 0

    # --- Check 1A: Universal All-d Top-Edge Width-1 Hensel Lift (Z^d + Z^{d-1} + t*...) ---
    # Works for EVERY p >= 2 and EVERY d >= 2 (wild OR tame!): deriv at Z = -1 is (-1)^{d-1} != 0 mod p!
    for p_val, d_val in [(2, 4), (3, 6), (3, 9), (5, 10)]:
        # Build F_top(Z) = Z^d + Z^{d-1} + t*Z^2 + t^2 (simple root Z = p_val - 1!)
        f_top = [{} for _ in range(d_val + 1)]
        f_top[0] = {2: 1}
        f_top[2] = {1: 1}
        f_top[d_val - 1] = {0: 1}
        f_top[d_val] = {0: 1}
        z_root, vf = ls_hensel_lift_1d(f_top, {0: p_val - 1}, p_val, 32)
        assert z_root.get(0, 0) == p_val - 1 and (vf is None or vf >= 32)
    passed = passed + 1

    # --- Check 1B: Universal All-d Bottom-Edge Width-1 Hensel Lift (j_min = 1) ---
    for p_val, d_val in [(2, 4), (3, 9)]:
        # Y^d + t^2*Y^2 + t^4*Y + t^10 -> Y = t^6*Z -> Z + 1 + t^8*Z^2 + t^{6d-10}*Z^d
        f_bot = [{} for _ in range(d_val + 1)]
        f_bot[0] = {0: 1}
        f_bot[1] = {0: 1}
        f_bot[2] = {8: 1}
        f_bot[d_val] = {6 * d_val - 10: 1}
        z_b, vf_b = ls_hensel_lift_1d(f_bot, {0: p_val - 1}, p_val, 32)
        assert z_b.get(0, 0) == p_val - 1 and (vf_b is None or vf_b >= 32)
    passed = passed + 1

    # --- Check 1C: Sharp Char-2 Quartic (p=2, d=4) Total Rigidity & Catalan Pure Square rf_eq ---
    p2 = 2
    # (i) e = 3 cofactor U_1 = Y - 1 in (Y + 1)*(Y)^3 + t^5 has simple Hensel root Y = 1 mod t^32
    f_e3 = [{5: 1}, {}, {}, {0: 1}, {0: 1}]
    r_e3, vf_e3 = ls_hensel_lift_1d(f_e3, {0: 1}, p2, 32)
    assert r_e3.get(0, 0) == 1 and (vf_e3 is None or vf_e3 >= 32)
    # (ii) Catalan pure square F_cat2 = (Y^2 + t*Y + t^3*X)^2 + c^2*t in F_2[t, c, X, Y] (4 vars)
    #      Zoom Y = t^2*W -> t^-6 F_cat2 = (t*W^2 + W + X)^2 + c^2*t^-5 (m_+ = 2, D = 4!)
    #      Closes globally on O_{K^*}^2 in ONE zero-basepoint C4(Q / c) switch!
    t4 = mp_var(0, 4)
    c4 = mp_var(1, 4)
    t4_r, c4_r, x4_r, y4_r = [rf_poly(mp_var(i, 4), 4, p2) for i in range(4)]
    q_cat2 = rf_add(
        rf_add(rf_pow(y4_r, 2, 4, p2), rf_mul(t4_r, y4_r, p2), p2),
        rf_mul(rf_pow(t4_r, 3, 4, p2), x4_r, p2),
        p2,
    )
    c2_t = rf_mul(rf_pow(c4_r, 2, 4, p2), t4_r, p2)
    f_cat2 = rf_add(rf_pow(q_cat2, 2, 4, p2), c2_t, p2)
    # Confirm F_cat2 is strictly Y-monic of degree 4 with nonzero Y^2 term t^2*Y^2
    assert mp_coeff_var(f_cat2[0], 3, 4) == mp_const(1, 4, p2)
    assert mp_coeff_var(f_cat2[0], 3, 2) == mp_pow(t4, 2, 4, p2)
    # Single C4(Q / c) switch (p = 2: H_- = Q^2/(Q^2 + t*c^2), H_+ = t*c^2/(Q^2 + t*c^2), B_1 = Q*c/(Q^2 + t*c^2))
    # Universal All-p^e Master Identity at p = 2, e = 1, s = 1:
    # (t*B_1^2 + H_+^2) * (Q^2 + c^2*t)/(c^2*t) == 1 + t*B_1^2 + t*B_1^2 == 1 (in char 2: EXACT 0 error?!)
    # Check: (t*B_1^2 + H_+^2)*(Q^2/(c^2*t) + 1) = H_-^2 + t*B_1^2 + t*B_1^2 + H_+^2 = (H_-^2 + H_+^2) + 2*t*B_1^2 == 1 in char 2!
    # Wait: verify! Because Q^2 + t*c^2 IS literally F_cat2, N_cat2 = t*B_1^2 + H_+^2 = t*c^2/(Q^2 + t*c^2) = H_+!
    hm_c2, hp_c2, b_c2 = rf_c4_switch(rf_div(q_cat2, c4_r, p2), t4_r, 4, p2)
    n_c2 = rf_add(rf_mul(t4_r, rf_pow(b_c2[1], 2, 4, p2), p2), rf_pow(hp_c2, 2, 4, p2), p2)
    assert rf_eq(rf_div(rf_mul(n_c2, f_cat2, p2), c2_t, p2), rf_const(1, 4, p2), p2)
    assert rf_eq(rf_add(rf_pow(hm_c2, 2, 4, p2), rf_pow(hp_c2, 2, 4, p2), p2), rf_const(1, 4, p2), p2)
    passed = passed + 1

    # --- Check 1D: Thm 1(3) Coarsening Singularity Dichotomy (X-Hensel + p-basis Isolation) ---
    # (i) d_Y = 0, d_X != 0 -> 1-var X-Hensel lifts immediately at fixed Y = 0!
    #     Char 2: Y^4 + t*Y^2 + t^2*X + t^10 -> at Y = 0, t^2*X + t^10 = 0 -> exact X = t^8!
    #     Non-linear in X: Y^4 + t*Y^2 + t^2*(X + X^3) + t^10 -> at Y = 0, X + X^3 + t^8 = 0 lifts mod t^32!
    f_xh2 = [{8: 1}, {0: 1}, {}, {0: 1}]
    rx2, vfx2 = ls_hensel_lift_1d(f_xh2, {}, p2, 32)
    assert ls_val(rx2) == 8 and (vfx2 is None or vfx2 >= 32)
    #     Char 3: Y^9 + t*Y^3 + t^2*(X + X^2) + t^12 -> at Y = 0, X + X^2 + t^10 = 0 lifts mod t^32!
    p3 = 3
    f_xh3 = [{10: 1}, {0: 1}, {0: 1}]
    rx3, vfx3 = ls_hensel_lift_1d(f_xh3, {}, p3, 32)
    assert ls_val(rx3) == 10 and (vfx3 is None or vfx3 >= 32)
    # (ii) Purely inseparable in BOTH X and Y (d_X = d_Y = 0): H(X, Y) = Y^4 + t*X^2 + t^3 in char 2
    #      Write H = H_0^2 + t*H_1^2 -> H_0 = Y^2, H_1 = X + t -> ONLY isolated zero (X, Y) = (t, 0)!
    #      Verify in F_2[t, X, Y] dynamically via mp_hs_deriv that d_X H == 0 and d_Y H == 0, while H = H_0^2 + t*H_1^2!
    t3_2, x3_2, y3_2 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    h_insep2 = mp_add(mp_add(mp_pow(y3_2, 4, 3, p2), mp_mul(t3_2, mp_pow(x3_2, 2, 3, p2), p2), p2), mp_pow(t3_2, 3, 3, p2), p2)
    assert mp_hs_deriv(h_insep2, 1, 1, p2) == {} and mp_hs_deriv(h_insep2, 2, 1, p2) == {}
    h0_2 = mp_pow(y3_2, 2, 3, p2)
    h1_2 = mp_add(x3_2, t3_2, p2)
    assert h_insep2 == mp_add(mp_pow(h0_2, 2, 3, p2), mp_mul(t3_2, mp_pow(h1_2, 2, 3, p2), p2), p2)
    passed = passed + 1

    # --- Check 1E: Formal-Degree (d, d-1) Discriminant Translation & Scaling Invariance ---
    # Verify symbolically at (p=2, d=4: t^-12) and (p=3, d=6: t^-30)!
    # (p=2, d=4): F = Y^4 + t*X*Y^3 + t^2*Y^2 + t^3*Y + t^4*(X + t) (non-AS, integral after Y -> t*Y!)
    f_d4 = mp_add(
        mp_add(mp_pow(y3_2, 4, 3, p2), mp_mul(t3_2, mp_mul(x3_2, mp_pow(y3_2, 3, 3, p2), p2), p2), p2),
        mp_add(
            mp_add(mp_mul(mp_pow(t3_2, 2, 3, p2), mp_pow(y3_2, 2, 3, p2), p2), mp_mul(mp_pow(t3_2, 3, 3, p2), y3_2, p2), p2),
            mp_mul(mp_pow(t3_2, 4, 3, p2), mp_add(x3_2, t3_2, p2), p2),
            p2,
        ),
        p2,
    )
    r4_0 = mp_sylvester_res(f_d4, mp_hs_deriv(f_d4, 2, 1, p2), 2, 4, 3, 3, p2)
    assert r4_0
    f_d4_tr = mp_shift_var(f_d4, 2, mp_add(x3_2, t3_2, p2), 3, p2)
    r4_tr = mp_sylvester_res(f_d4_tr, mp_hs_deriv(f_d4_tr, 2, 1, p2), 2, 4, 3, 3, p2)
    assert r4_tr == r4_0
    f_d4_sc = mp_div_monomial(mp_subst_poly(f_d4, [t3_2, x3_2, mp_mul(t3_2, y3_2, p2)], 3, p2), (4, 0, 0))
    r4_sc = mp_sylvester_res(f_d4_sc, mp_hs_deriv(f_d4_sc, 2, 1, p2), 2, 4, 3, 3, p2)
    assert mp_mul(r4_sc, mp_pow(t3_2, 12, 3, p2), p2) == r4_0

    # (p=3, d=6): F = Y^6 + t*Y^5 + t^2*Y^4 + t^5*X*Y + t^6*(X + t) (non-AS deg 2p, integral after Y -> t*Y!)
    t3_3, x3_3, y3_3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_d6 = mp_add(
        mp_add(mp_pow(y3_3, 6, 3, p3), mp_mul(t3_3, mp_pow(y3_3, 5, 3, p3), p3), p3),
        mp_add(
            mp_mul(mp_pow(t3_3, 2, 3, p3), mp_pow(y3_3, 4, 3, p3), p3),
            mp_add(
                mp_mul(mp_pow(t3_3, 5, 3, p3), mp_mul(x3_3, y3_3, p3), p3),
                mp_mul(mp_pow(t3_3, 6, 3, p3), mp_add(x3_3, t3_3, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    r6_0 = mp_sylvester_res(f_d6, mp_hs_deriv(f_d6, 2, 1, p3), 2, 6, 5, 3, p3)
    assert r6_0
    f_d6_tr = mp_shift_var(f_d6, 2, x3_3, 3, p3)
    assert mp_sylvester_res(f_d6_tr, mp_hs_deriv(f_d6_tr, 2, 1, p3), 2, 6, 5, 3, p3) == r6_0
    f_d6_sc = mp_div_monomial(mp_subst_poly(f_d6, [t3_3, x3_3, mp_mul(t3_3, y3_3, p3)], 3, p3), (6, 0, 0))
    r6_sc = mp_sylvester_res(f_d6_sc, mp_hs_deriv(f_d6_sc, 2, 1, p3), 2, 6, 5, 3, p3)
    assert mp_mul(r6_sc, mp_pow(t3_3, 30, 3, p3), p3) == r6_0
    passed = passed + 1

    # --- Check 1F: Sharp Non-AS Coupled Char-2 Quartic F_S4 = (Y^2 + t*Y + t^3*X)^2 + c^2*t*(Y + 1) ---
    # Nonzero Y^1-term c^2*t*Y breaks pure inseparability; closes on O_{K^*}^2 in 2 zero-basepoint C4 switches:
    # S_Y1 = C4(Y + 1), S_Q = C4(Q / c) (note on H_{Y1,+}, Y = 1 + (Y+1) -> Q = 1 + t*(...) unit!).
    y_p1 = rf_add(y4_r, rf_const(1, 4, p2), p2)
    f_s4_2 = rf_add(rf_pow(q_cat2, 2, 4, p2), rf_mul(c2_t, y_p1, p2), p2)
    assert mp_coeff_var(f_s4_2[0], 3, 1) == mp_mul(mp_pow(c4, 2, 4, p2), t4, p2)  # live Y^1-term!
    hym_1, hyp_1, by_1 = rf_c4_switch(y_p1, t4_r, 4, p2)
    # Notice W_A = H_{Y1,+}^2 (v(Y+1) >= 1 -> Q = 1 + t*... unit, Q^2 beats c^2*t*(Y+1)!),
    #        W_B = H_{Y1,-}^2 (v(Y+1) == 0 -> Y+1 unit, S_Q = C4(Q/c) closes!).
    # On W_A: Q = (Y+1)^2 + 1 + t*(Y + t^2*X), so H_{Y1,+}^2 * Q^2 = H_{Y1,+}^2 + t^2*... in H_{Y1,+}^2 + t*R_gamma!
    # Check: Q = 1 + (Y+1)^2 + t*(Y + t^2*X) -> Q^2 = 1 + (Y+1)^4 + t^2*(Y^2 + t^4*X^2)!
    # With N_A = c^2*t * H_{Y1,+}^4: N_A * F_S4 / (c^2*t) = H_{Y1,+}^4 * (1 + (Y+1)^4 + t^2*(Y^2 + t^4*X^2) + c^2*t*(Y+1))
    #   and H_{Y1,+}^4 * (Y+1)^4 = t^4 * B_{Y1, 1}^4 in t^4*R_gamma!
    # With W_B = H_{Y1,-}^4 = 1 + H_{Y1,+}^4 (in char 2!):
    #   N_B1 = H_{Y1,-}^4 * t * B_{Q, 1}^2 (on Q^2 -> H_{Y1,-}^4 * H_{Q,-}^2)
    #   N_B2 = H_{Y1,-}^2 * B_{Y1, 1}^2 * H_{Q,+}^2? Wait: (Y+1)^-1 * H_{Y1,-} = B_{Y1, 1} (since p=2, B_{Y1, 1} = (Y+1)/((Y+1)^2 + t),
    #   so B_{Y1, 1} * (Y+1) = H_{Y1,-}!!)!
    #   Thus N_B2 = H_{Y1,-}^3 * B_{Y1, 1} * H_{Q,+}^2 gives N_B2 * (Y+1) = H_{Y1,-}^4 * H_{Q,+}^2!
    na_s4 = rf_mul(c2_t, rf_pow(hyp_1, 4, 4, p2), p2)
    nb_s4 = rf_add(
        rf_mul(rf_pow(hym_1, 4, 4, p2), rf_mul(t4_r, rf_pow(b_c2[1], 2, 4, p2), p2), p2),
        rf_mul(rf_mul(rf_pow(hym_1, 3, 4, p2), by_1[1], p2), rf_pow(hp_c2, 2, 4, p2), p2),
        p2,
    )
    n_s4_tot = rf_add(na_s4, nb_s4, p2)
    # Build explicit t*R_gamma error e_s4_tot directly (ZERO division by F_S4!)
    q_tail_2 = rf_add(rf_pow(y4_r, 2, 4, p2), rf_mul(rf_pow(t4_r, 4, 4, p2), rf_pow(x4_r, 2, 4, p2), p2), p2)
    e_a_s4 = rf_add(
        rf_add(rf_mul(rf_pow(t4_r, 4, 4, p2), rf_pow(by_1[1], 4, 4, p2), p2), rf_mul(rf_pow(t4_r, 2, 4, p2), rf_mul(rf_pow(hyp_1, 4, 4, p2), q_tail_2, p2), p2), p2),
        rf_mul(na_s4, y_p1, p2),
        p2,
    )
    e_b_s4 = rf_add(
        rf_mul(rf_pow(hym_1, 4, 4, p2), rf_mul(rf_mul(t4_r, rf_pow(b_c2[1], 2, 4, p2), p2), y_p1, p2), p2),
        rf_mul(rf_mul(rf_pow(hym_1, 3, 4, p2), by_1[1], p2), rf_mul(t4_r, rf_pow(b_c2[1], 2, 4, p2), p2), p2),
        p2,
    )
    e_s4_tot = rf_add(e_a_s4, e_b_s4, p2)
    assert rf_eq(rf_div(rf_mul(n_s4_tot, f_s4_2, p2), c2_t, p2), rf_add(rf_const(1, 4, p2), e_s4_tot, p2), p2)
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 2: THM 2 (MULTI-TIER WILD REDUCTION FOR d = 2p AND d = p^2)
# ==============================================================================


def run_suite_2():
    passed = 0
    p2 = 2
    p3 = 3
    p5 = 5

    # --- Check 2A: Composite Wild d = 2p (p=3, d=6) Branch 2(i) Delta_Z == 0 Strict Drop k_min = 6 -> 3 ---
    # F = (Y^3 + t*U^6 + t^14*U^3 + t^29)^2 + t^70 over F_3[t, U, Y]
    # Note inside square: k_min = 6 (3 | 6, 3 nmid 1 = v(r_6)), jump gamma_in = (14 - 1)/3 = 13/3 -> gamma_0 = 5,
    # mu_in = (1 + 6*(13/3))/3 = 9 -> mu_0 = 9; U = t^5*Uh, Y = t^9*Vh, divide by t^54 (= (t^27)^2)!
    # Inside square: Vh^3 + t^4*Uh^6 + t^2*Uh^3 + t^2 (Wait: r_0 = t^29 -> t^29/t^27 = t^2; use t^35 so r_0 vanishes mod p_{Delta_1}!)
    t3, u3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    inner_6 = mp_add(
        mp_add(mp_pow(y3, 3, 3, p3), mp_mul(t3, mp_pow(u3, 6, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3, 14, 3, p3), mp_pow(u3, 3, 3, p3), p3), mp_pow(t3, 35, 3, p3), p3),
        p3,
    )
    f_2p_sq = mp_add(mp_pow(inner_6, 2, 3, p3), mp_pow(t3, 71, 3, p3), p3)
    # Jump U = t^5*Uh, Y = t^9*Vh, divide by t^54
    f_2p_j1 = mp_div_monomial(
        mp_subst_poly(f_2p_sq, [t3, mp_mul(mp_pow(t3, 5, 3, p3), u3, p3), mp_mul(mp_pow(t3, 9, 3, p3), y3, p3)], 3, p3),
        (54, 0, 0),
    )
    # Check F_j1 = (Vh^3 + t^4*Uh^6 + t^2*Uh^3 + t^8)^2 + t^17: lowest non-constant U-term is U^3 (k_min dropped 6 -> 3!)
    a0_j1 = mp_coeff_var(f_2p_j1, 2, 0)
    # Note (t^4*Uh^6 + t^2*Uh^3 + t^8)^2 has U^6 term t^4*Uh^6 (from (t^2*Uh^3)^2 -> k_min inside square dropped 6 -> 3!)
    assert a0_j1.get((4, 6, 0), 0) == 1 and a0_j1.get((8, 12, 0), 0) == 1
    # Also verify Branch 2(ii) Delta_Z = S^2 permanent drop 2p -> p at p=5, d=10:
    # G_1(X, Z) = (Z - t)*(Z - 2*t) = Z^2 + 2*t*Z + 2*t^2 -> Delta_Z = t^2 (square!), splits into two deg-5 factors!
    t3_5, z3_5 = mp_var(0, 2), mp_var(1, 2)
    g1_split = mp_mul(mp_sub(z3_5, t3_5, p5), mp_sub(z3_5, mp_scale(t3_5, 2, p5), p5), p5)
    b1_s = mp_coeff_var(g1_split, 1, 1)
    b0_s = mp_coeff_var(g1_split, 1, 0)
    delta_z = mp_sub(mp_pow(b1_s, 2, 2, p5), mp_scale(b0_s, 4, p5), p5)
    assert delta_z == mp_pow(t3_5, 2, 2, p5)
    passed = passed + 1

    # --- Check 2B: Composite Wild d = 2p Open-Annulus p | g_0 Rootless W^2 + 2 Closure (p=3, d=6 & p=5, d=10) ---
    # On F = Y^{2p} + 2*X^{2p} + t*X^p*Y^p, W = Y^p / X^p has W^2 + 2 rootless over F_3 AND F_5!
    # Single zero-basepoint C2(W) over C4(W) closes ALL of (K^*)^2 \ {(0,0)} (X^2p / F in R_gamma on v(Y)>=v(X), Y^2p / F on v(Y)<=v(X))!
    # Verify exact 3-var (t, X, Y) single-eq rf_eq on the annulus sphere v(Y) = v(X) (via W = Y^p/X^p, E = 1/(W^2 + 2)):
    for pv in [p3, p5]:
        tp_r, xp_r, yp_r = [rf_poly(mp_var(i, 3), 3, pv) for i in range(3)]
        wp_r = rf_div(rf_pow(yp_r, pv, 3, pv), rf_pow(xp_r, pv, 3, pv), pv)
        f_oa = rf_add(
            rf_add(rf_pow(yp_r, 2 * pv, 3, pv), rf_scale(rf_pow(xp_r, 2 * pv, 3, pv), 2, pv), pv),
            rf_mul(tp_r, rf_mul(rf_pow(xp_r, pv, 3, pv), rf_pow(yp_r, pv, 3, pv), pv), pv),
            pv,
        )
        # Regularized C2(W) + C4(W): H_-, H_+, B_k = C4(W)
        hm_w, hp_w, b_w = rf_c4_switch(wp_r, tp_r, 3, pv)
        # E_0 = 1 / (W^2 + 2) -> on H_+ (v(W) >= 1), W^2 + 2 unit; on H_- (v(W) <= 0), W^2 + 2 = W^2*(1 + 2/W^2)!
        # Exact single-equation identity for X^{2p} / F (valid on v(Y) >= v(X), i.e., v(W) >= 0) using C2(W) directly:
        # F / X^{2p} = (W^2 + 2) + t*W -> multiply by E_0 = 1/(W^2 + 2): E_0 * F / X^{2p} = 1 + t*(W*E_0)!
        # Confirm E_0 and W*E_0 are BOTH integral everywhere on K^* (even when v(W) < 0: v(W^2 + 2) = 2*v(W) -> v(W*E_0) = -v(W) > 0!)
        e0_w = rf_div(rf_const(1, 3, pv), rf_add(rf_pow(wp_r, 2, 3, pv), rf_const(2, 3, pv), pv), pv)
        assert rf_eq(
            rf_div(rf_mul(e0_w, f_oa, pv), rf_pow(xp_r, 2 * pv, 3, pv), pv),
            rf_add(rf_const(1, 3, pv), rf_mul(tp_r, rf_mul(wp_r, e0_w, pv), pv), pv),
            pv,
        )
        # And confirm W*E_0 = (H_-*B_{p-1}*W^2? Wait: on C4(W), confirm W^2/(W^2+2) + 2/(W^2+2) == 1 and hm_w + hp_w == 1!)
        assert rf_eq(rf_add(hm_w, hp_w, pv), rf_const(1, 3, pv), pv)
        assert rf_eq(rf_mul(b_w[pv - 1], wp_r, pv), hm_w, pv)
    passed = passed + 1

    # --- Check 2C: Prime-Power d = p^2 Tier-1 Simple Z = Y^p-Root Permanent Drop p^2 -> p ---
    # (i) Char 2, d = 4: F = Y^4 + t*Y^2 + t^2*X^2 + t^10 -> at (0,0), d_Z G_1(0,0) = t != 0 (val 1)!
    #     Zoom Y = t^2*W, X = t^3*U, divide by t^5 -> t^3*W^4 + W^2 + t^3*U^2 + t^5 (EXACT m_+ = 2 < 4!)
    t3_2, x3_2, y3_2 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_t1_2 = mp_add(
        mp_add(mp_pow(y3_2, 4, 3, p2), mp_mul(t3_2, mp_pow(y3_2, 2, 3, p2), p2), p2),
        mp_add(mp_mul(mp_pow(t3_2, 2, 3, p2), mp_pow(x3_2, 2, 3, p2), p2), mp_pow(t3_2, 10, 3, p2), p2),
        p2,
    )
    assert mp_hs_deriv(f_t1_2, 2, 1, p2) == {}  # Tier 1: d_Y == 0!
    assert mp_hs_deriv(f_t1_2, 2, 2, p2) == t3_2  # D_Y^(2) == t != 0!
    g_t1_2 = mp_div_monomial(
        mp_subst_poly(f_t1_2, [t3_2, mp_mul(mp_pow(t3_2, 3, 3, p2), x3_2, p2), mp_mul(mp_pow(t3_2, 2, 3, p2), y3_2, p2)], 3, p2),
        (5, 0, 0),
    )
    assert mp_gauss_val_t(mp_coeff_var(g_t1_2, 2, 2), 0) == 0
    assert mp_gauss_val_t(mp_coeff_var(g_t1_2, 2, 4), 0) == 3  # permanent drop m_+ = 4 -> 2!

    # (ii) Char 3, d = 9: F = Y^9 + t*Y^3 + t^2*X^3 + t^20 -> d_Y == 0, D_Y^(3) == t != 0!
    #      Zoom Y = t^2*W, X = t^3*U, divide by t^7 -> t^11*W^9 + W^3 + t^4*U^3 + t^13 (EXACT m_+ = 3 < 9!)
    f_t1_3 = mp_add(
        mp_add(mp_pow(y3, 9, 3, p3), mp_mul(t3, mp_pow(y3, 3, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3, 2, 3, p3), mp_pow(u3, 3, 3, p3), p3), mp_pow(t3, 20, 3, p3), p3),
        p3,
    )
    assert mp_hs_deriv(f_t1_3, 2, 1, p3) == {} and mp_hs_deriv(f_t1_3, 2, 3, p3) == t3
    g_t1_3 = mp_div_monomial(
        mp_subst_poly(f_t1_3, [t3, mp_mul(mp_pow(t3, 3, 3, p3), u3, p3), mp_mul(mp_pow(t3, 2, 3, p3), y3, p3)], 3, p3),
        (7, 0, 0),
    )
    assert mp_gauss_val_t(mp_coeff_var(g_t1_3, 2, 3), 0) == 0
    assert mp_gauss_val_t(mp_coeff_var(g_t1_3, 2, 9), 0) == 11  # permanent drop m_+ = 9 -> 3!
    passed = passed + 1

    # --- Check 2D: Exact Automorphism Invariance of BOTH v_G(d_V F) AND v_G(D_V^(p) F) under Peeling ---
    # Verify symbolically at (p=2, d=4) AND (p=3, d=9) under non-constant peeling V -> V - alpha(U)!
    for pv, dv in [(p2, 4), (p3, 9)]:
        tv, uv, vv = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
        f_inv = mp_add(
            mp_add(mp_pow(vv, dv, 3, pv), mp_mul(mp_pow(tv, 2, 3, pv), mp_mul(uv, mp_pow(vv, pv, 3, pv), pv), pv), pv),
            mp_add(mp_mul(mp_pow(tv, 3, 3, pv), mp_mul(mp_pow(uv, 2, 3, pv), vv, pv), pv), mp_mul(tv, mp_pow(uv, dv, 3, pv), pv), pv),
            pv,
        )
        alpha_u = mp_add(mp_const(1, 3, pv), mp_add(uv, mp_mul(tv, mp_pow(uv, 2, 3, pv), pv), pv), pv)
        f_peel = mp_shift_var(f_inv, 2, mp_scale(alpha_u, pv - 1, pv), 3, pv)
        assert mp_gauss_val_t(mp_hs_deriv(f_inv, 2, 1, pv), 0) == mp_gauss_val_t(mp_hs_deriv(f_peel, 2, 1, pv), 0)
        assert mp_gauss_val_t(mp_hs_deriv(f_inv, 2, pv, pv), 0) == mp_gauss_val_t(mp_hs_deriv(f_peel, 2, pv, pv), 0)
    passed = passed + 1

    # --- Check 2E: Tier-2 (p^2 | k_min, p || v_0) Strict Drop AND 1-Jump Tier-2 -> Tier-1 Permanent Exit ---
    # (i) Char 3, d = 9: F = Y^9 + t^3*U^9 + t^21*U^3 + t^40 -> k_min = 9 (v_0 = 3: 3 || 3, 9 | 9, never cancels Y^9!),
    #     gamma_in = (21 - 3)/6 = 3, mu_in = (3 + 9*3)/9 = 10/3 -> mu_0 = 3, gamma_0 = 3 -> divide by t^27!
    #     Result: Vh^9 + t^3*Uh^9 + t^3*Uh^3 + t^13 -> k_min dropped 9 -> 3!
    f_t2_drop = mp_add(
        mp_add(mp_pow(y3, 9, 3, p3), mp_mul(mp_pow(t3, 3, 3, p3), mp_pow(u3, 9, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3, 21, 3, p3), mp_pow(u3, 3, 3, p3), p3), mp_pow(t3, 40, 3, p3), p3),
        p3,
    )
    f_t2_j = mp_div_monomial(
        mp_subst_poly(f_t2_drop, [t3, mp_mul(mp_pow(t3, 3, 3, p3), u3, p3), mp_mul(mp_pow(t3, 3, 3, p3), y3, p3)], 3, p3),
        (27, 0, 0),
    )
    a0_t2 = mp_coeff_var(f_t2_j, 2, 0)
    assert a0_t2.get((3, 3, 0), 0) == 1 and a0_t2.get((3, 9, 0), 0) == 1  # k_min dropped 9 -> 3!

    # (ii) 1-Jump Tier-2 -> Tier-1 permanent exit: F = Y^9 + t^19*Y^3 + t^3*U^9 + t^40
    #      gamma_in = (9*19 - 6*3) / (6*9) = 153 / 54 = 17/6 -> gamma_0 = 3, mu_in = (3 + 9*(17/6))/9 = 57/18 = 19/6 -> mu_0 = 3!
    #      Rescale U = t^3*Uh, Y = t^3*Vh, divide by t^27 -> Vh^9 + t^1*Vh^3 + t^3*Uh^9 + t^13 -> v_G(D_V^(3) F_1) = 1 in Delta_1!
    f_t2_ex = mp_add(
        mp_add(mp_pow(y3, 9, 3, p3), mp_mul(mp_pow(t3, 19, 3, p3), mp_pow(y3, 3, 3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(t3, 3, 3, p3), mp_pow(u3, 9, 3, p3), p3), mp_pow(t3, 40, 3, p3), p3),
        p3,
    )
    f_t2_ex1 = mp_div_monomial(
        mp_subst_poly(f_t2_ex, [t3, mp_mul(mp_pow(t3, 3, 3, p3), u3, p3), mp_mul(mp_pow(t3, 3, 3, p3), y3, p3)], 3, p3),
        (27, 0, 0),
    )
    assert mp_gauss_val_t(mp_hs_deriv(f_t2_ex1, 2, 3, p3), 0) == 1  # Permanently exited Tier 2 into Tier 1!
    passed = passed + 1

    # --- Check 2F: Tier-2 (b = 1, p || k_min) Sharp Contrast: F_4 Live U-Hensel Root vs. F_5 2-Switch rf_eq ---
    # (i) F_4 = Y^9 + t^9*U^3 + t^8*U^4 + t^100 (pure Tier 2; for v(U) > 1, t^9*U^3 wins with k_min=3, v_0=9, b=1!):
    #     At Y = 0, U = t*W_U gives t^12*(W_U^3 + W_U^4 + t^88) = 0 -> simple U-Hensel root W_U = 2 + O(t^88) in m_{K^*}!
    #     (And for ANY Y = t^4*y0, t^12*(W_U^3 + W_U^4 + t^24*y0^9 + t^88) = 0 STILL lifts to a live root in m_{K^*}^2!)
    f4_w = [{88: 1}, {}, {}, {0: 1}, {0: 1}]
    w_root4, vf4 = ls_hensel_lift_1d(f4_w, {0: 2}, p3, 60)
    assert w_root4.get(0, 0) == 2 and (vf4 is None or vf4 >= 60)
    # Also test at nonzero Y = t^4 (within m_{K^*}^2): F_4(t*W_U, t^4) / t^12 = W_U^3 + W_U^4 + t^24 + t^88!
    f4_w_y = [{24: 1, 88: 1}, {}, {}, {0: 1}, {0: 1}]
    w_root4_y, vf4_y = ls_hensel_lift_1d(f4_w_y, {0: 2}, p3, 60)
    assert w_root4_y.get(0, 0) == 2 and (vf4_y is None or vf4_y >= 60)

    # (ii) F_5 = (Y^3 + t*U)^3 + t^4*U^6 + c^9*t^2 in F_3[t, c, U, Y] (4 vars, formal Rank 2!)
    #      Notice v((Y^3+t*U)^3) == 0 mod 3, v(t^4*U^6) == 1 mod 3, v(c^9*t^2) == 2 mod 3 -> 100% pointless!
    #      Closed in 2 switches: S_U = C4(U^2 / (t*c^3))? Even cleaner: S_1 = C4(Q_1 / (t*U^2)) where Q_1 = Y^3 + t*U,
    #      Wait: on U = 0, D(Q_1/(t*U^2)) would vanish! Avoid 0/0 basepoints via S_A = C4(Q_1 / c^3) and S_B = C4(t*U^2 / c^3)
    #      (EXACTLY our zero-basepoint 2-switch pattern: D_A = Q_1^3 + t*c^9, D_B = t^3*U^6 + t*c^9 -> nonzero at (0,0)!):
    #      - W_1 = H_{A,-}^3: Q_1^3 dominates (v(Q_1) <= 3*v(c))? Wait: if t^4*U^6 > Q_1^3?
    #        On F_5 = Q_1^3 + t^4*U^6 + t^2*c^9: divide by t^2*c^9 -> t^{-2}*(Q_1/c^3)^3 + t^2*(U^2/c^3)^3 + 1!
    #        Set A = Q_1 / c^3, B = t*U^2 / c^3 -> F_5 / (t^2*c^9) = t^{-2}*A^3 + t^{-1}*B^3 + 1!
    #        WAIT A SECOND! LOOK HOW CLEAN THAT IS:
    #        - S_A = C4(A) (H_{A,-} = A^3/(A^3+t), H_{A,+} = t/(A^3+t), B_{A,k} = A^k/(A^3+t))
    #        - S_B = C4(B) (H_{B,-} = B^3/(B^3+t), H_{B,+} = t/(B^3+t), B_{B,k} = B^k/(B^3+t))
    #        Wait: on H_{A,-} and H_{B,-} both <= 0, compare A^3/t^2 vs B^3/t -> use C4(A/B) regularized via u = B*A^2/D_A!
    #        OR EVEN CLEANER: C_3-free! Because v(t^{-2} A^3) == 1 mod 3, v(t^{-1} B^3) == 2 mod 3, v(1) == 0 mod 3:
    #        Just verify the 2-switch identity on F_5 / (t^2*c^9) = t^{-2}*A^3 + t^{-1}*B^3 + 1 using
    #        S_A = C4(A), S_B = C4(B), and S_AB = C4(B / (t*A))? No: u_ab := B/A has v(t^{-1} B^3 / (t^{-2} A^3)) = 1 + 3*(v(B)-v(A))!
    #        Set z_ab := B * H_{A,-} / A = B * B_{A, 2} / t? No: z_ab := B / A has C4(B/A) -> D_ab = B^3 + t*A^3!
    #        Wait: regularized D_ab_reg := t*B^3 + A^3 (on H_{A,-} and H_{B,-}, at least one of A, B != 0; at (0,0) use
    #        u_1 := B*A^2 / D_A -> D_reg := D_A^3 + t*B^3*A^6 = (A^3+t)^3 + t*B^3*A^6 -> NONZERO at (0,0): t^3 != 0!!)!
    #        CHECK THAT!! Put E_ab := D_A^3 / (D_A^3 + t*B^3*A^6) = 1 / (1 + t*u_1^3):
    #        Since v(t*u_1^3) == 1 mod 3, 1 + t*u_1^3 NEVER cancels -> E_ab AND t*u_1^3*E_ab BOTH in R_gamma!
    t4_3r, c4_3r, u4_3r, y4_3r = [rf_poly(mp_var(i, 4), 4, p3) for i in range(4)]
    one4_3 = rf_const(1, 4, p3)
    q1_5 = rf_add(rf_pow(y4_3r, 3, 4, p3), rf_mul(t4_3r, u4_3r, p3), p3)
    c9_t2 = rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(c4_3r, 9, 4, p3), p3)
    f5_rf = rf_add(
        rf_add(rf_pow(q1_5, 3, 4, p3), rf_mul(rf_pow(t4_3r, 4, 4, p3), rf_pow(u4_3r, 6, 4, p3), p3), p3),
        c9_t2,
        p3,
    )
    a5_rf = rf_div(q1_5, rf_pow(c4_3r, 3, 4, p3), p3)
    b5_rf = rf_div(rf_mul(t4_3r, rf_pow(u4_3r, 2, 4, p3), p3), rf_pow(c4_3r, 3, 4, p3), p3)
    ha_m, ha_p, ba = rf_c4_switch(a5_rf, t4_3r, 4, p3)
    hb_m, hb_p, bb = rf_c4_switch(b5_rf, t4_3r, 4, p3)
    # Regularized u_1 = B * B_{A, 2} = B * A^2 / (A^3 + t); E_ab = 1 / (1 + t*u_1^3)
    u1_5 = rf_mul(b5_rf, ba[2], p3)
    e_ab5 = rf_div(one4_3, rf_add(one4_3, rf_mul(t4_3r, rf_pow(u1_5, 3, 4, p3), p3), p3), p3)
    # Verify ZERO basepoints of E_ab5 denominator at (U, Y) = (0, 0)!
    assert mp_eval_var_zero(e_ab5[1], [2, 3]) != {}
    # 3-leaf PoU: W_1 = H_{A,-}^3, W_2 = H_{A,+}^3*H_{B,-}^3, W_3 = H_{A,+}^3*H_{B,+}^3!
    # Leaf 1: N_1 = t^2 * H_{A,-}^3 * B_{A,2}^3 * E_ab5 -> N_1 * (t^{-2} A^3 + t^{-1} B^3 + 1)
    #       = H_{A,-}^3 * (H_{A,-}^3 + t*u_1^3) * E_ab5 + N_1 = H_{A,-}^3 + H_{A,-}^3*(H_{A,-}^3 - 1)*E_ab5 + N_1!
    # Leaf 2: N_2 = t * H_{A,+}^3 * H_{B,-}^3 * B_{B,2}^3 -> N_2 * (t^{-2} A^3 + t^{-1} B^3 + 1)
    #       = H_{A,+}^3 * H_{B,-}^3 * (H_{B,-}^3 + t^2*B_{A,1}^3*B_{B,2}^3 / t?) -> check: H_{A,+}^3 * A^3 / t^2 = t * B_{A,1}^3!
    #       So N_2 * t^{-2} A^3 = t^2 * B_{A,1}^3 * H_{B,-}^3 * B_{B,2}^3 in t^2*R_gamma!
    # Leaf 3: N_3 = H_{A,+}^3 * H_{B,+}^3 -> N_3 * (t^{-2} A^3 + t^{-1} B^3 + 1) = W_3 + t*B_{A,1}^3*H_{B,+}^3 + t^2*H_{A,+}^3*B_{B,1}^3!
    w1_5 = rf_pow(ha_m, 3, 4, p3)
    w2_5 = rf_mul(rf_pow(ha_p, 3, 4, p3), rf_pow(hb_m, 3, 4, p3), p3)
    w3_5 = rf_mul(rf_pow(ha_p, 3, 4, p3), rf_pow(hb_p, 3, 4, p3), p3)
    n1_5 = rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), w1_5, p3), rf_mul(rf_pow(ba[2], 3, 4, p3), e_ab5, p3), p3)
    n2_5 = rf_mul(rf_mul(t4_3r, w2_5, p3), rf_pow(bb[2], 3, 4, p3), p3)
    n3_5 = w3_5
    # Verify ALL 3 leaf identities + assembled single-eq rf_eq!
    e1_5 = rf_add(
        rf_mul(rf_mul(w1_5, rf_sub(rf_pow(ha_m, 3, 4, p3), one4_3, p3), p3), e_ab5, p3),
        n1_5,
        p3,
    )
    e2_5 = rf_add(
        rf_add(
            rf_mul(w2_5, rf_sub(rf_pow(hb_m, 3, 4, p3), one4_3, p3), p3),
            rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(ba[1], 3, 4, p3), p3), rf_mul(rf_pow(hb_m, 3, 4, p3), rf_pow(bb[2], 3, 4, p3), p3), p3),
            p3,
        ),
        n2_5,
        p3,
    )
    e3_5 = rf_add(
        rf_mul(rf_mul(t4_3r, rf_pow(ba[1], 3, 4, p3), p3), rf_pow(hb_p, 3, 4, p3), p3),
        rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(ha_p, 3, 4, p3), p3), rf_pow(bb[1], 3, 4, p3), p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n1_5, f5_rf, p3), c9_t2, p3), rf_add(w1_5, e1_5, p3), p3)
    assert rf_eq(rf_div(rf_mul(n2_5, f5_rf, p3), c9_t2, p3), rf_add(w2_5, e2_5, p3), p3)
    assert rf_eq(rf_div(rf_mul(n3_5, f5_rf, p3), c9_t2, p3), rf_add(w3_5, e3_5, p3), p3)
    assert rf_eq(rf_add(rf_add(w1_5, w2_5, p3), w3_5, p3), one4_3, p3)
    passed = passed + 1

    # --- Check 2G: R30-A2-2 & R30-A2-3 Regressions (Tier-2 4-Case Exhaustive Closure & Z-Discriminant) ---
    # (i) Case (3a) (p || k_win, p \nmid v_0): Rank-2 pointless F_{3a} = Y^9 + t*U^3 + t^2*c^9 closes via
    #     e = 1 (d = 3, Q = Y^3) zero-basepoint switches S_Q = C4(Y^3 / c^3), S_U = C4(U / c^3) + E_{3a} = 1/(1 + t*u_{3a}^3)!
    f3a_rf = rf_add(
        rf_add(rf_pow(y4_3r, 9, 4, p3), rf_mul(t4_3r, rf_pow(u4_3r, 3, 4, p3), p3), p3),
        c9_t2,
        p3,
    )
    a3a_rf = rf_div(rf_pow(y4_3r, 3, 4, p3), rf_pow(c4_3r, 3, 4, p3), p3)
    b3a_rf = rf_div(u4_3r, rf_pow(c4_3r, 3, 4, p3), p3)
    hq_m, hq_p, bq_3a = rf_c4_switch(a3a_rf, t4_3r, 4, p3)
    hu_m, hu_p, bu_3a = rf_c4_switch(b3a_rf, t4_3r, 4, p3)
    u3a = rf_mul(b3a_rf, bq_3a[2], p3)
    e_3a = rf_div(one4_3, rf_add(one4_3, rf_mul(t4_3r, rf_pow(u3a, 3, 4, p3), p3), p3), p3)
    assert mp_eval_var_zero(e_3a[1], [2, 3]) != {}
    w1_3a = rf_pow(hq_m, 3, 4, p3)
    w2_3a = rf_mul(rf_pow(hq_p, 3, 4, p3), rf_pow(hu_m, 3, 4, p3), p3)
    w3_3a = rf_mul(rf_pow(hq_p, 3, 4, p3), rf_pow(hu_p, 3, 4, p3), p3)
    n1_3a = rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), w1_3a, p3), rf_mul(rf_pow(bq_3a[2], 3, 4, p3), e_3a, p3), p3)
    n2_3a = rf_mul(rf_mul(t4_3r, w2_3a, p3), rf_pow(bu_3a[2], 3, 4, p3), p3)
    n3_3a = w3_3a
    e1_3a = rf_add(rf_mul(rf_mul(w1_3a, rf_sub(rf_pow(hq_m, 3, 4, p3), one4_3, p3), p3), e_3a, p3), n1_3a, p3)
    e2_3a = rf_add(
        rf_add(
            rf_mul(w2_3a, rf_sub(rf_pow(hu_m, 3, 4, p3), one4_3, p3), p3),
            rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(bq_3a[1], 3, 4, p3), p3), rf_mul(rf_pow(hu_m, 3, 4, p3), rf_pow(bu_3a[2], 3, 4, p3), p3), p3),
            p3,
        ),
        n2_3a,
        p3,
    )
    e3_3a = rf_add(
        rf_mul(rf_mul(t4_3r, rf_pow(bq_3a[1], 3, 4, p3), p3), rf_pow(hu_p, 3, 4, p3), p3),
        rf_mul(rf_mul(rf_pow(t4_3r, 2, 4, p3), rf_pow(hq_p, 3, 4, p3), p3), rf_pow(bu_3a[1], 3, 4, p3), p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n1_3a, f3a_rf, p3), c9_t2, p3), rf_add(w1_3a, e1_3a, p3), p3)
    assert rf_eq(rf_div(rf_mul(n2_3a, f3a_rf, p3), c9_t2, p3), rf_add(w2_3a, e2_3a, p3), p3)
    assert rf_eq(rf_div(rf_mul(n3_3a, f3a_rf, p3), c9_t2, p3), rf_add(w3_3a, e3_3a, p3), p3)
    assert rf_eq(rf_add(rf_add(w1_3a, w2_3a, p3), w3_3a, p3), one4_3, p3)

    # (ii) Case (4) (p \nmid k_win) Sharp Contrast: F_bad1 live U-Hensel root vs. F_bad4 2-switch 3-leaf rf_eq!
    #      F_bad1 = Y^9 + t*U + t^100: at Y = t, t*U + t^9 + t^100 = 0 -> exact root U = 2*t^8 + 2*t^99 in m!
    f_bad1_u = [{9: 1, 100: 1}, {1: 1}]
    u_bad1, vf_bad1 = ls_hensel_lift_1d(f_bad1_u, {8: 2}, p3, 105)
    assert u_bad1 == {8: 2, 99: 2} and vf_bad1 is None
    #      F_bad4 = Y^9 + t*U^2 + t^6 (100% pointless on O^2; 0 <= v(U) <= 2 has width 3 < 9!):
    #      Closes globally on O^2 via S_Y = C4(Y) and S_U = C4(U / t^2) (ZERO basepoints at (0, 0)!)
    t3_b4, u3_b4, y3_b4 = [rf_poly(mp_var(i, 3), 3, p3) for i in range(3)]
    one3_b4 = rf_const(1, 3, p3)
    t6_b4 = rf_pow(t3_b4, 6, 3, p3)
    f_bad4 = rf_add(rf_add(rf_pow(y3_b4, 9, 3, p3), rf_mul(t3_b4, rf_pow(u3_b4, 2, 3, p3), p3), p3), t6_b4, p3)
    hym_b4, hyp_b4, by_b4 = rf_c4_switch(y3_b4, t3_b4, 3, p3)
    hum_b4, hup_b4, bu_b4 = rf_c4_switch(rf_div(u3_b4, rf_pow(t3_b4, 2, 3, p3), p3), t3_b4, 3, p3)
    assert mp_eval_var_zero(hym_b4[1], [1, 2]) != {} and mp_eval_var_zero(hum_b4[1], [1, 2]) != {}
    w0_b4 = rf_pow(hym_b4, 9, 3, p3)
    win_b4 = rf_pow(hyp_b4, 9, 3, p3)
    w1_b4 = rf_mul(win_b4, rf_pow(hum_b4, 3, 3, p3), p3)
    w2_b4 = rf_mul(win_b4, rf_pow(hup_b4, 3, 3, p3), p3)
    assert rf_eq(rf_add(rf_add(w0_b4, w1_b4, p3), w2_b4, p3), one3_b4, p3)
    n0_b4 = rf_mul(t6_b4, rf_pow(by_b4[2], 9, 3, p3), p3)
    n1_b4 = rf_mul(rf_mul(t3_b4, win_b4, p3), rf_mul(rf_pow(hum_b4, 2, 3, p3), bu_b4[1], p3), p3)
    n2_b4 = w2_b4
    e0_b4 = rf_add(
        rf_mul(rf_mul(t3_b4, rf_pow(u3_b4, 2, 3, p3), p3), rf_pow(by_b4[2], 9, 3, p3), p3),
        n0_b4,
        p3,
    )
    e1_b4 = rf_add(
        n1_b4,
        rf_mul(rf_mul(rf_pow(t3_b4, 4, 3, p3), rf_pow(by_b4[1], 9, 3, p3), p3), rf_mul(rf_pow(hum_b4, 2, 3, p3), bu_b4[1], p3), p3),
        p3,
    )
    e2_b4 = rf_add(
        rf_mul(rf_mul(t3_b4, win_b4, p3), rf_mul(hup_b4, rf_pow(bu_b4[1], 2, 3, p3), p3), p3),
        rf_mul(rf_mul(rf_pow(t3_b4, 3, 3, p3), rf_pow(by_b4[1], 9, 3, p3), p3), rf_pow(hup_b4, 3, 3, p3), p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n0_b4, f_bad4, p3), t6_b4, p3), rf_add(w0_b4, e0_b4, p3), p3)
    assert rf_eq(rf_div(rf_mul(n1_b4, f_bad4, p3), t6_b4, p3), rf_add(w1_b4, e1_b4, p3), p3)
    assert rf_eq(rf_div(rf_mul(n2_b4, f_bad4, p3), t6_b4, p3), rf_add(w2_b4, e2_b4, p3), p3)

    # (iii) Strict drop k_win: 9 -> 7 (non-p jump!) on Y^9 + t^3*U^9 + t^11*U^7 + t^100 & R_Z != 0 on d_Y F_N == 0!
    #       At v(U) = 3: 3 + 27 = 30 < 11 + 21 = 32 (k_win = 9 wins); at v(U) = 5: 11 + 35 = 46 < 3 + 45 = 48 (k_win = 7 wins!)
    assert 3 + 9 * 3 < 11 + 7 * 3 and 11 + 7 * 5 < 3 + 9 * 5
    #       Colliding d_Y == 0 family F_N = (Y^3 + t*X^3 + t^{3N+2})(Y^3 + 2*t*X^3 + t^{3N+2}) at N = 1, 2:
    #       Verify dynamically that d_Y F_N == 0 (Res_Y == 0), while R_Z(X) = Res_Z(G_1, d_Z G_1) = t^2*X^6 != 0!
    t3_r, x3_r, y3_r = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    for n_val in [1, 2]:
        fac_a = mp_add(mp_add(mp_pow(y3_r, 3, 3, p3), mp_mul(t3_r, mp_pow(x3_r, 3, 3, p3), p3), p3), mp_pow(t3_r, 3 * n_val + 2, 3, p3), p3)
        fac_b = mp_add(mp_add(mp_pow(y3_r, 3, 3, p3), mp_scale(mp_mul(t3_r, mp_pow(x3_r, 3, 3, p3), p3), 2, p3), p3), mp_pow(t3_r, 3 * n_val + 2, 3, p3), p3)
        f_coll = mp_mul(fac_a, fac_b, p3)
        assert mp_hs_deriv(f_coll, 2, 1, p3) == {}
        # Build G_1(t, X, Z) directly from F_coll (every Y-exponent divisible by 3!)
        g1_coll = {}
        for (et, ex, ey), cv in f_coll.items():
            qz = int_div_exact(ey, 3)
            g1_coll[(et, ex, qz)] = cv
        rz_coll = mp_sylvester_res(g1_coll, mp_hs_deriv(g1_coll, 2, 1, p3), 2, 2, 1, 3, p3)
        assert rz_coll and mp_gauss_val_t(rz_coll, 0) == 2
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 3: THM 3 & PROP. 3B (ALL-p^e MASTER C4, WILD-ON-WILD TOWERS, LUCAS CASCADE)
# ==============================================================================


def run_suite_3():
    passed = 0
    p2, p3, p5 = 2, 3, 5

    # --- Check 3A: Universal All-p^e All-s All-r Single-C4 Master Identity (5-var Symbolic U, V rf_eq!) ---
    # F = U*Q^{p^e} + sum_{j=1}^{p^e-1} t^{b_j}*c^{p^e-j}*Q^j + t^s*c^{p^e}*V  (with b_j = floor((p^e-j)*s / p^e) + 1)
    # N = t^s*U^{-1}*B_{p-1}^{p^e} + V^{-1}*H_+^{p^e} -> N * F / (t^s*c^{p^e}) == 1 + t*E_{p^e, s} identically!
    # Part (a): Full 5-var (t, c, Q, U, V) with SYMBOLIC units U, V AND ALL intermediate j = 1..p^e-1 LIVE!
    for pv, ev, s_list in [(p2, 2, [1, 2, 3]), (p3, 1, [1, 2]), (p3, 2, [1, 4, 8])]:
        d_pe = int_pow_nonneg(pv, ev)
        t5_r, c5_r, q5_r, u5_r, v5_r = [rf_poly(mp_var(i, 5), 5, pv) for i in range(5)]
        one5 = rf_const(1, 5, pv)
        u_inv = rf_div(one5, u5_r, pv)
        v_inv = rf_div(one5, v5_r, pv)
        z_r = rf_div(q5_r, c5_r, pv)
        hm_r, hp_r, b_r = rf_c4_switch(z_r, t5_r, 5, pv)
        for sv in s_list:
            ts_cd = rf_mul(rf_pow(t5_r, sv, 5, pv), rf_pow(c5_r, d_pe, 5, pv), pv)
            # Build F = U*Q^d + t^s*c^d*V + sum_{j=1}^{d-1} t^{bj_rel}*c^{d-j}*Q^j
            f_pe = rf_add(rf_mul(u5_r, rf_pow(q5_r, d_pe, 5, pv), pv), rf_mul(ts_cd, v5_r, pv), pv)
            n_m = rf_mul(rf_mul(rf_pow(t5_r, sv, 5, pv), u_inv, pv), rf_pow(b_r[pv - 1], d_pe, 5, pv), pv)
            n_p = rf_mul(v_inv, rf_pow(hp_r, d_pe, 5, pv), pv)
            n_tot = rf_add(n_m, n_p, pv)
            # Explicit t*R_gamma error: t^s*U^{-1}*V*B_{p-1}^d + t^{d-s}*V^{-1}*U*B_1^d + intermediate terms
            e_pe = rf_add(
                rf_mul(rf_mul(rf_pow(t5_r, sv, 5, pv), rf_mul(u_inv, v5_r, pv), pv), rf_pow(b_r[pv - 1], d_pe, 5, pv), pv),
                rf_mul(rf_mul(rf_pow(t5_r, d_pe - sv, 5, pv), rf_mul(v_inv, u5_r, pv), pv), rf_pow(b_r[1], d_pe, 5, pv), pv),
                pv,
            )
            j = 1
            while j < d_pe:
                q_bj, _ = int_divmod_nonneg((d_pe - j) * sv, d_pe)
                bj_rel = q_bj + 1  # b_j - (d - j)*m = q_bj + 1 >= 1
                delta_j = bj_rel - sv  # exponent of t in t^{delta_j} * z^j
                assert delta_j + sv == bj_rel and bj_rel >= 1
                assert delta_j + j >= 1
                term_j = rf_mul(rf_pow(t5_r, bj_rel, 5, pv), rf_mul(rf_pow(c5_r, d_pe - j, 5, pv), rf_pow(q5_r, j, 5, pv), pv), pv)
                f_pe = rf_add(f_pe, term_j, pv)
                # From N_m: t^{bj_rel} * U^{-1} * H_-^j * B_{p-1}^{d-j}
                em_j = rf_mul(rf_mul(rf_pow(t5_r, bj_rel, 5, pv), u_inv, pv), rf_mul(rf_pow(hm_r, j, 5, pv), rf_pow(b_r[pv - 1], d_pe - j, 5, pv), pv), pv)
                # From N_p: t^{delta_j + j} * V^{-1} * H_+^{d-j} * B_1^j (since (H_+ * z)^j = t^j * B_1^j!)
                ep_j = rf_mul(rf_mul(rf_pow(t5_r, delta_j + j, 5, pv), v_inv, pv), rf_mul(rf_pow(hp_r, d_pe - j, 5, pv), rf_pow(b_r[1], j, 5, pv), pv), pv)
                e_pe = rf_add(e_pe, rf_add(em_j, ep_j, pv), pv)
                j = j + 1
            assert rf_eq(rf_div(rf_mul(n_tot, f_pe, pv), ts_cd, pv), rf_add(one5, e_pe, pv), pv)

    # Part (b): Nonlinear quadratic tube Q_2 = Y^2 - X^2 + t at d = 2p (p=3, d=6 & p=5, d=10)!
    for pv, sv in [(p3, 1), (p3, 2), (p5, 1), (p5, 3)]:
        t4_r, c4_r, x4_r, y4_r = [rf_poly(mp_var(i, 4), 4, pv) for i in range(4)]
        one4 = rf_const(1, 4, pv)
        q2_r = rf_add(rf_sub(rf_pow(y4_r, 2, 4, pv), rf_pow(x4_r, 2, 4, pv), pv), t4_r, pv)
        ts_cp = rf_mul(rf_pow(t4_r, sv, 4, pv), rf_pow(c4_r, pv, 4, pv), pv)
        f_q2p = rf_add(rf_pow(q2_r, pv, 4, pv), ts_cp, pv)
        _, hp_q, b_q = rf_c4_switch(rf_div(q2_r, c4_r, pv), t4_r, 4, pv)
        n_q = rf_add(rf_mul(rf_pow(t4_r, sv, 4, pv), rf_pow(b_q[pv - 1], pv, 4, pv), pv), rf_pow(hp_q, pv, 4, pv), pv)
        e_q = rf_add(
            rf_mul(rf_pow(t4_r, sv, 4, pv), rf_pow(b_q[pv - 1], pv, 4, pv), pv),
            rf_mul(rf_pow(t4_r, pv - sv, 4, pv), rf_pow(b_q[1], pv, 4, pv), pv),
            pv,
        )
        assert rf_eq(rf_div(rf_mul(n_q, f_q2p, pv), ts_cp, pv), rf_add(one4, e_q, pv), pv)
    passed = passed + 1

    # --- Check 3B: Universal 6-var (t, C_fl, H, S, A_H, A_S) Zero-Basepoint Wild-on-Wild Cubic Master rf_eq ---
    # F_mc3 = H^3*(1 + A_H) + S*H^2 + 2*S^2*H + S^3*(1 + A_S) + t*C_fl^3 over F_3!
    # Verifies ALL 3 leaves (ZERO C2 on Leaf 2!), W_1 + W_2 + W_3 == 1, and ZERO basepoints at H = S = 0!
    nv6 = 6
    t6, cf6, h6, s6 = mp_var(0, nv6), mp_var(1, nv6), mp_var(2, nv6), mp_var(3, nv6)
    t6_r, cf6_r, h6_r, s6_r, ah6_r, as6_r = [rf_poly(mp_var(i, nv6), nv6, p3) for i in range(nv6)]
    one6 = rf_const(1, nv6, p3)
    t_cf3 = rf_mul(t6_r, rf_pow(cf6_r, 3, nv6, p3), p3)
    f_mc3 = rf_add(
        rf_add(
            rf_mul(rf_pow(h6_r, 3, nv6, p3), rf_add(one6, ah6_r, p3), p3),
            rf_add(
                rf_mul(s6_r, rf_pow(h6_r, 2, nv6, p3), p3),
                rf_scale(rf_mul(rf_pow(s6_r, 2, nv6, p3), h6_r, p3), 2, p3),
                p3,
            ),
            p3,
        ),
        rf_add(rf_mul(rf_pow(s6_r, 3, nv6, p3), rf_add(one6, as6_r, p3), p3), t_cf3, p3),
        p3,
    )
    d1_6 = mp_add(mp_pow(h6, 3, nv6, p3), mp_mul(t6, mp_pow(cf6, 3, nv6, p3), p3), p3)
    d2_6 = mp_add(mp_pow(s6, 3, nv6, p3), mp_mul(t6, mp_pow(cf6, 3, nv6, p3), p3), p3)
    u1_num6 = mp_mul(s6, mp_pow(h6, 2, nv6, p3), p3)
    k1_6 = mp_add(
        mp_add(mp_pow(d1_6, 3, nv6, p3), mp_mul(u1_num6, mp_pow(d1_6, 2, nv6, p3), p3), p3),
        mp_add(mp_scale(mp_mul(mp_pow(u1_num6, 2, nv6, p3), d1_6, p3), 2, p3), mp_pow(u1_num6, 3, nv6, p3), p3),
        p3,
    )
    # ZERO 0/0 basepoints at H = S = 0!
    assert mp_eval_var_zero(d1_6, [2, 3]) == mp_mul(t6, mp_pow(cf6, 3, nv6, p3), p3)
    assert mp_eval_var_zero(d2_6, [2, 3]) == mp_mul(t6, mp_pow(cf6, 3, nv6, p3), p3)
    assert mp_eval_var_zero(k1_6, [2, 3]) == mp_mul(mp_pow(t6, 3, nv6, p3), mp_pow(cf6, 9, nv6, p3), p3)
    h1m_6 = (mp_pow(h6, 3, nv6, p3), d1_6)
    h1p_6 = (mp_mul(t6, mp_pow(cf6, 3, nv6, p3), p3), d1_6)
    b1_1_6 = (mp_mul(h6, mp_pow(cf6, 2, nv6, p3), p3), d1_6)
    b1_2_6 = (mp_mul(mp_pow(h6, 2, nv6, p3), cf6, p3), d1_6)
    h2m_6 = (mp_pow(s6, 3, nv6, p3), d2_6)
    h2p_6 = (mp_mul(t6, mp_pow(cf6, 3, nv6, p3), p3), d2_6)
    b2_1_6 = (mp_mul(s6, mp_pow(cf6, 2, nv6, p3), p3), d2_6)
    b2_2_6 = (mp_mul(mp_pow(s6, 2, nv6, p3), cf6, p3), d2_6)
    e1_6 = (mp_pow(d1_6, 3, nv6, p3), k1_6)
    u1_e1_6 = (mp_mul(u1_num6, mp_pow(d1_6, 2, nv6, p3), p3), k1_6)
    u1sq_e1_6 = (mp_mul(mp_pow(u1_num6, 2, nv6, p3), d1_6, p3), k1_6)
    u1cu_e1_6 = (mp_pow(u1_num6, 3, nv6, p3), k1_6)
    w1_6 = rf_pow(h1m_6, 3, nv6, p3)
    w2_6 = rf_mul(rf_pow(h1p_6, 3, nv6, p3), rf_pow(h2m_6, 3, nv6, p3), p3)
    w3_6 = rf_mul(rf_pow(h1p_6, 3, nv6, p3), rf_pow(h2p_6, 3, nv6, p3), p3)
    assert rf_eq(rf_add(rf_add(w1_6, w2_6, p3), w3_6, p3), one6, p3)
    # Leaf 1: N_1 = t * W_1 * B1[2]^3 * E_1
    n1_6 = rf_mul(rf_mul(t6_r, w1_6, p3), rf_mul(rf_pow(b1_2_6, 3, nv6, p3), e1_6, p3), p3)
    # Recoil: W_1*(H1-^3 - 1) = -t*H1-^2*B1[2]*B1[1]*(1 + H1- + H1-^2), etc.
    w1_m_h1p = rf_scale(rf_mul(rf_mul(t6_r, rf_pow(h1m_6, 2, nv6, p3), p3), rf_mul(b1_2_6, b1_1_6, p3), p3), p3 - 1, p3)
    g1_3 = rf_add(rf_add(one6, h1m_6, p3), rf_pow(h1m_6, 2, nv6, p3), p3)
    g1_2 = rf_add(one6, h1m_6, p3)
    e1_6_rec = rf_mul(
        w1_m_h1p,
        rf_add(rf_add(rf_mul(g1_3, e1_6, p3), rf_mul(g1_2, u1_e1_6, p3), p3), rf_scale(u1sq_e1_6, 2, p3), p3),
        p3,
    )
    e1_6_tot = rf_add(
        rf_add(e1_6_rec, n1_6, p3),
        rf_add(
            rf_mul(rf_mul(w1_6, rf_mul(rf_pow(h1m_6, 3, nv6, p3), e1_6, p3), p3), ah6_r, p3),
            rf_mul(rf_mul(w1_6, u1cu_e1_6, p3), as6_r, p3),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n1_6, f_mc3, p3), t_cf3, p3), rf_add(w1_6, e1_6_tot, p3), p3)
    # Leaf 2: N_2 = t * W_2 * B2[2]^3 (ZERO C2!)
    # Explicit t-factored recoil: W_2*(H2-^3 - 1) = -t * H1+^3 * H2-^2 * B2[2]*B2[1]*(1 + H2- + H2-^2) in t*R_gamma!
    n2_6 = rf_mul(rf_mul(t6_r, w2_6, p3), rf_pow(b2_2_6, 3, nv6, p3), p3)
    w2_rec = rf_scale(
        rf_mul(
            rf_mul(t6_r, rf_mul(rf_pow(h1p_6, 3, nv6, p3), rf_pow(h2m_6, 2, nv6, p3), p3), p3),
            rf_mul(rf_mul(b2_2_6, b2_1_6, p3), rf_add(rf_add(one6, h2m_6, p3), rf_pow(h2m_6, 2, nv6, p3), p3), p3),
            p3,
        ),
        p3 - 1,
        p3,
    )
    assert rf_eq(w2_rec, rf_mul(w2_6, rf_sub(rf_pow(h2m_6, 3, nv6, p3), one6, p3), p3), p3)
    e2_6_tot = rf_add(
        rf_add(
            w2_rec,
            rf_add(
                rf_mul(rf_mul(rf_pow(t6_r, 3, nv6, p3), rf_mul(rf_pow(h2m_6, 3, nv6, p3), rf_mul(rf_pow(b1_1_6, 3, nv6, p3), rf_pow(b2_2_6, 3, nv6, p3), p3), p3), p3), rf_add(one6, ah6_r, p3), p3),
                rf_add(
                    rf_mul(rf_pow(t6_r, 2, nv6, p3), rf_mul(rf_mul(h1p_6, rf_pow(h2m_6, 4, nv6, p3), p3), rf_mul(rf_pow(b1_1_6, 2, nv6, p3), rf_pow(b2_2_6, 2, nv6, p3), p3), p3), p3),
                    rf_scale(rf_mul(t6_r, rf_mul(rf_mul(rf_pow(h1p_6, 2, nv6, p3), rf_pow(h2m_6, 5, nv6, p3), p3), rf_mul(b1_1_6, b2_2_6, p3), p3), p3), 2, p3),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        rf_add(rf_mul(rf_mul(w2_6, rf_pow(h2m_6, 3, nv6, p3), p3), as6_r, p3), n2_6, p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n2_6, f_mc3, p3), t_cf3, p3), rf_add(w2_6, e2_6_tot, p3), p3)
    # Leaf 3: N_3 = W_3
    n3_6 = w3_6
    e3_6_tot = rf_mul(
        rf_pow(t6_r, 2, nv6, p3),
        rf_add(
            rf_add(
                rf_mul(rf_mul(rf_pow(b1_1_6, 3, nv6, p3), rf_pow(h2p_6, 3, nv6, p3), p3), rf_add(one6, ah6_r, p3), p3),
                rf_mul(rf_mul(rf_pow(b1_1_6, 2, nv6, p3), h1p_6, p3), rf_mul(b2_1_6, rf_pow(h2p_6, 2, nv6, p3), p3), p3),
                p3,
            ),
            rf_add(
                rf_scale(rf_mul(rf_mul(b1_1_6, rf_pow(h1p_6, 2, nv6, p3), p3), rf_mul(rf_pow(b2_1_6, 2, nv6, p3), h2p_6, p3), p3), 2, p3),
                rf_mul(rf_mul(rf_pow(h1p_6, 3, nv6, p3), rf_pow(b2_1_6, 3, nv6, p3), p3), rf_add(one6, as6_r, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n3_6, f_mc3, p3), t_cf3, p3), rf_add(w3_6, e3_6_tot, p3), p3)
    passed = passed + 1

    # --- Check 3C: Wild-on-Wild S_5-on-Quadratic Composition (p=5, deg_Y=10=2p, ZERO Root Extraction!) ---
    # F = Phi_{P_5}(Q_2, c) = Q_2^5 + 4*c^4*Q_2 + 2*c^5 where Q_2 = Y^2 - X^2 + t, P_5(W) = W^5 + 4*W + 2 (DDF=[5]!)
    assert up_ddf_degrees([2, 4, 0, 0, 0, 1], p5) == [5]
    t4_5r, c4_5r, x4_5r, y4_5r = [rf_poly(mp_var(i, 4), 4, p5) for i in range(4)]
    q2_5 = rf_add(rf_sub(rf_pow(y4_5r, 2, 4, p5), rf_pow(x4_5r, 2, 4, p5), p5), t4_5r, p5)
    f_s5_q2 = rf_add(
        rf_add(rf_pow(q2_5, 5, 4, p5), rf_scale(rf_mul(rf_pow(c4_5r, 4, 4, p5), q2_5, p5), 4, p5), p5),
        rf_scale(rf_pow(c4_5r, 5, 4, p5), 2, p5),
        p5,
    )
    # Regularized C2(Q_2 / c) directly closes c^5 / F_s5_q2 in ONE global rational unit E_5 = 1/(w^5 + 4*w + 2)!
    w_q2 = rf_div(q2_5, c4_5r, p5)
    e5_q2 = rf_div(
        rf_const(1, 4, p5),
        rf_add(rf_add(rf_pow(w_q2, 5, 4, p5), rf_scale(w_q2, 4, p5), p5), rf_const(2, 4, p5), p5),
        p5,
    )
    assert rf_eq(rf_div(rf_mul(e5_q2, f_s5_q2, p5), rf_pow(c4_5r, 5, 4, p5), p5), rf_const(1, 4, p5), p5)
    # Confirm ZERO basepoint of E_5 denominator at (X, Y) = (0, 0): Q_2(0,0)=t -> t^5 + 4*t*c^4 + 2*c^5 != 0!
    assert mp_eval_var_zero(e5_q2[1], [2, 3]) != {}
    passed = passed + 1

    # --- Check 3D: Zero-Krull Lucas Top-Down Order (Lemma 2.3) + Exact r=0 Linear Shifts ---
    # Compute N_{p,e} ordered by decreasing (s_p(J), J) dynamically and verify pure-additive D_W^{(J - p^r)}!
    for pv, ev, exp_cnt in [(p2, 2, 1), (p2, 3, 4), (p3, 2, 6), (p5, 2, 22)]:
        d_pe = int_pow_nonneg(pv, ev)
        non_pw = [j for j in range(1, d_pe) if base_p_digit_sum(j, pv) >= 2]
        non_pw.sort(key=lambda j: (-base_p_digit_sum(j, pv), -j))
        assert len(non_pw) == exp_cnt
        seen = set()
        for j_idx in non_pw:
            r_j = vp_int(j_idx, pv)
            pr_j = int_pow_nonneg(pv, r_j)
            k_j = j_idx - pr_j
            # Check EVERY m in [k_j..d_pe-1] with C(m, k_j) != 0 mod p is EITHER in seen OR in {k_j} U {k_j + p^t : 0 <= t <= r_j}!
            allowed = {k_j}
            t_i = 0
            while t_i <= r_j:
                allowed.add(k_j + int_pow_nonneg(pv, t_i))
                t_i = t_i + 1
            m_i = k_j
            while m_i < d_pe:
                if fp_binom(m_i, k_j, pv) != 0:
                    assert (m_i in seen) or (m_i in allowed)
                m_i = m_i + 1
            seen.add(j_idx)
    # Verify exact r = 0 rational linear shift at (p=2, d=4, J=3, K=2): D_Y^{(2)}(F) = c_3*Y + c_2 = 0!
    # On F_nadd = Y^4 + t^3*Y^3 + t^6*X*Y^2 + t^8*Y + t^11, shift Y = U - c_2/c_3 = U + t^3*X in K*(X) kills c_2!
    t3_2, x3_2, y3_2 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_luc2 = mp_add(
        mp_add(mp_pow(y3_2, 4, 3, p2), mp_mul(mp_pow(t3_2, 3, 3, p2), mp_pow(y3_2, 3, 3, p2), p2), p2),
        mp_add(
            mp_mul(mp_pow(t3_2, 6, 3, p2), mp_mul(x3_2, mp_pow(y3_2, 2, 3, p2), p2), p2),
            mp_add(mp_mul(mp_pow(t3_2, 8, 3, p2), y3_2, p2), mp_pow(t3_2, 11, 3, p2), p2),
            p2,
        ),
        p2,
    )
    # Shift Y = U + t^3*X (since c_2/c_3 = t^3*X):
    f_luc2_sh = mp_shift_var(f_luc2, 2, mp_mul(mp_pow(t3_2, 3, 3, p2), x3_2, p2), 3, p2)
    assert mp_coeff_var(f_luc2_sh, 2, 2) == {}  # c_2 identically killed by exact Lucas r=0 shift!
    passed = passed + 1

    # --- Check 3E: Prop. 3b(1) Char-2 Witt Length-2 Tower Doubling vs. Sheet-Separated C4(Y/t) Cure ---
    # (i) Char-2 ASW length-2 tower: Y_0^2 + Y_0 = A, Y_1^2 + Y_1 = A*Y_0 + B
    #     Eliminating Y_0 = (Y_1^2 + Y_1 + B)/A gives monic deg-4 polynomial:
    #     (Y_1^2 + Y_1 + B)^2 + A*(Y_1^2 + Y_1 + B) + A^3 = Y_1^4 + (1 + A)*Y_1^2 + A*Y_1 + (B^2 + A*B + A^3)!
    #     Verify symbolically in F_2[A, B, Y_1] that it has deg_Y = 4, Y^3-coeff 0, and non-AS Y^2-coeff 1 + A!
    a3_2, b3_2, y1_2 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    w_lin = mp_add(mp_add(mp_pow(y1_2, 2, 3, p2), y1_2, p2), b3_2, p2)
    f_witt4 = mp_add(mp_add(mp_pow(w_lin, 2, 3, p2), mp_mul(a3_2, w_lin, p2), p2), mp_pow(a3_2, 3, 3, p2), p2)
    assert mp_coeff_var(f_witt4, 2, 4) == mp_const(1, 3, p2)
    assert mp_coeff_var(f_witt4, 2, 3) == {}
    assert mp_coeff_var(f_witt4, 2, 2) == mp_add(mp_const(1, 3, p2), a3_2, p2)
    assert mp_coeff_var(f_witt4, 2, 1) == a3_2
    # (ii) Sheet-separated char-2 quartic F_split = (Y^2 + t*Y + t^3*X)^2 + c^2*t*Y + c^2*t^3 (two sheets v(Y)=1 vs v(Y)>=2!):
    #      Verify on v(Y) >= 2 (Root 1): Y = t^2*W -> Q^2 + c^2*t^3*(1 + W); on v(Y) = 1 (Root 2): Q' = Q + c*t ->
    #      F_split = (Q + c*t)^2 + c^2*t*(Y + t) + c^2*t^3 (exact symbolic identity in F_2[t, c, X, Y]!)
    t4_2, c4_2, x4_2, y4_2 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    q_sp = mp_add(mp_add(mp_pow(y4_2, 2, 4, p2), mp_mul(t4_2, y4_2, p2), p2), mp_mul(mp_pow(t4_2, 3, 4, p2), x4_2, p2), p2)
    f_sp = mp_add(
        mp_pow(q_sp, 2, 4, p2),
        mp_add(mp_mul(mp_mul(mp_pow(c4_2, 2, 4, p2), t4_2, p2), y4_2, p2), mp_mul(mp_pow(c4_2, 2, 4, p2), mp_pow(t4_2, 3, 4, p2), p2), p2),
        p2,
    )
    q_sp_sh = mp_add(q_sp, mp_mul(c4_2, t4_2, p2), p2)
    rhs_sp = mp_add(
        mp_pow(q_sp_sh, 2, 4, p2),
        mp_add(
            mp_mul(mp_mul(mp_pow(c4_2, 2, 4, p2), t4_2, p2), mp_add(y4_2, t4_2, p2), p2),
            mp_mul(mp_pow(c4_2, 2, 4, p2), mp_pow(t4_2, 3, 4, p2), p2),
            p2,
        ),
        p2,
    )
    assert f_sp == rhs_sp
    passed = passed + 1

    # --- Check 3F: Prop. 3b(2) Sharp Char-3 d = 9 Wild r = 1 Index J = 6 Non-Rational Coupling ---
    # For F = Y^9 + c_6*Y^6 + c_4*Y^4 + c_3*Y^3 + c_0 over F_3[c_6, c_4, c_3, c_0, Y]:
    # Verify dynamically via mp_hs_deriv that D_Y^(3)(F) = 2*c_6*Y^3 + c_4*Y + c_3 (pure wild additive deg 3 = p,
    # non-rational in K*(X) when c_4, c_3 != 0, contrasting with r=0 linear shifts!)
    c6_v, c4_v, c3_v, c0_v, y5_v = [mp_var(i, 5) for i in range(5)]
    f_j6 = mp_add(
        mp_add(mp_pow(y5_v, 9, 5, p3), mp_mul(c6_v, mp_pow(y5_v, 6, 5, p3), p3), p3),
        mp_add(mp_mul(c4_v, mp_pow(y5_v, 4, 5, p3), p3), mp_add(mp_mul(c3_v, mp_pow(y5_v, 3, 5, p3), p3), c0_v, p3), p3),
        p3,
    )
    d3_f_j6 = mp_hs_deriv(f_j6, 4, 3, p3)
    exp_d3 = mp_add(
        mp_scale(mp_mul(c6_v, mp_pow(y5_v, 3, 5, p3), p3), 2, p3),
        mp_add(mp_mul(c4_v, y5_v, p3), c3_v, p3),
        p3,
    )
    assert d3_f_j6 == exp_d3
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 4: VERBATIM BLIND FORMAL-RANK-3 ZERO-BASEPOINT KNOCKOUT OF BOSS-R30-A2
# ==============================================================================


def build_boss_r30_a2_formal(p3):
    """
    Verbatim #588 BOSS-R30-A2 in 5 independent formal Rank-3 variables (t, ck, d, X, Y)
    over F_3, with cm = t^3*ck^2*d, C_fl = cm^3 = t^9*ck^6*d^3 (specializing to ck=t^k,
    d=t^{m-2k-3} for ALL k >= 1, m >= 2k + 3 AND arbitrary Rank-2/Rank-3 valuations!):
      H = Y^3 + t*ck*X*Y^2 + 2*ck^2*X^2*Y + t*ck^3*X^4,   S = t^2*ck^3*X^2,
      F = H^3 + S*H^2 + 2*S^2*H + S^3 + t^7*ck^4*X^7*Y^8 + t*C_fl^3.
    """
    nv = 5
    t, ck, d, x, y = [mp_var(i, nv) for i in range(nv)]
    h_p = mp_add(
        mp_add(mp_pow(y, 3, nv, p3), mp_mul(mp_mul(t, ck, p3), mp_mul(x, mp_pow(y, 2, nv, p3), p3), p3), p3),
        mp_add(
            mp_scale(mp_mul(mp_pow(ck, 2, nv, p3), mp_mul(mp_pow(x, 2, nv, p3), y, p3), p3), 2, p3),
            mp_mul(mp_mul(t, mp_pow(ck, 3, nv, p3), p3), mp_pow(x, 4, nv, p3), p3),
            p3,
        ),
        p3,
    )
    s_p = mp_mul(mp_mul(mp_pow(t, 2, nv, p3), mp_pow(ck, 3, nv, p3), p3), mp_pow(x, 2, nv, p3), p3)
    cfl_p = mp_mul(mp_pow(t, 9, nv, p3), mp_mul(mp_pow(ck, 6, nv, p3), mp_pow(d, 3, nv, p3), p3), p3)
    p_top = mp_mul(mp_mul(mp_pow(t, 7, nv, p3), mp_pow(ck, 4, nv, p3), p3), mp_mul(mp_pow(x, 7, nv, p3), mp_pow(y, 8, nv, p3), p3), p3)
    phi_c3 = mp_add(
        mp_add(mp_pow(h_p, 3, nv, p3), mp_mul(s_p, mp_pow(h_p, 2, nv, p3), p3), p3),
        mp_add(mp_scale(mp_mul(mp_pow(s_p, 2, nv, p3), h_p, p3), 2, p3), mp_pow(s_p, 3, nv, p3), p3),
        p3,
    )
    t_cfl3 = mp_mul(t, mp_pow(cfl_p, 3, nv, p3), p3)
    f_p = mp_add(mp_add(phi_c3, p_top, p3), t_cfl3, p3)
    return f_p, h_p, s_p, cfl_p, p_top, t_cfl3


def build_boss_r30_a2_concrete(k_val, m_val, p3):
    """Build exact raw expanded F_{k, m}^{30A2}(t, X, Y) in 3 vars (t, X, Y) over F_3."""
    f_5, _, _, _, _, _ = build_boss_r30_a2_formal(p3)
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    ck_3 = mp_pow(t3, k_val, 3, p3)
    d_3 = mp_pow(t3, m_val - 2 * k_val - 3, 3, p3)
    return mp_subst_poly(f_5, [t3, ck_3, d_3, x3, y3], 3, p3)


def verify_boss_r30_a2_formal_rank3_leaves(p3):
    """
    Full 5-variable (t, ck, d, X, Y) formal-Rank-3 zero-basepoint verification of ALL 4
    active leaves (0 empty leaves!) of our BOSS-R30-A2 certificate:
      Switches: S_Y = C4(t*Y/ck), S_1 = C4(H/C_fl), S_2 = C4(S/C_fl)
      PoU: W_0 = H_{Y,-}^9, W_1 = H_{Y,+}^9*H_{1,-}^3, W_2 = H_{Y,+}^9*H_{1,+}^3*H_{2,-}^3, W_3 = H_{Y,+}^9*H_{1,+}^3*H_{2,+}^3!
    Verifies exact 5-var symbolic rf_eq for EVERY leaf AND ZERO 0/0 basepoints at (X, Y) = (0, 0)!
    """
    nv = 5
    f_p, h_p, s_p, cfl_p, p_top, t_cfl3_p = build_boss_r30_a2_formal(p3)
    t = mp_var(0, nv)
    ck = mp_var(1, nv)
    x = mp_var(3, nv)
    y = mp_var(4, nv)
    t_r, ck_r, d_r, x_r, y_r = [rf_poly(mp_var(i, nv), nv, p3) for i in range(nv)]
    one = rf_const(1, nv, p3)
    f_r = rf_poly(f_p, nv, p3)
    t_cfl3_r = rf_poly(t_cfl3_p, nv, p3)
    p_top_r = rf_poly(p_top, nv, p3)
    s_r = rf_poly(s_p, nv, p3)
    h_r = rf_poly(h_p, nv, p3)

    # Switch S_Y = C4(t*Y / ck): cancelled denominator D_Y = t^2*Y^3 + ck^3 (nonzero at (0,0)!)
    dy_p = mp_add(mp_mul(mp_pow(t, 2, nv, p3), mp_pow(y, 3, nv, p3), p3), mp_pow(ck, 3, nv, p3), p3)
    d1_p = mp_add(mp_pow(h_p, 3, nv, p3), t_cfl3_p, p3)
    d2_p = mp_add(mp_pow(s_p, 3, nv, p3), t_cfl3_p, p3)
    u1_num = mp_mul(s_p, mp_pow(h_p, 2, nv, p3), p3)
    k1_p = mp_add(
        mp_add(mp_pow(d1_p, 3, nv, p3), mp_mul(u1_num, mp_pow(d1_p, 2, nv, p3), p3), p3),
        mp_add(mp_scale(mp_mul(mp_pow(u1_num, 2, nv, p3), d1_p, p3), 2, p3), mp_pow(u1_num, 3, nv, p3), p3),
        p3,
    )
    # Verify ZERO 0/0 basepoints at (X, Y) = (0, 0) for D_Y, D_1, D_2, AND K_1!
    assert mp_eval_var_zero(dy_p, [3, 4]) == mp_pow(ck, 3, nv, p3)
    assert mp_eval_var_zero(d1_p, [3, 4]) == t_cfl3_p
    assert mp_eval_var_zero(d2_p, [3, 4]) == t_cfl3_p
    assert mp_eval_var_zero(k1_p, [3, 4]) == mp_pow(t_cfl3_p, 3, nv, p3)

    hym = (mp_mul(mp_pow(t, 2, nv, p3), mp_pow(y, 3, nv, p3), p3), dy_p)
    hyp = (mp_pow(ck, 3, nv, p3), dy_p)
    by1 = (mp_mul(y, mp_pow(ck, 2, nv, p3), p3), dy_p)
    by2 = (mp_mul(t, mp_mul(mp_pow(y, 2, nv, p3), ck, p3), p3), dy_p)

    h1m = (mp_pow(h_p, 3, nv, p3), d1_p)
    h1p = (t_cfl3_p, d1_p)
    b1_1 = (mp_mul(h_p, mp_pow(cfl_p, 2, nv, p3), p3), d1_p)
    b1_2 = (mp_mul(mp_pow(h_p, 2, nv, p3), cfl_p, p3), d1_p)

    h2m = (mp_pow(s_p, 3, nv, p3), d2_p)
    h2p = (t_cfl3_p, d2_p)
    b2_1 = (mp_mul(s_p, mp_pow(cfl_p, 2, nv, p3), p3), d2_p)
    b2_2 = (mp_mul(mp_pow(s_p, 2, nv, p3), cfl_p, p3), d2_p)

    # Exact 4-leaf PoU: W_0 + W_1 + W_2 + W_3 == 1!
    w0 = rf_pow(hym, 9, nv, p3)
    w_in = rf_pow(hyp, 9, nv, p3)
    w1 = rf_mul(w_in, rf_pow(h1m, 3, nv, p3), p3)
    w2 = rf_mul(w_in, rf_mul(rf_pow(h1p, 3, nv, p3), rf_pow(h2m, 3, nv, p3), p3), p3)
    w3 = rf_mul(w_in, rf_mul(rf_pow(h1p, 3, nv, p3), rf_pow(h2p, 3, nv, p3), p3), p3)
    assert rf_eq(rf_add(w0, w_in, p3), one, p3)
    assert rf_eq(rf_add(rf_add(w0, w1, p3), rf_add(w2, w3, p3), p3), one, p3)

    # --- Leaf 0 (Outer Y^9-shell: v(Y) <= k - 1) exact 5-var rf_eq ---
    # N_0 = t^37 * ck^9 * d^9 * B_{Y,2}^9 (confirm N_0 / (t*C_fl^3) == H_{Y,-}^9 / Y^9!)
    n0 = rf_mul(rf_mul(rf_pow(t_r, 37, nv, p3), rf_mul(rf_pow(ck_r, 9, nv, p3), rf_pow(d_r, 9, nv, p3), p3), p3), rf_pow(by2, 9, nv, p3), p3)
    assert rf_eq(rf_div(n0, t_cfl3_r, p3), rf_div(w0, rf_pow(y_r, 9, nv, p3), p3), p3)
    # Build explicit t^5*R_gamma error e_0 directly from primitives!
    # H_{Y,-}^3 * (H/Y^3 - 1) = t^2*X*H_{Y,-}^2*B_{Y,2} + 2*t^2*X^2*H_{Y,-}*B_{Y,2}^2 + t^4*X^4*B_{Y,2}^3
    d_h0 = rf_add(
        rf_add(
            rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), x_r, p3), rf_mul(rf_pow(hym, 2, nv, p3), by2, p3), p3),
            rf_scale(rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), rf_pow(x_r, 2, nv, p3), p3), rf_mul(hym, rf_pow(by2, 2, nv, p3), p3), p3), 2, p3),
            p3,
        ),
        rf_mul(rf_mul(rf_pow(t_r, 4, nv, p3), rf_pow(x_r, 4, nv, p3), p3), rf_pow(by2, 3, nv, p3), p3),
        p3,
    )
    h3_y3 = rf_add(rf_pow(hym, 3, nv, p3), d_h0, p3)  # == H_{Y,-}^3 * H / Y^3
    s3_y3 = rf_mul(rf_mul(rf_pow(t_r, 5, nv, p3), rf_pow(x_r, 2, nv, p3), p3), rf_pow(by2, 3, nv, p3), p3)  # == H_{Y,-}^3 * S / Y^3
    assert rf_eq(h3_y3, rf_div(rf_mul(rf_pow(hym, 3, nv, p3), h_r, p3), rf_pow(y_r, 3, nv, p3), p3), p3)
    assert rf_eq(s3_y3, rf_div(rf_mul(rf_pow(hym, 3, nv, p3), s_r, p3), rf_pow(y_r, 3, nv, p3), p3), p3)
    e0_top = rf_mul(rf_mul(rf_pow(t_r, 8, nv, p3), rf_mul(rf_pow(ck_r, 3, nv, p3), rf_pow(x_r, 7, nv, p3), p3), p3), rf_mul(rf_pow(hym, 8, nv, p3), by2, p3), p3)
    assert rf_eq(e0_top, rf_div(rf_mul(w0, p_top_r, p3), rf_pow(y_r, 9, nv, p3), p3), p3)
    # Note (H_{Y,-}^3 + d_h0)^3 = W_0 + d_h0^3 in char 3!
    e0 = rf_add(
        rf_add(
            rf_pow(d_h0, 3, nv, p3),
            rf_add(
                rf_mul(s3_y3, rf_pow(h3_y3, 2, nv, p3), p3),
                rf_add(rf_scale(rf_mul(rf_pow(s3_y3, 2, nv, p3), h3_y3, p3), 2, p3), rf_pow(s3_y3, 3, nv, p3), p3),
                p3,
            ),
            p3,
        ),
        rf_add(e0_top, n0, p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n0, f_r, p3), t_cfl3_r, p3), rf_add(w0, e0, p3), p3)

    # --- Exact Pullback of P_top / S^3 on W_in = H_{Y,+}^9 + Direct 5-var Certification of ALL THREE Inner Leaves ---
    # Verify exact 5-var rf_eq: W_in * (P_top / S^3) == t * ck^3 * X * H_{Y,+} * B_{Y,1}^8 in t*ck^3*R_gamma!
    w_in_as = rf_mul(rf_mul(t_r, rf_mul(rf_pow(ck_r, 3, nv, p3), x_r, p3), p3), rf_mul(hyp, rf_pow(by1, 8, nv, p3), p3), p3)
    assert rf_eq(rf_mul(w_in, rf_div(p_top_r, rf_pow(s_r, 3, nv, p3), p3), p3), w_in_as, p3)
    w2_q = rf_mul(rf_pow(h1p, 3, nv, p3), rf_pow(h2m, 3, nv, p3), p3)

    # --- Leaf 1 (Inner H^3-active, 1 regularized C2 inverse E_1 = D_1^3 / K_1) DIRECT 5-var exact identity ---
    # Over common denominator D_Y^9 * D_1^6 * K_1:
    #   N_1 * F / (t*C_fl^3) == W_1 + e1_rec + N_1 + e1_as!
    ck27 = mp_pow(ck, 27, nv, p3)
    h3_p = mp_pow(h_p, 3, nv, p3)
    h6_p = mp_pow(h_p, 6, nv, p3)
    h9_p = mp_pow(h_p, 9, nv, p3)
    h15_p = mp_pow(h_p, 15, nv, p3)
    d1_2 = mp_pow(d1_p, 2, nv, p3)
    d1_3 = mp_pow(d1_p, 3, nv, p3)
    num_l1_lhs = mp_mul(mp_mul(ck27, h15_p, p3), mp_mul(d1_3, f_p, p3), p3)
    num_w1 = mp_mul(mp_mul(ck27, h9_p, p3), mp_mul(d1_3, k1_p, p3), p3)
    g1_3_n = mp_add(mp_add(d1_2, mp_mul(h3_p, d1_p, p3), p3), h6_p, p3)
    g1_2_n = mp_add(d1_p, h3_p, p3)
    br_l1 = mp_add(
        mp_mul(g1_3_n, d1_3, p3),
        mp_add(
            mp_mul(mp_mul(g1_2_n, u1_num, p3), d1_3, p3),
            mp_scale(mp_mul(mp_pow(u1_num, 2, nv, p3), d1_3, p3), 2, p3),
            p3,
        ),
        p3,
    )
    num_e1_rec = mp_scale(mp_mul(mp_mul(ck27, mp_mul(t_cfl3_p, h9_p, p3), p3), br_l1, p3), 2, p3)
    num_n1 = mp_mul(mp_mul(ck27, h15_p, p3), mp_mul(t_cfl3_p, d1_3, p3), p3)
    w_in_as_n = mp_mul(mp_mul(t, mp_pow(ck, 22, nv, p3), p3), mp_mul(x, mp_pow(y, 8, nv, p3), p3), p3)
    assert w_in_as_n == w_in_as[0]  # exact numerator match with W_in * P_top / S^3!
    num_e1_as = mp_mul(mp_mul(w_in_as_n, h9_p, p3), mp_mul(d1_3, mp_pow(u1_num, 3, nv, p3), p3), p3)
    assert num_l1_lhs == mp_add(mp_add(num_w1, num_e1_rec, p3), mp_add(num_n1, num_e1_as, p3), p3)
    # Also confirm denominator match: N_1 = t * W_1 * B_{1,2}^3 * E_1 has exact N_1 * F / (t*C_fl^3) = num_l1_lhs / (D_Y^9 * D_1^6 * K_1)!
    assert rf_eq(rf_div(rf_mul(t_r, rf_pow(b1_2, 3, nv, p3), p3), t_cfl3_r, p3), rf_div(rf_pow(h1m, 3, nv, p3), rf_pow(h_r, 3, nv, p3), p3), p3)

    # --- Leaf 2 (Inner S^3-active, ZERO C2!) DIRECT 5-var symbolic rf_eq ---
    n2 = rf_mul(rf_mul(t_r, w2, p3), rf_pow(b2_2, 3, nv, p3), p3)
    w2_rec_q = rf_scale(
        rf_mul(
            rf_mul(t_r, rf_mul(rf_pow(h1p, 3, nv, p3), rf_pow(h2m, 2, nv, p3), p3), p3),
            rf_mul(rf_mul(b2_2, b2_1, p3), rf_add(rf_add(one, h2m, p3), rf_pow(h2m, 2, nv, p3), p3), p3),
            p3,
        ),
        2,
        p3,
    )
    e2_core = rf_add(
        w2_rec_q,
        rf_add(
            rf_mul(rf_pow(t_r, 3, nv, p3), rf_mul(rf_pow(h2m, 3, nv, p3), rf_mul(rf_pow(b1_1, 3, nv, p3), rf_pow(b2_2, 3, nv, p3), p3), p3), p3),
            rf_add(
                rf_mul(rf_pow(t_r, 2, nv, p3), rf_mul(rf_mul(h1p, rf_pow(h2m, 4, nv, p3), p3), rf_mul(rf_pow(b1_1, 2, nv, p3), rf_pow(b2_2, 2, nv, p3), p3), p3), p3),
                rf_scale(rf_mul(t_r, rf_mul(rf_mul(rf_pow(h1p, 2, nv, p3), rf_pow(h2m, 5, nv, p3), p3), rf_mul(b1_1, b2_2, p3), p3), p3), 2, p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    e2 = rf_add(
        rf_add(rf_mul(w_in, e2_core, p3), n2, p3),
        rf_mul(rf_mul(w2_q, rf_pow(h2m, 3, nv, p3), p3), w_in_as, p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n2, f_r, p3), t_cfl3_r, p3), rf_add(w2, e2, p3), p3)

    # --- Leaf 3 (Deep valley floor, N_3 = W_3) DIRECT 5-var symbolic rf_eq ---
    n3 = w3
    e3_core = rf_mul(
        rf_pow(t_r, 2, nv, p3),
        rf_add(
            rf_add(
                rf_mul(rf_pow(b1_1, 3, nv, p3), rf_pow(h2p, 3, nv, p3), p3),
                rf_mul(rf_mul(rf_pow(b1_1, 2, nv, p3), h1p, p3), rf_mul(b2_1, rf_pow(h2p, 2, nv, p3), p3), p3),
                p3,
            ),
            rf_add(
                rf_scale(rf_mul(rf_mul(b1_1, rf_pow(h1p, 2, nv, p3), p3), rf_mul(rf_pow(b2_1, 2, nv, p3), h2p, p3), p3), 2, p3),
                rf_mul(rf_pow(h1p, 3, nv, p3), rf_pow(b2_1, 3, nv, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    e3 = rf_add(
        rf_mul(w_in, e3_core, p3),
        rf_mul(rf_mul(rf_pow(t_r, 2, nv, p3), rf_mul(rf_pow(h1p, 3, nv, p3), rf_pow(b2_1, 3, nv, p3), p3), p3), w_in_as, p3),
        p3,
    )
    assert rf_eq(rf_div(rf_mul(n3, f_r, p3), t_cfl3_r, p3), rf_add(w3, e3, p3), p3)
    return True


def eval_boss_r30_a2_4leaf_laurent(k_val, m_val, x_ls, y_ls, p3, prec):
    """
    100% NON-TAUTOLOGICAL independent per-leaf exact Laurent cross-evaluation of ALL 4
    leaves of our BOSS-R30-A2 certificate at concrete (x_ls, y_ls) in O_L^2!
    Computes EVERY leaf error (e_0, e_1, e_2, e_3) independently from primitive R_gamma
    formulas (ZERO f_val!), asserts per-leaf v(N_j) >= 0 and v(e_j) >= 1, per-leaf
    N_j * F / t^{9m+1} == W_j + e_j, AND full assembly N_tot / (1 + e_tot) == t^{9m+1} / F!
    """
    t = {1: 1}
    one = {0: 1}
    ck = {k_val: 1}
    d_ls = {m_val - 2 * k_val - 3: 1}
    cfl = {3 * m_val: 1}
    t_cfl3 = {9 * m_val + 1: 1}
    wprec = prec + 9 * m_val + 30
    f_raw = build_boss_r30_a2_concrete(k_val, m_val, p3)
    f_val = ls_eval_mp(f_raw, (t, x_ls, y_ls), p3, wprec)

    # Evaluate H, S cleanly
    h_v = ls_add(
        ls_add(ls_pow(y_ls, 3, p3, wprec), ls_mul({k_val + 1: 1}, ls_mul(x_ls, ls_pow(y_ls, 2, p3, wprec), p3, wprec), p3, wprec), p3),
        ls_add(
            ls_mul({2 * k_val: 2}, ls_mul(ls_pow(x_ls, 2, p3, wprec), y_ls, p3, wprec), p3, wprec),
            ls_mul({3 * k_val + 1: 1}, ls_pow(x_ls, 4, p3, wprec), p3, wprec),
            p3,
        ),
        p3,
    )
    s_v = ls_mul({3 * k_val + 2: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec)

    # Zero-basepoint switches S_Y, S_1, S_2
    dy_v = ls_add(ls_mul({2: 1}, ls_pow(y_ls, 3, p3, wprec), p3, wprec), ls_pow(ck, 3, p3, wprec), p3)
    d1_v = ls_add(ls_pow(h_v, 3, p3, wprec), t_cfl3, p3)
    d2_v = ls_add(ls_pow(s_v, 3, p3, wprec), t_cfl3, p3)
    assert ls_val(dy_v) is not None and ls_val(d1_v) is not None and ls_val(d2_v) is not None

    hym = ls_div(ls_mul({2: 1}, ls_pow(y_ls, 3, p3, wprec), p3, wprec), dy_v, p3, wprec)
    hyp = ls_div(ls_pow(ck, 3, p3, wprec), dy_v, p3, wprec)
    by1 = ls_div(ls_mul(y_ls, ls_pow(ck, 2, p3, wprec), p3, wprec), dy_v, p3, wprec)
    by2 = ls_div(ls_mul(t, ls_mul(ls_pow(y_ls, 2, p3, wprec), ck, p3, wprec), p3, wprec), dy_v, p3, wprec)

    h1m = ls_div(ls_pow(h_v, 3, p3, wprec), d1_v, p3, wprec)
    h1p = ls_div(t_cfl3, d1_v, p3, wprec)
    b1_1 = ls_div(ls_mul(h_v, ls_pow(cfl, 2, p3, wprec), p3, wprec), d1_v, p3, wprec)
    b1_2 = ls_div(ls_mul(ls_pow(h_v, 2, p3, wprec), cfl, p3, wprec), d1_v, p3, wprec)

    h2m = ls_div(ls_pow(s_v, 3, p3, wprec), d2_v, p3, wprec)
    h2p = ls_div(t_cfl3, d2_v, p3, wprec)
    b2_1 = ls_div(ls_mul(s_v, ls_pow(cfl, 2, p3, wprec), p3, wprec), d2_v, p3, wprec)
    b2_2 = ls_div(ls_mul(ls_pow(s_v, 2, p3, wprec), cfl, p3, wprec), d2_v, p3, wprec)

    # Regularized C2 inverse E_1(u_1)
    u1_v = ls_div(ls_mul(s_v, ls_pow(h_v, 2, p3, wprec), p3, wprec), d1_v, p3, wprec)
    c3_u1 = ls_add(
        ls_add(one, u1_v, p3),
        ls_add(ls_mul({0: 2}, ls_pow(u1_v, 2, p3, wprec), p3, wprec), ls_pow(u1_v, 3, p3, wprec), p3),
        p3,
    )
    assert ls_val(c3_u1) is not None
    e1_v = ls_inv(c3_u1, p3, wprec)
    assert ls_val(e1_v) is None or ls_val(e1_v) >= 0

    w0 = ls_pow(hym, 9, p3, wprec)
    w_in = ls_pow(hyp, 9, p3, wprec)
    w1_q = ls_pow(h1m, 3, p3, wprec)
    w2_q = ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(h2m, 3, p3, wprec), p3, wprec)
    w3_q = ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(h2p, 3, p3, wprec), p3, wprec)
    w1 = ls_mul(w_in, w1_q, p3, wprec)
    w2 = ls_mul(w_in, w2_q, p3, wprec)
    w3 = ls_mul(w_in, w3_q, p3, wprec)

    # --- Leaf 0: N_0 & Independent Primitive e_0 (ZERO f_val!) ---
    n0 = ls_mul(
        ls_mul({37 + 9 * k_val: 1}, ls_pow(d_ls, 9, p3, wprec), p3, wprec),
        ls_pow(by2, 9, p3, wprec),
        p3,
        wprec,
    )
    d_h0 = ls_add(
        ls_add(
            ls_mul(ls_mul({2: 1}, x_ls, p3, wprec), ls_mul(ls_pow(hym, 2, p3, wprec), by2, p3, wprec), p3, wprec),
            ls_mul(ls_mul({2: 2}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_mul(hym, ls_pow(by2, 2, p3, wprec), p3, wprec), p3, wprec),
            p3,
        ),
        ls_mul(ls_mul({4: 1}, ls_pow(x_ls, 4, p3, wprec), p3, wprec), ls_pow(by2, 3, p3, wprec), p3, wprec),
        p3,
    )
    h3_y3 = ls_add(ls_pow(hym, 3, p3, wprec), d_h0, p3)
    s3_y3 = ls_mul(ls_mul({5: 1}, ls_pow(x_ls, 2, p3, wprec), p3, wprec), ls_pow(by2, 3, p3, wprec), p3, wprec)
    e0_top = ls_mul(
        ls_mul({8 + 3 * k_val: 1}, ls_pow(x_ls, 7, p3, wprec), p3, wprec),
        ls_mul(ls_pow(hym, 8, p3, wprec), by2, p3, wprec),
        p3,
        wprec,
    )
    e0 = ls_add(
        ls_add(
            ls_pow(d_h0, 3, p3, wprec),
            ls_add(
                ls_mul(s3_y3, ls_pow(h3_y3, 2, p3, wprec), p3, wprec),
                ls_add(ls_mul({0: 2}, ls_mul(ls_pow(s3_y3, 2, p3, wprec), h3_y3, p3, wprec), p3, wprec), ls_pow(s3_y3, 3, p3, wprec), p3),
                p3,
            ),
            p3,
        ),
        ls_add(e0_top, n0, p3),
        p3,
    )

    # Primitive W_in * A_S = t*ck^3*X*H_{Y,+}*B_{Y,1}^8 (ZERO division by S!)
    w_in_as = ls_mul(ls_mul({1 + 3 * k_val: 1}, x_ls, p3, wprec), ls_mul(hyp, ls_pow(by1, 8, p3, wprec), p3, wprec), p3, wprec)

    # --- Leaf 1: N_1 & Independent Primitive e_1 (ZERO f_val!) ---
    n1 = ls_mul(ls_mul(t, w1, p3, wprec), ls_mul(ls_pow(b1_2, 3, p3, wprec), e1_v, p3, wprec), p3, wprec)
    w1q_m_h1p = ls_mul({1: p3 - 1}, ls_mul(ls_pow(h1m, 2, p3, wprec), ls_mul(b1_2, b1_1, p3, wprec), p3, wprec), p3, wprec)
    g1_3 = ls_add(ls_add(one, h1m, p3), ls_pow(h1m, 2, p3, wprec), p3)
    g1_2 = ls_add(one, h1m, p3)
    u1_e1 = ls_mul(u1_v, e1_v, p3, wprec)
    u1sq_e1 = ls_mul(ls_pow(u1_v, 2, p3, wprec), e1_v, p3, wprec)
    u1cu_e1 = ls_mul(ls_pow(u1_v, 3, p3, wprec), e1_v, p3, wprec)
    e1_rec_q = ls_mul(w1q_m_h1p, ls_add(ls_add(ls_mul(g1_3, e1_v, p3, wprec), ls_mul(g1_2, u1_e1, p3, wprec), p3), ls_mul({0: 2}, u1sq_e1, p3, wprec), p3), p3, wprec)
    e1 = ls_add(
        ls_add(ls_mul(w_in, e1_rec_q, p3, wprec), n1, p3),
        ls_mul(ls_mul(w1_q, u1cu_e1, p3, wprec), w_in_as, p3, wprec),
        p3,
    )

    # --- Leaf 2: N_2 & Independent Primitive e_2 (ZERO f_val!) ---
    n2 = ls_mul(ls_mul(t, w2, p3, wprec), ls_pow(b2_2, 3, p3, wprec), p3, wprec)
    e2_cross_q = ls_add(
        ls_mul(ls_pow(h2m, 3, p3, wprec), ls_mul({3: 1}, ls_mul(ls_pow(b1_1, 3, p3, wprec), ls_pow(b2_2, 3, p3, wprec), p3, wprec), p3, wprec), p3, wprec),
        ls_add(
            ls_mul({2: 1}, ls_mul(ls_mul(h1p, ls_pow(h2m, 4, p3, wprec), p3, wprec), ls_mul(ls_pow(b1_1, 2, p3, wprec), ls_pow(b2_2, 2, p3, wprec), p3, wprec), p3, wprec), p3, wprec),
            ls_mul({1: 2}, ls_mul(ls_mul(ls_pow(h1p, 2, p3, wprec), ls_pow(h2m, 5, p3, wprec), p3, wprec), ls_mul(b1_1, b2_2, p3, wprec), p3, wprec), p3, wprec),
            p3,
        ),
        p3,
    )
    e2 = ls_add(
        ls_add(ls_mul(w2, ls_sub(ls_pow(h2m, 3, p3, wprec), one, p3), p3, wprec), ls_mul(w_in, e2_cross_q, p3, wprec), p3),
        ls_add(ls_mul(ls_mul(w2_q, ls_pow(h2m, 3, p3, wprec), p3, wprec), w_in_as, p3, wprec), n2, p3),
        p3,
    )

    # --- Leaf 3: N_3 & Independent Primitive e_3 (ZERO f_val!) ---
    n3 = w3
    e3_core_q = ls_mul(
        {2: 1},
        ls_add(
            ls_add(
                ls_mul(ls_pow(b1_1, 3, p3, wprec), ls_pow(h2p, 3, p3, wprec), p3, wprec),
                ls_mul(ls_mul(ls_pow(b1_1, 2, p3, wprec), h1p, p3, wprec), ls_mul(b2_1, ls_pow(h2p, 2, p3, wprec), p3, wprec), p3, wprec),
                p3,
            ),
            ls_add(
                ls_mul({0: 2}, ls_mul(ls_mul(b1_1, ls_pow(h1p, 2, p3, wprec), p3, wprec), ls_mul(ls_pow(b2_1, 2, p3, wprec), h2p, p3, wprec), p3, wprec), p3, wprec),
                ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(b2_1, 3, p3, wprec), p3, wprec),
                p3,
            ),
            p3,
        ),
        p3,
        wprec,
    )
    e3 = ls_add(
        ls_mul(w_in, e3_core_q, p3, wprec),
        ls_mul(ls_mul({2: 1}, ls_mul(ls_pow(h1p, 3, p3, wprec), ls_pow(b2_1, 3, p3, wprec), p3, wprec), p3, wprec), w_in_as, p3, wprec),
        p3,
    )

    # Verify PER-LEAF integrality (v(N_j) >= 0, v(e_j) >= 1) AND exact PER-LEAF identity N_j*F/t^{9m+1} == W_j + e_j!
    for n_j, e_j, w_j in [(n0, e0, w0), (n1, e1, w1), (n2, e2, w2), (n3, e3, w3)]:
        assert ls_val(n_j) is None or ls_val(n_j) >= 0
        assert ls_val(e_j) is None or ls_val(e_j) >= 1
        assert ls_trunc(ls_div(ls_mul(n_j, f_val, p3, wprec), t_cfl3, p3, wprec), prec) == ls_trunc(ls_add(w_j, e_j, p3), prec)

    # Verify full assembled non-tautological certificate N_tot / (1 + e_tot) == t^{9m+1} / F!
    n_tot = ls_trunc(ls_add(ls_add(n0, n1, p3), ls_add(n2, n3, p3), p3), prec + 12)
    e_tot = ls_trunc(ls_add(ls_add(e0, e1, p3), ls_add(e2, e3, p3), p3), prec + 12)
    assert ls_val(n_tot) is None or ls_val(n_tot) >= 0
    assert ls_val(e_tot) is None or ls_val(e_tot) >= 1
    cert_v = ls_trunc(ls_div(n_tot, ls_add(one, e_tot, p3), p3, prec + 6), prec)
    targ_v = ls_trunc(ls_div(t_cfl3, f_val, p3, prec + 6), prec)
    assert cert_v == targ_v
    return ls_val(f_val)


def blind_recover_boss_r30_a2(f_raw, p3):
    """
    100% zero-hardcode blind recovery directly from raw expanded F_{k,m}^{30A2}(t, X, Y) in F_3[t, X, Y]:
    Recovers (k_rec, m_rec, h_rec, s_rec, c3_coeffs) dynamically via monomial extraction & exact
    monic Euclidean polynomial division by H_k, verifies Rabin DDF(C_3) == [3], AND verifies exact
    reconstruction F_recon == f_raw!
    """
    t3 = mp_var(0, 3)
    y3 = mp_var(2, 3)
    # 1. Recover m from constant term F(t, 0, 0) = t^{9m + 1}
    f_00 = mp_eval_var_zero(f_raw, [1, 2])
    v_00 = mp_gauss_val_t(f_00, 0)
    m_rec, rem_m = int_divmod_nonneg(v_00 - 1, 9)
    assert rem_m == 0
    # 2. Recover k & top perturbation from [Y^8] F = t^{4k + 7} * X^7
    y8_c = mp_coeff_var(f_raw, 2, 8)
    v_y8 = mp_gauss_val_t(y8_c, 0)
    k_rec, rem_k = int_divmod_nonneg(v_y8 - 7, 4)
    assert rem_k == 0
    p_top_rec = mp_mul(y8_c, mp_pow(y3, 8, 3, p3), p3)
    f_clean = mp_sub(mp_sub(f_raw, p_top_rec, p3), f_00, p3)
    # 3. Extract H_k(t, X, Y) dynamically as exact cube roots of minimal-t-valuation top X-monomials in Y^6, Y^3, Y^0!
    #    [X^3 Y^6] -> c_2^3 (unique), [X^6 Y^3] -> min-v_t is c_1^3 (v_t=6k vs 2*S*c_0 at 6k+3), [X^12 Y^0] -> c_0^3 (unique)!
    def cube_root_monomial(poly_3, exp_x, exp_y):
        found = []
        for (et, ex, ey), c in poly_3.items():
            if ex == exp_x and ey == exp_y:
                found.append((et, c))
        assert len(found) >= 1
        found.sort()
        et, c = found[0]
        if len(found) > 1:
            assert found[1][0] > et
        qt = int_div_exact(et, 3)
        qx = int_div_exact(exp_x, 3)
        return {(qt, qx, 0): c}

    h2_c = cube_root_monomial(f_clean, 3, 6)
    h1_c = cube_root_monomial(f_clean, 6, 3)
    h0_c = cube_root_monomial(f_clean, 12, 0)
    h_rec = mp_add(
        mp_add(mp_pow(y3, 3, 3, p3), mp_mul(h2_c, mp_pow(y3, 2, 3, p3), p3), p3),
        mp_add(mp_mul(h1_c, y3, p3), h0_c, p3),
        p3,
    )
    # 4. Exact monic Euclidean H_k-adic expansion of f_clean -> recovers outer coefficients [a_0, a_1, a_2, a_3]!
    q1, a0_p = mp_poly_divmod_monic_var(f_clean, h_rec, 2, 3, p3)
    q2, a1_p = mp_poly_divmod_monic_var(q1, h_rec, 2, 3, p3)
    a3_p, a2_p = mp_poly_divmod_monic_var(q2, h_rec, 2, 3, p3)
    # Confirm all a_j are pure in (t, X) (deg_Y == 0!) and extract S = a_2!
    for ap in [a0_p, a1_p, a2_p, a3_p]:
        for k_ap in ap:
            assert k_ap[2] == 0
    assert a3_p == mp_const(1, 3, p3)
    s_rec = a2_p
    # Recover outer C_3(Z) = Z^3 + c2*Z^2 + c1*Z + c0 directly by comparing a_j against S^{3-j}!
    c3_coeffs = [0, 0, 0, 1]
    for j_c, aj_p in [(2, a2_p), (1, a1_p), (0, a0_p)]:
        s_pw = mp_pow(s_rec, 3 - j_c, 3, p3)
        matched = None
        for val_c in range(p3):
            if mp_scale(s_pw, val_c, p3) == aj_p:
                matched = val_c
                break
        assert matched is not None
        c3_coeffs[j_c] = matched
    assert up_ddf_degrees(c3_coeffs, p3) == [3]
    # 5. Verify exact polynomial reconstruction F_recon == f_raw!
    f_recon = mp_add(
        mp_add(
            mp_add(mp_pow(h_rec, 3, 3, p3), mp_scale(mp_mul(s_rec, mp_pow(h_rec, 2, 3, p3), p3), c3_coeffs[2], p3), p3),
            mp_add(mp_scale(mp_mul(mp_pow(s_rec, 2, 3, p3), h_rec, p3), c3_coeffs[1], p3), mp_scale(mp_pow(s_rec, 3, 3, p3), c3_coeffs[0], p3), p3),
            p3,
        ),
        mp_add(p_top_rec, mp_pow(t3, 9 * m_rec + 1, 3, p3), p3),
        p3,
    )
    assert f_recon == f_raw
    return k_rec, m_rec, h_rec, s_rec, c3_coeffs


def run_suite_4():
    passed = 0
    p3 = 3

    # --- Check 4A: Full 5-var Formal-Rank-3 4-Leaf Zero-Basepoint Symbolic Verification ---
    assert verify_boss_r30_a2_formal_rank3_leaves(p3)
    passed = passed + 1

    # --- Checks 4B-4C: 26 Non-Tautological Independent Per-Leaf Live Laurent Cross-Evaluations ---
    # Across 13 critical points (incl. ALL 3 Hensel-lifted Tier-1 wild sheets + 6 boundary/tie points!)
    # on BOTH (k, m) = (1, 5) (floor 46) AND (k, m) = (2, 7) (floor 64)!
    for k_v, m_v, pr_v in [(1, 5, 56), (2, 7, 74)]:
        # Lift ALL 3 distinct wild Tier-1 sheets of H_k(1, Y) = 0 dynamically (ZERO hardcoding!)
        f_raw = build_boss_r30_a2_concrete(k_v, m_v, p3)
        _, _, h_rec, _, _ = blind_recover_boss_r30_a2(f_raw, p3)
        h_at_1 = eval_mp_at_tx_series(h_rec, {0: 1}, p3, pr_v + 20)
        sheets_1 = []
        for s_res in [0, 1, 2]:
            sh_y, v_hy = ls_hensel_lift_1d(h_at_1, {k_v: s_res} if s_res != 0 else {}, p3, pr_v + 12)
            assert v_hy is None or v_hy >= pr_v + 12
            sheets_1.append(sh_y)
        pts = [
            ({0: 1}, {0: 1}, 0),                        # Leaf 0: outer Y^9-shell (v = 0)
            ({}, {0: 1}, 0),                            # Boundary (0, 1): Leaf 0 (v = 0)
            ({0: 1}, {}, 9 * k_v + 3),                  # Boundary (1, 0): v(H) = 3k+1 -> v(H^3) = 9k+3
            ({0: 1}, {k_v: 1}, 9 * k_v + 3),            # Boundary (1, t^k): Tier-1 tube v(H) = 3k+1
            ({0: 1}, sheets_1[0], 9 * k_v + 6),         # Sheet 1 (alpha_0): exact Tier-2 C_3(Z) at 9k+6!
            ({0: 1}, sheets_1[1], 9 * k_v + 6),         # Sheet 2 (alpha_1): exact Tier-2 C_3(Z) at 9k+6!
            ({0: 1}, sheets_1[2], 9 * k_v + 6),         # Sheet 3 (alpha_2): exact Tier-2 C_3(Z) at 9k+6!
            ({1: 1}, {k_v + 1: 1}, 9 * k_v + 12),       # Diagonal collision v(X)=1: 9k+6+6*1 = 9k+12!
            ({2: 1}, {k_v + 2: 1}, 9 * k_v + 18),       # Diagonal collision v(X)=2: 9k+6+6*2 = 9k+18!
            ({1: 1}, {k_v + 3: 1}, 9 * k_v + 12),       # Leaf 2 S^3-dominated: v(H) > v(S) = 3k+4 -> 9k+12!
            ({m_v: 1}, {}, min(9 * k_v + 6 + 6 * m_v, 9 * m_v + 1)),  # Boundary (t^m, 0): S^3 vs valley crossover!
            ({2 * m_v: 1}, {}, 9 * m_v + 1),            # Boundary (t^{2m}, 0): Leaf 3 valley floor 9m+1!
            ({}, {}, 9 * m_v + 1),                      # Leaf 3 exact valley (0, 0): 1-mod-3 floor 9m+1!
        ]
        for x_p, y_p, exp_v in pts:
            got_v = eval_boss_r30_a2_4leaf_laurent(k_v, m_v, x_p, y_p, p3, pr_v)
            assert got_v == exp_v
        passed = passed + 1

    # --- Checks 4D-4G: 100% Blind Recovery, Tier-1 & Tier-2 Wild Sheets, & Live Unbounded Root ---
    # Across ALL 4 required pairs: (1, 5), (1, 7), (2, 7), (2, 9) (3 checks per pair = 12 checks)!
    for k_v, m_v in [(1, 5), (1, 7), (2, 7), (2, 9)]:
        f_raw = build_boss_r30_a2_concrete(k_v, m_v, p3)
        # (i) 100% blind recovery + DDF(C_3) == [3] + exact reconstruction
        k_rec, m_rec, h_rec, _, c3_rec = blind_recover_boss_r30_a2(f_raw, p3)
        assert k_rec == k_v and m_rec == m_v and c3_rec == [1, 2, 1, 1]
        passed = passed + 1

        # (ii) Tier-1 3-fold split W^3*(W-X)^3*(W+X)^3 + Tier-2 C_3(Z) along ALL 3 lifted real sheets at x=1,2!
        t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
        f_zm = mp_div_monomial(mp_subst_poly(f_raw, [t3, x3, mp_mul(mp_pow(t3, k_v, 3, p3), y3, p3)], 3, p3), (9 * k_v, 0, 0))
        f_zm_mod_t = mp_eval_var_zero(f_zm, [0])
        exp_t1 = mp_pow(mp_add(mp_pow(y3, 3, 3, p3), mp_scale(mp_mul(mp_pow(x3, 2, 3, p3), y3, p3), 2, p3), p3), 3, 3, p3)
        assert f_zm_mod_t == exp_t1  # Tier-1: W^3*(W-X)^3*(W+X)^3 mod t!
        for x_u in [1, 2]:
            h_at_x = eval_mp_at_tx_series(h_rec, {0: x_u}, p3, 9 * m_v + 20)
            f_at_x = eval_mp_at_tx_series(f_raw, {0: x_u}, p3, 9 * m_v + 20)
            for s_res in [0, 1, 2]:
                alpha_y, v_hy = ls_hensel_lift_1d(h_at_x, {k_v: s_res} if s_res != 0 else {}, p3, 3 * k_v + 12)
                assert v_hy is None or v_hy >= 3 * k_v + 12
                # Zoom Y = alpha_y + t^{k+2}*Z and check valuation at Z = 0, 1, 2 hits EXACTLY 9*k + 6!
                for z_u in [0, 1, 2]:
                    y_test = ls_add(alpha_y, {k_v + 2: z_u} if z_u != 0 else {}, p3)
                    val_fx = {}
                    yp_c = {0: 1}
                    for c_j in f_at_x:
                        val_fx = ls_add(val_fx, ls_mul(c_j, yp_c, p3, 9 * k_v + 10), p3)
                        yp_c = ls_mul(yp_c, y_test, p3, 9 * k_v + 10)
                    assert ls_val(val_fx) == 9 * k_v + 6
        passed = passed + 1

        # (iii) Live unbounded Hensel root (t^{-(k+1)}, 2*t^{-3k} + ...) in L^2 \ O_L^2!
        #       At X = t^{-(k+1)}, substitute Y = t^{-3k}*Z, multiply by t^{27k}:
        #       Y^9 -> Z^9; t^{4k+7}*X^7*Y^8 -> t^{4k+7 - 7k - 7 - 24k}*Z^8 = t^{-27k}*Z^8 -> Z^8!
        #       Leading mod t is Z^9 + Z^8 = Z^8*(Z + 1) -> simple root Z = 2 lifts mod t^24!
        x_unb = {-(k_v + 1): 1}
        f_unb = eval_mp_at_tx_series(f_raw, x_unb, p3, 32)
        f_unb_z = []
        j_u = 0
        while j_u < len(f_unb):
            shift_e = 27 * k_v - 3 * k_v * j_u
            f_unb_z.append({e + shift_e: c for e, c in f_unb[j_u].items() if e + shift_e < 28})
            j_u = j_u + 1
        assert f_unb_z[9].get(0, 0) == 1 and f_unb_z[8].get(0, 0) == 1
        z_unb, vf_unb = ls_hensel_lift_1d(f_unb_z, {0: 2}, p3, 24)
        assert z_unb.get(0, 0) == 2 and (vf_unb is None or vf_unb >= 24)
        passed = passed + 1

    # --- Check 4H: Formal Rank-3 Lex Valuation Profile on Gamma* = Z +_lex Z +_lex Z ---
    # Basis: v(t) = (0, 0, 1) << v(ck) = (0, 1, 0) << v(d) = (1, 0, 0); v(cm) = (1, 2, 3), v(C_fl) = (3, 6, 9)!
    def lex_add(a, b):
        return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

    def lex_mul(n, a):
        return (n * a[0], n * a[1], n * a[2])

    def lex_min(vals):
        best = vals[0]
        for v in vals[1:]:
            if v < best:
                best = v
        return best

    def boss_r30_lex_val(u, y_v, vh_override=None):
        # Returns exact lex valuation of F on O_{K^*}^2 (for given u = v(X), y_v = v(Y), optional v(H) override)
        vt = (0, 0, 1)
        vck = (0, 1, 0)
        vd = (1, 0, 0)
        v_cfl = lex_add(lex_add(lex_mul(3, vd), lex_mul(6, vck)), lex_mul(9, vt))
        v_s = lex_add(lex_add(lex_mul(2, vt), lex_mul(3, vck)), lex_mul(2, u))
        if vh_override is not None:
            v_h = vh_override
        else:
            v_h = lex_min([
                lex_mul(3, y_v),
                lex_add(lex_add(vt, vck), lex_add(u, lex_mul(2, y_v))),
                lex_add(lex_mul(2, vck), lex_add(lex_mul(2, u), y_v)),
                lex_add(lex_add(vt, lex_mul(3, vck)), lex_mul(4, u)),
            ])
        v_phi = lex_mul(3, lex_min([v_h, v_s]))
        v_top = lex_add(lex_add(lex_mul(7, vt), lex_mul(4, vck)), lex_add(lex_mul(7, u), lex_mul(8, y_v)))
        v_fl = lex_add(vt, lex_mul(3, v_cfl))
        assert v_top > lex_min([v_phi, v_fl])
        return lex_min([v_phi, v_fl])

    # Confirm exact lex valuations across all 4 leaves + Rank-3 Delta_3 floor (9, 18, 28) == 1 mod 3!
    assert boss_r30_lex_val((0, 0, 0), (0, 0, 0)) == (0, 0, 0)                            # Leaf 0: v(Y) = 0
    assert boss_r30_lex_val((0, 0, 0), (0, 1, 0), vh_override=(0, 3, 2)) == (0, 9, 6)     # Leaf 1: Tier-2 C_3(Z)
    assert boss_r30_lex_val((0, 0, 1), (0, 1, 3), vh_override=(0, 3, 9)) == (0, 9, 12)    # Leaf 2: S^3 dominates
    assert boss_r30_lex_val((1, 0, 0), (1, 2, 0), vh_override=(3, 6, 0)) == (6, 9, 6)     # Deep Delta_3 S^3
    assert boss_r30_lex_val((2, 0, 0), (4, 0, 0), vh_override=(12, 0, 0)) == (9, 18, 28)  # Leaf 3: exact Rank-3 floor!
    passed = passed + 1

    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    tot = s1 + s2 + s3 + s4
    print(f"LAB_R30_P1_WILD_DEGP2_AND_ALLDEG_PHI2_PASS s1={s1} s2={s2} s3={s3} s4={s4} total={tot}")


if __name__ == "__main__":
    main()
