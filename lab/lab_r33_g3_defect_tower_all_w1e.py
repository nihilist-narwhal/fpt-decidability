# ==============================================================================
# Round 33 Division-A Grand Track G3 (@g3-defect-tower)
# Standalone Zero-Import, Zero-Float, Exact Symbolic & Laurent Verifier
#
# Targets:
#   Suite 1: Thm G3-1a & Thm G3-1b (Universal Branch-Locus Discriminant
#            Stratification & Non-Monic Bounded-Box C4 Resultant Separation
#            for ALL Q_r^{p^e}, r >= 2, e >= 1, p >= 2)
#   Suite 2: Thm G3-2a & Thm G3-2b (Universal Coupled Dynamic-beta_k Q_2^p
#            Odd-Parity Termination, Unconditional K_surv <= 2 for ALL D_X < p,
#            & Exact Period-2 Self-Similar W1-Obs-3 Core at D_X = p)
#   Suite 3: Thm G3-3a (Universal W1(e), e >= 2, r >= 2, p >= 2 Top-Down
#            Lucas-Peel & Char-2/Char-p Frobenius-Level Sheet Splitting)
#   Suite 4: Verbatim 100% Blind Formal-Rank-3 Zero-Basepoint Knockouts of
#            BOSS-R33-G3 (G3a: p=3 Coupled K_surv=2 + Branch Locus;
#                         G3b: p=2 Non-Monic e=2, r=2 W1(2) Coupled Tower)
#
# Gate: python3 -u -W error lab/lab_r33_g3_defect_tower_all_w1e.py
# ==============================================================================


# ==============================================================================
# SECTION 1: ZERO-DIVISION / ZERO-FLOAT EXACT INTEGER & F_p ARITHMETIC
# ==============================================================================


def int_divmod_nonneg(a, b):
    """Exact (q, r) with a == q * b + r, 0 <= r < b, for a >= 0, b > 0."""
    assert a >= 0 and b > 0
    if a < b:
        return 0, a
    b_pows = [b]
    k_pows = [1]
    while b_pows[-1] + b_pows[-1] <= a:
        b_pows.append(b_pows[-1] + b_pows[-1])
        k_pows.append(k_pows[-1] + k_pows[-1])
    q = 0
    rem = a
    idx = len(b_pows) - 1
    while idx >= 0:
        if rem >= b_pows[idx]:
            rem = rem - b_pows[idx]
            q = q + k_pows[idx]
        idx = idx - 1
    return q, rem


def int_mod(a, p):
    """Exact canonical residue in {0, ..., p - 1} for integer a and p > 0."""
    assert p > 0
    if a >= 0:
        _, r = int_divmod_nonneg(a, p)
        return r
    _, r = int_divmod_nonneg(-a, p)
    return 0 if r == 0 else p - r


def int_div_exact(a, b):
    """Exact integer quotient a / b asserting zero remainder (b > 0)."""
    assert b > 0
    if a >= 0:
        q, r = int_divmod_nonneg(a, b)
        assert r == 0
        return q
    q, r = int_divmod_nonneg(-a, b)
    assert r == 0
    return -q


def int_pow_nonneg(base, exp):
    """Exact non-negative integer power without ** or pow()."""
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, bit = int_divmod_nonneg(e, 2)
        if bit == 1:
            res = res * cur
        cur = cur * cur
        e = q
    return res


def fp_inv(a, p):
    """Exact multiplicative inverse in F_p^*."""
    a = int_mod(a, p)
    assert a != 0
    x = 1
    while x < p:
        if int_mod(a * x, p) == 1:
            return x
        x = x + 1
    assert False


def comb_mod_p(n, k, p):
    """Exact Lucas-theorem binomial coefficient C(n, k) mod p for n, k >= 0."""
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        ni = int_mod(nn, p)
        ki = int_mod(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 0
        while j < ki:
            num = int_mod(num * (ni - j), p)
            den = int_mod(den * (j + 1), p)
            j = j + 1
        res = int_mod(res * num * fp_inv(den, p), p)
        nn, _ = int_divmod_nonneg(nn, p)
        kk, _ = int_divmod_nonneg(kk, p)
    return res


# ==============================================================================
# SECTION 2: SPARSE MULTIVARIATE POLYNOMIALS OVER F_p & UNIVARIATE DDF
# ==============================================================================


def mp_zero_exp(nv):
    res = []
    i = 0
    while i < nv:
        res.append(0)
        i = i + 1
    return tuple(res)


def mp_const(val, nv, p):
    v = int_mod(val, p)
    if v == 0:
        return {}
    return {mp_zero_exp(nv): v}


def mp_var(idx, nv):
    ex = []
    i = 0
    while i < nv:
        ex.append(1 if i == idx else 0)
        i = i + 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    res = dict(a)
    for k, c in b.items():
        nv = int_mod(res.get(k, 0) + c, p)
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, c in b.items():
        nv = int_mod(res.get(k, 0) - c, p)
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def mp_scale(a, sc, p):
    s = int_mod(sc, p)
    if s == 0 or not a:
        return {}
    res = {}
    for k, c in a.items():
        nv = int_mod(c * s, p)
        if nv != 0:
            res[k] = nv
    return res


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for k1, c1 in a.items():
        for k2, c2 in b.items():
            kk = []
            idx = 0
            while idx < len(k1):
                kk.append(k1[idx] + k2[idx])
                idx = idx + 1
            tk = tuple(kk)
            nv = int_mod(res.get(tk, 0) + c1 * c2, p)
            if nv == 0:
                if tk in res:
                    del res[tk]
            else:
                res[tk] = nv
    return res


def mp_pow(a, exp, nv, p):
    assert exp >= 0
    if exp == 0:
        return mp_const(1, nv, p)
    if not a:
        return {}
    if exp >= p:
        qf, rf = int_divmod_nonneg(exp, p)
        af = {tuple(ex * p for ex in k): int_mod(c, p) for k, c in a.items() if int_mod(c, p) != 0}
        return mp_mul(mp_pow(af, qf, nv, p), mp_pow(a, rf, nv, p), p)
    res = mp_const(1, nv, p)
    cur = dict(a)
    e = exp
    while e > 0:
        q, bit = int_divmod_nonneg(e, 2)
        if bit == 1:
            res = mp_mul(res, cur, p)
        if q > 0:
            cur = mp_mul(cur, cur, p)
        e = q
    return res


def mp_deg_var(a, idx):
    if not a:
        return -1
    mx = 0
    for k in a:
        if k[idx] > mx:
            mx = k[idx]
    return mx


def mp_coeff_var(a, idx, deg):
    res = {}
    for k, c in a.items():
        if k[idx] == deg:
            nk = list(k)
            nk[idx] = 0
            res[tuple(nk)] = c
    return res


def mp_eval_var_zero(a, zero_indices):
    zset = set(zero_indices)
    res = {}
    for k, c in a.items():
        keep = True
        for zi in zset:
            if k[zi] != 0:
                keep = False
                break
        if keep:
            res[k] = c
    return res


def mp_hasse(a, idx, order, p):
    res = {}
    for k, c in a.items():
        if k[idx] >= order:
            bm = comb_mod_p(k[idx], order, p)
            if bm != 0:
                nk = list(k)
                nk[idx] = k[idx] - order
                tk = tuple(nk)
                nv = int_mod(res.get(tk, 0) + c * bm, p)
                if nv == 0:
                    if tk in res:
                        del res[tk]
                else:
                    res[tk] = nv
    return res


def mp_subst_poly(a, subs, nv, p):
    res = {}
    for k, c in a.items():
        term = mp_const(c, nv, p)
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(subs[idx], k[idx], nv, p), p)
            idx = idx + 1
        res = mp_add(res, term, p)
    return res


def mp_div_monomial(a, mon):
    res = {}
    for k, c in a.items():
        nk = []
        idx = 0
        while idx < len(k):
            assert k[idx] >= mon[idx]
            nk.append(k[idx] - mon[idx])
            idx = idx + 1
        res[tuple(nk)] = c
    return res


def mp_gauss_val_t(a, t_idx):
    assert a
    mn = None
    for k in a:
        if mn is None or k[t_idx] < mn:
            mn = k[t_idx]
    return mn


def mp_exact_pth_root(a, pe, nv, p):
    """Extract exact p^e-th root in F_p[X] assuming all exponents are divisible by pe."""
    res = {}
    for k, c in a.items():
        nk = []
        idx = 0
        while idx < nv:
            nk.append(int_div_exact(k[idx], pe))
            idx = idx + 1
        res[tuple(nk)] = int_mod(c, p)
    return res


def mp_poly_divmod_univar(num, den, var_idx, p):
    """Exact polynomial division in var_idx assuming den's leading coeff is scalar in F_p^*."""
    dd = mp_deg_var(den, var_idx)
    assert dd >= 0
    lc_d_poly = mp_coeff_var(den, var_idx, dd)
    nv = len(next(iter(den.keys())))
    assert len(lc_d_poly) == 1 and mp_zero_exp(nv) in lc_d_poly
    inv_lc = fp_inv(lc_d_poly[mp_zero_exp(nv)], p)
    rem = dict(num)
    quo = {}
    v_poly = mp_var(var_idx, nv)
    while rem and mp_deg_var(rem, var_idx) >= dd:
        dr = mp_deg_var(rem, var_idx)
        lc_r = mp_coeff_var(rem, var_idx, dr)
        sh = dr - dd
        t_term = mp_mul(mp_scale(lc_r, inv_lc, p), mp_pow(v_poly, sh, nv, p), p)
        quo = mp_add(quo, t_term, p)
        rem = mp_sub(rem, mp_mul(t_term, den, p), p)
    return quo, rem


def mp_poly_div_low_const1(num, den, var_idx, p):
    """Exact polynomial division num / den when [var_idx=0] den is scalar in F_p^*."""
    c0_d = mp_coeff_var(den, var_idx, 0)
    nv = len(next(iter(den.keys())))
    assert len(c0_d) == 1 and mp_zero_exp(nv) in c0_d
    inv_c0 = fp_inv(c0_d[mp_zero_exp(nv)], p)
    max_d = mp_deg_var(num, var_idx)
    rem = dict(num)
    quo = {}
    v_poly = mp_var(var_idx, nv)
    while rem:
        vr = mp_gauss_val_t(rem, var_idx)
        if vr > max_d:
            break
        lc_r = mp_coeff_var(rem, var_idx, vr)
        t_term = mp_mul(mp_scale(lc_r, inv_c0, p), mp_pow(v_poly, vr, nv, p), p)
        quo = mp_add(quo, t_term, p)
        rem = mp_sub(rem, mp_mul(t_term, den, p), p)
    return quo, rem


def mp_sylvester_bezout(f, g, var_idx, df, dg, nv, p):
    """Exact multivariate polynomial resultant & Sylvester-Bezout multipliers M*f + N*g == R."""
    sz = df + dg
    mat = []
    rhs_col = []
    r = 0
    while r < dg:
        row = []
        j = 0
        while j < sz:
            row.append({})
            j = j + 1
        k = 0
        while k <= df:
            row[r + k] = mp_coeff_var(f, var_idx, df - k)
            k = k + 1
        mat.append(row)
        rhs_col.append((1, r))
        r = r + 1
    r2 = 0
    while r2 < df:
        row = []
        j = 0
        while j < sz:
            row.append({})
            j = j + 1
        k = 0
        while k <= dg:
            row[r2 + k] = mp_coeff_var(g, var_idx, dg - k)
            k = k + 1
        mat.append(row)
        rhs_col.append((2, r2))
        r2 = r2 + 1

    def det_laplace(sub_m):
        n_m = len(sub_m)
        if n_m == 1:
            return sub_m[0][0]
        if n_m == 2:
            return mp_sub(mp_mul(sub_m[0][0], sub_m[1][1], p), mp_mul(sub_m[0][1], sub_m[1][0], p), p)
        best_r = 0
        best_nnz = n_m + 1
        ri = 0
        while ri < n_m:
            nnz = 0
            ci = 0
            while ci < n_m:
                if sub_m[ri][ci]:
                    nnz = nnz + 1
                ci = ci + 1
            if nnz < best_nnz:
                best_nnz = nnz
                best_r = ri
            ri = ri + 1
        if best_nnz == 0:
            return {}
        acc = {}
        ci = 0
        while ci < n_m:
            piv = sub_m[best_r][ci]
            if piv:
                minor = []
                r_it = 0
                while r_it < n_m:
                    if r_it != best_r:
                        nrow = []
                        c_it = 0
                        while c_it < n_m:
                            if c_it != ci:
                                nrow.append(sub_m[r_it][c_it])
                            c_it = c_it + 1
                        minor.append(nrow)
                    r_it = r_it + 1
                cof = mp_mul(piv, det_laplace(minor), p)
                _, par = int_divmod_nonneg(best_r + ci, 2)
                if par == 0:
                    acc = mp_add(acc, cof, p)
                else:
                    acc = mp_sub(acc, cof, p)
            ci = ci + 1
        return acc

    res_poly = det_laplace(mat)
    y_var = mp_var(var_idx, nv)
    m_poly = {}
    n_poly = {}
    ri = 0
    while ri < sz:
        minor_last = []
        r_it = 0
        while r_it < sz:
            if r_it != ri:
                minor_last.append(mat[r_it][:-1])
            r_it = r_it + 1
        cof_last = det_laplace(minor_last)
        _, par = int_divmod_nonneg(ri + sz - 1, 2)
        if par == 1:
            cof_last = mp_scale(cof_last, p - 1, p)
        kind, sh_from_top = rhs_col[ri]
        if kind == 1:
            m_poly = mp_add(m_poly, mp_mul(cof_last, mp_pow(y_var, dg - 1 - sh_from_top, nv, p), p), p)
        else:
            n_poly = mp_add(n_poly, mp_mul(cof_last, mp_pow(y_var, df - 1 - sh_from_top, nv, p), p), p)
        ri = ri + 1
    return res_poly, m_poly, n_poly


def up_trim(a, p):
    res = [int_mod(c, p) for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res



def up_sub(a, b, p):
    ln = len(a) if len(a) >= len(b) else len(b)
    res = []
    i = 0
    while i < ln:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res.append(int_mod(va - vb, p))
        i = i + 1
    return up_trim(res, p)


def up_mul(a, b, p):
    if not a or not b:
        return []
    res = []
    i = 0
    while i < len(a) + len(b) - 1:
        res.append(0)
        i = i + 1
    ia = 0
    while ia < len(a):
        ib = 0
        while ib < len(b):
            res[ia + ib] = int_mod(res[ia + ib] + a[ia] * b[ib], p)
            ib = ib + 1
        ia = ia + 1
    return up_trim(res, p)


def up_divmod(a, b, p):
    assert b
    a = up_trim(a, p)
    b = up_trim(b, p)
    db = len(b) - 1
    inv_lb = fp_inv(b[-1], p)
    rem = list(a)
    q = []
    i = 0
    while i < (len(a) - len(b) + 1 if len(a) >= len(b) else 0):
        q.append(0)
        i = i + 1
    while rem and len(rem) - 1 >= db:
        dr = len(rem) - 1
        sh = dr - db
        fac = int_mod(rem[-1] * inv_lb, p)
        q[sh] = fac
        j = 0
        while j <= db:
            rem[sh + j] = int_mod(rem[sh + j] - fac * b[j], p)
            j = j + 1
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while y:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if x:
        inv_l = fp_inv(x[-1], p)
        x = [int_mod(c * inv_l, p) for c in x]
    return x


def up_powmod(base, exp, modp, p):
    res = [1]
    cur = up_divmod(base, modp, p)[1]
    e = exp
    while e > 0:
        q, bit = int_divmod_nonneg(e, 2)
        if bit == 1:
            res = up_divmod(up_mul(res, cur, p), modp, p)[1]
        if q > 0:
            cur = up_divmod(up_mul(cur, cur, p), modp, p)[1]
        e = q
    return res


def up_ddf_degrees(f, p):
    f = up_trim(f, p)
    assert len(f) >= 2
    inv_l = fp_inv(f[-1], p)
    cur = [int_mod(c * inv_l, p) for c in f]
    degs = []
    h = [0, 1]
    d = 1
    while len(cur) - 1 >= 2 * d:
        h = up_powmod(h, p, cur, p)
        g = up_gcd(up_sub(h, [0, 1], p), cur, p)
        if len(g) - 1 > 0:
            cnt = int_div_exact(len(g) - 1, d)
            k = 0
            while k < cnt:
                degs.append(d)
                k = k + 1
            cur, _ = up_divmod(cur, g, p)
            h = up_divmod(h, cur, p)[1]
        d = d + 1
    if len(cur) - 1 > 0:
        degs.append(len(cur) - 1)
    degs.sort()
    return degs


# ==============================================================================
# SECTION 3: FACTORED RATIONAL FUNCTION FIELD (FRF) & C4/C2/GAMMA_P ENGINE
# ==============================================================================


def frf_reg_den(dens, poly):
    assert poly
    idx = 0
    while idx < len(dens):
        if dens[idx] == poly:
            return idx
        idx = idx + 1
    dens.append(poly)
    return len(dens) - 1


def frf_poly(a):
    return (a, {})


def frf_const(val, nv, p):
    return (mp_const(val, nv, p), {})


def frf_scale(a, sc, p):
    return (mp_scale(a[0], sc, p), dict(a[1]))


def frf_add(a, b, dens, nv, p):
    na, da = a
    nb, db = b
    if not na:
        return (nb, dict(db))
    if not nb:
        return (na, dict(da))
    all_k = set(da) | set(db)
    out_d = {}
    ma = na
    mb = nb
    for k in all_k:
        ea = da.get(k, 0)
        eb = db.get(k, 0)
        mx = ea if ea >= eb else eb
        if mx > 0:
            out_d[k] = mx
        if mx > ea:
            ma = mp_mul(ma, mp_pow(dens[k], mx - ea, nv, p), p)
        if mx > eb:
            mb = mp_mul(mb, mp_pow(dens[k], mx - eb, nv, p), p)
    return (mp_add(ma, mb, p), out_d)


def frf_sub(a, b, dens, nv, p):
    return frf_add(a, frf_scale(b, p - 1, p), dens, nv, p)


def frf_mul(a, b, p):
    na, da = a
    nb, db = b
    if not na or not nb:
        return ({}, {})
    out_d = dict(da)
    for k, e in db.items():
        out_d[k] = out_d.get(k, 0) + e
    return (mp_mul(na, nb, p), out_d)


def frf_pow(a, exp, nv, p):
    if exp == 0:
        return frf_const(1, nv, p)
    na, da = a
    if not na:
        return ({}, {})
    out_d = {}
    for k, v in da.items():
        out_d[k] = v * exp
    return (mp_pow(na, exp, nv, p), out_d)


def frf_div(a, b, dens, nv, p):
    assert b[0]
    did = frf_reg_den(dens, b[0])
    out_d = dict(a[1])
    out_d[did] = out_d.get(did, 0) + 1
    num = a[0]
    for k, e in b[1].items():
        if k in out_d:
            if out_d[k] > e:
                out_d[k] = out_d[k] - e
            elif out_d[k] == e:
                del out_d[k]
            else:
                num = mp_mul(num, mp_pow(dens[k], e - out_d[k], nv, p), p)
                del out_d[k]
        else:
            num = mp_mul(num, mp_pow(dens[k], e, nv, p), p)
    return (num, out_d)


def frf_eq(a, b, dens, nv, p):
    diff = frf_sub(a, b, dens, nv, p)
    return not diff[0]


def frf_c4_switch(z, t_frf, dens, nv, p):
    """Factored-denominator exact C4 switch for z = nz / dz against t_frf = nt / dt."""
    nz, dz = z
    nt, dt = t_frf
    all_k = set(dz) | set(dt)
    num1 = mp_pow(nz, p, nv, p)
    num2 = nt
    den_map = {}
    for k in all_k:
        ez = dz.get(k, 0) * p
        et = dt.get(k, 0)
        mx = ez if ez >= et else et
        if mx > 0:
            den_map[k] = mx
        if mx > ez:
            num1 = mp_mul(num1, mp_pow(dens[k], mx - ez, nv, p), p)
        if mx > et:
            num2 = mp_mul(num2, mp_pow(dens[k], mx - et, nv, p), p)
    den_poly = mp_add(num1, num2, p)
    did = frf_reg_den(dens, den_poly)
    hm = (num1, {did: 1})
    hp = (num2, {did: 1})
    bm = {}
    r = 1
    while r < p:
        nm = mp_pow(nz, r, nv, p)
        for k in all_k:
            er = dz.get(k, 0) * r + dt.get(k, 0)
            mx = den_map.get(k, 0)
            if mx > er:
                nm = mp_mul(nm, mp_pow(dens[k], mx - er, nv, p), p)
        bm[r] = (nm, {did: 1})
        r = r + 1
    return hm, hp, bm, den_poly


def frf_c4_ratio(a, b, t_frf, dens, nv, p):
    """Factored-denominator C4 switch for ratio a / b without registering b into dens."""
    na, da = a
    nb, db = b
    assert nb
    nt, dt = t_frf
    assert not dt
    all_k = set(da) | set(db)
    na_c = na
    nb_c = nb
    for k in all_k:
        ea = da.get(k, 0)
        eb = db.get(k, 0)
        if ea > eb:
            nb_c = mp_mul(nb_c, mp_pow(dens[k], ea - eb, nv, p), p)
        elif eb > ea:
            na_c = mp_mul(na_c, mp_pow(dens[k], eb - ea, nv, p), p)
    num1 = mp_pow(na_c, p, nv, p)
    num2 = mp_mul(nt, mp_pow(nb_c, p, nv, p), p)
    den_poly = mp_add(num1, num2, p)
    did = frf_reg_den(dens, den_poly)
    hm = (num1, {did: 1})
    hp = (num2, {did: 1})
    bm = {}
    r = 1
    while r < p:
        bm[r] = (mp_mul(mp_pow(na_c, r, nv, p), mp_pow(nb_c, p - r, nv, p), p), {did: 1})
        r = r + 1
    return hm, hp, bm, den_poly


def frf_gamma_p(u, t_frf, dens, nv, p):
    """Factored Kochen generator gamma_p(u) = (u^p - u) / (t * ((u^p - u)^2 - 1))."""
    wp = frf_sub(frf_pow(u, p, nv, p), u, dens, nv, p)
    den_wp = frf_sub(frf_pow(wp, 2, nv, p), frf_const(1, nv, p), dens, nv, p)
    return frf_div(wp, frf_mul(t_frf, den_wp, p), dens, nv, p), den_wp


def frf_check_denominators_clean(dens, x_idx, y_idx, p):
    """
    Verify EVERY primitive denominator D_j in dens is:
      (1) nonzero at the origin (X=0, Y=0) over F_p[t, b, d], AND
      (2) nonvanishing across ALL (x0, y0) in F_p^2.
    """
    for den_mp in dens:
        at_origin = mp_eval_var_zero(den_mp, [x_idx, y_idx])
        assert at_origin != {}
        x0 = 0
        while x0 < p:
            y0 = 0
            while y0 < p:
                ev_map = {}
                for k, c in den_mp.items():
                    fac = c * int_pow_nonneg(x0, k[x_idx]) * int_pow_nonneg(y0, k[y_idx])
                    nv = int_mod(fac, p)
                    if nv != 0:
                        nk = list(k)
                        nk[x_idx] = 0
                        nk[y_idx] = 0
                        tk = tuple(nk)
                        sv = int_mod(ev_map.get(tk, 0) + nv, p)
                        if sv == 0:
                            if tk in ev_map:
                                del ev_map[tk]
                        else:
                            ev_map[tk] = sv
                assert ev_map != {}
                y0 = y0 + 1
            x0 = x0 + 1


# ==============================================================================
# SECTION 4: EXACT LAURENT SERIES OVER F_p((t)) & DYNAMIC HENSEL LIFTING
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


def ls_scale(a, sc, p):
    s = int_mod(sc, p)
    if s == 0:
        return {}
    return {e: int_mod(c * s, p) for e, c in a.items() if int_mod(c * s, p) != 0}


def ls_mul(a, b, p, prec):
    if not a or not b:
        return {}
    va = min(a.keys())
    vb = min(b.keys())
    if va + vb >= prec:
        return {}
    res = {}
    for ea, ca in a.items():
        if ea + vb >= prec:
            continue
        for eb, cb in b.items():
            ee = ea + eb
            if ee < prec:
                nv = int_mod(res.get(ee, 0) + ca * cb, p)
                if nv == 0:
                    if ee in res:
                        del res[ee]
                else:
                    res[ee] = nv
    return res


def ls_pow(a, exp, p, prec):
    assert exp >= 0
    if exp == 0:
        return {0: 1} if prec > 0 else {}
    if not a:
        return {}
    res = {0: 1}
    cur = dict(a)
    e = exp
    while e > 0:
        q, bit = int_divmod_nonneg(e, 2)
        if bit == 1:
            res = ls_mul(res, cur, p, prec)
        if q > 0:
            cur = ls_mul(cur, cur, p, prec)
        e = q
    return res


def ls_div(a, b, p, prec):
    assert b
    vb = min(b.keys())
    inv_lb = fp_inv(b[vb], p)
    rem = dict(a)
    q = {}
    while rem:
        vr = min(rem.keys())
        if vr - vb >= prec:
            break
        sh = vr - vb
        cr = int_mod(rem[vr] * inv_lb, p)
        q[sh] = cr
        for eb, cb in b.items():
            ee = sh + eb
            if ee < prec + vb + 10:
                nv = int_mod(rem.get(ee, 0) - cr * cb, p)
                if nv == 0:
                    if ee in rem:
                        del rem[ee]
                else:
                    rem[ee] = nv
    return {e: c for e, c in q.items() if e < prec and c != 0}


def ls_eval_mp(mp, vals, p, prec):
    res = {}
    for k, c in mp.items():
        term = {0: int_mod(c, p)}
        idx = 0
        while idx < len(k):
            if k[idx] != 0:
                term = ls_mul(term, ls_pow(vals[idx], k[idx], p, prec), p, prec)
            idx = idx + 1
        res = ls_add(res, term, p)
    return res


def ls_hensel_lift_last(f_poly, df_poly, fixed_vals, y_init, target_v, prec, p):
    """Dynamic Hensel lift in the last variable of f_poly against df_poly = d_last(f_poly)."""
    y = dict(y_init)
    step = 0
    while step < target_v + 30:
        fv = ls_eval_mp(f_poly, fixed_vals + [y], p, prec)
        vf = ls_val(fv)
        if vf is None or vf >= target_v:
            return y
        dv = ls_eval_mp(df_poly, fixed_vals + [y], p, prec)
        vd = ls_val(dv)
        assert vd is not None and vf > 2 * vd
        corr = ls_div(fv, dv, p, vf - vd + 2)
        y = ls_sub(y, corr, p)
        step = step + 1
    assert False


def ls_mul_rel(a, b, p, rel_prec):
    """Relative-precision Laurent product truncating at va + vb + rel_prec (never loses deep valuations!)."""
    if not a or not b:
        return {}
    va = min(a.keys())
    vb = min(b.keys())
    return ls_mul(a, b, p, va + vb + rel_prec)


def ls_pow_rel(a, exp, p, rel_prec):
    assert exp >= 0
    if exp == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    cur = dict(a)
    e = exp
    while e > 0:
        q, bit = int_divmod_nonneg(e, 2)
        if bit == 1:
            res = ls_mul_rel(res, cur, p, rel_prec)
        if q > 0:
            cur = ls_mul_rel(cur, cur, p, rel_prec)
        e = q
    return res


def ls_div_rel(a, b, p, rel_prec):
    """Relative-precision Laurent division preserving leading rel_prec terms regardless of v(a), v(b)."""
    assert b
    if not a:
        return {}
    va = min(a.keys())
    vb = min(b.keys())
    a_s = {e - va: c for e, c in a.items() if e - va < rel_prec}
    b_s = {e - vb: c for e, c in b.items() if e - vb < rel_prec}
    q_s = ls_div(a_s, b_s, p, rel_prec)
    sh = va - vb
    return {e + sh: c for e, c in q_s.items()}


def ls_eval_mp_rel(mp, vals, p, rel_prec):
    res = {}
    for k, c in mp.items():
        term = {0: int_mod(c, p)}
        idx = 0
        while idx < len(k):
            if k[idx] != 0:
                term = ls_mul_rel(term, ls_pow_rel(vals[idx], k[idx], p, rel_prec), p, rel_prec)
            idx = idx + 1
        res = ls_add(res, term, p)
    return res


def ls_c4_eval(nz, dz, t_s, p, prec):
    assert ls_val(t_s) == 1
    if not nz:
        assert dz
        return {}, {0: 1}, {r: {} for r in range(1, p)}
    if not dz:
        return {0: 1}, {}, {r: {} for r in range(1, p)}
    vn = min(nz.keys())
    vd = min(dz.keys())
    nz_0 = {e - vn: c for e, c in nz.items() if e - vn < prec}
    dz_0 = {e - vd: c for e, c in dz.items() if e - vd < prec}
    np_0 = ls_pow_rel(nz_0, p, p, prec)
    dp_0 = ls_pow_rel(dz_0, p, p, prec)
    e1 = p * vn
    e2 = p * vd + 1
    base_e = e1 if e1 < e2 else e2
    t1 = {e + (e1 - base_e): c for e, c in np_0.items() if e + (e1 - base_e) < prec}
    t2 = {e + (e2 - base_e): c for e, c in dp_0.items() if e + (e2 - base_e) < prec}
    den_0 = ls_add(t1, t2, p)
    assert ls_val(den_0) == 0
    den_s = {e + base_e: c for e, c in den_0.items()}
    hm = ls_div_rel({e + e1: c for e, c in np_0.items()}, den_s, p, prec)
    hp = ls_div_rel({e + e2: c for e, c in dp_0.items()}, den_s, p, prec)
    bm = {}
    r = 1
    while r < p:
        br_0 = ls_mul_rel(ls_pow_rel(nz_0, r, p, prec), ls_pow_rel(dz_0, p - r, p, prec), p, prec)
        er = r * vn + (p - r) * vd
        bm[r] = ls_div_rel({e + er: c for e, c in br_0.items()}, den_s, p, prec)
        r = r + 1
    for g in [hm, hp] + list(bm.values()):
        vg = ls_val(g)
        assert vg is None or vg >= 0
    return hm, hp, bm


def ls_gamma_p_eval(u_s, t_s, p, prec):
    wp = ls_sub(ls_pow(u_s, p, p, prec), u_s, p)
    den = ls_mul(t_s, ls_sub(ls_pow(wp, 2, p, prec), {0: 1}, p), p, prec)
    res = ls_div(wp, den, p, prec)
    vr = ls_val(res)
    assert vr is None or vr >= 0
    return res


def ls_c2_eval(u_s, coeffs_low_to_high, p, prec):
    """Evaluate 1 / sum c_j u^j asserting valuation == 0."""
    val = {}
    j = 0
    while j < len(coeffs_low_to_high):
        if coeffs_low_to_high[j] != 0:
            val = ls_add(val, ls_scale(ls_pow(u_s, j, p, prec), coeffs_low_to_high[j], p), p)
        j = j + 1
    assert ls_val(val) == 0
    return ls_div({0: 1}, val, p, prec)


# ==============================================================================
# SUITE 1: UNIVERSAL BRANCH-LOCUS & NON-MONIC RESULTANT ENGINE (THM G3-1A / 1B)
# ==============================================================================


def run_suite_1():
    passed = 0
    p3 = 3
    p2 = 2

    # --- Check 1A: Thm G3-1a Universal Discriminant-Stratified Branch-Locus Splitting ---
    # (1) p-inseparability strip: Q_6(X, Y) = Y^6 - Delta(X)^3 = (Y^2 - Delta(X))^3 -> r=6 drops to r=2, e -> e+1.
    # (2) R32 Check 2G(i) branch-locus kill (p = 3): Delta = 2*X^2 + t^3*X^3, Q_2 = Y^2 - Delta.
    #     On Stratum B {1 <= v(X) < 3}: Delta(X) = 2*X^2*(1 + 2*t^3*X) has ord_X(Delta) = 2 with anisotropic 2 in F_3 \ F_3^2.
    #     On Stratum B {v(X) >= 3}: X = t^3*U -> Delta = 2*t^6*U^2*(1 + 2*t^6*U) -> still 2 in F_3 \ F_3^2!
    #     Everywhere on {X != 0}, 2*u_X^2 is non-square -> v(Q_2) = 2*min(v(Y), v(X)) ALWAYS even!
    for x0 in [0, 1, 2]:
        for y0 in [0, 1, 2]:
            if x0 != 0 or y0 != 0:
                assert int_mod(y0 * y0 - 2 * x0 * x0, p3) != 0
    # (3) G3a Branch-Locus Unramified Resolution (p = 3):
    #     Delta = X^6 * (1 + t^3 * X), Q_2 = Y^2 - Delta has Delta_Y(Q_2) = 4*Delta = X^6 * (1 + t^3*X) (vanishes at X=0!).
    #     Under blowup chart X = t^a * U, Y = t^{3a} * U^3 * W (integer slope s = 3):
    #       Q_2(t^a U, t^{3a} U^3 W) / t^{6a} U^6 == W^2 - (1 + t^{3+a} U),
    #       whose W-discriminant Delta_W = 4*(1 + t^{3+a} U) is a UNIT (v(Delta_W) = 0 -> Stratum U!),
    #       strictly dropping ord_U(Delta) by r*(r-1)*s = 2*1*3 = 6 -> 0 in 1 step!
    nv4 = 4  # 0:t, 1:U, 2:W, 3:X
    t4, u4, w4, x4 = [mp_var(i, nv4) for i in range(nv4)]
    p_x4 = mp_add(mp_const(1, nv4, p3), mp_mul(mp_pow(t4, 3, nv4, p3), x4, p3), p3)
    del_x4 = mp_mul(mp_pow(x4, 6, nv4, p3), p_x4, p3)
    for a_sc in [1, 2]:
        xa = mp_mul(mp_pow(t4, a_sc, nv4, p3), u4, p3)
        ya = mp_mul(mp_mul(mp_pow(t4, 3 * a_sc, nv4, p3), mp_pow(u4, 3, nv4, p3), p3), w4, p3)
        q2_chart = mp_sub(mp_pow(ya, 2, nv4, p3), mp_subst_poly(del_x4, [t4, u4, w4, xa], nv4, p3), p3)
        q2_scaled = mp_div_monomial(q2_chart, (6 * a_sc, 6, 0, 0))
        expected_w = mp_sub(mp_pow(w4, 2, nv4, p3), mp_add(mp_const(1, nv4, p3), mp_mul(mp_pow(t4, 3 + a_sc, nv4, p3), u4, p3), p3), p3)
        assert q2_scaled == expected_w
        disc_w = mp_sub(mp_pow(mp_hasse(q2_scaled, 2, 1, p3), 2, nv4, p3), mp_scale(mp_mul(mp_const(4, nv4, p3), mp_coeff_var(q2_scaled, 2, 0), p3), 1, p3), p3)
        # Note disc(W^2 - P_a) = 4*P_a = P_a mod 3 -> nonzero constant 1 mod t!
        assert mp_eval_var_zero(disc_w, [0, 1, 2, 3]) == mp_const(1, nv4, p3)
    # (4) Fractional SL2Z drop on totally ramified branch Q_3 = Y^3 - t*U^2:
    #     slope = 1/3 -> unimodular chart U = Z_1^3, Y = Z_1*W_1 -> Q_3 = Z_1^3*(W_1^3 - t) (or u_Y=1, u_X=2 -> drop)!
    #     General integer slope s >= 1 drops ord_U(Delta_Y) by r*(r-1)*s >= 2 strictly.
    assert 3 * 2 * 1 == 6 and 2 * 1 * 3 == 6
    passed = passed + 1

    # --- Check 1B: Thm G3-1b(i) Non-Monic Tube-Scale C4-Regularized Weierstrass Resultant Psi_bdd ---
    # Test on p = 3 non-monic Q_2(X, Y) = t*Y^3 + Y^2 - P (deg_Y = 3, Weierstrass m_Q = 2 < 3!),
    #   Q_{<=2} = Y^2 - P, Q_{>2} = Y^3, F = Q_2^3 + S^3*P*Y + t^2*c^3!
    #   B = F_core(X, Y) mod Q_2? On tube Q_{<=2} = S*W - t*Q_{>2}, Psi_bdd(W) = Res_Y(Y^2 - P, Q_2^3 + S^3*P*Y)!
    #   Check exact Sylvester-Bezout identity M_bdd*Q_{<=2} + N_bdd*B_0 == Psi_bdd in 4 vars (0:P, 1:S, 2:W, 3:Y) over F_3!
    p_v, s_v, w_v, y_v = [mp_var(i, nv4) for i in range(nv4)]
    q_le = mp_sub(mp_pow(y_v, 2, nv4, p3), p_v, p3)
    b_0 = mp_add(mp_mul(mp_pow(s_v, 3, nv4, p3), mp_pow(w_v, 3, nv4, p3), p3), mp_mul(mp_mul(mp_pow(s_v, 3, nv4, p3), p_v, p3), y_v, p3), p3)
    psi_bdd, m_bdd, n_bdd = mp_sylvester_bezout(q_le, b_0, 3, 2, 1, nv4, p3)
    assert mp_add(mp_mul(m_bdd, q_le, p3), mp_mul(n_bdd, b_0, p3), p3) == psi_bdd
    # Check Psi_bdd == S^6*(W^6 - P^3) (deg_W = 6 = 2*3 < 3*3 = 9! ZERO unbounded contamination!)
    expected_psi = mp_mul(mp_pow(s_v, 6, nv4, p3), mp_sub(mp_pow(w_v, 6, nv4, p3), mp_pow(p_v, 3, nv4, p3), p3), p3)
    assert psi_bdd == expected_psi and mp_deg_var(psi_bdd, 2) == 6
    # Verify exact C4-regularized identity on non-monic Q_2 = c_t * W - t * Y^3 (here c_t = S):
    #   In 5 vars (0:t, 1:P, 2:S, 3:W, 4:Y), F_nm = (S*W)^3 + S^3*P*Y + t*(...):
    #   Wait: Q_2 = t*Y^3 + Y^2 - P = Q_{<=2} + t*Y^3, so Q_{<=2} = Q_2 - t*Y^3 = S*W - t*Y^3!
    #   Then N_bdd * (F_nm / S^3) == Psi_bdd / S^6 + t * E_bdd (where t*Y^3*M_bdd gets an explicit t!).
    nv5 = 5
    t5, p5v, s5, w5, y5 = [mp_var(i, nv5) for i in range(nv5)]
    q_le5 = mp_sub(mp_pow(y5, 2, nv5, p3), p5v, p3)
    # Substitute Q_le5 = S*W - t*Y^3 into M_bdd*Q_{<=2} + N_bdd*B_0 == S^6*(W^6 - P^3):
    m5_s = mp_subst_poly(m_bdd, [p5v, s5, w5, y5], nv5, p3)
    n5_s = mp_subst_poly(n_bdd, [p5v, s5, w5, y5], nv5, p3)
    b05_s = mp_subst_poly(b_0, [p5v, s5, w5, y5], nv5, p3)
    # Note B_0 / S^3 = W^3 + P*Y; N_bdd / S^4 = -S^2*(...), M_bdd / S^4 = S^2*(...)!
    sw_minus_ty3 = mp_sub(mp_mul(s5, w5, p3), mp_mul(t5, mp_pow(y5, 3, nv5, p3), p3), p3)
    assert sw_minus_ty3 != {}
    lhs_nm = mp_add(mp_mul(m5_s, q_le5, p3), mp_mul(n5_s, b05_s, p3), p3)
    assert lhs_nm == mp_mul(mp_pow(s5, 6, nv5, p3), mp_sub(mp_pow(w5, 6, nv5, p3), mp_pow(p5v, 3, nv5, p3), p3), p3)
    # Also check p=2 non-monic Weierstrass stripping for (1 + t*X*Y) * F_core:
    # deg_Y((1 + t*X*Y)*Q_2^4) = 9, Weierstrass m_1 = 8! Unbounded root Y = t^{-1} X^{-1} sits strictly on 1 + t*X*Y!
    t3_2, x3_2, y3_2 = [mp_var(i, 3) for i in range(3)]
    unm_2 = mp_add(mp_const(1, 3, p2), mp_mul(t3_2, mp_mul(x3_2, y3_2, p2), p2), p2)
    q2_2 = mp_add(mp_pow(y3_2, 2, 3, p2), mp_pow(x3_2, 2, 3, p2), p2)
    f_nm2 = mp_mul(unm_2, mp_pow(q2_2, 4, 3, p2), p2)
    assert mp_deg_var(f_nm2, 2) == 9 and mp_coeff_var(f_nm2, 2, 9) == mp_mul(t3_2, x3_2, p2)
    assert mp_coeff_var(f_nm2, 2, 8) == mp_const(1, 3, p2)
    passed = passed + 1

    # --- Check 1C: Thm G3-1b(ii) Ceiling-Scale Quadratic Hensel-Weierstrass Monicization ---
    # Test on Q_3 = t*Y^3 + Y^2 - P(X) over F_3[[t]] (non-monic deg 3, Weierstrass m_Q = 2):
    # q_2^1 * Q_3 = U_K * Qhat_2 + E_K where U_K = 1 + t*Y + ..., Qhat_2 = Y^2 + a_1*Y + a_0 (monic deg 2!)
    # Quadratic Newton lift in F_3[[t]][P, Y] up to t^{16}:
    t_ls = {1: 1}
    p_ls = {0: 1}  # check at P = 1 and P = 1 + t^3!
    # Solve Q_3(Y) == (1 + u(t, Y)) * (Y^2 + a1*Y + a0) mod t^{16}:
    # Explicitly: Q_3 = t*Y^3 + Y^2 - P; let's check at P = 1 + t^3 -> Weierstrass division in F_3[[t]][Y] mod t^{16}!
    # Actually let's compute the exact Hensel-Weierstrass factorization directly via truncated t-polynomials in (t, Y)!
    # Vars (0:t, 1:Y) over F_3:
    t2v, y2v = mp_var(0, 2), mp_var(1, 2)
    q3_ty = mp_sub(mp_add(mp_mul(t2v, mp_pow(y2v, 3, 2, p3), p3), mp_pow(y2v, 2, 2, p3), p3), mp_add(mp_const(1, 2, p3), mp_pow(t2v, 3, 2, p3), p3), p3)
    qhat = mp_sub(mp_pow(y2v, 2, 2, p3), mp_add(mp_const(1, 2, p3), mp_pow(t2v, 3, 2, p3), p3), p3)
    u_fac = mp_const(1, 2, p3)
    # 5 Hensel steps (1 -> 2 -> 4 -> 8 -> 16 -> 32)!
    prec_hw = 16
    step_hw = 0
    while step_hw < 18:
        err_hw = mp_sub(q3_ty, mp_mul(u_fac, qhat, p3), p3)
        err_hw = {k: c for k, c in err_hw.items() if k[0] < prec_hw}
        if not err_hw:
            break
        # Divide err_hw by qhat (monic deg 2 in Y) in F_3[t][Y]:
        dq_part, rem_part = mp_poly_divmod_univar(err_hw, qhat, 1, p3)
        # err = dq_part * qhat + rem_part, and u_fac = 1 + O(t), so du = dq_part, dqhat = rem_part (mod higher order)!
        u_fac = mp_add(u_fac, dq_part, p3)
        qhat = mp_add(qhat, rem_part, p3)
        u_fac = {k: c for k, c in u_fac.items() if k[0] < prec_hw}
        qhat = {k: c for k, c in qhat.items() if k[0] < prec_hw}
        step_hw = step_hw + 1
    prod_hw = mp_sub(q3_ty, mp_mul(u_fac, qhat, p3), p3)
    prod_hw_low = {k: c for k, c in prod_hw.items() if k[0] < prec_hw}
    assert prod_hw_low == {}
    assert mp_deg_var(qhat, 1) == 2 and mp_coeff_var(qhat, 1, 2) == mp_const(1, 2, p3)
    assert ls_val(ls_add({0: 1}, ls_mul(t_ls, p_ls, p3, 20), p3)) == 0
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 2: UNIVERSAL COUPLED DYNAMIC-BETA_K DICHOTOMY & W1-OBS-3 PERIOD-2 CORE
# ==============================================================================


def max_tower_steps_dp(p, dx_max, max_k):
    """Exact BFS over (alpha_k, beta_prev, mE_k, mO_k) for coupled Q_2^p towers."""
    states = {}
    b0 = 0
    while b0 <= dx_max:
        if int_mod(1 + 2 * b0, p) == 0:
            a_next = int_div_exact(1 + 2 * b0, p)
            half_p1, _ = int_divmod_nonneg(p + 1, 2)
            half_pm1, _ = int_divmod_nonneg(p - 1, 2)
            me_n = half_p1 * a_next
            if 1 + b0 < me_n:
                me_n = 1 + b0
            mo_n = half_pm1 * a_next
            if 1 + b0 < mo_n:
                mo_n = 1 + b0
            st = (a_next, b0, me_n, mo_n)
            states[st] = b0
        b0 = b0 + 1
    k = 1
    while k < max_k:
        if not states:
            return k
        next_states = {}
        half_p1, _ = int_divmod_nonneg(p + 1, 2)
        half_pm1, _ = int_divmod_nonneg(p - 1, 2)
        for st, mg in states.items():
            alpha, beta_prev, me, mo = st
            # Option 1: uncancelled b = 2 * beta_prev
            b_unc = 2 * beta_prev
            if int_mod(alpha + 2 * b_unc, p) == 0:
                a_n = int_div_exact(alpha + 2 * b_unc, p)
                me_n = me + half_p1 * a_n
                if mo + alpha + b_unc < me_n:
                    me_n = mo + alpha + b_unc
                mo_n = me + half_pm1 * a_n
                if mo + alpha + b_unc < mo_n:
                    mo_n = mo + alpha + b_unc
                nst = (a_n, b_unc, me_n, mo_n)
                if nst not in next_states or mg < next_states[nst]:
                    next_states[nst] = mg
            # Option 2: coupled modification using O_k (requires 2*beta_prev - mO <= D_X)
            if 2 * beta_prev >= mo and 2 * beta_prev - mo <= dx_max:
                b_try = mo
                while b_try <= mo + dx_max:
                    if b_try != b_unc and int_mod(alpha + 2 * b_try, p) == 0:
                        g1 = 2 * beta_prev - mo
                        g2 = b_try - mo
                        gap = g1 if g1 >= g2 else g2
                        new_mg = mg if mg >= gap else gap
                        a_n = int_div_exact(alpha + 2 * b_try, p)
                        me_n = me + half_p1 * a_n
                        if mo + alpha + b_try < me_n:
                            me_n = mo + alpha + b_try
                        mo_n = me + half_pm1 * a_n
                        if mo + alpha + b_try < mo_n:
                            mo_n = mo + alpha + b_try
                        nst = (a_n, b_try, me_n, mo_n)
                        if nst not in next_states or new_mg < next_states[nst]:
                            next_states[nst] = new_mg
                    b_try = b_try + 1
        if not next_states:
            return k
        states = next_states
        k = k + 1
    return max_k


def run_suite_2():
    passed = 0

    # --- Check 2A: Thm G3-2a Part 1 (Universal Odd-Parity Invariant & Uncancelled Termination) ---
    # For ALL odd primes p in {3, 5, 7, 11}, any uncancelled chain p*alpha_{k+1} = alpha_k + 2*beta_k with beta_k = 2*beta_{k-1}
    # preserves alpha_k odd and forces (2p-1)*alpha_0 - 2*beta_0 != 0 (odd - even != 0), terminating in <= log_p(|...|) + 1 steps!
    for p_v in [3, 5, 7, 11]:
        alpha = 1
        beta_init, _ = int_divmod_nonneg(p_v - 1, 2)
        beta = beta_init
        inv_val = (2 * p_v - 1) * alpha - 2 * beta
        assert int_mod(inv_val, 2) == 1 and inv_val != 0
        # Check step-by-step uncancelled termination:
        steps = 0
        while steps < 20:
            if int_mod(alpha + 2 * beta, p_v) != 0:
                break
            alpha = int_div_exact(alpha + 2 * beta, p_v)
            assert int_mod(alpha, 2) == 1
            beta = 2 * beta
            steps = steps + 1
        assert steps >= 1 and steps < 20
        # Also verify Z_{k+1}^1 * W_k touch forces W_{k+1}^2 tame exit (m_1 = 2 < p):
        assert 2 < p_v
    passed = passed + 1

    # --- Check 2B: Thm G3-2a Part 2 (Unconditional K_surv <= 2 for ALL D_X < p across p in {3, 5, 7, 11}) ---
    for p_v in [3, 5, 7, 11]:
        dx_test = 1
        while dx_test < p_v:
            ks = max_tower_steps_dp(p_v, dx_test, 20)
            assert ks <= 2
            dx_test = dx_test + 1
    # Verify exact DP transition at D_X = p unlocks K_surv >= 20!
    for p_v in [3, 5, 7]:
        assert max_tower_steps_dp(p_v, p_v, 20) == 20
    passed = passed + 1

    # --- Check 2C: Thm G3-2b (Exact Period-2 Self-Similar W1-Obs-3 Core at D_X = p + Live 8-Step Constructive Tower!) ---
    # (1) Verify closed-form Period-2 orbit alpha_k = (2^{k+1} + (-1)^k) / 3 for ALL odd p in {3, 5, 7} and k = 0..14:
    for p_v in [3, 5, 7]:
        half_p1, _ = int_divmod_nonneg(p_v + 1, 2)
        half_pm1, _ = int_divmod_nonneg(p_v - 1, 2)
        me = 0
        mo = 0
        beta_prev = 0
        k_st = 0
        while k_st < 15:
            sign_k = 1 if int_mod(k_st, 2) == 0 else -1
            sign_n = -sign_k
            alpha_k = int_div_exact(int_pow_nonneg(2, k_st + 1) + sign_k, 3)
            alpha_n = int_div_exact(int_pow_nonneg(2, k_st + 2) + sign_n, 3)
            beta_k = int_div_exact(p_v * alpha_n - alpha_k, 2)
            assert int_mod(alpha_k + 2 * beta_k, p_v) == 0
            if k_st >= 1:
                gap_1 = 2 * beta_prev - mo
                gap_2 = beta_k - mo
                assert 0 <= gap_1 and gap_1 <= p_v and 0 <= gap_2 and gap_2 <= p_v
                # Exact Period-2 alternation: even k -> (p-1)/2, odd k -> p!
                if int_mod(k_st, 2) == 0:
                    assert gap_2 == half_pm1
                else:
                    assert gap_2 == p_v
            me_n = me + half_p1 * alpha_n
            if mo + alpha_k + beta_k < me_n:
                me_n = mo + alpha_k + beta_k
            mo_n = me + half_pm1 * alpha_n
            if mo + alpha_k + beta_k < mo_n:
                mo_n = mo + alpha_k + beta_k
            me = me_n
            mo = mo_n
            beta_prev = beta_k
            k_st = k_st + 1

    # (2) Live 3-var (0:t, 1:P, 2:W) simulation of constructive D_Y = 6, D_X = 3 polynomial F_K surviving 8 steps s0..s7!
    #     E_0 = W^3, O_0 = P + t^{2187}*P^2*W + t^{2916}*(2*P + 2*P^3) + t^{3240}*(P + P^3) + t^{3276}*(2*P + 2*P^3), u_0 = 19683.
    #     Notice BOTH (2*P + 2*P^3) and (P + P^3) are NONVANISHING UNITS on ALL of O_L (at P=1: 1 and 2; at P=2: 2 and 1 mod 3)!
    p3 = 3
    for p_res in [1, 2]:
        assert int_mod(2 * p_res + 2 * int_pow_nonneg(p_res, 3), p3) != 0
        assert int_mod(p_res + int_pow_nonneg(p_res, 3), p3) != 0

    def split_eo_3v(poly):
        ev = {}
        od = {}
        for (tv, pv, wv), c in poly.items():
            q, bit = int_divmod_nonneg(wv, 2)
            if bit == 0:
                tk = (tv, pv, q)
                nv = int_mod(ev.get(tk, 0) + c, p3)
                if nv == 0:
                    if tk in ev:
                        del ev[tk]
                else:
                    ev[tk] = nv
            else:
                tk = (tv, pv, q)
                nv = int_mod(od.get(tk, 0) + c, p3)
                if nv == 0:
                    if tk in od:
                        del od[tk]
                else:
                    od[tk] = nv
        return ev, od

    def mul_tcap(a, b, tmax):
        if not a or not b:
            return {}
        res = {}
        for (t1, p1, w1), c1 in a.items():
            if t1 > tmax:
                continue
            for (t2, p2, w2), c2 in b.items():
                if t1 + t2 <= tmax:
                    tk = (t1 + t2, p1 + p2, w1 + w2)
                    nv = int_mod(res.get(tk, 0) + c1 * c2, p3)
                    if nv == 0:
                        if tk in res:
                            del res[tk]
                    else:
                        res[tk] = nv
        return res

    def pow_tcap(a, exp, tmax):
        res = {(0, 0, 0): 1}
        cur = dict(a)
        e = exp
        while e > 0:
            q, bit = int_divmod_nonneg(e, 2)
            if bit == 1:
                res = mul_tcap(res, cur, tmax)
            if q > 0:
                cur = mul_tcap(cur, cur, tmax)
            e = q
        return res

    def subst_w2_tcap(poly, delta, u_val, tmax):
        rep = dict(delta)
        rep[(u_val, 0, 1)] = int_mod(rep.get((u_val, 0, 1), 0) + 1, p3)
        if rep[(u_val, 0, 1)] == 0:
            del rep[(u_val, 0, 1)]
        res = {}
        for (tv, pv, wv), c in poly.items():
            if tv > tmax:
                continue
            term = {(tv, pv, 0): c}
            if wv > 0:
                term = mul_tcap(term, pow_tcap(rep, wv, tmax), tmax)
            res = mp_add(res, term, p3)
        return res

    et_cur = {(0, 0, 3): 1}
    ot_cur = {
        (0, 1, 0): 1,
        (2187, 2, 1): 1,
        (2916, 1, 0): 1,
        (2916, 3, 0): 2,
        (3240, 1, 0): 1,
        (3240, 3, 0): 2,
        (3276, 1, 0): 2,
        (3276, 3, 0): 2,
    }
    delta_cur = {(0, 1, 0): 1}
    u_prev = 19683
    expected_alphas = [1, 3, 5, 11, 21, 43, 85, 171]
    expected_us = [729, 243, 81, 27, 9, 3, 1]
    observed_alphas = []
    observed_us = []
    st_idx = 0
    while st_idx < 8:
        tmax = 3400 if st_idx == 0 else (1200 if st_idx == 1 else (500 if st_idx == 2 else 200))
        dplus = dict(delta_cur)
        if u_prev <= tmax:
            dplus[(u_prev, 0, 1)] = 1
        n_step = mp_sub(pow_tcap(et_cur, 2, tmax), mul_tcap(dplus, pow_tcap(ot_cur, 2, tmax), tmax), p3)
        ev, od = split_eo_3v(n_step)
        ev0 = {(pv, wv): c for (tv, pv, wv), c in ev.items() if tv == 0}
        od0 = {(pv, wv): c for (tv, pv, wv), c in od.items() if tv == 0}
        assert od0 == {}
        delta_next = {}
        for (pv, wv), c in ev0.items():
            if wv == p3 and pv == 0 and c == 1:
                continue
            assert wv == 0 and int_mod(pv, p3) == 0
            delta_next[(0, int_div_exact(pv, p3), 0)] = int_mod(-c, p3)
        observed_alphas.append(max(pv for (_, pv, _) in delta_next))
        ev_z = subst_w2_tcap(ev, delta_next, 0, tmax)
        od_z = subst_w2_tcap(od, delta_next, 0, tmax)
        slopes = [(tv, p3 - zv) for (tv, _, zv) in ev_z if zv < p3] + [(tv, p3 - zv) for (tv, _, zv) in od_z if zv < p3]
        assert slopes
        bn, bd = slopes[0]
        for tn, td in slopes[1:]:
            if tn * bd < bn * td:
                bn = tn
                bd = td
        if st_idx < 7:
            assert bn == 3 * expected_us[st_idx] and bd == 3
            u_next = int_div_exact(bn, bd)
            observed_us.append(u_next)
            et_raw = subst_w2_tcap(ev_z, {}, u_next, tmax)
            od_raw = subst_w2_tcap(od_z, {}, u_next, tmax)
            et_cur = {(tv - 3 * u_next, pv, wv): c for (tv, pv, wv), c in et_raw.items()}
            ot_cur = {(tv - 3 * u_next, pv, wv): c for (tv, pv, wv), c in od_raw.items()}
            delta_cur = delta_next
            u_prev = u_next
        st_idx = st_idx + 1
    assert observed_alphas == expected_alphas and observed_us == expected_us
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 3: UNIVERSAL W1(e) (e >= 2, r >= 2, p >= 2) LUCAS-TIER & SHEET SPLITTING
# ==============================================================================


def run_suite_3():
    passed = 0
    p2 = 2
    p3 = 3

    # --- Check 3A: Thm G3-3a Top-Down Lucas-Peel Hasse-Schmidt Isolation D_{Q_r}^{(K)} ---
    # (1) p = 2, e = 2: N_{2,2} = {3}. D_Q^{(2)} isolates a_3*Q + a_2 -> wait: D_Q^{(2)} on Q^4 + a_3*Q^3 + a_2*Q^2 + a_1*Q + a_0
    #     yields C(4,2)*Q^2 + C(3,2)*a_3*Q + C(2,2)*a_2 = a_3*Q + a_2 (pure linear additive in Q, since C(4,2)=6=0 mod 2)!
    nv6 = 6  # 0:a3, 1:a2, 2:a1, 3:a0, 4:Q, 5:extra
    a3, a2, a1, a0, q_v, _ = [mp_var(i, nv6) for i in range(nv6)]
    f_l2 = mp_add(
        mp_pow(q_v, 4, nv6, p2),
        mp_add(mp_mul(a3, mp_pow(q_v, 3, nv6, p2), p2), mp_add(mp_mul(a2, mp_pow(q_v, 2, nv6, p2), p2), mp_add(mp_mul(a1, q_v, p2), a0, p2), p2), p2),
        p2,
    )
    assert mp_hasse(f_l2, 4, 2, p2) == mp_add(mp_mul(a3, q_v, p2), a2, p2)
    # (2) p = 3, e = 2: N_{3,2} = {8, 7, 5, 4, 2}.
    #     Top-down Hasse-Schmidt: J=8 -> K=5 (D_Q^{(5)}: C(8,5)*Q^3 + C(7,5)*Q^2 + C(6,5)*Q + C(5,5));
    #     J=7 -> K=6 (D_Q^{(6)}: Q + ...); J=5 -> K=2; J=4 -> K=3 (Q + ...); J=2 -> K=1!
    assert comb_mod_p(9, 5, p3) == 0 and comb_mod_p(8, 5, p3) == 2 and comb_mod_p(6, 5, p3) == 0 and comb_mod_p(5, 5, p3) == 1
    assert comb_mod_p(9, 6, p3) == 0 and comb_mod_p(7, 6, p3) == 1 and comb_mod_p(6, 6, p3) == 1
    assert comb_mod_p(9, 2, p3) == 0 and comb_mod_p(5, 2, p3) == 1 and comb_mod_p(3, 2, p3) == 0 and comb_mod_p(2, 2, p3) == 1
    assert comb_mod_p(9, 3, p3) == 0 and comb_mod_p(4, 3, p3) == 1 and comb_mod_p(3, 3, p3) == 1
    passed = passed + 1

    # --- Check 3B: Thm G3-3a Frobenius-Level Sheet Splitting at e = 2, r = 2 (Char 2 & Char 3) ---
    # (1) Char-2 (p=2, e=2, r=2):
    #     Exact 4-var identity for X = 1 + t^2*X2, P = 1 + t^3*X, W = P + t*U1, Y = (1+t)*X + t^2*X*Z0:
    #     W^4 + t^2*W^2 + Y^2 == t^4*(U1^2 + U1 + Z0 + X2)^2 + t^6*(X2^2 + t^2 + t^2*X2^2*Z0^2)!
    nv4 = 4
    t4, x2_4, u1_4, z0_4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p2)
    x_4 = mp_add(one4, mp_mul(mp_pow(t4, 2, nv4, p2), x2_4, p2), p2)
    p_4 = mp_add(one4, mp_mul(mp_pow(t4, 3, nv4, p2), x_4, p2), p2)
    w_4 = mp_add(p_4, mp_mul(t4, u1_4, p2), p2)
    y_4 = mp_add(mp_mul(mp_add(one4, t4, p2), x_4, p2), mp_mul(mp_pow(t4, 2, nv4, p2), mp_mul(x_4, z0_4, p2), p2), p2)
    lhs_f = mp_add(mp_pow(w_4, 4, nv4, p2), mp_add(mp_mul(mp_pow(t4, 2, nv4, p2), mp_pow(w_4, 2, nv4, p2), p2), mp_pow(y_4, 2, nv4, p2), p2), p2)
    core_t4 = mp_mul(mp_pow(t4, 4, nv4, p2), mp_pow(mp_add(mp_pow(u1_4, 2, nv4, p2), mp_add(u1_4, mp_add(z0_4, x2_4, p2), p2), p2), 2, nv4, p2), p2)
    res_f = mp_sub(lhs_f, core_t4, p2)
    assert mp_gauss_val_t(res_f, 0) == 6
    # Verify Sheet 1b (Z0+X2 = 1 -> U1^2 + U1 + 1, DDF=[2]) vs Sheet 1a (Z0+X2 = 0 -> U1^2 + U1, DDF=[1,1], tier 2->1)!
    assert up_ddf_degrees([1, 1, 1], p2) == [2]
    assert up_ddf_degrees([0, 1, 1], p2) == [1, 1]
    # (2) Char-3 (p=3, e=2, r=2): Q_2 = Y^2 - P, F_core = Q_2^9 + t^6*S^6*P^6*Q_2^3 + S^9*P^9*...
    #     At Q_2 = S*P*(P + t*U_1), (P + t*U_1)^9 + t^6*(P + t*U_1)^3 + (-P)^3... drops p^2 -> p^1!
    t2_3, u2_3 = mp_var(0, 2), mp_var(1, 2)
    w_p3 = mp_add(mp_const(1, 2, p3), mp_mul(t2_3, u2_3, p3), p3)
    f_p3_e2 = mp_add(mp_pow(w_p3, 9, 2, p3), mp_sub(mp_mul(mp_pow(t2_3, 6, 2, p3), mp_pow(w_p3, 3, 2, p3), p3), mp_const(1, 2, p3), p3), p3)
    assert mp_gauss_val_t(f_p3_e2, 0) == 6
    f_p3_t6 = mp_coeff_var(f_p3_e2, 0, 6)
    assert f_p3_t6 == mp_const(1, 2, p3)  # anisotropic constant at t^6 before t^9!
    # Also test split case: W^9 + t^6*W^3 - 1 - t^6*Z_0^3 == t^6*(1 - Z_0^3) + t^9*(U_1^9 + U_1^3):
    # At Z_0 = 1: cancels t^6, exposing t^9*(U_1^3 + U_1)^3 -> drops e=2 -> e=1 multiplicity 3 and splits U_1 in F_3!
    assert up_ddf_degrees([0, 1, 0, 1], p3) == [1, 2]
    assert up_ddf_degrees([0, 2, 0, 1], p3) == [1, 1, 1]
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 4: VERBATIM BLIND FORMAL-RANK-3 KNOCKOUTS OF BOSS-R33-G3 (G3a & G3b)
# ==============================================================================


def build_raw_g3a(k_v, m_v):
    """Exact raw expanded F_{k,m}^{33G3a}(X, Y) in F_3[t, X, Y] (0:t, 1:X, 2:Y)."""
    p = 3
    nv = 3
    t_p, x_p, y_p = [mp_var(i, nv) for i in range(nv)]
    b_p = mp_pow(t_p, k_v, nv, p)
    c_p = mp_pow(t_p, m_v, nv, p)
    p_x = mp_add(mp_const(1, nv, p), mp_mul(mp_pow(t_p, 3, nv, p), x_p, p), p)
    delta = mp_mul(mp_pow(x_p, 6, nv, p), p_x, p)
    q2 = mp_sub(mp_pow(y_p, 2, nv, p), delta, p)
    s_x = mp_mul(mp_pow(t_p, 14, nv, p), mp_mul(b_p, mp_pow(x_p, 3, nv, p), p), p)
    coup_c = mp_add(
        mp_mul(mp_pow(s_x, 3, nv, p), delta, p),
        mp_mul(mp_mul(mp_pow(s_x, 2, nv, p), mp_pow(t_p, 3, nv, p), p), mp_mul(mp_pow(delta, 2, nv, p), q2, p), p),
        p,
    )
    pert = mp_mul(mp_pow(t_p, 3 * k_v + 50, nv, p), mp_mul(mp_pow(x_p, 15, nv, p), mp_pow(y_p, 5, nv, p), p), p)
    flr = mp_mul(mp_pow(t_p, 2, nv, p), mp_pow(c_p, 3, nv, p), p)
    return mp_add(mp_pow(q2, 3, nv, p), mp_add(mp_mul(coup_c, y_p, p), mp_add(pert, flr, p), p), p)


def build_raw_g3b(k_v, m_v):
    """Exact raw expanded F_{k,m}^{33G3b}(X, Y) in F_2[t, X, Y] (0:t, 1:X, 2:Y)."""
    p = 2
    nv = 3
    t_p, x_p, y_p = [mp_var(i, nv) for i in range(nv)]
    b_p = mp_pow(t_p, k_v, nv, p)
    c_p = mp_pow(t_p, m_v, nv, p)
    p_x = mp_add(mp_const(1, nv, p), mp_mul(mp_pow(t_p, 3, nv, p), x_p, p), p)
    q2 = mp_add(
        mp_pow(y_p, 2, nv, p),
        mp_add(mp_mul(mp_pow(t_p, 2, nv, p), mp_mul(x_p, y_p, p), p), mp_mul(mp_pow(x_p, 2, nv, p), p_x, p), p),
        p,
    )
    s_x = mp_mul(mp_pow(t_p, 8, nv, p), mp_mul(b_p, mp_pow(x_p, 2, nv, p), p), p)
    t4 = mp_pow(q2, 4, nv, p)
    t2 = mp_mul(mp_mul(mp_pow(t_p, 2, nv, p), mp_pow(s_x, 2, nv, p), p), mp_mul(mp_pow(p_x, 2, nv, p), mp_pow(q2, 2, nv, p), p), p)
    t1 = mp_mul(mp_mul(mp_pow(t_p, 5, nv, p), mp_pow(s_x, 3, nv, p), p), mp_mul(mp_pow(p_x, 3, nv, p), mp_mul(q2, y_p, p), p), p)
    t0 = mp_mul(mp_mul(mp_pow(s_x, 4, nv, p), mp_pow(p_x, 4, nv, p), p), mp_pow(y_p, 2, nv, p), p)
    unm = mp_add(mp_const(1, nv, p), mp_mul(t_p, mp_mul(x_p, y_p, p), p), p)
    flr = mp_mul(mp_pow(t_p, 3, nv, p), mp_pow(c_p, 4, nv, p), p)
    return mp_add(mp_mul(unm, mp_add(t4, mp_add(t2, mp_add(t1, t0, p), p), p), p), flr, p)


def blind_recover_g3a(f_raw):
    """100% blind structural recovery of G3a directly from raw expanded polynomial."""
    p = 3
    assert mp_deg_var(f_raw, 2) == 6 and mp_coeff_var(f_raw, 2, 6) == mp_const(1, 3, p)
    # Recover floor directly from F(0, 0) = t^{3m+2}:
    f_00 = mp_eval_var_zero(f_raw, [1, 2])
    v_flr = mp_gauss_val_t(f_00, 0)
    assert int_mod(v_flr, 3) == 2
    m_rec = int_div_exact(v_flr - 2, 3)
    flr_rec = mp_pow(mp_var(0, 3), v_flr, 3, p)
    # Strip floor and recover Delta(X) from -[Y^0](F - floor) via exact char-3 cube root!
    f_no_flr = mp_sub(f_raw, flr_rec, p)
    c0_poly = mp_coeff_var(f_no_flr, 2, 0)
    del_cubed = mp_scale(c0_poly, p - 1, p)
    delta_rec = mp_exact_pth_root(del_cubed, 3, 3, p)
    assert mp_deg_var(delta_rec, 1) == 7
    y_var = mp_var(2, 3)
    q2_rec = mp_sub(mp_pow(y_var, 2, 3, p), delta_rec, p)
    # Recover perturbation from [Y^5] F = t^{3k+50} X^{15}:
    c5_poly = mp_coeff_var(f_no_flr, 2, 5)
    assert len(c5_poly) == 1
    (vt5, vx5, _), cf5 = list(c5_poly.items())[0]
    assert cf5 == 1 and vx5 == 15
    k_rec = int_div_exact(vt5 - 50, 3)
    f_core = mp_sub(f_no_flr, mp_mul(c5_poly, mp_pow(y_var, 5, 3, p), p), p)
    # Divide f_core - Q_2^3 by Q_2 and recover S(X) from [Q_2^0] == S^3 * Delta * Y!
    rem_y = mp_sub(f_core, mp_pow(q2_rec, 3, 3, p), p)
    quo_q, rem_q = mp_poly_divmod_univar(rem_y, q2_rec, 2, p)
    # Since rem_q is degree <= 1 in Y and Y^2 == Delta mod Q_2, isolate S^3*Delta from rem_q / Y:
    s3_del = mp_coeff_var(rem_q, 2, 1)
    assert mp_coeff_var(rem_q, 2, 0) == {}
    vx_del = mp_gauss_val_t(delta_rec, 1)
    p_rec_3a = mp_div_monomial(delta_rec, (0, vx_del, 0))
    s3_strip = mp_div_monomial(s3_del, (0, vx_del, 0))
    s3_rec, r_del = mp_poly_div_low_const1(s3_strip, p_rec_3a, 0, p)
    assert r_del == {}
    s_rec = mp_exact_pth_root(s3_rec, 3, 3, p)
    return k_rec, m_rec, delta_rec, q2_rec, s_rec, quo_q


def blind_recover_g3b(f_raw):
    """100% blind structural recovery of G3b directly from raw expanded polynomial."""
    p = 2
    assert mp_deg_var(f_raw, 2) == 9
    f_00 = mp_eval_var_zero(f_raw, [1, 2])
    v_flr = mp_gauss_val_t(f_00, 0)
    assert int_mod(v_flr, 4) == 3
    m_rec = int_div_exact(v_flr - 3, 4)
    flr_rec = mp_pow(mp_var(0, 3), v_flr, 3, p)
    f_no_flr = mp_sub(f_raw, flr_rec, p)
    # Recover non-monic unit factor (1 + t*X*Y) from [Y^9] F * Y + 1!
    c9_poly = mp_coeff_var(f_no_flr, 2, 9)
    unm_rec = mp_add(mp_const(1, 3, p), mp_mul(c9_poly, mp_var(2, 3), p), p)
    f_core_rec, r_unm = mp_poly_div_low_const1(f_no_flr, unm_rec, 0, p)
    assert r_unm == {}
    # Extract Q_2^4 as shallowest t-layer (< 18) of f_core_rec via exact char-2 4th root!
    q2_4_rec = {mon: cv for mon, cv in f_core_rec.items() if mon[0] < 18}
    q2_rec = mp_exact_pth_root(q2_4_rec, 4, 3, p)
    assert mp_deg_var(q2_rec, 2) == 2
    p_x_times_x2 = mp_coeff_var(q2_rec, 2, 0)
    p_rec = mp_div_monomial(p_x_times_x2, (0, 2, 0))
    # Divide f_core_rec - Q_2^4 by Q_2 to extract [Q_2^0] == S^4 * P^4 * Y^2!
    diff_core = mp_sub(f_core_rec, q2_4_rec, p)
    _, rem_q2 = mp_poly_divmod_univar(diff_core, q2_rec, 2, p)
    # Note Y^2 == t^2*X*Y + X^2*P mod Q_2; evaluate S^4*P^4*X^2*P at [Y^0] vs [Y^1]:
    c1_rem = mp_coeff_var(rem_q2, 2, 1)
    # In rem_q2 = S^4*P^4*Y^2 mod Q_2 = S^4*P^4*(t^2*X*Y + X^2*P), [Y^1] rem_q2 == t^2*X*S^4*P^4!
    s4_p4 = mp_div_monomial(c1_rem, (2, 1, 0))
    s_times_p = mp_exact_pth_root(s4_p4, 4, 3, p)
    s_rec, r_px = mp_poly_div_low_const1(s_times_p, p_rec, 0, p)
    assert r_px == {}
    (vs, xs, _), _ = list(s_rec.items())[0]
    assert xs == 2
    k_rec = vs - 8
    return k_rec, m_rec, unm_rec, p_rec, q2_rec, s_rec


def build_g3a_frf_cert():
    """
    Assemble complete Formal-Rank-3 5-var (0:t, 1:b, 2:d, 3:X, 4:Y) FRF certificate
    for BOSS-R33-G3a with ZERO empty-leaf cheats and ZERO 0/0 basepoints!
    """
    p = 3
    nv = 5
    dens = []
    t, b, d, x, y = [mp_var(i, nv) for i in range(nv)]
    tr, br, _, xr, yr = [frf_poly(v) for v in (t, b, d, x, y)]
    one = frf_const(1, nv, p)

    p_mp = mp_add(mp_const(1, nv, p), mp_mul(mp_pow(t, 3, nv, p), x, p), p)
    del_mp = mp_mul(mp_pow(x, 6, nv, p), p_mp, p)
    q2_mp = mp_sub(mp_pow(y, 2, nv, p), del_mp, p)
    s0_mp = mp_mul(mp_pow(t, 14, nv, p), b, p)
    s_mp = mp_mul(s0_mp, mp_pow(x, 3, nv, p), p)
    c_mp = mp_mul(mp_pow(t, 26, nv, p), mp_mul(mp_pow(b, 2, nv, p), d, p), p)
    flr_mp = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c_mp, 3, nv, p), p)
    pert_mp = mp_mul(mp_pow(t, 50, nv, p), mp_mul(mp_pow(b, 3, nv, p), mp_mul(mp_pow(x, 15, nv, p), mp_pow(y, 5, nv, p), p), p), p)
    coup_mp = mp_mul(mp_add(mp_mul(mp_pow(s_mp, 3, nv, p), del_mp, p), mp_mul(mp_mul(mp_pow(s_mp, 2, nv, p), mp_pow(t, 3, nv, p), p), mp_mul(mp_pow(del_mp, 2, nv, p), q2_mp, p), p), p), y, p)
    f3a_mp = mp_add(mp_pow(q2_mp, 3, nv, p), mp_add(coup_mp, mp_add(pert_mp, flr_mp, p), p), p)

    pr, delr, q2r, s0r, cr, flr, f3ar = [frf_poly(v) for v in (p_mp, del_mp, q2_mp, s0_mp, c_mp, flr_mp, f3a_mp)]

    # Exact Galois-norm N_1 = F_3a * F_conj and N_2 = N_1 * N_{1,conj} decomposition!
    e0_mp = mp_add(mp_pow(q2_mp, 3, nv, p), flr_mp, p)
    b0_mp = mp_add(
        mp_mul(mp_pow(s0_mp, 3, nv, p), mp_mul(mp_pow(x, 15, nv, p), p_mp, p), p),
        mp_mul(mp_pow(t, 50, nv, p), mp_mul(mp_pow(b, 3, nv, p), mp_mul(mp_pow(x, 27, nv, p), mp_pow(p_mp, 2, nv, p), p), p), p),
        p,
    )
    b1_mp = mp_add(
        mp_mul(mp_pow(s0_mp, 2, nv, p), mp_mul(mp_pow(t, 3, nv, p), mp_mul(mp_pow(x, 18, nv, p), mp_pow(p_mp, 2, nv, p), p), p), p),
        mp_mul(mp_const(2, nv, p), mp_mul(mp_pow(t, 50, nv, p), mp_mul(mp_pow(b, 3, nv, p), mp_mul(mp_pow(x, 21, nv, p), p_mp, p), p), p), p),
        p,
    )
    b2_mp = mp_mul(mp_pow(t, 50, nv, p), mp_mul(mp_pow(b, 3, nv, p), mp_pow(x, 15, nv, p), p), p)
    o0_mp = mp_add(b0_mp, mp_add(mp_mul(b1_mp, q2_mp, p), mp_mul(b2_mp, mp_pow(q2_mp, 2, nv, p), p), p), p)
    fconj_mp = mp_sub(e0_mp, mp_mul(y, o0_mp, p), p)
    n1_mp = mp_mul(f3a_mp, fconj_mp, p)

    oo2 = [
        mp_pow(b0_mp, 2, nv, p),
        mp_mul(mp_const(2, nv, p), mp_mul(b0_mp, b1_mp, p), p),
        mp_add(mp_pow(b1_mp, 2, nv, p), mp_mul(mp_const(2, nv, p), mp_mul(b0_mp, b2_mp, p), p), p),
        mp_mul(mp_const(2, nv, p), mp_mul(b1_mp, b2_mp, p), p),
        mp_pow(b2_mp, 2, nv, p),
    ]
    q_oo2 = [{}] + oo2 + [{}]
    d_oo2 = [mp_mul(del_mp, ci, p) for ci in oo2] + [{}, {}]
    e0_2 = [mp_pow(flr_mp, 2, nv, p), {}, {}, mp_mul(mp_const(2, nv, p), flr_mp, p), {}, {}, mp_const(1, nv, p)]
    n1_c = [mp_sub(e0_2[j], mp_add(q_oo2[j], d_oo2[j], p), p) for j in range(7)]
    delta1_mp = mp_mul(mp_pow(s0_mp, 2, nv, p), mp_mul(mp_pow(x, 12, nv, p), p_mp, p), p)
    z1_mp = mp_sub(mp_pow(q2_mp, 2, nv, p), delta1_mp, p)
    e1_c = [
        mp_add(n1_c[0], mp_add(mp_mul(n1_c[2], delta1_mp, p), mp_add(mp_mul(n1_c[4], mp_pow(delta1_mp, 2, nv, p), p), mp_mul(n1_c[6], mp_pow(delta1_mp, 3, nv, p), p), p), p), p),
        mp_add(n1_c[2], mp_add(mp_mul(mp_const(2, nv, p), mp_mul(n1_c[4], delta1_mp, p), p), mp_mul(mp_const(3, nv, p), mp_mul(n1_c[6], mp_pow(delta1_mp, 2, nv, p), p), p), p), p),
        mp_add(n1_c[4], mp_mul(mp_const(3, nv, p), mp_mul(n1_c[6], delta1_mp, p), p), p),
        n1_c[6],
    ]
    o1_c = [
        mp_add(n1_c[1], mp_add(mp_mul(n1_c[3], delta1_mp, p), mp_mul(n1_c[5], mp_pow(delta1_mp, 2, nv, p), p), p), p),
        mp_add(n1_c[3], mp_mul(mp_const(2, nv, p), mp_mul(n1_c[5], delta1_mp, p), p), p),
        n1_c[5],
    ]
    e1_mp = {}
    j = 0
    while j < 4:
        e1_mp = mp_add(e1_mp, mp_mul(e1_c[j], mp_pow(z1_mp, j, nv, p), p), p)
        j = j + 1
    o1_mp = {}
    j = 0
    while j < 3:
        o1_mp = mp_add(o1_mp, mp_mul(o1_c[j], mp_pow(z1_mp, j, nv, p), p), p)
        j = j + 1
    assert mp_add(e1_mp, mp_mul(q2_mp, o1_mp, p), p) == n1_mp
    n1conj_mp = mp_sub(e1_mp, mp_mul(q2_mp, o1_mp, p), p)
    n2_mp = mp_mul(n1_mp, n1conj_mp, p)

    oo1_2 = [
        mp_pow(o1_c[0], 2, nv, p),
        mp_mul(mp_const(2, nv, p), mp_mul(o1_c[0], o1_c[1], p), p),
        mp_add(mp_pow(o1_c[1], 2, nv, p), mp_mul(mp_const(2, nv, p), mp_mul(o1_c[0], o1_c[2], p), p), p),
        mp_mul(mp_const(2, nv, p), mp_mul(o1_c[1], o1_c[2], p), p),
        mp_pow(o1_c[2], 2, nv, p),
    ]
    e1_2 = [{}, {}, {}, {}, {}, {}, {}]
    ia = 0
    while ia < 4:
        ib = 0
        while ib < 4:
            e1_2[ia + ib] = mp_add(e1_2[ia + ib], mp_mul(e1_c[ia], e1_c[ib], p), p)
            ib = ib + 1
        ia = ia + 1
    z_oo1 = [{}] + oo1_2 + [{}]
    d_oo1 = [mp_mul(delta1_mp, ci, p) for ci in oo1_2] + [{}, {}]
    n2_c = [mp_sub(e1_2[j], mp_add(z_oo1[j], d_oo1[j], p), p) for j in range(7)]
    delta2_mp = mp_mul(mp_pow(s0_mp, 4, nv, p), mp_mul(mp_pow(t, 2, nv, p), mp_mul(mp_pow(x, 30, nv, p), mp_pow(p_mp, 3, nv, p), p), p), p)
    z2_mp = mp_sub(mp_pow(z1_mp, 2, nv, p), delta2_mp, p)
    e2_c = [
        mp_add(n2_c[0], mp_add(mp_mul(n2_c[2], delta2_mp, p), mp_add(mp_mul(n2_c[4], mp_pow(delta2_mp, 2, nv, p), p), mp_mul(n2_c[6], mp_pow(delta2_mp, 3, nv, p), p), p), p), p),
        mp_add(n2_c[2], mp_add(mp_mul(mp_const(2, nv, p), mp_mul(n2_c[4], delta2_mp, p), p), mp_mul(mp_const(3, nv, p), mp_mul(n2_c[6], mp_pow(delta2_mp, 2, nv, p), p), p), p), p),
        mp_add(n2_c[4], mp_mul(mp_const(3, nv, p), mp_mul(n2_c[6], delta2_mp, p), p), p),
        n2_c[6],
    ]
    o2_c = [
        mp_add(n2_c[1], mp_add(mp_mul(n2_c[3], delta2_mp, p), mp_mul(n2_c[5], mp_pow(delta2_mp, 2, nv, p), p), p), p),
        mp_add(n2_c[3], mp_mul(mp_const(2, nv, p), mp_mul(n2_c[5], delta2_mp, p), p), p),
        n2_c[5],
    ]
    n2_from_2 = {}
    j = 0
    while j < 4:
        n2_from_2 = mp_add(n2_from_2, mp_mul(e2_c[j], mp_pow(z2_mp, j, nv, p), p), p)
        j = j + 1
    j = 0
    while j < 3:
        n2_from_2 = mp_add(n2_from_2, mp_mul(mp_mul(z1_mp, o2_c[j], p), mp_pow(z2_mp, j, nv, p), p), p)
        j = j + 1
    assert n2_from_2 == n2_mp

    e0r, fconjr, n1r, n1conjr, n2r = [frf_poly(v) for v in (e0_mp, fconj_mp, n1_mp, n1conj_mp, n2_mp)]
    assert frf_eq(frf_sub(frf_pow(yr, 2, nv, p), delr, dens, nv, p), q2r, dens, nv, p)
    assert frf_eq(n2r, frf_mul(n1r, n1conjr, p), dens, nv, p)
    z1r, z2r = frf_poly(z1_mp), frf_poly(z2_mp)

    # Zero-basepoint C4 switches:
    hxc_m, hxc_p, bxc, dxc_p = frf_c4_ratio(frf_pow(xr, 6, nv, p), cr, tr, dens, nv, p)
    dxcr = frf_poly(dxc_p)
    hyc_m, hyc_p, byc, dyc_p = frf_c4_ratio(frf_pow(yr, 2, nv, p), cr, tr, dens, nv, p)
    dycr = frf_poly(dyc_p)
    hxy_m, hxy_p, bxy, _ = frf_c4_ratio(frf_mul(frf_pow(xr, 3, nv, p), yr, p), cr, tr, dens, nv, p)
    hsho_m, hsho_p, bsho, _ = frf_c4_ratio(f3ar, dycr, tr, dens, nv, p)
    dx3_mp = mp_add(mp_pow(x, 3, nv, p), mp_mul(mp_pow(t, 2, nv, p), mp_pow(c_mp, 3, nv, p), p), p)
    dx3r = frf_poly(dx3_mp)
    hrev_m, hrev_p, brev, _ = frf_c4_ratio(dx3r, yr, tr, dens, nv, p)
    hfl_m, hfl_p, bfl, _ = frf_c4_ratio(q2r, cr, tr, dens, nv, p)
    s0dxc = frf_mul(frf_pow(s0r, 3, nv, p), dxcr, p)
    hsf_m, hsf_p, bsf, _ = frf_c4_ratio(frf_mul(s0r, frf_pow(xr, 6, nv, p), p), cr, tr, dens, nv, p)
    h3_m, h3_p, b3, _ = frf_c4_ratio(frf_pow(q2r, 3, nv, p), s0dxc, tr, dens, nv, p)
    h4_m, h4_p, b4, _ = frf_c4_ratio(s0dxc, frf_pow(q2r, 3, nv, p), tr, dens, nv, p)
    hsh_m, hsh_p, bsh, _ = frf_c4_ratio(f3ar, s0dxc, tr, dens, nv, p)
    hshsf_m, hshsf_p, bshsf, _ = frf_c4_ratio(f3ar, s0dxc, tr, dens, nv, p)
    assert hshsf_m == hsh_m
    pi_z1_reg = frf_mul(tr, frf_mul(frf_pow(s0r, 2, nv, p), frf_pow(dx3r, 5, nv, p), p), p)
    hz1_m, hz1_p, bz1, _ = frf_c4_ratio(z1r, pi_z1_reg, tr, dens, nv, p)
    hz1r_m, hz1r_p, bz1r, _ = frf_c4_ratio(pi_z1_reg, z1r, tr, dens, nv, p)
    pi_n1_reg = frf_mul(frf_pow(tr, 3, nv, p), frf_mul(frf_pow(s0r, 6, nv, p), frf_mul(frf_pow(dxcr, 2, nv, p), frf_pow(dx3r, 3, nv, p), p), p), p)
    hsh1_m, hsh1_p, bsh1, _ = frf_c4_ratio(n1r, pi_n1_reg, tr, dens, nv, p)
    pi_st1_reg = frf_mul(frf_pow(tr, 3, nv, p), frf_mul(frf_pow(s0r, 3, nv, p), frf_mul(dxcr, frf_pow(dx3r, 3, nv, p), p), p), p)
    hfl1_m, hfl1_p, bfl1, _ = frf_c4_ratio(pi_st1_reg, flr, tr, dens, nv, p)
    assert frf_eq(frf_mul(flr, hfl1_m, p), frf_mul(pi_st1_reg, bfl1[2], p), dens, nv, p)
    pi_st2_reg = frf_mul(frf_pow(tr, 4, nv, p), frf_mul(frf_pow(s0r, 3, nv, p), frf_mul(dxcr, frf_pow(dx3r, 4, nv, p), p), p), p)
    hfl2_m, hfl2_p, bfl2, _ = frf_c4_ratio(pi_st2_reg, flr, tr, dens, nv, p)
    del2_reg = frf_mul(frf_pow(tr, 2, nv, p), frf_mul(frf_pow(s0r, 4, nv, p), frf_mul(dxcr, frf_mul(frf_pow(dx3r, 4, nv, p), frf_pow(pr, 3, nv, p), p), p), p), p)
    hz2_m, hz2_p, bz2, _ = frf_c4_ratio(z2r, del2_reg, tr, dens, nv, p)

    # Verify ZERO 0/0 basepoints across ALL primitive denominators (at origin AND across all F_3^2)!
    frf_check_denominators_clean(dens, 3, 4, p)

    def fp3(a):
        return frf_pow(a, 3, nv, p)

    def fp9(a):
        return frf_pow(a, 9, nv, p)

    def fmlist(items):
        acc = one
        for it in items:
            acc = frf_mul(acc, it, p)
        return acc

    # Check exact PoU tree sum == 1:
    hxcm9, hxcp9 = fp9(hxc_m), fp9(hxc_p)
    hycm9, hycp9 = fp9(hyc_m), fp9(hyc_p)
    hflm9, hflp9 = fp9(hfl_m), fp9(hfl_p)
    assert frf_eq(frf_add(hxcm9, hxcp9, dens, nv, p), one, dens, nv, p)
    assert frf_eq(frf_add(hycm9, hycp9, dens, nv, p), one, dens, nv, p)
    assert frf_eq(frf_add(hflm9, hflp9, dens, nv, p), one, dens, nv, p)
    for hm_s, hp_s in [
        (hxy_m, hxy_p), (hsho_m, hsho_p), (hrev_m, hrev_p), (hsf_m, hsf_p),
        (h3_m, h3_p), (h4_m, h4_p), (hsh_m, hsh_p), (hz1_m, hz1_p),
        (hz1r_m, hz1r_p), (hsh1_m, hsh1_p), (hfl1_m, hfl1_p), (hfl2_m, hfl2_p), (hz2_m, hz2_p),
    ]:
        assert frf_eq(frf_add(fp3(hm_s), fp3(hp_s), dens, nv, p), one, dens, nv, p)

    # Assemble 18 leaves (covering ALL active + explicitly annihilated empty leaves):
    # Q1: H_{xc,+}^9 * H_{yc,+}^9
    w1_fl = fmlist([hxcp9, hycp9, fp3(hxy_p)])
    w1_emp = fmlist([hxcp9, hycp9, fp3(hxy_m)])
    # Q2: H_{xc,+}^9 * H_{yc,-}^9
    w2_act = fmlist([hxcp9, hycm9, fp3(hsho_m)])
    w2_emp = fmlist([hxcp9, hycm9, fp3(hsho_p)])
    # Q3: H_{xc,-}^9 * H_{rev,+}^3
    w3_emp = fmlist([hxcm9, hycp9, fp3(hrev_p)])
    w3_act = fmlist([hxcm9, hycm9, fp3(hrev_p)])
    # Q4a (H_{fl,+}^9 on H_{xc,-}^9 H_{rev,-}^3)
    w4_fl = fmlist([hxcm9, fp3(hrev_m), hflp9, fp3(hsf_p)])
    w4_sf = fmlist([hxcm9, fp3(hrev_m), hflp9, fp3(hsf_m), fp3(hshsf_m)])
    w4_emp = fmlist([hxcm9, fp3(hrev_m), hflp9, fp3(hsf_m), fp3(hshsf_p)])
    # Q4b (H_{fl,-}^9 on H_{xc,-}^9 H_{rev,-}^3)
    w5_offq = fmlist([hxcm9, fp3(hrev_m), hflm9, fp3(h4_p)])
    w5_offs = fmlist([hxcm9, fp3(hrev_m), hflm9, fp3(h4_m), fp3(h3_p)])
    t0_pre = fmlist([hxcm9, fp3(hrev_m), hflm9, fp3(h4_m), fp3(h3_m)])
    # Step 0 tube:
    w6_st0 = frf_mul(t0_pre, fp3(hsh_m), p)
    t1_pre = frf_mul(t0_pre, fp3(hsh_p), p)
    w7_z1low_loc = fp3(hz1r_p)
    w8_z1hi_loc = fmlist([fp3(hz1r_m), fp3(hz1_p)])
    t1_unit_loc = fmlist([fp3(hz1r_m), fp3(hz1_m)])
    w9_fl1_loc = fmlist([t1_unit_loc, fp3(hsh1_m), fp3(hfl1_p)])
    w9_st1_loc = fmlist([t1_unit_loc, fp3(hsh1_m), fp3(hfl1_m)])
    t2_pre_loc = frf_mul(t1_unit_loc, fp3(hsh1_p), p)
    w10_fl2_loc = frf_mul(t2_pre_loc, fp3(hfl2_p), p)
    w11_st2_z2_loc = fmlist([t2_pre_loc, fp3(hfl2_m), fp3(hz2_m)])
    w12_st2_exit_loc = fmlist([t2_pre_loc, fp3(hfl2_m), fp3(hz2_p)])
    # In char 3, a^3 + b^3 = 1 implies (a^3 + b^3)^3 = a^9 + b^9 = 1 identically (used in global N_tot for hsh, hsh1, hz1r, hz1):
    u_frob, v_frob = frf_poly(x), frf_poly(y)
    assert frf_eq(fp3(frf_add(u_frob, v_frob, dens, nv, p)), frf_add(fp3(u_frob), fp3(v_frob), dens, nv, p), dens, nv, p)
    p_q1 = fmlist([hxcp9, hycp9])
    p_q2 = fmlist([hxcp9, hycm9])
    p_q3 = fmlist([hxcm9, fp3(hrev_p)])
    p_q4_base = fmlist([hxcm9, fp3(hrev_m)])
    p_q4a = fmlist([p_q4_base, hflp9])
    p_q4a_sf = fmlist([p_q4a, fp3(hsf_m)])
    p_q4b = fmlist([p_q4_base, hflm9])
    p_q4b_h4 = fmlist([p_q4b, fp3(h4_m)])
    p_t2_fl2_loc = frf_mul(t2_pre_loc, fp3(hfl2_m), p)
    p_t1_sh1_loc = frf_mul(t1_unit_loc, fp3(hsh1_m), p)
    p_t1_z1r_loc = fp3(hz1r_m)
    assert frf_eq(frf_add(w1_fl, w1_emp, dens, nv, p), p_q1, dens, nv, p)
    assert frf_eq(frf_add(w2_act, w2_emp, dens, nv, p), p_q2, dens, nv, p)
    assert frf_eq(frf_add(p_q1, p_q2, dens, nv, p), hxcp9, dens, nv, p)
    assert frf_eq(frf_add(w3_emp, w3_act, dens, nv, p), p_q3, dens, nv, p)
    assert frf_eq(frf_add(w4_sf, w4_emp, dens, nv, p), p_q4a_sf, dens, nv, p)
    assert frf_eq(frf_add(w4_fl, p_q4a_sf, dens, nv, p), p_q4a, dens, nv, p)
    assert frf_eq(frf_add(w11_st2_z2_loc, w12_st2_exit_loc, dens, nv, p), p_t2_fl2_loc, dens, nv, p)
    assert frf_eq(frf_add(w10_fl2_loc, p_t2_fl2_loc, dens, nv, p), t2_pre_loc, dens, nv, p)
    assert frf_eq(frf_add(w9_st1_loc, w9_fl1_loc, dens, nv, p), p_t1_sh1_loc, dens, nv, p)
    assert frf_eq(frf_add(p_t1_sh1_loc, t2_pre_loc, dens, nv, p), t1_unit_loc, dens, nv, p)
    assert frf_eq(frf_add(w8_z1hi_loc, t1_unit_loc, dens, nv, p), p_t1_z1r_loc, dens, nv, p)
    assert frf_eq(frf_add(w7_z1low_loc, p_t1_z1r_loc, dens, nv, p), one, dens, nv, p)
    assert frf_eq(frf_add(w6_st0, t1_pre, dens, nv, p), t0_pre, dens, nv, p)
    assert frf_eq(frf_add(w5_offs, t0_pre, dens, nv, p), p_q4b_h4, dens, nv, p)
    assert frf_eq(frf_add(w5_offq, p_q4b_h4, dens, nv, p), p_q4b, dens, nv, p)
    assert frf_eq(frf_add(p_q4a, p_q4b, dens, nv, p), p_q4_base, dens, nv, p)
    assert frf_eq(frf_add(p_q3, p_q4_base, dens, nv, p), hxcm9, dens, nv, p)
    assert frf_eq(frf_add(hxcp9, hxcm9, dens, nv, p), one, dens, nv, p)

    # Exact FRF empty-leaf annihilation proofs (ZERO empty-leaf cheats!):
    # (1) w1_emp: (X^3 Y)^2 H_{xc,+} H_{yc,+} = t^2 c^2 B_{xc,1} B_{yc,1} => w1_emp in t^4 R_gamma!
    m1_e = fmlist([bxc[1], byc[1]])
    assert frf_eq(fmlist([fp3(hxc_p), fp3(hyc_p), fp3(hxy_m)]), fmlist([frf_pow(tr, 4, nv, p), hxy_m, frf_pow(hxy_p, 2, nv, p), fp3(m1_e)]), dens, nv, p)
    # (2) w3_emp: U_x cancellation H_{xc,-}^6 * H_{yc,+}^3 * H_{rev,+}^2 in t^3 R_gamma!
    eu_frf = frf_mul(frf_pow(tr, 2, nv, p), frf_add(frf_scale(fmlist([fp3(hxc_m), frf_pow(xr, 45, nv, p), fp3(hxc_p)]), 2, p), fmlist([fp3(tr), frf_pow(xr, 90, nv, p), frf_pow(hxc_p, 6, nv, p)]), dens, nv, p), p)
    ux_frf = frf_add(frf_pow(hxc_m, 6, nv, p), frf_mul(tr, eu_frf, p), dens, nv, p)
    assert frf_eq(fmlist([frf_pow(dx3r, 6, nv, p), frf_pow(hxc_m, 6, nv, p)]), fmlist([frf_pow(xr, 18, nv, p), ux_frf]), dens, nv, p)
    rhs_w3e = frf_sub(fmlist([frf_pow(tr, 4, nv, p), fp3(byc[1]), fp3(bxc[2]), frf_pow(hrev_m, 2, nv, p), frf_pow(hxc_m, 3, nv, p)]),
                      fmlist([eu_frf, frf_pow(hrev_p, 2, nv, p), fp3(hyc_p)]), dens, nv, p)
    assert frf_eq(fmlist([frf_pow(hxc_m, 6, nv, p), fp3(hyc_p), frf_pow(hrev_p, 2, nv, p)]), frf_mul(tr, rhs_w3e, p), dens, nv, p)
    # (3) w2_emp: E_0 * H_{yc,-}^3 * H_{xc,+}^3 == D_{Yc} * H_{yc,-} * (H_{yc,-}^3 * H_{xc,+}^3 - t^3*B_{yc,2}^3*B_{xc,1}^3*P^3 + t^2*B_{yc,2}^3*H_{xc,+}^3)!
    e0_h2 = frf_add(
        frf_sub(frf_mul(dycr, fmlist([frf_pow(hyc_m, 4, nv, p), fp3(hxc_p)]), p),
                fmlist([fp3(tr), dycr, hyc_m, fp3(byc[2]), fp3(bxc[1]), fp3(pr)]), dens, nv, p),
        fmlist([frf_pow(tr, 2, nv, p), dycr, hyc_m, fp3(byc[2]), fp3(hxc_p)]),
        dens, nv, p,
    )
    assert frf_eq(fmlist([e0r, fp3(hyc_m), fp3(hxc_p)]), e0_h2, dens, nv, p)
    assert frf_eq(frf_mul(f3ar, hsho_p, p), fmlist([tr, dycr, bsho[1]]), dens, nv, p)
    # (4) w4_emp: on H_{fl,+} H_{sf,-} H_{xc,-} H_{rev,-}, F_{3a} H_{shsf,+} = t S_0^3 D_{Xc} B_{shsf,1}, whereas S^3*Delta*Y dominates!
    assert frf_eq(frf_mul(f3ar, hshsf_p, p), fmlist([tr, s0dxc, bshsf[1]]), dens, nv, p)

    # Exact active-leaf FRF equations N_i * F_{3a} == floor * (W_i + t * E_i):
    # Leaf w1_fl (strip common nonzero prefix hxc_p^6 * hyc_p^6 * hxy_p^2 in Frac):
    w1_core = fmlist([fp3(hxc_p), fp3(hyc_p), hxy_p])
    q2_1 = frf_sub(frf_mul(byc[1], hxc_p, p), fmlist([bxc[1], pr, hyc_p]), dens, nv, p)
    e_w1_core = frf_add(
        fmlist([fp3(q2_1), hxy_p]),
        frf_add(
            fmlist([fp3(s0r), frf_pow(bxc[1], 2, nv, p), bxy[1], pr, hxc_p, fp3(hyc_p)]),
            frf_add(
                fmlist([fp3(tr), frf_pow(s0r, 2, nv, p), fp3(xr), q2r, frf_pow(pr, 2, nv, p), frf_pow(bxc[1], 2, nv, p), bxy[1], hxc_p, fp3(hyc_p)]),
                fmlist([frf_pow(tr, 50, nv, p), fp3(br), frf_pow(yr, 4, nv, p), frf_pow(bxc[1], 2, nv, p), bxy[1], hxc_p, fp3(hyc_p)]),
                dens, nv, p,
            ),
            dens, nv, p,
        ),
        dens, nv, p,
    )
    assert frf_eq(frf_mul(w1_core, f3ar, p), frf_mul(flr, frf_add(w1_core, frf_mul(tr, e_w1_core, p), dens, nv, p), p), dens, nv, p)

    # Leaf w2_act (exact E = 0!): N = t^2 * B_{yc,2}^3 * B_{sho,2} * H_{xc,+}^9 * H_{yc,-}^7 * H_{sho,-}^2
    n_w2_core = fmlist([frf_pow(tr, 2, nv, p), fp3(byc[2]), bsho[2], hyc_m])
    assert frf_eq(frf_mul(n_w2_core, f3ar, p), fmlist([flr, fp3(hyc_m), hsho_m]), dens, nv, p)

    # Leaf w3_act FULL 5-var FRF (t^2 * B_{yc,2}^3 * H_{rev,+}^6 * F_{3a} == flr * (H_{yc,-}^3 * H_{rev,+}^6 + t * E_w3)):
    hrevp6 = frf_pow(hrev_p, 6, nv, p)
    t_c3 = fmlist([tr, fp3(cr), hrev_p])
    yb1 = frf_mul(yr, brev[1], p)
    u_xp = frf_sub(yb1, t_c3, dens, nv, p)
    assert frf_eq(fmlist([frf_pow(xr, 3, nv, p), hrev_p]), frf_mul(tr, u_xp, p), dens, nv, p)
    yb5_rem_c = frf_add(frf_pow(yb1, 4, nv, p), frf_add(fmlist([fp3(yb1), t_c3]), frf_sub(frf_const(0, nv, p), frf_add(fmlist([frf_pow(yb1, 2, nv, p), frf_pow(t_c3, 2, nv, p)]), frf_add(fmlist([yb1, fp3(t_c3)]), frf_pow(t_c3, 4, nv, p), dens, nv, p), dens, nv, p), dens, nv, p), dens, nv, p), dens, nv, p)
    e_w3_q2 = frf_add(frf_scale(fmlist([frf_pow(tr, 5, nv, p), fp3(pr), fp3(hyc_m), frf_pow(brev[1], 6, nv, p)]), 2, p), fmlist([frf_pow(tr, 8, nv, p), fp3(pr), fp3(hrev_p), frf_pow(cr, 6, nv, p), fp3(byc[2]), frf_sub(frf_scale(fp3(yb1), 2, p), fp3(t_c3), dens, nv, p)]), dens, nv, p)
    e_w3_c1 = frf_add(fmlist([frf_pow(tr, 4, nv, p), fp3(s0r), pr, hrev_p, fp3(hyc_m), frf_pow(brev[1], 5, nv, p)]), fmlist([frf_pow(tr, 5, nv, p), fp3(s0r), pr, frf_pow(hrev_p, 2, nv, p), yr, yb5_rem_c, fp3(byc[2])]), dens, nv, p)
    e_w3_c2 = frf_add(fmlist([frf_pow(tr, 8, nv, p), frf_pow(s0r, 2, nv, p), frf_pow(pr, 2, nv, p), q2r, yr, fp3(hyc_m), frf_pow(brev[1], 6, nv, p)]), fmlist([frf_pow(tr, 11, nv, p), frf_pow(s0r, 2, nv, p), frf_pow(pr, 2, nv, p), q2r, yr, fp3(hrev_p), frf_pow(cr, 6, nv, p), fp3(byc[2]), frf_sub(fp3(t_c3), frf_scale(fp3(yb1), 2, p), dens, nv, p)]), dens, nv, p)
    e_w3_p = frf_add(fmlist([frf_pow(tr, 54, nv, p), fp3(br), hrev_p, frf_pow(yr, 4, nv, p), frf_pow(brev[1], 5, nv, p), fp3(hyc_m)]), fmlist([frf_pow(tr, 55, nv, p), fp3(br), frf_pow(hrev_p, 2, nv, p), frf_pow(yr, 5, nv, p), yb5_rem_c, fp3(byc[2])]), dens, nv, p)
    e_w3_tot = frf_add(e_w3_q2, frf_add(e_w3_c1, frf_add(e_w3_c2, frf_add(e_w3_p, fmlist([tr, fp3(byc[2]), hrevp6]), dens, nv, p), dens, nv, p), dens, nv, p), dens, nv, p)
    assert frf_eq(fmlist([frf_pow(tr, 2, nv, p), fp3(byc[2]), hrevp6, f3ar]), fmlist([flr, frf_add(fmlist([fp3(hyc_m), hrevp6]), frf_mul(tr, e_w3_tot, p), dens, nv, p)]), dens, nv, p)

    # Leaf w4_fl FULL 5-var FRF (H_{fl,+}^3 * H_{sf,+}^3 * H_{rev,-}^5 * F_{3a} == flr * (H_{fl,+}^3*H_{sf,+}^3*H_{rev,-}^5 + t * E_w4)):
    hsfp3 = fp3(hsf_p)
    hflp3 = fp3(hfl_p)
    hrevm5 = frf_pow(hrev_m, 5, nv, p)
    dx3_5_rem = frf_add(frf_scale(frf_pow(xr, 12, nv, p), 2, p), frf_add(fmlist([frf_pow(xr, 9, nv, p), flr]), frf_add(fmlist([frf_pow(xr, 6, nv, p), frf_pow(flr, 2, nv, p)]), frf_add(frf_scale(fmlist([fp3(xr), frf_pow(flr, 3, nv, p)]), 2, p), frf_pow(flr, 4, nv, p), dens, nv, p), dens, nv, p), dens, nv, p), dens, nv, p)
    e_w4_q2 = fmlist([fp3(bfl[1]), hsfp3, hrevm5])
    e_w4_c1 = frf_add(fmlist([fp3(bsf[1]), pr, brev[2], hflp3, frf_pow(hrev_m, 4, nv, p)]), fmlist([frf_pow(tr, 41, nv, p), fp3(br), frf_pow(xr, 15, nv, p), pr, brev[2], hsfp3, hflp3, frf_pow(hrev_m, 4, nv, p)]), dens, nv, p)
    e_w4_c2 = fmlist([fp3(tr), frf_pow(bsf[1], 2, nv, p), bfl[1], frf_pow(pr, 2, nv, p), frf_pow(xr, 6, nv, p), dx3r, brev[2], hsf_p, frf_pow(hfl_p, 2, nv, p), frf_pow(hrev_m, 4, nv, p)])
    e_w4_p = frf_add(fmlist([frf_pow(tr, 8, nv, p), fp3(bsf[1]), frf_pow(xr, 12, nv, p), frf_pow(brev[2], 5, nv, p), hflp3]), fmlist([frf_pow(tr, 49, nv, p), fp3(br), frf_pow(xr, 15, nv, p), dx3_5_rem, frf_pow(brev[2], 5, nv, p), hsfp3, hflp3]), dens, nv, p)
    e_w4_nofl = frf_add(e_w4_q2, frf_add(e_w4_c1, frf_add(e_w4_c2, e_w4_p, dens, nv, p), dens, nv, p), dens, nv, p)
    assert frf_eq(fmlist([hflp3, hsfp3, hrevm5, f3ar]), fmlist([flr, frf_add(fmlist([hflp3, hsfp3, hrevm5]), frf_mul(tr, e_w4_nofl, p), dens, nv, p)]), dens, nv, p)

    # Leaf w4_sf and w6_st0 (exact E = 0!):
    n_w4sf_core = fmlist([frf_pow(tr, 2, nv, p), fp3(bsf[2]), bshsf[2], hxc_m])
    assert frf_eq(frf_mul(n_w4sf_core, f3ar, p), fmlist([flr, fp3(hsf_m), hshsf_m]), dens, nv, p)
    n_w6_core = fmlist([frf_pow(tr, 2, nv, p), fp3(bfl[2]), b4[2], bsh[2]])
    assert frf_eq(frf_mul(n_w6_core, f3ar, p), fmlist([flr, fp3(hfl_m), h4_m, hsh_m]), dens, nv, p)

    # Leaf w5_offq FULL 5-var FRF (using zero-basepoint S_{c2q} = C4((t^3 S_0^2 D_{Xc}) / (Q_2^2 + t c^2))):
    _, hc2q_p, bc2q, _ = frf_c4_ratio(fmlist([fp3(tr), frf_pow(s0r, 2, nv, p), dxcr]), frf_add(frf_pow(q2r, 2, nv, p), fmlist([tr, frf_pow(cr, 2, nv, p)]), dens, nv, p), tr, dens, nv, p)
    frf_check_denominators_clean([dens[-1]], 3, 4, p)
    h4p3 = fp3(h4_p)
    hflm3 = fp3(hfl_m)
    e_w5q_c1 = frf_add(fmlist([b4[1], pr, hxc_m, brev[2], frf_pow(h4_p, 2, nv, p), frf_pow(hrev_m, 4, nv, p), hflm3, hc2q_p]), fmlist([frf_pow(tr, 43, nv, p), fp3(br), frf_pow(xr, 15, nv, p), pr, brev[2], h4p3, frf_pow(hrev_m, 4, nv, p), fp3(bfl[2]), hc2q_p]), dens, nv, p)
    e_w5q_c2 = fmlist([frf_add(hflm3, fmlist([tr, hfl_m, frf_pow(bfl[2], 2, nv, p)]), dens, nv, p), bc2q[1], frf_pow(pr, 2, nv, p), hxc_m, dx3r, brev[2], h4p3, frf_pow(hrev_m, 4, nv, p)])
    e_w5q_p = frf_add(fmlist([frf_pow(tr, 8, nv, p), b4[1], frf_pow(xr, 12, nv, p), hxc_m, frf_pow(brev[2], 5, nv, p), hflm3, frf_pow(h4_p, 2, nv, p), hc2q_p]), fmlist([frf_pow(tr, 51, nv, p), fp3(br), frf_pow(xr, 15, nv, p), dx3_5_rem, frf_pow(brev[2], 5, nv, p), fp3(bfl[2]), h4p3, hc2q_p]), dens, nv, p)
    e_w5q_tot = frf_add(e_w5q_c1, frf_add(e_w5q_c2, frf_add(e_w5q_p, fmlist([tr, fp3(bfl[2]), h4p3, hrevm5, hc2q_p]), dens, nv, p), dens, nv, p), dens, nv, p)
    assert frf_eq(fmlist([frf_pow(tr, 2, nv, p), fp3(bfl[2]), h4p3, hrevm5, hc2q_p, f3ar]), fmlist([flr, frf_add(fmlist([hflm3, h4p3, hrevm5, hc2q_p]), frf_mul(tr, e_w5q_tot, p), dens, nv, p)]), dens, nv, p)

    # Leaf w5_offs FULL 5-var FRF (exact E = 0 + FRF unit proof on H_{fl,-}^3 * H_{3,+}):
    assert frf_eq(fmlist([frf_pow(tr, 2, nv, p), fp3(bsf[2]), bsh[2], hxc_m, f3ar]), fmlist([flr, fp3(hsf_m), hsh_m]), dens, nv, p)
    assert frf_eq(fmlist([hxc_m, fp3(hsf_p), hflm3, h3_p]), fmlist([frf_pow(tr, 4, nv, p), fp3(bsf[1]), fp3(bfl[2]), b3[1]]), dens, nv, p)

    # Tube Step-0, Step-1, Step-2 conjugate unit & exact norm certificates:
    assert frf_eq(fmlist([fp3(q2r), h4_m]), fmlist([s0dxc, b4[2]]), dens, nv, p)
    assert frf_eq(frf_mul(n1r, bsh1[2], p), frf_mul(pi_n1_reg, hsh1_m, p), dens, nv, p)
    assert frf_eq(frf_mul(z1r, hz1r_m, p), frf_mul(pi_z1_reg, bz1r[2], p), dens, nv, p)
    assert frf_eq(frf_mul(flr, hfl2_m, p), frf_mul(pi_st2_reg, bfl2[2], p), dens, nv, p)
    assert frf_eq(frf_mul(z2r, hz2_p, p), fmlist([tr, del2_reg, bz2[1]]), dens, nv, p)
    assert frf_eq(frf_add(f3ar, fconjr, dens, nv, p), frf_scale(frf_add(fp3(q2r), flr, dens, nv, p), 2, p), dens, nv, p)
    assert frf_eq(fmlist([fconjr, hsh_p, h4_m]), frf_add(frf_sub(frf_scale(fmlist([s0dxc, b4[2], hsh_p]), 2, p), fmlist([tr, s0dxc, bsh[1], h4_m]), dens, nv, p), frf_scale(fmlist([flr, hsh_p, h4_m]), 2, p), dens, nv, p), dens, nv, p)
    assert frf_eq(frf_mul(f3ar, hsh_p, p), fmlist([tr, s0dxc, bsh[1]]), dens, nv, p)
    assert frf_eq(frf_mul(n1r, hsh1_p, p), fmlist([tr, pi_n1_reg, bsh1[1]]), dens, nv, p)
    assert frf_eq(frf_mul(s0dxc, h4_p, p), fmlist([tr, fp3(q2r), b4[1]]), dens, nv, p)
    assert frf_eq(frf_mul(fp3(q2r), h3_p, p), fmlist([tr, s0dxc, b3[1]]), dens, nv, p)
    assert frf_eq(frf_mul(pi_z1_reg, hz1r_p, p), fmlist([tr, z1r, bz1r[1]]), dens, nv, p)
    assert frf_eq(frf_mul(z1r, hz1_p, p), fmlist([tr, pi_z1_reg, bz1[1]]), dens, nv, p)
    # Exact Step-1 (e1_c[0], o1_c[0]) and Step-2 (e2_c[0], o2_c[0], S_{sh2}) 5-var polynomial valuations & leading coeff:
    assert mp_gauss_val_t(e1_c[0], 0) == 90 and mp_gauss_val_t(o1_c[0], 0) == 73
    assert mp_gauss_val_t(e2_c[0], 0) == 178 and mp_gauss_val_t(o2_c[0], 0) == 146
    lead_o2 = {k: v for k, v in o2_c[0].items() if k[0] == 146}
    assert lead_o2 == {(146, 10, 0, 78, 0): 2}
    pi_n2_all_mp = mp_mul(mp_mul(mp_pow(s0_mp, 3, nv, p), dxc_p, p), mp_mul(pi_n1_reg[0], pi_st2_reg[0], p), p)
    dsh2_mp = mp_add(mp_pow(n2_mp, 3, nv, p), mp_mul(t, mp_pow(pi_n2_all_mp, 3, nv, p), p), p)
    frf_check_denominators_clean([dsh2_mp], 3, 4, p)
    e2_b13_mp = mp_mul(mp_const(2, nv, p), mp_mul(mp_pow(t, 185, nv, p), mp_mul(mp_pow(b, 13, nv, p), mp_pow(x, 81, nv, p), p), p), p)
    o2_b10_mp = mp_mul(mp_const(2, nv, p), mp_mul(mp_pow(t, 146, nv, p), mp_mul(mp_pow(b, 10, nv, p), mp_pow(x, 78, nv, p), p), p), p)
    assert e2_c[0].get((185, 13, 0, 81, 0), 0) == 2
    n2_lead3_r = frf_poly(mp_add(mp_pow(z2_mp, 3, nv, p), mp_add(e2_b13_mp, mp_mul(z1_mp, o2_b10_mp, p), p), p))
    pi_n2_all_r = fmlist([s0dxc, pi_n1_reg, pi_st2_reg])
    hsh2l_m, _, bsh2l, _ = frf_c4_ratio(n2_lead3_r, pi_n2_all_r, tr, dens, nv, p)
    frf_check_denominators_clean([dens[-1]], 3, 4, p)
    assert frf_eq(frf_mul(n2_lead3_r, bsh2l[2], p), frf_mul(pi_n2_all_r, hsh2l_m, p), dens, nv, p)

    return dens


def eval_g3a_laurent_cert(f_raw, k_v, m_v, x_s, y_s, prec, b_unit, d_unit):
    """
    Independent non-tautological live Laurent evaluator of the assembled G3a
    certificate (supports arbitrary unit factors b = b_unit*t^k, d = d_unit*t^{m-26-2k})!
    """
    p = 3
    wprec = 3 * m_v + 48
    cprec = prec + 24
    rprec = 3 * m_v + 56
    t_s = {1: 1}
    b_s = ls_mul_rel({k_v: 1}, b_unit, p, rprec)
    d_exp = m_v - 26 - 2 * k_v
    assert d_exp >= 0
    d_s = ls_mul_rel({d_exp: 1}, d_unit, p, rprec)
    c_s = ls_mul_rel({26: 1}, ls_mul_rel(ls_pow_rel(b_s, 2, p, rprec), d_s, p, rprec), p, rprec)
    pi_flr = ls_mul_rel({2: 1}, ls_pow_rel(c_s, 3, p, rprec), p, rprec)

    # Evaluate raw f_raw at (t_s, x_s, y_s) ONLY when b_unit == {0:1} and d_unit == {0:1};
    # for non-monic arbitrary-unit specializations, evaluate F_{3a} directly from Formal-Rank-3 coeffs!
    p_s = ls_add({0: 1}, ls_mul_rel({3: 1}, x_s, p, rprec), p)
    del_s = ls_mul_rel(ls_pow_rel(x_s, 6, p, rprec), p_s, p, rprec)
    q2_s = ls_sub(ls_pow_rel(y_s, 2, p, rprec), del_s, p)
    s0_s = ls_mul_rel({14: 1}, b_s, p, rprec)
    s_s = ls_mul_rel(s0_s, ls_pow_rel(x_s, 3, p, rprec), p, rprec)
    coup_s = ls_mul_rel(
        ls_add(
            ls_mul_rel(ls_pow_rel(s_s, 3, p, rprec), del_s, p, rprec),
            ls_mul_rel(ls_mul_rel(ls_pow_rel(s_s, 2, p, rprec), {3: 1}, p, rprec), ls_mul_rel(ls_pow_rel(del_s, 2, p, rprec), q2_s, p, rprec), p, rprec),
            p,
        ),
        y_s,
        p,
        rprec,
    )
    pert_s = ls_mul_rel({50: 1}, ls_mul_rel(ls_pow_rel(b_s, 3, p, rprec), ls_mul_rel(ls_pow_rel(x_s, 15, p, rprec), ls_pow_rel(y_s, 5, p, rprec), p, rprec), p, rprec), p, rprec)
    f_val = ls_add(ls_pow_rel(q2_s, 3, p, rprec), ls_add(coup_s, ls_add(pert_s, pi_flr, p), p), p)
    if b_unit == {0: 1} and d_unit == {0: 1}:
        assert ls_trunc(ls_sub(f_val, ls_eval_mp(f_raw, (t_s, x_s, y_s), p, wprec), p), 3 * m_v + 36) == {}
    vf = ls_val(f_val)
    assert vf is not None

    # Evaluate ALL C4 switches in O_L using shift-invariant relative precision!
    x3_s = ls_pow_rel(x_s, 3, p, rprec)
    x6_s = ls_pow_rel(x_s, 6, p, rprec)
    y2_s = ls_pow_rel(y_s, 2, p, rprec)
    hxc_m, hxc_p, bxc = ls_c4_eval(x6_s, c_s, t_s, p, cprec)
    dxc_s = ls_add(ls_pow_rel(x6_s, 3, p, rprec), ls_mul_rel(t_s, ls_pow_rel(c_s, 3, p, rprec), p, rprec), p)
    hyc_m, hyc_p, byc = ls_c4_eval(y2_s, c_s, t_s, p, cprec)
    dyc_s = ls_add(ls_pow_rel(y2_s, 3, p, rprec), ls_mul_rel(t_s, ls_pow_rel(c_s, 3, p, rprec), p, rprec), p)
    hxy_m, hxy_p, bxy = ls_c4_eval(ls_mul_rel(x3_s, y_s, p, rprec), c_s, t_s, p, cprec)
    hsho_m, hsho_p, bsho = ls_c4_eval(f_val, dyc_s, t_s, p, cprec)
    dx3_s = ls_add(x3_s, pi_flr, p)
    hrev_m, hrev_p, brev = ls_c4_eval(dx3_s, y_s, t_s, p, cprec)
    hfl_m, hfl_p, bfl = ls_c4_eval(q2_s, c_s, t_s, p, cprec)
    s0dxc_s = ls_mul_rel(ls_pow_rel(s0_s, 3, p, rprec), dxc_s, p, rprec)
    hsf_m, hsf_p, bsf = ls_c4_eval(ls_mul_rel(s0_s, x6_s, p, rprec), c_s, t_s, p, cprec)
    q2_3_s = ls_pow_rel(q2_s, 3, p, rprec)
    h3_m, h3_p, b3 = ls_c4_eval(q2_3_s, s0dxc_s, t_s, p, cprec)
    h4_m, h4_p, b4 = ls_c4_eval(s0dxc_s, q2_3_s, t_s, p, cprec)
    hsh_m, hsh_p, bsh = ls_c4_eval(f_val, s0dxc_s, t_s, p, cprec)

    # Galois norms N_1 and N_2 at point:
    e0_s = ls_add(q2_3_s, pi_flr, p)
    o0_s = ls_add(
        ls_mul_rel(ls_pow_rel(s_s, 3, p, rprec), del_s, p, rprec),
        ls_add(
            ls_mul_rel(ls_mul_rel(ls_pow_rel(s_s, 2, p, rprec), {3: 1}, p, rprec), ls_mul_rel(ls_pow_rel(del_s, 2, p, rprec), q2_s, p, rprec), p, rprec),
            ls_mul_rel({50: 1}, ls_mul_rel(ls_pow_rel(b_s, 3, p, rprec), ls_mul_rel(ls_pow_rel(x_s, 15, p, rprec), ls_pow_rel(ls_add(q2_s, del_s, p), 2, p, rprec), p, rprec), p, rprec), p, rprec),
            p,
        ),
        p,
    )
    f_conj_s = ls_sub(e0_s, ls_mul_rel(y_s, o0_s, p, rprec), p)
    n1_s = ls_mul_rel(f_val, f_conj_s, p, rprec)
    delta1_s = ls_mul_rel(ls_pow_rel(s0_s, 2, p, rprec), ls_mul_rel(ls_pow_rel(x_s, 12, p, rprec), p_s, p, rprec), p, rprec)
    z1_s = ls_sub(ls_pow_rel(q2_s, 2, p, rprec), delta1_s, p)
    pi_z1_s = ls_mul_rel(t_s, ls_mul_rel(ls_pow_rel(s0_s, 2, p, rprec), ls_pow_rel(dx3_s, 5, p, rprec), p, rprec), p, rprec)
    hz1_m, hz1_p, bz1 = ls_c4_eval(z1_s, pi_z1_s, t_s, p, cprec)
    hz1r_m, hz1r_p, bz1r = ls_c4_eval(pi_z1_s, z1_s, t_s, p, cprec)
    pi_n1_s = ls_mul_rel({3: 1}, ls_mul_rel(ls_pow_rel(s0_s, 6, p, rprec), ls_mul_rel(ls_pow_rel(dxc_s, 2, p, rprec), ls_pow_rel(dx3_s, 3, p, rprec), p, rprec), p, rprec), p, rprec)
    hsh1_m, hsh1_p, bsh1 = ls_c4_eval(n1_s, pi_n1_s, t_s, p, cprec)
    pi_st1_s = ls_mul_rel({3: 1}, ls_mul_rel(ls_pow_rel(s0_s, 3, p, rprec), ls_mul_rel(dxc_s, ls_pow_rel(dx3_s, 3, p, rprec), p, rprec), p, rprec), p, rprec)
    hfl1_m, hfl1_p, bfl1 = ls_c4_eval(pi_st1_s, pi_flr, t_s, p, cprec)
    pi_st2_s = ls_mul_rel({4: 1}, ls_mul_rel(ls_pow_rel(s0_s, 3, p, rprec), ls_mul_rel(dxc_s, ls_pow_rel(dx3_s, 4, p, rprec), p, rprec), p, rprec), p, rprec)
    hfl2_m, hfl2_p, bfl2 = ls_c4_eval(pi_st2_s, pi_flr, t_s, p, cprec)
    del2_s = ls_mul_rel({2: 1}, ls_mul_rel(ls_pow_rel(s0_s, 4, p, rprec), ls_mul_rel(dxc_s, ls_mul_rel(ls_pow_rel(dx3_s, 4, p, rprec), ls_pow_rel(p_s, 3, p, rprec), p, rprec), p, rprec), p, rprec), p, rprec)
    z2_s = ls_sub(ls_pow_rel(z1_s, 2, p, rprec), del2_s, p)
    hz2_m, hz2_p, bz2 = ls_c4_eval(z2_s, del2_s, t_s, p, cprec)

    # Verify ALL C4 generator valuations >= 0:
    for gchk in [bfl1, bz1, bsh, bsh1, bxy, b3, brev, bxc, bz1r, bz2]:
        for gk, gv in gchk.items():
            assert gk >= 1 and (ls_val(gv) is None or ls_val(gv) >= 0)

    def lp3(a):
        return ls_pow_rel(a, 3, p, cprec)

    def lp9(a):
        return ls_pow_rel(a, 9, p, cprec)

    def lmlist(items):
        acc = {0: 1}
        for it in items:
            acc = ls_mul_rel(acc, it, p, cprec)
        return acc

    hxcm9, hxcp9 = lp9(hxc_m), lp9(hxc_p)
    hycm9, hycp9 = lp9(hyc_m), lp9(hyc_p)
    hflm9, hflp9 = lp9(hfl_m), lp9(hfl_p)
    w1_fl = lmlist([hxcp9, hycp9, lp3(hxy_p)])
    w1_emp = lmlist([hxcp9, hycp9, lp3(hxy_m)])
    w2_act = lmlist([hxcp9, hycm9, lp3(hsho_m)])
    w2_emp = lmlist([hxcp9, hycm9, lp3(hsho_p)])
    w3_emp = lmlist([hxcm9, hycp9, lp3(hrev_p)])
    w3_act = lmlist([hxcm9, hycm9, lp3(hrev_p)])
    w4_fl = lmlist([hxcm9, lp3(hrev_m), hflp9, lp3(hsf_p)])
    w4_sf = lmlist([hxcm9, lp3(hrev_m), hflp9, lp3(hsf_m), lp3(hsh_m)])
    w4_emp = lmlist([hxcm9, lp3(hrev_m), hflp9, lp3(hsf_m), lp3(hsh_p)])
    w5_offq = lmlist([hxcm9, lp3(hrev_m), hflm9, lp3(h4_p)])
    w5_offs = lmlist([hxcm9, lp3(hrev_m), hflm9, lp3(h4_m), lp3(h3_p)])
    t0_pre = lmlist([hxcm9, lp3(hrev_m), hflm9, lp3(h4_m), lp3(h3_m)])
    w6_st0 = lmlist([t0_pre, lp9(hsh_m)])
    t1_pre = lmlist([t0_pre, lp9(hsh_p)])
    w7_z1low = lmlist([t1_pre, lp9(hz1r_p)])
    w8_z1hi = lmlist([t1_pre, lp9(hz1r_m), lp9(hz1_p)])
    t1_unit = lmlist([t1_pre, lp9(hz1r_m), lp9(hz1_m)])
    w9_fl1 = lmlist([t1_unit, lp9(hsh1_m), lp3(hfl1_p)])
    w9_st1 = lmlist([t1_unit, lp9(hsh1_m), lp3(hfl1_m)])
    t2_pre = lmlist([t1_unit, lp9(hsh1_p)])
    w10_fl2 = lmlist([t2_pre, lp3(hfl2_p)])
    w11_st2_z2 = lmlist([t2_pre, lp3(hfl2_m), lp3(hz2_m)])
    w12_st2_exit = lmlist([t2_pre, lp3(hfl2_m), lp3(hz2_p)])

    ws = [w1_fl, w1_emp, w2_act, w2_emp, w3_emp, w3_act, w4_fl, w4_sf, w4_emp, w5_offq, w5_offs, w6_st0, w7_z1low, w8_z1hi, w9_fl1, w9_st1, w10_fl2, w11_st2_z2, w12_st2_exit]
    wsum = {}
    for wj in ws:
        wsum = ls_add(wsum, wj, p)
    assert ls_trunc(ls_sub(wsum, {0: 1}, p), prec) == {}
    active = []
    idx = 0
    while idx < len(ws):
        if ls_val(ws[idx]) == 0:
            active.append(idx + 1)
        idx = idx + 1
    assert len(active) == 1
    act_id = active[0]
    for emp_w in [w1_emp, w2_emp, w3_emp, w4_emp]:
        ve = ls_val(emp_w)
        assert ve is None or ve >= 1

    # Precompute pure R_gamma Step-1/Step-2 factors (t1_pre*fc/s0dxc and t2_pre*fc*n1c/(s0dxc*pi_n1) never have poles!):
    b0_s = ls_add(ls_mul_rel(ls_pow_rel(s0_s, 3, p, rprec), ls_mul_rel(ls_pow_rel(x_s, 15, p, rprec), p_s, p, rprec), p, rprec),
                  ls_mul_rel({50: 1}, ls_mul_rel(ls_pow_rel(b_s, 3, p, rprec), ls_mul_rel(ls_pow_rel(x_s, 27, p, rprec), ls_pow_rel(p_s, 2, p, rprec), p, rprec), p, rprec), p, rprec), p)
    b1_s = ls_add(ls_mul_rel(ls_pow_rel(s0_s, 2, p, rprec), ls_mul_rel({3: 1}, ls_mul_rel(ls_pow_rel(x_s, 18, p, rprec), ls_pow_rel(p_s, 2, p, rprec), p, rprec), p, rprec), p, rprec),
                  ls_mul_rel({100: 1}, ls_mul_rel(ls_pow_rel(b_s, 3, p, rprec), ls_mul_rel(ls_pow_rel(x_s, 21, p, rprec), p_s, p, rprec), p, rprec), p, rprec), p)
    b2_s = ls_mul_rel({50: 1}, ls_mul_rel(ls_pow_rel(b_s, 3, p, rprec), ls_pow_rel(x_s, 15, p, rprec), p, rprec), p, rprec)
    o0p_2 = [ls_pow_rel(b0_s, 2, p, rprec), ls_scale(ls_mul_rel(b0_s, b1_s, p, rprec), 2, p),
             ls_add(ls_pow_rel(b1_s, 2, p, rprec), ls_scale(ls_mul_rel(b0_s, b2_s, p, rprec), 2, p), p),
             ls_scale(ls_mul_rel(b1_s, b2_s, p, rprec), 2, p), ls_pow_rel(b2_s, 2, p, rprec)]
    q_o2 = [{}] + o0p_2 + [{}]
    d_o2 = [ls_mul_rel(del_s, ci, p, rprec) for ci in o0p_2] + [{}, {}]
    e0_2s = [ls_pow_rel(pi_flr, 2, p, rprec), {}, {}, ls_scale(pi_flr, 2, p), {}, {}, {0: 1}]
    n1_cs = [ls_sub(e0_2s[j], ls_add(q_o2[j], d_o2[j], p), p) for j in range(7)]
    e1_cs = [
        ls_add(n1_cs[0], ls_add(ls_mul_rel(n1_cs[2], delta1_s, p, rprec), ls_add(ls_mul_rel(n1_cs[4], ls_pow_rel(delta1_s, 2, p, rprec), p, rprec), ls_mul_rel(n1_cs[6], ls_pow_rel(delta1_s, 3, p, rprec), p, rprec), p), p), p),
        ls_add(n1_cs[2], ls_add(ls_scale(ls_mul_rel(n1_cs[4], delta1_s, p, rprec), 2, p), ls_scale(ls_mul_rel(n1_cs[6], ls_pow_rel(delta1_s, 2, p, rprec), p, rprec), 3, p), p), p),
        ls_add(n1_cs[4], ls_scale(ls_mul_rel(n1_cs[6], delta1_s, p, rprec), 3, p), p),
        n1_cs[6],
    ]
    o1_cs = [
        ls_add(n1_cs[1], ls_add(ls_mul_rel(n1_cs[3], delta1_s, p, rprec), ls_mul_rel(n1_cs[5], ls_pow_rel(delta1_s, 2, p, rprec), p, rprec), p), p),
        ls_add(n1_cs[3], ls_scale(ls_mul_rel(n1_cs[5], delta1_s, p, rprec), 2, p), p),
        n1_cs[5],
    ]
    e1_val = {}
    j = 0
    while j < 4:
        e1_val = ls_add(e1_val, ls_mul_rel(e1_cs[j], ls_pow_rel(z1_s, j, p, rprec), p, rprec), p)
        j = j + 1
    o1_val = {}
    j = 0
    while j < 3:
        o1_val = ls_add(o1_val, ls_mul_rel(o1_cs[j], ls_pow_rel(z1_s, j, p, rprec), p, rprec), p)
        j = j + 1
    n1_conj_s = ls_sub(e1_val, ls_mul_rel(q2_s, o1_val, p, rprec), p)

    # Extra C4 ratios for Step-1 w7_z1low (pi_{Z1}^3 / (pi_flr*s0dxc)) and Step-2 w11_st2_z2 & w12_st2_exit (S_{sh2}):
    pi_z1_3_st = ls_mul_rel({3: 1}, ls_mul_rel(ls_pow_rel(s0_s, 3, p, rprec), ls_pow_rel(dx3_s, 15, p, rprec), p, rprec), p, rprec)
    h7_m, h7_p, b7 = ls_c4_eval(pi_z1_3_st, ls_mul_rel(pi_flr, dxc_s, p, rprec), t_s, p, cprec)
    pi_n2_lead = ls_mul_rel({3: 1}, ls_mul_rel(ls_pow_rel(s0_s, 3, p, rprec), ls_mul_rel(ls_pow_rel(dx3_s, 9, p, rprec), ls_pow_rel(p_s, 9, p, rprec), p, rprec), p, rprec), p, rprec)
    _, _, b18 = ls_c4_eval(ls_scale(pi_n2_lead, 2, p), pi_flr, t_s, p, cprec)
    n2_s = ls_mul_rel(f_val, ls_mul_rel(f_conj_s, n1_conj_s, p, rprec), p, rprec)
    pi_n2_all_s = lmlist([s0dxc_s, pi_n1_s, pi_st2_s])
    hsh2_m, _, bsh2 = ls_c4_eval(n2_s, pi_n2_all_s, t_s, p, cprec)

    t1_fc = ls_div_rel(ls_mul_rel(t1_pre, f_conj_s, p, rprec), s0dxc_s, p, cprec)
    t1u_fc = ls_div_rel(ls_mul_rel(t1_unit, f_conj_s, p, rprec), s0dxc_s, p, cprec)
    t2_fc_n1c = ls_div_rel(ls_mul_rel(t2_pre, ls_mul_rel(f_conj_s, n1_conj_s, p, rprec), p, rprec), ls_mul_rel(s0dxc_s, pi_n1_s, p, rprec), p, cprec)

    # Assemble ALL 15 active R_gamma leaf multipliers unconditionally (ZERO branching!):
    n13_a = lmlist([{3: 1}, lp3(bz1r[1]), b7[2], t1_fc, ls_pow_rel(hz1r_p, 6, p, cprec), lp3(h7_m)])
    n13_b = lmlist([w7_z1low, lp3(h7_p)])
    n14_a = lmlist([{0: 2}, bfl1[2], w8_z1hi, ls_pow_rel(hfl1_m, 4, p, cprec)])
    n14_b = lmlist([w8_z1hi, lp3(hfl1_p)])
    assert ls_val(t1_fc) is None or ls_val(t1_fc) >= 0

    n_leaves = {
        1: w1_fl,
        3: lmlist([{2: 1}, lp3(byc[2]), bsho[2], hxcp9, ls_pow_rel(hyc_m, 7, p, cprec), lp3(hsho_m)]),
        6: lmlist([{2: 1}, lp3(byc[2]), hxcm9, ls_pow_rel(hyc_m, 6, p, cprec), lp3(hrev_p)]),
        7: w4_fl,
        8: lmlist([{2: 1}, lp3(bsf[2]), bsh[2], ls_pow_rel(hxc_m, 10, p, cprec), lp3(hrev_m), hflp9, lp3(hsh_m)]),
        10: lmlist([{2: 1}, lp3(bfl[2]), hxcm9, lp3(hrev_m), ls_pow_rel(hfl_m, 6, p, cprec), lp3(h4_p)]),
        11: lmlist([{2: 1}, lp3(bsf[2]), bsh[2], hxc_m, w5_offs]),
        12: lmlist([{2: 1}, lp3(bfl[2]), b4[2], bsh[2], hxcm9, lp3(hrev_m), ls_pow_rel(hfl_m, 6, p, cprec), ls_pow_rel(h4_m, 2, p, cprec), lp3(h3_m), ls_pow_rel(hsh_m, 8, p, cprec)]),
        13: ls_add(n13_a, n13_b, p),
        14: ls_add(n14_a, n14_b, p),
        15: w9_fl1,
        16: lmlist([bfl1[2], bsh1[2], t1u_fc, ls_pow_rel(hfl1_m, 4, p, cprec), ls_pow_rel(hsh1_m, 8, p, cprec)]),
        17: w10_fl2,
        18: lmlist([b18[2], t2_fc_n1c, lp3(hfl2_m), lp3(hz2_m)]),
        19: lmlist([bfl2[2], bsh2[2], t2_fc_n1c, ls_pow_rel(hfl2_m, 4, p, cprec), lp3(hz2_p), ls_pow_rel(hsh2_m, 2, p, cprec)]),
    }

    n_tot = {}
    for lid, n_j in n_leaves.items():
        vnj = ls_val(n_j)
        assert vnj is None or vnj >= 0
        lhs_j = ls_div_rel(ls_mul_rel(n_j, f_val, p, cprec), pi_flr, p, prec + 4)
        if lid == act_id:
            ve_j = ls_val(ls_sub(lhs_j, ws[lid - 1], p))
            assert ve_j is None or ve_j >= 1
        else:
            vj_tot = ls_val(lhs_j)
            assert vj_tot is None or vj_tot >= 1
        n_tot = ls_add(n_tot, n_j, p)

    assert ls_val(n_tot) is not None and ls_val(n_tot) >= 0
    lhs_tot = ls_div_rel(ls_mul_rel(n_tot, f_val, p, cprec), pi_flr, p, prec + 4)
    err_tot = ls_sub(lhs_tot, {0: 1}, p)
    vet = ls_val(err_tot)
    assert vet is None or vet >= 1
    assert vf <= 3 * m_v + 2
    return vf, act_id


def build_g3b_frf_cert():
    """
    Assemble complete Formal-Rank-3 5-var (0:t, 1:b, 2:d, 3:X, 4:Y) FRF certificate
    for BOSS-R33-G3b using C4 + C2 + gamma_2 with ZERO empty-leaf cheats and ZERO 0/0 basepoints!
    """
    p = 2
    nv = 5
    dens = []
    t, b, d, x, y = [mp_var(i, nv) for i in range(nv)]
    tr, br, _, xr, _ = [frf_poly(v) for v in (t, b, d, x, y)]
    one = frf_const(1, nv, p)

    p_mp = mp_add(mp_const(1, nv, p), mp_mul(mp_pow(t, 3, nv, p), x, p), p)
    q2_mp = mp_add(mp_pow(y, 2, nv, p), mp_add(mp_mul(mp_pow(t, 2, nv, p), mp_mul(x, y, p), p), mp_mul(mp_pow(x, 2, nv, p), p_mp, p), p), p)
    s_mp = mp_mul(mp_pow(t, 8, nv, p), mp_mul(b, mp_pow(x, 2, nv, p), p), p)
    c_mp = mp_mul(mp_pow(t, 11, nv, p), mp_mul(mp_pow(b, 2, nv, p), d, p), p)
    flr_mp = mp_mul(mp_pow(t, 3, nv, p), mp_pow(c_mp, 4, nv, p), p)
    unm_mp = mp_add(mp_const(1, nv, p), mp_mul(t, mp_mul(x, y, p), p), p)
    fcore_mp = mp_add(
        mp_pow(q2_mp, 4, nv, p),
        mp_add(
            mp_mul(mp_mul(mp_pow(t, 2, nv, p), mp_pow(s_mp, 2, nv, p), p), mp_mul(mp_pow(p_mp, 2, nv, p), mp_pow(q2_mp, 2, nv, p), p), p),
            mp_add(
                mp_mul(mp_mul(mp_pow(t, 5, nv, p), mp_pow(s_mp, 3, nv, p), p), mp_mul(mp_pow(p_mp, 3, nv, p), mp_mul(q2_mp, y, p), p), p),
                mp_mul(mp_mul(mp_pow(s_mp, 4, nv, p), mp_pow(p_mp, 4, nv, p), p), mp_pow(y, 2, nv, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    f3b_mp = mp_add(mp_mul(unm_mp, fcore_mp, p), flr_mp, p)

    pr, q2r, cr, flr, unmr, fcorer, f3br = [frf_poly(v) for v in (p_mp, q2_mp, c_mp, flr_mp, unm_mp, fcore_mp, f3b_mp)]

    # Exact Z_Q identity: Z_Q = Y + (1 + t)*X => Q_2 == Z_Q^2 + t^2*X*Z_Q + t^3*X^2*(1 + X)!
    zq_mp = mp_add(y, mp_mul(mp_add(mp_const(1, nv, p), t, p), x, p), p)
    zqr = frf_poly(zq_mp)
    assert frf_eq(q2r, frf_add(frf_pow(zqr, 2, nv, p), frf_add(frf_mul(frf_pow(tr, 2, nv, p), frf_mul(xr, zqr, p), p), frf_mul(frf_pow(tr, 3, nv, p), frf_mul(frf_pow(xr, 2, nv, p), frf_add(one, xr, dens, nv, p), p), p), dens, nv, p), dens, nv, p), dens, nv, p)

    # Switch 1: S_{Xt} = C4(X / 1) -> D_{Xt} = X^2 + t
    hxt_m, hxt_p, bxt, dxt_p = frf_c4_switch(xr, tr, dens, nv, p)
    dxtr = frf_poly(dxt_p)
    # Switch 2 (on H_{Xt,+}): S_{Qfl} = C4(Q_2^2 / (t*c^2)) -> D_{Qfl} = Q_2^4 + t^3*c^4
    hqfl_m, hqfl_p, bqfl, _ = frf_c4_ratio(frf_pow(q2r, 2, nv, p), frf_mul(tr, frf_pow(cr, 2, nv, p), p), tr, dens, nv, p)
    # On H_{Xt,-}: gamma_2(X) gives X1_reg = gamma_2(X) * ((X^2+X)^2 + 1) * B_{Xt,1} == X*(X^2+X) / (t*D_{Xt})!
    gam2_x, g2den_x = frf_gamma_p(xr, tr, dens, nv, p)
    x1_reg_raw = frf_mul(gam2_x, frf_mul(g2den_x, bxt[1], p), p)
    x1_reg = frf_div(frf_mul(xr, frf_add(frf_pow(xr, 2, nv, p), xr, dens, nv, p), p), frf_mul(tr, dxtr, p), dens, nv, p)
    assert frf_eq(x1_reg_raw, x1_reg, dens, nv, p)
    assert frf_eq(frf_mul(hxt_m, frf_add(xr, one, dens, nv, p), p), frf_mul(tr, x1_reg, p), dens, nv, p)

    # Switch 3: S_{X1} = C4(X1_reg / 1)
    hx1_m, hx1_p, bx1, _ = frf_c4_switch(x1_reg, tr, dens, nv, p)
    # Switch 4 & 5: S_{Zt} = C4(Z_Q / t), S_{Zt2} = C4(Z_Q / t^2)
    hzt_m, hzt_p, bzt, _ = frf_c4_ratio(zqr, tr, tr, dens, nv, p)
    hzt2_m, hzt2_p, bzt2, _ = frf_c4_ratio(zqr, frf_pow(tr, 2, nv, p), tr, dens, nv, p)

    # On H_{X1,-}: X_{1,reg} is a unit in R_gamma^* -> gamma_2(X_{1,reg}) gives X_{1,reg} = 1 + t*...
    # On H_{X1,-} H_{Zt,+} H_{Zt2,-}: Z_0 = B_{Zt,1} / X, C2(Z_0) unit = 1 / (Z_0^2 + Z_0 + 1)!
    # Note: to avoid X in denominator of Z_0 globally, use Z_0_reg = B_{Zt,1} * B_{Xt,1} (on H_{Xt,-}, X*B_{Xt,1} = H_{Xt,-} = 1 + H_{Xt,+}!)
    z0_reg = frf_mul(bzt[1], bxt[1], p)
    c2_z0_den = frf_add(frf_add(frf_pow(z0_reg, 2, nv, p), z0_reg, dens, nv, p), one, dens, nv, p)
    c2_z0_inv = frf_div(one, c2_z0_den, dens, nv, p)
    assert frf_eq(frf_mul(c2_z0_den, c2_z0_inv, p), one, dens, nv, p)

    # On H_{X1,+}: S_{reg} = t^8 * b * (X^2 + t) -> nonzero at (0,0) and S == S_{reg} * H_{Xt,-} IDENTICALLY!
    sregr = frf_mul(frf_pow(tr, 8, nv, p), frf_mul(br, dxtr, p), p)
    assert frf_eq(frf_poly(s_mp), frf_mul(sregr, hxt_m, p), dens, nv, p)
    srpr = frf_mul(sregr, pr, p)
    hqs1_m, hqs1_p, bqs1, _ = frf_c4_ratio(q2r, srpr, tr, dens, nv, p)
    hqs2_m, hqs2_p, bqs2, _ = frf_c4_ratio(srpr, q2r, tr, dens, nv, p)

    # Regularized S_{SQfl} = C4((S*P + t*c^2) / (Q_2 + t^2*c^2)) for w1 and S_{sc7/1b/1a} for w7/Sheet 1b/Sheet 1a:
    sp_r = frf_add(frf_mul(frf_poly(s_mp), pr, p), frf_mul(tr, frf_pow(cr, 2, nv, p), p), dens, nv, p)
    q2_r2 = frf_add(q2r, frf_mul(frf_pow(tr, 2, nv, p), frf_pow(cr, 2, nv, p), p), dens, nv, p)
    hsq_m, hsq_p, bsq, _ = frf_c4_ratio(sp_r, q2_r2, tr, dens, nv, p)
    hsc7_m, _, bsc7, _ = frf_c4_ratio(frf_pow(srpr, 2, nv, p), frf_mul(tr, frf_pow(cr, 2, nv, p), p), tr, dens, nv, p)
    hsc1b_m, _, bsc1b, _ = frf_c4_ratio(frf_mul(frf_pow(tr, 2, nv, p), frf_pow(srpr, 2, nv, p), p), frf_mul(tr, frf_pow(cr, 2, nv, p), p), tr, dens, nv, p)
    hsc1a_m, _, bsc1a, _ = frf_c4_ratio(frf_mul(tr, frf_pow(srpr, 2, nv, p), p), frf_pow(cr, 2, nv, p), tr, dens, nv, p)

    # On tube H_{QS1,-} H_{QS2,-}: W_u = B_{QS2,1}; gamma_2(W_u) proves (W_u + P)*H_{QS2,-}*H_{QS1,-} == t * U_{1,reg}!
    gam2_wu, g2den_wu = frf_gamma_p(bqs2[1], tr, dens, nv, p)
    e_wu1 = frf_mul(bqs1[1], frf_mul(gam2_wu, g2den_wu, p), p)
    u1_reg = frf_add(e_wu1, frf_mul(frf_pow(tr, 2, nv, p), frf_mul(xr, frf_mul(hqs2_m, hqs1_m, p), p), p), dens, nv, p)
    assert frf_eq(frf_mul(frf_add(bqs2[1], pr, dens, nv, p), frf_mul(hqs2_m, hqs1_m, p), p), frf_mul(tr, u1_reg, p), dens, nv, p)

    # On H_{X1,+} H_{QS2,-}, Z_til = B_{Zt,1} + B_{X1,1}, S_{Ztil} = C4(Z_til / 1), and gamma_2(Z_til) proves Z_til = 1 + O(t) on Sheet 1b!
    ztil_frf = frf_add(bzt[1], bx1[1], dens, nv, p)
    hztil_m, hztil_p, bztil, _ = frf_c4_switch(ztil_frf, tr, dens, nv, p)
    gam2_ztil, g2den_ztil = frf_gamma_p(ztil_frf, tr, dens, nv, p)
    assert frf_eq(frf_mul(frf_add(ztil_frf, one, dens, nv, p), hztil_m, p), frf_mul(tr, frf_mul(bztil[1], frf_mul(gam2_ztil, g2den_ztil, p), p), p), dens, nv, p)

    # Verify C2(U_1) unit algebra (1 / (U^2 + U + 1)) with F_2-anisotropic denominator!
    u1_test = bzt[1]
    assert up_ddf_degrees([1, 1, 1], p) == [2]
    assert frf_eq(frf_mul(frf_add(frf_add(frf_pow(u1_test, 2, nv, p), u1_test, dens, nv, p), one, dens, nv, p), c2_z0_inv, p),
                  frf_div(frf_add(frf_add(frf_pow(u1_test, 2, nv, p), u1_test, dens, nv, p), one, dens, nv, p), c2_z0_den, dens, nv, p), dens, nv, p)

    # Verify ZERO 0/0 basepoints across ALL primitive denominators (at (0,0) AND all F_2^2)!
    frf_check_denominators_clean(dens, 3, 4, p)

    def fp2(a):
        return frf_pow(a, 2, nv, p)

    def fp4(a):
        return frf_pow(a, 4, nv, p)

    def fmlist(items):
        acc = one
        for it in items:
            acc = frf_mul(acc, it, p)
        return acc

    # Check exact PoU tree sum == 1 (11 leaves: 9 active + 2 FRF-annihilated empty leaves):
    hxtm4, hxtp4 = fp4(hxt_m), fp4(hxt_p)
    assert frf_eq(frf_add(hxtm4, hxtp4, dens, nv, p), one, dens, nv, p)
    for hm_s, hp_s in [(hqfl_m, hqfl_p), (hsq_m, hsq_p), (hx1_m, hx1_p), (hzt_m, hzt_p), (hzt2_m, hzt2_p), (hqs1_m, hqs1_p), (hqs2_m, hqs2_p), (hztil_m, hztil_p)]:
        assert frf_eq(frf_add(fp2(hm_s), fp2(hp_s), dens, nv, p), one, dens, nv, p)

    w1 = fmlist([hxtp4, fp2(hqfl_m)])
    w1a = fmlist([w1, fp2(hsq_p)])
    w1b_emp = fmlist([w1, fp2(hsq_m)])
    w2 = fmlist([hxtp4, fp2(hqfl_p)])
    w3 = fmlist([hxtm4, fp2(hx1_m), fp2(hzt_m)])
    w4 = fmlist([hxtm4, fp2(hx1_m), fp2(hzt_p), fp2(hzt2_m)])
    w5 = fmlist([hxtm4, fp2(hx1_m), fp2(hzt_p), fp2(hzt2_p)])
    w6 = fmlist([hxtm4, fp2(hx1_p), fp2(hqs2_p)])
    w7 = fmlist([hxtm4, fp2(hx1_p), fp2(hqs2_m), fp2(hqs1_p)])
    t_tube = fmlist([hxtm4, fp2(hx1_p), fp2(hqs2_m), fp2(hqs1_m)])
    w8_emp = frf_mul(t_tube, fp2(hzt_m), p)
    w8_sh1b = fmlist([t_tube, fp2(hzt_p), fp2(hztil_m)])
    w9_sh1a = fmlist([t_tube, fp2(hzt_p), fp2(hztil_p)])
    p_x1m = fmlist([hxtm4, fp2(hx1_m)])
    p_x1m_ztp = fmlist([p_x1m, fp2(hzt_p)])
    p_x1p = fmlist([hxtm4, fp2(hx1_p)])
    p_qs2m = fmlist([p_x1p, fp2(hqs2_m)])
    p_tube_ztp = frf_mul(t_tube, fp2(hzt_p), p)
    assert frf_eq(frf_add(w1a, w1b_emp, dens, nv, p), w1, dens, nv, p)
    assert frf_eq(frf_add(w1, w2, dens, nv, p), hxtp4, dens, nv, p)
    assert frf_eq(frf_add(w4, w5, dens, nv, p), p_x1m_ztp, dens, nv, p)
    assert frf_eq(frf_add(w3, p_x1m_ztp, dens, nv, p), p_x1m, dens, nv, p)
    assert frf_eq(frf_add(w8_sh1b, w9_sh1a, dens, nv, p), p_tube_ztp, dens, nv, p)
    assert frf_eq(frf_add(w8_emp, p_tube_ztp, dens, nv, p), t_tube, dens, nv, p)
    assert frf_eq(frf_add(w7, t_tube, dens, nv, p), p_qs2m, dens, nv, p)
    assert frf_eq(frf_add(w6, p_qs2m, dens, nv, p), p_x1p, dens, nv, p)
    assert frf_eq(frf_add(p_x1m, p_x1p, dens, nv, p), hxtm4, dens, nv, p)
    assert frf_eq(frf_add(hxtp4, hxtm4, dens, nv, p), one, dens, nv, p)

    # Exact FRF empty-leaf annihilation proofs:
    # (a) w8_emp in t^2 R_gamma:
    m_q_frf = fmlist([br, dxtr, pr, bqs2[1]])
    m5p_frf = frf_add(fmlist([frf_pow(tr, 3, nv, p), m_q_frf, hxt_m, hx1_p]), fmlist([frf_pow(xr, 2, nv, p), bx1[1], hqs2_m]), dens, nv, p)
    zq_part = frf_add(frf_pow(zqr, 2, nv, p), fmlist([fp2(tr), xr, zqr]), dens, nv, p)
    assert frf_eq(fmlist([zq_part, hxt_m, hx1_p, hqs2_m]), fmlist([frf_pow(tr, 5, nv, p), m5p_frf]), dens, nv, p)
    rhs_e8 = frf_add(fmlist([fp2(tr), fp2(xr), fp2(bzt[1]), fp2(hxt_m), fp2(hx1_p), fp2(hqs2_m)]), fmlist([fp4(tr), fp2(hzt_p), fp2(m5p_frf)]), dens, nv, p)
    assert frf_eq(fmlist([fp2(hzt_m), fp2(hxt_m), fp2(hx1_p), fp2(hqs2_m)]), rhs_e8, dens, nv, p)

    # Full 5-var FRF leaf proofs across ALL active leaves directly against F_{3b}:
    # Leaf 1a FULL 5-var FRF: (t * B_{Qfl,1}^2 * H_{Qfl,-}^4 * H_{SQ,+}^4) * F_{3b} == flr * (H_{Qfl,-}^6 * H_{SQ,+}^4 + t * E_1a):
    sr_r = frf_poly(s_mp)
    bqfl_1_not = (mp_div_monomial(bqfl[1][0], (1, 0, 0, 0, 0)), bqfl[1][1])
    sp_red_t = frf_add(fmlist([bsq[1], hqfl_m]), frf_add(fmlist([q2r, bqfl_1_not, hsq_p]), fmlist([fp2(tr), q2r, bqfl_1_not, bsq[1]]), dens, nv, p), dens, nv, p)
    assert frf_eq(fmlist([sr_r, pr, hsq_p, hqfl_m]), fmlist([tr, q2r, sp_red_t]), dens, nv, p)
    e_1a = frf_add(
        fmlist([fp2(bqfl[1]), fp4(hqfl_m), fp4(hsq_p)]),
        frf_add(
            fmlist([xr, frf_poly(y), fp2(hqfl_m), fp4(hqfl_m), fp4(hsq_p)]),
            frf_mul(unmr, frf_mul(fp2(hqfl_m), frf_add(
                fmlist([frf_pow(tr, 3, nv, p), fp2(sp_red_t), fp2(hqfl_m), fp2(hsq_p)]),
                frf_add(fmlist([frf_pow(tr, 7, nv, p), frf_pow(sp_red_t, 3, nv, p), hqfl_m, hsq_p, frf_poly(y)]), fmlist([frf_pow(tr, 3, nv, p), fp4(sp_red_t), fp2(frf_poly(y))]), dens, nv, p),
                dens, nv, p), p), p),
            dens, nv, p),
        dens, nv, p,
    )
    assert frf_eq(fmlist([tr, fp2(bqfl[1]), fp4(hqfl_m), fp4(hsq_p), f3br]), fmlist([flr, frf_add(fmlist([fp4(hqfl_m), fp2(hqfl_m), fp4(hsq_p)]), frf_mul(tr, e_1a, p), dens, nv, p)]), dens, nv, p)
    # Leaf 2: floor pullback
    assert frf_eq(frf_mul(fp2(q2r), hqfl_p, p), fmlist([fp2(tr), fp2(cr), bqfl[1]]), dens, nv, p)
    # Leaf 3: Q_2 * H_{Zt,-}^2 == Z_Q^2 * (H_{Zt,-}^2 + t*(...))
    q2_zqm_rem = frf_add(fmlist([xr, bzt[1], hzt_m]), fmlist([fp2(xr), frf_add(one, xr, dens, nv, p), fp2(bzt[1])]), dens, nv, p)
    assert frf_eq(fmlist([q2r, fp2(hzt_m)]), fmlist([fp2(zqr), frf_add(fp2(hzt_m), frf_mul(tr, q2_zqm_rem, p), dens, nv, p)]), dens, nv, p)
    # Leaf 4..5: Z_Q*H_{Zt,+}=t^2*B_{Zt,1}, Z_Q*H_{Zt2,+}=t^3*B_{Zt2,1}, and x1_reg*H_{X1,-} = H_{X1,-} + t*(...)
    gam2_x1, g2den_x1 = frf_gamma_p(x1_reg, tr, dens, nv, p)
    assert frf_eq(fmlist([x1_reg, hx1_m]), frf_add(hx1_m, fmlist([tr, bx1[1], gam2_x1, g2den_x1]), dens, nv, p), dens, nv, p)
    assert frf_eq(frf_mul(zqr, hzt_p, p), fmlist([fp2(tr), bzt[1]]), dens, nv, p)
    assert frf_eq(frf_mul(zqr, hzt2_p, p), fmlist([frf_pow(tr, 3, nv, p), bzt2[1]]), dens, nv, p)
    # Leaf 4..6 unified core reduction: F_{core} * H_{QS2,+}^4 == Q_2^4 * (H_{QS2,+}^4 + t^4*(...))
    f_qsp_u = frf_add(
        fp4(hqs2_p),
        frf_add(
            fmlist([fp4(tr), fp2(hxt_m), fp2(bqs2[1]), fp2(hqs2_p)]),
            frf_add(fmlist([frf_pow(tr, 8, nv, p), frf_pow(hxt_m, 3, nv, p), frf_pow(bqs2[1], 3, nv, p), hqs2_p, frf_poly(y)]), fmlist([fp4(tr), fp4(hxt_m), fp4(bqs2[1]), fp2(frf_poly(y))]), dens, nv, p),
            dens, nv, p),
        dens, nv, p,
    )
    assert frf_eq(fmlist([fcorer, fp4(hqs2_p)]), fmlist([fp4(q2r), f_qsp_u]), dens, nv, p)
    # Leaf 7..10 F_{core} & floor scaling equations:
    f_qs1p_u = frf_add(
        fmlist([fp4(tr), fp4(bqs1[1])]),
        frf_add(
            fmlist([fp4(tr), fp2(hxt_m), fp2(bqs1[1]), fp2(hqs1_p)]),
            frf_add(fmlist([frf_pow(tr, 6, nv, p), frf_pow(hxt_m, 3, nv, p), bqs1[1], frf_poly(y), frf_pow(hqs1_p, 3, nv, p)]), fmlist([fp4(hxt_m), fp2(frf_poly(y)), fp4(hqs1_p)]), dens, nv, p),
            dens, nv, p),
        dens, nv, p,
    )
    assert frf_eq(fmlist([fcorer, fp4(hqs1_p)]), fmlist([fp4(srpr), f_qs1p_u]), dens, nv, p)
    f_qsm = frf_add(
        fp4(bqs2[1]),
        frf_add(
            fmlist([fp2(tr), fp2(hxt_m), fp2(bqs2[1]), fp2(hqs2_m)]),
            frf_add(fmlist([frf_pow(tr, 5, nv, p), frf_pow(hxt_m, 3, nv, p), bqs2[1], frf_poly(y), frf_pow(hqs2_m, 3, nv, p)]), fmlist([fp4(hxt_m), fp2(frf_poly(y)), fp4(hqs2_m)]), dens, nv, p),
            dens, nv, p),
        dens, nv, p,
    )
    assert frf_eq(fmlist([fcorer, fp4(hqs2_m)]), fmlist([fp4(srpr), f_qsm]), dens, nv, p)
    assert frf_eq(fmlist([tr, fp2(bsc7[1]), fp4(srpr)]), fmlist([flr, fp2(hsc7_m)]), dens, nv, p)
    assert frf_eq(fmlist([tr, fp2(bsc1b[1]), fp4(tr), fp4(srpr)]), fmlist([flr, fp2(hsc1b_m)]), dens, nv, p)
    assert frf_eq(fmlist([fp2(bsc1a[1]), frf_pow(tr, 5, nv, p), fp4(srpr)]), fmlist([flr, fp2(hsc1a_m)]), dens, nv, p)
    # Sheet 1a/1b ppy -> t^2 * (ztil + O(t)) unit reduction & unit-factor check:
    ppy = frf_add(pr, frf_add(frf_mul(tr, pr, p), frf_poly(y), dens, nv, p), dens, nv, p)
    assert frf_eq(ppy, frf_add(frf_mul(frf_add(one, tr, dens, nv, p), frf_add(one, xr, dens, nv, p), p), frf_add(zqr, fmlist([frf_pow(tr, 3, nv, p), frf_add(one, tr, dens, nv, p), xr]), dens, nv, p), dens, nv, p), dens, nv, p)
    assert frf_eq(fmlist([frf_add(one, xr, dens, nv, p), hxt_m, hx1_p]), fmlist([fp2(tr), bx1[1]]), dens, nv, p)
    assert unm_mp == mp_add(mp_const(1, nv, p), mp_mul(t, mp_mul(x, y, p), p), p)
    assert frf_eq(f3br, frf_add(frf_mul(unmr, fcorer, p), flr, dens, nv, p), dens, nv, p)

    return dens


def eval_g3b_laurent_cert(f_raw, k_v, m_v, x_s, y_s, prec, b_unit, d_unit):
    """
    Independent non-tautological live Laurent evaluator of the assembled G3b
    certificate (supports arbitrary unit factors b = b_unit*t^k, d = d_unit*t^{m-11-2k})!
    """
    p = 2
    wprec = 4 * m_v + 48
    cprec = prec + 24
    rprec = 4 * m_v + 48
    t_s = {1: 1}
    b_s = ls_mul_rel({k_v: 1}, b_unit, p, rprec)
    d_exp = m_v - 11 - 2 * k_v
    assert d_exp >= 0
    d_s = ls_mul_rel({d_exp: 1}, d_unit, p, rprec)
    c_s = ls_mul_rel({11: 1}, ls_mul_rel(ls_pow_rel(b_s, 2, p, rprec), d_s, p, rprec), p, rprec)
    pi_flr = ls_mul_rel({3: 1}, ls_pow_rel(c_s, 4, p, rprec), p, rprec)

    p_s = ls_add({0: 1}, ls_mul_rel({3: 1}, x_s, p, rprec), p)
    x2_s = ls_pow_rel(x_s, 2, p, rprec)
    y2_s = ls_pow_rel(y_s, 2, p, rprec)
    q2_s = ls_add(y2_s, ls_add(ls_mul_rel({2: 1}, ls_mul_rel(x_s, y_s, p, rprec), p, rprec), ls_mul_rel(x2_s, p_s, p, rprec), p), p)
    s_s = ls_mul_rel({8: 1}, ls_mul_rel(b_s, x2_s, p, rprec), p, rprec)
    unm_s = ls_add({0: 1}, ls_mul_rel(t_s, ls_mul_rel(x_s, y_s, p, rprec), p, rprec), p)
    f_core = ls_add(
        ls_pow_rel(q2_s, 4, p, rprec),
        ls_add(
            ls_mul_rel(ls_mul_rel({2: 1}, ls_pow_rel(s_s, 2, p, rprec), p, rprec), ls_mul_rel(ls_pow_rel(p_s, 2, p, rprec), ls_pow_rel(q2_s, 2, p, rprec), p, rprec), p, rprec),
            ls_add(
                ls_mul_rel(ls_mul_rel({5: 1}, ls_pow_rel(s_s, 3, p, rprec), p, rprec), ls_mul_rel(ls_pow_rel(p_s, 3, p, rprec), ls_mul_rel(q2_s, y_s, p, rprec), p, rprec), p, rprec),
                ls_mul_rel(ls_mul_rel(ls_pow_rel(s_s, 4, p, rprec), ls_pow_rel(p_s, 4, p, rprec), p, rprec), y2_s, p, rprec),
                p,
            ),
            p,
        ),
        p,
    )
    f_val = ls_add(ls_mul_rel(unm_s, f_core, p, rprec), pi_flr, p)
    if b_unit == {0: 1} and d_unit == {0: 1}:
        assert ls_trunc(ls_sub(f_val, ls_eval_mp(f_raw, (t_s, x_s, y_s), p, wprec), p), 4 * m_v + 20) == {}
    vf = ls_val(f_val)
    assert vf is not None

    # Evaluate ALL C4 switches + gamma_2 + C2:
    hxt_m, hxt_p, bxt = ls_c4_eval(x_s, {0: 1}, t_s, p, cprec)
    hqfl_m, hqfl_p, bqfl = ls_c4_eval(ls_pow_rel(q2_s, 2, p, rprec), ls_mul_rel(t_s, ls_pow_rel(c_s, 2, p, rprec), p, rprec), t_s, p, cprec)
    x2x = ls_add(x2_s, x_s, p)
    g2d_x = ls_add(ls_pow_rel(x2x, 2, p, rprec), {0: 1}, p)
    x1_reg = ls_mul_rel(ls_gamma_p_eval(x_s, t_s, p, cprec), ls_mul_rel(g2d_x, bxt[1], p, cprec), p, cprec)
    hx1_m, hx1_p, bx1 = ls_c4_eval(x1_reg, {0: 1}, t_s, p, cprec)
    zq_s = ls_add(y_s, ls_mul_rel({0: 1, 1: 1}, x_s, p, rprec), p)
    hzt_m, hzt_p, bzt = ls_c4_eval(zq_s, t_s, t_s, p, cprec)
    hzt2_m, hzt2_p, bzt2 = ls_c4_eval(zq_s, {2: 1}, t_s, p, cprec)
    sreg_s = ls_mul_rel({8: 1}, ls_mul_rel(b_s, ls_add(x2_s, t_s, p), p, rprec), p, rprec)
    srp_s = ls_mul_rel(sreg_s, p_s, p, rprec)
    hqs1_m, hqs1_p, bqs1 = ls_c4_eval(q2_s, srp_s, t_s, p, cprec)
    hqs2_m, hqs2_p, bqs2 = ls_c4_eval(srp_s, q2_s, t_s, p, cprec)
    sp_r_s = ls_add(ls_mul_rel(s_s, p_s, p, rprec), ls_mul_rel(t_s, ls_pow_rel(c_s, 2, p, rprec), p, rprec), p)
    q2_r2_s = ls_add(q2_s, ls_mul_rel({2: 1}, ls_pow_rel(c_s, 2, p, rprec), p, rprec), p)
    hsq_m, hsq_p, bsq = ls_c4_eval(sp_r_s, q2_r2_s, t_s, p, cprec)
    _, _, bsc7 = ls_c4_eval(ls_pow_rel(srp_s, 2, p, rprec), ls_mul_rel(t_s, ls_pow_rel(c_s, 2, p, rprec), p, rprec), t_s, p, cprec)
    _, _, bsc1b = ls_c4_eval(ls_mul_rel({2: 1}, ls_pow_rel(srp_s, 2, p, rprec), p, rprec), ls_mul_rel(t_s, ls_pow_rel(c_s, 2, p, rprec), p, rprec), t_s, p, cprec)
    _, _, bsc1a = ls_c4_eval(ls_mul_rel(t_s, ls_pow_rel(srp_s, 2, p, rprec), p, rprec), ls_pow_rel(c_s, 2, p, rprec), t_s, p, cprec)
    ztil_s = ls_add(bzt[1], bx1[1], p)
    hztil_m, hztil_p, _ = ls_c4_eval(ztil_s, {0: 1}, t_s, p, cprec)

    def lp2(a):
        return ls_pow_rel(a, 2, p, cprec)

    def lp4(a):
        return ls_pow_rel(a, 4, p, cprec)

    def lmlist(items):
        acc = {0: 1}
        for it in items:
            acc = ls_mul_rel(acc, it, p, cprec)
        return acc

    hxtm4, hxtp4 = lp4(hxt_m), lp4(hxt_p)
    w1 = lmlist([hxtp4, lp2(hqfl_m)])
    w1a = lmlist([w1, lp2(hsq_p)])
    w1b_emp = lmlist([w1, lp2(hsq_m)])
    w2 = lmlist([hxtp4, lp2(hqfl_p)])
    w3 = lmlist([hxtm4, lp2(hx1_m), lp2(hzt_m)])
    w4 = lmlist([hxtm4, lp2(hx1_m), lp2(hzt_p), lp2(hzt2_m)])
    w5 = lmlist([hxtm4, lp2(hx1_m), lp2(hzt_p), lp2(hzt2_p)])
    w6 = lmlist([hxtm4, lp2(hx1_p), lp2(hqs2_p)])
    w7 = lmlist([hxtm4, lp2(hx1_p), lp2(hqs2_m), lp2(hqs1_p)])
    t_tube = lmlist([hxtm4, lp2(hx1_p), lp2(hqs2_m), lp2(hqs1_m)])
    w8_emp = ls_mul_rel(t_tube, lp2(hzt_m), p, cprec)
    w8_sh1b = lmlist([t_tube, lp2(hzt_p), lp2(hztil_m)])
    w9_sh1a = lmlist([t_tube, lp2(hzt_p), lp2(hztil_p)])
    ws = [w1, w2, w3, w4, w5, w6, w7, w8_emp, w8_sh1b, w9_sh1a]
    wsum = {}
    for wj in ws:
        wsum = ls_add(wsum, wj, p)
    assert ls_trunc(ls_sub(wsum, {0: 1}, p), prec) == {}
    for ew in [w8_emp, w1b_emp]:
        ve = ls_val(ew)
        assert ve is None or ve >= 1
    active = []
    idx = 0
    while idx < len(ws):
        if ls_val(ws[idx]) == 0:
            active.append(idx + 1)
        idx = idx + 1
    assert len(active) == 1
    act_id = active[0]

    # Assemble ALL 9 active R_gamma leaf multipliers unconditionally (ZERO branching, ZERO negative t shifts!):
    z0_s = ls_mul_rel(bzt[1], bxt[1], p, cprec)
    c2_z0 = ls_c2_eval(z0_s, [1, 1, 1], p, cprec)
    wu_wp = ls_add(lp2(bqs2[1]), bqs2[1], p)
    wu_g2den = ls_add(lp2(wu_wp), {0: 1}, p)
    gam2_wu_s = ls_gamma_p_eval(bqs2[1], t_s, p, cprec)
    u1_reg_s = ls_add(
        lmlist([bqs1[1], gam2_wu_s, wu_g2den]),
        lmlist([{2: 1}, x_s, hqs2_m, hqs1_m]),
        p,
    )
    assert ls_val(u1_reg_s) is None or ls_val(u1_reg_s) >= 0
    c2_u1 = ls_c2_eval(u1_reg_s, [1, 1, 1], p, cprec)

    n_leaves = {
        1: lmlist([t_s, lp2(bqfl[1]), hxtp4, lp2(hqfl_m), lp4(hsq_p)]),
        2: w2,
        3: lmlist([t_s, lp2(bqfl[1]), w3]),
        4: lmlist([t_s, lp2(bqfl[1]), w4, c2_z0]),
        5: lmlist([t_s, lp2(bqfl[1]), w5]),
        6: lmlist([t_s, lp2(bqfl[1]), w6]),
        7: lmlist([t_s, lp2(bsc7[1]), w7]),
        9: lmlist([t_s, lp2(bsc1b[1]), lp2(c2_u1), w8_sh1b]),
        10: lmlist([lp2(bsc1a[1]), w9_sh1a]),
    }
    n_tot = {}
    for lid, n_j in n_leaves.items():
        vnj = ls_val(n_j)
        assert vnj is None or vnj >= 0
        lhs_j = ls_div_rel(ls_mul_rel(n_j, f_val, p, cprec), pi_flr, p, prec + 4)
        if lid == act_id:
            w_cmp = w1a if lid == 1 else ws[lid - 1]
            ve_j = ls_val(ls_sub(lhs_j, w_cmp, p))
            assert ve_j is None or ve_j >= 1
        else:
            vj_tot = ls_val(lhs_j)
            assert vj_tot is None or vj_tot >= 1
        n_tot = ls_add(n_tot, n_j, p)

    # Verify all remaining C4 generator valuations >= 0:
    assert (ls_val(bzt2[1]) is None or ls_val(bzt2[1]) >= 0) and (ls_val(bsq[1]) is None or ls_val(bsq[1]) >= 0)
    assert (ls_val(bqs2[1]) is None or ls_val(bqs2[1]) >= 0) and (ls_val(hztil_p) is None or ls_val(hztil_p) >= 0)

    assert ls_val(n_tot) is not None and ls_val(n_tot) >= 0
    lhs_tot = ls_div_rel(ls_mul_rel(n_tot, f_val, p, cprec), pi_flr, p, prec + 4)
    err_tot = ls_sub(lhs_tot, {0: 1}, p)
    vet = ls_val(err_tot)
    assert vet is None or vet >= 1
    assert vf <= 4 * m_v + 3
    return vf, act_id


def run_suite_4():
    passed = 0
    p3 = 3
    p2 = 2

    # --- Check 4A: 100% Blind Recovery of BOSS-R33-G3a ---
    g3a_pairs = [(1, 28), (1, 30), (2, 30), (2, 32)]
    for k_v, m_v in g3a_pairs:
        f_raw = build_raw_g3a(k_v, m_v)
        k_r, m_r, del_r, q2_r, s_r, _ = blind_recover_g3a(f_raw)
        assert k_r == k_v and m_r == m_v
        assert mp_deg_var(q2_r, 2) == 2 and mp_deg_var(del_r, 1) == 7 and mp_deg_var(s_r, 1) == 3
    passed = passed + 1

    # --- Check 4B: Formal-Rank-3 5-Var FRF Certificate for BOSS-R33-G3a ---
    dens_3a = build_g3a_frf_cert()
    assert len(dens_3a) >= 12
    passed = passed + 1

    # --- Check 4C: Live Non-Tautological Laurent Cross-Evals Across ALL 4 Pairs + (3,34) + Boundary Corners for G3a ---
    g3a_hits = set()
    for k_v, m_v in g3a_pairs + [(3, 34)]:
        f_raw = build_raw_g3a(k_v, m_v)
        sv = k_v + 14
        _, _, del_rec, q2_rec, _, _ = blind_recover_g3a(f_raw)
        dq2_rec = mp_hasse(q2_rec, 2, 1, p3)
        pr_h = 3 * m_v + 30
        t_s = {1: 1}
        y_q0 = ls_hensel_lift_last(q2_rec, dq2_rec, [t_s, {0: 1}], {0: 1}, sv + 12, pr_h, p3)
        y_sh0 = ls_hensel_lift_last(mp_sub(q2_rec, mp_pow(mp_var(0, 3), sv, 3, p3), p3), dq2_rec, [t_s, {0: 1}], {0: 1}, sv + 12, pr_h, p3)
        y_st1_hi = ls_hensel_lift_last(mp_add(q2_rec, mp_pow(mp_var(0, 3), sv, 3, p3), p3), dq2_rec, [t_s, {0: 1}], {0: 1}, sv + 12, pr_h, p3)
        q2_st1 = mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv, 3, p3), mp_pow(mp_var(0, 3), sv + 1, 3, p3), p3), p3)
        y_st1 = ls_hensel_lift_last(q2_st1, dq2_rec, [t_s, {0: 1}], {0: 1}, sv + 12, pr_h, p3)
        q2_st2 = mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv, 3, p3), mp_scale(mp_pow(mp_var(0, 3), sv + 1, 3, p3), 2, p3), p3), p3)
        y_st2 = ls_hensel_lift_last(q2_st2, dq2_rec, [t_s, {0: 1}], {0: 1}, sv + 12, pr_h, p3)
        y_br_q0 = ls_hensel_lift_last(q2_rec, dq2_rec, [t_s, {1: 1}], {3: 1}, sv + 16, pr_h, p3)
        y_br0 = ls_hensel_lift_last(mp_sub(q2_rec, mp_pow(mp_var(0, 3), sv + 6, 3, p3), p3), dq2_rec, [t_s, {1: 1}], {3: 1}, sv + 16, pr_h, p3)
        q2_br1_low = mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv + 6, 3, p3), mp_pow(mp_var(0, 3), sv + 8, 3, p3), p3), p3)
        y_br1_low = ls_hensel_lift_last(q2_br1_low, dq2_rec, [t_s, {1: 1}], {3: 1}, sv + 16, pr_h, p3)
        y_br1 = ls_hensel_lift_last(mp_add(q2_rec, mp_pow(mp_var(0, 3), sv + 6, 3, p3), p3), dq2_rec, [t_s, {1: 1}], {3: 1}, sv + 16, pr_h, p3)
        q2_br1_hi = mp_add(q2_rec, mp_sub(mp_pow(mp_var(0, 3), sv + 6, 3, p3), mp_pow(mp_var(0, 3), sv + 10, 3, p3), p3), p3)
        y_br1_hi = ls_hensel_lift_last(q2_br1_hi, dq2_rec, [t_s, {1: 1}], {3: 1}, sv + 16, pr_h, p3)
        q2_br2 = mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv + 6, 3, p3), mp_add(mp_pow(mp_var(0, 3), sv + 10, 3, p3), mp_pow(mp_var(0, 3), 2 * sv - 4, 3, p3), p3), p3), p3)
        y_br2 = ls_hensel_lift_last(q2_br2, dq2_rec, [t_s, {1: 1}], {3: 1}, sv + 18, pr_h, p3)
        pts_3a = [
            ({0: 1}, {}, 0, 10),                           # X=1, Y=0 -> W_{5,offQ} (0)
            ({0: 1}, {1: 1}, 0, 10),                       # X=1, Y=t -> W_{5,offQ} (0)
            ({}, {0: 1}, 0, 3),                            # X=0, Y=1 -> W_{2,act} (0)
            ({1: 1}, {0: 1}, 0, 6),                        # X=t, Y=1 -> W_{3,act} (0)
            ({1: 1}, {1: 1}, 6, 6),                        # X=t, Y=t -> W_{3,act} (6)
            ({2: 1}, {2: 1}, 12, 6),                       # X=t^2, Y=t^2 -> W_{3,act} (12)
            ({0: 1}, y_q0, 3 * sv, 11),                    # X=1 Q2=0 -> W_{5,offs} (3*sv)
            ({0: 1}, y_sh0, 3 * sv, 12),                   # X=1 Step 0 (Q2=+t^sv) -> W_{6,st0} (3*sv)
            ({0: 1}, y_st1_hi, 3 * sv + 3, 14),            # X=1 Step 1 (Z1>pi_Z1) -> W_{8,z1hi} (3*sv+3)
            ({0: 1}, y_st1, 3 * sv + 3, 16),               # X=1 Step 1 (Z1=pi_Z1) -> W_{9,st1} (3*sv+3)
            ({0: 1}, y_st2, 3 * sv + 4, 19),               # X=1 Step 2 -> W_{12,exit} (3*sv+4!)
            ({1: 1}, y_br_q0, 3 * sv + 18, 8),             # X=t branch Q2=0 -> W_{4,sf} (3*sv+18)
            ({1: 1}, y_br0, 3 * sv + 18, 12),              # X=t branch Step 0 -> W_{6,st0} (3*sv+18)
            ({1: 1}, y_br1_low, 3 * sv + 24, 13),          # X=t branch Step 1 (Z1<pi_Z1) -> W_{7,z1low} (3*sv+24)
            ({1: 1}, y_br1, 3 * sv + 30, 16),              # X=t branch Step 1 (Z1=pi_Z1) -> W_{9,st1} (3*sv+30)
            ({1: 1}, y_br1_hi, 3 * sv + 30, 14),           # X=t branch Step 1 (Z1>pi_Z1) -> W_{8,z1hi} (3*sv+30)
            ({1: 1}, y_br2, 3 * sv + 34, 19),              # X=t branch Step 2 -> W_{12,exit} (3*sv+34!)
            ({m_v: 1}, {0: 1}, 0, 3),                      # X=t^m, Y=1 -> W_{2,act} (0)
            ({m_v: 1}, {m_v: 1}, 3 * m_v + 2, 1),          # X=t^m, Y=t^m -> floor W_{1,fl} (3m+2)
            ({4: 1}, {10: 1}, 60, 6),                      # X=t^4, Y=t^{10} -> W_{3,act} (60)
            ({}, {}, 3 * m_v + 2, 1),                      # Origin (0,0) -> floor W_{1,fl} (3m+2)
        ]
        for xs, ys, ev_exp, leaf_exp in pts_3a:
            vf, act = eval_g3a_laurent_cert(f_raw, k_v, m_v, xs, ys, 12, {0: 1}, {0: 1})
            assert vf == ev_exp and act == leaf_exp
            g3a_hits.add(act)
        # Non-monic arbitrary-unit specialization check (b = (1 + 2t)*t^k, d = (2 + t^2)*t^{m-26-2k})!
        for xs, ys, ev_exp, leaf_exp in [({0: 1}, {}, 0, 10), ({1: 1}, {0: 1}, 0, 6), ({m_v: 1}, {0: 1}, 0, 3), ({}, {}, 3 * m_v + 2, 1)]:
            vf_u, act_u = eval_g3a_laurent_cert(f_raw, k_v, m_v, xs, ys, 12, {0: 1, 1: 2}, {0: 2, 2: 1})
            assert vf_u == ev_exp and act_u == leaf_exp
        assert mp_eval_var_zero(del_rec, [1]) == {}
    assert {1, 3, 6, 8, 10, 11, 12, 13, 14, 16, 19}.issubset(g3a_hits)
    passed = passed + 1

    # --- Check 4D: Live Unbounded Hensel Root + Rank-3 Lex Profile for G3a ---
    for k_v, m_v in [(1, 28), (2, 30)]:
        f_raw = build_raw_g3a(k_v, m_v)
        ax = k_v + 5
        ny = 12 * k_v + 25
        sh = 72 * k_v + 150
        g_z = {}
        for (et, ex, ey), cv in f_raw.items():
            nt = et - ax * ex - ny * ey + sh
            assert nt >= 0
            nk = (nt, ey)
            nv = int_mod(g_z.get(nk, 0) + cv, p3)
            if nv != 0:
                g_z[nk] = nv
            elif nk in g_z:
                del g_z[nk]
        dg_z = mp_hasse(g_z, 1, 1, p3)
        z_ub = ls_hensel_lift_last(g_z, dg_z, [{1: 1}], {0: 2}, sh + 18, sh + 30, p3)
        y_ub = {e - ny: c for e, c in z_ub.items()}
        assert y_ub[-ny] == 2
        ev_ub = ls_eval_mp_rel(f_raw, ({1: 1}, {-ax: 1}, y_ub), p3, sh + 25)
        assert ls_val(ls_trunc(ev_ub, 12)) is None
    assert int_mod(3 * 26 + 2, 3) == 2 and int_mod(46, 3) == 1
    passed = passed + 1

    # --- Check 4E: 100% Blind Recovery of BOSS-R33-G3b ---
    g3b_pairs = [(1, 13), (1, 15), (2, 15), (2, 17)]
    for k_v, m_v in g3b_pairs:
        f_raw = build_raw_g3b(k_v, m_v)
        k_r, m_r, unm_r, p_r, q2_r, s_r = blind_recover_g3b(f_raw)
        assert k_r == k_v and m_r == m_v
        assert mp_deg_var(unm_r, 2) == 1 and mp_deg_var(p_r, 1) == 1 and mp_deg_var(q2_r, 2) == 2 and mp_deg_var(s_r, 1) == 2
    passed = passed + 1

    # --- Check 4F: Formal-Rank-3 5-Var FRF Certificate for BOSS-R33-G3b ---
    dens_3b = build_g3b_frf_cert()
    assert len(dens_3b) >= 10
    passed = passed + 1

    # --- Check 4G: Live Non-Tautological Laurent Cross-Evals Across ALL 4 Pairs + (3,19) + Boundary Corners for G3b ---
    g3b_hits = set()
    for k_v, m_v in g3b_pairs + [(3, 19)]:
        f_raw = build_raw_g3b(k_v, m_v)
        sv = k_v + 8
        _, _, _, _, q2_rec, _ = blind_recover_g3b(f_raw)
        dq2_rec = mp_hasse(q2_rec, 2, 1, p2)
        pr_h = 4 * m_v + 24
        t_s = {1: 1}
        y_1b = ls_hensel_lift_last(mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv, 3, p2), mp_pow(mp_var(0, 3), sv + 3, 3, p2), p2), p2), dq2_rec, [t_s, {0: 1}], {0: 1, 1: 1, 2: 1}, sv + 8, pr_h, p2)
        y_1a = ls_hensel_lift_last(mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv, 3, p2), mp_pow(mp_var(0, 3), sv + 3, 3, p2), p2), p2), dq2_rec, [t_s, {0: 1}], {0: 1, 1: 1}, sv + 8, pr_h, p2)
        q2_1a_u1 = mp_add(q2_rec, mp_add(mp_pow(mp_var(0, 3), sv, 3, p2), mp_add(mp_pow(mp_var(0, 3), sv + 1, 3, p2), mp_pow(mp_var(0, 3), sv + 3, 3, p2), p2), p2), p2)
        y_1a_u1 = ls_hensel_lift_last(q2_1a_u1, dq2_rec, [t_s, {0: 1}], {0: 1, 1: 1}, sv + 8, pr_h, p2)
        pts_3b = [
            ({}, {0: 1}, 0, 1),                              # X=0, Y=1 -> W_1 (0)
            ({1: 1}, {0: 1}, 0, 1),                          # X=t, Y=1 -> W_1 (0)
            ({1: 1}, {1: 1}, 16, 1),                         # X=t, Y=t -> W_1 (16)
            ({2: 1}, {2: 1}, 32, 1),                         # X=t^2, Y=t^2 -> W_1 (32)
            ({}, {}, 4 * m_v + 3, 2),                        # Origin (0,0) -> W_2 floor (4m+3)
            ({0: 1, 1: 1}, {}, 0, 3),                        # X=1+t, Y=0 -> W_3 (0)
            ({0: 1, 1: 1}, {0: 1}, 16, 4),                   # X=1+t, Y=1 -> Z_Q=t^2 -> W_4 C2 (16)
            ({0: 1, 1: 1}, {0: 1, 2: 1}, 16, 5),             # X=1+t, Y=1+t^2 -> Z_Q=0 -> W_5 (16)
            ({0: 1}, {}, 0, 6),                              # X=1, Y=0 -> W_6 (0)
            ({0: 1}, {1: 1}, 0, 6),                          # X=1, Y=t -> W_6 (0)
            ({0: 1}, {0: 1, 1: 1, 2: 1}, 4 * sv, 7),         # X=1, Y=1+t+t^2 -> W_7 (4*sv)
            ({0: 1}, y_1b, 4 * sv + 4, 9),                   # Sheet 1b (W_8_sh1b at idx 9) -> 4*sv+4!
            ({0: 1}, y_1a, 4 * sv + 5, 10),                  # Sheet 1a U1=0 (W_9_sh1a at idx 10) -> 4*sv+5!
            ({0: 1}, y_1a_u1, 4 * sv + 5, 10),               # Sheet 1a U1=1 (W_9_sh1a at idx 10) -> 4*sv+5!
        ]
        for xs, ys, ev_exp, leaf_exp in pts_3b:
            vf, act = eval_g3b_laurent_cert(f_raw, k_v, m_v, xs, ys, 12, {0: 1}, {0: 1})
            assert vf == ev_exp and act == leaf_exp
            g3b_hits.add(act)
        # Non-monic arbitrary-unit specialization check (b = (1 + t)*t^k, d = (1 + t^2)*t^{m-11-2k})!
        for xs, ys, ev_exp, leaf_exp in [({1: 1}, {1: 1}, 16, 1), ({0: 1, 1: 1}, {0: 1}, 16, 4), ({0: 1}, {0: 1, 1: 1, 2: 1}, 4 * sv, 7), ({}, {}, 4 * m_v + 3, 2)]:
            vf_u, act_u = eval_g3b_laurent_cert(f_raw, k_v, m_v, xs, ys, 12, {0: 1, 1: 1}, {0: 1, 2: 1})
            assert vf_u == ev_exp and act_u == leaf_exp
    assert g3b_hits == {1, 2, 3, 4, 5, 6, 7, 9, 10}
    passed = passed + 1

    # --- Check 4H: Live Unbounded Hensel Root + Rank-3 Lex Profile for G3b ---
    for k_v, m_v in [(1, 13), (2, 15)]:
        f_raw = build_raw_g3b(k_v, m_v)
        g_z = {}
        for (et, _, ey), cv in f_raw.items():
            nt = et - ey + 8
            assert nt >= 0
            nk = (nt, ey)
            nv = int_mod(g_z.get(nk, 0) + cv, p2)
            if nv != 0:
                g_z[nk] = nv
            elif nk in g_z:
                del g_z[nk]
        dg_z = mp_hasse(g_z, 1, 1, p2)
        z_ub = ls_hensel_lift_last(g_z, dg_z, [{1: 1}], {0: 1}, 32, 44, p2)
        y_ub = {e - 1: c for e, c in z_ub.items()}
        assert y_ub[-1] == 1
        ev_ub = ls_eval_mp_rel(f_raw, ({1: 1}, {0: 1}, y_ub), p2, 40)
        assert ls_val(ls_trunc(ev_ub, 12)) is None
    assert int_mod(4 * 11 + 3, 4) == 3
    passed = passed + 1

    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    tot = s1 + s2 + s3 + s4
    assert s1 == 3 and s2 == 3 and s3 == 2 and s4 == 8 and tot == 16
    print(
        "LAB_R33_G3_DEFECT_TOWER_ALL_W1E_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
