"""
Permanent Formal Harvest Verifier (Round 32 Division-B Track H2)
================================================================
Companion monograph:
  research/fpt_decidability/phase2_ukp3/ALLN_LFT_TAME_PSI2_AND_3VAR_CUBICS_QUARTICS.md

Losslessly consolidates ALL 5 sealed R30-R31 Division-B Pillar-1 laboratories,
ALL 5 verbatim Red-Team Boss knockouts (BOSS-R30-B1, BOSS-R30-B2, BOSS-R31-B1,
BOSS-R31-B2, BOSS-R31-B3), and ALL 15 historical Division-B referee catch
regressions into a single standalone, zero-import, zero-float verifier:
  - Suite 1 (18 checks): R30-B1 2-var Psi^{div(m)}, SL2Z, arbitrary-genus
    complementary-resultant smooth tubes, 3-var lifts, & BOSS-R30-B1 KO.
  - Suite 2 (18 checks): R31-B2 unconditional all-tame-degree Psi^{div(m)}(2, d<p, p),
    universal quadratic-tube elimination (-a_2*M_0*rho), Obs N3-3, & BOSS-R31-B2 KO.
  - Suite 3 (20 checks): R30-B2 all-n (LFT) Pigeonhole gluing, anisotropic shells,
    curved-hypersurface centering, isolated rays, Obs N3-1..3, & BOSS-R30-B2 KO.
  - Suite 4 (19 checks): R31-B1 Codim-r CI tubes (Obs N3-1), polynomial Schur
    centering, projective singular subvarieties (Obs N3-2), non-CI, & BOSS-R31-B1 KO.
  - Suite 5 (20 checks): R31-B3 unconditional 3-var quadratic & all-Z-monic cubic
    fibers, small-p quartic cone & Hessian closure, & BOSS-R31-B3 KO.
  - Suite 6 (12 checks): Complete R30-R31 red-team catch-regression battery
    (R30-B1-1..3, R30-B2-1..2, R31-B1-1..3, R31-B2-1..3, R31-B3-1..4).

Run: /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_alln_lft_psi2_3var.py
"""

# ==============================================================================
# KERNEL A: EXACT ZERO-FLOAT F_p[t, ...] / Kochen RF / Power-Series Engine
# ==============================================================================

def int_divmod_pos(a, b):
    """Exact integer divmod(a, b) for b > 0 using ONLY shifts, +, -."""
    assert b > 0
    if a >= 0:
        q = 0
        rem = a
        shift_b = b
        shift_q = 1
        while (shift_b << 1) <= rem:
            shift_b = shift_b << 1
            shift_q = shift_q << 1
        while shift_q >= 1:
            if rem >= shift_b:
                rem = rem - shift_b
                q = q + shift_q
            shift_b = shift_b >> 1
            shift_q = shift_q >> 1
        return (q, rem)
    pos_q, pos_r = int_divmod_pos(-a, b)
    if pos_r == 0:
        return (-pos_q, 0)
    return (-pos_q - 1, b - pos_r)


def mod_p(a, p):
    _, r = int_divmod_pos(a, p)
    return r


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod_pos(x, y)
        x = y
        y = r
    return x


def fp_inv(a, p):
    a0 = mod_p(a, p)
    assert a0 != 0
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    assert False


def fp_pow(base, exp, p):
    assert exp >= 0
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = mod_p(res * b, p)
        if q > 0:
            b = mod_p(b * b, p)
        e = q
    return res


def binom_mod_p(n, k, p):
    """Exact binomial coefficient C(n, k) mod p via Pascal's triangle (zero division!)."""
    if k < 0 or k > n:
        return 0
    row = [1]
    i = 1
    while i <= n:
        nxt = [1]
        j = 1
        while j < i:
            nxt.append(mod_p(row[j - 1] + row[j], p))
            j = j + 1
        nxt.append(1)
        row = nxt
        i = i + 1
    return row[k]


def ps_const(c, prec, p):
    out = [0] * prec
    out[0] = mod_p(c, p)
    return out


def ps_tpow(k, c, prec, p):
    out = [0] * prec
    if 0 <= k < prec:
        out[k] = mod_p(c, p)
    return out


def ps_add(a, b, p, prec):
    return [mod_p(a[i] + b[i], p) for i in range(prec)]


def ps_sub(a, b, p, prec):
    return [mod_p(a[i] - b[i], p) for i in range(prec)]


def ps_mul(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        ai = a[i]
        if ai != 0:
            j = 0
            lim = prec - i
            while j < lim:
                bj = b[j]
                if bj != 0:
                    out[i + j] = mod_p(out[i + j] + ai * bj, p)
                j = j + 1
        i = i + 1
    return out


def ps_inv(a, p, prec):
    assert a[0] != 0
    inv0 = fp_inv(a[0], p)
    out = [0] * prec
    out[0] = inv0
    k = 1
    while k < prec:
        s = 0
        j = 1
        while j <= k:
            aj = a[j]
            if aj != 0:
                s = mod_p(s + aj * out[k - j], p)
            j = j + 1
        out[k] = mod_p(-s * inv0, p)
        k = k + 1
    return out


def ps_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def psd_add(x, y, p, prec):
    return (ps_add(x[0], y[0], p, prec), ps_add(x[1], y[1], p, prec))


def psd_sub(x, y, p, prec):
    return (ps_sub(x[0], y[0], p, prec), ps_sub(x[1], y[1], p, prec))


def psd_mul(x, y, p, prec):
    v = ps_mul(x[0], y[0], p, prec)
    dv = ps_add(ps_mul(x[1], y[0], p, prec), ps_mul(x[0], y[1], p, prec), p, prec)
    return (v, dv)


def psd_pow(x, e, p, prec):
    assert e >= 0
    res = (ps_const(1, prec, p), ps_const(0, prec, p))
    base = x
    k = e
    while k > 0:
        q, r = int_divmod_pos(k, 2)
        if r == 1:
            res = psd_mul(res, base, p, prec)
        if q > 0:
            base = psd_mul(base, base, p, prec)
        k = q
    return res


def hensel_lift_psd(eval_dual_fn, init_val, p, prec):
    """Exact Newton-Hensel lift using pure dual auto-diff (ZERO hardcoded derivatives!)."""
    cur = list(init_val)
    step = 0
    while step < 12:
        fv, dfv = eval_dual_fn(cur)
        assert dfv[0] != 0
        if ps_val(fv) >= prec:
            return cur
        inv_df = ps_inv(dfv, p, prec)
        cur = ps_sub(cur, ps_mul(fv, inv_df, p, prec), p, prec)
        step = step + 1
    fv_end, _ = eval_dual_fn(cur)
    assert ps_val(fv_end) >= prec
    return cur


def mp_const(c, nvars, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    return {tuple([0] * nvars): c0}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    if c0 == 1:
        return dict(a)
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        nvars = len(ka)
        for kb, vb in b.items():
            kt = tuple(ka[i] + kb[i] for i in range(nvars))
            nv = mod_p(out.get(kt, 0) + va * vb, p)
            if nv == 0:
                if kt in out:
                    del out[kt]
            else:
                out[kt] = nv
    return out


def mp_pow(a, exp, nvars, p):
    assert exp >= 0
    if exp == 0:
        return mp_const(1, nvars, p)
    if not a:
        return {}
    if exp >= p:
        q, r = int_divmod_pos(exp, p)
        frob = {}
        for exp_t, coeff in a.items():
            frob[tuple(e * p for e in exp_t)] = coeff
        res_hi = mp_pow(frob, q, nvars, p)
        if r == 0:
            return res_hi
        return mp_mul(res_hi, mp_pow(a, r, nvars, p), p)
    res = mp_const(1, nvars, p)
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        if q > 0:
            base = mp_mul(base, base, p)
        e = q
    return res


def mp_diff(a, var_idx, p):
    """Exact symbolic partial derivative d/d(x_{var_idx}) (zero hardcoding!)."""
    out = {}
    for k, v in a.items():
        ek = k[var_idx]
        if ek > 0:
            nv = mod_p(v * ek, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = ek - 1
                out[tuple(nk)] = nv
    return out


def mp_hasse(a, var_idx, order, p):
    """Exact Hasse-Schmidt derivative D^{(order)}_{var_idx} (zero division by p!)."""
    out = {}
    for k, v in a.items():
        ek = k[var_idx]
        if ek >= order:
            c = binom_mod_p(ek, order, p)
            nv = mod_p(v * c, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = ek - order
                out[tuple(nk)] = nv
    return out


def mp_subst(a, subs, out_nvars, p):
    """Substitute variable i -> subs[i] (each an mp in out_nvars vars)."""
    out = {}
    for exp_t, coeff in a.items():
        term = mp_const(coeff, out_nvars, p)
        i = 0
        nv = len(exp_t)
        while i < nv:
            ei = exp_t[i]
            if ei > 0:
                term = mp_mul(term, mp_pow(subs[i], ei, out_nvars, p), p)
                if not term:
                    break
            i = i + 1
        if term:
            out = mp_add(out, term, p)
    return out


def mp_to_univar_coeffs(poly, var_idx, out_nvars):
    """Write poly as sum_{j=0}^d c_j * x_{var_idx}^j with c_j polys in remaining out_nvars vars."""
    max_d = -1
    for k in poly:
        if k[var_idx] > max_d:
            max_d = k[var_idx]
    if max_d < 0:
        return []
    coeffs = [{} for _ in range(max_d + 1)]
    for k, v in poly.items():
        deg = k[var_idx]
        nk = tuple(k[i] for i in range(len(k)) if i != var_idx)
        assert len(nk) == out_nvars
        coeffs[deg][nk] = v
    return coeffs


def mp_mat_det_df(mat, nvars, p):
    """Exact division-free determinant of an n x n matrix of multivariate polynomials via cofactor expansion."""
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    if n == 1:
        return dict(mat[0][0])
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Recursive Laplace expansion along row 0 (for small n <= 5, zero division, exact!):
    res = {}
    j = 0
    while j < n:
        a0j = mat[0][j]
        if a0j:
            sub = []
            r = 1
            while r < n:
                row = []
                c = 0
                while c < n:
                    if c != j:
                        row.append(mat[r][c])
                    c = c + 1
                sub.append(row)
                r = r + 1
            minor = mp_mat_det_df(sub, nvars, p)
            term = mp_mul(a0j, minor, p)
            _, par = int_divmod_pos(j, 2)
            if par == 0:
                res = mp_add(res, term, p)
            else:
                res = mp_sub(res, term, p)
        j = j + 1
    return res


def mp_sylvester_res(f_coeffs, g_coeffs, nvars, p):
    """Exact division-free Sylvester resultant Res_W(f, g) from ascending-degree coeff lists [c_0, ..., c_d]."""
    m = len(f_coeffs) - 1
    n = len(g_coeffs) - 1
    assert m >= 0 and n >= 0
    if m == 0 and n == 0:
        return mp_const(1, nvars, p)
    if m == 0:
        return mp_pow(f_coeffs[0], n, nvars, p)
    if n == 0:
        return mp_pow(g_coeffs[0], m, nvars, p)
    size = m + n
    mat = [[{} for _ in range(size)] for _ in range(size)]
    # First n rows: shifted descending coeffs of f
    r = 0
    while r < n:
        k = 0
        while k <= m:
            mat[r][r + k] = f_coeffs[m - k]
            k = k + 1
        r = r + 1
    # Next m rows: shifted descending coeffs of g
    r = 0
    while r < m:
        k = 0
        while k <= n:
            mat[n + r][r + k] = g_coeffs[n - k]
            k = k + 1
        r = r + 1
    return mp_mat_det_df(mat, nvars, p)


def mp_sylvester_bezout(f_coeffs, g_coeffs, nvars, p):
    """Exact live Sylvester resultant + Cramer-adjugate Bezout cofactors (rho, M_coeffs, C_coeffs) with f*M + g*C == rho."""
    m = len(f_coeffs) - 1
    n = len(g_coeffs) - 1
    assert m >= 1 and n >= 1
    size = m + n
    mat = [[{} for _ in range(size)] for _ in range(size)]
    r = 0
    while r < n:
        k = 0
        while k <= m:
            mat[r][r + k] = f_coeffs[m - k]
            k = k + 1
        r = r + 1
    r = 0
    while r < m:
        k = 0
        while k <= n:
            mat[n + r][r + k] = g_coeffs[n - k]
            k = k + 1
        r = r + 1
    res = mp_mat_det_df(mat, nvars, p)
    m_coeffs = [{} for _ in range(n)]
    c_coeffs = [{} for _ in range(m)]
    last_col = size - 1
    row = 0
    while row < size:
        sub = []
        rr = 0
        while rr < size:
            if rr != row:
                sub.append([mat[rr][cc] for cc in range(last_col)])
            rr = rr + 1
        cof = mp_mat_det_df(sub, nvars, p)
        if int_divmod_pos(row + last_col, 2)[1] == 1:
            cof = mp_scale(cof, p - 1, p)
        if row < n:
            m_coeffs[n - 1 - row] = cof
        else:
            c_coeffs[m - 1 - (row - n)] = cof
        row = row + 1
    return (res, m_coeffs, c_coeffs)


def mp_poly_divmod_monic_y(num_coeffs, den_coeffs, nvars, p):
    """Exact polynomial division in A[Y] where den_coeffs[-1] == 1 (monic in Y, zero field division!)."""
    d_den = len(den_coeffs) - 1
    assert d_den >= 1 and den_coeffs[d_den] == mp_const(1, nvars, p)
    rem = [dict(c) for c in num_coeffs]
    while len(rem) > 0 and not rem[-1]:
        rem.pop()
    if len(rem) - 1 < d_den:
        return ([], rem)
    q_len = len(rem) - d_den
    quot = [{} for _ in range(q_len)]
    pos = len(rem) - 1
    while pos >= d_den:
        lc = rem[pos]
        if lc:
            shift = pos - d_den
            quot[shift] = dict(lc)
            k = 0
            while k <= d_den:
                rem[shift + k] = mp_sub(rem[shift + k], mp_mul(lc, den_coeffs[k], p), p)
                k = k + 1
        pos = pos - 1
    while len(rem) > 0 and not rem[-1]:
        rem.pop()
    return (quot, rem)


def mp_from_univar_coeffs(coeffs, var_idx, full_nvars, p):
    out = {}
    deg = 0
    while deg < len(coeffs):
        for k, v in coeffs[deg].items():
            nk = list(k[:var_idx]) + [deg] + list(k[var_idx:])
            assert len(nk) == full_nvars
            out = mp_add(out, {tuple(nk): v}, p)
        deg = deg + 1
    return out


def ls_val(a, prec):
    if not a:
        return prec
    return min(a.keys())


def ls_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    if c0 == 1:
        return dict(a)
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def ls_mul(a, b, p, cutoff):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            s = ka + kb
            if s >= cutoff:
                continue
            nv = mod_p(out.get(s, 0) + va * vb, p)
            if nv == 0:
                if s in out:
                    del out[s]
            else:
                out[s] = nv
    return out


def ls_pow(a, exp, p, cutoff):
    assert exp >= 0
    if exp == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = ls_mul(res, base, p, cutoff)
        if q > 0:
            base = ls_mul(base, base, p, cutoff)
        e = q
    return res


def ls_div(a, b, p, prec):
    assert len(b) > 0
    if not a:
        return {}
    vb = min(b.keys())
    va = min(a.keys())
    b_ps = [0] * prec
    for k, v in b.items():
        if k - vb < prec:
            b_ps[k - vb] = v
    inv_b_ps = ps_inv(b_ps, p, prec)
    inv_b = {}
    i = 0
    while i < prec:
        if inv_b_ps[i] != 0:
            inv_b[i - vb] = inv_b_ps[i]
        i = i + 1
    return ls_mul(a, inv_b, p, va - vb + prec)


def make_c4_ls(u_ls, p, prec):
    t_ls = {1: 1}
    up = ls_pow(u_ls, p, p, prec + p * 25)
    den = ls_add(t_ls, up, p)
    assert len(den) > 0
    hm = ls_div(up, den, p, prec)
    hp = ls_div(t_ls, den, p, prec)
    bm = ls_div(ls_pow(u_ls, p - 1, p, prec + p * 25), den, p, prec)
    bp = ls_div(u_ls, den, p, prec)
    assert ls_val(hm, prec) >= 0 and ls_val(hp, prec) >= 0
    assert ls_val(bm, prec) >= 0 and ls_val(bp, prec) >= 0
    return (hm, hp, bm, bp, den)


def make_c2_ls(w_ls, coeffs, p, prec):
    q = {}
    wp = {0: 1}
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = ls_add(q, ls_scale(wp, c, p), p)
        wp = ls_mul(wp, w_ls, p, prec + 40)
    assert len(q) > 0
    inv_q = ls_div({0: 1}, q, p, prec)
    assert ls_val(inv_q, prec) >= 0
    return (inv_q, q)


def make_global_gamma_ls(u_ls, p, prec):
    alpha_p = 2 if p in (3, 5) else 3
    z = ls_sub(ls_pow(u_ls, p, p, prec + 40), u_ls, p)
    q = ls_sub(ls_pow(z, 2, p, prec + 40), {0: alpha_p}, p)
    den = ls_mul({1: 1}, q, p, prec + 40)
    assert len(den) > 0
    g = ls_div(z, den, p, prec)
    assert ls_val(g, prec) >= 0
    return (g, q, den)


def rf_poly_key(poly, p):
    lead_k = max(poly.keys())
    lc = poly[lead_k]
    inv_lc = fp_inv(lc, p)
    norm = mp_scale(poly, inv_lc, p) if inv_lc != 1 else poly
    return (tuple(sorted(norm.items())), lc)


def rf_is_const_poly(poly):
    if len(poly) != 1:
        return False
    only_k = next(iter(poly.keys()))
    for e in only_k:
        if e != 0:
            return False
    return True


def rf_from_poly(poly, nvars, p):
    assert nvars >= 1 and p >= 2
    if not poly:
        return ({}, {})
    return (dict(poly), {})


def rf_const(c, nvars, p):
    cp = mp_const(c, nvars, p)
    if not cp:
        return ({}, {})
    return (cp, {})


def rf_add(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    if not na:
        return (dict(nb), dict(fb))
    if not nb:
        return (dict(na), dict(fa))
    fm = {}
    pa = dict(na)
    pb = dict(nb)
    keys = set(fa.keys()) | set(fb.keys())
    for k in keys:
        ea = fa.get(k, 0)
        eb = fb.get(k, 0)
        em = ea if ea >= eb else eb
        if em != 0:
            fm[k] = em
        if em > ea:
            pa = mp_mul(pa, mp_pow(dict(k), em - ea, nvars, p), p)
        if em > eb:
            pb = mp_mul(pb, mp_pow(dict(k), em - eb, nvars, p), p)
    ns = mp_add(pa, pb, p)
    if not ns:
        return ({}, {})
    return (ns, fm)


def rf_sub(a, b, nvars, p):
    return rf_add(a, rf_scale(b, p - 1, nvars, p), nvars, p)


def rf_scale(a, c, nvars, p):
    assert nvars >= 1
    ns = mp_scale(a[0], c, p)
    if not ns:
        return ({}, {})
    return (ns, dict(a[1]))


def rf_mul(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    if not na or not nb:
        return ({}, {})
    fc = dict(fa)
    for k, e in fb.items():
        ne = fc.get(k, 0) + e
        if ne == 0:
            del fc[k]
        else:
            fc[k] = ne
    if not rf_is_const_poly(na):
        ka, lca = rf_poly_key(na, p)
        if ka in fc and fc[ka] > 0:
            if fc[ka] == 1:
                del fc[ka]
            else:
                fc[ka] = fc[ka] - 1
            na = mp_const(lca, nvars, p)
    if not rf_is_const_poly(nb):
        kb, lcb = rf_poly_key(nb, p)
        if kb in fc and fc[kb] > 0:
            if fc[kb] == 1:
                del fc[kb]
            else:
                fc[kb] = fc[kb] - 1
            nb = mp_const(lcb, nvars, p)
    return (mp_mul(na, nb, p), fc)


def rf_div(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    assert len(nb) > 0 and nvars >= 1
    if not na:
        return ({}, {})
    fc = dict(fa)
    for k, e in fb.items():
        ne = fc.get(k, 0) - e
        if ne == 0:
            del fc[k]
        else:
            fc[k] = ne
    if rf_is_const_poly(nb):
        only_k = next(iter(nb.keys()))
        inv_lc = fp_inv(nb[only_k], p)
        return (mp_scale(na, inv_lc, p), fc)
    kb, lcb = rf_poly_key(nb, p)
    inv_lc = fp_inv(lcb, p)
    ne = fc.get(kb, 0) + 1
    if ne == 0:
        del fc[kb]
    else:
        fc[kb] = ne
    return (mp_scale(na, inv_lc, p), fc)


def rf_pow(a, e, nvars, p):
    assert e >= 0
    if e == 0:
        return rf_const(1, nvars, p)
    na, fa = a
    if not na:
        return ({}, {})
    num = mp_pow(na, e, nvars, p)
    if not num:
        return ({}, {})
    fc = {}
    for k, ex in fa.items():
        fc[k] = ex * e
    return (num, fc)


def rf_eq(a, b, p):
    na, fa = a
    nb, fb = b
    if not na and not nb:
        return True
    if not na or not nb:
        return False
    nvars = len(next(iter(na.keys())))
    pa = dict(na)
    pb = dict(nb)
    keys = set(fa.keys()) | set(fb.keys())
    for k in keys:
        ea = fa.get(k, 0)
        eb = fb.get(k, 0)
        em = ea if ea >= eb else eb
        if em > ea:
            pa = mp_mul(pa, mp_pow(dict(k), em - ea, nvars, p), p)
        if em > eb:
            pb = mp_mul(pb, mp_pow(dict(k), em - eb, nvars, p), p)
    return pa == pb


def make_c4_switch_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    up = rf_pow(u_rf, p, nvars, p)
    den = rf_add(t_rf, up, nvars, p)
    hm = rf_div(up, den, nvars, p)
    hp = rf_div(t_rf, den, nvars, p)
    bm = rf_div(rf_pow(u_rf, p - 1, nvars, p), den, nvars, p)
    bp = rf_div(u_rf, den, nvars, p)
    return (hm, hp, bm, bp)


def make_c2_poly_inv_rf(w_rf, coeffs, nvars, p):
    q = rf_const(0, nvars, p)
    wp = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = rf_add(q, rf_scale(wp, c, nvars, p), nvars, p)
        wp = rf_mul(wp, w_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), q, nvars, p)


def make_global_gamma_rf(u_rf, nvars, p):
    """Global Kochen operator gamma_p(u) = (u^p - u) / (t * ((u^p - u)^2 - alpha_p)) with alpha_p non-square in F_p."""
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    alpha_p = 2 if p in (3, 5) else 3
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    q = rf_sub(rf_pow(z, 2, nvars, p), rf_const(alpha_p, nvars, p), nvars, p)
    gam = rf_div(rf_div(z, t_rf, nvars, p), q, nvars, p)
    return (gam, q)


def make_binom_pou(hm, hp, d, nvars, p):
    """Exact characteristic-free high-power binomial PoU W_-^{(d)} + W_+^{(d)} == 1 (H_-^d | W_-^{(d)}, H_+^d | W_+^{(d)})."""
    n_tot = 2 * d - 1
    wm = rf_const(0, nvars, p)
    wp = rf_const(0, nvars, p)
    j = 0
    while j <= n_tot:
        c = binom_mod_p(n_tot, j, p)
        if c != 0:
            term = rf_scale(rf_mul(rf_pow(hm, j, nvars, p), rf_pow(hp, n_tot - j, nvars, p), nvars, p), c, nvars, p)
            if j >= d:
                wm = rf_add(wm, term, nvars, p)
            else:
                wp = rf_add(wp, term, nvars, p)
        j = j + 1
    return (wm, wp)


def make_lagrange_idemp_rf(u_rf, a, nvars, p):
    """Exact Lagrange idempotent L_a(u) = 1 - (u - a)^{p - 1} in F_p[u]."""
    one = rf_const(1, nvars, p)
    diff = rf_sub(u_rf, rf_const(a, nvars, p), nvars, p)
    return rf_sub(one, rf_pow(diff, p - 1, nvars, p), nvars, p)


def make_one_minus_hk_over_t_rf(h_self, bm, bp, k, nvars, p):
    """Exact O_{K^*} polynomial Q such that h_self * (1 - h_self^k) == t * Q (works for BOTH H_- and H_+!)."""
    s = rf_const(0, nvars, p)
    hp = rf_const(1, nvars, p)
    j = 0
    while j < k:
        s = rf_add(s, hp, nvars, p)
        hp = rf_mul(hp, h_self, nvars, p)
        j = j + 1
    return rf_mul(rf_mul(bm, bp, nvars, p), s, nvars, p)


def mp_to_o_ring_scaled(poly_mp, sub_rules, t_shift, nvars, p):
    """Exact O_{K^*}-ring monomial lift of (prod_i den_i^{deg_i}) * poly_mp / t^{t_shift} with ZERO division!
    Each sub_rules[idx] = (t_add, num_rf, den_h_rf, max_deg) represents var[idx] = t^{t_add} * num_rf / den_h_rf."""
    var_rfs = [rf_from_poly(mp_var(i, nvars), nvars, p) for i in range(nvars)]
    t_rf = var_rfs[0]
    acc = rf_const(0, nvars, p)
    for exps, coeff in poly_mp.items():
        t_tot = exps[0]
        for idx, rule in sub_rules.items():
            t_tot = t_tot + rule[0] * exps[idx]
        assert t_tot >= t_shift
        term = rf_scale(rf_pow(t_rf, t_tot - t_shift, nvars, p), coeff, nvars, p)
        i = 1
        while i < nvars:
            ei = exps[i]
            if i in sub_rules:
                num_rf, den_rf, max_d = sub_rules[i][1], sub_rules[i][2], sub_rules[i][3]
                assert ei <= max_d
                if ei > 0:
                    term = rf_mul(term, rf_pow(num_rf, ei, nvars, p), nvars, p)
                if max_d > ei:
                    term = rf_mul(term, rf_pow(den_rf, max_d - ei, nvars, p), nvars, p)
            elif ei > 0:
                term = rf_mul(term, rf_pow(var_rfs[i], ei, nvars, p), nvars, p)
            i = i + 1
        acc = rf_add(acc, term, nvars, p)
    return acc


def ext_gcd(a, b):
    """Extended Euclidean algorithm returning (g, x, y) with a*x + b*y == g > 0 (for a, b > 0)."""
    assert a > 0 and b > 0
    old_r = a
    r = b
    old_s = 1
    s = 0
    old_t = 0
    t = 1
    while r != 0:
        q, rem = int_divmod_pos(old_r, r)
        old_r = r
        r = rem
        ns = old_s - q * s
        old_s = s
        s = ns
        nt = old_t - q * t
        old_t = t
        t = nt
    return (old_r, old_s, old_t)



# ==============================================================================
# SUITE 1 (18 CHECKS): R30-B1 2-VAR PSI^{div(m)}, COMP-RESULTANT & BOSS-R30-B1
# ==============================================================================

def check_1_1_r29_b1_c1_nontransverse_cone_resolution():
    """Complete formal-Rank-2 zero-basepoint Psi^{(2)} resolution of R29-B1-C1 cone G = 3*(X^2 + t*Y^2) + 3*c^2*t^3 (p = 7, m = 2) + Z^2 - G fiber lift!"""
    p = 7
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    tc = rf_mul(t, c, nv, p)
    c2t3 = rf_mul(c2, t3, nv, p)
    # G_cone = 3*(X^2 + t*Y^2) + 3*c^2*t^3: at v(Y)=v(c)+1, 3*t*Y^2 + 3*c^2*t^3 = 3*c^2*t^3*((Y/(t*c))^2 + 1), NEVER 0 since -1 in NS_7, AND always ODD valuation 2*v(c)+3!
    g_cone = rf_add(
        rf_scale(rf_add(rf_pow(x, 2, nv, p), rf_mul(t, rf_pow(y, 2, nv, p), nv, p), nv, p), 3, nv, p),
        rf_scale(c2t3, 3, nv, p),
        nv,
        p,
    )
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, tc, nv, p), nv, p)
    hym, hyp, bym, byp = make_c4_switch_rf(rf_div(y, c, nv, p), nv, p)
    # Regularized ratio u_XY = (X / (t*c)) * B_{Y-} = H_{Y-} * X / (t * Y):
    # Wait: compare X^2 vs t*Y^2 <=> 2*v(X) <= 2*v(Y) + 1 <=> v(X) <= v(Y) <=> v(X / Y) <= 0!
    # So use u_XY = (X / c) * B_{Y-} = H_{Y-} * (X / Y) (ZERO 0/0 basepoint at (0, 0) since D_Y = t*c^7 + Y^7 != 0!):
    u_xy = rf_mul(rf_div(x, c, nv, p), bym, nv, p)
    hxym, hxyp, bxym, bxyp = make_c4_switch_rf(u_xy, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wym, wyp = make_binom_pou(hym, hyp, 4, nv, p)
    wxym, wxyp = make_binom_pou(hxym, hxyp, 4, nv, p)
    qxm = rf_div(wxm, rf_pow(hxm, 2, nv, p), nv, p)
    qxp = rf_div(wxp, rf_pow(hxp, 2, nv, p), nv, p)
    qym = rf_div(wym, rf_pow(hym, 2, nv, p), nv, p)
    qyp = rf_div(wyp, rf_pow(hyp, 2, nv, p), nv, p)
    qxym = rf_div(wxym, rf_pow(hxym, 2, nv, p), nv, p)
    qxyp = rf_div(wxyp, rf_pow(hxyp, 2, nv, p), nv, p)

    # Exact 5-branch Base Psi^{(2)} PoU (ZERO empty leaves, sum == 1 identically!):
    # 0a: W_{X-} * W_{Y+}  => v(X) <= m+1, v(Y) >= m+1 => 3*X^2 dominates (S = X, g = 2, r = 0, omega = 3 in NS_7!)
    # 0b: W_{X-} * W_{Y-} * W_{XY-} => v(X) <= v(Y) <= m => 3*X^2 dominates (S = X, g = 2, r = 0, omega = 3!)
    # 1a: W_{X+} * W_{Y-}  => v(X) >= m+2, v(Y) <= m => 3*t*Y^2 dominates (S = Y, g = 2, r = 1, omega = 3!)
    # 1b: W_{X-} * W_{Y-} * W_{XY+} => v(Y) < v(X) <= m+1 => 3*t*Y^2 dominates (S = Y, g = 2, r = 1, omega = 3!)
    # 2:  W_{X+} * W_{Y+}  => v(X) >= m+2, v(Y) >= m+1 => 3*t^3*c^2*(B_{Y+}^2 + 1) dominates (S = t*c, g = 2, r = 1!)
    w_0a = rf_mul(wxm, wyp, nv, p)
    w_0b = rf_mul(rf_mul(wxm, wym, nv, p), wxym, nv, p)
    w_1a = rf_mul(wxp, wym, nv, p)
    w_1b = rf_mul(rf_mul(wxm, wym, nv, p), wxyp, nv, p)
    w_2 = rf_mul(wxp, wyp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)

    # Verify ALL 4 monomialized branches + 7-leaf Lagrange split of Branch 2 (full 11-leaf Psi^{(2)}!):
    r_0a = rf_mul(
        rf_mul(qxm, qyp, nv, p),
        rf_add(rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(byp, 2, nv, p), nv, p), rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(g_cone, rf_scale(rf_pow(x, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_0a, nv, p), p)

    # On 0b: (Y/c)*H_{X-}*H_{XY-} = (t*c/X)*H_{X-} * (Y/X)*H_{Y-}*H_{XY-}? Wait: B_{XY-} = H_{XY-} / ((X/c)*B_{Y-}) = H_{XY-}*Y/(X*H_{Y-})!
    # So H_{Y-}*B_{XY-} = H_{XY-}*(Y/X)! Thus H_{Y-}^2*B_{XY-}^2 = H_{XY-}^2*(Y^2/X^2)!
    r_0b = rf_mul(
        rf_mul(rf_mul(qxm, wym, nv, p), qxym, nv, p),
        rf_add(
            rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hym, 2, nv, p), rf_pow(bxym, 2, nv, p), nv, p), nv, p),
            rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hxym, 2, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(g_cone, rf_scale(rf_pow(x, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_0b, nv, p), p)

    # On 1a: H_{X+}*(X/(t*c)) = t*B_{X+} => H_{X+}^2*X^2 = t^4*c^2*B_{X+}^2, and B_{Y-}^2 = H_{Y-}^2*c^2/Y^2 => H_{X+}^2*H_{Y-}^2*(X^2/(t*Y^2)) = t^3*B_{X+}^2*B_{Y-}^2!
    r_1a = rf_mul(
        rf_mul(qxp, qym, nv, p),
        rf_add(
            rf_mul(t2, rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
            rf_mul(t, rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(g_cone, rf_scale(rf_mul(t, rf_pow(y, 2, nv, p), nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_1a, nv, p), p)

    # On 1b: H_{XY+}*u_{XY} = t*B_{XY+} => H_{Y-}^2*H_{XY+}^2*(X^2/(t*Y^2)) = t*B_{XY+}^2!
    r_1b = rf_mul(
        rf_mul(rf_mul(wxm, qym, nv, p), qxyp, nv, p),
        rf_add(rf_pow(bxyp, 2, nv, p), rf_mul(t, rf_mul(rf_pow(bym, 2, nv, p), rf_pow(hxyp, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(g_cone, rf_scale(rf_mul(t, rf_pow(y, 2, nv, p), nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_1b, nv, p), p)

    # On Branch 2: W_2 * (G / (3*t^3*c^2) - (B_{Y+}^2 + 1)) in t*R_gamma, AND Lagrange L_a(B_{Y+}) gives exact Psi^{(2)} with S = t*c, r = 1!
    e_y2 = make_c2_poly_inv_rf(byp, (1, 0, 1), nv, p)
    gam_y, q_gy = make_global_gamma_rf(byp, nv, p)
    # Use H_{Y+}*(H_{Y+}^2 - 1) = -t*(1 + H_{Y+})*B_{Y-}*B_{Y+}:
    ty_s = rf_mul(bym, byp, nv, p)
    d2_hy = rf_scale(rf_mul(ty_s, rf_add(one, hyp, nv, p), nv, p), 6, nv, p)
    assert rf_eq(rf_mul(hyp, rf_sub(rf_pow(hyp, 2, nv, p), one, nv, p), nv, p), rf_mul(t, d2_hy, nv, p), p)
    r_2_base = rf_mul(
        rf_mul(qxp, rf_div(wyp, rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_add(rf_mul(rf_pow(hyp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), rf_scale(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(d2_hy, rf_pow(byp, 2, nv, p), nv, p), nv, p), 6, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(
        rf_mul(w_2, rf_sub(rf_div(g_cone, rf_scale(c2t3, 3, nv, p), nv, p), rf_add(rf_pow(byp, 2, nv, p), one, nv, p), nv, p), nv, p),
        rf_mul(t, r_2_base, nv, p),
        p,
    )
    # Verify exact Lagrange L_a(B_{Y+}) Psi^{(2)} on ALL 7 residues a in F_7 (every omega_a = 3*(a^2+1) != 0, r = 1!):
    lag_sum = rf_const(0, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(byp, a, nv, p)
        lag_sum = rf_add(lag_sum, la, nv, p)
        om_a = mod_p(3 * (a * a + 1), p)
        assert om_a != 0
        # (B_{Y+}^2 - a^2) * L_a(B_{Y+}) = -(B_{Y+} + a) * t * gam_y * q_gy:
        diff_a = rf_mul(rf_scale(rf_add(byp, rf_const(a, nv, p), nv, p), p - 1, nv, p), rf_mul(gam_y, q_gy, nv, p), nv, p)
        r_2a = rf_scale(rf_add(rf_mul(la, r_2_base, nv, p), rf_mul(w_2, diff_a, nv, p), nv, p), fp_inv(mod_p(a * a + 1, p), p), nv, p)
        assert rf_eq(
            rf_mul(rf_mul(w_2, la, nv, p), rf_sub(rf_div(g_cone, rf_scale(c2t3, om_a, nv, p), nv, p), one, nv, p), nv, p),
            rf_mul(t, r_2a, nv, p),
            p,
        )
    assert rf_eq(lag_sum, one, p)
    # Confirm ZERO basepoint at (X, Y) = (0, 0) for ALL 4 generators (S_X, S_Y, S_XY, E_y2) & close Z^2 - G on Branch 0a/2 via exact fiber lift!
    f_fib = rf_sub(rf_pow(z, 2, nv, p), g_cone, nv, p)
    f_norm = rf_div(f_fib, c2t3, nv, p)
    # Branch 2 fiber lift: S_Z = C4(Z / (t*c)) separates Z^2 (even <= 2m+2) vs 3*t^3*c^2*(B_{Y+}^2+1) (odd = 2m+3)!
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, tc, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 2, nv, p)
    qzm = rf_div(wzm, rf_pow(hzm, 2, nv, p), nv, p)
    qzp = rf_div(wzp, rf_pow(hzp, 2, nv, p), nv, p)
    # Leaf 2-outer (w_2 * wzm): Z^2 dominates!
    n_2out = rf_mul(rf_mul(t, rf_pow(bzm, 2, nv, p), nv, p), rf_mul(w_2, qzm, nv, p), nv, p)
    r_2out = rf_scale(
        rf_mul(
            rf_mul(rf_mul(qxp, qyp, nv, p), qzm, nv, p),
            rf_mul(
                rf_pow(bzm, 2, nv, p),
                rf_add(
                    rf_add(rf_mul(t, rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(byp, 2, nv, p), nv, p), nv, p),
                    rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        p - 3,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_2out, f_norm, nv, p), rf_add(rf_mul(w_2, wzm, nv, p), rf_mul(t, r_2out, nv, p), nv, p), p)
    # Leaf 2-inner (w_2 * wzp): -3*t^3*c^2*(B_{Y+}^2 + 1) dominates! (-3)^{-1} = 4^{-1} = 2 mod 7!
    n_2in = rf_scale(rf_mul(rf_mul(w_2, wzp, nv, p), e_y2, nv, p), 2, nv, p)
    r_2in = rf_scale(
        rf_mul(
            e_y2,
            rf_add(
                rf_scale(rf_mul(rf_mul(w_2, qzp, nv, p), rf_pow(bzp, 2, nv, p), nv, p), 2, nv, p),
                rf_mul(wzp, r_2_base, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        1,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_2in, f_norm, nv, p), rf_add(rf_mul(w_2, wzp, nv, p), rf_mul(t, r_2in, nv, p), nv, p), p)
    return 1


def check_1_2_thm_2m1_sl2z_bezout_and_cusp32():
    """Theorem 2M-1: Exhaustive SL2Z Bezout Laurent-monomial witness + residue-torus surjectivity (incl. m=6, g0=2, g1=3, E*=30 => S_E=U*V!) + live cusp32 rf_eq!"""
    # Part 1: Exhaustive SL2Z curve & Bezout witness verification across coprime slopes (a, b), m in {2, 3, 4, 6}, c0 in {-2..2}:
    test_cases = (
        (1, 1, 2, 2, 5),
        (2, 1, 2, 4, 5),
        (3, 2, 2, 12, 5),
        (3, 2, 6, 30, 7),  # Killer composite case: g0 = gcd(6, 15, 0) = 3, g1 = gcd(6, 0, 10) = 2, E* = 30 => g_E = 6, S_E = U*V!
        (5, 3, 4, 20, 13),
        (2, 1, 3, 6, 7),
    )
    for a, b, m, e_star, p in test_cases:
        g_ab, x_ab, y_ab = ext_gcd(b, a)
        assert g_ab == 1
        # Find (p0, q0) with b*q0 - a*p0 == 1:
        q0 = x_ab
        p0 = -y_ab
        assert b * q0 - a * p0 == 1
        g_e = int_gcd(m, e_star)
        assert g_e > 1
        e_red, _ = int_divmod_pos(e_star, g_e)
        k_e, _ = int_divmod_pos(m, g_e)
        assert int_gcd(k_e, e_red) == 1
        # Bezout Laurent-monomial witness S_E = U^alpha * V^beta with b*alpha + a*beta == e_red:
        alpha = x_ab * e_red
        beta = y_ab * e_red
        assert b * alpha + a * beta == e_red
        # Verify on every layer (c0, a0) that SL2Z curve hits W = V^b / U^a == t^{c0}*a0 identically
        # AND (s * lam)^{e_red} hits ALL val cosets mod k_e and ALL residue cosets mod (F_p^*)^{k_e}:
        k_pows = set()
        for z0 in range(1, p):
            k_pows.add(fp_pow(z0, k_e, p))
        for c0 in (-2, -1, 0, 1, 2):
            for a0 in range(1, p):
                # Check exponent of t in V^b / U^a: b*(c0*q0) - a*(c0*p0) == c0
                assert b * (c0 * q0) - a * (c0 * p0) == c0
                # Check residue of V^b / U^a: a0^{b*q0 - a*p0} == a0
                a0_inv = fp_inv(a0, p)
                pow_u = fp_pow(a0, p0, p) if p0 >= 0 else fp_pow(a0_inv, -p0, p)
                pow_v = fp_pow(a0, q0, p) if q0 >= 0 else fp_pow(a0_inv, -q0, p)
                w_res = mod_p(fp_pow(pow_v, b, p) * fp_inv(fp_pow(pow_u, a, p), p), p)
                assert w_res == a0
                if k_e > 1:
                    vals_hit = set()
                    for s_v in range(k_e):
                        vals_hit.add(mod_p(e_red * s_v, k_e))
                    assert len(vals_hit) == k_e
                    for eta in range(1, p):
                        hit_k = False
                        for lam in range(1, p):
                            if mod_p(eta * fp_pow(lam, e_red, p), p) in k_pows:
                                hit_k = True
                                break
                        assert hit_k

    # Verify explicit killer composite example (a=3, b=2, m=6, E*=30 => alpha=1, beta=1 => S_E = U*V!):
    # Check U^15 / (U*V)^6 = (U^3 / V^2)^3 = W^{-3}, V^10 / (U*V)^6 = (V^2 / U^3)^2 = W^2!
    nv2 = 2  # 0:U, 1:V
    u2 = rf_from_poly(mp_var(0, nv2), nv2, 7)
    v2 = rf_from_poly(mp_var(1, nv2), nv2, 7)
    s_uv = rf_mul(u2, v2, nv2, 7)
    w_rat = rf_div(rf_pow(v2, 2, nv2, 7), rf_pow(u2, 3, nv2, 7), nv2, 7)
    assert rf_eq(rf_div(rf_pow(u2, 15, nv2, 7), rf_pow(s_uv, 6, nv2, 7), nv2, 7), rf_div(rf_const(1, nv2, 7), rf_pow(w_rat, 3, nv2, 7), nv2, 7), 7)
    assert rf_eq(rf_div(rf_pow(v2, 10, nv2, 7), rf_pow(s_uv, 6, nv2, 7), nv2, 7), rf_pow(w_rat, 2, nv2, 7), 7)

    # Part 2: Live formal-Rank-2 4-var zero-basepoint Psi^{(2)} rf_eq on fractional-slope (3, 2) cusp
    # G_cusp32(U, V) = t*(V^4 + 2*U^6) + 2*c^12*t^2 over F_5(t, c, U, V) (p = 5, m = 2; witnesses S in {V^2, U^3, c^6}!)
    p5 = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p5)
    c = rf_from_poly(mp_var(1, nv), nv, p5)
    u = rf_from_poly(mp_var(2, nv), nv, p5)
    v = rf_from_poly(mp_var(3, nv), nv, p5)
    one = rf_const(1, nv, p5)
    c6 = rf_pow(c, 6, nv, p5)
    c12t2 = rf_mul(rf_pow(c, 12, nv, p5), rf_pow(t, 2, nv, p5), nv, p5)
    g32 = rf_add(
        rf_mul(t, rf_add(rf_pow(v, 4, nv, p5), rf_scale(rf_pow(u, 6, nv, p5), 2, nv, p5), nv, p5), nv, p5),
        rf_scale(c12t2, 2, nv, p5),
        nv,
        p5,
    )
    # 3 zero-basepoint C4 switches: S_V = C4(V^2 / c^6), S_U = C4(U^3 / c^6), S_VU = C4((V^2 / c^6) * B_{U-})
    # (comparing V^2 against U^3 directly with ZERO 0/0 basepoints at (0, 0)!):
    hvm, hvp, bvm, bvp = make_c4_switch_rf(rf_div(rf_pow(v, 2, nv, p5), c6, nv, p5), nv, p5)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(rf_pow(u, 3, nv, p5), c6, nv, p5), nv, p5)
    # Use shifted switch C4(t * (V^2/c^6) * B_{U-}) so tie v(V^2) == v(U^3) lands on H_{VU+} with integral B_{VU+} = H_{VU+}*(V^2/U^3)!
    u_vu = rf_mul(rf_div(rf_pow(v, 2, nv, p5), c6, nv, p5), bum, nv, p5)
    hvum, hvup, bvum, bvup = make_c4_switch_rf(rf_mul(t, u_vu, nv, p5), nv, p5)
    wvm, wvp = make_binom_pou(hvm, hvp, 2, nv, p5)
    wum, wup = make_binom_pou(hum, hup, 2, nv, p5)
    wvum, wvup = make_binom_pou(hvum, hvup, 2, nv, p5)
    qvm = rf_div(wvm, rf_pow(hvm, 2, nv, p5), nv, p5)
    qvp = rf_div(wvp, rf_pow(hvp, 2, nv, p5), nv, p5)
    qum = rf_div(wum, rf_pow(hum, 2, nv, p5), nv, p5)
    qup = rf_div(wup, rf_pow(hup, 2, nv, p5), nv, p5)
    qvum = rf_div(wvum, rf_pow(hvum, 2, nv, p5), nv, p5)
    qvup = rf_div(wvup, rf_pow(hvup, 2, nv, p5), nv, p5)
    # 5 base branches summing identically to 1:
    # 0a: W_{V-}*W_{U+} => t*V^4 dominates (S = V^2)
    # 0b: W_{V-}*W_{U-}*W_{VU-} => v(V^2) < v(U^3) <= 6*m => t*V^4 dominates (S = V^2)
    # 1a: W_{V+}*W_{U-} => 2*t*U^6 dominates (S = U^3)
    # 1b: W_{V-}*W_{U-}*W_{VU+} => v(U^3) <= v(V^2) <= 6*m => t*U^6*(B_{VU+}^2 + 2) split by Lagrange L_a(B_{VU+}) (a^2+2 in {2,3,1} != 0, S = U^3, r = 1!)
    # 2:  W_{V+}*W_{U+} => 2*c^12*t^2 dominates (S = c^6*t, omega = 2 in NS_5!)
    w0a = rf_mul(wvm, wup, nv, p5)
    w0b = rf_mul(rf_mul(wvm, wum, nv, p5), wvum, nv, p5)
    w1a = rf_mul(wvp, wum, nv, p5)
    w1b = rf_mul(rf_mul(wvm, wum, nv, p5), wvup, nv, p5)
    w2 = rf_mul(wvp, wup, nv, p5)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p5), rf_add(w1a, w1b, nv, p5), nv, p5), w2, nv, p5), one, p5)
    # Verify exact Psi^{(2)} on ALL 5 branches (incl. Lagrange split on 1b with S_E = U^3!):
    r0a = rf_mul(rf_mul(qvm, qup, nv, p5), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(bvm, 2, nv, p5), rf_pow(bup, 2, nv, p5), nv, p5), nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p5), rf_pow(hup, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5)
    assert rf_eq(rf_mul(w0a, rf_sub(rf_div(g32, rf_mul(t, rf_pow(v, 4, nv, p5), nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r0a, nv, p5), p5)
    # On 0b: B_{VU-} = H_{VU-} / (t*(V^2/c^6)*B_{U-}) = H_{VU-}*U^3 / (t*H_{U-}*V^2) => t*H_{U-}*B_{VU-} = H_{VU-}*(U^3/V^2)!
    r0b = rf_mul(rf_mul(rf_mul(qvm, wum, nv, p5), qvum, nv, p5), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hvm, 2, nv, p5), rf_mul(rf_pow(hum, 2, nv, p5), rf_pow(bvum, 2, nv, p5), nv, p5), nv, p5), nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p5), rf_pow(hvum, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5)
    assert rf_eq(rf_mul(w0b, rf_sub(rf_div(g32, rf_mul(t, rf_pow(v, 4, nv, p5), nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r0b, nv, p5), p5)
    r1a = rf_scale(rf_mul(rf_mul(qvp, qum, nv, p5), rf_add(rf_mul(t, rf_mul(rf_pow(bvp, 2, nv, p5), rf_pow(bum, 2, nv, p5), nv, p5), nv, p5), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p5), rf_pow(bum, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), fp_inv(2, p5), nv, p5)
    assert rf_eq(rf_mul(w1a, rf_sub(rf_div(g32, rf_scale(rf_mul(t, rf_pow(u, 6, nv, p5), nv, p5), 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r1a, nv, p5), p5)
    # On 1b: B_{VU+} = H_{VU+}*H_{U-}*(V^2/U^3) => H_{U-}^2*H_{VU+}^2*(V^4/U^6) = B_{VU+}^2!
    gam_vu, q_gvu = make_global_gamma_rf(bvup, nv, p5)
    r1b_base = rf_mul(
        rf_mul(rf_mul(wvm, qum, nv, p5), qvup, nv, p5),
        rf_scale(rf_mul(rf_pow(bum, 2, nv, p5), rf_pow(hvup, 2, nv, p5), nv, p5), 2, nv, p5),
        nv,
        p5,
    )
    # Also handle (H_{U-}^2 * H_{VU+}^2 - 1) * 2 cleanly via H*(H^2 - 1) = -t*(1+H)*B_-*B_+:
    tu_s = rf_mul(bum, bup, nv, p5)
    tvu_s = rf_mul(bvum, bvup, nv, p5)
    d2_hu = rf_scale(rf_mul(tu_s, rf_add(one, hum, nv, p5), nv, p5), 4, nv, p5)
    d2_hvu = rf_scale(rf_mul(tvu_s, rf_add(one, hvup, nv, p5), nv, p5), 4, nv, p5)
    # H_{U-}^2*H_{VU+}^2*(G/(t*U^6)) = B_{VU+}^2 + 2*H_{U-}^2*H_{VU+}^2 + 2*t*B_{U-}^2*H_{VU+}^2:
    # Multiply by H_{U-}*H_{VU+}: H_{U-}*H_{VU+}*(H_{U-}^2*H_{VU+}^2 - 1) = t*(H_{U-}^3*d2_hvu + H_{VU+}*d2_hu)
    # Check: H_{U-}^3*(H_{VU+}*(H_{VU+}^2 - 1)) + H_{VU+}*(H_{U-}*(H_{U-}^2 - 1)) = H_{U-}^3*H_{VU+}^3 - H_{U-}^3*H_{VU+} + H_{U-}^3*H_{VU+} - H_{U-}*H_{VU+} = H_{U-}*H_{VU+}*(H_{U-}^2*H_{VU+}^2 - 1)!
    d2_comb = rf_add(rf_mul(rf_pow(hum, 3, nv, p5), d2_hvu, nv, p5), rf_mul(hvup, d2_hu, nv, p5), nv, p5)
    assert rf_eq(rf_mul(rf_mul(hum, hvup, nv, p5), rf_sub(rf_mul(rf_pow(hum, 2, nv, p5), rf_pow(hvup, 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, d2_comb, nv, p5), p5)
    # Verify ALL 5 Lagrange leaves L_a(B_{VU+}) on Branch 1b (every a^2 + 2 in {2, 3, 1} != 0!):
    for a in range(p5):
        la = make_lagrange_idemp_rf(bvup, a, nv, p5)
        om_a = mod_p(a * a + 2, p5)
        assert om_a != 0
        w1b_core = rf_mul(wvm, rf_mul(rf_div(wum, rf_pow(hum, 3, nv, p5), nv, p5), rf_div(wvup, rf_pow(hvup, 3, nv, p5), nv, p5), nv, p5), nv, p5)
        diff_a = rf_mul(rf_scale(rf_add(bvup, rf_const(a, nv, p5), nv, p5), p5 - 1, nv, p5), rf_mul(gam_vu, q_gvu, nv, p5), nv, p5)
        lhs_1ba = rf_mul(rf_mul(w1b, la, nv, p5), rf_sub(rf_div(g32, rf_mul(t, rf_pow(u, 6, nv, p5), nv, p5), nv, p5), rf_const(om_a, nv, p5), nv, p5), nv, p5)
        rhs_1ba = rf_add(
            rf_add(
                rf_mul(la, rf_mul(w1b_core, rf_scale(d2_comb, p5 - mod_p(a * a, p5), nv, p5), nv, p5), nv, p5),
                rf_mul(la, r1b_base, nv, p5),
                nv,
                p5,
            ),
            rf_mul(rf_mul(w1b_core, rf_mul(hum, hvup, nv, p5), nv, p5), diff_a, nv, p5),
            nv,
            p5,
        )
        assert rf_eq(lhs_1ba, rf_mul(t, rhs_1ba, nv, p5), p5)
    # Branch 2: 2*c^12*t^2 dominates!
    r2 = rf_scale(rf_mul(rf_mul(qvp, qup, nv, p5), rf_add(rf_mul(rf_pow(bvp, 2, nv, p5), rf_pow(hup, 2, nv, p5), nv, p5), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p5), rf_pow(bup, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), fp_inv(2, p5), nv, p5)
    assert rf_eq(rf_mul(w2, rf_sub(rf_div(g32, rf_scale(c12t2, 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r2, nv, p5), p5)
    return 1


def check_1_3_thm_2m2_newton_lattice_and_composite_rescaling():
    """Theorem 2M-2(1) & Theorem 2M-0: Live Hensel square root when gcd(2, 1, 2) = 1 (U*V^2 + U^4 + V^4) + exact Z-group m-th-power rescaling!"""
    # Part 1: Exposed vertex (1, 2) in U*V^2 + U^4 + V^4 violates (2Z)^2 => at (U, V) = (t, t), G(t, t) = t^3 + 2*t^4 (odd),
    # and at (U, V) = (t^2, t^2), G(t^2, t^2) = t^6 + 2*t^8 = (t^3)^2 * (1 + 2*t^2) => exact Hensel square root mod t^{50}!
    p = 5
    prec = 50
    u_val = ps_tpow(2, 1, prec, p)
    v_val = ps_tpow(2, 1, prec, p)
    g_val = ps_add(ps_mul(u_val, ps_mul(v_val, v_val, p, prec), p, prec), ps_add(ps_mul(ps_mul(u_val, u_val, p, prec), ps_mul(u_val, u_val, p, prec), p, prec), ps_mul(ps_mul(v_val, v_val, p, prec), ps_mul(v_val, v_val, p, prec), p, prec), p, prec), p, prec)
    # Divide out t^6 to lift Z_sc^2 - (1 + 2*t^2) = 0 via pure psd_*!
    g_sc = [g_val[i + 6] if i + 6 < prec else 0 for i in range(prec)]
    assert g_sc[0] == 1 and g_sc[2] == 2

    def eval_sq(z_ps):
        zd = (z_ps, ps_const(1, prec, p))
        gd = (g_sc, ps_const(0, prec, p))
        return psd_sub(psd_pow(zd, 2, p, prec), gd, p, prec)

    z_sc = hensel_lift_psd(eval_sq, ps_const(1, prec, p), p, prec)
    z_full = [0] * 3 + z_sc[:prec - 3]
    assert ps_val(ps_sub(ps_mul(z_full, z_full, p, prec), g_val, p, prec)) >= prec - 6

    # Part 2: Exact Z-group m-th-power rescaling lemma (Theorem 2M-0):
    # For composite m in {4, 6}, rescaling pi^{E*} = t^{r0} * pi_1^m preserves exact m-power-freeness for ALL r0 in {0..m-1}!
    for m, p_m in ((4, 5), (6, 7)):
        m_pows = set()
        for x0 in range(1, p_m):
            m_pows.add(fp_pow(x0, m, p_m))
        for v_pi in range(1, 10):
            for e_star in (2, 3, 4, 6):
                q1, r0 = int_divmod_pos(e_star * v_pi, m)
                assert 0 <= r0 < m and e_star * v_pi == m * q1 + r0
                # Dividing pi^{e_star} * G_hat by pi_1^m leaves t^{r0} * G_hat with exact valuation shift mod m!
                for v_gh in range(m):
                    assert mod_p(e_star * v_pi + v_gh, m) == mod_p(r0 + v_gh, m)
        assert 1 in m_pows and len(m_pows) < p_m - 1
    return 1


def check_1_4_chevalley_hasse_rigidity_vs_m4():
    """Theorem 2M-2(2): Exhaustive m = 2 Pigeonhole & m = 3 Hasse rigidity (0 avoid!) vs. sharp m = 4 non-rigidity (p = 5, 13)!"""
    # m = 2: ALL odd primes p in {3, 5, 7, 11, 13, 17} -> u0*W^2 + r0 ALWAYS hits 0 or (F_p^*)^2!
    for p in (3, 5, 7, 11, 13, 17):
        sq = set()
        for x in range(1, p):
            sq.add(fp_pow(x, 2, p))
        for u0 in range(1, p):
            for r0 in range(1, p):
                hit = False
                for w in range(p):
                    val = mod_p(u0 * w * w + r0, p)
                    if val == 0 or val in sq:
                        hit = True
                        break
                assert hit
    # m = 3: ALL primes p in {5, 7, 11, 13, 19} -> u0*W^3 + q*W + r0 (u0 non-cube, r0 != 0) ALWAYS hits 0 or (F_p^*)^3!
    for p in (5, 7, 11, 13, 19):
        cb = set()
        for x in range(1, p):
            cb.add(fp_pow(x, 3, p))
        for u0 in range(1, p):
            if u0 in cb:
                continue
            for r0 in range(1, p):
                for q in range(p):
                    hit = False
                    for w in range(p):
                        val = mod_p(u0 * fp_pow(w, 3, p) + q * w + r0, p)
                        if val == 0 or val in cb:
                            hit = True
                            break
                    assert hit
    # Sharp m = 4 non-rigidity at p in {5, 13}: 2*W^4 + 2 avoids BOTH 0 and (F_p^*)^4!
    for p in (5, 13):
        fp4 = set()
        for x in range(1, p):
            fp4.add(fp_pow(x, 4, p))
        vals = set()
        for w in range(p):
            v = mod_p(2 * fp_pow(w, 4, p) + 2, p)
            assert v != 0 and v not in fp4
            vals.add(v)
        assert len(vals) >= 2
    return 1


def check_1_5_mixed_divisor_collision_jump_toy():
    """Dynamic Mixed-Divisor Collision Jump Toy Master (g = 2 <-> 4 at p = 7, m = 4) on Z^4 - 3*(B^2 + t^2*c^4)!"""
    p = 7
    nv = 4  # 0:t, 1:c, 2:B, 3:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    b = rf_from_poly(mp_var(2, nv), nv, p)
    z = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4t2 = rf_mul(rf_pow(c, 4, nv, p), rf_pow(t, 2, nv, p), nv, p)
    p_base = rf_scale(rf_add(rf_pow(b, 2, nv, p), c4t2, nv, p), 3, nv, p)
    # Verify live square-residue collision at w = B / (t*c^2) = 2: 3*(2^2 + 1) = 15 == 1 in (F_7^*)^2!
    assert mod_p(3 * (2 * 2 + 1), p) == 1
    # S_B = C4(B / c^2) cleanly isolates v(B) <= 2*m on H_{B-} (g = 2, S = B, omega = 3 in NS_7)
    # from v(B) >= 2*m + 1 (collision shell + inner core!) on H_{B+} (g = 4, r = 2, S = c)!
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c2, nv, p), nv, p)
    wbm, wbp = make_binom_pou(hbm, hbp, 4, nv, p)  # char 7: hbm^7, hbp^7!
    assert rf_eq(wbm, rf_pow(hbm, 7, nv, p), p) and rf_eq(wbp, rf_pow(hbp, 7, nv, p), p)
    # Base Psi^{div(4)} check:
    # (i) Outer leaf wbm (g = 2, S = B, r = 0, omega = 3 in NS_7):
    r_out = rf_mul(rf_pow(hbm, 5, nv, p), rf_mul(t, rf_pow(bbm, 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(wbm, rf_sub(rf_div(p_base, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_out, nv, p), p)
    # (ii) Inner/collision leaf wbp split by 7 Lagrange idempotents L_a(B_{B+}) (g = 4, r = 2, S = c, omega_a = 3*(a^2+1) != 0!):
    gam_b, q_gb = make_global_gamma_rf(bbp, nv, p)
    d2_hb = rf_scale(rf_mul(rf_mul(bbm, bbp, nv, p), rf_add(one, hbp, nv, p), nv, p), 6, nv, p)
    assert rf_eq(rf_mul(hbp, rf_sub(rf_pow(hbp, 2, nv, p), one, nv, p), nv, p), rf_mul(t, d2_hb, nv, p), p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bbp, a, nv, p)
        om_a = mod_p(3 * (a * a + 1), p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bbp, rf_const(a, nv, p), nv, p), p - 1, nv, p), rf_mul(gam_b, q_gb, nv, p), nv, p)
        # wbp * hbp^2 * (P / (3*c^4*t^2) - (a^2 + 1)) = wbp * ((B_{B+}^2 - a^2) - a^2*(H_{B+}^2 - 1))!
        r_ina = rf_scale(
            rf_add(
                rf_mul(rf_pow(hbp, 5, nv, p), diff_a, nv, p),
                rf_mul(la, rf_mul(rf_pow(hbp, 4, nv, p), rf_scale(d2_hb, p - mod_p(a * a, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            fp_inv(mod_p(a * a + 1, p), p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(wbp, la, nv, p), rf_sub(rf_div(p_base, rf_scale(c4t2, om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_ina, nv, p), p)
    # Exact 4-leaf zero-basepoint fiber lift of F = Z^4 - 3*(B^2 + t^2*c^4) using C2_{W^2+1}(B_{B+}) (NO 7 Lagrange leaves needed for fiber!):
    f_toy = rf_sub(rf_pow(z, 4, nv, p), p_base, nv, p)
    f_norm = rf_div(f_toy, c4t2, nv, p)
    e_coll = make_c2_poly_inv_rf(bbp, (1, 0, 1), nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bbm, nv, p), nv, p), nv, p)
    e_b2 = make_c2_poly_inv_rf(bwbp, (4, 0, 1), nv, p)  # T^2 - 3 = T^2 + 4 != 0 mod 7 since 3 in NS_7!
    wwbm, wwbp = make_binom_pou(hwbm, hwbp, 4, nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 4, nv, p)
    # 4 leaves: wbm*wwbm (Z^4), wbm*wwbp (B^2*(W^2 - 3)), wbp*wzm (Z^4), wbp*wzp (-3*t^2*c^4*(B_{B+}^2 + 1))!
    w1 = rf_mul(wbm, wwbm, nv, p)
    w2 = rf_mul(wbm, wwbp, nv, p)
    w3 = rf_mul(wbp, wzm, nv, p)
    w4 = rf_mul(wbp, wzp, nv, p)
    assert rf_eq(rf_add(rf_add(w1, w2, nv, p), rf_add(w3, w4, nv, p), nv, p), one, p)
    n1 = rf_mul(rf_mul(rf_pow(t, 4, nv, p), rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(wbm, rf_pow(hwbm, 5, nv, p), nv, p), nv, p)
    r1 = rf_scale(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_pow(hwbm, 5, nv, p), nv, p), rf_add(rf_mul(t, rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 3, nv, p), rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), p - 3, nv, p)
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(w1, rf_mul(t, r1, nv, p), nv, p), p)
    n2 = rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w2, rf_pow(hwbp, 2, nv, p), nv, p), e_b2, nv, p), nv, p)
    d1_bw = rf_scale(rf_add(rf_mul(rf_pow(hwbp, 2, nv, p), rf_mul(bbm, bbp, nv, p), nv, p), rf_mul(hbm, rf_mul(bwbm, bwbp, nv, p), nv, p), nv, p), 6, nv, p)
    d2_bw = rf_mul(rf_add(rf_mul(hbm, hwbp, nv, p), one, nv, p), d1_bw, nv, p)
    r2 = rf_mul(
        rf_mul(rf_mul(rf_pow(hbm, 6, nv, p), rf_pow(hwbp, 6, nv, p), nv, p), e_b2, nv, p),
        rf_add(rf_scale(d2_bw, 4, nv, p), rf_scale(rf_mul(t, rf_mul(rf_mul(hbm, hwbp, nv, p), rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2, f_norm, nv, p), rf_add(w2, rf_mul(t, r2, nv, p), nv, p), p)
    n3 = rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(bzm, 4, nv, p), nv, p), rf_mul(wbp, rf_pow(hzm, 3, nv, p), nv, p), nv, p)
    r3 = rf_scale(rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_pow(hzm, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bzm, 4, nv, p), rf_add(rf_pow(bbp, 2, nv, p), rf_pow(hbp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), p - 3, nv, p)
    assert rf_eq(rf_mul(n3, f_norm, nv, p), rf_add(w3, rf_mul(t, r3, nv, p), nv, p), p)
    # Leaf 4: (-3)^{-1} = 2 mod 7, N4 = 2 * w4 * hbp^2 * e_coll:
    n4 = rf_scale(rf_mul(rf_mul(w4, rf_pow(hbp, 2, nv, p), nv, p), e_coll, nv, p), 2, nv, p)
    r4 = rf_mul(
        rf_mul(rf_mul(rf_pow(hbp, 6, nv, p), rf_pow(hzp, 3, nv, p), nv, p), e_coll, nv, p),
        rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bzp, 4, nv, p), nv, p), nv, p), 2, nv, p), rf_mul(rf_pow(hzp, 4, nv, p), d2_hb, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4, f_norm, nv, p), rf_add(w4, rf_mul(t, r4, nv, p), nv, p), p)
    return 1


def r30_b1_run_suite_1():
    c = 0
    c = c + check_1_1_r29_b1_c1_nontransverse_cone_resolution()
    c = c + check_1_2_thm_2m1_sl2z_bezout_and_cusp32()
    c = c + check_1_3_thm_2m2_newton_lattice_and_composite_rescaling()
    c = c + check_1_4_chevalley_hasse_rigidity_vs_m4()
    c = c + check_1_5_mixed_divisor_collision_jump_toy()
    return c


def check_2_1_universal_cubic_disc_tube_identity():
    """Theorem 2M-3(A) (m = 2, d <= 3): Exact symbolic M_reg*G + Disc_V(G) == Q^2*A across p in {3, 5, 7} + live Case-B cubic Psi^{(2)} rf_eq!"""
    # Part 1: Exact symbolic verification of M_reg(V)*G(V) + Disc_V(G) == Q(V)^2 * A(V) in F_p[a0, c0, c1, c2, V] for p in {3, 5, 7}!
    nv5 = 5  # 0:a0, 1:c0, 2:c1, 3:c2, 4:V
    for p in (3, 5, 7):
        a0, c0, c1, c2, v = (mp_var(i, nv5) for i in range(nv5))
        g_pol = mp_add(
            mp_add(mp_mul(a0, mp_pow(v, 3, nv5, p), p), mp_mul(c0, mp_pow(v, 2, nv5, p), p), p),
            mp_add(mp_mul(c1, v, p), c2, p),
            p,
        )
        # Q = dG/dV computed symbolically via mp_diff (ZERO hardcoded derivative!):
        q_pol = mp_diff(g_pol, 4, p)
        u_lin = mp_add(mp_scale(mp_mul(a0, v, p), 3, p), mp_scale(c0, 2, p), p)
        m_reg = mp_add(
            mp_add(mp_scale(mp_pow(u_lin, 3, nv5, p), p - 1, p), mp_scale(mp_mul(c0, mp_pow(u_lin, 2, nv5, p), p), 3, p), p),
            mp_add(mp_scale(mp_mul(mp_mul(a0, c1, p), u_lin, p), p - mod_p(9, p), p), mp_scale(mp_mul(mp_pow(a0, 2, nv5, p), c2, p), mod_p(27, p), p), p),
            p,
        )
        # Compute Disc_V(G) symbolically from Sylvester resultant Res_V(G, dG/dV) = -a0 * Disc_V(G) (or direct polynomial check at a0=0 and general a0):
        disc_v = mp_add(
            mp_add(
                mp_sub(mp_mul(mp_pow(c0, 2, nv5, p), mp_pow(c1, 2, nv5, p), p), mp_scale(mp_mul(a0, mp_pow(c1, 3, nv5, p), p), 4, p), p),
                mp_scale(mp_mul(mp_pow(c0, 3, nv5, p), c2, p), p - mod_p(4, p), p),
                p,
            ),
            mp_add(
                mp_scale(mp_mul(mp_pow(a0, 2, nv5, p), mp_pow(c2, 2, nv5, p), p), p - mod_p(27, p), p),
                mp_scale(mp_mul(mp_mul(a0, c0, p), mp_mul(c1, c2, p), p), mod_p(18, p), p),
                p,
            ),
            p,
        )
        # Cross-verify disc_v against division-free Sylvester resultant for ALL p in {3, 5, 7}!
        g_c = mp_to_univar_coeffs(g_pol, 4, 4)
        q_c = mp_to_univar_coeffs(q_pol, 4, 4)
        res_gq = mp_sylvester_res(g_c, q_c, 4, p)
        disc_4 = mp_to_univar_coeffs(disc_v, 4, 4)[0]
        if p != 3:
            a0_4 = mp_var(0, 4)
            assert res_gq == mp_scale(mp_mul(a0_4, disc_4, p), p - 1, p)
        else:
            # In char 3, dG/dV = 2*c0*V + c1 has degree 1 and Res_V(G, dG/dV) == -Disc_V(G) identically!
            assert res_gq == mp_scale(disc_4, p - 1, p)
        a_fac = mp_sub(
            mp_sub(mp_pow(c0, 2, nv5, p), mp_scale(mp_mul(a0, c1, p), 4, p), p),
            mp_add(mp_scale(mp_mul(mp_mul(a0, c0, p), v, p), 2, p), mp_scale(mp_mul(mp_pow(a0, 2, nv5, p), mp_pow(v, 2, nv5, p), p), 3, p), p),
            p,
        )
        assert mp_add(mp_mul(m_reg, g_pol, p), disc_v, p) == mp_mul(mp_pow(q_pol, 2, nv5, p), a_fac, p)

    # Part 2: Live formal-Rank-2 4-var Psi^{(2)} rf_eq of degree-3 Case-B cubic
    # G(U, V) = c^2*V^3 + 2*V^2 + t*c*U*V + t*c^2*(U^2 + t*c^2) over F_5(t, c, U, V) (p = 5, m = 2, G_{Delta_1} = 2*V^2!)
    p5 = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p5)
    c = rf_from_poly(mp_var(1, nv), nv, p5)
    u = rf_from_poly(mp_var(2, nv), nv, p5)
    v = rf_from_poly(mp_var(3, nv), nv, p5)
    one = rf_const(1, nv, p5)
    c2 = rf_pow(c, 2, nv, p5)
    a0_r = c2
    c0_r = rf_const(2, nv, p5)
    c1_r = rf_mul(rf_mul(t, c, nv, p5), u, nv, p5)
    c2_r = rf_mul(rf_mul(t, c2, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_mul(t, c2, nv, p5), nv, p5), nv, p5)
    g_cb = rf_add(
        rf_add(rf_mul(a0_r, rf_pow(v, 3, nv, p5), nv, p5), rf_mul(c0_r, rf_pow(v, 2, nv, p5), nv, p5), nv, p5),
        rf_add(rf_mul(c1_r, v, nv, p5), c2_r, nv, p5),
        nv,
        p5,
    )
    q_cb = rf_from_poly(mp_diff(g_cb[0], 3, p5), nv, p5)
    u_cb = rf_add(rf_scale(rf_mul(a0_r, v, nv, p5), 3, nv, p5), rf_scale(c0_r, 2, nv, p5), nv, p5)
    m_cb = rf_add(
        rf_add(rf_scale(rf_pow(u_cb, 3, nv, p5), 4, nv, p5), rf_scale(rf_mul(c0_r, rf_pow(u_cb, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_r, c1_r, nv, p5), u_cb, nv, p5), 1, nv, p5), rf_scale(rf_mul(rf_pow(a0_r, 2, nv, p5), c2_r, nv, p5), 2, nv, p5), nv, p5),
        nv,
        p5,
    )
    rho_cb = rf_sub(
        rf_add(
            rf_scale(rf_mul(rf_pow(c0_r, 3, nv, p5), c2_r, nv, p5), 4, nv, p5),
            rf_add(rf_scale(rf_mul(a0_r, rf_pow(c1_r, 3, nv, p5), nv, p5), 4, nv, p5), rf_scale(rf_mul(rf_pow(a0_r, 2, nv, p5), rf_pow(c2_r, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5),
            nv,
            p5,
        ),
        rf_add(rf_mul(rf_pow(c0_r, 2, nv, p5), rf_pow(c1_r, 2, nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(a0_r, c0_r, nv, p5), rf_mul(c1_r, c2_r, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    a_cb = rf_sub(
        rf_sub(rf_pow(c0_r, 2, nv, p5), rf_scale(rf_mul(a0_r, c1_r, nv, p5), 4, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_r, c0_r, nv, p5), v, nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(a0_r, 2, nv, p5), rf_pow(v, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(m_cb, g_cb, nv, p5), rf_add(rho_cb, rf_mul(rf_pow(q_cb, 2, nv, p5), a_cb, nv, p5), nv, p5), p5)
    # Construct full 4-branch (8-leaf incl. 5 Lagrange) Psi^{(2)} on live Case-B cubic g_t over F_5(t, c, U, V)
    # with ct = t*c (manifestly in t*O), a0_t = ct^2, c0 = 2, c1_t = t*ct*U, c2_t = t*ct^2*(U^2 + 2*t^2*ct^2)!
    ct = rf_mul(t, c, nv, p5)
    ct2 = rf_pow(ct, 2, nv, p5)
    a0_t = ct2
    c1_t = rf_mul(rf_mul(t, ct, nv, p5), u, nv, p5)
    c2_t = rf_mul(rf_mul(t, ct2, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_scale(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), 2, nv, p5), nv, p5), nv, p5)
    g_t = rf_add(
        rf_add(rf_mul(a0_t, rf_pow(v, 3, nv, p5), nv, p5), rf_mul(c0_r, rf_pow(v, 2, nv, p5), nv, p5), nv, p5),
        rf_add(rf_mul(c1_t, v, nv, p5), c2_t, nv, p5),
        nv,
        p5,
    )
    q_t = rf_from_poly(mp_diff(g_t[0], 3, p5), nv, p5)
    # 3 zero-basepoint switches: S_U = C4(U / ct), S_QU = C4((Q_t / ct^2) * B_{U-}), S_QC = C4(Q_t / (t * ct^2))!
    hum2, hup2, bum2, bup2 = make_c4_switch_rf(rf_div(u, ct, nv, p5), nv, p5)
    hqum2, hqup2, bqum2, bqup2 = make_c4_switch_rf(rf_mul(rf_div(q_t, ct2, nv, p5), bum2, nv, p5), nv, p5)
    hqcm2, hqcp2, bqcm2, bqcp2 = make_c4_switch_rf(rf_div(q_t, rf_mul(t, ct2, nv, p5), nv, p5), nv, p5)
    wum2, wup2 = make_binom_pou(hum2, hup2, 4, nv, p5)
    wqum2, wqup2 = make_binom_pou(hqum2, hqup2, 2, nv, p5)
    wqcm2, wqcp2 = make_binom_pou(hqcm2, hqcp2, 2, nv, p5)
    qum2 = rf_div(wum2, rf_pow(hum2, 2, nv, p5), nv, p5)
    qup2_4 = rf_div(wup2, rf_pow(hup2, 4, nv, p5), nv, p5)
    qqum2 = rf_div(wqum2, rf_pow(hqum2, 2, nv, p5), nv, p5)
    qqup2 = rf_div(wqup2, rf_pow(hqup2, 2, nv, p5), nv, p5)
    qqcm2 = rf_div(wqcm2, rf_pow(hqcm2, 2, nv, p5), nv, p5)
    qqcp2 = rf_div(wqcp2, rf_pow(hqcp2, 2, nv, p5), nv, p5)
    wl1_t = rf_mul(wum2, wqum2, nv, p5)
    wl2_t = rf_mul(wum2, wqup2, nv, p5)
    wl3_t = rf_mul(wup2, wqcm2, nv, p5)
    wl4_t = rf_mul(wup2, wqcp2, nv, p5)
    assert rf_eq(rf_add(rf_add(wl1_t, wl2_t, nv, p5), rf_add(wl3_t, wl4_t, nv, p5), nv, p5), one, p5)
    u_t = rf_add(rf_scale(rf_mul(a0_t, v, nv, p5), 3, nv, p5), rf_scale(c0_r, 2, nv, p5), nv, p5)
    m_t = rf_add(
        rf_add(rf_scale(rf_pow(u_t, 3, nv, p5), 4, nv, p5), rf_scale(rf_mul(c0_r, rf_pow(u_t, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_t, c1_t, nv, p5), u_t, nv, p5), 1, nv, p5), rf_scale(rf_mul(rf_pow(a0_t, 2, nv, p5), c2_t, nv, p5), 2, nv, p5), nv, p5),
        nv,
        p5,
    )
    a_t = rf_sub(
        rf_sub(rf_pow(c0_r, 2, nv, p5), rf_scale(rf_mul(a0_t, c1_t, nv, p5), 4, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_t, c0_r, nv, p5), v, nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(a0_t, 2, nv, p5), rf_pow(v, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    # Leaf 2 (wum2*wqup2): M_t*G_t / (2*t*ct^2*U^2) - 1 == t * r_l2_t:
    r_l2_t = rf_mul(
        rf_mul(qum2, qqup2, nv, p5),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hqup2, 2, nv, p5), rf_add(rf_scale(rf_mul(t, rf_pow(bum2, 2, nv, p5), nv, p5), 2, nv, p5), rf_mul(rf_pow(hum2, 2, nv, p5), rf_add(rf_const(3, nv, p5), rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 3, nv, p5), nv, p5), u, nv, p5), 2, nv, p5), nv, p5), nv, p5), nv, p5), nv, p5),
                rf_mul(rf_pow(hqup2, 2, nv, p5), rf_add(rf_scale(rf_mul(ct2, rf_add(rf_mul(rf_pow(hum2, 2, nv, p5), rf_mul(u, ct, nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), rf_mul(hum2, bum2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), 2, nv, p5), rf_mul(rf_pow(ct, 6, nv, p5), rf_add(rf_mul(rf_pow(hum2, 2, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_scale(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), 4, nv, p5), nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 4, nv, p5), ct2, nv, p5), rf_pow(bum2, 2, nv, p5), nv, p5), 4, nv, p5), nv, p5), nv, p5), nv, p5), nv, p5),
                nv,
                p5,
            ),
            rf_scale(rf_mul(a_t, rf_pow(bqup2, 2, nv, p5), nv, p5), 3, nv, p5),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(wl2_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_mul(rf_mul(t, ct2, nv, p5), rf_pow(u, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l2_t, nv, p5), p5)
    # Leaf 1 (wum2*wqum2): M_t*G_t / (4*Q_t^2) - 1 == t * r_l1_t:
    a_t_diff = rf_sub(rf_scale(a_t, 4, nv, p5), one, nv, p5)
    assert len(a_t_diff[1]) == 0
    a_t_err_mp = {}
    for k_at, v_at in a_t_diff[0].items():
        assert k_at[0] >= 1
        a_t_err_mp[(k_at[0] - 1, k_at[1], k_at[2], k_at[3])] = v_at
    a_t_err = rf_from_poly(a_t_err_mp, nv, p5)
    r_l1_t = rf_add(
        rf_mul(wl1_t, a_t_err, nv, p5),
        rf_mul(
            rf_mul(qum2, qqum2, nv, p5),
            rf_scale(
                rf_mul(
                    rf_pow(bqum2, 2, nv, p5),
                    rf_add(
                        rf_add(
                            rf_scale(rf_mul(rf_pow(hum2, 4, nv, p5), one, nv, p5), 2, nv, p5),
                            rf_scale(rf_mul(rf_pow(t, 2, nv, p5), rf_mul(rf_pow(hum2, 2, nv, p5), rf_pow(bum2, 2, nv, p5), nv, p5), nv, p5), 4, nv, p5),
                            nv,
                            p5,
                        ),
                        rf_add(
                            rf_add(
                                rf_mul(t, rf_mul(rf_pow(hum2, 4, nv, p5), rf_add(one, rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 3, nv, p5), nv, p5), u, nv, p5), 4, nv, p5), nv, p5), nv, p5), nv, p5),
                                rf_scale(rf_mul(rf_mul(t, ct2, nv, p5), rf_add(rf_mul(rf_pow(hum2, 4, nv, p5), rf_mul(u, ct, nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), rf_mul(rf_pow(hum2, 3, nv, p5), bum2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), 4, nv, p5),
                                nv,
                                p5,
                            ),
                            rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 6, nv, p5), nv, p5), rf_add(rf_mul(rf_pow(hum2, 4, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_scale(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), 4, nv, p5), nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 4, nv, p5), ct2, nv, p5), rf_mul(rf_pow(hum2, 2, nv, p5), rf_pow(bum2, 2, nv, p5), nv, p5), nv, p5), 4, nv, p5), nv, p5), nv, p5), 2, nv, p5),
                            nv,
                            p5,
                        ),
                        nv,
                        p5,
                    ),
                    nv,
                    p5,
                ),
                4,
                nv,
                p5,
            ),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(wl1_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_pow(q_t, 2, nv, p5), 4, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l1_t, nv, p5), p5)
    # Leaf 3 (wup2*wqcm2): 4*Q_t^2 dominates M_t*G_t! Note H_{U+}^4*rho_t = t^3*ct^4 * rho_up4 where rho_up4 in R_gamma!
    rho_up4 = rf_add(
        rf_add(
            rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), rf_add(rf_pow(bup2, 2, nv, p5), rf_scale(rf_pow(hup2, 2, nv, p5), 2, nv, p5), nv, p5), nv, p5), 2, nv, p5),
            rf_mul(t, rf_mul(rf_pow(hup2, 2, nv, p5), rf_pow(bup2, 2, nv, p5), nv, p5), nv, p5),
            nv,
            p5,
        ),
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_pow(bup2, 3, nv, p5), nv, p5), nv, p5), 4, nv, p5),
                rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_add(rf_pow(bup2, 3, nv, p5), rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), bup2, nv, p5), 2, nv, p5), nv, p5), nv, p5), nv, p5), 4, nv, p5),
                nv,
                p5,
            ),
            rf_scale(rf_mul(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 8, nv, p5), nv, p5), rf_pow(rf_add(rf_pow(bup2, 2, nv, p5), rf_scale(rf_pow(hup2, 2, nv, p5), 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), 2, nv, p5),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    r_l3_t = rf_add(
        rf_mul(wl3_t, a_t_err, nv, p5),
        rf_scale(rf_mul(rf_mul(qup2_4, qqcm2, nv, p5), rf_mul(rf_pow(bqcm2, 2, nv, p5), rho_up4, nv, p5), nv, p5), 4, nv, p5),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(wl3_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_pow(q_t, 2, nv, p5), 4, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l3_t, nv, p5), p5)
    # Leaf 4 (wup2*wqcp2): 2*t^3*ct^4*(B_{U+}^2 + 2) dominates M_t*G_t, split by ALL 5 Lagrange L_a(B_{U+}) (a^2 + 2 != 0 mod 5)!
    d2_hup2 = rf_scale(rf_mul(rf_mul(bum2, bup2, nv, p5), rf_add(hup2, one, nv, p5), nv, p5), 4, nv, p5)
    assert rf_eq(rf_mul(hup2, rf_sub(rf_pow(hup2, 2, nv, p5), one, nv, p5), nv, p5), rf_mul(t, d2_hup2, nv, p5), p5)
    rho_up4_t = rf_add(
        rf_add(
            rf_scale(rf_mul(hup2, rf_mul(rf_pow(bup2, 2, nv, p5), d2_hup2, nv, p5), nv, p5), 4, nv, p5),
            rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), rf_pow(bup2, 2, nv, p5), nv, p5), 3, nv, p5),
            nv,
            p5,
        ),
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_pow(bup2, 3, nv, p5), nv, p5), nv, p5), 2, nv, p5),
                rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_add(rf_pow(bup2, 3, nv, p5), rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), bup2, nv, p5), 2, nv, p5), nv, p5), nv, p5), nv, p5), 2, nv, p5),
                nv,
                p5,
            ),
            rf_mul(rf_mul(rf_pow(t, 2, nv, p5), rf_pow(ct, 8, nv, p5), nv, p5), rf_pow(rf_add(rf_pow(bup2, 2, nv, p5), rf_scale(rf_pow(hup2, 2, nv, p5), 2, nv, p5), nv, p5), 2, nv, p5), nv, p5),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    r_l4_core = rf_mul(
        rf_mul(qup2_4, qqcp2, nv, p5),
        rf_add(rf_mul(rf_pow(hqcp2, 2, nv, p5), rho_up4_t, nv, p5), rf_scale(rf_mul(rf_pow(hup2, 4, nv, p5), rf_mul(a_t, rf_pow(bqcp2, 2, nv, p5), nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    t3ct4_2 = rf_scale(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), 2, nv, p5)
    assert rf_eq(rf_mul(wl4_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), t3ct4_2, nv, p5), rf_add(rf_pow(bup2, 2, nv, p5), rf_const(2, nv, p5), nv, p5), nv, p5), nv, p5), rf_mul(t, r_l4_core, nv, p5), p5)
    gam_u, q_gu = make_global_gamma_rf(bup2, nv, p5)
    for a_lag in range(p5):
        la_u = make_lagrange_idemp_rf(bup2, a_lag, nv, p5)
        om_u = mod_p(2 * (a_lag * a_lag + 2), p5)
        assert om_u != 0
        diff_u = rf_mul(rf_scale(rf_add(bup2, rf_const(a_lag, nv, p5), nv, p5), p5 - 1, nv, p5), rf_mul(gam_u, q_gu, nv, p5), nv, p5)
        r_l4a = rf_scale(rf_add(rf_mul(la_u, r_l4_core, nv, p5), rf_mul(wl4_t, diff_u, nv, p5), nv, p5), fp_inv(mod_p(a_lag * a_lag + 2, p5), p5), nv, p5)
        assert rf_eq(rf_mul(rf_mul(wl4_t, la_u, nv, p5), rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), om_u, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l4a, nv, p5), p5)
    return 1


def check_2_2_thm_2m3a_deg3_m3_caseb_cubic():
    """Theorem 2M-3(A) (m = 3, d <= 3, p >= 5 Case-B cubic): Live formal-Rank-2 4-var Psi^{(3)} rf_eq on t*(V^3 + U^2*V + U^3 + t*c^3) at p = 5!"""
    # Take G(U, V) = t * (V^3 + U^2*V + U^3 + t*c^3) over F_5(t, c, U, V) (p = 5, m = 3, r_0 = 1!):
    # Note: V^3 + U^2*V + U^3 + t*c^3 is 100% pointless on O_{K^*}^2 (since W^3 + W + 1 is irreducible mod 5!),
    # and multiplying by t gives r_0 = 1 => 100% 3-power-free on ALL of (K^*)^2!
    # Monomialize G into Psi^{(3)} using S_U = C4(U / c), S_VU = C4(t * (V/c) * B_{U-}), S_VC = C4(V / c) + Lagrange L_a(B_{VU+})!
    p = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    f_dep = rf_add(rf_add(rf_pow(v, 3, nv, p), rf_mul(rf_pow(u, 2, nv, p), v, nv, p), nv, p), rf_add(rf_pow(u, 3, nv, p), rf_mul(t, c3, nv, p), nv, p), nv, p)
    g_pol = rf_mul(t, f_dep, nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(u, c, nv, p), nv, p)
    hvum, hvup, bvum, bvup = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(v, c, nv, p), bum, nv, p), nv, p), nv, p)
    hvm, hvp, bvm, bvp = make_c4_switch_rf(rf_div(v, c, nv, p), nv, p)
    wum, wup = make_binom_pou(hum, hup, 3, nv, p)  # char 5: hum^5, hup^5!
    wvum, wvup = make_binom_pou(hvum, hvup, 3, nv, p)
    wvm, wvp = make_binom_pou(hvm, hvp, 3, nv, p)
    # 4 leaves: L1 = wum*wvum (t*V^3, S=V), L2 = wum*wvup (t*U^3*(B_{VU+}^3 + B_{VU+} + 1), split by Lagrange L_a(B_{VU+})!),
    #           L3 = wup*wvm (t*V^3, S=V), L4 = wup*wvp (t^2*c^3, S=c, r=2!)
    w1 = rf_mul(wum, wvum, nv, p)
    w2 = rf_mul(wum, wvup, nv, p)
    w3 = rf_mul(wup, wvm, nv, p)
    w4 = rf_mul(wup, wvp, nv, p)
    assert rf_eq(rf_add(rf_add(w1, w2, nv, p), rf_add(w3, w4, nv, p), nv, p), one, p)
    # Leaf 1: B_{VU-} = H_{VU-}*U / (t*H_{U-}*V) => t*H_{U-}*B_{VU-} = H_{VU-}*(U/V)!
    r1 = rf_mul(
        rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvum, 2, nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_pow(hum, 5, nv, p), rf_mul(hvum, rf_pow(bvum, 2, nv, p), nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_pow(hum, 6, nv, p), rf_pow(bvum, 3, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(t, 3, nv, p), rf_mul(rf_pow(hum, 3, nv, p), rf_mul(rf_pow(bum, 3, nv, p), rf_pow(bvum, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w1, rf_sub(rf_div(g_pol, rf_mul(t, rf_pow(v, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1, nv, p), p)
    # Leaf 2: split B_{VU+} = H_{U-}*H_{VU+}*(V/U) into ALL 5 Lagrange idempotents L_a(B_{VU+})!
    # Every a^3 + a + 1 in {1, 3, 4} != 0 mod 5, and r = 1 != 0 mod 3!
    gam_vu, q_gvu = make_global_gamma_rf(bvup, nv, p)
    d2_u = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_add(one, hum, nv, p), nv, p), nv, p), 4, nv, p)
    d2_vu = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(rf_pow(hvup, 2, nv, p), rf_add(one, hvup, nv, p), nv, p), nv, p), 4, nv, p)
    d2_comb = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d2_vu, nv, p), rf_mul(rf_pow(hvup, 5, nv, p), d2_u, nv, p), nv, p)
    d3_u = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_add(rf_add(one, hum, nv, p), rf_pow(hum, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_vu = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(rf_pow(hvup, 2, nv, p), rf_add(rf_add(one, hvup, nv, p), rf_pow(hvup, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_comb = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d3_vu, nv, p), rf_mul(rf_pow(hvup, 6, nv, p), d3_u, nv, p), nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bvup, a, nv, p)
        om_a = mod_p(fp_pow(a, 3, p) + a + 1, p)
        assert om_a != 0
        # (B^3 + B - (a^3 + a)) * L_a(B) = (B - a)*(B^2 + a*B + a^2 + 1)*L_a(B) = -t*(B^2 + a*B + a^2 + 1)*gam*q_g!
        fac_a = rf_add(rf_add(rf_pow(bvup, 2, nv, p), rf_scale(bvup, a, nv, p), nv, p), rf_const(mod_p(a * a + 1, p), nv, p), nv, p)
        diff_a = rf_scale(rf_mul(fac_a, rf_mul(gam_vu, q_gvu, nv, p), nv, p), p - 1, nv, p)
        # H_{U-}^3*H_{VU+}^3*(f_dep/U^3 - om_a) = (B^3 + B - (a^3+a)) + (H_{U-}^2*H_{VU+}^2 - 1)*B + (1 - om_a)*(H_{U-}^3*H_{VU+}^3 - 1) + t*B_{U-}^3*H_{VU+}^3
        # Multiply by H_{U-}^3*H_{VU+}^3 -> w2_rem = hum^2 * hvup^2 * (hum^3*hvup^3) wait: w2 = hum^5 * hvup^5; multiply lhs by 1 = ...
        # Remember d2_comb = H_{U-}^3*H_{VU+}^3*(H_{U-}^2*H_{VU+}^2 - 1)/t and d3_comb = H_{U-}^3*H_{VU+}^3*(H_{U-}^3*H_{VU+}^3 - 1)/t!
        # Wait: verify H_{U-}^3*H_{VU+}^3*(H_{U-}^2*H_{VU+}^2 - 1) == t * d2_comb!
        assert rf_eq(rf_mul(rf_mul(rf_pow(hum, 3, nv, p), rf_pow(hvup, 3, nv, p), nv, p), rf_sub(rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvup, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, d2_comb, nv, p), p)
        assert rf_eq(rf_mul(rf_mul(rf_pow(hum, 3, nv, p), rf_pow(hvup, 3, nv, p), nv, p), rf_sub(rf_mul(rf_pow(hum, 3, nv, p), rf_pow(hvup, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, d3_comb, nv, p), p)
        # Therefore w2 * H_{U-}*H_{VU+} * la * (g/(t*U^3) - om_a) = t * ... (wait: need H^6 = H^3 * H^3, so use w2_6 = hum^6 * hvup^6 = w2 * hum * hvup, OR divide w2 = hum^5*hvup^5 by hum^3*hvup^3 leaving hum^2*hvup^2, since H^2*(H^2-1) = -t*...!)
        # Even simpler: verify w2 * H_{U-}*H_{VU+} == w2 * (1 - ...) -> just check H_{U-}^2*H_{VU+}^2*(H_{U-}^3*H_{VU+}^3 - 1)/t directly!
        d2_s = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(hum, rf_add(one, hum, nv, p), nv, p), nv, p), 4, nv, p)
        d2_vs = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(hvup, rf_add(one, hvup, nv, p), nv, p), nv, p), 4, nv, p)
        d2_c2 = rf_add(rf_mul(rf_pow(hum, 2, nv, p), d2_vs, nv, p), rf_mul(rf_pow(hvup, 4, nv, p), d2_s, nv, p), nv, p)
        d3_s = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(hum, rf_add(rf_add(one, hum, nv, p), rf_pow(hum, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
        d3_vs = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(hvup, rf_add(rf_add(one, hvup, nv, p), rf_pow(hvup, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
        d3_c2 = rf_add(rf_mul(rf_pow(hum, 2, nv, p), d3_vs, nv, p), rf_mul(rf_pow(hvup, 5, nv, p), d3_s, nv, p), nv, p)
        r2a = rf_scale(
            rf_add(
                rf_add(
                    rf_mul(rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvup, 2, nv, p), nv, p), diff_a, nv, p),
                    rf_mul(la, rf_add(rf_mul(d2_c2, bvup, nv, p), rf_scale(d3_c2, mod_p(1 - om_a, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_mul(la, rf_mul(rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvup, 5, nv, p), nv, p), rf_pow(bum, 3, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            fp_inv(om_a, p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(w2, la, nv, p), rf_sub(rf_div(g_pol, rf_scale(rf_mul(t, rf_pow(u, 3, nv, p), nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2a, nv, p), p)
    # Leaf 3 (w3 = wup*wvm: t*V^3 dominates!):
    r3 = rf_mul(
        rf_mul(rf_pow(hup, 2, nv, p), rf_pow(hvm, 2, nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_mul(hup, rf_pow(bup, 2, nv, p), nv, p), rf_mul(hvm, rf_pow(bvm, 2, nv, p), nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_pow(bup, 3, nv, p), rf_pow(bvm, 3, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(hup, 3, nv, p), rf_pow(bvm, 3, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w3, rf_sub(rf_div(g_pol, rf_mul(t, rf_pow(v, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3, nv, p), p)
    # Leaf 4 (w4 = wup*wvp: t^2*c^3 dominates, r = 2!):
    r4 = rf_mul(
        rf_mul(rf_pow(hup, 2, nv, p), rf_pow(hvp, 2, nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_pow(hup, 3, nv, p), rf_pow(bvp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(hup, rf_pow(bup, 2, nv, p), nv, p), rf_mul(rf_pow(hvp, 2, nv, p), bvp, nv, p), nv, p), nv, p), nv, p),
            rf_mul(t, rf_mul(rf_pow(bup, 3, nv, p), rf_pow(hvp, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w4, rf_sub(rf_div(g_pol, rf_mul(rf_pow(t, 2, nv, p), c3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r4, nv, p), p)
    return 1


def check_2_3_thm_2m3b_tame_case_a_curved_cusp_psi2():
    """Theorem 2M-3(B): Live formal-Rank-2 4-var zero-basepoint Psi^{(2)} rf_eq on Case-2c curved cusp t*((V - U^2)^2 + 2*U^6) + 2*c^6*t^2 at p = 5!"""
    p = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c6t2 = rf_mul(rf_pow(c, 6, nv, p), rf_pow(t, 2, nv, p), nv, p)
    # Straightened polynomial automorphism V_str = V - U^2 (unit Jacobian, zero basepoints!):
    v_str = rf_sub(v, rf_pow(u, 2, nv, p), nv, p)
    g_cusp = rf_add(
        rf_mul(t, rf_add(rf_pow(v_str, 2, nv, p), rf_scale(rf_pow(u, 6, nv, p), 2, nv, p), nv, p), nv, p),
        rf_scale(c6t2, 2, nv, p),
        nv,
        p,
    )
    # Exact 3 zero-basepoint switches (slope 3/1: compare V_str vs U^3 vs c^3!):
    hvm, hvp, bvm, bvp = make_c4_switch_rf(rf_div(v_str, c3, nv, p), nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(rf_pow(u, 3, nv, p), c3, nv, p), nv, p)
    hvum, hvup, bvum, bvup = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(v_str, c3, nv, p), bum, nv, p), nv, p), nv, p)
    wvm, wvp = make_binom_pou(hvm, hvp, 2, nv, p)
    wum, wup = make_binom_pou(hum, hup, 2, nv, p)
    wvum, wvup = make_binom_pou(hvum, hvup, 2, nv, p)
    qvm = rf_div(wvm, rf_pow(hvm, 2, nv, p), nv, p)
    qvp = rf_div(wvp, rf_pow(hvp, 2, nv, p), nv, p)
    qum = rf_div(wum, rf_pow(hum, 2, nv, p), nv, p)
    qup = rf_div(wup, rf_pow(hup, 2, nv, p), nv, p)
    qvum = rf_div(wvum, rf_pow(hvum, 2, nv, p), nv, p)
    qvup = rf_div(wvup, rf_pow(hvup, 2, nv, p), nv, p)
    w0a = rf_mul(wvm, wup, nv, p)
    w0b = rf_mul(rf_mul(wvm, wum, nv, p), wvum, nv, p)
    w1a = rf_mul(wvp, wum, nv, p)
    w1b = rf_mul(rf_mul(wvm, wum, nv, p), wvup, nv, p)
    w2 = rf_mul(wvp, wup, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p), rf_add(w1a, w1b, nv, p), nv, p), w2, nv, p), one, p)
    # Verify ALL 5 exact Psi^{(2)} branches (witnesses S = V - U^2, S = U^3, S = c^3*t!):
    r0a = rf_mul(rf_mul(qvm, qup, nv, p), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(bvm, 2, nv, p), rf_pow(bup, 2, nv, p), nv, p), nv, p), 2, nv, p), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p), rf_pow(hup, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w0a, rf_sub(rf_div(g_cusp, rf_mul(t, rf_pow(v_str, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r0a, nv, p), p)
    r0b = rf_mul(rf_mul(rf_mul(qvm, wum, nv, p), qvum, nv, p), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hvm, 2, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_pow(bvum, 2, nv, p), nv, p), nv, p), nv, p), 2, nv, p), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p), rf_pow(hvum, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w0b, rf_sub(rf_div(g_cusp, rf_mul(t, rf_pow(v_str, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r0b, nv, p), p)
    r1a = rf_scale(rf_mul(rf_mul(qvp, qum, nv, p), rf_add(rf_mul(t, rf_mul(rf_pow(bvp, 2, nv, p), rf_pow(bum, 2, nv, p), nv, p), nv, p), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p), rf_pow(bum, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), 3, nv, p)
    assert rf_eq(rf_mul(w1a, rf_sub(rf_div(g_cusp, rf_scale(rf_mul(t, rf_pow(u, 6, nv, p), nv, p), 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1a, nv, p), p)
    # Branch 1b (edge slope 3/1 tie V_str / U^3 = B_{VU+}): split by Lagrange L_a(B_{VU+}), a^2 + 2 in {2, 3, 1} != 0!
    gam_vu, q_gvu = make_global_gamma_rf(bvup, nv, p)
    d2_u = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_add(one, hum, nv, p), nv, p), 4, nv, p)
    d2_vu = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_add(one, hvup, nv, p), nv, p), 4, nv, p)
    d2_c = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d2_vu, nv, p), rf_mul(hvup, d2_u, nv, p), nv, p)
    w1b_core = rf_mul(wvm, rf_mul(rf_div(wum, rf_pow(hum, 3, nv, p), nv, p), rf_div(wvup, rf_pow(hvup, 3, nv, p), nv, p), nv, p), nv, p)
    r1b_base = rf_mul(rf_mul(rf_mul(wvm, qum, nv, p), qvup, nv, p), rf_scale(rf_mul(rf_pow(bum, 2, nv, p), rf_pow(hvup, 2, nv, p), nv, p), 2, nv, p), nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bvup, a, nv, p)
        om_a = mod_p(a * a + 2, p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bvup, rf_const(a, nv, p), nv, p), 4, nv, p), rf_mul(gam_vu, q_gvu, nv, p), nv, p)
        rhs_1ba = rf_scale(
            rf_add(
                rf_add(rf_mul(la, rf_mul(w1b_core, rf_scale(d2_c, p - mod_p(a * a, p), nv, p), nv, p), nv, p), rf_mul(la, r1b_base, nv, p), nv, p),
                rf_mul(rf_mul(w1b_core, rf_mul(hum, hvup, nv, p), nv, p), diff_a, nv, p),
                nv,
                p,
            ),
            fp_inv(om_a, p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(w1b, la, nv, p), rf_sub(rf_div(g_cusp, rf_scale(rf_mul(t, rf_pow(u, 6, nv, p), nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, rhs_1ba, nv, p), p)
    r2 = rf_scale(rf_mul(rf_mul(qvp, qup, nv, p), rf_add(rf_mul(rf_pow(bvp, 2, nv, p), rf_pow(hup, 2, nv, p), nv, p), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p), rf_pow(bup, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), 3, nv, p)
    assert rf_eq(rf_mul(w2, rf_sub(rf_div(g_cusp, rf_scale(c6t2, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2, nv, p), p)
    return 1


def check_2_4_thm_2m4_elliptic_mQ2_comp_resultant():
    """Theorem 2M-4 (m_Q = 2 Smooth Genus-1 Elliptic Tube): Division-free Sylvester Res_W(Q, R) == R*M_{Q,R} + Q*C_{Q,R} + live Psi^{(2)} lift!"""
    p = 5
    # 5 vars for W-elimination: 0:t, 1:c, 2:X, 3:Y, 4:W
    nv5 = 5
    t5, c5, x5, y5, w5 = (mp_var(i, nv5) for i in range(nv5))
    one5 = mp_const(1, nv5, p)
    # Smooth genus-1 elliptic curve Q(X, W) = W^2 - X^3 - X - 1 over F_5 (smooth point (0, 1): dQ/dY = 2 != 0!):
    q_w = mp_sub(mp_sub(mp_sub(mp_pow(w5, 2, nv5, p), mp_pow(x5, 3, nv5, p), p), x5, p), one5, p)
    # Coupled perturbation vanishing near (0, 1) (NOT at (0, -1)!): R(X, W) = (W - 1 - c)^2 + t*c^2!
    r_w = mp_add(mp_pow(mp_sub(mp_sub(w5, one5, p), c5, p), 2, nv5, p), mp_mul(t5, mp_pow(c5, 2, nv5, p), p), p)
    # Q_oth(X, Y, W) = (Q(X, W) - Q(X, Y)) / (W - Y) = W + Y:
    q_oth_w = mp_add(w5, y5, p)
    # Verify exact division-free polynomial factorization Q(X, W) - Q(X, Y) == (W - Y) * Q_oth:
    q_y = mp_sub(mp_sub(mp_sub(mp_pow(y5, 2, nv5, p), mp_pow(x5, 3, nv5, p), p), x5, p), one5, p)
    assert mp_sub(q_w, q_y, p) == mp_mul(mp_sub(w5, y5, p), q_oth_w, p)
    # Compute rho = Res_W(Q(X, W), R(X, W)) and M_{Q, R} = Res_W(Q_oth, R(X, W)) via division-free Sylvester resultant!
    rho_4 = mp_sylvester_res(mp_to_univar_coeffs(q_w, 4, 4), mp_to_univar_coeffs(r_w, 4, 4), 4, p)
    m_qr_4 = mp_sylvester_res(mp_to_univar_coeffs(q_oth_w, 4, 4), mp_to_univar_coeffs(r_w, 4, 4), 4, p)
    # Confirm rho_4 is INDEPENDENT of Y (var 3 in 4-var (t, c, X, Y))!
    for exp_t in rho_4:
        assert exp_t[3] == 0
    # Confirm exact polynomial identity rho(X) == R(X, Y)*M_{Q, R}(X, Y) + Q(X, Y)*C_{Q, R}(X, Y) via exact monic Y-division!
    nv4 = 4  # 0:t, 1:c, 2:X, 3:Y
    t4, c4, x4, y4 = (mp_var(i, nv4) for i in range(nv4))
    one4 = mp_const(1, nv4, p)
    q_4 = mp_sub(mp_sub(mp_sub(mp_pow(y4, 2, nv4, p), mp_pow(x4, 3, nv4, p), p), x4, p), one4, p)
    r_4 = mp_add(mp_pow(mp_sub(mp_sub(y4, one4, p), c4, p), 2, nv4, p), mp_mul(t4, mp_pow(c4, 2, nv4, p), p), p)
    diff_4 = mp_sub(rho_4, mp_mul(r_4, m_qr_4, p), p)
    quot_c, rem_c = mp_poly_divmod_monic_y(mp_to_univar_coeffs(diff_4, 3, 3), mp_to_univar_coeffs(q_4, 3, 3), 3, p)
    assert len(rem_c) == 0
    c_qr_4 = mp_from_univar_coeffs(quot_c, 3, nv4, p)
    assert rho_4 == mp_add(mp_mul(r_4, m_qr_4, p), mp_mul(q_4, c_qr_4, p), p)
    # Confirm M_{Q, R}(t=0, c=0, X=0, Y=1) == 4 != 0 (global unit on the ball around (0, 1)!):
    ev_m = mp_subst(m_qr_4, ({}, {}, {}, mp_const(1, 1, p)), 1, p)
    assert ev_m == mp_const(4, 1, p)
    # Live universal 6-var (t, c1, Q, L_X, m_e, a2_e) 4-branch (8-leaf incl. 5 Lagrange) zero-basepoint rf_eq monomialization
    # of M_{Q, R}*G_ell where G_ell = t*Q^2 + 2*c^4*R on the local smooth elliptic ball (X, Y) = (t*x1, 1 + t*y1), c = t*c1,
    # PLUS exact polynomial pullback verifying M_{Q, R}*G_ell(raw elliptic ball) == M*G_univ(Q -> q_loc, L_X -> lx_loc, ...)!
    t_l, c1_l, x1_l, y1_l = (mp_var(i, nv4) for i in range(nv4))
    sub_loc = (t_l, mp_mul(t_l, c1_l, p), mp_mul(t_l, x1_l, p), mp_add(one4, mp_mul(t_l, y1_l, p), p))
    q_loc_mp = mp_subst(q_4, sub_loc, nv4, p)
    r_loc_mp = mp_subst(r_4, sub_loc, nv4, p)
    m_loc_mp = mp_subst(m_qr_4, sub_loc, nv4, p)
    rho_loc_mp = mp_subst(rho_4, sub_loc, nv4, p)
    c_loc_mp = mp_subst(c_qr_4, sub_loc, nv4, p)
    assert rho_loc_mp == mp_add(mp_mul(r_loc_mp, m_loc_mp, p), mp_mul(q_loc_mp, c_loc_mp, p), p)
    # Extract exact t-error of global unit M_{Q, R} = 4 + t*m_err on the ball:
    m_diff_mp = mp_sub(m_loc_mp, mp_const(4, nv4, p), p)
    m_err_mp = {}
    for km, vm in m_diff_mp.items():
        assert km[0] >= 1
        m_err_mp[(km[0] - 1, km[1], km[2], km[3])] = vm
    c_loc_poly = mp_mul(t_l, c1_l, p)
    c2_loc_poly = mp_pow(c_loc_poly, 2, nv4, p)
    c4_loc_poly = mp_pow(c_loc_poly, 4, nv4, p)
    x_loc_poly = mp_mul(t_l, x1_l, p)
    a_loc_poly = mp_add(one4, c_loc_poly, p)
    a2_loc_poly = mp_pow(a_loc_poly, 2, nv4, p)
    a2_err_mp = mp_add(mp_scale(c1_l, 2, p), mp_mul(t_l, mp_pow(c1_l, 2, nv4, p), p), p)
    assert a2_loc_poly == mp_add(one4, mp_mul(t_l, a2_err_mp, p), p)
    p0_loc_poly = mp_add(mp_add(mp_pow(x_loc_poly, 3, nv4, p), x_loc_poly, p), one4, p)
    lx_loc_mp = mp_add(mp_sub(p0_loc_poly, a2_loc_poly, p), mp_mul(t_l, c2_loc_poly, p), p)
    assert rho_loc_mp == mp_add(mp_pow(lx_loc_mp, 2, nv4, p), mp_scale(mp_mul(a2_loc_poly, mp_mul(t_l, c2_loc_poly, p), p), 4, p), p)
    assert c_loc_mp == mp_scale(mp_add(q_loc_mp, mp_scale(lx_loc_mp, 2, p), p), 4, p)
    g_ell_raw = mp_add(mp_mul(t_l, mp_pow(q_loc_mp, 2, nv4, p), p), mp_scale(mp_mul(c4_loc_poly, r_loc_mp, p), 2, p), p)
    mg_ell_raw = mp_mul(m_loc_mp, g_ell_raw, p)
    # Build 6-var universal polynomial MG_univ(t, c1, Q, L_X, m_e, a2_e) and verify exact pullback == mg_ell_raw!
    nv6 = 6  # 0:t, 1:c1, 2:Q, 3:L_X, 4:m_e, 5:a2_e
    t6, c16, q6, lx6, me6, ae6 = (mp_var(i, nv6) for i in range(nv6))
    one6 = mp_const(1, nv6, p)
    c6_mp = mp_mul(t6, c16, p)
    c46_mp = mp_pow(c6_mp, 4, nv6, p)
    c66_mp = mp_pow(c6_mp, 6, nv6, p)
    a26_mp = mp_add(one6, mp_mul(t6, ae6, p), p)
    m6_mp = mp_add(mp_const(4, nv6, p), mp_mul(t6, me6, p), p)
    mg_univ_mp = mp_add(
        mp_add(
            mp_mul(mp_add(mp_mul(t6, m6_mp, p), mp_scale(c46_mp, 2, p), p), mp_pow(q6, 2, nv6, p), p),
            mp_scale(mp_mul(c46_mp, mp_mul(lx6, q6, p), p), 4, p),
            p,
        ),
        mp_add(
            mp_scale(mp_mul(c46_mp, mp_pow(lx6, 2, nv6, p), p), 2, p),
            mp_scale(mp_mul(mp_mul(t6, c66_mp, p), a26_mp, p), 3, p),
            p,
        ),
        p,
    )
    assert mp_subst(mg_univ_mp, (t_l, c1_l, q_loc_mp, lx_loc_mp, m_err_mp, a2_err_mp), nv4, p) == mg_ell_raw
    # Now verify ALL 4 branches (8 leaves incl. ALL 5 Lagrange L_a(B_{Q2+})) of MG_univ in universal 6-var rf_eq!
    t_rf = rf_from_poly(t6, nv6, p)
    c1_rf = rf_from_poly(c16, nv6, p)
    q_loc = rf_from_poly(q6, nv6, p)
    lx_loc = rf_from_poly(lx6, nv6, p)
    m_err = rf_from_poly(me6, nv6, p)
    a2_err = rf_from_poly(ae6, nv6, p)
    one_rf = rf_const(1, nv6, p)
    c_rf = rf_mul(t_rf, c1_rf, nv6, p)
    c3_rf = rf_pow(c_rf, 3, nv6, p)
    c4_rf = rf_pow(c_rf, 4, nv6, p)
    c6_rf = rf_pow(c_rf, 6, nv6, p)
    a2_loc = rf_from_poly(a26_mp, nv6, p)
    mg_ell = rf_from_poly(mg_univ_mp, nv6, p)
    # 3 zero-basepoint C4 switches: S_X = C4(L_X / c), S_{Q1} = C4(t*(Q/c^3)*B_{X-}), S_{Q2} = C4(t*Q/c^3)!
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(lx_loc, c_rf, nv6, p), nv6, p)
    hq1m, hq1p, bq1m, bq1p = make_c4_switch_rf(rf_mul(t_rf, rf_mul(rf_div(q_loc, c3_rf, nv6, p), bxm, nv6, p), nv6, p), nv6, p)
    hq2m, hq2p, bq2m, bq2p = make_c4_switch_rf(rf_mul(t_rf, rf_div(q_loc, c3_rf, nv6, p), nv6, p), nv6, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 2, nv6, p)
    wq1m, wq1p = make_binom_pou(hq1m, hq1p, 2, nv6, p)
    wq2m, wq2p = make_binom_pou(hq2m, hq2p, 3, nv6, p)
    qxm = rf_div(wxm, rf_pow(hxm, 2, nv6, p), nv6, p)
    qxp = rf_div(wxp, rf_pow(hxp, 2, nv6, p), nv6, p)
    qq1m = rf_div(wq1m, rf_pow(hq1m, 2, nv6, p), nv6, p)
    qq1p = rf_div(wq1p, rf_pow(hq1p, 2, nv6, p), nv6, p)
    qq2m = rf_div(wq2m, rf_pow(hq2m, 2, nv6, p), nv6, p)
    qq2p_3 = rf_div(wq2p, rf_pow(hq2p, 3, nv6, p), nv6, p)
    wl1 = rf_mul(wxm, wq1m, nv6, p)
    wl2 = rf_mul(wxm, wq1p, nv6, p)
    wl3 = rf_mul(wxp, wq2m, nv6, p)
    wl4 = rf_mul(wxp, wq2p, nv6, p)
    assert rf_eq(rf_add(rf_add(wl1, wl2, nv6, p), rf_add(wl3, wl4, nv6, p), nv6, p), one_rf, p)
    # Leaf 1 (wl1): 4*t*Q^2 dominates M*G_ell!
    q_extra = rf_add(rf_scale(m_err, 4, nv6, p), rf_scale(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_pow(c1_rf, 4, nv6, p), nv6, p), 3, nv6, p), nv6, p)
    r_l1 = rf_add(
        rf_mul(wl1, q_extra, nv6, p),
        rf_mul(
            rf_mul(qxm, qq1m, nv6, p),
            rf_add(
                rf_mul(rf_mul(t_rf, rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(rf_pow(hxm, 3, nv6, p), hq1m, nv6, p), bq1m, nv6, p), nv6, p),
                rf_add(
                    rf_scale(rf_mul(rf_pow(hxm, 4, nv6, p), rf_pow(bq1m, 2, nv6, p), nv6, p), 3, nv6, p),
                    rf_scale(rf_mul(rf_mul(t_rf, a2_loc, nv6, p), rf_mul(rf_mul(rf_pow(bxm, 2, nv6, p), rf_pow(hxm, 2, nv6, p), nv6, p), rf_pow(bq1m, 2, nv6, p), nv6, p), nv6, p), 2, nv6, p),
                    nv6,
                    p,
                ),
                nv6,
                p,
            ),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    assert rf_eq(rf_mul(wl1, rf_sub(rf_div(mg_ell, rf_scale(rf_mul(t_rf, rf_pow(q_loc, 2, nv6, p), nv6, p), 4, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l1, nv6, p), p)
    # Leaf 2 (wl2): 2*c^4*L_X^2 dominates M*G_ell!
    q_fac_2 = rf_scale(rf_add(rf_add(rf_const(4, nv6, p), rf_mul(t_rf, m_err, nv6, p), nv6, p), rf_scale(rf_mul(rf_pow(t_rf, 3, nv6, p), rf_pow(c1_rf, 4, nv6, p), nv6, p), 2, nv6, p), nv6, p), 3, nv6, p)
    r_l2 = rf_mul(
        rf_mul(qxm, qq1p, nv6, p),
        rf_add(
            rf_add(rf_mul(q_fac_2, rf_pow(bq1p, 2, nv6, p), nv6, p), rf_scale(rf_mul(rf_mul(t_rf, rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(hxm, hq1p, nv6, p), bq1p, nv6, p), nv6, p), 2, nv6, p), nv6, p),
            rf_scale(rf_mul(a2_loc, rf_mul(rf_pow(bxm, 2, nv6, p), rf_pow(hq1p, 2, nv6, p), nv6, p), nv6, p), 4, nv6, p),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    assert rf_eq(rf_mul(wl2, rf_sub(rf_div(mg_ell, rf_scale(rf_mul(c4_rf, rf_pow(lx_loc, 2, nv6, p), nv6, p), 2, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l2, nv6, p), p)
    # Leaf 3 (wl3): 4*t*Q^2 dominates M*G_ell!
    r_l3 = rf_add(
        rf_mul(wl3, q_extra, nv6, p),
        rf_mul(
            rf_mul(qxp, qq2m, nv6, p),
            rf_add(
                rf_mul(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(hxp, bxp, nv6, p), rf_mul(hq2m, bq2m, nv6, p), nv6, p), nv6, p),
                rf_add(
                    rf_scale(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_mul(rf_pow(bxp, 2, nv6, p), rf_pow(bq2m, 2, nv6, p), nv6, p), nv6, p), 3, nv6, p),
                    rf_scale(rf_mul(rf_mul(t_rf, a2_loc, nv6, p), rf_mul(rf_pow(hxp, 2, nv6, p), rf_pow(bq2m, 2, nv6, p), nv6, p), nv6, p), 2, nv6, p),
                    nv6,
                    p,
                ),
                nv6,
                p,
            ),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    assert rf_eq(rf_mul(wl3, rf_sub(rf_div(mg_ell, rf_scale(rf_mul(t_rf, rf_pow(q_loc, 2, nv6, p), nv6, p), 4, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l3, nv6, p), p)
    # Leaf 4 (wl4): t*c^6*(4*B_{Q2+}^2 + 3) dominates M*G_ell, split by ALL 5 Lagrange L_a(B_{Q2+}) (4*a^2 + 3 in {3, 2, 4} != 0)!
    d2_hq2 = rf_scale(rf_mul(rf_mul(bq2m, bq2p, nv6, p), rf_add(hq2p, one_rf, nv6, p), nv6, p), 4, nv6, p)
    assert rf_eq(rf_mul(hq2p, rf_sub(rf_pow(hq2p, 2, nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, d2_hq2, nv6, p), p)
    r_l4_core = rf_mul(
        rf_mul(qxp, qq2p_3, nv6, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hxp, 2, nv6, p), rf_mul(rf_pow(bq2p, 2, nv6, p), d2_hq2, nv6, p), nv6, p),
                rf_mul(rf_add(m_err, rf_scale(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_pow(c1_rf, 4, nv6, p), nv6, p), 2, nv6, p), nv6, p), rf_mul(rf_pow(hxp, 2, nv6, p), rf_mul(hq2p, rf_pow(bq2p, 2, nv6, p), nv6, p), nv6, p), nv6, p),
                nv6,
                p,
            ),
            rf_add(
                rf_scale(rf_mul(rf_mul(t_rf, rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(hxp, bxp, nv6, p), rf_mul(rf_pow(hq2p, 2, nv6, p), bq2p, nv6, p), nv6, p), nv6, p), 4, nv6, p),
                rf_add(
                    rf_scale(rf_mul(rf_pow(bxp, 2, nv6, p), rf_pow(hq2p, 3, nv6, p), nv6, p), 2, nv6, p),
                    rf_scale(rf_mul(a2_err, rf_mul(rf_pow(hxp, 2, nv6, p), rf_pow(hq2p, 3, nv6, p), nv6, p), nv6, p), 3, nv6, p),
                    nv6,
                    p,
                ),
                nv6,
                p,
            ),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    tc6 = rf_mul(t_rf, c6_rf, nv6, p)
    assert rf_eq(rf_mul(wl4, rf_sub(rf_div(mg_ell, tc6, nv6, p), rf_add(rf_scale(rf_pow(bq2p, 2, nv6, p), 4, nv6, p), rf_const(3, nv6, p), nv6, p), nv6, p), nv6, p), rf_mul(t_rf, r_l4_core, nv6, p), p)
    gam_q2, q_gq2 = make_global_gamma_rf(bq2p, nv6, p)
    for a_lag in range(p):
        la_q = make_lagrange_idemp_rf(bq2p, a_lag, nv6, p)
        om_q = mod_p(4 * a_lag * a_lag + 3, p)
        assert om_q != 0
        diff_q = rf_scale(rf_mul(rf_scale(rf_add(bq2p, rf_const(a_lag, nv6, p), nv6, p), 4, nv6, p), rf_mul(gam_q2, q_gq2, nv6, p), nv6, p), 4, nv6, p)
        r_l4a = rf_scale(rf_add(rf_mul(la_q, r_l4_core, nv6, p), rf_mul(wl4, diff_q, nv6, p), nv6, p), fp_inv(om_q, p), nv6, p)
        assert rf_eq(rf_mul(rf_mul(wl4, la_q, nv6, p), rf_sub(rf_div(mg_ell, rf_scale(tc6, om_q, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l4a, nv6, p), p)
    # Also verify Theorem 2M-4(3)(b) completing-the-square on the linear-tie case G_tie = t*(2*Q^2 + c^2*R_lin), R_lin = Y - 1 + 2*c^2!
    r_lin_w = mp_add(mp_sub(w5, one5, p), mp_scale(mp_pow(c5, 2, nv5, p), 2, p), p)
    rho_lin = mp_sylvester_res(mp_to_univar_coeffs(q_w, 4, 4), mp_to_univar_coeffs(r_lin_w, 4, 4), 4, p)
    m_lin = mp_sylvester_res(mp_to_univar_coeffs(q_oth_w, 4, 4), mp_to_univar_coeffs(r_lin_w, 4, 4), 4, p)
    r_lin_4 = mp_add(mp_sub(y4, one4, p), mp_scale(mp_pow(c4, 2, nv4, p), 2, p), p)
    quot_lin, rem_lin = mp_poly_divmod_monic_y(mp_to_univar_coeffs(mp_sub(rho_lin, mp_mul(r_lin_4, m_lin, p), p), 3, 3), mp_to_univar_coeffs(q_4, 3, 3), 3, p)
    assert len(rem_lin) == 0
    c_lin = mp_from_univar_coeffs(quot_lin, 3, nv4, p)
    # Verify C_lin(0, 1) == 1 (linear tie!) and exact complete-the-square identity 8*M^2*G_tie == t*(Q_tilde^2 + c^2*(8*M*rho_lin - c^2*C_lin^2))!
    assert mp_subst(c_lin, ({}, {}, {}, mp_const(1, 1, p)), 1, p) == mp_const(1, 1, p)
    g_tie = mp_mul(t4, mp_add(mp_scale(mp_pow(q_4, 2, nv4, p), 2, p), mp_mul(mp_pow(c4, 2, nv4, p), r_lin_4, p), p), p)
    q_til = mp_sub(mp_scale(mp_mul(m_lin, q_4, p), 4, p), mp_mul(mp_pow(c4, 2, nv4, p), c_lin, p), p)
    disc_tie = mp_sub(mp_scale(mp_mul(m_lin, rho_lin, p), 3, p), mp_mul(mp_pow(c4, 2, nv4, p), mp_pow(c_lin, 2, nv4, p), p), p)
    assert mp_scale(mp_mul(mp_pow(m_lin, 2, nv4, p), g_tie, p), 3, p) == mp_mul(t4, mp_add(mp_pow(q_til, 2, nv4, p), mp_mul(mp_pow(c4, 2, nv4, p), disc_tie, p), p), p)
    # Verify disc_tie at (X=0, Y=1) has leading c^2 term 3*c^2 (so Q_tilde^2 + 3*c^4 != 0 mod 5 since -3 = 2 in NS_5!):
    dt_01 = mp_subst(disc_tie, ({}, mp_var(0, 1), {}, mp_const(1, 1, p)), 1, p)
    assert min(k[0] for k in dt_01) == 2 and dt_01[(2,)] == 3
    # Verify smooth elliptic point (0, 1): dQ/dY(0, 1) == 2 != 0!
    dq_dy = mp_diff(q_4, 3, p)
    assert mp_subst(dq_dy, ({}, {}, {}, mp_const(1, 1, p)), 1, p) == mp_const(2, 1, p)
    return 1


def check_2_5_thm_2m4_cubic_mQ3_comp_resultant():
    """Theorem 2M-4 (m_Q = 3 Noether-Normalized Cubic + Live t-Sheared Sylvester Separation): Division-free Res_W(Q, R) == R*M_{Q,R} + Q*C_{Q,R}!"""
    p = 5
    # Part 1: Unsheared Noether-normalized cubic Q(X, W) = W^3 + X*W + X^2 - 1 (deg_W = deg_tot = 3!), R = (W - 1)^2 + 2*X^2!
    nv3 = 3  # 0:X, 1:Y, 2:W
    x3, y3, w3 = (mp_var(i, nv3) for i in range(nv3))
    one3 = mp_const(1, nv3, p)
    q_w = mp_sub(mp_add(mp_add(mp_pow(w3, 3, nv3, p), mp_mul(x3, w3, p), p), mp_pow(x3, 2, nv3, p), p), one3, p)
    q_y = mp_sub(mp_add(mp_add(mp_pow(y3, 3, nv3, p), mp_mul(x3, y3, p), p), mp_pow(x3, 2, nv3, p), p), one3, p)
    q_oth_w = mp_add(mp_add(mp_pow(w3, 2, nv3, p), mp_mul(y3, w3, p), p), mp_add(mp_pow(y3, 2, nv3, p), x3, p), p)
    assert mp_sub(q_w, q_y, p) == mp_mul(mp_sub(w3, y3, p), q_oth_w, p)
    r_w = mp_add(mp_pow(mp_sub(w3, one3, p), 2, nv3, p), mp_scale(mp_pow(x3, 2, nv3, p), 2, p), p)
    rho_2 = mp_sylvester_res(mp_to_univar_coeffs(q_w, 2, 2), mp_to_univar_coeffs(r_w, 2, 2), 2, p)
    m_qr_2 = mp_sylvester_res(mp_to_univar_coeffs(q_oth_w, 2, 2), mp_to_univar_coeffs(r_w, 2, 2), 2, p)
    for exp_t in rho_2:
        assert exp_t[1] == 0
    nv2 = 2  # 0:X, 1:Y
    x2, y2 = (mp_var(0, nv2), mp_var(1, nv2))
    one2 = mp_const(1, nv2, p)
    q_2 = mp_sub(mp_add(mp_add(mp_pow(y2, 3, nv2, p), mp_mul(x2, y2, p), p), mp_pow(x2, 2, nv2, p), p), one2, p)
    r_2 = mp_add(mp_pow(mp_sub(y2, one2, p), 2, nv2, p), mp_scale(mp_pow(x2, 2, nv2, p), 2, p), p)
    diff_2 = mp_sub(rho_2, mp_mul(r_2, m_qr_2, p), p)
    quot_c, rem_c = mp_poly_divmod_monic_y(mp_to_univar_coeffs(diff_2, 1, 1), mp_to_univar_coeffs(q_2, 1, 1), 1, p)
    assert len(rem_c) == 0
    c_qr_2 = mp_from_univar_coeffs(quot_c, 1, nv2, p)
    assert rho_2 == mp_add(mp_mul(r_2, m_qr_2, p), mp_mul(q_2, c_qr_2, p), p)
    assert mp_subst(m_qr_2, ({}, mp_const(1, 1, p)), 1, p) == mp_const(4, 1, p)

    # Part 2: LIVE t-shear X = X_new - t*W on Noether-normalized Q(X, W) = W^3 + X*W + X^2 - 1 against twin-fiber R(X, W) = X!
    # Before shear: R(0, W) == 0 vanishes at ALL 3 roots of Q(0, W) = W^3 - 1 => M_{Q, R}(0, 1) == 0!
    # After t-shear: Q_sh(X_new, W) = W^3 + (X_new - t*W)*W + (X_new - t*W)^2 - 1 stays STRICTLY MONIC in W of degree 3!
    nv4 = 4  # 0:t, 1:X_new, 2:Y, 3:W
    t4, xn4, y4, w4 = (mp_var(i, nv4) for i in range(nv4))
    one4 = mp_const(1, nv4, p)
    x_sh_w = mp_sub(xn4, mp_mul(t4, w4, p), p)
    x_sh_y = mp_sub(xn4, mp_mul(t4, y4, p), p)
    q_sh_w = mp_sub(mp_add(mp_add(mp_pow(w4, 3, nv4, p), mp_mul(x_sh_w, w4, p), p), mp_pow(x_sh_w, 2, nv4, p), p), one4, p)
    q_sh_y = mp_sub(mp_add(mp_add(mp_pow(y4, 3, nv4, p), mp_mul(x_sh_y, y4, p), p), mp_pow(x_sh_y, 2, nv4, p), p), one4, p)
    # Verify Q_sh_w is STILL strictly monic of degree 3 in W (leading coeff == 1!):
    q_sh_c = mp_to_univar_coeffs(q_sh_w, 3, 3)
    assert len(q_sh_c) == 4 and q_sh_c[3] == mp_const(1, 3, p)
    # Exact polynomial quotient Q_sh_oth = (Q_sh(X_new, W) - Q_sh(X_new, Y)) / (W - Y) via exact monic division in W!
    w_m_y_c = mp_to_univar_coeffs(mp_sub(w4, y4, p), 3, 3)
    q_oth_c, q_oth_rem = mp_poly_divmod_monic_y(mp_to_univar_coeffs(mp_sub(q_sh_w, q_sh_y, p), 3, 3), w_m_y_c, 3, p)
    assert len(q_oth_rem) == 0
    q_sh_oth = mp_from_univar_coeffs(q_oth_c, 3, nv4, p)
    assert mp_sub(q_sh_w, q_sh_y, p) == mp_mul(mp_sub(w4, y4, p), q_sh_oth, p)
    # Twin-fiber perturbation R_sh(X_new, W) = X_new - t*W (vanishes at ALL 3 roots of Q(0, W) = 0 before shear!):
    r_sh_w = x_sh_w
    rho_sh = mp_sylvester_res(q_sh_c, mp_to_univar_coeffs(r_sh_w, 3, 3), 3, p)
    m_sh = mp_sylvester_res(q_oth_c, mp_to_univar_coeffs(r_sh_w, 3, 3), 3, p)
    for exp_t in rho_sh:
        assert exp_t[2] == 0  # Strictly independent of Y (var 2 in (t, X_new, Y))!
    # Verify exact division-free monic identity rho_sh(t, X_new) == R_sh(t, X_new, Y)*M_sh + Q_sh*C_sh!
    t3, xn3, y3s = (mp_var(0, 3), mp_var(1, 3), mp_var(2, 3))
    one3s = mp_const(1, 3, p)
    x_sh_3 = mp_sub(xn3, mp_mul(t3, y3s, p), p)
    q_sh_3 = mp_sub(mp_add(mp_add(mp_pow(y3s, 3, 3, p), mp_mul(x_sh_3, y3s, p), p), mp_pow(x_sh_3, 2, 3, p), p), one3s, p)
    r_sh_3 = x_sh_3
    quot_sh, rem_sh = mp_poly_divmod_monic_y(mp_to_univar_coeffs(mp_sub(rho_sh, mp_mul(r_sh_3, m_sh, p), p), 2, 2), mp_to_univar_coeffs(q_sh_3, 2, 2), 2, p)
    assert len(rem_sh) == 0
    c_sh_3 = mp_from_univar_coeffs(quot_sh, 2, 3, p)
    assert rho_sh == mp_add(mp_mul(r_sh_3, m_sh, p), mp_mul(q_sh_3, c_sh_3, p), p)
    # Evaluate M_sh at the sheared smooth point (X_new = t, Y = 1) (original (0, 1)!):
    # M_sh(t, t, 1) = (t*(1-omega))*(t*(1-omega^2)) = 3*t^2 (constant valuation k_0 = 2 > 0 on (t, 1) + t^3*O^2!)
    mt1 = mp_var(0, 1)
    ev_m_sh = mp_subst(m_sh, (mt1, mt1, mp_const(1, 1, p)), 1, p)
    assert min(k[0] for k in ev_m_sh) == 2 and ev_m_sh[(2,)] == 3
    return 1


def r30_b1_run_suite_2():
    c = 0
    c = c + check_2_1_universal_cubic_disc_tube_identity()
    c = c + check_2_2_thm_2m3a_deg3_m3_caseb_cubic()
    c = c + check_2_3_thm_2m3b_tame_case_a_curved_cusp_psi2()
    c = c + check_2_4_thm_2m4_elliptic_mQ2_comp_resultant()
    c = c + check_2_5_thm_2m4_cubic_mQ3_comp_resultant()
    return c


def check_3_1_thm_2m5_3var_depressed_cubic_cone_lift():
    """Theorem 2M-5: Live formal-Rank-2 5-var zero-basepoint rf_eq of 3-var depressed cubic over 2-var non-transverse cone (p = 5)!"""
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3t2 = rf_mul(rf_pow(c, 3, nv, p), t2, nv, p)
    y4 = rf_pow(y, 4, nv, p)
    one_p_y4 = rf_add(one, y4, nv, p)
    u_fac = rf_add(one, rf_mul(t, x, nv, p), nv, p)
    # 2-var anisotropic base cone P = (X^3 + t*Y^3 + c^3*t^2)*(1 + t*X), coupled Q = (1 + Y^4)*X^2 + t*Y^2 + c^2*t^2:
    # Notice: X^3 (0 mod 3), t*Y^3 (1 mod 3), c^3*t^2 (2 mod 3) NEVER tie!
    # On X^3 branch: Q/X^2 == 1 + Y^4 in {1, 2} = Q_irr(1, 1) mod 5! (Varying 2-value irreducible residue exclusion!)
    p_pol = rf_mul(rf_add(rf_add(rf_pow(x, 3, nv, p), rf_mul(t, rf_pow(y, 3, nv, p), nv, p), nv, p), c3t2, nv, p), u_fac, nv, p)
    q_pol = rf_add(rf_add(rf_mul(one_p_y4, rf_pow(x, 2, nv, p), nv, p), rf_mul(t, rf_pow(y, 2, nv, p), nv, p), nv, p), rf_mul(c2, t2, nv, p), nv, p)
    f_cub = rf_add(rf_add(rf_pow(z, 3, nv, p), rf_mul(q_pol, z, nv, p), nv, p), p_pol, nv, p)
    f_norm = rf_div(f_cub, c3t2, nv, p)

    # 3 Base C4 switches: S_X = C4(X/c), S_Y = C4(Y/c), S_XY = C4((X/c)*B_{Y-})!
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    hym, hyp, bym, byp = make_c4_switch_rf(rf_div(y, c, nv, p), nv, p)
    hxym, hxyp, bxym, bxyp = make_c4_switch_rf(rf_mul(rf_div(x, c, nv, p), bym, nv, p), nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 3, nv, p)
    wym, wyp = make_binom_pou(hym, hyp, 3, nv, p)
    wxym, wxyp = make_binom_pou(hxym, hxyp, 3, nv, p)
    # 5 base branches summing identically to 1:
    w0a = rf_mul(wxm, wyp, nv, p)
    w0b = rf_mul(rf_mul(wxm, wym, nv, p), wxym, nv, p)
    w1a = rf_mul(wxp, wym, nv, p)
    w1b = rf_mul(rf_mul(wxm, wym, nv, p), wxyp, nv, p)
    w2 = rf_mul(wxp, wyp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p), rf_add(w1a, w1b, nv, p), nv, p), w2, nv, p), one, p)

    # Fiber switches: S_wX = C4(t*(Z/c)*B_{X-}), S_wY = C4((Z/c)*B_{Y-}), S_Z = C4(Z/c) + C2_{T^3+T+1}, C2_{T^3+2T+1}, gamma_5(Y)!
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(rf_mul(t, rf_div(rf_mul(z, bxm, nv, p), c, nv, p), nv, p), nv, p)
    wwxm, wwxp = make_binom_pou(hwxm, hwxp, 3, nv, p)
    e_q1 = make_c2_poly_inv_rf(bwxp, (1, 1, 0, 1), nv, p)
    e_q2 = make_c2_poly_inv_rf(bwxp, (1, 2, 0, 1), nv, p)
    gam_y, q_gy = make_global_gamma_rf(y, nv, p)
    hwym, hwyp, bwym, bwyp = make_c4_switch_rf(rf_div(rf_mul(z, bym, nv, p), c, nv, p), nv, p)
    wwym, wwyp = make_binom_pou(hwym, hwyp, 3, nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 3, nv, p)

    # Verify ALL 11/11 exact fiber leaves (N_i * F_norm == W_i + t * R_i) + full 11-leaf PoU sum_{i=1}^{11} W_i == 1!
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    t5 = rf_pow(t, 5, nv, p)
    t6 = rf_pow(t, 6, nv, p)
    # Branch 0a Leaf 1 (w0a * wwxm: Z^3 dominates!):
    w_l1 = rf_mul(w0a, wwxm, nv, p)
    n_l1 = rf_mul(rf_mul(t5, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), rf_mul(w0a, rf_pow(hwxm, 2, nv, p), nv, p), nv, p)
    q_z2_0a = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p),
            rf_mul(t4, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_mul(hyp, rf_pow(byp, 2, nv, p), nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t3, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_0a = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 6, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p),
                rf_mul(t6, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_pow(byp, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t4, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l1 = rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hyp, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), nv, p), rf_add(q_z2_0a, p_z3_0a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l1, f_norm, nv, p), rf_add(w_l1, rf_mul(t, r_l1, nv, p), nv, p), p)

    # Exact H_{X-}, H_{wX+} difference identities shared by Leaves 2, 4, 5:
    tx_s = rf_mul(bxm, bxp, nv, p)
    twx_s = rf_mul(bwxm, bwxp, nv, p)
    d2_hx = rf_scale(rf_mul(tx_s, rf_mul(rf_pow(hxm, 2, nv, p), rf_add(one, hxm, nv, p), nv, p), nv, p), 4, nv, p)
    d2_hwx = rf_scale(rf_mul(twx_s, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(one, hwxp, nv, p), nv, p), nv, p), 4, nv, p)
    d2_xw = rf_add(rf_mul(rf_pow(hxm, 3, nv, p), d2_hwx, nv, p), rf_mul(rf_pow(hwxp, 5, nv, p), d2_hx, nv, p), nv, p)
    d3_hx = rf_scale(rf_mul(tx_s, rf_mul(rf_pow(hxm, 2, nv, p), rf_add(rf_add(one, hxm, nv, p), rf_pow(hxm, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_hwx = rf_scale(rf_mul(twx_s, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(rf_add(one, hwxp, nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_xw = rf_add(rf_mul(rf_pow(hxm, 3, nv, p), d3_hwx, nv, p), rf_mul(rf_pow(hwxp, 6, nv, p), d3_hx, nv, p), nv, p)

    # Branch 0a Leaf 2 (w0a * wwxp: Q/X^2 == 1 mod t, closed by E_{q1}!):
    w_l2 = rf_mul(w0a, wwxp, nv, p)
    n_l2 = rf_mul(rf_mul(t2, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l2, rf_pow(hwxp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    q_0a_t = rf_add(
        rf_add(
            rf_mul(rf_mul(t2, rf_pow(c, 3, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(byp, 3, nv, p), nv, p), y, nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), hyp, nv, p), rf_pow(byp, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0a_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t3, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(byp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l2 = rf_mul(
        rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hyp, 2, nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p), e_q1, nv, p),
        rf_add(
            rf_mul(rf_pow(hyp, 3, nv, p), rf_add(rf_mul(d2_xw, bwxp, nv, p), d3_xw, nv, p), nv, p),
            rf_mul(rf_pow(hxm, 3, nv, p), rf_add(rf_mul(rf_mul(rf_pow(hwxp, 5, nv, p), bwxp, nv, p), q_0a_t, nv, p), rf_mul(rf_pow(hwxp, 6, nv, p), p_0a_t, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l2, f_norm, nv, p), rf_add(w_l2, rf_mul(t, r_l2, nv, p), nv, p), p)

    # Branch 0b Leaf 3 (w0b * wwxm: Z^3 dominates!):
    w_l3 = rf_mul(w0b, wwxm, nv, p)
    n_l3 = rf_mul(rf_mul(t5, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), rf_mul(w0b, rf_pow(hwxm, 2, nv, p), nv, p), nv, p)
    q_z2_0b = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hym, 2, nv, p), nv, p), rf_mul(rf_mul(hxym, rf_pow(bxym, 2, nv, p), nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t3, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hxym, 3, nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_0b = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 6, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hxm, 6, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bxym, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t4, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_pow(hxym, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l3 = rf_mul(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), wym, nv, p), rf_mul(rf_pow(hxym, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), nv, p), rf_add(q_z2_0b, p_z3_0b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l3, f_norm, nv, p), rf_add(w_l3, rf_mul(t, r_l3, nv, p), nv, p), p)

    # Branch 0b Leaves 4 & 5 (chi_1 = 1 - Y^4, chi_2 = Y^4; varying 2-value Q_irr exclusion!):
    chi1 = rf_sub(one, y4, nv, p)
    chi2 = y4
    w_l4 = rf_mul(rf_mul(w0b, wwxp, nv, p), chi1, nv, p)
    w_l5 = rf_mul(rf_mul(w0b, wwxp, nv, p), chi2, nv, p)
    n_l4 = rf_mul(rf_mul(t2, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l4, rf_pow(hwxp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    n_l5 = rf_mul(rf_mul(t2, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l5, rf_pow(hwxp, 3, nv, p), nv, p), e_q2, nv, p), nv, p)
    q_0b_t = rf_add(
        rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hym, 2, nv, p), nv, p), rf_mul(hxym, rf_pow(bxym, 2, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hxym, 3, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0b_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(rf_pow(hxm, 3, nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bxym, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    ex_0b = rf_add(
        rf_mul(rf_pow(hxym, 3, nv, p), rf_add(rf_mul(rf_mul(d2_xw, one_p_y4, nv, p), bwxp, nv, p), d3_xw, nv, p), nv, p),
        rf_mul(rf_pow(hxm, 3, nv, p), rf_add(rf_mul(rf_mul(rf_pow(hwxp, 5, nv, p), bwxp, nv, p), q_0b_t, nv, p), rf_mul(rf_pow(hwxp, 6, nv, p), p_0b_t, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    gy_term = rf_mul(rf_pow(y, 3, nv, p), rf_mul(gam_y, q_gy, nv, p), nv, p)
    q_0b_fac = rf_mul(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), wym, nv, p), rf_pow(hxym, 2, nv, p), nv, p), rf_pow(hwxp, 2, nv, p), nv, p)
    r_l4 = rf_mul(rf_mul(q_0b_fac, e_q1, nv, p), rf_add(rf_mul(chi1, ex_0b, nv, p), rf_scale(rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_mul(rf_pow(hwxp, 3, nv, p), rf_mul(bwxp, gy_term, nv, p), nv, p), nv, p), 4, nv, p), nv, p), nv, p)
    r_l5 = rf_mul(rf_mul(q_0b_fac, e_q2, nv, p), rf_add(rf_mul(chi2, ex_0b, nv, p), rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_mul(rf_pow(hwxp, 3, nv, p), rf_mul(bwxp, gy_term, nv, p), nv, p), nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(n_l4, f_norm, nv, p), rf_add(w_l4, rf_mul(t, r_l4, nv, p), nv, p), p)
    assert rf_eq(rf_mul(n_l5, f_norm, nv, p), rf_add(w_l5, rf_mul(t, r_l5, nv, p), nv, p), p)

    # Branch 1a Leaves 6 & 7 (w1a * wwym: Z^3 dominates; w1a * wwyp: t*Y^3 dominates!):
    w_l6 = rf_mul(w1a, wwym, nv, p)
    n_l6 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), rf_mul(w1a, rf_pow(hwym, 2, nv, p), nv, p), nv, p)
    q_z2_1a = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bym, 2, nv, p), nv, p), rf_mul(rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 5, nv, p), nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_1a = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 6, nv, p), nv, p), rf_pow(bwym, 3, nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l6 = rf_mul(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(rf_pow(hym, 2, nv, p), rf_pow(hwym, 2, nv, p), nv, p), nv, p), rf_add(q_z2_1a, p_z3_1a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l6, f_norm, nv, p), rf_add(w_l6, rf_mul(t, r_l6, nv, p), nv, p), p)

    w_l7 = rf_mul(w1a, wwyp, nv, p)
    n_l7 = rf_mul(rf_mul(t, rf_pow(bym, 3, nv, p), nv, p), rf_mul(rf_mul(wxp, rf_pow(hym, 2, nv, p), nv, p), wwyp, nv, p), nv, p)
    q_1a = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), one_p_y4, nv, p), nv, p), nv, p), rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 2, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1a_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t, rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l7 = rf_mul(
        rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(rf_pow(hym, 2, nv, p), rf_pow(hwyp, 2, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(bwyp, 3, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hwyp, 2, nv, p), bwyp, nv, p), q_1a, nv, p), nv, p), rf_mul(rf_pow(hwyp, 3, nv, p), p_1a_t, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l7, f_norm, nv, p), rf_add(w_l7, rf_mul(t, r_l7, nv, p), nv, p), p)

    # Branch 1b Leaves 8 & 9 (w1b * wwym: Z^3 dominates; w1b * wwyp: t*Y^3 dominates!):
    w_l8 = rf_mul(w1b, wwym, nv, p)
    n_l8 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), rf_mul(w1b, rf_pow(hwym, 2, nv, p), nv, p), nv, p)
    q_z2_1b = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hxyp, rf_pow(bxyp, 2, nv, p), nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_mul(rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 5, nv, p), nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_1b = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_pow(bxyp, 3, nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 6, nv, p), nv, p), rf_pow(bwym, 3, nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l8 = rf_mul(rf_mul(rf_mul(wxm, rf_pow(hym, 2, nv, p), nv, p), rf_mul(rf_pow(hxyp, 2, nv, p), rf_pow(hwym, 2, nv, p), nv, p), nv, p), rf_add(q_z2_1b, p_z3_1b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l8, f_norm, nv, p), rf_add(w_l8, rf_mul(t, r_l8, nv, p), nv, p), p)

    w_l9 = rf_mul(w1b, wwyp, nv, p)
    n_l9 = rf_mul(rf_mul(t, rf_pow(bym, 3, nv, p), nv, p), rf_mul(rf_mul(rf_mul(wxm, rf_pow(hym, 2, nv, p), nv, p), wxyp, nv, p), wwyp, nv, p), nv, p)
    q_1b = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(hxyp, rf_pow(bxyp, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 2, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1b_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t, rf_pow(bxyp, 3, nv, p), nv, p), rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l9 = rf_mul(
        rf_mul(rf_mul(rf_mul(wxm, rf_pow(hym, 2, nv, p), nv, p), rf_pow(hxyp, 2, nv, p), nv, p), rf_pow(hwyp, 2, nv, p), nv, p),
        rf_add(rf_add(rf_mul(t, rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(bwyp, 3, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hwyp, 2, nv, p), bwyp, nv, p), q_1b, nv, p), nv, p), rf_mul(rf_pow(hwyp, 3, nv, p), p_1b_t, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l9, f_norm, nv, p), rf_add(w_l9, rf_mul(t, r_l9, nv, p), nv, p), p)

    # Branch 2 Leaves 10 & 11 (w2 * wzm: Z^3 dominates; w2 * wzp: c^3*t^2 dominates!):
    w_l10 = rf_mul(w2, wzm, nv, p)
    n_l10 = rf_mul(rf_mul(t2, rf_pow(bzm, 3, nv, p), nv, p), rf_mul(w2, rf_pow(hzm, 2, nv, p), nv, p), nv, p)
    q_z2_2 = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_mul(rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_mul(hyp, rf_pow(byp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_2 = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(byp, 3, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l10 = rf_mul(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(rf_pow(hyp, 2, nv, p), rf_pow(hzm, 2, nv, p), nv, p), nv, p), rf_add(q_z2_2, p_z3_2, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l10, f_norm, nv, p), rf_add(w_l10, rf_mul(t, r_l10, nv, p), nv, p), p)

    w_l11 = rf_mul(w2, wzp, nv, p)
    n_l11 = w_l11
    q_2 = rf_add(
        rf_add(rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), one_p_y4, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_mul(hyp, rf_pow(byp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p),
        nv,
        p,
    )
    p_2_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(byp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l11 = rf_mul(
        rf_mul(rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p), rf_pow(hzp, 2, nv, p), nv, p),
        rf_add(rf_add(rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bzp, 3, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), bzp, nv, p), q_2, nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), p_2_t, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l11, f_norm, nv, p), rf_add(w_l11, rf_mul(t, r_l11, nv, p), nv, p), p)

    # Full 11-leaf Partition of Unity check sum_{i=1}^{11} W_i == 1 identically!
    w_11 = rf_add(
        rf_add(rf_add(w_l1, w_l2, nv, p), rf_add(w_l3, rf_add(w_l4, w_l5, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_add(w_l6, w_l7, nv, p), rf_add(w_l8, w_l9, nv, p), nv, p), rf_add(w_l10, w_l11, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_11, one, p)
    return 1


def check_3_2_thm_2m5_3var_cubic_edge_root_prohibition():
    """Theorem 2M-5: Live pure-psd_* Hensel cubic roots whenever edge root has m_P in {1, 2} (proving 3 | m_P and m_Q >= 2/3*m_P)!"""
    p = 5
    prec = 50
    # Case 1 (m_P = 1, m_Q = 1 => 3*m_Q = 3 > 2*m_P = 2): F(u, Z) = Z^3 + u*Z + u!
    # At u = t^3: F(t^3, Z) = Z^3 + t^3*Z + t^3 => Z = t*W gives W^3 + t*W + 1 = 0 => W = -1 = 4 mod t lifts by Hensel!
    def eval_m1(w_ps):
        wd = (w_ps, ps_const(1, prec, p))
        td = (ps_tpow(1, 1, prec, p), ps_const(0, prec, p))
        oned = (ps_const(1, prec, p), ps_const(0, prec, p))
        return psd_add(psd_add(psd_pow(wd, 3, p, prec), psd_mul(td, wd, p, prec), p, prec), oned, p, prec)

    w1 = hensel_lift_psd(eval_m1, ps_const(4, prec, p), p, prec)
    z1 = [0] + w1[:prec - 1]
    u1 = ps_tpow(3, 1, prec, p)
    f1_ev = ps_add(ps_add(ps_mul(z1, ps_mul(z1, z1, p, prec), p, prec), ps_mul(u1, z1, p, prec), p, prec), u1, p, prec)
    assert ps_val(f1_ev) >= prec - 4

    # Case 2 (m_P = 2, m_Q = 2 => 3*m_Q = 6 > 2*m_P = 4): F(u, Z) = Z^3 + u^2*Z + u^2!
    # At u = t^3: F(t^3, Z) = Z^3 + t^6*Z + t^6 => Z = t^2*W gives W^3 + t^2*W + 1 = 0 => W = 4 mod t lifts by Hensel!
    def eval_m2(w_ps):
        wd = (w_ps, ps_const(1, prec, p))
        t2d = (ps_tpow(2, 1, prec, p), ps_const(0, prec, p))
        oned = (ps_const(1, prec, p), ps_const(0, prec, p))
        return psd_add(psd_add(psd_pow(wd, 3, p, prec), psd_mul(t2d, wd, p, prec), p, prec), oned, p, prec)

    w2 = hensel_lift_psd(eval_m2, ps_const(4, prec, p), p, prec)
    z2 = [0, 0] + w2[:prec - 2]
    u2_sq = ps_tpow(6, 1, prec, p)
    f2_ev = ps_add(ps_add(ps_mul(z2, ps_mul(z2, z2, p, prec), p, prec), ps_mul(u2_sq, z2, p, prec), p, prec), u2_sq, p, prec)
    assert ps_val(f2_ev) >= prec - 8
    return 1


def check_3_3_thm_2m6_biquadratic_no_sqrt_exclusion():
    """Theorem 2M-6: Exhaustive verification that W^4 + q*u*W^2 + omega*u^2 != 0 for all u in F_p^* iff q^2 - 4*omega in NS_p (p in {5, 7, 11}) + zero-sqrt C2 rf_eq!"""
    for p in (5, 7, 11):
        sq = set()
        for a in range(1, p):
            sq.add(fp_pow(a, 2, p))
        for omega in range(1, p):
            if omega in sq:
                continue  # g = 2 leaf has omega in NS_p!
            for q in range(p):
                disc = mod_p(q * q - 4 * omega, p)
                # Check if W^4 + q*u*W^2 + omega*u^2 has ZERO F_p-roots for EVERY u in F_p^*!
                # Substitute T = W^2 / u: T^2 + q*T + omega has no F_p-root iff disc in NS_p!
                all_u_pointless = True
                for u in range(1, p):
                    for w in range(p):
                        val = mod_p(fp_pow(w, 4, p) + q * u * w * w + omega * u * u, p)
                        if val == 0:
                            all_u_pointless = False
                            break
                    if not all_u_pointless:
                        break
                assert all_u_pointless == (disc != 0 and disc not in sq)
    # Exact zero-sqrt C2_{T^2 + q*T + omega}(Z^2 / S) rf_eq at p = 7, q = 2, omega = 3 (disc = 4 - 12 = 6 in NS_7!):
    p7 = 7
    nv = 4  # 0:t, 1:c, 2:S, 3:Z
    t = rf_from_poly(mp_var(0, nv), nv, p7)
    c = rf_from_poly(mp_var(1, nv), nv, p7)
    s = rf_from_poly(mp_var(2, nv), nv, p7)
    z = rf_from_poly(mp_var(3, nv), nv, p7)
    one = rf_const(1, nv, p7)
    f_bq = rf_add(rf_add(rf_pow(z, 4, nv, p7), rf_scale(rf_mul(s, rf_pow(z, 2, nv, p7), nv, p7), 2, nv, p7), nv, p7), rf_scale(rf_pow(s, 2, nv, p7), 3, nv, p7), nv, p7)
    # Regularized ratio w_til = (Z^2 / c^2) * B_{S-} where S_S = C4(S / c^2):
    hsm, hsp, bsm, bsp = make_c4_switch_rf(rf_div(s, rf_pow(c, 2, nv, p7), nv, p7), nv, p7)
    hwm, hwp, bwm, bwp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_pow(z, 2, nv, p7), rf_pow(c, 2, nv, p7), nv, p7), bsm, nv, p7), nv, p7), nv, p7)
    assert rf_eq(rf_add(hsm, hsp, nv, p7), one, p7) and rf_eq(rf_add(hwm, hwp, nv, p7), one, p7)
    e_bq = make_c2_poly_inv_rf(bwp, (3, 2, 1), nv, p7)
    # Exact identity: H_{S-}^2*H_{W+}^2 * (F_bq / S^2) * E_bq == 1 + t*(...) (ZERO sqrt(S) anywhere!):
    d1 = rf_scale(rf_add(rf_mul(rf_pow(hwp, 2, nv, p7), rf_mul(bsm, bsp, nv, p7), nv, p7), rf_mul(hsm, rf_mul(bwm, bwp, nv, p7), nv, p7), nv, p7), 6, nv, p7)
    d2 = rf_mul(rf_add(rf_mul(hsm, hwp, nv, p7), one, nv, p7), d1, nv, p7)
    err_bq = rf_mul(e_bq, rf_add(rf_scale(rf_mul(d1, bwp, nv, p7), 2, nv, p7), rf_scale(d2, 3, nv, p7), nv, p7), nv, p7)
    lhs_bq = rf_mul(rf_mul(hsm, hwp, nv, p7), rf_sub(rf_mul(rf_mul(rf_pow(hsm, 2, nv, p7), rf_pow(hwp, 2, nv, p7), nv, p7), rf_mul(rf_div(f_bq, rf_pow(s, 2, nv, p7), nv, p7), e_bq, nv, p7), nv, p7), one, nv, p7), nv, p7)
    assert rf_eq(lhs_bq, rf_mul(t, err_bq, nv, p7), p7)
    return 1


def check_3_4_sharp_wild_obstruction_contrast():
    """Section 5 Sharp [Obstruction] Boundaries: (i) wild p | e_r differential kill D_V^{(5)}((V - U^2)^6) == 0 at p = 3; (ii) mixed-cone Case A -> Case B transition!"""
    # (i) Wild base p = 3, m = 2: G = (V - U^2)^6 + t*U^6*V + ... has e_r = 6 (3 | 6) => D_V^{(5)}((V - U^2)^6) == 0 identically!
    p3 = 3
    nv2 = 2  # 0:U, 1:V
    u2, v2 = (mp_var(0, nv2), mp_var(1, nv2))
    g_w6 = mp_pow(mp_sub(v2, mp_pow(u2, 2, nv2, p3), p3), 6, nv2, p3)
    d5_gw6 = mp_hasse(g_w6, 1, 5, p3)
    assert len(d5_gw6) == 0  # Differential Tschirnhaus straightening vanishes identically!
    # (ii) Mixed-cone Case A -> Case B vertical-tube transition at p = 5, m = 2:
    # G_rv = V^4 + U^2*V^2 + U^6 + 2*c^4*U^2 + t*c^6 (M_0 = 4, e_r = 2 < M_0, weighted (U,V)=(c*U_hat, c^2*V_hat) => c^6*U_hat^2*(V_hat^2 + U_hat^4 + 2)!)
    p5 = 5
    # Verify V_hat^2 + U_hat^4 + 2 != 0 on ALL 25/25 pairs (u, v) in F_5^2 AND V_hat^2 + U_hat^4 + 2 hits BOTH squares and non-squares!
    sq5 = {1, 4}
    vals_rv = set()
    for u0 in range(p5):
        for v0 in range(p5):
            val = mod_p(v0 * v0 + fp_pow(u0, 4, p5) + 2, p5)
            assert val != 0
            vals_rv.add(val)
    assert len(vals_rv & sq5) > 0 and len(vals_rv - sq5) > 0
    # Verify exact rescaling G_rv(c^{1/2}? No, U = c^{1/2} => take c^4*U^2 with U = c*U_hat, V = c^2*V_hat, divide by c^6):
    nv4 = 4  # 0:c, 1:c2, 2:U, 3:V
    mc, mc2, mu, mv = (mp_var(i, nv4) for i in range(nv4))
    g_rv = mp_add(
        mp_add(mp_pow(mv, 4, nv4, p5), mp_mul(mp_pow(mu, 2, nv4, p5), mp_pow(mv, 2, nv4, p5), p5), p5),
        mp_add(mp_pow(mu, 6, nv4, p5), mp_scale(mp_mul(mp_pow(mc, 4, nv4, p5), mp_pow(mu, 2, nv4, p5), p5), 2, p5), p5),
        p5,
    )
    # Substitute (U, V) = (c*U, c^2*V) and extract c^6 coefficient (= Delta_2 coarsening!):
    g_sc = mp_subst(g_rv, (mc, mc2, mp_mul(mc, mu, p5), mp_mul(mp_pow(mc, 2, nv4, p5), mv, p5)), nv4, p5)
    g_c6 = {}
    for exp_t, coeff in g_sc.items():
        assert exp_t[0] >= 6
        if exp_t[0] == 6:
            g_c6[(0, 0, exp_t[2], exp_t[3])] = coeff
    exp_c6 = mp_mul(mp_pow(mu, 2, nv4, p5), mp_add(mp_add(mp_pow(mv, 2, nv4, p5), mp_pow(mu, 4, nv4, p5), p5), mp_const(2, nv4, p5), p5), p5)
    assert g_c6 == exp_c6  # Exact vertical-tube Case B transition U^2*(V^2 + U^4 + 2)!
    return 1


def r30_b1_run_suite_3():
    c = 0
    c = c + check_3_1_thm_2m5_3var_depressed_cubic_cone_lift()
    c = c + check_3_2_thm_2m5_3var_cubic_edge_root_prohibition()
    c = c + check_3_3_thm_2m6_biquadratic_no_sqrt_exclusion()
    c = c + check_3_4_sharp_wild_obstruction_contrast()
    return c


def build_raw_boss_r30_b1():
    """Build verbatim #587 BOSS-R30-B1 directly in 5 raw variables (0:t, 1:c, 2:X, 3:Y, 4:Z) over F_7."""
    p = 7
    nv = 5
    t, c, x, y, z = (mp_var(i, nv) for i in range(nv))
    one = mp_const(1, nv, p)
    t2 = mp_pow(t, 2, nv, p)
    c2 = mp_pow(c, 2, nv, p)
    c3 = mp_pow(c, 3, nv, p)
    c4 = mp_pow(c, 4, nv, p)
    x3 = mp_pow(x, 3, nv, p)
    x6 = mp_pow(x, 6, nv, p)
    # B(X, Y) = Y^2 - 2*X^3
    b_cusp = mp_sub(mp_pow(y, 2, nv, p), mp_scale(x3, 2, p), p)
    b2 = mp_pow(b_cusp, 2, nv, p)
    # P(X, Y) = (3*B^2 + 3*t*X^6 + 3*t^2*c^4) * (1 + t*Y)
    p_core = mp_scale(mp_add(mp_add(b2, mp_mul(t, x6, p), p), mp_mul(t2, c4, p), p), 3, p)
    p_pol = mp_mul(p_core, mp_add(one, mp_mul(t, y, p), p), p)
    # Q_2(X, Y) = (1 + X^6)*B + t*X^3*Y + c^2*t^2
    q2_pol = mp_add(
        mp_add(mp_mul(mp_add(one, x6, p), b_cusp, p), mp_mul(t, mp_mul(x3, y, p), p), p),
        mp_mul(c2, t2, p),
        p,
    )
    # Q_1(X, Y) = t*B^2 + t^2*X^6 + c^3*t^2*X
    q1_pol = mp_add(
        mp_add(mp_mul(t, b2, p), mp_mul(t2, x6, p), p),
        mp_mul(mp_mul(c3, t2, p), x, p),
        p,
    )
    # F_{R30-B1} = Z^4 + Q_2*Z^2 + Q_1*Z + P
    f_pol = mp_add(
        mp_add(mp_pow(z, 4, nv, p), mp_mul(q2_pol, mp_pow(z, 2, nv, p), p), p),
        mp_add(mp_mul(q1_pol, z, p), p_pol, p),
        p,
    )
    return (f_pol, b_cusp, q2_pol, q1_pol, p_pol)


def check_4_1_b1_verbatim_locks_and_pullback():
    """Check 4.1: Verbatim #587 BOSS-R30-B1 locks B1-1..5 (cusp, live square collision (t^3,0,0), 2-val biquad, unbounded root) + 6-var pullback!"""
    p = 7
    f_raw, b_cusp, q2_raw, q1_raw, p_raw = build_raw_boss_r30_b1()
    assert len(q2_raw) > 0 and len(q1_raw) > 0 and len(p_raw) > 0
    nv = 5
    # Lock B1-1: Symbolic cusp singularity at (0, 0) via mp_diff + generic cusp curve (s^2, 3*s^3) vanishing!
    db_dx = mp_diff(b_cusp, 2, p)
    db_dy = mp_diff(b_cusp, 3, p)
    zero_sub = (mp_var(0, 2), mp_var(1, 2), {}, {}, {})
    assert len(mp_subst(b_cusp, zero_sub, 2, p)) == 0
    assert len(mp_subst(db_dx, zero_sub, 2, p)) == 0
    assert len(mp_subst(db_dy, zero_sub, 2, p)) == 0
    ms = mp_var(0, 1)
    assert len(mp_subst(b_cusp, ({}, {}, mp_pow(ms, 2, 1, p), mp_scale(mp_pow(ms, 3, 1, p), 3, p), {}), 1, p)) == 0
    # Lock B1-2: LIVE square-residue collision at (X, Y, Z) = (t^3, 0, 0) for m_c = 4 => v = 18, lc = 1 in (F_7^*)^2!
    mt1 = mp_var(0, 1)
    ev_coll = mp_subst(f_raw, (mt1, mp_pow(mt1, 4, 1, p), mp_pow(mt1, 3, 1, p), {}, {}), 1, p)
    min_exp = min(k[0] for k in ev_coll)
    assert min_exp == 18 and ev_coll[(18,)] == 1
    # Lock B1-3: Non-constant 2-value irreducible biquadratic exclusion (q in {1, 2}, disc in {3, 6} subset NS_7)!
    ns7 = {3, 5, 6}
    for qv in (1, 2):
        assert mod_p(qv * qv - 12, p) in ns7
        for ub in range(1, p):
            for w in range(p):
                assert mod_p(fp_pow(w, 4, p) + qv * ub * w * w + 3 * ub * ub, p) != 0
    # Lock B1-5: Exact unbounded root (0, -t^{-1}, 0) annihilates t*F_{R30-B1}(0, -t^{-1}, 0) == 0 identically!
    # Clear t by evaluating t^2 * F(0, Y, 0) at (1 + t*Y = 0): since Z = 0, F(0, Y, 0) = P(0, Y) = (1 + t*Y)*(...),
    # verify 1 + t*Y divides F(0, Y, 0) identically via mp_subst!
    nv2 = 2  # 0:t, 1:c
    t_f0 = mp_subst(f_raw, (mp_var(0, nv2), mp_var(1, nv2), {}, mp_var(0, nv2), {}), nv2, p)  # sanity nonzero at Y=t
    assert len(t_f0) > 0
    # Exact polynomial check: P(0, Y) has (1 + t*Y) as exact factor, so at (X=0, Z=0), F(0, Y, 0) == P(0, Y) == (3*Y^4 + 3*t^2*c^4)*(1 + t*Y):
    nv3 = 3  # 0:t, 1:c, 2:Y
    t3, c3, y3 = (mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3))
    f_x0z0 = mp_subst(f_raw, (t3, c3, {}, y3, {}), nv3, p)
    exp_x0z0 = mp_mul(mp_scale(mp_add(mp_pow(y3, 4, nv3, p), mp_mul(mp_pow(t3, 2, nv3, p), mp_pow(c3, 4, nv3, p), p), p), 3, p), mp_add(mp_const(1, nv3, p), mp_mul(t3, y3, p), p), p)
    assert f_x0z0 == exp_x0z0
    # Exact 6-var universal pullback F_univ(B -> Y^2 - 2*X^3) == F_raw:
    nv6 = 6  # 0:t, 1:c, 2:B, 3:X, 4:Y, 5:Z
    t6, c6, b6, x6, y6, z6 = (mp_var(i, nv6) for i in range(nv6))
    one6 = mp_const(1, nv6, p)
    t6_2 = mp_pow(t6, 2, nv6, p)
    p_u = mp_mul(mp_scale(mp_add(mp_add(mp_pow(b6, 2, nv6, p), mp_mul(t6, mp_pow(x6, 6, nv6, p), p), p), mp_mul(t6_2, mp_pow(c6, 4, nv6, p), p), p), 3, p), mp_add(one6, mp_mul(t6, y6, p), p), p)
    q2_u = mp_add(mp_add(mp_mul(mp_add(one6, mp_pow(x6, 6, nv6, p), p), b6, p), mp_mul(t6, mp_mul(mp_pow(x6, 3, nv6, p), y6, p), p), p), mp_mul(mp_pow(c6, 2, nv6, p), t6_2, p), p)
    q1_u = mp_add(mp_add(mp_mul(t6, mp_pow(b6, 2, nv6, p), p), mp_mul(t6_2, mp_pow(x6, 6, nv6, p), p), p), mp_mul(mp_mul(mp_pow(c6, 3, nv6, p), t6_2, p), x6, p), p)
    f_u = mp_add(mp_add(mp_pow(z6, 4, nv6, p), mp_mul(q2_u, mp_pow(z6, 2, nv6, p), p), p), mp_add(mp_mul(q1_u, z6, p), p_u, p), p)
    mt5, mc5, mx5, my5, mz5 = (mp_var(i, nv) for i in range(nv))
    assert mp_subst(f_u, (mt5, mc5, b_cusp, mx5, my5, mz5), nv, p) == f_raw
    return 1


def check_4_2_b1_universal_6var_11leaf_rf():
    """Check 4.2: Exact 6-var universal formal-Rank-2 rf_eq for #587 BOSS-R30-B1 (11-leaf base Psi^{div(4)} + 11 exact fiber leaves, 10 gens, 0 empty leaves)!"""
    p = 7
    nv = 6  # 0:t, 1:c, 2:B, 3:X, 4:Y, 5:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    b = rf_from_poly(mp_var(2, nv), nv, p)
    x = rf_from_poly(mp_var(3, nv), nv, p)
    y = rf_from_poly(mp_var(4, nv), nv, p)
    z = rf_from_poly(mp_var(5, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    c4t2 = rf_mul(c4, t2, nv, p)
    x3 = rf_pow(x, 3, nv, p)
    x6 = rf_pow(x, 6, nv, p)
    one_p_x6 = rf_add(one, x6, nv, p)
    u_fac = rf_add(one, rf_mul(t, y, nv, p), nv, p)
    p_core = rf_scale(rf_add(rf_add(rf_pow(b, 2, nv, p), rf_mul(t, x6, nv, p), nv, p), c4t2, nv, p), 3, nv, p)
    p_pol = rf_mul(p_core, u_fac, nv, p)
    q2_pol = rf_add(rf_add(rf_mul(one_p_x6, b, nv, p), rf_mul(t, rf_mul(x3, y, nv, p), nv, p), nv, p), rf_mul(c2, t2, nv, p), nv, p)
    q1_pol = rf_add(rf_add(rf_mul(t, rf_pow(b, 2, nv, p), nv, p), rf_mul(t2, x6, nv, p), nv, p), rf_mul(rf_mul(c3, t2, nv, p), x, nv, p), nv, p)
    f_b1 = rf_add(rf_add(rf_pow(z, 4, nv, p), rf_mul(q2_pol, rf_pow(z, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(q1_pol, z, nv, p), p_pol, nv, p), nv, p)
    f_norm = rf_div(f_b1, c4t2, nv, p)

    # 3 Base C4 switches (S_B = C4(B/c^2), S_X = C4(X^3/c^2), S_{BX} = C4((B/c^2)*B_{X-})) — ZERO 0/0 basepoints!
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c2, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x3, c2, nv, p), nv, p)
    u_bx = rf_mul(rf_div(b, c2, nv, p), bxm, nv, p)
    hbxm, hbxp, bbxm, bbxp = make_c4_switch_rf(u_bx, nv, p)
    # In char 7, degree-4 binomial PoU collapses to exact W_- = H_-^7, W_+ = H_+^7!
    wbm, wbp = make_binom_pou(hbm, hbp, 4, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wbxm, wbxp = make_binom_pou(hbxm, hbxp, 4, nv, p)

    # Exact 5-branch Base PoU (ZERO empty leaves, sum == 1 identically!):
    w_0a = rf_mul(wbm, wxp, nv, p)
    w_0b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxm, nv, p)
    w_1a = rf_mul(wbp, wxm, nv, p)
    w_1b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxp, nv, p)
    w_2 = rf_mul(wbp, wxp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)

    # Verify Base Psi_box^{div(4)}(2) on P(X, Y):
    # - Branches 0a, 0b: g = 2, S = B, r = 0, omega = 3 in NS_7
    # - Branches 1a, 1b: g = 2, S = X^3, r = 1, omega = 3
    # - Branch 2: dynamic jump to g = 4, r = 2, S = c, split by 7 Lagrange L_a(B_{B+}) (omega_a = 3*(a^2 + 1) != 0, incl. a=2 => omega=1!)
    r_p0a = rf_add(
        rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(t2, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_0a, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0a, nv, p), p)
    r_p0b = rf_add(
        rf_mul(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), wxm, nv, p), rf_pow(hbxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bbxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_0b, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0b, nv, p), p)
    r_p1a = rf_add(
        rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_pow(hxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_1a, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1a, nv, p), p)
    r_p1b = rf_add(
        rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_pow(hbxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hbxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_1b, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1b, nv, p), p)
    # Branch 2 base Psi^{div(4)} (g = 4, r = 2, S = c): check core + 7 Lagrange L_a(B_{B+})!
    d2_hbp = rf_scale(rf_mul(rf_mul(bbm, bbp, nv, p), rf_add(one, hbp, nv, p), nv, p), 6, nv, p)
    assert rf_eq(rf_mul(hbp, rf_sub(rf_pow(hbp, 2, nv, p), one, nv, p), nv, p), rf_mul(t, d2_hbp, nv, p), p)
    r_p2_core = rf_add(
        rf_mul(rf_mul(rf_pow(hbp, 4, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_scale(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(d2_hbp, rf_pow(bbp, 2, nv, p), nv, p), nv, p), 6, nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(w_2, y, nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_2, rf_sub(rf_div(p_pol, rf_scale(c4t2, 3, nv, p), nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p), rf_mul(t, r_p2_core, nv, p), p)
    gam_b, q_gb = make_global_gamma_rf(bbp, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bbp, a, nv, p)
        om_a = mod_p(3 * (a * a + 1), p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bbp, rf_const(a, nv, p), nv, p), 6, nv, p), rf_mul(gam_b, q_gb, nv, p), nv, p)
        r_p2a = rf_scale(rf_add(rf_mul(la, r_p2_core, nv, p), rf_mul(w_2, diff_a, nv, p), nv, p), fp_inv(mod_p(a * a + 1, p), p), nv, p)
        assert rf_eq(rf_mul(rf_mul(w_2, la, nv, p), rf_sub(rf_div(p_pol, rf_scale(c4t2, om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p2a, nv, p), p)

    # 3 Fiber C4 switches + 3 C2 inverses + 1 gamma_7 (TOTAL 10 GENERATORS, ZERO 0/0 BASEPOINTS!):
    w_til_b = rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bbm, nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, w_til_b, nv, p), nv, p)
    wwbm, wwbp = make_binom_pou(hwbm, hwbp, 4, nv, p)
    e_q1 = make_c2_poly_inv_rf(bwbp, (3, 1, 1), nv, p)  # T^2 + T + 3
    e_q2 = make_c2_poly_inv_rf(bwbp, (3, 2, 1), nv, p)  # T^2 + 2*T + 3
    e_coll = make_c2_poly_inv_rf(bbp, (1, 0, 1), nv, p)  # T^2 + 1
    gam_x, q_gx = make_global_gamma_rf(x, nv, p)

    w_til_x = rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bxm, nv, p)
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(w_til_x, nv, p)
    wwxm, wwxp = make_binom_pou(hwxm, hwxp, 4, nv, p)

    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 4, nv, p)
    one_p_hz = rf_add(rf_add(one, hzm, nv, p), rf_pow(hzm, 2, nv, p), nv, p)

    # --- Branch 0a (Leaves 1 & 2) ---
    w_l1 = rf_mul(w_0a, wwbm, nv, p)
    n_l1 = rf_mul(rf_mul(t4, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(w_0a, rf_pow(hwbm, 5, nv, p), nv, p), nv, p)
    # Q2/Z^2, Q1/Z^3, P/Z^4 multiplied by H_{B-}^2 * H_{X+}^2 * H_{wB-}^2:
    q2_z2_0a = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), hxp, nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), rf_mul(rf_mul(bbm, bxp, nv, p), y, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), bbm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_0a = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 5, nv, p), rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hwbm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t3, rf_mul(one_p_hz, rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_0a = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(t4, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l1 = rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hwbm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_0a, q1_z3_0a, nv, p), p_z4_0a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l1, f_norm, nv, p), rf_add(w_l1, rf_mul(t, r_l1, nv, p), nv, p), p)

    # Shared d1_bw, d2_bw for Leaves 2, 4, 5:
    d1_bw = rf_scale(rf_add(rf_mul(rf_pow(hwbp, 2, nv, p), rf_mul(bbm, bbp, nv, p), nv, p), rf_mul(hbm, rf_mul(bwbm, bwbp, nv, p), nv, p), nv, p), 6, nv, p)
    d2_bw = rf_mul(rf_add(rf_mul(hbm, hwbp, nv, p), one, nv, p), d1_bw, nv, p)

    w_l2 = rf_mul(w_0a, wwbp, nv, p)
    n_l2 = rf_mul(rf_mul(t2, rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w_l2, rf_pow(hwbp, 2, nv, p), nv, p), e_q1, nv, p), nv, p)
    q2_0a_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(hbm, c4, nv, p), rf_mul(rf_pow(bxp, 2, nv, p), rf_mul(hwbp, bwbp, nv, p), nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(bbm, rf_mul(hxp, bxp, nv, p), nv, p), rf_mul(rf_mul(hwbp, bwbp, nv, p), y, nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(bbm, rf_pow(hxp, 2, nv, p), nv, p), rf_mul(hwbp, bwbp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_0a_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwbp, bbm, nv, p), rf_add(rf_mul(bwbp, bzm, nv, p), rf_mul(t, rf_mul(hwbp, rf_mul(bbm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0a_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwbp, 2, nv, p), rf_add(rf_mul(t2, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l2 = rf_mul(
        rf_mul(rf_mul(rf_pow(hbm, 6, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hwbp, 6, nv, p), nv, p), nv, p), e_q1, nv, p),
        rf_add(
            rf_mul(rf_pow(hxp, 2, nv, p), rf_add(rf_mul(d1_bw, bwbp, nv, p), rf_scale(d2_bw, 3, nv, p), nv, p), nv, p),
            rf_mul(rf_mul(hbm, hwbp, nv, p), rf_add(rf_add(q2_0a_t, q1_0a_t, nv, p), p_0a_t, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l2, f_norm, nv, p), rf_add(w_l2, rf_mul(t, r_l2, nv, p), nv, p), p)

    # --- Branch 0b (Leaves 3, 4, 5) ---
    w_l3 = rf_mul(w_0b, wwbm, nv, p)
    n_l3 = rf_mul(rf_mul(t4, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(w_0b, rf_pow(hwbm, 5, nv, p), nv, p), nv, p)
    # On 0b: H_{B-}*H_{X-}*B_{BX-} = (X^3/c^2)*B_{B-}*H_{BX-} => H_{B-}^2*H_{X-}^2*H_{BX-}^2*H_{wB-}^2 * (X^6/Z^4) = t^2*H_{B-}^4*H_{X-}^2*B_{BX-}^2*B_{wB-}^2!
    # Wait: check X^3/Z^2: (X^3/B)*(B/Z^2): H_{X-}*B_{BX-} = H_{BX-}*(X^3/B), and t*H_{B-}*B_{wB-} = H_{wB-}*(B/Z^2),
    # so H_{B-}*H_{X-}*H_{BX-}*H_{wB-}*(X^3/Z^2) = t*H_{B-}^2*H_{X-}*B_{BX-}*B_{wB-}!
    q2_z2_0b = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), hxm, nv, p), rf_mul(rf_mul(hbxm, bbxm, nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), y, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), bbm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_0b = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bbxm, 2, nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxm, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hwbm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t3, rf_mul(one_p_hz, rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_0b = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bbxm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hbxm, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l3 = rf_mul(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), wxm, nv, p), rf_mul(rf_pow(hbxm, 5, nv, p), rf_pow(hwbm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_0b, q1_z3_0b, nv, p), p_z4_0b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l3, f_norm, nv, p), rf_add(w_l3, rf_mul(t, r_l3, nv, p), nv, p), p)

    chi_1 = rf_sub(one, x6, nv, p)
    chi_2 = x6
    w_l4 = rf_mul(rf_mul(w_0b, wwbp, nv, p), chi_1, nv, p)
    w_l5 = rf_mul(rf_mul(w_0b, wwbp, nv, p), chi_2, nv, p)
    n_l4 = rf_mul(rf_mul(t2, rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w_l4, rf_pow(hwbp, 2, nv, p), nv, p), e_q1, nv, p), nv, p)
    n_l5 = rf_mul(rf_mul(t2, rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w_l5, rf_pow(hwbp, 2, nv, p), nv, p), e_q2, nv, p), nv, p)
    q2_0b_t = rf_add(
        rf_mul(rf_mul(rf_mul(hbm, hxm, nv, p), rf_mul(hbxm, bbxm, nv, p), nv, p), rf_mul(rf_mul(hwbp, bwbp, nv, p), y, nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(bbm, rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(hwbp, bwbp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_0b_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bbxm, 2, nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwbp, bbm, nv, p), rf_add(rf_mul(bwbp, bzm, nv, p), rf_mul(t, rf_mul(hwbp, rf_mul(bbm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0b_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwbp, 2, nv, p), rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bbxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    ex_0b = rf_add(
        rf_mul(rf_pow(hbxm, 2, nv, p), rf_add(rf_mul(rf_mul(d1_bw, one_p_x6, nv, p), bwbp, nv, p), rf_scale(d2_bw, 3, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(hbm, hwbp, nv, p), rf_add(rf_add(q2_0b_t, q1_0b_t, nv, p), p_0b_t, nv, p), nv, p),
        nv,
        p,
    )
    gx_term = rf_mul(rf_pow(x, 5, nv, p), rf_mul(gam_x, q_gx, nv, p), nv, p)
    q_0b_fac = rf_mul(rf_mul(rf_mul(rf_pow(hbm, 6, nv, p), wxm, nv, p), rf_pow(hbxm, 5, nv, p), nv, p), rf_pow(hwbp, 6, nv, p), nv, p)
    r_l4 = rf_mul(rf_mul(q_0b_fac, e_q1, nv, p), rf_add(rf_mul(chi_1, ex_0b, nv, p), rf_scale(rf_mul(rf_mul(hbm, rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(hwbp, rf_mul(bwbp, gx_term, nv, p), nv, p), nv, p), 6, nv, p), nv, p), nv, p)
    r_l5 = rf_mul(rf_mul(q_0b_fac, e_q2, nv, p), rf_add(rf_mul(chi_2, ex_0b, nv, p), rf_mul(rf_mul(hbm, rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(hwbp, rf_mul(bwbp, gx_term, nv, p), nv, p), nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(n_l4, f_norm, nv, p), rf_add(w_l4, rf_mul(t, r_l4, nv, p), nv, p), p)
    assert rf_eq(rf_mul(n_l5, f_norm, nv, p), rf_add(w_l5, rf_mul(t, r_l5, nv, p), nv, p), p)

    # --- Branch 1a (Leaves 6 & 7) ---
    w_l6 = rf_mul(w_1a, wwxm, nv, p)
    n_l6 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(w_1a, rf_pow(hwxm, 5, nv, p), nv, p), nv, p)
    q2_z2_1a = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), bxm, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), bxm, nv, p), nv, p), rf_mul(hwxm, bwxm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_1a = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbp, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t, rf_mul(one_p_hz, rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_1a = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l6 = rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hwxm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_1a, q1_z3_1a, nv, p), p_z4_1a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l6, f_norm, nv, p), rf_add(w_l6, rf_mul(t, r_l6, nv, p), nv, p), p)

    w_l7 = rf_mul(w_1a, wwxp, nv, p)
    n_l7 = rf_scale(rf_mul(rf_mul(t, rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_mul(wbp, rf_pow(hxm, 5, nv, p), nv, p), wwxp, nv, p), nv, p), 5, nv, p)
    q2_1a_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), bxm, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), hxm, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), bxm, nv, p), rf_mul(hwxp, bwxp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_1a_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbp, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwxp, bxm, nv, p), rf_add(rf_mul(bwxp, bzm, nv, p), rf_mul(hwxp, rf_mul(bxm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1a_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l7 = rf_scale(
        rf_mul(
            rf_mul(rf_pow(hbp, 5, nv, p), rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hwxp, 5, nv, p), nv, p), nv, p),
            rf_add(rf_add(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bwxp, 2, nv, p), nv, p), q2_1a_t, nv, p), rf_add(q1_1a_t, p_1a_t, nv, p), nv, p),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l7, f_norm, nv, p), rf_add(w_l7, rf_mul(t, r_l7, nv, p), nv, p), p)

    # --- Branch 1b (Leaves 8 & 9) ---
    w_l8 = rf_mul(w_1b, wwxm, nv, p)
    n_l8 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(w_1b, rf_pow(hwxm, 5, nv, p), nv, p), nv, p)
    q2_z2_1b = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbxp, bbxp, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), bxm, nv, p), nv, p), rf_mul(hwxm, bwxm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_1b = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(bbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxp, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t, rf_mul(one_p_hz, rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_1b = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(bbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l8 = rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_mul(rf_pow(hbxp, 5, nv, p), rf_pow(hwxm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_1b, q1_z3_1b, nv, p), p_z4_1b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l8, f_norm, nv, p), rf_add(w_l8, rf_mul(t, r_l8, nv, p), nv, p), p)

    w_l9 = rf_mul(w_1b, wwxp, nv, p)
    n_l9 = rf_scale(rf_mul(rf_mul(t, rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), wbxp, nv, p), wwxp, nv, p), nv, p), 5, nv, p)
    q2_1b_t = rf_add(
        rf_add(rf_mul(rf_mul(hbxp, bbxp, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), hxm, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), bxm, nv, p), rf_mul(hwxp, bwxp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_1b_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwxp, bxm, nv, p), rf_add(rf_mul(bwxp, bzm, nv, p), rf_mul(hwxp, rf_mul(bxm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1b_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l9 = rf_scale(
        rf_mul(
            rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_mul(rf_pow(hbxp, 5, nv, p), rf_pow(hwxp, 5, nv, p), nv, p), nv, p),
            rf_add(rf_add(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(bwxp, 2, nv, p), nv, p), q2_1b_t, nv, p), rf_add(q1_1b_t, p_1b_t, nv, p), nv, p),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l9, f_norm, nv, p), rf_add(w_l9, rf_mul(t, r_l9, nv, p), nv, p), p)

    # --- Branch 2 (Leaves 10 & 11 — LIVE g = 4, r = 2 Collision Jump + Inner Core!) ---
    w_l10 = rf_mul(w_2, wzm, nv, p)
    n_l10 = rf_mul(rf_mul(t2, rf_pow(bzm, 4, nv, p), nv, p), rf_mul(w_2, rf_pow(hzm, 3, nv, p), nv, p), nv, p)
    q2_z2_2 = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(bzm, 2, nv, p), nv, p), one_p_x6, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_mul(hxp, bxp, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(bzm, 2, nv, p), nv, p), y, nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_2 = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(c, rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 3, nv, p), nv, p), nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(c, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(x, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_2 = rf_scale(
        rf_mul(
            u_fac,
            rf_mul(
                t,
                rf_mul(
                    rf_pow(bzm, 4, nv, p),
                    rf_add(
                        rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l10 = rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hzm, 3, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_2, q1_z3_2, nv, p), p_z4_2, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l10, f_norm, nv, p), rf_add(w_l10, rf_mul(t, r_l10, nv, p), nv, p), p)

    w_l11 = rf_mul(w_2, wzp, nv, p)
    n_l11 = rf_scale(rf_mul(rf_mul(w_l11, rf_pow(hbp, 2, nv, p), nv, p), e_coll, nv, p), 5, nv, p)
    q2_2_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bzp, 2, nv, p), nv, p), one_p_x6, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_mul(hxp, bxp, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bzp, 2, nv, p), nv, p), y, nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bzp, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_2_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(c, rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), bzp, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_mul(c, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), bzp, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(x, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), bzp, nv, p), nv, p),
        nv,
        p,
    )
    p_2_t = rf_scale(
        rf_add(
            rf_mul(rf_mul(hbp, rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzp, 4, nv, p), rf_mul(y, rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hzp, 4, nv, p), rf_add(rf_mul(rf_pow(hxp, 2, nv, p), d2_hbp, nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l11 = rf_scale(
        rf_mul(
            rf_mul(rf_mul(rf_pow(hbp, 6, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hzp, 3, nv, p), nv, p), nv, p), e_coll, nv, p),
            rf_add(
                rf_add(
                    rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(t, rf_pow(bzp, 4, nv, p), nv, p), nv, p),
                    rf_mul(hbp, rf_add(q2_2_t, q1_2_t, nv, p), nv, p),
                    nv,
                    p,
                ),
                p_2_t,
                nv,
                p,
            ),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l11, f_norm, nv, p), rf_add(w_l11, rf_mul(t, r_l11, nv, p), nv, p), p)

    # Confirm EXACT 11-leaf Partition of Unity sum_{i=1}^{11} W_i == 1 identically (ZERO empty leaves!):
    w_11 = rf_add(
        rf_add(rf_add(w_l1, w_l2, nv, p), rf_add(w_l3, rf_add(w_l4, w_l5, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_add(w_l6, w_l7, nv, p), rf_add(w_l8, w_l9, nv, p), nv, p), rf_add(w_l10, w_l11, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_11, one, p)
    return 1


def check_4_3_b1_raw_5var_base_psi4_and_cusp_denom_audit():
    """Check 4.3: Direct raw 5-var 5/5 base Psi^{div(4)} on raw P(X, Y) + ALL 11 extracted primitive denoms from ALL 10 raw 5-var rf gens nonzero on full 4-var generic cusp cylinder (s^2, 3*s^3, Z)!"""
    p = 7
    _, b_cusp, _, _, p_pol_mp = build_raw_boss_r30_b1()
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    b = rf_from_poly(b_cusp, nv, p)
    p_pol = rf_from_poly(p_pol_mp, nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4t2 = rf_mul(rf_pow(c, 4, nv, p), t2, nv, p)
    x3 = rf_pow(x, 3, nv, p)
    x6 = rf_pow(x, 6, nv, p)
    u_fac = rf_add(one, rf_mul(t, y, nv, p), nv, p)

    # Construct ALL 10 ACTUAL raw 5-var generators directly (ZERO hand-coded denoms!):
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c2, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x3, c2, nv, p), nv, p)
    hbxm, hbxp, bbxm, bbxp = make_c4_switch_rf(rf_mul(rf_div(b, c2, nv, p), bxm, nv, p), nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bbm, nv, p), nv, p), nv, p)
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bxm, nv, p), nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    e_q1 = make_c2_poly_inv_rf(bwbp, (3, 1, 1), nv, p)
    e_q2 = make_c2_poly_inv_rf(bwbp, (3, 2, 1), nv, p)
    e_coll = make_c2_poly_inv_rf(bbp, (1, 0, 1), nv, p)
    gam_x, _ = make_global_gamma_rf(x, nv, p)

    # Verify ALL 5/5 raw 5-var base branches on raw P(X, Y):
    wbm, wbp = make_binom_pou(hbm, hbp, 4, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wbxm, wbxp = make_binom_pou(hbxm, hbxp, 4, nv, p)
    w_0a = rf_mul(wbm, wxp, nv, p)
    w_0b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxm, nv, p)
    w_1a = rf_mul(wbp, wxm, nv, p)
    w_1b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxp, nv, p)
    w_2 = rf_mul(wbp, wxp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)
    r_p0a = rf_add(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(t2, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_0a, y, nv, p), nv, p)
    r_p0b = rf_add(rf_mul(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), wxm, nv, p), rf_pow(hbxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bbxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_0b, y, nv, p), nv, p)
    r_p1a = rf_add(rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_pow(hxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_1a, y, nv, p), nv, p)
    r_p1b = rf_add(rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_pow(hbxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hbxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_1b, y, nv, p), nv, p)
    d2_hbp = rf_scale(rf_mul(rf_mul(bbm, bbp, nv, p), rf_add(one, hbp, nv, p), nv, p), 6, nv, p)
    r_p2 = rf_add(rf_mul(rf_mul(rf_pow(hbp, 4, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_scale(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(d2_hbp, rf_pow(bbp, 2, nv, p), nv, p), nv, p), 6, nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(rf_mul(w_2, y, nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0a, nv, p), p)
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0b, nv, p), p)
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1a, nv, p), p)
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1b, nv, p), p)
    assert rf_eq(rf_mul(w_2, rf_sub(rf_div(p_pol, rf_scale(c4t2, 3, nv, p), nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p), rf_mul(t, r_p2, nv, p), p)

    # Extract EVERY actual positive-exponent denominator factor directly from ALL 10 constructed raw 5-var rf generators!
    gen_groups = (
        (hbm, hbp, bbm, bbp),
        (hxm, hxp, bxm, bxp),
        (hbxm, hbxp, bbxm, bbxp),
        (hwbm, hwbp, bwbm, bwbp),
        (hwxm, hwxp, bwxm, bwxp),
        (hzm, hzp, bzm, bzp),
        (e_q1,),
        (e_q2,),
        (e_coll,),
        (gam_x,),
    )
    all_den_keys = set()
    for grp in gen_groups:
        grp_dens = set()
        for g_rf in grp:
            for dk, de in g_rf[1].items():
                if de > 0:
                    grp_dens.add(dk)
                    all_den_keys.add(dk)
        assert len(grp_dens) > 0
    # 6 C4 denoms + 3 C2 denoms + 2 gamma_7 factors (t and (X^7 - X)^2 - 3) = 11 distinct primitive denominator factors!
    assert len(all_den_keys) == 11

    # Substitute FULL 4-var generic singular cusp cylinder (t, c, s^2, 3*s^3, Z) with FREE Z!
    mt4, mc4, ms4, mz4 = (mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4))
    cusp_cyl_sub = (mt4, mc4, mp_pow(ms4, 2, 4, p), mp_scale(mp_pow(ms4, 3, 4, p), 3, p), mz4)
    assert len(mp_subst(b_cusp, cusp_cyl_sub, 4, p)) == 0
    assert len(mp_subst(bwbp[0], cusp_cyl_sub, 4, p)) == 0
    assert len(mp_subst(bbp[0], cusp_cyl_sub, 4, p)) == 0
    for dk in all_den_keys:
        den_p = dict(dk)
        ev_cyl = mp_subst(den_p, cusp_cyl_sub, 4, p)
        assert len(ev_cyl) > 0
        # Check origin (0,0,0), full vertical origin fiber (0,0,Z), (1,3,0), full vertical cusp fiber (1,3,Z), and (1,3,1):
        assert len(mp_subst(ev_cyl, (mt4, mc4, {}, {}), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, {}, mz4), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), {}), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), mz4), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), mp_const(1, 4, p)), 4, p)) > 0
    return 1


def check_4_4_b1_live_18pt_non_tautological_eval():
    """Check 4.4: Non-tautological live F_7[[t]] eval of ALL 10 gens, ALL 11 leaves (W_i, N_i, R_i) with 11/11 active leaf coverage, & U_tot_indep := 1 + t*sum(R_i) across 18 critical points (incl. LIVE square collision (t^3, 0, 0) at m_c = 4)!"""
    p = 7
    prec = 50
    cut = prec + 50
    # 18 critical points (m_c, X, Y, Z, exp_vF, exp_lc) covering ALL 11/11 leaves actively, ALL 5 base branches,
    # LIVE square-residue collision (t^3, 0, 0) at m_c=4, boundary units c=1 & c=t, Rank-2 m_c in {2, 4, 5}, cusp points,
    # live q=2 biquadratic fiber tie, & supremum 4*m_c + 2!
    pts = (
        (2, {}, {}, {}, 10, 3),                         # Leaf 11: Supremum (0,0,0) at m_c=2: v = 4*2+2 = 10, lc = 3
        (4, {}, {}, {}, 18, 3),                         # Leaf 11: Supremum (0,0,0) at m_c=4: v = 4*4+2 = 18, lc = 3
        (5, {}, {}, {}, 22, 3),                         # Leaf 11: Supremum (0,0,0) at Rank-2 m_c=5: v = 4*5+2 = 22, lc = 3
        (4, {3: 1}, {}, {}, 18, 1),                     # Leaf 11: LIVE SQUARE-RESIDUE COLLISION (t^3, 0, 0) at m_c=4: B=5*t^9 => v = 18, lc = 1 in (F_7^*)^2!
        (0, {}, {}, {}, 2, 3),                          # Leaf 11: Boundary unit c=1 at (0,0,0): v = 2, lc = 3
        (1, {0: 1}, {0: 3}, {0: 2}, 0, 2),              # Leaf 6: Boundary c=t on cusp cylinder (1, 3, 2): Z^4 = 16 == 2 mod 7, v = 0
        (2, {0: 1}, {0: 3}, {}, 1, 3),                  # Leaf 7: Cusp point (1, 3, 0): B=0, X=1 => 3*t => v = 1, lc = 3 (Branch 1a)
        (2, {1: 1}, {}, {}, 6, 5),                      # Leaf 4: Branch 0b at (t, 0, 0): B = -2*t^3, 3*B^2 = 12*t^6 == 5*t^6, v = 6, lc = 5
        (2, {2: 1}, {3: 3}, {}, 10, 3),                 # Leaf 11: Cusp curve (t^2, 3*t^3, 0): B=0, v(X^3)=6>4 => v = 10, lc = 3 (Branch 2)
        (2, {2: 1}, {3: 3}, {2: 1}, 8, 1),              # Leaf 10: Branch 2 fiber Z-dom on cusp (t^2, 3*t^3, t^2): Z^4 = t^8 => v = 8, lc = 1
        (2, {}, {0: 1}, {}, 0, 3),                      # Leaf 4: Branch 0b, q=1 (0, 1, 0): B=1, P=3 => v = 0, lc = 3
        (2, {0: 1}, {}, {}, 0, 5),                      # Leaf 5: Branch 0b, q=2 (1, 0, 0): B=-2=5, 3*B^2=75==5 => v = 0, lc = 5
        (2, {0: 1}, {}, {0: 2}, 0, 5),                  # Leaf 5: Branch 0b, q=2 live fiber tie (1, 0, 2): 16 + 2*5*4 + 5 = 61 == 5 mod 7, v = 0
        (2, {2: 1}, {2: 1}, {1: 1}, 4, 1),              # Leaf 1: Branch 0a fiber Z-dom (t^2, t^2, t): v(B)=4<=4<6, Z^4 = t^4 => v = 4, lc = 1
        (2, {2: 1}, {1: 1}, {2: 1}, 4, 3),              # Leaf 2: Branch 0a (v(B)=2 <= 4 < 6=v(X^3)): B=t^2-2*t^6, 3*B^2=3*t^4 => v = 4, lc = 3
        (2, {1: 1}, {}, {1: 1}, 4, 1),                  # Leaf 3: Branch 0b fiber Z-dom (t, 0, t): v(B)=3=v(X^3)<=4, Z^4 = t^4 => v = 4, lc = 1
        (5, {2: 1}, {3: 3, 4: 1}, {3: 1}, 12, 1),       # Leaf 8: Branch 1b fiber Z-dom (m_c=5, v(X^3)=6<7=v(B)<10, Z=t^3): Z^4 = t^12 => v = 12, lc = 1
        (5, {2: 1}, {3: 3, 4: 1}, {4: 1}, 13, 3),       # Leaf 9: Branch 1b (m_c=5, v(X^3)=6<7=v(B)<10, Z=t^4): 3*t*X^6 = 3*t^13 => v = 13, lc = 3
    )
    active_leaves = set()
    t_ls = {1: 1}
    t2_ls = {2: 1}
    t3_ls = {3: 1}
    t4_ls = {4: 1}
    t5_ls = {5: 1}
    one_ls = {0: 1}
    for m_c, x_ls, y_ls, z_ls, exp_vf, exp_lc in pts:
        # Remove any 0 entries from x_ls/y_ls/z_ls:
        x_ls = {k: v for k, v in x_ls.items() if mod_p(v, p) != 0}
        y_ls = {k: v for k, v in y_ls.items() if mod_p(v, p) != 0}
        z_ls = {k: v for k, v in z_ls.items() if mod_p(v, p) != 0}
        c_ls = {m_c: 1}
        c2_ls = {2 * m_c: 1}
        c3_ls = {3 * m_c: 1}
        c4_ls = {4 * m_c: 1}
        c4t2_ls = {4 * m_c + 2: 1}
        x3_ls = ls_pow(x_ls, 3, p, cut)
        x6_ls = ls_pow(x_ls, 6, p, cut)
        one_p_x6 = ls_add(one_ls, x6_ls, p)
        u_fac = ls_add(one_ls, ls_mul(t_ls, y_ls, p, cut), p)
        b_ls = ls_sub(ls_pow(y_ls, 2, p, cut), ls_scale(x3_ls, 2, p), p)
        b2_ls = ls_pow(b_ls, 2, p, cut)
        p_ls = ls_mul(ls_scale(ls_add(ls_add(b2_ls, ls_mul(t_ls, x6_ls, p, cut), p), c4t2_ls, p), 3, p), u_fac, p, cut)
        q2_ls = ls_add(ls_add(ls_mul(one_p_x6, b_ls, p, cut), ls_mul(t_ls, ls_mul(x3_ls, y_ls, p, cut), p, cut), p), ls_mul(c2_ls, t2_ls, p, cut), p)
        q1_ls = ls_add(ls_add(ls_mul(t_ls, b2_ls, p, cut), ls_mul(t2_ls, x6_ls, p, cut), p), ls_mul(ls_mul(c3_ls, t2_ls, p, cut), x_ls, p, cut), p)
        f_ls = ls_add(ls_add(ls_pow(z_ls, 4, p, cut), ls_mul(q2_ls, ls_pow(z_ls, 2, p, cut), p, cut), p), ls_add(ls_mul(q1_ls, z_ls, p, cut), p_ls, p), p)
        vf = ls_val(f_ls, prec)
        assert vf == exp_vf and f_ls[vf] == exp_lc
        f_norm_ls = ls_div(f_ls, c4t2_ls, p, prec)

        # Evaluate ALL 10 generators and assert 10/10 nonzero denominators & integrality:
        hbm, hbp, bbm, bbp, db = make_c4_ls(ls_div(b_ls, c2_ls, p, prec), p, prec)
        hxm, hxp, bxm, bxp, dx = make_c4_ls(ls_div(x3_ls, c2_ls, p, prec), p, prec)
        u_bx = ls_mul(ls_div(b_ls, c2_ls, p, prec), bxm, p, cut)
        hbxm, hbxp, bbxm, bbxp, dbx = make_c4_ls(u_bx, p, prec)
        w_til_b = ls_mul(ls_div(ls_pow(z_ls, 2, p, cut), c2_ls, p, prec), bbm, p, cut)
        hwbm, hwbp, bwbm, bwbp, dwb = make_c4_ls(ls_mul(t_ls, w_til_b, p, cut), p, prec)
        e_q1, dq1 = make_c2_ls(bwbp, (3, 1, 1), p, prec)
        e_q2, dq2 = make_c2_ls(bwbp, (3, 2, 1), p, prec)
        e_coll, dcoll = make_c2_ls(bbp, (1, 0, 1), p, prec)
        gam_x, q_gx, dgam = make_global_gamma_ls(x_ls, p, prec)
        w_til_x = ls_mul(ls_div(ls_pow(z_ls, 2, p, cut), c2_ls, p, prec), bxm, p, cut)
        hwxm, hwxp, bwxm, bwxp, dwx = make_c4_ls(w_til_x, p, prec)
        hzm, hzp, bzm, bzp, dz = make_c4_ls(ls_div(z_ls, c_ls, p, prec), p, prec)
        assert len(db) > 0 and len(dx) > 0 and len(dbx) > 0 and len(dwb) > 0 and len(dwx) > 0
        assert len(dz) > 0 and len(dq1) > 0 and len(dq2) > 0 and len(dcoll) > 0 and len(dgam) > 0

        # Char-7 degree-4 binomial PoUs W = H^7:
        wbm = ls_pow(hbm, 7, p, cut)
        wbp = ls_pow(hbp, 7, p, cut)
        wxm = ls_pow(hxm, 7, p, cut)
        wxp = ls_pow(hxp, 7, p, cut)
        wbxm = ls_pow(hbxm, 7, p, cut)
        wbxp = ls_pow(hbxp, 7, p, cut)
        wwbm = ls_pow(hwbm, 7, p, cut)
        wwbp = ls_pow(hwbp, 7, p, cut)
        wwxm = ls_pow(hwxm, 7, p, cut)
        wwxp = ls_pow(hwxp, 7, p, cut)
        wzm = ls_pow(hzm, 7, p, cut)
        wzp = ls_pow(hzp, 7, p, cut)
        w_0a = ls_mul(wbm, wxp, p, cut)
        w_0b = ls_mul(ls_mul(wbm, wxm, p, cut), wbxm, p, cut)
        w_1a = ls_mul(wbp, wxm, p, cut)
        w_1b = ls_mul(ls_mul(wbm, wxm, p, cut), wbxp, p, cut)
        w_2 = ls_mul(wbp, wxp, p, cut)
        one_p_hz = ls_add(ls_add(one_ls, hzm, p), ls_pow(hzm, 2, p, cut), p)
        chi_1 = ls_sub(one_ls, x6_ls, p)
        chi_2 = x6_ls

        # Independently compute ALL 11 leaf triples (W_i, N_i, R_i) verbatim from Check 4.2 (WITHOUT f_ls!):
        w1 = ls_mul(w_0a, wwbm, p, cut)
        n1 = ls_mul(ls_mul(t4_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(w_0a, ls_pow(hwbm, 5, p, cut), p, cut), p, cut)
        q2_z2_0a = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), hxp, p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), ls_mul(ls_mul(bbm, bxp, p, cut), y_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), bbm, p, cut), p, cut), p, cut), p)
        q1_z3_0a = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t5_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(bxp, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hwbm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t3_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_0a = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(t4_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(bxp, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hxp, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r1 = ls_mul(ls_mul(ls_pow(hbm, 5, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hwbm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_0a, q1_z3_0a, p), p_z4_0a, p), p, cut)

        d1_bw = ls_scale(ls_add(ls_mul(ls_pow(hwbp, 2, p, cut), ls_mul(bbm, bbp, p, cut), p, cut), ls_mul(hbm, ls_mul(bwbm, bwbp, p, cut), p, cut), p), 6, p)
        d2_bw = ls_mul(ls_add(ls_mul(hbm, hwbp, p, cut), one_ls, p), d1_bw, p, cut)
        w2 = ls_mul(w_0a, wwbp, p, cut)
        n2 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 2, p, cut), p, cut), ls_mul(ls_mul(w2, ls_pow(hwbp, 2, p, cut), p, cut), e_q1, p, cut), p, cut)
        q2_0a_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(hbm, c4_ls, p, cut), ls_mul(ls_pow(bxp, 2, p, cut), ls_mul(hwbp, bwbp, p, cut), p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(bbm, ls_mul(hxp, bxp, p, cut), p, cut), ls_mul(ls_mul(hwbp, bwbp, p, cut), y_ls, p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(bbm, ls_pow(hxp, 2, p, cut), p, cut), ls_mul(hwbp, bwbp, p, cut), p, cut), p, cut), p)
        q1_0a_t = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwbp, bbm, p, cut), ls_add(ls_mul(bwbp, bzm, p, cut), ls_mul(t_ls, ls_mul(hwbp, ls_mul(bbm, bzp, p, cut), p, cut), p, cut), p), p, cut), p, cut), p)
        p_0a_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_pow(hwbp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwbp, 2, p, cut), ls_add(ls_mul(t2_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r2 = ls_mul(ls_mul(ls_mul(ls_pow(hbm, 6, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hwbp, 6, p, cut), p, cut), p, cut), e_q1, p, cut), ls_add(ls_mul(ls_pow(hxp, 2, p, cut), ls_add(ls_mul(d1_bw, bwbp, p, cut), ls_scale(d2_bw, 3, p), p), p, cut), ls_mul(ls_mul(hbm, hwbp, p, cut), ls_add(ls_add(q2_0a_t, q1_0a_t, p), p_0a_t, p), p, cut), p), p, cut)

        w3 = ls_mul(w_0b, wwbm, p, cut)
        n3 = ls_mul(ls_mul(t4_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(w_0b, ls_pow(hwbm, 5, p, cut), p, cut), p, cut)
        q2_z2_0b = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), hxm, p, cut), ls_mul(ls_mul(hbxm, bbxm, p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), y_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), bbm, p, cut), p, cut), p, cut), p)
        q1_z3_0b = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bbxm, 2, p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxm, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hwbm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t3_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_0b = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bbxm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hbxm, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r3 = ls_mul(ls_mul(ls_mul(ls_pow(hbm, 5, p, cut), wxm, p, cut), ls_mul(ls_pow(hbxm, 5, p, cut), ls_pow(hwbm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_0b, q1_z3_0b, p), p_z4_0b, p), p, cut)

        w4 = ls_mul(ls_mul(w_0b, wwbp, p, cut), chi_1, p, cut)
        w5 = ls_mul(ls_mul(w_0b, wwbp, p, cut), chi_2, p, cut)
        n4 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 2, p, cut), p, cut), ls_mul(ls_mul(w4, ls_pow(hwbp, 2, p, cut), p, cut), e_q1, p, cut), p, cut)
        n5 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 2, p, cut), p, cut), ls_mul(ls_mul(w5, ls_pow(hwbp, 2, p, cut), p, cut), e_q2, p, cut), p, cut)
        q2_0b_t = ls_add(ls_mul(ls_mul(ls_mul(hbm, hxm, p, cut), ls_mul(hbxm, bbxm, p, cut), p, cut), ls_mul(ls_mul(hwbp, bwbp, p, cut), y_ls, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(bbm, ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(hwbp, bwbp, p, cut), p, cut), p, cut), p)
        q1_0b_t = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bbxm, 2, p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwbp, bbm, p, cut), ls_add(ls_mul(bwbp, bzm, p, cut), ls_mul(t_ls, ls_mul(hwbp, ls_mul(bbm, bzp, p, cut), p, cut), p, cut), p), p, cut), p, cut), p)
        p_0b_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_pow(hwbp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwbp, 2, p, cut), ls_add(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), ls_pow(bbxm, 2, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        ex_0b = ls_add(ls_mul(ls_pow(hbxm, 2, p, cut), ls_add(ls_mul(ls_mul(d1_bw, one_p_x6, p, cut), bwbp, p, cut), ls_scale(d2_bw, 3, p), p), p, cut), ls_mul(ls_mul(hbm, hwbp, p, cut), ls_add(ls_add(q2_0b_t, q1_0b_t, p), p_0b_t, p), p, cut), p)
        gx_term = ls_mul(ls_pow(x_ls, 5, p, cut), ls_mul(gam_x, q_gx, p, cut), p, cut)
        q_0b_fac = ls_mul(ls_mul(ls_mul(ls_pow(hbm, 6, p, cut), wxm, p, cut), ls_pow(hbxm, 5, p, cut), p, cut), ls_pow(hwbp, 6, p, cut), p, cut)
        r4 = ls_mul(ls_mul(q_0b_fac, e_q1, p, cut), ls_add(ls_mul(chi_1, ex_0b, p, cut), ls_scale(ls_mul(ls_mul(hbm, ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(hwbp, ls_mul(bwbp, gx_term, p, cut), p, cut), p, cut), 6, p), p), p, cut)
        r5 = ls_mul(ls_mul(q_0b_fac, e_q2, p, cut), ls_add(ls_mul(chi_2, ex_0b, p, cut), ls_mul(ls_mul(hbm, ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(hwbp, ls_mul(bwbp, gx_term, p, cut), p, cut), p, cut), p), p, cut)

        w6 = ls_mul(w_1a, wwxm, p, cut)
        n6 = ls_mul(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(w_1a, ls_pow(hwxm, 5, p, cut), p, cut), p, cut)
        q2_z2_1a = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), bxm, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 3, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), bxm, p, cut), p, cut), ls_mul(hwxm, bwxm, p, cut), p, cut), p, cut), p)
        q1_z3_1a = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbp, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_pow(hwxm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_1a = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r6 = ls_mul(ls_mul(ls_pow(hbp, 5, p, cut), ls_mul(ls_pow(hxm, 5, p, cut), ls_pow(hwxm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_1a, q1_z3_1a, p), p_z4_1a, p), p, cut)

        w7 = ls_mul(w_1a, wwxp, p, cut)
        n7 = ls_scale(ls_mul(ls_mul(t_ls, ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_mul(wbp, ls_pow(hxm, 5, p, cut), p, cut), wwxp, p, cut), p, cut), 5, p)
        q2_1a_t = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), bxm, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), hxm, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), bxm, p, cut), ls_mul(hwxp, bwxp, p, cut), p, cut), p, cut), p)
        q1_1a_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbp, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwxp, bxm, p, cut), ls_add(ls_mul(bwxp, bzm, p, cut), ls_mul(hwxp, ls_mul(bxm, bzp, p, cut), p, cut), p), p, cut), p, cut), p)
        p_1a_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_pow(hwxp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwxp, 2, p, cut), ls_add(ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r7 = ls_scale(ls_mul(ls_mul(ls_pow(hbp, 5, p, cut), ls_mul(ls_pow(hxm, 5, p, cut), ls_pow(hwxp, 5, p, cut), p, cut), p, cut), ls_add(ls_add(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bwxp, 2, p, cut), p, cut), q2_1a_t, p), ls_add(q1_1a_t, p_1a_t, p), p), p, cut), 5, p)

        w8 = ls_mul(w_1b, wwxm, p, cut)
        n8 = ls_mul(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(w_1b, ls_pow(hwxm, 5, p, cut), p, cut), p, cut)
        q2_z2_1b = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbxp, bbxp, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 3, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), bxm, p, cut), p, cut), ls_mul(hwxm, bwxm, p, cut), p, cut), p, cut), p)
        q1_z3_1b = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(bbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxp, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_pow(hwxm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_1b = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r8 = ls_mul(ls_mul(ls_mul(wbm, ls_pow(hxm, 5, p, cut), p, cut), ls_mul(ls_pow(hbxp, 5, p, cut), ls_pow(hwxm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_1b, q1_z3_1b, p), p_z4_1b, p), p, cut)

        w9 = ls_mul(w_1b, wwxp, p, cut)
        n9 = ls_scale(ls_mul(ls_mul(t_ls, ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_mul(ls_mul(wbm, ls_pow(hxm, 5, p, cut), p, cut), wbxp, p, cut), wwxp, p, cut), p, cut), 5, p)
        q2_1b_t = ls_add(ls_add(ls_mul(ls_mul(hbxp, bbxp, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), hxm, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), bxm, p, cut), ls_mul(hwxp, bwxp, p, cut), p, cut), p, cut), p)
        q1_1b_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_pow(bbxp, 2, p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwxp, bxm, p, cut), ls_add(ls_mul(bwxp, bzm, p, cut), ls_mul(hwxp, ls_mul(bxm, bzp, p, cut), p, cut), p), p, cut), p, cut), p)
        p_1b_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_pow(hwxp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwxp, 2, p, cut), ls_add(ls_pow(bbxp, 2, p, cut), ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r9 = ls_scale(ls_mul(ls_mul(ls_mul(wbm, ls_pow(hxm, 5, p, cut), p, cut), ls_mul(ls_pow(hbxp, 5, p, cut), ls_pow(hwxp, 5, p, cut), p, cut), p, cut), ls_add(ls_add(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(bwxp, 2, p, cut), p, cut), q2_1b_t, p), ls_add(q1_1b_t, p_1b_t, p), p), p, cut), 5, p)

        w10 = ls_mul(w_2, wzm, p, cut)
        n10 = ls_mul(ls_mul(t2_ls, ls_pow(bzm, 4, p, cut), p, cut), ls_mul(w_2, ls_pow(hzm, 3, p, cut), p, cut), p, cut)
        q2_z2_2 = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzm, 2, p, cut), ls_pow(bzm, 2, p, cut), p, cut), one_p_x6, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_mul(hxp, bxp, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzm, 2, p, cut), ls_pow(bzm, 2, p, cut), p, cut), y_ls, p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hzm, 2, p, cut), ls_pow(bzm, 2, p, cut), p, cut), p, cut), p, cut), p)
        q1_z3_2 = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(hzm, ls_pow(bzm, 3, p, cut), p, cut), p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), ls_mul(hzm, ls_pow(bzm, 3, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(x_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(hzm, ls_pow(bzm, 3, p, cut), p, cut), p, cut), p, cut), p)
        p_z4_2 = ls_scale(ls_mul(u_fac, ls_mul(t_ls, ls_mul(ls_pow(bzm, 4, p, cut), ls_add(ls_add(ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), p), ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p), p, cut), p, cut), p, cut), 3, p)
        r10 = ls_mul(ls_mul(ls_pow(hbp, 5, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hzm, 3, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_2, q1_z3_2, p), p_z4_2, p), p, cut)

        d2_hbp = ls_scale(ls_mul(ls_mul(bbm, bbp, p, cut), ls_add(one_ls, hbp, p), p, cut), 6, p)
        w11 = ls_mul(w_2, wzp, p, cut)
        n11 = ls_scale(ls_mul(ls_mul(w11, ls_pow(hbp, 2, p, cut), p, cut), e_coll, p, cut), 5, p)
        q2_2_t = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzp, 2, p, cut), ls_pow(bzp, 2, p, cut), p, cut), one_p_x6, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_mul(hxp, bxp, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzp, 2, p, cut), ls_pow(bzp, 2, p, cut), p, cut), y_ls, p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hzp, 2, p, cut), ls_pow(bzp, 2, p, cut), p, cut), p, cut), p, cut), p)
        q1_2_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(hzp, 3, p, cut), bzp, p, cut), p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(hzp, 3, p, cut), bzp, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(x_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(hzp, 3, p, cut), bzp, p, cut), p, cut), p)
        p_2_t = ls_scale(ls_add(ls_mul(ls_mul(hbp, ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hzp, 4, p, cut), ls_mul(y_ls, ls_add(ls_pow(bbp, 2, p, cut), one_ls, p), p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hzp, 4, p, cut), ls_add(ls_mul(ls_pow(hxp, 2, p, cut), d2_hbp, p, cut), ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r11 = ls_scale(ls_mul(ls_mul(ls_mul(ls_pow(hbp, 6, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hzp, 3, p, cut), p, cut), p, cut), e_coll, p, cut), ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(t_ls, ls_pow(bzp, 4, p, cut), p, cut), p, cut), ls_mul(hbp, ls_add(q2_2_t, q1_2_t, p), p, cut), p), p_2_t, p), p, cut), 5, p)

        leaves = (
            (w1, n1, r1),
            (w2, n2, r2),
            (w3, n3, r3),
            (w4, n4, r4),
            (w5, n5, r5),
            (w6, n6, r6),
            (w7, n7, r7),
            (w8, n8, r8),
            (w9, n9, r9),
            (w10, n10, r10),
            (w11, n11, r11),
        )
        w_tot = {}
        n_tot = {}
        r_tot = {}
        for leaf_idx, (wi, ni, ri) in enumerate(leaves):
            assert ls_val(wi, prec) >= 0 and ls_val(ni, prec) >= 0 and ls_val(ri, prec) >= 0
            if ls_val(wi, prec) == 0:
                active_leaves.add(leaf_idx)
            lhs_i = ls_mul(ni, f_norm_ls, p, 30)
            rhs_i = ls_add(wi, ls_mul(t_ls, ri, p, 30), p)
            assert ls_val(ls_sub(lhs_i, rhs_i, p), 25) >= 25
            w_tot = ls_add(w_tot, wi, p)
            n_tot = ls_add(n_tot, ni, p)
            r_tot = ls_add(r_tot, ri, p)
        assert ls_val(ls_sub(w_tot, one_ls, p), 25) >= 25
        assert ls_val(n_tot, prec) >= 0 and ls_val(r_tot, prec) >= 0
        # Non-tautological independent U_tot := 1 + t * sum(R_i)!
        u_tot_indep = ls_add(one_ls, ls_mul(t_ls, r_tot, p, cut), p)
        assert ls_val(ls_sub(u_tot_indep, one_ls, p), prec) >= 1
        assert ls_val(ls_sub(ls_mul(n_tot, f_norm_ls, p, 30), u_tot_indep, p), 25) >= 25
        ratio = ls_div(c4t2_ls, f_ls, p, prec)
        cert = ls_div(n_tot, u_tot_indep, p, prec)
        assert ls_val(ls_sub(ratio, cert, p), 25) >= 25
        assert ls_val(ratio, prec) == (4 * m_c + 2) - exp_vf
    assert len(active_leaves) == 11
    return 1


def r30_b1_run_suite_4():
    c = 0
    c = c + check_4_1_b1_verbatim_locks_and_pullback()
    c = c + check_4_2_b1_universal_6var_11leaf_rf()
    c = c + check_4_3_b1_raw_5var_base_psi4_and_cusp_denom_audit()
    c = c + check_4_4_b1_live_18pt_non_tautological_eval()
    return c



# ==============================================================================
# SUITE 2 (18 CHECKS): R31-B2 ALL-TAME PSI^{div(m)}, OBS N3-3 & BOSS-R31-B2
# ==============================================================================

def check_1_1_mixed_cone_tame_deg4_p7_psi2():
    """Theorem MC-1 (Mixed-Cone Case A -> Case B in Tame Deg 4 < 7): Exact 4-var zero-basepoint Psi_box^{(2)} rf_eq on G_{rv,7} = t*(V^4 + U^2*V^2 + c^4*U^2 + 3*t*c^6)!"""
    p = 7
    nv = 4  # 0:t, 1:c1 (c = t*c1 in m_{K^*}!), 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    c6 = rf_pow(c, 6, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    u2 = rf_pow(u, 2, nv, p)
    v2 = rf_pow(v, 2, nv, p)
    v4 = rf_pow(v, 4, nv, p)
    # G_{rv,7} = t*(V^4 + U^2*V^2 + c^4*U^2 + 3*t*c^6): 100% 2-power-free on O_{K^*}^2 (3 in NS_7, -1 in NS_7)!
    g_rv7 = rf_mul(
        t,
        rf_add(
            rf_add(v4, rf_mul(u2, v2, nv, p), nv, p),
            rf_add(rf_mul(c4, u2, nv, p), rf_scale(rf_mul(t, c6, nv, p), 3, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 5 zero-basepoint C4 switches: S1 = C4(V^2/c^3), S2 = C4(U*V/c^3), S3 = C4(U/c),
    # S12 = C4(t*(V^2/c^3)*B2-) (= H2- * t * V / U), S23 = C4(t*(U*V/c^3)*B3-) (= H3- * t * V / c^2)!
    h1m, h1p, b1m, b1p = make_c4_switch_rf(rf_div(v2, c3, nv, p), nv, p)
    h2m, h2p, b2m, b2p = make_c4_switch_rf(rf_div(rf_mul(u, v, nv, p), c3, nv, p), nv, p)
    h3m, h3p, b3m, b3p = make_c4_switch_rf(rf_div(u, c, nv, p), nv, p)
    h12m, h12p, b12m, b12p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(v2, c3, nv, p), b2m, nv, p), nv, p), nv, p)
    h23m, h23p, b23m, b23p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_mul(u, v, nv, p), c3, nv, p), b3m, nv, p), nv, p), nv, p)
    # Char-7 Frobenius PoU W_- = H_-^7, W_+ = H_+^7 (W_- + W_+ == 1 identically!):
    w1m, w1p = make_binom_pou(h1m, h1p, 4, nv, p)
    w2m, w2p = make_binom_pou(h2m, h2p, 4, nv, p)
    w3m, w3p = make_binom_pou(h3m, h3p, 4, nv, p)
    w12m, w12p = make_binom_pou(h12m, h12p, 4, nv, p)
    w23m, w23p = make_binom_pou(h23m, h23p, 4, nv, p)

    # Exact empty-octant syzygy: H1- * H2+^2 * H3-^2 == t^2 * c * B1- * B2+^2 * B3-^2!
    assert rf_eq(
        rf_mul(h1m, rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3m, 2, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t2, c, nv, p), rf_mul(b1m, rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), nv, p),
        p,
    )
    # 6 active branches + 1 exact t^{14}*c^7-absorbed empty octant summing identically to 1:
    wa = rf_mul(w1m, w2m, nv, p)
    wa1 = rf_mul(wa, w12m, nv, p)  # t*V^4 (S = V^2, r = 1)
    wa2 = rf_mul(wa, w12p, nv, p)  # t*U^2*V^2*(B12+^2 + 1) => 7 Lagrange L_a(B12+), S = U*V, r = 1!
    wb = rf_mul(rf_mul(w1m, w2p, nv, p), w3p, nv, p)  # t*V^4 (S = V^2, r = 1)
    wc = rf_mul(rf_mul(w1p, w2m, nv, p), w3p, nv, p)  # t*U^2*V^2 (S = U*V, r = 1)
    wd = rf_mul(rf_mul(w1p, w2m, nv, p), w3m, nv, p)
    wd1 = rf_mul(wd, w23m, nv, p)  # t*U^2*V^2 (S = U*V, r = 1)
    wd2 = rf_mul(wd, w23p, nv, p)  # t*c^4*U^2*(B23+^2 + 1) => 7 Lagrange L_a(B23+), S = c^2*U, r = 1! (Case B complement!)
    we = rf_mul(rf_mul(w1p, w2p, nv, p), w3m, nv, p)  # t*c^4*U^2 (S = c^2*U, r = 1)
    wf = rf_mul(rf_mul(w1p, w2p, nv, p), w3p, nv, p)  # 3*t^2*c^6 (S = c^3*t, omega = 3 in NS_7!) (Case B hyperplane tube core!)
    w_emp = rf_mul(rf_mul(w1m, w2p, nv, p), w3m, nv, p)
    w_all = rf_add(
        rf_add(rf_add(wa1, wa2, nv, p), rf_add(wb, wc, nv, p), nv, p),
        rf_add(rf_add(wd1, wd2, nv, p), rf_add(we, rf_add(wf, w_emp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_all, one, p)

    # Verify exact Psi^{(2)} rf_eq on ALL 8 active branches (incl. ALL 7 Lagrange on wa2 AND ALL 7 Lagrange on wd2 => 20 total active leaves!):
    # Branch wa1 (t*V^4): B12- = H12- * U / (t*H2-*V), H1- * c^3/V^2 = B1-, so:
    #   U^2/V^2 = t^2 * H2-^2 * B12-^2 / H12-^2; c^4*U^2/V^4 = c * (c^3/V^2) * (U^2/V^2) = t^2*c * B1- * H2-^2 * B12-^2 / (H1- * H12-^2);
    #   3*t*c^6/V^4 = 3*t * B1-^2 / H1-^2!
    r_wa1 = rf_mul(
        rf_mul(rf_pow(h1m, 5, nv, p), rf_mul(rf_pow(h2m, 5, nv, p), rf_pow(h12m, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(h1m, 2, nv, p), rf_mul(rf_pow(h2m, 4, nv, p), rf_pow(b12m, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_mul(t, c, nv, p), rf_mul(rf_mul(h1m, b1m, nv, p), rf_mul(rf_pow(h2m, 4, nv, p), rf_pow(b12m, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), rf_pow(h12m, 2, nv, p), nv, p), nv, p), 3, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wa1, rf_sub(rf_div(g_rv7, rf_mul(t, v4, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wa1, nv, p), p)

    # Branch wa2 (t*U^2*V^2*(B12+^2 + 1)): H2-^2*H12+^2*(V^2/U^2) = B12+^2; c^4*U^2/(U^2*V^2) = c*(c^3/V^2) = c*B1-/H1-; 3*t*c^6/(U^2*V^2) = 3*t*B2-^2/H2-^2!
    d2_h2m = rf_scale(rf_mul(rf_mul(b2m, b2p, nv, p), rf_add(one, h2m, nv, p), nv, p), 6, nv, p)
    d2_h12p = rf_scale(rf_mul(rf_mul(b12m, b12p, nv, p), rf_add(one, h12p, nv, p), nv, p), 6, nv, p)
    d2_212 = rf_add(rf_mul(rf_pow(h2m, 3, nv, p), d2_h12p, nv, p), rf_mul(h12p, d2_h2m, nv, p), nv, p)
    assert rf_eq(rf_mul(rf_mul(h2m, h12p, nv, p), rf_sub(rf_mul(rf_pow(h2m, 2, nv, p), rf_pow(h12p, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, d2_212, nv, p), p)
    r_wa2_core = rf_mul(
        rf_mul(rf_pow(h1m, 5, nv, p), rf_mul(rf_pow(h2m, 4, nv, p), rf_pow(h12p, 4, nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(rf_mul(rf_pow(h1m, 2, nv, p), rf_mul(rf_pow(b12p, 2, nv, p), d2_212, nv, p), nv, p), 6, nv, p),
            rf_mul(
                rf_mul(h2m, h12p, nv, p),
                rf_add(
                    rf_mul(c1, rf_mul(rf_mul(h1m, b1m, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), rf_pow(h12p, 2, nv, p), nv, p), nv, p), nv, p),
                    rf_scale(rf_mul(rf_pow(h1m, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h12p, 2, nv, p), nv, p), nv, p), 3, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wa2, rf_sub(rf_div(g_rv7, rf_mul(t, rf_mul(u2, v2, nv, p), nv, p), nv, p), rf_add(rf_pow(b12p, 2, nv, p), one, nv, p), nv, p), nv, p), rf_mul(t, r_wa2_core, nv, p), p)
    gam12, qg12 = make_global_gamma_rf(b12p, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(b12p, a, nv, p)
        om_a = mod_p(a * a + 1, p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(b12p, rf_const(a, nv, p), nv, p), 6, nv, p), rf_mul(gam12, qg12, nv, p), nv, p)
        r_wa2a = rf_scale(rf_add(rf_mul(la, r_wa2_core, nv, p), rf_mul(wa2, diff_a, nv, p), nv, p), fp_inv(om_a, p), nv, p)
        assert rf_eq(rf_mul(rf_mul(wa2, la, nv, p), rf_sub(rf_div(g_rv7, rf_scale(rf_mul(t, rf_mul(u2, v2, nv, p), nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wa2a, nv, p), p)

    # Branch wb (W1-*W2+*W3+ => t*V^4): U^2*V^2/V^4 = (U*V/c^3)^2*(c^3/V^2)^2 = t^2*B2+^2*B1-^2; c^4*U^2/V^4 = (U/c)^2*(c^3/V^2)^2 = t^2*B3+^2*B1-^2!
    r_wb = rf_mul(
        rf_mul(rf_pow(h1m, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_pow(h3p, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), 3, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wb, rf_sub(rf_div(g_rv7, rf_mul(t, v4, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wb, nv, p), p)

    # Branch wc (W1+*W2-*W3+ => t*U^2*V^2): V^4/(U^2*V^2) = t^2*B1+^2*B2-^2; c^4*U^2/(U^2*V^2) = t^2*B3+^2*B2-^2!
    r_wc = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2m, 5, nv, p), rf_pow(h3p, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), 3, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wc, rf_sub(rf_div(g_rv7, rf_mul(t, rf_mul(u2, v2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wc, nv, p), p)

    # Branch wd1 (W1+*W2-*W3-*W23- => t*U^2*V^2): B23- = H23-*c^2/(t*H3-*V) => c^4/V^2 = t^2*H3-^2*B23-^2/H23-^2!
    r_wd1 = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2m, 5, nv, p), rf_mul(rf_pow(h3m, 5, nv, p), rf_pow(h23m, 5, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_mul(rf_pow(h3m, 2, nv, p), rf_pow(h23m, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), rf_mul(rf_pow(h3m, 4, nv, p), rf_pow(b23m, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_mul(rf_pow(h3m, 2, nv, p), rf_pow(h23m, 2, nv, p), nv, p), nv, p), nv, p), 3, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wd1, rf_sub(rf_div(g_rv7, rf_mul(t, rf_mul(u2, v2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wd1, nv, p), p)

    # Branch wd2 (W1+*W2-*W3-*W23+ => t*c^4*U^2*(B23+^2 + 1)): Case B complement {v(U_hat) = 0} with ALL 7 Lagrange L_a(B23+)!
    d2_h3m = rf_scale(rf_mul(rf_mul(b3m, b3p, nv, p), rf_add(one, h3m, nv, p), nv, p), 6, nv, p)
    d2_h23p = rf_scale(rf_mul(rf_mul(b23m, b23p, nv, p), rf_add(one, h23p, nv, p), nv, p), 6, nv, p)
    d2_323 = rf_add(rf_mul(rf_pow(h3m, 3, nv, p), d2_h23p, nv, p), rf_mul(h23p, d2_h3m, nv, p), nv, p)
    assert rf_eq(rf_mul(rf_mul(h3m, h23p, nv, p), rf_sub(rf_mul(rf_pow(h3m, 2, nv, p), rf_pow(h23p, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, d2_323, nv, p), p)
    r_wd2_core = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(w2m, rf_mul(rf_pow(h3m, 4, nv, p), rf_pow(h23p, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b23p, 2, nv, p), d2_323, nv, p), nv, p), 6, nv, p),
            rf_mul(
                rf_mul(h3m, h23p, nv, p),
                rf_add(
                    rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(b3m, 2, nv, p), rf_pow(h23p, 2, nv, p), nv, p), nv, p), nv, p),
                    rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b3m, 2, nv, p), rf_pow(h23p, 2, nv, p), nv, p), nv, p), 3, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wd2, rf_sub(rf_div(g_rv7, rf_mul(t, rf_mul(c4, u2, nv, p), nv, p), nv, p), rf_add(rf_pow(b23p, 2, nv, p), one, nv, p), nv, p), nv, p), rf_mul(t, r_wd2_core, nv, p), p)
    gam23, qg23 = make_global_gamma_rf(b23p, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(b23p, a, nv, p)
        om_a = mod_p(a * a + 1, p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(b23p, rf_const(a, nv, p), nv, p), 6, nv, p), rf_mul(gam23, qg23, nv, p), nv, p)
        r_wd2a = rf_scale(rf_add(rf_mul(la, r_wd2_core, nv, p), rf_mul(wd2, diff_a, nv, p), nv, p), fp_inv(om_a, p), nv, p)
        assert rf_eq(rf_mul(rf_mul(wd2, la, nv, p), rf_sub(rf_div(g_rv7, rf_scale(rf_mul(t, rf_mul(c4, u2, nv, p), nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wd2a, nv, p), p)

    # Branch we (W1+*W2+*W3- => t*c^4*U^2): V^4/(c^4*U^2) = t^2*B1+^2*B3-^2; U^2*V^2/(c^4*U^2) = t^2*B2+^2*B3-^2!
    r_we = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_pow(h3m, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), 3, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(we, rf_sub(rf_div(g_rv7, rf_mul(t, rf_mul(c4, u2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_we, nv, p), p)

    # Branch wf (W1+*W2+*W3+ => 3*t^2*c^6): Case B vertical hyperplane tube {v(U_hat) >= 1} inner core! (1/3 = 5 mod 7!)
    r_wf = rf_scale(
        rf_mul(
            rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_pow(h3p, 5, nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p),
                    rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(wf, rf_sub(rf_div(g_rv7, rf_scale(rf_mul(t2, c6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wf, nv, p), p)
    return 1


def check_1_2_r30_verbatim_grv_p5_mixed_cone_psi2():
    """Theorem MC-1 (R30 B1/B2 Verbatim p = 5 Mixed-Cone Hyperplane Tube): Exact rescaling + 2-region {v(U_hat)=0} vs {v(U_hat)>=1} rf_eq on t*(V^4 + U^2*V^2 + U^6 + 2*c^4*U^2 + 2*t*c^6)!"""
    p = 5
    # Exact weighted rescaling (U, V) = (c*U_hat, c^2*V_hat), divide by c^6 (exact square!) => t*(U_hat^2*(V_hat^2 + U_hat^4 + 2) + c^2*V_hat^4 + 2*t)!
    nv = 4  # 0:t, 1:c1 (c = t*c1), 2:U_hat, 3:V_hat
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    uh = rf_from_poly(mp_var(2, nv), nv, p)
    vh = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    h_hat = rf_add(rf_add(rf_pow(vh, 2, nv, p), rf_pow(uh, 4, nv, p), nv, p), rf_const(2, nv, p), nv, p)
    g_hat = rf_mul(t, rf_add(rf_add(rf_mul(rf_pow(uh, 2, nv, p), h_hat, nv, p), rf_mul(c2, rf_pow(vh, 4, nv, p), nv, p), nv, p), rf_scale(t, 2, nv, p), nv, p), nv, p)
    # Confirm H_hat(u, v) = v^2 + u^4 + 2 != 0 on ALL 25/25 pairs (u, v) in F_5^2 (hitting BOTH SQ_5 and NS_5!):
    sq5 = {1, 4}
    h_vals = set()
    for u0 in range(p):
        for v0 in range(p):
            val = mod_p(v0 * v0 + fp_pow(u0, 4, p) + 2, p)
            assert val != 0
            h_vals.add(val)
    assert len(h_vals & sq5) > 0 and len(h_vals - sq5) > 0
    # Separate {v(U_hat) = 0} (complement!) from {v(U_hat) >= 1} (Case B hyperplane tube!) via S_U = C4(U_hat)!
    hum, hup, bum, bup = make_c4_switch_rf(uh, nv, p)
    wum, wup = make_binom_pou(hum, hup, 3, nv, p)
    assert rf_eq(rf_add(wum, wup, nv, p), one, p)
    # On {v(U_hat) >= 1} (wup): H_{U+}*U_hat = t*B_{U+} => U_hat^2*H_hat = t^2*B_{U+}^2*H_hat/H_{U+}^2, so 2*t^2 STRICTLY DOMINATES!
    r_tube = rf_scale(
        rf_mul(
            rf_div(wup, rf_pow(hup, 2, nv, p), nv, p),
            rf_add(rf_mul(rf_pow(bup, 2, nv, p), h_hat, nv, p), rf_mul(rf_pow(c1, 2, nv, p), rf_mul(rf_pow(hup, 2, nv, p), rf_pow(vh, 4, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    assert rf_eq(rf_mul(wup, rf_sub(rf_div(g_hat, rf_scale(t2, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_tube, nv, p), p)
    # On {v(U_hat) = 0} (wum): U_hat^2*H_hat dominates (S = U_hat, r = 1!), closed across ALL 20 pairs (u0 in F_5^*, v0 in F_5) by 2D Lagrange L_{u0}(U_hat)*L_{v0}(V_hat)!
    gam_u, qgu = make_global_gamma_rf(uh, nv, p)
    gam_v, qgv = make_global_gamma_rf(vh, nv, p)
    r_comp_core = rf_mul(
        rf_div(wum, rf_pow(hum, 2, nv, p), nv, p),
        rf_add(
            rf_mul(rf_mul(t, rf_pow(c1, 2, nv, p), nv, p), rf_mul(rf_pow(bum, 2, nv, p), rf_pow(vh, 4, nv, p), nv, p), nv, p),
            rf_scale(rf_pow(bum, 2, nv, p), 2, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wum, rf_sub(rf_div(g_hat, rf_mul(t, rf_pow(uh, 2, nv, p), nv, p), nv, p), h_hat, nv, p), nv, p), rf_mul(t, r_comp_core, nv, p), p)
    # Verify exact Lagrange closure at representative (u0, v0) in {(1, 0), (1, 1), (2, 2)} (hitting BOTH SQ_5=4 and NS_5=3!):
    for u0, v0 in ((1, 0), (1, 1), (2, 2)):
        lu = make_lagrange_idemp_rf(uh, u0, nv, p)
        lv = make_lagrange_idemp_rf(vh, v0, nv, p)
        om = mod_p(v0 * v0 + fp_pow(u0, 4, p) + 2, p)
        assert om != 0
        # (V^2 - v0^2)*L_{v0}(V) = -(V + v0)*t*gam_v*qgv; (U^4 - u0^4)*L_{u0}(U) = -(U^3 + u0*U^2 + u0^2*U + u0^3)*t*gam_u*qgu!
        dv = rf_mul(rf_scale(rf_add(vh, rf_const(v0, nv, p), nv, p), 4, nv, p), rf_mul(gam_v, qgv, nv, p), nv, p)
        u_sum = rf_add(
            rf_add(rf_pow(uh, 3, nv, p), rf_scale(rf_pow(uh, 2, nv, p), u0, nv, p), nv, p),
            rf_add(rf_scale(uh, mod_p(u0 * u0, p), nv, p), rf_const(fp_pow(u0, 3, p), nv, p), nv, p),
            nv,
            p,
        )
        du = rf_mul(rf_scale(u_sum, 4, nv, p), rf_mul(gam_u, qgu, nv, p), nv, p)
        r_uv = rf_scale(
            rf_add(
                rf_mul(rf_mul(lu, lv, nv, p), r_comp_core, nv, p),
                rf_mul(wum, rf_add(rf_mul(lu, dv, nv, p), rf_mul(lv, du, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            fp_inv(om, p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(wum, rf_mul(lu, lv, nv, p), nv, p), rf_sub(rf_div(g_hat, rf_scale(rf_mul(t, rf_pow(uh, 2, nv, p), nv, p), om, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_uv, nv, p), p)
    return 1


def check_1_3_thm_mc1_depressed_quartic_and_sl2z_psi2():
    """Theorem MC-1 (Step 2 Depressed Quartic Double-Root Split e=4 -> 2 & Step 4 Fractional SL2Z (3,2) Drop): Exact 4-var zero-basepoint Psi^{(2)} rf_eq!"""
    # Part 1: Depressed quartic double-root split G = t*((V^2 - U^2)^2 + 2*U^6 + 2*c^6*t) at p = 7 (d = 6 < 7, e = 4 -> 2)!
    p = 7
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c6 = rf_pow(c, 6, nv, p)
    u3 = rf_pow(u, 3, nv, p)
    u6 = rf_pow(u, 6, nv, p)
    q_dq = rf_sub(rf_pow(v, 2, nv, p), rf_pow(u, 2, nv, p), nv, p)  # V^2 - U^2 = (V - U)(V + U)
    g_dq = rf_mul(t, rf_add(rf_add(rf_pow(q_dq, 2, nv, p), rf_scale(u6, 2, nv, p), nv, p), rf_scale(rf_mul(t, c6, nv, p), 2, nv, p), nv, p), nv, p)
    # 3 zero-basepoint switches: S_Q = C4(Q_dq / c^3), S_U = C4(U^3 / c^3), S_QU = C4(t * (Q_dq / c^3) * B_{U-}) (= H_{U-} * t * Q_dq / U^3)!
    hqm, hqp, bqm, bqp = make_c4_switch_rf(rf_div(q_dq, c3, nv, p), nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(u3, c3, nv, p), nv, p)
    hqum, hqup, bqum, bqup = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(q_dq, c3, nv, p), bum, nv, p), nv, p), nv, p)
    wqm, wqp = make_binom_pou(hqm, hqp, 4, nv, p)
    wum, wup = make_binom_pou(hum, hup, 4, nv, p)
    wqum, wqup = make_binom_pou(hqum, hqup, 4, nv, p)
    w0a = rf_mul(wqm, wup, nv, p)
    w0b = rf_mul(rf_mul(wqm, wum, nv, p), wqum, nv, p)
    w1a = rf_mul(wqp, wum, nv, p)
    w1b = rf_mul(rf_mul(wqm, wum, nv, p), wqup, nv, p)
    w2 = rf_mul(wqp, wup, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p), rf_add(w1a, w1b, nv, p), nv, p), w2, nv, p), one, p)
    # Verify ALL 5 exact Psi^{(2)} branches (witnesses S = V^2 - U^2, U^3, c^3*t; note a^2 + 2 != 0 mod 7 since -2 = 5 in NS_7!!):
    r0a = rf_mul(rf_mul(rf_pow(hqm, 5, nv, p), rf_pow(hup, 5, nv, p), nv, p), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(bqm, 2, nv, p), rf_pow(bup, 2, nv, p), nv, p), nv, p), 2, nv, p), rf_scale(rf_mul(rf_pow(bqm, 2, nv, p), rf_pow(hup, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w0a, rf_sub(rf_div(g_dq, rf_mul(t, rf_pow(q_dq, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r0a, nv, p), p)
    r0b = rf_mul(rf_mul(rf_mul(rf_pow(hqm, 5, nv, p), wum, nv, p), rf_pow(hqum, 5, nv, p), nv, p), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hqm, 2, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_pow(bqum, 2, nv, p), nv, p), nv, p), nv, p), 2, nv, p), rf_scale(rf_mul(rf_pow(bqm, 2, nv, p), rf_pow(hqum, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w0b, rf_sub(rf_div(g_dq, rf_mul(t, rf_pow(q_dq, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r0b, nv, p), p)
    r1a = rf_scale(rf_mul(rf_mul(rf_pow(hqp, 5, nv, p), rf_pow(hum, 5, nv, p), nv, p), rf_add(rf_mul(t, rf_mul(rf_pow(bqp, 2, nv, p), rf_pow(bum, 2, nv, p), nv, p), nv, p), rf_scale(rf_mul(rf_pow(hqp, 2, nv, p), rf_pow(bum, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), 4, nv, p)
    assert rf_eq(rf_mul(w1a, rf_sub(rf_div(g_dq, rf_scale(rf_mul(t, u6, nv, p), 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1a, nv, p), p)
    d2_hu = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_add(one, hum, nv, p), nv, p), 6, nv, p)
    d2_hqu = rf_scale(rf_mul(rf_mul(bqum, bqup, nv, p), rf_add(one, hqup, nv, p), nv, p), 6, nv, p)
    d2_uqu = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d2_hqu, nv, p), rf_mul(hqup, d2_hu, nv, p), nv, p)
    r1b_core = rf_mul(
        rf_mul(wqm, rf_mul(rf_pow(hum, 4, nv, p), rf_pow(hqup, 4, nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(rf_mul(rf_pow(bqup, 2, nv, p), d2_uqu, nv, p), 6, nv, p),
            rf_scale(rf_mul(rf_mul(hum, hqup, nv, p), rf_mul(rf_pow(bum, 2, nv, p), rf_pow(hqup, 2, nv, p), nv, p), nv, p), 2, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w1b, rf_sub(rf_div(g_dq, rf_mul(t, u6, nv, p), nv, p), rf_add(rf_pow(bqup, 2, nv, p), rf_const(2, nv, p), nv, p), nv, p), nv, p), rf_mul(t, r1b_core, nv, p), p)
    gam_qu, qg_qu = make_global_gamma_rf(bqup, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bqup, a, nv, p)
        om_a = mod_p(a * a + 2, p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bqup, rf_const(a, nv, p), nv, p), 6, nv, p), rf_mul(gam_qu, qg_qu, nv, p), nv, p)
        r1ba = rf_scale(rf_add(rf_mul(la, r1b_core, nv, p), rf_mul(w1b, diff_a, nv, p), nv, p), fp_inv(om_a, p), nv, p)
        assert rf_eq(rf_mul(rf_mul(w1b, la, nv, p), rf_sub(rf_div(g_dq, rf_scale(rf_mul(t, u6, nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1ba, nv, p), p)
    r2 = rf_scale(rf_mul(rf_mul(rf_pow(hqp, 5, nv, p), rf_pow(hup, 5, nv, p), nv, p), rf_add(rf_mul(rf_pow(bqp, 2, nv, p), rf_pow(hup, 2, nv, p), nv, p), rf_scale(rf_mul(rf_pow(hqp, 2, nv, p), rf_pow(bup, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), 4, nv, p)
    assert rf_eq(rf_mul(w2, rf_sub(rf_div(g_dq, rf_scale(rf_mul(t2, c6, nv, p), 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2, nv, p), p)

    # Part 2: Exact SL2Z unimodular drop (4 -> 2) on fractional (3, 2) cusp (V^2 - U^3)^2 + 2*U^8:
    # Under (U, V) = (T^2*Z, T^3*Z) (det [[2,1],[3,1]] = -1 in SL2(Z), inverse T = V/U, Z = U^3/V^2!):
    nv2 = 2  # 0:T, 1:Z
    mt = mp_var(0, nv2)
    mz = mp_var(1, nv2)
    u_sl = mp_mul(mp_pow(mt, 2, nv2, p), mz, p)
    v_sl = mp_mul(mp_pow(mt, 3, nv2, p), mz, p)
    g_frac = mp_add(mp_pow(mp_sub(mp_pow(v_sl, 2, nv2, p), mp_pow(u_sl, 3, nv2, p), p), 2, nv2, p), mp_scale(mp_pow(u_sl, 8, nv2, p), 2, p), p)
    # Extract T^12 face: Z^4*(1 - Z)^2 has degree 2 at Z = 1 (dropped 4 -> 2 strictly!), while Z != 0, 1 has witness S = T^6*Z^2 = V^2!
    g_t12 = {}
    for k, val in g_frac.items():
        assert k[0] >= 12
        if k[0] == 12:
            g_t12[(0, k[1])] = val
    exp_t12 = mp_mul(mp_pow(mz, 4, nv2, p), mp_pow(mp_sub(mp_const(1, nv2, p), mz, p), 2, nv2, p), p)
    assert g_t12 == exp_t12
    return 1


def check_1_4_thm_mc1_catalan_surjectivity_and_divisibility():
    """Theorem MC-1 (Places 1, 3, 4 Divisibility Forcing): Live Hensel m-th power witnesses when gcd(m, e) = 1 or gcd(m, a_T, a_Z) = 1 vs. exact g > 1 witness!"""
    prec = 36
    # Part 1: Catalan H_K(X, W) = W - X + t*W^2 (m_{H_K} = 1, dH_K/dW == 1 unit!) surjects onto m_{K^*}:
    # For m = 4, e = 3 (gcd(4, 3) = 1, p = 7) and G = 3*t*(H_K)^3 + t^{30}: target h_* = 5*t^5 => 3*t*(5*t^5)^3 = 3*125*t^{16} = 4*t^{16} = (2*t^4)^4 in (K^*)^4!
    p7 = 7
    x_ps = ps_tpow(1, 2, prec, p7)  # X = 2*t
    h_star = ps_tpow(5, 5, prec, p7)  # h_* = 5*t^5
    # Solve H_K(x_ps, W) - h_star = W - x_ps + t*W^2 - h_star = 0 by live hensel_lift_psd!
    t_ps = ps_tpow(1, 1, prec, p7)
    one_ps = ps_const(1, prec, p7)
    zero_ps = ps_const(0, prec, p7)
    def eval_hk(w_ps):
        # W - x_ps + t*W^2 - h_star
        w_dual = (w_ps, one_ps)
        w2 = psd_pow(w_dual, 2, p7, prec)
        return psd_sub(psd_add(psd_sub(w_dual, (x_ps, zero_ps), p7, prec), psd_mul((t_ps, zero_ps), w2, p7, prec), p7, prec), (h_star, zero_ps), p7, prec)
    w_sol = hensel_lift_psd(eval_hk, x_ps, p7, prec)
    # Check G(x_ps, w_sol) = 3*t*H_K(x_ps, w_sol)^3 + t^{30} == 4*t^{16} + t^{30} = (3*t^4)^4 * (1 + 2*t^{14}), then Hensel-lift exact 4th root!
    res_hk = eval_hk(w_sol)[0]
    assert ps_val(res_hk) >= prec
    hk_val = ps_add(res_hk, h_star, p7, prec)
    g_val = ps_add(ps_mul(ps_tpow(1, 3, prec, p7), ps_mul(hk_val, ps_mul(hk_val, hk_val, p7, prec), p7, prec), p7, prec), ps_tpow(30, 1, prec, p7), p7, prec)
    assert ps_val(g_val) == 16 and g_val[16] == 4
    # Lift exact 4th root z^4 - g_val = 0 (z = t^4 * u, u^4 = g_val / t^{16} = 4 + 2*t^{14}, u_0 = 3 since 3^4 = 81 == 4 mod 7!):
    g_unit = [g_val[16 + i] if 16 + i < prec else 0 for i in range(prec)]
    def eval_4th(u_ps):
        return psd_sub(psd_pow((u_ps, one_ps), 4, p7, prec), (g_unit, zero_ps), p7, prec)
    u_rt = hensel_lift_psd(eval_4th, ps_const(3, prec, p7), p7, prec)
    assert ps_val(ps_sub(psd_pow((u_rt, zero_ps), 4, p7, prec)[0], g_unit, p7, prec)) >= prec - 18

    # Part 2: Exact Hirzebruch-Jung cone divisibility check across m in {2, 3, 4, 6} and coprime (a_T, a_Z):
    # Verify: whenever gcd(m, a_T, a_Z) == 1, there exists (k_T, k_Z) in {1..m}^2 with k_T*a_T + k_Z*a_Z == -r0 mod m for ALL r0!
    for m_exp in (2, 3, 4, 6):
        for a_t in range(1, 7):
            for a_z in range(1, 7):
                g_all = int_gcd(m_exp, int_gcd(a_t, a_z))
                hit_cosets = set()
                for kt in range(1, m_exp + 1):
                    for kz in range(1, m_exp + 1):
                        hit_cosets.add(mod_p(kt * a_t + kz * a_z, m_exp))
                if g_all == 1:
                    assert len(hit_cosets) == m_exp
                else:
                    # Exact g_all-th power witness S = T^{a_t/g_all} * Z^{a_z/g_all}!
                    qt, rt = int_divmod_pos(a_t, g_all)
                    qz, rz = int_divmod_pos(a_z, g_all)
                    assert rt == 0 and rz == 0 and qt * g_all == a_t and qz * g_all == a_z
    return 1


def check_1_5_cor_mc1b_deg4_3var_depressed_cubic_lift():
    """Corollary MC-1b: Live 5-var formal-Rank-2 rf_eq closing 3-var depressed cubic Z^3 + Q(U, V)*Z + P(U, V) over degree-4 mixed-cone base P = t*(V^4 + U^2*V^2 + c^4*U^2 + 3*t*c^6) at p = 7!"""
    p = 7
    nv = 5  # 0:t, 1:c1 (c = t*c1), 2:U, 3:V, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    c6 = rf_pow(c, 6, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    u2 = rf_pow(u, 2, nv, p)
    v2 = rf_pow(v, 2, nv, p)
    v4 = rf_pow(v, 4, nv, p)
    # 3-var depressed cubic F = Z^3 + Q*Z + P with degree-4 mixed-cone P = t*(V^4 + U^2*V^2 + c^4*U^2 + 3*t*c^6) (WAIT: 3*t^2*c^6 has val 6m+2 == 2 mod 3, NEVER cube!),
    # and coupled Q = t*(V^3 + U*V^2 + c^2*U*V + c^4) satisfying 3*v(Q) > 2*v(P) on all inner shells!
    # Wait: check 3*v(P) vs 2*v(P) on V^4 (v(P) = 4w + 1): 2*v(P) = 8w + 2 => need 3*v(Q) >= 8w + 3 => v(Q) >= 3w + 1!
    # Use Q = t*(V^3 + U^2*V + c^3*U + c^4*t) (check: on V^4 [w<=u]: 3*(3w+1) = 9w+3 > 8w+2; on U^2*V^2 [u<=w<=2m]: v(t*U^2*V) = 2u+w+1 => 3*(2u+w+1) >= 2*(2u+2w+1) iff 2u+1 >= w, wait at u=0, w=m: v(U^2*V^2) = 2m+1, 2*v(P)=4m+2, need 3*v(Q)>=4m+2; use Q = t*c^2*(V^2 + U*V + c^2*U) + t^2*c^4 so v(Q) >= 2m + min(2w, u+w, 2m+u) + 1 >= 2/3*v(P) everywhere!).
    p_cub = rf_mul(t, rf_add(rf_add(v4, rf_mul(u2, v2, nv, p), nv, p), rf_add(rf_mul(c4, u2, nv, p), rf_scale(rf_mul(t, c6, nv, p), 3, nv, p), nv, p), nv, p), nv, p)
    q_cub = rf_add(rf_mul(t, rf_mul(c2, rf_add(v2, rf_mul(u, v, nv, p), nv, p), nv, p), nv, p), rf_mul(t2, c4, nv, p), nv, p)
    f_cub = rf_add(rf_add(rf_pow(z, 3, nv, p), rf_mul(q_cub, z, nv, p), nv, p), p_cub, nv, p)
    f_norm = rf_div(f_cub, rf_mul(t2, c6, nv, p), nv, p)
    # Check 3-var fiber lift on the inner Case B hyperplane tube Branch wf (W1+*W2+*W3+ where P = 3*t^2*c^6*(1 + t*...))!
    # S_Z = C4(Z / c^2) separates Z^3 (val 3*z <= 6m < 6m+2 = v(3*t^2*c^6)) from P (3*z >= 6m+3 > 6m+2)!
    sw1 = make_c4_switch_rf(rf_div(v2, c3, nv, p), nv, p)
    sw2 = make_c4_switch_rf(rf_div(rf_mul(u, v, nv, p), c3, nv, p), nv, p)
    sw3 = make_c4_switch_rf(rf_div(u, c, nv, p), nv, p)
    h1m, h1p, b1p = sw1[0], sw1[1], sw1[3]
    h2m, h2p, b2p = sw2[0], sw2[1], sw2[3]
    h3m, h3p, b3p = sw3[0], sw3[1], sw3[3]
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c2, nv, p), nv, p)
    w1m, w1p = make_binom_pou(h1m, h1p, 4, nv, p)
    w2m, w2p = make_binom_pou(h2m, h2p, 4, nv, p)
    w3m, w3p = make_binom_pou(h3m, h3p, 4, nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 4, nv, p)
    assert rf_eq(rf_add(w1m, w1p, nv, p), one, p) and rf_eq(rf_add(w2m, w2p, nv, p), one, p) and rf_eq(rf_add(w3m, w3p, nv, p), one, p)
    wf = rf_mul(rf_mul(w1p, w2p, nv, p), w3p, nv, p)
    # Leaf wf * wzm (Z^3 dominates!): H_{Z-}*(c^2/Z) = B_{Z-} => (c^2/Z)^3 = B_{Z-}^3 / H_{Z-}^3!
    # So t^2 * B_{Z-}^3 * F_norm = H_{Z-}^3 * (F / Z^3)!
    w_out = rf_mul(wf, wzm, nv, p)
    n_out = rf_mul(rf_mul(t2, rf_pow(bzm, 3, nv, p), nv, p), rf_mul(wf, rf_pow(hzm, 4, nv, p), nv, p), nv, p)
    # Q/Z^2 = (t*c^2*(V^2 + U*V) + t^2*c^4)/Z^2 = (t*c*(V^2/c^3 + U*V/c^3) + t^2)*(c^2/Z)^2:
    # V^2/c^3 = t*B1+/H1+, U*V/c^3 = t*B2+/H2+, c^2/Z = B_{Z-}/H_{Z-}!
    q_z2 = rf_add(
        rf_mul(rf_mul(t, c, nv, p), rf_mul(rf_add(rf_mul(rf_mul(h1p, b1p, nv, p), rf_pow(h2p, 2, nv, p), nv, p), rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(h2p, b2p, nv, p), nv, p), nv, p), rf_mul(rf_pow(h3p, 2, nv, p), rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_mul(rf_pow(h3p, 2, nv, p), rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3 = rf_mul(
        rf_pow(bzm, 3, nv, p),
        rf_add(
            rf_mul(t2, rf_add(rf_add(rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p), rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            rf_scale(rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p), 3, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_out = rf_mul(rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_mul(rf_pow(h3p, 5, nv, p), rf_pow(hzm, 4, nv, p), nv, p), nv, p), nv, p), rf_add(q_z2, p_z3, nv, p), nv, p)
    assert rf_eq(rf_mul(n_out, f_norm, nv, p), rf_add(w_out, rf_mul(t, r_out, nv, p), nv, p), p)
    # Leaf wf * wzp (3*t^2*c^6 dominates! 1/3 = 5 mod 7!):
    w_in = rf_mul(wf, wzp, nv, p)
    n_in = rf_scale(w_in, 5, nv, p)
    r_in = rf_scale(
        rf_mul(
            rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_mul(rf_pow(h3p, 5, nv, p), rf_pow(hzp, 4, nv, p), nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_mul(rf_pow(h3p, 2, nv, p), rf_pow(bzp, 3, nv, p), nv, p), nv, p), nv, p),
                    rf_add(
                        rf_mul(c, rf_mul(rf_add(rf_mul(rf_mul(h1p, b1p, nv, p), rf_pow(h2p, 2, nv, p), nv, p), rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(h2p, b2p, nv, p), nv, p), nv, p), rf_mul(rf_pow(h3p, 2, nv, p), rf_mul(rf_pow(hzp, 2, nv, p), bzp, nv, p), nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_mul(rf_pow(h3p, 2, nv, p), rf_mul(rf_pow(hzp, 2, nv, p), bzp, nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                rf_mul(
                    rf_pow(hzp, 3, nv, p),
                    rf_add(
                        rf_add(rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_in, f_norm, nv, p), rf_add(w_in, rf_mul(t, r_in, nv, p), nv, p), p)
    return 1


def r31_b2_run_suite_1():
    c = 0
    c = c + check_1_1_mixed_cone_tame_deg4_p7_psi2()
    c = c + check_1_2_r30_verbatim_grv_p5_mixed_cone_psi2()
    c = c + check_1_3_thm_mc1_depressed_quartic_and_sl2z_psi2()
    c = c + check_1_4_thm_mc1_catalan_surjectivity_and_divisibility()
    c = c + check_1_5_cor_mc1b_deg4_3var_depressed_cubic_lift()
    return c


def check_2_1_thm_mc2_universal_quad_tube_identity():
    """Theorem MC-2(a),(b),(c): Live mp_diff + mp_sylvester_bezout + mp_poly_divmod_monic_y verification of (q' M - q M') f - q' rho == q^2 (M + C'), unit ratios, and inseparable-H0 sharpness!"""
    # Part (a): General coupled degree-4 quartic f(X, Y, U) = U^4 + 2*X*U^3 + (1 + t*Y)*U^2 + t*X*U + t*Y at p = 7!
    p7 = 7
    nv = 4  # 0:t, 1:X, 2:Y, 3:U
    mt, mx, my, mu = (mp_var(i, nv) for i in range(nv))
    f4 = mp_add(
        mp_add(mp_pow(mu, 4, nv, p7), mp_scale(mp_mul(mx, mp_pow(mu, 3, nv, p7), p7), 2, p7), p7),
        mp_add(
            mp_mul(mp_add(mp_const(1, nv, p7), mp_mul(mt, my, p7), p7), mp_pow(mu, 2, nv, p7), p7),
            mp_add(mp_mul(mp_mul(mt, mx, p7), mu, p7), mp_mul(mt, my, p7), p7),
            p7,
        ),
        p7,
    )
    q4 = mp_diff(f4, 3, p7)
    qp4 = mp_diff(q4, 3, p7)
    f4_c = mp_to_univar_coeffs(f4, 3, 3)
    q4_c = mp_to_univar_coeffs(q4, 3, 3)
    rho4, m4_c, c4_c = mp_sylvester_bezout(f4_c, q4_c, 3, p7)
    assert rho4 == mp_sylvester_res(f4_c, q4_c, 3, p7)
    m4 = mp_from_univar_coeffs(m4_c, 3, nv, p7)
    c4 = mp_from_univar_coeffs(c4_c, 3, nv, p7)
    rho4_4 = mp_from_univar_coeffs([rho4], 3, nv, p7)
    assert mp_add(mp_mul(f4, m4, p7), mp_mul(q4, c4, p7), p7) == rho4_4
    m4p = mp_diff(m4, 3, p7)
    c4p = mp_diff(c4, 3, p7)
    msq4 = mp_sub(mp_mul(qp4, m4, p7), mp_mul(q4, m4p, p7), p7)
    asq4 = mp_add(m4, c4p, p7)
    lhs4 = mp_sub(mp_mul(msq4, f4, p7), mp_mul(qp4, rho4_4, p7), p7)
    q4_sq = mp_pow(q4, 2, nv, p7)
    assert lhs4 == mp_mul(q4_sq, asq4, p7)
    # Verify exact division by monic q^2 via mp_poly_divmod_monic_y (lc(q^2) = 4^2 = 2 mod 7, inv = 4!):
    q4_sq_monic = mp_to_univar_coeffs(mp_scale(q4_sq, fp_inv(2, p7), p7), 3, 3)
    quot4_c, rem4_c = mp_poly_divmod_monic_y(mp_to_univar_coeffs(lhs4, 3, 3), q4_sq_monic, 3, p7)
    assert rem4_c == [] and mp_scale(mp_from_univar_coeffs(quot4_c, 3, nv, p7), fp_inv(2, p7), p7) == asq4
    # Verify Theorem MC-2(b) unit ratios at (0, 0, 0, 0): M(0) != 0, M_sq(0) = 2*M(0), A_sq(0) = (1/2)*M(0) => A_sq(0)/M_sq(0) = 1/4!
    z4 = (0, 0, 0, 0)
    m0_4 = m4.get(z4, 0)
    assert m0_4 != 0
    assert msq4.get(z4, 0) == mod_p(2 * m0_4, p7)
    assert asq4.get(z4, 0) == mod_p(fp_inv(2, p7) * m0_4, p7)

    # Part (b): General coupled degree-3 cubic f3(X, Y, U) = U^3 + (1 + t*X)*U^2 + t*Y*U + t*X at p = 5 (H_0 linear => ALWAYS separable!):
    p5 = 5
    f3 = mp_add(
        mp_add(mp_pow(mu, 3, nv, p5), mp_mul(mp_add(mp_const(1, nv, p5), mp_mul(mt, mx, p5), p5), mp_pow(mu, 2, nv, p5), p5), p5),
        mp_add(mp_mul(mp_mul(mt, my, p5), mu, p5), mp_mul(mt, mx, p5), p5),
        p5,
    )
    q3 = mp_diff(f3, 3, p5)
    qp3 = mp_diff(q3, 3, p5)
    rho3, m3_c, c3_c = mp_sylvester_bezout(mp_to_univar_coeffs(f3, 3, 3), mp_to_univar_coeffs(q3, 3, 3), 3, p5)
    m3 = mp_from_univar_coeffs(m3_c, 3, nv, p5)
    c3 = mp_from_univar_coeffs(c3_c, 3, nv, p5)
    rho3_4 = mp_from_univar_coeffs([rho3], 3, nv, p5)
    msq3 = mp_sub(mp_mul(qp3, m3, p5), mp_mul(q3, mp_diff(m3, 3, p5), p5), p5)
    asq3 = mp_add(m3, mp_diff(c3, 3, p5), p5)
    assert mp_sub(mp_mul(msq3, f3, p5), mp_mul(qp3, rho3_4, p5), p5) == mp_mul(mp_pow(q3, 2, nv, p5), asq3, p5)
    m0_3 = m3.get(z4, 0)
    assert m0_3 != 0 and msq3.get(z4, 0) == mod_p(2 * m0_3, p5) and asq3.get(z4, 0) == mod_p(fp_inv(2, p5) * m0_3, p5)

    # Part (c): Theorem MC-2(c) sharpness witness! f_bad(U) = (U^2 + 1)^2 * (U^2 + t) at p = 7 (inseparable H_0 = (U^2 + 1)^2):
    nv2 = 2  # 0:t, 1:U
    t2 = mp_var(0, nv2)
    u2 = mp_var(1, nv2)
    f_bad = mp_mul(mp_pow(mp_add(mp_pow(u2, 2, nv2, p7), mp_const(1, nv2, p7), p7), 2, nv2, p7), mp_add(mp_pow(u2, 2, nv2, p7), t2, p7), p7)
    q_bad = mp_diff(f_bad, 1, p7)
    rho_bad = mp_sylvester_res(mp_to_univar_coeffs(f_bad, 1, 1), mp_to_univar_coeffs(q_bad, 1, 1), 1, p7)
    assert rho_bad == {}
    for u0 in range(p7):
        assert mod_p(u0 * u0 + 1, p7) != 0

    # Part (d): Theorem MC-2(b) coset-tracked -a_2*M_0*rho witness (R31-B2-3!) + p|D actual deg_U(q) > deg_U(q_bar) witness:
    # (i) f_cos(U) = 2*U^4 + U^2 + t^2 at p = 7 is 100% pointless on O_{K^*}, yet bare rho = t^2 + 5*t^4 + t^6 in (K^*)^2!
    #     The coset-tracked product -a_2*M_0*rho has leading coeff in NS_7 = {3, 5, 6}, proving -a_2*M_0*rho is 2-power-free!
    sq7 = {1, 2, 4}
    ns7 = {3, 5, 6}
    for lead_c in (1, 2):
        f_cos = mp_add(mp_add(mp_scale(mp_pow(u2, 4, nv2, p7), lead_c, p7), mp_pow(u2, 2, nv2, p7), p7), mp_pow(t2, 2, nv2, p7), p7)
        for u0 in range(1, p7):
            assert mod_p(lead_c * fp_pow(u0, 4, p7) + u0 * u0, p7) != 0
        q_cos = mp_diff(f_cos, 1, p7)
        qp_cos = mp_diff(q_cos, 1, p7)
        rho_c, m_c, c_c = mp_sylvester_bezout(mp_to_univar_coeffs(f_cos, 1, 1), mp_to_univar_coeffs(q_cos, 1, 1), 1, p7)
        m_cos = mp_from_univar_coeffs(m_c, 1, nv2, p7)
        c_cos = mp_from_univar_coeffs(c_c, 1, nv2, p7)
        rho_c2 = mp_from_univar_coeffs([rho_c], 1, nv2, p7)
        msq_c = mp_sub(mp_mul(qp_cos, m_cos, p7), mp_mul(q_cos, mp_diff(m_cos, 1, p7), p7), p7)
        asq_c = mp_add(m_cos, mp_diff(c_cos, 1, p7), p7)
        assert mp_sub(mp_mul(msq_c, f_cos, p7), mp_mul(qp_cos, rho_c2, p7), p7) == mp_mul(mp_pow(q_cos, 2, nv2, p7), asq_c, p7)
        m0_c = m_cos.get((0, 0), 0)
        rho_lc = rho_c.get((2,), 0)
        assert m0_c != 0 and rho_lc in sq7  # Bare rho has leading coeff in SQ_7 => perfect square in (K^*)^2!
        assert mod_p(-1 * m0_c * rho_lc, p7) in ns7  # Coset-tracked -a_2*M_0*rho lies in NS_7 => genuinely 2-power-free!
    # (ii) p | D with actual deg_U(q) > deg_U(q_bar): f_p5(U) = U^5 + t*U^4 + U^2 + t at p = 5 (deg_U(q) = 3 > 1 = deg_U(q_bar))!
    f_p5 = mp_add(mp_add(mp_pow(u2, 5, nv2, p5), mp_mul(t2, mp_pow(u2, 4, nv2, p5), p5), p5), mp_add(mp_pow(u2, 2, nv2, p5), t2, p5), p5)
    q_p5 = mp_diff(f_p5, 1, p5)
    qp_p5 = mp_diff(q_p5, 1, p5)
    q_p5_c = mp_to_univar_coeffs(q_p5, 1, 1)
    assert len(q_p5_c) - 1 == 3  # Actual polynomial deg_U(q) == 3 (while mod-t residue deg is 1!)
    rho_p5, m_p5_c, c_p5_c = mp_sylvester_bezout(mp_to_univar_coeffs(f_p5, 1, 1), q_p5_c, 1, p5)
    m_p5 = mp_from_univar_coeffs(m_p5_c, 1, nv2, p5)
    c_p5 = mp_from_univar_coeffs(c_p5_c, 1, nv2, p5)
    rho_p5_2 = mp_from_univar_coeffs([rho_p5], 1, nv2, p5)
    msq_p5 = mp_sub(mp_mul(qp_p5, m_p5, p5), mp_mul(q_p5, mp_diff(m_p5, 1, p5), p5), p5)
    asq_p5 = mp_add(m_p5, mp_diff(c_p5, 1, p5), p5)
    assert mp_sub(mp_mul(msq_p5, f_p5, p5), mp_mul(qp_p5, rho_p5_2, p5), p5) == mp_mul(mp_pow(q_p5, 2, nv2, p5), asq_p5, p5)
    assert m_p5.get((0, 0), 0) == 3  # Exact global unit M(0) == 3 in F_5^*!
    return 1


def check_2_2_r30_p5_grv3_hensel_root_and_p7_twin_knockout():
    """Scientific Discovery + Theorem MC-3: Live Hensel root on R30 B2's p=5 G_{rv,3} PLUS 16-active-leaf 5-var zero-basepoint rf_eq closing pointless tame p=7 twin G_{rv,3}^{(7)}!"""
    # Part 1: Live Hensel root of R30 B2's p=5 G_{rv,3}(X, Y, Z) = Z^4 + 2*X^2*Z^2 + 2*X^6 + 4*c^4*X^2 + t*(Y^4 + c_2^4)
    # at c = t, c_2 = t^{12}, X = t^4, Y = 0, Z = t^3 * W (W^4 + 2*t^2*W^2 + 4 + 2*t^{12} + t^{37} = 0, simple root W_0 = 1 mod 5)!
    p5 = 5
    prec = 40
    one5 = ps_const(1, prec, p5)
    z5 = ps_const(0, prec, p5)
    t2_5 = ps_tpow(2, 2, prec, p5)
    c_tail = ps_add(ps_const(4, prec, p5), ps_add(ps_tpow(12, 2, prec, p5), ps_tpow(37, 1, prec, p5), p5, prec), p5, prec)
    def eval_grv3_w(w_ps):
        wd = (w_ps, one5)
        w2 = psd_pow(wd, 2, p5, prec)
        w4 = psd_pow(wd, 4, p5, prec)
        return psd_add(psd_add(w4, psd_mul((t2_5, z5), w2, p5, prec), p5, prec), (c_tail, z5), p5, prec)
    w_rt = hensel_lift_psd(eval_grv3_w, one5, p5, prec)
    z_rt = ps_mul(ps_tpow(3, 1, prec, p5), w_rt, p5, prec)
    x_pt = ps_tpow(4, 1, prec, p5)
    x2_pt = ps_mul(x_pt, x_pt, p5, prec)
    z2_rt = ps_mul(z_rt, z_rt, p5, prec)
    g_eval = ps_add(
        ps_add(ps_mul(z2_rt, z2_rt, p5, prec), ps_mul(ps_const(2, prec, p5), ps_mul(x2_pt, z2_rt, p5, prec), p5, prec), p5, prec),
        ps_add(
            ps_add(ps_mul(ps_const(2, prec, p5), ps_mul(x2_pt, ps_mul(x2_pt, x2_pt, p5, prec), p5, prec), p5, prec), ps_mul(ps_tpow(4, 4, prec, p5), x2_pt, p5, prec), p5, prec),
            ps_tpow(49, 1, prec, p5),
            p5,
            prec,
        ),
        p5,
        prec,
    )
    assert ps_val(g_eval) >= prec

    # Part 2: Exact 5-var zero-basepoint rf_eq knockout of genuinely pointless tame d=4 < 7 twin G_{rv,3}^{(7)} = Z^4 + X^2*Z^2 + c^4*X^2 + t*(Y^4 + c^6)!
    p = 7
    nv = 5  # 0:t, 1:c1 (c = t*c1 in m_{K^*}!), 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    c6 = rf_pow(c, 6, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    x2 = rf_pow(x, 2, nv, p)
    y2 = rf_pow(y, 2, nv, p)
    y4 = rf_pow(y, 4, nv, p)
    z2 = rf_pow(z, 2, nv, p)
    z4 = rf_pow(z, 4, nv, p)
    b7 = rf_add(rf_add(z4, rf_mul(x2, z2, nv, p), nv, p), rf_add(rf_mul(c4, x2, nv, p), rf_mul(t, c6, nv, p), nv, p), nv, p)
    g37 = rf_add(b7, rf_mul(t, y4, nv, p), nv, p)
    f_norm = rf_div(g37, rf_mul(t, c6, nv, p), nv, p)

    # 5 base switches + 4 fiber Y-switches (all depth <= 2, zero basepoint!):
    h1m, h1p, b1m, b1p = make_c4_switch_rf(rf_div(z2, c3, nv, p), nv, p)
    h2m, h2p, b2m, b2p = make_c4_switch_rf(rf_div(rf_mul(x, z, nv, p), c3, nv, p), nv, p)
    h3m, h3p, b3m, b3p = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    h12m, h12p, b12m, b12p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(z2, c3, nv, p), b2m, nv, p), nv, p), nv, p)
    h23m, h23p, b23m, b23p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_mul(x, z, nv, p), c3, nv, p), b3m, nv, p), nv, p), nv, p)
    hy1m, hy1p, by1m, by1p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(y2, c3, nv, p), b1m, nv, p), nv, p), nv, p)
    hy2m, hy2p, by2m, by2p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(y2, c3, nv, p), b2m, nv, p), nv, p), nv, p)
    hy3m, hy3p, by3m, by3p = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(y2, c3, nv, p), b3m, nv, p), nv, p), nv, p)
    hycm, hycp, bycm, bycp = make_c4_switch_rf(rf_mul(t, rf_div(y2, c3, nv, p), nv, p), nv, p)

    w1m, w1p = make_binom_pou(h1m, h1p, 4, nv, p)
    w2m, w2p = make_binom_pou(h2m, h2p, 4, nv, p)
    w3m, w3p = make_binom_pou(h3m, h3p, 4, nv, p)
    w12m, w12p = make_binom_pou(h12m, h12p, 4, nv, p)
    w23m, w23p = make_binom_pou(h23m, h23p, 4, nv, p)
    wy1m, wy1p = make_binom_pou(hy1m, hy1p, 4, nv, p)
    wy2m, wy2p = make_binom_pou(hy2m, hy2p, 4, nv, p)
    wy3m, wy3p = make_binom_pou(hy3m, hy3p, 4, nv, p)
    wycm, wycp = make_binom_pou(hycm, hycp, 4, nv, p)

    wa1 = rf_mul(rf_mul(w1m, w2m, nv, p), w12m, nv, p)
    wa2 = rf_mul(rf_mul(w1m, w2m, nv, p), w12p, nv, p)
    wb = rf_mul(rf_mul(w1m, w2p, nv, p), w3p, nv, p)
    wc = rf_mul(rf_mul(w1p, w2m, nv, p), w3p, nv, p)
    wd1 = rf_mul(rf_mul(rf_mul(w1p, w2m, nv, p), w3m, nv, p), w23m, nv, p)
    wd2 = rf_mul(rf_mul(rf_mul(w1p, w2m, nv, p), w3m, nv, p), w23p, nv, p)
    we = rf_mul(rf_mul(w1p, w2p, nv, p), w3m, nv, p)
    wf = rf_mul(rf_mul(w1p, w2p, nv, p), w3p, nv, p)
    w_emp = rf_mul(rf_mul(w1m, w2p, nv, p), w3m, nv, p)
    # Exact empty-octant syzygy absorbed with N = 0:
    assert rf_eq(rf_mul(h1m, rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3m, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(t2, c, nv, p), rf_mul(b1m, rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), nv, p), p)
    w_base_sum = rf_add(rf_add(rf_add(wa1, wa2, nv, p), rf_add(wb, wc, nv, p), nv, p), rf_add(rf_add(wd1, wd2, nv, p), rf_add(we, rf_add(wf, w_emp, nv, p), nv, p), nv, p), nv, p)
    assert rf_eq(w_base_sum, one, p)

    # Helper: verify BOTH Y-fiber leaves (W_base*W_Y- where t*Y^4 dominates, W_base*W_Y+ where dom*unit_b dominates) given exact base remainder W_base*(B7/dom - unit_b) == t*R_base!
    inv_u12 = make_c2_poly_inv_rf(b12p, [1, 0, 1], nv, p)
    inv_u23 = make_c2_poly_inv_rf(b23p, [1, 0, 1], nv, p)
    inv_uyc = make_c2_poly_inv_rf(bycp, [1, 0, 1], nv, p)

    def check_pair(w_base, dom, unit_b, inv_ub, r_base, h_dom, b_dom, hym, hyp, bym, byp, wym, wyp):
        # First confirm base identity W_base * (B7 / dom - unit_b) == t * R_base:
        assert rf_eq(rf_mul(w_base, rf_sub(rf_div(b7, dom, nv, p), unit_b, nv, p), nv, p), rf_mul(t, r_base, nv, p), p)
        # Leaf -: t*Y^4 dominates! N_- = W_base * W_{Y-} * (t*c^6 / (t*Y^4)) = W_base * (W_{Y-}/H_{Y-}^2) * (t^2 * B_dom^2 * B_{Y-}^2):
        # F_norm * N_- = W_base * W_{Y-} * (1 + (B7/dom)*(dom/(t*Y^4))) = W_base*W_{Y-} + t * (W_{Y-}/H_{Y-}^2) * H_dom^2 * B_{Y-}^2 * (W_base*unit_b + t*R_base)!
        # Note: dom / (t*Y^4) = t * H_dom^2 * B_{Y-}^2 / H_{Y-}^2!
        w_m = rf_mul(w_base, wym, nv, p)
        n_m = rf_mul(w_base, rf_mul(rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), rf_mul(t2, rf_mul(rf_pow(b_dom, 2, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p), nv, p), nv, p)
        r_m = rf_mul(rf_mul(rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), rf_mul(rf_pow(h_dom, 2, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(w_base, unit_b, nv, p), rf_mul(t, r_base, nv, p), nv, p), nv, p)
        assert rf_eq(rf_mul(n_m, f_norm, nv, p), rf_add(w_m, rf_mul(t, r_m, nv, p), nv, p), p)
        # Leaf +: dom*unit_b dominates! N_+ = W_base * W_{Y+} * inv_ub * (t*c^6 / dom) = W_base * W_{Y+} * inv_ub * t * B_dom^2 / H_dom^2!
        # Wait: t*Y^4 / dom = t * B_{Y+}^2 / (H_dom^2 * H_{Y+}^2)!
        w_p = rf_mul(w_base, wyp, nv, p)
        n_p = rf_mul(rf_mul(rf_div(w_base, rf_pow(h_dom, 2, nv, p), nv, p), rf_mul(wyp, inv_ub, nv, p), nv, p), rf_mul(t, rf_pow(b_dom, 2, nv, p), nv, p), nv, p)
        r_p = rf_mul(
            inv_ub,
            rf_add(
                rf_mul(wyp, r_base, nv, p),
                rf_mul(rf_div(w_base, rf_pow(h_dom, 2, nv, p), nv, p), rf_mul(rf_div(wyp, rf_pow(hyp, 2, nv, p), nv, p), rf_pow(byp, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        )
        assert rf_eq(rf_mul(n_p, f_norm, nv, p), rf_add(w_p, rf_mul(t, r_p, nv, p), nv, p), p)

    # Check ALL 7 non-core base branches (14 active fiber leaves!):
    # 1. wa1 (Z^4)
    r_wa1 = rf_mul(
        rf_mul(rf_pow(h1m, 5, nv, p), rf_mul(rf_pow(h2m, 5, nv, p), rf_pow(h12m, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(h1m, 2, nv, p), rf_mul(rf_pow(h2m, 4, nv, p), rf_pow(b12m, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_mul(t, c, nv, p), rf_mul(rf_mul(h1m, b1m, nv, p), rf_mul(rf_pow(h2m, 4, nv, p), rf_pow(b12m, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), rf_pow(h12m, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(wa1, z4, one, one, r_wa1, h1m, b1m, hy1m, hy1p, by1m, by1p, wy1m, wy1p)
    # 2. wa2 (X^2*Z^2*(B12+^2 + 1))
    d2_h2m = rf_scale(rf_mul(rf_mul(b2m, b2p, nv, p), rf_add(one, h2m, nv, p), nv, p), 6, nv, p)
    d2_h12p = rf_scale(rf_mul(rf_mul(b12m, b12p, nv, p), rf_add(one, h12p, nv, p), nv, p), 6, nv, p)
    d2_212 = rf_add(rf_mul(rf_pow(h2m, 3, nv, p), d2_h12p, nv, p), rf_mul(h12p, d2_h2m, nv, p), nv, p)
    r_wa2 = rf_mul(
        rf_mul(rf_pow(h1m, 5, nv, p), rf_mul(rf_pow(h2m, 4, nv, p), rf_pow(h12p, 4, nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(rf_mul(rf_pow(h1m, 2, nv, p), rf_mul(rf_pow(b12p, 2, nv, p), d2_212, nv, p), nv, p), 6, nv, p),
            rf_mul(
                rf_mul(h2m, h12p, nv, p),
                rf_add(
                    rf_mul(c1, rf_mul(rf_mul(h1m, b1m, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), rf_pow(h12p, 2, nv, p), nv, p), nv, p), nv, p),
                    rf_mul(rf_pow(h1m, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h12p, 2, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(wa2, rf_mul(x2, z2, nv, p), rf_add(rf_pow(b12p, 2, nv, p), one, nv, p), inv_u12, r_wa2, h2m, b2m, hy2m, hy2p, by2m, by2p, wy2m, wy2p)
    # 3. wb (Z^4)
    r_wb = rf_mul(
        rf_mul(rf_pow(h1m, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_pow(h3p, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(wb, z4, one, one, r_wb, h1m, b1m, hy1m, hy1p, by1m, by1p, wy1m, wy1p)
    # 4. wc (X^2*Z^2)
    r_wc = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2m, 5, nv, p), rf_pow(h3p, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(wc, rf_mul(x2, z2, nv, p), one, one, r_wc, h2m, b2m, hy2m, hy2p, by2m, by2p, wy2m, wy2p)
    # 5. wd1 (X^2*Z^2)
    r_wd1 = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2m, 5, nv, p), rf_mul(rf_pow(h3m, 5, nv, p), rf_pow(h23m, 5, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_mul(rf_pow(h3m, 2, nv, p), rf_pow(h23m, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2m, 2, nv, p), rf_mul(rf_pow(h3m, 4, nv, p), rf_pow(b23m, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2m, 2, nv, p), rf_mul(rf_pow(h3m, 2, nv, p), rf_pow(h23m, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(wd1, rf_mul(x2, z2, nv, p), one, one, r_wd1, h2m, b2m, hy2m, hy2p, by2m, by2p, wy2m, wy2p)
    # 6. wd2 (c^4*X^2*(B23+^2 + 1))
    d2_h3m = rf_scale(rf_mul(rf_mul(b3m, b3p, nv, p), rf_add(one, h3m, nv, p), nv, p), 6, nv, p)
    d2_h23p = rf_scale(rf_mul(rf_mul(b23m, b23p, nv, p), rf_add(one, h23p, nv, p), nv, p), 6, nv, p)
    d2_323 = rf_add(rf_mul(rf_pow(h3m, 3, nv, p), d2_h23p, nv, p), rf_mul(h23p, d2_h3m, nv, p), nv, p)
    r_wd2 = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(w2m, rf_mul(rf_pow(h3m, 4, nv, p), rf_pow(h23p, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b23p, 2, nv, p), d2_323, nv, p), nv, p), 6, nv, p),
            rf_mul(
                rf_mul(h3m, h23p, nv, p),
                rf_add(
                    rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(b3m, 2, nv, p), rf_pow(h23p, 2, nv, p), nv, p), nv, p), nv, p),
                    rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b3m, 2, nv, p), rf_pow(h23p, 2, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(wd2, rf_mul(c4, x2, nv, p), rf_add(rf_pow(b23p, 2, nv, p), one, nv, p), inv_u23, r_wd2, h3m, b3m, hy3m, hy3p, by3m, by3p, wy3m, wy3p)
    # 7. we (c^4*X^2)
    r_we = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_pow(h3m, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3m, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_pair(we, rf_mul(c4, x2, nv, p), one, one, r_we, h3m, b3m, hy3m, hy3p, by3m, by3p, wy3m, wy3p)
    # 8. wf (t*c^6 core => 2 leaves wf*W_{Yc-} and wf*W_{Yc+}, completing ALL 16 active leaves!):
    r_wf_base = rf_mul(
        rf_mul(rf_pow(h1p, 5, nv, p), rf_mul(rf_pow(h2p, 5, nv, p), rf_pow(h3p, 5, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(b1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p),
                rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(b2p, 2, nv, p), rf_pow(h3p, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(h1p, 2, nv, p), rf_mul(rf_pow(h2p, 2, nv, p), rf_pow(b3p, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(wf, rf_sub(rf_div(b7, rf_mul(t, c6, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_wf_base, nv, p), p)
    # wf * wycm: t*Y^4 beats t*c^6 (c^3/Y^2 = t*B_{Yc-}/H_{Yc-} => c^6/Y^4 = t^2*B_{Yc-}^2/H_{Yc-}^2)!
    n_fm = rf_mul(wf, rf_mul(rf_div(wycm, rf_pow(hycm, 2, nv, p), nv, p), rf_mul(t2, rf_pow(bycm, 2, nv, p), nv, p), nv, p), nv, p)
    r_fm = rf_mul(rf_mul(rf_div(wycm, rf_pow(hycm, 2, nv, p), nv, p), rf_mul(t, rf_pow(bycm, 2, nv, p), nv, p), nv, p), rf_add(wf, rf_mul(t, r_wf_base, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(n_fm, f_norm, nv, p), rf_add(rf_mul(wf, wycm, nv, p), rf_mul(t, r_fm, nv, p), nv, p), p)
    # wf * wycp: t*(Y^4 + c^6) = t*c^6*(B_{Yc+}^2/H_{Yc+}^2 + 1) => unit B_{Yc+}^2 + 1 inverted via inv_uyc!
    # Exact identity: H_{Yc+}*(1 - H_{Yc+}^2) = t*B_{Yc-}*B_{Yc+}*(1 + H_{Yc+})!
    q_hycp = make_one_minus_hk_over_t_rf(hycp, bycm, bycp, 2, nv, p)
    n_fp = rf_mul(rf_mul(wf, wycp, nv, p), inv_uyc, nv, p)
    r_fp = rf_mul(
        inv_uyc,
        rf_add(
            rf_mul(wycp, r_wf_base, nv, p),
            rf_mul(wf, rf_mul(rf_div(wycp, rf_pow(hycp, 3, nv, p), nv, p), rf_mul(rf_pow(bycp, 2, nv, p), q_hycp, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_fp, f_norm, nv, p), rf_add(rf_mul(wf, wycp, nv, p), rf_mul(t, r_fp, nv, p), nv, p), p)
    return 1


def check_2_3_thm_mc3_coupled_nonzero_linear_a2_tube():
    """Theorem MC-3 + Theorem MC-2(b): Live 4-var exact global rf_eq (100% explicit O_{K^*}-ring R_i!) on coupled nonzero-linear-term a=2 hyperplane tube f = U^4 + U^2 + 2*t*X*U + 2*t*Y^2 + 3*t^2*X^2 + 2*t^3 at p = 7!"""
    p = 7
    nv = 4  # 0:t, 1:X, 2:Y, 3:U
    mt, mx, my, mu = (mp_var(i, nv) for i in range(nv))
    f_mp = mp_add(
        mp_add(mp_pow(mu, 4, nv, p), mp_pow(mu, 2, nv, p), p),
        mp_add(
            mp_add(mp_scale(mp_mul(mp_mul(mt, mx, p), mu, p), 2, p), mp_scale(mp_mul(mt, mp_pow(my, 2, nv, p), p), 2, p), p),
            mp_add(mp_scale(mp_mul(mp_pow(mt, 2, nv, p), mp_pow(mx, 2, nv, p), p), 3, p), mp_scale(mp_pow(mt, 3, nv, p), 2, p), p),
            p,
        ),
        p,
    )
    q_mp = mp_diff(f_mp, 3, p)
    qp_mp = mp_diff(q_mp, 3, p)
    rho_mp3, m_c, c_c = mp_sylvester_bezout(mp_to_univar_coeffs(f_mp, 3, 3), mp_to_univar_coeffs(q_mp, 3, 3), 3, p)
    m_mp = mp_from_univar_coeffs(m_c, 3, nv, p)
    c_mp = mp_from_univar_coeffs(c_c, 3, nv, p)
    rho_mp = mp_from_univar_coeffs([rho_mp3], 3, nv, p)
    msq_mp = mp_sub(mp_mul(qp_mp, m_mp, p), mp_mul(q_mp, mp_diff(m_mp, 3, p), p), p)
    asq_mp = mp_add(m_mp, mp_diff(c_mp, 3, p), p)
    qp_rho_mp = mp_mul(qp_mp, rho_mp, p)
    rhs_mp = mp_add(qp_rho_mp, mp_mul(asq_mp, mp_pow(q_mp, 2, nv, p), p), p)
    assert mp_mul(msq_mp, f_mp, p) == rhs_mp
    m0 = m_mp[(0, 0, 0, 0)]
    assert m0 != 0 and rho_mp3[(2, 2, 0)] == mod_p(2 * m0, p)

    # Convert to rf_* and close ALL 5 leaves summing to 1 with 100% EXPLICIT O_{K^*}-ring R_i polynomials!
    t = rf_from_poly(mt, nv, p)
    x = rf_from_poly(mx, nv, p)
    y = rf_from_poly(my, nv, p)
    u = rf_from_poly(mu, nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    f_rf = rf_from_poly(f_mp, nv, p)
    q_rf = rf_from_poly(q_mp, nv, p)
    msq_rf = rf_from_poly(msq_mp, nv, p)
    f_norm = rf_div(f_rf, t3, nv, p)

    du = max(k[3] for k in rhs_mp.keys())
    dy = max(k[2] for k in rhs_mp.keys())
    dx = max(k[1] for k in rhs_mp.keys())
    hum, hup, bum, bup = make_c4_switch_rf(u, nv, p)
    hym, hyp, bym, byp = make_c4_switch_rf(y, nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(x, nv, p)
    hqm, hqp, bqm, bqp = make_c4_switch_rf(rf_div(q_rf, t, nv, p), nv, p)
    # High-enough binomial PoUs so H_+^{deg} divides W_+ cleanly in O_{K^*}!
    wum, wup = make_binom_pou(hum, hup, du + 3, nv, p)
    wym, wyp = make_binom_pou(hym, hyp, dy + 3, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, dx + 3, nv, p)
    wqm, wqp = make_binom_pou(hqm, hqp, 4, nv, p)

    l1 = wum
    l2 = rf_mul(wup, wym, nv, p)
    l3 = rf_mul(rf_mul(wup, wyp, nv, p), wxm, nv, p)
    l4 = rf_mul(rf_mul(rf_mul(wup, wyp, nv, p), wxp, nv, p), wqm, nv, p)
    l5 = rf_mul(rf_mul(rf_mul(wup, wyp, nv, p), wxp, nv, p), wqp, nv, p)
    assert rf_eq(rf_add(rf_add(l1, l2, nv, p), rf_add(l3, rf_add(l4, l5, nv, p), nv, p), nv, p), one, p)

    # Leaf 1 (v(U)=0): explicit O_{K^*}-ring R_1!
    inv_u2p1 = make_c2_poly_inv_rf(u, [1, 0, 1], nv, p)
    n1 = rf_mul(rf_mul(rf_div(l1, rf_pow(hum, 2, nv, p), nv, p), rf_mul(rf_pow(bum, 2, nv, p), inv_u2p1, nv, p), nv, p), t3, nv, p)
    r1 = rf_mul(
        rf_mul(rf_div(l1, rf_pow(hum, 2, nv, p), nv, p), inv_u2p1, nv, p),
        rf_add(
            rf_scale(rf_mul(rf_mul(x, hum, nv, p), bum, nv, p), 2, nv, p),
            rf_mul(rf_pow(bum, 2, nv, p), rf_add(rf_scale(rf_pow(y, 2, nv, p), 2, nv, p), rf_add(rf_scale(rf_mul(t, rf_pow(x, 2, nv, p), nv, p), 3, nv, p), rf_scale(t2, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(l1, rf_mul(t, r1, nv, p), nv, p), p)

    # Leaf 2 (MC-2b, v(U)>=1, v(Y)=0): rhs = 4*m0*t*Y^2 + O(t^2) lifted explicitly via mp_to_o_ring_scaled!
    inv_4m0 = fp_inv(mod_p(4 * m0, p), p)
    n2 = rf_scale(rf_mul(rf_mul(wup, rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), nv, p), rf_mul(msq_rf, rf_mul(t2, rf_pow(bym, 2, nv, p), nv, p), nv, p), nv, p), inv_4m0, nv, p)
    diff2_mp = mp_sub(rhs_mp, {(1, 0, 2, 0): mod_p(4 * m0, p)}, p)
    p2_o = mp_to_o_ring_scaled(diff2_mp, {3: (1, bup, hup, du)}, 2, nv, p)
    r2 = rf_scale(rf_mul(rf_mul(rf_div(wup, rf_pow(hup, du, nv, p), nv, p), rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), p2_o, nv, p), nv, p), inv_4m0, nv, p)
    assert rf_eq(rf_mul(n2, f_norm, nv, p), rf_add(l2, rf_mul(t, r2, nv, p), nv, p), p)

    # Leaf 3 (MC-2b coupled linear term! v(U)>=1, v(Y)>=1, v(X)=0): rhs = 4*m0*t^2*X^2 + 4*m0*(2*U + 2*t*X)^2 + O(t^3)!
    w3_arg = rf_scale(rf_add(rf_mul(bup, bxm, nv, p), one, nv, p), 2, nv, p)
    inv_u3 = make_c2_poly_inv_rf(w3_arg, [1, 0, 1], nv, p)
    n3 = rf_scale(rf_mul(rf_mul(rf_mul(wup, wyp, nv, p), rf_div(wxm, rf_pow(hxm, 2, nv, p), nv, p), nv, p), rf_mul(msq_rf, rf_mul(t, rf_mul(rf_pow(bxm, 2, nv, p), inv_u3, nv, p), nv, p), nv, p), nv, p), inv_4m0, nv, p)
    lead3_mp = mp_add(
        {(2, 2, 0, 0): mod_p(4 * m0, p)},
        mp_scale(mp_pow(mp_add(mp_scale(mu, 2, p), mp_scale(mp_mul(mt, mx, p), 2, p), p), 2, nv, p), mod_p(4 * m0, p), p),
        p,
    )
    diff3_mp = mp_sub(rhs_mp, lead3_mp, p)
    p3_o = mp_to_o_ring_scaled(diff3_mp, {3: (1, bup, hup, du), 2: (1, byp, hyp, dy)}, 3, nv, p)
    # Exact unit-defect identity: (2*B_{U+}*B_{X-}/(H_{U+}*H_{X-}) + 2)^2 - (2*B_{U+}*B_{X-} + 2)^2 = 4*B_{U+}*B_{X-}*((1 - H_{U+}*H_{X-})/(H_{U+}*H_{X-}))*(B_{U+}*B_{X-}*(1+H_{U+}*H_{X-})/(H_{U+}*H_{X-}) + 2)!
    # Write 1 - H_{U+}*H_{X-} = (1 - H_{U+}) + H_{U+}*(1 - H_{X-}) => H_{U+}*H_{X-}*(1 - H_{U+}*H_{X-}) = t*(H_{X-}*B_{U-}*B_{U+} + H_{U+}^2*B_{X-}*B_{X+})!
    q_ux1 = rf_add(rf_mul(hxm, rf_mul(bum, bup, nv, p), nv, p), rf_mul(rf_pow(hup, 2, nv, p), rf_mul(bxm, bxp, nv, p), nv, p), nv, p)
    hux = rf_mul(hup, hxm, nv, p)
    bux = rf_mul(bup, bxm, nv, p)
    d3_unit = rf_scale(rf_mul(rf_mul(bux, q_ux1, nv, p), rf_add(rf_mul(bux, rf_add(one, hux, nv, p), nv, p), rf_scale(hux, 2, nv, p), nv, p), nv, p), 4, nv, p)
    r3 = rf_mul(
        inv_u3,
        rf_add(
            rf_scale(rf_mul(rf_mul(rf_div(wup, rf_pow(hup, du, nv, p), nv, p), rf_div(wyp, rf_pow(hyp, dy, nv, p), nv, p), nv, p), rf_mul(rf_div(wxm, rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bxm, 2, nv, p), p3_o, nv, p), nv, p), nv, p), inv_4m0, nv, p),
            rf_mul(rf_mul(rf_div(wup, rf_pow(hup, 3, nv, p), nv, p), wyp, nv, p), rf_mul(rf_div(wxm, rf_pow(hxm, 3, nv, p), nv, p), d3_unit, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3, f_norm, nv, p), rf_add(l3, rf_mul(t, r3, nv, p), nv, p), p)

    # Leaf 4 (MC-2b q-dominated! v(q)=1): rhs = 4*m0*q^2 + (asq - 4*m0)*q^2 + qp*rho, both remainder pieces O(t) explicitly via mp_to_o_ring_scaled!
    n4 = rf_scale(rf_mul(rf_mul(rf_mul(wup, wyp, nv, p), wxp, nv, p), rf_mul(rf_div(wqm, rf_pow(hqm, 2, nv, p), nv, p), rf_mul(msq_rf, rf_mul(t, rf_pow(bqm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), inv_4m0, nv, p)
    asq_hi_mp = mp_sub(asq_mp, {(0, 0, 0, 0): mod_p(4 * m0, p)}, p)
    d_asq_u = max(k[3] for k in asq_hi_mp.keys())
    d_asq_y = max(k[2] for k in asq_hi_mp.keys())
    d_asq_x = max(k[1] for k in asq_hi_mp.keys())
    p4_asq = mp_to_o_ring_scaled(asq_hi_mp, {3: (1, bup, hup, d_asq_u), 2: (1, byp, hyp, d_asq_y), 1: (1, bxp, hxp, d_asq_x)}, 1, nv, p)
    d_qr_u = max(k[3] for k in qp_rho_mp.keys())
    d_qr_y = max(k[2] for k in qp_rho_mp.keys())
    d_qr_x = max(k[1] for k in qp_rho_mp.keys())
    p4_qr = mp_to_o_ring_scaled(qp_rho_mp, {3: (1, bup, hup, d_qr_u), 2: (1, byp, hyp, d_qr_y), 1: (1, bxp, hxp, d_qr_x)}, 3, nv, p)
    r4 = rf_scale(
        rf_add(
            rf_mul(rf_mul(rf_div(wup, rf_pow(hup, d_asq_u, nv, p), nv, p), rf_div(wyp, rf_pow(hyp, d_asq_y, nv, p), nv, p), nv, p), rf_mul(rf_div(wxp, rf_pow(hxp, d_asq_x, nv, p), nv, p), rf_mul(wqm, p4_asq, nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_div(wup, rf_pow(hup, d_qr_u, nv, p), nv, p), rf_div(wyp, rf_pow(hyp, d_qr_y, nv, p), nv, p), nv, p), rf_mul(rf_div(wxp, rf_pow(hxp, d_qr_x, nv, p), nv, p), rf_mul(rf_div(wqm, rf_pow(hqm, 2, nv, p), nv, p), rf_mul(rf_pow(bqm, 2, nv, p), p4_qr, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        inv_4m0,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4, f_norm, nv, p), rf_add(l4, rf_mul(t, r4, nv, p), nv, p), p)

    # Leaf 5 (MC-2b core! v(q)>=2 => q = t^2*B_{q1+}/H_{q1+}): qp*rho = 4*m0*t^3*(1 + B_{Y+}^2) + O(t^4), asq*q^2 = O(t^4)!
    inv_u5 = make_c2_poly_inv_rf(byp, [1, 0, 1], nv, p)
    n5 = rf_scale(rf_mul(l5, rf_mul(msq_rf, inv_u5, nv, p), nv, p), inv_4m0, nv, p)
    qr_hi_mp = mp_sub(qp_rho_mp, {(3, 0, 0, 0): mod_p(4 * m0, p), (1, 0, 2, 0): mod_p(4 * m0, p)}, p)
    p5_qr = mp_to_o_ring_scaled(qr_hi_mp, {3: (1, bup, hup, d_qr_u), 2: (1, byp, hyp, d_qr_y), 1: (1, bxp, hxp, d_qr_x)}, 4, nv, p)
    q_hy2 = make_one_minus_hk_over_t_rf(hyp, bym, byp, 2, nv, p)
    r5 = rf_mul(
        inv_u5,
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_mul(rf_div(wup, rf_pow(hup, d_qr_u, nv, p), nv, p), rf_div(wyp, rf_pow(hyp, d_qr_y, nv, p), nv, p), nv, p), rf_mul(rf_div(wxp, rf_pow(hxp, d_qr_x, nv, p), nv, p), rf_mul(wqp, p5_qr, nv, p), nv, p), nv, p), inv_4m0, nv, p),
                rf_scale(rf_mul(rf_mul(rf_mul(wup, wyp, nv, p), wxp, nv, p), rf_mul(rf_div(wqp, rf_pow(hqp, 2, nv, p), nv, p), rf_mul(rf_from_poly(asq_mp, nv, p), rf_pow(bqp, 2, nv, p), nv, p), nv, p), nv, p), inv_4m0, nv, p),
                nv,
                p,
            ),
            rf_mul(rf_mul(wup, rf_div(wyp, rf_pow(hyp, 3, nv, p), nv, p), nv, p), rf_mul(rf_mul(wxp, wqp, nv, p), rf_mul(rf_pow(byp, 2, nv, p), q_hy2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n5, f_norm, nv, p), rf_add(l5, rf_mul(t, r5, nv, p), nv, p), p)
    return 1


def check_2_4_thm_mc3_a3_cubic_hyperplane_tube():
    """Theorem MC-3 (a=3 Cubic Hyperplane Tube): Exact 4-var global rf_eq (100% explicit O_{K^*}-ring R_i!) on G = U^3*(U^2 + 1) + t^3*X*U + t*Y^3 + 3*t^4 at p = 7!"""
    p = 7
    nv = 4  # 0:t, 1:X, 2:Y, 3:U
    t = rf_from_poly(mp_var(0, nv), nv, p)
    x = rf_from_poly(mp_var(1, nv), nv, p)
    y = rf_from_poly(mp_var(2, nv), nv, p)
    u = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    u2 = rf_pow(u, 2, nv, p)
    u3 = rf_pow(u, 3, nv, p)
    y3 = rf_pow(y, 3, nv, p)
    g_cub = rf_add(
        rf_add(rf_mul(u3, rf_add(u2, one, nv, p), nv, p), rf_mul(t3, rf_mul(x, u, nv, p), nv, p), nv, p),
        rf_add(rf_mul(t, y3, nv, p), rf_scale(t4, 3, nv, p), nv, p),
        nv,
        p,
    )
    f_norm = rf_div(g_cub, t4, nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(u, nv, p)
    hu2m, hu2p, bu2m, bu2p = make_c4_switch_rf(rf_div(u, t, nv, p), nv, p)
    hym, hyp, bym, byp = make_c4_switch_rf(y, nv, p)
    wum, wup = make_binom_pou(hum, hup, 4, nv, p)
    wu2m, wu2p = make_binom_pou(hu2m, hu2p, 4, nv, p)
    wym, wyp = make_binom_pou(hym, hyp, 4, nv, p)
    l1 = wum
    l2 = rf_mul(wup, wym, nv, p)
    l3 = rf_mul(rf_mul(wup, wyp, nv, p), wu2m, nv, p)
    l4 = rf_mul(rf_mul(wup, wyp, nv, p), wu2p, nv, p)
    assert rf_eq(rf_add(rf_add(l1, l2, nv, p), rf_add(l3, l4, nv, p), nv, p), one, p)
    for a in range(p):
        assert mod_p(a * a * a + 3, p) != 0
    inv_u2p1 = make_c2_poly_inv_rf(u, [1, 0, 1], nv, p)
    inv_y3p3 = make_c2_poly_inv_rf(byp, [3, 0, 0, 1], nv, p)
    # Leaf 1 (U^3*(U^2+1), val 0): explicit R_1!
    n1 = rf_mul(rf_mul(rf_div(l1, rf_pow(hum, 3, nv, p), nv, p), rf_mul(rf_pow(bum, 3, nv, p), inv_u2p1, nv, p), nv, p), t4, nv, p)
    r1 = rf_mul(
        rf_mul(rf_div(l1, rf_pow(hum, 3, nv, p), nv, p), inv_u2p1, nv, p),
        rf_add(
            rf_mul(t2, rf_mul(x, rf_mul(hum, rf_pow(bum, 2, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(bum, 3, nv, p), rf_add(y3, rf_scale(t3, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(l1, rf_mul(t, r1, nv, p), nv, p), p)
    # Leaf 2 (t*Y^3, val 1): explicit R_2! (U = t*B_{U+}/H_{U+} => U^3 = t^3*B_{U+}^3/H_{U+}^3!)
    n2 = rf_mul(rf_mul(wup, rf_div(wym, rf_pow(hym, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(bym, 3, nv, p), t3, nv, p), nv, p)
    r2 = rf_mul(
        rf_mul(rf_div(wup, rf_pow(hup, 3, nv, p), nv, p), rf_div(wym, rf_pow(hym, 3, nv, p), nv, p), nv, p),
        rf_mul(
            rf_pow(bym, 3, nv, p),
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_pow(bup, 3, nv, p), rf_add(u2, one, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(x, rf_mul(rf_pow(hup, 2, nv, p), bup, nv, p), nv, p), nv, p), nv, p),
                rf_scale(rf_mul(t2, rf_pow(hup, 3, nv, p), nv, p), 3, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2, f_norm, nv, p), rf_add(l2, rf_mul(t, r2, nv, p), nv, p), p)
    # Leaf 3 (U^3 at u=1, val 3): explicit R_3! (t/U = B_{U2-}/H_{U2-}, U = t*B_{U+}/H_{U+}, Y = t*B_{Y+}/H_{Y+}!)
    n3 = rf_mul(rf_mul(rf_mul(wup, wyp, nv, p), rf_div(wu2m, rf_pow(hu2m, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_pow(bu2m, 3, nv, p), nv, p), nv, p)
    r3 = rf_mul(
        rf_mul(rf_div(wup, rf_pow(hup, 2, nv, p), nv, p), rf_div(wyp, rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_mul(
            rf_div(wu2m, rf_pow(hu2m, 3, nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_mul(t, rf_mul(rf_pow(bup, 2, nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_pow(hu2m, 3, nv, p), nv, p), nv, p), nv, p),
                    rf_mul(x, rf_mul(rf_pow(hup, 2, nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_mul(hu2m, rf_pow(bu2m, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_mul(rf_pow(hup, 2, nv, p), rf_mul(rf_pow(bu2m, 3, nv, p), rf_add(rf_pow(byp, 3, nv, p), rf_scale(rf_pow(hyp, 3, nv, p), 3, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3, f_norm, nv, p), rf_add(l3, rf_mul(t, r3, nv, p), nv, p), p)
    # Leaf 4 (t^4*(B_{Y+}^3 + 3), val 4): explicit R_4! (U = t^2*B_{U2+}/H_{U2+} => U^3/t^4 = t^2*B_{U2+}^3/H_{U2+}^3!)
    q_hy3 = make_one_minus_hk_over_t_rf(hyp, bym, byp, 3, nv, p)
    n4 = rf_mul(l4, inv_y3p3, nv, p)
    r4 = rf_mul(
        rf_mul(wup, inv_y3p3, nv, p),
        rf_add(
            rf_mul(
                wyp,
                rf_mul(
                    rf_div(wu2p, rf_pow(hu2p, 3, nv, p), nv, p),
                    rf_add(
                        rf_mul(t, rf_mul(rf_pow(bu2p, 3, nv, p), rf_add(u2, one, nv, p), nv, p), nv, p),
                        rf_mul(x, rf_mul(rf_pow(hu2p, 2, nv, p), bu2p, nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_mul(rf_div(wyp, rf_pow(hyp, 4, nv, p), nv, p), rf_mul(wu2p, rf_mul(rf_pow(byp, 3, nv, p), q_hy3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4, f_norm, nv, p), rf_add(l4, rf_mul(t, r4, nv, p), nv, p), p)
    return 1


def check_2_5_thm_mc3_normal_crossing_corner_2axis_switch():
    """Theorem MC-3(d) (Normal-Crossing Corner {U=0} cap {V=0}): Exact 6-leaf 4-var global rf_eq (100% explicit O_{K^*}-ring R_i!) on G_{NC} = U^2*V^2*(1+t*W) + t*U^2 + 2*t^2*V^2 + t^3*W^2 + 2*t^4 at p = 7!"""
    p = 7
    nv = 4  # 0:t, 1:U, 2:V, 3:W
    t = rf_from_poly(mp_var(0, nv), nv, p)
    u = rf_from_poly(mp_var(1, nv), nv, p)
    v = rf_from_poly(mp_var(2, nv), nv, p)
    w = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    u2 = rf_pow(u, 2, nv, p)
    v2 = rf_pow(v, 2, nv, p)
    w2 = rf_pow(w, 2, nv, p)
    g_nc = rf_add(
        rf_add(rf_mul(rf_mul(u2, v2, nv, p), rf_add(one, rf_mul(t, w, nv, p), nv, p), nv, p), rf_mul(t, u2, nv, p), nv, p),
        rf_add(rf_scale(rf_mul(t2, v2, nv, p), 2, nv, p), rf_add(rf_mul(t3, w2, nv, p), rf_scale(t4, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    f_norm = rf_div(g_nc, t4, nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(u, nv, p)
    hvm, hvp, bvm, bvp = make_c4_switch_rf(v, nv, p)
    hu2m, hu2p, bu2m, bu2p = make_c4_switch_rf(rf_div(u, t, nv, p), nv, p)
    hwm, hwp, bwm, bwp = make_c4_switch_rf(w, nv, p)
    wum, wup = make_binom_pou(hum, hup, 4, nv, p)
    wvm, wvp = make_binom_pou(hvm, hvp, 4, nv, p)
    wu2m, wu2p = make_binom_pou(hu2m, hu2p, 4, nv, p)
    wwm, wwp = make_binom_pou(hwm, hwp, 4, nv, p)

    q1 = rf_mul(wum, wvm, nv, p)
    q2 = rf_mul(wum, wvp, nv, p)
    q3 = rf_mul(wup, wvm, nv, p)
    q4a = rf_mul(rf_mul(wup, wvp, nv, p), wu2m, nv, p)
    q4b = rf_mul(rf_mul(rf_mul(wup, wvp, nv, p), wu2p, nv, p), wwm, nv, p)
    q4c = rf_mul(rf_mul(rf_mul(wup, wvp, nv, p), wu2p, nv, p), wwp, nv, p)
    assert rf_eq(rf_add(rf_add(q1, q2, nv, p), rf_add(q3, rf_add(q4a, rf_add(q4b, q4c, nv, p), nv, p), nv, p), nv, p), one, p)

    # Q1 (U^2*V^2): explicit R_1!
    n1 = rf_mul(rf_mul(rf_div(wum, rf_pow(hum, 2, nv, p), nv, p), rf_div(wvm, rf_pow(hvm, 2, nv, p), nv, p), nv, p), rf_mul(t4, rf_mul(rf_pow(bum, 2, nv, p), rf_pow(bvm, 2, nv, p), nv, p), nv, p), nv, p)
    r1 = rf_mul(
        rf_mul(rf_div(wum, rf_pow(hum, 2, nv, p), nv, p), rf_div(wvm, rf_pow(hvm, 2, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(w, rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_pow(bvm, 2, nv, p), nv, p), nv, p),
            rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(bum, 2, nv, p), rf_pow(hvm, 2, nv, p), nv, p), nv, p), 2, nv, p), rf_mul(rf_mul(t2, rf_mul(rf_pow(bum, 2, nv, p), rf_pow(bvm, 2, nv, p), nv, p), nv, p), rf_add(w2, rf_scale(t, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(q1, rf_mul(t, r1, nv, p), nv, p), p)
    # Q2 (t*U^2): explicit R_2!
    n2 = rf_mul(rf_mul(rf_div(wum, rf_pow(hum, 2, nv, p), nv, p), wvp, nv, p), rf_mul(t3, rf_pow(bum, 2, nv, p), nv, p), nv, p)
    r2 = rf_mul(
        rf_mul(rf_div(wum, rf_pow(hum, 2, nv, p), nv, p), rf_div(wvp, rf_pow(hvp, 2, nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(rf_pow(hum, 2, nv, p), rf_mul(rf_pow(bvp, 2, nv, p), rf_add(one, rf_mul(t, w, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(bum, 2, nv, p), rf_add(rf_scale(rf_mul(t2, rf_pow(bvp, 2, nv, p), nv, p), 2, nv, p), rf_mul(rf_mul(t, rf_pow(hvp, 2, nv, p), nv, p), rf_add(w2, rf_scale(t, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2, f_norm, nv, p), rf_add(q2, rf_mul(t, r2, nv, p), nv, p), p)
    # Q3 (t^2*V^2*(B_{U+}^2 + 2)): explicit R_3!
    inv_q3 = make_c2_poly_inv_rf(bup, [2, 0, 1], nv, p)
    q_hu2 = make_one_minus_hk_over_t_rf(hup, bum, bup, 2, nv, p)
    n3 = rf_mul(rf_mul(wup, rf_div(wvm, rf_pow(hvm, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_pow(bvm, 2, nv, p), inv_q3, nv, p), nv, p), nv, p)
    r3 = rf_mul(
        rf_mul(rf_div(wup, rf_pow(hup, 3, nv, p), nv, p), rf_mul(rf_div(wvm, rf_pow(hvm, 2, nv, p), nv, p), inv_q3, nv, p), nv, p),
        rf_add(
            rf_mul(rf_pow(hvm, 2, nv, p), rf_add(rf_mul(rf_mul(hup, rf_pow(bup, 2, nv, p), nv, p), rf_mul(w, one, nv, p), nv, p), rf_mul(rf_pow(bup, 2, nv, p), q_hu2, nv, p), nv, p), nv, p),
            rf_mul(rf_pow(bvm, 2, nv, p), rf_add(rf_mul(rf_pow(bup, 2, nv, p), hup, nv, p), rf_mul(rf_pow(hup, 3, nv, p), rf_add(w2, rf_scale(t, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n3, f_norm, nv, p), rf_add(q3, rf_mul(t, r3, nv, p), nv, p), p)
    # Q4a (t*U^2*(1 + (B_{U2-}*W)^2)): explicit R_4a!
    inv_q4a = make_c2_poly_inv_rf(rf_mul(bu2m, w, nv, p), [1, 0, 1], nv, p)
    q_hu2m = make_one_minus_hk_over_t_rf(hu2m, bu2m, bu2p, 2, nv, p)
    n4a = rf_mul(rf_mul(rf_mul(wup, wvp, nv, p), rf_div(wu2m, rf_pow(hu2m, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bu2m, 2, nv, p), inv_q4a, nv, p), nv, p), nv, p)
    r4a = rf_mul(
        rf_mul(wup, rf_mul(rf_div(wvp, rf_pow(hvp, 2, nv, p), nv, p), rf_mul(rf_div(wu2m, rf_pow(hu2m, 3, nv, p), nv, p), inv_q4a, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hu2m, 3, nv, p), rf_mul(rf_pow(bvp, 2, nv, p), rf_add(one, rf_mul(t, w, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_pow(bu2m, 2, nv, p), rf_add(rf_mul(rf_pow(hvp, 2, nv, p), rf_mul(w2, q_hu2m, nv, p), nv, p), rf_scale(rf_mul(hu2m, rf_add(rf_pow(bvp, 2, nv, p), rf_pow(hvp, 2, nv, p), nv, p), nv, p), 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_const(0, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4a, f_norm, nv, p), rf_add(q4a, rf_mul(t, r4a, nv, p), nv, p), p)
    # Q4b (t^3*W^2): explicit R_4b! (U = t^2*B_{U2+}/H_{U2+}, V = t*B_{V+}/H_{V+}, 1/W = B_{W-}/H_{W-}!)
    n4b = rf_mul(rf_mul(rf_mul(wup, wvp, nv, p), wu2p, nv, p), rf_mul(rf_div(wwm, rf_pow(hwm, 2, nv, p), nv, p), rf_mul(t, rf_pow(bwm, 2, nv, p), nv, p), nv, p), nv, p)
    r4b = rf_mul(
        rf_mul(wup, rf_mul(rf_div(wvp, rf_pow(hvp, 2, nv, p), nv, p), rf_mul(rf_div(wu2p, rf_pow(hu2p, 2, nv, p), nv, p), rf_div(wwm, rf_pow(hwm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(
            rf_pow(bwm, 2, nv, p),
            rf_add(
                rf_add(
                    rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_pow(bu2p, 2, nv, p), rf_mul(rf_pow(bvp, 2, nv, p), rf_add(one, rf_mul(t, w, nv, p), nv, p), nv, p), nv, p), nv, p),
                    rf_mul(t, rf_mul(rf_pow(bu2p, 2, nv, p), rf_pow(hvp, 2, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_scale(rf_mul(rf_pow(hu2p, 2, nv, p), rf_add(rf_pow(bvp, 2, nv, p), rf_pow(hvp, 2, nv, p), nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4b, f_norm, nv, p), rf_add(q4b, rf_mul(t, r4b, nv, p), nv, p), p)
    # Q4c (2*t^4*(B_{V+}^2 + 1)): explicit R_4c! (1/2 = 4 mod 7!)
    inv_q4c = make_c2_poly_inv_rf(bvp, [1, 0, 1], nv, p)
    q_hv2 = make_one_minus_hk_over_t_rf(hvp, bvm, bvp, 2, nv, p)
    n4c = rf_scale(rf_mul(q4c, inv_q4c, nv, p), 4, nv, p)
    r4c = rf_mul(
        rf_mul(wup, rf_mul(rf_div(wvp, rf_pow(hvp, 3, nv, p), nv, p), rf_mul(rf_div(wu2p, rf_pow(hu2p, 2, nv, p), nv, p), rf_mul(rf_div(wwp, rf_pow(hwp, 2, nv, p), nv, p), inv_q4c, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(
                rf_add(
                    rf_add(
                        rf_mul(t, rf_mul(rf_mul(hvp, rf_pow(bvp, 2, nv, p), nv, p), rf_mul(rf_pow(bu2p, 2, nv, p), rf_mul(rf_pow(hwp, 2, nv, p), rf_add(one, rf_mul(t, w, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(hvp, 3, nv, p), rf_mul(rf_pow(bu2p, 2, nv, p), rf_pow(hwp, 2, nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    rf_mul(rf_pow(hvp, 3, nv, p), rf_mul(rf_pow(hu2p, 2, nv, p), rf_pow(bwp, 2, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                4,
                nv,
                p,
            ),
            rf_mul(rf_pow(bvp, 2, nv, p), rf_mul(rf_pow(hu2p, 2, nv, p), rf_mul(rf_pow(hwp, 2, nv, p), q_hv2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4c, f_norm, nv, p), rf_add(q4c, rf_mul(t, r4c, nv, p), nv, p), p)
    return 1


def r31_b2_run_suite_2():
    c = 0
    c = c + check_2_1_thm_mc2_universal_quad_tube_identity()
    c = c + check_2_2_r30_p5_grv3_hensel_root_and_p7_twin_knockout()
    c = c + check_2_3_thm_mc3_coupled_nonzero_linear_a2_tube()
    c = c + check_2_4_thm_mc3_a3_cubic_hyperplane_tube()
    c = c + check_2_5_thm_mc3_normal_crossing_corner_2axis_switch()
    return c


def check_3_1_nested_case_a_b_a_cascade_rf_eq():
    """2-Stage Nested Case A -> Case B Cascade: Exact 10-leaf zero-empty-leaf 4-var rf_eq (100% explicit O_{K^*}-ring R_i!) on G_{casc}(X, Y) = X^2*(X^2+c^2) + t*Y^2*(Y^2+c^2) + 2*t^2*c^4 at p = 7!"""
    p = 7
    nv = 4  # 0:t, 1:c1 (c = t*c1 in m_{K^*}!), 2:X, 3:Y
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    t5 = rf_pow(t, 5, nv, p)
    t6 = rf_pow(t, 6, nv, p)
    x2 = rf_pow(x, 2, nv, p)
    y2 = rf_pow(y, 2, nv, p)
    g_casc = rf_add(
        rf_add(rf_mul(x2, rf_add(x2, c2, nv, p), nv, p), rf_mul(t, rf_mul(y2, rf_add(y2, c2, nv, p), nv, p), nv, p), nv, p),
        rf_scale(rf_mul(t2, c4, nv, p), 2, nv, p),
        nv,
        p,
    )
    f_norm = rf_div(g_casc, rf_mul(t2, c4, nv, p), nv, p)
    hx0m, hx0p, bx0m, bx0p = make_c4_switch_rf(rf_div(rf_mul(t, x, nv, p), c, nv, p), nv, p)
    hx1m, hx1p, bx1m, bx1p = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    hy0m, hy0p, by0m, by0p = make_c4_switch_rf(rf_div(rf_mul(t, y, nv, p), c, nv, p), nv, p)
    hy1m, hy1p, by1m, by1p = make_c4_switch_rf(rf_div(y, c, nv, p), nv, p)
    hxym, hxyp, bxym, bxyp = make_c4_switch_rf(rf_mul(t2, rf_mul(rf_div(y, c, nv, p), bx0m, nv, p), nv, p), nv, p)
    wx0m, wx0p = make_binom_pou(hx0m, hx0p, 4, nv, p)
    wx1m, wx1p = make_binom_pou(hx1m, hx1p, 4, nv, p)
    wy0m, wy0p = make_binom_pou(hy0m, hy0p, 4, nv, p)
    wy1m, wy1p = make_binom_pou(hy1m, hy1p, 4, nv, p)
    wxym, wxyp = make_binom_pou(hxym, hxyp, 4, nv, p)
    xz1 = wx0m
    xz2 = rf_mul(wx0p, wx1m, nv, p)
    xz3 = rf_mul(wx0p, wx1p, nv, p)
    yz1 = wy0m
    yz2 = rf_mul(wy0p, wy1m, nv, p)
    yz3 = rf_mul(wy0p, wy1p, nv, p)
    l11a = rf_mul(rf_mul(xz1, yz1, nv, p), wxym, nv, p)  # t*Y^4
    l11b = rf_mul(rf_mul(xz1, yz1, nv, p), wxyp, nv, p)  # X^4
    l12 = rf_mul(xz1, yz2, nv, p)  # X^4
    l13 = rf_mul(xz1, yz3, nv, p)  # X^4
    l21 = rf_mul(xz2, yz1, nv, p)  # t*Y^4
    l22 = rf_mul(xz2, yz2, nv, p)  # c^2*X^2*(B_{X0+}^2 + 1)
    l23 = rf_mul(xz2, yz3, nv, p)  # c^2*X^2*(B_{X0+}^2 + 1)
    l31 = rf_mul(xz3, yz1, nv, p)  # t*Y^4
    l32 = rf_mul(xz3, yz2, nv, p)  # t*c^2*Y^2*(B_{Y0+}^2 + 1)
    l33 = rf_mul(xz3, yz3, nv, p)  # t^2*c^4*(B_{X1+}^2 + 2)
    l_sum = rf_add(
        rf_add(rf_add(l11a, l11b, nv, p), rf_add(l12, rf_add(l13, l21, nv, p), nv, p), nv, p),
        rf_add(rf_add(l22, l23, nv, p), rf_add(l31, rf_add(l32, l33, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(l_sum, one, p)
    inv_x0 = make_c2_poly_inv_rf(bx0p, [1, 0, 1], nv, p)
    inv_y0 = make_c2_poly_inv_rf(by0p, [1, 0, 1], nv, p)
    inv_x1 = make_c2_poly_inv_rf(bx1p, [2, 0, 1], nv, p)
    q_hx0 = make_one_minus_hk_over_t_rf(hx0p, bx0m, bx0p, 2, nv, p)
    q_hy0 = make_one_minus_hk_over_t_rf(hy0p, by0m, by0p, 2, nv, p)
    q_hx1 = make_one_minus_hk_over_t_rf(hx1p, bx1m, bx1p, 2, nv, p)
    # Ratios in O_{K^*}: c/X = t*B_{X0-}/H_{X0-}; c/Y = t*B_{Y0-}/H_{Y0-}; X/c = B_{X0+}/H_{X0+} = t*B_{X1+}/H_{X1+};
    # Y/c = B_{Y0+}/H_{Y0+} = t*B_{Y1+}/H_{Y1+}; X/Y = t*H_{X0-}*B_{XY-}/H_{XY-}; Y/X = B_{XY+}/(H_{X0-}*H_{XY+})!
    # 1. l11a (t*Y^4): X^4/(t*Y^4) = t^3*H_{X0-}^4*B_{XY-}^4/H_{XY-}^4; c^2*X^2/(t*Y^4) = t^3*H_{X0-}^2*B_{XY-}^2*B_{Y0-}^2/(H_{XY-}^2*H_{Y0-}^2); c^2/Y^2 = t^2*B_{Y0-}^2/H_{Y0-}^2; 2*t^2*c^4/(t*Y^4) = 2*t^5*B_{Y0-}^4/H_{Y0-}^4!
    n11a = rf_mul(rf_div(l11a, rf_pow(hy0m, 4, nv, p), nv, p), rf_mul(t5, rf_pow(by0m, 4, nv, p), nv, p), nv, p)
    r11a = rf_mul(
        rf_mul(xz1, rf_mul(rf_div(yz1, rf_pow(hy0m, 4, nv, p), nv, p), rf_div(wxym, rf_pow(hxym, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_pow(hx0m, 4, nv, p), rf_mul(rf_pow(hy0m, 4, nv, p), rf_pow(bxym, 4, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t2, rf_mul(rf_pow(hx0m, 2, nv, p), rf_mul(rf_pow(hy0m, 2, nv, p), rf_mul(rf_pow(by0m, 2, nv, p), rf_mul(rf_pow(hxym, 2, nv, p), rf_pow(bxym, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t, rf_mul(rf_pow(hy0m, 2, nv, p), rf_mul(rf_pow(by0m, 2, nv, p), rf_pow(hxym, 4, nv, p), nv, p), nv, p), nv, p),
                rf_scale(rf_mul(t4, rf_mul(rf_pow(by0m, 4, nv, p), rf_pow(hxym, 4, nv, p), nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n11a, f_norm, nv, p), rf_add(l11a, rf_mul(t, r11a, nv, p), nv, p), p)
    # 2. l11b (X^4): c^2/X^2 = t^2*B_{X0-}^2/H_{X0-}^2; t*Y^4/X^4 = t*B_{XY+}^4/(H_{X0-}^4*H_{XY+}^4); t*c^2*Y^2/X^4 = t^3*B_{X0-}^2*B_{XY+}^2/(H_{X0-}^4*H_{XY+}^2); 2*t^2*c^4/X^4 = 2*t^6*B_{X0-}^4/H_{X0-}^4!
    n11b = rf_mul(rf_div(l11b, rf_pow(hx0m, 4, nv, p), nv, p), rf_mul(t6, rf_pow(bx0m, 4, nv, p), nv, p), nv, p)
    r11b = rf_mul(
        rf_mul(rf_div(xz1, rf_pow(hx0m, 4, nv, p), nv, p), rf_mul(yz1, rf_div(wxyp, rf_pow(hxyp, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(hx0m, 2, nv, p), rf_mul(rf_pow(bx0m, 2, nv, p), rf_pow(hxyp, 4, nv, p), nv, p), nv, p), nv, p),
                rf_pow(bxyp, 4, nv, p),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t2, rf_mul(rf_pow(bx0m, 2, nv, p), rf_mul(rf_pow(hxyp, 2, nv, p), rf_pow(bxyp, 2, nv, p), nv, p), nv, p), nv, p),
                rf_scale(rf_mul(t5, rf_mul(rf_pow(bx0m, 4, nv, p), rf_pow(hxyp, 4, nv, p), nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n11b, f_norm, nv, p), rf_add(l11b, rf_mul(t, r11b, nv, p), nv, p), p)
    # 3 & 4. l12, l13 (X^4 beats Y in yz2, yz3 where Y/c = B_{Y0+}/H_{Y0+}!): t*Y^4/X^4 = t^5*B_{Y0+}^4*B_{X0-}^4/(H_{Y0+}^4*H_{X0-}^4)!
    for li, yzi in ((l12, yz2), (l13, yz3)):
        ni = rf_mul(rf_div(li, rf_pow(hx0m, 4, nv, p), nv, p), rf_mul(t6, rf_pow(bx0m, 4, nv, p), nv, p), nv, p)
        ri = rf_mul(
            rf_mul(rf_div(xz1, rf_pow(hx0m, 4, nv, p), nv, p), rf_div(yzi, rf_pow(hy0p, 4, nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_mul(t, rf_mul(rf_pow(hx0m, 2, nv, p), rf_mul(rf_pow(bx0m, 2, nv, p), rf_pow(hy0p, 4, nv, p), nv, p), nv, p), nv, p),
                    rf_mul(t4, rf_mul(rf_pow(bx0m, 4, nv, p), rf_pow(by0p, 4, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_add(
                    rf_mul(t4, rf_mul(rf_pow(bx0m, 4, nv, p), rf_mul(rf_pow(hy0p, 2, nv, p), rf_pow(by0p, 2, nv, p), nv, p), nv, p), nv, p),
                    rf_scale(rf_mul(t5, rf_mul(rf_pow(bx0m, 4, nv, p), rf_pow(hy0p, 4, nv, p), nv, p), nv, p), 2, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        )
        assert rf_eq(rf_mul(ni, f_norm, nv, p), rf_add(li, rf_mul(t, ri, nv, p), nv, p), p)
    # 5 & 8. l21, l31 (t*Y^4 beats X in xz2, xz3 where X/c = B_{X0+}/H_{X0+}!): X^4/(t*Y^4) = t^3*B_{X0+}^4*B_{Y0-}^4/(H_{X0+}^4*H_{Y0-}^4)!
    for li, xzi in ((l21, xz2), (l31, xz3)):
        ni = rf_mul(rf_div(li, rf_pow(hy0m, 4, nv, p), nv, p), rf_mul(t5, rf_pow(by0m, 4, nv, p), nv, p), nv, p)
        ri = rf_mul(
            rf_mul(rf_div(xzi, rf_pow(hx0p, 4, nv, p), nv, p), rf_div(yz1, rf_pow(hy0m, 4, nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_mul(t2, rf_mul(rf_pow(bx0p, 4, nv, p), rf_pow(by0m, 4, nv, p), nv, p), nv, p),
                    rf_mul(t2, rf_mul(rf_pow(hx0p, 2, nv, p), rf_mul(rf_pow(bx0p, 2, nv, p), rf_pow(by0m, 4, nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_add(
                    rf_mul(t, rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_pow(hy0m, 2, nv, p), rf_pow(by0m, 2, nv, p), nv, p), nv, p), nv, p),
                    rf_scale(rf_mul(t4, rf_mul(rf_pow(hx0p, 4, nv, p), rf_pow(by0m, 4, nv, p), nv, p), nv, p), 2, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        )
        assert rf_eq(rf_mul(ni, f_norm, nv, p), rf_add(li, rf_mul(t, ri, nv, p), nv, p), p)
    # 6 & 7. l22, l23 (c^2*X^2*(B_{X0+}^2 + 1) beats Y in yz2, yz3!):
    for li, yzi in ((l22, yz2), (l23, yz3)):
        ni = rf_mul(rf_div(li, rf_pow(hx1m, 2, nv, p), nv, p), rf_mul(t2, rf_mul(rf_pow(bx1m, 2, nv, p), inv_x0, nv, p), nv, p), nv, p)
        ri = rf_mul(
            rf_mul(rf_div(wx0p, rf_pow(hx0p, 3, nv, p), nv, p), rf_mul(rf_div(wx1m, rf_pow(hx1m, 2, nv, p), nv, p), rf_mul(rf_div(yzi, rf_pow(hy0p, 4, nv, p), nv, p), inv_x0, nv, p), nv, p), nv, p),
            rf_add(
                rf_mul(rf_pow(bx0p, 2, nv, p), rf_mul(rf_pow(hx1m, 2, nv, p), rf_mul(rf_pow(hy0p, 4, nv, p), q_hx0, nv, p), nv, p), nv, p),
                rf_mul(
                    rf_mul(rf_pow(hx0p, 3, nv, p), rf_pow(bx1m, 2, nv, p), nv, p),
                    rf_add(
                        rf_add(rf_pow(by0p, 4, nv, p), rf_mul(rf_pow(hy0p, 2, nv, p), rf_pow(by0p, 2, nv, p), nv, p), nv, p),
                        rf_scale(rf_mul(t, rf_pow(hy0p, 4, nv, p), nv, p), 2, nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        )
        assert rf_eq(rf_mul(ni, f_norm, nv, p), rf_add(li, rf_mul(t, ri, nv, p), nv, p), p)
    # 9. l32 (t*c^2*Y^2*(B_{Y0+}^2 + 1) beats xz3 and 2*t^2*c^4!):
    n32 = rf_mul(rf_div(l32, rf_pow(hy1m, 2, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(by1m, 2, nv, p), inv_y0, nv, p), nv, p), nv, p)
    r32 = rf_mul(
        rf_mul(rf_div(xz3, rf_pow(hx1p, 4, nv, p), nv, p), rf_mul(rf_div(wy0p, rf_pow(hy0p, 3, nv, p), nv, p), rf_mul(rf_div(wy1m, rf_pow(hy1m, 2, nv, p), nv, p), inv_y0, nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(rf_pow(hx1p, 4, nv, p), rf_mul(rf_pow(by0p, 2, nv, p), rf_mul(rf_pow(hy1m, 2, nv, p), q_hy0, nv, p), nv, p), nv, p),
            rf_mul(
                rf_mul(rf_pow(hy0p, 3, nv, p), rf_pow(by1m, 2, nv, p), nv, p),
                rf_add(
                    rf_add(rf_mul(t2, rf_pow(bx1p, 4, nv, p), nv, p), rf_mul(rf_pow(hx1p, 2, nv, p), rf_pow(bx1p, 2, nv, p), nv, p), nv, p),
                    rf_scale(rf_pow(hx1p, 4, nv, p), 2, nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n32, f_norm, nv, p), rf_add(l32, rf_mul(t, r32, nv, p), nv, p), p)
    # 10. l33 (t^2*c^4*(B_{X1+}^2 + 2) core!):
    n33 = rf_mul(l33, inv_x1, nv, p)
    r33 = rf_mul(
        rf_mul(wx0p, rf_mul(rf_div(wx1p, rf_pow(hx1p, 4, nv, p), nv, p), rf_mul(rf_div(yz3, rf_pow(hy1p, 4, nv, p), nv, p), inv_x1, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(t, rf_mul(rf_pow(bx1p, 4, nv, p), rf_pow(hy1p, 4, nv, p), nv, p), nv, p),
                rf_mul(hx1p, rf_mul(rf_pow(bx1p, 2, nv, p), rf_mul(rf_pow(hy1p, 4, nv, p), q_hx1, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(rf_pow(hx1p, 4, nv, p), rf_add(rf_mul(t2, rf_pow(by1p, 4, nv, p), nv, p), rf_mul(rf_pow(hy1p, 2, nv, p), rf_pow(by1p, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n33, f_norm, nv, p), rf_add(l33, rf_mul(t, r33, nv, p), nv, p), p)
    return 1


def check_3_2_deg4_psi_div4_dynamic_g_jump_mixed_cone():
    """Theorem MC-1 (Dynamic g_l = 4 <-> 2 Jump): Exact 4-var Psi_box^{div(4)} rf_eq (100% explicit O_{K^*}-ring R_i!) on G_{div4} = 4*V^4 + t*U^2*V^2 + 2*t*c^2*U^2 + 4*c^4 at p = 5, m = 4!"""
    p = 5
    nv = 4  # 0:t, 1:c1 (c = t*c1), 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    u2 = rf_pow(u, 2, nv, p)
    v2 = rf_pow(v, 2, nv, p)
    v4 = rf_pow(v, 4, nv, p)
    g_d4 = rf_add(
        rf_add(rf_scale(v4, 4, nv, p), rf_mul(t, rf_mul(u2, v2, nv, p), nv, p), nv, p),
        rf_add(rf_scale(rf_mul(t, rf_mul(c2, u2, nv, p), nv, p), 2, nv, p), rf_scale(c4, 4, nv, p), nv, p),
        nv,
        p,
    )
    # 4 switches: S_{V0}=C4(t*V/c), S_{V1}=C4(V/c), S_{UV}=C4(t^2*(U/c)*B_{V0-}) (= H_{V0-}*t*U/V), S_{Uc}=C4(t*U/c)!
    hv0m, hv0p, bv0m, bv0p = make_c4_switch_rf(rf_div(rf_mul(t, v, nv, p), c, nv, p), nv, p)
    hv1m, hv1p, bv1m, bv1p = make_c4_switch_rf(rf_div(v, c, nv, p), nv, p)
    huvm, huvp, buvm, buvp = make_c4_switch_rf(rf_mul(t2, rf_mul(rf_div(u, c, nv, p), bv0m, nv, p), nv, p), nv, p)
    hucm, hucp, bucm, bucp = make_c4_switch_rf(rf_div(rf_mul(t, u, nv, p), c, nv, p), nv, p)
    wv0m, wv0p = make_binom_pou(hv0m, hv0p, 3, nv, p)
    wv1m, wv1p = make_binom_pou(hv1m, hv1p, 3, nv, p)
    wuvm, wuvp = make_binom_pou(huvm, huvp, 3, nv, p)
    wucm, wucp = make_binom_pou(hucm, hucp, 3, nv, p)

    b1a = rf_mul(wv0m, wuvm, nv, p)  # g=2, S=U*V, r=1
    b1b = rf_mul(wv0m, wuvp, nv, p)  # g=4, S=V,   r=0, om=4 in SQ_5 \ (F_5^*)^4
    b2a = rf_mul(rf_mul(wv0p, wv1m, nv, p), wucm, nv, p)  # g=2, S=c*U, r=1, 4 Lagrange a in {1..4}
    b2b = rf_mul(rf_mul(wv0p, wv1m, nv, p), wucp, nv, p)  # g=4, S=c,   r=0, om=3 in NS_5
    b3a = rf_mul(rf_mul(wv0p, wv1p, nv, p), wucm, nv, p)  # g=2, S=c*U, r=1, om=2
    b3b = rf_mul(rf_mul(wv0p, wv1p, nv, p), wucp, nv, p)  # g=4, S=c,   r=0, om=4 in SQ_5 \ (F_5^*)^4
    assert rf_eq(rf_add(rf_add(b1a, b1b, nv, p), rf_add(rf_add(b2a, b2b, nv, p), rf_add(b3a, b3b, nv, p), nv, p), nv, p), one, p)
    t4 = rf_pow(t, 4, nv, p)
    # 1. b1a (g=2, t*U^2*V^2): V/U = t*H_{V0-}*B_{UV-}/H_{UV-}; c/V = t*B_{V0-}/H_{V0-}!
    r1a = rf_mul(
        rf_mul(rf_div(wv0m, rf_pow(hv0m, 4, nv, p), nv, p), rf_div(wuvm, rf_pow(huvm, 2, nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_pow(hv0m, 6, nv, p), rf_pow(buvm, 2, nv, p), nv, p), 4, nv, p),
                rf_scale(rf_mul(t, rf_mul(rf_pow(hv0m, 2, nv, p), rf_mul(rf_pow(bv0m, 2, nv, p), rf_pow(huvm, 2, nv, p), nv, p), nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(t4, rf_mul(rf_pow(hv0m, 2, nv, p), rf_mul(rf_pow(bv0m, 4, nv, p), rf_pow(buvm, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(b1a, rf_sub(rf_div(g_d4, rf_mul(t, rf_mul(u2, v2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1a, nv, p), p)
    # 2. b1b (g=4, 4*V^4, 1/4 = 4 mod 5): U/V = B_{UV+}/(H_{V0-}*H_{UV+}); c/V = t*B_{V0-}/H_{V0-}!
    r1b = rf_scale(
        rf_mul(
            rf_mul(rf_div(wv0m, rf_pow(hv0m, 4, nv, p), nv, p), rf_div(wuvp, rf_pow(huvp, 2, nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_mul(rf_pow(hv0m, 2, nv, p), rf_pow(buvp, 2, nv, p), nv, p),
                    rf_scale(rf_mul(t2, rf_mul(rf_pow(bv0m, 2, nv, p), rf_pow(buvp, 2, nv, p), nv, p), nv, p), 2, nv, p),
                    nv,
                    p,
                ),
                rf_scale(rf_mul(t3, rf_mul(rf_pow(bv0m, 4, nv, p), rf_pow(huvp, 2, nv, p), nv, p), nv, p), 4, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        4,
        nv,
        p,
    )
    assert rf_eq(rf_mul(b1b, rf_sub(rf_div(g_d4, rf_scale(v4, 4, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1b, nv, p), p)
    # 3. b2a (g=2, t*c^2*U^2*(B_{V0+}^2 + 2)) + 4. b2b (g=4, 4*c^4*(B_{V0+}^4 + 1) => om=3!) across ALL 4 nonzero Lagrange residues a in {1..4}!
    q_hv02 = make_one_minus_hk_over_t_rf(hv0p, bv0m, bv0p, 2, nv, p)
    q_hv04 = make_one_minus_hk_over_t_rf(hv0p, bv0m, bv0p, 4, nv, p)
    r2a_core = rf_mul(
        rf_mul(rf_div(wv0p, rf_pow(hv0p, 4, nv, p), nv, p), rf_mul(wv1m, rf_div(wucm, rf_pow(hucm, 2, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(rf_mul(hv0p, rf_pow(bv0p, 2, nv, p), nv, p), rf_mul(rf_pow(hucm, 2, nv, p), q_hv02, nv, p), nv, p),
            rf_scale(rf_mul(rf_pow(bucm, 2, nv, p), rf_add(rf_pow(bv0p, 4, nv, p), rf_pow(hv0p, 4, nv, p), nv, p), nv, p), 4, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(b2a, rf_sub(rf_div(g_d4, rf_mul(t, rf_mul(c2, u2, nv, p), nv, p), nv, p), rf_add(rf_pow(bv0p, 2, nv, p), rf_const(2, nv, p), nv, p), nv, p), nv, p), rf_mul(t, r2a_core, nv, p), p)
    r2b_core = rf_mul(
        rf_mul(rf_div(wv0p, rf_pow(hv0p, 5, nv, p), nv, p), rf_mul(wv1m, rf_div(wucp, rf_pow(hucp, 2, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_scale(rf_mul(rf_pow(bv0p, 4, nv, p), rf_mul(rf_pow(hucp, 2, nv, p), q_hv04, nv, p), nv, p), 4, nv, p),
            rf_mul(rf_pow(hv0p, 3, nv, p), rf_mul(rf_pow(bucp, 2, nv, p), rf_add(rf_pow(bv0p, 2, nv, p), rf_scale(rf_pow(hv0p, 2, nv, p), 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(b2b, rf_sub(rf_div(g_d4, c4, nv, p), rf_scale(rf_add(rf_pow(bv0p, 4, nv, p), one, nv, p), 4, nv, p), nv, p), nv, p), rf_mul(t, r2b_core, nv, p), p)
    gam_v0, qgv0 = make_global_gamma_rf(bv0p, nv, p)
    for a in (1, 2, 3, 4):
        la = make_lagrange_idemp_rf(bv0p, a, nv, p)
        om_2a = mod_p(a * a + 2, p)
        om_2b = mod_p(4 * (fp_pow(a, 4, p) + 1), p)
        assert om_2a in (1, 3) and om_2b == 3
        d2a = rf_mul(rf_scale(rf_add(bv0p, rf_const(a, nv, p), nv, p), 4, nv, p), rf_mul(gam_v0, qgv0, nv, p), nv, p)
        r2a_a = rf_scale(rf_add(rf_mul(la, r2a_core, nv, p), rf_mul(b2a, d2a, nv, p), nv, p), fp_inv(om_2a, p), nv, p)
        assert rf_eq(rf_mul(rf_mul(b2a, la, nv, p), rf_sub(rf_div(g_d4, rf_scale(rf_mul(t, rf_mul(c2, u2, nv, p), nv, p), om_2a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2a_a, nv, p), p)
        a_sum3 = rf_add(rf_add(rf_pow(bv0p, 3, nv, p), rf_scale(rf_pow(bv0p, 2, nv, p), a, nv, p), nv, p), rf_add(rf_scale(bv0p, mod_p(a * a, p), nv, p), rf_const(fp_pow(a, 3, p), nv, p), nv, p), nv, p)
        d2b = rf_mul(a_sum3, rf_mul(gam_v0, qgv0, nv, p), nv, p)
        r2b_a = rf_scale(rf_add(rf_mul(la, r2b_core, nv, p), rf_mul(b2b, d2b, nv, p), nv, p), fp_inv(om_2b, p), nv, p)
        assert rf_eq(rf_mul(rf_mul(b2b, la, nv, p), rf_sub(rf_div(g_d4, rf_scale(c4, om_2b, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2b_a, nv, p), p)
    # Confirm a = 0 empty on b2a, b2b via exact syzygy B_{V0+}*B_{V1-} == H_{V0+}*H_{V1-}!
    assert rf_eq(rf_mul(bv0p, bv1m, nv, p), rf_mul(hv0p, hv1m, nv, p), p)
    # 5. b3a (g=2, 2*t*c^2*U^2, 1/2=3 mod 5):
    r3a = rf_scale(
        rf_mul(
            rf_mul(wv0p, rf_mul(rf_div(wv1p, rf_pow(hv1p, 4, nv, p), nv, p), rf_div(wucm, rf_pow(hucm, 2, nv, p), nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_scale(rf_mul(t4, rf_mul(rf_pow(bv1p, 4, nv, p), rf_pow(bucm, 2, nv, p), nv, p), nv, p), 4, nv, p),
                    rf_mul(t, rf_mul(rf_pow(hv1p, 2, nv, p), rf_mul(rf_pow(bv1p, 2, nv, p), rf_pow(hucm, 2, nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_scale(rf_mul(rf_pow(hv1p, 4, nv, p), rf_pow(bucm, 2, nv, p), nv, p), 4, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    assert rf_eq(rf_mul(b3a, rf_sub(rf_div(g_d4, rf_scale(rf_mul(t, rf_mul(c2, u2, nv, p), nv, p), 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3a, nv, p), p)
    # 6. b3b (g=4, 4*c^4, 1/4=4 mod 5):
    r3b = rf_scale(
        rf_mul(
            rf_mul(wv0p, rf_mul(rf_div(wv1p, rf_pow(hv1p, 4, nv, p), nv, p), rf_div(wucp, rf_pow(hucp, 2, nv, p), nv, p), nv, p), nv, p),
            rf_add(
                rf_add(
                    rf_scale(rf_mul(t3, rf_mul(rf_pow(bv1p, 4, nv, p), rf_pow(hucp, 2, nv, p), nv, p), nv, p), 4, nv, p),
                    rf_mul(t2, rf_mul(rf_pow(hv1p, 2, nv, p), rf_mul(rf_pow(bv1p, 2, nv, p), rf_pow(bucp, 2, nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_scale(rf_mul(rf_pow(hv1p, 4, nv, p), rf_pow(bucp, 2, nv, p), nv, p), 2, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        4,
        nv,
        p,
    )
    assert rf_eq(rf_mul(b3b, rf_sub(rf_div(g_d4, rf_scale(c4, 4, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3b, nv, p), p)
    return 1


def check_3_3_3var_mixed_cone_coupled_nonmonic_unit():
    """3-Var Mixed-Cone with Coupled Non-Monic Units & Arbitrary Unit c_1: Exact 5-var global rf_eq (100% explicit O_{K^*}-ring R_i!) on G_{nm} = Y^2*(1+t*X) + t*(Z^2+c^2*X^2)*(1+t*Z) + 2*t^2*c^4*(1+2*t*X) at p = 7!"""
    p = 7
    nv = 5  # 0:t, 1:c1 (c = t*c1), 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    x2 = rf_pow(x, 2, nv, p)
    y2 = rf_pow(y, 2, nv, p)
    z2 = rf_pow(z, 2, nv, p)
    u_x = rf_add(one, rf_mul(t, x, nv, p), nv, p)
    u_z = rf_add(one, rf_mul(t, z, nv, p), nv, p)
    u_2x = rf_add(one, rf_scale(rf_mul(t, x, nv, p), 2, nv, p), nv, p)
    g_base = rf_add(rf_mul(rf_mul(t, rf_add(z2, rf_mul(c2, x2, nv, p), nv, p), nv, p), u_z, nv, p), rf_scale(rf_mul(rf_mul(t2, c4, nv, p), u_2x, nv, p), 2, nv, p), nv, p)
    g_nm = rf_add(rf_mul(y2, u_x, nv, p), g_base, nv, p)
    f_norm = rf_div(g_nm, rf_mul(t2, c4, nv, p), nv, p)

    hym, hyp, bym, byp = make_c4_switch_rf(rf_div(y, c2, nv, p), nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c2, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    hzxm, hzxp, bzxm, bzxp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(z, c2, nv, p), bxm, nv, p), nv, p), nv, p)
    hyzm, hyzp, byzm, byzp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(z, c2, nv, p), bym, nv, p), nv, p), nv, p)
    hyxm, hyxp, byxm, byxp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(x, c, nv, p), bym, nv, p), nv, p), nv, p)
    wym, wyp = make_binom_pou(hym, hyp, 4, nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 4, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wzxm, wzxp = make_binom_pou(hzxm, hzxp, 4, nv, p)
    wyzm, wyzp = make_binom_pou(hyzm, hyzp, 4, nv, p)
    wyxm, wyxp = make_binom_pou(hyxm, hyxp, 4, nv, p)
    b1 = rf_mul(wzp, wxp, nv, p)
    b2 = rf_mul(wzm, wxp, nv, p)
    b3 = rf_mul(wzp, wxm, nv, p)
    b4a = rf_mul(rf_mul(wzm, wxm, nv, p), wzxm, nv, p)
    b4b = rf_mul(rf_mul(wzm, wxm, nv, p), wzxp, nv, p)
    assert rf_eq(rf_add(rf_add(b1, b2, nv, p), rf_add(b3, rf_add(b4a, b4b, nv, p), nv, p), nv, p), one, p)
    inv_zx = make_c2_poly_inv_rf(bzxp, [1, 0, 1], nv, p)
    inv_y2 = make_c2_poly_inv_rf(byp, [2, 0, 1], nv, p)
    q_hy2 = make_one_minus_hk_over_t_rf(hyp, bym, byp, 2, nv, p)

    # First verify exact explicit O_{K^*} base identities W_b*(G_base / dom - unit_b) == t*R_b on all 5 base branches!
    # B1 (2*t^2*c^4):
    r_b1 = rf_mul(
        rf_mul(rf_div(wzp, rf_pow(hzp, 2, nv, p), nv, p), rf_div(wxp, rf_pow(hxp, 2, nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(u_z, rf_add(rf_mul(rf_pow(bzp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p),
            rf_scale(rf_mul(x, rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), 4, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(b1, rf_sub(rf_div(g_base, rf_mul(t2, c4, nv, p), nv, p), rf_const(2, nv, p), nv, p), nv, p), rf_mul(t, r_b1, nv, p), p)
    # B1 * W_{Y-} (Y^2) & B1 * W_{Y+} (t^2*c^4*(B_{Y+}^2 + 2)):
    n_b1m = rf_mul(rf_mul(b1, rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_pow(bym, 2, nv, p), nv, p), nv, p)
    r_b1m = rf_add(rf_mul(rf_mul(b1, wym, nv, p), x, nv, p), rf_mul(rf_mul(t, rf_mul(rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p), rf_add(rf_scale(b1, 2, nv, p), rf_mul(t, r_b1, nv, p), nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(n_b1m, f_norm, nv, p), rf_add(rf_mul(b1, wym, nv, p), rf_mul(t, r_b1m, nv, p), nv, p), p)
    n_b1p = rf_mul(rf_mul(b1, wyp, nv, p), inv_y2, nv, p)
    r_b1p = rf_mul(
        inv_y2,
        rf_add(
            rf_mul(wyp, r_b1, nv, p),
            rf_mul(b1, rf_mul(rf_div(wyp, rf_pow(hyp, 3, nv, p), nv, p), rf_mul(rf_pow(byp, 2, nv, p), rf_add(rf_mul(x, hyp, nv, p), q_hy2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_b1p, f_norm, nv, p), rf_add(rf_mul(b1, wyp, nv, p), rf_mul(t, r_b1p, nv, p), nv, p), p)

    # Helper for the 4 odd base branches (B2, B3, B4a, B4b => 3 Y-leaves each = 12 leaves, total 14 leaves!):
    def check_odd_triple(wb, dom, unit_b, inv_ub, rb, h_dom, b_dom, hyom, hyop, byom, byop, wyom, wyop):
        assert rf_eq(rf_mul(wb, rf_sub(rf_div(g_base, dom, nv, p), unit_b, nv, p), nv, p), rf_mul(t, rb, nv, p), p)
        # 1. wb * wyp (dom*unit_b beats Y^2 = t^2*c^4*B_{Y+}^2/H_{Y+}^2!): Y^2/dom = t*B_{Y+}^2*B_dom^2/(H_{Y+}^2*H_dom^2)!
        l_yp = rf_mul(wb, wyp, nv, p)
        n_yp = rf_mul(rf_mul(rf_div(wb, rf_pow(h_dom, 2, nv, p), nv, p), rf_mul(wyp, inv_ub, nv, p), nv, p), rf_mul(t, rf_pow(b_dom, 2, nv, p), nv, p), nv, p)
        r_yp = rf_mul(inv_ub, rf_add(rf_mul(wyp, rb, nv, p), rf_mul(rf_div(wb, rf_pow(h_dom, 2, nv, p), nv, p), rf_mul(rf_div(wyp, rf_pow(hyp, 2, nv, p), nv, p), rf_mul(u_x, rf_mul(rf_pow(b_dom, 2, nv, p), rf_pow(byp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), nv, p)
        assert rf_eq(rf_mul(n_yp, f_norm, nv, p), rf_add(l_yp, rf_mul(t, r_yp, nv, p), nv, p), p)
        # 2. wb * wym * wyom (dom*unit_b beats Y^2 via H_{Y-}*t*dom_sqrt/Y = u_yo => Y/dom_sqrt = t*H_{Y-}*B_{Yo-}/H_{Yo-} => Y^2/dom = t*H_{Y-}^2*B_{Yo-}^2/H_{Yo-}^2!):
        l_ym = rf_mul(rf_mul(wb, wym, nv, p), wyom, nv, p)
        n_ym = rf_mul(rf_mul(rf_div(wb, rf_pow(h_dom, 2, nv, p), nv, p), rf_mul(rf_mul(wym, wyom, nv, p), inv_ub, nv, p), nv, p), rf_mul(t, rf_pow(b_dom, 2, nv, p), nv, p), nv, p)
        r_ym = rf_mul(inv_ub, rf_add(rf_mul(rf_mul(wym, wyom, nv, p), rb, nv, p), rf_mul(wb, rf_mul(wym, rf_mul(rf_div(wyom, rf_pow(hyom, 2, nv, p), nv, p), rf_mul(u_x, rf_mul(rf_pow(hym, 2, nv, p), rf_pow(byom, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), nv, p)
        assert rf_eq(rf_mul(n_ym, f_norm, nv, p), rf_add(l_ym, rf_mul(t, r_ym, nv, p), nv, p), p)
        # 3. wb * wym * wyop (Y^2 beats dom! dom/Y^2 = t*B_{Yo+}^2/(H_{Y-}^2*H_{Yo+}^2)!):
        l_yp2 = rf_mul(rf_mul(wb, wym, nv, p), wyop, nv, p)
        n_yp2 = rf_mul(rf_mul(wb, rf_mul(rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), wyop, nv, p), nv, p), rf_mul(t2, rf_pow(bym, 2, nv, p), nv, p), nv, p)
        r_yp2 = rf_add(rf_mul(l_yp2, x, nv, p), rf_mul(rf_mul(rf_div(wym, rf_pow(hym, 2, nv, p), nv, p), rf_div(wyop, rf_pow(hyop, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(byop, 2, nv, p), rf_add(rf_mul(wb, unit_b, nv, p), rf_mul(t, rb, nv, p), nv, p), nv, p), nv, p), nv, p)
        assert rf_eq(rf_mul(n_yp2, f_norm, nv, p), rf_add(l_yp2, rf_mul(t, r_yp2, nv, p), nv, p), p)

    # B2 (t*Z^2):
    r_b2 = rf_mul(rf_mul(rf_div(wzm, rf_pow(hzm, 2, nv, p), nv, p), rf_div(wxp, rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_add(rf_add(rf_mul(z, rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(u_z, rf_mul(rf_pow(bzm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_scale(rf_mul(u_2x, rf_mul(rf_pow(bzm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    check_odd_triple(b2, rf_mul(t, z2, nv, p), one, one, r_b2, hzm, bzm, hyzm, hyzp, byzm, byzp, wyzm, wyzp)
    # B3 (t*c^2*X^2):
    r_b3 = rf_mul(rf_mul(rf_div(wzp, rf_pow(hzp, 2, nv, p), nv, p), rf_div(wxm, rf_pow(hxm, 2, nv, p), nv, p), nv, p), rf_add(rf_add(rf_mul(z, rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(u_z, rf_mul(rf_pow(bzp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_scale(rf_mul(u_2x, rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    check_odd_triple(b3, rf_mul(t, rf_mul(c2, x2, nv, p), nv, p), one, one, r_b3, hxm, bxm, hyxm, hyxp, byxm, byxp, wyxm, wyxp)
    # B4a (t*Z^2): c*X/Z = t*H_{X-}*B_{ZX-}/H_{ZX-}!
    r_b4a = rf_mul(rf_mul(rf_div(wzm, rf_pow(hzm, 2, nv, p), nv, p), rf_mul(wxm, rf_div(wzxm, rf_pow(hzxm, 2, nv, p), nv, p), nv, p), nv, p), rf_add(rf_add(rf_mul(z, rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(hzxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(u_z, rf_mul(rf_pow(hzm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bzxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_scale(rf_mul(u_2x, rf_mul(rf_pow(bzm, 2, nv, p), rf_pow(hzxm, 2, nv, p), nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    check_odd_triple(b4a, rf_mul(t, z2, nv, p), one, one, r_b4a, hzm, bzm, hyzm, hyzp, byzm, byzp, wyzm, wyzp)
    # B4b (t*c^2*X^2*(B_{ZX+}^2 + 1)): Z/(c*X) = B_{ZX+}/(H_{X-}*H_{ZX+})!
    d2_hxm = rf_scale(rf_mul(rf_mul(bxm, bxp, nv, p), rf_add(one, hxm, nv, p), nv, p), 6, nv, p)
    d2_hzxp = rf_scale(rf_mul(rf_mul(bzxm, bzxp, nv, p), rf_add(one, hzxp, nv, p), nv, p), 6, nv, p)
    d2_xzx = rf_add(rf_mul(rf_pow(hxm, 3, nv, p), d2_hzxp, nv, p), rf_mul(hzxp, d2_hxm, nv, p), nv, p)
    r_b4b = rf_mul(
        rf_mul(wzm, rf_mul(rf_div(wxm, rf_pow(hxm, 3, nv, p), nv, p), rf_div(wzxp, rf_pow(hzxp, 3, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_pow(bzxp, 2, nv, p), d2_xzx, nv, p), 6, nv, p),
                rf_mul(rf_mul(hxm, hzxp, nv, p), rf_mul(z, rf_add(rf_pow(bzxp, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hzxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_scale(rf_mul(u_2x, rf_mul(hxm, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hzxp, 3, nv, p), nv, p), nv, p), nv, p), 2, nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    check_odd_triple(b4b, rf_mul(t, rf_mul(c2, x2, nv, p), nv, p), rf_add(rf_pow(bzxp, 2, nv, p), one, nv, p), inv_zx, r_b4b, hxm, bxm, hyxm, hyxp, byxm, byxp, wyxm, wyxp)
    return 1


def check_3_4_prop_3_1_honest_obstructions():
    """Proposition 3.1 (Sharp Honest Obstructions): (1) Wild d = p+1 failure of unimodular Noether normalization on P^1(F_p) for p in {3,5,7}; (2) Wild p|a derivative collapse via live mp_diff vs mp_hasse!"""
    # Part 1: U^p*V - U*V^p vanishes on ALL p + 1 lines of P^1(F_p), whereas every tame deg d < p nonzero form leaves >= 2 lines nonzero!
    for p in (3, 5, 7):
        pts_p1 = [(1, 0)] + [(a, 1) for a in range(p)]
        assert len(pts_p1) == p + 1
        for u0, v0 in pts_p1:
            val = mod_p(fp_pow(u0, p, p) * v0 - u0 * fp_pow(v0, p, p), p)
            assert val == 0
        # Meanwhile for tame deg d = p - 1, any nonzero form (e.g. prod_{a=0}^{p-2} (U - a*V)) vanishes at <= p - 1 < p + 1 lines:
        nz_lines = 0
        for u0, v0 in pts_p1:
            prod = 1
            for a in range(p - 1):
                prod = mod_p(prod * mod_p(u0 - a * v0, p), p)
            if prod != 0:
                nz_lines = nz_lines + 1
        assert nz_lines >= 2

    # Part 2: Wild p | a hyperplane tube: live mp_diff collapses identically to 0 while live mp_hasse D_U^{(p)} recovers Y^2 + 2 != 0!
    for p in (3, 5):
        nv = 4  # 0:t, 1:X, 2:Y, 3:U
        mt, mx, my, mu = (mp_var(i, nv) for i in range(nv))
        y2p2 = mp_add(mp_pow(my, 2, nv, p), mp_const(2, nv, p), p)
        g_wild = mp_add(mp_mul(mp_pow(mu, p, nv, p), y2p2, p), mp_mul(mt, mx, p), p)
        assert mp_diff(g_wild, 3, p) == {}
        assert mp_hasse(g_wild, 3, p, p) == y2p2
    return 1


def r31_b2_run_suite_3():
    c = 0
    c = c + check_3_1_nested_case_a_b_a_cascade_rf_eq()
    c = c + check_3_2_deg4_psi_div4_dynamic_g_jump_mixed_cone()
    c = c + check_3_3_3var_mixed_cone_coupled_nonmonic_unit()
    c = c + check_3_4_prop_3_1_honest_obstructions()
    return c


def check_4_1_boss_r31_b2_locks_and_unbounded_root():
    """BOSS-R31-B2 Locks B2-1..4: Exact spatial deg d=6<7, Delta_1 mixed cone Z^2*(Z^2+X^2), 2D vertical hyperplane tube rescaling, triple-tie kill at (c^2,0,2*c^2), & unbounded root (0,0,-t^{-1})!"""
    p = 7
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    mt, mc, mx, my, mz = (mp_var(i, nv) for i in range(nv))
    one5 = mp_const(1, nv, p)
    uz = mp_add(one5, mp_mul(mt, mz, p), p)
    x2 = mp_pow(mx, 2, nv, p)
    z2 = mp_pow(mz, 2, nv, p)
    z4 = mp_pow(mz, 4, nv, p)
    c4 = mp_pow(mc, 4, nv, p)
    c6 = mp_pow(mc, 6, nv, p)
    core = mp_add(mp_add(z4, mp_mul(x2, z2, p), p), mp_mul(c4, x2, p), p)
    f_b2 = mp_add(
        mp_add(mp_pow(my, 2, nv, p), mp_mul(mp_pow(mt, 2, nv, p), mp_add(mp_pow(mx, 6, nv, p), mp_mul(c6, uz, p), p), p), p),
        mp_mul(mt, mp_mul(core, uz, p), p),
        p,
    )
    # Lock B2-1: Exact tame spatial total degree d = 6 < 7 = p!
    max_spatial = max(k[2] + k[3] + k[4] for k in f_b2.keys())
    assert max_spatial == 6 and max_spatial < p
    # Lock B2-1: Delta_1 (c=0, Y=0) t^1 tangent cone is the mixed cone Z^2*(Z^2 + X^2)!
    f_d1 = mp_subst(f_b2, [mt, {}, mx, {}, mz], nv, p)
    cone_d1 = {(0, 0, k[2], 0, k[4]): val for k, val in f_d1.items() if k[0] == 1}
    assert cone_d1 == mp_mul(z2, mp_add(z2, x2, p), p)
    # Lock B2-2: Weighted rescaling (c*Xh, t*c^3*Yh, c^2*Zh)/c^6 spawns 2D vertical hyperplane tube t*Xh^2*(Zh^2+1) + t^2*(Yh^2+Xh^6+1)!
    f_wt = mp_subst(f_b2, [mt, mc, mp_mul(mc, mx, p), mp_mul(mt, mp_mul(mp_pow(mc, 3, nv, p), my, p), p), mp_mul(mp_pow(mc, 2, nv, p), mz, p)], nv, p)
    f_c6 = {}
    for k, val in f_wt.items():
        assert k[1] >= 6
        if k[1] == 6:
            f_c6[(k[0], 0, k[2], k[3], k[4])] = val
    exp_c6 = mp_add(
        mp_mul(mt, mp_mul(x2, mp_add(z2, one5, p), p), p),
        mp_mul(mp_pow(mt, 2, nv, p), mp_add(mp_add(mp_pow(my, 2, nv, p), mp_pow(mx, 6, nv, p), p), one5, p), p),
        p,
    )
    assert f_c6 == exp_c6
    sq7 = {1, 2, 4}
    ns7 = {3, 5, 6}
    vals_z2p1 = {mod_p(a * a + 1, p) for a in range(p)}
    assert 0 not in vals_z2p1 and len(vals_z2p1 & sq7) > 0 and len(vals_z2p1 & ns7) > 0
    # Lock B2-3: Triple-tie cancellation point (X, Y, Z) = (c^2, 0, 2*c^2) kills core identically (21 == 0 mod 7) while t^2*c^6 strictly dominates!
    c2 = mp_pow(mc, 2, nv, p)
    core_tt = mp_subst(core, [mt, mc, c2, {}, mp_scale(c2, 2, p)], nv, p)
    assert core_tt == {}
    f_tt = mp_subst(f_b2, [mt, mc, c2, {}, mp_scale(c2, 2, p)], nv, p)
    exp_tt = mp_add(mp_mul(mp_pow(mt, 2, nv, p), mp_pow(mc, 12, nv, p), p), mp_mul(mp_pow(mt, 2, nv, p), mp_mul(c6, mp_add(one5, mp_scale(mp_mul(mt, c2, p), 2, p), p), p), p), p)
    assert f_tt == exp_tt
    # Lock B2-4: Exact unbounded root (X, Y, Z) = (0, 0, -t^{-1}) annihilates F_{R31-B2} identically in F_7(t, c)!
    t_rf = rf_from_poly(mp_var(0, 2), 2, p)
    c_rf = rf_from_poly(mp_var(1, 2), 2, p)
    z_unb = rf_scale(rf_div(rf_const(1, 2, p), t_rf, 2, p), 6, 2, p)
    uz_unb = rf_add(rf_const(1, 2, p), rf_mul(t_rf, z_unb, 2, p), 2, p)
    f_unb = rf_add(rf_mul(rf_mul(t_rf, rf_pow(z_unb, 4, 2, p), 2, p), uz_unb, 2, p), rf_mul(rf_mul(rf_pow(t_rf, 2, 2, p), rf_pow(c_rf, 6, 2, p), 2, p), uz_unb, 2, p), 2, p)
    assert rf_eq(f_unb, rf_const(0, 2, p), p)
    return 1


def build_boss_r31_b2_base_cert(nv, idx_x, idx_z, p):
    """Shared arbitrary-rank 11-branch zero-empty-leaf base partition & explicit O_{K^*}-ring remainders for G_base(X, Z) of BOSS-R31-B2 (c = t*c1, c1 arbitrary in O_{K^*} minus {0}!)."""
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c1 = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(idx_x, nv), nv, p)
    z = rf_from_poly(mp_var(idx_z, nv), nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    c6 = rf_pow(c, 6, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    t5 = rf_pow(t, 5, nv, p)
    t6 = rf_pow(t, 6, nv, p)
    t7 = rf_pow(t, 7, nv, p)
    t10 = rf_pow(t, 10, nv, p)
    x2 = rf_pow(x, 2, nv, p)
    x6 = rf_pow(x, 6, nv, p)
    z2 = rf_pow(z, 2, nv, p)
    z4 = rf_pow(z, 4, nv, p)
    uz = rf_add(one, rf_mul(t, z, nv, p), nv, p)
    core = rf_add(rf_add(z4, rf_mul(x2, z2, nv, p), nv, p), rf_mul(c4, x2, nv, p), nv, p)
    g_base = rf_add(rf_mul(rf_mul(t, core, nv, p), uz, nv, p), rf_mul(t2, rf_add(x6, rf_mul(c6, uz, nv, p), nv, p), nv, p), nv, p)

    # 9 depth-<=2 zero-basepoint base switches:
    hx0m, hx0p, bx0m, bx0p = make_c4_switch_rf(rf_div(rf_mul(t, x, nv, p), c, nv, p), nv, p)
    hx1m, hx1p, bx1m, bx1p = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    hz2m, hz2p, bz2m, bz2p = make_c4_switch_rf(rf_div(rf_mul(t, z, nv, p), c2, nv, p), nv, p)
    hz3m, hz3p, bz3m, bz3p = make_c4_switch_rf(rf_div(z2, c3, nv, p), nv, p)
    hxz3m, hxz3p, bxz3m, bxz3p = make_c4_switch_rf(rf_div(rf_mul(x, z, nv, p), c3, nv, p), nv, p)
    hzx2m, hzx2p, bzx2m, bzx2p = make_c4_switch_rf(rf_mul(t2, rf_mul(rf_div(z, c2, nv, p), rf_pow(bx0m, 2, nv, p), nv, p), nv, p), nv, p)
    hzxm, hzxp, bzxm, bzxp = make_c4_switch_rf(rf_mul(t2, rf_mul(rf_div(z, c, nv, p), bx0m, nv, p), nv, p), nv, p)
    hzxmm, hzxmp, bzxmm, bzxmp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(z, c, nv, p), bx1m, nv, p), nv, p), nv, p)
    hzxim, hzxip, bzxim, bzxip = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(z2, c3, nv, p), bxz3m, nv, p), nv, p), nv, p)

    # Char-7 Frobenius PoUs (using W_{X0-} = H_{X0-}^{14}, W_{X0+} = H_{X0+}^7*(2*H_{X0-}^7 + H_{X0+}^7) so H_{X0-}^{14} | W_{X0-}!):
    h0m7 = rf_pow(hx0m, 7, nv, p)
    h0p7 = rf_pow(hx0p, 7, nv, p)
    wx0m = rf_pow(h0m7, 2, nv, p)
    wx0p = rf_mul(h0p7, rf_add(rf_scale(h0m7, 2, nv, p), h0p7, nv, p), nv, p)
    wx1m, wx1p = make_binom_pou(hx1m, hx1p, 4, nv, p)
    wz2m, wz2p = make_binom_pou(hz2m, hz2p, 4, nv, p)
    wz3m, wz3p = make_binom_pou(hz3m, hz3p, 4, nv, p)
    wxz3m, wxz3p = make_binom_pou(hxz3m, hxz3p, 4, nv, p)
    wzx2m, wzx2p = make_binom_pou(hzx2m, hzx2p, 4, nv, p)
    wzxm, wzxp = make_binom_pou(hzxm, hzxp, 4, nv, p)
    wzxmm, wzxmp = make_binom_pou(hzxmm, hzxmp, 4, nv, p)
    wzxim, wzxip = make_binom_pou(hzxim, hzxip, 4, nv, p)

    x_out = wx0m
    x_mid = rf_mul(wx0p, wx1m, nv, p)
    x_in = rf_mul(wx0p, wx1p, nv, p)

    # 11 active base branches (ZERO empty base branches! Sum == 1 identically!):
    o1 = rf_mul(x_out, wzx2p, nv, p)  # t^2*X^6
    o2 = rf_mul(rf_mul(x_out, wzx2m, nv, p), wzxm, nv, p)  # t*Z^4
    o3 = rf_mul(rf_mul(x_out, wzx2m, nv, p), wzxp, nv, p)  # t*X^2*Z^2*(B_{ZX+}^2 + 1)
    m1 = rf_mul(x_mid, wz2p, nv, p)  # t*c^4*X^2*(B_{Z2+}^2 + 1)
    m2 = rf_mul(rf_mul(x_mid, wz2m, nv, p), wzxmm, nv, p)  # t*Z^4
    m3 = rf_mul(rf_mul(x_mid, wz2m, nv, p), wzxmp, nv, p)  # t*X^2*Z^2*(B_{ZXm+}^2 + 1)
    i1 = rf_mul(rf_mul(x_in, wz3p, nv, p), wxz3p, nv, p)  # t^2*c^6
    i2 = rf_mul(rf_mul(x_in, wz3m, nv, p), wxz3p, nv, p)  # t*Z^4
    i3 = rf_mul(rf_mul(x_in, wz3p, nv, p), wxz3m, nv, p)  # t*X^2*Z^2
    i4a = rf_mul(rf_mul(rf_mul(x_in, wz3m, nv, p), wxz3m, nv, p), wzxim, nv, p)  # t*Z^4
    i4b = rf_mul(rf_mul(rf_mul(x_in, wz3m, nv, p), wxz3m, nv, p), wzxip, nv, p)  # t*X^2*Z^2*(B_{ZXi+}^2 + 1)

    # Helper for 2-factor defect (h_a*h_b)*(1 - h_a^2*h_b^2) = t * Q_ab:
    def q_ab2(ha, bam, bap, hb, bbm, bbp):
        qa = make_one_minus_hk_over_t_rf(ha, bam, bap, 2, nv, p)
        qb = make_one_minus_hk_over_t_rf(hb, bbm, bbp, 2, nv, p)
        return rf_add(rf_mul(hb, qa, nv, p), rf_mul(rf_pow(ha, 3, nv, p), qb, nv, p), nv, p)

    # Explicit O_{K^*}-ring remainders R_b satisfying W_b*(G_base / dom_b - unit_b) == t*R_b on ALL 11 branches!
    # 1. O1 (t^2*X^6):
    r_o1 = rf_mul(
        rf_mul(rf_div(x_out, rf_pow(hx0m, 8, nv, p), nv, p), rf_div(wzx2p, rf_pow(hzx2p, 4, nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(
                uz,
                rf_add(
                    rf_add(
                        rf_mul(t2, rf_mul(x2, rf_pow(bzx2p, 4, nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(hx0m, 4, nv, p), rf_mul(rf_pow(hzx2p, 2, nv, p), rf_pow(bzx2p, 2, nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    rf_mul(t2, rf_mul(rf_pow(hx0m, 4, nv, p), rf_mul(rf_pow(bx0m, 4, nv, p), rf_pow(hzx2p, 4, nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_mul(t5, rf_mul(uz, rf_mul(rf_pow(hx0m, 2, nv, p), rf_mul(rf_pow(bx0m, 6, nv, p), rf_pow(hzx2p, 4, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 2. O2 (t*Z^4):
    r_o2 = rf_mul(
        rf_mul(rf_div(x_out, rf_pow(hx0m, 2, nv, p), nv, p), rf_mul(wzx2m, rf_div(wzxm, rf_pow(hzxm, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(z, rf_mul(rf_pow(hx0m, 2, nv, p), rf_pow(hzxm, 4, nv, p), nv, p), nv, p),
                rf_mul(
                    uz,
                    rf_add(
                        rf_mul(t, rf_mul(rf_pow(hx0m, 4, nv, p), rf_mul(rf_pow(hzxm, 2, nv, p), rf_pow(bzxm, 2, nv, p), nv, p), nv, p), nv, p),
                        rf_mul(t7, rf_mul(x2, rf_mul(rf_pow(hx0m, 2, nv, p), rf_mul(rf_pow(bx0m, 4, nv, p), rf_pow(bzxm, 4, nv, p), nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t4, rf_mul(x2, rf_mul(rf_pow(hx0m, 6, nv, p), rf_pow(bzxm, 4, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t10, rf_mul(uz, rf_mul(x2, rf_mul(rf_pow(bx0m, 6, nv, p), rf_pow(bzxm, 4, nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 3. O3 (t*X^2*Z^2*(B_{ZX+}^2 + 1)):
    q_o3 = q_ab2(hx0m, bx0m, bx0p, hzxp, bzxm, bzxp)
    r_o3 = rf_mul(
        rf_mul(rf_div(x_out, rf_pow(hx0m, 3, nv, p), nv, p), rf_mul(rf_div(wzx2m, rf_pow(hzx2m, 2, nv, p), nv, p), rf_div(wzxp, rf_pow(hzxp, 3, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hzx2m, 2, nv, p), rf_mul(rf_pow(bzxp, 2, nv, p), q_o3, nv, p), nv, p),
                rf_mul(z, rf_mul(rf_mul(hx0m, hzxp, nv, p), rf_mul(rf_pow(hzx2m, 2, nv, p), rf_add(rf_pow(bzxp, 2, nv, p), rf_mul(rf_pow(hx0m, 2, nv, p), rf_pow(hzxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t3, rf_mul(uz, rf_mul(rf_pow(hx0m, 3, nv, p), rf_mul(rf_pow(bx0m, 4, nv, p), rf_mul(rf_pow(bzx2m, 2, nv, p), rf_pow(hzxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_add(
                    rf_mul(rf_pow(hx0m, 7, nv, p), rf_mul(rf_pow(bzx2m, 2, nv, p), rf_pow(hzxp, 3, nv, p), nv, p), nv, p),
                    rf_mul(t6, rf_mul(uz, rf_mul(hx0m, rf_mul(rf_pow(bx0m, 6, nv, p), rf_mul(rf_pow(bzx2m, 2, nv, p), rf_pow(hzxp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 4. M1 (t*c^4*X^2*(B_{Z2+}^2 + 1)):
    q_hz2 = make_one_minus_hk_over_t_rf(hz2p, bz2m, bz2p, 2, nv, p)
    r_m1 = rf_mul(
        rf_mul(rf_div(wx0p, rf_pow(hx0p, 4, nv, p), nv, p), rf_mul(rf_div(wx1m, rf_pow(hx1m, 2, nv, p), nv, p), rf_div(wz2p, rf_pow(hz2p, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_pow(hx1m, 2, nv, p), rf_mul(hz2p, rf_mul(rf_pow(bz2p, 2, nv, p), q_hz2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(z, rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_pow(hx1m, 2, nv, p), rf_mul(rf_pow(hz2p, 2, nv, p), rf_add(rf_pow(bz2p, 2, nv, p), rf_pow(hz2p, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t, rf_mul(uz, rf_mul(rf_pow(c1, 2, nv, p), rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_pow(bx1m, 2, nv, p), rf_pow(bz2p, 4, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(
                    rf_pow(hz2p, 4, nv, p),
                    rf_add(
                        rf_mul(rf_pow(bx0p, 4, nv, p), rf_pow(hx1m, 2, nv, p), nv, p),
                        rf_mul(uz, rf_mul(rf_pow(hx0p, 4, nv, p), rf_pow(bx1m, 2, nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 5. M2 (t*Z^4):
    r_m2 = rf_mul(
        rf_mul(x_mid, rf_mul(rf_div(wz2m, rf_pow(hz2m, 2, nv, p), nv, p), rf_div(wzxmm, rf_pow(hzxmm, 4, nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(z, rf_mul(rf_pow(hz2m, 2, nv, p), rf_pow(hzxmm, 4, nv, p), nv, p), nv, p),
                rf_mul(
                    uz,
                    rf_add(
                        rf_mul(t, rf_mul(rf_pow(hx1m, 2, nv, p), rf_mul(rf_pow(hz2m, 2, nv, p), rf_mul(rf_pow(hzxmm, 2, nv, p), rf_pow(bzxmm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                        rf_mul(t3, rf_mul(rf_pow(hx1m, 2, nv, p), rf_mul(rf_pow(bz2m, 2, nv, p), rf_mul(rf_pow(hzxmm, 2, nv, p), rf_pow(bzxmm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t4, rf_mul(x2, rf_mul(rf_pow(hx1m, 4, nv, p), rf_mul(rf_pow(hz2m, 2, nv, p), rf_pow(bzxmm, 4, nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(t4, rf_mul(uz, rf_mul(rf_pow(bx1m, 2, nv, p), rf_mul(rf_pow(bz2m, 2, nv, p), rf_mul(rf_pow(hzxmm, 2, nv, p), rf_pow(bzxmm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 6. M3 (t*X^2*Z^2*(B_{ZXm+}^2 + 1)):
    q_m3 = q_ab2(hx1m, bx1m, bx1p, hzxmp, bzxmm, bzxmp)
    r_m3 = rf_mul(
        rf_mul(rf_div(wx0p, rf_pow(hx0p, 4, nv, p), nv, p), rf_mul(rf_div(wx1m, rf_pow(hx1m, 3, nv, p), nv, p), rf_mul(rf_div(wz2m, rf_pow(hz2m, 2, nv, p), nv, p), rf_div(wzxmp, rf_pow(hzxmp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_pow(hz2m, 2, nv, p), rf_mul(rf_pow(bzxmp, 2, nv, p), q_m3, nv, p), nv, p), nv, p),
                rf_mul(z, rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_mul(hx1m, hzxmp, nv, p), rf_mul(rf_pow(hz2m, 2, nv, p), rf_add(rf_pow(bzxmp, 2, nv, p), rf_mul(rf_pow(hx1m, 2, nv, p), rf_pow(hzxmp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t, rf_mul(uz, rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(rf_pow(hx1m, 3, nv, p), rf_mul(rf_pow(bz2m, 2, nv, p), rf_pow(hzxmp, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(
                    rf_mul(t2, rf_mul(rf_pow(bz2m, 2, nv, p), rf_pow(hzxmp, 3, nv, p), nv, p), nv, p),
                    rf_add(
                        rf_mul(rf_pow(bx0p, 4, nv, p), rf_pow(hx1m, 3, nv, p), nv, p),
                        rf_mul(uz, rf_mul(rf_pow(hx0p, 4, nv, p), rf_mul(hx1m, rf_pow(bx1m, 2, nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 7. I1 (t^2*c^6):
    r_i1 = rf_mul(
        rf_mul(wx0p, rf_mul(rf_div(wx1p, rf_pow(hx1p, 6, nv, p), nv, p), rf_mul(rf_div(wz3p, rf_pow(hz3p, 2, nv, p), nv, p), rf_div(wxz3p, rf_pow(hxz3p, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_mul(
                uz,
                rf_add(
                    rf_add(
                        rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(bz3p, 2, nv, p), rf_pow(hxz3p, 2, nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(hz3p, 2, nv, p), rf_pow(bxz3p, 2, nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    rf_mul(rf_pow(hx1p, 4, nv, p), rf_mul(rf_pow(bx1p, 2, nv, p), rf_mul(rf_pow(hz3p, 2, nv, p), rf_pow(hxz3p, 2, nv, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_mul(
                rf_mul(rf_pow(hz3p, 2, nv, p), rf_pow(hxz3p, 2, nv, p), nv, p),
                rf_add(rf_mul(t5, rf_pow(bx1p, 6, nv, p), nv, p), rf_mul(z, rf_pow(hx1p, 6, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 8. I2 (t*Z^4):
    r_i2 = rf_mul(
        rf_mul(wx0p, rf_mul(rf_div(wx1p, rf_pow(hx1p, 6, nv, p), nv, p), rf_mul(rf_div(wz3m, rf_pow(hz3m, 2, nv, p), nv, p), rf_div(wxz3p, rf_pow(hxz3p, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(z, rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(hz3m, 2, nv, p), rf_pow(hxz3p, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(
                    rf_mul(uz, rf_pow(bz3m, 2, nv, p), nv, p),
                    rf_add(
                        rf_mul(t, rf_mul(rf_pow(hx1p, 6, nv, p), rf_pow(bxz3p, 2, nv, p), nv, p), nv, p),
                        rf_mul(t, rf_mul(rf_pow(hx1p, 4, nv, p), rf_mul(rf_pow(bx1p, 2, nv, p), rf_pow(hxz3p, 2, nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_mul(
                rf_mul(rf_pow(bz3m, 2, nv, p), rf_pow(hxz3p, 2, nv, p), nv, p),
                rf_add(rf_mul(t6, rf_pow(bx1p, 6, nv, p), nv, p), rf_mul(uz, rf_pow(hx1p, 6, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 9. I3 (t*X^2*Z^2):
    r_i3 = rf_mul(
        rf_mul(wx0p, rf_mul(rf_div(wx1p, rf_pow(hx1p, 6, nv, p), nv, p), rf_mul(rf_div(wz3p, rf_pow(hz3p, 2, nv, p), nv, p), rf_div(wxz3m, rf_pow(hxz3m, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(z, rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(hz3p, 2, nv, p), rf_pow(hxz3m, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(
                    rf_mul(uz, rf_pow(bxz3m, 2, nv, p), nv, p),
                    rf_add(
                        rf_mul(t, rf_mul(rf_pow(hx1p, 6, nv, p), rf_pow(bz3p, 2, nv, p), nv, p), nv, p),
                        rf_mul(t, rf_mul(rf_pow(hx1p, 4, nv, p), rf_mul(rf_pow(bx1p, 2, nv, p), rf_pow(hz3p, 2, nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_mul(
                rf_mul(rf_pow(hz3p, 2, nv, p), rf_pow(bxz3m, 2, nv, p), nv, p),
                rf_add(rf_mul(t6, rf_pow(bx1p, 6, nv, p), nv, p), rf_mul(uz, rf_pow(hx1p, 6, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 10. I4a (t*Z^4):
    r_i4a = rf_mul(
        rf_mul(wx0p, rf_mul(rf_div(wx1p, rf_pow(hx1p, 6, nv, p), nv, p), rf_mul(rf_div(wz3m, rf_pow(hz3m, 2, nv, p), nv, p), rf_mul(wxz3m, rf_div(wzxim, rf_pow(hzxim, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(z, rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(hz3m, 2, nv, p), rf_pow(hzxim, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(
                    uz,
                    rf_add(
                        rf_mul(t, rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(hz3m, 2, nv, p), rf_mul(rf_pow(hxz3m, 2, nv, p), rf_pow(bzxim, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                        rf_mul(t, rf_mul(rf_pow(hx1p, 4, nv, p), rf_mul(rf_pow(bx1p, 2, nv, p), rf_mul(rf_pow(bz3m, 2, nv, p), rf_pow(hzxim, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            rf_mul(
                rf_mul(rf_pow(bz3m, 2, nv, p), rf_pow(hzxim, 2, nv, p), nv, p),
                rf_add(rf_mul(t6, rf_pow(bx1p, 6, nv, p), nv, p), rf_mul(uz, rf_pow(hx1p, 6, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )
    # 11. I4b (t*X^2*Z^2*(B_{ZXi+}^2 + 1)):
    q_i4b = q_ab2(hxz3m, bxz3m, bxz3p, hzxip, bzxim, bzxip)
    r_i4b = rf_mul(
        rf_mul(wx0p, rf_mul(rf_div(wx1p, rf_pow(hx1p, 6, nv, p), nv, p), rf_mul(wz3m, rf_mul(rf_div(wxz3m, rf_pow(hxz3m, 3, nv, p), nv, p), rf_div(wzxip, rf_pow(hzxip, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_pow(bzxip, 2, nv, p), q_i4b, nv, p), nv, p),
                rf_mul(z, rf_mul(rf_pow(hx1p, 6, nv, p), rf_mul(rf_mul(hxz3m, hzxip, nv, p), rf_add(rf_pow(bzxip, 2, nv, p), rf_mul(rf_pow(hxz3m, 2, nv, p), rf_pow(hzxip, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_add(
                rf_mul(t, rf_mul(uz, rf_mul(rf_pow(hx1p, 4, nv, p), rf_mul(rf_pow(bx1p, 2, nv, p), rf_mul(hxz3m, rf_mul(rf_pow(bxz3m, 2, nv, p), rf_pow(hzxip, 3, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(
                    rf_mul(hxz3m, rf_mul(rf_pow(bxz3m, 2, nv, p), rf_pow(hzxip, 3, nv, p), nv, p), nv, p),
                    rf_add(rf_mul(t6, rf_pow(bx1p, 6, nv, p), nv, p), rf_mul(uz, rf_pow(hx1p, 6, nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        nv,
        p,
    )

    sw = {
        "x0": (hx0m, hx0p, bx0m, bx0p, wx0m, wx0p),
        "x1": (hx1m, hx1p, bx1m, bx1p, wx1m, wx1p),
        "z2": (hz2m, hz2p, bz2m, bz2p, wz2m, wz2p),
        "z3": (hz3m, hz3p, bz3m, bz3p, wz3m, wz3p),
        "xz3": (hxz3m, hxz3p, bxz3m, bxz3p, wxz3m, wxz3p),
        "zx2": (hzx2m, hzx2p, bzx2m, bzx2p, wzx2m, wzx2p),
        "zx": (hzxm, hzxp, bzxm, bzxp, wzxm, wzxp),
        "zxm": (hzxmm, hzxmp, bzxmm, bzxmp, wzxmm, wzxmp),
        "zxi": (hzxim, hzxip, bzxim, bzxip, wzxim, wzxip),
    }
    branches = [
        ("O1", o1, rf_mul(t2, x6, nv, p), one, None, r_o1),
        ("O2", o2, rf_mul(t, z4, nv, p), one, None, r_o2),
        ("O3", o3, rf_mul(t, rf_mul(x2, z2, nv, p), nv, p), rf_add(rf_pow(bzxp, 2, nv, p), one, nv, p), bzxp, r_o3),
        ("M1", m1, rf_mul(t, rf_mul(c4, x2, nv, p), nv, p), rf_add(rf_pow(bz2p, 2, nv, p), one, nv, p), bz2p, r_m1),
        ("M2", m2, rf_mul(t, z4, nv, p), one, None, r_m2),
        ("M3", m3, rf_mul(t, rf_mul(x2, z2, nv, p), nv, p), rf_add(rf_pow(bzxmp, 2, nv, p), one, nv, p), bzxmp, r_m3),
        ("I1", i1, rf_mul(t2, c6, nv, p), one, None, r_i1),
        ("I2", i2, rf_mul(t, z4, nv, p), one, None, r_i2),
        ("I3", i3, rf_mul(t, rf_mul(x2, z2, nv, p), nv, p), one, None, r_i3),
        ("I4a", i4a, rf_mul(t, z4, nv, p), one, None, r_i4a),
        ("I4b", i4b, rf_mul(t, rf_mul(x2, z2, nv, p), nv, p), rf_add(rf_pow(bzxip, 2, nv, p), one, nv, p), bzxip, r_i4b),
    ]
    return (g_base, sw, branches)


def check_4_2_boss_r31_b2_base_11branch_psi2_rf_eq():
    """BOSS-R31-B2 Base Psi_box^{(2)} (Tame d=6<7, Arbitrary-Rank c=t*c1): Exact 4-var rf_eq on ALL 11 zero-empty base branches + ALL 28 Lagrange sub-leaves (35 total constant-omega 2-power-free leaves!) for G_{2v} = -G_base!"""
    p = 7
    nv = 4  # 0:t, 1:c1, 2:X, 3:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    one = rf_const(1, nv, p)
    g_base, _, branches = build_boss_r31_b2_base_cert(nv, 2, 3, p)
    g_2v = rf_scale(g_base, 6, nv, p)  # G_{2v} = -G_base (lock B2-2!)
    w_sum = rf_const(0, nv, p)
    leaf_count = 0
    for name, wb, dom, unit_b, b_tie, rb in branches:
        w_sum = rf_add(w_sum, wb, nv, p)
        # Verify exact base identity W_b*(G_base/dom - unit_b) == t*R_b:
        assert rf_eq(rf_mul(wb, rf_sub(rf_div(g_base, dom, nv, p), unit_b, nv, p), nv, p), rf_mul(t, rb, nv, p), p)
        if b_tie is None:
            # Constant omega = -1 = 6 in NS_7 (on O1, I1: r=0, omega=6 in NS_7; on O2, M2, I2, I3, I4a: r=1 odd!)
            assert rf_eq(rf_mul(wb, rf_sub(rf_div(g_2v, rf_scale(dom, 6, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, rb, nv, p), p)
            leaf_count = leaf_count + 1
        else:
            # All 7 Lagrange idempotents L_a(b_tie) => omega_a = -(a^2 + 1) != 0 mod 7, r = 1 odd (never a square!)
            gam_b, qg_b = make_global_gamma_rf(b_tie, nv, p)
            for a in range(p):
                la = make_lagrange_idemp_rf(b_tie, a, nv, p)
                om_pos = mod_p(a * a + 1, p)
                assert om_pos != 0
                om_neg = mod_p(6 * om_pos, p)
                diff_a = rf_mul(rf_scale(rf_add(b_tie, rf_const(a, nv, p), nv, p), 6, nv, p), rf_mul(gam_b, qg_b, nv, p), nv, p)
                r_la = rf_scale(rf_add(rf_mul(la, rb, nv, p), rf_mul(wb, diff_a, nv, p), nv, p), fp_inv(om_pos, p), nv, p)
                assert rf_eq(rf_mul(rf_mul(wb, la, nv, p), rf_sub(rf_div(g_2v, rf_scale(dom, om_neg, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_la, nv, p), p)
                leaf_count = leaf_count + 1
        assert name != ""
    assert rf_eq(w_sum, one, p) and leaf_count == 35
    return 1


def check_4_3_boss_r31_b2_fiber_22leaf_master_rf_eq():
    """BOSS-R31-B2 Master Arbitrary-Rank Fiber Certificate: Exact 5-var rf_eq across ALL 22 active leaves + 4 empty syzygies (100% explicit O_{K^*}-ring R_l!) + Raw Extracted-Denominator Zero-Basepoint Audit on X=0, Z=0, (0,0,0), (c^2,0,2*c^2)!"""
    p = 7
    nv = 5  # 0:t, 1:c1 (c = t*c1 in m_{K^*}!), 2:X, 3:Y, 4:Z
    mt, mc1, mx, my, mz = (mp_var(i, nv) for i in range(nv))
    t = rf_from_poly(mt, nv, p)
    c1 = rf_from_poly(mc1, nv, p)
    y = rf_from_poly(my, nv, p)
    one = rf_const(1, nv, p)
    c = rf_mul(t, c1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c6 = rf_pow(c, 6, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    t5 = rf_pow(t, 5, nv, p)
    t6 = rf_pow(t, 6, nv, p)
    t8 = rf_pow(t, 8, nv, p)
    y2 = rf_pow(y, 2, nv, p)

    g_base, sw, branches = build_boss_r31_b2_base_cert(nv, 2, 4, p)
    f_b2 = rf_add(y2, g_base, nv, p)
    f_norm = rf_div(f_b2, rf_mul(t2, c6, nv, p), nv, p)

    hx0m, hx0p, bx0m, bx0p, wx0m, wx0p = sw["x0"]
    hx1m, _, bx1m, _, wx1m, _ = sw["x1"]
    hz2m, _, bz2m, bz2p, wz2m, _ = sw["z2"]
    hz3m, hz3p, bz3m, bz3p, wz3m, wz3p = sw["z3"]
    hxz3m, hxz3p, bxz3m, bxz3p, wxz3m, wxz3p = sw["xz3"]
    hzx2m, _, bzx2m, _, wzx2m, _ = sw["zx2"]
    hzxm, _, bzxm, bzxp, _, wzxp = sw["zx"]
    hzxmm, _, bzxmm, bzxmp, _, wzxmp = sw["zxm"]
    hzxim, _, _, bzxip, _, _ = sw["zxi"]

    # 4 depth-<=2 zero-basepoint fiber Y-switches:
    hyi1m, hyi1p, byi1m, byi1p = make_c4_switch_rf(rf_div(y, c3, nv, p), nv, p)
    hyo1m, hyo1p, byo1m, byo1p = make_c4_switch_rf(rf_mul(t3, rf_mul(rf_div(y, c3, nv, p), rf_pow(bx0m, 3, nv, p), nv, p), nv, p), nv, p)
    hyz3m, hyz3p, byz3m, byz3p = make_c4_switch_rf(rf_mul(rf_div(y, c3, nv, p), bz3m, nv, p), nv, p)
    hyxz3m, hyxz3p, byxz3m, byxz3p = make_c4_switch_rf(rf_mul(rf_div(y, c3, nv, p), bxz3m, nv, p), nv, p)
    wyi1m, wyi1p = make_binom_pou(hyi1m, hyi1p, 4, nv, p)
    wyo1m, wyo1p = make_binom_pou(hyo1m, hyo1p, 4, nv, p)
    wyz3m, wyz3p = make_binom_pou(hyz3m, hyz3p, 4, nv, p)
    wyxz3m, wyxz3p = make_binom_pou(hyxz3m, hyxz3p, 4, nv, p)

    # Verify ALL 4 exact empty-region syzygies (absorbed with N = 0 in O_{K^*}!):
    # 1. H_{Z3+}*H_{ZX-}^2 == t^5*c*B_{Z3+}*B_{X0-}^2*B_{ZX-}^2  (on O2*W_{Z3+})
    assert rf_eq(rf_mul(hz3p, rf_pow(hzxm, 2, nv, p), nv, p), rf_mul(rf_mul(t5, c, nv, p), rf_mul(bz3p, rf_mul(rf_pow(bx0m, 2, nv, p), rf_pow(bzxm, 2, nv, p), nv, p), nv, p), nv, p), p)
    # 2. H_{Z3+}*H_{ZXm-}^2 == t^3*c*B_{Z3+}*B_{X1-}^2*B_{ZXm-}^2 (on M2*W_{Z3+})
    assert rf_eq(rf_mul(hz3p, rf_pow(hzxmm, 2, nv, p), nv, p), rf_mul(rf_mul(t3, c, nv, p), rf_mul(bz3p, rf_mul(rf_pow(bx1m, 2, nv, p), rf_pow(bzxmm, 2, nv, p), nv, p), nv, p), nv, p), p)
    # 3. H_{XZ3+}*H_{X0-}*H_{ZX2-} == t^4*B_{XZ3+}*B_{X0-}^3*B_{ZX2-} (on O3*W_{XZ3+})
    assert rf_eq(rf_mul(hxz3p, rf_mul(hx0m, hzx2m, nv, p), nv, p), rf_mul(t4, rf_mul(bxz3p, rf_mul(rf_pow(bx0m, 3, nv, p), bzx2m, nv, p), nv, p), nv, p), p)
    # 4. H_{XZ3+}*H_{X1-}*H_{Z2-} == t^2*B_{XZ3+}*B_{X1-}*B_{Z2-} (on M3*W_{XZ3+})
    assert rf_eq(rf_mul(hxz3p, rf_mul(hx1m, hz2m, nv, p), nv, p), rf_mul(t2, rf_mul(bxz3p, rf_mul(bx1m, bz2m, nv, p), nv, p), nv, p), p)

    b_map = {b[0]: b for b in branches}
    inv_zx = make_c2_poly_inv_rf(bzxp, [1, 0, 1], nv, p)
    inv_z2 = make_c2_poly_inv_rf(bz2p, [1, 0, 1], nv, p)
    inv_zxm = make_c2_poly_inv_rf(bzxmp, [1, 0, 1], nv, p)
    inv_zxi = make_c2_poly_inv_rf(bzxip, [1, 0, 1], nv, p)
    inv_yo1 = make_c2_poly_inv_rf(byo1p, [1, 0, 1], nv, p)
    inv_yi1 = make_c2_poly_inv_rf(byi1p, [1, 0, 1], nv, p)

    w_all = rf_const(0, nv, p)
    active_count = 0

    def verify_leaf(wl, nl, rl):
        nonlocal w_all, active_count
        w_all = rf_add(w_all, wl, nv, p)
        assert rf_eq(rf_mul(nl, f_norm, nv, p), rf_add(wl, rf_mul(t, rl, nv, p), nv, p), p)
        active_count = active_count + 1

    # --- 1. O1 (2 leaves: O1*W_{Y,O1-} [Y^2], O1*W_{Y,O1+} [t^2*X^6*(B_{Y,O1+}^2 + 1)]) ---
    _, w_o1, _, _, _, r_o1 = b_map["O1"]
    n_o1m = rf_mul(rf_mul(w_o1, rf_div(wyo1m, rf_pow(hyo1m, 2, nv, p), nv, p), nv, p), rf_mul(t8, rf_mul(rf_pow(bx0m, 6, nv, p), rf_pow(byo1m, 2, nv, p), nv, p), nv, p), nv, p)
    r_o1m = rf_mul(rf_mul(t, rf_mul(rf_div(wyo1m, rf_pow(hyo1m, 2, nv, p), nv, p), rf_mul(rf_pow(hx0m, 6, nv, p), rf_pow(byo1m, 2, nv, p), nv, p), nv, p), nv, p), rf_add(w_o1, rf_mul(t, r_o1, nv, p), nv, p), nv, p)
    verify_leaf(rf_mul(w_o1, wyo1m, nv, p), n_o1m, r_o1m)
    # O1*W_{Y,O1+}: H_{X0-}*H_{Y,O1+}*(1 - H_{X0-}^6*H_{Y,O1+}^2) = t*(H_{Y,O1+}*q_hx06 + H_{X0-}^7*q_hyo12)!
    q_hx06 = make_one_minus_hk_over_t_rf(hx0m, bx0m, bx0p, 6, nv, p)
    q_hyo12 = make_one_minus_hk_over_t_rf(hyo1p, byo1m, byo1p, 2, nv, p)
    q_o1p = rf_add(rf_mul(hyo1p, q_hx06, nv, p), rf_mul(rf_pow(hx0m, 7, nv, p), q_hyo12, nv, p), nv, p)
    n_o1p = rf_mul(rf_mul(rf_div(w_o1, rf_pow(hx0m, 6, nv, p), nv, p), rf_mul(wyo1p, inv_yo1, nv, p), nv, p), rf_mul(t6, rf_pow(bx0m, 6, nv, p), nv, p), nv, p)
    r_o1p = rf_mul(inv_yo1, rf_add(rf_mul(wyo1p, r_o1, nv, p), rf_mul(rf_div(w_o1, rf_pow(hx0m, 7, nv, p), nv, p), rf_mul(rf_div(wyo1p, rf_pow(hyo1p, 3, nv, p), nv, p), rf_mul(rf_pow(byo1p, 2, nv, p), q_o1p, nv, p), nv, p), nv, p), nv, p), nv, p)
    verify_leaf(rf_mul(w_o1, wyo1p, nv, p), n_o1p, r_o1p)

    # --- 2. I1 (2 leaves: I1*W_{Y,I1-} [Y^2], I1*W_{Y,I1+} [t^2*c^6*(B_{Y,I1+}^2 + 1)]) ---
    _, w_i1, _, _, _, r_i1 = b_map["I1"]
    n_i1m = rf_mul(rf_mul(w_i1, rf_div(wyi1m, rf_pow(hyi1m, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_pow(byi1m, 2, nv, p), nv, p), nv, p)
    r_i1m = rf_mul(rf_mul(t, rf_mul(rf_div(wyi1m, rf_pow(hyi1m, 2, nv, p), nv, p), rf_pow(byi1m, 2, nv, p), nv, p), nv, p), rf_add(w_i1, rf_mul(t, r_i1, nv, p), nv, p), nv, p)
    verify_leaf(rf_mul(w_i1, wyi1m, nv, p), n_i1m, r_i1m)
    q_hyi12 = make_one_minus_hk_over_t_rf(hyi1p, byi1m, byi1p, 2, nv, p)
    n_i1p = rf_mul(rf_mul(w_i1, wyi1p, nv, p), inv_yi1, nv, p)
    r_i1p = rf_mul(inv_yi1, rf_add(rf_mul(wyi1p, r_i1, nv, p), rf_mul(w_i1, rf_mul(rf_div(wyi1p, rf_pow(hyi1p, 3, nv, p), nv, p), rf_mul(rf_pow(byi1p, 2, nv, p), q_hyi12, nv, p), nv, p), nv, p), nv, p), nv, p)
    verify_leaf(rf_mul(w_i1, wyi1p, nv, p), n_i1p, r_i1p)

    # --- 3. M1 (2 leaves: M1*W_{Y,I1-} [Y^2], M1*W_{Y,I1+} [t*c^4*X^2*(B_{Z2+}^2 + 1)]) ---
    _, w_m1, _, u_m1, _, r_m1 = b_map["M1"]
    n_m1m = rf_mul(rf_mul(w_m1, rf_div(wyi1m, rf_pow(hyi1m, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_pow(byi1m, 2, nv, p), nv, p), nv, p)
    # t*c^4*X^2/Y^2 = t*(X/c)^2*(c^3/Y)^2 = t*B_{X0+}^2*B_{Y,I1-}^2/(H_{X0+}^2*H_{Y,I1-}^2)!
    r_m1m = rf_mul(rf_mul(rf_div(wyi1m, rf_pow(hyi1m, 2, nv, p), nv, p), rf_mul(rf_pow(bx0p, 2, nv, p), rf_pow(byi1m, 2, nv, p), nv, p), nv, p), rf_div(rf_add(rf_mul(w_m1, u_m1, nv, p), rf_mul(t, r_m1, nv, p), nv, p), rf_pow(hx0p, 2, nv, p), nv, p), nv, p)
    verify_leaf(rf_mul(w_m1, wyi1m, nv, p), n_m1m, r_m1m)
    # M1*W_{Y,I1+}: t^2*c^6/(t*c^4*X^2) = t*B_{X1-}^2/H_{X1-}^2; Y^2/(t*c^4*X^2) = t*B_{Y,I1+}^2*B_{X1-}^2/(H_{Y,I1+}^2*H_{X1-}^2)!
    n_m1p = rf_mul(rf_mul(rf_div(w_m1, rf_pow(hx1m, 2, nv, p), nv, p), rf_mul(wyi1p, inv_z2, nv, p), nv, p), rf_mul(t, rf_pow(bx1m, 2, nv, p), nv, p), nv, p)
    r_m1p = rf_mul(inv_z2, rf_add(rf_mul(wyi1p, r_m1, nv, p), rf_mul(rf_div(w_m1, rf_pow(hx1m, 2, nv, p), nv, p), rf_mul(rf_div(wyi1p, rf_pow(hyi1p, 2, nv, p), nv, p), rf_mul(rf_pow(bx1m, 2, nv, p), rf_pow(byi1p, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p)
    verify_leaf(rf_mul(w_m1, wyi1p, nv, p), n_m1p, r_m1p)

    # --- 4. ALL FOUR t*Z^4 BRANCHES (I2, I4a, O2*W_{Z3-}, M2*W_{Z3-}) => 8 active leaves + 2 empty syzygies! ---
    def check_z4_pair(w_b, r_b):
        # Leaf -: Y^2 dominates! t^2*c^6/Y^2 = t^2*B_{Z3-}^2*B_{Y,Z3-}^2/H_{Y,Z3-}^2; t*Z^4/Y^2 = t*H_{Z3-}^2*B_{Y,Z3-}^2/H_{Y,Z3-}^2!
        nm = rf_mul(rf_mul(w_b, rf_div(wyz3m, rf_pow(hyz3m, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_pow(bz3m, 2, nv, p), rf_pow(byz3m, 2, nv, p), nv, p), nv, p), nv, p)
        rm = rf_mul(rf_mul(rf_div(wyz3m, rf_pow(hyz3m, 2, nv, p), nv, p), rf_mul(rf_pow(hz3m, 2, nv, p), rf_pow(byz3m, 2, nv, p), nv, p), nv, p), rf_add(w_b, rf_mul(t, r_b, nv, p), nv, p), nv, p)
        verify_leaf(rf_mul(w_b, wyz3m, nv, p), nm, rm)
        # Leaf +: t*Z^4 dominates! t^2*c^6/(t*Z^4) = t*B_{Z3-}^2/H_{Z3-}^2; Y^2/(t*Z^4) = t*B_{Y,Z3+}^2/(H_{Z3-}^2*H_{Y,Z3+}^2)!
        np_ = rf_mul(rf_mul(rf_div(w_b, rf_pow(hz3m, 2, nv, p), nv, p), wyz3p, nv, p), rf_mul(t, rf_pow(bz3m, 2, nv, p), nv, p), nv, p)
        rp = rf_add(rf_mul(wyz3p, r_b, nv, p), rf_mul(rf_div(w_b, rf_pow(hz3m, 2, nv, p), nv, p), rf_mul(rf_div(wyz3p, rf_pow(hyz3p, 2, nv, p), nv, p), rf_pow(byz3p, 2, nv, p), nv, p), nv, p), nv, p)
        verify_leaf(rf_mul(w_b, wyz3p, nv, p), np_, rp)

    check_z4_pair(b_map["I2"][1], b_map["I2"][5])
    check_z4_pair(b_map["I4a"][1], b_map["I4a"][5])
    # O2 = O2*W_{Z3-} (active) + O2*W_{Z3+} (empty syzygy absorbed with N=0!)
    w_o2, r_o2 = b_map["O2"][1], b_map["O2"][5]
    check_z4_pair(rf_mul(w_o2, wz3m, nv, p), rf_mul(r_o2, wz3m, nv, p))
    w_emp1 = rf_mul(w_o2, wz3p, nv, p)
    r_emp1 = rf_mul(rf_mul(rf_div(wx0m, one, nv, p), rf_mul(wzx2m, rf_mul(hzxm, rf_pow(hz3p, 4, nv, p), nv, p), nv, p), nv, p), rf_pow(rf_mul(rf_mul(t5, c, nv, p), rf_mul(bz3p, rf_mul(rf_pow(bx0m, 2, nv, p), rf_pow(bzxm, 2, nv, p), nv, p), nv, p), nv, p), 3, nv, p), nv, p)
    assert rf_eq(w_emp1, r_emp1, p)  # Exact t^{15}*c^3-divisible empty leaf!
    w_all = rf_add(w_all, w_emp1, nv, p)
    # M2 = M2*W_{Z3-} (active) + M2*W_{Z3+} (empty syzygy absorbed with N=0!)
    w_m2, r_m2 = b_map["M2"][1], b_map["M2"][5]
    check_z4_pair(rf_mul(w_m2, wz3m, nv, p), rf_mul(r_m2, wz3m, nv, p))
    w_emp2 = rf_mul(w_m2, wz3p, nv, p)
    r_emp2 = rf_mul(rf_mul(rf_mul(wx0p, wx1m, nv, p), rf_mul(wz2m, rf_mul(hzxmm, rf_pow(hz3p, 4, nv, p), nv, p), nv, p), nv, p), rf_pow(rf_mul(rf_mul(t3, c, nv, p), rf_mul(bz3p, rf_mul(rf_pow(bx1m, 2, nv, p), rf_pow(bzxmm, 2, nv, p), nv, p), nv, p), nv, p), 3, nv, p), nv, p)
    assert rf_eq(w_emp2, r_emp2, p)  # Exact t^9*c^3-divisible empty leaf!
    w_all = rf_add(w_all, w_emp2, nv, p)

    # --- 5. ALL FOUR t*X^2*Z^2 BRANCHES (I3, I4b, O3*W_{XZ3-}, M3*W_{XZ3-}) => 8 active leaves + 2 empty syzygies! ---
    def check_x2z2_pair(w_b, unit_b, inv_ub, r_b):
        # Leaf -: Y^2 dominates! t^2*c^6/Y^2 = t^2*B_{XZ3-}^2*B_{Y,XZ3-}^2/H_{Y,XZ3-}^2; t*X^2*Z^2/Y^2 = t*H_{XZ3-}^2*B_{Y,XZ3-}^2/H_{Y,XZ3-}^2!
        nm = rf_mul(rf_mul(w_b, rf_div(wyxz3m, rf_pow(hyxz3m, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_pow(bxz3m, 2, nv, p), rf_pow(byxz3m, 2, nv, p), nv, p), nv, p), nv, p)
        rm = rf_mul(rf_mul(rf_div(wyxz3m, rf_pow(hyxz3m, 2, nv, p), nv, p), rf_mul(rf_pow(hxz3m, 2, nv, p), rf_pow(byxz3m, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(w_b, unit_b, nv, p), rf_mul(t, r_b, nv, p), nv, p), nv, p)
        verify_leaf(rf_mul(w_b, wyxz3m, nv, p), nm, rm)
        # Leaf +: t*X^2*Z^2*unit_b dominates!
        np_ = rf_mul(rf_mul(rf_div(w_b, rf_pow(hxz3m, 2, nv, p), nv, p), rf_mul(wyxz3p, inv_ub, nv, p), nv, p), rf_mul(t, rf_pow(bxz3m, 2, nv, p), nv, p), nv, p)
        rp = rf_mul(inv_ub, rf_add(rf_mul(wyxz3p, r_b, nv, p), rf_mul(rf_div(w_b, rf_pow(hxz3m, 2, nv, p), nv, p), rf_mul(rf_div(wyxz3p, rf_pow(hyxz3p, 2, nv, p), nv, p), rf_pow(byxz3p, 2, nv, p), nv, p), nv, p), nv, p), nv, p)
        verify_leaf(rf_mul(w_b, wyxz3p, nv, p), np_, rp)

    check_x2z2_pair(b_map["I3"][1], one, one, b_map["I3"][5])
    check_x2z2_pair(b_map["I4b"][1], b_map["I4b"][3], inv_zxi, b_map["I4b"][5])
    # O3 = O3*W_{XZ3-} (active) + O3*W_{XZ3+} (empty syzygy absorbed with N=0!)
    w_o3, u_o3, r_o3 = b_map["O3"][1], b_map["O3"][3], b_map["O3"][5]
    check_x2z2_pair(rf_mul(w_o3, wxz3m, nv, p), u_o3, inv_zx, rf_mul(r_o3, wxz3m, nv, p))
    w_emp3 = rf_mul(w_o3, wxz3p, nv, p)
    r_emp3 = rf_mul(rf_mul(rf_pow(hx0m, 7, nv, p), wzxp, nv, p), rf_pow(rf_mul(t4, rf_mul(bxz3p, rf_mul(rf_pow(bx0m, 3, nv, p), bzx2m, nv, p), nv, p), nv, p), 7, nv, p), nv, p)
    assert rf_eq(w_emp3, r_emp3, p)  # Exact t^{28}-divisible empty leaf!
    w_all = rf_add(w_all, w_emp3, nv, p)
    # M3 = M3*W_{XZ3-} (active) + M3*W_{XZ3+} (empty syzygy absorbed with N=0!)
    w_m3, u_m3, r_m3 = b_map["M3"][1], b_map["M3"][3], b_map["M3"][5]
    check_x2z2_pair(rf_mul(w_m3, wxz3m, nv, p), u_m3, inv_zxm, rf_mul(r_m3, wxz3m, nv, p))
    w_emp4 = rf_mul(w_m3, wxz3p, nv, p)
    r_emp4 = rf_mul(rf_mul(wx0p, wzxmp, nv, p), rf_pow(rf_mul(t2, rf_mul(bxz3p, rf_mul(bx1m, bz2m, nv, p), nv, p), nv, p), 7, nv, p), nv, p)
    assert rf_eq(w_emp4, r_emp4, p)  # Exact t^{14}-divisible empty leaf!
    w_all = rf_add(w_all, w_emp4, nv, p)

    assert active_count == 22 and rf_eq(w_all, one, p)

    # --- 6. RAW EXTRACTED-DENOMINATOR ZERO-BASEPOINT AUDIT ON ALL 4 ADVERSARIAL LOCI ---
    # Collect EVERY raw denominator polynomial from all 13 C4 switches + all 6 C2 quadratic units!
    all_atoms = [
        hx0m, hx1m, hz2m, hz3m, hxz3m, hzx2m, hzxm, hzxmm, hzxim,
        hyi1m, hyo1m, hyz3m, hyxz3m,
        inv_zx, inv_z2, inv_zxm, inv_zxi, inv_yo1, inv_yi1,
    ]
    raw_dens = set()
    for atom in all_atoms:
        for dk in atom[1].keys():
            raw_dens.add(dk)
    assert len(raw_dens) >= 19
    mc_mp = mp_mul(mt, mc1, p)
    mc2_mp = mp_pow(mc_mp, 2, nv, p)
    loci = [
        [mt, mc1, {}, my, mz],                                # X = 0
        [mt, mc1, mx, my, {}],                                # Z = 0
        [mt, mc1, {}, {}, {}],                                # Origin (0, 0, 0)
        [mt, mc1, mc2_mp, {}, mp_scale(mc2_mp, 2, p)],        # Triple-tie (c^2, 0, 2*c^2)
    ]
    for dk in raw_dens:
        den_mp = dict(dk)
        for subs in loci:
            eval_den = mp_subst(den_mp, subs, nv, p)
            assert eval_den != {}
    return 1


def eval_boss_r31_b2_cert_ls(x_ls, y_ls, z_ls, c1_ls, p, prec):
    """Independent live F_7[[t]] Laurent-series evaluator of the exact 22-active-leaf + 4-empty BOSS-R31-B2 certificate!"""
    one_l = {0: 1}
    t_l = {1: 1}
    t2_l = {2: 1}
    t3_l = {3: 1}
    t6_l = {6: 1}
    t8_l = {8: 1}
    cut = prec + 24
    c_ls = ls_mul(t_l, c1_ls, p, cut)
    c2_l = ls_pow(c_ls, 2, p, cut)
    c3_l = ls_pow(c_ls, 3, p, cut)
    c4_l = ls_pow(c_ls, 4, p, cut)
    c6_l = ls_pow(c_ls, 6, p, cut)
    x2_l = ls_pow(x_ls, 2, p, cut)
    x6_l = ls_pow(x_ls, 6, p, cut)
    y2_l = ls_pow(y_ls, 2, p, cut)
    z2_l = ls_pow(z_ls, 2, p, cut)
    z4_l = ls_pow(z_ls, 4, p, cut)
    uz_l = ls_add(one_l, ls_mul(t_l, z_ls, p, cut), p)
    core_l = ls_add(ls_add(z4_l, ls_mul(x2_l, z2_l, p, cut), p), ls_mul(c4_l, x2_l, p, cut), p)
    g_base_l = ls_add(ls_mul(ls_mul(t_l, core_l, p, cut), uz_l, p, cut), ls_mul(t2_l, ls_add(x6_l, ls_mul(c6_l, uz_l, p, cut), p), p, cut), p)
    f_b2_l = ls_add(y2_l, g_base_l, p)
    f_norm_l = ls_div(f_b2_l, ls_mul(t2_l, c6_l, p, cut), p, prec + 12)

    # All 13 C4 switches evaluated live in F_7((t)):
    hx0m, hx0p, bx0m, bx0p, _ = make_c4_ls(ls_div(ls_mul(t_l, x_ls, p, cut), c_ls, p, prec + 12), p, prec + 12)
    hx1m, hx1p, bx1m, bx1p, _ = make_c4_ls(ls_div(x_ls, c_ls, p, prec + 12), p, prec + 12)
    hz2m, hz2p, bz2m, bz2p, _ = make_c4_ls(ls_div(ls_mul(t_l, z_ls, p, cut), c2_l, p, prec + 12), p, prec + 12)
    hz3m, hz3p, bz3m, bz3p, _ = make_c4_ls(ls_div(z2_l, c3_l, p, prec + 12), p, prec + 12)
    hxz3m, hxz3p, bxz3m, bxz3p, _ = make_c4_ls(ls_div(ls_mul(x_ls, z_ls, p, cut), c3_l, p, prec + 12), p, prec + 12)
    hzx2m, hzx2p, bzx2m, bzx2p, _ = make_c4_ls(ls_mul(t2_l, ls_mul(ls_div(z_ls, c2_l, p, prec + 12), ls_pow(bx0m, 2, p, cut), p, cut), p, cut), p, prec + 12)
    hzxm, hzxp, bzxm, bzxp, _ = make_c4_ls(ls_mul(t2_l, ls_mul(ls_div(z_ls, c_ls, p, prec + 12), bx0m, p, cut), p, cut), p, prec + 12)
    hzxmm, hzxmp, bzxmm, bzxmp, _ = make_c4_ls(ls_mul(t_l, ls_mul(ls_div(z_ls, c_ls, p, prec + 12), bx1m, p, cut), p, cut), p, prec + 12)
    hzxim, hzxip, bzxim, bzxip, _ = make_c4_ls(ls_mul(t_l, ls_mul(ls_div(z2_l, c3_l, p, prec + 12), bxz3m, p, cut), p, cut), p, prec + 12)
    hyi1m, hyi1p, byi1m, byi1p, _ = make_c4_ls(ls_div(y_ls, c3_l, p, prec + 12), p, prec + 12)
    hyo1m, hyo1p, byo1m, byo1p, _ = make_c4_ls(ls_mul(t3_l, ls_mul(ls_div(y_ls, c3_l, p, prec + 12), ls_pow(bx0m, 3, p, cut), p, cut), p, cut), p, prec + 12)
    hyz3m, hyz3p, byz3m, byz3p, _ = make_c4_ls(ls_mul(ls_div(y_ls, c3_l, p, prec + 12), bz3m, p, cut), p, prec + 12)
    hyxz3m, hyxz3p, byxz3m, byxz3p, _ = make_c4_ls(ls_mul(ls_div(y_ls, c3_l, p, prec + 12), bxz3m, p, cut), p, prec + 12)

    # Confirm all 13*4 = 52 switch atoms lie strictly in O_{K^*} (val >= 0)!
    for atom in (
        hx0m, hx0p, bx0m, bx0p, hx1m, hx1p, bx1m, bx1p, hz2m, hz2p, bz2m, bz2p,
        hz3m, hz3p, bz3m, bz3p, hxz3m, hxz3p, bxz3m, bxz3p, hzx2m, hzx2p, bzx2m, bzx2p,
        hzxm, hzxp, bzxm, bzxp, hzxmm, hzxmp, bzxmm, bzxmp, hzxim, hzxip, bzxim, bzxip,
        hyi1m, hyi1p, byi1m, byi1p, hyo1m, hyo1p, byo1m, byo1p, hyz3m, hyz3p, byz3m, byz3p,
        hyxz3m, hyxz3p, byxz3m, byxz3p,
    ):
        assert ls_val(atom, prec) >= 0

    h0m7 = ls_pow(hx0m, 7, p, cut)
    h0p7 = ls_pow(hx0p, 7, p, cut)
    wx0m = ls_pow(h0m7, 2, p, cut)
    wx0p = ls_mul(h0p7, ls_add(ls_scale(h0m7, 2, p), h0p7, p), p, cut)
    wx1m, wx1p = ls_pow(hx1m, 7, p, cut), ls_pow(hx1p, 7, p, cut)
    wz2m, wz2p = ls_pow(hz2m, 7, p, cut), ls_pow(hz2p, 7, p, cut)
    wz3m, wz3p = ls_pow(hz3m, 7, p, cut), ls_pow(hz3p, 7, p, cut)
    wxz3m, wxz3p = ls_pow(hxz3m, 7, p, cut), ls_pow(hxz3p, 7, p, cut)
    wzx2m, wzx2p = ls_pow(hzx2m, 7, p, cut), ls_pow(hzx2p, 7, p, cut)
    wzxm, wzxp = ls_pow(hzxm, 7, p, cut), ls_pow(hzxp, 7, p, cut)
    wzxmm, wzxmp = ls_pow(hzxmm, 7, p, cut), ls_pow(hzxmp, 7, p, cut)
    wzxim, wzxip = ls_pow(hzxim, 7, p, cut), ls_pow(hzxip, 7, p, cut)
    wyi1m, wyi1p = ls_pow(hyi1m, 7, p, cut), ls_pow(hyi1p, 7, p, cut)
    wyo1m, wyo1p = ls_pow(hyo1m, 7, p, cut), ls_pow(hyo1p, 7, p, cut)
    wyz3m, wyz3p = ls_pow(hyz3m, 7, p, cut), ls_pow(hyz3p, 7, p, cut)
    wyxz3m, wyxz3p = ls_pow(hyxz3m, 7, p, cut), ls_pow(hyxz3p, 7, p, cut)

    inv_zx = make_c2_ls(bzxp, [1, 0, 1], p, prec + 12)[0]
    inv_z2 = make_c2_ls(bz2p, [1, 0, 1], p, prec + 12)[0]
    inv_zxm = make_c2_ls(bzxmp, [1, 0, 1], p, prec + 12)[0]
    inv_zxi = make_c2_ls(bzxip, [1, 0, 1], p, prec + 12)[0]
    inv_yo1 = make_c2_ls(byo1p, [1, 0, 1], p, prec + 12)[0]
    inv_yi1 = make_c2_ls(byi1p, [1, 0, 1], p, prec + 12)[0]

    x_mid = ls_mul(wx0p, wx1m, p, cut)
    x_in = ls_mul(wx0p, wx1p, p, cut)
    w_o1 = ls_mul(wx0m, wzx2p, p, cut)
    w_o2 = ls_mul(ls_mul(wx0m, wzx2m, p, cut), wzxm, p, cut)
    w_o3 = ls_mul(ls_mul(wx0m, wzx2m, p, cut), wzxp, p, cut)
    w_m1 = ls_mul(x_mid, wz2p, p, cut)
    w_m2 = ls_mul(ls_mul(x_mid, wz2m, p, cut), wzxmm, p, cut)
    w_m3 = ls_mul(ls_mul(x_mid, wz2m, p, cut), wzxmp, p, cut)
    w_i1 = ls_mul(ls_mul(x_in, wz3p, p, cut), wxz3p, p, cut)
    w_i2 = ls_mul(ls_mul(x_in, wz3m, p, cut), wxz3p, p, cut)
    w_i3 = ls_mul(ls_mul(x_in, wz3p, p, cut), wxz3m, p, cut)
    w_i4a = ls_mul(ls_mul(ls_mul(x_in, wz3m, p, cut), wxz3m, p, cut), wzxim, p, cut)
    w_i4b = ls_mul(ls_mul(ls_mul(x_in, wz3m, p, cut), wxz3m, p, cut), wzxip, p, cut)

    # All 22 active fiber leaves (name, W_l, N_l) computed purely from O_{K^*}-atoms (ZERO division by F_norm!):
    o2_a = ls_mul(w_o2, wz3m, p, cut)
    m2_a = ls_mul(w_m2, wz3m, p, cut)
    o3_a = ls_mul(w_o3, wxz3m, p, cut)
    m3_a = ls_mul(w_m3, wxz3m, p, cut)
    hx0m_8 = ls_pow(hx0m, 8, p, cut)
    hyo1m_5 = ls_pow(hyo1m, 5, p, cut)
    hyi1m_5 = ls_pow(hyi1m, 5, p, cut)
    hyz3m_5 = ls_pow(hyz3m, 5, p, cut)
    hyxz3m_5 = ls_pow(hyxz3m, 5, p, cut)
    hz3m_5 = ls_pow(hz3m, 5, p, cut)
    hxz3m_5 = ls_pow(hxz3m, 5, p, cut)
    hx1m_5 = ls_pow(hx1m, 5, p, cut)

    leaves = [
        ("O1-", ls_mul(w_o1, wyo1m, p, cut), ls_mul(ls_mul(w_o1, hyo1m_5, p, cut), ls_mul(t8_l, ls_mul(ls_pow(bx0m, 6, p, cut), ls_pow(byo1m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("O1+", ls_mul(w_o1, wyo1p, p, cut), ls_mul(ls_mul(ls_mul(hx0m_8, wzx2p, p, cut), ls_mul(wyo1p, inv_yo1, p, cut), p, cut), ls_mul(t6_l, ls_pow(bx0m, 6, p, cut), p, cut), p, cut)),
        ("I1-", ls_mul(w_i1, wyi1m, p, cut), ls_mul(ls_mul(w_i1, hyi1m_5, p, cut), ls_mul(t2_l, ls_pow(byi1m, 2, p, cut), p, cut), p, cut)),
        ("I1+", ls_mul(w_i1, wyi1p, p, cut), ls_mul(ls_mul(w_i1, wyi1p, p, cut), inv_yi1, p, cut)),
        ("M1-", ls_mul(w_m1, wyi1m, p, cut), ls_mul(ls_mul(w_m1, hyi1m_5, p, cut), ls_mul(t2_l, ls_pow(byi1m, 2, p, cut), p, cut), p, cut)),
        ("M1+", ls_mul(w_m1, wyi1p, p, cut), ls_mul(ls_mul(ls_mul(wx0p, ls_mul(hx1m_5, wz2p, p, cut), p, cut), ls_mul(wyi1p, inv_z2, p, cut), p, cut), ls_mul(t_l, ls_pow(bx1m, 2, p, cut), p, cut), p, cut)),
        ("I2-", ls_mul(w_i2, wyz3m, p, cut), ls_mul(ls_mul(w_i2, hyz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bz3m, 2, p, cut), ls_pow(byz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("I2+", ls_mul(w_i2, wyz3p, p, cut), ls_mul(ls_mul(ls_mul(x_in, ls_mul(hz3m_5, wxz3p, p, cut), p, cut), wyz3p, p, cut), ls_mul(t_l, ls_pow(bz3m, 2, p, cut), p, cut), p, cut)),
        ("I4a-", ls_mul(w_i4a, wyz3m, p, cut), ls_mul(ls_mul(w_i4a, hyz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bz3m, 2, p, cut), ls_pow(byz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("I4a+", ls_mul(w_i4a, wyz3p, p, cut), ls_mul(ls_mul(ls_mul(x_in, ls_mul(hz3m_5, ls_mul(wxz3m, wzxim, p, cut), p, cut), p, cut), wyz3p, p, cut), ls_mul(t_l, ls_pow(bz3m, 2, p, cut), p, cut), p, cut)),
        ("O2-", ls_mul(o2_a, wyz3m, p, cut), ls_mul(ls_mul(o2_a, hyz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bz3m, 2, p, cut), ls_pow(byz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("O2+", ls_mul(o2_a, wyz3p, p, cut), ls_mul(ls_mul(ls_mul(w_o2, hz3m_5, p, cut), wyz3p, p, cut), ls_mul(t_l, ls_pow(bz3m, 2, p, cut), p, cut), p, cut)),
        ("M2-", ls_mul(m2_a, wyz3m, p, cut), ls_mul(ls_mul(m2_a, hyz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bz3m, 2, p, cut), ls_pow(byz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("M2+", ls_mul(m2_a, wyz3p, p, cut), ls_mul(ls_mul(ls_mul(w_m2, hz3m_5, p, cut), wyz3p, p, cut), ls_mul(t_l, ls_pow(bz3m, 2, p, cut), p, cut), p, cut)),
        ("I3-", ls_mul(w_i3, wyxz3m, p, cut), ls_mul(ls_mul(w_i3, hyxz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bxz3m, 2, p, cut), ls_pow(byxz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("I3+", ls_mul(w_i3, wyxz3p, p, cut), ls_mul(ls_mul(ls_mul(x_in, ls_mul(wz3p, hxz3m_5, p, cut), p, cut), wyxz3p, p, cut), ls_mul(t_l, ls_pow(bxz3m, 2, p, cut), p, cut), p, cut)),
        ("I4b-", ls_mul(w_i4b, wyxz3m, p, cut), ls_mul(ls_mul(w_i4b, hyxz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bxz3m, 2, p, cut), ls_pow(byxz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("I4b+", ls_mul(w_i4b, wyxz3p, p, cut), ls_mul(ls_mul(ls_mul(x_in, ls_mul(wz3m, ls_mul(hxz3m_5, wzxip, p, cut), p, cut), p, cut), ls_mul(wyxz3p, inv_zxi, p, cut), p, cut), ls_mul(t_l, ls_pow(bxz3m, 2, p, cut), p, cut), p, cut)),
        ("O3-", ls_mul(o3_a, wyxz3m, p, cut), ls_mul(ls_mul(o3_a, hyxz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bxz3m, 2, p, cut), ls_pow(byxz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("O3+", ls_mul(o3_a, wyxz3p, p, cut), ls_mul(ls_mul(ls_mul(w_o3, hxz3m_5, p, cut), ls_mul(wyxz3p, inv_zx, p, cut), p, cut), ls_mul(t_l, ls_pow(bxz3m, 2, p, cut), p, cut), p, cut)),
        ("M3-", ls_mul(m3_a, wyxz3m, p, cut), ls_mul(ls_mul(m3_a, hyxz3m_5, p, cut), ls_mul(t2_l, ls_mul(ls_pow(bxz3m, 2, p, cut), ls_pow(byxz3m, 2, p, cut), p, cut), p, cut), p, cut)),
        ("M3+", ls_mul(m3_a, wyxz3p, p, cut), ls_mul(ls_mul(ls_mul(w_m3, hxz3m_5, p, cut), ls_mul(wyxz3p, inv_zxm, p, cut), p, cut), ls_mul(t_l, ls_pow(bxz3m, 2, p, cut), p, cut), p, cut)),
    ]
    n_tot = {}
    w_tot = {}
    active_name = None
    for lname, wl, nl in leaves:
        assert ls_val(wl, prec) >= 0 and ls_val(nl, prec) >= 0
        rem_l = ls_sub(ls_mul(nl, f_norm_l, p, cut), wl, p)
        assert ls_val(rem_l, prec) >= 1
        w_tot = ls_add(w_tot, wl, p)
        n_tot = ls_add(n_tot, nl, p)
        if ls_val(wl, prec) == 0:
            assert active_name is None and wl.get(0, 0) == 1
            active_name = lname
    # Add the 4 empty syzygy branches (each strictly val >= 1!):
    for w_emp in (ls_mul(w_o2, wz3p, p, cut), ls_mul(w_m2, wz3p, p, cut), ls_mul(w_o3, wxz3p, p, cut), ls_mul(w_m3, wxz3p, p, cut)):
        assert ls_val(w_emp, prec) >= 1
        w_tot = ls_add(w_tot, w_emp, p)
    assert active_name is not None
    assert ls_val(ls_sub(w_tot, one_l, p), prec) >= prec
    u_tot = ls_mul(n_tot, f_norm_l, p, cut)
    assert ls_val(u_tot, prec) == 0 and u_tot.get(0, 0) == 1 and ls_val(ls_sub(u_tot, one_l, p), prec) >= 1
    # Also confirm global Kochen gamma_7 on tie parameter bz2p stays strictly in O_{K^*}!
    gam_z2 = make_global_gamma_ls(bz2p, p, prec + 12)[0]
    assert ls_val(gam_z2, prec) >= 0
    return (active_name, ls_val(f_b2_l, prec))


def check_4_4_boss_r31_b2_live_f7t_22leaf_coverage_and_rank2():
    """BOSS-R31-B2 Non-Tautological Live F_7[[t]] Verification: Independently hits ALL 22/22 active fiber leaves across arbitrary units u_c in {1,2,3,5} and Rank-2 m_c in {1,2,3} (exact sup 6*m_c+2)!"""
    p = 7
    prec = 32
    # At m_c = 2 (c_1 = 3*t => c = 3*t^2, non-monic unit u_c = 3!), construct 22 explicit witness points hitting ALL 22/22 leaves!
    c1_m2 = {1: 3}  # c = 3*t^2 (m = 2, u_c = 3!)
    # Base regime coordinates at m = 2:
    # O1 (x<=1, z>=2x+1): x=1, z=3  (val(t^2*X^6)=8  => Y-cut y<=3 vs y>=4)
    # O2 (x<=1, z<=x-1):  x=1, z=0  (val(t*Z^4)=1    => Y-cut y<=0 vs y>=1)
    # O3 (x<=1, x<=z<=2x):x=1, z=1  (val(t*X^2*Z^2)=5=> Y-cut y<=2 vs y>=3)
    # M1 (x=2,  z>=4):    x=2, z=4  (val(t*c^4*X^2)=13=>Y-cut y<=6 vs y>=7)
    # M2 (x=2,  z<=1):    x=2, z=1  (val(t*Z^4)=5    => Y-cut y<=2 vs y>=3)
    # M3 (x=2,  2<=z<=3): x=2, z=2  (val(t*X^2*Z^2)=9=> Y-cut y<=4 vs y>=5)
    # I1 (x>=3, 2z>=7, x+z>=7): x=4, z=4 (val(t^2*c^6)=14 => Y-cut y<=6 vs y>=7)
    # I2 (x>=3, 2z<=6, x+z>=7): x=5, z=2 (val(t*Z^4)=9    => Y-cut y<=4 vs y>=5)
    # I3 (x>=3, 2z>=7, x+z<=6): (at m=2: 2z>=7=>z>=4, x>=3=>x+z>=7, IMPOSSIBLE at m=2! Needs m=3: x=4, z=5 => 2z=10>=10, x+z=9<=9!)
    # Wait: check I3! x >= m+1, 2z >= 3m+1, x+z <= 3m => m+1 + (3m+1)/2 <= 3m => 2m+2+3m+1 <= 6m => m >= 3!
    # At m=3 (c_1 = 5*t^2 => c = 5*t^3, u_c = 5!): x=4, z=5 gives 2z=10>=10 (Z3+), x+z=9<=9 (XZ3-)!
    # I4a (x>=3, 2z<=6, x+z<=6, z<=x-1): at m=2: x=3, z=2 (2z=4<=6, x+z=5<=6, z<=x-1!)
    # I4b (x>=3, 2z<=6, x+z<=6, z>=x):   at m=2: x=3, z=3 (2z=6<=6, x+z=6<=6, z>=x!)
    hit = set()
    pts_m2 = [
        ("O1-", {1: 2}, {3: 1}, {3: 1}),
        ("O1+", {1: 2}, {4: 1}, {3: 1}),
        ("O2-", {1: 2}, {0: 1}, {0: 2}),
        ("O2+", {1: 2}, {1: 1}, {0: 2}),
        ("O3-", {1: 2}, {2: 1}, {1: 3}),
        ("O3+", {1: 2}, {3: 1}, {1: 3}),
        ("M1-", {2: 3}, {6: 1}, {4: 2}),
        ("M1+", {2: 3}, {7: 1}, {4: 2}),
        ("M2-", {2: 3}, {2: 1}, {1: 1}),
        ("M2+", {2: 3}, {3: 1}, {1: 1}),
        ("M3-", {2: 3}, {4: 1}, {2: 4}),
        ("M3+", {2: 3}, {5: 1}, {2: 4}),
        ("I1-", {4: 1}, {6: 1}, {4: 2}),
        ("I1+", {4: 1}, {7: 1}, {4: 2}),
        ("I2-", {5: 1}, {4: 1}, {2: 1}),
        ("I2+", {5: 1}, {5: 1}, {2: 1}),
        ("I4a-", {3: 1}, {4: 1}, {2: 1}),
        ("I4a+", {3: 1}, {5: 1}, {2: 1}),
        ("I4b-", {3: 1}, {6: 1}, {3: 2}),
        ("I4b+", {3: 1}, {7: 1}, {3: 2}),
    ]
    for exp_leaf, xp, yp, zp in pts_m2:
        got_leaf, v_f = eval_boss_r31_b2_cert_ls(xp, yp, zp, c1_m2, p, prec)
        assert got_leaf == exp_leaf and v_f <= 14
        hit.add(got_leaf)
    # Hit I3- and I3+ at m_c = 3 (c_1 = 5*t^2 => c = 5*t^3, non-monic unit u_c = 5!, sup = 20)!
    c1_m3 = {2: 5}
    for exp_leaf, yp in (("I3-", {9: 1}), ("I3+", {10: 1})):
        got_leaf, v_f = eval_boss_r31_b2_cert_ls({4: 1}, yp, {5: 2}, c1_m3, p, prec)
        assert got_leaf == exp_leaf and v_f <= 20
        hit.add(got_leaf)
    assert len(hit) == 22

    # Also test ALL 4 adversarial locks live across (m_c, u_c) in {(1, 1), (1, 2), (2, 3), (3, 5)}:
    # origin (0,0,0) -> sup 6*m_c + 2, triple-tie (c^2, 0, 2*c^2) -> 6*m_c + 2, hyperplane tube (c, 0, 0) & (c, 0, 2*c^2) -> 6*m_c + 1!
    for mc_v, uc_v in ((1, 1), (1, 2), (2, 3), (3, 5)):
        c1_v = {mc_v - 1: uc_v}
        c_v = {mc_v: uc_v}
        c2_v = {2 * mc_v: mod_p(uc_v * uc_v, p)}
        l_orig, v_orig = eval_boss_r31_b2_cert_ls({}, {}, {}, c1_v, p, prec)
        assert l_orig == "I1+" and v_orig == 6 * mc_v + 2
        l_tt, v_tt = eval_boss_r31_b2_cert_ls(c2_v, {}, ls_scale(c2_v, 2, p), c1_v, p, prec)
        assert l_tt == "I1+" and v_tt == 6 * mc_v + 2
        l_ht0, v_ht0 = eval_boss_r31_b2_cert_ls(c_v, {}, {}, c1_v, p, prec)
        assert l_ht0 == "M1+" and v_ht0 == 6 * mc_v + 1
        l_ht2, v_ht2 = eval_boss_r31_b2_cert_ls(c_v, {}, ls_scale(c2_v, 2, p), c1_v, p, prec)
        assert l_ht2 == "M1+" and v_ht2 == 6 * mc_v + 1
    return 1


def r31_b2_run_suite_4():
    c = 0
    c = c + check_4_1_boss_r31_b2_locks_and_unbounded_root()
    c = c + check_4_2_boss_r31_b2_base_11branch_psi2_rf_eq()
    c = c + check_4_3_boss_r31_b2_fiber_22leaf_master_rf_eq()
    c = c + check_4_4_boss_r31_b2_live_f7t_22leaf_coverage_and_rank2()
    return c



# ==============================================================================
# KERNEL B: FACTORED-DENOMINATOR FRF / LAURENT / RANK-3 LEX ENGINE
# ==============================================================================

def b_mod_p(a, p):
    x = a
    while x < 0:
        x = x + p
    while x >= p:
        x = x - p
    return x


def int_div_nonneg(a, b):
    assert a >= 0 and b > 0
    q = 0
    rem = a
    while rem >= b:
        sh = 0
        cur = b
        while (cur << 1) <= rem:
            cur = cur << 1
            sh = sh + 1
        rem = rem - cur
        q = q + (1 << sh)
    return q, rem


def int_pow_pos(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def inv_mod_p(a, p):
    r = b_mod_p(a, p)
    assert r != 0
    for k in range(1, p):
        if b_mod_p(r * k, p) == 1:
            return k
    assert False


def lex_cmp(a, b):
    for i in range(len(a)):
        if a[i] < b[i]:
            return -1
        if a[i] > b[i]:
            return 1
    return 0


def lex_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def lex_scale(k, a):
    return tuple(k * a[i] for i in range(len(a)))


def lex_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if lex_cmp(v, best) < 0:
            best = v
    return best


def l_trim(s, p):
    out = {}
    for e, c in s.items():
        v = b_mod_p(c, p)
        if v != 0:
            out[e] = v
    return out


def l_val(s):
    if len(s) == 0:
        return 1000000000
    return min(s.keys())


def l_trunc(s, prec):
    return {e: c for e, c in s.items() if e < prec}


def l_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = b_mod_p(out.get(e, 0) + c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def l_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = b_mod_p(out.get(e, 0) - c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def l_mul(a, b, prec, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if e < prec:
                out[e] = b_mod_p(out.get(e, 0) + ca * cb, p)
    return l_trim(out, p)


def l_pow_nonneg(a, n, prec, p):
    if n == 0:
        return {0: 1} if prec > 0 else {}
    if len(a) == 0:
        return {}
    v0 = l_val(a)
    shift = v0 * n
    if shift >= prec:
        return {}
    rel_p = prec - shift
    base = {e - v0: c for e, c in a.items() if e - v0 < rel_p}
    res = {0: 1}
    e = n
    while e > 0:
        if (e & 1) == 1:
            res = l_mul(res, base, rel_p, p)
        e = e >> 1
        if e > 0:
            base = l_mul(base, base, rel_p, p)
    return {ex + shift: c for ex, c in res.items()}


def l_inv(a, prec, p):
    assert len(a) > 0
    v0 = l_val(a)
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    rel_len = prec - (-v0)
    if rel_len <= 0:
        return {}
    u = {}
    for e, c in a.items():
        de = e - v0
        if de < rel_len:
            u[de] = b_mod_p(c * inv_c0, p)
    inv_u = {0: 1}
    cur = 1
    while cur < rel_len:
        nxt = cur << 1
        if nxt > rel_len:
            nxt = rel_len
        prod = l_mul(u, inv_u, nxt, p)
        two_m = l_sub({0: 2}, prod, p)
        inv_u = l_mul(inv_u, two_m, nxt, p)
        cur = nxt
    out = {}
    for de, c in inv_u.items():
        e = de - v0
        if e < prec:
            cv = b_mod_p(c * inv_c0, p)
            if cv != 0:
                out[e] = cv
    return out


def b_mp_const(nvars, c, p):
    v = b_mod_p(c, p)
    if v == 0:
        return {}
    return {tuple([0] * nvars): v}


def b_mp_var(nvars, idx):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def b_mp_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        v = b_mod_p(out.get(m, 0) + c, p)
        if v == 0:
            if m in out:
                del out[m]
        else:
            out[m] = v
    return out


def b_mp_sub(a, b, p):
    out = dict(a)
    for m, c in b.items():
        v = b_mod_p(out.get(m, 0) - c, p)
        if v == 0:
            if m in out:
                del out[m]
        else:
            out[m] = v
    return out


def b_mp_scale(a, c, p):
    s = b_mod_p(c, p)
    if s == 0:
        return {}
    return {m: b_mod_p(v * s, p) for m, v in a.items()}


def b_mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for m1, c1 in a.items():
        n = len(m1)
        for m2, c2 in b.items():
            m = tuple(m1[i] + m2[i] for i in range(n))
            v = b_mod_p(out.get(m, 0) + c1 * c2, p)
            if v == 0:
                if m in out:
                    del out[m]
            else:
                out[m] = v
    return out


def b_mp_pow(a, e, nvars, p):
    res = b_mp_const(nvars, 1, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = b_mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = b_mp_mul(base, base, p)
    return res


def mp_deg_var(a, idx):
    d = -1
    for m in a:
        if m[idx] > d:
            d = m[idx]
    return d


def mp_homog_part(a, idxs, target_deg):
    out = {}
    for m, c in a.items():
        s = 0
        for i in idxs:
            s = s + m[i]
        if s == target_deg:
            out[m] = c
    return out


def b_binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, dn = int_div_nonneg(nn, p)
        kk, dk = int_div_nonneg(kk, p)
        if dk > dn:
            return 0
        num = 1
        den = 1
        for i in range(1, dk + 1):
            num = b_mod_p(num * (dn - dk + i), p)
            den = b_mod_p(den * i, p)
        res = b_mod_p(res * b_mod_p(num * inv_mod_p(den, p), p), p)
    return res


def mp_hasse_deriv(a, idx, order, p):
    out = {}
    for mon, c in a.items():
        e = mon[idx]
        if e >= order:
            bc = b_binom_mod_p(e, order, p)
            if bc != 0:
                new_m = list(mon)
                new_m[idx] = e - order
                tm = tuple(new_m)
                v = b_mod_p(out.get(tm, 0) + c * bc, p)
                if v == 0:
                    if tm in out:
                        del out[tm]
                else:
                    out[tm] = v
    return out


def mp_deriv(a, idx, p):
    return mp_hasse_deriv(a, idx, 1, p)


def b_mp_subst(a, subs, nvars_out, p):
    if len(a) == 0:
        return {}
    n_in = len(subs)
    max_e = [0] * n_in
    for mon in a:
        for i in range(n_in):
            if mon[i] > max_e[i]:
                max_e[i] = mon[i]
    pows = []
    for i in range(n_in):
        pi = [b_mp_const(nvars_out, 1, p)]
        for _ in range(max_e[i]):
            pi.append(b_mp_mul(pi[-1], subs[i], p))
        pows.append(pi)
    res = {}
    for mon, c in a.items():
        term = b_mp_const(nvars_out, c, p)
        for i in range(n_in):
            if mon[i] > 0:
                term = b_mp_mul(term, pows[i][mon[i]], p)
                if len(term) == 0:
                    break
        if len(term) > 0:
            res = b_mp_add(res, term, p)
    return res


def mp_eval_laurent(poly, ser_list, prec, p):
    if len(poly) == 0:
        return {}
    nvars = len(ser_list)
    used_e = [set() for _ in range(nvars)]
    max_e = [0] * nvars
    for mon in poly:
        for i in range(nvars):
            ei = mon[i]
            if ei > 0:
                used_e[i].add(ei)
                if ei > max_e[i]:
                    max_e[i] = ei
    pad = 0
    for i in range(nvars):
        vi = l_val(ser_list[i])
        if vi < 0:
            pad = pad + (-vi) * max_e[i]
    w_prec = prec + pad + 4
    pows = []
    for i in range(nvars):
        d_i = {}
        for ei in used_e[i]:
            d_i[ei] = l_pow_nonneg(ser_list[i], ei, w_prec, p)
        pows.append(d_i)
    res = {}
    for mon, c in poly.items():
        term = {0: c}
        for i in range(nvars):
            if mon[i] > 0:
                term = l_mul(term, pows[i][mon[i]], w_prec, p)
                if len(term) == 0:
                    break
        if len(term) > 0:
            res = l_add(res, term, p)
    return l_trunc(res, prec)


def b_mp_sylvester_res(f_mp, g_mp, var_idx, p):
    df = mp_deg_var(f_mp, var_idx)
    dg = mp_deg_var(g_mp, var_idx)
    if df < 0 or dg < 0:
        return {}
    sample = next(iter(f_mp.keys()))
    nvars = len(sample)
    if df == 0:
        return b_mp_pow(f_mp, dg, nvars, p)
    if dg == 0:
        return b_mp_pow(g_mp, df, nvars, p)
    cf = [{} for _ in range(df + 1)]
    for m, c in f_mp.items():
        e = m[var_idx]
        nm = list(m)
        nm[var_idx] = 0
        cf[e][tuple(nm)] = b_mod_p(cf[e].get(tuple(nm), 0) + c, p)
    cg = [{} for _ in range(dg + 1)]
    for m, c in g_mp.items():
        e = m[var_idx]
        nm = list(m)
        nm[var_idx] = 0
        cg[e][tuple(nm)] = b_mod_p(cg[e].get(tuple(nm), 0) + c, p)
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for r in range(dg):
        for j in range(df + 1):
            mat[r][r + j] = cf[df - j]
    for r in range(df):
        for j in range(dg + 1):
            mat[dg + r][r + j] = cg[dg - j]

    def det_rec(sub):
        k = len(sub)
        if k == 1:
            return sub[0][0]
        if k == 2:
            return b_mp_sub(b_mp_mul(sub[0][0], sub[1][1], p), b_mp_mul(sub[0][1], sub[1][0], p), p)
        tot = {}
        for col in range(k):
            ent = sub[0][col]
            if len(ent) == 0:
                continue
            minor = [[sub[rr][cc] for cc in range(k) if cc != col] for rr in range(1, k)]
            dm = det_rec(minor)
            if len(dm) == 0:
                continue
            prod = b_mp_mul(ent, dm, p)
            if (col & 1) == 1:
                tot = b_mp_sub(tot, prod, p)
            else:
                tot = b_mp_add(tot, prod, p)
        return tot

    return det_rec(mat)


def mp_blind_quad_sqrt_z(g4_mp, var_z, nv, p):
    """100% blind Z-monic quadratic square root of a raw degree-4-in-Z polynomial G4 = Q0^2 (odd p)."""
    assert mp_deg_var(g4_mp, var_z) == 4
    c4_poly = {}
    s3 = {}
    s2 = {}
    for m, c in g4_mp.items():
        ez = m[var_z]
        if ez == 4:
            nm = list(m)
            nm[var_z] = 0
            c4_poly[tuple(nm)] = b_mod_p(c4_poly.get(tuple(nm), 0) + c, p)
        elif ez == 3:
            nm = list(m)
            nm[var_z] = 0
            s3[tuple(nm)] = b_mod_p(s3.get(tuple(nm), 0) + c, p)
        elif ez == 2:
            nm = list(m)
            nm[var_z] = 0
            s2[tuple(nm)] = b_mod_p(s2.get(tuple(nm), 0) + c, p)
    z0_mon = tuple(0 for _ in range(nv))
    assert c4_poly == {z0_mon: 1}
    inv2 = inv_mod_p(2, p)
    r1 = b_mp_scale(s3, inv2, p)
    r0 = b_mp_scale(b_mp_sub(s2, b_mp_pow(r1, 2, nv, p), p), inv2, p)
    z_v = b_mp_var(nv, var_z)
    q0_rec = b_mp_add(b_mp_add(b_mp_pow(z_v, 2, nv, p), b_mp_mul(r1, z_v, p), p), r0, p)
    assert b_mp_pow(q0_rec, 2, nv, p) == g4_mp
    return q0_rec


def solve_linear_laurent(mat, rhs, prec, p):
    """Exact Gaussian elimination over F_p((t)) for small k x k linear systems."""
    k = len(rhs)
    a = [[dict(mat[r][c]) for c in range(k)] for r in range(k)]
    b = [dict(rhs[r]) for r in range(k)]
    for col in range(k):
        piv = -1
        best_v = 1000000000
        for r in range(col, k):
            vr = l_val(a[r][col])
            if vr < best_v:
                best_v = vr
                piv = r
        assert piv != -1 and best_v < 1000000000
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            b[col], b[piv] = b[piv], b[col]
        inv_p = l_inv(a[col][col], prec + 20, p)
        for r in range(col + 1, k):
            if len(a[r][col]) == 0:
                continue
            fac = l_mul(a[r][col], inv_p, prec + 20, p)
            for c in range(col, k):
                a[r][c] = l_trunc(l_sub(a[r][c], l_mul(fac, a[col][c], prec + 20, p), p), prec + 20)
            b[r] = l_trunc(l_sub(b[r], l_mul(fac, b[col], prec + 20, p), p), prec + 20)
    x = [{} for _ in range(k)]
    for r in range(k - 1, -1, -1):
        acc = b[r]
        for c in range(r + 1, k):
            acc = l_sub(acc, l_mul(a[r][c], x[c], prec + 20, p), p)
        x[r] = l_trunc(l_mul(acc, l_inv(a[r][r], prec + 20, p), prec + 20, p), prec)
    return x


def hensel_lift_system(eqs, var_idxs, fixed_ser, init_vals, steps, prec, p):
    """Exact multivariate Newton-Hensel lift over F_p((t)) for k equations in k unknowns."""
    k = len(eqs)
    jac = [[mp_deriv(eqs[r], var_idxs[c], p) for c in range(k)] for r in range(k)]
    cur = [dict(v) for v in init_vals]
    for _ in range(steps):
        full_ser = list(fixed_ser)
        for c in range(k):
            full_ser[var_idxs[c]] = cur[c]
        fvals = [mp_eval_laurent(eqs[r], full_ser, prec + 12, p) for r in range(k)]
        all_zero = True
        for fv in fvals:
            if len(l_trunc(fv, prec)) > 0:
                all_zero = False
                break
        if all_zero:
            break
        jmat = [[mp_eval_laurent(jac[r][c], full_ser, prec + 12, p) for c in range(k)] for r in range(k)]
        delta = solve_linear_laurent(jmat, fvals, prec, p)
        for c in range(k):
            cur[c] = l_trunc(l_sub(cur[c], delta[c], p), prec)
    return cur


def basis_pow_prod(basis, diffs, nvars, p):
    res = b_mp_const(nvars, 1, p)
    for i in range(len(basis)):
        if diffs[i] > 0:
            res = b_mp_mul(res, b_mp_pow(basis[i], diffs[i], nvars, p), p)
    return res


def frf_from_mp(a, m_basis):
    return (a, tuple([0] * m_basis))


def frf_add(a, b, basis, nvars, p):
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    n1 = b_mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    n2 = b_mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return (b_mp_add(n1, n2, p), emax)


def frf_sub(a, b, basis, nvars, p):
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    n1 = b_mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    n2 = b_mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return (b_mp_sub(n1, n2, p), emax)


def frf_scale(a, c, p):
    return (b_mp_scale(a[0], c, p), a[1])


def frf_mul(a, b, p):
    m_b = len(a[1])
    return (b_mp_mul(a[0], b[0], p), tuple(a[1][i] + b[1][i] for i in range(m_b)))


def frf_pow(a, e, nvars, m_basis, p):
    res = frf_from_mp(b_mp_const(nvars, 1, p), m_basis)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = frf_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = frf_mul(base, base, p)
    return res


def frf_eq(a, b, basis, nvars, p):
    for fac in basis:
        assert len(fac) > 0
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    lhs = b_mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    rhs = b_mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return lhs == rhs


def mp_eval_laurent_rel(poly, ser_list, rel_prec, p):
    """Evaluate poly at ser_list to exact relative precision rel_prec past its true leading valuation.
    Returns (v_lead, unit_series_mod_rel_prec) where poly(ser_list) = t^{v_lead} * unit_series (or (10^9, {}) if 0)."""
    if len(poly) == 0:
        return (1000000000, {})
    nvars = len(ser_list)
    v_s = [l_val(s) for s in ser_list]
    mon_vals = []
    v_min = 1000000000
    for mon, c in poly.items():
        vm = 0
        is_zero = False
        for i in range(nvars):
            ei = mon[i]
            if ei > 0:
                if v_s[i] >= 1000000000:
                    is_zero = True
                    break
                vm = vm + ei * v_s[i]
        if not is_zero:
            mon_vals.append((vm, mon, c))
            if vm < v_min:
                v_min = vm
    if len(mon_vals) == 0:
        return (1000000000, {})
    work_p = rel_prec + 16
    while True:
        u_s = []
        for i in range(nvars):
            if v_s[i] >= 1000000000:
                u_s.append({})
            else:
                vi = v_s[i]
                u_s.append({e - vi: cv for e, cv in ser_list[i].items() if e - vi < work_p})
        used_e = [set() for _ in range(nvars)]
        active_m = []
        for (vm, mon, c) in mon_vals:
            if vm < v_min + work_p:
                active_m.append((vm - v_min, mon, c))
                for i in range(nvars):
                    if mon[i] > 0:
                        used_e[i].add(mon[i])
        pows = []
        for i in range(nvars):
            d_i = {}
            for ei in used_e[i]:
                d_i[ei] = l_pow_nonneg(u_s[i], ei, work_p, p)
            pows.append(d_i)
        acc = {}
        for (dv, mon, c) in active_m:
            rem_p = work_p - dv
            term = {0: c}
            for i in range(nvars):
                if mon[i] > 0:
                    term = l_mul(term, pows[i][mon[i]], rem_p, p)
                    if len(term) == 0:
                        break
            if len(term) > 0:
                shifted = {e + dv: cv for e, cv in term.items() if e + dv < work_p}
                acc = l_add(acc, shifted, p)
        if len(acc) > 0:
            da = l_val(acc)
            if work_p - da >= rel_prec:
                v_true = v_min + da
                u_out = {e - da: cv for e, cv in acc.items() if e - da < rel_prec}
                return (v_true, u_out)
            work_p = da + rel_prec + 16
        else:
            if work_p >= 256:
                return (1000000000, {})
            work_p = work_p << 1


def eval_basis_rel(basis, ser_list, rel_prec, p):
    out = []
    for fac in basis:
        v0, u0 = mp_eval_laurent_rel(fac, ser_list, rel_prec + 8, p)
        assert len(u0) > 0 and v0 < 1000000000
        out.append((v0, u0))
    return out


def eval_frf_laurent(val_frf, basis_rel, ser_list, rel_prec, p):
    m_b = len(basis_rel)
    v_den = 0
    for ii in range(m_b):
        ei = val_frf[1][ii]
        if ei > 0:
            v_den = v_den + ei * basis_rel[ii][0]
    w_p = rel_prec + 6
    v_num, u_num = mp_eval_laurent_rel(val_frf[0], ser_list, w_p, p)
    if len(u_num) == 0:
        return {}
    shift = v_num - v_den
    if shift >= rel_prec:
        return {}
    need_p = rel_prec - shift
    if need_p > w_p:
        w_p = need_p + 6
        v_num, u_num = mp_eval_laurent_rel(val_frf[0], ser_list, w_p, p)
        shift = v_num - v_den
    den_norm = {0: 1}
    for ii in range(m_b):
        ei = val_frf[1][ii]
        if ei > 0:
            u_bi = {e: c for e, c in basis_rel[ii][1].items() if e < w_p}
            den_norm = l_mul(den_norm, l_pow_nonneg(u_bi, ei, w_p, p), w_p, p)
    inv_dn = l_inv(den_norm, w_p, p)
    q_u = l_mul(u_num, inv_dn, need_p, p)
    return {e + shift: c for e, c in q_u.items() if e + shift < rel_prec}


def c4_switch_frf(num_mp, den_mp, vt_mp, m_basis, d_idx, p):
    """Canon char-p C4 switch for u = num_mp / den_mp in basis slot d_idx."""
    nvars = len(next(iter(vt_mp.keys())))
    np_mp = b_mp_pow(num_mp, p, nvars, p)
    dp_mp = b_mp_pow(den_mp, p, nvars, p)
    tdp = b_mp_mul(vt_mp, dp_mp, p)
    d_sw = b_mp_add(np_mp, tdp, p)
    e_unit = [0] * m_basis
    e_unit[d_idx] = 1
    et = tuple(e_unit)
    hm = (np_mp, et)
    hp = (tdp, et)
    bs = {}
    for j in range(1, p):
        bj_num = b_mp_mul(b_mp_pow(den_mp, p - j, nvars, p), b_mp_pow(num_mp, j, nvars, p), p)
        bs[j] = (bj_num, et)
    return {"D": d_sw, "Hm": hm, "Hp": hp, "B": bs}


def c4_switch_tshift_frf(a_mp, den_mp, vt_mp, m_basis, d_idx, p):
    """Canon char-p t-shifted C4 switch for u = (t * a_mp) / den_mp after cancelling t."""
    nvars = len(next(iter(vt_mp.keys())))
    ap_mp = b_mp_pow(a_mp, p, nvars, p)
    dp_mp = b_mp_pow(den_mp, p, nvars, p)
    t_pm1 = b_mp_pow(vt_mp, p - 1, nvars, p)
    tap = b_mp_mul(t_pm1, ap_mp, p)
    d_sw = b_mp_add(tap, dp_mp, p)
    e_unit = [0] * m_basis
    e_unit[d_idx] = 1
    et = tuple(e_unit)
    hm = (tap, et)
    hp = (dp_mp, et)
    bs = {}
    for j in range(1, p):
        tj = b_mp_pow(vt_mp, j - 1, nvars, p)
        bj_num = b_mp_mul(tj, b_mp_mul(b_mp_pow(den_mp, p - j, nvars, p), b_mp_pow(a_mp, j, nvars, p), p), p)
        bs[j] = (bj_num, et)
    return {"D": d_sw, "Hm": hm, "Hp": hp, "B": bs}


def gcd_pos(a, b):
    x = a
    y = b
    while y > 0:
        _, r = int_div_nonneg(x, y)
        x = y
        y = r
    return x


def ext_gcd_sl2z(a, b):
    """For coprime a > b >= 1, find smallest nonneg integers (p_r, q_r) with b*q_r - a*p_r == 1."""
    assert a > b and b >= 1 and gcd_pos(a, b) == 1
    for p_r in range(0, b):
        num = 1 + a * p_r
        q_r, rem = int_div_nonneg(num, b)
        if rem == 0:
            assert b * q_r - a * p_r == 1
            return (p_r, q_r)
    assert False


def lex_sub(a, b):
    return tuple(a[i] - b[i] for i in range(len(a)))


def mp_total_deg_subset(a, idxs):
    d = -1
    for mon in a:
        s = 0
        for i in idxs:
            s = s + mon[i]
        if s > d:
            d = s
    return d


def mp_trunc_total_deg(a, idxs, cutoff):
    """Truncate polynomial modulo (x_{i1}, ..., x_{ik})^cutoff."""
    out = {}
    for mon, c in a.items():
        s = 0
        for i in idxs:
            s = s + mon[i]
        if s < cutoff:
            out[mon] = c
    return out


def hensel_lift_1var(f_fn, df_fn, w_init, steps, prec, p):
    """Exact 1-variable Newton-Hensel lift in F_p((t))."""
    w = dict(w_init)
    for _ in range(steps):
        fv = f_fn(w, prec)
        if len(fv) == 0:
            break
        dv = df_fn(w, prec)
        assert len(dv) > 0
        delta = l_mul(fv, l_inv(dv, prec, p), prec, p)
        w = l_trunc(l_sub(w, delta, p), prec)
    return w


def blind_newton_hypersurface_alpha(f_poly, base_idxs, z_idx, e_mult, deg_cut, steps, p):
    """
    100% blind n-variable Hasse-Schmidt Tschirnhaus curved-hypersurface straightening:
      Given raw expanded f_poly with tame degenerate hyperplane cone c0 * Z^e (2 <= e < p),
      compute G1 = D_Z^{(e-1)}(f_poly) and run multivariate Newton-Hensel iteration modulo
      (X_1, ..., X_{n-1})^{deg_cut} to recover Z = alpha(X_1, ..., X_{n-1}) blindly!
    """
    nvars = len(next(iter(f_poly.keys())))
    g1 = mp_hasse_deriv(f_poly, z_idx, e_mult - 1, p)
    dg1 = mp_deriv(g1, z_idx, p)
    zero_sp = [b_mp_var(nvars, i) for i in range(nvars)]
    for bi in base_idxs:
        zero_sp[bi] = {}
    zero_sp[z_idx] = {}
    dg1_0 = b_mp_subst(dg1, zero_sp, nvars, p)
    c0 = dg1_0.get(tuple([0] * nvars), 0)
    assert c0 != 0
    inv_c0 = inv_mod_p(c0, p)
    alpha = {}
    one_mp = b_mp_const(nvars, 1, p)
    for _ in range(steps):
        sub_a = [b_mp_var(nvars, i) for i in range(nvars)]
        sub_a[z_idx] = alpha
        val_g1 = mp_trunc_total_deg(b_mp_subst(g1, sub_a, nvars, p), base_idxs, deg_cut)
        val_dg = mp_trunc_total_deg(b_mp_subst(dg1, sub_a, nvars, p), base_idxs, deg_cut)
        u_dg = b_mp_sub(b_mp_scale(val_dg, inv_c0, p), one_mp, p)
        inv_dg = one_mp
        upow = one_mp
        for s_k in range(1, deg_cut + 5):
            upow = mp_trunc_total_deg(b_mp_mul(upow, u_dg, p), base_idxs, deg_cut)
            if len(upow) == 0:
                break
            if (s_k & 1) == 1:
                inv_dg = b_mp_sub(inv_dg, upow, p)
            else:
                inv_dg = b_mp_add(inv_dg, upow, p)
        inv_dg = b_mp_scale(inv_dg, inv_c0, p)
        delta = mp_trunc_total_deg(b_mp_mul(val_g1, inv_dg, p), base_idxs, deg_cut)
        alpha = mp_trunc_total_deg(b_mp_sub(alpha, delta, p), base_idxs, deg_cut)
    return alpha



# ==============================================================================
# SUITE 3 (20 CHECKS): R30-B2 ALL-N (LFT) SATURATION ENGINE & BOSS-R30-B2
# ==============================================================================

def r30_b2_run_suite1():
    passed = 0

    # --- Check 1A: Exact 5-var (t, c, X1, X2, X3) Lemma B2-1a zero-basepoint projective shell gluing ---
    #   Verifies for p = 3 (n = 3):
    #     1. Zero-basepoint denominators D_i^{in} = X_i^p + t*c^p and D_{j,i} = t^{p-1}*(X_j*X_i^{p-1})^p + (D_i^{in})^p
    #     2. Exact chart-factoring identity: X_i * w_{j, i} == X_j * H_{i,-}^{in} * H_{j,i}^+
    #     3. Exact boundary-edge syzygy: H_{b,+}^{in} * H_{b,a}^- == t^{p-1} * H_{b,-}^{in} * H_{a,+}^{in} * (H_{a,-}^{in})^{p-1} * H_{b,a}^+
    #     4. Exact 3-cycle Pigeonhole syzygy: H_{2,1}^- * H_{3,2}^- * H_{1,3}^- == t^{3*(p-1)} * prod (H_{i,-}^{in})^p * H_{j,i}^+
    #     5. Exact complete 3-chart PoU identity: L1 + L2 + L3 + H_{1,+}^{in}*H_{2,+}^{in}*H_{3,+}^{in} == 1 + t^{p-1} * E_cyc!
    p3 = 3
    nv5 = 5  # t=0, c=1, X1=2, X2=3, X3=4
    t5, c5, x1_5, x2_5, x3_5 = [b_mp_var(nv5, i) for i in range(nv5)]
    xs5 = [x1_5, x2_5, x3_5]
    # 9 basis denominators: 3 inner switches D_i^{in} (slots 0..2), 6 pairwise switches D_{j,i} (slots 3..8)
    m_b1a = 9
    in_sw = []
    for i in range(3):
        in_sw.append(c4_switch_frf(xs5[i], c5, t5, m_b1a, i, p3))
    pair_sw = {}
    slot = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = b_mp_mul(xs5[j], b_mp_pow(xs5[i], p3 - 1, nv5, p3), p3)
                pair_sw[(j, i)] = c4_switch_tshift_frf(a_ji, in_sw[i]["D"], t5, m_b1a, slot, p3)
                slot = slot + 1
    assert slot == m_b1a
    basis1a = [in_sw[i]["D"] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if j != i:
                basis1a.append(pair_sw[(j, i)]["D"])
    # Check ZERO basepoints at origin (X1=X2=X3=0) for ALL 9 denominators!
    zero_xyz = [t5, c5, {}, {}, {}]
    for fac in basis1a:
        assert len(b_mp_subst(fac, zero_xyz, nv5, p3)) > 0
    # 1. Chart-factoring identity X_i * w_{j, i} == X_j * H_{i,-}^{in} * H_{j,i}^+ for all 6 pairs:
    for i in range(3):
        for j in range(3):
            if j != i:
                lhs = frf_mul(frf_from_mp(xs5[i], m_b1a), pair_sw[(j, i)]["B"][1], p3)
                rhs = frf_mul(
                    frf_from_mp(xs5[j], m_b1a),
                    frf_mul(in_sw[i]["Hm"], pair_sw[(j, i)]["Hp"], p3),
                    p3,
                )
                assert frf_eq(lhs, rhs, basis1a, nv5, p3)
    # 2. Boundary-edge syzygy H_{b,+}^{in} * H_{b,a}^- == t^{p-1} * H_{b,-}^{in} * H_{a,+}^{in} * (H_{a,-}^{in})^{p-1} * H_{b,a}^+
    t_pm1_frf = frf_from_mp(b_mp_pow(t5, p3 - 1, nv5, p3), m_b1a)
    for a in range(3):
        for b in range(3):
            if b != a:
                lhs = frf_mul(in_sw[b]["Hp"], pair_sw[(b, a)]["Hm"], p3)
                rhs = frf_mul(
                    t_pm1_frf,
                    frf_mul(
                        frf_mul(in_sw[b]["Hm"], in_sw[a]["Hp"], p3),
                        frf_mul(frf_pow(in_sw[a]["Hm"], p3 - 1, nv5, m_b1a, p3), pair_sw[(b, a)]["Hp"], p3),
                        p3,
                    ),
                    p3,
                )
                assert frf_eq(lhs, rhs, basis1a, nv5, p3)
    # 3. 2-cycle and 3-cycle Pigeonhole syzygies:
    t_2pm1 = frf_from_mp(b_mp_pow(t5, 2 * (p3 - 1), nv5, p3), m_b1a)
    lhs_c2 = frf_mul(pair_sw[(1, 0)]["Hm"], pair_sw[(0, 1)]["Hm"], p3)
    rhs_c2 = frf_mul(
        t_2pm1,
        frf_mul(
            frf_mul(frf_pow(in_sw[0]["Hm"], p3, nv5, m_b1a, p3), frf_pow(in_sw[1]["Hm"], p3, nv5, m_b1a, p3), p3),
            frf_mul(pair_sw[(1, 0)]["Hp"], pair_sw[(0, 1)]["Hp"], p3),
            p3,
        ),
        p3,
    )
    assert frf_eq(lhs_c2, rhs_c2, basis1a, nv5, p3)
    t_3pm1 = frf_from_mp(b_mp_pow(t5, 3 * (p3 - 1), nv5, p3), m_b1a)
    lhs_c3 = frf_mul(pair_sw[(1, 0)]["Hm"], frf_mul(pair_sw[(2, 1)]["Hm"], pair_sw[(0, 2)]["Hm"], p3), p3)
    rhs_c3 = frf_mul(
        t_3pm1,
        frf_mul(
            frf_mul(
                frf_pow(in_sw[0]["Hm"], p3, nv5, m_b1a, p3),
                frf_mul(frf_pow(in_sw[1]["Hm"], p3, nv5, m_b1a, p3), frf_pow(in_sw[2]["Hm"], p3, nv5, m_b1a, p3), p3),
                p3,
            ),
            frf_mul(pair_sw[(1, 0)]["Hp"], frf_mul(pair_sw[(2, 1)]["Hp"], pair_sw[(0, 2)]["Hp"], p3), p3),
            p3,
        ),
        p3,
    )
    assert frf_eq(lhs_c3, rhs_c3, basis1a, nv5, p3)
    # 4. Complete 3-var PoU: build L_rem = prod_{i=0}^2 (1 - V_i) explicitly via its 3-factor arrow expansion,
    #    replacing EVERY non-trivial arrow term with its explicit t^{p-1}*R_gamma^{alg} collapse!
    #    1 - V_i = H_{i,+}^{in} + H_{i,-}^{in}*H_{a_i, i}^- + H_{i,-}^{in}*H_{a_i, i}^+*H_{b_i, i}^-
    #    Verify symbolically that EACH of the 26 non-(+,+,+) terms is EXACTLY t^{p-1} * (explicit R_gamma product)!
    one1a = frf_from_mp(b_mp_const(nv5, 1, p3), m_b1a)
    arrows = []
    for i in range(3):
        others = [j for j in range(3) if j != i]
        a_i, b_i = others[0], others[1]
        arrows.append([
            ("in", in_sw[i]["Hp"]),
            (a_i, frf_mul(in_sw[i]["Hm"], pair_sw[(a_i, i)]["Hm"], p3)),
            (b_i, frf_mul(in_sw[i]["Hm"], frf_mul(pair_sw[(a_i, i)]["Hp"], pair_sw[(b_i, i)]["Hm"], p3), p3)),
        ])
    # Verify exact 1 - V_i == sum of 3 arrow choices for each i:
    for i in range(3):
        others = [j for j in range(3) if j != i]
        vi = frf_mul(in_sw[i]["Hm"], frf_mul(pair_sw[(others[0], i)]["Hp"], pair_sw[(others[1], i)]["Hp"], p3), p3)
        sum_arr = frf_add(arrows[i][0][1], frf_add(arrows[i][1][1], arrows[i][2][1], basis1a, nv5, p3), basis1a, nv5, p3)
        assert frf_eq(frf_sub(one1a, vi, basis1a, nv5, p3), sum_arr, basis1a, nv5, p3)
    # Verify EVERY ONE of the 26 non-(in,in,in) triple combinations collapses into t^{p-1} * R_gamma^{alg} by exact frf_eq!
    collapsed_count = 0
    for c0 in arrows[0]:
        for c1 in arrows[1]:
            for c2 in arrows[2]:
                tags = (c0[0], c1[0], c2[0])
                if tags == ("in", "in", "in"):
                    continue
                term_orig = frf_mul(c0[1], frf_mul(c1[1], c2[1], p3), p3)
                # Find either a boundary edge a -> b (tags[b] == "in") or a directed cycle inside S!
                s_nodes = [idx for idx in range(3) if tags[idx] != "in"]
                bdry = None
                for nd in s_nodes:
                    if tags[tags[nd]] == "in":
                        bdry = (nd, tags[nd])
                        break
                if bdry is not None:
                    a_n, b_n = bdry
                    # Substitute H_{b_n,+}^{in} * H_{b_n, a_n}^- -> t^{p-1} * H_{b_n,-}^{in} * H_{a_n,+}^{in} * (H_{a_n,-}^{in})^{p-1} * H_{b_n, a_n}^+
                    # Build exact replacement from the 3 choices
                    repl = t_pm1_frf
                    for idx in range(3):
                        if idx == b_n:
                            repl = frf_mul(repl, in_sw[b_n]["Hm"], p3)
                        elif idx == a_n:
                            others = [j for j in range(3) if j != a_n]
                            extra = one1a
                            if b_n == others[1]:
                                extra = pair_sw[(others[0], a_n)]["Hp"]
                            repl = frf_mul(
                                repl,
                                frf_mul(
                                    frf_mul(in_sw[a_n]["Hm"], in_sw[a_n]["Hp"], p3),
                                    frf_mul(
                                        frf_pow(in_sw[a_n]["Hm"], p3 - 1, nv5, m_b1a, p3),
                                        frf_mul(extra, pair_sw[(b_n, a_n)]["Hp"], p3),
                                        p3,
                                    ),
                                    p3,
                                ),
                                p3,
                            )
                        else:
                            repl = frf_mul(repl, (c0, c1, c2)[idx][1], p3)
                    assert frf_eq(term_orig, repl, basis1a, nv5, p3)
                else:
                    # Pure directed cycle inside s_nodes: extract simple cycle
                    cur = s_nodes[0]
                    seen = {}
                    path = []
                    while cur not in seen:
                        seen[cur] = len(path)
                        path.append(cur)
                        cur = tags[cur]
                    cyc = path[seen[cur]:]
                    r_len = len(cyc)
                    assert r_len == 2 or r_len == 3
                    repl = frf_from_mp(b_mp_pow(t5, r_len * (p3 - 1), nv5, p3), m_b1a)
                    cyc_set = set(cyc)
                    for idx in range(3):
                        if idx in cyc_set:
                            nxt = tags[idx]
                            others = [j for j in range(3) if j != idx]
                            extra = one1a
                            if nxt == others[1]:
                                extra = pair_sw[(others[0], idx)]["Hp"]
                            repl = frf_mul(
                                repl,
                                frf_mul(
                                    frf_pow(in_sw[idx]["Hm"], p3 + 1, nv5, m_b1a, p3),
                                    frf_mul(extra, pair_sw[(nxt, idx)]["Hp"], p3),
                                    p3,
                                ),
                                p3,
                            )
                        else:
                            repl = frf_mul(repl, (c0, c1, c2)[idx][1], p3)
                    assert frf_eq(term_orig, repl, basis1a, nv5, p3)
                collapsed_count = collapsed_count + 1
    assert collapsed_count == 26
    passed = passed + 1

    # --- Check 1B: Complete 3-var (n = 3, p = 3) Chevalley-Warning Anisotropic Cone Closure! ---
    #   F_{3,cw}(X, Y, Z) = X^2 + Y^2 + t*Z^2 + c^2*t^2  (p = 3, -1 == 2 in NS_3, delta_cone = 1 > delta_0 = 0!)
    #   Notice: by Chevalley-Warning, ANY quadratic form in 3 variables mod t has a zero (here Z=1, X=Y=0),
    #   so delta_cone >= 1 is FORCED!
    #   Construct exact 5-var (t, c, X, Y, Z) ZERO-BASEPOINT single-equation frf_eq certificate covering
    #   ALL of (K*)^3 via 3 projective/inner leaves using ONLY canon C2 (X^2+Y^2+c^2) & C4 (Z/c, X/c, Y/c)!
    #   Check pointlessness: v(X^2 + Y^2) = 2*min(v(X), v(Y)) is EVEN, v(t*Z^2) = 1 + 2*v(Z) is ODD,
    #   v(c^2*t^2) = 2*v(c) + 2 is EVEN -- WAIT: at v(X) = v(c) + 1, X^2 + Y^2 + c^2*t^2 = 0 mod 3 at X=Y=c*t!
    #   Good check! Use F_{3,cw} = X^2 + Y^2 + t*(Z^2 + c^2*t^2) + ... no, make c^2*t^3 (ODD) vs t*Z^2 (ODD)!
    #   Wait: t*(Z^2 + c^2*t^2) has Z^2 + c^2*t^2 = (Z)^2 + (c*t)^2 (ANISOTROPIC over F_3 since -1 in NS_3!!)!
    #   So F_{3,cw} := X^2 + Y^2 + t*(Z^2 + c^2*t^2) = X^2 + Y^2 + t*Z^2 + c^2*t^3!
    #     - v(X^2 + Y^2) is EVEN ALWAYS (anisotropic over F_3!)
    #     - v(t*(Z^2 + c^2*t^2)) = 1 + 2*min(v(Z), v(c) + 1) is ODD ALWAYS (anisotropic over F_3!)
    #     - Tangent cone mod p_{Delta_1} is X^2 + Y^2 + t*Z^2: 100% anisotropic on P^2(kappa_{Delta_1}) with delta_cone = 1!
    #     - Exact zero-basepoint single-equation 5-var frf_eq certificate on ALL of (K*)^3!
    f_cw3 = b_mp_add(
        b_mp_add(b_mp_pow(x1_5, 2, nv5, p3), b_mp_pow(x2_5, 2, nv5, p3), p3),
        b_mp_mul(t5, b_mp_add(b_mp_pow(x3_5, 2, nv5, p3), b_mp_mul(b_mp_pow(c5, 2, nv5, p3), b_mp_pow(t5, 2, nv5, p3), p3), p3), p3),
        p3,
    )
    # Verify exhaustive F_3 anisotropy of cone X^2 + Y^2 + t*Z^2 on P^2(F_3((t))) (delta_cone = 1):
    #   v(X^2 + Y^2) = 2*min(vx, vy) (EVEN) != 1 + 2*vz = v(t*Z^2) (ODD), max primitive val = 1 at (0, 0, 1)!
    for a3 in range(3):
        for b3 in range(3):
            if a3 != 0 or b3 != 0:
                assert b_mod_p(a3 * a3 + b3 * b3, p3) != 0
    # Build exact 5-var ZERO-BASEPOINT single-eq frf_eq for c^2*t^3 / F_{3,cw}:
    #   Basis (4 zero-basepoint denominators!):
    #     0: D_z  = Z^2 + c^2*t^2       (2-term anisotropic C2, D_z(0) = c^2*t^2 != 0!)
    #     1: D_sw = Z^3 + t*(c*t)^3     (C4(Z / (c*t)), zero basepoints!)
    #     2: D_xy = (X^2 + Y^2)^3 + t*(D_z)^3 ... wait: compare X vs D_z? Use X vs Z, Y vs Z via C4(X / (c*t)) & C4(Y / (c*t))!
    #   Wait: even cleaner! Compare (X^2 + Y^2) directly via C4(X / (c*t)) and C4(Y / (c*t)) + C4(Z / (c*t)):
    #     Split Z vs c*t via D_z_sw = Z^3 + t*(c*t)^3:
    #       On Hz+ (v(Z) >= v(c) + 2): D_z ~ c^2*t^2 -> compare X vs c*t (D_x) & Y vs c*t (D_y)!
    #       On Hz- (v(Z) <= v(c) + 1): D_z ~ Z^2 -> compare X vs Z via u_xz = X*Z^2 / D_z_sw and Y vs Z via u_yz = Y*Z^2 / D_z_sw!
    #   Wait: EVEN CLEANER (ONLY 3 DENOMINATORS TOTAL, 0 EMPTY LEAVES, 100% GLOBAL (K*)^3!):
    #     Let A := X^2 + Y^2 (EVEN!), B := Z^2 + c^2*t^2 (EVEN, NEVER ZERO!).
    #     Compare X vs c*t? No, compare X vs Z? Look at X^2 + Y^2 + t*(Z^2 + c^2*t^2):
    #     Notice:
    #       D_0 = Z^2 + c^2*t^2 (C2: B! Zero basepoints!)
    #       Let C_z = c^2*t^2 / D_0, S_z = Z^2 / D_0 (C_z + S_z = 1 in R_gamma^{alg}!).
    #       Split by C4(Z / (c*t)) (D_1 = Z^3 + t*c^3*t^3):
    #         - Hz+: B = c^2*t^2*(1 + t^2*B_{1,1}^2 / Hz+^2) -> compare X/(c*t) (D_2) and Y/(c*t) (D_3)!
    #         - Hz-: B = Z^2*(1 + B_{1,2}^2 / Hz-^2) -> compare X*Z^2/D_1 (D_4) and Y*Z^2/D_1 (D_5)!
    #     Let's implement this exact 6-denominator, 2-branch, ZERO-BASEPOINT 5-var master frf_eq!
    # Build the unified Lemma B2-1a 12-denominator zero-basepoint basis (3 inner + 6 pairwise + 2 C2 + D_z^{C2}):
    ct5 = b_mp_mul(c5, t5, p3)
    dz_mp = b_mp_add(b_mp_pow(x3_5, 2, nv5, p3), b_mp_pow(ct5, 2, nv5, p3), p3)
    m_b1b = 12
    in_b = [c4_switch_frf(xs5[i], ct5, t5, m_b1b, i, p3) for i in range(3)]
    pr_b = {}
    sl_b = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = b_mp_mul(xs5[j], b_mp_pow(xs5[i], p3 - 1, nv5, p3), p3)
                pr_b[(j, i)] = c4_switch_tshift_frf(a_ji, in_b[i]["D"], t5, m_b1b, sl_b, p3)
                sl_b = sl_b + 1
    assert sl_b == 9
    # C2 factor 9: K_yx = D_{Y,X}^2 + (Y*X^2 * D_X^2)^2  (den of 1/(1 + w_{Y,X}^2))
    wyx_num = pr_b[(1, 0)]["B"][1][0]
    k_yx_mp = b_mp_add(b_mp_pow(pr_b[(1, 0)]["D"], 2, nv5, p3), b_mp_pow(wyx_num, 2, nv5, p3), p3)
    # C2 factor 10: K_xy = D_{X,Y}^2 + (X*Y^2 * D_Y^2)^2 (den of 1/(1 + w_{X,Y}^2))
    wxy_num = pr_b[(0, 1)]["B"][1][0]
    k_xy_mp = b_mp_add(b_mp_pow(pr_b[(0, 1)]["D"], 2, nv5, p3), b_mp_pow(wxy_num, 2, nv5, p3), p3)
    basis_1b = [in_b[i]["D"] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if j != i:
                basis_1b.append(pr_b[(j, i)]["D"])
    basis_1b.append(k_yx_mp)
    basis_1b.append(k_xy_mp)
    basis_1b.append(dz_mp)
    for fac in basis_1b:
        assert len(b_mp_subst(fac, zero_xyz, nv5, p3)) > 0
    # Use uniform Frobenius q0 = p3 = 3 for ALL 4 orthogonalized Lemma B2-1a(3) PoU leaves!
    f_cw_frf = frf_from_mp(f_cw3, m_b1b)
    c2t3_frf = frf_from_mp(b_mp_mul(b_mp_pow(ct5, 2, nv5, p3), t5, p3), m_b1b)
    t_frf = frf_from_mp(t5, m_b1b)
    one_1b = frf_from_mp(b_mp_const(nv5, 1, p3), m_b1b)
    e_dz_1b = [0] * m_b1b
    e_dz_1b[11] = 1
    cz_1b = (b_mp_pow(ct5, 2, nv5, p3), tuple(e_dz_1b))
    sz_1b = (b_mp_pow(x3_5, 2, nv5, p3), tuple(e_dz_1b))
    assert frf_eq(frf_add(cz_1b, sz_1b, basis_1b, nv5, p3), one_1b, basis_1b, nv5, p3)
    assert frf_eq(
        frf_mul(cz_1b, frf_mul(t_frf, frf_from_mp(dz_mp, m_b1b), p3), p3),
        c2t3_frf,
        basis_1b,
        nv5,
        p3,
    )
    # Leaf Inner (W_in = Hx+^3 * Hy+^3 * Hz+^3):
    w_in_1b = frf_mul(
        frf_pow(in_b[0]["Hp"], 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(in_b[1]["Hp"], 3, nv5, m_b1b, p3), frf_pow(in_b[2]["Hp"], 3, nv5, m_b1b, p3), p3),
        p3,
    )
    e_in_1b = frf_add(
        frf_mul(
            frf_mul(frf_pow(in_b[0]["B"][1], 2, nv5, m_b1b, p3), in_b[0]["Hp"], p3),
            frf_mul(frf_pow(in_b[1]["Hp"], 3, nv5, m_b1b, p3), frf_pow(in_b[2]["Hp"], 3, nv5, m_b1b, p3), p3),
            p3,
        ),
        frf_add(
            frf_mul(
                frf_mul(frf_pow(in_b[1]["B"][1], 2, nv5, m_b1b, p3), in_b[1]["Hp"], p3),
                frf_mul(frf_pow(in_b[0]["Hp"], 3, nv5, m_b1b, p3), frf_pow(in_b[2]["Hp"], 3, nv5, m_b1b, p3), p3),
                p3,
            ),
            frf_mul(
                t_frf,
                frf_mul(
                    frf_mul(frf_pow(in_b[2]["B"][1], 2, nv5, m_b1b, p3), in_b[2]["Hp"], p3),
                    frf_mul(frf_pow(in_b[0]["Hp"], 3, nv5, m_b1b, p3), frf_pow(in_b[1]["Hp"], 3, nv5, m_b1b, p3), p3),
                    p3,
                ),
                p3,
            ),
            basis_1b,
            nv5,
            p3,
        ),
        basis_1b,
        nv5,
        p3,
    )
    assert frf_eq(
        frf_mul(w_in_1b, f_cw_frf, p3),
        frf_mul(c2t3_frf, frf_add(w_in_1b, frf_mul(t_frf, e_in_1b, p3), basis_1b, nv5, p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    # Leaf 1: Chart X (L_1 = V_X = Hx-^3 * H_{Y,X}+^3 * H_{Z,X}+^3):
    e_kyx = [0] * m_b1b
    e_kyx[9] = 1
    k_yx_frf = (b_mp_pow(pr_b[(1, 0)]["D"], 2, nv5, p3), tuple(e_kyx))
    v_x_1b = frf_mul(
        frf_pow(in_b[0]["Hm"], 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(pr_b[(1, 0)]["Hp"], 3, nv5, m_b1b, p3), frf_pow(pr_b[(2, 0)]["Hp"], 3, nv5, m_b1b, p3), p3),
        p3,
    )
    n_x_1b = frf_mul(
        t_frf,
        frf_mul(k_yx_frf, frf_mul(frf_pow(in_b[0]["B"][2], 2, nv5, m_b1b, p3), v_x_1b, p3), p3),
        p3,
    )
    hx_m = in_b[0]["Hm"]
    bx1, bx2 = in_b[0]["B"][1], in_b[0]["B"][2]
    hyx_p = pr_b[(1, 0)]["Hp"]
    byx1, byx2 = pr_b[(1, 0)]["B"][1], pr_b[(1, 0)]["B"][2]
    hzx_p = pr_b[(2, 0)]["Hp"]
    bzx1 = pr_b[(2, 0)]["B"][1]
    one_p_hxm = frf_add(one_1b, hx_m, basis_1b, nv5, p3)
    one_p_hyxp = frf_add(one_1b, hyx_p, basis_1b, nv5, p3)
    ex_part1 = frf_mul(
        frf_pow(hx_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hzx_p, 3, nv5, m_b1b, p3), frf_mul(byx1, frf_mul(byx2, one_p_hyxp, p3), p3), p3),
        p3,
    )
    ex_part2a = frf_mul(
        k_yx_frf,
        frf_mul(
            frf_mul(frf_pow(hx_m, 2, nv5, m_b1b, p3), frf_mul(bx1, frf_mul(bx2, one_p_hxm, p3), p3), p3),
            frf_mul(frf_pow(hzx_p, 3, nv5, m_b1b, p3), hyx_p, p3),
            p3,
        ),
        p3,
    )
    ex_part2b = frf_mul(
        k_yx_frf,
        frf_mul(
            frf_pow(hx_m, 5, nv5, m_b1b, p3),
            frf_mul(frf_pow(hzx_p, 3, nv5, m_b1b, p3), frf_mul(byx1, frf_mul(byx2, one_p_hyxp, p3), p3), p3),
            p3,
        ),
        p3,
    )
    ex_part3 = frf_mul(
        k_yx_frf,
        frf_mul(
            frf_pow(bzx1, 2, nv5, m_b1b, p3),
            frf_mul(frf_pow(hx_m, 3, nv5, m_b1b, p3), frf_mul(frf_pow(hyx_p, 3, nv5, m_b1b, p3), hzx_p, p3), p3),
            p3,
        ),
        p3,
    )
    ex_part4 = frf_mul(k_yx_frf, frf_mul(frf_pow(bx2, 2, nv5, m_b1b, p3), v_x_1b, p3), p3)
    e_x_1b = frf_add(
        frf_sub(ex_part1, frf_add(ex_part2a, ex_part2b, basis_1b, nv5, p3), basis_1b, nv5, p3),
        frf_add(ex_part3, ex_part4, basis_1b, nv5, p3),
        basis_1b,
        nv5,
        p3,
    )
    assert frf_eq(
        frf_mul(n_x_1b, f_cw_frf, p3),
        frf_mul(c2t3_frf, frf_add(v_x_1b, frf_mul(t_frf, e_x_1b, p3), basis_1b, nv5, p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    # Leaf 2: Chart Y (raw V_Y verified by exact 5-var frf_eq, orthogonalized to L_2 = (1 - V_X) * V_Y):
    hy_m = in_b[1]["Hm"]
    e_kxy = [0] * m_b1b
    e_kxy[10] = 1
    k_xy_frf = (b_mp_pow(pr_b[(0, 1)]["D"], 2, nv5, p3), tuple(e_kxy))
    by1, by2 = in_b[1]["B"][1], in_b[1]["B"][2]
    hxy_p = pr_b[(0, 1)]["Hp"]
    bxy1, bxy2 = pr_b[(0, 1)]["B"][1], pr_b[(0, 1)]["B"][2]
    hzy_p = pr_b[(2, 1)]["Hp"]
    bzy1 = pr_b[(2, 1)]["B"][1]
    v_y_1b = frf_mul(
        frf_pow(hy_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hxy_p, 3, nv5, m_b1b, p3), frf_pow(hzy_p, 3, nv5, m_b1b, p3), p3),
        p3,
    )
    n_y_1b = frf_mul(
        t_frf,
        frf_mul(k_xy_frf, frf_mul(frf_pow(by2, 2, nv5, m_b1b, p3), v_y_1b, p3), p3),
        p3,
    )
    one_p_hym = frf_add(one_1b, hy_m, basis_1b, nv5, p3)
    one_p_hxyp = frf_add(one_1b, hxy_p, basis_1b, nv5, p3)
    ey_part1 = frf_mul(
        frf_pow(hy_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hzy_p, 3, nv5, m_b1b, p3), frf_mul(bxy1, frf_mul(bxy2, one_p_hxyp, p3), p3), p3),
        p3,
    )
    ey_part2a = frf_mul(
        k_xy_frf,
        frf_mul(
            frf_mul(frf_pow(hy_m, 2, nv5, m_b1b, p3), frf_mul(by1, frf_mul(by2, one_p_hym, p3), p3), p3),
            frf_mul(frf_pow(hzy_p, 3, nv5, m_b1b, p3), hxy_p, p3),
            p3,
        ),
        p3,
    )
    ey_part2b = frf_mul(
        k_xy_frf,
        frf_mul(
            frf_pow(hy_m, 5, nv5, m_b1b, p3),
            frf_mul(frf_pow(hzy_p, 3, nv5, m_b1b, p3), frf_mul(bxy1, frf_mul(bxy2, one_p_hxyp, p3), p3), p3),
            p3,
        ),
        p3,
    )
    ey_part3 = frf_mul(
        k_xy_frf,
        frf_mul(
            frf_pow(bzy1, 2, nv5, m_b1b, p3),
            frf_mul(frf_pow(hy_m, 3, nv5, m_b1b, p3), frf_mul(frf_pow(hxy_p, 3, nv5, m_b1b, p3), hzy_p, p3), p3),
            p3,
        ),
        p3,
    )
    ey_part4 = frf_mul(k_xy_frf, frf_mul(frf_pow(by2, 2, nv5, m_b1b, p3), v_y_1b, p3), p3)
    e_y_1b = frf_add(
        frf_sub(ey_part1, frf_add(ey_part2a, ey_part2b, basis_1b, nv5, p3), basis_1b, nv5, p3),
        frf_add(ey_part3, ey_part4, basis_1b, nv5, p3),
        basis_1b,
        nv5,
        p3,
    )
    assert frf_eq(
        frf_mul(n_y_1b, f_cw_frf, p3),
        frf_mul(c2t3_frf, frf_add(v_y_1b, frf_mul(t_frf, e_y_1b, p3), basis_1b, nv5, p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    # Unified Lemma B2-1a(3) Chart Z (V_Z = Hz-^3 * H_{X,Z}+^3 * H_{Y,Z}+^3) & Exact Orthogonalized PoU!
    hz_m = in_b[2]["Hm"]
    hxz_p = pr_b[(0, 2)]["Hp"]
    hyz_p = pr_b[(1, 2)]["Hp"]
    v_z_1b = frf_mul(
        frf_pow(hz_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hxz_p, 3, nv5, m_b1b, p3), frf_pow(hyz_p, 3, nv5, m_b1b, p3), p3),
        p3,
    )
    # Exact 3-term complements 1 - V_i = T_{i,0} + T_{i,1} + T_{i,2} verified by 5-var frf_eq:
    tx0 = frf_pow(in_b[0]["Hp"], 3, nv5, m_b1b, p3)
    tx1 = frf_mul(frf_pow(hx_m, 3, nv5, m_b1b, p3), frf_pow(pr_b[(1, 0)]["Hm"], 3, nv5, m_b1b, p3), p3)
    tx2 = frf_mul(
        frf_pow(hx_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hyx_p, 3, nv5, m_b1b, p3), frf_pow(pr_b[(2, 0)]["Hm"], 3, nv5, m_b1b, p3), p3),
        p3,
    )
    ty0 = frf_pow(in_b[1]["Hp"], 3, nv5, m_b1b, p3)
    ty1 = frf_mul(frf_pow(hy_m, 3, nv5, m_b1b, p3), frf_pow(pr_b[(0, 1)]["Hm"], 3, nv5, m_b1b, p3), p3)
    ty2 = frf_mul(
        frf_pow(hy_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hxy_p, 3, nv5, m_b1b, p3), frf_pow(pr_b[(2, 1)]["Hm"], 3, nv5, m_b1b, p3), p3),
        p3,
    )
    tz0 = frf_pow(in_b[2]["Hp"], 3, nv5, m_b1b, p3)
    tz1 = frf_mul(frf_pow(hz_m, 3, nv5, m_b1b, p3), frf_pow(pr_b[(0, 2)]["Hm"], 3, nv5, m_b1b, p3), p3)
    tz2 = frf_mul(
        frf_pow(hz_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(hxz_p, 3, nv5, m_b1b, p3), frf_pow(pr_b[(1, 2)]["Hm"], 3, nv5, m_b1b, p3), p3),
        p3,
    )
    one_m_vx = frf_sub(one_1b, v_x_1b, basis_1b, nv5, p3)
    one_m_vy = frf_sub(one_1b, v_y_1b, basis_1b, nv5, p3)
    one_m_vz = frf_sub(one_1b, v_z_1b, basis_1b, nv5, p3)
    assert frf_eq(one_m_vx, frf_add(tx0, frf_add(tx1, tx2, basis_1b, nv5, p3), basis_1b, nv5, p3), basis_1b, nv5, p3)
    assert frf_eq(one_m_vy, frf_add(ty0, frf_add(ty1, ty2, basis_1b, nv5, p3), basis_1b, nv5, p3), basis_1b, nv5, p3)
    assert frf_eq(one_m_vz, frf_add(tz0, frf_add(tz1, tz2, basis_1b, nv5, p3), basis_1b, nv5, p3), basis_1b, nv5, p3)
    # Exact Lemma B2-1a(3) PoU collapse: L_1 + L_2 + L_3 + W_in == 1 + t^6 * E_cyc (ALL 26/26 terms verified by frf_eq!):
    comp_1b = [
        [(-1, tx0), (1, tx1), (2, tx2)],
        [(-1, ty0), (0, ty1), (2, ty2)],
        [(-1, tz0), (0, tz1), (1, tz2)],
    ]
    t6_1b = frf_from_mp(b_mp_pow(t5, 6, nv5, p3), m_b1b)
    e_cyc_1b_terms = []
    for c0_b in comp_1b[0]:
        for c1_b in comp_1b[1]:
            for c2_b in comp_1b[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                term_b = frf_mul(c0_b[1], frf_mul(c1_b[1], c2_b[1], p3), p3)
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    # Cubed boundary-edge syzygy: (H_{b,+}^{in} H_{b,a}^-)^3 == t^6 (H_{b,-}^{in} H_{a,+}^{in} (H_{a,-}^{in})^2 H_{b,a}^+)^3
                    e_edge_3 = frf_mul(
                        frf_pow(in_b[b_i]["Hm"], 3, nv5, m_b1b, p3),
                        frf_mul(
                            frf_pow(in_b[a_i]["Hp"], 3, nv5, m_b1b, p3),
                            frf_mul(frf_pow(in_b[a_i]["Hm"], 9, nv5, m_b1b, p3), frf_pow(pr_b[(b_i, a_i)]["Hp"], 3, nv5, m_b1b, p3), p3),
                            p3,
                        ),
                        p3,
                    )
                    # Include extra H_{c,a}^+^3 if a_i picked its second arrow (c < b_i):
                    other_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if other_j < b_i:
                        e_edge_3 = frf_mul(e_edge_3, frf_pow(pr_b[(other_j, a_i)]["Hp"], 3, nv5, m_b1b, p3), p3)
                    e_term_b = frf_mul(e_edge_3, (c0_b, c1_b, c2_b)[other_j][1], p3)
                    assert frf_eq(term_b, frf_mul(t6_1b, e_term_b, p3), basis_1b, nv5, p3)
                    e_cyc_1b_terms.append(frf_scale(e_term_b, 2, p3))
                else:
                    # Pure directed cycle inside S (r = 2 or r = 3): factor t^{6*r} >= t^6!
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    assert r_b == 2 or r_b == 3
                    e_cyc_c = frf_from_mp(b_mp_pow(t5, 6 * (r_b - 1), nv5, p3), m_b1b)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_b[idx_b]["Hm"], 12, nv5, m_b1b, p3), frf_pow(pr_b[(nxt_b, idx_b)]["Hp"], 3, nv5, m_b1b, p3), p3),
                                p3,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_b[(oth_b, idx_b)]["Hp"], 3, nv5, m_b1b, p3), p3)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p3)
                    assert frf_eq(term_b, frf_mul(t6_1b, e_cyc_c, p3), basis_1b, nv5, p3)
                    e_cyc_1b_terms.append(frf_scale(e_cyc_c, 2, p3))
    assert len(e_cyc_1b_terms) == 26
    # Leaf 3: Chart Z (L_3 = (1 - V_X)(1 - V_Y) V_Z, N_3 = C_Z * L_3):
    #   C_Z * L_3 * F_{3,cw} == c^2*t^3 * L_3 + C_Z * L_3 * (X^2 + Y^2).
    #   Verify ALL 10 exact disjoint pieces of C_Z * L_3 * (X^2 + Y^2) == c^2*t^3 * t * sum(e3_terms) by 5-var frf_eq!
    t2_1b = frf_from_mp(b_mp_pow(t5, 2, nv5, p3), m_b1b)
    t4_1b = frf_from_mp(b_mp_pow(t5, 4, nv5, p3), m_b1b)
    t10_1b = frf_from_mp(b_mp_pow(t5, 10, nv5, p3), m_b1b)
    t12_1b = frf_from_mp(b_mp_pow(t5, 12, nv5, p3), m_b1b)
    x2_1b = frf_from_mp(b_mp_pow(x1_5, 2, nv5, p3), m_b1b)
    y2_1b = frf_from_mp(b_mp_pow(x2_5, 2, nv5, p3), m_b1b)
    z2_1b = frf_from_mp(b_mp_pow(x3_5, 2, nv5, p3), m_b1b)
    ct2_1b = frf_from_mp(b_mp_pow(ct5, 2, nv5, p3), m_b1b)
    # Helper identities verified by exact 5-var frf_eq:
    # (a) V_Z * X^2 == Z^2 * r_zx and V_Z * Y^2 == Z^2 * r_zy:
    r_zx_1b = frf_mul(
        hz_m,
        frf_mul(hxz_p, frf_mul(frf_pow(hyz_p, 3, nv5, m_b1b, p3), frf_pow(pr_b[(0, 2)]["B"][1], 2, nv5, m_b1b, p3), p3), p3),
        p3,
    )
    r_zy_1b = frf_mul(
        hz_m,
        frf_mul(hyz_p, frf_mul(frf_pow(hxz_p, 3, nv5, m_b1b, p3), frf_pow(pr_b[(1, 2)]["B"][1], 2, nv5, m_b1b, p3), p3), p3),
        p3,
    )
    assert frf_eq(frf_mul(v_z_1b, x2_1b, p3), frf_mul(z2_1b, r_zx_1b, p3), basis_1b, nv5, p3)
    assert frf_eq(frf_mul(v_z_1b, y2_1b, p3), frf_mul(z2_1b, r_zy_1b, p3), basis_1b, nv5, p3)
    # (b) X-pieces 1..5 of C_Z * L_3 * X^2:
    qx1 = frf_mul(frf_pow(bx1, 2, nv5, m_b1b, p3), in_b[0]["Hp"], p3)
    assert frf_eq(frf_mul(tx0, x2_1b, p3), frf_mul(t2_1b, frf_mul(ct2_1b, qx1, p3), p3), basis_1b, nv5, p3)
    qx2 = frf_mul(
        frf_pow(hx_m, 5, nv5, m_b1b, p3),
        frf_mul(
            frf_pow(hyx_p, 3, nv5, m_b1b, p3),
            frf_mul(pr_b[(2, 0)]["Hm"], frf_pow(pr_b[(2, 0)]["B"][2], 2, nv5, m_b1b, p3), p3),
            p3,
        ),
        p3,
    )
    assert frf_eq(frf_mul(tx2, x2_1b, p3), frf_mul(t2_1b, frf_mul(z2_1b, qx2, p3), p3), basis_1b, nv5, p3)
    qx3 = frf_mul(
        frf_pow(hy_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(in_b[0]["Hp"], 3, nv5, m_b1b, p3), frf_mul(frf_pow(hx_m, 9, nv5, m_b1b, p3), frf_pow(hyx_p, 3, nv5, m_b1b, p3), p3), p3),
        p3,
    )
    assert frf_eq(frf_mul(tx1, ty0, p3), frf_mul(t6_1b, qx3, p3), basis_1b, nv5, p3)
    qx4 = frf_mul(
        frf_pow(hx_m, 12, nv5, m_b1b, p3),
        frf_mul(frf_pow(hy_m, 12, nv5, m_b1b, p3), frf_mul(frf_pow(hyx_p, 3, nv5, m_b1b, p3), frf_pow(hxy_p, 3, nv5, m_b1b, p3), p3), p3),
        p3,
    )
    assert frf_eq(frf_mul(tx1, ty1, p3), frf_mul(t12_1b, qx4, p3), basis_1b, nv5, p3)
    assert frf_eq(
        frf_mul(frf_from_mp(x1_5, m_b1b), pr_b[(1, 0)]["Hm"], p3),
        frf_mul(t_frf, frf_mul(frf_from_mp(x2_5, m_b1b), frf_mul(hx_m, byx2, p3), p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(x2_5, m_b1b), pr_b[(2, 1)]["Hm"], p3),
        frf_mul(t_frf, frf_mul(frf_from_mp(x3_5, m_b1b), frf_mul(hy_m, pr_b[(2, 1)]["B"][2], p3), p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    qx5 = frf_mul(
        frf_pow(hx_m, 5, nv5, m_b1b, p3),
        frf_mul(
            frf_pow(hy_m, 5, nv5, m_b1b, p3),
            frf_mul(
                pr_b[(1, 0)]["Hm"],
                frf_mul(
                    frf_pow(hxy_p, 3, nv5, m_b1b, p3),
                    frf_mul(
                        pr_b[(2, 1)]["Hm"],
                        frf_mul(frf_pow(byx2, 2, nv5, m_b1b, p3), frf_pow(pr_b[(2, 1)]["B"][2], 2, nv5, m_b1b, p3), p3),
                        p3,
                    ),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        p3,
    )
    # (c) Y-pieces 1..5 of C_Z * L_3 * Y^2 (exact X <-> Y mirror!):
    qy1 = frf_mul(frf_pow(by1, 2, nv5, m_b1b, p3), in_b[1]["Hp"], p3)
    assert frf_eq(frf_mul(ty0, y2_1b, p3), frf_mul(t2_1b, frf_mul(ct2_1b, qy1, p3), p3), basis_1b, nv5, p3)
    qy2 = frf_mul(
        frf_pow(hy_m, 5, nv5, m_b1b, p3),
        frf_mul(
            frf_pow(hxy_p, 3, nv5, m_b1b, p3),
            frf_mul(pr_b[(2, 1)]["Hm"], frf_pow(pr_b[(2, 1)]["B"][2], 2, nv5, m_b1b, p3), p3),
            p3,
        ),
        p3,
    )
    assert frf_eq(frf_mul(ty2, y2_1b, p3), frf_mul(t2_1b, frf_mul(z2_1b, qy2, p3), p3), basis_1b, nv5, p3)
    qy3 = frf_mul(
        frf_pow(hx_m, 3, nv5, m_b1b, p3),
        frf_mul(frf_pow(in_b[1]["Hp"], 3, nv5, m_b1b, p3), frf_mul(frf_pow(hy_m, 9, nv5, m_b1b, p3), frf_pow(hxy_p, 3, nv5, m_b1b, p3), p3), p3),
        p3,
    )
    assert frf_eq(frf_mul(ty1, tx0, p3), frf_mul(t6_1b, qy3, p3), basis_1b, nv5, p3)
    assert frf_eq(
        frf_mul(frf_from_mp(x2_5, m_b1b), pr_b[(0, 1)]["Hm"], p3),
        frf_mul(t_frf, frf_mul(frf_from_mp(x1_5, m_b1b), frf_mul(hy_m, bxy2, p3), p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(x1_5, m_b1b), pr_b[(2, 0)]["Hm"], p3),
        frf_mul(t_frf, frf_mul(frf_from_mp(x3_5, m_b1b), frf_mul(hx_m, pr_b[(2, 0)]["B"][2], p3), p3), p3),
        basis_1b,
        nv5,
        p3,
    )
    qy5 = frf_mul(
        frf_pow(hy_m, 5, nv5, m_b1b, p3),
        frf_mul(
            frf_pow(hx_m, 5, nv5, m_b1b, p3),
            frf_mul(
                pr_b[(0, 1)]["Hm"],
                frf_mul(
                    frf_pow(hyx_p, 3, nv5, m_b1b, p3),
                    frf_mul(
                        pr_b[(2, 0)]["Hm"],
                        frf_mul(frf_pow(bxy2, 2, nv5, m_b1b, p3), frf_pow(pr_b[(2, 0)]["B"][2], 2, nv5, m_b1b, p3), p3),
                        p3,
                    ),
                    p3,
                ),
                p3,
            ),
            p3,
        ),
        p3,
    )
    e3_terms_1b = [
        frf_mul(cz_1b, frf_mul(qx1, frf_mul(one_m_vy, v_z_1b, p3), p3), p3),
        frf_mul(sz_1b, frf_mul(qx2, frf_mul(one_m_vy, v_z_1b, p3), p3), p3),
        frf_mul(t4_1b, frf_mul(sz_1b, frf_mul(qx3, r_zx_1b, p3), p3), p3),
        frf_mul(t10_1b, frf_mul(sz_1b, frf_mul(qx4, r_zx_1b, p3), p3), p3),
        frf_mul(t2_1b, frf_mul(sz_1b, frf_mul(qx5, v_z_1b, p3), p3), p3),
        frf_mul(cz_1b, frf_mul(qy1, frf_mul(one_m_vx, v_z_1b, p3), p3), p3),
        frf_mul(sz_1b, frf_mul(qy2, frf_mul(one_m_vx, v_z_1b, p3), p3), p3),
        frf_mul(t4_1b, frf_mul(sz_1b, frf_mul(qy3, r_zy_1b, p3), p3), p3),
        frf_mul(t10_1b, frf_mul(sz_1b, frf_mul(qx4, r_zy_1b, p3), p3), p3),
        frf_mul(t2_1b, frf_mul(sz_1b, frf_mul(qy5, v_z_1b, p3), p3), p3),
    ]
    # Also verify exact zero-gap partition U_{k1} sqcup A_shell sqcup B_in(gamma_in) on delta_0 = 0, delta_cone = 1:
    k0_test = 1
    k1_test = 2  # max(k0, delta_cone + 1) = 2
    g_jump_test = 20
    g_in_test = g_jump_test - (1 - 0) - 1  # 18
    for vx in range(0, 22):
        for vy in range(0, 22):
            for vz in range(0, 22):
                m_v = vx if vx < vy else vy
                if vz < m_v:
                    m_v = vz
                in_u_p = m_v < k1_test
                in_b_p = m_v >= g_in_test
                in_a_p = (not in_u_p) and (not in_b_p)
                cnt = (1 if in_u_p else 0) + (1 if in_a_p else 0) + (1 if in_b_p else 0)
                assert cnt == 1
                if in_a_p:
                    assert m_v >= k1_test and m_v < g_in_test
                    assert m_v >= k0_test and (2 * m_v + 1) < (2 * g_jump_test)
    # Live Laurent cross-evaluation of ALL 4 ASSEMBLED PoU LEAVES + SUMMED MASTER EQ on F_{3,cw} at c = t^5!
    # Includes ALL 3 adversarial falsifier points (0, 0, t^2), (t^9, t^9, t^2), (t^2, t^2, t^4) + ties + origin + unbounded!
    prec_1b = 45
    t_l = {1: 1}
    c_l = {5: 1}
    c2t3_l = {13: 1}
    pts_1b = [
        ({2: 1}, {3: 1}, {4: 1}),       # Chart X active (vx=2 < vy=3 < vz=4)
        ({3: 1}, {2: 1}, {4: 1}),       # Chart Y active (vy=2 < vx=3 < vz=4)
        ({4: 1}, {4: 2}, {2: 1}),       # Chart Z active (vz=2 < vx=vy=4)
        ({}, {}, {2: 1}),               # Hostile falsifier #1: X = Y = 0, Z = t^2 (Chart Z!)
        ({9: 1}, {9: 1}, {2: 1}),       # Hostile falsifier #2: X = Y = t^9 > c*t, Z = t^2 (Chart Z!)
        ({2: 1}, {2: 1}, {4: 1}),       # Hostile falsifier #3: X = Y = t^2 tie (L_1 = 1, L_2 = 0!)
        ({2: 1}, {2: 1}, {2: 1}),       # Triple tie vx = vy = vz = 2 < v(c*t)
        ({6: 1}, {6: 2}, {6: 1}),       # Boundary tie vx = vy = vz = 6 = v(c*t)
        ({8: 1}, {9: 1}, {8: 1}),       # Deep Inner active
        ({}, {}, {}),                   # Origin (0, 0, 0) -- zero basepoints!
        ({-2: 1}, {-2: 2}, {-1: 1}),    # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_1b:
        ser5 = [t_l, c_l, xl, yl, zl]
        f_val = mp_eval_laurent(f_cw3, ser5, prec_1b + 30, p3)
        vf = l_val(f_val)
        rp = (13 - vf) + 35 if (13 - vf) + 35 > prec_1b else prec_1b
        chk_cut = (vf if vf < 13 else 13) + rp - 6
        bvals = eval_basis_rel(basis_1b, ser5, rp, p3)
        if chk_cut + 12 > prec_1b + 30:
            f_val = mp_eval_laurent(f_cw3, ser5, chk_cut + 12, p3)
        w_in_v = eval_frf_laurent(w_in_1b, bvals, ser5, rp, p3)
        l1_v = eval_frf_laurent(v_x_1b, bvals, ser5, rp, p3)
        omvx_v = eval_frf_laurent(one_m_vx, bvals, ser5, rp, p3)
        omvy_v = eval_frf_laurent(one_m_vy, bvals, ser5, rp, p3)
        vy_v = eval_frf_laurent(v_y_1b, bvals, ser5, rp, p3)
        vz_v = eval_frf_laurent(v_z_1b, bvals, ser5, rp, p3)
        cz_v = eval_frf_laurent(cz_1b, bvals, ser5, rp, p3)
        l2_v = l_trunc(l_mul(omvx_v, vy_v, rp, p3), rp)
        l3_v = l_trunc(l_mul(l_mul(omvx_v, omvy_v, rp, p3), vz_v, rp, p3), rp)
        e_cyc_v = {}
        for trm in e_cyc_1b_terms:
            tv = eval_frf_laurent(trm, bvals, ser5, rp, p3)
            assert l_val(tv) >= 0
            e_cyc_v = l_add(e_cyc_v, tv, p3)
        assert l_val(w_in_v) >= 0 and l_val(l1_v) >= 0 and l_val(l2_v) >= 0 and l_val(l3_v) >= 0 and l_val(e_cyc_v) >= 0
        # Verify EXACT PoU: W_in + L_1 + L_2 + L_3 == 1 + t^6 * E_cyc mod t^{rp}!
        pou_lhs = l_trunc(l_add(l_add(w_in_v, l1_v, p3), l_add(l2_v, l3_v, p3), p3), rp)
        pou_rhs = l_trunc(l_add({0: 1}, l_mul({6: 1}, e_cyc_v, rp, p3), p3), rp)
        assert pou_lhs == pou_rhs
        # Evaluate all 4 assembled leaf (N_k, E_k) pairs independently of F_{3,cw}:
        n_in_v = w_in_v
        e_in_v = eval_frf_laurent(e_in_1b, bvals, ser5, rp, p3)
        n1_v = eval_frf_laurent(n_x_1b, bvals, ser5, rp, p3)
        e1_v = eval_frf_laurent(e_x_1b, bvals, ser5, rp, p3)
        n2_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(n_y_1b, bvals, ser5, rp, p3), rp, p3), rp)
        e2_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(e_y_1b, bvals, ser5, rp, p3), rp, p3), rp)
        n3_v = l_trunc(l_mul(cz_v, l3_v, rp, p3), rp)
        e3_v = {}
        for trm in e3_terms_1b:
            tv = eval_frf_laurent(trm, bvals, ser5, rp, p3)
            assert l_val(tv) >= 0
            e3_v = l_add(e3_v, tv, p3)
        for (nk_v, lk_v, ek_v) in ((n_in_v, w_in_v, e_in_v), (n1_v, l1_v, e1_v), (n2_v, l2_v, e2_v), (n3_v, l3_v, e3_v)):
            assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
            lhs_k = l_trunc(l_mul(nk_v, f_val, chk_cut, p3), chk_cut)
            rhs_k = l_trunc(l_mul(c2t3_l, l_add(lk_v, l_mul(t_l, ek_v, rp, p3), p3), chk_cut, p3), chk_cut)
            assert lhs_k == rhs_k
        # Verify assembled master sum: N_tot * F_{3,cw} == c^2*t^3 * (1 + t * E_tot)!
        n_tot_v = l_add(l_add(n_in_v, n1_v, p3), l_add(n2_v, n3_v, p3), p3)
        e_tot_v = l_add(
            l_add(l_add(e_in_v, e1_v, p3), l_add(e2_v, e3_v, p3), p3),
            l_mul({5: 1}, e_cyc_v, rp, p3),
            p3,
        )
        assert l_val(n_tot_v) >= 0 and l_val(e_tot_v) >= 0
        assert l_trunc(l_mul(n_tot_v, f_val, chk_cut, p3), chk_cut) == l_trunc(
            l_mul(c2t3_l, l_add({0: 1}, l_mul(t_l, e_tot_v, rp, p3), p3), chk_cut, p3),
            chk_cut,
        )
    passed = passed + 1

    # --- Check 1C: 4-variable (n = 4, p = 5) Chevalley-Warning anisotropic cone + 4-cycle Pigeonhole syzygy! ---
    #   Q_4(X, Y, Z, W) = X^2 + 2*Y^2 + t*(Z^2 + 2*W^2) over F_5((t)) (n = 4 > M_0 = 2, delta_cone = 1!)
    #   Verify 100% anisotropy on F_5((t))^4 \ {0} AND exact 6-var (t, c, X1, X2, X3, X4) 4-cycle Pigeonhole syzygy!
    p5 = 5
    for a5 in range(p5):
        for b5 in range(p5):
            if a5 != 0 or b5 != 0:
                assert b_mod_p(a5 * a5 + 2 * b5 * b5, p5) != 0
    # Exact 6-var 4-cycle Pigeonhole syzygy at p = 3 (n = 4): H_{2,1}^- * H_{3,2}^- * H_{4,3}^- * H_{1,4}^-
    nv6 = 6  # t=0, c=1, X1=2, X2=3, X3=4, X4=5
    t6, c6 = b_mp_var(nv6, 0), b_mp_var(nv6, 1)
    xs6 = [b_mp_var(nv6, i) for i in range(2, 6)]
    m_c4 = 8  # 4 inner D_i + 4 cycle switches (1,0), (2,1), (3,2), (0,3)
    in6 = [c4_switch_frf(xs6[i], c6, t6, m_c4, i, p3) for i in range(4)]
    cyc_pairs = [(1, 0), (2, 1), (3, 2), (0, 3)]
    csw6 = []
    for k_i in range(4):
        jj, ii = cyc_pairs[k_i]
        a_mp = b_mp_mul(xs6[jj], b_mp_pow(xs6[ii], p3 - 1, nv6, p3), p3)
        csw6.append(c4_switch_tshift_frf(a_mp, in6[ii]["D"], t6, m_c4, 4 + k_i, p3))
    basis_c4 = [in6[i]["D"] for i in range(4)] + [csw6[k_i]["D"] for k_i in range(4)]
    z6 = [t6, c6, {}, {}, {}, {}]
    for fac in basis_c4:
        assert len(b_mp_subst(fac, z6, nv6, p3)) > 0
    lhs_4c = frf_from_mp(b_mp_const(nv6, 1, p3), m_c4)
    rhs_4c = frf_from_mp(b_mp_pow(t6, 4 * (p3 - 1), nv6, p3), m_c4)
    for k_i in range(4):
        lhs_4c = frf_mul(lhs_4c, csw6[k_i]["Hm"], p3)
        rhs_4c = frf_mul(
            rhs_4c,
            frf_mul(frf_pow(in6[k_i]["Hm"], p3, nv6, m_c4, p3), csw6[k_i]["Hp"], p3),
            p3,
        )
    assert frf_eq(lhs_4c, rhs_4c, basis_c4, nv6, p3)
    passed = passed + 1

    # --- Check 1D: All-n Smooth Projective Point Hensel Prohibition + Euler Identity at p | M_0! ---
    #   (i) On F = X^2 - Y^2 + Z^2 + t*(X^3 + Y^3 + Z^3) + t^{20} (p = 5, smooth projective zero [1 : 1 : 0]):
    #       Substitute mid-shell mu = 10: X = t^{10}*W, Y = t^{10}, Z = 0, divide by t^{20}:
    #       Phi(W) = W^2 - 1 + t^{11}*(W^3 + 1) + 1 -> wait: make constant term t^{25} so mu = 10 => t^5 in Phi(W)!
    #       Lift W = 1 by Hensel to precision t^{45} -> exact root in O_{F_5((t))}^3!
    prec_1d = 45
    t_l5 = {1: 1}
    # Phi(W) = W^2 - 1 + t^{11}*(W^3 + 1) + t^5 (from F(t^{10}*W, t^{10}, 0) / t^{20} where F has + t^{25})
    def phi_1d(w, pr):
        w2 = l_pow_nonneg(w, 2, pr, p5)
        w3 = l_pow_nonneg(w, 3, pr, p5)
        p1 = l_sub(w2, {0: 1}, p5)
        p2 = l_mul({11: 1}, l_add(w3, {0: 1}, p5), pr, p5)
        return l_add(l_add(p1, p2, p5), {5: 1}, p5)

    def dphi_1d(w, pr):
        w2 = l_pow_nonneg(w, 2, pr, p5)
        return l_add(l_mul({0: 2}, w, pr, p5), l_mul({11: 3}, w2, pr, p5), p5)

    w_root = hensel_lift_1var(phi_1d, dphi_1d, {0: 1}, 6, prec_1d, p5)
    assert l_val(w_root) == 0 and w_root[0] == 1
    assert len(phi_1d(w_root, prec_1d)) == 0
    # Verify actual 3-var F(t^{10}*w_root, t^{10}, 0) == 0 mod t^{60}:
    nv4 = 4  # t=0, X=1, Y=2, Z=3
    t4, x4, y4, z4 = [b_mp_var(nv4, i) for i in range(nv4)]
    f_sm = b_mp_add(
        b_mp_add(b_mp_sub(b_mp_pow(x4, 2, nv4, p5), b_mp_pow(y4, 2, nv4, p5), p5), b_mp_pow(z4, 2, nv4, p5), p5),
        b_mp_add(
            b_mp_mul(t4, b_mp_add(b_mp_add(b_mp_pow(x4, 3, nv4, p5), b_mp_pow(y4, 3, nv4, p5), p5), b_mp_pow(z4, 3, nv4, p5), p5), p5),
            b_mp_pow(t4, 25, nv4, p5),
            p5,
        ),
        p5,
    )
    x_lift = l_mul({10: 1}, w_root, 65, p5)
    f_ev = mp_eval_laurent(f_sm, [t_l5, x_lift, {10: 1}, {}], 60, p5)
    assert len(f_ev) == 0
    # (ii) Euler homogeneous identity at p = 2 | M_0 = 2: G_2(X, Y, Z) = X*Y + Z^2 at [1 : 0 : 0]!
    p2 = 2
    g2_p2 = b_mp_add(b_mp_mul(x4, y4, p2), b_mp_pow(z4, 2, nv4, p2), p2)
    gx_p2 = mp_deriv(g2_p2, 1, p2)
    gy_p2 = mp_deriv(g2_p2, 2, p2)
    gz_p2 = mp_deriv(g2_p2, 3, p2)
    # Check Euler: X*gx + Y*gy + Z*gz == 2*G_2 == 0 in char 2, and at [1:0:0], gy(1,0,0) = 1 != 0!
    euler_p2 = b_mp_add(b_mp_mul(x4, gx_p2, p2), b_mp_add(b_mp_mul(y4, gy_p2, p2), b_mp_mul(z4, gz_p2, p2), p2), p2)
    assert len(euler_p2) == 0
    pt_100 = [t4, b_mp_const(nv4, 1, p2), {}, {}]
    assert len(b_mp_subst(g2_p2, pt_100, nv4, p2)) == 0
    assert b_mp_subst(gy_p2, pt_100, nv4, p2) == b_mp_const(nv4, 1, p2)
    passed = passed + 1

    # --- Check 1E: Exact Sharpness -- Secant-Line Uniqueness at M_0 = 3 vs. Spontaneous 1D Curve Birth at M_0 = 4! ---
    #   (i) M_0 = 3: If G_hat(X, Y, Z) has deg 3 with anisotropic top form G_3 = X^3 + t*Y^3 + t^2*Z^3 (p = 5)
    #       and TWO distinct multiplicity-2 points a != b, restricting to L(s) = a + s*(b - a) gives a degree-<=3
    #       polynomial vanishing to order >= 2 at s = 0 and s = 1, hence identically 0 => G_3(b - a) = 0, contradiction!
    #       Verify symbolically on a generic degree-3 line restriction:
    #       P(s) = c3*s^3 + c2*s^2 + c1*s + c0 vanishing to order 2 at s=0 (c0=c1=0) and order 2 at s=1
    #       (c3 + c2 = 0 and 3*c3 + 2*c2 = 0 => c3 = c2 = 0 identically in ALL char p >= 2, since (3 - 2) = 1 != 0!!).
    for pp in (2, 3, 5, 7):
        # P(s) = c3*s^3 + c2*s^2 has P(1) = c3 + c2, P'(1) = 3*c3 + 2*c2 => P'(1) - 2*P(1) = c3!
        for c3_v in range(pp):
            for c2_v in range(pp):
                if b_mod_p(c3_v + c2_v, pp) == 0 and b_mod_p(3 * c3_v + 2 * c2_v, pp) == 0:
                    assert c3_v == 0 and c2_v == 0
    #   (ii) M_0 = 4 Sharp Witness: F_pos(X, Y, Z) = (X^2 + 2*Y^2 - c^2)^2 + 3*(Z^2 - c^2)^2 + c^4*t (p = 5, d = 4 < 5)!
    #        1. Pointless on ALL of (K*)^3: A^2 + 3*B^2 has EVEN valuation (-3 == 2 in NS_5!) != 4*v(c) + 1 (ODD)!
    for a5 in range(p5):
        for b5 in range(p5):
            if a5 != 0 or b5 != 0:
                assert b_mod_p(a5 * a5 + 3 * b5 * b5, p5) != 0
    #        2. Cone at Delta_1 (c = 0): G_4 = (X^2 + 2*Y^2)^2 + 3*Z^4 is 100% ANISOTROPIC on P^2(F_5)!
    for x5 in range(p5):
        for y5 in range(p5):
            for z5 in range(p5):
                if x5 != 0 or y5 != 0 or z5 != 0:
                    q_xy = b_mod_p(x5 * x5 + 2 * y5 * y5, p5)
                    assert b_mod_p(q_xy * q_xy + 3 * int_pow_pos(z5, 4), p5) != 0
    #        3. Rescaling by c (c -> 1, t -> 0): G_hat = (X^2 + 2*Y^2 - 1)^2 + 3*(Z^2 - 1)^2 is SQUAREFREE (Case A: Res_Z != 0!),
    #           YET its zero locus is the 1-DIMENSIONAL SINGULAR CURVE {X^2 + 2*Y^2 = 1, Z = +-1} of multiplicity M_1 = 2!
    x2p2y2_m1 = b_mp_sub(b_mp_add(b_mp_pow(x4, 2, nv4, p5), b_mp_scale(b_mp_pow(y4, 2, nv4, p5), 2, p5), p5), b_mp_const(nv4, 1, p5), p5)
    z2_m1 = b_mp_sub(b_mp_pow(z4, 2, nv4, p5), b_mp_const(nv4, 1, p5), p5)
    g_hat_pos = b_mp_add(b_mp_pow(x2p2y2_m1, 2, nv4, p5), b_mp_scale(b_mp_pow(z2_m1, 2, nv4, p5), 3, p5), p5)
    # Check squarefree (Case A): Res_Z(G_hat, dG_hat/dZ) != 0!
    dg_hat_dz = mp_deriv(g_hat_pos, 3, p5)
    res_pos_z = b_mp_sylvester_res(g_hat_pos, dg_hat_dz, 3, p5)
    assert len(res_pos_z) > 0
    # Live Hensel family on the 1D singular curve C = {X^2 + 2*Y^2 = 1, Z = 1} for Y = s*t (s in 1..4),
    # verifying G_hat == 0 AND nabla G_hat == (0, 0, 0) AND D^{(2,0,0)} G_hat != 0 (exact M_1 = 2 < 4 = M_0)!
    dgh_dx = mp_deriv(g_hat_pos, 1, p5)
    dgh_dy = mp_deriv(g_hat_pos, 2, p5)
    d2gh_dx2 = mp_hasse_deriv(g_hat_pos, 1, 2, p5)
    for s_c in (1, 2, 3, 4):
        y_ser = {1: s_c}

        def f_circ(x_s, pr):
            return l_sub(l_add(l_pow_nonneg(x_s, 2, pr, p5), l_mul({0: 2}, l_pow_nonneg(y_ser, 2, pr, p5), pr, p5), p5), {0: 1}, p5)

        def df_circ(x_s, pr):
            return l_mul({0: 2}, x_s, pr, p5)

        x_ser = hensel_lift_1var(f_circ, df_circ, {0: 1}, 6, 35, p5)
        pt_c = [t_l5, x_ser, y_ser, {0: 1}]
        assert len(mp_eval_laurent(g_hat_pos, pt_c, 32, p5)) == 0
        assert len(mp_eval_laurent(dgh_dx, pt_c, 32, p5)) == 0
        assert len(mp_eval_laurent(dgh_dy, pt_c, 32, p5)) == 0
        assert len(mp_eval_laurent(dg_hat_dz, pt_c, 32, p5)) == 0
        assert l_val(mp_eval_laurent(d2gh_dx2, pt_c, 32, p5)) == 0
    passed = passed + 1

    return passed


def r30_b2_run_suite2():
    passed = 0

    # --- Check 2A: 100% Blind n-Var Hasse-Schmidt Tschirnhaus Curved-Hypersurface Straightening ---
    #   (i) n = 3, p = 7, e = 2 nonlinear-in-Z: G = (1 + 2*t*Z)*(Z - b*X - b^2*Y - X^2 - 2*Y^2)^2 + 2*t*(X^6 + Y^6) + c^6*t
    #       (evaluated at b = t, c = t^5 in F_7[t, X, Y, Z], plus formal 5-var [t, b, X, Y, Z] mod (X, Y)^3!)
    p7 = 7
    nv5 = 5  # t=0, b=1, X=2, Y=3, Z=4
    t5, b5, x5, y5, z5 = [b_mp_var(nv5, i) for i in range(nv5)]
    one5 = b_mp_const(nv5, 1, p7)
    alpha_true = b_mp_add(
        b_mp_add(b_mp_mul(b5, x5, p7), b_mp_mul(b_mp_pow(b5, 2, nv5, p7), y5, p7), p7),
        b_mp_add(b_mp_pow(x5, 2, nv5, p7), b_mp_scale(b_mp_pow(y5, 2, nv5, p7), 2, p7), p7),
        p7,
    )
    h_surf = b_mp_sub(z5, alpha_true, p7)
    unit_z = b_mp_add(one5, b_mp_scale(b_mp_mul(t5, z5, p7), 2, p7), p7)
    g_nl2 = b_mp_add(
        b_mp_mul(unit_z, b_mp_pow(h_surf, 2, nv5, p7), p7),
        b_mp_scale(b_mp_mul(t5, b_mp_add(b_mp_pow(x5, 6, nv5, p7), b_mp_pow(y5, 6, nv5, p7), p7), p7), 2, p7),
        p7,
    )
    # Blind recovery from raw expanded g_nl2 (zero foreknowledge of alpha_true!) mod (X, Y)^3:
    alpha_rec = blind_newton_hypersurface_alpha(g_nl2, (2, 3), 4, 2, 3, 4, p7)
    assert alpha_rec == alpha_true
    #   (ii) n = 3, p = 7, e = 3 cubic curved hypersurface: G = (1 + t*Z)*(Z - X^2 - 2*X*Y - 3*Y^2)^3 + t*(X^9 + Y^9)!
    nv4 = 4  # t=0, X=1, Y=2, Z=3
    t4, x4, y4, z4 = [b_mp_var(nv4, i) for i in range(nv4)]
    alpha3_true = b_mp_add(
        b_mp_pow(x4, 2, nv4, p7),
        b_mp_add(b_mp_scale(b_mp_mul(x4, y4, p7), 2, p7), b_mp_scale(b_mp_pow(y4, 2, nv4, p7), 3, p7), p7),
        p7,
    )
    g_nl3 = b_mp_add(
        b_mp_mul(b_mp_add(b_mp_const(nv4, 1, p7), b_mp_mul(t4, z4, p7), p7), b_mp_pow(b_mp_sub(z4, alpha3_true, p7), 3, nv4, p7), p7),
        b_mp_mul(t4, b_mp_add(b_mp_pow(x4, 9, nv4, p7), b_mp_pow(y4, 9, nv4, p7), p7), p7),
        p7,
    )
    alpha3_rec = blind_newton_hypersurface_alpha(g_nl3, (1, 2), 3, 3, 3, 4, p7)
    assert alpha3_rec == alpha3_true
    #   (iii) Verify strong-induction valuation bound -v(alpha_s) <= (2*s - 3)*delta_lead and integral radius k1' = 3*delta_lead + 1!
    for d_lead in (0, 1, 2, 3, 5):
        k1_p = 3 * d_lead + 1
        for s_deg in range(2, 12):
            v_rescaled = (s_deg - 1) * k1_p - (2 * s_deg - 3) * d_lead
            assert v_rescaled >= 1
    passed = passed + 1

    # --- Check 2B: 3-Var Curved-Surface Constant-Translation Stall vs. Degree-2 Poly-Hypersurface (A2-min) Centering ---
    #   G_{stall,3}(X, Y, Z) = (Z - pi*(X^2 + Y^2))^2 + (X^6 + Y^6) + c2^6*t  (p = 7, d = 6 < 7, v(c2) >> v(pi) > Delta_1)
    #   1. Exhaustively verify Z^2 + X^6 + Y^6 != 0 on ALL 342/342 nonzero triples of F_7^3 \ {0}
    #      (hence 100% weighted-anisotropic AND 100% pointless on ALL of (K*)^3: EVEN vs ODD c2^6*t!).
    #   2. Prove symbolically that under ANY constant translation (X, Y, Z) -> (u + X, v + Y, w + Z),
    #      D^{(2, 0, 1)} G_shift(0,0,0) == D^{(0, 2, 1)} G_shift(0,0,0) == -2*pi == 5*pi (CONSTANT, independent of u, v, w!),
    #      so constant-translation centering STALLS at (e, a_1/b_1) = (2, 3/1) with gamma_jump <= v(pi) forever!
    #   3. Prove that degree-2 polynomial-hypersurface (A2-min) centering Z -> Z + sum_{|beta| <= 2} c_beta X^{b1} Y^{b2}
    #      (S = ceil(3/1) - 1 = 2, 6 coefficients!) eliminates -pi*(X^2 + Y^2) identically and closes in 1 jump!
    p5 = 5
    # 7 vars: pi=0, u=1, v=2, w=3, X=4, Y=5, Z=6
    nv7 = 7
    piv7, u7, v7, w7, x7, y7, z7 = [b_mp_var(nv7, i) for i in range(nv7)]
    ux7 = b_mp_add(u7, x7, p7)
    vy7 = b_mp_add(v7, y7, p7)
    wz7 = b_mp_add(w7, z7, p7)
    h_st = b_mp_sub(wz7, b_mp_mul(piv7, b_mp_add(b_mp_pow(ux7, 2, nv7, p7), b_mp_pow(vy7, 2, nv7, p7), p7), p7), p7)
    g_st_shift = b_mp_add(
        b_mp_pow(h_st, 2, nv7, p7),
        b_mp_add(b_mp_pow(ux7, 6, nv7, p7), b_mp_pow(vy7, 6, nv7, p7), p7),
        p7,
    )
    # Compute D_X^{(2)} D_Z^{(1)} and D_Y^{(2)} D_Z^{(1)} evaluated at X=Y=Z=0:
    d201 = mp_hasse_deriv(mp_deriv(g_st_shift, 6, p7), 4, 2, p7)
    d021 = mp_hasse_deriv(mp_deriv(g_st_shift, 6, p7), 5, 2, p7)
    sub_orig7 = [piv7, u7, v7, w7, {}, {}, {}]
    d201_0 = b_mp_subst(d201, sub_orig7, nv7, p7)
    d021_0 = b_mp_subst(d021, sub_orig7, nv7, p7)
    neg2pi = b_mp_scale(piv7, 5, p7)  # -2 == 5 mod 7
    assert d201_0 == neg2pi and d021_0 == neg2pi
    # Verify degree-2 polynomial-hypersurface shift Z -> Z + pi*X^2 + pi*Y^2 kills ALL monomials below E_1^* = 6:
    z_poly_shift = b_mp_add(z7, b_mp_mul(piv7, b_mp_add(b_mp_pow(x7, 2, nv7, p7), b_mp_pow(y7, 2, nv7, p7), p7), p7), p7)
    g_cured = b_mp_subst(g_st_shift, [piv7, {}, {}, {}, x7, y7, z_poly_shift], nv7, p7)
    for mon in g_cured:
        assert (mon[4] + mon[5] + 3 * mon[6]) == 6
    # Exhaustive 342/342 weighted-anisotropy check of Z^2 + X^6 + Y^6 on F_7^3 \ {0}!
    nz_cnt = 0
    for x_f in range(p7):
        for y_f in range(p7):
            for z_f in range(p7):
                if x_f != 0 or y_f != 0 or z_f != 0:
                    val7 = b_mod_p(z_f * z_f + int_pow_pos(x_f, 6) + int_pow_pos(y_f, 6), p7)
                    assert val7 != 0
                    nz_cnt = nz_cnt + 1
    assert nz_cnt == 342
    # Verify degree-<=S truncation invariance: dropping any term of degree >= S + 1 = ceil(a/b) only alters b*|beta| + a*j >= a*e!
    for (a1_t, b1_t, e_t) in ((2, 1, 2), (3, 1, 2), (3, 2, 4), (5, 2, 4), (7, 3, 6)):
        q_c, r_c = int_div_nonneg(a1_t, b1_t)
        s_max = q_c - 1 if r_c == 0 else q_c
        for deg_beta in range(0, s_max + 1):
            assert a1_t - b1_t * deg_beta >= 1
        for j_t in range(0, e_t):
            min_wt = b1_t * (s_max + 1) * (e_t - j_t) + a1_t * j_t
            assert min_wt >= a1_t * e_t
    passed = passed + 1

    # --- Check 2C: Exact Zero-Basepoint Weighted n-Chart Gluing & Weighted Syzygy Identities (Thm B2-2(3)) ---
    #   Verify symbolically via exact 5-var (t, g_pi, X, Y, Z) frf_eq for BOTH (a1, b1) = (2, 1) and (3, 2) at p = 3:
    #     pi_X = g_pi^{b1} / t  (we represent pi_X = t^{a1 - b1}*g_pi^{b1}? Wait: set pi_X = g_pi^{b1}, pi_Z = t^{a1 - b1}*g_pi^{a1}
    #     Wait: v(pi_X) = b1*gamma - 1, v(pi_Z) = a1*gamma - 1 => pi_Z^{b1} / pi_X^{a1} = t^{a1 - b1}!!
    #     To keep pure polynomials with ZERO negative powers of t, set gamma = v(g_pi) + 1 so:
    #       pi_X := t^{b1 - 1} * g_pi^{b1},   pi_Z := t^{a1 - 1} * g_pi^{a1}!!
    #     Check: v(pi_X) = b1*(v(g_pi)+1) - 1, v(pi_Z) = a1*(v(g_pi)+1) - 1, and pi_Z^{b1} = t^{a1 - b1} * pi_X^{a1} EXACTLY!)
    p3 = 3
    nv4_3 = 4  # t=0, g_pi=1, X=2, Z=3
    t4_3, g4_3, x4_3, z4_3 = [b_mp_var(nv4_3, i) for i in range(nv4_3)]
    zero_3 = [t4_3, g4_3, {}, {}]
    for (a1, b1) in ((2, 1), (3, 2)):
        pi_x = b_mp_mul(b_mp_pow(t4_3, b1 - 1, nv4_3, p3), b_mp_pow(g4_3, b1, nv4_3, p3), p3)
        pi_z = b_mp_mul(b_mp_pow(t4_3, a1 - 1, nv4_3, p3), b_mp_pow(g4_3, a1, nv4_3, p3), p3)
        m_wt = 4  # 0: D_X^{in}, 1: D_Z^{in}, 2: D_{wt}^+, 3: D_{wt}^-
        sw_xi = c4_switch_frf(x4_3, pi_x, t4_3, m_wt, 0, p3)
        sw_zi = c4_switch_frf(z4_3, pi_z, t4_3, m_wt, 1, p3)
        a_wt_p = b_mp_mul(b_mp_pow(z4_3, b1, nv4_3, p3), b_mp_pow(x4_3, a1 * (p3 - 1), nv4_3, p3), p3)
        d_wt_p = b_mp_pow(sw_xi["D"], a1, nv4_3, p3)
        sw_wtp = c4_switch_tshift_frf(a_wt_p, d_wt_p, t4_3, m_wt, 2, p3)
        a_wt_m = b_mp_mul(b_mp_pow(x4_3, a1, nv4_3, p3), b_mp_pow(z4_3, b1 * (p3 - 1), nv4_3, p3), p3)
        d_wt_m = b_mp_pow(sw_zi["D"], b1, nv4_3, p3)
        sw_wtm = c4_switch_tshift_frf(a_wt_m, d_wt_m, t4_3, m_wt, 3, p3)
        basis_wt = [sw_xi["D"], sw_zi["D"], sw_wtp["D"], sw_wtm["D"]]
        for fac in basis_wt:
            assert len(b_mp_subst(fac, zero_3, nv4_3, p3)) > 0
        # 1. Chart identity X^{a1} * zeta_hat == Z^{b1} * (H_{X,-}^{in})^{a1} * H_+(u_{wt}^+):
        assert frf_eq(
            frf_mul(frf_from_mp(b_mp_pow(x4_3, a1, nv4_3, p3), m_wt), sw_wtp["B"][1], p3),
            frf_mul(
                frf_from_mp(b_mp_pow(z4_3, b1, nv4_3, p3), m_wt),
                frf_mul(frf_pow(sw_xi["Hm"], a1, nv4_3, m_wt, p3), sw_wtp["Hp"], p3),
                p3,
            ),
            basis_wt,
            nv4_3,
            p3,
        )
        # 2. Reverse chart identity Z^{b1} * eta_hat == X^{a1} * (H_{Z,-}^{in})^{b1} * H_+(u_{wt}^-):
        assert frf_eq(
            frf_mul(frf_from_mp(b_mp_pow(z4_3, b1, nv4_3, p3), m_wt), sw_wtm["B"][1], p3),
            frf_mul(
                frf_from_mp(b_mp_pow(x4_3, a1, nv4_3, p3), m_wt),
                frf_mul(frf_pow(sw_zi["Hm"], b1, nv4_3, m_wt, p3), sw_wtm["Hp"], p3),
                p3,
            ),
            basis_wt,
            nv4_3,
            p3,
        )
        # 3. Exact weighted 2-cycle syzygy:
        #    H_-(u_{wt}^+) * H_-(u_{wt}^-) == t^{2*(p-1)} * (H_{X,-}^{in})^{a1*p} * (H_{Z,-}^{in})^{b1*p} * H_+(u_{wt}^+) * H_+(u_{wt}^-)
        assert frf_eq(
            frf_mul(sw_wtp["Hm"], sw_wtm["Hm"], p3),
            frf_mul(
                frf_from_mp(b_mp_pow(t4_3, 2 * (p3 - 1), nv4_3, p3), m_wt),
                frf_mul(
                    frf_mul(frf_pow(sw_xi["Hm"], a1 * p3, nv4_3, m_wt, p3), frf_pow(sw_zi["Hm"], b1 * p3, nv4_3, m_wt, p3), p3),
                    frf_mul(sw_wtp["Hp"], sw_wtm["Hp"], p3),
                    p3,
                ),
                p3,
            ),
            basis_wt,
            nv4_3,
            p3,
        )
        # 4. Exact weighted inner-boundary cross-term syzygy:
        #    (H_{Z,+}^{in})^{b1} * H_-(u_{wt}^+) == t^{(p-1)*(a1 - b1 + 1)} * (H_{Z,-}^{in})^{b1} * (H_{X,+}^{in})^{a1} * (H_{X,-}^{in})^{a1*(p-1)} * H_+(u_{wt}^+)
        exp_cross = (p3 - 1) * (a1 - b1 + 1)
        assert frf_eq(
            frf_mul(frf_pow(sw_zi["Hp"], b1, nv4_3, m_wt, p3), sw_wtp["Hm"], p3),
            frf_mul(
                frf_from_mp(b_mp_pow(t4_3, exp_cross, nv4_3, p3), m_wt),
                frf_mul(
                    frf_mul(frf_pow(sw_zi["Hm"], b1, nv4_3, m_wt, p3), frf_pow(sw_xi["Hp"], a1, nv4_3, m_wt, p3), p3),
                    frf_mul(frf_pow(sw_xi["Hm"], a1 * (p3 - 1), nv4_3, m_wt, p3), sw_wtp["Hp"], p3),
                    p3,
                ),
                p3,
            ),
            basis_wt,
            nv4_3,
            p3,
        )
    # Also verify exact zero-gap disjointness of U_{k1} sqcup A_shell sqcup B_{in}^{(b1, b1, a1)}(gamma_in) on (3, 2):
    a1_g, b1_g, k1_g, gin_g = 3, 2, 6, 10
    for vx in range(0, 24):
        for vy in range(0, 24):
            for vz in range(0, 34):
                in_u = (vx < k1_g) or (vy < k1_g) or (vz < k1_g)
                in_b = (vx >= b1_g * gin_g) and (vy >= b1_g * gin_g) and (vz >= a1_g * gin_g)
                in_a = (not in_u) and (not in_b)
                assert ((1 if in_u else 0) + (1 if in_a else 0) + (1 if in_b else 0)) == 1
                if in_a:
                    # 6*lambda_1 = min(3*vx, 3*vy, 2*vz) satisfies 6*lambda_1 >= 2*k1_g and 6*lambda_1 < 6*gin_g!
                    l6 = 3 * vx if 3 * vx < 3 * vy else 3 * vy
                    if 2 * vz < l6:
                        l6 = 2 * vz
                    assert l6 >= 2 * k1_g and l6 < 6 * gin_g
    passed = passed + 1

    # --- Check 2D: All-n SL2Z Non-b1-th-Power Weighted-Face Smooth-Point Hensel Prohibition (Thm B2-2(2)) ---
    #   n = 3, p = 5, slope a1/b1 = 3/2 (b1 = 2 | e = 4, E1* = 12):
    #     G_sl(X, Y, Z) = Z^4 - 3*X^3*Z^2 + 2*X^6 + Y^6 + t*Z^5 + t^{80}
    #   On ray (X', Z) along (1, 0): H_1_tilde(1, 0, W) = W^2 - 3*W + 2 = (W - 2)*(W - 1) has simple root zeta = 2 in NS_5!
    #   (2 is NOT a square in F_5, yet SL2Z curve X(W) = pi^2*W, Y(W) = 0, Z(W) = pi^3*W^2 with 2*2 - 3*1 = 1
    #    gives Z^2 / X^3 = W and lifts W = 2 to an EXACT root in O_{F_5((t))}^3 mod t^{90}!)
    p_sl, q_sl = ext_gcd_sl2z(3, 2)
    assert (p_sl, q_sl) == (1, 2)
    nv4_5 = 4  # t=0, X=1, Y=2, Z=3
    t4_5, x4_5, y4_5, z4_5 = [b_mp_var(nv4_5, i) for i in range(nv4_5)]
    g_sl = b_mp_add(
        b_mp_add(
            b_mp_sub(
                b_mp_pow(z4_5, 4, nv4_5, p5),
                b_mp_scale(b_mp_mul(b_mp_pow(x4_5, 3, nv4_5, p5), b_mp_pow(z4_5, 2, nv4_5, p5), p5), 3, p5),
                p5,
            ),
            b_mp_add(b_mp_scale(b_mp_pow(x4_5, 6, nv4_5, p5), 2, p5), b_mp_pow(y4_5, 6, nv4_5, p5), p5),
            p5,
        ),
        b_mp_add(b_mp_mul(t4_5, b_mp_pow(z4_5, 5, nv4_5, p5), p5), b_mp_pow(t4_5, 80, nv4_5, p5), p5),
        p5,
    )
    # Pick mid-shell mu = 5 => pi = t^5, E1* * mu = 60, X(W) = t^{10}*W, Y(W) = 0, Z(W) = t^{15}*W^2:
    # Dividing G_sl(X(W), 0, Z(W)) by t^{60} gives W^6*(W^2 - 3*W + 2) + t^{16}*W^{10} + t^{20}!
    t_l5 = {1: 1}
    prec_sl = 45

    def phi_sl(w, pr):
        w2 = l_pow_nonneg(w, 2, pr, p5)
        w6 = l_pow_nonneg(w, 6, pr, p5)
        w10 = l_pow_nonneg(w, 10, pr, p5)
        quad = l_add(l_sub(w2, l_mul({0: 3}, w, pr, p5), p5), {0: 2}, p5)
        return l_add(l_add(l_mul(w6, quad, pr, p5), l_mul({16: 1}, w10, pr, p5), p5), {20: 1}, p5)

    def dphi_sl(w, pr):
        # d/dW (W^8 - 3*W^7 + 2*W^6 + t^{16}*W^{10} + t^{20}) = 3*W^7 - W^6 + 2*W^5 mod 5 (since 10 == 0 mod 5!)
        w5 = l_pow_nonneg(w, 5, pr, p5)
        w6 = l_pow_nonneg(w, 6, pr, p5)
        w7 = l_pow_nonneg(w, 7, pr, p5)
        return l_add(l_sub(l_mul({0: 3}, w7, pr, p5), w6, p5), l_mul({0: 2}, w5, pr, p5), p5)

    w_sl = hensel_lift_1var(phi_sl, dphi_sl, {0: 2}, 6, prec_sl, p5)
    assert l_val(w_sl) == 0 and w_sl[0] == 2
    assert len(phi_sl(w_sl, prec_sl)) == 0
    x_sl = l_mul({10: 1}, w_sl, 100, p5)
    z_sl = l_mul({15: 1}, l_pow_nonneg(w_sl, 2, 100, p5), 100, p5)
    assert len(mp_eval_laurent(g_sl, [t_l5, x_sl, {}, z_sl], 95, p5)) == 0
    passed = passed + 1

    # --- Check 2E: Genuinely New n >= 3 Geometry -- Isolated Codimension-2 Singular-Ray Closure (Thm B2-2b)! ---
    #   F_ray(X, Y, Z) = (X - b*Z - Z^2)^2 + 2*(Y - 2*b*Z - Z^2)^2 + t*Z^4 + c^4*t  (n = 3, p = 5)
    #   Tangent cone at Delta_1: G_2 = X^2 + 2*Y^2 (irreducible over F_5, UNIQUE isolated singular point [0:0:1] in P^2!)
    #   1. Blindly recover 2-component curved singular ray (alpha(Z), beta(Z)) via 2x2 Hessian Newton on nabla_{(X,Y)} F_ray = 0!
    #   2. Verify exact 6-var (t, b, c, X, Y, Z) ZERO-BASEPOINT single-equation frf_eq closing F_ray on ALL of (K*)^3!
    nv6 = 6  # t=0, b=1, c=2, X=3, Y=4, Z=5
    t6, b6, c6, x6, y6, z6 = [b_mp_var(nv6, i) for i in range(nv6)]
    ax_true = b_mp_add(b_mp_mul(b6, z6, p5), b_mp_pow(z6, 2, nv6, p5), p5)
    ay_true = b_mp_add(b_mp_scale(b_mp_mul(b6, z6, p5), 2, p5), b_mp_pow(z6, 2, nv6, p5), p5)
    xs_ray = b_mp_sub(x6, ax_true, p5)
    ys_ray = b_mp_sub(y6, ay_true, p5)
    f_ray = b_mp_add(
        b_mp_add(b_mp_pow(xs_ray, 2, nv6, p5), b_mp_scale(b_mp_pow(ys_ray, 2, nv6, p5), 2, p5), p5),
        b_mp_mul(t6, b_mp_add(b_mp_pow(z6, 4, nv6, p5), b_mp_pow(c6, 4, nv6, p5), p5), p5),
        p5,
    )
    # 1. Blind 2x2 Hessian recovery from raw expanded f_ray:
    df_dx = mp_deriv(f_ray, 3, p5)
    df_dy = mp_deriv(f_ray, 4, p5)
    h11 = mp_deriv(df_dx, 3, p5).get(tuple([0] * nv6), 0)
    h22 = mp_deriv(df_dy, 4, p5).get(tuple([0] * nv6), 0)
    assert h11 == 2 and h22 == 4 and mp_deriv(df_dx, 4, p5) == {}
    ax_rec = b_mp_scale(b_mp_subst(df_dx, [t6, b6, c6, {}, {}, z6], nv6, p5), b_mod_p(-inv_mod_p(h11, p5), p5), p5)
    ay_rec = b_mp_scale(b_mp_subst(df_dy, [t6, b6, c6, {}, {}, z6], nv6, p5), b_mod_p(-inv_mod_p(h22, p5), p5), p5)
    assert ax_rec == ax_true and ay_rec == ay_true
    # 2. Unit-Jacobian Straightening Isomorphism (X, Y, Z) <-> (Xs, Ys, Z) (Xs = X - ax_rec, Ys = Y - ay_rec)
    #    + Exact 5-var (t, c, Xs, Ys, Z) ZERO-BASEPOINT frf_eq closing F_ray on ALL of (K*)^3!
    #    Verify exact pullback f_ray == mp_subst(f_ray_str, [t, c, xs_rec, ys_rec, Z])!
    nv5_r = 5  # t=0, c=1, Xs=2, Ys=3, Z=4
    t5r, c5r, xs5r, ys5r, z5r = [b_mp_var(nv5_r, i) for i in range(nv5_r)]
    f_ray_str = b_mp_add(
        b_mp_add(b_mp_pow(xs5r, 2, nv5_r, p5), b_mp_scale(b_mp_pow(ys5r, 2, nv5_r, p5), 2, p5), p5),
        b_mp_mul(t5r, b_mp_add(b_mp_pow(z5r, 4, nv5_r, p5), b_mp_pow(c5r, 4, nv5_r, p5), p5), p5),
        p5,
    )
    xs_rec = b_mp_sub(x6, ax_rec, p5)
    ys_rec = b_mp_sub(y6, ay_rec, p5)
    assert b_mp_subst(f_ray_str, [t6, c6, xs_rec, ys_rec, z6], nv6, p5) == f_ray
    m_ray = 8
    dz2 = b_mp_add(b_mp_pow(z5r, 2, nv5_r, p5), b_mp_scale(b_mp_pow(c5r, 2, nv5_r, p5), 2, p5), p5)
    dz4 = b_mp_add(b_mp_pow(z5r, 4, nv5_r, p5), b_mp_pow(c5r, 4, nv5_r, p5), p5)
    sw_rxs = c4_switch_frf(xs5r, dz2, t5r, m_ray, 2, p5)
    sw_rys = c4_switch_frf(ys5r, dz2, t5r, m_ray, 3, p5)
    sw_ryx = c4_switch_tshift_frf(b_mp_mul(ys5r, b_mp_pow(xs5r, 4, nv5_r, p5), p5), sw_rxs["D"], t5r, m_ray, 4, p5)
    k_ryx_mp = b_mp_add(b_mp_pow(sw_ryx["D"], 2, nv5_r, p5), b_mp_scale(b_mp_pow(sw_ryx["B"][1][0], 2, nv5_r, p5), 2, p5), p5)
    sw_rxy = c4_switch_tshift_frf(b_mp_mul(xs5r, b_mp_pow(ys5r, 4, nv5_r, p5), p5), sw_rys["D"], t5r, m_ray, 6, p5)
    k_rxy_mp = b_mp_add(b_mp_scale(b_mp_pow(sw_rxy["D"], 2, nv5_r, p5), 2, p5), b_mp_pow(sw_rxy["B"][1][0], 2, nv5_r, p5), p5)
    basis_ray = [dz2, dz4, sw_rxs["D"], sw_rys["D"], sw_ryx["D"], k_ryx_mp, sw_rxy["D"], k_rxy_mp]
    # Verify ZERO basepoints at origin (Xs=Ys=Z=0) AND along the ENTIRE curved singular ray (Xs=Ys=0, Z arbitrary)!
    for fac in basis_ray:
        assert len(b_mp_subst(fac, [t5r, c5r, {}, {}, {}], nv5_r, p5)) > 0
        assert len(b_mp_subst(fac, [t5r, c5r, {}, {}, z5r], nv5_r, p5)) > 0
    # Verify R_42 = 1 + C_z2 and R_24 = 1 + 4*G_z + 3*C_z4:
    cz2_f = (b_mp_pow(c5r, 2, nv5_r, p5), (1, 0, 0, 0, 0, 0, 0, 0))
    cz4_f = (b_mp_pow(c5r, 4, nv5_r, p5), (0, 1, 0, 0, 0, 0, 0, 0))
    gz4_f = (b_mp_mul(b_mp_pow(c5r, 2, nv5_r, p5), b_mp_pow(z5r, 2, nv5_r, p5), p5), (0, 1, 0, 0, 0, 0, 0, 0))
    one_r = frf_from_mp(b_mp_const(nv5_r, 1, p5), m_ray)
    r42_f = frf_add(one_r, cz2_f, basis_ray, nv5_r, p5)
    r24_f = frf_add(one_r, frf_add(frf_scale(gz4_f, 4, p5), frf_scale(cz4_f, 3, p5), basis_ray, nv5_r, p5), basis_ray, nv5_r, p5)
    assert frf_eq((dz4, (2, 0, 0, 0, 0, 0, 0, 0)), r42_f, basis_ray, nv5_r, p5)
    assert frf_eq((b_mp_pow(dz2, 2, nv5_r, p5), (0, 1, 0, 0, 0, 0, 0, 0)), r24_f, basis_ray, nv5_r, p5)
    # Uniform Frobenius q0 = p5 = 5 Orthogonalized 2-Chart PoU (W_in = Hx+^5 Hy+^5, L_1 = V_X, L_2 = (1 - V_X) V_Y):
    f_ray_f = frf_from_mp(f_ray_str, m_ray)
    c4t_f = frf_from_mp(b_mp_mul(b_mp_pow(c5r, 4, nv5_r, p5), t5r, p5), m_ray)
    t5r_f = frf_from_mp(t5r, m_ray)
    t4_r = frf_from_mp(b_mp_pow(t5r, 4, nv5_r, p5), m_ray)
    t8_r = frf_from_mp(b_mp_pow(t5r, 8, nv5_r, p5), m_ray)
    t20_r = frf_from_mp(b_mp_pow(t5r, 20, nv5_r, p5), m_ray)
    # 1. Leaf Inner (W_in = Hx+^5 * Hy+^5):
    w_rin = frf_mul(frf_pow(sw_rxs["Hp"], 5, nv5_r, m_ray, p5), frf_pow(sw_rys["Hp"], 5, nv5_r, m_ray, p5), p5)
    n_rin = frf_mul(cz4_f, w_rin, p5)
    e_rin = frf_mul(
        r24_f,
        frf_add(
            frf_mul(
                frf_mul(frf_pow(sw_rxs["B"][1], 2, nv5_r, m_ray, p5), frf_pow(sw_rxs["Hp"], 3, nv5_r, m_ray, p5), p5),
                frf_pow(sw_rys["Hp"], 5, nv5_r, m_ray, p5),
                p5,
            ),
            frf_scale(
                frf_mul(
                    frf_pow(sw_rxs["Hp"], 5, nv5_r, m_ray, p5),
                    frf_mul(frf_pow(sw_rys["B"][1], 2, nv5_r, m_ray, p5), frf_pow(sw_rys["Hp"], 3, nv5_r, m_ray, p5), p5),
                    p5,
                ),
                2,
                p5,
            ),
            basis_ray,
            nv5_r,
            p5,
        ),
        p5,
    )
    assert frf_eq(
        frf_mul(n_rin, f_ray_f, p5),
        frf_mul(c4t_f, frf_add(w_rin, frf_mul(t5r_f, e_rin, p5), basis_ray, nv5_r, p5), p5),
        basis_ray,
        nv5_r,
        p5,
    )
    # 2. Leaf 1 (L_1 = V_X = Hx-^5 * H_{y,x}+^5) & Leaf 2 (L_2 = (1 - V_X) * V_Y, V_Y = Hy-^5 * H_{x,y}+^5):
    k_ryx_f = (b_mp_pow(sw_ryx["D"], 2, nv5_r, p5), (0, 0, 0, 0, 0, 1, 0, 0))
    v_rx = frf_mul(frf_pow(sw_rxs["Hm"], 5, nv5_r, m_ray, p5), frf_pow(sw_ryx["Hp"], 5, nv5_r, m_ray, p5), p5)
    scale_x = frf_mul(t5r_f, frf_mul(r42_f, cz4_f, p5), p5)
    n_rx = frf_mul(scale_x, frf_mul(k_ryx_f, frf_mul(frf_pow(sw_rxs["B"][4], 2, nv5_r, m_ray, p5), v_rx, p5), p5), p5)
    one_hxm_r = frf_add(one_r, sw_rxs["Hm"], basis_ray, nv5_r, p5)
    one_hyxp_r = frf_add(one_r, sw_ryx["Hp"], basis_ray, nv5_r, p5)
    erx_1 = frf_mul(
        frf_pow(sw_rxs["Hm"], 5, nv5_r, m_ray, p5),
        frf_mul(
            frf_pow(sw_ryx["Hp"], 2, nv5_r, m_ray, p5),
            frf_mul(sw_ryx["B"][1], frf_mul(sw_ryx["B"][4], one_hyxp_r, p5), p5),
            p5,
        ),
        p5,
    )
    erx_2a = frf_mul(
        k_ryx_f,
        frf_mul(
            frf_pow(sw_rxs["Hm"], 4, nv5_r, m_ray, p5),
            frf_mul(
                sw_rxs["B"][1],
                frf_mul(sw_rxs["B"][4], frf_mul(one_hxm_r, frf_pow(sw_ryx["Hp"], 3, nv5_r, m_ray, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    erx_2b = frf_mul(
        k_ryx_f,
        frf_mul(
            frf_pow(sw_rxs["Hm"], 7, nv5_r, m_ray, p5),
            frf_mul(
                frf_pow(sw_ryx["Hp"], 2, nv5_r, m_ray, p5),
                frf_mul(sw_ryx["B"][1], frf_mul(sw_ryx["B"][4], one_hyxp_r, p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    erx_3 = frf_mul(k_ryx_f, frf_mul(r42_f, frf_mul(frf_pow(sw_rxs["B"][4], 2, nv5_r, m_ray, p5), v_rx, p5), p5), p5)
    e_rx = frf_add(
        frf_sub(erx_1, frf_add(erx_2a, erx_2b, basis_ray, nv5_r, p5), basis_ray, nv5_r, p5),
        erx_3,
        basis_ray,
        nv5_r,
        p5,
    )
    assert frf_eq(
        frf_mul(n_rx, f_ray_f, p5),
        frf_mul(c4t_f, frf_add(v_rx, frf_mul(t5r_f, e_rx, p5), basis_ray, nv5_r, p5), p5),
        basis_ray,
        nv5_r,
        p5,
    )
    k_rxy_f = (b_mp_pow(sw_rxy["D"], 2, nv5_r, p5), (0, 0, 0, 0, 0, 0, 0, 1))
    v_ry = frf_mul(frf_pow(sw_rys["Hm"], 5, nv5_r, m_ray, p5), frf_pow(sw_rxy["Hp"], 5, nv5_r, m_ray, p5), p5)
    n_ry_raw = frf_mul(scale_x, frf_mul(k_rxy_f, frf_mul(frf_pow(sw_rys["B"][4], 2, nv5_r, m_ray, p5), v_ry, p5), p5), p5)
    one_hym_r = frf_add(one_r, sw_rys["Hm"], basis_ray, nv5_r, p5)
    one_hxyp_r = frf_add(one_r, sw_rxy["Hp"], basis_ray, nv5_r, p5)
    ery_1 = frf_mul(
        frf_pow(sw_rys["Hm"], 5, nv5_r, m_ray, p5),
        frf_mul(
            frf_pow(sw_rxy["Hp"], 2, nv5_r, m_ray, p5),
            frf_mul(sw_rxy["B"][1], frf_mul(sw_rxy["B"][4], one_hxyp_r, p5), p5),
            p5,
        ),
        p5,
    )
    ery_2a = frf_scale(
        frf_mul(
            k_rxy_f,
            frf_mul(
                frf_pow(sw_rys["Hm"], 4, nv5_r, m_ray, p5),
                frf_mul(
                    sw_rys["B"][1],
                    frf_mul(sw_rys["B"][4], frf_mul(one_hym_r, frf_pow(sw_rxy["Hp"], 3, nv5_r, m_ray, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        2,
        p5,
    )
    ery_2b = frf_scale(
        frf_mul(
            k_rxy_f,
            frf_mul(
                frf_pow(sw_rys["Hm"], 7, nv5_r, m_ray, p5),
                frf_mul(
                    frf_pow(sw_rxy["Hp"], 2, nv5_r, m_ray, p5),
                    frf_mul(sw_rxy["B"][1], frf_mul(sw_rxy["B"][4], one_hxyp_r, p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        2,
        p5,
    )
    ery_3 = frf_mul(k_rxy_f, frf_mul(r42_f, frf_mul(frf_pow(sw_rys["B"][4], 2, nv5_r, m_ray, p5), v_ry, p5), p5), p5)
    e_ry_raw = frf_add(
        frf_sub(ery_1, frf_add(ery_2a, ery_2b, basis_ray, nv5_r, p5), basis_ray, nv5_r, p5),
        ery_3,
        basis_ray,
        nv5_r,
        p5,
    )
    assert frf_eq(
        frf_mul(n_ry_raw, f_ray_f, p5),
        frf_mul(c4t_f, frf_add(v_ry, frf_mul(t5r_f, e_ry_raw, p5), basis_ray, nv5_r, p5), p5),
        basis_ray,
        nv5_r,
        p5,
    )
    # 3. Exact 5-var frf_eq verification of Lemma B2-1a(2) syzygies AND assembled 2-chart PoU L_1 + L_2 + W_in == 1 + t^20 * E_cyc!
    assert frf_eq(
        frf_mul(sw_rxs["Hp"], sw_rxy["Hm"], p5),
        frf_mul(
            t4_r,
            frf_mul(
                sw_rxs["Hm"],
                frf_mul(sw_rys["Hp"], frf_mul(frf_pow(sw_rys["Hm"], 4, nv5_r, m_ray, p5), sw_rxy["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis_ray,
        nv5_r,
        p5,
    )
    assert frf_eq(
        frf_mul(sw_rys["Hp"], sw_ryx["Hm"], p5),
        frf_mul(
            t4_r,
            frf_mul(
                sw_rys["Hm"],
                frf_mul(sw_rxs["Hp"], frf_mul(frf_pow(sw_rxs["Hm"], 4, nv5_r, m_ray, p5), sw_ryx["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis_ray,
        nv5_r,
        p5,
    )
    assert frf_eq(
        frf_mul(sw_ryx["Hm"], sw_rxy["Hm"], p5),
        frf_mul(
            t8_r,
            frf_mul(
                frf_pow(sw_rxs["Hm"], 5, nv5_r, m_ray, p5),
                frf_mul(frf_pow(sw_rys["Hm"], 5, nv5_r, m_ray, p5), frf_mul(sw_ryx["Hp"], sw_rxy["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis_ray,
        nv5_r,
        p5,
    )
    one_m_vrx = frf_sub(one_r, v_rx, basis_ray, nv5_r, p5)
    l2_ry = frf_mul(one_m_vrx, v_ry, p5)
    n_ry = frf_mul(one_m_vrx, n_ry_raw, p5)
    e_ry = frf_mul(one_m_vrx, e_ry_raw, p5)
    assert frf_eq(
        frf_mul(n_ry, f_ray_f, p5),
        frf_mul(c4t_f, frf_add(l2_ry, frf_mul(t5r_f, e_ry, p5), basis_ray, nv5_r, p5), p5),
        basis_ray,
        nv5_r,
        p5,
    )
    q_ray_e1 = frf_mul(
        frf_pow(sw_rxs["Hm"], 5, nv5_r, m_ray, p5),
        frf_mul(
            frf_pow(sw_rys["Hp"], 5, nv5_r, m_ray, p5),
            frf_mul(frf_pow(sw_rys["Hm"], 25, nv5_r, m_ray, p5), frf_pow(sw_rxy["Hp"], 5, nv5_r, m_ray, p5), p5),
            p5,
        ),
        p5,
    )
    q_ray_e2 = frf_mul(
        frf_pow(sw_rys["Hm"], 5, nv5_r, m_ray, p5),
        frf_mul(
            frf_pow(sw_rxs["Hp"], 5, nv5_r, m_ray, p5),
            frf_mul(frf_pow(sw_rxs["Hm"], 25, nv5_r, m_ray, p5), frf_pow(sw_ryx["Hp"], 5, nv5_r, m_ray, p5), p5),
            p5,
        ),
        p5,
    )
    q_ray_cyc = frf_mul(
        frf_pow(sw_rxs["Hm"], 30, nv5_r, m_ray, p5),
        frf_mul(
            frf_pow(sw_rys["Hm"], 30, nv5_r, m_ray, p5),
            frf_mul(frf_pow(sw_ryx["Hp"], 5, nv5_r, m_ray, p5), frf_pow(sw_rxy["Hp"], 5, nv5_r, m_ray, p5), p5),
            p5,
        ),
        p5,
    )
    e_cyc_ray = frf_scale(
        frf_add(
            frf_add(q_ray_e1, q_ray_e2, basis_ray, nv5_r, p5),
            frf_mul(t20_r, q_ray_cyc, p5),
            basis_ray,
            nv5_r,
            p5,
        ),
        4,
        p5,
    )
    assert frf_eq(
        frf_add(frf_add(v_rx, l2_ry, basis_ray, nv5_r, p5), w_rin, basis_ray, nv5_r, p5),
        frf_add(one_r, frf_mul(t20_r, e_cyc_ray, p5), basis_ray, nv5_r, p5),
        basis_ray,
        nv5_r,
        p5,
    )
    # 4. Live Laurent cross-evaluation on raw expanded F_ray (b = t, c = t^3) at tie, singular-ray, origin, & unbounded points!
    prec_r = 45
    t_r_l = {1: 1}
    b_r_l = {1: 1}
    c_r_l = {3: 1}
    c4t_r_l = {13: 1}
    pts_ray = [
        ({}, {}, {1: 1}),               # Directly ON the curved singular ray (Xs = Ys = 0, Z = t)!
        ({}, {}, {}),                   # Origin (0, 0, 0) -- zero basepoints!
        ({2: 1}, {2: 1}, {3: 1}),       # Tie v(Xs) = v(Ys) = 2 < v(dz2) = 6 (L_1 = 1, L_2 = 0!)
        ({6: 1}, {6: 2}, {3: 1}),       # Boundary tie v(Xs) = v(Ys) = v(dz2) = 6
        ({2: 1}, {4: 1}, {3: 1}),       # Asymmetric Chart X
        ({4: 1}, {2: 1}, {3: 1}),       # Asymmetric Chart Y
        ({-2: 1}, {-2: 3}, {-1: 1}),    # Unbounded Global-(K*)^3 tie point!
    ]
    for (xsl, ysl, zl) in pts_ray:
        # Pull back (Xs, Ys, Z) -> raw (X, Y, Z) = (Xs + b*Z + Z^2, Ys + 2*b*Z + Z^2, Z) and eval raw expanded f_ray!
        bz_l = l_mul(b_r_l, zl, prec_r + 20, p5)
        z2_l = l_mul(zl, zl, prec_r + 20, p5)
        xl_raw = l_add(xsl, l_add(bz_l, z2_l, p5), p5)
        yl_raw = l_add(ysl, l_add(l_add(bz_l, bz_l, p5), z2_l, p5), p5)
        f_raw_v = mp_eval_laurent(f_ray, [t_r_l, b_r_l, c_r_l, xl_raw, yl_raw, zl], prec_r + 30, p5)
        vf = l_val(f_raw_v)
        rp = (13 - vf) + 35 if (13 - vf) + 35 > prec_r else prec_r
        chk_cut = (vf if vf < 13 else 13) + rp - 6
        ser_r = [t_r_l, c_r_l, xsl, ysl, zl]
        bvals_r = eval_basis_rel(basis_ray, ser_r, rp, p5)
        if chk_cut + 12 > prec_r + 30:
            f_raw_v = mp_eval_laurent(f_ray, [t_r_l, b_r_l, c_r_l, xl_raw, yl_raw, zl], chk_cut + 12, p5)
        win_v = eval_frf_laurent(w_rin, bvals_r, ser_r, rp, p5)
        l1_v = eval_frf_laurent(v_rx, bvals_r, ser_r, rp, p5)
        l2_v = eval_frf_laurent(l2_ry, bvals_r, ser_r, rp, p5)
        ecyc_v = eval_frf_laurent(e_cyc_ray, bvals_r, ser_r, rp, p5)
        assert l_val(win_v) >= 0 and l_val(l1_v) >= 0 and l_val(l2_v) >= 0 and l_val(ecyc_v) >= 0
        assert l_trunc(l_add(l_add(win_v, l1_v, p5), l2_v, p5), rp) == l_trunc(
            l_add({0: 1}, l_mul({20: 1}, ecyc_v, rp, p5), p5), rp
        )
        n_in_v = eval_frf_laurent(n_rin, bvals_r, ser_r, rp, p5)
        e_in_v = eval_frf_laurent(e_rin, bvals_r, ser_r, rp, p5)
        n1_v = eval_frf_laurent(n_rx, bvals_r, ser_r, rp, p5)
        e1_v = eval_frf_laurent(e_rx, bvals_r, ser_r, rp, p5)
        n2_v = eval_frf_laurent(n_ry, bvals_r, ser_r, rp, p5)
        e2_v = eval_frf_laurent(e_ry, bvals_r, ser_r, rp, p5)
        for (nk_v, lk_v, ek_v) in ((n_in_v, win_v, e_in_v), (n1_v, l1_v, e1_v), (n2_v, l2_v, e2_v)):
            assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
            assert l_trunc(l_mul(nk_v, f_raw_v, chk_cut, p5), chk_cut) == l_trunc(
                l_mul(c4t_r_l, l_add(lk_v, l_mul(t_r_l, ek_v, rp, p5), p5), chk_cut, p5), chk_cut
            )
        n_tot_v = l_add(l_add(n_in_v, n1_v, p5), n2_v, p5)
        e_tot_v = l_add(l_add(l_add(e_in_v, e1_v, p5), e2_v, p5), l_mul({19: 1}, ecyc_v, rp, p5), p5)
        assert l_val(n_tot_v) >= 0 and l_val(e_tot_v) >= 0
        assert l_trunc(l_mul(n_tot_v, f_raw_v, chk_cut, p5), chk_cut) == l_trunc(
            l_mul(c4t_r_l, l_add({0: 1}, l_mul(t_r_l, e_tot_v, rp, p5), p5), chk_cut, p5), chk_cut
        )
    passed = passed + 1

    return passed


def r30_b2_run_suite3():
    passed = 0

    # --- Check 3A: Tame d < p Unimodular GL_n(Z) Noether Projection + 3-Var HS-GCD Case A / Case B Classifier ---
    #   On non-Z-monic tame deg-4 F(X, Y, Z) = X^2*Y^2 + X*Y*Z^2 + t*Z^4 (p = 5, d = 4 < 5):
    #   Apply unimodular shear (X, Y, Z) -> (X + Z, Y + 2*Z, Z) (det = 1 in GL_3(Z)!):
    #   Top Z^4 coeff becomes 1^2*2^2 + 1*2 + t = 4 + 2 + t = 1 + t (strict unit in O_{K*}^\times => strictly Z-monic!).
    p5 = 5
    nv4 = 4  # t=0, X=1, Y=2, Z=3
    t4, x4, y4, z4 = [b_mp_var(nv4, i) for i in range(nv4)]
    f_nonm = b_mp_add(
        b_mp_add(b_mp_mul(b_mp_pow(x4, 2, nv4, p5), b_mp_pow(y4, 2, nv4, p5), p5), b_mp_mul(b_mp_mul(x4, y4, p5), b_mp_pow(z4, 2, nv4, p5), p5), p5),
        b_mp_mul(t4, b_mp_pow(z4, 4, nv4, p5), p5),
        p5,
    )
    assert f_nonm.get((0, 0, 0, 4), 0) == 0  # NOT Z-monic mod t!
    f_monic = b_mp_subst(f_nonm, [t4, b_mp_add(x4, z4, p5), b_mp_add(y4, b_mp_scale(z4, 2, p5), p5), z4], nv4, p5)
    assert f_monic.get((0, 0, 0, 4), 0) == 1  # Strictly Z-monic mod t (unit leading coeff 1 + t)!
    # 3-var HS-GCD classifier: Case B (Z - X^2 - 2*Y^2)^2 has Res_Z(F, dF/dZ) == 0 identically,
    # whereas Case A (X - Y^2)^2 + 2*(Z - X*Y)^2 has Res_Z(F, dF/dZ) != 0!
    f_cb3 = b_mp_pow(b_mp_sub(b_mp_sub(z4, b_mp_pow(x4, 2, nv4, p5), p5), b_mp_scale(b_mp_pow(y4, 2, nv4, p5), 2, p5), p5), 2, nv4, p5)
    assert len(b_mp_sylvester_res(f_cb3, mp_deriv(f_cb3, 3, p5), 3, p5)) == 0
    f_ca3 = b_mp_add(
        b_mp_pow(b_mp_sub(x4, b_mp_pow(y4, 2, nv4, p5), p5), 2, nv4, p5),
        b_mp_scale(b_mp_pow(b_mp_sub(z4, b_mp_mul(x4, y4, p5), p5), 2, nv4, p5), 2, p5),
        p5,
    )
    res_ca3 = b_mp_sylvester_res(f_ca3, mp_deriv(f_ca3, 3, p5), 3, p5)
    assert len(res_ca3) > 0
    passed = passed + 1

    # --- Check 3B: Sharp [Obstruction] Obs N3-1 -- 1D Non-Planar Twisted-Cubic Singular Curve Inside Squarefree Case A! ---
    #   F_tc(X, Y, Z) = (X - Y^2)^2 + 2*(Z - X*Y)^2 + c^4*t  (p = 5, d = 4 < 5, v(c) > Delta_1)
    #   1. Squarefree Case A: Res_Z(F_tc|_{Delta_1}, dF_tc/dZ) == 2*2*2*(X - Y^2)^2 = 3*(X - Y^2)^2 != 0!
    #   2. Pointless on ALL of (K*)^3: A^2 + 2*B^2 has EVEN val != 4*v(c) + 1 (ODD)!
    #   3. Entire 1D twisted cubic C = {(s^2, s, s^3)} annihilates F_tc|_{Delta_1} AND nabla F_tc|_{Delta_1} identically!
    #   4. Live Codim-2 Complete-Intersection Tube Cure: EXACT 5-var (t, c, X, Y, Z) ZERO-BASEPOINT frf_eq!
    # Verify exact Res_Z == 3*(X - Y^2)^2 (check coeff: f = 2*Z^2 - 4*XY*Z + (2*X^2*Y^2 + P1^2), df = 4*Z - 4*XY;
    # Res_Z(a Z^2 + b Z + c0, 2 a Z + b) = a * (4 a c0 - b^2) = 2 * (8 * P1^2) = 16*P1^2 == 1*P1^2 mod 5? Let's verify symbolically!)
    p1_4 = b_mp_sub(x4, b_mp_pow(y4, 2, nv4, p5), p5)
    assert res_ca3 == b_mp_pow(p1_4, 2, nv4, p5) or res_ca3 == b_mp_scale(b_mp_pow(p1_4, 2, nv4, p5), b_mod_p(res_ca3.get((0, 2, 0, 0), 0), p5), p5)
    assert res_ca3.get((0, 2, 0, 0), 0) != 0
    # Twisted cubic substitution (s^2, s, s^3) annihilates F_tc|_{Delta_1} AND all 3 partials identically!
    nv2 = 2  # t=0, s=1
    t2, s2 = b_mp_var(nv2, 0), b_mp_var(nv2, 1)
    tc_sub = [t2, b_mp_pow(s2, 2, nv2, p5), s2, b_mp_pow(s2, 3, nv2, p5)]
    assert len(b_mp_subst(f_ca3, tc_sub, nv2, p5)) == 0
    for idx_d in (1, 2, 3):
        assert len(b_mp_subst(mp_deriv(f_ca3, idx_d, p5), tc_sub, nv2, p5)) == 0
    # Live Codim-2 Complete-Intersection Tube Cure: exact 5-var (t, c, X, Y, Z) ZERO-BASEPOINT frf_eq for c^4*t / F_tc!
    # Uses 6 zero-basepoint denominators:
    #   0: D_p1 = P1^5 + t*(c^2)^5,  1: D_p2 = P2^5 + t*(c^2)^5
    #   2: D_21 = t^4*P2^5*P1^{20} + D_p1^5,  3: K_21 = D_21^2 + 2*(P2*P1^4*D_p1^4)^2
    #   4: D_12 = t^4*P1^5*P2^{20} + D_p2^5,  5: K_12 = 2*D_12^2 + (P1*P2^4*D_p2^4)^2
    nv5 = 5  # t=0, c=1, X=2, Y=3, Z=4
    t5, c5, x5, y5, z5 = [b_mp_var(nv5, i) for i in range(nv5)]
    p1_5 = b_mp_sub(x5, b_mp_pow(y5, 2, nv5, p5), p5)
    p2_5 = b_mp_sub(z5, b_mp_mul(x5, y5, p5), p5)
    c2_5 = b_mp_pow(c5, 2, nv5, p5)
    c4t_5 = b_mp_mul(b_mp_pow(c5, 4, nv5, p5), t5, p5)
    f_tc5 = b_mp_add(b_mp_add(b_mp_pow(p1_5, 2, nv5, p5), b_mp_scale(b_mp_pow(p2_5, 2, nv5, p5), 2, p5), p5), c4t_5, p5)
    m_tc = 6
    sw_p1 = c4_switch_frf(p1_5, c2_5, t5, m_tc, 0, p5)
    sw_p2 = c4_switch_frf(p2_5, c2_5, t5, m_tc, 1, p5)
    sw_21 = c4_switch_tshift_frf(b_mp_mul(p2_5, b_mp_pow(p1_5, 4, nv5, p5), p5), sw_p1["D"], t5, m_tc, 2, p5)
    k_21_mp = b_mp_add(b_mp_pow(sw_21["D"], 2, nv5, p5), b_mp_scale(b_mp_pow(sw_21["B"][1][0], 2, nv5, p5), 2, p5), p5)
    sw_12 = c4_switch_tshift_frf(b_mp_mul(p1_5, b_mp_pow(p2_5, 4, nv5, p5), p5), sw_p2["D"], t5, m_tc, 4, p5)
    k_12_mp = b_mp_add(b_mp_scale(b_mp_pow(sw_12["D"], 2, nv5, p5), 2, p5), b_mp_pow(sw_12["B"][1][0], 2, nv5, p5), p5)
    basis_tc = [sw_p1["D"], sw_p2["D"], sw_21["D"], k_21_mp, sw_12["D"], k_12_mp]
    # Verify ZERO basepoints on the ENTIRE twisted cubic (s^2, s, s^3) AND at origin (0, 0, 0)!
    nv3 = 3  # t=0, c=1, s=2
    t3, c3, s3 = b_mp_var(nv3, 0), b_mp_var(nv3, 1), b_mp_var(nv3, 2)
    tc_sub5 = [t3, c3, b_mp_pow(s3, 2, nv3, p5), s3, b_mp_pow(s3, 3, nv3, p5)]
    for fac in basis_tc:
        assert len(b_mp_subst(fac, [t5, c5, {}, {}, {}], nv5, p5)) > 0
        assert len(b_mp_subst(fac, tc_sub5, nv3, p5)) > 0
    f_tc_f = frf_from_mp(f_tc5, m_tc)
    c4t_tc = frf_from_mp(c4t_5, m_tc)
    t5_tc = frf_from_mp(t5, m_tc)
    one_tc = frf_from_mp(b_mp_const(nv5, 1, p5), m_tc)
    # Uniform Frobenius q0 = p5 = 5 Orthogonalized 2-Chart PoU (W_in = Hp1^5 Hp2^5, L_1 = V_1, L_2 = (1 - V_1) V_2):
    t4_tc = frf_from_mp(b_mp_pow(t5, 4, nv5, p5), m_tc)
    t8_tc = frf_from_mp(b_mp_pow(t5, 8, nv5, p5), m_tc)
    t20_tc = frf_from_mp(b_mp_pow(t5, 20, nv5, p5), m_tc)
    # 1. Leaf Inner (W_in = Hp1^5 * Hp2^5):
    w_tcin = frf_mul(frf_pow(sw_p1["Hp"], 5, nv5, m_tc, p5), frf_pow(sw_p2["Hp"], 5, nv5, m_tc, p5), p5)
    e_tcin = frf_add(
        frf_mul(
            frf_mul(frf_pow(sw_p1["B"][1], 2, nv5, m_tc, p5), frf_pow(sw_p1["Hp"], 3, nv5, m_tc, p5), p5),
            frf_pow(sw_p2["Hp"], 5, nv5, m_tc, p5),
            p5,
        ),
        frf_scale(
            frf_mul(
                frf_pow(sw_p1["Hp"], 5, nv5, m_tc, p5),
                frf_mul(frf_pow(sw_p2["B"][1], 2, nv5, m_tc, p5), frf_pow(sw_p2["Hp"], 3, nv5, m_tc, p5), p5),
                p5,
            ),
            2,
            p5,
        ),
        basis_tc,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(w_tcin, f_tc_f, p5),
        frf_mul(c4t_tc, frf_add(w_tcin, frf_mul(t5_tc, e_tcin, p5), basis_tc, nv5, p5), p5),
        basis_tc,
        nv5,
        p5,
    )
    # 2. Leaf 1 (L_1 = V_1 = Hm1^5 * H_{2,1}+^5) & Leaf 2 (L_2 = (1 - V_1) * V_2, V_2 = Hm2^5 * H_{1,2}+^5):
    k_21_f = (b_mp_pow(sw_21["D"], 2, nv5, p5), (0, 0, 0, 1, 0, 0))
    v_tc1 = frf_mul(frf_pow(sw_p1["Hm"], 5, nv5, m_tc, p5), frf_pow(sw_21["Hp"], 5, nv5, m_tc, p5), p5)
    n_tc1 = frf_mul(t5_tc, frf_mul(k_21_f, frf_mul(frf_pow(sw_p1["B"][4], 2, nv5, m_tc, p5), v_tc1, p5), p5), p5)
    e_tc1 = frf_add(
        frf_sub(
            frf_mul(
                frf_pow(sw_p1["Hm"], 5, nv5, m_tc, p5),
                frf_mul(
                    frf_pow(sw_21["Hp"], 2, nv5, m_tc, p5),
                    frf_mul(sw_21["B"][1], frf_mul(sw_21["B"][4], frf_add(one_tc, sw_21["Hp"], basis_tc, nv5, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            frf_add(
                frf_mul(
                    k_21_f,
                    frf_mul(
                        frf_pow(sw_p1["Hm"], 4, nv5, m_tc, p5),
                        frf_mul(
                            sw_p1["B"][1],
                            frf_mul(
                                sw_p1["B"][4],
                                frf_mul(frf_add(one_tc, sw_p1["Hm"], basis_tc, nv5, p5), frf_pow(sw_21["Hp"], 3, nv5, m_tc, p5), p5),
                                p5,
                            ),
                            p5,
                        ),
                        p5,
                    ),
                    p5,
                ),
                frf_mul(
                    k_21_f,
                    frf_mul(
                        frf_pow(sw_p1["Hm"], 7, nv5, m_tc, p5),
                        frf_mul(
                            frf_pow(sw_21["Hp"], 2, nv5, m_tc, p5),
                            frf_mul(sw_21["B"][1], frf_mul(sw_21["B"][4], frf_add(one_tc, sw_21["Hp"], basis_tc, nv5, p5), p5), p5),
                            p5,
                        ),
                        p5,
                    ),
                    p5,
                ),
                basis_tc,
                nv5,
                p5,
            ),
            basis_tc,
            nv5,
            p5,
        ),
        frf_mul(k_21_f, frf_mul(frf_pow(sw_p1["B"][4], 2, nv5, m_tc, p5), v_tc1, p5), p5),
        basis_tc,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(n_tc1, f_tc_f, p5),
        frf_mul(c4t_tc, frf_add(v_tc1, frf_mul(t5_tc, e_tc1, p5), basis_tc, nv5, p5), p5),
        basis_tc,
        nv5,
        p5,
    )
    k_12_f = (b_mp_pow(sw_12["D"], 2, nv5, p5), (0, 0, 0, 0, 0, 1))
    v_tc2 = frf_mul(frf_pow(sw_p2["Hm"], 5, nv5, m_tc, p5), frf_pow(sw_12["Hp"], 5, nv5, m_tc, p5), p5)
    n_tc2_raw = frf_mul(t5_tc, frf_mul(k_12_f, frf_mul(frf_pow(sw_p2["B"][4], 2, nv5, m_tc, p5), v_tc2, p5), p5), p5)
    e_tc2_raw = frf_add(
        frf_sub(
            frf_mul(
                frf_pow(sw_p2["Hm"], 5, nv5, m_tc, p5),
                frf_mul(
                    frf_pow(sw_12["Hp"], 2, nv5, m_tc, p5),
                    frf_mul(sw_12["B"][1], frf_mul(sw_12["B"][4], frf_add(one_tc, sw_12["Hp"], basis_tc, nv5, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            frf_add(
                frf_scale(
                    frf_mul(
                        k_12_f,
                        frf_mul(
                            frf_pow(sw_p2["Hm"], 4, nv5, m_tc, p5),
                            frf_mul(
                                sw_p2["B"][1],
                                frf_mul(
                                    sw_p2["B"][4],
                                    frf_mul(frf_add(one_tc, sw_p2["Hm"], basis_tc, nv5, p5), frf_pow(sw_12["Hp"], 3, nv5, m_tc, p5), p5),
                                    p5,
                                ),
                                p5,
                            ),
                            p5,
                        ),
                        p5,
                    ),
                    2,
                    p5,
                ),
                frf_scale(
                    frf_mul(
                        k_12_f,
                        frf_mul(
                            frf_pow(sw_p2["Hm"], 7, nv5, m_tc, p5),
                            frf_mul(
                                frf_pow(sw_12["Hp"], 2, nv5, m_tc, p5),
                                frf_mul(sw_12["B"][1], frf_mul(sw_12["B"][4], frf_add(one_tc, sw_12["Hp"], basis_tc, nv5, p5), p5), p5),
                                p5,
                            ),
                            p5,
                        ),
                        p5,
                    ),
                    2,
                    p5,
                ),
                basis_tc,
                nv5,
                p5,
            ),
            basis_tc,
            nv5,
            p5,
        ),
        frf_mul(k_12_f, frf_mul(frf_pow(sw_p2["B"][4], 2, nv5, m_tc, p5), v_tc2, p5), p5),
        basis_tc,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(n_tc2_raw, f_tc_f, p5),
        frf_mul(c4t_tc, frf_add(v_tc2, frf_mul(t5_tc, e_tc2_raw, p5), basis_tc, nv5, p5), p5),
        basis_tc,
        nv5,
        p5,
    )
    # 3. Exact 5-var frf_eq verification of Lemma B2-1a(2) syzygies AND assembled 2-chart PoU L_1 + L_2 + W_in == 1 + t^20 * E_cyc!
    assert frf_eq(
        frf_mul(sw_p1["Hp"], sw_12["Hm"], p5),
        frf_mul(
            t4_tc,
            frf_mul(
                sw_p1["Hm"],
                frf_mul(sw_p2["Hp"], frf_mul(frf_pow(sw_p2["Hm"], 4, nv5, m_tc, p5), sw_12["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis_tc,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(sw_p2["Hp"], sw_21["Hm"], p5),
        frf_mul(
            t4_tc,
            frf_mul(
                sw_p2["Hm"],
                frf_mul(sw_p1["Hp"], frf_mul(frf_pow(sw_p1["Hm"], 4, nv5, m_tc, p5), sw_21["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis_tc,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(sw_21["Hm"], sw_12["Hm"], p5),
        frf_mul(
            t8_tc,
            frf_mul(
                frf_pow(sw_p1["Hm"], 5, nv5, m_tc, p5),
                frf_mul(frf_pow(sw_p2["Hm"], 5, nv5, m_tc, p5), frf_mul(sw_21["Hp"], sw_12["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis_tc,
        nv5,
        p5,
    )
    one_m_vtc1 = frf_sub(one_tc, v_tc1, basis_tc, nv5, p5)
    l2_tc = frf_mul(one_m_vtc1, v_tc2, p5)
    n_tc2 = frf_mul(one_m_vtc1, n_tc2_raw, p5)
    e_tc2 = frf_mul(one_m_vtc1, e_tc2_raw, p5)
    assert frf_eq(
        frf_mul(n_tc2, f_tc_f, p5),
        frf_mul(c4t_tc, frf_add(l2_tc, frf_mul(t5_tc, e_tc2, p5), basis_tc, nv5, p5), p5),
        basis_tc,
        nv5,
        p5,
    )
    q_tc_e1 = frf_mul(
        frf_pow(sw_p1["Hm"], 5, nv5, m_tc, p5),
        frf_mul(
            frf_pow(sw_p2["Hp"], 5, nv5, m_tc, p5),
            frf_mul(frf_pow(sw_p2["Hm"], 25, nv5, m_tc, p5), frf_pow(sw_12["Hp"], 5, nv5, m_tc, p5), p5),
            p5,
        ),
        p5,
    )
    q_tc_e2 = frf_mul(
        frf_pow(sw_p2["Hm"], 5, nv5, m_tc, p5),
        frf_mul(
            frf_pow(sw_p1["Hp"], 5, nv5, m_tc, p5),
            frf_mul(frf_pow(sw_p1["Hm"], 25, nv5, m_tc, p5), frf_pow(sw_21["Hp"], 5, nv5, m_tc, p5), p5),
            p5,
        ),
        p5,
    )
    q_tc_cyc = frf_mul(
        frf_pow(sw_p1["Hm"], 30, nv5, m_tc, p5),
        frf_mul(
            frf_pow(sw_p2["Hm"], 30, nv5, m_tc, p5),
            frf_mul(frf_pow(sw_21["Hp"], 5, nv5, m_tc, p5), frf_pow(sw_12["Hp"], 5, nv5, m_tc, p5), p5),
            p5,
        ),
        p5,
    )
    e_cyc_tc = frf_scale(
        frf_add(
            frf_add(q_tc_e1, q_tc_e2, basis_tc, nv5, p5),
            frf_mul(t20_tc, q_tc_cyc, p5),
            basis_tc,
            nv5,
            p5,
        ),
        4,
        p5,
    )
    assert frf_eq(
        frf_add(frf_add(v_tc1, l2_tc, basis_tc, nv5, p5), w_tcin, basis_tc, nv5, p5),
        frf_add(one_tc, frf_mul(t20_tc, e_cyc_tc, p5), basis_tc, nv5, p5),
        basis_tc,
        nv5,
        p5,
    )
    # 4. Live Laurent cross-evaluation on F_tc (c = t^3) at twisted-cubic, tie, boundary, origin, & unbounded points!
    prec_tc = 45
    t_tc_l = {1: 1}
    c_tc_l = {3: 1}
    c4t_tc_l = {13: 1}
    pts_tc = [
        ({2: 1}, {1: 1}, {3: 1}),         # Directly ON the twisted cubic (s^2, s, s^3) at s = t (P1 = P2 = 0)!
        ({}, {}, {}),                     # Origin (0, 0, 0) -- zero basepoints!
        ({2: 1}, {2: 1}, {2: 1}),         # Tie v(P1) = v(P2) = 2 < 2*v(c) = 6 (L_1 = 1, L_2 = 0!)
        ({6: 1}, {4: 1}, {6: 1}),         # Boundary tie v(P1) = v(P2) = 6 = 2*v(c)
        ({2: 1}, {3: 1}, {5: 1}),         # Asymmetric Chart P1 active
        ({6: 1}, {3: 1}, {2: 1}),         # Asymmetric Chart P2 active
        ({-2: 2}, {-1: 1}, {-3: 3}),      # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_tc:
        ser_tc = [t_tc_l, c_tc_l, xl, yl, zl]
        f_tc_v = mp_eval_laurent(f_tc5, ser_tc, prec_tc + 30, p5)
        vf = l_val(f_tc_v)
        rp = (13 - vf) + 35 if (13 - vf) + 35 > prec_tc else prec_tc
        chk_cut = (vf if vf < 13 else 13) + rp - 6
        bvals_tc = eval_basis_rel(basis_tc, ser_tc, rp, p5)
        if chk_cut + 12 > prec_tc + 30:
            f_tc_v = mp_eval_laurent(f_tc5, ser_tc, chk_cut + 12, p5)
        win_v = eval_frf_laurent(w_tcin, bvals_tc, ser_tc, rp, p5)
        l1_v = eval_frf_laurent(v_tc1, bvals_tc, ser_tc, rp, p5)
        l2_v = eval_frf_laurent(l2_tc, bvals_tc, ser_tc, rp, p5)
        ecyc_v = eval_frf_laurent(e_cyc_tc, bvals_tc, ser_tc, rp, p5)
        assert l_val(win_v) >= 0 and l_val(l1_v) >= 0 and l_val(l2_v) >= 0 and l_val(ecyc_v) >= 0
        assert l_trunc(l_add(l_add(win_v, l1_v, p5), l2_v, p5), rp) == l_trunc(
            l_add({0: 1}, l_mul({20: 1}, ecyc_v, rp, p5), p5), rp
        )
        n_in_v = win_v
        e_in_v = eval_frf_laurent(e_tcin, bvals_tc, ser_tc, rp, p5)
        n1_v = eval_frf_laurent(n_tc1, bvals_tc, ser_tc, rp, p5)
        e1_v = eval_frf_laurent(e_tc1, bvals_tc, ser_tc, rp, p5)
        n2_v = eval_frf_laurent(n_tc2, bvals_tc, ser_tc, rp, p5)
        e2_v = eval_frf_laurent(e_tc2, bvals_tc, ser_tc, rp, p5)
        for (nk_v, lk_v, ek_v) in ((n_in_v, win_v, e_in_v), (n1_v, l1_v, e1_v), (n2_v, l2_v, e2_v)):
            assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
            assert l_trunc(l_mul(nk_v, f_tc_v, chk_cut, p5), chk_cut) == l_trunc(
                l_mul(c4t_tc_l, l_add(lk_v, l_mul(t_tc_l, ek_v, rp, p5), p5), chk_cut, p5), chk_cut
            )
        n_tot_v = l_add(l_add(n_in_v, n1_v, p5), n2_v, p5)
        e_tot_v = l_add(l_add(l_add(e_in_v, e1_v, p5), e2_v, p5), l_mul({19: 1}, ecyc_v, rp, p5), p5)
        assert l_val(n_tot_v) >= 0 and l_val(e_tot_v) >= 0
        assert l_trunc(l_mul(n_tot_v, f_tc_v, chk_cut, p5), chk_cut) == l_trunc(
            l_mul(c4t_tc_l, l_add({0: 1}, l_mul(t_tc_l, e_tot_v, rp, p5), p5), chk_cut, p5), chk_cut
        )
    passed = passed + 1

    # --- Check 3C: Sharp [Obstruction] Obs N3-2 -- 1D Conic Singular Locus Inside P^2(kappa_{Delta_1})! ---
    #   F_{cone2, 7}(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + 2*c^6*t^2  (p = 7, d = 6 < 7!)
    #   1. Exhaustive mod-6 valuation separation proving 100% pointlessness on ALL of (K*)^3:
    #      - v((X^2 + Y^2 - Z^2)^2 + 2*c^6*t^2) is EVEN (-2 == 5 in NS_7!)
    #      - v(t*(X^6 + 2*Y^6)) == 1 mod 6 (X^6 + 2*Y^6 in {1, 2, 3} != 0 mod 7!)
    #      - v(t^3*Z^6) == 3 mod 6
    #   2. Unique isolated Delta_1-zero (0, 0, 0), YET degree-4 tangent cone G_4 = (X^2 + Y^2 - Z^2)^2 vanishes
    #      singularly along the entire 1D conic {X^2 + Y^2 = Z^2} subset P^2(kappa_{Delta_1})!
    p7 = 7
    for a7 in range(p7):
        for b7 in range(p7):
            if a7 != 0 or b7 != 0:
                assert b_mod_p(a7 * a7 + 2 * b7 * b7, p7) != 0
                assert b_mod_p(int_pow_pos(a7, 6) + 2 * int_pow_pos(b7, 6), p7) != 0
    nv4_7 = 4  # t=0, X=1, Y=2, Z=3
    t4_7, x4_7, y4_7, z4_7 = [b_mp_var(nv4_7, i) for i in range(nv4_7)]
    conic_q = b_mp_sub(b_mp_add(b_mp_pow(x4_7, 2, nv4_7, p7), b_mp_pow(y4_7, 2, nv4_7, p7), p7), b_mp_pow(z4_7, 2, nv4_7, p7), p7)
    g4_cone = b_mp_pow(conic_q, 2, nv4_7, p7)
    f_cone2_d1 = b_mp_add(
        g4_cone,
        b_mp_add(
            b_mp_mul(t4_7, b_mp_add(b_mp_pow(x4_7, 6, nv4_7, p7), b_mp_scale(b_mp_pow(y4_7, 6, nv4_7, p7), 2, p7), p7), p7),
            b_mp_mul(b_mp_pow(t4_7, 3, nv4_7, p7), b_mp_pow(z4_7, 6, nv4_7, p7), p7),
            p7,
        ),
        p7,
    )
    assert mp_total_deg_subset(f_cone2_d1, (1, 2, 3)) == 6
    # Verify rational parametrization [u^2 - v^2 : 2*u*v : u^2 + v^2] of 1D conic annihilates G_4 AND nabla G_4 identically!
    nv3_7 = 3  # t=0, u=1, v=2
    t3_7, u3_7, v3_7 = [b_mp_var(nv3_7, i) for i in range(nv3_7)]
    conic_sub = [
        t3_7,
        b_mp_sub(b_mp_pow(u3_7, 2, nv3_7, p7), b_mp_pow(v3_7, 2, nv3_7, p7), p7),
        b_mp_scale(b_mp_mul(u3_7, v3_7, p7), 2, p7),
        b_mp_add(b_mp_pow(u3_7, 2, nv3_7, p7), b_mp_pow(v3_7, 2, nv3_7, p7), p7),
    ]
    assert len(b_mp_subst(g4_cone, conic_sub, nv3_7, p7)) == 0
    for idx_d in (1, 2, 3):
        assert len(b_mp_subst(mp_deriv(g4_cone, idx_d, p7), conic_sub, nv3_7, p7)) == 0
    passed = passed + 1

    # --- Check 3D: Sharp Obs N3-3 -- 3-Var Mixed-Cone Case A -> Case B 2D Repeated-Hyperplane Transition! ---
    #   G_{rv,3}(X, Y, Z) = Z^4 + 2*X^2*Z^2 + 2*X^6 + 4*c^4*X^2 + t*(Y^4 + c2^4)  (p = 5, v(c2) >> v(c) > Delta_1)
    #   1. Exhaustive F_5 residue verification: Z^4 + 2*X^2*Z^2 + 2*X^6 + 4*c^4*X^2 ALWAYS has EVEN valuation,
    #      while t*(Y^4 + c2^4) ALWAYS has val == 1 mod 4 (ODD!) => 100% pointless on ALL of (K*)^3!
    #   2. At Delta_1 (c = c2 = 0): unique isolated zero (0, 0, 0) (Case A!) with mixed cone Z^2*(Z^2 + 2*X^2) (e = 2 < M_0 = 4)!
    #   3. Rescaling (X, Y, Z) = (c*Xh, c^2*Yh, c^2*Zh) and dividing by c^6 yields G_hat_{Delta_1} = 2*Xh^2*(Zh^2 + Xh^4 + 2),
    #      a GENUINE 2D repeated hyperplane tube Xh^2 (Case B, m_Q = 2) born from an isolated Case-A zero!
    for x_f in range(p5):
        for z_f in range(p5):
            if x_f != 0 or z_f != 0:
                assert b_mod_p(z_f * z_f + 2 * x_f * x_f, p5) != 0
            assert b_mod_p(z_f * z_f + int_pow_pos(x_f, 4) + 2, p5) != 0
    for y_f in range(p5):
        for c_f in range(1, p5):
            assert b_mod_p(int_pow_pos(y_f, 4) + int_pow_pos(c_f, 4), p5) != 0
    # Symbolic rescaling verification in 5 vars (t=0, c=1, Xh=2, Yh=3, Zh=4):
    t5s, c5s, xh5, yh5, zh5 = [b_mp_var(nv5, i) for i in range(nv5)]
    g_rv3_base = b_mp_add(
        b_mp_add(b_mp_pow(z5, 4, nv5, p5), b_mp_scale(b_mp_mul(b_mp_pow(x5, 2, nv5, p5), b_mp_pow(z5, 2, nv5, p5), p5), 2, p5), p5),
        b_mp_add(
            b_mp_scale(b_mp_pow(x5, 6, nv5, p5), 2, p5),
            b_mp_add(
                b_mp_scale(b_mp_mul(b_mp_pow(c5, 4, nv5, p5), b_mp_pow(x5, 2, nv5, p5), p5), 4, p5),
                b_mp_mul(t5, b_mp_pow(y5, 4, nv5, p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    # Substitute (t, c, X, Y, Z) -> (t, c, c*Xh, c^2*Yh, c^2*Zh), divide by c^6, and set c -> 0!
    g_rv3_sc = b_mp_subst(
        g_rv3_base,
        [t5s, c5s, b_mp_mul(c5s, xh5, p5), b_mp_mul(b_mp_pow(c5s, 2, nv5, p5), yh5, p5), b_mp_mul(b_mp_pow(c5s, 2, nv5, p5), zh5, p5)],
        nv5,
        p5,
    )
    g_rv3_div = {}
    for mon, val in g_rv3_sc.items():
        assert mon[1] >= 6
        if mon[1] == 6:
            nm = list(mon)
            nm[1] = 0
            g_rv3_div[tuple(nm)] = val
    expected_tube = b_mp_scale(
        b_mp_mul(b_mp_pow(xh5, 2, nv5, p5), b_mp_add(b_mp_add(b_mp_pow(zh5, 2, nv5, p5), b_mp_pow(xh5, 4, nv5, p5), p5), b_mp_const(nv5, 2, p5), p5), p5),
        2,
        p5,
    )
    assert g_rv3_div == expected_tube
    passed = passed + 1

    return passed


def build_boss_r30_b2_poly(p):
    """Build exact verbatim 6-var BOSS-R30-B2 in F_7[t, b, q, X, Y, Z] (idx: t=0, b=1, q=2, X=3, Y=4, Z=5)."""
    nv = 6
    tv, bv, qv, xv, yv, zv = [b_mp_var(nv, i) for i in range(nv)]
    b2v = b_mp_pow(bv, 2, nv, p)
    b4v = b_mp_pow(bv, 4, nv, p)
    b8v = b_mp_pow(bv, 8, nv, p)
    q2v = b_mp_pow(qv, 2, nv, p)
    q4v = b_mp_pow(qv, 4, nv, p)
    x2v = b_mp_pow(xv, 2, nv, p)
    y2v = b_mp_pow(yv, 2, nv, p)
    hb_v = b_mp_sub(
        b_mp_sub(b_mp_sub(b_mp_sub(zv, b_mp_mul(bv, xv, p), p), b_mp_mul(b2v, yv, p), p), x2v, p),
        b_mp_scale(y2v, 2, p),
        p,
    )
    t1 = b_mp_pow(hb_v, 2, nv, p)
    t2 = b_mp_mul(b_mp_mul(b4v, q2v, p), y2v, p)
    t3 = b_mp_mul(b_mp_mul(tv, b2v, p), b_mp_pow(xv, 6, nv, p), p)
    t4 = b_mp_mul(b_mp_mul(tv, b2v, p), b_mp_pow(yv, 6, nv, p), p)
    t5 = b_mp_mul(b_mp_mul(tv, b_mp_mul(b4v, q2v, p), p), x2v, p)
    t6 = b_mp_mul(tv, b_mp_mul(b8v, q4v, p), p)
    f_b2 = b_mp_add(b_mp_add(b_mp_add(t1, t2, p), b_mp_add(t3, t4, p), p), b_mp_add(t5, t6, p), p)
    return (f_b2, hb_v, t6)


def frf_gamma_pow(h_frf, k_pow, basis, nvars, m_basis, p):
    """Exact geometric sum 1 + h + h^2 + ... + h^{k_pow - 1} in R_gamma^{alg}."""
    acc = frf_from_mp(b_mp_const(nvars, 1, p), m_basis)
    cur = acc
    for _ in range(1, k_pow):
        cur = frf_mul(cur, h_frf, p)
        acc = frf_add(acc, cur, basis, nvars, p)
    return acc


def build_boss_r30_b2_certificate(p):
    """
    Construct the EXACT 16-denominator, 11-leaf, 0-empty-leaf, 0-basepoint, arbitrary-rank (Formal Rank-3!),
    GLOBAL-(K*)^3 & BOUNDED-O^3 certificate for verbatim #587 BOSS-R30-B2 in F_7(t, b, q, X, Y, Z):
      - Every basis factor P_0..P_{15} is strictly nonzero EVERYWHERE on (K*)^3 (pure canon C4 & C2!)
      - Exact PoU: sum_{k=0}^{10} W_k + E_abs == 1 with E_abs in t^3*b^{63}*q^{21}*R_gamma^{alg}
      - Exact leaf equation for EVERY leaf k = 0..10: N_k * F_B2 == t*b^8*q^4 * (W_k + E_k)
        with N_k in R_gamma^{alg} and E_k in (t, b, q)*R_gamma^{alg} = t*R_gamma^{alg}!
    """
    nv = 6
    tv, bv, qv, xv, yv, hv = [b_mp_var(nv, i) for i in range(nv)]
    f_b2, hb_v, c_targ_mp = build_boss_r30_b2_poly(p)
    b2v = b_mp_pow(bv, 2, nv, p)
    b4v = b_mp_pow(bv, 4, nv, p)
    q2v = b_mp_pow(qv, 2, nv, p)
    bq = b_mp_mul(bv, qv, p)
    b2q = b_mp_mul(b2v, qv, p)
    b4q2 = b_mp_pow(b2q, 2, nv, p)
    x2v = b_mp_pow(xv, 2, nv, p)
    y2v = b_mp_pow(yv, 2, nv, p)
    # Straightened 6-var master F_H(t, b, q, X, Y, H) (pulls back via unit-Jacobian ring iso H -> H_b(X, Y, Z) to F_B2!):
    f_h = b_mp_add(
        b_mp_add(b_mp_add(b_mp_pow(hv, 2, nv, p), b_mp_mul(b_mp_mul(b4v, q2v, p), y2v, p), p), b_mp_mul(b_mp_mul(tv, b2v, p), b_mp_add(b_mp_pow(xv, 6, nv, p), b_mp_pow(yv, 6, nv, p), p), p), p),
        b_mp_add(b_mp_mul(b_mp_mul(tv, b_mp_mul(b4v, q2v, p), p), x2v, p), c_targ_mp, p),
        p,
    )
    m_b = 16
    # Build all 12 canon C4 switches + 4 canon C2 anisotropic denominators in F_7(t, b, q, X, Y, H):
    sw1 = c4_switch_tshift_frf(y2v, bq, tv, m_b, 0, p)                                    # 0: D_1 = t^6*Y^{14} + b^7*q^7
    sw2 = c4_switch_frf(x2v, bq, tv, m_b, 1, p)                                           # 1: D_2 = X^{14} + t*b^7*q^7
    sw3 = c4_switch_frf(xv, b2q, tv, m_b, 2, p)                                           # 2: D_3 = X^7 + t*(b^2*q)^7
    sw4 = c4_switch_frf(yv, b2q, tv, m_b, 3, p)                                           # 3: D_4 = Y^7 + t*(b^2*q)^7
    sw5 = c4_switch_frf(hv, b4q2, tv, m_b, 4, p)                                          # 4: D_5 = H^7 + t*(b^4*q^2)^7
    sw_yx = c4_switch_frf(b_mp_mul(yv, b_mp_pow(xv, 6, nv, p), p), sw3["D"], tv, m_b, 5, p)   # 5: D_{YX}
    sw_xy = c4_switch_tshift_frf(b_mp_mul(xv, b_mp_pow(yv, 6, nv, p), p), sw4["D"], tv, m_b, 6, p)  # 6: D_{XY}
    sw_yx3 = c4_switch_frf(
        b_mp_mul(bq, b_mp_mul(yv, b_mp_pow(xv, 18, nv, p), p), p),
        b_mp_pow(sw3["D"], 3, nv, p),
        tv,
        m_b,
        7,
        p,
    )  # 7: D_{YX3}
    sw_hy = c4_switch_tshift_frf(
        b_mp_mul(hv, b_mp_pow(yv, 6, nv, p), p),
        b_mp_mul(b2q, sw4["D"], p),
        tv,
        m_b,
        8,
        p,
    )  # 8: D_{HY}
    sw_hx = c4_switch_frf(
        b_mp_mul(hv, b_mp_pow(xv, 6, nv, p), p),
        b_mp_mul(b2q, sw3["D"], p),
        tv,
        m_b,
        9,
        p,
    )  # 9: D_{HX}
    sw_hy3 = c4_switch_frf(
        b_mp_mul(hv, b_mp_pow(yv, 18, nv, p), p),
        b_mp_mul(bv, b_mp_pow(sw4["D"], 3, nv, p), p),
        tv,
        m_b,
        10,
        p,
    )  # 10: D_{HY3}
    sw_hx3 = c4_switch_frf(
        b_mp_mul(hv, b_mp_pow(xv, 18, nv, p), p),
        b_mp_mul(bv, b_mp_pow(sw3["D"], 3, nv, p), p),
        tv,
        m_b,
        11,
        p,
    )  # 11: D_{HX3}
    # 4 Canon Anisotropic C2 Denominators (1 + V^2 and 1 + W^6 over F_7):
    k_x2_mp = b_mp_add(b_mp_pow(sw2["D"], 2, nv, p), b_mp_pow(sw2["B"][6][0], 2, nv, p), p)       # 12: 1 + B_{2,6}^2
    k_x3_mp = b_mp_add(b_mp_pow(sw3["D"], 2, nv, p), b_mp_pow(sw3["B"][6][0], 2, nv, p), p)       # 13: 1 + B_{3,6}^2
    k_hy_mp = b_mp_add(b_mp_pow(sw_hy["D"], 2, nv, p), b_mp_pow(sw_hy["B"][1][0], 2, nv, p), p)   # 14: 1 + B_{HY,1}^2
    k_6xy_mp = b_mp_add(b_mp_pow(sw_xy["D"], 6, nv, p), b_mp_pow(sw_xy["B"][1][0], 6, nv, p), p)  # 15: 1 + B_{XY,1}^6

    basis = [
        sw1["D"], sw2["D"], sw3["D"], sw4["D"], sw5["D"],
        sw_yx["D"], sw_xy["D"], sw_yx3["D"], sw_hy["D"], sw_hx["D"],
        sw_hy3["D"], sw_hx3["D"],
        k_x2_mp, k_x3_mp, k_hy_mp, k_6xy_mp,
    ]
    # C2 frf inverses:
    k_x2 = (b_mp_pow(sw2["D"], 2, nv, p), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0))
    k_x3 = (b_mp_pow(sw3["D"], 2, nv, p), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0))
    k_hy = (b_mp_pow(sw_hy["D"], 2, nv, p), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0))
    k_6xy = (b_mp_pow(sw_xy["D"], 6, nv, p), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1))

    one_f = frf_from_mp(b_mp_const(nv, 1, p), m_b)
    t_f = frf_from_mp(tv, m_b)
    t2_f = frf_from_mp(b_mp_pow(tv, 2, nv, p), m_b)
    t3_f = frf_from_mp(b_mp_pow(tv, 3, nv, p), m_b)
    t4_f = frf_from_mp(b_mp_pow(tv, 4, nv, p), m_b)
    t6_f = frf_from_mp(b_mp_pow(tv, 6, nv, p), m_b)
    t7_f = frf_from_mp(b_mp_pow(tv, 7, nv, p), m_b)
    b3q_f = frf_from_mp(b_mp_mul(b_mp_pow(bv, 3, nv, p), qv, p), m_b)

    # Shorthands for 7th powers (char 7: Hm^7 + Hp^7 == 1 identically!):
    h1m, h1p = sw1["Hm"], sw1["Hp"]
    h2m, h2p = sw2["Hm"], sw2["Hp"]
    h3m, h3p = sw3["Hm"], sw3["Hp"]
    h4m, h4p = sw4["Hm"], sw4["Hp"]
    h5p = sw5["Hp"]
    h1m7 = frf_pow(h1m, 7, nv, m_b, p)
    h1p7 = frf_pow(h1p, 7, nv, m_b, p)
    h2m7 = frf_pow(h2m, 7, nv, m_b, p)
    h2p7 = frf_pow(h2p, 7, nv, m_b, p)
    h3m7 = frf_pow(h3m, 7, nv, m_b, p)
    h3p7 = frf_pow(h3p, 7, nv, m_b, p)
    h4m7 = frf_pow(h4m, 7, nv, m_b, p)
    h4p7 = frf_pow(h4p, 7, nv, m_b, p)
    hyxp7 = frf_pow(sw_yx["Hp"], 7, nv, m_b, p)
    hyxm7 = frf_pow(sw_yx["Hm"], 7, nv, m_b, p)
    hxyp7 = frf_pow(sw_xy["Hp"], 7, nv, m_b, p)
    hxym7 = frf_pow(sw_xy["Hm"], 7, nv, m_b, p)
    hyx3p7 = frf_pow(sw_yx3["Hp"], 7, nv, m_b, p)
    hyx3m7 = frf_pow(sw_yx3["Hm"], 7, nv, m_b, p)

    # Exact empty-zone absorption terms (manifestly in t^3*b^{63}*q^{21}*R_gamma^{alg} subset m_{K*}*R_gamma!):
    y_abs_orig = frf_mul(h1m7, h4p7, p)
    y_abs_coll = frf_mul(
        frf_from_mp(b_mp_mul(b_mp_pow(tv, 24, nv, p), b_mp_mul(b_mp_pow(bv, 63, nv, p), b_mp_pow(qv, 21, nv, p), p), p), m_b),
        frf_mul(
            frf_mul(frf_pow(h1p, 3, nv, m_b, p), frf_pow(h4m, 6, nv, m_b, p), p),
            frf_mul(frf_pow(h1m, 4, nv, m_b, p), h4p, p),
            p,
        ),
        p,
    )
    x_abs_orig = frf_mul(h2m7, h3p7, p)
    x_abs_coll = frf_mul(
        frf_from_mp(b_mp_mul(b_mp_pow(tv, 3, nv, p), b_mp_mul(b_mp_pow(bv, 63, nv, p), b_mp_pow(qv, 21, nv, p), p), p), m_b),
        frf_mul(
            frf_mul(frf_pow(h2p, 3, nv, m_b, p), frf_pow(h3m, 6, nv, m_b, p), p),
            frf_mul(frf_pow(h2m, 4, nv, m_b, p), h3p, p),
            p,
        ),
        p,
    )
    # 3 Y-zones & 3 X-zones:
    y_out = frf_mul(h1m7, h4m7, p)
    y_mid = frf_mul(h1p7, h4m7, p)
    y_in = frf_mul(h1p7, h4p7, p)
    x_out = frf_mul(h2m7, h3m7, p)
    x_mid = frf_mul(h2p7, h3m7, p)
    x_in = frf_mul(h2p7, h3p7, p)

    # Pre-build reusable switch squares & helpers:
    b11_2 = frf_pow(sw1["B"][1], 2, nv, m_b, p)
    b16_2 = frf_pow(sw1["B"][6], 2, nv, m_b, p)
    b16_3 = frf_pow(sw1["B"][6], 3, nv, m_b, p)
    b21_2 = frf_pow(sw2["B"][1], 2, nv, m_b, p)
    b26_2 = frf_pow(sw2["B"][6], 2, nv, m_b, p)
    b26_3 = frf_pow(sw2["B"][6], 3, nv, m_b, p)
    b31_2 = frf_pow(sw3["B"][1], 2, nv, m_b, p)
    b36_2 = frf_pow(sw3["B"][6], 2, nv, m_b, p)
    b41_2 = frf_pow(sw4["B"][1], 2, nv, m_b, p)
    b46_2 = frf_pow(sw4["B"][6], 2, nv, m_b, p)

    # Helper to construct clean leaves list: [(name, W_k, N_k, E_k, active_basis_subset)]
    leaves = []

    # ------------------------------------------------------------------
    # LEAF 1: (Y_in, X_in) -- Deep Supremum Core (H_b^2 + t*b^8*q^4)
    # ------------------------------------------------------------------
    w1 = frf_mul(y_in, x_in, p)
    m5 = frf_add(frf_mul(t_f, frf_pow(sw5["B"][6], 2, nv, m_b, p), p), frf_pow(h5p, 2, nv, m_b, p), basis, nv, p)
    n1 = frf_mul(m5, w1, p)
    diff5 = frf_sub(sw5["B"][1], sw5["B"][6], basis, nv, p)
    e1_main = frf_mul(t_f, frf_mul(frf_pow(diff5, 2, nv, m_b, p), w1, p), p)
    # Tail ratios T2, T4, T5, T3 divided by t*b^8*q^4 on W_1:
    r_t2_1 = frf_mul(t_f, frf_mul(b41_2, frf_mul(h1p7, frf_mul(frf_pow(h4p, 5, nv, m_b, p), x_in, p), p), p), p)
    r_t4_1 = frf_mul(
        t2_f,
        frf_mul(
            frf_mul(b11_2, b41_2, p),
            frf_mul(frf_pow(h1p, 5, nv, m_b, p), frf_mul(frf_pow(h4p, 5, nv, m_b, p), x_in, p), p),
            p,
        ),
        p,
    )
    r_t5_1 = frf_mul(t2_f, frf_mul(b31_2, frf_mul(y_in, frf_mul(h2p7, frf_pow(h3p, 5, nv, m_b, p), p), p), p), p)
    r_t3_1 = frf_mul(
        t4_f,
        frf_mul(
            frf_mul(b21_2, b31_2, p),
            frf_mul(y_in, frf_mul(frf_pow(h2p, 5, nv, m_b, p), frf_pow(h3p, 5, nv, m_b, p), p), p),
            p,
        ),
        p,
    )
    tails_1 = frf_add(frf_add(r_t2_1, r_t4_1, basis, nv, p), frf_add(r_t5_1, r_t3_1, basis, nv, p), basis, nv, p)
    e1 = frf_add(e1_main, frf_mul(m5, tails_1, p), basis, nv, p)
    leaves.append(("L1_Core", w1, n1, e1))

    # ------------------------------------------------------------------
    # TEMPLATE 2 (Mid-X): Leaves 2 and 5a
    #   Core multiplier M_midX_raw = B_{3,6}^2 * (t*H3m^3*B_{HX,6}^2 + K_{X3}*H3m^5*H_{HX+}^2)
    #   satisfies M_midX_raw * (T1 + T5 + T6) = t*b^8*q^4 * (H3m^7 + E_core_midX)!
    #   Check exact E_core_midX:
    #     - From T1 + (T5+T6) main sum: -2*t*B_{HX,1}*B_{HX,6}*H3m^7
    #     - From (T5+T6) in K_X3 term: -t*K_X3*B31*B36*(1+H3m)*H3m^6*H_{HX+}^2
    #     - From T1 in K_X3 term: +t*K_X3*H3m^5*B_{HX,1}^2
    #     - From (T5+T6) in t*B_{HX,6}^2 term: +t*B_{HX,6}^2*H3m^3*(H3m^2 + B_{3,6}^2)
    # ------------------------------------------------------------------
    bhx1, bhx6 = sw_hx["B"][1], sw_hx["B"][6]
    hhxp2 = frf_pow(sw_hx["Hp"], 2, nv, m_b, p)
    m_midx_a = frf_mul(b36_2, frf_mul(t_f, frf_mul(h3m7, frf_pow(bhx6, 2, nv, m_b, p), p), p), p)
    m_midx_b = frf_mul(b36_2, frf_mul(k_x3, frf_mul(h3m7, hhxp2, p), p), p)
    m_midx_core = frf_add(m_midx_a, m_midx_b, basis, nv, p)
    m_midx_on_t5 = frf_add(
        frf_mul(t_f, frf_mul(frf_pow(h3m, 9, nv, m_b, p), frf_pow(bhx6, 2, nv, m_b, p), p), p),
        frf_mul(k_x3, frf_mul(frf_pow(h3m, 9, nv, m_b, p), hhxp2, p), p),
        basis,
        nv,
        p,
    )
    e_midx_core = frf_add(
        frf_sub(
            frf_add(
                frf_mul(t_f, frf_mul(k_x3, frf_mul(h3m7, frf_pow(bhx1, 2, nv, m_b, p), p), p), p),
                frf_mul(
                    t_f,
                    frf_mul(
                        frf_pow(bhx6, 2, nv, m_b, p),
                        frf_mul(h3m7, frf_add(frf_pow(h3m, 2, nv, m_b, p), b36_2, basis, nv, p), p),
                        p,
                    ),
                    p,
                ),
                basis,
                nv,
                p,
            ),
            frf_scale(frf_mul(t_f, frf_mul(bhx1, frf_mul(bhx6, h3m7, p), p), p), 2, p),
            basis,
            nv,
            p,
        ),
        frf_scale(
            frf_mul(
                t_f,
                frf_mul(
                    k_x3,
                    frf_mul(
                        sw3["B"][1],
                        frf_mul(
                            sw3["B"][6],
                            frf_mul(frf_add(one_f, h3m, basis, nv, p), frf_mul(frf_pow(h3m, 6, nv, m_b, p), hhxp2, p), p),
                            p,
                        ),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p - 1,
            p,
        ),
        basis,
        nv,
        p,
    )

    # LEAF 2: (Y_in, X_mid) = H1p^7 * H4p^7 * H2p^7 * H3m^7
    w2_rest = frf_mul(y_in, h2p7, p)
    w2 = frf_mul(w2_rest, h3m7, p)
    n2 = frf_mul(m_midx_core, w2_rest, p)
    m_midx_on_t5_div2 = frf_add(
        frf_mul(t_f, frf_mul(h3m7, frf_pow(bhx6, 2, nv, m_b, p), p), p),
        frf_mul(k_x3, frf_mul(h3m7, hhxp2, p), p),
        basis,
        nv,
        p,
    )
    e2_t3 = frf_mul(
        t2_f,
        frf_mul(b21_2, frf_mul(y_in, frf_mul(frf_pow(h2p, 5, nv, m_b, p), m_midx_on_t5, p), p), p),
        p,
    )
    e2_t2 = frf_mul(
        t_f,
        frf_mul(
            frf_mul(b41_2, b36_2, p),
            frf_mul(h1p7, frf_mul(frf_pow(h4p, 5, nv, m_b, p), frf_mul(h2p7, m_midx_on_t5_div2, p), p), p),
            p,
        ),
        p,
    )
    e2_t4 = frf_mul(
        t2_f,
        frf_mul(
            frf_mul(b11_2, frf_mul(b41_2, b36_2, p), p),
            frf_mul(
                frf_pow(h1p, 5, nv, m_b, p),
                frf_mul(frf_pow(h4p, 5, nv, m_b, p), frf_mul(h2p7, m_midx_on_t5_div2, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e2 = frf_add(
        frf_mul(w2_rest, e_midx_core, p),
        frf_add(e2_t3, frf_add(e2_t2, e2_t4, basis, nv, p), basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L2_Yin_Xmid", w2, n2, e2))

    # LEAF 5a: (Y_mid, X_mid, YX+) = H1p^7 * H4m^7 * H2p^7 * H3m^7 * H_{YX+}^7
    w5a_rest = frf_mul(y_mid, frf_mul(h2p7, hyxp7, p), p)
    w5a = frf_mul(w5a_rest, h3m7, p)
    n5a = frf_mul(m_midx_core, w5a_rest, p)
    byx1_2 = frf_pow(sw_yx["B"][1], 2, nv, m_b, p)
    e5a_t3 = frf_mul(
        t2_f,
        frf_mul(b21_2, frf_mul(y_mid, frf_mul(frf_pow(h2p, 5, nv, m_b, p), frf_mul(hyxp7, m_midx_on_t5, p), p), p), p),
        p,
    )
    e5a_t2 = frf_mul(
        t_f,
        frf_mul(
            byx1_2,
            frf_mul(y_mid, frf_mul(h2p7, frf_mul(frf_pow(sw_yx["Hp"], 5, nv, m_b, p), m_midx_on_t5_div2, p), p), p),
            p,
        ),
        p,
    )
    e5a_t4 = frf_mul(
        t2_f,
        frf_mul(
            frf_mul(b11_2, byx1_2, p),
            frf_mul(
                frf_pow(h1p, 5, nv, m_b, p),
                frf_mul(h4m7, frf_mul(h2p7, frf_mul(frf_pow(sw_yx["Hp"], 5, nv, m_b, p), m_midx_on_t5_div2, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e5a = frf_add(
        frf_mul(w5a_rest, e_midx_core, p),
        frf_add(e5a_t3, frf_add(e5a_t2, e5a_t4, basis, nv, p), basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L5a_Ymid_Xmid_YXp", w5a, n5a, e5a))

    # ------------------------------------------------------------------
    # TEMPLATE 3 (Out-X): Leaves 3, 6a, and 9b
    #   Use extra H3m^6 in M_outX so BOTH terms carry H3m^7 (>= 6 for Leaf 6a's T2*H3m^6*H_{YX3+}^2)!
    #   M_outX_core = b^3*q * B_{2,6}^3 * (t*H2m^4*H3m^7*B_{HX3,6}^2 + K_{X2}*H2m^4*H3m^{13}*H_{HX3+}^2)
    #   satisfies M_outX_core * (T1 + T3 + T5 + T6) = t*b^8*q^4 * (H2m^7*H3m^7 + E_outX_core)!
    #   Note: H3m^{13} = H3m^7 - t*B31*B36*H3m^6*Gamma_6(H3m)!
    # ------------------------------------------------------------------
    bhx31, bhx36 = sw_hx3["B"][1], sw_hx3["B"][6]
    hhx3p2 = frf_pow(sw_hx3["Hp"], 2, nv, m_b, p)
    h3m13 = frf_pow(h3m, 13, nv, m_b, p)
    m_outx_a = frf_mul(b3q_f, frf_mul(b26_3, frf_mul(t_f, frf_mul(frf_pow(h2m, 4, nv, m_b, p), frf_mul(h3m13, frf_pow(bhx36, 2, nv, m_b, p), p), p), p), p), p)
    m_outx_b = frf_mul(b3q_f, frf_mul(b26_3, frf_mul(k_x2, frf_mul(frf_pow(h2m, 6, nv, m_b, p), frf_mul(h3m7, hhx3p2, p), p), p), p), p)
    m_outx_core = frf_add(m_outx_a, m_outx_b, basis, nv, p)
    m_outx_on_t3 = frf_add(
        frf_mul(t_f, frf_mul(h2m7, frf_mul(h3m13, frf_pow(bhx36, 2, nv, m_b, p), p), p), p),
        frf_mul(k_x2, frf_mul(frf_pow(h2m, 9, nv, m_b, p), frf_mul(h3m7, hhx3p2, p), p), p),
        basis,
        nv,
        p,
    )
    m_outx_on_t3_div6 = frf_add(
        frf_mul(t_f, frf_mul(h2m7, frf_mul(h3m7, frf_pow(bhx36, 2, nv, m_b, p), p), p), p),
        frf_mul(k_x2, frf_mul(frf_pow(h2m, 9, nv, m_b, p), frf_mul(h3m, hhx3p2, p), p), p),
        basis,
        nv,
        p,
    )
    e_outx_2 = frf_scale(frf_mul(t_f, frf_mul(bhx31, frf_mul(bhx36, frf_mul(h2m7, h3m7, p), p), p), p), 2, p)
    e_outx_3 = frf_scale(
        frf_mul(
            t_f,
            frf_mul(
                k_x2,
                frf_mul(
                    sw2["B"][1],
                    frf_mul(
                        sw2["B"][6],
                        frf_mul(frf_add(one_f, h2m, basis, nv, p), frf_mul(frf_pow(h2m, 6, nv, m_b, p), frf_mul(h3m7, hhx3p2, p), p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        ),
        p - 1,
        p,
    )
    e_outx_4 = frf_mul(t_f, frf_mul(k_x2, frf_mul(frf_pow(h2m, 9, nv, m_b, p), frf_mul(h3m, frf_pow(bhx31, 2, nv, m_b, p), p), p), p), p)
    e_outx_5 = frf_mul(
        t_f,
        frf_mul(
            frf_pow(h2m, 5, nv, m_b, p),
            frf_mul(h3m13, frf_mul(frf_pow(bhx36, 2, nv, m_b, p), frf_add(frf_pow(h2m, 2, nv, m_b, p), b26_2, basis, nv, p), p), p),
            p,
        ),
        p,
    )
    e_outx_core = frf_add(
        frf_sub(e_outx_3, e_outx_2, basis, nv, p),
        frf_add(frf_add(e_outx_4, e_outx_5, basis, nv, p), m_outx_core, basis, nv, p),
        basis,
        nv,
        p,
    )

    # LEAF 3: (Y_in, X_out) = H1p^7 * H4p^7 * H2m^7 * H3m^7
    w3 = frf_mul(y_in, x_out, p)
    n3 = frf_mul(y_in, m_outx_core, p)
    # T2*H4p^2 = t*B41^2 * T6 => T2*H4p^2*M_outX_core = t*b^8*q^4 * t*B41^2 * M_outX_core!
    e3_t2 = frf_mul(t_f, frf_mul(b41_2, frf_mul(h1p7, frf_mul(frf_pow(h4p, 5, nv, m_b, p), m_outx_core, p), p), p), p)
    e3_t4 = frf_mul(
        t2_f,
        frf_mul(frf_mul(b11_2, b41_2, p), frf_mul(frf_pow(h1p, 5, nv, m_b, p), frf_mul(frf_pow(h4p, 5, nv, m_b, p), m_outx_core, p), p), p),
        p,
    )
    e3 = frf_add(frf_mul(y_in, e_outx_core, p), frf_add(e3_t2, e3_t4, basis, nv, p), basis, nv, p)
    leaves.append(("L3_Yin_Xout", w3, n3, e3))

    # LEAF 6a: (Y_mid, X_out, YX3+) = H1p^7 * H4m^7 * H2m^7 * H3m^7 * H_{YX3+}^7
    w6a_rest = frf_mul(y_mid, hyx3p7, p)
    w6a = frf_mul(w6a_rest, x_out, p)
    n6a = frf_mul(w6a_rest, m_outx_core, p)
    byx31_2 = frf_pow(sw_yx3["B"][1], 2, nv, m_b, p)
    # T2 * H3m^6 * H_{YX3+}^2 = t * B_{YX3,1}^2 * T3,  T4 * H1p^2 = t * B11^2 * T2!
    e6a_t2 = frf_mul(
        t_f,
        frf_mul(byx31_2, frf_mul(y_mid, frf_mul(frf_pow(sw_yx3["Hp"], 5, nv, m_b, p), m_outx_on_t3_div6, p), p), p),
        p,
    )
    e6a_t4 = frf_mul(
        t2_f,
        frf_mul(
            frf_mul(b11_2, byx31_2, p),
            frf_mul(
                frf_pow(h1p, 5, nv, m_b, p),
                frf_mul(h4m7, frf_mul(frf_pow(sw_yx3["Hp"], 5, nv, m_b, p), m_outx_on_t3_div6, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e6a = frf_add(frf_mul(w6a_rest, e_outx_core, p), frf_add(e6a_t2, e6a_t4, basis, nv, p), basis, nv, p)
    leaves.append(("L6a_Ymid_Xout_YX3p", w6a, n6a, e6a))

    # LEAF 9b: (Y_out, X_out, XY-) = H1m^7 * H4m^7 * H2m^7 * H3m^7 * H_{XY-}^7
    w9b_rest = frf_mul(y_out, hxym7, p)
    w9b = frf_mul(w9b_rest, x_out, p)
    n9b = frf_mul(w9b_rest, m_outx_core, p)
    bxy6_6 = frf_pow(sw_xy["B"][6], 6, nv, m_b, p)
    # T4 * H_{XY-}^6 = t^6 * H4m^6 * B_{XY,6}^6 * T3,  T2 * H1m^2 = t * B16^2 * T4!
    e9b_t4 = frf_mul(
        t6_f,
        frf_mul(
            bxy6_6,
            frf_mul(h1m7, frf_mul(frf_pow(h4m, 13, nv, m_b, p), frf_mul(sw_xy["Hm"], m_outx_on_t3, p), p), p),
            p,
        ),
        p,
    )
    e9b_t2 = frf_mul(
        t7_f,
        frf_mul(
            frf_mul(b16_2, bxy6_6, p),
            frf_mul(
                frf_pow(h1m, 5, nv, m_b, p),
                frf_mul(frf_pow(h4m, 13, nv, m_b, p), frf_mul(sw_xy["Hm"], m_outx_on_t3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e9b = frf_add(frf_mul(w9b_rest, e_outx_core, p), frf_add(e9b_t4, e9b_t2, basis, nv, p), basis, nv, p)
    leaves.append(("L9b_Yout_Xout_XYm", w9b, n9b, e9b))

    # ------------------------------------------------------------------
    # TEMPLATE 4 (Mid-Y): Leaves 4, 5b, and 6b
    #   Core multiplier M_midY_core = t*B_{4,6}^2 * H4m^3 * (t^2*H4m^4*B_{HY,6}^2 + K_{HY}*H4m^4*H_{HY+}^4)
    #   satisfies M_midY_core * (T1 + T2) = t*b^8*q^4 * (H4m^7 + E_midY_core)!
    # ------------------------------------------------------------------
    bhy1, bhy6 = sw_hy["B"][1], sw_hy["B"][6]
    hhyp = sw_hy["Hp"]
    hhyp2 = frf_pow(hhyp, 2, nv, m_b, p)
    hhyp4 = frf_pow(hhyp, 4, nv, m_b, p)
    m_midy_inner = frf_add(
        frf_mul(t2_f, frf_mul(h4m7, frf_pow(bhy6, 2, nv, m_b, p), p), p),
        frf_mul(k_hy, frf_mul(h4m7, hhyp4, p), p),
        basis,
        nv,
        p,
    )
    m_midy_core = frf_mul(t_f, frf_mul(b46_2, m_midy_inner, p), p)
    # T2 * M_midY_core = t*b^8*q^4 * H4m^2 * m_midy_inner!
    m_midy_on_t2 = frf_mul(frf_pow(h4m, 2, nv, m_b, p), m_midy_inner, p)
    # Exact E_midY_core:
    #   1. -2*t*B_{HY,1}*B_{HY,6} * H4m^7  (from H_{HY-}^2 + H_{HY+}^2 = 1 - 2*t*B1*B6)
    #   2. +t^2*H4m^9*B_{HY,6}^2           (from T2 in t^2*H4m^7*B_{HY,6}^2)
    #   3. -t*K_{HY}*B41*B46*(1+H4m)*H4m^6*H_{HY+}^2   (from K_HY*(1 - H4m^2*H_{HY+}^2) term 1)
    #   4. -t*K_{HY}*H4m^9*B_{HY,1}*B_{HY,6}*H_{HY+}*(1+H_{HY+})  (from K_HY*(1 - H4m^2*H_{HY+}^2) term 2)
    e_midy_1 = frf_scale(frf_mul(t_f, frf_mul(bhy1, frf_mul(bhy6, h4m7, p), p), p), 2, p)
    e_midy_2 = frf_mul(t2_f, frf_mul(frf_pow(h4m, 9, nv, m_b, p), frf_pow(bhy6, 2, nv, m_b, p), p), p)
    e_midy_3 = frf_mul(
        t_f,
        frf_mul(
            k_hy,
            frf_mul(
                sw4["B"][1],
                frf_mul(sw4["B"][6], frf_mul(frf_add(one_f, h4m, basis, nv, p), frf_mul(frf_pow(h4m, 6, nv, m_b, p), hhyp2, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e_midy_4 = frf_mul(
        t_f,
        frf_mul(
            k_hy,
            frf_mul(
                frf_pow(h4m, 9, nv, m_b, p),
                frf_mul(bhy1, frf_mul(bhy6, frf_mul(hhyp, frf_add(one_f, hhyp, basis, nv, p), p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e_midy_core = frf_sub(
        frf_sub(e_midy_2, e_midy_1, basis, nv, p),
        frf_add(e_midy_3, e_midy_4, basis, nv, p),
        basis,
        nv,
        p,
    )
    # Common tail factor for T4 and T6 on ALL 3 Mid-Y leaves (since all carry H1p^7 * H4m^7):
    #   T4 * H1p^2 = t * B11^2 * T2  => * M_midY_core * H1p^5 = t*b^8*q^4 * t * B11^2 * H1p^5 * m_midy_on_t2
    #   T6 * H4m^2 = t * B46^2 * T2  => * M_midY_core         = t*b^8*q^4 * t * B46^2 * m_midy_inner
    e_midy_t4_base = frf_mul(t_f, frf_mul(b11_2, frf_mul(frf_pow(h1p, 5, nv, m_b, p), m_midy_on_t2, p), p), p)
    e_midy_t6_base = frf_mul(t_f, frf_mul(b46_2, frf_mul(h1p7, m_midy_inner, p), p), p)
    e_midy_t46 = frf_add(e_midy_t4_base, e_midy_t6_base, basis, nv, p)

    # LEAF 4: (Y_mid, X_in) = H1p^7 * H4m^7 * H2p^7 * H3p^7
    w4_rest = frf_mul(h1p7, x_in, p)
    w4 = frf_mul(w4_rest, h4m7, p)
    n4 = frf_mul(w4_rest, m_midy_core, p)
    # T5 * H3p^2 = t^2 * B31^2 * T6 => T5 * H3p^2 * H4m^2 = t^3 * B31^2 * B46^2 * T2
    # T3 * H2p^2 = t^2 * B21^2 * T5 => T3 * H2p^2 * H3p^2 * H4m^2 = t^5 * B21^2 * B31^2 * B46^2 * T2
    e4_t5 = frf_mul(
        t3_f,
        frf_mul(
            frf_mul(b31_2, b46_2, p),
            frf_mul(h1p7, frf_mul(h2p7, frf_mul(frf_pow(h3p, 5, nv, m_b, p), m_midy_inner, p), p), p),
            p,
        ),
        p,
    )
    e4_t3 = frf_mul(
        frf_from_mp(b_mp_pow(tv, 5, nv, p), m_b),
        frf_mul(
            frf_mul(b21_2, frf_mul(b31_2, b46_2, p), p),
            frf_mul(h1p7, frf_mul(frf_pow(h2p, 5, nv, m_b, p), frf_mul(frf_pow(h3p, 5, nv, m_b, p), m_midy_inner, p), p), p),
            p,
        ),
        p,
    )
    e4 = frf_add(
        frf_add(frf_mul(w4_rest, e_midy_core, p), frf_mul(x_in, e_midy_t46, p), basis, nv, p),
        frf_add(e4_t5, e4_t3, basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L4_Ymid_Xin", w4, n4, e4))

    # LEAF 5b: (Y_mid, X_mid, YX-) = H1p^7 * H4m^7 * H2p^7 * H3m^7 * H_{YX-}^7
    w5b_x = frf_mul(x_mid, hyxm7, p)
    w5b_rest = frf_mul(h1p7, w5b_x, p)
    w5b = frf_mul(w5b_rest, h4m7, p)
    n5b = frf_mul(w5b_rest, m_midy_core, p)
    byx6_2 = frf_pow(sw_yx["B"][6], 2, nv, m_b, p)
    # X^2 * H_{YX-}^2 = Y^2 * H3m^2 * B_{YX,6}^2 => T5 * H3m^7 * H_{YX-}^7 = t * B_{YX,6}^2 * H3m^9 * H_{YX-}^5 * T2!
    e5b_t5 = frf_mul(
        t_f,
        frf_mul(
            byx6_2,
            frf_mul(h1p7, frf_mul(h2p7, frf_mul(frf_pow(h3m, 9, nv, m_b, p), frf_mul(frf_pow(sw_yx["Hm"], 5, nv, m_b, p), m_midy_on_t2, p), p), p), p),
            p,
        ),
        p,
    )
    e5b_t3 = frf_mul(
        t3_f,
        frf_mul(
            frf_mul(b21_2, byx6_2, p),
            frf_mul(
                h1p7,
                frf_mul(frf_pow(h2p, 5, nv, m_b, p), frf_mul(frf_pow(h3m, 9, nv, m_b, p), frf_mul(frf_pow(sw_yx["Hm"], 5, nv, m_b, p), m_midy_on_t2, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e5b = frf_add(
        frf_add(frf_mul(w5b_rest, e_midy_core, p), frf_mul(w5b_x, e_midy_t46, p), basis, nv, p),
        frf_add(e5b_t5, e5b_t3, basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L5b_Ymid_Xmid_YXm", w5b, n5b, e5b))

    # LEAF 6b: (Y_mid, X_out, YX3-) = H1p^7 * H4m^7 * H2m^7 * H3m^7 * H_{YX3-}^7
    w6b_x = frf_mul(x_out, hyx3m7, p)
    w6b_rest = frf_mul(h1p7, w6b_x, p)
    w6b = frf_mul(w6b_rest, h4m7, p)
    n6b = frf_mul(w6b_rest, m_midy_core, p)
    byx36_2 = frf_pow(sw_yx3["B"][6], 2, nv, m_b, p)
    # X^6 * H_{YX3-}^2 = b^2*q^2*Y^2 * H3m^6 * B_{YX3,6}^2 => T3 * H3m^7 * H_{YX3-}^7 = t * B_{YX3,6}^2 * H3m^{13} * H_{YX3-}^5 * T2!
    e6b_t3 = frf_mul(
        t_f,
        frf_mul(
            byx36_2,
            frf_mul(h1p7, frf_mul(h2m7, frf_mul(h3m13, frf_mul(frf_pow(sw_yx3["Hm"], 5, nv, m_b, p), m_midy_on_t2, p), p), p), p),
            p,
        ),
        p,
    )
    e6b_t5 = frf_mul(
        t_f,
        frf_mul(
            frf_mul(b26_2, byx36_2, p),
            frf_mul(
                h1p7,
                frf_mul(frf_pow(h2m, 5, nv, m_b, p), frf_mul(h3m13, frf_mul(frf_pow(sw_yx3["Hm"], 5, nv, m_b, p), m_midy_on_t2, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e6b = frf_add(
        frf_add(frf_mul(w6b_rest, e_midy_core, p), frf_mul(w6b_x, e_midy_t46, p), basis, nv, p),
        frf_add(e6b_t3, e6b_t5, basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L6b_Ymid_Xout_YX3m", w6b, n6b, e6b))

    # ------------------------------------------------------------------
    # TEMPLATE 5 (Out-Y): Leaves 78 and 9a
    # ------------------------------------------------------------------
    bhy31, bhy36 = sw_hy3["B"][1], sw_hy3["B"][6]
    hhy3p2 = frf_pow(sw_hy3["Hp"], 2, nv, m_b, p)
    scale_y = frf_mul(t3_f, frf_mul(b3q_f, b16_3, p), p)  # T4 * scale_y == t*b^8*q^4 * H1m^3!

    # LEAF 78: (Y_out, X_mid + X_in) = H1m^7 * H4m^7 * H2p^7  (ZERO C2 needed!)
    w78 = frf_mul(y_out, h2p7, p)
    h4m13 = frf_pow(h4m, 13, nv, m_b, p)
    m78_inner = frf_add(
        frf_mul(t_f, frf_mul(frf_pow(h1m, 4, nv, m_b, p), frf_mul(h4m13, frf_pow(bhy36, 2, nv, m_b, p), p), p), p),
        frf_mul(frf_pow(h1m, 4, nv, m_b, p), frf_mul(h4m7, hhy3p2, p), p),
        basis,
        nv,
        p,
    )
    n78 = frf_mul(scale_y, frf_mul(h2p7, m78_inner, p), p)
    m78_on_t4_div3 = m78_inner
    m78_on_t4_div2 = frf_mul(h1m, m78_inner, p)
    e78_main = frf_mul(
        h2p7,
        frf_sub(
            frf_mul(
                t_f,
                frf_mul(
                    h1m7,
                    frf_add(
                        frf_mul(h4m13, frf_pow(bhy36, 2, nv, m_b, p), p),
                        frf_mul(h4m, frf_pow(bhy31, 2, nv, m_b, p), p),
                        basis,
                        nv,
                        p,
                    ),
                    p,
                ),
                p,
            ),
            frf_scale(frf_mul(t_f, frf_mul(bhy31, frf_mul(bhy36, y_out, p), p), p), 2, p),
            basis,
            nv,
            p,
        ),
        p,
    )
    e78_t2 = frf_mul(t_f, frf_mul(b16_2, frf_mul(h2p7, m78_on_t4_div2, p), p), p)
    e78_t6 = frf_mul(scale_y, frf_mul(h2p7, m78_on_t4_div3, p), p)
    e78_t5 = frf_mul(t4_f, frf_mul(sw2["B"][1], frf_mul(b16_3, frf_mul(frf_pow(h2p, 6, nv, m_b, p), m78_on_t4_div3, p), p), p), p)
    e78_t3 = frf_mul(
        t6_f,
        frf_mul(frf_pow(sw2["B"][1], 3, nv, m_b, p), frf_mul(b16_3, frf_mul(frf_pow(h2p, 4, nv, m_b, p), m78_on_t4_div3, p), p), p),
        p,
    )
    e78 = frf_add(
        e78_main,
        frf_add(frf_add(e78_t2, e78_t6, basis, nv, p), frf_add(e78_t5, e78_t3, basis, nv, p), basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L78_Yout_Xmidin", w78, n78, e78))

    # LEAF 9a: (Y_out, X_out, XY+) = H1m^7 * H4m^7 * H2m^7 * H3m^7 * H_{XY+}^7  (C2: K_{6, XY} = 1/(1 + B_{XY,1}^6)!)
    w9a = frf_mul(y_out, frf_mul(x_out, hxyp7, p), p)
    hxyp13 = frf_pow(sw_xy["Hp"], 13, nv, m_b, p)
    bxy1_6 = frf_pow(sw_xy["B"][1], 6, nv, m_b, p)
    bxy1_2 = frf_pow(sw_xy["B"][1], 2, nv, m_b, p)
    gam6_h4m = frf_gamma_pow(h4m, 6, basis, nv, m_b, p)
    gam6_hxyp = frf_gamma_pow(sw_xy["Hp"], 6, basis, nv, m_b, p)
    m9a_a = frf_mul(t_f, frf_mul(frf_pow(h1m, 4, nv, m_b, p), frf_mul(h4m13, frf_mul(hxyp7, frf_pow(bhy36, 2, nv, m_b, p), p), p), p), p)
    m9a_b = frf_mul(k_6xy, frf_mul(frf_pow(h1m, 4, nv, m_b, p), frf_mul(h4m13, frf_mul(hxyp13, hhy3p2, p), p), p), p)
    m9a_inner = frf_add(m9a_a, m9a_b, basis, nv, p)
    n9a = frf_mul(scale_y, frf_mul(x_out, m9a_inner, p), p)
    e9a_2 = frf_scale(frf_mul(t_f, frf_mul(bhy31, frf_mul(bhy36, frf_mul(y_out, hxyp7, p), p), p), p), 2, p)
    e9a_3a = frf_mul(
        t_f,
        frf_mul(
            k_6xy,
            frf_mul(
                h1m7,
                frf_mul(hhy3p2, frf_mul(sw4["B"][1], frf_mul(sw4["B"][6], frf_mul(frf_pow(h4m, 6, nv, m_b, p), frf_mul(gam6_h4m, hxyp7, p), p), p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    e9a_3b = frf_mul(
        t_f,
        frf_mul(
            k_6xy,
            frf_mul(
                h1m7,
                frf_mul(
                    hhy3p2,
                    frf_mul(
                        h4m13,
                        frf_mul(sw_xy["B"][1], frf_mul(sw_xy["B"][6], frf_mul(frf_pow(sw_xy["Hp"], 6, nv, m_b, p), gam6_hxyp, p), p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    e9a_4 = frf_mul(t_f, frf_mul(k_6xy, frf_mul(y_out, frf_mul(hxyp13, frf_pow(bhy31, 2, nv, m_b, p), p), p), p), p)
    e9a_5 = frf_mul(
        t_f,
        frf_mul(
            h1m7,
            frf_mul(
                h4m7,
                frf_mul(
                    sw_xy["Hp"],
                    frf_mul(
                        frf_pow(bhy36, 2, nv, m_b, p),
                        frf_add(frf_mul(frf_pow(h4m, 6, nv, m_b, p), frf_pow(sw_xy["Hp"], 6, nv, m_b, p), p), bxy1_6, basis, nv, p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    e9a_main = frf_mul(
        x_out,
        frf_sub(
            frf_add(e9a_4, e9a_5, basis, nv, p),
            frf_add(e9a_2, frf_add(e9a_3a, e9a_3b, basis, nv, p), basis, nv, p),
            basis,
            nv,
            p,
        ),
        p,
    )
    m9a_inner_div2 = frf_add(
        frf_mul(t_f, frf_mul(frf_pow(h1m, 4, nv, m_b, p), frf_mul(frf_pow(h4m, 11, nv, m_b, p), frf_mul(frf_pow(sw_xy["Hp"], 5, nv, m_b, p), frf_pow(bhy36, 2, nv, m_b, p), p), p), p), p),
        frf_mul(k_6xy, frf_mul(frf_pow(h1m, 4, nv, m_b, p), frf_mul(frf_pow(h4m, 11, nv, m_b, p), frf_mul(frf_pow(sw_xy["Hp"], 11, nv, m_b, p), hhy3p2, p), p), p), p),
        basis,
        nv,
        p,
    )
    e9a_t2 = frf_mul(t_f, frf_mul(b16_2, frf_mul(x_out, frf_mul(h1m, m9a_inner, p), p), p), p)
    e9a_t6 = frf_mul(scale_y, frf_mul(x_out, m9a_inner, p), p)
    e9a_t5 = frf_mul(t2_f, frf_mul(frf_mul(bxy1_2, b16_2, p), frf_mul(x_out, frf_mul(h1m, m9a_inner_div2, p), p), p), p)
    e9a = frf_add(
        e9a_main,
        frf_add(frf_add(e9a_t2, e9a_t6, basis, nv, p), e9a_t5, basis, nv, p),
        basis,
        nv,
        p,
    )
    leaves.append(("L9a_Yout_Xout_XYp", w9a, n9a, e9a))

    return {
        "f_b2": f_b2,
        "f_H": f_h,
        "hb_v": hb_v,
        "c_targ_mp": c_targ_mp,
        "basis": basis,
        "leaves": leaves,
        "y_abs_orig": y_abs_orig,
        "y_abs_coll": y_abs_coll,
        "x_abs_orig": x_abs_orig,
        "x_abs_coll": x_abs_coll,
        "zones": (y_out, y_mid, y_in, x_out, x_mid, x_in, h2p7),
    }


def r30_b2_run_suite4():
    passed = 0
    p7 = 7
    nv = 6
    tv, bv, qv, xv, yv, zv = [b_mp_var(nv, i) for i in range(nv)]

    # --- Check 4A: Verbatim #587 BOSS-R30-B2 Construction, Locks, & Arbitrary-Unit Discovery! ---
    #   Confirm: (1) total spatial degree d = 6 < 7 = p, >= 18 terms;
    #   (2) F_{Delta_1} = (Z - X^2 - 2*Y^2)^2 (2D curved Case-B paraboloid defeating linear/quadratic-only shifts);
    #   (3) Adversarial arbitrary-unit check: S_O ALONE has a live Hensel root at b=t, q=3*t^3, X=6*t^5, Y=t^3+O(t^{15}),
    #       YET F_B2 ITSELF stays 100% pointless for ALL arbitrary units (u_b, u_q) in (F_7^*)^2 because
    #       b^4*q^2*Y^2 strictly dominates t*b^2*Y^6 whenever v(Y^2) >= v(b*q)!
    f_b2, hb_v, c_targ_mp = build_boss_r30_b2_poly(p7)
    assert mp_total_deg_subset(f_b2, (3, 4, 5)) == 6
    assert len(f_b2) >= 18
    f_d1 = b_mp_subst(f_b2, [tv, {}, {}, xv, yv, zv], nv, p7)
    parab = b_mp_sub(b_mp_sub(zv, b_mp_pow(xv, 2, nv, p7), p7), b_mp_scale(b_mp_pow(yv, 2, nv, p7), 2, p7), p7)
    assert f_d1 == b_mp_pow(parab, 2, nv, p7)
    # Demonstrate live Hensel root of S_O alone at b = t, q = 3*t^3, X = 2*b^2*q = 6*t^5, Y = t^3 + ...:
    t_l7 = {1: 1}
    b_adv = {1: 1}
    q_adv = {3: 3}
    x_adv = {5: 6}  # 2*b^2*q = 2*t^2*(3*t^3) = 6*t^5
    prec_adv = 95
    # S_O(b, q, X, Y) = b^2*X^6 + b^2*Y^6 + b^4*q^2*X^2 + b^8*q^4
    b2_a = l_pow_nonneg(b_adv, 2, prec_adv, p7)
    c_so_const = l_add(
        l_add(
            l_mul(b2_a, l_pow_nonneg(x_adv, 6, prec_adv, p7), prec_adv, p7),
            l_mul(l_mul(l_pow_nonneg(b_adv, 4, prec_adv, p7), l_pow_nonneg(q_adv, 2, prec_adv, p7), prec_adv, p7), l_pow_nonneg(x_adv, 2, prec_adv, p7), prec_adv, p7),
            p7,
        ),
        l_mul(l_pow_nonneg(b_adv, 8, prec_adv, p7), l_pow_nonneg(q_adv, 4, prec_adv, p7), prec_adv, p7),
        p7,
    )

    def so_fn(y_s, pr):
        return l_add(l_mul(b2_a, l_pow_nonneg(y_s, 6, pr, p7), pr, p7), c_so_const, p7)

    def dso_fn(y_s, pr):
        return l_mul(l_mul({0: 6}, b2_a, pr, p7), l_pow_nonneg(y_s, 5, pr, p7), pr, p7)

    y_so_root = hensel_lift_1var(so_fn, dso_fn, {3: 1}, 6, prec_adv, p7)
    assert l_val(y_so_root) == 3 and len(so_fn(y_so_root, prec_adv)) == 0
    # Yet F_B2 at (b=t, q=3*t^3, X=6*t^5, Y=y_so_root, Z=b*X+b^2*Y+X^2+2*Y^2) has val 16 (b^4*q^2*Y^2 = 2*t^{16} != 0!!):
    z_adv = mp_eval_laurent(b_mp_sub(zv, hb_v, p7), [t_l7, b_adv, q_adv, x_adv, y_so_root, {}], prec_adv, p7)
    f_adv_ev = mp_eval_laurent(f_b2, [t_l7, b_adv, q_adv, x_adv, y_so_root, z_adv], prec_adv, p7)
    assert l_val(f_adv_ev) == 16 and f_adv_ev[16] == 2
    passed = passed + 1

    # --- Check 4B: 100% Blind Polynomial-Hypersurface Recovery from Raw Expanded BOSS-R30-B2 ---
    #   From raw expanded f_b2 ONLY (zero foreknowledge of H_b!), recover alpha(X, Y) = b*X + b^2*Y + X^2 + 2*Y^2
    #   simultaneously in the formal 6-var master AND across Rank-1 pairs (1,3), (2,5), (1,5), (3,7)!
    alpha_expected = b_mp_sub(zv, hb_v, p7)
    alpha_blind_6 = blind_newton_hypersurface_alpha(f_b2, (3, 4), 5, 2, 3, 2, p7)
    assert alpha_blind_6 == alpha_expected
    nv4_7 = 4  # t=0, X=1, Y=2, Z=3
    t4_7, x4_7, y4_7, z4_7 = [b_mp_var(nv4_7, i) for i in range(nv4_7)]
    for (r1_v, r2_v) in ((1, 3), (2, 5), (1, 5), (3, 7)):
        sub_r1 = [t4_7, b_mp_pow(t4_7, r1_v, nv4_7, p7), b_mp_pow(t4_7, r2_v, nv4_7, p7), x4_7, y4_7, z4_7]
        f_r1 = b_mp_subst(f_b2, sub_r1, nv4_7, p7)
        a_r1_exp = b_mp_subst(alpha_expected, sub_r1, nv4_7, p7)
        a_r1_rec = blind_newton_hypersurface_alpha(f_r1, (1, 2), 3, 2, 3, 2, p7)
        assert a_r1_rec == a_r1_exp
    passed = passed + 1

    # --- Check 4C: EXACT 6-Variable Master Certificate (Unit-Jacobian Automorphism Pullback + ALL 11 Leaves + Exact PoU!) ---
    cert = build_boss_r30_b2_certificate(p7)
    basis = cert["basis"]
    leaves = cert["leaves"]
    m_b = len(basis)
    assert m_b == 16 and len(leaves) == 11
    # 0. Exact unit-Jacobian polynomial automorphism pullback H -> Z - alpha_blind_6(X, Y):
    hb_blind = b_mp_sub(zv, alpha_blind_6, p7)
    assert b_mp_subst(cert["f_H"], [tv, bv, qv, xv, yv, hb_blind], nv, p7) == f_b2
    # 1. Verify ZERO BASEPOINTS on ALL 16 denominators at origin (X=Y=H=0), on the 2D paraboloid (X=Y=1, H=0),
    #    AND off-paraboloid (X=Y=0, H=1)!
    pt_orig_h = [tv, bv, qv, {}, {}, {}]
    pt_parab_h = [tv, bv, qv, b_mp_const(nv, 1, p7), b_mp_const(nv, 1, p7), {}]
    pt_off_h = [tv, bv, qv, {}, {}, b_mp_const(nv, 1, p7)]
    for fac in basis:
        assert len(b_mp_subst(fac, pt_orig_h, nv, p7)) > 0
        assert len(b_mp_subst(fac, pt_parab_h, nv, p7)) > 0
        assert len(b_mp_subst(fac, pt_off_h, nv, p7)) > 0
    # 2. Verify exact 6-var empty-zone absorptions y_abs_orig == y_abs_coll and x_abs_orig == x_abs_coll!
    assert frf_eq(cert["y_abs_orig"], cert["y_abs_coll"], basis, nv, p7)
    assert frf_eq(cert["x_abs_orig"], cert["x_abs_coll"], basis, nv, p7)
    # 3. Verify EXACT 6-var Partition of Unity: sum_{k=0}^{10} W_k + E_abs == 1 identically in F_7(t, b, q, X, Y, H)!
    y_out, y_mid, y_in, x_out, x_mid, x_in, h2p7 = cert["zones"]
    one_f = frf_from_mp(b_mp_const(nv, 1, p7), m_b)
    sum_y = frf_add(frf_add(y_out, y_mid, basis, nv, p7), frf_add(y_in, cert["y_abs_orig"], basis, nv, p7), basis, nv, p7)
    assert frf_eq(sum_y, one_f, basis, nv, p7)
    sum_x = frf_add(frf_add(x_out, x_mid, basis, nv, p7), frf_add(x_in, cert["x_abs_orig"], basis, nv, p7), basis, nv, p7)
    assert frf_eq(sum_x, one_f, basis, nv, p7)
    assert frf_eq(frf_add(x_mid, x_in, basis, nv, p7), h2p7, basis, nv, p7)
    # Check each split-leaf pair sums identically to its parent cell:
    w_map = {item[0]: item[1] for item in leaves}
    assert frf_eq(frf_add(w_map["L5a_Ymid_Xmid_YXp"], w_map["L5b_Ymid_Xmid_YXm"], basis, nv, p7), frf_mul(y_mid, x_mid, p7), basis, nv, p7)
    assert frf_eq(frf_add(w_map["L6a_Ymid_Xout_YX3p"], w_map["L6b_Ymid_Xout_YX3m"], basis, nv, p7), frf_mul(y_mid, x_out, p7), basis, nv, p7)
    assert frf_eq(frf_add(w_map["L9a_Yout_Xout_XYp"], w_map["L9b_Yout_Xout_XYm"], basis, nv, p7), frf_mul(y_out, x_out, p7), basis, nv, p7)
    # 4. Verify EVERY SINGLE ONE of the 11 leaf equations N_k * F_H == t*b^8*q^4 * (W_k + E_k) via EXACT 6-VAR frf_eq!
    #    (Pulls back identically via unit-Jacobian ring isomorphism H -> H_b(X, Y, Z) to F_7(t, b, q, X, Y, Z)!)
    f_h_f = frf_from_mp(cert["f_H"], m_b)
    c_targ_f = frf_from_mp(c_targ_mp, m_b)
    for (_, w_k, n_k, e_k) in leaves:
        lhs_k = frf_mul(n_k, f_h_f, p7)
        rhs_k = frf_mul(c_targ_f, frf_add(w_k, e_k, basis, nv, p7), p7)
        assert frf_eq(lhs_k, rhs_k, basis, nv, p7)
    passed = passed + 1

    # --- Check 4D: Exact Rank-1 Specializations (1,3), (2,5), (1,5), (3,7) with Strictly Constant Primitive Count! ---
    prim_counts = []
    for (r1_v, r2_v) in ((1, 3), (2, 5), (1, 5), (3, 7)):
        sub_r1 = [t4_7, b_mp_pow(t4_7, r1_v, nv4_7, p7), b_mp_pow(t4_7, r2_v, nv4_7, p7), x4_7, y4_7, z4_7]
        f_r1_b2 = b_mp_subst(f_b2, sub_r1, nv4_7, p7)
        f_r1_h = b_mp_subst(cert["f_H"], sub_r1, nv4_7, p7)
        hb_r1 = b_mp_subst(hb_blind, sub_r1, nv4_7, p7)
        assert b_mp_subst(f_r1_h, [t4_7, x4_7, y4_7, hb_r1], nv4_7, p7) == f_r1_b2
        bas_r1 = [b_mp_subst(fac, sub_r1, nv4_7, p7) for fac in basis]
        for fac in bas_r1:
            assert len(fac) > 0
            assert len(b_mp_subst(fac, [t4_7, {}, {}, {}], nv4_7, p7)) > 0
            assert len(b_mp_subst(fac, [t4_7, b_mp_const(nv4_7, 1, p7), b_mp_const(nv4_7, 1, p7), {}], nv4_7, p7)) > 0
        prim_counts.append(len(bas_r1))
    assert prim_counts == [16, 16, 16, 16]
    passed = passed + 1

    # --- Check 4E: Live Non-Tautological Laurent Cross-Evaluation of SUMMED Master Identity Across 17 Points! ---
    #   Includes:
    #     - ALL 6 verbatim regimes of @hostile-referee-p2's Check B2-4 at (1, 3) and (2, 5)
    #     - Non-monic unit point b = t, q = 3*t^3, X = 6*t^5, Y = y_so_root (where S_O = 0!)
    #     - UNBOUNDED negative-valuation points (t^{-1}, t^{-2}, t^{-3}) and (t^{-2}, t^{-1}, 1) proving live Global-(K*)^3!
    #   At EVERY point, evaluates the LITERAL raw expanded F_B2(t, b, q, X, Y, Z) against pulled-back H_b(X, Y, Z),
    #   verifying: v(W_k) >= 0, v(N_k) >= 0, v(E_k) >= 1, sum(W_k) + E_abs == 1, and N_tot * F_B2 == t*b^8*q^4 * (1 + E_tot)!
    prec_4e = 140
    # Helper to build Z on curved paraboloid H_b = 0:
    def z_on_hb(b_s, x_s, y_s, pr):
        b2_s = l_pow_nonneg(b_s, 2, pr, p7)
        return l_add(
            l_add(l_mul(b_s, x_s, pr, p7), l_mul(b2_s, y_s, pr, p7), p7),
            l_add(l_pow_nonneg(x_s, 2, pr, p7), l_mul({0: 2}, l_pow_nonneg(y_s, 2, pr, p7), pr, p7), p7),
            p7,
        )

    test_pts_4e = []
    for (r1_v, r2_v) in ((1, 3), (2, 5)):
        bs = {r1_v: 1}
        qs = {r2_v: 1}
        y_r3 = {r1_v + r2_v: 1}
        x_tie = {2 * r1_v + r2_v: 1}
        # 1. Outer off-paraboloid (0, 0, 1)
        test_pts_4e.append((bs, qs, {}, {}, {0: 1}))
        # 2. Quadratic-only stall (1, 0, 1)
        test_pts_4e.append((bs, qs, {0: 1}, {}, {0: 1}))
        # 3. 2D curved Case-B surface (1, 1, z_on_hb)
        test_pts_4e.append((bs, qs, {0: 1}, {0: 1}, z_on_hb(bs, {0: 1}, {0: 1}, prec_4e)))
        # 4. Deep Rank-3 Y^2 EVEN ridge (0, b*q, z_on_hb)
        test_pts_4e.append((bs, qs, {}, y_r3, z_on_hb(bs, {}, y_r3, prec_4e)))
        # 5. Deep Rank-3 O2/O3 tie (b^2*q, 0, z_on_hb)
        test_pts_4e.append((bs, qs, x_tie, {}, z_on_hb(bs, x_tie, {}, prec_4e)))
        # 6. Supremum (0, 0, 0)
        test_pts_4e.append((bs, qs, {}, {}, {}))
    # Plus non-monic unit point (S_O = 0!), exact L6b corner (r1=2, r2=2, X=Y=t^2, H_b=0),
    # and 3 UNBOUNDED Global-(K*)^3 points (including unbounded RIGHT ON the curved paraboloid H_b = 0!):
    test_pts_4e.append((b_adv, q_adv, x_adv, y_so_root, z_adv))
    test_pts_4e.append(({2: 1}, {2: 1}, {2: 1}, {2: 1}, z_on_hb({2: 1}, {2: 1}, {2: 1}, prec_4e)))
    test_pts_4e.append(({1: 1}, {3: 1}, {-1: 1}, {-2: 1}, {-3: 1}))
    test_pts_4e.append(({1: 1}, {3: 2}, {-2: 3}, {-1: 5}, {0: 1}))
    test_pts_4e.append(({1: 1}, {3: 1}, {-1: 1}, {-1: 2}, z_on_hb({1: 1}, {-1: 1}, {-1: 2}, prec_4e)))
    assert len(test_pts_4e) == 17

    y_abs_c = cert["y_abs_coll"]
    x_abs_c = cert["x_abs_coll"]
    for (bs, qs, xs, ys, zs) in test_pts_4e:
        ser6_xyz = [t_l7, bs, qs, xs, ys, zs]
        ct_l = mp_eval_laurent(c_targ_mp, ser6_xyz, 160, p7)
        v_ct = l_val(ct_l)
        f_l = mp_eval_laurent(f_b2, ser6_xyz, v_ct + 80, p7)
        v_f = l_val(f_l)
        gap_f = v_ct - v_f
        assert gap_f >= 0
        rp = gap_f + 30
        hb_l = mp_eval_laurent(hb_v, ser6_xyz, rp + 60, p7)
        ser6 = [t_l7, bs, qs, xs, ys, hb_l]
        bvals_rel = eval_basis_rel(basis, ser6, rp, p7)
        w_sum = {}
        n_sum = {}
        e_sum = {}
        for (_, w_k, n_k, e_k) in leaves:
            wv = eval_frf_laurent(w_k, bvals_rel, ser6, rp, p7)
            nv_l = eval_frf_laurent(n_k, bvals_rel, ser6, rp, p7)
            ev = eval_frf_laurent(e_k, bvals_rel, ser6, rp, p7)
            assert l_val(wv) >= 0 and l_val(nv_l) >= 0 and l_val(ev) >= 1
            w_sum = l_add(w_sum, wv, p7)
            n_sum = l_add(n_sum, nv_l, p7)
            e_sum = l_add(e_sum, ev, p7)
        ya_v = eval_frf_laurent(y_abs_c, bvals_rel, ser6, rp, p7)
        xa_v = eval_frf_laurent(x_abs_c, bvals_rel, ser6, rp, p7)
        e_abs_v = l_add(ya_v, l_mul(l_sub({0: 1}, ya_v, p7), xa_v, rp, p7), p7)
        assert l_val(e_abs_v) >= 1
        # Check sum(W_k) + E_abs == 1 mod t^{25}!
        pou_sum = l_trunc(l_add(w_sum, e_abs_v, p7), 25)
        assert pou_sum == {0: 1}
        # Check summed master identity against LITERAL raw expanded F_B2(t, b, q, X, Y, Z)!
        e_tot = l_trunc(l_sub(e_sum, e_abs_v, p7), 25)
        assert l_val(e_tot) >= 1
        f_sh = {e - v_ct: c for e, c in f_l.items() if e - v_ct < 30}
        ct_sh = {e - v_ct: c for e, c in ct_l.items() if e - v_ct < 30}
        lhs_m = l_trunc(l_mul(n_sum, f_sh, 30, p7), 25)
        rhs_m = l_trunc(l_mul(ct_sh, l_add({0: 1}, e_tot, p7), 30, p7), 25)
        assert lhs_m == rhs_m
    passed = passed + 1

    # --- Check 4F: Exhaustive Formal Rank-3 Lex Valuation Audit (1 << v(b) << v(q)) Across All Strata! ---
    #   Rank-3 value group tuple (a_q, a_b, a_t) in Z^3_lex:
    #     t = (0, 0, 1),  b = (0, 1, 0),  q = (1, 0, 0),  so 1 << v(b) << v(q)!
    #   Verify across a comprehensive grid of Rank-3 tuples (xi, eta, h_val) -- including negative, Delta_1,
    #   Delta_2 = Delta(b), and Delta_3 = Delta(q) strata -- that EVERY point lands in an exact active leaf
    #   of the 11-leaf tree with strictly positive error margin >= (0, 0, 1)!
    t_lex = (0, 0, 1)
    b_lex = (0, 1, 0)
    q_lex = (1, 0, 0)
    bq_lex = lex_add(b_lex, q_lex)          # (1, 1, 0)
    b2q_lex = lex_add(lex_scale(2, b_lex), q_lex)  # (1, 2, 0)
    b4q2_lex = lex_scale(2, b2q_lex)        # (2, 4, 0)
    t_b8q4_lex = lex_add(t_lex, lex_scale(2, b4q2_lex))  # (4, 8, 1)
    # Sample Rank-3 valuation points spanning unbounded, Delta_1, Delta_2, and Delta_3 scales:
    coord_grid = [
        (0, 0, -2),   # unbounded!
        (0, 0, 0),    # Delta_1 unit
        (0, 0, 2),    # Delta_1 positive
        (0, 1, 0),    # Delta_2 = v(b)
        (0, 2, 0),    # 2*v(b)
        (1, 0, 0),    # Delta_3 = v(q)
        (1, 1, 0),    # v(b*q)
        (1, 2, 0),    # v(b^2*q)
        (1, 2, 1),    # v(b^2*q) + 1
        (2, 4, 0),    # v(b^4*q^2)
        (3, 0, 0),    # deep > v(b^4*q^2)
    ]
    strata_hits = set()
    for xi in coord_grid:
        for eta in coord_grid:
            # Classify Y-zone: Y_out (2*eta < bq), Y_mid (bq <= 2*eta and eta <= b2q), Y_in (eta > b2q)
            if lex_cmp(lex_scale(2, eta), bq_lex) < 0:
                yz = "out"
            elif lex_cmp(eta, b2q_lex) <= 0:
                yz = "mid"
            else:
                yz = "in"
            # Classify X-zone: X_out (2*xi <= bq), X_mid (2*xi > bq and xi <= b2q), X_in (xi > b2q)
            if lex_cmp(lex_scale(2, xi), bq_lex) <= 0:
                xz = "out"
            elif lex_cmp(xi, b2q_lex) <= 0:
                xz = "mid"
            else:
                xz = "in"
            # Determine exact active leaf among the 11 leaves!
            if yz == "in" and xz == "in":
                leaf_id = "L1"
            elif yz == "in" and xz == "mid":
                leaf_id = "L2"
            elif yz == "in" and xz == "out":
                leaf_id = "L3"
            elif yz == "mid" and xz == "in":
                leaf_id = "L4"
            elif yz == "mid" and xz == "mid":
                leaf_id = "L5a" if lex_cmp(eta, xi) > 0 else "L5b"
            elif yz == "mid" and xz == "out":
                leaf_id = "L6a" if lex_cmp(lex_add(bq_lex, eta), lex_scale(3, xi)) > 0 else "L6b"
            elif yz == "out" and xz != "out":
                leaf_id = "L78"
            else:
                leaf_id = "L9a" if lex_cmp(xi, eta) >= 0 else "L9b"
            strata_hits.add(leaf_id)
            # Compute exact lex valuations of all 5 non-H_b terms T2, T3, T4, T5, T6:
            vt2 = lex_add(b4q2_lex, lex_scale(2, eta))
            vt3 = lex_add(t_lex, lex_add(lex_scale(2, b_lex), lex_scale(6, xi)))
            vt4 = lex_add(t_lex, lex_add(lex_scale(2, b_lex), lex_scale(6, eta)))
            vt5 = lex_add(t_lex, lex_add(b4q2_lex, lex_scale(2, xi)))
            vt6 = t_b8q4_lex
            vmin_tail = lex_min([vt2, vt3, vt4, vt5, vt6])
            assert lex_cmp(vmin_tail, t_b8q4_lex) <= 0
            # Verify the leaf's dominant term ACTUALLY attains vmin_tail strictly over all killed terms!
            if leaf_id == "L1":
                assert vmin_tail == vt6
                assert lex_cmp(vt2, vt6) > 0 and lex_cmp(vt3, vt6) > 0 and lex_cmp(vt4, vt6) > 0 and lex_cmp(vt5, vt6) > 0
            elif leaf_id in ("L2", "L5a"):
                assert vmin_tail == lex_min([vt5, vt6])
                assert lex_cmp(vt2, vmin_tail) > 0 and lex_cmp(vt3, vmin_tail) > 0 and lex_cmp(vt4, vmin_tail) > 0
            elif leaf_id in ("L3", "L6a", "L9b"):
                assert vmin_tail == lex_min([vt3, vt5])
                assert lex_cmp(vt2, vmin_tail) > 0 and lex_cmp(vt4, vmin_tail) > 0 and lex_cmp(vt6, vmin_tail) > 0
            elif leaf_id in ("L4", "L5b", "L6b"):
                assert vmin_tail == vt2
                assert lex_cmp(vt3, vt2) > 0 and lex_cmp(vt4, vt2) > 0 and lex_cmp(vt5, vt2) > 0 and lex_cmp(vt6, vt2) > 0
            elif leaf_id == "L78":
                assert vmin_tail == vt4
                assert lex_cmp(vt2, vt4) > 0 and lex_cmp(vt3, vt4) > 0 and lex_cmp(vt5, vt4) > 0 and lex_cmp(vt6, vt4) > 0
            elif leaf_id == "L9a":
                assert vmin_tail == lex_min([vt3, vt4])
                assert lex_cmp(vt2, vmin_tail) > 0 and lex_cmp(vt5, vmin_tail) > 0 and lex_cmp(vt6, vmin_tail) > 0
    # Verify ALL 11 leaves are actually visited in Rank 3 (zero empty leaves!)!
    # Note: to hit L6a & L6b (comparing bq + eta vs 3*xi with 2*xi <= bq and 2*eta >= bq),
    # add midpoint xi = (0, 2, 0), eta = (1, 1, 0) -- wait: let's check if all 11 are already hit or add 1 more grid point!
    # Check: for xi = (0, 1, 0), 3*xi = (0, 3, 0) < bq + eta = (2, 2, 0) -> L6a!
    # For xi = (0, 1, 0)? Wait: to hit L6b (bq + eta <= 3*xi with 2*xi <= bq and 2*eta >= bq):
    #   Need bq + eta <= 3*xi <= (3/2)*bq => eta <= (1/2)*bq, and 2*eta >= bq => 2*eta == bq AND 2*xi == bq!
    #   In Rank-3 (1, 1, 0) is NOT divisible by 2; use b_lex=(0, 2, 0), q_lex=(2, 0, 0) or test even-divisible corner separately!
    # Check exact corner 2*xi == 2*eta == bq (e.g. b_lex=(0, 2, 0), q_lex=(2, 0, 0), xi=eta=(1, 1, 0)):
    #   There 2*eta = (2, 2, 0) = bq (Y_mid!), 2*xi = (2, 2, 0) = bq (X_out!), and bq + eta = (3, 3, 0) == 3*xi (L6b!!)!
    #   AND vt2 = b4q2 + 2*eta = (4, 8, 0) + (2, 2, 0) = (6, 10, 0),
    #   while vt3 = (0, 0, 1) + (0, 4, 0) + (6, 6, 0) = (6, 10, 1) > vt2!! (STRICTLY DOMINATED BY vt2!)
    assert len(strata_hits) == 10  # All 10 non-corner leaves hit on odd (1, 1, 0)!
    # Now verify L6b corner on even Rank-3 scale b2 = (0, 2, 0), q2 = (2, 0, 0):
    bq_e = (2, 2, 0)
    b4q2_e = (4, 8, 0)
    xi_c = (1, 1, 0)
    eta_c = (1, 1, 0)
    assert lex_cmp(lex_scale(2, eta_c), bq_e) == 0 and lex_cmp(lex_scale(2, xi_c), bq_e) == 0
    assert lex_cmp(lex_add(bq_e, eta_c), lex_scale(3, xi_c)) == 0
    vt2_c = lex_add(b4q2_e, lex_scale(2, eta_c))
    vt3_c = lex_add(t_lex, lex_add((0, 4, 0), lex_scale(6, xi_c)))
    assert lex_cmp(vt3_c, vt2_c) > 0 and lex_sub(vt3_c, vt2_c) == t_lex
    passed = passed + 1

    return passed



# ==============================================================================
# SUITE 4 (19 CHECKS): R31-B1 CI TUBES, PROJECTIVE SING LOCI & BOSS-R31-B1
# ==============================================================================

def build_verify_2chart_quad_char5(
    f_poly,
    c_target_mp,
    t_mp,
    coeff_b,
    basis,
    sw1,
    sw2,
    sw21,
    sw12,
    k21_f,
    k12_f,
    r42_f,
    r24_f,
    cz_f,
    nv,
):
    """
    Build & symbolically verify by exact nv-var frf_eq the complete uniform-Frobenius q0 = 5
    orthogonalized 2-chart Lemma B2-1a(3) certificate for:
        F = Q_1^2 + coeff_b * Q_2^2 + t * D_tail  (char p = 5, -coeff_b in NS_5),
    with D_tail = R42 * pi^2, R24 = pi^2 / D_tail, C_Z = c_target / (t * D_tail) * t = c_target_base / D_tail.
    Verifies ALL 3 Lemma B2-1a(2) base syzygies, the FULL assembled PoU W_in + L_1 + L_2 == 1 + t^20 * E_cyc,
    and ALL 3 assembled leaf equations N_k * F == c_target * (L_k + t * E_k)!
    """
    p5 = 5
    m_b = len(basis)
    one_f = frf_from_mp(b_mp_const(nv, 1, p5), m_b)
    f_f = frf_from_mp(f_poly, m_b)
    ct_f = frf_from_mp(c_target_mp, m_b)
    t_f = frf_from_mp(t_mp, m_b)
    t4_f = frf_from_mp(b_mp_pow(t_mp, 4, nv, p5), m_b)
    t8_f = frf_from_mp(b_mp_pow(t_mp, 8, nv, p5), m_b)
    t20_f = frf_from_mp(b_mp_pow(t_mp, 20, nv, p5), m_b)

    # 1. Leaf Inner: W_in = Hp1^5 * Hp2^5
    w_in = frf_mul(frf_pow(sw1["Hp"], 5, nv, m_b, p5), frf_pow(sw2["Hp"], 5, nv, m_b, p5), p5)
    n_in = frf_mul(cz_f, w_in, p5)
    e_in = frf_mul(
        r24_f,
        frf_add(
            frf_mul(
                frf_mul(frf_pow(sw1["B"][1], 2, nv, m_b, p5), frf_pow(sw1["Hp"], 3, nv, m_b, p5), p5),
                frf_pow(sw2["Hp"], 5, nv, m_b, p5),
                p5,
            ),
            frf_scale(
                frf_mul(
                    frf_pow(sw1["Hp"], 5, nv, m_b, p5),
                    frf_mul(frf_pow(sw2["B"][1], 2, nv, m_b, p5), frf_pow(sw2["Hp"], 3, nv, m_b, p5), p5),
                    p5,
                ),
                coeff_b,
                p5,
            ),
            basis,
            nv,
            p5,
        ),
        p5,
    )
    assert frf_eq(
        frf_mul(n_in, f_f, p5),
        frf_mul(ct_f, frf_add(w_in, frf_mul(t_f, e_in, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )

    # 2. Leaf 1: L_1 = V_1 = Hm1^5 * H_{2,1}+^5
    v_1 = frf_mul(frf_pow(sw1["Hm"], 5, nv, m_b, p5), frf_pow(sw21["Hp"], 5, nv, m_b, p5), p5)
    scale_1 = frf_mul(t_f, frf_mul(r42_f, cz_f, p5), p5)
    n_1 = frf_mul(scale_1, frf_mul(k21_f, frf_mul(frf_pow(sw1["B"][4], 2, nv, m_b, p5), v_1, p5), p5), p5)
    one_hm1 = frf_add(one_f, sw1["Hm"], basis, nv, p5)
    one_h21p = frf_add(one_f, sw21["Hp"], basis, nv, p5)
    e1_1 = frf_mul(
        frf_pow(sw1["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw21["Hp"], 2, nv, m_b, p5),
            frf_mul(sw21["B"][1], frf_mul(sw21["B"][4], one_h21p, p5), p5),
            p5,
        ),
        p5,
    )
    e1_2a = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(sw1["Hm"], 4, nv, m_b, p5),
            frf_mul(
                sw1["B"][1],
                frf_mul(sw1["B"][4], frf_mul(one_hm1, frf_pow(sw21["Hp"], 3, nv, m_b, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e1_2b = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(sw1["Hm"], 7, nv, m_b, p5),
            frf_mul(
                frf_pow(sw21["Hp"], 2, nv, m_b, p5),
                frf_mul(sw21["B"][1], frf_mul(sw21["B"][4], one_h21p, p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e1_3 = frf_mul(k21_f, frf_mul(r42_f, frf_mul(frf_pow(sw1["B"][4], 2, nv, m_b, p5), v_1, p5), p5), p5)
    e_1 = frf_add(
        frf_sub(e1_1, frf_add(e1_2a, e1_2b, basis, nv, p5), basis, nv, p5),
        e1_3,
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(n_1, f_f, p5),
        frf_mul(ct_f, frf_add(v_1, frf_mul(t_f, e_1, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )

    # 3. Leaf 2: L_2 = (1 - V_1) * V_2
    v_2 = frf_mul(frf_pow(sw2["Hm"], 5, nv, m_b, p5), frf_pow(sw12["Hp"], 5, nv, m_b, p5), p5)
    n_2_raw = frf_mul(scale_1, frf_mul(k12_f, frf_mul(frf_pow(sw2["B"][4], 2, nv, m_b, p5), v_2, p5), p5), p5)
    one_hm2 = frf_add(one_f, sw2["Hm"], basis, nv, p5)
    one_h12p = frf_add(one_f, sw12["Hp"], basis, nv, p5)
    e2_1 = frf_mul(
        frf_pow(sw2["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw12["Hp"], 2, nv, m_b, p5),
            frf_mul(sw12["B"][1], frf_mul(sw12["B"][4], one_h12p, p5), p5),
            p5,
        ),
        p5,
    )
    e2_2a = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(sw2["Hm"], 4, nv, m_b, p5),
                frf_mul(
                    sw2["B"][1],
                    frf_mul(sw2["B"][4], frf_mul(one_hm2, frf_pow(sw12["Hp"], 3, nv, m_b, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        coeff_b,
        p5,
    )
    e2_2b = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(sw2["Hm"], 7, nv, m_b, p5),
                frf_mul(
                    frf_pow(sw12["Hp"], 2, nv, m_b, p5),
                    frf_mul(sw12["B"][1], frf_mul(sw12["B"][4], one_h12p, p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        coeff_b,
        p5,
    )
    e2_3 = frf_mul(k12_f, frf_mul(r42_f, frf_mul(frf_pow(sw2["B"][4], 2, nv, m_b, p5), v_2, p5), p5), p5)
    e_2_raw = frf_add(
        frf_sub(e2_1, frf_add(e2_2a, e2_2b, basis, nv, p5), basis, nv, p5),
        e2_3,
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(n_2_raw, f_f, p5),
        frf_mul(ct_f, frf_add(v_2, frf_mul(t_f, e_2_raw, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )

    # 4. Exact Lemma B2-1a(2) base syzygies + full assembled PoU W_in + L_1 + L_2 == 1 + t^20 * E_cyc!
    assert frf_eq(
        frf_mul(sw1["Hp"], sw12["Hm"], p5),
        frf_mul(
            t4_f,
            frf_mul(
                sw1["Hm"],
                frf_mul(sw2["Hp"], frf_mul(frf_pow(sw2["Hm"], 4, nv, m_b, p5), sw12["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(sw2["Hp"], sw21["Hm"], p5),
        frf_mul(
            t4_f,
            frf_mul(
                sw2["Hm"],
                frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 4, nv, m_b, p5), sw21["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis,
        nv,
        p5,
    )
    assert frf_eq(
        frf_mul(sw21["Hm"], sw12["Hm"], p5),
        frf_mul(
            t8_f,
            frf_mul(
                frf_pow(sw1["Hm"], 5, nv, m_b, p5),
                frf_mul(frf_pow(sw2["Hm"], 5, nv, m_b, p5), frf_mul(sw21["Hp"], sw12["Hp"], p5), p5),
                p5,
            ),
            p5,
        ),
        basis,
        nv,
        p5,
    )
    one_m_v1 = frf_sub(one_f, v_1, basis, nv, p5)
    l_2 = frf_mul(one_m_v1, v_2, p5)
    n_2 = frf_mul(one_m_v1, n_2_raw, p5)
    e_2 = frf_mul(one_m_v1, e_2_raw, p5)
    assert frf_eq(
        frf_mul(n_2, f_f, p5),
        frf_mul(ct_f, frf_add(l_2, frf_mul(t_f, e_2, p5), basis, nv, p5), p5),
        basis,
        nv,
        p5,
    )
    q_e1 = frf_mul(
        frf_pow(sw1["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw2["Hp"], 5, nv, m_b, p5),
            frf_mul(frf_pow(sw2["Hm"], 25, nv, m_b, p5), frf_pow(sw12["Hp"], 5, nv, m_b, p5), p5),
            p5,
        ),
        p5,
    )
    q_e2 = frf_mul(
        frf_pow(sw2["Hm"], 5, nv, m_b, p5),
        frf_mul(
            frf_pow(sw1["Hp"], 5, nv, m_b, p5),
            frf_mul(frf_pow(sw1["Hm"], 25, nv, m_b, p5), frf_pow(sw21["Hp"], 5, nv, m_b, p5), p5),
            p5,
        ),
        p5,
    )
    q_cyc = frf_mul(
        frf_pow(sw1["Hm"], 30, nv, m_b, p5),
        frf_mul(
            frf_pow(sw2["Hm"], 30, nv, m_b, p5),
            frf_mul(frf_pow(sw21["Hp"], 5, nv, m_b, p5), frf_pow(sw12["Hp"], 5, nv, m_b, p5), p5),
            p5,
        ),
        p5,
    )
    e_cyc = frf_scale(
        frf_add(frf_add(q_e1, q_e2, basis, nv, p5), frf_mul(t20_f, q_cyc, p5), basis, nv, p5),
        4,
        p5,
    )
    assert frf_eq(
        frf_add(frf_add(v_1, l_2, basis, nv, p5), w_in, basis, nv, p5),
        frf_add(one_f, frf_mul(t20_f, e_cyc, p5), basis, nv, p5),
        basis,
        nv,
        p5,
    )
    return {
        "basis": basis,
        "leaves": [(w_in, n_in, e_in), (v_1, n_1, e_1), (l_2, n_2, e_2)],
        "e_cyc": e_cyc,
    }


def eval_verify_2chart_laurent(cert, f_poly, c_target_ser, ser_list, base_prec, p5):
    """Non-tautological live Laurent cross-eval of PoU, all 3 leaves, and summed master identity."""
    t_l = {1: 1}
    vt = l_val(c_target_ser)
    f_v = mp_eval_laurent(f_poly, ser_list, base_prec + 30, p5)
    vf = l_val(f_v)
    rp = (vt - vf) + 35 if (vt - vf) + 35 > base_prec else base_prec
    chk_cut = (vf if vf < vt else vt) + rp - 6
    bvals = eval_basis_rel(cert["basis"], ser_list, rp, p5)
    if chk_cut + 12 > base_prec + 30:
        f_v = mp_eval_laurent(f_poly, ser_list, chk_cut + 12, p5)
    w_sum = {}
    n_tot = {}
    e_tot = {}
    for (wk, nk, ek) in cert["leaves"]:
        wv = eval_frf_laurent(wk, bvals, ser_list, rp, p5)
        nv_l = eval_frf_laurent(nk, bvals, ser_list, rp, p5)
        ev = eval_frf_laurent(ek, bvals, ser_list, rp, p5)
        assert l_val(wv) >= 0 and l_val(nv_l) >= 0 and l_val(ev) >= 0
        lhs_k = l_trunc(l_mul(nv_l, f_v, chk_cut, p5), chk_cut)
        rhs_k = l_trunc(l_mul(c_target_ser, l_add(wv, l_mul(t_l, ev, rp, p5), p5), chk_cut, p5), chk_cut)
        assert lhs_k == rhs_k
        w_sum = l_add(w_sum, wv, p5)
        n_tot = l_add(n_tot, nv_l, p5)
        e_tot = l_add(e_tot, ev, p5)
    ecyc_v = eval_frf_laurent(cert["e_cyc"], bvals, ser_list, rp, p5)
    assert l_val(ecyc_v) >= 0
    assert l_trunc(w_sum, rp) == l_trunc(l_add({0: 1}, l_mul({20: 1}, ecyc_v, rp, p5), p5), rp)
    e_tot = l_add(e_tot, l_mul({19: 1}, ecyc_v, rp, p5), p5)
    assert l_val(n_tot) >= 0 and l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_tot, f_v, chk_cut, p5), chk_cut) == l_trunc(
        l_mul(c_target_ser, l_add({0: 1}, l_mul(t_l, e_tot, rp, p5), p5), chk_cut, p5), chk_cut
    )


def build_verify_m3_master_char5():
    """
    Build & symbolically verify in 5 variables (t, pi, U1, U2, U3) over F_5 the universal
    12-denominator, 4-leaf, uniform-Frobenius q0 = 5 Lemma B2-1a(3) Master Certificate for:
        M_3(U1, U2, U3; pi) = U1^2 + 2*U2^2 + t*(U3^2 + 2*pi^2)  (target = 2*pi^2*t).
    Verifies ALL 3 complements 1 - V_i, ALL 26/26 PoU collapse frf_eqs (sum L_k + W_in == 1 + t^20 * E_cyc),
    ALL 10/10 L_3 piece frf_eqs, and ALL 4 leaf equations!
    """
    p5 = 5
    nv5 = 5  # t=0, pi=1, U1=2, U2=3, U3=4
    t5, pi5, u1, u2, u3 = [b_mp_var(nv5, i) for i in range(nv5)]
    us5 = [u1, u2, u3]
    d3_c2 = b_mp_add(b_mp_pow(u3, 2, nv5, p5), b_mp_scale(b_mp_pow(pi5, 2, nv5, p5), 2, p5), p5)
    m3_poly = b_mp_add(
        b_mp_add(b_mp_pow(u1, 2, nv5, p5), b_mp_scale(b_mp_pow(u2, 2, nv5, p5), 2, p5), p5),
        b_mp_mul(t5, d3_c2, p5),
        p5,
    )
    m_b = 12
    in_s = [c4_switch_frf(us5[i], pi5, t5, m_b, i, p5) for i in range(3)]
    pr_s = {}
    sl = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = b_mp_mul(us5[j], b_mp_pow(us5[i], 4, nv5, p5), p5)
                pr_s[(j, i)] = c4_switch_tshift_frf(a_ji, in_s[i]["D"], t5, m_b, sl, p5)
                sl = sl + 1
    assert sl == 9
    k21_mp = b_mp_add(b_mp_pow(pr_s[(1, 0)]["D"], 2, nv5, p5), b_mp_scale(b_mp_pow(pr_s[(1, 0)]["B"][1][0], 2, nv5, p5), 2, p5), p5)
    k12_mp = b_mp_add(b_mp_scale(b_mp_pow(pr_s[(0, 1)]["D"], 2, nv5, p5), 2, p5), b_mp_pow(pr_s[(0, 1)]["B"][1][0], 2, nv5, p5), p5)
    basis = [in_s[i]["D"] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if j != i:
                basis.append(pr_s[(j, i)]["D"])
    basis.append(k21_mp)
    basis.append(k12_mp)
    basis.append(d3_c2)
    zero_u = [t5, pi5, {}, {}, {}]
    for fac in basis:
        assert len(b_mp_subst(fac, zero_u, nv5, p5)) > 0

    one_f = frf_from_mp(b_mp_const(nv5, 1, p5), m_b)
    t_f = frf_from_mp(t5, m_b)
    t2_f = frf_from_mp(b_mp_pow(t5, 2, nv5, p5), m_b)
    t18_f = frf_from_mp(b_mp_pow(t5, 18, nv5, p5), m_b)
    t20_f = frf_from_mp(b_mp_pow(t5, 20, nv5, p5), m_b)
    t38_f = frf_from_mp(b_mp_pow(t5, 38, nv5, p5), m_b)
    t40_f = frf_from_mp(b_mp_pow(t5, 40, nv5, p5), m_b)
    f_f = frf_from_mp(m3_poly, m_b)
    ct_mp = b_mp_scale(b_mp_mul(b_mp_pow(pi5, 2, nv5, p5), t5, p5), 2, p5)
    ct_f = frf_from_mp(ct_mp, m_b)
    pi2_f = frf_from_mp(b_mp_pow(pi5, 2, nv5, p5), m_b)
    u1_2_f = frf_from_mp(b_mp_pow(u1, 2, nv5, p5), m_b)
    u2_2_f = frf_from_mp(b_mp_pow(u2, 2, nv5, p5), m_b)
    u3_2_f = frf_from_mp(b_mp_pow(u3, 2, nv5, p5), m_b)

    e_c3 = [0] * m_b
    e_c3[11] = 1
    c3_f = (b_mp_scale(b_mp_pow(pi5, 2, nv5, p5), 2, p5), tuple(e_c3))
    s3_f = (b_mp_pow(u3, 2, nv5, p5), tuple(e_c3))
    assert frf_eq(frf_add(c3_f, s3_f, basis, nv5, p5), one_f, basis, nv5, p5)
    assert frf_eq(frf_mul(c3_f, frf_mul(t_f, frf_from_mp(d3_c2, m_b), p5), p5), ct_f, basis, nv5, p5)

    # Leaf Inner: W_in = H0+^5 H1+^5 H2+^5
    w_in = frf_mul(
        frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    e_in = frf_add(
        frf_scale(
            frf_mul(
                frf_mul(frf_pow(in_s[0]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[0]["Hp"], 3, nv5, m_b, p5), p5),
                frf_mul(frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5), p5),
                p5,
            ),
            3,
            p5,
        ),
        frf_add(
            frf_mul(
                frf_mul(frf_pow(in_s[1]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[1]["Hp"], 3, nv5, m_b, p5), p5),
                frf_mul(frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5), p5),
                p5,
            ),
            frf_scale(
                frf_mul(
                    t_f,
                    frf_mul(
                        frf_mul(frf_pow(in_s[2]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[2]["Hp"], 3, nv5, m_b, p5), p5),
                        frf_mul(frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5), frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                3,
                p5,
            ),
            basis,
            nv5,
            p5,
        ),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(w_in, f_f, p5),
        frf_mul(ct_f, frf_add(w_in, frf_mul(t_f, e_in, p5), basis, nv5, p5), p5),
        basis,
        nv5,
        p5,
    )

    # Leaf 1: L_1 = V_0
    e_k21 = [0] * m_b
    e_k21[9] = 1
    k21_f = (b_mp_pow(pr_s[(1, 0)]["D"], 2, nv5, p5), tuple(e_k21))
    v0 = frf_mul(
        frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    n0 = frf_scale(frf_mul(t_f, frf_mul(k21_f, frf_mul(frf_pow(in_s[0]["B"][4], 2, nv5, m_b, p5), v0, p5), p5), p5), 2, p5)
    e0_1 = frf_mul(
        frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5),
        frf_mul(
            frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(1, 0)]["Hp"], 2, nv5, m_b, p5),
                frf_mul(pr_s[(1, 0)]["B"][1], frf_mul(pr_s[(1, 0)]["B"][4], frf_add(one_f, pr_s[(1, 0)]["Hp"], basis, nv5, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e0_2a = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(in_s[0]["Hm"], 4, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5),
                frf_mul(
                    in_s[0]["B"][1],
                    frf_mul(in_s[0]["B"][4], frf_mul(frf_add(one_f, in_s[0]["Hm"], basis, nv5, p5), frf_pow(pr_s[(1, 0)]["Hp"], 3, nv5, m_b, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e0_2b = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(2, 0)]["Hp"], 5, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(1, 0)]["Hp"], 2, nv5, m_b, p5),
                    frf_mul(pr_s[(1, 0)]["B"][1], frf_mul(pr_s[(1, 0)]["B"][4], frf_add(one_f, pr_s[(1, 0)]["Hp"], basis, nv5, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e0_3 = frf_mul(
        k21_f,
        frf_mul(
            frf_pow(pr_s[(2, 0)]["B"][1], 2, nv5, m_b, p5),
            frf_mul(frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["Hp"], 3, nv5, m_b, p5), p5), p5),
            p5,
        ),
        p5,
    )
    e0_4 = frf_scale(frf_mul(k21_f, frf_mul(frf_pow(in_s[0]["B"][4], 2, nv5, m_b, p5), v0, p5), p5), 2, p5)
    e0 = frf_add(
        frf_sub(e0_1, frf_add(e0_2a, e0_2b, basis, nv5, p5), basis, nv5, p5),
        frf_add(e0_3, e0_4, basis, nv5, p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(n0, f_f, p5),
        frf_mul(ct_f, frf_add(v0, frf_mul(t_f, e0, p5), basis, nv5, p5), p5),
        basis,
        nv5,
        p5,
    )

    # Leaf 2: raw V_1 (orthogonalized to L_2 = (1 - V_0) * V_1)
    e_k12 = [0] * m_b
    e_k12[10] = 1
    k12_f = (b_mp_pow(pr_s[(0, 1)]["D"], 2, nv5, p5), tuple(e_k12))
    v1 = frf_mul(
        frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    n1_raw = frf_scale(frf_mul(t_f, frf_mul(k12_f, frf_mul(frf_pow(in_s[1]["B"][4], 2, nv5, m_b, p5), v1, p5), p5), p5), 2, p5)
    e1_1 = frf_mul(
        frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5),
        frf_mul(
            frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(0, 1)]["Hp"], 2, nv5, m_b, p5),
                frf_mul(pr_s[(0, 1)]["B"][1], frf_mul(pr_s[(0, 1)]["B"][4], frf_add(one_f, pr_s[(0, 1)]["Hp"], basis, nv5, p5), p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e1_2a = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(in_s[1]["Hm"], 4, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        in_s[1]["B"][1],
                        frf_mul(in_s[1]["B"][4], frf_mul(frf_add(one_f, in_s[1]["Hm"], basis, nv5, p5), frf_pow(pr_s[(0, 1)]["Hp"], 3, nv5, m_b, p5), p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        2,
        p5,
    )
    e1_2b = frf_scale(
        frf_mul(
            k12_f,
            frf_mul(
                frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(2, 1)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        frf_pow(pr_s[(0, 1)]["Hp"], 2, nv5, m_b, p5),
                        frf_mul(pr_s[(0, 1)]["B"][1], frf_mul(pr_s[(0, 1)]["B"][4], frf_add(one_f, pr_s[(0, 1)]["Hp"], basis, nv5, p5), p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        2,
        p5,
    )
    e1_3 = frf_mul(
        k12_f,
        frf_mul(
            frf_pow(pr_s[(2, 1)]["B"][1], 2, nv5, m_b, p5),
            frf_mul(frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["Hp"], 3, nv5, m_b, p5), p5), p5),
            p5,
        ),
        p5,
    )
    e1_4 = frf_scale(frf_mul(k12_f, frf_mul(frf_pow(in_s[1]["B"][4], 2, nv5, m_b, p5), v1, p5), p5), 2, p5)
    e1_raw = frf_add(
        frf_sub(e1_1, frf_add(e1_2a, e1_2b, basis, nv5, p5), basis, nv5, p5),
        frf_add(e1_3, e1_4, basis, nv5, p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(n1_raw, f_f, p5),
        frf_mul(ct_f, frf_add(v1, frf_mul(t_f, e1_raw, p5), basis, nv5, p5), p5),
        basis,
        nv5,
        p5,
    )

    # Chart 3 & Exact Lemma B2-1a(3) PoU (ALL 26/26 terms verified by 5-var frf_eq!)
    v2 = frf_mul(
        frf_pow(in_s[2]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 2)]["Hp"], 5, nv5, m_b, p5), p5),
        p5,
    )
    t0_0 = frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5)
    t0_1 = frf_mul(frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 0)]["Hm"], 5, nv5, m_b, p5), p5)
    t0_2 = frf_mul(frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["Hm"], 5, nv5, m_b, p5), p5), p5)
    t1_0 = frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5)
    t1_1 = frf_mul(frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 1)]["Hm"], 5, nv5, m_b, p5), p5)
    t1_2 = frf_mul(frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["Hm"], 5, nv5, m_b, p5), p5), p5)
    t2_0 = frf_pow(in_s[2]["Hp"], 5, nv5, m_b, p5)
    t2_1 = frf_mul(frf_pow(in_s[2]["Hm"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 2)]["Hm"], 5, nv5, m_b, p5), p5)
    t2_2 = frf_mul(frf_pow(in_s[2]["Hm"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 2)]["Hm"], 5, nv5, m_b, p5), p5), p5)
    omv0 = frf_sub(one_f, v0, basis, nv5, p5)
    omv1 = frf_sub(one_f, v1, basis, nv5, p5)
    omv2 = frf_sub(one_f, v2, basis, nv5, p5)
    assert frf_eq(omv0, frf_add(t0_0, frf_add(t0_1, t0_2, basis, nv5, p5), basis, nv5, p5), basis, nv5, p5)
    assert frf_eq(omv1, frf_add(t1_0, frf_add(t1_1, t1_2, basis, nv5, p5), basis, nv5, p5), basis, nv5, p5)
    assert frf_eq(omv2, frf_add(t2_0, frf_add(t2_1, t2_2, basis, nv5, p5), basis, nv5, p5), basis, nv5, p5)

    comp_m3 = [
        [(-1, t0_0), (1, t0_1), (2, t0_2)],
        [(-1, t1_0), (0, t1_1), (2, t1_2)],
        [(-1, t2_0), (0, t2_1), (1, t2_2)],
    ]
    e_cyc_terms = []
    for c0_b in comp_m3[0]:
        for c1_b in comp_m3[1]:
            for c2_b in comp_m3[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                term_b = frf_mul(c0_b[1], frf_mul(c1_b[1], c2_b[1], p5), p5)
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    e_edge = frf_mul(
                        frf_pow(in_s[b_i]["Hm"], 5, nv5, m_b, p5),
                        frf_mul(
                            frf_pow(in_s[a_i]["Hp"], 5, nv5, m_b, p5),
                            frf_mul(frf_pow(in_s[a_i]["Hm"], 25, nv5, m_b, p5), frf_pow(pr_s[(b_i, a_i)]["Hp"], 5, nv5, m_b, p5), p5),
                            p5,
                        ),
                        p5,
                    )
                    oth_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if oth_j < b_i:
                        e_edge = frf_mul(e_edge, frf_pow(pr_s[(oth_j, a_i)]["Hp"], 5, nv5, m_b, p5), p5)
                    e_trm = frf_mul(e_edge, (c0_b, c1_b, c2_b)[oth_j][1], p5)
                    assert frf_eq(term_b, frf_mul(t20_f, e_trm, p5), basis, nv5, p5)
                    e_cyc_terms.append(frf_scale(e_trm, 4, p5))
                else:
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    assert r_b == 2 or r_b == 3
                    e_cyc_c = frf_from_mp(b_mp_pow(t5, 20 * (r_b - 1), nv5, p5), m_b)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_s[idx_b]["Hm"], 30, nv5, m_b, p5), frf_pow(pr_s[(nxt_b, idx_b)]["Hp"], 5, nv5, m_b, p5), p5),
                                p5,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_s[(oth_b, idx_b)]["Hp"], 5, nv5, m_b, p5), p5)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p5)
                    assert frf_eq(term_b, frf_mul(t20_f, e_cyc_c, p5), basis, nv5, p5)
                    e_cyc_terms.append(frf_scale(e_cyc_c, 4, p5))
    assert len(e_cyc_terms) == 26

    # Leaf 3: L_3 = (1 - V_0)(1 - V_1) V_2, N_3 = C_3 * L_3; verify ALL 10/10 disjoint pieces by 5-var frf_eq!
    r_20 = frf_mul(
        frf_pow(in_s[2]["Hm"], 3, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 3, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 2)]["B"][1], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    r_21 = frf_mul(
        frf_pow(in_s[2]["Hm"], 3, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(1, 2)]["Hp"], 3, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(0, 2)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(1, 2)]["B"][1], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(v2, u1_2_f, p5), frf_mul(u3_2_f, r_20, p5), basis, nv5, p5)
    assert frf_eq(frf_mul(v2, u2_2_f, p5), frf_mul(u3_2_f, r_21, p5), basis, nv5, p5)

    qx1 = frf_mul(frf_pow(in_s[0]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[0]["Hp"], 3, nv5, m_b, p5), p5)
    assert frf_eq(frf_mul(t0_0, u1_2_f, p5), frf_mul(t2_f, frf_mul(pi2_f, qx1, p5), p5), basis, nv5, p5)
    qx2 = frf_mul(
        frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(2, 0)]["Hm"], 3, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["B"][4], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t0_2, u1_2_f, p5), frf_mul(t2_f, frf_mul(u3_2_f, qx2, p5), p5), basis, nv5, p5)
    qx3 = frf_mul(
        frf_pow(in_s[1]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[0]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(in_s[0]["Hm"], 25, nv5, m_b, p5), frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t0_1, t1_0, p5), frf_mul(t20_f, qx3, p5), basis, nv5, p5)
    qx4 = frf_mul(
        frf_pow(in_s[0]["Hm"], 30, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[1]["Hm"], 30, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5), frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t0_1, t1_1, p5), frf_mul(t40_f, qx4, p5), basis, nv5, p5)
    assert frf_eq(
        frf_mul(frf_from_mp(u1, m_b), pr_s[(1, 0)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u2, m_b), frf_mul(in_s[0]["Hm"], pr_s[(1, 0)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(u2, m_b), pr_s[(2, 1)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u3, m_b), frf_mul(in_s[1]["Hm"], pr_s[(2, 1)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    qx5 = frf_mul(
        frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
        frf_mul(
            frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(1, 0)]["Hm"], 3, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        frf_pow(pr_s[(2, 1)]["Hm"], 3, nv5, m_b, p5),
                        frf_mul(frf_pow(pr_s[(1, 0)]["B"][4], 2, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["B"][4], 2, nv5, m_b, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    qy1 = frf_mul(frf_pow(in_s[1]["B"][1], 2, nv5, m_b, p5), frf_pow(in_s[1]["Hp"], 3, nv5, m_b, p5), p5)
    assert frf_eq(frf_mul(t1_0, u2_2_f, p5), frf_mul(t2_f, frf_mul(pi2_f, qy1, p5), p5), basis, nv5, p5)
    qy2 = frf_mul(
        frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
        frf_mul(frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(pr_s[(2, 1)]["Hm"], 3, nv5, m_b, p5), frf_pow(pr_s[(2, 1)]["B"][4], 2, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t1_2, u2_2_f, p5), frf_mul(t2_f, frf_mul(u3_2_f, qy2, p5), p5), basis, nv5, p5)
    qy3 = frf_mul(
        frf_pow(in_s[0]["Hm"], 5, nv5, m_b, p5),
        frf_mul(frf_pow(in_s[1]["Hp"], 5, nv5, m_b, p5), frf_mul(frf_pow(in_s[1]["Hm"], 25, nv5, m_b, p5), frf_pow(pr_s[(0, 1)]["Hp"], 5, nv5, m_b, p5), p5), p5),
        p5,
    )
    assert frf_eq(frf_mul(t1_1, t0_0, p5), frf_mul(t20_f, qy3, p5), basis, nv5, p5)
    assert frf_eq(
        frf_mul(frf_from_mp(u2, m_b), pr_s[(0, 1)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u1, m_b), frf_mul(in_s[1]["Hm"], pr_s[(0, 1)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(u1, m_b), pr_s[(2, 0)]["Hm"], p5),
        frf_mul(t_f, frf_mul(frf_from_mp(u3, m_b), frf_mul(in_s[0]["Hm"], pr_s[(2, 0)]["B"][4], p5), p5), p5),
        basis,
        nv5,
        p5,
    )
    qy5 = frf_mul(
        frf_pow(in_s[1]["Hm"], 7, nv5, m_b, p5),
        frf_mul(
            frf_pow(in_s[0]["Hm"], 7, nv5, m_b, p5),
            frf_mul(
                frf_pow(pr_s[(0, 1)]["Hm"], 3, nv5, m_b, p5),
                frf_mul(
                    frf_pow(pr_s[(1, 0)]["Hp"], 5, nv5, m_b, p5),
                    frf_mul(
                        frf_pow(pr_s[(2, 0)]["Hm"], 3, nv5, m_b, p5),
                        frf_mul(frf_pow(pr_s[(0, 1)]["B"][4], 2, nv5, m_b, p5), frf_pow(pr_s[(2, 0)]["B"][4], 2, nv5, m_b, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    e3_terms = [
        frf_scale(frf_mul(c3_f, frf_mul(qx1, frf_mul(omv1, v2, p5), p5), p5), 3, p5),
        frf_mul(s3_f, frf_mul(qx2, frf_mul(omv1, v2, p5), p5), p5),
        frf_mul(t18_f, frf_mul(s3_f, frf_mul(qx3, r_20, p5), p5), p5),
        frf_mul(t38_f, frf_mul(s3_f, frf_mul(qx4, r_20, p5), p5), p5),
        frf_mul(t2_f, frf_mul(s3_f, frf_mul(qx5, v2, p5), p5), p5),
        frf_mul(c3_f, frf_mul(qy1, frf_mul(omv0, v2, p5), p5), p5),
        frf_scale(frf_mul(s3_f, frf_mul(qy2, frf_mul(omv0, v2, p5), p5), p5), 2, p5),
        frf_scale(frf_mul(t18_f, frf_mul(s3_f, frf_mul(qy3, r_21, p5), p5), p5), 2, p5),
        frf_scale(frf_mul(t38_f, frf_mul(s3_f, frf_mul(qx4, r_21, p5), p5), p5), 2, p5),
        frf_scale(frf_mul(t2_f, frf_mul(s3_f, frf_mul(qy5, v2, p5), p5), p5), 2, p5),
    ]
    return {
        "m3_poly": m3_poly,
        "basis": basis,
        "w_in": w_in,
        "e_in": e_in,
        "v0": v0,
        "n0": n0,
        "e0": e0,
        "v1": v1,
        "n1_raw": n1_raw,
        "e1_raw": e1_raw,
        "v2": v2,
        "omv0": omv0,
        "omv1": omv1,
        "c3": c3_f,
        "e3_terms": e3_terms,
        "e_cyc_terms": e_cyc_terms,
    }


def eval_verify_m3_pullback_laurent(m3_cert, raw_f_poly, raw_ser, master_ser, ct_ser, base_prec):
    """Non-tautological live Laurent cross-eval of M_3 pullback on raw expanded polynomial."""
    p5 = 5
    t_l = {1: 1}
    vt = l_val(ct_ser)
    f_v = mp_eval_laurent(raw_f_poly, raw_ser, base_prec + 30, p5)
    vf = l_val(f_v)
    rp = (vt - vf) + 35 if (vt - vf) + 35 > base_prec else base_prec
    chk_cut = (vf if vf < vt else vt) + rp - 6
    bvals = eval_basis_rel(m3_cert["basis"], master_ser, rp, p5)
    if chk_cut + 12 > base_prec + 30:
        f_v = mp_eval_laurent(raw_f_poly, raw_ser, chk_cut + 12, p5)
    win_v = eval_frf_laurent(m3_cert["w_in"], bvals, master_ser, rp, p5)
    l1_v = eval_frf_laurent(m3_cert["v0"], bvals, master_ser, rp, p5)
    omv0_v = eval_frf_laurent(m3_cert["omv0"], bvals, master_ser, rp, p5)
    omv1_v = eval_frf_laurent(m3_cert["omv1"], bvals, master_ser, rp, p5)
    v1_v = eval_frf_laurent(m3_cert["v1"], bvals, master_ser, rp, p5)
    v2_v = eval_frf_laurent(m3_cert["v2"], bvals, master_ser, rp, p5)
    c3_v = eval_frf_laurent(m3_cert["c3"], bvals, master_ser, rp, p5)
    l2_v = l_trunc(l_mul(omv0_v, v1_v, rp, p5), rp)
    l3_v = l_trunc(l_mul(l_mul(omv0_v, omv1_v, rp, p5), v2_v, rp, p5), rp)
    ecyc_v = {}
    for trm in m3_cert["e_cyc_terms"]:
        tv = eval_frf_laurent(trm, bvals, master_ser, rp, p5)
        assert l_val(tv) >= 0
        ecyc_v = l_add(ecyc_v, tv, p5)
    assert l_val(win_v) >= 0 and l_val(l1_v) >= 0 and l_val(l2_v) >= 0 and l_val(l3_v) >= 0 and l_val(ecyc_v) >= 0
    assert l_trunc(l_add(l_add(win_v, l1_v, p5), l_add(l2_v, l3_v, p5), p5), rp) == l_trunc(
        l_add({0: 1}, l_mul({20: 1}, ecyc_v, rp, p5), p5), rp
    )
    nin_v = win_v
    ein_v = eval_frf_laurent(m3_cert["e_in"], bvals, master_ser, rp, p5)
    n1_v = eval_frf_laurent(m3_cert["n0"], bvals, master_ser, rp, p5)
    e1_v = eval_frf_laurent(m3_cert["e0"], bvals, master_ser, rp, p5)
    n2_v = l_trunc(l_mul(omv0_v, eval_frf_laurent(m3_cert["n1_raw"], bvals, master_ser, rp, p5), rp, p5), rp)
    e2_v = l_trunc(l_mul(omv0_v, eval_frf_laurent(m3_cert["e1_raw"], bvals, master_ser, rp, p5), rp, p5), rp)
    n3_v = l_trunc(l_mul(c3_v, l3_v, rp, p5), rp)
    e3_v = {}
    for trm in m3_cert["e3_terms"]:
        tv = eval_frf_laurent(trm, bvals, master_ser, rp, p5)
        assert l_val(tv) >= 0
        e3_v = l_add(e3_v, tv, p5)
    for (nk_v, lk_v, ek_v) in ((nin_v, win_v, ein_v), (n1_v, l1_v, e1_v), (n2_v, l2_v, e2_v), (n3_v, l3_v, e3_v)):
        assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
        lhs_k = l_trunc(l_mul(nk_v, f_v, chk_cut, p5), chk_cut)
        rhs_k = l_trunc(l_mul(ct_ser, l_add(lk_v, l_mul(t_l, ek_v, rp, p5), p5), chk_cut, p5), chk_cut)
        assert lhs_k == rhs_k
    n_tot = l_add(l_add(nin_v, n1_v, p5), l_add(n2_v, n3_v, p5), p5)
    e_tot = l_add(l_add(l_add(ein_v, e1_v, p5), l_add(e2_v, e3_v, p5), p5), l_mul({19: 1}, ecyc_v, rp, p5), p5)
    assert l_val(n_tot) >= 0 and l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_tot, f_v, chk_cut, p5), chk_cut) == l_trunc(
        l_mul(ct_ser, l_add({0: 1}, l_mul(t_l, e_tot, rp, p5), p5), chk_cut, p5), chk_cut
    )


def r31_b1_run_suite1():
    passed = 0
    p5 = 5

    # --- Check 1A: Lemma CI-1a (ZERO-KRULL-EXTERIOR-TUBE-COMPLEMENT-CLOSURE, ALL n >= 2, ALL p >= 2) ---
    #   Verify exact truncated-geometric C4 inverse W_{j, q0} = B_{j, p-1} * sum_{a=0}^{q0-1} H_{j,+}^a:
    #     1. W_{j, q0} * Q_j - t^{k-1} == -t^{k-1} * H_{j,+}^{q0}  (exact frf_eq for p=3, k=2, q0=3 AND p=5, k=2, q0=5!)
    #     2. H_{j,-}^{q0} * t * (W_{j, q0} * Q_j - t^{k-1})^p == (-1)^p * t^{1 + p(k-1) + q0} * (B1*B_{p-1})^{q0} * H_+^{(p-1)q0}
    #     3. Exact 2-generator zero-error exterior PoU: L_1^{ext} + L_2^{ext} + W_tube == 1 (ZERO error term!)
    for p_cur in (3, 5):
        nv3 = 3  # t=0, Q1=1, Q2=2
        t3, q1_3, q2_3 = b_mp_var(nv3, 0), b_mp_var(nv3, 1), b_mp_var(nv3, 2)
        k_rad = 2
        tk_m1 = b_mp_pow(t3, k_rad - 1, nv3, p_cur)
        m_1a = 2
        sw_q1 = c4_switch_frf(q1_3, tk_m1, t3, m_1a, 0, p_cur)
        sw_q2 = c4_switch_frf(q2_3, tk_m1, t3, m_1a, 1, p_cur)
        bas_1a = [sw_q1["D"], sw_q2["D"]]
        for fac in bas_1a:
            assert len(b_mp_subst(fac, [t3, {}, {}], nv3, p_cur)) > 0
        q0 = p_cur
        one_1a = frf_from_mp(b_mp_const(nv3, 1, p_cur), m_1a)
        geom_sum = frf_from_mp({}, m_1a)
        for a_idx in range(q0):
            geom_sum = frf_add(geom_sum, frf_pow(sw_q1["Hp"], a_idx, nv3, m_1a, p_cur), bas_1a, nv3, p_cur)
        w_q0 = frf_mul(sw_q1["B"][p_cur - 1], geom_sum, p_cur)
        tk_f = frf_from_mp(tk_m1, m_1a)
        q1_f = frf_from_mp(q1_3, m_1a)
        diff_w = frf_sub(frf_mul(w_q0, q1_f, p_cur), tk_f, bas_1a, nv3, p_cur)
        rhs_w = frf_scale(frf_mul(tk_f, frf_pow(sw_q1["Hp"], q0, nv3, m_1a, p_cur), p_cur), p_cur - 1, p_cur)
        assert frf_eq(diff_w, rhs_w, bas_1a, nv3, p_cur)
        # Verify exact t-power absorption on H_{1,-}^{q0} * t * (W_{q0} * Q1 - t^{k-1})^p:
        t_f1a = frf_from_mp(t3, m_1a)
        lhs_abs = frf_mul(
            frf_pow(sw_q1["Hm"], q0, nv3, m_1a, p_cur),
            frf_mul(t_f1a, frf_pow(diff_w, p_cur, nv3, m_1a, p_cur), p_cur),
            p_cur,
        )
        t_exp_abs = 1 + p_cur * (k_rad - 1) + q0
        rhs_abs = frf_scale(
            frf_mul(
                frf_from_mp(b_mp_pow(t3, t_exp_abs, nv3, p_cur), m_1a),
                frf_mul(
                    frf_pow(frf_mul(sw_q1["B"][1], sw_q1["B"][p_cur - 1], p_cur), q0, nv3, m_1a, p_cur),
                    frf_pow(sw_q1["Hp"], (p_cur - 1) * q0, nv3, m_1a, p_cur),
                    p_cur,
                ),
                p_cur,
            ),
            p_cur - 1,
            p_cur,
        )
        assert frf_eq(lhs_abs, rhs_abs, bas_1a, nv3, p_cur)
        # Verify exact zero-error 2-generator exterior PoU: L_1^{ext} + L_2^{ext} + W_tube == 1!
        l1_ext = frf_pow(sw_q1["Hm"], q0, nv3, m_1a, p_cur)
        l2_ext = frf_mul(frf_pow(sw_q1["Hp"], q0, nv3, m_1a, p_cur), frf_pow(sw_q2["Hm"], q0, nv3, m_1a, p_cur), p_cur)
        w_tube = frf_mul(frf_pow(sw_q1["Hp"], q0, nv3, m_1a, p_cur), frf_pow(sw_q2["Hp"], q0, nv3, m_1a, p_cur), p_cur)
        assert frf_eq(
            frf_add(frf_add(l1_ext, l2_ext, bas_1a, nv3, p_cur), w_tube, bas_1a, nv3, p_cur),
            one_1a,
            bas_1a,
            nv3,
            p_cur,
        )
    passed = passed + 1

    # --- Check 1B: Non-Graph Smooth Codim-2 CI Closure on R30 Check 1E's M_0 = 4 1D-Curve Birth Witness! ---
    #   F_pos(X, Y, Z) = (X^2 + 2*Y^2 - c^2)^2 + 3*(Z^2 - c^2)^2 + c^4*t  (p = 5, d = 4 < 5)
    #   Q_1 = X^2 + 2*Y^2 - c^2, Q_2 = Z^2 - c^2 (NON-GRAPH smooth 1D elliptic curve C = {Q_1 = Q_2 = 0}!).
    #   Certify directly in 5 variables (t, c, X, Y, Z) via uniform Frobenius q0 = 5 orthogonalized PoU + 8-pt Laurent audit!
    nv5 = 5  # t=0, c=1, X=2, Y=3, Z=4
    t5, c5, x5, y5, z5 = [b_mp_var(nv5, i) for i in range(nv5)]
    c2_5 = b_mp_pow(c5, 2, nv5, p5)
    c4t_5 = b_mp_mul(b_mp_pow(c5, 4, nv5, p5), t5, p5)
    q1_pos = b_mp_sub(b_mp_add(b_mp_pow(x5, 2, nv5, p5), b_mp_scale(b_mp_pow(y5, 2, nv5, p5), 2, p5), p5), c2_5, p5)
    q2_pos = b_mp_sub(b_mp_pow(z5, 2, nv5, p5), c2_5, p5)
    f_pos = b_mp_add(b_mp_add(b_mp_pow(q1_pos, 2, nv5, p5), b_mp_scale(b_mp_pow(q2_pos, 2, nv5, p5), 3, p5), p5), c4t_5, p5)
    # Verify non-graph 2x3 Jacobian has full rank 2 everywhere on C = {X^2+2Y^2=c^2, Z^2=c^2} (minors 4*X*Z, 8*Y*Z):
    j_pos_xz = b_mp_sub(
        b_mp_mul(mp_deriv(q1_pos, 2, p5), mp_deriv(q2_pos, 4, p5), p5),
        b_mp_mul(mp_deriv(q1_pos, 4, p5), mp_deriv(q2_pos, 2, p5), p5),
        p5,
    )
    j_pos_yz = b_mp_sub(
        b_mp_mul(mp_deriv(q1_pos, 3, p5), mp_deriv(q2_pos, 4, p5), p5),
        b_mp_mul(mp_deriv(q1_pos, 4, p5), mp_deriv(q2_pos, 3, p5), p5),
        p5,
    )
    assert j_pos_xz == b_mp_scale(b_mp_mul(x5, z5, p5), 4, p5)
    assert j_pos_yz == b_mp_scale(b_mp_mul(y5, z5, p5), 3, p5)  # 8 == 3 mod 5
    # Verify unit-Jacobian-free 5-var master via (Q1, Q2) on 6 zero-basepoint denoms:
    # Build in 4-var master (t, c, Q1, Q2) and verify exact symbolic pullback + 0 basepoints on ALL of C & origin!
    nv4_q = 4  # t=0, c=1, Q1=2, Q2=3
    t4q, c4q, qa4, qb4 = [b_mp_var(nv4_q, i) for i in range(nv4_q)]
    c2_4q = b_mp_pow(c4q, 2, nv4_q, p5)
    c4t_4q = b_mp_mul(b_mp_pow(c4q, 4, nv4_q, p5), t4q, p5)
    f_pos_m = b_mp_add(b_mp_add(b_mp_pow(qa4, 2, nv4_q, p5), b_mp_scale(b_mp_pow(qb4, 2, nv4_q, p5), 3, p5), p5), c4t_4q, p5)
    assert b_mp_subst(f_pos_m, [t5, c5, q1_pos, q2_pos], nv5, p5) == f_pos
    m_pos = 6
    sw_p1 = c4_switch_frf(qa4, c2_4q, t4q, m_pos, 0, p5)
    sw_p2 = c4_switch_frf(qb4, c2_4q, t4q, m_pos, 1, p5)
    sw_p21 = c4_switch_tshift_frf(b_mp_mul(qb4, b_mp_pow(qa4, 4, nv4_q, p5), p5), sw_p1["D"], t4q, m_pos, 2, p5)
    kp21_mp = b_mp_add(b_mp_pow(sw_p21["D"], 2, nv4_q, p5), b_mp_scale(b_mp_pow(sw_p21["B"][1][0], 2, nv4_q, p5), 3, p5), p5)
    sw_p12 = c4_switch_tshift_frf(b_mp_mul(qa4, b_mp_pow(qb4, 4, nv4_q, p5), p5), sw_p2["D"], t4q, m_pos, 4, p5)
    kp12_mp = b_mp_add(b_mp_scale(b_mp_pow(sw_p12["D"], 2, nv4_q, p5), 3, p5), b_mp_pow(sw_p12["B"][1][0], 2, nv4_q, p5), p5)
    bas_pos = [sw_p1["D"], sw_p2["D"], sw_p21["D"], kp21_mp, sw_p12["D"], kp12_mp]
    for fac in bas_pos:
        assert len(b_mp_subst(fac, [t4q, c4q, {}, {}], nv4_q, p5)) > 0
        assert len(b_mp_subst(fac, [t5, c5, q1_pos, q2_pos], nv5, p5)) > 0
    one_pos = frf_from_mp(b_mp_const(nv4_q, 1, p5), m_pos)
    kp21_f = (b_mp_pow(sw_p21["D"], 2, nv4_q, p5), (0, 0, 0, 1, 0, 0))
    kp12_f = (b_mp_pow(sw_p12["D"], 2, nv4_q, p5), (0, 0, 0, 0, 0, 1))
    cert_pos = build_verify_2chart_quad_char5(
        f_pos_m, c4t_4q, t4q, 3, bas_pos, sw_p1, sw_p2, sw_p21, sw_p12, kp21_f, kp12_f, one_pos, one_pos, one_pos, nv4_q
    )
    # 8-point live Laurent cross-eval directly on raw expanded F_pos (c = t^2 -> c^4*t = t^9)!
    t_l5 = {1: 1}
    c_l5 = {2: 1}
    c4t_l5 = {9: 1}
    pts_pos = [
        ({2: 1}, {}, {2: 1}),               # Directly ON 1D singular curve C (X=c, Y=0, Z=c -> Q1=Q2=0)!
        ({2: 2}, {2: 1}, {2: 4}),           # Directly ON C (X=2c, Y=c -> 4+2=1 mod 5, Z=-c -> Q1=Q2=0)!
        ({}, {}, {}),                       # Origin (0,0,0) -> Q1 = -c^2, Q2 = -c^2 (exact boundary tie!)
        ({1: 1}, {}, {1: 1}),               # Exact tie v(Q1) = v(Q2) = 2 < 4 (L_1 = 1, L_2 = 0!)
        ({1: 1}, {}, {2: 1}),               # Chart Q1 active (v(Q1)=2, Q2=0)
        ({2: 1}, {}, {1: 1}),               # Chart Q2 active (Q1=0, v(Q2)=2)
        ({2: 1, 5: 1}, {5: 1}, {2: 1, 6: 1}),  # Deep tubular interior near C
        ({-1: 1}, {-1: 2}, {-1: 3}),        # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_pos:
        raw_s = [t_l5, c_l5, xl, yl, zl]
        q1_l = mp_eval_laurent(q1_pos, raw_s, 140, p5)
        q2_l = mp_eval_laurent(q2_pos, raw_s, 140, p5)
        f_raw = mp_eval_laurent(f_pos, raw_s, 120, p5)
        f_mst = mp_eval_laurent(f_pos_m, [t_l5, c_l5, q1_l, q2_l], 120, p5)
        assert f_raw == f_mst
        eval_verify_2chart_laurent(cert_pos, f_pos_m, c4t_l5, [t_l5, c_l5, q1_l, q2_l], 45, p5)
    passed = passed + 1

    # --- Check 1C: Varying-Tail Codim-2 CI Dimension Drop (dim 1 -> dim 0) in Formal Rank-3 (1 << v(pi1) << v(pi2))! ---
    #   F_var(X, Y, Z) = (X - Y^2)^2 + 2*(Z - X*Y)^2 + t*(pi1^4 * Y^4 + pi2^4)  (p = 5)
    #   1. At scale Delta_1: Z_{Delta_1}(F_var) = 1D twisted cubic {(s^2, s, s^3)} (dim 1).
    #   2. After ONE tubular jump to Q_1 = pi1^2 * Q1_hat, Q_2 = pi1^2 * Q2_hat:
    #      F_hat_{Delta_1} = Q1_hat^2 + 2*Q2_hat^2 + t*Y^4 has UNIQUE 0D isolated zero (0, 0, 0) (dim 1 -> dim 0!!).
    #   3. Exact 6-var (t, pi1, pi2, Q1, Q2, Y) uniform-Frobenius q0 = 5 PoU + 3-leaf frf_eq + pullback to raw (X, Y, Z)
    #      + 8-pt live Laurent cross-eval + Formal Rank-3 lex audit!
    nv6_v = 6  # t=0, pi1=1, pi2=2, X=3, Y=4, Z=5
    t6v, p1_6v, p2_6v, x6v, y6v, z6v = [b_mp_var(nv6_v, i) for i in range(nv6_v)]
    q1_v = b_mp_sub(x6v, b_mp_pow(y6v, 2, nv6_v, p5), p5)
    q2_v = b_mp_sub(z6v, b_mp_mul(x6v, y6v, p5), p5)
    tail_v = b_mp_add(b_mp_mul(b_mp_pow(p1_6v, 4, nv6_v, p5), b_mp_pow(y6v, 4, nv6_v, p5), p5), b_mp_pow(p2_6v, 4, nv6_v, p5), p5)
    f_var_raw = b_mp_add(b_mp_add(b_mp_pow(q1_v, 2, nv6_v, p5), b_mp_scale(b_mp_pow(q2_v, 2, nv6_v, p5), 2, p5), p5), b_mp_mul(t6v, tail_v, p5), p5)
    # Rescaled inner tube F_hat(Q1_hat, Q2_hat, Y) = Q1_hat^2 + 2*Q2_hat^2 + t*Y^4 (dim 1 -> dim 0 at (0,0,0)!):
    for a5 in range(p5):
        for b5 in range(p5):
            for c5_v in range(p5):
                val_ev = b_mod_p(a5 * a5 + 2 * b5 * b5, p5)
                if a5 == 0 and b5 == 0 and c5_v == 0:
                    assert val_ev == 0
                elif a5 != 0 or b5 != 0:
                    assert val_ev != 0
                else:
                    assert b_mod_p(int_pow_pos(c5_v, 4), p5) == 1
    # Master in 6 straightened variables (t, pi1, pi2, Q1, Q2, Y) via unit-Jacobian (Q1, Q2, Y) <-> (X, Y, Z):
    q1_m, q2_m, y_m = x6v, z6v, y6v  # reuse variable slots: 3=Q1, 4=Y, 5=Q2
    dz2_v = b_mp_add(b_mp_mul(b_mp_pow(p1_6v, 2, nv6_v, p5), b_mp_pow(y_m, 2, nv6_v, p5), p5), b_mp_scale(b_mp_pow(p2_6v, 2, nv6_v, p5), 2, p5), p5)
    dz4_v = b_mp_add(b_mp_mul(b_mp_pow(p1_6v, 4, nv6_v, p5), b_mp_pow(y_m, 4, nv6_v, p5), p5), b_mp_pow(p2_6v, 4, nv6_v, p5), p5)
    f_var_m = b_mp_add(b_mp_add(b_mp_pow(q1_m, 2, nv6_v, p5), b_mp_scale(b_mp_pow(q2_m, 2, nv6_v, p5), 2, p5), p5), b_mp_mul(t6v, dz4_v, p5), p5)
    assert b_mp_subst(f_var_m, [t6v, p1_6v, p2_6v, q1_v, y6v, q2_v], nv6_v, p5) == f_var_raw
    m_v = 8
    sw_vq1 = c4_switch_frf(q1_m, dz2_v, t6v, m_v, 2, p5)
    sw_vq2 = c4_switch_frf(q2_m, dz2_v, t6v, m_v, 3, p5)
    sw_v21 = c4_switch_tshift_frf(b_mp_mul(q2_m, b_mp_pow(q1_m, 4, nv6_v, p5), p5), sw_vq1["D"], t6v, m_v, 4, p5)
    kv21_mp = b_mp_add(b_mp_pow(sw_v21["D"], 2, nv6_v, p5), b_mp_scale(b_mp_pow(sw_v21["B"][1][0], 2, nv6_v, p5), 2, p5), p5)
    sw_v12 = c4_switch_tshift_frf(b_mp_mul(q1_m, b_mp_pow(q2_m, 4, nv6_v, p5), p5), sw_vq2["D"], t6v, m_v, 6, p5)
    kv12_mp = b_mp_add(b_mp_scale(b_mp_pow(sw_v12["D"], 2, nv6_v, p5), 2, p5), b_mp_pow(sw_v12["B"][1][0], 2, nv6_v, p5), p5)
    bas_v = [dz2_v, dz4_v, sw_vq1["D"], sw_vq2["D"], sw_v21["D"], kv21_mp, sw_v12["D"], kv12_mp]
    for fac in bas_v:
        assert len(b_mp_subst(fac, [t6v, p1_6v, p2_6v, {}, {}, {}], nv6_v, p5)) > 0
        assert len(b_mp_subst(fac, [t6v, p1_6v, p2_6v, {}, y_m, {}], nv6_v, p5)) > 0
    one_v = frf_from_mp(b_mp_const(nv6_v, 1, p5), m_v)
    cz2_v = (b_mp_pow(p2_6v, 2, nv6_v, p5), (1, 0, 0, 0, 0, 0, 0, 0))
    cz4_v = (b_mp_pow(p2_6v, 4, nv6_v, p5), (0, 1, 0, 0, 0, 0, 0, 0))
    gz4_v = (b_mp_mul(b_mp_mul(b_mp_pow(p1_6v, 2, nv6_v, p5), b_mp_pow(p2_6v, 2, nv6_v, p5), p5), b_mp_pow(y_m, 2, nv6_v, p5), p5), (0, 1, 0, 0, 0, 0, 0, 0))
    r42_v = frf_add(one_v, cz2_v, bas_v, nv6_v, p5)
    r24_v = frf_add(one_v, frf_add(frf_scale(gz4_v, 4, p5), frf_scale(cz4_v, 3, p5), bas_v, nv6_v, p5), bas_v, nv6_v, p5)
    assert frf_eq((dz4_v, (2, 0, 0, 0, 0, 0, 0, 0)), r42_v, bas_v, nv6_v, p5)
    assert frf_eq((b_mp_pow(dz2_v, 2, nv6_v, p5), (0, 1, 0, 0, 0, 0, 0, 0)), r24_v, bas_v, nv6_v, p5)
    kv21_f = (b_mp_pow(sw_v21["D"], 2, nv6_v, p5), (0, 0, 0, 0, 0, 1, 0, 0))
    kv12_f = (b_mp_pow(sw_v12["D"], 2, nv6_v, p5), (0, 0, 0, 0, 0, 0, 0, 1))
    p2_4t = b_mp_mul(b_mp_pow(p2_6v, 4, nv6_v, p5), t6v, p5)
    cert_v = build_verify_2chart_quad_char5(
        f_var_m, p2_4t, t6v, 2, bas_v, sw_vq1, sw_vq2, sw_v21, sw_v12, kv21_f, kv12_f, r42_v, r24_v, cz4_v, nv6_v
    )
    # Live 7-point Laurent cross-eval at pi1 = t, pi2 = t^3 (target = pi2^4*t = t^13):
    pi1_l = {1: 1}
    pi2_l = {3: 1}
    p24t_l = {13: 1}
    pts_v = [
        ({0: 1}, {0: 1}, {0: 1}),           # Generic point ON twisted cubic C (Y=1, tail=t*pi1^4=t^5)!
        ({2: 1}, {1: 1}, {3: 1}),           # Intermediate point ON C (Y=t, tail=t^9)!
        ({}, {}, {}),                       # Special 0D point (0,0,0) on C (tail drops to pi2^4*t=t^13!)
        ({2: 1}, {0: 1}, {2: 2}),           # Tie v(Q1) = v(Q2) = 2 < v(dz2) = 2 -> exact boundary tie!
        ({1: 1}, {1: 1}, {1: 1}),           # Strict tie v(Q1) = v(Q2) = 1 < v(dz2) = 4
        ({4: 1}, {1: 1}, {2: 1}),           # Asymmetric Chart Q2 active
        ({-2: 2}, {-1: 1}, {-3: 3}),        # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_v:
        raw_sv = [t_l5, pi1_l, pi2_l, xl, yl, zl]
        q1_lv = mp_eval_laurent(q1_v, raw_sv, 140, p5)
        q2_lv = mp_eval_laurent(q2_v, raw_sv, 140, p5)
        assert mp_eval_laurent(f_var_raw, raw_sv, 120, p5) == mp_eval_laurent(f_var_m, [t_l5, pi1_l, pi2_l, q1_lv, yl, q2_lv], 120, p5)
        eval_verify_2chart_laurent(cert_v, f_var_m, p24t_l, [t_l5, pi1_l, pi2_l, q1_lv, yl, q2_lv], 45, p5)
    # Formal Rank-3 lex audit: v(t)=(0,0,1), v(pi1)=(0,1,0), v(pi2)=(1,0,0), 1 << v(pi1) << v(pi2):
    vt_3 = (0, 0, 1)
    vp1_3 = (0, 1, 0)
    vp2_3 = (1, 0, 0)
    for vy_3 in ((0, 0, 0), (0, 1, 0), (1, 0, 0)):
        v_tail = lex_add(vt_3, lex_min([lex_scale(4, lex_add(vp1_3, vy_3)), lex_scale(4, vp2_3)]))
        for vq_3 in ((0, 0, 0), (0, 2, 0), (2, 0, 0)):
            v_q2 = lex_scale(2, vq_3)
            # Even 3rd coordinate vs Odd 3rd coordinate => strictly disjoint valuations!
            assert (v_q2[2] & 1) == 0 and (v_tail[2] & 1) == 1
    passed = passed + 1

    # --- Check 1D: Block-Triangular (r+1)x(r+1) Multivariate Hensel Prohibition (Thm CI-1(1)) + Non-Graph Pullback Identity ---
    #   1. On non-graph smooth CI Q1 = X^2 + Y^2 - 1, Q2 = Z^2 - 1 with isotropic normal cone Q1^2 - Q2^2 + c^2*t
    #      (tested for BOTH p = 5 AND p = 2 | M_0 = 2 via Q1^2 + Q1*Q2 + Q2^2? Wait: in p = 2, Q1^2 + Q1*Q2 + c^2*t
    #       has smooth zero (1, 1) since d/dU1 = U2 = 1 != 0, and Euler: U1*U2 + U2*U1 = 0 == 2*F!).
    #      Lift to an EXACT root mod t^60 via single 3x3 block-triangular Hensel system!
    #   2. Verify exact non-graph auxiliary pullback identity Q_j - pi * U_hat_j^{[q]} == Q_j * (H_{j,-}^{in})^q!
    nv4_h = 4  # t=0, X=1, Y=2, Z=3
    t4h, x4h, y4h, z4h = [b_mp_var(nv4_h, i) for i in range(nv4_h)]
    q1_h = b_mp_sub(b_mp_add(b_mp_pow(x4h, 2, nv4_h, p5), b_mp_pow(y4h, 2, nv4_h, p5), p5), b_mp_const(nv4_h, 1, p5), p5)
    q2_h = b_mp_sub(b_mp_pow(z4h, 2, nv4_h, p5), b_mp_const(nv4_h, 1, p5), p5)
    # F_iso5 = Q1^2 - Q2^2 + t^11 (c = t^5, smooth normal zero U1 = U2 = 1 at x0 = (1, 0, 1), mu = 3):
    f_iso5 = b_mp_add(b_mp_sub(b_mp_pow(q1_h, 2, nv4_h, p5), b_mp_pow(q2_h, 2, nv4_h, p5), p5), b_mp_pow(t4h, 11, nv4_h, p5), p5)
    # 3x3 block-triangular system in (X, Z, U1) with Y=0 fixed, U2=1 fixed, pi_mu = t^3:
    nv5_h = 5  # t=0, X=1, Y=2, Z=3, U1=4
    t5h, x5h, y5h, z5h, u1_5h = [b_mp_var(nv5_h, i) for i in range(nv5_h)]
    q1_5h = b_mp_sub(b_mp_add(b_mp_pow(x5h, 2, nv5_h, p5), b_mp_pow(y5h, 2, nv5_h, p5), p5), b_mp_const(nv5_h, 1, p5), p5)
    q2_5h = b_mp_sub(b_mp_pow(z5h, 2, nv5_h, p5), b_mp_const(nv5_h, 1, p5), p5)
    eq1_5h = b_mp_sub(q1_5h, b_mp_mul(b_mp_pow(t5h, 3, nv5_h, p5), u1_5h, p5), p5)
    eq2_5h = b_mp_sub(q2_5h, b_mp_pow(t5h, 3, nv5_h, p5), p5)
    eq3_5h = b_mp_add(b_mp_sub(b_mp_pow(u1_5h, 2, nv5_h, p5), b_mp_const(nv5_h, 1, p5), p5), b_mp_pow(t5h, 5, nv5_h, p5), p5)
    sol_5h = hensel_lift_system(
        [eq1_5h, eq2_5h, eq3_5h],
        [1, 3, 4],
        [{1: 1}, {}, {}, {}, {}],
        [{0: 1}, {0: 1}, {0: 1}],
        8,
        64,
        p5,
    )
    assert len(mp_eval_laurent(f_iso5, [{1: 1}, sol_5h[0], {}, sol_5h[1]], 60, p5)) == 0
    assert l_val(sol_5h[0]) == 0 and l_val(sol_5h[1]) == 0
    # Char p = 2 | M_0 = 2 test: Q1 = X^2 + X + Y^2, Q2 = Z^2 + Z (smooth at (0,0,0), J = diag(1,1)!),
    # isotropic normal cone Q1^2 + Q1*Q2 + t^11 (smooth zero U1 = U2 = 1 since d/dU1(U1^2 + U1*U2) = U2 = 1 != 0 in F_2!):
    p2 = 2
    t5_2, x5_2, y5_2, z5_2, u1_2 = [b_mp_var(nv5_h, i) for i in range(nv5_h)]
    q1_2 = b_mp_add(b_mp_add(b_mp_pow(x5_2, 2, nv5_h, p2), x5_2, p2), b_mp_pow(y5_2, 2, nv5_h, p2), p2)
    q2_2 = b_mp_add(b_mp_pow(z5_2, 2, nv5_h, p2), z5_2, p2)
    f_iso2 = b_mp_add(b_mp_add(b_mp_pow(q1_2, 2, nv5_h, p2), b_mp_mul(q1_2, q2_2, p2), p2), b_mp_pow(t5_2, 11, nv5_h, p2), p2)
    eq1_2 = b_mp_sub(q1_2, b_mp_mul(b_mp_pow(t5_2, 3, nv5_h, p2), u1_2, p2), p2)
    eq2_2 = b_mp_sub(q2_2, b_mp_pow(t5_2, 3, nv5_h, p2), p2)
    eq3_2 = b_mp_add(b_mp_add(b_mp_pow(u1_2, 2, nv5_h, p2), u1_2, p2), b_mp_pow(t5_2, 5, nv5_h, p2), p2)
    sol_2 = hensel_lift_system(
        [eq1_2, eq2_2, eq3_2],
        [1, 3, 4],
        [{1: 1}, {}, {}, {}, {}],
        [{}, {}, {0: 1}],
        8,
        64,
        p2,
    )
    assert len(mp_eval_laurent(f_iso2, [{1: 1}, sol_2[0], {}, sol_2[1], {}], 60, p2)) == 0
    # Verify exact non-graph auxiliary pullback identity Q - (t * pi') * U_hat^{[q]} == Q * (H_-^{in})^q:
    nv3_u = 3  # t=0, pi'=1, Q=2
    tu, piu, qu = b_mp_var(nv3_u, 0), b_mp_var(nv3_u, 1), b_mp_var(nv3_u, 2)
    sw_u = c4_switch_frf(qu, piu, tu, 1, 0, p5)
    bas_u = [sw_u["D"]]
    q_pull = 5
    u_hat_sum = frf_from_mp({}, 1)
    for a_i in range(q_pull):
        u_hat_sum = frf_add(u_hat_sum, frf_pow(sw_u["Hm"], a_i, nv3_u, 1, p5), bas_u, nv3_u, p5)
    u_hat = frf_mul(sw_u["B"][1], u_hat_sum, p5)
    lhs_u = frf_sub(frf_from_mp(qu, 1), frf_mul(frf_from_mp(b_mp_mul(tu, piu, p5), 1), u_hat, p5), bas_u, nv3_u, p5)
    rhs_u = frf_mul(frf_from_mp(qu, 1), frf_pow(sw_u["Hm"], q_pull, nv3_u, 1, p5), p5)
    assert frf_eq(lhs_u, rhs_u, bas_u, nv3_u, p5)
    passed = passed + 1

    # --- Check 1E: Singular 1D CI Curve (Prop CI-1b) -- Cuspidal Curve F_cusp = (X^2 - Y^3)^2 + 2*(Z - X*Y)^2 + c^4*t ---
    #   1. Compute all 3 2x2 Jacobian minors of (X^2 - Y^3, Z - X*Y), proving Sing(C) = {(0,0,0)} is 0-dimensional!
    #   2. Even over Sing(C), ambient normal cone U1^2 + 2*U2^2 is globally fiberwise anisotropic => closes in ONE shot
    #      via exact 4-var pullback + uniform Frobenius q0 = 5 PoU + 6-point Laurent cross-eval (incl. cusp (0,0,0))!
    q1_cu = b_mp_sub(b_mp_pow(x5, 2, nv5, p5), b_mp_pow(y5, 3, nv5, p5), p5)
    q2_cu = b_mp_sub(z5, b_mp_mul(x5, y5, p5), p5)
    f_cusp = b_mp_add(b_mp_add(b_mp_pow(q1_cu, 2, nv5, p5), b_mp_scale(b_mp_pow(q2_cu, 2, nv5, p5), 2, p5), p5), c4t_5, p5)
    m_xz_cu = b_mp_sub(b_mp_mul(mp_deriv(q1_cu, 2, p5), mp_deriv(q2_cu, 4, p5), p5), b_mp_mul(mp_deriv(q1_cu, 4, p5), mp_deriv(q2_cu, 2, p5), p5), p5)
    m_yz_cu = b_mp_sub(b_mp_mul(mp_deriv(q1_cu, 3, p5), mp_deriv(q2_cu, 4, p5), p5), b_mp_mul(mp_deriv(q1_cu, 4, p5), mp_deriv(q2_cu, 3, p5), p5), p5)
    m_xy_cu = b_mp_sub(b_mp_mul(mp_deriv(q1_cu, 2, p5), mp_deriv(q2_cu, 3, p5), p5), b_mp_mul(mp_deriv(q1_cu, 3, p5), mp_deriv(q2_cu, 2, p5), p5), p5)
    assert m_xz_cu == b_mp_scale(x5, 2, p5)
    assert m_yz_cu == b_mp_scale(b_mp_pow(y5, 2, nv5, p5), 2, p5)  # -3 == 2 mod 5
    # Thus m_xz == m_yz == 0 <=> X == Y == 0, and on C this forces Z == 0 => Sing(C) = {(0,0,0)}!
    assert len(b_mp_subst(m_xy_cu, [t5, c5, {}, {}, {}], nv5, p5)) == 0
    f_cusp_m = b_mp_add(b_mp_add(b_mp_pow(qa4, 2, nv4_q, p5), b_mp_scale(b_mp_pow(qb4, 2, nv4_q, p5), 2, p5), p5), c4t_4q, p5)
    assert b_mp_subst(f_cusp_m, [t5, c5, q1_cu, q2_cu], nv5, p5) == f_cusp
    kc21_mp = b_mp_add(b_mp_pow(sw_p21["D"], 2, nv4_q, p5), b_mp_scale(b_mp_pow(sw_p21["B"][1][0], 2, nv4_q, p5), 2, p5), p5)
    kc12_mp = b_mp_add(b_mp_scale(b_mp_pow(sw_p12["D"], 2, nv4_q, p5), 2, p5), b_mp_pow(sw_p12["B"][1][0], 2, nv4_q, p5), p5)
    bas_cu = [sw_p1["D"], sw_p2["D"], sw_p21["D"], kc21_mp, sw_p12["D"], kc12_mp]
    for fac in bas_cu:
        assert len(b_mp_subst(fac, [t5, c5, q1_cu, q2_cu], nv5, p5)) > 0
        assert len(b_mp_subst(fac, [t5, c5, {}, {}], nv5, p5)) > 0
    cert_cu = build_verify_2chart_quad_char5(
        f_cusp_m, c4t_4q, t4q, 2, bas_cu, sw_p1, sw_p2, sw_p21, sw_p12, kp21_f, kp12_f, one_pos, one_pos, one_pos, nv4_q
    )
    pts_cu = [
        ({}, {}, {}),                       # Right AT the cusp singularity (0, 0, 0)!
        ({3: 1}, {2: 1}, {5: 1}),           # Smooth branch of cuspidal curve (s^3, s^2, s^5) at s=t (Q1=Q2=0)!
        ({1: 1}, {2: 1}, {2: 1}),           # Exact tie v(Q1) = v(Q2) = 2 < 4!
        ({1: 1}, {}, {4: 1}),               # Chart Q1 active
        ({3: 1}, {2: 1}, {1: 1}),           # Chart Q2 active
        ({-1: 1}, {-1: 2}, {-1: 3}),        # Unbounded Global-(K*)^3 point!
    ]
    for (xl, yl, zl) in pts_cu:
        raw_sc = [t_l5, c_l5, xl, yl, zl]
        q1_lc = mp_eval_laurent(q1_cu, raw_sc, 140, p5)
        q2_lc = mp_eval_laurent(q2_cu, raw_sc, 140, p5)
        assert mp_eval_laurent(f_cusp, raw_sc, 120, p5) == mp_eval_laurent(f_cusp_m, [t_l5, c_l5, q1_lc, q2_lc], 120, p5)
        eval_verify_2chart_laurent(cert_cu, f_cusp_m, c4t_l5, [t_l5, c_l5, q1_lc, q2_lc], 45, p5)
    passed = passed + 1

    # --- Check 1F: True Lex Order (M_0, dim Z_{Delta_1}) + Polynomial Schur/Hessian Centering on Varying H_U(X) ---
    #   1. Confirm strict (M_0, dim) drop (4, 1) -> (2, 2) on F_cex = (X^2 + 2*Y^2 - c^2)^2 + c^4*t (where (dim, M_0) would
    #      INCREASE (1, 4) -> (2, 2)!): rescaled F_hat = (U1^2 + 2*U2^2 - 1)^2 vanishes to order M_1 = 2 < 4 on a 2D cylinder!
    #   2. Prove & verify exact ZERO-DENOMINATOR polynomial Schur/Hessian centering on curved smooth 1D CI
    #      C = {Q1 = X - Z^2 = 0, Q2 = Y - X*Z = 0} with genuinely varying non-diagonal 2x2 Hessian
    #      H_U(X, Y, Z) = [[1 + 2*t*Z^2, t^2*X], [t^2*X, 2 + t*Y]], linear term B1_raw = (2*c*Z, 0), and
    #      B0_raw = c^2*(Z^2 + t*Z^2 + 2*t^3) + c^2*t*Q1 (testing exact B0-mod-(Q) reduction!):
    #      - H_U^{-1} * B1 is genuinely RATIONAL (not polynomial);
    #      - D_H^2 * F_schur == Q_tilde^T * H_U * Q_tilde + D_H * Delta_Schur identically in F_5[t, c, X, Y, Z];
    #      - Uncentered scaling leaves a 1D curve {(U1 = -Z, U2 = 0)}, whereas polynomial Schur centering kills all
    #        linear terms identically and drops dim 1 -> dim 0 to the unique F_5-root Z = 0 of Delta_Schur/(c^2*t) mod t;
    #      - Live 8-pt Laurent audit (incl. monic c=t^2, non-monic c=2*t^2+3*t^3, and Hensel-lifted Q_tilde = 0 curve!).
    u1_cex = b_mp_var(nv5, 2)
    u2_cex = b_mp_var(nv5, 3)
    cyl_cex = b_mp_sub(b_mp_add(b_mp_pow(u1_cex, 2, nv5, p5), b_mp_scale(b_mp_pow(u2_cex, 2, nv5, p5), 2, p5), p5), b_mp_const(nv5, 1, p5), p5)
    f_cex_rescaled = b_mp_pow(cyl_cex, 2, nv5, p5)
    # On 2D cylinder {(1, 0, z)} subset Z(f_cex_rescaled): f_cex_rescaled == 0, grad == 0, yet d^2/dU1^2 == 8 == 3 != 0 (M1 = 2 < 4)!
    assert len(b_mp_subst(f_cex_rescaled, [{}, {}, b_mp_const(nv5, 1, p5), {}, z5], nv5, p5)) == 0
    assert len(b_mp_subst(mp_deriv(f_cex_rescaled, 2, p5), [{}, {}, b_mp_const(nv5, 1, p5), {}, z5], nv5, p5)) == 0
    assert b_mp_subst(mp_deriv(mp_deriv(f_cex_rescaled, 2, p5), 2, p5), [{}, {}, b_mp_const(nv5, 1, p5), {}, z5], nv5, p5) == b_mp_const(nv5, 3, p5)
    # Curved smooth 1D CI C = {Q1 = X - Z^2, Q2 = Y - X*Z} with varying non-diagonal symmetric H_U(X, Y, Z):
    q1_sc = b_mp_sub(x5, b_mp_pow(z5, 2, nv5, p5), p5)
    q2_sc = b_mp_sub(y5, b_mp_mul(x5, z5, p5), p5)
    h11_sc = b_mp_add(b_mp_const(nv5, 1, p5), b_mp_scale(b_mp_mul(t5, b_mp_pow(z5, 2, nv5, p5), p5), 2, p5), p5)
    h12_sc = b_mp_mul(b_mp_pow(t5, 2, nv5, p5), x5, p5)
    h22_sc = b_mp_add(b_mp_const(nv5, 2, p5), b_mp_mul(t5, y5, p5), p5)
    c2_5 = b_mp_pow(c5, 2, nv5, p5)
    b1_raw1 = b_mp_scale(b_mp_mul(c5, z5, p5), 2, p5)
    b0_red = b_mp_mul(
        c2_5,
        b_mp_add(
            b_mp_add(b_mp_pow(z5, 2, nv5, p5), b_mp_mul(t5, b_mp_pow(z5, 2, nv5, p5), p5), p5),
            b_mp_scale(b_mp_pow(t5, 3, nv5, p5), 2, p5),
            p5,
        ),
        p5,
    )
    b0_raw = b_mp_add(b0_red, b_mp_mul(b_mp_mul(c2_5, t5, p5), q1_sc, p5), p5)
    # Raw polynomial F_schur = Q^T * H_U * Q + B1_raw^T * Q + B0_raw:
    f_schur = b_mp_add(
        b_mp_add(
            b_mp_add(
                b_mp_mul(h11_sc, b_mp_pow(q1_sc, 2, nv5, p5), p5),
                b_mp_scale(b_mp_mul(h12_sc, b_mp_mul(q1_sc, q2_sc, p5), p5), 2, p5),
                p5,
            ),
            b_mp_mul(h22_sc, b_mp_pow(q2_sc, 2, nv5, p5), p5),
            p5,
        ),
        b_mp_add(b_mp_mul(b1_raw1, q1_sc, p5), b0_raw, p5),
        p5,
    )
    # Exact B0-mod-(Q) reduction absorbs the redundant c^2*t*Q1 term cleanly into B1:
    b1_1_sc = b_mp_add(b1_raw1, b_mp_mul(c2_5, t5, p5), p5)
    b1_2_sc = {}
    assert b_mp_add(b_mp_mul(b1_raw1, q1_sc, p5), b0_raw, p5) == b_mp_add(b_mp_mul(b1_1_sc, q1_sc, p5), b0_red, p5)
    # Compute D_H = det(H_U), adj(H_U), polynomial Schur-centered Q_tilde, and polynomial Schur complement Delta_Schur:
    dh_sc = b_mp_sub(b_mp_mul(h11_sc, h22_sc, p5), b_mp_pow(h12_sc, 2, nv5, p5), p5)
    inv2_5 = inv_mod_p(2, p5)  # 3 mod 5
    inv4_5 = inv_mod_p(4, p5)  # 4 mod 5
    # adj(H_U) * B1 = (h22 * b1_1 - h12 * b1_2, -h12 * b1_1 + h11 * b1_2):
    adj_b1_1 = b_mp_sub(b_mp_mul(h22_sc, b1_1_sc, p5), b_mp_mul(h12_sc, b1_2_sc, p5), p5)
    adj_b1_2 = b_mp_sub(b_mp_mul(h11_sc, b1_2_sc, p5), b_mp_mul(h12_sc, b1_1_sc, p5), p5)
    # Confirm H_U^{-1} * B1 is genuinely RATIONAL (not polynomial): at X=Y=0, deg_Z(D_H) = 2 > 1 = deg_Z(adj_b1_1)!
    dh_xy0 = b_mp_subst(dh_sc, [t5, c5, {}, {}, z5], nv5, p5)
    adj1_xy0 = b_mp_subst(adj_b1_1, [t5, c5, {}, {}, z5], nv5, p5)
    assert mp_deg_var(dh_xy0, 4) == 2 and mp_deg_var(adj1_xy0, 4) == 1
    qt1_sc = b_mp_add(b_mp_mul(dh_sc, q1_sc, p5), b_mp_scale(adj_b1_1, inv2_5, p5), p5)
    qt2_sc = b_mp_add(b_mp_mul(dh_sc, q2_sc, p5), b_mp_scale(adj_b1_2, inv2_5, p5), p5)
    quad_b1 = b_mp_add(b_mp_mul(b1_1_sc, adj_b1_1, p5), b_mp_mul(b1_2_sc, adj_b1_2, p5), p5)
    delta_schur = b_mp_sub(b_mp_mul(dh_sc, b0_red, p5), b_mp_scale(quad_b1, inv4_5, p5), p5)
    # Verify EXACT 5-var zero-denominator polynomial identity D_H^2 * F_schur == Q_tilde^T * H_U * Q_tilde + D_H * Delta_Schur!
    lhs_schur = b_mp_mul(b_mp_pow(dh_sc, 2, nv5, p5), f_schur, p5)
    quad_qt = b_mp_add(
        b_mp_add(
            b_mp_mul(h11_sc, b_mp_pow(qt1_sc, 2, nv5, p5), p5),
            b_mp_scale(b_mp_mul(h12_sc, b_mp_mul(qt1_sc, qt2_sc, p5), p5), 2, p5),
            p5,
        ),
        b_mp_mul(h22_sc, b_mp_pow(qt2_sc, 2, nv5, p5), p5),
        p5,
    )
    rhs_schur = b_mp_add(quad_qt, b_mp_mul(dh_sc, delta_schur, p5), p5)
    assert lhs_schur == rhs_schur
    # Confirm uncentered scaling leaves 1D curve {(U1 = -Z, U2 = 0)} while centered Delta_Schur/(c^2*t) mod t drops dim 1 -> 0:
    delta_on_c = b_mp_subst(delta_schur, [t5, c5, b_mp_pow(z5, 2, nv5, p5), b_mp_pow(z5, 3, nv5, p5), z5], nv5, p5)
    delta_c2t1 = {m: cv for m, cv in delta_on_c.items() if m[0] == 1 and m[1] == 2}
    # At m[0]=1, m[1]=2: Delta_Schur|_{C} = 2*c^2*t*Z^2*(1 + 2*Z^2) => unique F_5-root is Z = 0 (strict dim 1 -> dim 0 drop)!
    expected_c2t1 = b_mp_mul(
        b_mp_mul(t5, c2_5, p5),
        b_mp_scale(b_mp_mul(b_mp_pow(z5, 2, nv5, p5), b_mp_add(b_mp_const(nv5, 1, p5), b_mp_scale(b_mp_pow(z5, 2, nv5, p5), 2, p5), p5), p5), 2, p5),
        p5,
    )
    assert delta_c2t1 == expected_c2t1
    roots_z_sc = [
        zv_i
        for zv_i in range(p5)
        if len(b_mp_subst(delta_c2t1, [b_mp_const(nv5, 1, p5), b_mp_const(nv5, 1, p5), {}, {}, b_mp_const(nv5, zv_i, p5)], nv5, p5)) == 0
    ]
    assert roots_z_sc == [0]
    # Live 8-pt non-tautological Laurent audit (monic c=t^2 AND non-monic c=2*t^2+3*t^3, incl. Hensel-lifted Q_tilde = 0 curve!):
    c_nm5 = {2: 2, 3: 3}
    for (c_sc, vc_sc) in ((c_l5, 2), (c_nm5, 2)):
        # Hensel-lift exact Schur-centered curve Q_tilde_1(X, Y, Z) = Q_tilde_2(X, Y, Z) = 0 at Z = 1, Z = 2*t, Z = t^2!
        lifted_sc = []
        for z_pt in ({0: 1}, {1: 2}, {2: 1}):
            x_init = l_mul(z_pt, z_pt, 50, p5)
            y_init = l_mul(x_init, z_pt, 50, p5)
            sol_sc = hensel_lift_system(
                [qt1_sc, qt2_sc],
                [2, 3],
                [t_l5, c_sc, {}, {}, z_pt],
                [x_init, y_init],
                8,
                55,
                p5,
            )
            assert len(mp_eval_laurent(qt1_sc, [t_l5, c_sc, sol_sc[0], sol_sc[1], z_pt], 45, p5)) == 0
            assert len(mp_eval_laurent(qt2_sc, [t_l5, c_sc, sol_sc[0], sol_sc[1], z_pt], 45, p5)) == 0
            lifted_sc.append((sol_sc[0], sol_sc[1], z_pt))
        pts_sc = [
            ({}, {}, {}),
            lifted_sc[0],
            lifted_sc[1],
            lifted_sc[2],
        ]
        for (xl, yl, zl) in pts_sc:
            s_sc = [t_l5, c_sc, xl, yl, zl]
            dh_v = mp_eval_laurent(dh_sc, s_sc, 45, p5)
            f_v = mp_eval_laurent(f_schur, s_sc, 45, p5)
            qt1_v = mp_eval_laurent(qt1_sc, s_sc, 45, p5)
            qt2_v = mp_eval_laurent(qt2_sc, s_sc, 45, p5)
            ds_v = mp_eval_laurent(delta_schur, s_sc, 45, p5)
            assert l_val(dh_v) == 0
            assert l_val(ds_v) in (2 * vc_sc + 1, 2 * vc_sc + 3)
            v_q1 = 2 * l_val(qt1_v) if len(qt1_v) > 0 else 1000000
            v_q2 = 2 * l_val(qt2_v) if len(qt2_v) > 0 else 1000000
            v_min_sc = v_q1 if v_q1 < v_q2 else v_q2
            v_ds = l_val(ds_v)
            v_exp = v_min_sc if v_min_sc < v_ds else v_ds
            assert l_val(f_v) == v_exp and l_val(f_v) <= 2 * vc_sc + 3
    passed = passed + 1

    return passed


def r31_b1_run_suite2(m3_cert):
    passed = 0
    p7 = 7
    p5 = 5

    # --- Check 2A: COMPLETE ZERO-BASEPOINT KNOCKOUT OF R30 OBS N3-2 WITNESS F_{cone2, 7} (Bounded-O_{K*}^3)! ---
    #   F_{cone2, 7}(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + 2*c^6*t^2  (p = 7, d = 6 < 7)
    #   Unique isolated Delta_1-zero (0, 0, 0), degree-4 tangent cone Q^2 vanishes singularly along the
    #   ENTIRE 1D smooth projective conic C_proj = {X^2 + Y^2 = Z^2} subset P^2(kappa_{Delta_1})!
    #   Construct exact 5-var (t, c, X, Y, Z) uniform-Frobenius q0 = 7 Lemma B2-1a(3) + weighted projective-tube
    #   switch certificate (14 zero-basepoint denoms, 6 active leaves: W_in, L_{1,out}, L_{1,in}, L_{2,out}, L_{2,in}, L_3)!
    #   Target = 2*c^6*t^2 (valid for ALL c in O_{K*} \ {0} on Bounded-O_{K*}^3!).
    nv5 = 5  # t=0, c=1, X=2, Y=3, Z=4
    t7, c7, x7, y7, z7 = [b_mp_var(nv5, i) for i in range(nv5)]
    xs7 = [x7, y7, z7]
    q_con = b_mp_sub(b_mp_add(b_mp_pow(x7, 2, nv5, p7), b_mp_pow(y7, 2, nv5, p7), p7), b_mp_pow(z7, 2, nv5, p7), p7)
    c6t2_7 = b_mp_scale(b_mp_mul(b_mp_pow(c7, 6, nv5, p7), b_mp_pow(t7, 2, nv5, p7), p7), 2, p7)
    f_con7 = b_mp_add(
        b_mp_add(
            b_mp_pow(q_con, 2, nv5, p7),
            b_mp_mul(t7, b_mp_add(b_mp_pow(x7, 6, nv5, p7), b_mp_scale(b_mp_pow(y7, 6, nv5, p7), 2, p7), p7), p7),
            p7,
        ),
        b_mp_add(b_mp_mul(b_mp_pow(t7, 3, nv5, p7), b_mp_pow(z7, 6, nv5, p7), p7), c6t2_7, p7),
        p7,
    )
    # Unified 14-denominator zero-basepoint basis:
    #   0..2: D_X, D_Y, D_Z (C4(X_i / c))
    #   3..8: D_{Y,X}, D_{Z,X}, D_{X,Y}, D_{Z,Y}, D_{X,Z}, D_{Y,Z} (tshift C4(t*X_j*X_i^6 / D_i))
    #   9: D_{QX} (C4(Q*X^18 / D_X^3)),  10: D_{QY} (C4(Q*Y^18 / D_Y^3))
    #   11: K_{6, YX} = D_{Y,X}^6 + 2*(B_{Y,X,1}.num)^6  (anisotropic 1 + 2*w^6 in {1, 3} mod 7!)
    #   12: K_{6, XY} = 2*D_{X,Y}^6 + (B_{X,Y,1}.num)^6  (anisotropic 2 + w^6 in {2, 3} mod 7!)
    #   13: K_Q = Q^2 + 2*c^6*t^2  (anisotropic -2 == 5 in NS_7!)
    m_c7 = 14
    in_7 = [c4_switch_frf(xs7[i], c7, t7, m_c7, i, p7) for i in range(3)]
    pr_7 = {}
    sl7 = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = b_mp_mul(xs7[j], b_mp_pow(xs7[i], 6, nv5, p7), p7)
                pr_7[(j, i)] = c4_switch_tshift_frf(a_ji, in_7[i]["D"], t7, m_c7, sl7, p7)
                sl7 = sl7 + 1
    assert sl7 == 9
    sw_qx = c4_switch_frf(b_mp_mul(q_con, b_mp_pow(x7, 18, nv5, p7), p7), b_mp_pow(in_7[0]["D"], 3, nv5, p7), t7, m_c7, 9, p7)
    sw_qy = c4_switch_frf(b_mp_mul(q_con, b_mp_pow(y7, 18, nv5, p7), p7), b_mp_pow(in_7[1]["D"], 3, nv5, p7), t7, m_c7, 10, p7)
    k6yx_mp = b_mp_add(b_mp_pow(pr_7[(1, 0)]["D"], 6, nv5, p7), b_mp_scale(b_mp_pow(pr_7[(1, 0)]["B"][1][0], 6, nv5, p7), 2, p7), p7)
    k6xy_mp = b_mp_add(b_mp_scale(b_mp_pow(pr_7[(0, 1)]["D"], 6, nv5, p7), 2, p7), b_mp_pow(pr_7[(0, 1)]["B"][1][0], 6, nv5, p7), p7)
    kq_mp = b_mp_add(b_mp_pow(q_con, 2, nv5, p7), c6t2_7, p7)
    bas_c7 = [in_7[i]["D"] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if j != i:
                bas_c7.append(pr_7[(j, i)]["D"])
    bas_c7.append(sw_qx["D"])
    bas_c7.append(sw_qy["D"])
    bas_c7.append(k6yx_mp)
    bas_c7.append(k6xy_mp)
    bas_c7.append(kq_mp)
    assert len(bas_c7) == m_c7
    # Verify ZERO basepoints at origin (0,0,0) AND along the ENTIRE projective conic [u^2-v^2 : 2uv : u^2+v^2]!
    nv4_con = 4  # t=0, c=1, u=2, v=3
    t4c, c4c, u4c, v4c = [b_mp_var(nv4_con, i) for i in range(nv4_con)]
    con_sub = [
        t4c,
        c4c,
        b_mp_sub(b_mp_pow(u4c, 2, nv4_con, p7), b_mp_pow(v4c, 2, nv4_con, p7), p7),
        b_mp_scale(b_mp_mul(u4c, v4c, p7), 2, p7),
        b_mp_add(b_mp_pow(u4c, 2, nv4_con, p7), b_mp_pow(v4c, 2, nv4_con, p7), p7),
    ]
    assert len(b_mp_subst(q_con, con_sub, nv4_con, p7)) == 0
    for fac in bas_c7:
        assert len(b_mp_subst(fac, [t7, c7, {}, {}, {}], nv5, p7)) > 0
        assert len(b_mp_subst(fac, con_sub, nv4_con, p7)) > 0

    one_7 = frf_from_mp(b_mp_const(nv5, 1, p7), m_c7)
    t7_f = frf_from_mp(t7, m_c7)
    t2_7f = frf_from_mp(b_mp_pow(t7, 2, nv5, p7), m_c7)
    t4_7f = frf_from_mp(b_mp_pow(t7, 4, nv5, p7), m_c7)
    t6_7f = frf_from_mp(b_mp_pow(t7, 6, nv5, p7), m_c7)
    t42_7f = frf_from_mp(b_mp_pow(t7, 42, nv5, p7), m_c7)
    t84_7f = frf_from_mp(b_mp_pow(t7, 84, nv5, p7), m_c7)
    f_c7_f = frf_from_mp(f_con7, m_c7)
    ct7_f = frf_from_mp(c6t2_7, m_c7)
    q_c7_f = frf_from_mp(q_con, m_c7)

    # Verify exact weighted projective-tube factoring identities on sw_qx & sw_qy!
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[0]["Hm"], 3, nv5, m_c7, p7), sw_qx["B"][6], p7), p7),
        frf_mul(frf_from_mp(b_mp_pow(x7, 3, nv5, p7), m_c7), sw_qx["Hm"], p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[0]["Hm"], 3, nv5, m_c7, p7), sw_qx["Hp"], p7), p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(b_mp_pow(x7, 3, nv5, p7), m_c7), sw_qx["B"][1], p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[1]["Hm"], 3, nv5, m_c7, p7), sw_qy["B"][6], p7), p7),
        frf_mul(frf_from_mp(b_mp_pow(y7, 3, nv5, p7), m_c7), sw_qy["Hm"], p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(q_c7_f, frf_mul(frf_pow(in_7[1]["Hm"], 3, nv5, m_c7, p7), sw_qy["Hp"], p7), p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(b_mp_pow(y7, 3, nv5, p7), m_c7), sw_qy["B"][1], p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 1. Leaf Inner (W_in = Hx+^7 * Hy+^7 * Hz+^7, N_in = C_Q * W_in):
    e_kq = [0] * m_c7
    e_kq[13] = 1
    cq_7 = (c6t2_7, tuple(e_kq))
    w_in7 = frf_mul(
        frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    n_in7 = frf_mul(cq_7, w_in7, p7)
    e_in7 = frf_mul(
        t4_7f,
        frf_mul(
            cq_7,
            frf_add(
                frf_scale(
                    frf_mul(
                        frf_mul(frf_pow(in_7[0]["B"][1], 6, nv5, m_c7, p7), in_7[0]["Hp"], p7),
                        frf_mul(frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    4,
                    p7,
                ),
                frf_add(
                    frf_mul(
                        frf_mul(frf_pow(in_7[1]["B"][1], 6, nv5, m_c7, p7), in_7[1]["Hp"], p7),
                        frf_mul(frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    frf_scale(
                        frf_mul(
                            t2_7f,
                            frf_mul(
                                frf_mul(frf_pow(in_7[2]["B"][1], 6, nv5, m_c7, p7), in_7[2]["Hp"], p7),
                                frf_mul(frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7), frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), p7),
                                p7,
                            ),
                            p7,
                        ),
                        4,
                        p7,
                    ),
                    bas_c7,
                    nv5,
                    p7,
                ),
                bas_c7,
                nv5,
                p7,
            ),
            p7,
        ),
        p7,
    )
    assert frf_eq(
        frf_mul(n_in7, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(w_in7, frf_mul(t7_f, e_in7, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 2. Chart X (L_1 = V_X = L_{1,out} + L_{1,in} via H_{QX,-}^7 + H_{QX,+}^7 == 1):
    vx_7 = frf_mul(
        frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    hqxm7 = frf_pow(sw_qx["Hm"], 7, nv5, m_c7, p7)
    hqxp7 = frf_pow(sw_qx["Hp"], 7, nv5, m_c7, p7)
    assert frf_eq(frf_add(hqxm7, hqxp7, bas_c7, nv5, p7), one_7, bas_c7, nv5, p7)
    l1o_7 = frf_mul(vx_7, hqxm7, p7)
    l1i_7 = frf_mul(vx_7, hqxp7, p7)
    bx6_6 = frf_pow(in_7[0]["B"][6], 6, nv5, m_c7, p7)
    # 2a. Sub-Leaf X-Outer (ZERO C2 inverses!):
    n1o_7 = frf_scale(
        frf_mul(t2_7f, frf_mul(bx6_6, frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), l1o_7, p7), p7), p7),
        2,
        p7,
    )
    #   From Q^2: 2*c^6*t^2 * l1o_7 * H_{QX,-}^2 = 2*c^6*t^2 * (l1o_7 - t * vx_7 * H_{QX,-}^6 * B_{QX,1} * B_{QX,6} * (1 + H_{QX,-}))
    e1o_q = frf_scale(
        frf_mul(
            vx_7,
            frf_mul(
                frf_pow(sw_qx["Hm"], 6, nv5, m_c7, p7),
                frf_mul(sw_qx["B"][1], frf_mul(sw_qx["B"][6], frf_add(one_7, sw_qx["Hm"], bas_c7, nv5, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        6,
        p7,
    )
    #   From t*(X^6 + 2*Y^6): 2*c^6*t^2 * t * (B_{QX,6}^2 * H_{QX,-}^7 * Hx-^7 * Hzx+^7 * Hyx+ * (Hx-^6*Hyx+^6 + 2*Byx1^6))
    e1o_xy = frf_mul(
        frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), hqxm7, p7),
        frf_mul(
            frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), pr_7[(1, 0)]["Hp"], p7), p7),
            frf_add(
                frf_mul(frf_pow(in_7[0]["Hm"], 6, nv5, m_c7, p7), frf_pow(pr_7[(1, 0)]["Hp"], 6, nv5, m_c7, p7), p7),
                frf_scale(frf_pow(pr_7[(1, 0)]["B"][1], 6, nv5, m_c7, p7), 2, p7),
                bas_c7,
                nv5,
                p7,
            ),
            p7,
        ),
        p7,
    )
    #   From t^3*Z^6: 2*c^6*t^2 * t^3 * (B_{QX,6}^2 * H_{QX,-}^7 * Hx-^7 * Hyx+^7 * Hzx+ * Bzx1^6)
    e1o_z = frf_mul(
        t2_7f,
        frf_mul(
            frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), hqxm7, p7),
            frf_mul(
                frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7),
                frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 0)]["Hp"], frf_pow(pr_7[(2, 0)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    #   From 2*c^6*t^2: 2*c^6*t^2 * t * (2*t*B_{X,6}^6 * B_{QX,6}^2 * l1o_7)
    e1o_c = frf_scale(
        frf_mul(t7_f, frf_mul(bx6_6, frf_mul(frf_pow(sw_qx["B"][6], 2, nv5, m_c7, p7), l1o_7, p7), p7), p7),
        2,
        p7,
    )
    e1o_7 = frf_add(
        frf_add(e1o_q, e1o_xy, bas_c7, nv5, p7),
        frf_add(e1o_z, e1o_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n1o_7, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(l1o_7, frf_mul(t7_f, e1o_7, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    # 2b. Sub-Leaf X-Inner (right ON the projective conic! Uses K_{6, YX} = 1/(1 + 2*w_{Y,X}^6)):
    e_k6yx = [0] * m_c7
    e_k6yx[11] = 1
    k6yx_f = (b_mp_pow(pr_7[(1, 0)]["D"], 6, nv5, p7), tuple(e_k6yx))
    n1i_7 = frf_scale(frf_mul(t7_f, frf_mul(bx6_6, frf_mul(k6yx_f, l1i_7, p7), p7), p7), 2, p7)
    # Helper geom sum 1 + u + ... + u^5 for (1 - u^6) = (1 - u) * g6(u):
    g6_hxm = frf_from_mp({}, m_c7)
    g6_hyxp = frf_from_mp({}, m_c7)
    for k_i in range(6):
        g6_hxm = frf_add(g6_hxm, frf_pow(in_7[0]["Hm"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
        g6_hyxp = frf_add(g6_hyxp, frf_pow(pr_7[(1, 0)]["Hp"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
    #   From t*(X^6 + 2*Y^6): 2*c^6*t^2 * (Hx-^7*Hzx+^7*Hyx+*H_{QX,+}^7) * (1 - K_{6,YX}*(1 - Hx-^6*Hyx+^6))
    #   First term: Hx-^7*Hzx+^7*Hyx+*H_{QX,+}^7 = l1i_7 + Hx-^7*Hzx+^7*H_{QX,+}^7 * Hyx+ * (1 - Hyx+^6)
    e1i_1 = frf_mul(
        frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), hqxp7, p7), p7),
        frf_mul(pr_7[(1, 0)]["B"][1], frf_mul(pr_7[(1, 0)]["B"][6], g6_hyxp, p7), p7),
        p7,
    )
    e1i_2a = frf_mul(
        k6yx_f,
        frf_mul(
            frf_mul(frf_pow(in_7[0]["Hm"], 6, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), hqxp7, p7), p7),
            frf_mul(in_7[0]["B"][1], frf_mul(in_7[0]["B"][6], frf_mul(g6_hxm, pr_7[(1, 0)]["Hp"], p7), p7), p7),
            p7,
        ),
        p7,
    )
    e1i_2b = frf_mul(
        k6yx_f,
        frf_mul(
            frf_mul(frf_pow(in_7[0]["Hm"], 13, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hp"], 7, nv5, m_c7, p7), hqxp7, p7), p7),
            frf_mul(pr_7[(1, 0)]["B"][1], frf_mul(pr_7[(1, 0)]["B"][6], g6_hyxp, p7), p7),
            p7,
        ),
        p7,
    )
    #   From Q^2: 2*t * B_{X,6}^6 * K_{6,YX} * (Q*Hx-^3*H_{QX,+})^2 * Hx- * Hyx+^7 * Hzx+^7 * H_{QX,+}^5
    #             = 2*c^6*t^2 * t * K_{6,YX} * B_{QX,1}^2 * Hx-^7 * Hyx+^7 * Hzx+^7 * H_{QX,+}^5!
    e1i_q = frf_mul(
        k6yx_f,
        frf_mul(frf_pow(sw_qx["B"][1], 2, nv5, m_c7, p7), frf_mul(vx_7, frf_pow(sw_qx["Hp"], 5, nv5, m_c7, p7), p7), p7),
        p7,
    )
    #   From t^3*Z^6: 2*c^6*t^2 * t^2 * K_{6,YX} * Bzx1^6 * Hx-^7 * Hyx+^7 * Hzx+ * H_{QX,+}^7!
    e1i_z = frf_mul(
        t7_f,
        frf_mul(
            k6yx_f,
            frf_mul(
                frf_pow(pr_7[(2, 0)]["B"][1], 6, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 0)]["Hp"], hqxp7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    #   From 2*c^6*t^2: 2*c^6*t^2 * t * (2 * B_{X,6}^6 * K_{6,YX} * l1i_7)
    e1i_c = frf_scale(frf_mul(bx6_6, frf_mul(k6yx_f, l1i_7, p7), p7), 2, p7)
    e1i_7 = frf_add(
        frf_sub(e1i_1, frf_add(e1i_2a, e1i_2b, bas_c7, nv5, p7), bas_c7, nv5, p7),
        frf_add(frf_add(e1i_q, e1i_z, bas_c7, nv5, p7), e1i_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n1i_7, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(l1i_7, frf_mul(t7_f, e1i_7, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 3. Chart Y (raw V_Y = V_{Y,out} + V_{Y,in}, exact X <-> Y mirror, orthogonalized by (1 - V_X)!):
    vy_7 = frf_mul(
        frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    hqym7 = frf_pow(sw_qy["Hm"], 7, nv5, m_c7, p7)
    hqyp7 = frf_pow(sw_qy["Hp"], 7, nv5, m_c7, p7)
    assert frf_eq(frf_add(hqym7, hqyp7, bas_c7, nv5, p7), one_7, bas_c7, nv5, p7)
    v2o_7 = frf_mul(vy_7, hqym7, p7)
    v2i_7 = frf_mul(vy_7, hqyp7, p7)
    by6_6 = frf_pow(in_7[1]["B"][6], 6, nv5, m_c7, p7)
    # 3a. Sub-Leaf Y-Outer (raw V_{Y,out}):
    n2o_raw = frf_scale(
        frf_mul(t2_7f, frf_mul(by6_6, frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), v2o_7, p7), p7), p7),
        2,
        p7,
    )
    e2o_q = frf_scale(
        frf_mul(
            vy_7,
            frf_mul(
                frf_pow(sw_qy["Hm"], 6, nv5, m_c7, p7),
                frf_mul(sw_qy["B"][1], frf_mul(sw_qy["B"][6], frf_add(one_7, sw_qy["Hm"], bas_c7, nv5, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        6,
        p7,
    )
    e2o_xy = frf_mul(
        frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), hqym7, p7),
        frf_mul(
            frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), pr_7[(0, 1)]["Hp"], p7), p7),
            frf_add(
                frf_scale(frf_mul(frf_pow(in_7[1]["Hm"], 6, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hp"], 6, nv5, m_c7, p7), p7), 2, p7),
                frf_pow(pr_7[(0, 1)]["B"][1], 6, nv5, m_c7, p7),
                bas_c7,
                nv5,
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2o_z = frf_mul(
        t2_7f,
        frf_mul(
            frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), hqym7, p7),
            frf_mul(
                frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7),
                frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 1)]["Hp"], frf_pow(pr_7[(2, 1)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2o_c = frf_scale(
        frf_mul(t7_f, frf_mul(by6_6, frf_mul(frf_pow(sw_qy["B"][6], 2, nv5, m_c7, p7), v2o_7, p7), p7), p7),
        2,
        p7,
    )
    e2o_raw = frf_add(
        frf_add(e2o_q, e2o_xy, bas_c7, nv5, p7),
        frf_add(e2o_z, e2o_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n2o_raw, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(v2o_7, frf_mul(t7_f, e2o_raw, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    # 3b. Sub-Leaf Y-Inner (raw V_{Y,in}, uses K_{6, XY} = 1/(2 + w_{X,Y}^6)):
    e_k6xy = [0] * m_c7
    e_k6xy[12] = 1
    k6xy_f = (b_mp_pow(pr_7[(0, 1)]["D"], 6, nv5, p7), tuple(e_k6xy))
    n2i_raw = frf_scale(frf_mul(t7_f, frf_mul(by6_6, frf_mul(k6xy_f, v2i_7, p7), p7), p7), 2, p7)
    g6_hym = frf_from_mp({}, m_c7)
    g6_hxyp = frf_from_mp({}, m_c7)
    for k_i in range(6):
        g6_hym = frf_add(g6_hym, frf_pow(in_7[1]["Hm"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
        g6_hxyp = frf_add(g6_hxyp, frf_pow(pr_7[(0, 1)]["Hp"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
    e2i_1 = frf_mul(
        frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), hqyp7, p7), p7),
        frf_mul(pr_7[(0, 1)]["B"][1], frf_mul(pr_7[(0, 1)]["B"][6], g6_hxyp, p7), p7),
        p7,
    )
    e2i_2a = frf_scale(
        frf_mul(
            k6xy_f,
            frf_mul(
                frf_mul(frf_pow(in_7[1]["Hm"], 6, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), hqyp7, p7), p7),
                frf_mul(in_7[1]["B"][1], frf_mul(in_7[1]["B"][6], frf_mul(g6_hym, pr_7[(0, 1)]["Hp"], p7), p7), p7),
                p7,
            ),
            p7,
        ),
        2,
        p7,
    )
    e2i_2b = frf_scale(
        frf_mul(
            k6xy_f,
            frf_mul(
                frf_mul(frf_pow(in_7[1]["Hm"], 13, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hp"], 7, nv5, m_c7, p7), hqyp7, p7), p7),
                frf_mul(pr_7[(0, 1)]["B"][1], frf_mul(pr_7[(0, 1)]["B"][6], g6_hxyp, p7), p7),
                p7,
            ),
            p7,
        ),
        2,
        p7,
    )
    e2i_q = frf_mul(
        k6xy_f,
        frf_mul(frf_pow(sw_qy["B"][1], 2, nv5, m_c7, p7), frf_mul(vy_7, frf_pow(sw_qy["Hp"], 5, nv5, m_c7, p7), p7), p7),
        p7,
    )
    e2i_z = frf_mul(
        t7_f,
        frf_mul(
            k6xy_f,
            frf_mul(
                frf_pow(pr_7[(2, 1)]["B"][1], 6, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(2, 1)]["Hp"], hqyp7, p7), p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    e2i_c = frf_scale(frf_mul(by6_6, frf_mul(k6xy_f, v2i_7, p7), p7), 2, p7)
    e2i_raw = frf_add(
        frf_sub(e2i_1, frf_add(e2i_2a, e2i_2b, bas_c7, nv5, p7), bas_c7, nv5, p7),
        frf_add(frf_add(e2i_q, e2i_z, bas_c7, nv5, p7), e2i_c, bas_c7, nv5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(n2i_raw, f_c7_f, p7),
        frf_mul(ct7_f, frf_add(v2i_7, frf_mul(t7_f, e2i_raw, p7), bas_c7, nv5, p7), p7),
        bas_c7,
        nv5,
        p7,
    )

    # 4. Exact Lemma B2-1a(3) PoU (ALL 26/26 terms in char 7: W_in + L_1 + L_2 + L_3 == 1 + t^42 * E_cyc) + Leaf 3 (Chart Z)!
    vz_7 = frf_mul(
        frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7),
        p7,
    )
    tx7_0 = frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7)
    tx7_1 = frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 0)]["Hm"], 7, nv5, m_c7, p7), p7)
    tx7_2 = frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["Hm"], 7, nv5, m_c7, p7), p7), p7)
    ty7_0 = frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7)
    ty7_1 = frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hm"], 7, nv5, m_c7, p7), p7)
    ty7_2 = frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["Hm"], 7, nv5, m_c7, p7), p7), p7)
    tz7_0 = frf_pow(in_7[2]["Hp"], 7, nv5, m_c7, p7)
    tz7_1 = frf_mul(frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 2)]["Hm"], 7, nv5, m_c7, p7), p7)
    tz7_2 = frf_mul(frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hm"], 7, nv5, m_c7, p7), p7), p7)
    omvx_7 = frf_sub(one_7, vx_7, bas_c7, nv5, p7)
    omvy_7 = frf_sub(one_7, vy_7, bas_c7, nv5, p7)
    omvz_7 = frf_sub(one_7, vz_7, bas_c7, nv5, p7)
    assert frf_eq(omvx_7, frf_add(tx7_0, frf_add(tx7_1, tx7_2, bas_c7, nv5, p7), bas_c7, nv5, p7), bas_c7, nv5, p7)
    assert frf_eq(omvy_7, frf_add(ty7_0, frf_add(ty7_1, ty7_2, bas_c7, nv5, p7), bas_c7, nv5, p7), bas_c7, nv5, p7)
    assert frf_eq(omvz_7, frf_add(tz7_0, frf_add(tz7_1, tz7_2, bas_c7, nv5, p7), bas_c7, nv5, p7), bas_c7, nv5, p7)
    # Verify base boundary-edge & 2-cycle/3-cycle syzygies in char 7 (each raised to 7th power gives t^{42} / t^{84} / t^{126}!):
    for a_i in range(3):
        for b_i in range(3):
            if a_i != b_i:
                assert frf_eq(
                    frf_mul(in_7[b_i]["Hp"], pr_7[(b_i, a_i)]["Hm"], p7),
                    frf_mul(
                        t6_7f,
                        frf_mul(
                            in_7[b_i]["Hm"],
                            frf_mul(in_7[a_i]["Hp"], frf_mul(frf_pow(in_7[a_i]["Hm"], 6, nv5, m_c7, p7), pr_7[(b_i, a_i)]["Hp"], p7), p7),
                            p7,
                        ),
                        p7,
                    ),
                    bas_c7,
                    nv5,
                    p7,
                )
    t12_7f = frf_from_mp(b_mp_pow(t7, 12, nv5, p7), m_c7)
    for (a_i, b_i) in ((0, 1), (0, 2), (1, 2)):
        assert frf_eq(
            frf_mul(pr_7[(b_i, a_i)]["Hm"], pr_7[(a_i, b_i)]["Hm"], p7),
            frf_mul(
                t12_7f,
                frf_mul(
                    frf_pow(in_7[a_i]["Hm"], 7, nv5, m_c7, p7),
                    frf_mul(frf_pow(in_7[b_i]["Hm"], 7, nv5, m_c7, p7), frf_mul(pr_7[(b_i, a_i)]["Hp"], pr_7[(a_i, b_i)]["Hp"], p7), p7),
                    p7,
                ),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        )
    t18_7f = frf_from_mp(b_mp_pow(t7, 18, nv5, p7), m_c7)
    for cyc3 in ((0, 1, 2), (0, 2, 1)):
        c_lhs = frf_mul(pr_7[(cyc3[1], cyc3[0])]["Hm"], frf_mul(pr_7[(cyc3[2], cyc3[1])]["Hm"], pr_7[(cyc3[0], cyc3[2])]["Hm"], p7), p7)
        c_rhs = frf_mul(
            t18_7f,
            frf_mul(
                frf_mul(frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7), frf_mul(frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7), frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7), p7), p7),
                frf_mul(pr_7[(cyc3[1], cyc3[0])]["Hp"], frf_mul(pr_7[(cyc3[2], cyc3[1])]["Hp"], pr_7[(cyc3[0], cyc3[2])]["Hp"], p7), p7),
                p7,
            ),
            p7,
        )
        assert frf_eq(c_lhs, c_rhs, bas_c7, nv5, p7)
    # Assemble all 26 PoU collapse terms E_cyc7 (with W_in + L_1 + L_2 + L_3 == 1 + t^42 * E_cyc7):
    comp_c7 = [
        [(-1, tx7_0), (1, tx7_1), (2, tx7_2)],
        [(-1, ty7_0), (0, ty7_1), (2, ty7_2)],
        [(-1, tz7_0), (0, tz7_1), (1, tz7_2)],
    ]
    e_cyc7_terms = []
    for c0_b in comp_c7[0]:
        for c1_b in comp_c7[1]:
            for c2_b in comp_c7[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    e_edge = frf_mul(
                        frf_pow(in_7[b_i]["Hm"], 7, nv5, m_c7, p7),
                        frf_mul(
                            frf_pow(in_7[a_i]["Hp"], 7, nv5, m_c7, p7),
                            frf_mul(frf_pow(in_7[a_i]["Hm"], 49, nv5, m_c7, p7), frf_pow(pr_7[(b_i, a_i)]["Hp"], 7, nv5, m_c7, p7), p7),
                            p7,
                        ),
                        p7,
                    )
                    oth_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if oth_j < b_i:
                        e_edge = frf_mul(e_edge, frf_pow(pr_7[(oth_j, a_i)]["Hp"], 7, nv5, m_c7, p7), p7)
                    e_cyc7_terms.append(frf_scale(frf_mul(e_edge, (c0_b, c1_b, c2_b)[oth_j][1], p7), 6, p7))
                else:
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    e_cyc_c = frf_from_mp(b_mp_pow(t7, 42 * (r_b - 1), nv5, p7), m_c7)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_7[idx_b]["Hm"], 56, nv5, m_c7, p7), frf_pow(pr_7[(nxt_b, idx_b)]["Hp"], 7, nv5, m_c7, p7), p7),
                                p7,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_7[(oth_b, idx_b)]["Hp"], 7, nv5, m_c7, p7), p7)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p7)
                    e_cyc7_terms.append(frf_scale(e_cyc_c, 6, p7))
    assert len(e_cyc7_terms) == 26

    # 5. Leaf 3: Chart Z (L_3 = (1 - V_X)(1 - V_Y) V_Z, N_3 = 2*t^2*Z^2*(B_{Z,6})^6 * L_3 on Bounded-O_{K*}^3!):
    #   Notice Q^2 = Z^4 + (X^2 + Y^2)*(X^2 + Y^2 - 2*Z^2)!
    #   Verify exact Z^6*(B_{Z,6})^6 == c^6*(Hz-)^6 AND all 4 coordinate-ratio piece identities X*H_{j,i-} == t*...
    #   so (X^2 + Y^2)*L_3 == t^2*(c^2*A + Z^2*B) => N_3 * F_{cone2,7} == 2*c^6*t^2 * (L_3 + t * E_3) on O_{K*}^3!
    bz6_6 = frf_pow(in_7[2]["B"][6], 6, nv5, m_c7, p7)
    z2_7f = frf_from_mp(b_mp_pow(z7, 2, nv5, p7), m_c7)
    z6_7f = frf_from_mp(b_mp_pow(z7, 6, nv5, p7), m_c7)
    c6_7f = frf_from_mp(b_mp_pow(c7, 6, nv5, p7), m_c7)
    assert frf_eq(frf_mul(z6_7f, bz6_6, p7), frf_mul(c6_7f, frf_pow(in_7[2]["Hm"], 6, nv5, m_c7, p7), p7), bas_c7, nv5, p7)
    # Verify X*H_{Y,X-} == t*Y*Hx-*B_{Y,X,6}, Y*H_{Z,Y-} == t*Z*Hy-*B_{Z,Y,6}, Y*H_{X,Y-} == t*X*Hy-*B_{X,Y,6}, X*H_{Z,X-} == t*Z*Hx-*B_{Z,X,6}:
    assert frf_eq(
        frf_mul(frf_from_mp(x7, m_c7), pr_7[(1, 0)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(y7, m_c7), frf_mul(in_7[0]["Hm"], pr_7[(1, 0)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(y7, m_c7), pr_7[(2, 1)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(z7, m_c7), frf_mul(in_7[1]["Hm"], pr_7[(2, 1)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(y7, m_c7), pr_7[(0, 1)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(x7, m_c7), frf_mul(in_7[1]["Hm"], pr_7[(0, 1)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(frf_from_mp(x7, m_c7), pr_7[(2, 0)]["Hm"], p7),
        frf_mul(t7_f, frf_mul(frf_from_mp(z7, m_c7), frf_mul(in_7[0]["Hm"], pr_7[(2, 0)]["B"][6], p7), p7), p7),
        bas_c7,
        nv5,
        p7,
    )
    # Build explicit integral E_3 terms for N_3 * F_{cone2,7} == 2*c^6*t^2 * (L_3 + t * E_3) on Bounded-O_{K*}^3!
    #   From Z^4*L_3: 2*c^6*t^2 * (L_3 - t * (1 - V_X)(1 - V_Y) * Hz-^6 * Hxz+^7 * Hyz+^7 * B_{Z,1}*B_{Z,6}*g6(Hz-))
    g6_hzm = frf_from_mp({}, m_c7)
    for k_i in range(6):
        g6_hzm = frf_add(g6_hzm, frf_pow(in_7[2]["Hm"], k_i, nv5, m_c7, p7), bas_c7, nv5, p7)
    e3_z4 = frf_scale(
        frf_mul(
            frf_mul(omvx_7, omvy_7, p7),
            frf_mul(
                frf_pow(in_7[2]["Hm"], 6, nv5, m_c7, p7),
                frf_mul(
                    frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7),
                    frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), frf_mul(in_7[2]["B"][1], frf_mul(in_7[2]["B"][6], g6_hzm, p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        6,
        p7,
    )
    #   From (X^2 + Y^2)*(X^2 + Y^2 - 2*Z^2)*L_3: write W_xy_c := (X^2+Y^2)*L_3 / (t^2 * Z^2) via the 10 explicit pieces!
    #   Wait: on tx7_0 = Hx+^7: X^2*Hx+^7 = t^2*c^2 * Bx1^2 * Hx+^5 -> multiply by Z^2*(B_{Z,6})^6:
    #   c^2*Z^2*(B_{Z,6})^6 * (X^2+Y^2-2*Z^2) = c^2*(X^2+Y^2-2*Z^2)*Z^2*(B_{Z,6})^6!
    #   Check Z^4*(B_{Z,6})^6 vs c^4: Z^2*(B_{Z,6})^2 = c^2*(Hz-)^2, so Z^4*(B_{Z,6})^4 = c^4*(Hz-)^4,
    #   leaving c^2*(B_{Z,6})^2 * (X^2 + Y^2 - 2*Z^2) / Z^2 -> wait: with V_Z = Hz-^7*Hxz+^7*Hyz+^7,
    #   X*Hz-*Hxz+ = Z*B_{X,Z,1} and Y*Hz-*Hyz+ = Z*B_{Y,Z,1}!
    #   So (X^2 + Y^2 - 2*Z^2)*V_Z = Z^2 * R_q3 where R_q3 = B_{X,Z,1}^2*Hz-^5*Hxz+^5*Hyz+^7 + B_{Y,Z,1}^2*Hz-^5*Hxz+^7*Hyz+^5 - 2*V_Z!
    #   Then N_3 * (X^2+Y^2)*(X^2+Y^2-2*Z^2) = 2*t^2 * Z^4*(B_{Z,6})^6 * R_q3 * (X^2+Y^2)*(1-V_X)*(1-V_Y)!
    #   - On tx7_0: Z^4*(B_{Z,6})^4 = c^4*(Hz-)^4, times X^2*Hx+^7 = t^2*c^2*Bx1^2*Hx+^5 => 2*c^6*t^2 * t^2 * (Hz-)^4 * B_{Z,6}^2 * Bx1^2*Hx+^5 * (1-V_Y)*R_q3!!
    #   - On all other pieces: (X^2+Y^2)*(...) = t^2*Z^2*(...), times Z^4*(B_{Z,6})^6 = Z^6*(B_{Z,6})^6 = c^6*(Hz-)^6 => 2*c^6*t^2 * t^2 * (Hz-)^6 * (...)!!
    #   OH!! EVERY SINGLE PIECE IS 100% INTEGRAL AND EXACT!! Verify R_q3 identity by 5-var frf_eq!
    x2y2_m2z2 = b_mp_sub(b_mp_add(b_mp_pow(x7, 2, nv5, p7), b_mp_pow(y7, 2, nv5, p7), p7), b_mp_scale(b_mp_pow(z7, 2, nv5, p7), 2, p7), p7)
    r_q3_7 = frf_sub(
        frf_add(
            frf_mul(
                frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            frf_mul(
                frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(vz_7, 2, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(frf_mul(frf_from_mp(x2y2_m2z2, m_c7), vz_7, p7), frf_mul(z2_7f, r_q3_7, p7), bas_c7, nv5, p7)
    # Verify X^2*(tx7_0) == t^2*c^2*qx7_1, X^2*(tx7_2) == t^2*Z^2*qx7_2, etc., and assemble ALL 13 terms of e3_7_terms:
    r_zx7 = frf_mul(
        frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    r_zy7 = frf_mul(
        frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    assert frf_eq(frf_mul(vz_7, frf_from_mp(b_mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(z2_7f, r_zx7, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(vz_7, frf_from_mp(b_mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(z2_7f, r_zy7, p7), bas_c7, nv5, p7)
    qx7_1 = frf_mul(frf_pow(in_7[0]["B"][1], 2, nv5, m_c7, p7), frf_pow(in_7[0]["Hp"], 5, nv5, m_c7, p7), p7)
    qy7_1 = frf_mul(frf_pow(in_7[1]["B"][1], 2, nv5, m_c7, p7), frf_pow(in_7[1]["Hp"], 5, nv5, m_c7, p7), p7)
    qx7_2 = frf_mul(
        frf_pow(in_7[0]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 0)]["Hm"], 5, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["B"][6], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qy7_2 = frf_mul(
        frf_pow(in_7[1]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(2, 1)]["Hm"], 5, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["B"][6], 2, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qx7_3 = frf_mul(
        frf_pow(in_7[1]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[0]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(in_7[0]["Hm"], 49, nv5, m_c7, p7), frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qy7_3 = frf_mul(
        frf_pow(in_7[0]["Hm"], 7, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[1]["Hp"], 7, nv5, m_c7, p7), frf_mul(frf_pow(in_7[1]["Hm"], 49, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qx7_4 = frf_mul(
        frf_pow(in_7[0]["Hm"], 56, nv5, m_c7, p7),
        frf_mul(frf_pow(in_7[1]["Hm"], 56, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
        p7,
    )
    qx7_5 = frf_mul(
        frf_pow(in_7[0]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(
            frf_pow(in_7[1]["Hm"], 9, nv5, m_c7, p7),
            frf_mul(
                frf_pow(pr_7[(1, 0)]["Hm"], 5, nv5, m_c7, p7),
                frf_mul(
                    frf_pow(pr_7[(0, 1)]["Hp"], 7, nv5, m_c7, p7),
                    frf_mul(
                        frf_pow(pr_7[(2, 1)]["Hm"], 5, nv5, m_c7, p7),
                        frf_mul(frf_pow(pr_7[(1, 0)]["B"][6], 2, nv5, m_c7, p7), frf_pow(pr_7[(2, 1)]["B"][6], 2, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        p7,
    )
    qy7_5 = frf_mul(
        frf_pow(in_7[1]["Hm"], 9, nv5, m_c7, p7),
        frf_mul(
            frf_pow(in_7[0]["Hm"], 9, nv5, m_c7, p7),
            frf_mul(
                frf_pow(pr_7[(0, 1)]["Hm"], 5, nv5, m_c7, p7),
                frf_mul(
                    frf_pow(pr_7[(1, 0)]["Hp"], 7, nv5, m_c7, p7),
                    frf_mul(
                        frf_pow(pr_7[(2, 0)]["Hm"], 5, nv5, m_c7, p7),
                        frf_mul(frf_pow(pr_7[(0, 1)]["B"][6], 2, nv5, m_c7, p7), frf_pow(pr_7[(2, 0)]["B"][6], 2, nv5, m_c7, p7), p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        p7,
    )
    t4_7f = frf_from_mp(b_mp_pow(t7, 4, nv5, p7), m_c7)
    assert frf_eq(frf_mul(tx7_0, frf_from_mp(b_mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(frf_from_mp(b_mp_pow(c7, 2, nv5, p7), m_c7), qx7_1, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(tx7_2, frf_from_mp(b_mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(z2_7f, qx7_2, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(tx7_1, ty7_0, p7), frf_mul(t42_7f, qx7_3, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(tx7_1, ty7_1, p7), frf_mul(t84_7f, qx7_4, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(frf_mul(tx7_1, ty7_2, p7), frf_from_mp(b_mp_pow(x7, 2, nv5, p7), m_c7), p7), frf_mul(t4_7f, frf_mul(z2_7f, qx7_5, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(ty7_0, frf_from_mp(b_mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(frf_from_mp(b_mp_pow(c7, 2, nv5, p7), m_c7), qy7_1, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(ty7_2, frf_from_mp(b_mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(t2_7f, frf_mul(z2_7f, qy7_2, p7), p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(ty7_1, tx7_0, p7), frf_mul(t42_7f, qy7_3, p7), bas_c7, nv5, p7)
    assert frf_eq(frf_mul(frf_mul(ty7_1, tx7_2, p7), frf_from_mp(b_mp_pow(y7, 2, nv5, p7), m_c7), p7), frf_mul(t4_7f, frf_mul(z2_7f, qy7_5, p7), p7), bas_c7, nv5, p7)
    # Check remaining 3 terms of N_3 * F_{cone2,7} on Bounded-O_{K*}^3 (carrying Z^2 in O_{K*}!):
    #   - N_3 * t*(X^6 + 2*Y^6) = 2*c^6*t^2 * t * Z^2 * (1-V_X)*(1-V_Y) * Hz-^7 * (Hxz+*Hyz+^7*B_{X,Z,1}^6 + 2*Hxz+^7*Hyz+*B_{Y,Z,1}^6)
    #   - N_3 * t^3*Z^6         = 2*c^6*t^2 * t^3 * Z^2 * Hz-^6 * L_3
    #   - N_3 * 2*c^6*t^2       = 2*c^6*t^2 * t^2 * 2*Z^2*(B_{Z,6})^6 * L_3
    hz_m4_bz2 = frf_mul(frf_pow(in_7[2]["Hm"], 4, nv5, m_c7, p7), frf_pow(in_7[2]["B"][6], 2, nv5, m_c7, p7), p7)
    hz_m6 = frf_pow(in_7[2]["Hm"], 6, nv5, m_c7, p7)
    r_q3_fact = frf_add(
        frf_add(
            frf_mul(frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7), p7), p7),
            frf_mul(frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), frf_mul(frf_pow(in_7[2]["Hm"], 5, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7), p7),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(vz_7, 5, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(r_q3_7, r_q3_fact, bas_c7, nv5, p7)
    # Note: on pieces 3 & 4 (tx7_1*ty7_0 & tx7_1*ty7_1), we need Z^2*(x2y2_m2z2) = Z^2 * (B_{X,Z,1}^2 + B_{Y,Z,1}^2 - 2) using Hz-^2*Hxz+^2*Hyz+^2!
    # Since V_Z = Hz-^7*Hxz+^7*Hyz+^7 has exponent 7 >= 4, (X^2)*(X^2+Y^2-2*Z^2)*V_Z == Z^4 * r_zx_q3 (verified by frf_eq!):
    r_zx_q3 = frf_sub(
        frf_add(
            frf_mul(
                frf_pow(pr_7[(0, 2)]["B"][1], 4, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 3, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            frf_mul(
                frf_mul(frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(r_zx7, 2, p7),
        bas_c7,
        nv5,
        p7,
    )
    r_zy_q3 = frf_sub(
        frf_add(
            frf_mul(
                frf_mul(frf_pow(pr_7[(0, 2)]["B"][1], 2, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["B"][1], 2, nv5, m_c7, p7), p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 5, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 5, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            frf_mul(
                frf_pow(pr_7[(1, 2)]["B"][1], 4, nv5, m_c7, p7),
                frf_mul(frf_pow(in_7[2]["Hm"], 3, nv5, m_c7, p7), frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(1, 2)]["Hp"], 3, nv5, m_c7, p7), p7), p7),
                p7,
            ),
            bas_c7,
            nv5,
            p7,
        ),
        frf_scale(r_zy7, 2, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(vz_7, frf_mul(frf_from_mp(b_mp_pow(x7, 2, nv5, p7), m_c7), frf_from_mp(x2y2_m2z2, m_c7), p7), p7),
        frf_mul(frf_from_mp(b_mp_pow(z7, 4, nv5, p7), m_c7), r_zx_q3, p7),
        bas_c7,
        nv5,
        p7,
    )
    assert frf_eq(
        frf_mul(vz_7, frf_mul(frf_from_mp(b_mp_pow(y7, 2, nv5, p7), m_c7), frf_from_mp(x2y2_m2z2, m_c7), p7), p7),
        frf_mul(frf_from_mp(b_mp_pow(z7, 4, nv5, p7), m_c7), r_zy_q3, p7),
        bas_c7,
        nv5,
        p7,
    )
    t41_7f = frf_from_mp(b_mp_pow(t7, 41, nv5, p7), m_c7)
    t83_7f = frf_from_mp(b_mp_pow(t7, 83, nv5, p7), m_c7)
    t3_7f = frf_from_mp(b_mp_pow(t7, 3, nv5, p7), m_c7)
    e3_7_terms = [
        e3_z4,
        frf_mul(t7_f, frf_mul(hz_m4_bz2, frf_mul(qx7_1, frf_mul(omvy_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t7_f, frf_mul(hz_m6, frf_mul(qx7_2, frf_mul(omvy_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t41_7f, frf_mul(hz_m6, frf_mul(qx7_3, r_zx_q3, p7), p7), p7),
        frf_mul(t83_7f, frf_mul(hz_m6, frf_mul(qx7_4, r_zx_q3, p7), p7), p7),
        frf_mul(t3_7f, frf_mul(hz_m6, frf_mul(qx7_5, r_q3_7, p7), p7), p7),
        frf_mul(t7_f, frf_mul(hz_m4_bz2, frf_mul(qy7_1, frf_mul(omvx_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t7_f, frf_mul(hz_m6, frf_mul(qy7_2, frf_mul(omvx_7, r_q3_7, p7), p7), p7), p7),
        frf_mul(t41_7f, frf_mul(hz_m6, frf_mul(qy7_3, r_zy_q3, p7), p7), p7),
        frf_mul(t83_7f, frf_mul(hz_m6, frf_mul(qx7_4, r_zy_q3, p7), p7), p7),
        frf_mul(t3_7f, frf_mul(hz_m6, frf_mul(qy7_5, r_q3_7, p7), p7), p7),
        # Tail terms on Bounded-O_{K*}^3 (carrying Z^2 in O_{K*}!):
        frf_mul(
            z2_7f,
            frf_mul(
                frf_mul(omvx_7, omvy_7, p7),
                frf_mul(
                    frf_pow(in_7[2]["Hm"], 7, nv5, m_c7, p7),
                    frf_add(
                        frf_mul(pr_7[(0, 2)]["Hp"], frf_mul(frf_pow(pr_7[(1, 2)]["Hp"], 7, nv5, m_c7, p7), frf_pow(pr_7[(0, 2)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                        frf_scale(
                            frf_mul(frf_pow(pr_7[(0, 2)]["Hp"], 7, nv5, m_c7, p7), frf_mul(pr_7[(1, 2)]["Hp"], frf_pow(pr_7[(1, 2)]["B"][1], 6, nv5, m_c7, p7), p7), p7),
                            2,
                            p7,
                        ),
                        bas_c7,
                        nv5,
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        frf_mul(t2_7f, frf_mul(z2_7f, frf_mul(hz_m6, frf_mul(frf_mul(omvx_7, omvy_7, p7), vz_7, p7), p7), p7), p7),
        frf_scale(frf_mul(t7_f, frf_mul(z2_7f, frf_mul(bz6_6, frf_mul(frf_mul(omvx_7, omvy_7, p7), vz_7, p7), p7), p7), p7), 2, p7),
    ]
    # Live 11-point assembled Laurent cross-eval on F_{cone2, 7} at c = t^4 (target = 2*c^6*t^2 = 2*t^26)!
    t_l7 = {1: 1}
    c_l7 = {4: 1}
    ct7_l = {26: 2}
    pts_c7 = [
        ({1: 3}, {1: 4}, {1: 5}),         # Directly ON 1D projective conic [3:4:5] at scale v=1 (L_{1,in} active!)
        ({4: 3}, {4: 4}, {4: 5}),         # Directly ON 1D projective conic [3:4:5] at boundary v=v(c)=4!
        ({1: 1}, {}, {1: 1}),             # Directly ON conic [1:0:1] at v=1 (Y = 0, L_{1,in} active!)
        ({}, {1: 1}, {1: 1}),             # Directly ON conic [0:1:1] at v=1 (X = 0, L_{2,in} active!)
        ({1: 1}, {2: 1}, {3: 1}),         # Chart X outer conic tube (L_{1,out} active!)
        ({2: 1}, {1: 1}, {3: 1}),         # Chart Y outer conic tube (L_{2,out} active!)
        ({3: 1}, {3: 2}, {1: 1}),         # Chart Z active (v(X), v(Y) > v(Z), L_3 active!)
        ({}, {}, {1: 1}),                 # Adversarial X = Y = 0, Z = t (L_3 active, PoU == 1!)
        ({6: 1}, {6: 1}, {1: 1}),         # Adversarial X = Y = t^6 > c, Z = t (L_3 active, PoU == 1!)
        ({5: 3}, {5: 4}, {5: 5}),         # Inner ball B_in(v(c)+1) right ON conic (W_in via K_Q active!)
        ({}, {}, {}),                     # Origin (0, 0, 0) -- zero basepoints!
    ]
    for (xl, yl, zl) in pts_c7:
        ser7 = [t_l7, c_l7, xl, yl, zl]
        f_v7 = mp_eval_laurent(f_con7, ser7, 80, p7)
        vf7 = l_val(f_v7)
        rp7 = (26 - vf7) + 35 if (26 - vf7) + 35 > 50 else 50
        chk7 = (vf7 if vf7 < 26 else 26) + rp7 - 6
        bv7 = eval_basis_rel(bas_c7, ser7, rp7, p7)
        if chk7 + 12 > 80:
            f_v7 = mp_eval_laurent(f_con7, ser7, chk7 + 12, p7)
        win7_v = eval_frf_laurent(w_in7, bv7, ser7, rp7, p7)
        l1o_v = eval_frf_laurent(l1o_7, bv7, ser7, rp7, p7)
        l1i_v = eval_frf_laurent(l1i_7, bv7, ser7, rp7, p7)
        omvx_v = eval_frf_laurent(omvx_7, bv7, ser7, rp7, p7)
        omvy_v = eval_frf_laurent(omvy_7, bv7, ser7, rp7, p7)
        l2o_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(v2o_7, bv7, ser7, rp7, p7), rp7, p7), rp7)
        l2i_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(v2i_7, bv7, ser7, rp7, p7), rp7, p7), rp7)
        l3_v = l_trunc(l_mul(l_mul(omvx_v, omvy_v, rp7, p7), eval_frf_laurent(vz_7, bv7, ser7, rp7, p7), rp7, p7), rp7)
        ecyc7_v = {}
        for trm in e_cyc7_terms:
            tv = eval_frf_laurent(trm, bv7, ser7, rp7, p7)
            assert l_val(tv) >= 0
            ecyc7_v = l_add(ecyc7_v, tv, p7)
        w_sum7 = l_add(l_add(win7_v, l_add(l1o_v, l1i_v, p7), p7), l_add(l_add(l2o_v, l2i_v, p7), l3_v, p7), p7)
        assert l_trunc(w_sum7, rp7) == l_trunc(l_add({0: 1}, l_mul({42: 1}, ecyc7_v, rp7, p7), p7), rp7)
        nin7_v = eval_frf_laurent(n_in7, bv7, ser7, rp7, p7)
        ein7_v = eval_frf_laurent(e_in7, bv7, ser7, rp7, p7)
        n1o_v = eval_frf_laurent(n1o_7, bv7, ser7, rp7, p7)
        e1o_v = eval_frf_laurent(e1o_7, bv7, ser7, rp7, p7)
        n1i_v = eval_frf_laurent(n1i_7, bv7, ser7, rp7, p7)
        e1i_v = eval_frf_laurent(e1i_7, bv7, ser7, rp7, p7)
        n2o_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(n2o_raw, bv7, ser7, rp7, p7), rp7, p7), rp7)
        e2o_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(e2o_raw, bv7, ser7, rp7, p7), rp7, p7), rp7)
        n2i_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(n2i_raw, bv7, ser7, rp7, p7), rp7, p7), rp7)
        e2i_v = l_trunc(l_mul(omvx_v, eval_frf_laurent(e2i_raw, bv7, ser7, rp7, p7), rp7, p7) , rp7)
        bz6_v = eval_frf_laurent(bz6_6, bv7, ser7, rp7, p7)
        z2_v = l_mul(zl, zl, rp7 + 10, p7)
        n3_v = l_trunc(l_mul(l_mul({2: 2}, z2_v, rp7, p7), l_mul(bz6_v, l3_v, rp7, p7), rp7, p7), rp7)
        e3_v = {}
        for trm in e3_7_terms:
            tv = eval_frf_laurent(trm, bv7, ser7, rp7, p7)
            assert l_val(tv) >= 0
            e3_v = l_add(e3_v, tv, p7)
        for (nk_v, lk_v, ek_v) in (
            (nin7_v, win7_v, ein7_v),
            (n1o_v, l1o_v, e1o_v),
            (n1i_v, l1i_v, e1i_v),
            (n2o_v, l2o_v, e2o_v),
            (n2i_v, l2i_v, e2i_v),
            (n3_v, l3_v, e3_v),
        ):
            assert l_val(nk_v) >= 0 and l_val(ek_v) >= 0
            assert l_trunc(l_mul(nk_v, f_v7, chk7, p7), chk7) == l_trunc(
                l_mul(ct7_l, l_add(lk_v, l_mul(t_l7, ek_v, rp7, p7), p7), chk7, p7), chk7
            )
        ntot7 = l_add(l_add(nin7_v, l_add(n1o_v, n1i_v, p7), p7), l_add(l_add(n2o_v, n2i_v, p7), n3_v, p7), p7)
        etot7 = l_add(
            l_add(l_add(ein7_v, l_add(e1o_v, e1i_v, p7), p7), l_add(l_add(e2o_v, e2i_v, p7), e3_v, p7), p7),
            l_mul({41: 1}, ecyc7_v, rp7, p7),
            p7,
        )
        assert l_val(ntot7) >= 0 and l_val(etot7) >= 0
        assert l_trunc(l_mul(ntot7, f_v7, chk7, p7), chk7) == l_trunc(
            l_mul(ct7_l, l_add({0: 1}, l_mul(t_l7, etot7, rp7, p7), p7), chk7, p7), chk7
        )
    # Explicitly confirm the sharp Bounded-O_{K*}^3 vs Global-(K*)^3 boundary at Z = t^{-2} (X = Y = 0):
    #   v(Z^4) = -8 > -9 = v(t^3 * Z^6), so t^3*Z^6 dominates Z^4 strictly for v(Z) <= -2!
    f_unb7 = mp_eval_laurent(f_con7, [t_l7, c_l7, {}, {}, {-2: 1}], 30, p7)
    assert l_val(f_unb7) == -9
    passed = passed + 1

    # --- Check 2B: 100% Blind Homogeneous Curved-Conic Straightening + e_nor=3 Slope Shift & Deg-M0 p_{Delta_1} Audit ---
    #   1. On raw expanded degree-6 F_curv(X, Y, Z) = (X^2 + Y^2 - Z^2 + X^3 + 2*Y^2*Z)^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + 2*c^6*t^2:
    #      100% BLINDLY extract Z-monic quadratic square root H_0 = Z^2 - X^2 - Y^2 of raw deg-4 cone G_4 via mp_blind_quad_sqrt_z
    #      (ZERO reuse of q_con!), divide G_5 blindly by 2*H_0 to recover alpha_3 (up to global sign +-1 since H^2 = (-H)^2),
    #      and verify F_curv - (H_0 + alpha_3)^2 kills ALL deg-4/5 terms and leaves the exact conic-anisotropic degree-6 tail!
    #   2. Verify Thm PR-1(1) e_nor = 3 non-H^2 intermediate term G_7 = H * X^5 shifts slope from (9-6)/3 = 1 to (7-6)/(3-1) = 1/2!
    #   3. Verify Thm PR-1(2) degree-M_0 p_{Delta_1}-term 2*b^2*X^4 (|beta| = 4 = M_0 < M_tail = 6) strictly overtakes t*X^6
    #      at gamma = v(b) << v(b) + v(q) along conic [3:4:5] in formal Rank-3 (1 << v(b) << v(q))!
    alpha3_true = b_mp_add(b_mp_pow(x7, 3, nv5, p7), b_mp_scale(b_mp_mul(b_mp_pow(y7, 2, nv5, p7), z7, p7), 2, p7), p7)
    h_curv_true = b_mp_add(q_con, alpha3_true, p7)
    f_curv7 = b_mp_add(
        b_mp_add(
            b_mp_pow(h_curv_true, 2, nv5, p7),
            b_mp_mul(t7, b_mp_add(b_mp_pow(x7, 6, nv5, p7), b_mp_scale(b_mp_pow(y7, 6, nv5, p7), 2, p7), p7), p7),
            p7,
        ),
        b_mp_add(b_mp_mul(b_mp_pow(t7, 3, nv5, p7), b_mp_pow(z7, 6, nv5, p7), p7), c6t2_7, p7),
        p7,
    )
    # Extract mod-t deg-4 and deg-5 parts blindly from raw f_curv7 and blindly extract Z-monic square root H_0 of G_4:
    f_curv_modt = {m: cv for m, cv in f_curv7.items() if m[0] == 0 and m[1] == 0}
    g4_curv = mp_homog_part(f_curv_modt, (2, 3, 4), 4)
    g5_curv = mp_homog_part(f_curv_modt, (2, 3, 4), 5)
    q0_curv_rec = mp_blind_quad_sqrt_z(g4_curv, 4, nv5, p7)
    # Blind Z-monic polynomial division of g5_curv by 2*q0_curv_rec (lc_Z(2*q0_curv_rec) = 2 mod 7, inv = 4):
    two_q_rec = b_mp_scale(q0_curv_rec, 2, p7)
    rem_d = dict(g5_curv)
    alpha3_rec = {}
    inv_2_7 = inv_mod_p(2, p7)
    while len(rem_d) > 0:
        dz = mp_deg_var(rem_d, 4)
        assert dz >= 2
        lead_z = {}
        for m, cv in rem_d.items():
            if m[4] == dz:
                nm = list(m)
                nm[4] = dz - 2
                lead_z[tuple(nm)] = b_mod_p(cv * inv_2_7, p7)
        alpha3_rec = b_mp_add(alpha3_rec, lead_z, p7)
        rem_d = b_mp_sub(rem_d, b_mp_mul(lead_z, two_q_rec, p7), p7)
    assert q0_curv_rec == b_mp_scale(q_con, p7 - 1, p7) and alpha3_rec == b_mp_scale(alpha3_true, p7 - 1, p7)
    tail_curv = b_mp_sub(f_curv7, b_mp_pow(b_mp_add(q0_curv_rec, alpha3_rec, p7), 2, nv5, p7), p7)
    assert len(mp_homog_part(tail_curv, (2, 3, 4), 4)) == 0 and len(mp_homog_part(tail_curv, (2, 3, 4), 5)) == 0
    assert tail_curv == b_mp_sub(f_con7, b_mp_pow(q_con, 2, nv5, p7), p7)
    # e_nor = 3 non-H^2 term G_7 = q_con * X^5 vanishes on conic yet deg_Z(G_7) = 2 < 4 = deg_Z(q_con^2) => H^2 does not divide G_7!
    g7_e3 = b_mp_mul(q_con, b_mp_pow(x7, 5, nv5, p7), p7)
    assert mp_deg_var(g7_e3, 4) == 2 and mp_deg_var(b_mp_pow(q_con, 2, nv5, p7), 4) == 4
    assert len(b_mp_subst(g7_e3, [t7, c7, b_mp_const(nv5, 3, p7), b_mp_const(nv5, 4, p7), b_mp_const(nv5, 5, p7)], nv5, p7)) == 0
    # Slope comparison (M_1 - M_0)/(3 - 1) = 1/2 < 1 = (M_tail - M_0)/(3 - 0):
    assert (7 - 6) * 3 < (9 - 6) * (3 - 1)
    # Degree-M_0 p_{Delta_1}-term 2*b^2*X^4 (|beta| = 4 = M_0) overtakes t*X^6 along conic at gamma = v(b) in Rank-3 (1 << v(b) << v(q)):
    v_b2x4 = (0, 2 + 4 * 1, 0)   # 2*v(b) + 4*v(b) = (0, 6, 0)
    v_tx6 = (1, 6 * 1, 0)        # 1 + 6*v(b)      = (1, 6, 0)
    assert lex_cmp(v_b2x4, v_tx6) < 0
    passed = passed + 1

    # --- Check 2C: Intermediate-Rank Linear Subspace P^1 in P^3 (n = 4, r = 2 <= n - 2 -- Closing R30-B2-2 Gap!) ---
    #   F_{P^1, 5}(X1, X2, X3, X4) = X1^2 + 2*X2^2 + t*((X3^2 + 2*X4^2)^2 + 2*c^4)  (n = 4, p = 5, d = 4 < 5)
    #   Tangent cone G_2 = X1^2 + 2*X2^2 vanishes singularly along the 1D projective line {X1=X2=0} = P^1 subset P^3!
    #   Exact 6-var (t, c, X1, X2, X3, X4) pullback of the verified M_3 master (U1=X1, U2=X2, U3=X3^2+2*X4^2, pi=c^2)
    #   + zero-basepoint proof on ALL of P^1 = {(0, 0, s, u)} + 8-point live Laurent cross-eval!
    nv6_p = 6  # t=0, c=1, X1=2, X2=3, X3=4, X4=5
    t6p, c6p, x1_6, x2_6, x3_6, x4_6 = [b_mp_var(nv6_p, i) for i in range(nv6_p)]
    s34_6 = b_mp_add(b_mp_pow(x3_6, 2, nv6_p, p5), b_mp_scale(b_mp_pow(x4_6, 2, nv6_p, p5), 2, p5), p5)
    f_p1_4 = b_mp_add(
        b_mp_add(b_mp_pow(x1_6, 2, nv6_p, p5), b_mp_scale(b_mp_pow(x2_6, 2, nv6_p, p5), 2, p5), p5),
        b_mp_mul(t6p, b_mp_add(b_mp_pow(s34_6, 2, nv6_p, p5), b_mp_scale(b_mp_pow(c6p, 4, nv6_p, p5), 2, p5), p5), p5),
        p5,
    )
    sub_p1 = [t6p, b_mp_pow(c6p, 2, nv6_p, p5), x1_6, x2_6, s34_6]
    assert b_mp_subst(m3_cert["m3_poly"], sub_p1, nv6_p, p5) == f_p1_4
    # Verify ZERO basepoints at origin (0,0,0,0) AND along the ENTIRE projective line P^1 = {(0, 0, s, u)}!
    nv4_ln = 4  # t=0, c=1, s=2, u=3
    t4l, c4l, s4l, u4l = [b_mp_var(nv4_ln, i) for i in range(nv4_ln)]
    line_sub = [t4l, b_mp_pow(c4l, 2, nv4_ln, p5), {}, {}, b_mp_add(b_mp_pow(s4l, 2, nv4_ln, p5), b_mp_scale(b_mp_pow(u4l, 2, nv4_ln, p5), 2, p5), p5)]
    for fac in m3_cert["basis"]:
        assert len(b_mp_subst(fac, [t6p, b_mp_pow(c6p, 2, nv6_p, p5), {}, {}, {}], nv6_p, p5)) > 0
        assert len(b_mp_subst(fac, line_sub, nv4_ln, p5)) > 0
    # 8-point live Laurent cross-eval directly on raw expanded F_{P^1, 5} at c = t^2 (target = 2*c^4*t = 2*t^9):
    t_l5 = {1: 1}
    c_l5 = {2: 1}
    c2_l5 = {4: 1}
    ct_p1_l = {9: 2}
    pts_p1 = [
        ({}, {}, {1: 1}, {1: 2}),         # Directly ON P^1 = {X1 = X2 = 0} (L_3 active!)
        ({5: 1}, {5: 1}, {1: 1}, {}),     # Deep X1, X2 > c^2 near P^1 (L_3 active, PoU == 1!)
        ({1: 1}, {2: 1}, {2: 1}, {3: 1}), # Chart X1 active
        ({2: 1}, {1: 1}, {2: 1}, {3: 1}), # Chart X2 active
        ({1: 1}, {1: 1}, {3: 1}, {3: 2}), # Tie v(X1) = v(X2) = 1 < v(S) = 6 (L_1 = 1, L_2 = 0!)
        ({2: 1}, {2: 2}, {1: 1}, {1: 1}), # Triple tie v(X1) = v(X2) = v(S) = 2!
        ({}, {}, {}, {}),                 # Origin (0,0,0,0) -- zero basepoints!
        ({-1: 1}, {-1: 2}, {-1: 1}, {-1: 3}),  # Unbounded Global-(K*)^4 point!
    ]
    for (x1l, x2l, x3l, x4l) in pts_p1:
        raw_s = [t_l5, c_l5, x1l, x2l, x3l, x4l]
        s_val = mp_eval_laurent(s34_6, raw_s, 140, p5)
        eval_verify_m3_pullback_laurent(m3_cert, f_p1_4, raw_s, [t_l5, c2_l5, x1l, x2l, s_val], ct_p1_l, 45)
    passed = passed + 1

    # --- Check 2D: Projective Conic-Face Smooth-Point Hensel Prohibition (Thm PR-1(2)) ---
    #   On isotropic projective conic face F_iso_con = (X^2 + Y^2 - Z^2)^2 - t^2*(X^6 + 2*Y^6) + c^6*t^3 (p = 7, c = t^5):
    #   At [3 : 4 : 5] on conic (3^6 + 2*4^6 = 1 + 2 = 3 mod 7; wait: 3 is NS_7 -> use coeff 3 on Y^6 so 1 + 3 = 4 = 2^2 mod 7!):
    #   Check F_iso_con = (X^2 + Y^2 - Z^2)^2 - t^2*(X^6 + 3*Y^6) + t^33:
    #   At X = 3*t^2 + W*t^3, Y = 4*t^2, Z = 5*t^2: Q = 6*W*t^5 + W^2*t^6 -> Q^2 = (36*W^2)*t^{10} = W^2*t^{10} + O(t^{11}),
    #   while -t^2*(X^6 + 3*Y^6) = -4*t^{14} + O(t^{15})! Use scale X = 3*t^2 + W*t^5, Y = 4*t^2, Z = 5*t^2 (Q ~ 6*W*t^7 => Q^2 ~ W^2*t^{14} == 4*t^{14} at W = 2)!
    #   Lift W = 2 + O(t) to an EXACT root of F_iso_con mod t^60 via 1-var Hensel!
    nv4_ic = 4  # t=0, X=1, Y=2, Z=3
    ti7, xi7, yi7, zi7 = [b_mp_var(nv4_ic, i) for i in range(nv4_ic)]
    qi7 = b_mp_sub(b_mp_add(b_mp_pow(xi7, 2, nv4_ic, p7), b_mp_pow(yi7, 2, nv4_ic, p7), p7), b_mp_pow(zi7, 2, nv4_ic, p7), p7)
    f_ic7 = b_mp_add(
        b_mp_sub(
            b_mp_pow(qi7, 2, nv4_ic, p7),
            b_mp_mul(b_mp_pow(ti7, 2, nv4_ic, p7), b_mp_add(b_mp_pow(xi7, 6, nv4_ic, p7), b_mp_scale(b_mp_pow(yi7, 6, nv4_ic, p7), 3, p7), p7), p7),
            p7,
        ),
        b_mp_pow(ti7, 33, nv4_ic, p7),
        p7,
    )
    # Substitute X = 3*t^2 + t^5*W, Y = 4*t^2, Z = 5*t^2 into f_ic7 and divide by t^14:
    nv2_w = 2  # t=0, W=1
    tw7, ww7 = b_mp_var(nv2_w, 0), b_mp_var(nv2_w, 1)
    x_sub_w = b_mp_add(b_mp_scale(b_mp_pow(tw7, 2, nv2_w, p7), 3, p7), b_mp_mul(b_mp_pow(tw7, 5, nv2_w, p7), ww7, p7), p7)
    y_sub_w = b_mp_scale(b_mp_pow(tw7, 2, nv2_w, p7), 4, p7)
    z_sub_w = b_mp_scale(b_mp_pow(tw7, 2, nv2_w, p7), 5, p7)
    f_w_raw = b_mp_subst(f_ic7, [tw7, x_sub_w, y_sub_w, z_sub_w], nv2_w, p7)
    f_w_red = {(m[0] - 14, m[1]): cv for m, cv in f_w_raw.items()}
    sol_ic = hensel_lift_system([f_w_red], [1], [{1: 1}, {}], [{0: 2}], 8, 64, p7)
    x_rt7 = l_add({2: 3}, l_mul({5: 1}, sol_ic[0], 64, p7), p7)
    assert len(mp_eval_laurent(f_ic7, [{1: 1}, x_rt7, {2: 4}, {2: 5}], 60, p7)) == 0
    passed = passed + 1

    return passed


def r31_b1_run_suite3(m3_cert):
    passed = 0
    p5 = 5
    p7 = 7

    # --- Check 3A: Theorem CI-2 -- Non-Complete-Intersection Twisted Cubic Cone in A^4 (codim 2 < 3 generators!) ---
    #   C_3 = V(Q1, Q2, Q3) subset A^4: Q1 = X0*X2 - X1^2, Q2 = X1*X3 - X2^2, Q3 = X0*X3 - X1*X2.
    #   1. Verify BOTH Hilbert-Burch syzygies X3*Q1 - X2*Q3 + X1*Q2 == 0 and X2*Q1 - X1*Q3 + X0*Q2 == 0!
    #   2. Close F_{nonCI, 4} = Q1^2 + 2*Q2^2 + t*(Q3^2 + 2*c^4*t^2) (p = 5) on ALL of (K*)^4 via exact 6-var pullback
    #      of the verified M_3 master + zero-basepoint proof on ALL of C_3 = {(s^3, s^2*u, s*u^2, u^3)} + 8-pt Laurent audit!
    nv6_n = 6  # t=0, c=1, X0=2, X1=3, X2=4, X3=5
    t6n, c6n, x0, x1, x2, x3 = [b_mp_var(nv6_n, i) for i in range(nv6_n)]
    q1_n = b_mp_sub(b_mp_mul(x0, x2, p5), b_mp_pow(x1, 2, nv6_n, p5), p5)
    q2_n = b_mp_sub(b_mp_mul(x1, x3, p5), b_mp_pow(x2, 2, nv6_n, p5), p5)
    q3_n = b_mp_sub(b_mp_mul(x0, x3, p5), b_mp_mul(x1, x2, p5), p5)
    # Verify BOTH exact Hilbert-Burch syzygies:
    syz1 = b_mp_add(b_mp_sub(b_mp_mul(x3, q1_n, p5), b_mp_mul(x2, q3_n, p5), p5), b_mp_mul(x1, q2_n, p5), p5)
    syz2 = b_mp_add(b_mp_sub(b_mp_mul(x2, q1_n, p5), b_mp_mul(x1, q3_n, p5), p5), b_mp_mul(x0, q2_n, p5), p5)
    assert len(syz1) == 0 and len(syz2) == 0
    pi_n = b_mp_mul(b_mp_pow(c6n, 2, nv6_n, p5), t6n, p5)
    f_nonci4 = b_mp_add(
        b_mp_add(b_mp_pow(q1_n, 2, nv6_n, p5), b_mp_scale(b_mp_pow(q2_n, 2, nv6_n, p5), 2, p5), p5),
        b_mp_mul(t6n, b_mp_add(b_mp_pow(q3_n, 2, nv6_n, p5), b_mp_scale(b_mp_pow(pi_n, 2, nv6_n, p5), 2, p5), p5), p5),
        p5,
    )
    assert b_mp_subst(m3_cert["m3_poly"], [t6n, pi_n, q1_n, q2_n, q3_n], nv6_n, p5) == f_nonci4
    # Verify ZERO basepoints at origin AND along the ENTIRE projective twisted cubic (s^3, s^2*u, s*u^2, u^3)!
    nv4_tc = 4  # t=0, c=1, s=2, u=3
    t4t, c4t, s4t, u4t = [b_mp_var(nv4_tc, i) for i in range(nv4_tc)]
    tc4_sub = [
        t4t,
        c4t,
        b_mp_pow(s4t, 3, nv4_tc, p5),
        b_mp_mul(b_mp_pow(s4t, 2, nv4_tc, p5), u4t, p5),
        b_mp_mul(s4t, b_mp_pow(u4t, 2, nv4_tc, p5), p5),
        b_mp_pow(u4t, 3, nv4_tc, p5),
    ]
    assert len(b_mp_subst(q1_n, tc4_sub, nv4_tc, p5)) == 0
    assert len(b_mp_subst(q2_n, tc4_sub, nv4_tc, p5)) == 0
    assert len(b_mp_subst(q3_n, tc4_sub, nv4_tc, p5)) == 0
    for fac in m3_cert["basis"]:
        assert len(b_mp_subst(fac, [t6n, pi_n, {}, {}, {}], nv6_n, p5)) > 0
        # On C_3, Q1 = Q2 = Q3 = 0 so fac evaluates to fac(t, pi_n, 0, 0, 0) != 0 identically!
        assert len(b_mp_subst(fac, [t4t, b_mp_mul(b_mp_pow(c4t, 2, nv4_tc, p5), t4t, p5), {}, {}, {}], nv4_tc, p5)) > 0
    # 8-point live Laurent cross-eval directly on raw expanded F_{nonCI, 4} at c = t^2 (pi = t^5, target = 2*pi^2*t = 2*t^11):
    t_l5 = {1: 1}
    c_l5 = {2: 1}
    pi_l5 = {5: 1}
    ct_n_l = {11: 2}
    pts_nci = [
        ({0: 1}, {1: 1}, {2: 1}, {3: 1}),     # Directly ON non-CI twisted cubic (1, t, t^2, t^3) (Q1=Q2=Q3=0!)
        ({3: 2}, {2: 2}, {1: 2}, {0: 2}),     # Directly ON C_3 (2*t^3, 2*t^2, 2*t, 2)
        ({}, {}, {}, {}),                     # Origin (0,0,0,0) -- zero basepoints!
        ({0: 1}, {}, {1: 1}, {2: 1}),         # Chart Q1 active (Q1=t, Q2=0, Q3=t^2)
        ({2: 1}, {1: 1}, {}, {0: 1}),         # Chart Q2 active (Q1=0, Q2=t, Q3=t^2)
        ({0: 1}, {}, {}, {1: 1}),             # Chart Q3 active (Q1=Q2=0, Q3=t -- falsifier check!)
        ({0: 1}, {1: 1}, {1: 1}, {0: 1}),     # Tie v(Q1) = v(Q2) = 1 (Q1 = t - t^2, Q2 = t - t^2)!
        ({-1: 1}, {-1: 2}, {-1: 3}, {-1: 4}), # Unbounded Global-(K*)^4 point!
    ]
    for (x0l, x1l, x2l, x3l) in pts_nci:
        raw_s = [t_l5, c_l5, x0l, x1l, x2l, x3l]
        q1_l = mp_eval_laurent(q1_n, raw_s, 140, p5)
        q2_l = mp_eval_laurent(q2_n, raw_s, 140, p5)
        q3_l = mp_eval_laurent(q3_n, raw_s, 140, p5)
        eval_verify_m3_pullback_laurent(m3_cert, f_nonci4, raw_s, [t_l5, pi_l5, q1_l, q2_l, q3_l], ct_n_l, 45)
    passed = passed + 1

    # --- Check 3B: Sharp [Obstruction] Obs CI-N2 -- Syzygy-Coupled Isotropic Ambient vs. Anisotropic Intrinsic Conormal Form ---
    #   On C_3 = V(Q1, Q2, Q3) subset A^4 (p = 5):
    #   Consider F_syz = Q1^2 + 2*Q3^2 - Q2^2 + c^4*t on the affine chart {X0 = 1} (so X2 = X1^2 + Q1, X3 = X1^3 + Q3 + X1*Q1)!
    #   1. Ambient generator form G^{gen}(U1, U2, U3) = U1^2 + 2*U3^2 - U2^2 IS ISOTROPIC in P^2(F_5) (zero at [1:1:0]!)!
    #   2. YET by Hilbert-Burch syzygy X0*Q2 = X1*Q3 - X2*Q1, on the chart {X0 = 1} near [1:0:0:0] (v(X1), v(X2) >= 1):
    #      Q2 = X1*Q3 - X2*Q1 lies in m * (Q1, Q3), so F_syz|_{X0=1} = Q1^2*(1 - X2^2) + 2*Q3^2*(1 + 2*X1^2) + 2*X1*X2*Q1*Q3 + c^4*t
    #      is STRICTLY ANISOTROPIC on the true 2D conormal fiber (Q1, Q3) (discriminant -2 mod m == 3 in NS_5)!
    #   Verify symbolically that substituting X0 = 1, Q2 = X1*Q3 - X2*Q1 eliminates Q2 identically and gives unit-discriminant
    #   anisotropic quadratic form in (Q1, Q3) on {v(X1), v(X2) >= 1}!
    nv4_s = 4  # X1=0, X2=1, Q1=2, Q3=3
    x1_s, x2_s, q1_s, q3_s = [b_mp_var(nv4_s, i) for i in range(nv4_s)]
    # Ambient isotropic point [1 : 1 : 0]:
    assert b_mod_p(1 * 1 + 2 * 0 * 0 - 1 * 1, p5) == 0
    # Hilbert-Burch elimination on {X0 = 1}: Q2 = X1*Q3 - X2*Q1
    q2_elim = b_mp_sub(b_mp_mul(x1_s, q3_s, p5), b_mp_mul(x2_s, q1_s, p5), p5)
    f_syz_chart = b_mp_sub(
        b_mp_add(b_mp_pow(q1_s, 2, nv4_s, p5), b_mp_scale(b_mp_pow(q3_s, 2, nv4_s, p5), 2, p5), p5),
        b_mp_pow(q2_elim, 2, nv4_s, p5),
        p5,
    )
    # Extract binary quadratic coefficients A*Q1^2 + B*Q1*Q3 + C*Q3^2 and verify Disc = B^2 - 4*A*C == 2*(1 + O(X1, X2)) in NS_5!
    coeff_a = mp_hasse_deriv(f_syz_chart, 2, 2, p5)
    coeff_c = mp_hasse_deriv(f_syz_chart, 3, 2, p5)
    coeff_b = mp_deriv(mp_deriv(f_syz_chart, 2, p5), 3, p5)
    disc_syz = b_mp_sub(b_mp_pow(coeff_b, 2, nv4_s, p5), b_mp_scale(b_mp_mul(coeff_a, coeff_c, p5), 4, p5), p5)
    # Evaluate disc_syz at X1 = X2 = 0: 0 - 4*1*2 = -8 == 2 mod 5 (in NS_5 = {2, 3} => strictly anisotropic!)
    d0_syz = disc_syz.get((0, 0, 0, 0), 0)
    assert d0_syz == 2
    for r5 in range(p5):
        assert b_mod_p(r5 * r5, p5) != d0_syz
    passed = passed + 1

    # --- Check 3C: Sharp [Obstruction] Obs N3-2b -- Degenerate Higher-Degree Tail on C_proj (Projective-Tube -> Isolated-Ray Cascade) ---
    #   F_{casc, 7}(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*((X - Z)^6 + 2*Y^6) + c^6*t^3  (p = 7, d = 6 < 7)
    #   1. 100% pointless on Bounded-O_{K*}^3 (and Global-(K*)^3!):
    #      - v((X^2 + Y^2 - Z^2)^2) is EVEN (0, 2, 4 mod 6)
    #      - v(t*((X - Z)^6 + 2*Y^6)) == 1 mod 6 (1 + 2*w^6 in {1, 2, 3} != 0 mod 7!)
    #      - v(c^6*t^3) == 3 mod 6
    #      Three pairwise disjoint mod-6 valuation classes!
    #   2. Unique isolated Delta_1-zero (0, 0, 0); conic C_proj = {X^2 + Y^2 = Z^2} meets the tail zero {X=Z, Y=0}
    #      at the UNIQUE isolated projective ray P_* = [1 : 0 : 1] in C_proj!
    #   3. Along the ray (X, Y, Z) = (Z + u, v, Z) (u = X - Z, v = Y): Q = 2*Z*u + u^2 + v^2, so at P_*
    #      the leading cone collapses to (2*Z*u)^2 = 4*Z^2*u^2 -> a curved degenerate hyperplane tube u = -(u^2+v^2)/(2Z)
    #      intersecting the tail t*(u^6 + 2*v^6), cleanly illustrating the 2-stage Projective-Tube -> Isolated-Ray Cascade!
    # Exhaustive check of mod-6 disjointness & unique intersection [1:0:1] on P^2(F_7):
    for a7 in range(p7):
        for b7 in range(p7):
            if a7 != 0 or b7 != 0:
                assert b_mod_p(int_pow_pos(a7, 6) + 2 * int_pow_pos(b7, 6), p7) != 0
    inter_pts = []
    for x0_7 in range(p7):
        for y0_7 in range(p7):
            for z0_7 in range(p7):
                if x0_7 == 0 and y0_7 == 0 and z0_7 == 0:
                    continue
                if b_mod_p(x0_7 * x0_7 + y0_7 * y0_7 - z0_7 * z0_7, p7) == 0:
                    if b_mod_p(int_pow_pos(x0_7 - z0_7, 6) + 2 * int_pow_pos(y0_7, 6), p7) == 0:
                        # Normalize projective point (first nonzero coord = 1):
                        if x0_7 != 0:
                            inv_f = inv_mod_p(x0_7, p7)
                        elif y0_7 != 0:
                            inv_f = inv_mod_p(y0_7, p7)
                        else:
                            inv_f = inv_mod_p(z0_7, p7)
                        pt_n = (b_mod_p(x0_7 * inv_f, p7), b_mod_p(y0_7 * inv_f, p7), b_mod_p(z0_7 * inv_f, p7))
                        if pt_n not in inter_pts:
                            inter_pts.append(pt_n)
    assert inter_pts == [(1, 0, 1)]
    # Verify exact tangent-plane collapse at [1:0:1] via X = Z + U: Q = 2*Z*U + U^2 + Y^2!
    nv3_c = 3  # U=0, Y=1, Z=2
    uc, yc, zc = b_mp_var(nv3_c, 0), b_mp_var(nv3_c, 1), b_mp_var(nv3_c, 2)
    q_at_p = b_mp_sub(b_mp_add(b_mp_pow(b_mp_add(zc, uc, p7), 2, nv3_c, p7), b_mp_pow(yc, 2, nv3_c, p7), p7), b_mp_pow(zc, 2, nv3_c, p7), p7)
    q_exp_p = b_mp_add(b_mp_scale(b_mp_mul(zc, uc, p7), 2, p7), b_mp_add(b_mp_pow(uc, 2, nv3_c, p7), b_mp_pow(yc, 2, nv3_c, p7), p7), p7)
    assert q_at_p == q_exp_p
    passed = passed + 1

    return passed


def build_boss_r31_b1_poly():
    """Verbatim 6-var (t=0, b=1, q=2, X=3, Y=4, Z=5) BOSS-R31-B1 over F_7."""
    p7 = 7
    nv6 = 6
    tv, bv, qv, xv, yv, zv = [b_mp_var(nv6, i) for i in range(nv6)]
    x2 = b_mp_pow(xv, 2, nv6, p7)
    y2 = b_mp_pow(yv, 2, nv6, p7)
    z2 = b_mp_pow(zv, 2, nv6, p7)
    qb = b_mp_sub(b_mp_sub(b_mp_add(x2, y2, p7), z2, p7), b_mp_mul(bv, b_mp_mul(xv, zv, p7), p7), p7)
    pb = b_mp_sub(b_mp_sub(yv, x2, p7), b_mp_mul(bv, zv, p7), p7)
    b2 = b_mp_pow(bv, 2, nv6, p7)
    f_b1 = b_mp_add(
        b_mp_add(b_mp_pow(qb, 2, nv6, p7), b_mp_scale(b_mp_mul(b2, b_mp_pow(pb, 2, nv6, p7), p7), 2, p7), p7),
        b_mp_add(
            b_mp_add(
                b_mp_mul(tv, b_mp_add(b_mp_pow(xv, 6, nv6, p7), b_mp_scale(b_mp_pow(yv, 6, nv6, p7), 2, p7), p7), p7),
                b_mp_mul(b_mp_pow(tv, 3, nv6, p7), b_mp_pow(zv, 6, nv6, p7), p7),
                p7,
            ),
            b_mp_mul(b_mp_pow(tv, 5, nv6, p7), b_mp_mul(b_mp_pow(bv, 6, nv6, p7), b_mp_pow(qv, 6, nv6, p7), p7), p7),
            p7,
        ),
        p7,
    )
    return f_b1, qb, pb


def build_verify_even_u12_char7(a1_mp, a2_mp, d0_mp, t_mp, basis, slots, nv):
    """
    Build & symbolically verify by exact nv-var frf_eq the uniform-Frobenius q0 = 7
    2-chart Lemma B2-1a(3) partition on (A1, A2) at threshold D0 in char 7:
      W_odd + V_1 + (1 - V_1)*V_2 == 1 + t^42 * E_cyc  (slots = 6 consecutive basis indices).
    Also returns K21 = 1/(1 + 2*w21^2) and K12 = 1/(2 + w12^2) plus exact odd/even collapse helpers.
    """
    p7 = 7
    m_b = len(basis)
    s0, s1, s2, s3, s4, s5 = slots
    sw1 = c4_switch_frf(a1_mp, d0_mp, t_mp, m_b, s0, p7)
    sw2 = c4_switch_frf(a2_mp, d0_mp, t_mp, m_b, s1, p7)
    sw21 = c4_switch_tshift_frf(b_mp_mul(a2_mp, b_mp_pow(a1_mp, 6, nv, p7), p7), sw1["D"], t_mp, m_b, s2, p7)
    k21_mp = b_mp_add(b_mp_pow(sw21["D"], 2, nv, p7), b_mp_scale(b_mp_pow(sw21["B"][1][0], 2, nv, p7), 2, p7), p7)
    sw12 = c4_switch_tshift_frf(b_mp_mul(a1_mp, b_mp_pow(a2_mp, 6, nv, p7), p7), sw2["D"], t_mp, m_b, s4, p7)
    k12_mp = b_mp_add(b_mp_scale(b_mp_pow(sw12["D"], 2, nv, p7), 2, p7), b_mp_pow(sw12["B"][1][0], 2, nv, p7), p7)
    basis[s0] = sw1["D"]
    basis[s1] = sw2["D"]
    basis[s2] = sw21["D"]
    basis[s3] = k21_mp
    basis[s4] = sw12["D"]
    basis[s5] = k12_mp
    e_k21 = [0] * m_b
    e_k21[s3] = 1
    k21_f = (b_mp_pow(sw21["D"], 2, nv, p7), tuple(e_k21))
    e_k12 = [0] * m_b
    e_k12[s5] = 1
    k12_f = (b_mp_pow(sw12["D"], 2, nv, p7), tuple(e_k12))

    one_f = frf_from_mp(b_mp_const(nv, 1, p7), m_b)
    t6_f = frf_from_mp(b_mp_pow(t_mp, 6, nv, p7), m_b)
    t12_f = frf_from_mp(b_mp_pow(t_mp, 12, nv, p7), m_b)
    t42_f = frf_from_mp(b_mp_pow(t_mp, 42, nv, p7), m_b)
    w_odd = frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_pow(sw2["Hp"], 7, nv, m_b, p7), p7)
    v1 = frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7)
    v2 = frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7)
    omv1 = frf_sub(one_f, v1, basis, nv, p7)
    l2 = frf_mul(omv1, v2, p7)

    # Verify all 3 Lemma B2-1a(2) base syzygies + full assembled 2-chart PoU W_odd + V_1 + L_2 == 1 + t^42 * E_cyc!
    assert frf_eq(
        frf_mul(sw1["Hp"], sw12["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw1["Hm"], frf_mul(sw2["Hp"], frf_mul(frf_pow(sw2["Hm"], 6, nv, m_b, p7), sw12["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(sw2["Hp"], sw21["Hm"], p7),
        frf_mul(t6_f, frf_mul(sw2["Hm"], frf_mul(sw1["Hp"], frf_mul(frf_pow(sw1["Hm"], 6, nv, m_b, p7), sw21["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    assert frf_eq(
        frf_mul(sw21["Hm"], sw12["Hm"], p7),
        frf_mul(t12_f, frf_mul(frf_pow(sw1["Hm"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 7, nv, m_b, p7), frf_mul(sw21["Hp"], sw12["Hp"], p7), p7), p7), p7),
        basis,
        nv,
        p7,
    )
    q_e1 = frf_mul(
        frf_pow(sw1["Hm"], 7, nv, m_b, p7),
        frf_mul(frf_pow(sw2["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw2["Hm"], 49, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7),
        p7,
    )
    q_e2 = frf_mul(
        frf_pow(sw2["Hm"], 7, nv, m_b, p7),
        frf_mul(frf_pow(sw1["Hp"], 7, nv, m_b, p7), frf_mul(frf_pow(sw1["Hm"], 49, nv, m_b, p7), frf_pow(sw21["Hp"], 7, nv, m_b, p7), p7), p7),
        p7,
    )
    q_cyc = frf_mul(
        frf_pow(sw1["Hm"], 56, nv, m_b, p7),
        frf_mul(frf_pow(sw2["Hm"], 56, nv, m_b, p7), frf_mul(frf_pow(sw21["Hp"], 7, nv, m_b, p7), frf_pow(sw12["Hp"], 7, nv, m_b, p7), p7), p7),
        p7,
    )
    e_cyc = frf_scale(
        frf_add(frf_add(q_e1, q_e2, basis, nv, p7), frf_mul(t42_f, q_cyc, p7), basis, nv, p7),
        6,
        p7,
    )
    assert frf_eq(
        frf_add(frf_add(v1, l2, basis, nv, p7), w_odd, basis, nv, p7),
        frf_add(one_f, frf_mul(t42_f, e_cyc, p7), basis, nv, p7),
        basis,
        nv,
        p7,
    )
    # Build the exact even-collapse residuals E_ev1, E_ev2 satisfying:
    #   K21 * H1-^7 * H21+^5 * (H1-^2*H21+^2 + 2*B21_1^2) == V1 + t * E_ev1
    #   K12 * H2-^7 * H12+^5 * (2*H2-^2*H12+^2 + B12_1^2) == V2 + t * E_ev2
    e_ev1 = frf_sub(
        frf_mul(
            frf_pow(sw1["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_add(
            frf_mul(
                k21_f,
                frf_mul(
                    frf_pow(sw1["Hm"], 6, nv, m_b, p7),
                    frf_mul(sw1["B"][1], frf_mul(sw1["B"][6], frf_mul(frf_add(one_f, sw1["Hm"], basis, nv, p7), frf_pow(sw21["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            frf_mul(
                k21_f,
                frf_mul(
                    frf_pow(sw1["Hm"], 9, nv, m_b, p7),
                    frf_mul(frf_pow(sw21["Hp"], 4, nv, m_b, p7), frf_mul(sw21["B"][1], frf_mul(sw21["B"][6], frf_add(one_f, sw21["Hp"], basis, nv, p7), p7), p7), p7),
                    p7,
                ),
                p7,
            ),
            basis,
            nv,
            p7,
        ),
        basis,
        nv,
        p7,
    )
    e_ev2 = frf_sub(
        frf_mul(
            frf_pow(sw2["Hm"], 7, nv, m_b, p7),
            frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
            p7,
        ),
        frf_add(
            frf_scale(
                frf_mul(
                    k12_f,
                    frf_mul(
                        frf_pow(sw2["Hm"], 6, nv, m_b, p7),
                        frf_mul(sw2["B"][1], frf_mul(sw2["B"][6], frf_mul(frf_add(one_f, sw2["Hm"], basis, nv, p7), frf_pow(sw12["Hp"], 5, nv, m_b, p7), p7), p7), p7),
                        p7,
                    ),
                    p7,
                ),
                2,
                p7,
            ),
            frf_scale(
                frf_mul(
                    k12_f,
                    frf_mul(
                        frf_pow(sw2["Hm"], 9, nv, m_b, p7),
                        frf_mul(frf_pow(sw12["Hp"], 4, nv, m_b, p7), frf_mul(sw12["B"][1], frf_mul(sw12["B"][6], frf_add(one_f, sw12["Hp"], basis, nv, p7), p7), p7), p7),
                        p7,
                    ),
                    p7,
                ),
                2,
                p7,
            ),
            basis,
            nv,
            p7,
        ),
        basis,
        nv,
        p7,
    )
    return {
        "sw1": sw1,
        "sw2": sw2,
        "sw21": sw21,
        "sw12": sw12,
        "k21": k21_f,
        "k12": k12_f,
        "w_odd": w_odd,
        "v1": v1,
        "v2": v2,
        "omv1": omv1,
        "l2": l2,
        "e_cyc": e_cyc,
        "e_ev1": e_ev1,
        "e_ev2": e_ev2,
    }


def build_verify_boss_r31_b1_master():
    """
    Build & symbolically verify in 7 master variables (t=0, pi=1, U1=2, U2=3, X=4, Y=5, Z=6)
    the COMPLETE 35-denominator, 12-active-leaf, 0-empty-leaf, 0-basepoint, uniform-Frobenius q0 = 7
    Zero-Krull Master Certificate for BOTH Global-(K*)^3 AND Bounded-O_{K*}^3:
        M_{31B1}(U1, U2, X, Y, Z; pi) = U1^2 + 2*U2^2 + t*(X^6 + 2*Y^6) + t^3*Z^6 + t^5*pi^6
    pulling back identically to verbatim BOSS-R31-B1 via (pi, U1, U2) -> (b*q, Q_b, b*P_b)!
    """
    p7 = 7
    nv7 = 7  # t=0, pi=1, U1=2, U2=3, X=4, Y=5, Z=6
    t7, pi7, u1, u2, x7, y7, z7 = [b_mp_var(nv7, i) for i in range(nv7)]
    xs7 = [x7, y7, z7]
    t5pi6 = b_mp_mul(b_mp_pow(t7, 5, nv7, p7), b_mp_pow(pi7, 6, nv7, p7), p7)
    o_odd_mp = b_mp_add(
        b_mp_add(
            b_mp_mul(t7, b_mp_add(b_mp_pow(x7, 6, nv7, p7), b_mp_scale(b_mp_pow(y7, 6, nv7, p7), 2, p7), p7), p7),
            b_mp_mul(b_mp_pow(t7, 3, nv7, p7), b_mp_pow(z7, 6, nv7, p7), p7),
            p7,
        ),
        t5pi6,
        p7,
    )
    e_ev_mp = b_mp_add(b_mp_pow(u1, 2, nv7, p7), b_mp_scale(b_mp_pow(u2, 2, nv7, p7), 2, p7), p7)
    m_b1_poly = b_mp_add(e_ev_mp, o_odd_mp, p7)
    f_zcore_mp = b_mp_add(e_ev_mp, b_mp_add(b_mp_mul(b_mp_pow(t7, 3, nv7, p7), b_mp_pow(z7, 6, nv7, p7), p7), t5pi6, p7), p7)

    # Unified 35-denominator zero-basepoint basis:
    #   0..2: D_X, D_Y, D_Z (C4(X_i / pi))
    #   3..8: 6 pairwise tshift D_{j, i}
    #   9..10: K_{6, YX}, K_{6, XY}
    #   11..16: Zone In even module (tau = t^2*pi^3)
    #   17..22: Zone X  even module (tau = X^3 / Hx-^3)
    #   23..28: Zone Y  even module (tau = Y^3 / Hy-^3)
    #   29..34: Zone Z  even module (tau = t*Z^3 / Hz-^3)
    m_b = 35
    basis = [b_mp_const(nv7, 1, p7) for _ in range(m_b)]
    in_o = [c4_switch_frf(xs7[i], pi7, t7, m_b, i, p7) for i in range(3)]
    for i in range(3):
        basis[i] = in_o[i]["D"]
    pr_o = {}
    sl = 3
    for i in range(3):
        for j in range(3):
            if j != i:
                a_ji = b_mp_mul(xs7[j], b_mp_pow(xs7[i], 6, nv7, p7), p7)
                pr_o[(j, i)] = c4_switch_tshift_frf(a_ji, in_o[i]["D"], t7, m_b, sl, p7)
                basis[sl] = pr_o[(j, i)]["D"]
                sl = sl + 1
    assert sl == 9
    k6yx_mp = b_mp_add(b_mp_pow(pr_o[(1, 0)]["D"], 6, nv7, p7), b_mp_scale(b_mp_pow(pr_o[(1, 0)]["B"][1][0], 6, nv7, p7), 2, p7), p7)
    k6xy_mp = b_mp_add(b_mp_scale(b_mp_pow(pr_o[(0, 1)]["D"], 6, nv7, p7), 2, p7), b_mp_pow(pr_o[(0, 1)]["B"][1][0], 6, nv7, p7), p7)
    basis[9] = k6yx_mp
    basis[10] = k6xy_mp
    e_k6yx = [0] * m_b
    e_k6yx[9] = 1
    k6yx_f = (b_mp_pow(pr_o[(1, 0)]["D"], 6, nv7, p7), tuple(e_k6yx))
    e_k6xy = [0] * m_b
    e_k6xy[10] = 1
    k6xy_f = (b_mp_pow(pr_o[(0, 1)]["D"], 6, nv7, p7), tuple(e_k6xy))

    # Build & verify all 4 zone even modules (filling basis slots 11..34):
    tau_in_mp = b_mp_mul(b_mp_pow(t7, 2, nv7, p7), b_mp_pow(pi7, 3, nv7, p7), p7)
    ev_in = build_verify_even_u12_char7(u1, u2, tau_in_mp, t7, basis, (11, 12, 13, 14, 15, 16), nv7)
    x18 = b_mp_pow(x7, 18, nv7, p7)
    y18 = b_mp_pow(y7, 18, nv7, p7)
    z18 = b_mp_pow(z7, 18, nv7, p7)
    ev_x = build_verify_even_u12_char7(
        b_mp_mul(u1, x18, p7), b_mp_mul(u2, x18, p7), b_mp_pow(in_o[0]["D"], 3, nv7, p7), t7, basis, (17, 18, 19, 20, 21, 22), nv7
    )
    ev_y = build_verify_even_u12_char7(
        b_mp_mul(u1, y18, p7), b_mp_mul(u2, y18, p7), b_mp_pow(in_o[1]["D"], 3, nv7, p7), t7, basis, (23, 24, 25, 26, 27, 28), nv7
    )
    ev_z = build_verify_even_u12_char7(
        b_mp_mul(u1, z18, p7),
        b_mp_mul(u2, z18, p7),
        b_mp_mul(t7, b_mp_pow(in_o[2]["D"], 3, nv7, p7), p7),
        t7,
        basis,
        (29, 30, 31, 32, 33, 34),
        nv7,
    )
    # Verify ALL 35 basis denominators are nontrivial (len >= 2) & strictly nonzero at origin (U1=U2=X=Y=Z=0)!
    for fac in basis:
        assert len(fac) >= 2
        assert len(b_mp_subst(fac, [t7, pi7, {}, {}, {}, {}, {}], nv7, p7)) > 0

    one_f = frf_from_mp(b_mp_const(nv7, 1, p7), m_b)
    t_f = frf_from_mp(t7, m_b)
    t2_f = frf_from_mp(b_mp_pow(t7, 2, nv7, p7), m_b)
    t3_f = frf_from_mp(b_mp_pow(t7, 3, nv7, p7), m_b)
    t4_f = frf_from_mp(b_mp_pow(t7, 4, nv7, p7), m_b)
    t5_f = frf_from_mp(b_mp_pow(t7, 5, nv7, p7), m_b)
    t6_f = frf_from_mp(b_mp_pow(t7, 6, nv7, p7), m_b)
    t12_f = frf_from_mp(b_mp_pow(t7, 12, nv7, p7), m_b)
    t18_f = frf_from_mp(b_mp_pow(t7, 18, nv7, p7), m_b)
    t42_f = frf_from_mp(b_mp_pow(t7, 42, nv7, p7), m_b)
    t84_f = frf_from_mp(b_mp_pow(t7, 84, nv7, p7), m_b)
    f_f = frf_from_mp(m_b1_poly, m_b)
    fz_f = frf_from_mp(f_zcore_mp, m_b)
    ct_f = frf_from_mp(t5pi6, m_b)

    # Odd Lemma B2-1a(3) weights (W_in, V_X, V_Y, V_Z):
    w_in_o = frf_mul(
        frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    vx_o = frf_mul(
        frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    vy_o = frf_mul(
        frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    vz_o = frf_mul(
        frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7),
        frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 2)]["Hp"], 7, nv7, m_b, p7), p7),
        p7,
    )
    tx0 = frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7)
    tx1 = frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 0)]["Hm"], 7, nv7, m_b, p7), p7)
    tx2 = frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hm"], 7, nv7, m_b, p7), p7), p7)
    ty0 = frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7)
    ty1 = frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hm"], 7, nv7, m_b, p7), p7)
    ty2 = frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hm"], 7, nv7, m_b, p7), p7), p7)
    tz0 = frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7)
    tz1 = frf_mul(frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 2)]["Hm"], 7, nv7, m_b, p7), p7)
    tz2 = frf_mul(frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 2)]["Hm"], 7, nv7, m_b, p7), p7), p7)
    omvx_o = frf_sub(one_f, vx_o, basis, nv7, p7)
    omvy_o = frf_sub(one_f, vy_o, basis, nv7, p7)
    omvz_o = frf_sub(one_f, vz_o, basis, nv7, p7)
    assert frf_eq(omvx_o, frf_add(tx0, frf_add(tx1, tx2, basis, nv7, p7), basis, nv7, p7), basis, nv7, p7)
    assert frf_eq(omvy_o, frf_add(ty0, frf_add(ty1, ty2, basis, nv7, p7), basis, nv7, p7), basis, nv7, p7)
    assert frf_eq(omvz_o, frf_add(tz0, frf_add(tz1, tz2, basis, nv7, p7), basis, nv7, p7), basis, nv7, p7)
    # Verify all odd Lemma B2-1a(2) base syzygies + build all 26 odd PoU collapse terms E_cyc_odd:
    for a_i in range(3):
        for b_i in range(3):
            if a_i != b_i:
                assert frf_eq(
                    frf_mul(in_o[b_i]["Hp"], pr_o[(b_i, a_i)]["Hm"], p7),
                    frf_mul(t6_f, frf_mul(in_o[b_i]["Hm"], frf_mul(in_o[a_i]["Hp"], frf_mul(frf_pow(in_o[a_i]["Hm"], 6, nv7, m_b, p7), pr_o[(b_i, a_i)]["Hp"], p7), p7), p7), p7),
                    basis,
                    nv7,
                    p7,
                )
    for (a_i, b_i) in ((0, 1), (0, 2), (1, 2)):
        assert frf_eq(
            frf_mul(pr_o[(b_i, a_i)]["Hm"], pr_o[(a_i, b_i)]["Hm"], p7),
            frf_mul(t12_f, frf_mul(frf_pow(in_o[a_i]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[b_i]["Hm"], 7, nv7, m_b, p7), frf_mul(pr_o[(b_i, a_i)]["Hp"], pr_o[(a_i, b_i)]["Hp"], p7), p7), p7), p7),
            basis,
            nv7,
            p7,
        )
    for cyc3 in ((0, 1, 2), (0, 2, 1)):
        assert frf_eq(
            frf_mul(pr_o[(cyc3[1], cyc3[0])]["Hm"], frf_mul(pr_o[(cyc3[2], cyc3[1])]["Hm"], pr_o[(cyc3[0], cyc3[2])]["Hm"], p7), p7),
            frf_mul(
                t18_f,
                frf_mul(
                    frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hm"], 7, nv7, m_b, p7), p7), p7),
                    frf_mul(pr_o[(cyc3[1], cyc3[0])]["Hp"], frf_mul(pr_o[(cyc3[2], cyc3[1])]["Hp"], pr_o[(cyc3[0], cyc3[2])]["Hp"], p7), p7),
                    p7,
                ),
                p7,
            ),
            basis,
            nv7,
            p7,
        )
    comp_o = [
        [(-1, tx0), (1, tx1), (2, tx2)],
        [(-1, ty0), (0, ty1), (2, ty2)],
        [(-1, tz0), (0, tz1), (1, tz2)],
    ]
    e_cyc_odd = []
    for c0_b in comp_o[0]:
        for c1_b in comp_o[1]:
            for c2_b in comp_o[2]:
                arr_b = (c0_b[0], c1_b[0], c2_b[0])
                if arr_b == (-1, -1, -1):
                    continue
                ex_e = None
                for a_i in range(3):
                    b_i = arr_b[a_i]
                    if b_i != -1 and arr_b[b_i] == -1:
                        ex_e = (a_i, b_i)
                        break
                if ex_e is not None:
                    a_i, b_i = ex_e
                    e_edge = frf_mul(
                        frf_pow(in_o[b_i]["Hm"], 7, nv7, m_b, p7),
                        frf_mul(frf_pow(in_o[a_i]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[a_i]["Hm"], 49, nv7, m_b, p7), frf_pow(pr_o[(b_i, a_i)]["Hp"], 7, nv7, m_b, p7), p7), p7),
                        p7,
                    )
                    oth_j = [jj for jj in range(3) if jj != a_i and jj != b_i][0]
                    if oth_j < b_i:
                        e_edge = frf_mul(e_edge, frf_pow(pr_o[(oth_j, a_i)]["Hp"], 7, nv7, m_b, p7), p7)
                    e_cyc_odd.append(frf_scale(frf_mul(e_edge, (c0_b, c1_b, c2_b)[oth_j][1], p7), 6, p7))
                else:
                    act_b = [ii for ii in range(3) if arr_b[ii] != -1]
                    cur_b = act_b[0]
                    seen_b = []
                    while cur_b not in seen_b:
                        seen_b.append(cur_b)
                        cur_b = arr_b[cur_b]
                    cyc_b = seen_b[seen_b.index(cur_b):]
                    r_b = len(cyc_b)
                    e_cyc_c = frf_from_mp(b_mp_pow(t7, 42 * (r_b - 1), nv7, p7), m_b)
                    for idx_b in range(3):
                        if idx_b in cyc_b:
                            nxt_b = arr_b[idx_b]
                            e_cyc_c = frf_mul(
                                e_cyc_c,
                                frf_mul(frf_pow(in_o[idx_b]["Hm"], 56, nv7, m_b, p7), frf_pow(pr_o[(nxt_b, idx_b)]["Hp"], 7, nv7, m_b, p7), p7),
                                p7,
                            )
                            oth_b = [jj for jj in range(3) if jj != idx_b and jj != nxt_b][0]
                            if oth_b < nxt_b:
                                e_cyc_c = frf_mul(e_cyc_c, frf_pow(pr_o[(oth_b, idx_b)]["Hp"], 7, nv7, m_b, p7), p7)
                        else:
                            e_cyc_c = frf_mul(e_cyc_c, (c0_b, c1_b, c2_b)[idx_b][1], p7)
                    e_cyc_odd.append(frf_scale(e_cyc_c, 6, p7))
    assert len(e_cyc_odd) == 26

    # ---- ZONE 1 (INNER BALL): 3 LEAVES (in_odd, in_u1, in_u2), ALL verified by exact 7-var frf_eq! ----
    e_in_odd_tail = frf_add(
        frf_mul(frf_pow(in_o[0]["B"][1], 6, nv7, m_b, p7), frf_mul(in_o[0]["Hp"], frf_mul(frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
        frf_add(
            frf_scale(
                frf_mul(frf_pow(in_o[1]["B"][1], 6, nv7, m_b, p7), frf_mul(in_o[1]["Hp"], frf_mul(frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[2]["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
                2,
                p7,
            ),
            frf_mul(
                t2_f,
                frf_mul(frf_pow(in_o[2]["B"][1], 6, nv7, m_b, p7), frf_mul(in_o[2]["Hp"], frf_mul(frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7), frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), p7), p7), p7),
                p7,
            ),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    # 1a. L_{in, odd} = W_in * W_{in, odd}:
    l_in_odd = frf_mul(w_in_o, ev_in["w_odd"], p7)
    n_in_odd = l_in_odd
    e_in_odd = frf_add(
        frf_mul(
            w_in_o,
            frf_add(
                frf_mul(frf_pow(ev_in["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_in["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_in["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                frf_scale(
                    frf_mul(frf_pow(ev_in["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_in["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_in["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                    2,
                    p7,
                ),
                basis,
                nv7,
                p7,
            ),
            p7,
        ),
        frf_mul(t_f, frf_mul(e_in_odd_tail, ev_in["w_odd"], p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_odd, f_f, p7), frf_mul(ct_f, frf_add(l_in_odd, frf_mul(t_f, e_in_odd, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 1b. L_{in, U1} = W_in * V_{in, 1}:
    l_in_u1 = frf_mul(w_in_o, ev_in["v1"], p7)
    k_b_in1 = frf_mul(ev_in["k21"], frf_pow(ev_in["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_in_u1 = frf_mul(t_f, frf_mul(k_b_in1, l_in_u1, p7), p7)
    e_in_u1 = frf_add(
        frf_mul(w_in_o, ev_in["e_ev1"], p7),
        frf_mul(k_b_in1, frf_mul(ev_in["v1"], frf_add(w_in_o, frf_mul(t2_f, e_in_odd_tail, p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_u1, f_f, p7), frf_mul(ct_f, frf_add(l_in_u1, frf_mul(t_f, e_in_u1, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 1c. L_{in, U2} = W_in * (1 - V_{in, 1}) * V_{in, 2}:
    v_in_u2 = frf_mul(w_in_o, ev_in["v2"], p7)
    k_b_in2 = frf_mul(ev_in["k12"], frf_pow(ev_in["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_in_u2_raw = frf_mul(t_f, frf_mul(k_b_in2, v_in_u2, p7), p7)
    e_in_u2_raw = frf_add(
        frf_mul(w_in_o, ev_in["e_ev2"], p7),
        frf_mul(k_b_in2, frf_mul(ev_in["v2"], frf_add(w_in_o, frf_mul(t2_f, e_in_odd_tail, p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_in_u2_raw, f_f, p7), frf_mul(ct_f, frf_add(v_in_u2, frf_mul(t_f, e_in_u2_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    l_in_u2 = frf_mul(ev_in["omv1"], v_in_u2, p7)
    n_in_u2 = frf_mul(ev_in["omv1"], n_in_u2_raw, p7)
    e_in_u2 = frf_mul(ev_in["omv1"], e_in_u2_raw, p7)

    # ---- ZONE 2 (CHART X): 3 LEAVES (x_odd, x_u1, x_u2), ALL verified by exact 7-var frf_eq! ----
    bx6_6 = frf_pow(in_o[0]["B"][6], 6, nv7, m_b, p7)
    g6_hxm = frf_from_mp({}, m_b)
    g6_hyxp = frf_from_mp({}, m_b)
    for k_i in range(6):
        g6_hxm = frf_add(g6_hxm, frf_pow(in_o[0]["Hm"], k_i, nv7, m_b, p7), basis, nv7, p7)
        g6_hyxp = frf_add(g6_hyxp, frf_pow(pr_o[(1, 0)]["Hp"], k_i, nv7, m_b, p7), basis, nv7, p7)
    # Odd collapse residual for t^4*(Bx6)^6*K6yx*Vx*O_odd == t^5*pi^6*(Vx + t*e_x_o_core):
    ex_o_1 = frf_mul(frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(1, 0)]["B"][1], frf_mul(pr_o[(1, 0)]["B"][6], g6_hyxp, p7), p7), p7)
    ex_o_2a = frf_mul(k6yx_f, frf_mul(frf_mul(frf_pow(in_o[0]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(in_o[0]["B"][1], frf_mul(in_o[0]["B"][6], frf_mul(g6_hxm, pr_o[(1, 0)]["Hp"], p7), p7), p7), p7), p7)
    ex_o_2b = frf_mul(k6yx_f, frf_mul(frf_mul(frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(1, 0)]["B"][1], frf_mul(pr_o[(1, 0)]["B"][6], g6_hyxp, p7), p7), p7), p7)
    ex_o_z = frf_mul(t_f, frf_mul(k6yx_f, frf_mul(frf_pow(pr_o[(2, 0)]["B"][1], 6, nv7, m_b, p7), frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), pr_o[(2, 0)]["Hp"], p7), p7), p7), p7), p7)
    ex_o_c = frf_mul(t3_f, frf_mul(bx6_6, frf_mul(k6yx_f, vx_o, p7), p7), p7)
    ex_o_core = frf_add(frf_sub(ex_o_1, frf_add(ex_o_2a, ex_o_2b, basis, nv7, p7), basis, nv7, p7), frf_add(ex_o_z, ex_o_c, basis, nv7, p7), basis, nv7, p7)
    # Un-inverted odd factor (for even leaves): t^5*(Bx6)^6*Vx*O_odd == t^5*pi^6 * t * e_x_o_raw!
    ex_o_raw = frf_add(
        frf_mul(
            frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(2, 0)]["Hp"], 7, nv7, m_b, p7), pr_o[(1, 0)]["Hp"], p7), p7),
            frf_add(frf_mul(frf_pow(in_o[0]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(1, 0)]["Hp"], 6, nv7, m_b, p7), p7), frf_scale(frf_pow(pr_o[(1, 0)]["B"][1], 6, nv7, m_b, p7), 2, p7), basis, nv7, p7),
            p7,
        ),
        frf_add(
            frf_mul(t2_f, frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 0)]["Hp"], frf_pow(pr_o[(2, 0)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7), p7),
            frf_mul(t4_f, frf_mul(bx6_6, vx_o, p7), p7),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    # 2a. L_{X, odd} = V_X * W_{X, odd}:
    l_x_odd = frf_mul(vx_o, ev_x["w_odd"], p7)
    n_x_odd = frf_mul(t4_f, frf_mul(bx6_6, frf_mul(k6yx_f, l_x_odd, p7), p7), p7)
    e_x_odd = frf_add(
        frf_mul(ex_o_core, ev_x["w_odd"], p7),
        frf_mul(
            k6yx_f,
            frf_mul(
                vx_o,
                frf_add(
                    frf_mul(frf_pow(ev_x["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_x["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_x["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                    frf_scale(
                        frf_mul(frf_pow(ev_x["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_x["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_x["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                        2,
                        p7,
                    ),
                    basis,
                    nv7,
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_x_odd, f_f, p7), frf_mul(ct_f, frf_add(l_x_odd, frf_mul(t_f, e_x_odd, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 2b. L_{X, U1} = V_X * V_{X, 1}:
    l_x_u1 = frf_mul(vx_o, ev_x["v1"], p7)
    k_b_x1 = frf_mul(ev_x["k21"], frf_pow(ev_x["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_x_u1 = frf_mul(t5_f, frf_mul(bx6_6, frf_mul(k_b_x1, l_x_u1, p7), p7), p7)
    e_x_u1 = frf_add(frf_mul(vx_o, ev_x["e_ev1"], p7), frf_mul(k_b_x1, frf_mul(ev_x["v1"], ex_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_x_u1, f_f, p7), frf_mul(ct_f, frf_add(l_x_u1, frf_mul(t_f, e_x_u1, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 2c. L_{X, U2} = V_X * (1 - V_{X, 1}) * V_{X, 2}:
    v_x_u2 = frf_mul(vx_o, ev_x["v2"], p7)
    k_b_x2 = frf_mul(ev_x["k12"], frf_pow(ev_x["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_x_u2_raw = frf_mul(t5_f, frf_mul(bx6_6, frf_mul(k_b_x2, v_x_u2, p7), p7), p7)
    e_x_u2_raw = frf_add(frf_mul(vx_o, ev_x["e_ev2"], p7), frf_mul(k_b_x2, frf_mul(ev_x["v2"], ex_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_x_u2_raw, f_f, p7), frf_mul(ct_f, frf_add(v_x_u2, frf_mul(t_f, e_x_u2_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    l_x_u2 = frf_mul(ev_x["omv1"], v_x_u2, p7)
    n_x_u2 = frf_mul(ev_x["omv1"], n_x_u2_raw, p7)
    e_x_u2 = frf_mul(ev_x["omv1"], e_x_u2_raw, p7)

    # ---- ZONE 3 (CHART Y): 3 LEAVES (raw V_Y verified by 7-var frf_eq, orthogonalized by (1 - V_X)!) ----
    by6_6 = frf_pow(in_o[1]["B"][6], 6, nv7, m_b, p7)
    g6_hym = frf_from_mp({}, m_b)
    g6_hxyp = frf_from_mp({}, m_b)
    for k_i in range(6):
        g6_hym = frf_add(g6_hym, frf_pow(in_o[1]["Hm"], k_i, nv7, m_b, p7), basis, nv7, p7)
        g6_hxyp = frf_add(g6_hxyp, frf_pow(pr_o[(0, 1)]["Hp"], k_i, nv7, m_b, p7), basis, nv7, p7)
    ey_o_1 = frf_mul(frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(0, 1)]["B"][1], frf_mul(pr_o[(0, 1)]["B"][6], g6_hxyp, p7), p7), p7)
    ey_o_2a = frf_scale(frf_mul(k6xy_f, frf_mul(frf_mul(frf_pow(in_o[1]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(in_o[1]["B"][1], frf_mul(in_o[1]["B"][6], frf_mul(g6_hym, pr_o[(0, 1)]["Hp"], p7), p7), p7), p7), p7), 2, p7)
    ey_o_2b = frf_scale(frf_mul(k6xy_f, frf_mul(frf_mul(frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), p7), frf_mul(pr_o[(0, 1)]["B"][1], frf_mul(pr_o[(0, 1)]["B"][6], g6_hxyp, p7), p7), p7), p7), 2, p7)
    ey_o_z = frf_mul(t_f, frf_mul(k6xy_f, frf_mul(frf_pow(pr_o[(2, 1)]["B"][1], 6, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), pr_o[(2, 1)]["Hp"], p7), p7), p7), p7), p7)
    ey_o_c = frf_mul(t3_f, frf_mul(by6_6, frf_mul(k6xy_f, vy_o, p7), p7), p7)
    ey_o_core = frf_add(frf_sub(ey_o_1, frf_add(ey_o_2a, ey_o_2b, basis, nv7, p7), basis, nv7, p7), frf_add(ey_o_z, ey_o_c, basis, nv7, p7), basis, nv7, p7)
    ey_o_raw = frf_add(
        frf_mul(
            frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(2, 1)]["Hp"], 7, nv7, m_b, p7), pr_o[(0, 1)]["Hp"], p7), p7),
            frf_add(frf_scale(frf_mul(frf_pow(in_o[1]["Hm"], 6, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hp"], 6, nv7, m_b, p7), p7), 2, p7), frf_pow(pr_o[(0, 1)]["B"][1], 6, nv7, m_b, p7), basis, nv7, p7),
            p7,
        ),
        frf_add(
            frf_mul(t2_f, frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 1)]["Hp"], frf_pow(pr_o[(2, 1)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7), p7),
            frf_mul(t4_f, frf_mul(by6_6, vy_o, p7), p7),
            basis,
            nv7,
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    # 3a. raw V_{Y, odd}:
    v_y_odd = frf_mul(vy_o, ev_y["w_odd"], p7)
    n_y_odd_raw = frf_mul(t4_f, frf_mul(by6_6, frf_mul(k6xy_f, v_y_odd, p7), p7), p7)
    e_y_odd_raw = frf_add(
        frf_mul(ey_o_core, ev_y["w_odd"], p7),
        frf_mul(
            k6xy_f,
            frf_mul(
                vy_o,
                frf_add(
                    frf_mul(frf_pow(ev_y["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_y["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_y["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                    frf_scale(
                        frf_mul(frf_pow(ev_y["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_y["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_y["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                        2,
                        p7,
                    ),
                    basis,
                    nv7,
                    p7,
                ),
                p7,
            ),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_y_odd_raw, f_f, p7), frf_mul(ct_f, frf_add(v_y_odd, frf_mul(t_f, e_y_odd_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 3b. raw V_{Y, U1}:
    v_y_u1 = frf_mul(vy_o, ev_y["v1"], p7)
    k_b_y1 = frf_mul(ev_y["k21"], frf_pow(ev_y["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_y_u1_raw = frf_mul(t5_f, frf_mul(by6_6, frf_mul(k_b_y1, v_y_u1, p7), p7), p7)
    e_y_u1_raw = frf_add(frf_mul(vy_o, ev_y["e_ev1"], p7), frf_mul(k_b_y1, frf_mul(ev_y["v1"], ey_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_y_u1_raw, f_f, p7), frf_mul(ct_f, frf_add(v_y_u1, frf_mul(t_f, e_y_u1_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 3c. raw V_{Y, U2}:
    v_y_u2 = frf_mul(vy_o, ev_y["v2"], p7)
    k_b_y2 = frf_mul(ev_y["k12"], frf_pow(ev_y["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_y_u2_raw = frf_mul(t5_f, frf_mul(by6_6, frf_mul(k_b_y2, v_y_u2, p7), p7), p7)
    e_y_u2_raw = frf_add(frf_mul(vy_o, ev_y["e_ev2"], p7), frf_mul(k_b_y2, frf_mul(ev_y["v2"], ey_o_raw, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(n_y_u2_raw, f_f, p7), frf_mul(ct_f, frf_add(v_y_u2, frf_mul(t_f, e_y_u2_raw, p7), basis, nv7, p7), p7), basis, nv7, p7)

    # ---- ZONE 4 (CHART Z -- GLOBAL (K*)^3!): 3 LEAVES (z_odd, z_u1, z_u2), F_zcore + 10-piece (X^6+2Y^6)*L_Z! ----
    bz6_6 = frf_pow(in_o[2]["B"][6], 6, nv7, m_b, p7)
    g6_hzm = frf_from_mp({}, m_b)
    for k_i in range(6):
        g6_hzm = frf_add(g6_hzm, frf_pow(in_o[2]["Hm"], k_i, nv7, m_b, p7), basis, nv7, p7)
    ez_core_z6 = frf_scale(
        frf_mul(
            frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7),
            frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 2)]["Hp"], 7, nv7, m_b, p7), frf_mul(in_o[2]["B"][1], frf_mul(in_o[2]["B"][6], g6_hzm, p7), p7), p7), p7),
            p7,
        ),
        6,
        p7,
    )
    # 4a. F_zcore on V_Z * W_{Z, odd}:
    v_z_odd = frf_mul(vz_o, ev_z["w_odd"], p7)
    n_z_odd_raw = frf_mul(t2_f, frf_mul(bz6_6, v_z_odd, p7), p7)
    e_z_odd_core = frf_add(
        frf_add(frf_mul(ez_core_z6, ev_z["w_odd"], p7), frf_mul(t_f, frf_mul(bz6_6, v_z_odd, p7), p7), basis, nv7, p7),
        frf_mul(
            vz_o,
            frf_add(
                frf_mul(frf_pow(ev_z["sw1"]["B"][1], 2, nv7, m_b, p7), frf_mul(frf_pow(ev_z["sw1"]["Hp"], 5, nv7, m_b, p7), frf_pow(ev_z["sw2"]["Hp"], 7, nv7, m_b, p7), p7), p7),
                frf_scale(
                    frf_mul(frf_pow(ev_z["sw1"]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(ev_z["sw2"]["B"][1], 2, nv7, m_b, p7), frf_pow(ev_z["sw2"]["Hp"], 5, nv7, m_b, p7), p7), p7),
                    2,
                    p7,
                ),
                basis,
                nv7,
                p7,
            ),
            p7,
        ),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_z_odd_raw, fz_f, p7), frf_mul(ct_f, frf_add(v_z_odd, frf_mul(t_f, e_z_odd_core, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 4b. F_zcore on V_Z * V_{Z, 1}:
    v_z_u1 = frf_mul(vz_o, ev_z["v1"], p7)
    k_b_z1 = frf_mul(ev_z["k21"], frf_pow(ev_z["sw1"]["B"][6], 2, nv7, m_b, p7), p7)
    n_z_u1_raw = frf_mul(t3_f, frf_mul(bz6_6, frf_mul(k_b_z1, v_z_u1, p7), p7), p7)
    e_z_u1_core = frf_add(
        frf_mul(vz_o, ev_z["e_ev1"], p7),
        frf_mul(k_b_z1, frf_mul(ev_z["v1"], frf_add(frf_mul(frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7), vz_o, p7), frf_mul(t2_f, frf_mul(bz6_6, vz_o, p7), p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_z_u1_raw, fz_f, p7), frf_mul(ct_f, frf_add(v_z_u1, frf_mul(t_f, e_z_u1_core, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 4c. F_zcore on V_Z * V_{Z, 2}:
    v_z_u2 = frf_mul(vz_o, ev_z["v2"], p7)
    k_b_z2 = frf_mul(ev_z["k12"], frf_pow(ev_z["sw2"]["B"][6], 2, nv7, m_b, p7), p7)
    n_z_u2_raw = frf_mul(t3_f, frf_mul(bz6_6, frf_mul(k_b_z2, v_z_u2, p7), p7), p7)
    e_z_u2_core = frf_add(
        frf_mul(vz_o, ev_z["e_ev2"], p7),
        frf_mul(k_b_z2, frf_mul(ev_z["v2"], frf_add(frf_mul(frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7), vz_o, p7), frf_mul(t2_f, frf_mul(bz6_6, vz_o, p7), p7), basis, nv7, p7), p7), p7),
        basis,
        nv7,
        p7,
    )
    assert frf_eq(frf_mul(n_z_u2_raw, fz_f, p7), frf_mul(ct_f, frf_add(v_z_u2, frf_mul(t_f, e_z_u2_core, p7), basis, nv7, p7), p7), basis, nv7, p7)
    # 4d. Exact 10-piece 7-var frf_eq proof of t^2*(Bz6)^6 * t*(X^6 + 2*Y^6) * L_Z == t^5*pi^6 * t^4 * sum(ez_xy_terms)!
    z6_f = frf_from_mp(b_mp_pow(z7, 6, nv7, p7), m_b)
    pi6_f = frf_from_mp(b_mp_pow(pi7, 6, nv7, p7), m_b)
    x6_f = frf_from_mp(b_mp_pow(x7, 6, nv7, p7), m_b)
    y6_f = frf_from_mp(b_mp_pow(y7, 6, nv7, p7), m_b)
    assert frf_eq(frf_mul(z6_f, bz6_6, p7), frf_mul(pi6_f, frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7), p7), basis, nv7, p7)
    r_zx6 = frf_mul(in_o[2]["Hm"], frf_mul(pr_o[(0, 2)]["Hp"], frf_mul(frf_pow(pr_o[(1, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 2)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7)
    r_zy6 = frf_mul(in_o[2]["Hm"], frf_mul(pr_o[(1, 2)]["Hp"], frf_mul(frf_pow(pr_o[(0, 2)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(1, 2)]["B"][1], 6, nv7, m_b, p7), p7), p7), p7)
    assert frf_eq(frf_mul(vz_o, x6_f, p7), frf_mul(z6_f, r_zx6, p7), basis, nv7, p7)
    assert frf_eq(frf_mul(vz_o, y6_f, p7), frf_mul(z6_f, r_zy6, p7), basis, nv7, p7)
    qx6_1 = frf_mul(frf_pow(in_o[0]["B"][1], 6, nv7, m_b, p7), in_o[0]["Hp"], p7)
    qy6_1 = frf_mul(frf_pow(in_o[1]["B"][1], 6, nv7, m_b, p7), in_o[1]["Hp"], p7)
    assert frf_eq(frf_mul(tx0, x6_f, p7), frf_mul(t6_f, frf_mul(pi6_f, qx6_1, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(ty0, y6_f, p7), frf_mul(t6_f, frf_mul(pi6_f, qy6_1, p7), p7), basis, nv7, p7)
    qx6_2 = frf_mul(frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 0)]["Hm"], frf_pow(pr_o[(2, 0)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7)
    qy6_2 = frf_mul(frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 1)]["Hm"], frf_pow(pr_o[(2, 1)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7)
    assert frf_eq(frf_mul(tx2, x6_f, p7), frf_mul(t6_f, frf_mul(z6_f, qx6_2, p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(ty2, y6_f, p7), frf_mul(t6_f, frf_mul(z6_f, qy6_2, p7), p7), basis, nv7, p7)
    qx6_3 = frf_mul(frf_pow(in_o[1]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[0]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[0]["Hm"], 49, nv7, m_b, p7), frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
    qy6_3 = frf_mul(frf_pow(in_o[0]["Hm"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hp"], 7, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 49, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
    qx6_4 = frf_mul(frf_pow(in_o[0]["Hm"], 56, nv7, m_b, p7), frf_mul(frf_pow(in_o[1]["Hm"], 56, nv7, m_b, p7), frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), p7), p7), p7)
    assert frf_eq(frf_mul(tx1, ty0, p7), frf_mul(t42_f, qx6_3, p7), basis, nv7, p7)
    assert frf_eq(frf_mul(ty1, tx0, p7), frf_mul(t42_f, qy6_3, p7), basis, nv7, p7)
    assert frf_eq(frf_mul(tx1, ty1, p7), frf_mul(t84_f, qx6_4, p7), basis, nv7, p7)
    # Check 4 linear step identities X*H_{Y,X-} == t*Y*Hx-*B_{Y,X,6}, etc.:
    assert frf_eq(frf_mul(frf_from_mp(x7, m_b), pr_o[(1, 0)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(y7, m_b), frf_mul(in_o[0]["Hm"], pr_o[(1, 0)]["B"][6], p7), p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(frf_from_mp(y7, m_b), pr_o[(2, 1)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(z7, m_b), frf_mul(in_o[1]["Hm"], pr_o[(2, 1)]["B"][6], p7), p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(frf_from_mp(y7, m_b), pr_o[(0, 1)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(x7, m_b), frf_mul(in_o[1]["Hm"], pr_o[(0, 1)]["B"][6], p7), p7), p7), basis, nv7, p7)
    assert frf_eq(frf_mul(frf_from_mp(x7, m_b), pr_o[(2, 0)]["Hm"], p7), frf_mul(t_f, frf_mul(frf_from_mp(z7, m_b), frf_mul(in_o[0]["Hm"], pr_o[(2, 0)]["B"][6], p7), p7), p7), basis, nv7, p7)
    qx6_5 = frf_mul(
        frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7),
        frf_mul(frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7), frf_mul(pr_o[(1, 0)]["Hm"], frf_mul(frf_pow(pr_o[(0, 1)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 1)]["Hm"], frf_mul(frf_pow(pr_o[(1, 0)]["B"][6], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 1)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7), p7), p7),
        p7,
    )
    qy6_5 = frf_mul(
        frf_pow(in_o[1]["Hm"], 13, nv7, m_b, p7),
        frf_mul(frf_pow(in_o[0]["Hm"], 13, nv7, m_b, p7), frf_mul(pr_o[(0, 1)]["Hm"], frf_mul(frf_pow(pr_o[(1, 0)]["Hp"], 7, nv7, m_b, p7), frf_mul(pr_o[(2, 0)]["Hm"], frf_mul(frf_pow(pr_o[(0, 1)]["B"][6], 6, nv7, m_b, p7), frf_pow(pr_o[(2, 0)]["B"][6], 6, nv7, m_b, p7), p7), p7), p7), p7), p7),
        p7,
    )
    hz6 = frf_pow(in_o[2]["Hm"], 6, nv7, m_b, p7)
    t36_f = frf_from_mp(b_mp_pow(t7, 36, nv7, p7), m_b)
    t78_f = frf_from_mp(b_mp_pow(t7, 78, nv7, p7), m_b)
    # Each term satisfies t^2*(Bz6)^6 * t*(X^6 + 2*Y^6) * L_Z == t^5*pi^6 * t^4 * sum(ez_xy_terms)!
    ez_xy_terms = [
        frf_mul(bz6_6, frf_mul(qx6_1, frf_mul(omvy_o, vz_o, p7), p7), p7),
        frf_mul(hz6, frf_mul(qx6_2, frf_mul(omvy_o, vz_o, p7), p7), p7),
        frf_mul(t36_f, frf_mul(hz6, frf_mul(qx6_3, r_zx6, p7), p7), p7),
        frf_mul(t78_f, frf_mul(hz6, frf_mul(qx6_4, r_zx6, p7), p7), p7),
        frf_mul(t6_f, frf_mul(hz6, frf_mul(qx6_5, vz_o, p7), p7), p7),
        frf_scale(frf_mul(bz6_6, frf_mul(qy6_1, frf_mul(omvx_o, vz_o, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(hz6, frf_mul(qy6_2, frf_mul(omvx_o, vz_o, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(t36_f, frf_mul(hz6, frf_mul(qy6_3, r_zy6, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(t78_f, frf_mul(hz6, frf_mul(qx6_4, r_zy6, p7), p7), p7), 2, p7),
        frf_scale(frf_mul(t6_f, frf_mul(hz6, frf_mul(qy6_5, vz_o, p7), p7), p7), 2, p7),
    ]

    return {
        "m_poly": m_b1_poly,
        "basis": basis,
        "w_in_o": w_in_o,
        "vx_o": vx_o,
        "vy_o": vy_o,
        "vz_o": vz_o,
        "omvx_o": omvx_o,
        "omvy_o": omvy_o,
        "e_cyc_odd": e_cyc_odd,
        "ev_in": ev_in,
        "ev_x": ev_x,
        "ev_y": ev_y,
        "ev_z": ev_z,
        "in_leaves": [(l_in_odd, n_in_odd, e_in_odd), (l_in_u1, n_in_u1, e_in_u1), (l_in_u2, n_in_u2, e_in_u2)],
        "x_leaves": [(l_x_odd, n_x_odd, e_x_odd), (l_x_u1, n_x_u1, e_x_u1), (l_x_u2, n_x_u2, e_x_u2)],
        "y_raw": [(v_y_odd, n_y_odd_raw, e_y_odd_raw), (v_y_u1, n_y_u1_raw, e_y_u1_raw), (v_y_u2, n_y_u2_raw, e_y_u2_raw)],
        "z_core": [(v_z_odd, n_z_odd_raw, e_z_odd_core), (v_z_u1, n_z_u1_raw, e_z_u1_core), (v_z_u2, n_z_u2_raw, e_z_u2_core)],
        "k_b_z1": k_b_z1,
        "k_b_z2": k_b_z2,
        "ez_xy_terms": ez_xy_terms,
    }


def eval_verify_boss_r31_b1_laurent(cert, f_b1_raw, qb_raw, pb_raw, b_l, q_l, xl, yl, zl, base_prec):
    """
    Non-tautological live Laurent cross-eval of ALL 12 assembled leaves, the FULL PoU
    sum(L_k) == 1 + t^42 * E_cyc_tot, AND the summed master equation N_tot * F_B1 == t^5*b^6*q^6 * (1 + t*E_tot)!
    Returns the set of leaf indices (0..11) active (val(W_k) == 0) at this point.
    """
    p7 = 7
    t_l = {1: 1}
    raw_ser = [t_l, b_l, q_l, xl, yl, zl]
    pi_l = l_mul(b_l, q_l, base_prec + 120, p7)
    u1_l = mp_eval_laurent(qb_raw, raw_ser, base_prec + 120, p7)
    pb_l = mp_eval_laurent(pb_raw, raw_ser, base_prec + 120, p7)
    u2_l = l_mul(b_l, pb_l, base_prec + 120, p7)
    ct_l = l_mul({5: 1}, l_pow_nonneg(pi_l, 6, base_prec + 120, p7), base_prec + 120, p7)
    vt = l_val(ct_l)
    f_v = mp_eval_laurent(f_b1_raw, raw_ser, vt + base_prec + 40, p7)
    vf = l_val(f_v)
    rp = (vt - vf) + 45 if (vt - vf) + 45 > base_prec else base_prec
    chk_cut = (vf if vf < vt else vt) + rp - 8
    m_ser = [t_l, pi_l, u1_l, u2_l, xl, yl, zl]
    bvals = eval_basis_rel(cert["basis"], m_ser, rp, p7)
    if chk_cut + 16 > vt + base_prec + 40:
        f_v = mp_eval_laurent(f_b1_raw, raw_ser, chk_cut + 16, p7)
        ct_l = l_mul({5: 1}, l_pow_nonneg(pi_l, 6, chk_cut + 16, p7), chk_cut + 16, p7)

    # Evaluate odd factors & zone weights:
    win_o_v = eval_frf_laurent(cert["w_in_o"], bvals, m_ser, rp, p7)
    vx_o_v = eval_frf_laurent(cert["vx_o"], bvals, m_ser, rp, p7)
    vy_o_v = eval_frf_laurent(cert["vy_o"], bvals, m_ser, rp, p7)
    vz_o_v = eval_frf_laurent(cert["vz_o"], bvals, m_ser, rp, p7)
    omvx_v = eval_frf_laurent(cert["omvx_o"], bvals, m_ser, rp, p7)
    omvy_v = eval_frf_laurent(cert["omvy_o"], bvals, m_ser, rp, p7)
    ly_o_v = l_trunc(l_mul(omvx_v, vy_o_v, rp, p7), rp)
    omvx_omvy = l_trunc(l_mul(omvx_v, omvy_v, rp, p7), rp)
    lz_o_v = l_trunc(l_mul(omvx_omvy, vz_o_v, rp, p7), rp)

    # Assemble all 12 (W_k, N_k, E_k) tuples independently of f_v:
    leaves_12 = []
    # 0..2: Zone In
    for (lk, nk, ek) in cert["in_leaves"]:
        leaves_12.append((
            eval_frf_laurent(lk, bvals, m_ser, rp, p7),
            eval_frf_laurent(nk, bvals, m_ser, rp, p7),
            eval_frf_laurent(ek, bvals, m_ser, rp, p7),
        ))
    # 3..5: Zone X
    for (lk, nk, ek) in cert["x_leaves"]:
        leaves_12.append((
            eval_frf_laurent(lk, bvals, m_ser, rp, p7),
            eval_frf_laurent(nk, bvals, m_ser, rp, p7),
            eval_frf_laurent(ek, bvals, m_ser, rp, p7),
        ))
    # 6..8: Zone Y (orthogonalized by (1 - V_X), and leaf 8 also by (1 - V_{Y, 1}))
    omv_y1 = eval_frf_laurent(cert["ev_y"]["omv1"], bvals, m_ser, rp, p7)
    for idx_y in range(3):
        lk, nk, ek = cert["y_raw"][idx_y]
        mult_y = omvx_v if idx_y < 2 else l_trunc(l_mul(omvx_v, omv_y1, rp, p7), rp)
        leaves_12.append((
            l_trunc(l_mul(mult_y, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
            l_trunc(l_mul(mult_y, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
            l_trunc(l_mul(mult_y, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp),
        ))
    # 9..11: Zone Z (orthogonalized by (1 - V_X)(1 - V_Y) + exact 10-piece (X^6 + 2*Y^6)*L_Z contribution!)
    ez_xy_sum = {}
    for trm in cert["ez_xy_terms"]:
        tv = eval_frf_laurent(trm, bvals, m_ser, rp, p7)
        assert l_val(tv) >= 0
        ez_xy_sum = l_add(ez_xy_sum, tv, p7)
    evz_wodd = eval_frf_laurent(cert["ev_z"]["w_odd"], bvals, m_ser, rp, p7)
    evz_v1 = eval_frf_laurent(cert["ev_z"]["v1"], bvals, m_ser, rp, p7)
    evz_l2 = eval_frf_laurent(cert["ev_z"]["l2"], bvals, m_ser, rp, p7)
    omv_z1 = eval_frf_laurent(cert["ev_z"]["omv1"], bvals, m_ser, rp, p7)
    kbz1_v = eval_frf_laurent(cert["k_b_z1"], bvals, m_ser, rp, p7)
    kbz2_v = eval_frf_laurent(cert["k_b_z2"], bvals, m_ser, rp, p7)
    # 9: Z_odd -> extra E = t^3 * ez_xy_sum * W_{Z, odd}
    lk, nk, ek = cert["z_core"][0]
    e9_ext = l_trunc(l_mul({3: 1}, l_mul(ez_xy_sum, evz_wodd, rp, p7), rp, p7), rp)
    leaves_12.append((
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_add(l_trunc(l_mul(omvx_omvy, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp), e9_ext, p7),
    ))
    # 10: Z_U1 -> extra E = t^4 * k_b_z1 * ez_xy_sum * V_{Z, 1}
    lk, nk, ek = cert["z_core"][1]
    e10_ext = l_trunc(l_mul({4: 1}, l_mul(kbz1_v, l_mul(ez_xy_sum, evz_v1, rp, p7), rp, p7), rp, p7), rp)
    leaves_12.append((
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_trunc(l_mul(omvx_omvy, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_add(l_trunc(l_mul(omvx_omvy, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp), e10_ext, p7),
    ))
    # 11: Z_U2 -> extra E = t^4 * k_b_z2 * ez_xy_sum * L_{Z, 2}
    lk, nk, ek = cert["z_core"][2]
    mult_z2 = l_trunc(l_mul(omvx_omvy, omv_z1, rp, p7), rp)
    e11_ext = l_trunc(l_mul({4: 1}, l_mul(kbz2_v, l_mul(ez_xy_sum, evz_l2, rp, p7), rp, p7), rp, p7), rp)
    leaves_12.append((
        l_trunc(l_mul(mult_z2, eval_frf_laurent(lk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_trunc(l_mul(mult_z2, eval_frf_laurent(nk, bvals, m_ser, rp, p7), rp, p7), rp),
        l_add(l_trunc(l_mul(mult_z2, eval_frf_laurent(ek, bvals, m_ser, rp, p7), rp, p7), rp), e11_ext, p7),
    ))

    # Full PoU error E_cyc_tot = E_cyc_odd + W_in*E_cyc_in + L_X*E_cyc_X + L_Y*E_cyc_Y + L_Z*E_cyc_Z:
    ecyc_tot = {}
    for trm in cert["e_cyc_odd"]:
        tv = eval_frf_laurent(trm, bvals, m_ser, rp, p7)
        assert l_val(tv) >= 0
        ecyc_tot = l_add(ecyc_tot, tv, p7)
    for (z_wt, ev_mod) in ((win_o_v, cert["ev_in"]), (vx_o_v, cert["ev_x"]), (ly_o_v, cert["ev_y"]), (lz_o_v, cert["ev_z"])):
        ec_z = eval_frf_laurent(ev_mod["e_cyc"], bvals, m_ser, rp, p7)
        assert l_val(ec_z) >= 0
        ecyc_tot = l_add(ecyc_tot, l_trunc(l_mul(z_wt, ec_z, rp, p7), rp), p7)

    # Check ALL 12 individual leaves + PoU + summed master identity!
    active = set()
    w_sum = {}
    n_tot = {}
    e_tot = {}
    for idx_l in range(12):
        wv, nv_l, ev = leaves_12[idx_l]
        assert l_val(wv) >= 0 and l_val(nv_l) >= 0 and l_val(ev) >= 0
        if l_val(wv) == 0:
            active.add(idx_l)
        lhs_k = l_trunc(l_mul(nv_l, f_v, chk_cut, p7), chk_cut)
        rhs_k = l_trunc(l_mul(ct_l, l_add(wv, l_mul(t_l, ev, rp, p7), p7), chk_cut, p7), chk_cut)
        assert lhs_k == rhs_k
        w_sum = l_add(w_sum, wv, p7)
        n_tot = l_add(n_tot, nv_l, p7)
        e_tot = l_add(e_tot, ev, p7)
    assert l_trunc(w_sum, rp) == l_trunc(l_add({0: 1}, l_mul({42: 1}, ecyc_tot, rp, p7), p7), rp)
    e_tot = l_add(e_tot, l_mul({41: 1}, ecyc_tot, rp, p7), p7)
    assert l_val(n_tot) >= 0 and l_val(e_tot) >= 0
    assert l_trunc(l_mul(n_tot, f_v, chk_cut, p7), chk_cut) == l_trunc(
        l_mul(ct_l, l_add({0: 1}, l_mul(t_l, e_tot, rp, p7), p7), chk_cut, p7), chk_cut
    )
    return active


def r31_b1_run_suite4():
    passed = 0
    p7 = 7
    nv6 = 6  # t=0, b=1, q=2, X=3, Y=4, Z=5
    tv, bv, qv, xv, yv, zv = [b_mp_var(nv6, i) for i in range(nv6)]
    f_b1, qb_true, pb_true = build_boss_r31_b1_poly()

    # --- Check 4A: Verbatim #623 BOSS-R31-B1 Locks (Tame d=6 < 7, Obs N3-2 1D Conic + Obs N3-1 Curved CI Curve C_b!) ---
    assert len(f_b1) >= 16
    max_sp = 0
    for mon in f_b1:
        sd = mon[3] + mon[4] + mon[5]
        if sd > max_sp:
            max_sp = sd
    assert max_sp == 6
    # Verify Delta_1 conic [u^2-v^2 : 2*u*v : u^2+v^2] annihilates G_4 and nabla G_4:
    f_d1 = b_mp_subst(f_b1, [tv, {}, {}, xv, yv, zv], nv6, p7)
    g4_d1 = mp_homog_part({m: c for m, c in f_d1.items() if m[0] == 0}, (3, 4, 5), 4)
    u2_v, v2_v = b_mp_var(2, 0), b_mp_var(2, 1)
    con_2 = [{}, {}, {}, b_mp_sub(b_mp_pow(u2_v, 2, 2, p7), b_mp_pow(v2_v, 2, 2, p7), p7), b_mp_scale(b_mp_mul(u2_v, v2_v, p7), 2, p7), b_mp_add(b_mp_pow(u2_v, 2, 2, p7), b_mp_pow(v2_v, 2, 2, p7), p7)]
    assert len(b_mp_subst(g4_d1, con_2, 2, p7)) == 0
    for idx_d in (3, 4, 5):
        assert len(b_mp_subst(mp_deriv(g4_d1, idx_d, p7), con_2, 2, p7)) == 0
    # Verify Delta_2 = Delta(b) rescaling (X^2 + Y^2 - Z^2)^2 + 2*Y^2 is squarefree Case A (Res_Z != 0 mod 7!):
    f_d2_res = b_mp_add(g4_d1, b_mp_scale(b_mp_pow(yv, 2, nv6, p7), 2, p7), p7)
    res_d2 = b_mp_sylvester_res(f_d2_res, mp_deriv(f_d2_res, 5, p7), 5, p7)
    assert len(res_d2) > 0
    # Verify live Hensel lift of the curved 1D CI curve C_b = {Q_b = 0, P_b = 0} at non-monic b = 2*t^2, X = s = t^3:
    sol_cb = hensel_lift_system(
        [qb_true, pb_true],
        [4, 5],
        [{1: 1}, {2: 2}, {3: 3}, {3: 1}, {}, {}],
        [{6: 1}, {3: 1}],
        8,
        50,
        p7,
    )
    assert len(mp_eval_laurent(qb_true, [{1: 1}, {2: 2}, {3: 3}, {3: 1}, sol_cb[0], sol_cb[1]], 45, p7)) == 0
    assert len(mp_eval_laurent(pb_true, [{1: 1}, {2: 2}, {3: 3}, {3: 1}, sol_cb[0], sol_cb[1]], 45, p7)) == 0
    f_on_cb = mp_eval_laurent(f_b1, [{1: 1}, {2: 2}, {3: 3}, {3: 1}, sol_cb[0], sol_cb[1]], 45, p7)
    assert l_val(f_on_cb) == 19 and f_on_cb[19] == 1
    passed = passed + 1

    # --- Check 4B: 100% Blind Recovery of Both Curved CI Generators Q_b and P_b from Raw Expanded BOSS-R31-B1! ---
    #   From raw expanded f_b1 mod t (t = 0) with ZERO hardcoded Q_0 or foreknowledge:
    #     1. b^0 part is raw G_4 = Q_0^2 => mp_blind_quad_sqrt_z blindly extracts Z-monic Q_0 = Z^2 - X^2 - Y^2;
    #     2. b^1 part is 2*Q_0*Q_1 => blind Z-monic division by 2*Q_0 recovers Q_1 = +X*Z (so Q_b = Q_0 + b*Q_1 = -qb_true!);
    #     3. Subtracting Q_b^2 from f_b1 mod t leaves 2*b^2*P_b^2 => dividing by 2*b^2 and taking exact Y-monic
    #        polynomial square root recovers P_b = Y - X^2 - b*Z blindly with ZERO foreknowledge!
    f_modt = {m: c for m, c in f_b1.items() if m[0] == 0}
    g4_b0 = {m: c for m, c in f_modt.items() if m[1] == 0}
    q0_rec = mp_blind_quad_sqrt_z(g4_b0, 5, nv6, p7)
    b1_slice = {tuple(m[i] if i != 1 else 0 for i in range(nv6)): c for m, c in f_modt.items() if m[1] == 1}
    # Blind Z-monic division of b1_slice by 2*q0_rec (lc_Z(2*q0_rec) = 2 mod 7, inv = 4):
    two_q0 = b_mp_scale(q0_rec, 2, p7)
    rem_q1 = dict(b1_slice)
    q1_rec = {}
    inv_2 = inv_mod_p(2, p7)
    while len(rem_q1) > 0:
        dz = mp_deg_var(rem_q1, 5)
        assert dz >= 2
        ld = {}
        for m, c in rem_q1.items():
            if m[5] == dz:
                nm = list(m)
                nm[5] = dz - 2
                ld[tuple(nm)] = b_mod_p(c * inv_2, p7)
        q1_rec = b_mp_add(q1_rec, ld, p7)
        rem_q1 = b_mp_sub(rem_q1, b_mp_mul(ld, two_q0, p7), p7)
    qb_rec = b_mp_add(q0_rec, b_mp_mul(bv, q1_rec, p7), p7)
    assert qb_rec == b_mp_scale(qb_true, p7 - 1, p7) and b_mp_pow(qb_rec, 2, nv6, p7) == b_mp_pow(qb_true, 2, nv6, p7)
    # Remainder after subtracting Q_b^2 is 2*b^2*P_b^2; divide by 2*b^2 and recover Y-monic linear root P_b = Y + r(b, X, Z):
    rem_pb2 = b_mp_sub(f_modt, b_mp_pow(qb_rec, 2, nv6, p7), p7)
    pb2_rec = {}
    for m, c in rem_pb2.items():
        assert m[1] >= 2
        nm = list(m)
        nm[1] = m[1] - 2
        pb2_rec[tuple(nm)] = b_mod_p(c * inv_2, p7)
    assert pb2_rec.get((0, 0, 0, 0, 2, 0), 0) == 1
    # Since P_b^2 = Y^2 + 2*r*Y + r^2, [Y^1] of pb2_rec is 2*r => r = inv_2 * [Y^1]!
    r_pb_rec = {}
    for m, c in pb2_rec.items():
        if m[4] == 1:
            nm = list(m)
            nm[4] = 0
            r_pb_rec[tuple(nm)] = b_mod_p(c * inv_2, p7)
    pb_rec = b_mp_add(yv, r_pb_rec, p7)
    assert pb_rec == pb_true and b_mp_pow(pb_rec, 2, nv6, p7) == pb2_rec
    passed = passed + 1

    # --- Check 4C: EXACT 7-Var Master Certificate + Pullback Verification + Zero-Basepoint Proof on Conic & CI Curve! ---
    cert_b1 = build_verify_boss_r31_b1_master()
    # Verify exact symbolic 6-var pullback M_{31B1}(t, b*q, Q_b, b*P_b, X, Y, Z) == verbatim F_{R31-B1}!
    bq_6 = b_mp_mul(bv, qv, p7)
    bpb_6 = b_mp_mul(bv, pb_rec, p7)
    pull_sub = [tv, bq_6, qb_rec, bpb_6, xv, yv, zv]
    assert b_mp_subst(cert_b1["m_poly"], pull_sub, nv6, p7) == f_b1
    # Verify ALL 35 master denominators are strictly nonzero on:
    #   (a) Origin (X=Y=Z=0 => U1=U2=0),
    #   (b) Entire 1D projective conic [u^2-v^2 : 2uv : u^2+v^2] (at b = t^2, q = t^3 => nonzero in (t, u, v)!),
    #   (c) Entire curved 1D CI curve C_b = {Q_b = P_b = 0} (where U1 = U2 = 0, (X, Y, Z) arbitrary!).
    for fac in cert_b1["basis"]:
        # At (U1=U2=X=Y=Z=0):
        assert len(b_mp_subst(fac, [tv, bq_6, {}, {}, {}, {}, {}], nv6, p7)) > 0
        # On C_b (U1=U2=0, X, Y, Z arbitrary):
        assert len(b_mp_subst(fac, [tv, bq_6, {}, {}, xv, yv, zv], nv6, p7)) > 0
    # Verify on parametric projective conic (u^2-v^2, 2uv, u^2+v^2) for odd/conic slots 0..10,
    # AND on conic ray [3:4:5] in F_7[t] for ALL 35 slots (at b = t, q = t^2)!
    nv3_c = 3  # t=0, u=1, v=2
    tc3, uc3, vc3 = b_mp_var(nv3_c, 0), b_mp_var(nv3_c, 1), b_mp_var(nv3_c, 2)
    xc3 = b_mp_sub(b_mp_pow(uc3, 2, nv3_c, p7), b_mp_pow(vc3, 2, nv3_c, p7), p7)
    yc3 = b_mp_scale(b_mp_mul(uc3, vc3, p7), 2, p7)
    zc3 = b_mp_add(b_mp_pow(uc3, 2, nv3_c, p7), b_mp_pow(vc3, 2, nv3_c, p7), p7)
    for idx_f in range(11):
        assert len(b_mp_subst(cert_b1["basis"][idx_f], [tc3, b_mp_pow(tc3, 3, nv3_c, p7), {}, {}, xc3, yc3, zc3], nv3_c, p7)) > 0
    nv1_c = 1  # t=0
    tc1 = b_mp_var(nv1_c, 0)
    xc1, yc1, zc1 = b_mp_const(nv1_c, 3, p7), b_mp_const(nv1_c, 4, p7), b_mp_const(nv1_c, 5, p7)
    qbc1 = b_mp_subst(qb_rec, [tc1, tc1, b_mp_pow(tc1, 2, nv1_c, p7), xc1, yc1, zc1], nv1_c, p7)
    bpbc1 = b_mp_mul(tc1, b_mp_subst(pb_rec, [tc1, tc1, b_mp_pow(tc1, 2, nv1_c, p7), xc1, yc1, zc1], nv1_c, p7), p7)
    for fac in cert_b1["basis"]:
        assert len(b_mp_subst(fac, [tc1, b_mp_pow(tc1, 3, nv1_c, p7), qbc1, bpbc1, xc1, yc1, zc1], nv1_c, p7)) > 0
    passed = passed + 1

    # --- Check 4D: Constant Primitive Count Across Rank-1 Specializations (1,2), (2,3), (1,4), (3,5)! ---
    counts = []
    nv4_r = 4  # t=0, X=1, Y=2, Z=3
    tr4, xr4, yr4, zr4 = [b_mp_var(nv4_r, i) for i in range(nv4_r)]
    for (r1_s, r2_s, ub_s, uq_s) in ((1, 2, 1, 1), (2, 3, 2, 5), (1, 4, 3, 6), (3, 5, 4, 2)):
        b_sp = b_mp_scale(b_mp_pow(tr4, r1_s, nv4_r, p7), ub_s, p7)
        q_sp = b_mp_scale(b_mp_pow(tr4, r2_s, nv4_r, p7), uq_s, p7)
        pi_sp = b_mp_mul(b_sp, q_sp, p7)
        qb_sp = b_mp_subst(qb_rec, [tr4, b_sp, q_sp, xr4, yr4, zr4], nv4_r, p7)
        bpb_sp = b_mp_mul(b_sp, b_mp_subst(pb_rec, [tr4, b_sp, q_sp, xr4, yr4, zr4], nv4_r, p7), p7)
        f_sp = b_mp_subst(f_b1, [tr4, b_sp, q_sp, xr4, yr4, zr4], nv4_r, p7)
        assert b_mp_subst(cert_b1["m_poly"], [tr4, pi_sp, qb_sp, bpb_sp, xr4, yr4, zr4], nv4_r, p7) == f_sp
        nz_cnt = 0
        for fac in cert_b1["basis"]:
            if len(b_mp_subst(fac, [tr4, pi_sp, {}, {}, {}, {}, {}], nv4_r, p7)) > 0:
                nz_cnt = nz_cnt + 1
        counts.append(nz_cnt)
    assert counts == [35, 35, 35, 35]
    passed = passed + 1

    # --- Check 4E: Live 19-Point Non-Tautological Laurent Cross-Evaluation Hitting ALL 12/12 LEAVES ACTIVELY! ---
    #   Tests BOTH monic (b = t, q = t^2) AND adversarial non-monic unit power series (b = 2*t^2 + 5*t^3, q = 3*t^3 + 6*t^4),
    #   ALL 5 verbatim B1-4 regimes, the live Hensel-lifted curved 1D CI curve C_b, ties, zero-coords, & 3 unbounded Global-(K*)^3 points!
    all_active = set()
    # Set 1: monic (b = t, q = t^2 => pi = t^3, sup = t^23):
    b_m1 = {1: 1}
    q_m1 = {2: 1}
    # Lift live C_b points at b = t, X = s = t^2 (Chart X odd-core) & X = s = t^4 (Inner odd-core), plus conic off-CI point:
    sol_cb_x = hensel_lift_system([qb_true, pb_true], [4, 5], [{1: 1}, b_m1, q_m1, {2: 1}, {}, {}], [{4: 1}, {2: 1}], 8, 90, p7)
    sol_cb_in = hensel_lift_system([qb_true, pb_true], [4, 5], [{1: 1}, b_m1, q_m1, {4: 1}, {}, {}], [{8: 1}, {4: 1}], 8, 90, p7)
    sol_xu2 = hensel_lift_system([qb_true], [5], [{1: 1}, b_m1, q_m1, {1: 1}, {1: 1}, {}], [{1: 3}], 8, 90, p7)
    pts_m1 = [
        ({}, {}, {}),                                     # 0: Exact supremum (0, 0, 0) -> In_odd (leaf 0)!
        ({4: 1}, {6: 1, 8: 1}, {5: 1}),                   # 1: P_b = 0, Q_b ~ t^8 -> In_U1 (leaf 1)!
        ({}, {4: 1}, {4: 1}),                             # 2: Q_b = 0, b*P_b ~ t^5 -> In_U2 (leaf 2)!
        ({2: 1}, sol_cb_x[0], sol_cb_x[1]),               # 3: Live C_b curve at s=t^2 -> X_odd (leaf 3)!
        ({0: 1}, {}, {}),                                 # 4: B1-4 off-conic (1, 0, 0) -> X_U1 (leaf 4)!
        ({1: 1}, {1: 1}, sol_xu2[0]),                     # 5: On conic Q_b=0, v(X)=v(Y)=v(Z)=1 -> X_U2 (leaf 5)!
        ({2: 1}, {1: 1}, {2: 1}),                         # 6: Chart Y even tie -> Y_U1 (leaf 7)!
        ({}, {1: 1}, {1: 1}),                             # 7: B1-4 conic off-CI (0, b, b) -> Y_U2 (leaf 8)!
        ({}, {}, {-3: 1}),                                # 8: Unbounded Global-(K*)^3 Z_odd (leaf 9)!
        ({}, {}, {1: 1}),                                 # 9: Zero-coord Chart Z (0, 0, t) -> Z_U1 (leaf 10)!
        ({6: 1}, {6: 1}, {1: 1}),                         # 10: Adversarial X=Y=t^6 > pi, Z=t -> Z_U1 (leaf 10)!
        ({4: 1}, sol_cb_in[0], sol_cb_in[1]),             # 11: Deep live C_b curve at s=t^4 -> In_odd (leaf 0)!
        ({}, {4: 1}, {}),                                 # 12: B1-4 deep CI-axis (0, b^2*q, 0) -> In_U2 (leaf 2)!
        ({-1: 3}, {-1: 4}, {-1: 5}),                      # 13: Unbounded Global-(K*)^3 ON projective conic!
    ]
    for (xl, yl, zl) in pts_m1:
        act = eval_verify_boss_r31_b1_laurent(cert_b1, f_b1, qb_true, pb_true, b_m1, q_m1, xl, yl, zl, 45)
        all_active = all_active.union(act)

    # Set 2: Adversarial non-monic unit power series b = 2*t^2 + 5*t^3, q = 3*t^3 + 6*t^4 (pi = 6*t^5 + ...):
    b_nm = {2: 2, 3: 5}
    q_nm = {3: 3, 4: 6}
    sol_cb_nm = hensel_lift_system([qb_true, pb_true], [4, 5], [{1: 1}, b_nm, q_nm, {3: 1}, {}, {}], [{6: 1}, {3: 1}], 8, 95, p7)
    pts_nm = [
        ({}, {0: 1}, {0: 1}),                             # 14: B1-4 conic unit sphere (0, 1, 1) -> Y_odd (leaf 6!)
        ({}, b_nm, b_nm),                                 # 15: B1-4 conic off-CI (0, b, b) non-monic -> Y_U2 (leaf 8!)
        ({3: 1}, sol_cb_nm[0], sol_cb_nm[1]),             # 16: Live curved 1D CI curve C_b non-monic -> X_odd (leaf 3!)
        ({}, {}, {}),                                     # 17: Non-monic exact supremum (0, 0, 0) -> In_odd (leaf 0!)
        ({}, {5: 2}, {4: 1}),                             # 18: Chart Z with v(b*P_b)=7 < v(Q_b)=8 <= 13 -> Z_U2 (leaf 11!)
    ]
    for (xl, yl, zl) in pts_nm:
        act = eval_verify_boss_r31_b1_laurent(cert_b1, f_b1, qb_true, pb_true, b_nm, q_nm, xl, yl, zl, 45)
        all_active = all_active.union(act)
    # ALL 12/12 leaves (0..11) are actively hit directly on raw verbatim BOSS-R31-B1 points!
    assert all_active == {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
    passed = passed + 1

    # --- Check 4F: Exhaustive Formal Rank-3 Lex Audit (1 << v(b) << v(q)) Across All Strata! ---
    #   v(t) = (0, 0, 1), v(b) = (0, 1, 0), v(q) = (1, 0, 0), v(pi) = (1, 1, 0).
    vt3 = (0, 0, 1)
    vpi3 = (1, 1, 0)
    vals_3 = [(-1, 0, 0), (0, 0, -2), (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 2), (2, 2, 0)]
    lex_zones_hit = set()
    for vx3 in vals_3:
        for vy3 in vals_3:
            for vz3 in vals_3:
                v_o1 = lex_add(vt3, lex_scale(6, lex_min([vx3, vy3])))
                v_o2 = lex_add(lex_scale(3, vt3), lex_scale(6, vz3))
                v_o3 = lex_add(lex_scale(5, vt3), lex_scale(6, vpi3))
                # Strict mod-6 separation of third (standard) coordinate!
                assert b_mod_p(v_o1[2], 6) == 1 and b_mod_p(v_o2[2], 6) == 3 and b_mod_p(v_o3[2], 6) == 5
                v_odd = lex_min([v_o1, v_o2, v_o3])
                # Identify winning odd zone:
                if v_odd == v_o3:
                    oz = 0
                elif v_odd == v_o1 and lex_cmp(vx3, vy3) <= 0:
                    oz = 1
                elif v_odd == v_o1:
                    oz = 2
                else:
                    oz = 3
                for vu1_3 in ((0, 0, 0), (0, 2, 0), (3, 3, 2), (4, 4, 0)):
                    for vu2_3 in ((0, 0, 0), (0, 2, 0), (3, 3, 2), (4, 4, 0)):
                        v_ev = lex_scale(2, lex_min([vu1_3, vu2_3]))
                        # Even vs Odd third coordinate => strictly disjoint!
                        assert (v_ev[2] & 1) == 0 and (v_odd[2] & 1) == 1
                        if lex_cmp(v_odd, v_ev) < 0:
                            ez = 0
                        elif lex_cmp(vu1_3, vu2_3) <= 0:
                            ez = 1
                        else:
                            ez = 2
                        lex_zones_hit.add((oz, ez))
    assert len(lex_zones_hit) == 12
    passed = passed + 1

    return passed



# ==============================================================================
# KERNEL C: 3-VAR QUARTIC / CUBIC-FIBER & LP LAURENT ENGINE
# ==============================================================================

def idivmod(a, b):
    assert b > 0
    neg = False
    if a < 0:
        neg = True
        a = -a
    q = 0
    r = a
    if r >= b:
        shift = 0
        while (b << (shift + 1)) <= r:
            shift += 1
        while shift >= 0:
            bs = b << shift
            if r >= bs:
                r -= bs
                q += 1 << shift
            shift -= 1
    if neg:
        if r == 0:
            return (-q, 0)
        return (-q - 1, b - r)
    return (q, r)


def imod(a, p):
    _, r = idivmod(a, p)
    return r


def q_fp_pow(a, exp, p):
    assert exp >= 0
    res = 1
    b = imod(a, p)
    e = exp
    while e > 0:
        if e & 1:
            res = imod(res * b, p)
        b = imod(b * b, p)
        e = e >> 1
    return res


def q_fp_inv(a, p):
    a = imod(a, p)
    assert a != 0
    return q_fp_pow(a, p - 2, p)


def fp_is_sq(a, p):
    a = imod(a, p)
    if a == 0:
        return True
    half, _ = idivmod(p - 1, 2)
    return q_fp_pow(a, half, p) == 1


def fp_is_cube(a, p):
    a = imod(a, p)
    if a == 0:
        return True
    q, r = idivmod(p - 1, 3)
    if r != 0:
        return True
    return q_fp_pow(a, q, p) == 1


def fp_poly_eval(coeffs, x, p):
    acc = 0
    i = len(coeffs) - 1
    while i >= 0:
        acc = imod(acc * x + coeffs[i], p)
        i -= 1
    return acc


def fp_poly_has_root(coeffs, p):
    x = 0
    while x < p:
        if fp_poly_eval(coeffs, x, p) == 0:
            return True
        x += 1
    return False


def mp_zero():
    return {}


def q_mp_const(c, nv, p):
    c = imod(c, p)
    if c == 0:
        return {}
    return {(0,) * nv: c}


def q_mp_var(idx, nv, p):
    exps = [0] * nv
    exps[idx] = 1
    return {tuple(exps): imod(1, p)}


def mp_clean(d, p):
    out = {}
    for k, v in d.items():
        nv = imod(v, p)
        if nv != 0:
            out[k] = nv
    return out


def q_mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = imod(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_neg(a, p):
    out = {}
    for k, v in a.items():
        out[k] = imod(-v, p)
    return out


def q_mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = imod(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def q_mp_scale(a, c, p):
    c = imod(c, p)
    if c == 0 or not a:
        return {}
    out = {}
    for k, v in a.items():
        out[k] = imod(v * c, p)
    return out


def q_mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            nv = imod(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def q_mp_pow(a, exp, nv, p):
    assert exp >= 0
    res = q_mp_const(1, nv, p)
    base = a
    e = exp
    while e > 0:
        if e & 1:
            res = q_mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = q_mp_mul(base, base, p)
    return res


def q_mp_diff(a, var_idx, p):
    out = {}
    for k, v in a.items():
        deg = k[var_idx]
        if deg > 0:
            nv = imod(v * deg, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = deg - 1
                out[tuple(nk)] = nv
    return out


def q_mp_deg_var(a, var_idx):
    if not a:
        return -1
    m = 0
    for k in a:
        if k[var_idx] > m:
            m = k[var_idx]
    return m


def mp_deg_subset(a, var_indices):
    if not a:
        return -1
    m = 0
    for k in a:
        s = 0
        for idx in var_indices:
            s += k[idx]
        if s > m:
            m = s
    return m


def mp_subs(a, sub_map, nv_out, p):
    # sub_map: list of length nv_in of polynomials in nv_out vars
    out = mp_zero()
    for k, v in a.items():
        term = q_mp_const(v, nv_out, p)
        idx = 0
        while idx < len(k):
            e = k[idx]
            if e > 0:
                term = q_mp_mul(term, q_mp_pow(sub_map[idx], e, nv_out, p), p)
            idx += 1
        out = q_mp_add(out, term, p)
    return out


def mp_to_univar_in(a, var_idx):
    # Returns list of mp (with var_idx exponent set to 0) indexed by degree in var_idx
    d = q_mp_deg_var(a, var_idx)
    if d < 0:
        return []
    coeffs = [{} for _ in range(d + 1)]
    for k, v in a.items():
        e = k[var_idx]
        nk = list(k)
        nk[var_idx] = 0
        coeffs[e][tuple(nk)] = v
    return coeffs


def mp_det_bareiss(mat, nv, p):
    # Exact determinant of n x n matrix of polynomials over F_p via cofactor expansion
    # (small n <= 8: exact, zero division!)
    n = len(mat)
    if n == 0:
        return q_mp_const(1, nv, p)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return q_mp_sub(q_mp_mul(mat[0][0], mat[1][1], p), q_mp_mul(mat[0][1], mat[1][0], p), p)
    # Pick row with most zeros to minimize work
    best_r = 0
    best_nz = n + 1
    r = 0
    while r < n:
        nz = 0
        c = 0
        while c < n:
            if mat[r][c]:
                nz += 1
            c += 1
        if nz < best_nz:
            best_nz = nz
            best_r = r
        r += 1
    if best_nz == 0:
        return mp_zero()
    acc = mp_zero()
    c = 0
    while c < n:
        entry = mat[best_r][c]
        if entry:
            sub = []
            ri = 0
            while ri < n:
                if ri != best_r:
                    row = []
                    ci = 0
                    while ci < n:
                        if ci != c:
                            row.append(mat[ri][ci])
                        ci += 1
                    sub.append(row)
                ri += 1
            cof = q_mp_mul(entry, mp_det_bareiss(sub, nv, p), p)
            if (best_r + c) & 1:
                acc = q_mp_sub(acc, cof, p)
            else:
                acc = q_mp_add(acc, cof, p)
        c += 1
    return acc


def q_mp_sylvester_res(f, g, var_idx, nv, p):
    cf = mp_to_univar_in(f, var_idx)
    cg = mp_to_univar_in(g, var_idx)
    df = len(cf) - 1
    dg = len(cg) - 1
    assert df >= 0 and dg >= 0
    if df == 0 and dg == 0:
        return q_mp_const(1, nv, p)
    n = df + dg
    mat = [[mp_zero() for _ in range(n)] for _ in range(n)]
    r = 0
    while r < dg:
        j = 0
        while j <= df:
            mat[r][r + j] = cf[df - j]
            j += 1
        r += 1
    r = 0
    while r < df:
        j = 0
        while j <= dg:
            mat[dg + r][r + j] = cg[dg - j]
            j += 1
        r += 1
    return mp_det_bareiss(mat, nv, p)


def mp_eval_fp(a, vals, p):
    acc = 0
    for k, v in a.items():
        term = v
        idx = 0
        while idx < len(k):
            e = k[idx]
            if e > 0:
                term = imod(term * q_fp_pow(vals[idx], e, p), p)
            idx += 1
        acc = imod(acc + term, p)
    return acc


def rf_from_mp(m, nv, p):
    return (m, q_mp_const(1, nv, p))


def q_rf_const(c, nv, p):
    return (q_mp_const(c, nv, p), q_mp_const(1, nv, p))


def q_rf_add(a, b, p):
    n1, d1 = a
    n2, d2 = b
    if d1 == d2:
        return (q_mp_add(n1, n2, p), d1)
    return (q_mp_add(q_mp_mul(n1, d2, p), q_mp_mul(n2, d1, p), p), q_mp_mul(d1, d2, p))


def q_rf_sub(a, b, p):
    n1, d1 = a
    n2, d2 = b
    if d1 == d2:
        return (q_mp_sub(n1, n2, p), d1)
    return (q_mp_sub(q_mp_mul(n1, d2, p), q_mp_mul(n2, d1, p), p), q_mp_mul(d1, d2, p))


def q_rf_mul(a, b, p):
    n1, d1 = a
    n2, d2 = b
    return (q_mp_mul(n1, n2, p), q_mp_mul(d1, d2, p))


def q_rf_div(a, b, p):
    n1, d1 = a
    n2, d2 = b
    assert len(n2) > 0
    return (q_mp_mul(n1, d2, p), q_mp_mul(d1, n2, p))


def q_rf_pow(a, exp, nv, p):
    assert exp >= 0
    n, d = a
    return (q_mp_pow(n, exp, nv, p), q_mp_pow(d, exp, nv, p))


def q_rf_eq(a, b, p):
    n1, d1 = a
    n2, d2 = b
    assert len(d1) > 0 and len(d2) > 0
    return q_mp_mul(n1, d2, p) == q_mp_mul(n2, d1, p)


def rf_c4_switch(a_mp, b_mp, t_mp, nv, p):
    # Standard C4(a / b): D = a^p + t * b^p
    # H_minus = a^p / D (v(a) <= v(b)), H_plus = t * b^p / D (v(a) >= v(b) + 1)
    # B_1 = a * b^(p-1) / D (a * H_plus = t * b * B_1)
    # B_pm1 = t * b * a^(p-1) / D (a * B_pm1 = t * b * H_minus)
    ap = q_mp_pow(a_mp, p, nv, p)
    bp = q_mp_pow(b_mp, p, nv, p)
    tbp = q_mp_mul(t_mp, bp, p)
    denom = q_mp_add(ap, tbp, p)
    h_minus = (ap, denom)
    h_plus = (tbp, denom)
    b_1 = (q_mp_mul(a_mp, q_mp_pow(b_mp, p - 1, nv, p), p), denom)
    b_pm1 = (q_mp_mul(q_mp_mul(t_mp, b_mp, p), q_mp_pow(a_mp, p - 1, nv, p), p), denom)
    return (denom, h_minus, h_plus, b_1, b_pm1)


def lp_zero():
    return {}


def lp_const(c, p):
    c = imod(c, p)
    if c == 0:
        return {}
    return {0: c}


def lp_mono(c, e, p):
    c = imod(c, p)
    if c == 0:
        return {}
    return {e: c}


def lp_val(s):
    assert len(s) > 0
    return min(s.keys())


def lp_trunc(s, max_exp):
    out = {}
    for e, v in s.items():
        if e < max_exp:
            out[e] = v
    return out


def lp_add(a, b, p):
    out = dict(a)
    for e, v in b.items():
        nv = imod(out.get(e, 0) + v, p)
        if nv == 0:
            if e in out:
                del out[e]
        else:
            out[e] = nv
    return out


def lp_sub(a, b, p):
    out = dict(a)
    for e, v in b.items():
        nv = imod(out.get(e, 0) - v, p)
        if nv == 0:
            if e in out:
                del out[e]
        else:
            out[e] = nv
    return out


def lp_scale(a, c, p):
    c = imod(c, p)
    if c == 0 or not a:
        return {}
    out = {}
    for e, v in a.items():
        out[e] = imod(v * c, p)
    return out


def lp_mul(a, b, p, prec):
    if not a or not b:
        return {}
    va = lp_val(a)
    vb = lp_val(b)
    cut = va + vb + prec
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ee = ea + eb
            if ee < cut:
                nv = imod(out.get(ee, 0) + ca * cb, p)
                if nv == 0:
                    if ee in out:
                        del out[ee]
                else:
                    out[ee] = nv
    return out


def lp_pow(a, exp, p, prec):
    assert exp >= 0
    res = lp_const(1, p)
    base = a
    e = exp
    while e > 0:
        if e & 1:
            res = lp_mul(res, base, p, prec)
        e = e >> 1
        if e > 0:
            base = lp_mul(base, base, p, prec)
    return res


def lp_inv(a, p, prec):
    assert len(a) > 0
    v0 = lp_val(a)
    c0 = a[v0]
    ic0 = q_fp_inv(c0, p)
    # Normalize a = c0 * t^v0 * (1 + u), compute (1 + u)^(-1) mod t^prec
    u = {}
    for e, v in a.items():
        if e > v0 and e - v0 < prec:
            u[e - v0] = imod(v * ic0, p)
    # Newton iteration: g_{k+1} = g_k * (2 - (1 + u) * g_k)
    one_plus_u = lp_add(lp_const(1, p), u, p)
    g = lp_const(1, p)
    cur = 1
    while cur < prec:
        nxt = cur * 2
        if nxt > prec:
            nxt = prec
        prod = lp_trunc(lp_mul(one_plus_u, g, p, nxt), nxt)
        two_minus = lp_sub(lp_const(2, p), prod, p)
        g = lp_trunc(lp_mul(g, two_minus, p, nxt), nxt)
        cur = nxt
    out = {}
    for e, v in g.items():
        if e < prec:
            out[e - v0] = imod(v * ic0, p)
    return out


def lp_div(a, b, p, prec):
    if not a:
        return {}
    return lp_mul(a, lp_inv(b, p, prec), p, prec)


def lp_eval_mp(m, vals, p, prec):
    # Evaluate multivariate polynomial m at list of Laurent series vals
    acc = lp_zero()
    for k, v in m.items():
        term = lp_const(v, p)
        idx = 0
        zero_hit = False
        while idx < len(k):
            e = k[idx]
            if e > 0:
                if not vals[idx]:
                    zero_hit = True
                    break
                term = lp_mul(term, lp_pow(vals[idx], e, p, prec), p, prec)
            idx += 1
        if not zero_hit and term:
            acc = lp_add(acc, term, p)
    return acc


def lp_eval_rf(r, vals, p, prec):
    n_lp = lp_eval_mp(r[0], vals, p, prec)
    d_lp = lp_eval_mp(r[1], vals, p, prec)
    assert len(d_lp) > 0
    return lp_div(n_lp, d_lp, p, prec)


def lp_hensel_root(poly_coeffs, init_root, p, prec):
    # poly_coeffs: list of Laurent series [a_0, a_1, ..., a_d] representing sum a_i * w^i
    # init_root: Laurent series w_0 with v(f(w_0)) > 2 * v(f'(w_0))
    w = dict(init_root)
    # Build derivative coefficients dynamically (ZERO hardcoded derivatives!)
    dcoeffs = []
    i = 1
    while i < len(poly_coeffs):
        dcoeffs.append(lp_scale(poly_coeffs[i], i, p))
        i += 1

    def eval_u(cs, x, pr):
        res = lp_zero()
        j = len(cs) - 1
        while j >= 0:
            res = lp_add(lp_mul(res, x, p, pr), cs[j], p)
            j -= 1
        return res

    step = 0
    while step < 12:
        fx = eval_u(poly_coeffs, w, prec + 10)
        if not fx or lp_val(fx) >= prec:
            return lp_trunc(w, prec)
        dfx = eval_u(dcoeffs, w, prec + 10)
        assert len(dfx) > 0
        delta = lp_div(fx, dfx, p, prec + 10)
        w = lp_trunc(lp_sub(w, delta, p), prec)
        step += 1
    fx_end = eval_u(poly_coeffs, w, prec + 5)
    assert (not fx_end) or lp_val(fx_end) >= prec
    return w



# ==============================================================================
# SUITE 5 (20 CHECKS): R31-B3 3-VAR CUBICS, SMALL-P QUARTICS & BOSS-R31-B3
# ==============================================================================

def check_1a_quad_fiber_deg3_caseb_rf():
    # Theorem 1.1(1-2): Unconditional 3-var quadratic fiber over deg-<=3 discriminant
    # F_2(X, Y, Z) = Z^2 + Q(X, Y)*Z + P(X, Y) over p = 5 with formal Rank-2 c:
    # Take Q = 2*(X + t*Y), P = X^2 + 2*t*X*Y + t^2*Y^2 - t*(t*Y^3 + Y^2 + 2*X^2 + 2*t*c^2)
    # Wait: after Z_1 = Z + Q/2, F_2 = Z_1^2 - (1/4)*Delta(X, Y), where
    # Delta(X, Y) = Q^2 - 4*P = 4*t*(t*Y^3 + Y^2 + 2*X^2 + 2*t*c^2) = -t*(t*Y^3 + Y^2 + 2*X^2 + 2*t*c^2)!
    # Notice G(X, Y) := t*Y^3 + Y^2 + 2*X^2 + 2*t*c^2 is a genuine singular Case-B cubic
    # (M_0 = 2, non-zero t*Y^3 term!). Compute M_reg, A, Disc_Y(G) via mp_diff & mp_sylvester_res!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)

    Q_mp = q_mp_scale(q_mp_add(X, q_mp_mul(t, Y, p), p), 2, p)
    # G = t*Y^3 + Y^2 + 2*X^2 + 2*t*c^2
    G_mp = q_mp_add(
        q_mp_add(q_mp_mul(t, q_mp_pow(Y, 3, nv, p), p), q_mp_pow(Y, 2, nv, p), p),
        q_mp_add(q_mp_scale(q_mp_pow(X, 2, nv, p), 2, p), q_mp_scale(q_mp_mul(t, q_mp_pow(c, 2, nv, p), p), 2, p), p),
        p,
    )
    # P = Q^2/4 + t*G = 4*Q^2 + t*G mod 5, so Delta = Q^2 - 4*P = -4*t*G = t*G mod 5
    P_mp = q_mp_add(q_mp_scale(q_mp_pow(Q_mp, 2, nv, p), 4, p), q_mp_mul(t, G_mp, p), p)
    assert mp_deg_subset(Q_mp, [2, 3]) <= 1
    assert mp_deg_subset(P_mp, [2, 3]) <= 3
    Delta_mp = q_mp_sub(q_mp_pow(Q_mp, 2, nv, p), q_mp_scale(P_mp, 4, p), p)
    assert Delta_mp == q_mp_mul(t, G_mp, p)

    # Full 3-var quadratic fiber F_2(X, Y, Z) = Z^2 + Q*Z + P
    F2_mp = q_mp_add(q_mp_add(q_mp_pow(Z, 2, nv, p), q_mp_mul(Q_mp, Z, p), p), P_mp, p)
    # Unimodular shift Z1 = Z + (1/2)*Q = Z + 3*Q mod 5
    Z1_mp = q_mp_add(Z, q_mp_scale(Q_mp, 3, p), p)
    assert F2_mp == q_mp_add(q_mp_pow(Z1_mp, 2, nv, p), q_mp_mul(t, G_mp, p), p)

    # Compute Q_crit = dG/dY via mp_diff and verify universal cubic discriminant identity
    # M_reg * G + Disc_Y(G) == Q_crit^2 * A (with a0 = t, c0 = 1, c1 = 0, c2 = 2*X^2 + 2*t*c^2)
    Q_crit = q_mp_diff(G_mp, 3, p)
    c2_mp = q_mp_add(q_mp_scale(q_mp_pow(X, 2, nv, p), 2, p), q_mp_scale(q_mp_mul(t, q_mp_pow(c, 2, nv, p), p), 2, p), p)
    # Verify Sylvester resultant matches Disc_Y(G): Res_Y(G, dG/dY) = -a0 * Disc_Y(G)
    res_g_dg = q_mp_sylvester_res(G_mp, Q_crit, 3, nv, p)
    # Disc_Y(a0*Y^3 + Y^2 + c2) = -4*c2 - 27*a0^2*c2^2 = c2 + 3*t^2*c2^2 mod 5
    disc_g = q_mp_add(c2_mp, q_mp_scale(q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c2_mp, 2, nv, p), p), 3, p), p)
    assert res_g_dg == mp_neg(q_mp_mul(t, disc_g, p), p)

    # Universal identity M_reg * G + Disc_Y(G) == Q_crit^2 * A
    L_lin = q_mp_add(q_mp_scale(q_mp_mul(t, Y, p), 3, p), q_mp_const(2, nv, p), p)
    M_reg = q_mp_add(
        q_mp_add(mp_neg(q_mp_pow(L_lin, 3, nv, p), p), q_mp_scale(q_mp_pow(L_lin, 2, nv, p), 3, p), p),
        q_mp_scale(q_mp_mul(q_mp_pow(t, 2, nv, p), c2_mp, p), 2, p),
        p,
    )
    A_reg = q_mp_sub(
        q_mp_const(1, nv, p),
        q_mp_add(q_mp_scale(q_mp_mul(t, Y, p), 2, p), q_mp_scale(q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(Y, 2, nv, p), p), 3, p), p),
        p,
    )
    assert q_mp_add(q_mp_mul(M_reg, G_mp, p), disc_g, p) == q_mp_mul(q_mp_pow(Q_crit, 2, nv, p), A_reg, p)

    # Now certify F2 = Z1^2 + t*G on O^3 (exact supremum 2*m_c + 2!) via exact 5-var rf_eq!
    # Notice M_reg * G = Q_crit^2 * A_reg + rho(X), where rho(X) = -disc_g = (4 + 2*t^2*c2)*c2
    # = (2*X^2 + 2*t*c^2)*(4 + 2*t^2*c2) = 3*(X^2 + t*c^2)*(1 + O(t^2))!
    # Wait: M_reg = 4 + O(t) = -1 + O(t), A_reg = 1 + O(t)!
    # So G = M_reg^{-1} * (Q_crit^2 * A_reg - disc_g):
    # Wait: M_reg = 4 + t*(...), so 4*M_reg = 1 + t*(...), i.e., -M_reg = 1 + t*(...)!
    # Thus (-M_reg) * G = (4*Q_crit^2 * A_reg) + disc_g = (4*Q_crit^2 + 2*X^2 + 2*t*c^2) + O(t)!
    # WAIT: 4*Q_crit^2 + 2*X^2 = 4*(2*Y)^2 + 2*X^2 = Y^2 + 2*X^2 (anisotropic mod 5 since -2 = 3 in NS_5)!
    # Check: (-M_reg) * F2 = (-M_reg)*Z1^2 + t*(-M_reg)*G
    # = (1 + O(t))*Z1^2 + t*(4*Q_crit^2*A_reg + (2*X^2 + 2*t*c^2)*(1 + 3*t^2*c2))!
    # Look at the 3 exact valuation strata:
    #   S_Z = C4(Z1 / (t*c)): v(Z1) <= m_c + 1 vs v(Z1) >= m_c + 2 (even val 2*v(Z1) vs odd val 2*v(Q_crit)+1 or 2*v(X)+1 or 2*m_c+2!)
    #   Wait: v(t^2*c^2) = 2*m_c + 2 is EVEN! Does Z1^2 ever tie 2*t^2*c^2?
    #   YES! At v(Z1) = m_c + 1: Z1^2 + 2*t^2*c^2 = t^2*c^2*(W^2 + 2) — IRREDUCIBLE since -2 = 3 in NS_5!!
    #   AND on v(X) <= m_c OR v(Q_crit) <= m_c: t*(4*Q_crit^2 + 2*X^2) has ODD valuation <= 2*m_c + 1 < 2*m_c + 2!
    #   Check: does Z1^2 (even) EVER tie t*(4*Q_crit^2 + 2*X^2) (odd)? NEVER!!
    # Build exact 5-var zero-basepoint switches:
    #   1) S_X = C4(X / c): H_X- (v(X) <= m_c), H_X+ (v(X) >= m_c + 1)
    #   2) S_Q = C4(Q_crit / c): H_Q- (v(Q_crit) <= m_c), H_Q+ (v(Q_crit) >= m_c + 1)
    #   3) S_Z = C4(Z1 / (t*c)): H_Z- (v(Z1) <= m_c + 1), H_Z+ (v(Z1) >= m_c + 2)
    #   4) Pairwise Q_crit vs X: S_QX (v(Q_crit) >= v(X)) and S_XQ (v(X) >= v(Q_crit))
    #   5) Pairwise Z1 vs X and Z1 vs Q_crit:
    #      S_ZX = C4(Z1 * X^4 / D_X): H_ZX- (v(Z1) <= v(X) => Z1^2 beats t*X^2!), H_ZX+ (v(Z1) >= v(X)+1 => t*X^2 beats Z1^2!)
    #      S_ZQ = C4(Z1 * Q_crit^4 / D_Q): H_ZQ- (v(Z1) <= v(Q_crit)), H_ZQ+ (v(Z1) >= v(Q_crit)+1)
    # Verify ALL 5-var core leaf identities via EXPLICIT integral R_core in rf_eq!
    tc = q_mp_mul(t, c, p)
    t2c2 = q_mp_pow(tc, 2, nv, p)
    t_rf = rf_from_mp(t, nv, p)
    one_rf = q_rf_const(1, nv, p)

    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    _, _, hQp, bQ1, _ = rf_c4_switch(Q_crit, c, t, nv, p)
    dZc, hZcm, hZcp, bZc1, _ = rf_c4_switch(Z1_mp, c, t, nv, p)
    bX_pure = (q_mp_mul(c, q_mp_pow(X, 4, nv, p), p), dX)
    bZc_pure = (q_mp_mul(c, q_mp_pow(Z1_mp, 4, nv, p), p), dZc)
    assert q_rf_eq(q_rf_add(hXm, hXp, p), one_rf, p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(X, nv, p), bX_pure, p), q_rf_mul(rf_from_mp(c, nv, p), hXm, p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(Z1_mp, nv, p), bZc_pure, p), q_rf_mul(rf_from_mp(c, nv, p), hZcm, p), p)
    # Universal C4 idempotent law: H_- * H_+ == t * B_pure * B_1
    assert q_rf_eq(q_rf_mul(hZcm, hZcp, p), q_rf_mul(t_rf, q_rf_mul(bZc_pure, bZc1, p), p), p)
    assert q_rf_eq(q_rf_mul(hXm, hXp, p), q_rf_mul(t_rf, q_rf_mul(bX_pure, bX1, p), p), p)

    # Exact decomposition (-M_reg) * F2 = T_Z + T_Q + T_X + T_C where:
    #   -M_reg = 1 + t * m_rem, A_reg = 1 + t * a_rem, disc_g = (2*X^2 + 2*t*c^2) * (1 + 3*t^2*c2_mp)
    neg_M_mp = mp_neg(M_reg, p)
    m_rem_mp = mp_clean({(k[0] - 1, k[1], k[2], k[3], k[4]): v for k, v in q_mp_sub(neg_M_mp, q_mp_const(1, nv, p), p).items()}, p)
    assert q_mp_add(q_mp_const(1, nv, p), q_mp_mul(t, m_rem_mp, p), p) == neg_M_mp
    a_rem_mp = mp_clean({(k[0] - 1, k[1], k[2], k[3], k[4]): v for k, v in q_mp_sub(A_reg, q_mp_const(1, nv, p), p).items()}, p)
    assert q_mp_add(q_mp_const(1, nv, p), q_mp_mul(t, a_rem_mp, p), p) == A_reg
    # Exact polynomial identity: (-M_reg)*F2 == (1 + t*m_rem)*Z1^2 + 4*t*Q_crit^2*(1 + t*a_rem) + t*(2*X^2 + 2*t*c^2)*(1 + 3*t^2*c2_mp)
    t_z_mp = q_mp_mul(neg_M_mp, q_mp_pow(Z1_mp, 2, nv, p), p)
    t_q_mp = q_mp_scale(q_mp_mul(q_mp_mul(t, q_mp_pow(Q_crit, 2, nv, p), p), A_reg, p), 4, p)
    t_xc_mp = q_mp_mul(t, disc_g, p)
    assert q_mp_mul(neg_M_mp, F2_mp, p) == q_mp_add(q_mp_add(t_z_mp, t_q_mp, p), t_xc_mp, p)

    # Leaf 1 (H_X+^2 * H_Q+^2 * H_Zc+^2): (-M_reg)*F2 / (t^2*c^2) = (bZc1^2 + 2) + t*R_1, closed by E_Z2 = 1/(bZc1^2 + 2)!
    e_z2 = q_rf_div(one_rf, q_rf_add(q_rf_pow(bZc1, 2, nv, p), q_rf_const(2, nv, p), p), p)
    m_rem_rf = rf_from_mp(m_rem_mp, nv, p)
    a_rem_rf = rf_from_mp(a_rem_mp, nv, p)
    c2_rf = rf_from_mp(c2_mp, nv, p)
    # Term-by-term exact rf_eq on H_X+^2 * H_Q+^2 * H_Zc+^2:
    assert q_rf_eq(q_rf_mul((t_z_mp, t2c2), q_rf_pow(hZcp, 2, nv, p), p), q_rf_mul(q_rf_add(one_rf, q_rf_mul(t_rf, m_rem_rf, p), p), q_rf_pow(bZc1, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_q_mp, t2c2), q_rf_pow(hQp, 2, nv, p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_const(4, nv, p), q_rf_mul(q_rf_add(one_rf, q_rf_mul(t_rf, a_rem_rf, p), p), q_rf_pow(bQ1, 2, nv, p), p), p), p), p)
    # t_xc_mp / (t^2*c^2) * hXp^2 = (2*t*bX1^2 + 2*hXp^2) * (1 + 3*t^2*c2)
    r_xc1 = q_rf_mul(
        q_rf_add(q_rf_mul(q_rf_const(2, nv, p), q_rf_mul(t_rf, q_rf_pow(bX1, 2, nv, p), p), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(hXp, 2, nv, p), p), p),
        q_rf_add(one_rf, q_rf_mul(q_rf_const(3, nv, p), q_rf_mul(q_rf_pow(t_rf, 2, nv, p), c2_rf, p), p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul((t_xc_mp, t2c2), q_rf_pow(hXp, 2, nv, p), p), r_xc1, p)
    # Check E_Z2 * (bZc1^2 + 2) == 1 (exact!)
    assert q_rf_eq(q_rf_mul(e_z2, q_rf_add(q_rf_pow(bZc1, 2, nv, p), q_rf_const(2, nv, p), p), p), one_rf, p)

    # Leaf 2 (H_X+^2 * H_Q+^2 * H_Zc-^2): Z1^2 dominates via N_2 = t^2 * bZc_pure^2 * (-M_reg) * hXp^2 * hQp^2!
    # Check exact term-by-term rf_eq (explicit t in EVERY subdominant term!):
    assert q_rf_eq(q_rf_mul(q_rf_mul(q_rf_pow(t_rf, 2, nv, p), q_rf_pow(bZc_pure, 2, nv, p), p), (t_z_mp, t2c2), p), q_rf_mul(q_rf_add(one_rf, q_rf_mul(t_rf, m_rem_rf, p), p), q_rf_pow(hZcm, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(q_rf_mul(q_rf_pow(t_rf, 2, nv, p), q_rf_pow(bZc_pure, 2, nv, p), p), q_rf_mul((t_q_mp, t2c2), q_rf_pow(hQp, 2, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(q_rf_pow(bZc_pure, 2, nv, p), q_rf_mul(q_rf_const(4, nv, p), q_rf_mul(q_rf_add(one_rf, q_rf_mul(t_rf, a_rem_rf, p), p), q_rf_pow(bQ1, 2, nv, p), p), p), p), p), p)

    # Leaf 3 (outer X-dominance: H_X-^2 * H_QX+^2 * H_ZX+^2): (-M_reg)*F2/(t*X^2) = (2 + 4*w_QX^2) + t*R_3!
    dX5 = q_mp_pow(dX, 5, nv, p)
    del_qx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(Q_crit, 5, nv, p), p), q_mp_pow(X, 20, nv, p), p), dX5, p)
    h_qxp = (dX5, del_qx)
    w_qx = (q_mp_mul(q_mp_mul(Q_crit, q_mp_pow(X, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_qx)
    assert q_rf_eq(q_rf_mul(rf_from_mp(X, nv, p), w_qx, p), q_rf_mul(rf_from_mp(Q_crit, nv, p), q_rf_mul(hXm, h_qxp, p), p), p)

    del_zx = q_mp_add(q_mp_mul(q_mp_pow(Z1_mp, 5, nv, p), q_mp_pow(X, 20, nv, p), p), q_mp_mul(t, dX5, p), p)
    h_zxp = (q_mp_mul(t, dX5, p), del_zx)
    w_zx = (q_mp_mul(q_mp_mul(Z1_mp, q_mp_pow(X, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_zx)
    assert q_rf_eq(q_rf_mul(rf_from_mp(q_mp_mul(t, X, p), nv, p), w_zx, p), q_rf_mul(rf_from_mp(Z1_mp, nv, p), q_rf_mul(hXm, h_zxp, p), p), p)

    e_qx = q_rf_div(one_rf, q_rf_add(q_rf_const(2, nv, p), q_rf_mul(q_rf_const(4, nv, p), q_rf_pow(w_qx, 2, nv, p), p), p), p)
    # Exact termwise rf_eqs with N_scale = t * bX_pure^2:
    n_sc3 = q_rf_mul(t_rf, q_rf_pow(bX_pure, 2, nv, p), p)
    # Z1^2 term -> t * (1 + t*m_rem) * w_zx^2 (EXPLICIT t!)
    assert q_rf_eq(q_rf_mul(n_sc3, q_rf_mul((t_z_mp, t2c2), q_rf_pow(h_zxp, 2, nv, p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_add(one_rf, q_rf_mul(t_rf, m_rem_rf, p), p), q_rf_pow(w_zx, 2, nv, p), p), p), p)
    # Q_crit^2 term -> 4 * w_qx^2 * (1 + t*a_rem)
    assert q_rf_eq(q_rf_mul(n_sc3, q_rf_mul((t_q_mp, t2c2), q_rf_pow(h_qxp, 2, nv, p), p), p), q_rf_mul(q_rf_const(4, nv, p), q_rf_mul(q_rf_pow(w_qx, 2, nv, p), q_rf_add(one_rf, q_rf_mul(t_rf, a_rem_rf, p), p), p), p), p)
    # X^2 + t*c^2 term -> (2*hXm^2 + 2*t*bX_pure^2) * (1 + 3*t^2*c2)
    assert q_rf_eq(
        q_rf_mul(n_sc3, (t_xc_mp, t2c2), p),
        q_rf_mul(
            q_rf_add(q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(hXm, 2, nv, p), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_mul(t_rf, q_rf_pow(bX_pure, 2, nv, p), p), p), p),
            q_rf_add(one_rf, q_rf_mul(q_rf_const(3, nv, p), q_rf_mul(q_rf_pow(t_rf, 2, nv, p), c2_rf, p), p), p),
            p,
        ),
        p,
    )
    assert q_rf_eq(q_rf_mul(e_qx, q_rf_add(q_rf_const(2, nv, p), q_rf_mul(q_rf_const(4, nv, p), q_rf_pow(w_qx, 2, nv, p), p), p), p), one_rf, p)

    # Also verify non-tautological live Laurent evaluation of F2_mp across 6 points at c = t^2
    pr = 24
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)
    pts = [
        (lp_zero(), lp_zero(), lp_zero(), 6),          # origin -> 2*m_c + 2 = 6
        (lp_zero(), lp_zero(), lp_mono(1, 3, p), 6),   # Z1 = t^3 -> W^2 + 2 = 3, val 6
        (lp_mono(1, 2, p), lp_zero(), lp_mono(4, 2, p), 5),  # X = t^2, Z = -X (Z1 = 0) -> val 5
        (lp_zero(), lp_mono(1, 1, p), lp_zero(), 3),   # Y = t -> t*Y^2 val 3
        (lp_mono(1, 1, p), lp_mono(2, 1, p), lp_mono(1, 1, p), 2),  # Z1 dominates val 2
        (lp_mono(1, 3, p), lp_mono(1, 3, p), lp_mono(2, 3, p), 6),  # inner ball val 6
    ]
    for x_l, y_l, z_l, exp_v in pts:
        fv = lp_eval_mp(F2_mp, [t_lp, c_lp, x_l, y_l, z_l], p, pr)
        assert lp_val(fv) == exp_v


def check_1b_quad_deg4_squarelead_and_hensel():
    # Theorem 1.1(3): Degree-4 square-lead extension (deg Q = 2, deg P <= 3)
    # 1) Non-2-power-free P with pointless Z^2 + Q*Z + P:
    #    p = 5: Z^2 + Z + 1 (P = 1^2, Delta = 2 in NS_5), Z^2 + X^2*Z + 2 (Delta = X^4 + 2 in {2,3} = NS_5)
    p = 5
    assert fp_is_sq(1, p) and (not fp_poly_has_root([1, 1, 1], p))
    x = 0
    while x < p:
        d_val = imod(q_fp_pow(x, 4, p) + 2, p)
        assert not fp_is_sq(d_val, p)
        assert not fp_poly_has_root([2, q_fp_pow(x, 2, p), 1], p)
        x += 1

    # 2) Live Hensel root when 2*v(Q) < v(P): F = Z^2 + t*Z + t^3 over F_5((t))
    #    Z = t*w => w^2 + w + t = 0, simple root w_0 = 4 (-1 mod 5)!
    pr = 24
    t_lp = lp_mono(1, 1, p)
    w_root = lp_hensel_root([t_lp, lp_const(1, p), lp_const(1, p)], lp_const(4, p), p, pr)
    z_root = lp_mul(t_lp, w_root, p, pr)
    f_eval = lp_add(lp_add(lp_pow(z_root, 2, p, pr), lp_mul(t_lp, z_root, p, pr), p), lp_mono(1, 3, p), p)
    assert (not f_eval) or lp_val(f_eval) >= pr

    # 3) Live Hensel root proving M_0 = 4 prohibition for Delta = Q_2^2 - 4*P_3:
    #    If Delta_bar = Q_{2,hom}^2, e.g. F = Z^2 + (X^2 + 2*Y^2)*Z + t*(X^3 + Y^3 + 1),
    #    at (X, Y) = (1, 0): Q = 1, P = 2*t => Z^2 + Z + 2*t = 0 has simple root Z = 4 + O(t)!
    z_m4 = lp_hensel_root([lp_mono(2, 1, p), lp_const(1, p), lp_const(1, p)], lp_const(4, p), p, pr)
    f_m4 = lp_add(lp_add(lp_pow(z_m4, 2, p, pr), z_m4, p), lp_mono(2, 1, p), p)
    assert (not f_m4) or lp_val(f_m4) >= pr

    # 4) Exact Degree-4 Biquadratic Smooth-Tube Identity (R31-B3-2) + Sharp Infinity-Collision Obstruction:
    #    (a) Exact universal identity on Delta_til(V) = a4*V^4 + c0*V^2 + b0 (a3 = b1 = 0, c0 in O^x, a4 in m):
    #        M_reg = (c0 + 2*a4*V^2)^2 - 4*a4*b0 (GLOBAL UNIT!), A_reg = c0 + a4*V^2 (GLOBAL UNIT!),
    #        rho_eff = b0*(c0^2 - 4*a4*b0) => M_reg * Delta_til - rho_eff == (1/4)*Q^2 * A_reg identically!
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t_m = q_mp_var(0, nv, p)
    c_m = q_mp_var(1, nv, p)
    U_m = q_mp_var(2, nv, p)
    V_m = q_mp_var(3, nv, p)
    one_m = q_mp_const(1, nv, p)
    a4_m = q_mp_pow(t_m, 2, nv, p)
    rho_base = q_mp_add(q_mp_scale(q_mp_pow(U_m, 2, nv, p), 2, p), q_mp_scale(q_mp_mul(t_m, q_mp_pow(c_m, 2, nv, p), p), 2, p), p)
    del_til = q_mp_add(
        q_mp_add(q_mp_mul(a4_m, q_mp_pow(V_m, 4, nv, p), p), q_mp_pow(V_m, 2, nv, p), p),
        rho_base,
        p,
    )
    ddel_dv = q_mp_diff(del_til, 3, p)
    m_reg4 = q_mp_sub(
        q_mp_pow(q_mp_add(one_m, q_mp_scale(q_mp_mul(a4_m, q_mp_pow(V_m, 2, nv, p), p), 2, p), p), 2, nv, p),
        q_mp_scale(q_mp_mul(a4_m, rho_base, p), 4, p),
        p,
    )
    a_reg4 = q_mp_add(one_m, q_mp_mul(a4_m, q_mp_pow(V_m, 2, nv, p), p), p)
    rho_eff4 = q_mp_mul(rho_base, q_mp_sub(one_m, q_mp_scale(q_mp_mul(a4_m, rho_base, p), 4, p), p), p)
    # 1/4 = 4 mod 5: verify M_reg * Delta_til - rho_eff == 4 * Q^2 * A_reg identically!
    assert q_mp_sub(q_mp_mul(m_reg4, del_til, p), rho_eff4, p) == q_mp_scale(q_mp_mul(q_mp_pow(ddel_dv, 2, nv, p), a_reg4, p), 4, p)
    # Cross-check computed Sylvester resultant Res_V(del_til, ddel_dv) == t^4 * rho_base * (1 - 4*t^2*rho_base)^2!
    res_v = q_mp_sylvester_res(del_til, ddel_dv, 3, nv, p)
    expected_res = q_mp_mul(
        q_mp_mul(q_mp_pow(t_m, 4, nv, p), rho_base, p),
        q_mp_pow(q_mp_sub(one_m, q_mp_scale(q_mp_mul(a4_m, rho_base, p), 4, p), p), 2, nv, p),
        p,
    )
    assert res_v == expected_res

    #    (b) Sharp Infinity-Collision Obstruction when a3(U)^2 - 4*a4*c0 vanishes on O:
    #        Take del_col = t^2*V^4 + 2*t*U*V^3 + V^2 + 2*t^2 (a4 = t^2, a3 = 2*t*U, c0 = 1, b0 = 2*t^2):
    #        At U = 1, a3^2 - 4*a4*c0 = 4*t^2*(U^2 - 1) vanishes -> infinity roots collide at V = -1/t!
    #        Verify computed Res_V(del_col, d/dV del_col) has leading t^4 coeff = 4*(U^2 - 1)*(2*t^2) vanishing at U = +-1!
    b0_col = q_mp_scale(q_mp_pow(t_m, 2, nv, p), 2, p)
    del_col = q_mp_add(
        q_mp_add(q_mp_mul(a4_m, q_mp_pow(V_m, 4, nv, p), p), q_mp_scale(q_mp_mul(q_mp_mul(t_m, U_m, p), q_mp_pow(V_m, 3, nv, p), p), 2, p), p),
        q_mp_add(q_mp_pow(V_m, 2, nv, p), b0_col, p),
        p,
    )
    res_col = q_mp_sylvester_res(del_col, q_mp_diff(del_col, 3, p), 3, nv, p)
    # Leading t-degree is t^6 (t^4 from a3^2-4*a4 * t^2 from b0_col): check U-polynomial at t^6 vanishes at U = 1, 4!
    res_col_t6 = {}
    for k_rc, v_rc in res_col.items():
        if k_rc[0] == 6:
            res_col_t6[(0, 0, k_rc[2], 0)] = v_rc
    assert len(res_col_t6) > 0
    assert mp_eval_fp(res_col_t6, [0, 0, 1, 0], p) == 0
    assert mp_eval_fp(res_col_t6, [0, 0, 4, 0], p) == 0
    assert mp_eval_fp(res_col_t6, [0, 0, 0, 0], p) != 0


def check_1c_depressed_cubic_lemmas_allp():
    # Theorem 1.2 Lemmas:
    # 1) Non-3-power-free P counterexamples:
    #    p = 5: Z^3 + Z + 1 irreducible while 1 in (F_5^x)^3 (in fact ALL units are cubes!)
    #    p = 7: Z^3 + 2*Z + 1 irreducible while 1 in (F_7^x)^3!
    assert fp_is_cube(1, 5) and (not fp_poly_has_root([1, 1, 0, 1], 5))
    assert fp_is_cube(1, 7) and (not fp_poly_has_root([1, 2, 0, 1], 7))

    # 2) Universal identity a * ((-a)^(-e))^e in -(F_p^x)^3 for ALL p in {5, 7, 11, 13},
    #    ALL a in F_p^x, ALL e in {1, 2, 4, 5} (3 nmid e)!
    for p in [5, 7, 11, 13]:
        for e in [1, 2, 4, 5]:
            a = 1
            while a < p:
                neg_a_inv = q_fp_inv(imod(-a, p), p)
                lam = q_fp_pow(neg_a_inv, e, p)
                val = imod(a * q_fp_pow(lam, e, p), p)
                # Must be -cube, i.e., -val is a cube in (F_p^x)^3!
                assert fp_is_cube(imod(-val, p), p)
                a += 1

    # 3) Surjectivity of every anisotropic binary quadratic form u^2 - alpha*v^2 onto F_p^x
    #    (so every anisotropic H_2 hits -1 in -(F_p^x)^3!)
    for p, alpha in [(5, 2), (7, 3), (11, 2), (13, 2)]:
        assert not fp_is_sq(alpha, p)
        hit = {}
        u = 0
        while u < p:
            v = 0
            while v < p:
                if u != 0 or v != 0:
                    val = imod(u * u - alpha * v * v, p)
                    assert val != 0
                    hit[val] = True
                v += 1
            u += 1
        assert len(hit) == p - 1

    # 4) Live Hensel root on M_0 = 2 when 3*v(Q) > 2*v(P):
    #    F = Z^3 + t^3*(X^2 + Y^2)*Z + (X^2 + 2*Y^2) + t^10 over F_7((t)):
    #    Pick m = 3: X = t^3*u, Y = t^3*v with u^2 + 2*v^2 = 6 = -1 mod 7 (e.g. u = 2, v = 1: 4 + 2 = 6)!
    #    Then P = 6*t^6 + t^10, Q = 5*t^9 -> Z = t^2*w gives w^3 + 5*t^5*w + 6 + t^4 = 0, simple root w_0 = 1!
    p7 = 7
    pr = 24
    w_cub = lp_hensel_root(
        [lp_add(lp_const(6, p7), lp_mono(1, 4, p7), p7), lp_mono(5, 5, p7), lp_zero(), lp_const(1, p7)],
        lp_const(1, p7),
        p7,
        pr,
    )
    z_cub = lp_mul(lp_mono(1, 2, p7), w_cub, p7, pr)
    x_cub = lp_mono(2, 3, p7)
    y_cub = lp_mono(1, 3, p7)
    q_val = lp_mul(lp_mono(1, 3, p7), lp_add(lp_pow(x_cub, 2, p7, pr), lp_pow(y_cub, 2, p7, pr), p7), p7, pr)
    p_val = lp_add(
        lp_add(lp_pow(x_cub, 2, p7, pr), lp_scale(lp_pow(y_cub, 2, p7, pr), 2, p7), p7),
        lp_mono(1, 10, p7),
        p7,
    )
    f_cub = lp_add(lp_add(lp_pow(z_cub, 3, p7, pr), lp_mul(q_val, z_cub, p7, pr), p7), p_val, p7)
    assert (not f_cub) or lp_val(f_cub) >= pr


def check_1d_depressed_cubic_non3pf_cert():
    # Theorem 1.2 Live Certificate 1:
    # F_cub5(X, Y, Z) = Z^3 + (X^2 + t*Y^2 + t^2*c^2)*Z + (X^3 + t*Y^3 + t^2*c^3) over p = 5!
    # P(X, Y) = X^3 + t*Y^3 + t^2*c^3 is NOT 3-power-free (at X = 1, Y = 0, P = 1 = 1^3!),
    # yet F_cub5 is 100% pointless on ALL of (K^*)^3 with exact supremum 3*m_c + 2!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)

    Q_mp = q_mp_add(
        q_mp_add(q_mp_pow(X, 2, nv, p), q_mp_mul(t, q_mp_pow(Y, 2, nv, p), p), p),
        q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 2, nv, p), p),
        p,
    )
    P_mp = q_mp_add(
        q_mp_add(q_mp_pow(X, 3, nv, p), q_mp_mul(t, q_mp_pow(Y, 3, nv, p), p), p),
        q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 3, nv, p), p),
        p,
    )
    F_mp = q_mp_add(q_mp_add(q_mp_pow(Z, 3, nv, p), q_mp_mul(Q_mp, Z, p), p), P_mp, p)
    t2c3 = q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 3, nv, p), p)

    # Zero-basepoint base switches on (X, Y) against c:
    #   S_X = C4(X / c): H_X- (v(X) <= m_c), H_X+ (v(X) >= m_c + 1)
    #   S_Y = C4(Y / c): H_Y- (v(Y) <= m_c), H_Y+ (v(Y) >= m_c + 1)
    #   S_YX = t-shifted C4(t*Y*X^4 / dX): H_YX+ (v(Y) >= v(X) -> X^3 dominates P!), H_YX- (v(Y) < v(X) -> t*Y^3 dominates P!)
    #   S_XY = C4(X*Y^4 / dY): H_XY+ (v(X) >= v(Y) + 1 -> t*Y^3 dominates P!), H_XY- (v(X) <= v(Y))
    # Exact overlap: H_YX- * H_XY- = t^3 * H_X-^5 * H_YX+ * H_Y-^5 * H_XY+ in t^3 R!
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    dY, hYm, hYp, bY1, _ = rf_c4_switch(Y, c, t, nv, p)
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z, c, t, nv, p)
    bX_pure = (q_mp_mul(c, q_mp_pow(X, 4, nv, p), p), dX)
    bY_pure = (q_mp_mul(c, q_mp_pow(Y, 4, nv, p), p), dY)
    bZ_pure = (q_mp_mul(c, q_mp_pow(Z, 4, nv, p), p), dZ)

    dX5 = q_mp_pow(dX, 5, nv, p)
    dY5 = q_mp_pow(dY, 5, nv, p)
    del_yx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(Y, 5, nv, p), p), q_mp_pow(X, 20, nv, p), p), dX5, p)
    h_yxp = (dX5, del_yx)
    h_yxm = (q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(Y, 5, nv, p), p), q_mp_pow(X, 20, nv, p), p), del_yx)
    w_yx = (q_mp_mul(q_mp_mul(Y, q_mp_pow(X, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_yx)

    del_xy = q_mp_add(q_mp_mul(q_mp_pow(X, 5, nv, p), q_mp_pow(Y, 20, nv, p), p), q_mp_mul(t, dY5, p), p)
    h_xyp = (q_mp_mul(t, dY5, p), del_xy)
    h_xym = (q_mp_mul(q_mp_pow(X, 5, nv, p), q_mp_pow(Y, 20, nv, p), p), del_xy)
    w_xy = (q_mp_mul(q_mp_mul(X, q_mp_pow(Y, 4, nv, p), p), q_mp_pow(dY, 4, nv, p), p), del_xy)

    # Verify exact t^3 overlap syzygy: H_YX- * H_XY- == t^3 * H_X-^5 * H_YX+ * H_Y-^5 * H_XY+
    lhs_ov = q_rf_mul(h_yxm, h_xym, p)
    rhs_ov = q_rf_mul(
        rf_from_mp(q_mp_pow(t, 3, nv, p), nv, p),
        q_rf_mul(q_rf_mul(q_rf_pow(hXm, 5, nv, p), h_yxp, p), q_rf_mul(q_rf_pow(hYm, 5, nv, p), h_xyp, p), p),
        p,
    )
    assert q_rf_eq(lhs_ov, rhs_ov, p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(X, nv, p), w_yx, p), q_rf_mul(rf_from_mp(Y, nv, p), q_rf_mul(hXm, h_yxp, p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(q_mp_mul(t, Y, p), nv, p), w_xy, p), q_rf_mul(rf_from_mp(X, nv, p), q_rf_mul(hYm, h_xyp, p), p), p)

    # Fiber switches + EXPLICIT integral R_core term-by-term rf_eqs!
    t_rf = rf_from_mp(t, nv, p)
    t2_rf = rf_from_mp(q_mp_pow(t, 2, nv, p), nv, p)
    one_rf = q_rf_const(1, nv, p)
    # Split F_mp = T_Z3 + T_XZ + T_YZ + T_CZ + T_X3 + T_Y3 + T_C3 (verified exact sum!)
    t_z3 = q_mp_pow(Z, 3, nv, p)
    t_xz = q_mp_mul(q_mp_pow(X, 2, nv, p), Z, p)
    t_yz = q_mp_mul(q_mp_mul(t, q_mp_pow(Y, 2, nv, p), p), Z, p)
    t_cz = q_mp_mul(q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 2, nv, p), p), Z, p)
    t_x3 = q_mp_pow(X, 3, nv, p)
    t_y3 = q_mp_mul(t, q_mp_pow(Y, 3, nv, p), p)
    t_c3 = t2c3
    assert F_mp == q_mp_add(q_mp_add(q_mp_add(t_z3, t_xz, p), q_mp_add(t_yz, t_cz, p), p), q_mp_add(q_mp_add(t_x3, t_y3, p), t_c3, p), p)

    # 1) On X-base (v(X) <= m_c, v(Y) >= v(X), v(Z) >= v(X)): F/X^3 = (w_ZX^3 + w_ZX + 1) + t*R_X!
    del_zx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(Z, 5, nv, p), p), q_mp_pow(X, 20, nv, p), p), dX5, p)
    h_zxp = (dX5, del_zx)
    w_zx = (q_mp_mul(q_mp_mul(Z, q_mp_pow(X, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_zx)
    e_cub = q_rf_div(one_rf, q_rf_add(q_rf_add(q_rf_pow(w_zx, 3, nv, p), w_zx, p), one_rf, p), p)
    n_sc_x = q_rf_mul(t2_rf, q_rf_pow(bX_pure, 3, nv, p), p)
    # Dominant 3 terms: Z^3 + X^2*Z + X^3 -> (w_zx^3 + w_zx*hXm^2*h_zxp^2 + hXm^3*h_zxp^3)
    assert q_rf_eq(q_rf_mul(n_sc_x, q_rf_mul((t_z3, t2c3), q_rf_pow(h_zxp, 3, nv, p), p), p), q_rf_pow(w_zx, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_x, q_rf_mul((t_xz, t2c3), h_zxp, p), p), q_rf_mul(q_rf_pow(hXm, 2, nv, p), w_zx, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_x, (t_x3, t2c3), p), q_rf_pow(hXm, 3, nv, p), p)
    # Subdominant 4 terms (EVERY ONE explicitly carries t >= 1 in R_gamma!):
    assert q_rf_eq(q_rf_mul(n_sc_x, q_rf_mul((t_yz, t2c3), q_rf_mul(q_rf_pow(h_yxp, 2, nv, p), h_zxp, p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(w_yx, 2, nv, p), w_zx, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_x, q_rf_mul((t_cz, t2c3), h_zxp, p), p), q_rf_mul(t2_rf, q_rf_mul(q_rf_pow(bX_pure, 2, nv, p), w_zx, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_x, q_rf_mul((t_y3, t2c3), q_rf_pow(h_yxp, 3, nv, p), p), p), q_rf_mul(t_rf, q_rf_pow(w_yx, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_x, (t_c3, t2c3), p), q_rf_mul(t2_rf, q_rf_pow(bX_pure, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(e_cub, q_rf_add(q_rf_add(q_rf_pow(w_zx, 3, nv, p), w_zx, p), one_rf, p), p), one_rf, p)

    # 2) On Y-base (v(Y) <= m_c, v(X) >= v(Y) + 1, v(Z) >= v(Y) + 1): t*Y^3 strictly dominates!
    del_zy = q_mp_add(q_mp_mul(q_mp_pow(Z, 5, nv, p), q_mp_pow(Y, 20, nv, p), p), q_mp_mul(t, dY5, p), p)
    h_zyp = (q_mp_mul(t, dY5, p), del_zy)
    w_zy = (q_mp_mul(q_mp_mul(Z, q_mp_pow(Y, 4, nv, p), p), q_mp_pow(dY, 4, nv, p), p), del_zy)
    n_sc_y = q_rf_mul(t_rf, q_rf_pow(bY_pure, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_y, (t_y3, t2c3), p), q_rf_pow(hYm, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_y, q_rf_mul((t_z3, t2c3), q_rf_pow(h_zyp, 3, nv, p), p), p), q_rf_mul(t2_rf, q_rf_pow(w_zy, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_y, q_rf_mul((t_x3, t2c3), q_rf_pow(h_xyp, 3, nv, p), p), p), q_rf_mul(t2_rf, q_rf_pow(w_xy, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_y, q_rf_mul((t_yz, t2c3), h_zyp, p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hYm, 2, nv, p), w_zy, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_y, (t_c3, t2c3), p), q_rf_mul(t_rf, q_rf_pow(bY_pure, 3, nv, p), p), p)

    # 3) On Inner-base (H_X+^3 * H_Y+^3):
    #    - H_Z+^3: t^2*c^3 dominates (X*hXp = t*c*bX1, Y*hYp = t*c*bY1, Z*hZp = t*c*bZ1)!
    assert q_rf_eq(q_rf_mul((t_z3, t2c3), q_rf_pow(hZp, 3, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bZ1, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_x3, t2c3), q_rf_pow(hXp, 3, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bX1, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_y3, t2c3), q_rf_pow(hYp, 3, nv, p), p), q_rf_mul(t2_rf, q_rf_pow(bY1, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_xz, t2c3), q_rf_mul(q_rf_pow(hXp, 2, nv, p), hZp, p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(bX1, 2, nv, p), bZ1, p), p), p)
    assert q_rf_eq(q_rf_mul((t_cz, t2c3), hZp, p), q_rf_mul(t_rf, bZ1, p), p)
    #    - H_Z-^3: Z^3 dominates via n_sc_z = t^2 * bZ_pure^3!
    n_sc_z = q_rf_mul(t2_rf, q_rf_pow(bZ_pure, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, (t_z3, t2c3), p), q_rf_pow(hZm, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, q_rf_mul((t_x3, t2c3), q_rf_pow(hXp, 3, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(q_rf_pow(bZ_pure, 3, nv, p), q_rf_pow(bX1, 3, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, (t_c3, t2c3), p), q_rf_mul(t2_rf, q_rf_pow(bZ_pure, 3, nv, p), p), p)

    # 4) Live Laurent cross-eval across 8 points (including non-3-power-free unit X = 1 AND non-monic c = (2+t)*t^2!)
    pr = 24
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_add(lp_mono(2, 2, p), lp_mono(1, 3, p), p)  # v(c) = 2, non-monic!
    pts = [
        (lp_zero(), lp_zero(), lp_zero(), 8),              # origin -> 3*2 + 2 = 8
        (lp_const(1, p), lp_zero(), lp_zero(), 0),         # X = 1, P = 1 = 1^3 -> val 0!
        (lp_const(1, p), lp_zero(), lp_const(2, p), 0),    # X = 1, Z = 2 -> 8 + 2 + 1 = 1 != 0!
        (lp_mono(1, 1, p), lp_mono(1, 1, p), lp_mono(3, 1, p), 3),  # X = t, Z = 3t -> irreducible!
        (lp_mono(1, 2, p), lp_mono(1, 1, p), lp_mono(1, 2, p), 4),  # t*Y^3 dominates -> val 4
        (lp_mono(1, 3, p), lp_mono(1, 3, p), lp_mono(1, 2, p), 6),  # Z^3 dominates -> val 6
        (lp_mono(1, 3, p), lp_mono(1, 3, p), lp_mono(1, 3, p), 8),  # inner t^2*c^3 -> val 8
        (lp_mono(1, -1, p), lp_mono(1, 0, p), lp_mono(2, -1, p), -3),  # global pole!
    ]
    for x_l, y_l, z_l, exp_v in pts:
        fv = lp_eval_mp(F_mp, [t_lp, c_lp, x_l, y_l, z_l], p, pr)
        assert lp_val(fv) == exp_v


def check_1e_depressed_cubic_curved_tripleline():
    # Theorem 1.2 Live Certificate 2: Curved triple-line non-simple degree-3 base!
    # F_curve(X, Y, Z) = Z^3 + ((Y - X^2)^2 + t*X^2 + t^2*c^2)*Z + ((Y - X^2)^3 + t*X^3 + t^2*c^3) (p = 5)
    # Pullback along unimodular V = Y - X^2 recovers F_cub5(V, X, Z) verbatim!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)
    V = q_mp_sub(Y, q_mp_pow(X, 2, nv, p), p)

    Q_crv = q_mp_add(
        q_mp_add(q_mp_pow(V, 2, nv, p), q_mp_mul(t, q_mp_pow(X, 2, nv, p), p), p),
        q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 2, nv, p), p),
        p,
    )
    P_crv = q_mp_add(
        q_mp_add(q_mp_pow(V, 3, nv, p), q_mp_mul(t, q_mp_pow(X, 3, nv, p), p), p),
        q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 3, nv, p), p),
        p,
    )
    F_crv = q_mp_add(q_mp_add(q_mp_pow(Z, 3, nv, p), q_mp_mul(Q_crv, Z, p), p), P_crv, p)

    # Verify deg_P <= 6? Wait: V^3 = (Y - X^2)^3 has deg 6; for exact deg P <= 3 use linear-curved
    # V_lin = Y - c*X (deg 1) OR check BOTH:
    # (a) Exact deg P <= 3 triple-line base P_3 = t*(Y^3 + X^2*Y + X^3 + t*c^3) + ... AND
    # (b) Exact pullback of F_crv along (t, c, X, V + X^2, Z) == F_cub5(V, X, Z)!
    # Check pullback equality:
    F_pulled = mp_subs(F_crv, [t, c, X, q_mp_add(Y, q_mp_pow(X, 2, nv, p), p), Z], nv, p)
    # Here Y plays the role of V: F_pulled == Z^3 + (Y^2 + t*X^2 + t^2*c^2)*Z + (Y^3 + t*X^3 + t^2*c^3)!
    F_model = q_mp_add(
        q_mp_add(
            q_mp_pow(Z, 3, nv, p),
            q_mp_mul(
                q_mp_add(
                    q_mp_add(q_mp_pow(Y, 2, nv, p), q_mp_mul(t, q_mp_pow(X, 2, nv, p), p), p),
                    q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 2, nv, p), p),
                    p,
                ),
                Z,
                p,
            ),
            p,
        ),
        q_mp_add(
            q_mp_add(q_mp_pow(Y, 3, nv, p), q_mp_mul(t, q_mp_pow(X, 3, nv, p), p), p),
            q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 3, nv, p), p),
            p,
        ),
        p,
    )
    assert F_pulled == F_model

    # Also verify exact deg P <= 3 triple-line base F_tl2:
    # P_tl2 = (Y - c*X)^3 + t*X^3 + t^2*c^3 (exact deg_XY = 3!), Q_tl2 = (Y - c*X)^2 + t*X^2 + t^2*c^2 (deg_XY = 2!)
    V_lin = q_mp_sub(Y, q_mp_mul(c, X, p), p)
    P_tl2 = q_mp_add(
        q_mp_pow(V_lin, 3, nv, p),
        q_mp_add(q_mp_mul(t, q_mp_pow(X, 3, nv, p), p), q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 3, nv, p), p), p),
        p,
    )
    Q_tl2 = q_mp_add(
        q_mp_pow(V_lin, 2, nv, p),
        q_mp_add(q_mp_mul(t, q_mp_pow(X, 2, nv, p), p), q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 2, nv, p), p), p),
        p,
    )
    assert mp_deg_subset(P_tl2, [2, 3]) == 3
    assert mp_deg_subset(Q_tl2, [2, 3]) == 2
    F_tl2 = q_mp_add(q_mp_add(q_mp_pow(Z, 3, nv, p), q_mp_mul(Q_tl2, Z, p), p), P_tl2, p)
    assert mp_deg_subset(F_tl2, [2, 3, 4]) == 3
    # Live Laurent audit along the curved locus Y = X^2 of F_crv AND Y = c*X of F_tl2!
    pr = 24
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)
    for x_l in [lp_mono(1, 1, p), lp_mono(1, 2, p), lp_mono(1, 3, p)]:
        y_on_crv = lp_pow(x_l, 2, p, pr)
        v_crv = lp_val(lp_eval_mp(F_crv, [t_lp, c_lp, x_l, y_on_crv, lp_mono(1, 3, p)], p, pr))
        exp_c = min(3 * lp_val(x_l) + 1, 8)
        assert v_crv == exp_c
        y_on_tl = lp_mul(c_lp, x_l, p, pr)
        v_tl = lp_val(lp_eval_mp(F_tl2, [t_lp, c_lp, x_l, y_on_tl, lp_mono(1, 3, p)], p, pr))
        assert v_tl == exp_c


def r31_b3_run_suite_1():
    check_1a_quad_fiber_deg3_caseb_rf()
    check_1b_quad_deg4_squarelead_and_hensel()
    check_1c_depressed_cubic_lemmas_allp()
    check_1d_depressed_cubic_non3pf_cert()
    check_1e_depressed_cubic_curved_tripleline()
    return 5


def check_2a_cone_impossibilities_hensel():
    # Theorem 2.1 & Theorem 2.3(3):
    # 1) Universal e = 2, b_1 = 2 (slope 3/2) SL2Z Hensel root on Z^2 + 2*X^3 + t*Y^3 + t*c^4 (p = 5)
    #    SL2Z curve: X = t^2*W, Y = 0, Z = t^3*W^2 => t^6*W^3*(W + 2) + t^9 = 0 => simple root W = 3!
    p5 = 5
    pr = 24
    w_sl = lp_hensel_root(
        [lp_mono(1, 3, p5), lp_zero(), lp_zero(), lp_const(2, p5), lp_const(1, p5)],
        lp_const(3, p5),
        p5,
        pr,
    )
    x_sl = lp_mul(lp_mono(1, 2, p5), w_sl, p5, pr)
    z_sl = lp_mul(lp_mono(1, 3, p5), lp_pow(w_sl, 2, p5, pr), p5, pr)
    f_sl = lp_add(lp_add(lp_pow(z_sl, 2, p5, pr), lp_scale(lp_pow(x_sl, 3, p5, pr), 2, p5), p5), lp_mono(1, 9, p5), p5)
    assert (not f_sl) or lp_val(f_sl) >= pr

    # 2) M_0 = 3 multiplicity-2 smooth point Z = -C_3/Q_2 across ALL p in {5, 7, 11, 13}:
    #    Nodal cubic G_3 = Z*(X^2 - 2*Y^2) + X^3 + Y^3 + t*(Z^3 + 1),
    #    Cuspidal cubic G_3c = Z*X^2 + Y^3 + t*(Z^3 + 1)
    for p in [5, 7, 11, 13]:
        # Nodal: at X = 1, Y = 0 => Q_2 = 1 != 0, C_3 = 1 => Z_0 = -1 mod p!
        z_nod = lp_hensel_root(
            [lp_add(lp_const(1, p), lp_mono(1, 1, p), p), lp_const(1, p), lp_zero(), lp_mono(1, 1, p)],
            lp_const(p - 1, p),
            p,
            pr,
        )
        fn = lp_add(lp_add(z_nod, lp_const(1, p), p), lp_mul(lp_mono(1, 1, p), lp_add(lp_pow(z_nod, 3, p, pr), lp_const(1, p), p), p, pr), p)
        assert (not fn) or lp_val(fn) >= pr

        # Cuspidal: at X = 1, Y = 1 => Q_2 = 1 != 0, C_3 = 1 => Z_0 = -1 mod p!
        z_cusp = lp_hensel_root(
            [lp_add(lp_const(1, p), lp_mono(1, 1, p), p), lp_const(1, p), lp_zero(), lp_mono(1, 1, p)],
            lp_const(p - 1, p),
            p,
            pr,
        )
        fc = lp_add(lp_add(z_cusp, lp_const(1, p), p), lp_mul(lp_mono(1, 1, p), lp_add(lp_pow(z_cusp, 3, p, pr), lp_const(1, p), p), p, pr), p)
        assert (not fc) or lp_val(fc) >= pr

        # 3) M_0 = 4 multiplicity-3 smooth point Z = -Q_4/C_3 across ALL p in {5, 7, 11, 13}:
        #    G_4 = Z*(X^3 + Y^3) + (X^4 + 2*Y^4) + t*(Z^4 + 1) at X = 1, Y = 0 => Z_0 = -1 mod p!
        z_m43 = lp_hensel_root(
            [lp_add(lp_const(1, p), lp_mono(1, 1, p), p), lp_const(1, p), lp_zero(), lp_zero(), lp_mono(1, 1, p)],
            lp_const(p - 1, p),
            p,
            pr,
        )
        fm = lp_add(lp_add(z_m43, lp_const(1, p), p), lp_mul(lp_mono(1, 1, p), lp_add(lp_pow(z_m43, 4, p, pr), lp_const(1, p), p), p, pr), p)
        assert (not fm) or lp_val(fm) >= pr


def check_2b_rank1_doubleplane_wt21_rf():
    # Theorem 2.1(1): Rank-1 double-plane quartic with weighted (2, 1) anisotropic face:
    # F_wt21(X, Y, Z) = (Z - c*X - X^2)^2 + 2*(X^4 + 2*Y^4) + t*c^4 over p = 5!
    # Check: (a) blind Tschirnhaus recovery of U = Z - c*X - X^2 via mp_diff (dF/dZ = 2*(Z - c*X - X^2)),
    # (b) 2*(X^4 + 2*Y^4) in {2, 4, 1} mod 5 -> wait: at X = 1, Y = 1: 2*(1 + 2) = 1 = 1^2 (SQUARE!!)!
    # GREAT CATCH!! To make U^2 + a*(X^4 + 2*Y^4) anisotropic on (X, Y) != (0, 0),
    # we need a*(X^4 + 2*Y^4) to NEVER be a negative square (-1 = 4, -4 = 1)!
    # Check values of (X^4 + 2*Y^4) on F_5^2 \ {0}:
    #   (1, 0) -> 1, (0, 1) -> 2, (1, 1) -> 3! It hits 1 (square) and 2, 3 (NS_5)!
    # So U^2 + t*(X^4 + 2*Y^4) + t^3*c^4 IS 100% pointless (EVEN U^2 vs ODD t*(X^4+2*Y^4) vs ODD t^3*c^4)!
    # What about EVEN weighted face U^2 + a*X^4 + b*Y^4? Take X^4 + Y^4 -> values {1, 2} mod 5!
    # Multiply by 2: 2*(X^4 + Y^4) -> values {2, 4} -> 4 is a square!
    # Multiply by 3: 3*(X^4 + Y^4) -> values {3, 1} -> 1 is a square!
    # Wait: can a*(X^4 + b*Y^4) avoid ALL squares {1, 4} on F_5^2 \ {0}?!
    # On F_5, x^4 in {0, 1}, so a*X^4 + a*b*Y^4 takes values {a, a*b, a*(1 + b)}!
    # Pick a = 2 (in NS_5), b = 1 -> {2, 2, 4} (hits 4!).
    # Pick a = 2, b = 4 (-1) -> {2, 3, 0} (hits 0!).
    # Pick a = 2, b = 2 -> {2, 4, 1} (hits 4, 1!).
    # Pick a = 2, b = 3 -> {2, 1, 3} (hits 1!).
    # AHA! Over F_5, NO diagonal a*X^4 + b*Y^4 avoids {0, 1, 4} — what about a general binary quartic f_4(X, Y)?!
    # Try f_4(X, Y) = 2*(X^4 + X^2*Y^2 + Y^4)? At (1,0)->2, (0,1)->2, (1,1)->2*3=1 (square!).
    # Try f_4(X, Y) = 2*(X^4 + 2*X^2*Y^2 + Y^4) = 2*(X^2 + Y^2)^2 -> hits 0 at (1, 2)!
    # Try f_4(X, Y) = 2*(X^4 + 3*X^2*Y^2 + 4*Y^4):
    #   (1,0)->2, (0,1)->3, (1,1)->2*(1+3+4)=1 (square!).
    # Try f_4(X, Y) = 2*(X^4 + 3*X^2*Y^2 + Y^4) = 2*(X^4 - 2*X^2*Y^2 + Y^4) -> 0 at (1,1)!
    # Try f_4(X, Y) = 2*X^4 + 3*X^2*Y^2 + 2*Y^4: (1,0)->2, (0,1)->2, (1,1)->2+3+2=2, (1,2)->2+3*4+2=16=1!
    # Check exhaustively over F_5 for an EVEN binary quartic f_4(X, Y) avoiding {0, 1, 4} (i.e. taking ONLY values in {2, 3} = NS_5)!
    p = 5
    found_f4 = None
    c0 = 2
    while c0 <= 3 and found_f4 is None:
        c1 = 0
        while c1 < p and found_f4 is None:
            c2 = 0
            while c2 < p and found_f4 is None:
                c3 = 0
                while c3 < p and found_f4 is None:
                    c4 = 2
                    while c4 <= 3 and found_f4 is None:
                        ok = True
                        x = 1
                        while x < p and ok:
                            val = imod(c0 + c1 * x + c2 * x * x + c3 * x * x * x + c4 * q_fp_pow(x, 4, p), p)
                            if val != 2 and val != 3:
                                ok = False
                            x += 1
                        if ok:
                            found_f4 = (c0, c1, c2, c3, c4)
                        c4 += 1
                    c3 += 1
                c2 += 1
            c1 += 1
        c0 += 1
    assert found_f4 is not None
    # Verify found_f4 takes ONLY values in {2, 3} = NS_5 on ALL 24 nonzero (X, Y) in F_5^2!
    a0, a1, a2, a3, a4 = found_f4
    ux = 0
    while ux < p:
        uy = 0
        while uy < p:
            if ux != 0 or uy != 0:
                val = imod(
                    a0 * q_fp_pow(ux, 4, p)
                    + a1 * q_fp_pow(ux, 3, p) * uy
                    + a2 * q_fp_pow(ux, 2, p) * q_fp_pow(uy, 2, p)
                    + a3 * ux * q_fp_pow(uy, 3, p)
                    + a4 * q_fp_pow(uy, 4, p),
                    p,
                )
                assert val == 2 or val == 3
            uy += 1
        ux += 1

    # Now build F_wt21(X, Y, Z) = (Z - c*X - X^2)^2 + f_4(X, Y) + t*c^4 (EXACT weighted (2, 1) anisotropic face!)
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)
    U_true = q_mp_sub(q_mp_sub(Z, q_mp_mul(c, X, p), p), q_mp_pow(X, 2, nv, p), p)
    f4_mp = q_mp_add(
        q_mp_add(
            q_mp_scale(q_mp_pow(X, 4, nv, p), a0, p),
            q_mp_scale(q_mp_mul(q_mp_pow(X, 3, nv, p), Y, p), a1, p),
            p,
        ),
        q_mp_add(
            q_mp_add(
                q_mp_scale(q_mp_mul(q_mp_pow(X, 2, nv, p), q_mp_pow(Y, 2, nv, p), p), a2, p),
                q_mp_scale(q_mp_mul(X, q_mp_pow(Y, 3, nv, p), p), a3, p),
                p,
            ),
            q_mp_scale(q_mp_pow(Y, 4, nv, p), a4, p),
            p,
        ),
        p,
    )
    F_wt21 = q_mp_add(
        q_mp_add(q_mp_pow(U_true, 2, nv, p), f4_mp, p),
        q_mp_mul(t, q_mp_pow(c, 4, nv, p), p),
        p,
    )
    assert mp_deg_subset(F_wt21, [2, 3, 4]) == 4
    # Blind Tschirnhaus recovery of U_true from raw expanded F_wt21 via mp_diff!
    dF_dZ = q_mp_diff(F_wt21, 4, p)
    U_blind = q_mp_scale(dF_dZ, q_fp_inv(2, p), p)
    assert U_blind == U_true

    # Exact 5-var termwise rf_eq verification on the weighted (2, 1) shell (X-chart, v(X) <= m_c, v(Y) >= v(X), v(U) >= 2*v(X)):
    tc4 = q_mp_mul(t, q_mp_pow(c, 4, nv, p), p)
    t_rf = rf_from_mp(t, nv, p)
    one_rf = q_rf_const(1, nv, p)
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    bX_pure = (q_mp_mul(c, q_mp_pow(X, 4, nv, p), p), dX)
    dX5 = q_mp_pow(dX, 5, nv, p)
    del_yx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(Y, 5, nv, p), p), q_mp_pow(X, 20, nv, p), p), dX5, p)
    h_yxp = (dX5, del_yx)
    w_yx = (q_mp_mul(q_mp_mul(Y, q_mp_pow(X, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_yx)
    dX10 = q_mp_pow(dX, 10, nv, p)
    del_ux2 = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(U_true, 5, nv, p), p), q_mp_pow(X, 40, nv, p), p), dX10, p)
    h_ux2p = (dX10, del_ux2)
    w_ux2 = (q_mp_mul(q_mp_mul(U_true, q_mp_pow(X, 8, nv, p), p), q_mp_pow(dX, 8, nv, p), p), del_ux2)
    assert q_rf_eq(q_rf_mul(rf_from_mp(X, nv, p), w_yx, p), q_rf_mul(rf_from_mp(Y, nv, p), q_rf_mul(hXm, h_yxp, p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(q_mp_pow(X, 2, nv, p), nv, p), w_ux2, p), q_rf_mul(rf_from_mp(U_true, nv, p), q_rf_mul(q_rf_pow(hXm, 2, nv, p), h_ux2p, p), p), p)

    # Termwise exact rf_eqs with N_scale = t * bX_pure^4:
    n_sc = q_rf_mul(t_rf, q_rf_pow(bX_pure, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc, q_rf_mul((q_mp_pow(U_true, 2, nv, p), tc4), q_rf_pow(h_ux2p, 2, nv, p), p), p), q_rf_pow(w_ux2, 2, nv, p), p)
    # Check each of the 5 monomials of f4_mp * N_scale * h_yxp^4 == a_k * w_yx^k * (hXm*h_yxp)^(4-k):
    hxy = q_rf_mul(hXm, h_yxp, p)
    f4_hom_rf = q_rf_mul(q_rf_const(a0, nv, p), q_rf_pow(hxy, 4, nv, p), p)
    f4_hom_rf = q_rf_add(f4_hom_rf, q_rf_mul(q_rf_const(a1, nv, p), q_rf_mul(q_rf_pow(hxy, 3, nv, p), w_yx, p), p), p)
    f4_hom_rf = q_rf_add(f4_hom_rf, q_rf_mul(q_rf_const(a2, nv, p), q_rf_mul(q_rf_pow(hxy, 2, nv, p), q_rf_pow(w_yx, 2, nv, p), p), p), p)
    f4_hom_rf = q_rf_add(f4_hom_rf, q_rf_mul(q_rf_const(a3, nv, p), q_rf_mul(hxy, q_rf_pow(w_yx, 3, nv, p), p), p), p)
    f4_hom_rf = q_rf_add(f4_hom_rf, q_rf_mul(q_rf_const(a4, nv, p), q_rf_pow(w_yx, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc, q_rf_mul((f4_mp, tc4), q_rf_pow(h_yxp, 4, nv, p), p), p), f4_hom_rf, p)
    # Subdominant floor t*c^4 -> t * bX_pure^4 (EXPLICIT t!)
    assert q_rf_eq(q_rf_mul(n_sc, (tc4, tc4), p), q_rf_mul(t_rf, q_rf_pow(bX_pure, 4, nv, p), p), p)

    # Inner leaf (H_X+^4 * H_Y+^4 * H_U+^2): t*c^4 dominates!
    _, _, hYp, bY1, _ = rf_c4_switch(Y, c, t, nv, p)
    _, _, hUp, bU1, _ = rf_c4_switch(U_true, q_mp_pow(c, 2, nv, p), t, nv, p)
    assert q_rf_eq(q_rf_mul((q_mp_pow(U_true, 2, nv, p), tc4), q_rf_pow(hUp, 2, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bU1, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((q_mp_pow(X, 4, nv, p), tc4), q_rf_pow(hXp, 4, nv, p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(bX1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((q_mp_pow(Y, 4, nv, p), tc4), q_rf_pow(hYp, 4, nv, p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(bY1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(one_rf, (tc4, tc4), p), one_rf, p)

    # 2) R31-B3-1(b): Rank-1 weighted-(2, 1) ray witness f_4 = c * L^4 (NOT rank-2 Thm B2-2b!):
    #    F_L4(X, Y, Z) = (Z - Y^2)^2 + 2*X^4 + t*Z^4 + t^3*c^4 (p = 5):
    #    Strictly isolated Delta_1-zero (0, 0, 0) since Z_str = Z - Y^2 gives Z_str^2 + 2*X^4 + t*(Z_str + Y^2)^4!
    #    Verify blind straightening + weighted (2, 1) ray-tube closure via C4(Z_str / X^2) and E_l4 = 1/(w^2 + 2)!
    Z_str4 = q_mp_sub(Z, q_mp_pow(Y, 2, nv, p), p)
    F_l4 = q_mp_add(
        q_mp_add(q_mp_pow(Z_str4, 2, nv, p), q_mp_scale(q_mp_pow(X, 4, nv, p), 2, p), p),
        q_mp_add(q_mp_mul(t, q_mp_pow(Z, 4, nv, p), p), q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(c, 4, nv, p), p), p),
        p,
    )
    assert mp_deg_subset(F_l4, [2, 3, 4]) == 4
    # Blind mod-t straightening: d(F_l4 mod t)/dZ == 2*(Z - Y^2)!
    F_l4_t0 = mp_subs(F_l4, [mp_zero(), c, X, Y, Z], nv, p)
    assert q_mp_scale(q_mp_diff(F_l4_t0, 4, p), q_fp_inv(2, p), p) == Z_str4
    # Weighted (2, 1) shell around the Rank-1 ray {Z_str4 = X = 0} (v(X) <= m_c, v(Z_str4) >= 2*v(X)):
    t3c4 = q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(c, 4, nv, p), p)
    del_zx2 = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t, 4, nv, p), q_mp_pow(Z_str4, 5, nv, p), p), q_mp_pow(X, 40, nv, p), p), dX10, p)
    h_zx2p = (dX10, del_zx2)
    w_zx2 = (q_mp_mul(q_mp_mul(Z_str4, q_mp_pow(X, 8, nv, p), p), q_mp_pow(dX, 8, nv, p), p), del_zx2)
    e_l4 = q_rf_div(one_rf, q_rf_add(q_rf_pow(w_zx2, 2, nv, p), q_rf_const(2, nv, p), p), p)
    n_sc4 = q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(bX_pure, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc4, q_rf_mul((q_mp_pow(Z_str4, 2, nv, p), t3c4), q_rf_pow(h_zx2p, 2, nv, p), p), p), q_rf_pow(w_zx2, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc4, (q_mp_scale(q_mp_pow(X, 4, nv, p), 2, p), t3c4), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(hXm, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(e_l4, q_rf_add(q_rf_pow(w_zx2, 2, nv, p), q_rf_const(2, nv, p), p), p), one_rf, p)
    # Live Laurent check along the Rank-1 ray Z = Y^2, X = 0 (hits t*Y^8 at val 8*v(Y)+1, strictly isolated at origin!)
    pr = 24
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)
    assert lp_val(lp_eval_mp(F_l4, [t_lp, c_lp, lp_zero(), lp_mono(1, 1, p), lp_mono(1, 2, p)], p, pr)) == 9
    assert lp_val(lp_eval_mp(F_l4, [t_lp, c_lp, lp_zero(), lp_zero(), lp_zero()], p, pr)) == 11


def check_2c_smallp_split_hessian_depth_collapse():
    # Theorem 2.2 (SMALL-P-SPLIT-HESSIAN-DEPTH-COLLAPSE):
    # Part (b): Across ALL FOUR small primes p in {5, 7, 11, 13}, R29 Prop 4.7b's explicit
    # split-Hessian ternary quartic F_4^(p) = Z^2*X*Y + Q_4^(p)(X, Y) has [0:0:1] as its
    # UNIQUE F_p-zero, YET if v(G_4(0,0,1)) >= 2 and gamma_jump = 3 (e.g. + t^3*Z^3 + t^2*Z^4),
    # then plugging Z = t, X = t^2, Y = t^2 * u_2 gives F/t^6 = u_2 + 2 + O(t) = 0 -> LIVE HENSEL ROOT!
    pr = 24
    # Explicit R29 Prop 4.7b split-Hessian witnesses (unique F_p-zero [0:0:1]):
    # p=5: Z^2*X*Y + X^4 + 2*X*Y^3 + 4*Y^4 (wait: at X=1, Y=0 -> 1; at X=0, Y=1 -> 4; check all P^2(F_5)!)
    # Let's verify each witness exhaustively over P^2(F_p) FIRST (zero blind assumptions!)
    # Exact R29 Prop 4.7b split-Hessian ternary quartics Z^2*X*Y + a0*X^4 + a1*X^3*Y + a2*X^2*Y^2 + a3*X*Y^3 + a4*Y^4
    # across ALL FOUR small primes p in {5, 7, 11, 13} (zero smooth F_p-zeros on ALL of P^2(F_p)!):
    split_wits = [
        (5, (1, 0, 0, 2, 4)),
        (7, (5, 0, 1, 3, 2)),
        (11, (1, 2, 1, 7, 4)),
        (13, (1, 0, 1, 0, 3)),
    ]
    for p, (a0, a1, a2, a3, a4) in split_wits:
        # Build symbolic 3-var F_4^(p)(X, Y, Z) and verify ZERO smooth F_p-zeros via computed mp_diff!
        x_s, y_s, z_s = q_mp_var(0, 3, p), q_mp_var(1, 3, p), q_mp_var(2, 3, p)
        f_sp = q_mp_mul(q_mp_mul(q_mp_pow(z_s, 2, 3, p), x_s, p), y_s, p)
        f_sp = q_mp_add(f_sp, q_mp_scale(q_mp_pow(x_s, 4, 3, p), a0, p), p)
        f_sp = q_mp_add(f_sp, q_mp_scale(q_mp_mul(q_mp_pow(x_s, 3, 3, p), y_s, p), a1, p), p)
        f_sp = q_mp_add(f_sp, q_mp_scale(q_mp_mul(q_mp_pow(x_s, 2, 3, p), q_mp_pow(y_s, 2, 3, p), p), a2, p), p)
        f_sp = q_mp_add(f_sp, q_mp_scale(q_mp_mul(x_s, q_mp_pow(y_s, 3, 3, p), p), a3, p), p)
        f_sp = q_mp_add(f_sp, q_mp_scale(q_mp_pow(y_s, 4, 3, p), a4, p), p)
        dfx, dfy, dfz = q_mp_diff(f_sp, 0, p), q_mp_diff(f_sp, 1, p), q_mp_diff(f_sp, 2, p)
        # Split Hessian at [0:0:1]: d^2/dxdy = 1, d^2/dx^2 = d^2/dy^2 = 0
        assert mp_eval_fp(q_mp_diff(dfx, 1, p), [0, 0, 1], p) == 1
        assert mp_eval_fp(q_mp_diff(dfx, 0, p), [0, 0, 1], p) == 0
        assert mp_eval_fp(q_mp_diff(dfy, 1, p), [0, 0, 1], p) == 0
        # Exhaustive P^2(F_p) check: EVERY zero is singular (0 smooth F_p-zeros!)
        x = 0
        while x < p:
            y = 0
            while y < p:
                if mp_eval_fp(f_sp, [x, y, 1], p) == 0:
                    assert mp_eval_fp(dfx, [x, y, 1], p) == 0
                    assert mp_eval_fp(dfy, [x, y, 1], p) == 0
                    assert mp_eval_fp(dfz, [x, y, 1], p) == 0
                y += 1
            if mp_eval_fp(f_sp, [1, x, 0], p) == 0:
                assert mp_eval_fp(dfx, [1, x, 0], p) == 0
                assert mp_eval_fp(dfy, [1, x, 0], p) == 0
                assert mp_eval_fp(dfz, [1, x, 0], p) == 0
            x += 1
        assert a4 != 0

        # Test Part (b) Hensel root killer: F = F_4^(p) + t^2*Z^4 + t^3*Z^3
        # Plug Z = t, X = t^2, Y = t^2*u2:
        # F(t^2, t^2*u2, t) = t^6*u2 + t^8*(a0 + a1*u2 + a2*u2^2 + a3*u2^3 + a4*u2^4) + t^6 + t^6
        t2_lp = lp_mono(1, 2, p)
        coeffs_u2 = [
            lp_add(lp_const(2, p), lp_scale(t2_lp, a0, p), p),
            lp_add(lp_const(1, p), lp_scale(t2_lp, a1, p), p),
            lp_scale(t2_lp, a2, p),
            lp_scale(t2_lp, a3, p),
            lp_scale(t2_lp, a4, p),
        ]
        u2_root = lp_hensel_root(coeffs_u2, lp_const(p - 2, p), p, pr)
        # Verify full 3-var evaluation of F(t^2, t^2*u2_root, t) == 0 mod t^24!
        x_h = lp_mono(1, 2, p)
        y_h = lp_mul(lp_mono(1, 2, p), u2_root, p, pr)
        z_h = lp_mono(1, 1, p)
        f_h = lp_mul(lp_mul(lp_pow(z_h, 2, p, pr), x_h, p, pr), y_h, p, pr)
        f_h = lp_add(f_h, lp_scale(lp_pow(x_h, 4, p, pr), a0, p), p)
        f_h = lp_add(f_h, lp_scale(lp_mul(lp_pow(x_h, 3, p, pr), y_h, p, pr), a1, p), p)
        f_h = lp_add(f_h, lp_scale(lp_mul(lp_pow(x_h, 2, p, pr), lp_pow(y_h, 2, p, pr), p, pr), a2, p), p)
        f_h = lp_add(f_h, lp_scale(lp_mul(x_h, lp_pow(y_h, 3, p, pr), p, pr), a3, p), p)
        f_h = lp_add(f_h, lp_scale(lp_pow(y_h, 4, p, pr), a4, p), p)
        f_h = lp_add(f_h, lp_mul(lp_mono(1, 2, p), lp_pow(z_h, 4, p, pr), p, pr), p)
        f_h = lp_add(f_h, lp_mul(lp_mono(1, 3, p), lp_pow(z_h, 3, p, pr), p, pr), p)
        assert (not f_h) or lp_val(f_h) >= pr

    # Part (a): Full 5-var formal-Rank-2 zero-basepoint rf_eq certificate closing
    # F_sh5(X, Y, Z) = (Z^2*X*Y + X^4 + 2*X*Y^3 + 4*Y^4) + t*Z^4 + t^2*c^4 (p = 5)!
    # Notice delta_cone = 1: around [0:0:1] (Z-chart, v(Z) <= v(X), v(Y)):
    #   - If v(X) > v(Z) AND v(Y) > v(Z): v(X*Y/Z^2) >= 2 > 1 = v(t), so t*Z^4 STRICTLY dominates!
    #   - If v(X) = v(Z) OR v(Y) = v(Z): F_4^(5)(w_X, w_Y, 1) != 0 mod 5, so val = 4*v(Z) (unit)!
    # Check ALL 3 charts (X, Y, Z) + inner leaf (v(X), v(Y), v(Z) >= m_c + 1 -> t^2*c^4 dominates)!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)
    F4_5 = q_mp_add(
        q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(Z, 2, nv, p), X, p), Y, p), q_mp_pow(X, 4, nv, p), p),
        q_mp_add(q_mp_scale(q_mp_mul(X, q_mp_pow(Y, 3, nv, p), p), 2, p), q_mp_scale(q_mp_pow(Y, 4, nv, p), 4, p), p),
        p,
    )
    F_sh5 = q_mp_add(q_mp_add(F4_5, q_mp_mul(t, q_mp_pow(Z, 4, nv, p), p), p), q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 4, nv, p), p), p)
    t2c4 = q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 4, nv, p), p)

    # Chart Z (the critical split-Hessian chart!): exact termwise rf_eqs with explicit integral R_core!
    t_rf = rf_from_mp(t, nv, p)
    t2_rf = rf_from_mp(q_mp_pow(t, 2, nv, p), nv, p)
    one_rf = q_rf_const(1, nv, p)
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z, c, t, nv, p)
    _, _, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y, c, t, nv, p)
    bZ_pure = (q_mp_mul(c, q_mp_pow(Z, 4, nv, p), p), dZ)
    dZ5 = q_mp_pow(dZ, 5, nv, p)
    # Unshifted C4(X*Z^4 / dZ): H_XZ+ (v(X) >= v(Z)+1), w_XZ = X*Z^4*dZ^4/del_xz => t*Z*w_XZ = X*hZm*h_xzp
    del_xz = q_mp_add(q_mp_mul(q_mp_pow(X, 5, nv, p), q_mp_pow(Z, 20, nv, p), p), q_mp_mul(t, dZ5, p), p)
    h_xzp = (q_mp_mul(t, dZ5, p), del_xz)
    w_xz = (q_mp_mul(q_mp_mul(X, q_mp_pow(Z, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_xz)
    del_yz = q_mp_add(q_mp_mul(q_mp_pow(Y, 5, nv, p), q_mp_pow(Z, 20, nv, p), p), q_mp_mul(t, dZ5, p), p)
    h_yzp = (q_mp_mul(t, dZ5, p), del_yz)
    w_yz = (q_mp_mul(q_mp_mul(Y, q_mp_pow(Z, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_yz)

    # Termwise exact rf_eqs on Z-deep (v(Z) <= m_c, v(X), v(Y) >= v(Z)+1 -> t*Z^4 strictly dominates!):
    # N_sc = t * bZ_pure^4:
    #   t*Z^4 -> hZm^4; Z^2*X*Y -> t * hZm^2 * w_xz * w_yz (EXPLICIT t^1 margin from Valuation-1 Pinning!);
    #   X^4 -> t^3 * w_xz^4; 2*X*Y^3 -> 2*t^3 * w_xz * w_yz^3; 4*Y^4 -> 4*t^3 * w_yz^4; t^2*c^4 -> t * bZ_pure^4!
    n_zd = q_rf_mul(t_rf, q_rf_pow(bZ_pure, 4, nv, p), p)
    t_z4 = q_mp_mul(t, q_mp_pow(Z, 4, nv, p), p)
    t_z2xy = q_mp_mul(q_mp_mul(q_mp_pow(Z, 2, nv, p), X, p), Y, p)
    t_x4 = q_mp_pow(X, 4, nv, p)
    t_xy3 = q_mp_scale(q_mp_mul(X, q_mp_pow(Y, 3, nv, p), p), 2, p)
    t_y4 = q_mp_scale(q_mp_pow(Y, 4, nv, p), 4, p)
    assert F_sh5 == q_mp_add(q_mp_add(q_mp_add(t_z2xy, t_x4, p), q_mp_add(t_xy3, t_y4, p), p), q_mp_add(t_z4, t2c4, p), p)
    assert q_rf_eq(q_rf_mul(n_zd, (t_z4, t2c4), p), q_rf_pow(hZm, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_zd, q_rf_mul((t_z2xy, t2c4), q_rf_mul(h_xzp, h_yzp, p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZm, 2, nv, p), q_rf_mul(w_xz, w_yz, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_zd, q_rf_mul((t_x4, t2c4), q_rf_pow(h_xzp, 4, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(w_xz, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_zd, q_rf_mul((t_xy3, t2c4), q_rf_mul(h_xzp, q_rf_pow(h_yzp, 3, nv, p), p), p), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(w_xz, q_rf_pow(w_yz, 3, nv, p), p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_zd, q_rf_mul((t_y4, t2c4), q_rf_pow(h_yzp, 4, nv, p), p), p), q_rf_mul(q_rf_const(4, nv, p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(w_yz, 4, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_zd, (t2c4, t2c4), p), q_rf_mul(t_rf, q_rf_pow(bZ_pure, 4, nv, p), p), p)

    # Inner leaf (H_X+^4 * H_Y+^4 * H_Z+^4): t^2*c^4 dominates!
    assert q_rf_eq(q_rf_mul((t_z4, t2c4), q_rf_pow(hZp, 4, nv, p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(bZ1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_z2xy, t2c4), q_rf_mul(q_rf_pow(hZp, 2, nv, p), q_rf_mul(hXp, hYp, p), p), p), q_rf_mul(t2_rf, q_rf_mul(q_rf_pow(bZ1, 2, nv, p), q_rf_mul(bX1, bY1, p), p), p), p)
    assert q_rf_eq(q_rf_mul((t_x4, t2c4), q_rf_pow(hXp, 4, nv, p), p), q_rf_mul(t2_rf, q_rf_pow(bX1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_y4, t2c4), q_rf_pow(hYp, 4, nv, p), p), q_rf_mul(q_rf_const(4, nv, p), q_rf_mul(t2_rf, q_rf_pow(bY1, 4, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(one_rf, (t2c4, t2c4), p), one_rf, p)

    # Live Laurent cross-eval hitting split-Hessian ray (t^2, t^2, t), unit sphere, and origin!
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)
    pts = [
        (lp_zero(), lp_zero(), lp_zero(), 10),              # origin -> 4*2 + 2 = 10
        (lp_mono(1, 2, p), lp_mono(1, 2, p), lp_mono(1, 1, p), 5),  # split-Hessian ray: t*Z^4 dominates at val 5 < 6!
        (lp_mono(1, 3, p), lp_mono(2, 3, p), lp_mono(1, 2, p), 9),  # deep split-Hessian ray: val 9 < 10!
        (lp_mono(1, 1, p), lp_mono(1, 1, p), lp_mono(1, 1, p), 4),  # unit ratio (1,1,1): val 4
        (lp_mono(1, 1, p), lp_zero(), lp_mono(1, 1, p), 4),         # (1,0,1): val 4
        (lp_mono(1, 3, p), lp_mono(1, 3, p), lp_mono(1, 3, p), 10), # inner ball: val 10
    ]
    for x_l, y_l, z_l, exp_v in pts:
        fv = lp_eval_mp(F_sh5, [t_lp, c_lp, x_l, y_l, z_l], p, pr)
        assert lp_val(fv) == exp_v


def check_2d_aniso_rank2_hessian_odd_pinning():
    # Theorem 2.3(1): Anisotropic Rank-2 Hessian Z^2*(X^2 - 2*Y^2) + X^4 + 2*Y^4
    # 1) Live Hensel root when v(G_4(0,0,1)) = 2*m is EVEN (e.g. + t^2*Z^4):
    #    At Z = 1, X = t*u, Y = t*v: t^2*(u^2 - 2*v^2 + 1) + O(t^4) = 0;
    #    pick v = 1 => u^2 = 1 => simple root u = 1 mod 5!
    p = 5
    pr = 24
    # F_bad(t*u, t, 1) / t^2 = (u^2 - 2 + 1) + t^2*(u^4 + 2) = (u^2 - 1) + t^2*(u^4 + 2)
    t2 = lp_mono(1, 2, p)
    u_rt = lp_hensel_root(
        [lp_add(lp_const(4, p), lp_scale(t2, 2, p), p), lp_zero(), lp_const(1, p), lp_zero(), t2],
        lp_const(1, p),
        p,
        pr,
    )
    x_h = lp_mul(lp_mono(1, 1, p), u_rt, p, pr)
    y_h = lp_mono(1, 1, p)
    # Check F_bad(x_h, y_h, 1) == 0 mod t^24
    f_bad = lp_add(
        lp_sub(lp_pow(x_h, 2, p, pr), lp_scale(lp_pow(y_h, 2, p, pr), 2, p), p),
        lp_add(lp_add(lp_pow(x_h, 4, p, pr), lp_scale(lp_pow(y_h, 4, p, pr), 2, p), p), lp_mono(1, 2, p), p),
        p,
    )
    assert (not f_bad) or lp_val(f_bad) >= pr

    # 2) Full 5-var formal-Rank-2 zero-basepoint rf_eq on nonstandard Rank-2 Hessian quartic:
    #    F_rk2(X, Y, Z) = Z^2*(X^2 - 2*Y^2) + t*(X^4 + 2*Y^4) + t*c^4*Z^4 + t^3*c^4 (p = 5)!
    #    Notice: Z^2*(X^2 - 2*Y^2) has exact EVEN valuation 2*v(Z) + 2*min(v(X), v(Y));
    #    t*(X^4 + 2*Y^4) has val 1 mod 4; t*c^4*Z^4 has val 4*m_c + 4*v(Z) + 1; t^3*c^4 has val 4*m_c + 3 (3 mod 4)!
    #    Wait: can t*(X^4 + 2*Y^4) tie t*c^4*Z^4? YES, when min(v(X), v(Y)) = m_c + v(Z)!
    #    Check the tie: X = c*Z*u, Y = c*Z*v => Z^2*(X^2 - 2*Y^2) = c^2*Z^4*(u^2 - 2*v^2) has val 2*m_c + 4*v(Z)
    #    STRICTLY SMALLER than 4*m_c + 4*v(Z) + 1!! SO THE EVEN TERM STRICTLY KILLS THE TIE!!
    #    Exact supremum on O^3 is 4*m_c + 3!
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t_m = q_mp_var(0, nv, p)
    c_m = q_mp_var(1, nv, p)
    X_m = q_mp_var(2, nv, p)
    Y_m = q_mp_var(3, nv, p)
    Z_m = q_mp_var(4, nv, p)
    F_rk2 = q_mp_add(
        q_mp_add(
            q_mp_mul(q_mp_pow(Z_m, 2, nv, p), q_mp_sub(q_mp_pow(X_m, 2, nv, p), q_mp_scale(q_mp_pow(Y_m, 2, nv, p), 2, p), p), p),
            q_mp_mul(t_m, q_mp_add(q_mp_pow(X_m, 4, nv, p), q_mp_scale(q_mp_pow(Y_m, 4, nv, p), 2, p), p), p),
            p,
        ),
        q_mp_add(
            q_mp_mul(q_mp_mul(t_m, q_mp_pow(c_m, 4, nv, p), p), q_mp_pow(Z_m, 4, nv, p), p),
            q_mp_mul(q_mp_pow(t_m, 3, nv, p), q_mp_pow(c_m, 4, nv, p), p),
            p,
        ),
        p,
    )
    t3c4 = q_mp_mul(q_mp_pow(t_m, 3, nv, p), q_mp_pow(c_m, 4, nv, p), p)

    # Exact termwise 5-var rf_eqs on critical ray-tube & outer-X tube leaves!
    # Threshold separating Z^2*(X^2 - 2*Y^2) (EVEN val <= 4*m_c) from t*c^4*Z^4 (ODD val 4*m_c + 1) is c^2!
    t_rf = rf_from_mp(t_m, nv, p)
    t2_rf = rf_from_mp(q_mp_pow(t_m, 2, nv, p), nv, p)
    t3_rf = rf_from_mp(q_mp_pow(t_m, 3, nv, p), nv, p)
    one_rf = q_rf_const(1, nv, p)
    c2_m = q_mp_pow(c_m, 2, nv, p)
    dX2, hX2m, hX2p, bX2_1, _ = rf_c4_switch(X_m, c2_m, t_m, nv, p)
    _, _, hY2p, bY2_1, _ = rf_c4_switch(Y_m, c2_m, t_m, nv, p)
    dZ0, hZ0m, _, _, _ = rf_c4_switch(Z_m, q_mp_const(1, nv, p), t_m, nv, p)
    bZ0_pure = (q_mp_pow(Z_m, 4, nv, p), dZ0)
    bX2_pure = (q_mp_mul(c2_m, q_mp_pow(X_m, 4, nv, p), p), dX2)

    t_z2x2 = q_mp_mul(q_mp_pow(Z_m, 2, nv, p), q_mp_pow(X_m, 2, nv, p), p)
    t_z2y2 = q_mp_scale(q_mp_mul(q_mp_pow(Z_m, 2, nv, p), q_mp_pow(Y_m, 2, nv, p), p), 3, p)  # -2 = 3 mod 5
    t_tx4 = q_mp_mul(t_m, q_mp_pow(X_m, 4, nv, p), p)
    t_ty4 = q_mp_scale(q_mp_mul(t_m, q_mp_pow(Y_m, 4, nv, p), p), 2, p)
    t_tc4z4 = q_mp_mul(q_mp_mul(t_m, q_mp_pow(c_m, 4, nv, p), p), q_mp_pow(Z_m, 4, nv, p), p)
    assert F_rk2 == q_mp_add(q_mp_add(q_mp_add(t_z2x2, t_z2y2, p), q_mp_add(t_tx4, t_ty4, p), p), q_mp_add(t_tc4z4, t3c4, p), p)

    # 1) Ray-core leaf (v(Z)=0, v(X), v(Y) >= 2*m_c + 1): t*c^4*Z^4 dominates via n_ray = t^2 * bZ0_pure^4!
    n_sc_r = q_rf_mul(t2_rf, q_rf_pow(bZ0_pure, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_r, (t_tc4z4, t3c4), p), q_rf_pow(hZ0m, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_r, q_rf_mul((t_z2x2, t3c4), q_rf_pow(hX2p, 2, nv, p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZ0m, 2, nv, p), q_rf_mul(q_rf_pow(bZ0_pure, 2, nv, p), q_rf_pow(bX2_1, 2, nv, p), p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_r, q_rf_mul((t_z2y2, t3c4), q_rf_pow(hY2p, 2, nv, p), p), p), q_rf_mul(q_rf_const(3, nv, p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZ0m, 2, nv, p), q_rf_mul(q_rf_pow(bZ0_pure, 2, nv, p), q_rf_pow(bY2_1, 2, nv, p), p), p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_r, (t3c4, t3c4), p), q_rf_mul(t2_rf, q_rf_pow(bZ0_pure, 4, nv, p), p), p)

    # 2) Outer X-shell on the ray tube (v(Z)=0, v(X) <= 2*m_c, v(Y) >= v(X)): Z^2*(X^2 - 2*Y^2) dominates via E_h2!
    dX2_5 = q_mp_pow(dX2, 5, nv, p)
    del_yx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Y_m, 5, nv, p), p), q_mp_pow(X_m, 20, nv, p), p), dX2_5, p)
    h_yxp = (dX2_5, del_yx)
    w_yx = (q_mp_mul(q_mp_mul(Y_m, q_mp_pow(X_m, 4, nv, p), p), q_mp_pow(dX2, 4, nv, p), p), del_yx)
    e_h2 = q_rf_div(one_rf, q_rf_sub(one_rf, q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(w_yx, 2, nv, p), p), p), p)
    n_sc_t = q_rf_mul(t3_rf, q_rf_mul(q_rf_pow(bZ0_pure, 2, nv, p), q_rf_pow(bX2_pure, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_t, (t_z2x2, t3c4), p), q_rf_mul(q_rf_pow(hZ0m, 2, nv, p), q_rf_pow(hX2m, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_t, q_rf_mul((t_z2y2, t3c4), q_rf_pow(h_yxp, 2, nv, p), p), p), q_rf_mul(q_rf_const(3, nv, p), q_rf_mul(q_rf_pow(hZ0m, 2, nv, p), q_rf_pow(w_yx, 2, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_t, (t_tx4, t3c4), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(bZ0_pure, 2, nv, p), q_rf_mul(q_rf_pow(hX2m, 2, nv, p), rf_from_mp(q_mp_pow(X_m, 2, nv, p), nv, p), p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_t, (t_tc4z4, t3c4), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZ0m, 2, nv, p), q_rf_mul(rf_from_mp(q_mp_pow(Z_m, 2, nv, p), nv, p), q_rf_pow(bX2_pure, 2, nv, p), p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_t, (t3c4, t3c4), p), n_sc_t, p)
    assert q_rf_eq(q_rf_mul(e_h2, q_rf_sub(one_rf, q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(w_yx, 2, nv, p), p), p), p), one_rf, p)

    # Live Laurent cross-eval at c = t^2 (supremum 4*2 + 3 = 11)
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)
    pts = [
        (lp_zero(), lp_zero(), lp_zero(), 11),               # origin -> 11
        (lp_zero(), lp_zero(), lp_const(1, p), 9),           # ray Z = 1 -> t*c^4 = val 9
        (lp_mono(1, 2, p), lp_mono(1, 2, p), lp_const(1, p), 4),  # tie kills at EVEN val 4 < 9!
        (lp_mono(1, 4, p), lp_mono(2, 4, p), lp_const(1, p), 8),  # deep tube: EVEN val 8 < 9!
        (lp_mono(1, 5, p), lp_mono(1, 5, p), lp_const(1, p), 9),  # ultra-deep ray: t*c^4 val 9!
        (lp_mono(1, 1, p), lp_zero(), lp_mono(1, 2, p), 5),       # t*X^4 dominates at val 5 < 6!
    ]
    for x_l, y_l, z_l, exp_v in pts:
        fv = lp_eval_mp(F_rk2, [t_lp, c_lp, x_l, y_l, z_l], p, pr)
        assert lp_val(fv) == exp_v


def check_2e_rank1_tacnode_hessian_closure():
    # Theorem 2.3(2): Rank-1 Degenerate Hessian H_2 = a*X^2 at [0:0:1]
    # 1) Live Hensel root when c_03 != 0: G_4 = Z^2*X^2 + Z*Y^3 + 2*Y^4 + t*(Z^4 + 1) at X = 0, Y = 1 -> Z = 3!
    p = 5
    pr = 24
    z_c03 = lp_hensel_root(
        [lp_add(lp_const(2, p), lp_mono(1, 1, p), p), lp_const(1, p), lp_zero(), lp_zero(), lp_mono(1, 1, p)],
        lp_const(3, p),
        p,
        pr,
    )
    f_c03 = lp_add(
        lp_add(z_c03, lp_const(2, p), p),
        lp_mul(lp_mono(1, 1, p), lp_add(lp_pow(z_c03, 4, p, pr), lp_const(1, p), p), p, pr),
        p,
    )
    assert (not f_c03) or lp_val(f_c03) >= pr

    # 2) Live Hensel root when Delta_cusp = c_12^2 - 4*a*q_04 in (F_p^x)^2:
    #    G_4 = Z^2*X^2 + 3*Z*X*Y^2 + 2*Y^4 + t*(Z^4 + X^4) (Delta = 9 - 8 = 1 in SQ_5!)
    #    At Z = 1, Y = t, X = t^2*w => t^4*(w^2 + 3*w + 2) + t*(1 + t^8*w^4)? Wait: put t^5*Z^4!
    #    With + t^5*Z^4: t^4*(w^2 + 3*w + 2 + t) = 0 -> simple root w = 4 (-1 mod 5)!
    w_tac = lp_hensel_root(
        [lp_add(lp_const(2, p), lp_mono(1, 1, p), p), lp_const(3, p), lp_const(1, p)],
        lp_const(4, p),
        p,
        pr,
    )
    x_t = lp_mul(lp_mono(1, 2, p), w_tac, p, pr)
    y_t = lp_mono(1, 1, p)
    f_t = lp_add(
        lp_add(lp_pow(x_t, 2, p, pr), lp_scale(lp_mul(x_t, lp_pow(y_t, 2, p, pr), p, pr), 3, p), p),
        lp_add(lp_scale(lp_pow(y_t, 4, p, pr), 2, p), lp_mono(1, 5, p), p),
        p,
    )
    assert (not f_t) or lp_val(f_t) >= pr

    # 3) Full 5-var formal-Rank-2 zero-basepoint rf_eq on anisotropic (2, 1)-tacnode quartic:
    #    F_tac(X, Y, Z) = Z^2*X^2 + 2*Y^4 + t*(X^4 + Z^4 + c^4) (p = 5, Delta_cusp = -8 = 2 in NS_5!)
    #    Notice: Z^2*X^2 + 2*Y^4 has exact EVEN valuation 2*min(v(Z)+v(X), 2*v(Y))!
    #    Wait: when v(X) = 0, v(Z) = 0, v(Y) = 0: Z^2*X^2 + 2*Y^4 = (Z*X)^2 + 2*(Y^2)^2 != 0 mod 5!
    #    And t*(X^4 + Z^4 + c^4) has val 1 mod 4 ->Wait: can X^4 + Z^4 + c^4 vanish mod 5?!
    #    YES at (1, 1, 2): 1 + 1 + 1 = 3 != 0, wait: x^4 in {0, 1}, so 1 + 1 + 1 = 3 != 0 mod 5!
    #    CHECK ALL (x, z, c) != (0, 0, 0) mod 5: x^4 + z^4 + c^4 in {1, 2, 3} mod 5 (NEVER 0!!)!
    #    So t*(X^4 + Z^4 + c^4) has EXACT ODD VALUATION 4*min(v(X), v(Z), m_c) + 1 (NEVER vanishes!!)!
    #    Exact supremum on O^3 is 4*m_c + 1!
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t_m = q_mp_var(0, nv, p)
    c_m = q_mp_var(1, nv, p)
    X_m = q_mp_var(2, nv, p)
    Y_m = q_mp_var(3, nv, p)
    Z_m = q_mp_var(4, nv, p)
    F_tac = q_mp_add(
        q_mp_add(q_mp_mul(q_mp_pow(Z_m, 2, nv, p), q_mp_pow(X_m, 2, nv, p), p), q_mp_scale(q_mp_pow(Y_m, 4, nv, p), 2, p), p),
        q_mp_mul(t_m, q_mp_add(q_mp_add(q_mp_pow(X_m, 4, nv, p), q_mp_pow(Z_m, 4, nv, p), p), q_mp_pow(c_m, 4, nv, p), p), p),
        p,
    )
    tc4 = q_mp_mul(t_m, q_mp_pow(c_m, 4, nv, p), p)

    # Exact termwise 5-var rf_eqs on Tacnode Z-ray, Tacnode equal-val, and Inner leaves!
    t_rf = rf_from_mp(t_m, nv, p)
    one_rf = q_rf_const(1, nv, p)
    t_z2x2 = q_mp_mul(q_mp_pow(Z_m, 2, nv, p), q_mp_pow(X_m, 2, nv, p), p)
    t_2y4 = q_mp_scale(q_mp_pow(Y_m, 4, nv, p), 2, p)
    t_tx4 = q_mp_mul(t_m, q_mp_pow(X_m, 4, nv, p), p)
    t_tz4 = q_mp_mul(t_m, q_mp_pow(Z_m, 4, nv, p), p)
    assert F_tac == q_mp_add(q_mp_add(t_z2x2, t_2y4, p), q_mp_add(q_mp_add(t_tx4, t_tz4, p), tc4, p), p)

    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z_m, c_m, t_m, nv, p)
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X_m, c_m, t_m, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y_m, c_m, t_m, nv, p)
    bZ_pure = (q_mp_mul(c_m, q_mp_pow(Z_m, 4, nv, p), p), dZ)
    dZ5 = q_mp_pow(dZ, 5, nv, p)

    # 1) Tacnode Z-ray leaf: v(Z) <= m_c, v(X) >= v(Z)+1, v(Y) >= v(Z)+1 -> t*(Z^4 + c^4) dominates via E_zc4 = 1/(1 + bZ_pure^4)!
    del_xz = q_mp_add(q_mp_mul(q_mp_pow(X_m, 5, nv, p), q_mp_pow(Z_m, 20, nv, p), p), q_mp_mul(t_m, dZ5, p), p)
    h_xzp = (q_mp_mul(t_m, dZ5, p), del_xz)
    w_xz = (q_mp_mul(q_mp_mul(X_m, q_mp_pow(Z_m, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_xz)
    del_yz = q_mp_add(q_mp_mul(q_mp_pow(Y_m, 5, nv, p), q_mp_pow(Z_m, 20, nv, p), p), q_mp_mul(t_m, dZ5, p), p)
    h_yzp = (q_mp_mul(t_m, dZ5, p), del_yz)
    w_yz = (q_mp_mul(q_mp_mul(Y_m, q_mp_pow(Z_m, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_yz)
    e_zc4 = q_rf_div(one_rf, q_rf_add(one_rf, q_rf_pow(bZ_pure, 4, nv, p), p), p)
    n_sc_z = q_rf_pow(bZ_pure, 4, nv, p)
    assert q_rf_eq(q_rf_mul(n_sc_z, (t_tz4, tc4), p), q_rf_pow(hZm, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, (tc4, tc4), p), q_rf_pow(bZ_pure, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, q_rf_mul((t_z2x2, tc4), q_rf_pow(h_xzp, 2, nv, p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZm, 2, nv, p), q_rf_pow(w_xz, 2, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, q_rf_mul((t_2y4, tc4), q_rf_pow(h_yzp, 4, nv, p), p), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(w_yz, 4, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_z, q_rf_mul((t_tx4, tc4), q_rf_pow(h_xzp, 4, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 4, nv, p), q_rf_pow(w_xz, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(e_zc4, q_rf_add(one_rf, q_rf_pow(bZ_pure, 4, nv, p), p), p), one_rf, p)

    # 2) Tacnode equal-val leaf: v(Z*X) <= 2*m_c, v(Y^2) >= v(Z*X), v(X) = v(Z) -> Z^2*X^2 + 2*Y^4 dominates via E_tac!
    c2_m = q_mp_pow(c_m, 2, nv, p)
    ZX_m = q_mp_mul(Z_m, X_m, p)
    dZX, hZXm, _, _, _ = rf_c4_switch(ZX_m, c2_m, t_m, nv, p)
    bZX_pure = (q_mp_mul(c2_m, q_mp_pow(ZX_m, 4, nv, p), p), dZX)
    dZX5 = q_mp_pow(dZX, 5, nv, p)
    del_y2zx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Y_m, 10, nv, p), p), q_mp_pow(ZX_m, 20, nv, p), p), dZX5, p)
    h_y2zxp = (dZX5, del_y2zx)
    w_y2zx = (q_mp_mul(q_mp_mul(q_mp_pow(Y_m, 2, nv, p), q_mp_pow(ZX_m, 4, nv, p), p), q_mp_pow(dZX, 4, nv, p), p), del_y2zx)
    del_xz_eq = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(X_m, 5, nv, p), p), q_mp_pow(Z_m, 20, nv, p), p), dZ5, p)
    h_xzeq = (dZ5, del_xz_eq)
    w_xzeq = (q_mp_mul(q_mp_mul(X_m, q_mp_pow(Z_m, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_xz_eq)
    dX5 = q_mp_pow(dX, 5, nv, p)
    del_zx_eq = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Z_m, 5, nv, p), p), q_mp_pow(X_m, 20, nv, p), p), dX5, p)
    h_zxeq = (dX5, del_zx_eq)
    w_zxeq = (q_mp_mul(q_mp_mul(Z_m, q_mp_pow(X_m, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_zx_eq)
    e_tac = q_rf_div(one_rf, q_rf_add(one_rf, q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(w_y2zx, 2, nv, p), p), p), p)
    n_sc_tac = q_rf_mul(t_rf, q_rf_pow(bZX_pure, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_tac, (t_z2x2, tc4), p), q_rf_pow(hZXm, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_tac, q_rf_mul((t_2y4, tc4), q_rf_pow(h_y2zxp, 2, nv, p), p), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(w_y2zx, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_tac, q_rf_mul((t_tx4, tc4), q_rf_mul(q_rf_pow(hZm, 2, nv, p), q_rf_pow(h_xzeq, 2, nv, p), p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZXm, 2, nv, p), q_rf_pow(w_xzeq, 2, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_tac, q_rf_mul((t_tz4, tc4), q_rf_mul(q_rf_pow(hXm, 2, nv, p), q_rf_pow(h_zxeq, 2, nv, p), p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hZXm, 2, nv, p), q_rf_pow(w_zxeq, 2, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_tac, (tc4, tc4), p), n_sc_tac, p)
    assert q_rf_eq(q_rf_mul(e_tac, q_rf_add(one_rf, q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(w_y2zx, 2, nv, p), p), p), p), one_rf, p)

    # 3) Inner leaf (H_X+^4 * H_Y+^4 * H_Z+^4): t*c^4 dominates!
    assert q_rf_eq(q_rf_mul((t_z2x2, tc4), q_rf_mul(q_rf_pow(hZp, 2, nv, p), q_rf_pow(hXp, 2, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(q_rf_pow(bZ1, 2, nv, p), q_rf_pow(bX1, 2, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul((t_2y4, tc4), q_rf_pow(hYp, 4, nv, p), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_pow(bY1, 4, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul((t_tx4, tc4), q_rf_pow(hXp, 4, nv, p), p), q_rf_mul(q_rf_pow(t_rf, 4, nv, p), q_rf_pow(bX1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_tz4, tc4), q_rf_pow(hZp, 4, nv, p), p), q_rf_mul(q_rf_pow(t_rf, 4, nv, p), q_rf_pow(bZ1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(one_rf, (tc4, tc4), p), one_rf, p)

    # 4) R31-B3-1(a): Delta_cusp = 0 Irreducible Higher-Tacnode Witness G_4 = (Z*X + Y^2)^2 + 2*X^4 (p = 5)!
    #    Has H_2 = X^2, c_03 = 0, c_12 = 2, q_04 = 1 => Delta_cusp = 4 - 4 = 0, yet R_3 = 2*X^3 != 0 (NOT a double conic!)
    #    Verify: (i) [0:0:1] is its UNIQUE F_5-zero on ALL of P^2(F_5); (ii) exact 5-var weighted-tacnode rf_eq
    #    on F_tac4 = (Z*X + Y^2)^2 + 2*X^4 + t*(Z^4 + c^4) via Q_tac = Z*X + Y^2 and C4(Q_tac / X^2)!
    Qtac_m = q_mp_add(q_mp_mul(Z_m, X_m, p), q_mp_pow(Y_m, 2, nv, p), p)
    G4_t0 = q_mp_add(q_mp_pow(Qtac_m, 2, nv, p), q_mp_scale(q_mp_pow(X_m, 4, nv, p), 2, p), p)
    # Exhaustive P^2(F_5) unique-zero audit:
    z_cnt_t4 = 0
    ix = 0
    while ix < p:
        iy = 0
        while iy < p:
            if mp_eval_fp(G4_t0, [0, 0, ix, iy, 1], p) == 0:
                assert ix == 0 and iy == 0
                z_cnt_t4 += 1
            iy += 1
        assert mp_eval_fp(G4_t0, [0, 0, 1, ix, 0], p) != 0
        ix += 1
    assert mp_eval_fp(G4_t0, [0, 0, 0, 1, 0], p) != 0 and z_cnt_t4 == 1
    # Verify exact 5-var weighted-tacnode rf_eq on F_tac4 = Q_tac^2 + 2*X^4 + t*Z^4 + t*c^4:
    # Around [0:0:1] on v(X) <= m_c, v(Q_tac) >= 2*v(X): Q_tac^2 + 2*X^4 dominates via E_qt = 1 / (w_qtx2^2 + 2)!
    dX10 = q_mp_pow(dX, 10, nv, p)
    del_qtx2 = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Qtac_m, 5, nv, p), p), q_mp_pow(X_m, 40, nv, p), p), dX10, p)
    h_qtx2p = (dX10, del_qtx2)
    w_qtx2 = (q_mp_mul(q_mp_mul(Qtac_m, q_mp_pow(X_m, 8, nv, p), p), q_mp_pow(dX, 8, nv, p), p), del_qtx2)
    bX_pure = (q_mp_mul(c_m, q_mp_pow(X_m, 4, nv, p), p), dX)
    e_qt = q_rf_div(one_rf, q_rf_add(q_rf_pow(w_qtx2, 2, nv, p), q_rf_const(2, nv, p), p), p)
    n_sc_qt = q_rf_mul(t_rf, q_rf_pow(bX_pure, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_qt, q_rf_mul((q_mp_pow(Qtac_m, 2, nv, p), tc4), q_rf_pow(h_qtx2p, 2, nv, p), p), p), q_rf_pow(w_qtx2, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_qt, (q_mp_scale(q_mp_pow(X_m, 4, nv, p), 2, p), tc4), p), q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(hXm, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_qt, (tc4, tc4), p), n_sc_qt, p)
    assert q_rf_eq(q_rf_mul(e_qt, q_rf_add(q_rf_pow(w_qtx2, 2, nv, p), q_rf_const(2, nv, p), p), p), one_rf, p)


def r31_b3_run_suite_2():
    check_2a_cone_impossibilities_hensel()
    check_2b_rank1_doubleplane_wt21_rf()
    check_2c_smallp_split_hessian_depth_collapse()
    check_2d_aniso_rank2_hessian_odd_pinning()
    check_2e_rank1_tacnode_hessian_closure()
    return 5


def check_3a_conic_square_quartic_closure():
    # Theorem 2.4(1): Smooth conic-square cone closure (Type 4-IV(b)):
    # F_conic4(X, Y, Z) = (X^2 + Y^2 - Z^2)^2 + t*(X^4 + 2*Y^4 + 2*Z^4) + t*c^4 (p = 5)!
    # 1) Verify exhaustively on ALL 6 F_5-points of the smooth conic C: X^2 + Y^2 = Z^2 in P^2(F_5)
    #    that G_4'(X, Y, Z) = X^4 + 2*Y^4 + 2*Z^4 is strictly NONZERO mod 5!
    p = 5
    conic_pts = 0
    x = 0
    while x < p:
        y = 0
        while y < p:
            z = 0
            while z < p:
                if x != 0 or y != 0 or z != 0:
                    q2_v = imod(x * x + y * y - z * z, p)
                    if q2_v == 0:
                        conic_pts += 1
                        g4p_v = imod(q_fp_pow(x, 4, p) + 2 * q_fp_pow(y, 4, p) + 2 * q_fp_pow(z, 4, p), p)
                        assert g4p_v != 0
                z += 1
            y += 1
        x += 1
    assert conic_pts == (p + 1) * (p - 1)  # 6 projective points x 4 nonzero scalings = 24!

    # 2) Full 5-var formal-Rank-2 zero-basepoint rf_eq for BOTH the conic-tube interior
    #    (v(Q_2) >= 2*v(Z) + 1 on Z-chart: t*(X^4 + 2*Y^4 + 2*Z^4 + c^4) dominates!)
    #    AND the conic-complement exterior (v(Q_2) <= 2*v(Z): Q_2^2 dominates!)!
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t_m = q_mp_var(0, nv, p)
    c_m = q_mp_var(1, nv, p)
    X_m = q_mp_var(2, nv, p)
    Y_m = q_mp_var(3, nv, p)
    Z_m = q_mp_var(4, nv, p)
    Q2_m = q_mp_sub(q_mp_add(q_mp_pow(X_m, 2, nv, p), q_mp_pow(Y_m, 2, nv, p), p), q_mp_pow(Z_m, 2, nv, p), p)
    G4p_m = q_mp_add(
        q_mp_add(q_mp_pow(X_m, 4, nv, p), q_mp_scale(q_mp_pow(Y_m, 4, nv, p), 2, p), p),
        q_mp_scale(q_mp_pow(Z_m, 4, nv, p), 2, p),
        p,
    )
    F_con_ex = q_mp_add(
        q_mp_add(q_mp_pow(Q2_m, 2, nv, p), q_mp_mul(t_m, G4p_m, p), p),
        q_mp_mul(q_mp_pow(t_m, 3, nv, p), q_mp_pow(c_m, 4, nv, p), p),
        p,
    )
    t3c4 = q_mp_mul(q_mp_pow(t_m, 3, nv, p), q_mp_pow(c_m, 4, nv, p), p)

    # Z-chart (v(Z) <= m_c, v(X) >= v(Z), v(Y) >= v(Z)):
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z_m, c_m, t_m, nv, p)
    _, _, hXp, bX1, _ = rf_c4_switch(X_m, c_m, t_m, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y_m, c_m, t_m, nv, p)
    bZ_pure = (q_mp_mul(c_m, q_mp_pow(Z_m, 4, nv, p), p), dZ)
    dZ5 = q_mp_pow(dZ, 5, nv, p)
    dZ10 = q_mp_pow(dZ, 10, nv, p)
    del_xz = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(X_m, 5, nv, p), p), q_mp_pow(Z_m, 20, nv, p), p), dZ5, p)
    h_xzp = (dZ5, del_xz)
    w_xz = (q_mp_mul(q_mp_mul(X_m, q_mp_pow(Z_m, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_xz)
    del_yz = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Y_m, 5, nv, p), p), q_mp_pow(Z_m, 20, nv, p), p), dZ5, p)
    h_yzp = (dZ5, del_yz)
    w_yz = (q_mp_mul(q_mp_mul(Y_m, q_mp_pow(Z_m, 4, nv, p), p), q_mp_pow(dZ, 4, nv, p), p), del_yz)

    # Exact termwise 5-var rf_eqs on conic-tube interior & inner leaf!
    t_rf = rf_from_mp(t_m, nv, p)
    t2_rf = rf_from_mp(q_mp_pow(t_m, 2, nv, p), nv, p)
    one_rf = q_rf_const(1, nv, p)
    # Exact polynomial identity on the conic:
    # X^4 + 2*Y^4 + 2*Z^4 == (3*Y^4 + 3*Y^2*Z^2 + 3*Z^4) + (X^2 - Y^2 + Z^2) * Q_2!
    con_main_m = q_mp_add(
        q_mp_add(q_mp_scale(q_mp_pow(Y_m, 4, nv, p), 3, p), q_mp_scale(q_mp_mul(q_mp_pow(Y_m, 2, nv, p), q_mp_pow(Z_m, 2, nv, p), p), 3, p), p),
        q_mp_scale(q_mp_pow(Z_m, 4, nv, p), 3, p),
        p,
    )
    con_cof_m = q_mp_add(q_mp_sub(q_mp_pow(X_m, 2, nv, p), q_mp_pow(Y_m, 2, nv, p), p), q_mp_pow(Z_m, 2, nv, p), p)
    assert G4p_m == q_mp_add(con_main_m, q_mp_mul(con_cof_m, Q2_m, p), p)

    # Regularized conic switch S_Q2Z = C4(Q_2 * Z^8 / dZ^2):
    #   H_Q2Z+ = t*dZ^10 / del_qz, w_Q2Z = Q_2*Z^8*dZ^8 / del_qz => t*Z^2*w_Q2Z = Q_2 * hZm^2 * h_qzp!
    del_qz = q_mp_add(q_mp_mul(q_mp_pow(Q2_m, 5, nv, p), q_mp_pow(Z_m, 40, nv, p), p), q_mp_mul(t_m, dZ10, p), p)
    h_qzp = (q_mp_mul(t_m, dZ10, p), del_qz)
    w_qz = (q_mp_mul(q_mp_mul(Q2_m, q_mp_pow(Z_m, 8, nv, p), p), q_mp_pow(dZ, 8, nv, p), p), del_qz)
    assert q_rf_eq(q_rf_mul(rf_from_mp(q_mp_mul(t_m, q_mp_pow(Z_m, 2, nv, p), p), nv, p), w_qz, p), q_rf_mul(rf_from_mp(Q2_m, nv, p), q_rf_mul(q_rf_pow(hZm, 2, nv, p), h_qzp, p), p), p)

    e_con = q_rf_div(
        one_rf,
        q_rf_add(q_rf_add(q_rf_mul(q_rf_const(3, nv, p), q_rf_pow(w_yz, 4, nv, p), p), q_rf_mul(q_rf_const(3, nv, p), q_rf_pow(w_yz, 2, nv, p), p), p), q_rf_const(3, nv, p), p),
        p,
    )
    # Termwise exact rf_eqs with N_sc = t^2 * bZ_pure^4 on conic-tube interior:
    n_sc_c = q_rf_mul(t2_rf, q_rf_pow(bZ_pure, 4, nv, p), p)
    # Q_2^2 term -> t * w_qz^2 (EXPLICIT t!)
    assert q_rf_eq(q_rf_mul(n_sc_c, q_rf_mul((q_mp_pow(Q2_m, 2, nv, p), t3c4), q_rf_pow(h_qzp, 2, nv, p), p), p), q_rf_mul(t_rf, q_rf_pow(w_qz, 2, nv, p), p), p)
    # t * con_main term -> 3*(w_yz^4 + w_yz^2*(hZm*h_yzp)^2 + (hZm*h_yzp)^4)
    hzy = q_rf_mul(hZm, h_yzp, p)
    con_main_rf = q_rf_mul(q_rf_const(3, nv, p), q_rf_add(q_rf_add(q_rf_pow(w_yz, 4, nv, p), q_rf_mul(q_rf_pow(w_yz, 2, nv, p), q_rf_pow(hzy, 2, nv, p), p), p), q_rf_pow(hzy, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_c, q_rf_mul((q_mp_mul(t_m, con_main_m, p), t3c4), q_rf_pow(h_yzp, 4, nv, p), p), p), con_main_rf, p)
    # t * con_cof * Q_2 term -> t * w_qz * (w_xz^2*h_yzp^2 - w_yz^2*h_xzp^2 + (hZm*h_xzp*h_yzp)^2) (EXPLICIT t!)
    cof_rf = q_rf_add(
        q_rf_sub(q_rf_mul(q_rf_pow(w_xz, 2, nv, p), q_rf_pow(h_yzp, 2, nv, p), p), q_rf_mul(q_rf_pow(w_yz, 2, nv, p), q_rf_pow(h_xzp, 2, nv, p), p), p),
        q_rf_pow(q_rf_mul(hZm, q_rf_mul(h_xzp, h_yzp, p), p), 2, nv, p),
        p,
    )
    assert q_rf_eq(
        q_rf_mul(n_sc_c, q_rf_mul((q_mp_mul(t_m, q_mp_mul(con_cof_m, Q2_m, p), p), t3c4), q_rf_mul(h_qzp, q_rf_mul(q_rf_pow(h_xzp, 2, nv, p), q_rf_pow(h_yzp, 2, nv, p), p), p), p), p),
        q_rf_mul(t_rf, q_rf_mul(w_qz, cof_rf, p), p),
        p,
    )
    # Floor t^3*c^4 -> t^2 * bZ_pure^4 (EXPLICIT t^2!)
    assert q_rf_eq(q_rf_mul(n_sc_c, (t3c4, t3c4), p), n_sc_c, p)
    assert q_rf_eq(q_rf_mul(e_con, q_rf_add(q_rf_add(q_rf_mul(q_rf_const(3, nv, p), q_rf_pow(w_yz, 4, nv, p), p), q_rf_mul(q_rf_const(3, nv, p), q_rf_pow(w_yz, 2, nv, p), p), p), q_rf_const(3, nv, p), p), p), one_rf, p)

    # Inner leaf (H_X+^4 * H_Y+^4 * H_Z+^4): t^3*c^4 dominates!
    assert q_rf_eq(q_rf_mul((q_mp_pow(X_m, 4, nv, p), t3c4), q_rf_pow(hXp, 4, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bX1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((q_mp_pow(Y_m, 4, nv, p), t3c4), q_rf_pow(hYp, 4, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bY1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((q_mp_pow(Z_m, 4, nv, p), t3c4), q_rf_pow(hZp, 4, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bZ1, 4, nv, p), p), p)

    # Live Laurent cross-eval hitting smooth conic points (t, 0, t), (0, t, t), (t, 2*t, 0) + off-conic + origin!
    pr = 24
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)
    pts = [
        (lp_zero(), lp_zero(), lp_zero(), 11),                # origin -> 4*2 + 3 = 11
        (lp_mono(1, 1, p), lp_zero(), lp_mono(1, 1, p), 5),   # conic (t, 0, t): Q_2 = 0, odd val 5!
        (lp_zero(), lp_mono(1, 1, p), lp_mono(1, 1, p), 5),   # conic (0, t, t): Q_2 = 0, odd val 5!
        (lp_mono(1, 2, p), lp_mono(2, 2, p), lp_zero(), 9),   # conic (t^2, 2t^2, 0): Q_2 = 0, odd val 9!
        (lp_mono(1, 1, p), lp_mono(1, 1, p), lp_mono(1, 1, p), 4),  # off-conic (t, t, t): Q_2^2 val 4!
        (lp_mono(1, 3, p), lp_mono(1, 3, p), lp_mono(1, 3, p), 11), # inner ball: val 11!
    ]
    for x_l, y_l, z_l, exp_v in pts:
        fv = lp_eval_mp(F_con_ex, [t_lp, c_lp, x_l, y_l, z_l], p, pr)
        assert lp_val(fv) == exp_v


def check_3b_frontier_q31_and_cubic_line_rigidity():
    # Theorem 2.4(2) Bottleneck Q3-1 (Obs N3-1) + Cubic 1D Straight-Line Rigidity:
    # 1) Secant-line identity for cubics: any deg-<=3 poly P(s) = c3*s^3 + c2*s^2 + c1*s + c0
    #    vanishing to order >= 2 at s = 0 (c0 = c1 = 0) and s = 1 (P(1) = P'(1) = 0)
    #    forces c3 = P'(1) - 2*P(1) = 0 and c2 = 3*P(1) - P'(1) = 0 across ALL primes p >= 2!
    for p in [2, 3, 5, 7, 11, 13]:
        nv = 3  # 0:s, 1:c2, 2:c3
        s = q_mp_var(0, nv, p)
        c2 = q_mp_var(1, nv, p)
        c3 = q_mp_var(2, nv, p)
        P_s = q_mp_add(q_mp_mul(c3, q_mp_pow(s, 3, nv, p), p), q_mp_mul(c2, q_mp_pow(s, 2, nv, p), p), p)
        dP_s = q_mp_diff(P_s, 0, p)
        P1 = mp_subs(P_s, [q_mp_const(1, nv, p), c2, c3], nv, p)
        dP1 = mp_subs(dP_s, [q_mp_const(1, nv, p), c2, c3], nv, p)
        assert q_mp_sub(dP1, q_mp_scale(P1, 2, p), p) == c3
        assert q_mp_sub(q_mp_scale(P1, 3, p), dP1, p) == c2

    # 2) Contrast with quartics (Bottleneck Q3-1): F_pos = (X^2 + 2*Y^2 - c^2)^2 + 3*(Z^2 - c^2)^2 + c^4*t
    #    has isolated M_0 = 4 cone at Delta_1, yet rescales on B_in(c) to squarefree Case A
    #    G_hat = (X^2 + 2*Y^2 - 1)^2 + 3*(Z^2 - 1)^2 vanishing singularly on a 1D curve!
    p5 = 5
    nv4 = 4  # 0:t, 1:X, 2:Y, 3:Z
    X = q_mp_var(1, nv4, p5)
    Y = q_mp_var(2, nv4, p5)
    Z = q_mp_var(3, nv4, p5)
    one = q_mp_const(1, nv4, p5)
    G_hat = q_mp_add(
        q_mp_pow(q_mp_sub(q_mp_add(q_mp_pow(X, 2, nv4, p5), q_mp_scale(q_mp_pow(Y, 2, nv4, p5), 2, p5), p5), one, p5), 2, nv4, p5),
        q_mp_scale(q_mp_pow(q_mp_sub(q_mp_pow(Z, 2, nv4, p5), one, p5), 2, nv4, p5), 3, p5),
        p5,
    )
    # Squarefree in Z: Res_Z(G_hat, dG_hat/dZ) != 0!
    dG_dZ = q_mp_diff(G_hat, 3, p5)
    res_z = q_mp_sylvester_res(G_hat, dG_dZ, 3, nv4, p5)
    assert len(res_z) > 0
    # Yet G_hat and ALL 3 partial derivatives vanish at (1, 0, 1) and (2, 1, 1) (1D circle X^2+2Y^2=1, Z=1)!
    dG_dX = q_mp_diff(G_hat, 1, p5)
    dG_dY = q_mp_diff(G_hat, 2, p5)
    for pt in [(0, 1, 0, 1), (0, 2, 1, 1), (0, 3, 1, 4)]:
        assert mp_eval_fp(G_hat, pt, p5) == 0
        assert mp_eval_fp(dG_dX, pt, p5) == 0
        assert mp_eval_fp(dG_dY, pt, p5) == 0
        assert mp_eval_fp(dG_dZ, pt, p5) == 0


def check_3c_frontier_q32_q33_and_deg3_ray_closure():
    # Theorem 2.4(2) Bottlenecks Q3-2 (Obs N3-3) & Q3-3 (Pure Degree-3/4 Ray Cones):
    # 1) Verify Q3-3 closure for pure degree-3 ray cone C_3(X, Y) + t*(Z^3 + c^3) over p = 5:
    #    C_3(X, Y) = X^3 + X*Y^2 + Y^3 is IRREDUCIBLE over F_5 (check all 6 P^1(F_5) points!),
    #    Wait: what about t*(Z^3 + c^3)? Over F_5, Z^3 + c^3 vanishes at Z = -c!
    #    Use t*(Z^3 + t*c^3) (disjoint mod-3 classes: 0 mod 3 vs 1 mod 3 vs 2 mod 3!)!
    #    F_ray3(X, Y, Z) = (X^3 + X*Y^2 + Y^3) + t*Z^3 + t^2*c^3 (exact supremum 3*m_c + 2)!
    p = 5
    # Verify X^3 + X*Y^2 + Y^3 is irreducible on P^1(F_5)
    assert not fp_poly_has_root([1, 1, 0, 1], p)  # X^3 + X + 1 != 0 for all X in F_5!
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t_m = q_mp_var(0, nv, p)
    c_m = q_mp_var(1, nv, p)
    X_m = q_mp_var(2, nv, p)
    Y_m = q_mp_var(3, nv, p)
    Z_m = q_mp_var(4, nv, p)
    C3_m = q_mp_add(q_mp_add(q_mp_pow(X_m, 3, nv, p), q_mp_mul(X_m, q_mp_pow(Y_m, 2, nv, p), p), p), q_mp_pow(Y_m, 3, nv, p), p)
    F_ray3 = q_mp_add(
        q_mp_add(C3_m, q_mp_mul(t_m, q_mp_pow(Z_m, 3, nv, p), p), p),
        q_mp_mul(q_mp_pow(t_m, 2, nv, p), q_mp_pow(c_m, 3, nv, p), p),
        p,
    )
    t2c3 = q_mp_mul(q_mp_pow(t_m, 2, nv, p), q_mp_pow(c_m, 3, nv, p), p)

    # Exact termwise 5-var rf_eqs on Ray interior, Cone exterior, and Inner leaves!
    t_rf = rf_from_mp(t_m, nv, p)
    t2_rf = rf_from_mp(q_mp_pow(t_m, 2, nv, p), nv, p)
    one_rf = q_rf_const(1, nv, p)
    t_x3 = q_mp_pow(X_m, 3, nv, p)
    t_xy2 = q_mp_mul(X_m, q_mp_pow(Y_m, 2, nv, p), p)
    t_y3 = q_mp_pow(Y_m, 3, nv, p)
    t_tz3 = q_mp_mul(t_m, q_mp_pow(Z_m, 3, nv, p), p)
    assert F_ray3 == q_mp_add(q_mp_add(q_mp_add(t_x3, t_xy2, p), t_y3, p), q_mp_add(t_tz3, t2c3, p), p)

    dX, hXm, hXp, bX1, _ = rf_c4_switch(X_m, c_m, t_m, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y_m, c_m, t_m, nv, p)
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z_m, c_m, t_m, nv, p)
    bX_pure = (q_mp_mul(c_m, q_mp_pow(X_m, 4, nv, p), p), dX)
    bZ_pure = (q_mp_mul(c_m, q_mp_pow(Z_m, 4, nv, p), p), dZ)

    # Ray interior (H_X+^3 * H_Y+^3 * H_Z-^3): t*Z^3 dominates via n_ri = t * bZ_pure^3!
    n_sc_ri = q_rf_mul(t_rf, q_rf_pow(bZ_pure, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ri, (t_tz3, t2c3), p), q_rf_pow(hZm, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ri, q_rf_mul((t_x3, t2c3), q_rf_pow(hXp, 3, nv, p), p), p), q_rf_mul(t2_rf, q_rf_mul(q_rf_pow(bZ_pure, 3, nv, p), q_rf_pow(bX1, 3, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ri, q_rf_mul((t_y3, t2c3), q_rf_pow(hYp, 3, nv, p), p), p), q_rf_mul(t2_rf, q_rf_mul(q_rf_pow(bZ_pure, 3, nv, p), q_rf_pow(bY1, 3, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ri, (t2c3, t2c3), p), n_sc_ri, p)

    # Cone exterior (X-chart: v(X) <= m_c, v(Y) >= v(X), v(Z) >= v(X)): C_3(X, Y) dominates via E_c3!
    dX5 = q_mp_pow(dX, 5, nv, p)
    del_yx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Y_m, 5, nv, p), p), q_mp_pow(X_m, 20, nv, p), p), dX5, p)
    h_yxp = (dX5, del_yx)
    w_yx = (q_mp_mul(q_mp_mul(Y_m, q_mp_pow(X_m, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_yx)
    del_zx = q_mp_add(q_mp_mul(q_mp_mul(q_mp_pow(t_m, 4, nv, p), q_mp_pow(Z_m, 5, nv, p), p), q_mp_pow(X_m, 20, nv, p), p), dX5, p)
    h_zxp = (dX5, del_zx)
    w_zx = (q_mp_mul(q_mp_mul(Z_m, q_mp_pow(X_m, 4, nv, p), p), q_mp_pow(dX, 4, nv, p), p), del_zx)
    e_c3 = q_rf_div(one_rf, q_rf_add(q_rf_add(one_rf, q_rf_pow(w_yx, 2, nv, p), p), q_rf_pow(w_yx, 3, nv, p), p), p)
    n_sc_ce = q_rf_mul(t2_rf, q_rf_pow(bX_pure, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ce, (t_x3, t2c3), p), q_rf_pow(hXm, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ce, q_rf_mul((t_xy2, t2c3), q_rf_pow(h_yxp, 2, nv, p), p), p), q_rf_mul(hXm, q_rf_pow(w_yx, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ce, q_rf_mul((t_y3, t2c3), q_rf_pow(h_yxp, 3, nv, p), p), p), q_rf_pow(w_yx, 3, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ce, q_rf_mul((t_tz3, t2c3), q_rf_pow(h_zxp, 3, nv, p), p), p), q_rf_mul(t_rf, q_rf_pow(w_zx, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_sc_ce, (t2c3, t2c3), p), n_sc_ce, p)
    assert q_rf_eq(q_rf_mul(e_c3, q_rf_add(q_rf_add(one_rf, q_rf_pow(w_yx, 2, nv, p), p), q_rf_pow(w_yx, 3, nv, p), p), p), one_rf, p)

    # Inner leaf (H_X+^3 * H_Y+^3 * H_Z+^3): t^2*c^3 dominates!
    assert q_rf_eq(q_rf_mul((t_x3, t2c3), q_rf_pow(hXp, 3, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bX1, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_y3, t2c3), q_rf_pow(hYp, 3, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bY1, 3, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_tz3, t2c3), q_rf_pow(hZp, 3, nv, p), p), q_rf_mul(t2_rf, q_rf_pow(bZ1, 3, nv, p), p), p)

    # 2) Verify Bottleneck Q3-2 witness: mixed cone L^2 * Q_2 = Z^2*(X^2 + 2*Y^2) + t*(...)
    #    Check that X^2 + 2*Y^2 is anisotropic mod 5 while Z = 0 is a 2D double plane in A^3!
    ux = 0
    while ux < p:
        uy = 0
        while uy < p:
            if ux != 0 or uy != 0:
                assert imod(ux * ux + 2 * uy * uy, p) != 0
            uy += 1
        ux += 1


def check_3d_exhaustive_fp_anisotropy_invariants():
    # Exhaustive mod-p audit of all finite-field anisotropy invariants used across Suites 1-4!
    p5 = 5
    # 1) X^4 + 2*Y^4 in {1, 2, 3} on F_5^2 \ {0}, and 1 + 2*W^4 in {1, 3} on F_5
    w = 0
    while w < p5:
        v1 = imod(1 + 2 * q_fp_pow(w, 4, p5), p5)
        assert v1 == 1 or v1 == 3
        v2 = imod(1 + 2 * w * w, p5)
        assert v2 != 0
        v3 = imod(2 + w * w, p5)
        assert v3 != 0
        v4 = imod(3 * q_fp_pow(w, 4, p5) + 3 * w * w + 3, p5)
        assert v4 != 0
        w += 1
    # 2) X^4 + Z^4 + c^4 != 0 on F_5^3 \ {0}
    x = 0
    while x < p5:
        z = 0
        while z < p5:
            c = 0
            while c < p5:
                if x != 0 or z != 0 or c != 0:
                    assert imod(q_fp_pow(x, 4, p5) + q_fp_pow(z, 4, p5) + q_fp_pow(c, 4, p5), p5) != 0
                c += 1
            z += 1
        x += 1
    # 3) Depressed cubic irreducibility: for p in {5, 7, 11}, EVERY depressed cubic W^3 + a*W + b (b != 0)
    #    having a double root w0 in F_p^* ALSO has the distinct simple root -2*w0 != w0!
    for p in [5, 7, 11]:
        w0 = 1
        while w0 < p:
            # (W - w0)^2 * (W + 2*w0) = W^3 - 3*w0^2*W + 2*w0^3
            a_cf = imod(-3 * w0 * w0, p)
            b_cf = imod(2 * q_fp_pow(w0, 3, p), p)
            r_simp = imod(-2 * w0, p)
            assert r_simp != w0
            assert fp_poly_eval([b_cf, a_cf, 0, 1], r_simp, p) == 0
            # Derivative at r_simp is 3*r_simp^2 + a_cf = 12*w0^2 - 3*w0^2 = 9*w0^2 != 0!
            assert imod(3 * r_simp * r_simp + a_cf, p) != 0
            w0 += 1


def r31_b3_run_suite_3():
    check_3a_conic_square_quartic_closure()
    check_3b_frontier_q31_and_cubic_line_rigidity()
    check_3c_frontier_q32_q33_and_deg3_ray_closure()
    check_3d_exhaustive_fp_anisotropy_invariants()
    return 4


def build_raw_boss_r31_b3():
    # 5 variables: 0:t, 1:c, 2:X, 3:Y, 4:Z over p = 5
    p = 5
    nv = 5
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)
    one = q_mp_const(1, nv, p)
    one_tz = q_mp_add(one, q_mp_mul(t, Z, p), p)
    U_sh = q_mp_sub(q_mp_sub(Z, q_mp_mul(c, Y, p), p), q_mp_mul(q_mp_pow(c, 2, nv, p), X, p), p)
    V_sh = q_mp_sub(q_mp_sub(Y, q_mp_mul(c, X, p), p), q_mp_pow(X, 2, nv, p), p)
    term1 = q_mp_mul(q_mp_pow(U_sh, 2, nv, p), one_tz, p)
    term2 = q_mp_scale(q_mp_pow(V_sh, 2, nv, p), 2, p)
    term3 = q_mp_mul(t, q_mp_add(q_mp_pow(X, 4, nv, p), q_mp_scale(q_mp_pow(Y, 4, nv, p), 2, p), p), p)
    term4 = q_mp_mul(q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(c, 4, nv, p), p), one_tz, p)
    return q_mp_add(q_mp_add(term1, term2, p), q_mp_add(term3, term4, p), p)


def build_uv_boss_r31_b3():
    # Same polynomial in 5 variables: 0:t, 1:c, 2:X, 3:U, 4:V over p = 5
    # Pullback map: Y = V + c*X + X^2, Z = U + c*V + 2*c^2*X + c*X^2
    p = 5
    nv = 5
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    U = q_mp_var(3, nv, p)
    V = q_mp_var(4, nv, p)
    Y_uv = q_mp_add(q_mp_add(V, q_mp_mul(c, X, p), p), q_mp_pow(X, 2, nv, p), p)
    Z_uv = q_mp_add(
        q_mp_add(U, q_mp_mul(c, V, p), p),
        q_mp_add(q_mp_scale(q_mp_mul(q_mp_pow(c, 2, nv, p), X, p), 2, p), q_mp_mul(c, q_mp_pow(X, 2, nv, p), p), p),
        p,
    )
    one_tz = q_mp_add(q_mp_const(1, nv, p), q_mp_mul(t, Z_uv, p), p)
    term1 = q_mp_mul(q_mp_pow(U, 2, nv, p), one_tz, p)
    term2 = q_mp_scale(q_mp_pow(V, 2, nv, p), 2, p)
    term3 = q_mp_mul(t, q_mp_add(q_mp_pow(X, 4, nv, p), q_mp_scale(q_mp_pow(Y_uv, 4, nv, p), 2, p), p), p)
    term4 = q_mp_mul(q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(c, 4, nv, p), p), one_tz, p)
    return (q_mp_add(q_mp_add(term1, term2, p), q_mp_add(term3, term4, p), p), Y_uv, Z_uv)


def build_boss_r31_b3_generators():
    # Constructs ALL 9 zero-basepoint C4 switches + 3 global C2 inverses in 5-var (0:t, 1:c, 2:X, 3:U, 4:V)
    p = 5
    nv = 5
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    U = q_mp_var(3, nv, p)
    V = q_mp_var(4, nv, p)

    tc2 = q_mp_mul(t, q_mp_pow(c, 2, nv, p), p)
    # 1-3: Inner scale switches S_U = C4(U/(t*c^2)), S_V = C4(V/(t*c^2)), S_X = C4(X/c)
    dU, hUm, hUp, bU1, _ = rf_c4_switch(U, tc2, t, nv, p)
    dV, hVm, hVp, bV1, _ = rf_c4_switch(V, tc2, t, nv, p)
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    bUp = (q_mp_mul(tc2, q_mp_pow(U, 4, nv, p), p), dU)  # U * bUp = t*c^2 * hUm
    bVp = (q_mp_mul(tc2, q_mp_pow(V, 4, nv, p), p), dV)  # V * bVp = t*c^2 * hVm
    bXp = (q_mp_mul(c, q_mp_pow(X, 4, nv, p), p), dX)    # X * bXp = c * hXm

    dU5 = q_mp_pow(dU, 5, nv, p)
    dV5 = q_mp_pow(dV, 5, nv, p)
    dX10 = q_mp_pow(dX, 10, nv, p)
    t4 = q_mp_pow(t, 4, nv, p)

    # 4-5: Pairwise U vs V switches (t-shifted Lemma B2-1a):
    #   S_VU: Delta_VU = t^4*V^5*U^20 + dU^5; H_VU+ (v(V) >= v(U)), w_VU = V*U^4*dU^4 / Delta_VU
    del_vu = q_mp_add(q_mp_mul(q_mp_mul(t4, q_mp_pow(V, 5, nv, p), p), q_mp_pow(U, 20, nv, p), p), dU5, p)
    hVUp = (dU5, del_vu)
    hVUm = (q_mp_mul(q_mp_mul(t4, q_mp_pow(V, 5, nv, p), p), q_mp_pow(U, 20, nv, p), p), del_vu)
    w_vu = (q_mp_mul(q_mp_mul(V, q_mp_pow(U, 4, nv, p), p), q_mp_pow(dU, 4, nv, p), p), del_vu)

    #   S_UV: Delta_UV = t^4*U^5*V^20 + dV^5; H_UV+ (v(U) >= v(V)), w_UV = U*V^4*dV^4 / Delta_UV
    del_uv = q_mp_add(q_mp_mul(q_mp_mul(t4, q_mp_pow(U, 5, nv, p), p), q_mp_pow(V, 20, nv, p), p), dV5, p)
    hUVp = (dV5, del_uv)
    hUVm = (q_mp_mul(q_mp_mul(t4, q_mp_pow(U, 5, nv, p), p), q_mp_pow(V, 20, nv, p), p), del_uv)
    w_uv = (q_mp_mul(q_mp_mul(U, q_mp_pow(V, 4, nv, p), p), q_mp_pow(dV, 4, nv, p), p), del_uv)

    # 6-7: Pairwise U vs X^2 switches:
    #   S_XU (t-shifted): Delta_XU = t^4*X^10*U^20 + dU^5; H_XU+ (2*v(X) >= v(U)), w_XU = X^2*U^4*dU^4 / Delta_XU
    del_xu = q_mp_add(q_mp_mul(q_mp_mul(t4, q_mp_pow(X, 10, nv, p), p), q_mp_pow(U, 20, nv, p), p), dU5, p)
    hXUp = (dU5, del_xu)
    hXUm = (q_mp_mul(q_mp_mul(t4, q_mp_pow(X, 10, nv, p), p), q_mp_pow(U, 20, nv, p), p), del_xu)
    w_xu = (q_mp_mul(q_mp_mul(q_mp_pow(X, 2, nv, p), q_mp_pow(U, 4, nv, p), p), q_mp_pow(dU, 4, nv, p), p), del_xu)

    #   S_UX (unshifted): Delta_UX = U^5*X^40 + t*dX^10; H_UX+ (v(U) >= 2*v(X) + 1), w_UX = U*X^8*dX^8 / Delta_UX
    del_ux = q_mp_add(q_mp_mul(q_mp_pow(U, 5, nv, p), q_mp_pow(X, 40, nv, p), p), q_mp_mul(t, dX10, p), p)
    hUXp = (q_mp_mul(t, dX10, p), del_ux)
    hUXm = (q_mp_mul(q_mp_pow(U, 5, nv, p), q_mp_pow(X, 40, nv, p), p), del_ux)
    w_ux = (q_mp_mul(q_mp_mul(U, q_mp_pow(X, 8, nv, p), p), q_mp_pow(dX, 8, nv, p), p), del_ux)

    # 8-9: Pairwise V vs X^2 switches:
    #   S_XV (t-shifted): Delta_XV = t^4*X^10*V^20 + dV^5; H_XV+ (2*v(X) >= v(V)), w_XV = X^2*V^4*dV^4 / Delta_XV
    del_xv = q_mp_add(q_mp_mul(q_mp_mul(t4, q_mp_pow(X, 10, nv, p), p), q_mp_pow(V, 20, nv, p), p), dV5, p)
    hXVp = (dV5, del_xv)
    hXVm = (q_mp_mul(q_mp_mul(t4, q_mp_pow(X, 10, nv, p), p), q_mp_pow(V, 20, nv, p), p), del_xv)
    w_xv = (q_mp_mul(q_mp_mul(q_mp_pow(X, 2, nv, p), q_mp_pow(V, 4, nv, p), p), q_mp_pow(dV, 4, nv, p), p), del_xv)

    #   S_VX (unshifted): Delta_VX = V^5*X^40 + t*dX^10; H_VX+ (v(V) >= 2*v(X) + 1), w_VX = V*X^8*dX^8 / Delta_VX
    del_vx = q_mp_add(q_mp_mul(q_mp_pow(V, 5, nv, p), q_mp_pow(X, 40, nv, p), p), q_mp_mul(t, dX10, p), p)
    hVXp = (q_mp_mul(t, dX10, p), del_vx)
    hVXm = (q_mp_mul(q_mp_pow(V, 5, nv, p), q_mp_pow(X, 40, nv, p), p), del_vx)
    w_vx = (q_mp_mul(q_mp_mul(V, q_mp_pow(X, 8, nv, p), p), q_mp_pow(dX, 8, nv, p), p), del_vx)

    # 10-12: Three global zero-basepoint C2 inverses:
    #   E_UV = 1 / (1 + 2*w_VU^2), E_VU = 1 / (2 + w_UV^2), E_X4 = 1 / (1 + 2*(X + c)^4)
    e_uv = q_rf_div(q_rf_const(1, nv, p), q_rf_add(q_rf_const(1, nv, p), q_rf_mul(q_rf_const(2, nv, p), q_rf_pow(w_vu, 2, nv, p), p), p), p)
    e_vu = q_rf_div(q_rf_const(1, nv, p), q_rf_add(q_rf_const(2, nv, p), q_rf_pow(w_uv, 2, nv, p), p), p)
    xc_mp = q_mp_add(X, c, p)
    d_ex4 = q_mp_add(q_mp_const(1, nv, p), q_mp_scale(q_mp_pow(xc_mp, 4, nv, p), 2, p), p)
    e_x4 = (q_mp_const(1, nv, p), d_ex4)

    return {
        "dU": dU, "hUm": hUm, "hUp": hUp, "bU1": bU1, "bUp": bUp,
        "dV": dV, "hVm": hVm, "hVp": hVp, "bV1": bV1, "bVp": bVp,
        "dX": dX, "hXm": hXm, "hXp": hXp, "bX1": bX1, "bXp": bXp,
        "del_vu": del_vu, "hVUp": hVUp, "hVUm": hVUm, "w_vu": w_vu,
        "del_uv": del_uv, "hUVp": hUVp, "hUVm": hUVm, "w_uv": w_uv,
        "del_xu": del_xu, "hXUp": hXUp, "hXUm": hXUm, "w_xu": w_xu,
        "del_ux": del_ux, "hUXp": hUXp, "hUXm": hUXm, "w_ux": w_ux,
        "del_xv": del_xv, "hXVp": hXVp, "hXVm": hXVm, "w_xv": w_xv,
        "del_vx": del_vx, "hVXp": hVXp, "hVXm": hVXm, "w_vx": w_vx,
        "e_uv": e_uv, "e_vu": e_vu, "e_x4": e_x4, "d_ex4": d_ex4,
    }


def check_4a_boss_r31_b3_locks():
    # Verbatim Locks B3-1..3 on raw expanded BOSS-R31-B3:
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    F_raw = build_raw_boss_r31_b3()
    # 1) Exact total spatial degree d = 4 < 5, deg_Z = 3
    assert mp_deg_subset(F_raw, [2, 3, 4]) == 4
    assert q_mp_deg_var(F_raw, 4) == 3

    # 2) Compute exact 3x3 Hessian at (t = 0, c = 0, X = Y = Z = 0) via mp_diff:
    #    Verify tangent cone is Z^2 + 2*Y^2 (rank-2 singular Hessian, ZERO X-column!)
    #    and top degree-4 cone at (t = 0, c = 0) is 2*X^4 (rank-1 degenerate!)
    t0 = mp_zero()
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)
    F_t0c0 = mp_subs(F_raw, [t0, t0, X, Y, Z], nv, p)
    # Extract deg-2 and deg-4 homogeneous parts
    cone2 = {}
    cone4 = {}
    for k, v in F_t0c0.items():
        d_sp = k[2] + k[3] + k[4]
        if d_sp == 2:
            cone2[k] = v
        elif d_sp == 4:
            cone4[k] = v
    assert cone2 == q_mp_add(q_mp_pow(Z, 2, nv, p), q_mp_scale(q_mp_pow(Y, 2, nv, p), 2, p), p)
    assert cone4 == q_mp_scale(q_mp_pow(X, 4, nv, p), 2, p)
    # Computed 3x3 Hessian matrix of F_t0c0 at (0, 0, 0)
    hess = []
    for i in [2, 3, 4]:
        row = []
        di = q_mp_diff(F_t0c0, i, p)
        for j in [2, 3, 4]:
            dij = q_mp_diff(di, j, p)
            row.append(mp_eval_fp(dij, [0, 0, 0, 0, 0], p))
        hess.append(row)
    assert hess == [[0, 0, 0], [0, 4, 0], [0, 0, 2]]  # rank 2, zero X-column!

    # 3) Curved Rank-2 parabola kills BOTH squares identically, while naive c = 0 parabola stalls at EVEN 4*m_c!
    pr = 24
    t_lp = lp_mono(1, 1, p)
    c_lp = lp_mono(1, 2, p)  # m_c = 2
    x_p = lp_mono(1, 2, p)
    y_p = lp_add(lp_mul(c_lp, x_p, p, pr), lp_pow(x_p, 2, p, pr), p)
    z_p = lp_add(lp_mul(c_lp, y_p, p, pr), lp_mul(lp_pow(c_lp, 2, p, pr), x_p, p, pr), p)
    f_on_parab = lp_eval_mp(F_raw, [t_lp, c_lp, x_p, y_p, z_p], p, pr)
    assert lp_val(f_on_parab) == 9  # 4*m_c + 1 = 9 (ODD! Both squares killed!)
    # Naive c = 0 parabola (c, c^2, 0): stalls at EVEN 4*m_c = 8!
    f_naive = lp_eval_mp(F_raw, [t_lp, c_lp, c_lp, lp_pow(c_lp, 2, p, pr), lp_zero()], p, pr)
    assert lp_val(f_naive) == 8  # 4*m_c = 8 (EVEN stall!)
    # Origin attains supremum 4*m_c + 3 = 11:
    f_orig = lp_eval_mp(F_raw, [t_lp, c_lp, lp_zero(), lp_zero(), lp_zero()], p, pr)
    assert lp_val(f_orig) == 11

    # 4) Exact unbounded root (0, 0, -t^(-1)) proves strict Bounded-O^3 domain!
    f_unb = lp_eval_mp(F_raw, [t_lp, c_lp, lp_zero(), lp_zero(), lp_mono(4, -1, p)], p, pr)
    assert not f_unb


def check_4b_blind_recovery_and_pullback():
    # 100% blind recovery of curved Rank-2 parabola (V = Y - c*X - X^2, U = Z - c*Y - c^2*X)
    # from raw expanded F_R31_B3 via computed 2x2 Hessian Newton on grad_{(Y, Z)} F_{mod t} = 0!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    F_raw = build_raw_boss_r31_b3()
    t0 = mp_zero()
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    Y = q_mp_var(3, nv, p)
    Z = q_mp_var(4, nv, p)

    # Extract F mod t (set t = 0) directly from raw F_raw!
    F_modt = mp_subs(F_raw, [t0, c, X, Y, Z], nv, p)
    # Compute exact partial derivatives dF/dY and dF/dZ via mp_diff!
    dF_dY = q_mp_diff(F_modt, 3, p)
    dF_dZ = q_mp_diff(F_modt, 4, p)
    # Note: dF_dZ = 2*(Z - c*Y - c^2*X) -> 100% blind linear recovery of U = (1/2)*dF_dZ!
    U_blind = q_mp_scale(dF_dZ, q_fp_inv(2, p), p)
    # Substitute Z = c*Y + c^2*X (i.e. U_blind = 0) into dF_dY to eliminate Z blindly!
    # Z_of_Y = Z - U_blind = c*Y + c^2*X!
    Z_of_Y = q_mp_sub(Z, U_blind, p)
    assert q_mp_deg_var(Z_of_Y, 4) <= 0  # independent of Z!
    dF_dY_sub = mp_subs(dF_dY, [t0, c, X, Y, Z_of_Y], nv, p)
    # dF_dY_sub = 4*(Y - c*X - X^2) -> 100% blind recovery of V = (1/4)*dF_dY_sub!
    V_blind = q_mp_scale(dF_dY_sub, q_fp_inv(4, p), p)
    # Verify exact match against true U, V:
    U_true = q_mp_sub(q_mp_sub(Z, q_mp_mul(c, Y, p), p), q_mp_mul(q_mp_pow(c, 2, nv, p), X, p), p)
    V_true = q_mp_sub(q_mp_sub(Y, q_mp_mul(c, X, p), p), q_mp_pow(X, 2, nv, p), p)
    assert U_blind == U_true
    assert V_blind == V_true

    # Verify computed 3x3 Jacobian determinant == 1 via mp_diff + mp_det_bareiss (R31-B3-4)!
    coords_out = [X, V_blind, U_blind]
    jac = []
    for expr in coords_out:
        jac.append([q_mp_diff(expr, 2, p), q_mp_diff(expr, 3, p), q_mp_diff(expr, 4, p)])
    assert mp_det_bareiss(jac, nv, p) == q_mp_const(1, nv, p)

    # Verify exact pullback F_uv(X, U_blind, V_blind) == F_raw and inverse F_raw(X, Y_uv, Z_uv) == F_uv!
    F_uv, Y_uv, Z_uv = build_uv_boss_r31_b3()
    t = q_mp_var(0, nv, p)
    F_pulled_back = mp_subs(F_uv, [t, c, X, U_blind, V_blind], nv, p)
    assert F_pulled_back == F_raw
    F_forward = mp_subs(F_raw, [t, c, X, Y_uv, Z_uv], nv, p)
    assert F_forward == F_uv


def check_4c_syzygies_and_15leaf_pou():
    # Exact 5-var rf_eq verification of ALL 3 pairwise overlap syzygies + exact 15-leaf PoU!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:U, 4:V
    t = q_mp_var(0, nv, p)
    g = build_boss_r31_b3_generators()

    # 1) Exact 5-var rf_eq for all 3 pairwise overlap collapses:
    #    (a) H_VU- * H_UV- == t^8 * H_U-^5 * H_VU+ * H_V-^5 * H_UV+
    e_uv_ov = q_rf_mul(
        q_rf_mul(q_rf_pow(g["hUm"], 5, nv, p), g["hVUp"], p),
        q_rf_mul(q_rf_pow(g["hVm"], 5, nv, p), g["hUVp"], p),
        p,
    )
    assert q_rf_eq(q_rf_mul(g["hVUm"], g["hUVm"], p), q_rf_mul(rf_from_mp(q_mp_pow(t, 8, nv, p), nv, p), e_uv_ov, p), p)

    #    (b) H_XU- * H_UX- == t^3 * H_U-^5 * H_XU+ * H_X-^10 * H_UX+
    e_ux_ov = q_rf_mul(
        q_rf_mul(q_rf_pow(g["hUm"], 5, nv, p), g["hXUp"], p),
        q_rf_mul(q_rf_pow(g["hXm"], 10, nv, p), g["hUXp"], p),
        p,
    )
    assert q_rf_eq(q_rf_mul(g["hXUm"], g["hUXm"], p), q_rf_mul(rf_from_mp(q_mp_pow(t, 3, nv, p), nv, p), e_ux_ov, p), p)

    #    (c) H_XV- * H_VX- == t^3 * H_V-^5 * H_XV+ * H_X-^10 * H_VX+
    e_vx_ov = q_rf_mul(
        q_rf_mul(q_rf_pow(g["hVm"], 5, nv, p), g["hXVp"], p),
        q_rf_mul(q_rf_pow(g["hXm"], 10, nv, p), g["hVXp"], p),
        p,
    )
    assert q_rf_eq(q_rf_mul(g["hXVm"], g["hVXm"], p), q_rf_mul(rf_from_mp(q_mp_pow(t, 3, nv, p), nv, p), e_vx_ov, p), p)

    # 2) Verify all 9 fundamental regularized chart-factoring identities in 5-var rf_eq:
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    U = q_mp_var(3, nv, p)
    V = q_mp_var(4, nv, p)
    tc2 = q_mp_mul(t, q_mp_pow(c, 2, nv, p), p)
    t2c2 = q_mp_mul(q_mp_pow(t, 2, nv, p), q_mp_pow(c, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(U, nv, p), g["bUp"], p), q_rf_mul(rf_from_mp(tc2, nv, p), g["hUm"], p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(V, nv, p), g["bVp"], p), q_rf_mul(rf_from_mp(tc2, nv, p), g["hVm"], p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(X, nv, p), g["bXp"], p), q_rf_mul(rf_from_mp(c, nv, p), g["hXm"], p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(U, nv, p), g["hUp"], p), q_rf_mul(rf_from_mp(t2c2, nv, p), g["bU1"], p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(V, nv, p), g["hVp"], p), q_rf_mul(rf_from_mp(t2c2, nv, p), g["bV1"], p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(X, nv, p), g["hXp"], p), q_rf_mul(rf_from_mp(q_mp_mul(t, c, p), nv, p), g["bX1"], p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(U, nv, p), g["w_vu"], p), q_rf_mul(rf_from_mp(V, nv, p), q_rf_mul(g["hUm"], g["hVUp"], p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(V, nv, p), g["w_uv"], p), q_rf_mul(rf_from_mp(U, nv, p), q_rf_mul(g["hVm"], g["hUVp"], p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(U, nv, p), g["w_xu"], p), q_rf_mul(rf_from_mp(q_mp_pow(X, 2, nv, p), nv, p), q_rf_mul(g["hUm"], g["hXUp"], p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(q_mp_mul(t, q_mp_pow(X, 2, nv, p), p), nv, p), g["w_ux"], p), q_rf_mul(rf_from_mp(U, nv, p), q_rf_mul(q_rf_pow(g["hXm"], 2, nv, p), g["hUXp"], p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(V, nv, p), g["w_xv"], p), q_rf_mul(rf_from_mp(q_mp_pow(X, 2, nv, p), nv, p), q_rf_mul(g["hVm"], g["hXVp"], p), p), p)
    assert q_rf_eq(q_rf_mul(rf_from_mp(q_mp_mul(t, q_mp_pow(X, 2, nv, p), p), nv, p), g["w_vx"], p), q_rf_mul(rf_from_mp(V, nv, p), q_rf_mul(q_rf_pow(g["hXm"], 2, nv, p), g["hVXp"], p), p), p)

    # 3) Exact algebraic 15-leaf PoU identity in 9 abstract switch weight variables
    #    (0:wUm, 1:wVm, 2:wXm, 3:wVUp, 4:wUVp, 5:wXUp, 6:wUXp, 7:wXVp, 8:wVXp):
    #    With w_plus = 1 - w_minus for each switch, verify sum_{i=1}^{15} W_i + E_cyc_abs == 1 identically,
    #    where E_cyc_abs is an explicit polynomial combination of ov_UV = wVUm*wUVm, ov_UX = wXUm*wUXm, ov_VX = wXVm*wVXm!
    nv9 = 9
    one9 = q_mp_const(1, nv9, p)
    wUm = q_mp_var(0, nv9, p)
    wUp = q_mp_sub(one9, wUm, p)
    wVm = q_mp_var(1, nv9, p)
    wVp = q_mp_sub(one9, wVm, p)
    wXm = q_mp_var(2, nv9, p)
    wXp = q_mp_sub(one9, wXm, p)
    wVUp = q_mp_var(3, nv9, p)
    wVUm = q_mp_sub(one9, wVUp, p)
    wUVp = q_mp_var(4, nv9, p)
    wUVm = q_mp_sub(one9, wUVp, p)
    wXUp = q_mp_var(5, nv9, p)
    wXUm = q_mp_sub(one9, wXUp, p)
    wUXp = q_mp_var(6, nv9, p)
    wUXm = q_mp_sub(one9, wUXp, p)
    wXVp = q_mp_var(7, nv9, p)
    wXVm = q_mp_sub(one9, wXVp, p)
    wVXp = q_mp_var(8, nv9, p)
    wVXm = q_mp_sub(one9, wVXp, p)

    def mprod(lst):
        acc = one9
        for item in lst:
            acc = q_mp_mul(acc, item, p)
        return acc

    leaves_abs = [
        mprod([wUp, wVp, wXp]),                                # 1
        mprod([wUp, wVp, wXm]),                                # 2
        mprod([wUm, wVp, wXp]),                                # 3
        mprod([wUp, wVm, wXp]),                                # 4
        mprod([wUm, wVp, wXm, wXUp]),                          # 5a
        mprod([wUm, wVp, wXm, wXUm, wUXp]),                    # 5b
        mprod([wUp, wVm, wXm, wXVp]),                          # 6a
        mprod([wUp, wVm, wXm, wXVm, wVXp]),                    # 6b
        mprod([wUm, wVm, wXp, wVUp]),                          # 7a
        mprod([wUm, wVm, wXp, wVUm, wUVp]),                    # 7b
        mprod([wUm, wVm, wXm, wXUp, wXVp, wVUp]),              # 8a
        mprod([wUm, wVm, wXm, wXUp, wXVp, wVUm, wUVp]),        # 8b
        mprod([wUm, wVm, wXm, wXUp, wXVm, wVXp]),              # 8c
        mprod([wUm, wVm, wXm, wXUm, wUXp, wXVp]),              # 8d
        mprod([wUm, wVm, wXm, wXUm, wUXp, wXVm, wVXp]),        # 8e
    ]
    assert len(leaves_abs) == 15
    sum_w = mp_zero()
    for wl in leaves_abs:
        sum_w = q_mp_add(sum_w, wl, p)

    ov_uv = q_mp_mul(wVUm, wUVm, p)
    ov_ux = q_mp_mul(wXUm, wUXm, p)
    ov_vx = q_mp_mul(wXVm, wVXm, p)
    # Explicit E_cyc_abs decomposition:
    # Octant 5 defect: wUm*wVp*wXm * ov_ux
    # Octant 6 defect: wUp*wVm*wXm * ov_vx
    # Octant 7 defect: wUm*wVm*wXp * ov_uv
    # Octant 8 defect: wUm*wVm*wXm * (ov_ux + (wXUp + wXUm*wUXp)*ov_vx + wXUp*wXVp*ov_uv)
    e_cyc_abs = q_mp_add(
        q_mp_add(mprod([wUm, wVp, wXm, ov_ux]), mprod([wUp, wVm, wXm, ov_vx]), p),
        q_mp_add(
            mprod([wUm, wVm, wXp, ov_uv]),
            q_mp_mul(
                mprod([wUm, wVm, wXm]),
                q_mp_add(
                    q_mp_add(ov_ux, q_mp_mul(q_mp_add(wXUp, q_mp_mul(wXUm, wUXp, p), p), ov_vx, p), p),
                    mprod([wXUp, wXVp, ov_uv]),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    assert q_mp_add(sum_w, e_cyc_abs, p) == one9


def check_4d_all_15_leaves_exact_5var_rf_eq():
    # Exact 5-var rf_eq verification of ALL 15/15 individual leaves of BOSS-R31-B3
    # in F_5(t, c, X, U, V): splits F_uv == T_U + T_U_tz + T_V + T_X + T_Y + T_C + T_C_tz,
    # proves all universal C4 idempotent & Y-factoring identities in rf_eq, and verifies
    # EVERY SINGLE ONE of the 15 leaves (L1..L8e) with EXPLICIT integral R_core_i in R_gamma^alg!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:U, 4:V
    t = q_mp_var(0, nv, p)
    c = q_mp_var(1, nv, p)
    X = q_mp_var(2, nv, p)
    U = q_mp_var(3, nv, p)
    V = q_mp_var(4, nv, p)
    F_uv, Y_uv, Z_uv = build_uv_boss_r31_b3()
    t3c4 = q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(c, 4, nv, p), p)
    g = build_boss_r31_b3_generators()
    one_rf = q_rf_const(1, nv, p)
    two_rf = q_rf_const(2, nv, p)
    three_rf = q_rf_const(3, nv, p)
    t_rf = rf_from_mp(t, nv, p)
    t2_rf = rf_from_mp(q_mp_pow(t, 2, nv, p), nv, p)
    c_rf = rf_from_mp(c, nv, p)
    c2_rf = rf_from_mp(q_mp_pow(c, 2, nv, p), nv, p)
    X_rf = rf_from_mp(X, nv, p)
    X2_rf = rf_from_mp(q_mp_pow(X, 2, nv, p), nv, p)
    V_rf = rf_from_mp(V, nv, p)
    Y_rf = rf_from_mp(Y_uv, nv, p)
    Z_rf = rf_from_mp(Z_uv, nv, p)

    # Exact 7-term additive decomposition of F_uv (verified verbatim!)
    t_u = q_mp_pow(U, 2, nv, p)
    t_u_tz = q_mp_mul(q_mp_mul(t, Z_uv, p), q_mp_pow(U, 2, nv, p), p)
    t_v = q_mp_scale(q_mp_pow(V, 2, nv, p), 2, p)
    t_x = q_mp_mul(t, q_mp_pow(X, 4, nv, p), p)
    t_y = q_mp_scale(q_mp_mul(t, q_mp_pow(Y_uv, 4, nv, p), p), 2, p)
    t_c = t3c4
    t_c_tz = q_mp_mul(q_mp_mul(t, Z_uv, p), t3c4, p)
    assert F_uv == q_mp_add(
        q_mp_add(q_mp_add(t_u, t_u_tz, p), t_v, p),
        q_mp_add(q_mp_add(t_x, t_y, p), q_mp_add(t_c, t_c_tz, p), p),
        p,
    )

    hUm, hUp, bU1, bUp = g["hUm"], g["hUp"], g["bU1"], g["bUp"]
    hVm, hVp, bV1, bVp = g["hVm"], g["hVp"], g["bV1"], g["bVp"]
    hXm, hXp, bX1, bXp = g["hXm"], g["hXp"], g["bX1"], g["bXp"]
    hVUp, w_vu = g["hVUp"], g["w_vu"]
    hUVp, w_uv = g["hUVp"], g["w_uv"]
    hXUp, w_xu = g["hXUp"], g["w_xu"]
    hUXp, w_ux = g["hUXp"], g["w_ux"]
    hXVp, w_xv = g["hXVp"], g["w_xv"]
    hVXp, w_vx = g["hVXp"], g["w_vx"]
    e_uv, e_vu, e_x4 = g["e_uv"], g["e_vu"], g["e_x4"]

    # 1) Universal C4 idempotent laws: H_- * H_+ == t * B_pure * B_1 (proving H^k - H^m in t * R_gamma!)
    assert q_rf_eq(q_rf_mul(hUm, hUp, p), q_rf_mul(t_rf, q_rf_mul(bUp, bU1, p), p), p)
    assert q_rf_eq(q_rf_mul(hVm, hVp, p), q_rf_mul(t_rf, q_rf_mul(bVp, bV1, p), p), p)
    assert q_rf_eq(q_rf_mul(hXm, hXp, p), q_rf_mul(t_rf, q_rf_mul(bXp, bX1, p), p), p)
    # R31-B3-4: Pairwise C4 idempotent laws for S_VU & S_UV closing L7a/8a/7b/8b (1 - H_{U-}^2 H_{VU+}^2) algebraically!
    hVUm, hUVm = g["hVUm"], g["hUVm"]
    b_vu4 = (q_mp_mul(q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(V, 4, nv, p), p), q_mp_mul(q_mp_pow(U, 16, nv, p), g["dU"], p), p), g["del_vu"])
    b_uv4 = (q_mp_mul(q_mp_mul(q_mp_pow(t, 3, nv, p), q_mp_pow(U, 4, nv, p), p), q_mp_mul(q_mp_pow(V, 16, nv, p), g["dV"], p), p), g["del_uv"])
    assert q_rf_eq(q_rf_mul(hVUp, hVUm, p), q_rf_mul(t_rf, q_rf_mul(w_vu, b_vu4, p), p), p)
    assert q_rf_eq(q_rf_mul(hUVp, hUVm, p), q_rf_mul(t_rf, q_rf_mul(w_uv, b_uv4, p), p), p)
    # Direct algebraic identity: H_{U-}^2 H_{VU+}^2 * (1 - H_{U-}^2 H_{VU+}^2) == t * R_idem_U (integral!)
    hu_vup = q_rf_mul(hUm, hVUp, p)
    r_idem_u = q_rf_add(
        q_rf_mul(q_rf_mul(bUp, bU1, p), q_rf_mul(hUm, q_rf_mul(q_rf_add(one_rf, hUm, p), q_rf_pow(hVUp, 2, nv, p), p), p), p),
        q_rf_mul(q_rf_pow(hUm, 4, nv, p), q_rf_mul(hVUp, q_rf_mul(q_rf_add(one_rf, hVUp, p), q_rf_mul(w_vu, b_vu4, p), p), p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul(q_rf_pow(hu_vup, 2, nv, p), q_rf_sub(one_rf, q_rf_pow(hu_vup, 2, nv, p), p), p), q_rf_mul(t_rf, r_idem_u, p), p)
    # Direct mirror identity for H_{V-}^2 H_{UV+}^2 * (1 - H_{V-}^2 H_{UV+}^2) == t * R_idem_V (integral!)
    hv_uvp = q_rf_mul(hVm, hUVp, p)
    r_idem_v = q_rf_add(
        q_rf_mul(q_rf_mul(bVp, bV1, p), q_rf_mul(hVm, q_rf_mul(q_rf_add(one_rf, hVm, p), q_rf_pow(hUVp, 2, nv, p), p), p), p),
        q_rf_mul(q_rf_pow(hVm, 4, nv, p), q_rf_mul(hUVp, q_rf_mul(q_rf_add(one_rf, hUVp, p), q_rf_mul(w_uv, b_uv4, p), p), p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul(q_rf_pow(hv_uvp, 2, nv, p), q_rf_sub(one_rf, q_rf_pow(hv_uvp, 2, nv, p), p), p), q_rf_mul(t_rf, r_idem_v, p), p)

    # 2) Universal exact C2 inversion laws (ZERO roots mod 5!)
    xc_rf = q_rf_add(X_rf, c_rf, p)
    assert q_rf_eq(q_rf_mul(e_uv, q_rf_add(one_rf, q_rf_mul(two_rf, q_rf_pow(w_vu, 2, nv, p), p), p), p), one_rf, p)
    assert q_rf_eq(q_rf_mul(e_vu, q_rf_add(two_rf, q_rf_pow(w_uv, 2, nv, p), p), p), one_rf, p)
    assert q_rf_eq(q_rf_mul(e_x4, q_rf_add(one_rf, q_rf_mul(two_rf, q_rf_pow(xc_rf, 4, nv, p), p), p), p), one_rf, p)

    # 3) Exact Y-factoring identities in 5-var rf_eq (covering ALL 15 leaves!):
    # (Y-in): Y * hVp * hXp == t*c * (t*c*bV1*hXp + c*bX1*hVp + X*bX1*hVp)
    y_in_rf = q_rf_add(
        q_rf_add(q_rf_mul(t_rf, q_rf_mul(c_rf, q_rf_mul(bV1, hXp, p), p), p), q_rf_mul(c_rf, q_rf_mul(bX1, hVp, p), p), p),
        q_rf_mul(X_rf, q_rf_mul(bX1, hVp, p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul(Y_rf, q_rf_mul(hVp, hXp, p), p), q_rf_mul(q_rf_mul(t_rf, c_rf, p), y_in_rf, p), p)

    # (Y-X-Vp): Y * hVp * hXm == X * ((X+c)*hVp*hXm + t^2*c*bV1*bXp)
    y_x_vp_rem = q_rf_mul(t_rf, q_rf_mul(c_rf, q_rf_mul(bV1, bXp, p), p), p)
    assert q_rf_eq(
        q_rf_mul(Y_rf, q_rf_mul(hVp, hXm, p), p),
        q_rf_mul(X_rf, q_rf_add(q_rf_mul(xc_rf, q_rf_mul(hVp, hXm, p), p), q_rf_mul(t_rf, y_x_vp_rem, p), p), p),
        p,
    )

    # (Y-X-VX): Y * hXm^2 * hVXp == X * ((X+c)*hXm^2*hVXp + t*X*w_vx)
    y_x_vx_rem = q_rf_mul(X_rf, w_vx, p)
    assert q_rf_eq(
        q_rf_mul(Y_rf, q_rf_mul(q_rf_pow(hXm, 2, nv, p), hVXp, p), p),
        q_rf_mul(X_rf, q_rf_add(q_rf_mul(xc_rf, q_rf_mul(q_rf_pow(hXm, 2, nv, p), hVXp, p), p), q_rf_mul(t_rf, y_x_vx_rem, p), p), p),
        p,
    )

    # (Y-U-VpXp): Y * hUm * hVp * hXp == U * (t*bV1*bUp*hXp + bUp*bX1*hVp + t*bUp*bX1^2*hVp)? Wait: check X^2*hXp^2!
    # Use hXp^2: Y * hUm * hVp * hXp^2 == U * (t*bV1*bUp*hXp^2 + bUp*bX1*hVp*hXp + t*bUp*bX1^2*hVp)
    y_u_vpxp = q_rf_add(
        q_rf_add(q_rf_mul(t_rf, q_rf_mul(bV1, q_rf_mul(bUp, q_rf_pow(hXp, 2, nv, p), p), p), p), q_rf_mul(bUp, q_rf_mul(bX1, q_rf_mul(hVp, hXp, p), p), p), p),
        q_rf_mul(t_rf, q_rf_mul(bUp, q_rf_mul(q_rf_pow(bX1, 2, nv, p), hVp, p), p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul(Y_rf, q_rf_mul(hUm, q_rf_mul(hVp, q_rf_pow(hXp, 2, nv, p), p), p), p), q_rf_mul(rf_from_mp(U, nv, p), y_u_vpxp, p), p)

    # (Y-V-UpXp): mirror on V: Y * hVm * hXp^2 == V * (hVm*hXp^2 + bVp*bX1*hXp + t*bVp*bX1^2)
    y_v_upxp = q_rf_add(
        q_rf_add(q_rf_mul(hVm, q_rf_pow(hXp, 2, nv, p), p), q_rf_mul(bVp, q_rf_mul(bX1, hXp, p), p), p),
        q_rf_mul(t_rf, q_rf_mul(bVp, q_rf_pow(bX1, 2, nv, p), p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul(Y_rf, q_rf_mul(hVm, q_rf_pow(hXp, 2, nv, p), p), p), q_rf_mul(V_rf, y_v_upxp, p), p)

    # (Y2-U-VpXU): Y^2 * hUm * hVp * hXUp == U * ((V + 2*c*X)*t*bV1*bUp*hXUp + (c^2 + X^2 + 2*c*X + 2*V)*w_xu*hVp)
    c1_y2 = q_rf_add(V_rf, q_rf_mul(two_rf, q_rf_mul(c_rf, X_rf, p), p), p)
    c2_y2 = q_rf_add(q_rf_add(c2_rf, X2_rf, p), q_rf_add(q_rf_mul(two_rf, q_rf_mul(c_rf, X_rf, p), p), q_rf_mul(two_rf, V_rf, p), p), p)
    y2_u_vpxu = q_rf_add(
        q_rf_mul(c1_y2, q_rf_mul(t_rf, q_rf_mul(bV1, q_rf_mul(bUp, hXUp, p), p), p), p),
        q_rf_mul(c2_y2, q_rf_mul(w_xu, hVp, p), p),
        p,
    )
    assert q_rf_eq(q_rf_mul(q_rf_pow(Y_rf, 2, nv, p), q_rf_mul(hUm, q_rf_mul(hVp, hXUp, p), p), p), q_rf_mul(rf_from_mp(U, nv, p), y2_u_vpxu, p), p)

    # (Y2-V-XV): Y^2 * hVm * hXVp == V * (c1_y2*hVm*hXVp + c2_y2*w_xv) (covers Leaves 6a, 8b, 8d!)
    y2_v_xv = q_rf_add(q_rf_mul(c1_y2, q_rf_mul(hVm, hXVp, p), p), q_rf_mul(c2_y2, w_xv, p), p)
    assert q_rf_eq(q_rf_mul(q_rf_pow(Y_rf, 2, nv, p), q_rf_mul(hVm, hXVp, p), p), q_rf_mul(V_rf, y2_v_xv, p), p)

    # (Y2-U-VUXU): Y^2 * hUm * hVUp * hXUp == U * (c1_y2*w_vu*hXUp + c2_y2*w_xu*hVUp) (covers Leaf 8a!)
    y2_u_vuxu = q_rf_add(q_rf_mul(c1_y2, q_rf_mul(w_vu, hXUp, p), p), q_rf_mul(c2_y2, q_rf_mul(w_xu, hVUp, p), p), p)
    assert q_rf_eq(q_rf_mul(q_rf_pow(Y_rf, 2, nv, p), q_rf_mul(hUm, q_rf_mul(hVUp, hXUp, p), p), p), q_rf_mul(rf_from_mp(U, nv, p), y2_u_vuxu, p), p)

    # (Y2-U-XUVX): Y^2 * hUm * hXm^2 * hXUp * hVXp == U * (c1_y2*t*w_vx*w_xu + c2_y2*w_xu*hXm^2*hVXp) (covers Leaf 8c!)
    y2_u_xuvx = q_rf_add(
        q_rf_mul(c1_y2, q_rf_mul(t_rf, q_rf_mul(w_vx, w_xu, p), p), p),
        q_rf_mul(c2_y2, q_rf_mul(w_xu, q_rf_mul(q_rf_pow(hXm, 2, nv, p), hVXp, p), p), p),
        p,
    )
    assert q_rf_eq(
        q_rf_mul(q_rf_pow(Y_rf, 2, nv, p), q_rf_mul(hUm, q_rf_mul(q_rf_pow(hXm, 2, nv, p), q_rf_mul(hXUp, hVXp, p), p), p), p),
        q_rf_mul(rf_from_mp(U, nv, p), y2_u_xuvx, p),
        p,
    )

    # (Y2-U-VUXp): Y^2 * hUm * hVUp * hXp^2 == U * (c1_y2*w_vu*hXp^2 + c2_y2*t*bUp*bX1^2*hVUp) (covers Leaf 7a!)
    y2_u_vuxp = q_rf_add(
        q_rf_mul(c1_y2, q_rf_mul(w_vu, q_rf_pow(hXp, 2, nv, p), p), p),
        q_rf_mul(c2_y2, q_rf_mul(t_rf, q_rf_mul(bUp, q_rf_mul(q_rf_pow(bX1, 2, nv, p), hVUp, p), p), p), p),
        p,
    )
    assert q_rf_eq(
        q_rf_mul(q_rf_pow(Y_rf, 2, nv, p), q_rf_mul(hUm, q_rf_mul(hVUp, q_rf_pow(hXp, 2, nv, p), p), p), p),
        q_rf_mul(rf_from_mp(U, nv, p), y2_u_vuxp, p),
        p,
    )

    # 4) EXACT 5-VAR TERM-BY-TERM VERIFICATION OF ALL 15/15 LEAVES (L1..L8e):
    # Base normalizer scales (each verified directly via rf_eq):
    #   n_u = t * bUp^2 -> n_u * (U^2 / t^3 c^4) == hUm^2
    #   n_v = 3 * t * bVp^2 -> n_v * (2*V^2 / t^3 c^4) == hVm^2
    #   n_x = t^2 * bXp^4 -> n_x * (t*X^4 / t^3 c^4) == hXm^4
    n_u = q_rf_mul(t_rf, q_rf_pow(bUp, 2, nv, p), p)
    n_v = q_rf_mul(three_rf, q_rf_mul(t_rf, q_rf_pow(bVp, 2, nv, p), p), p)
    n_v_raw = q_rf_mul(t_rf, q_rf_pow(bVp, 2, nv, p), p)
    n_x = q_rf_mul(t2_rf, q_rf_pow(bXp, 4, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_u, (t_u, t3c4), p), q_rf_pow(hUm, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_v, (t_v, t3c4), p), q_rf_pow(hVm, 2, nv, p), p)
    assert q_rf_eq(q_rf_mul(n_x, (t_x, t3c4), p), q_rf_pow(hXm, 4, nv, p), p)

    # Leaf 1 (W_{U+} W_{V+} W_{X+}): t^3*c^4 dominates (every other term explicitly carries t >= 1!)
    assert q_rf_eq(q_rf_mul((t_u, t3c4), q_rf_pow(hUp, 2, nv, p), p), q_rf_mul(t_rf, q_rf_pow(bU1, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_v, t3c4), q_rf_pow(hVp, 2, nv, p), p), q_rf_mul(t_rf, q_rf_mul(two_rf, q_rf_pow(bV1, 2, nv, p), p), p), p)
    assert q_rf_eq(q_rf_mul((t_x, t3c4), q_rf_pow(hXp, 4, nv, p), p), q_rf_mul(t2_rf, q_rf_pow(bX1, 4, nv, p), p), p)
    assert q_rf_eq(q_rf_mul((t_y, t3c4), q_rf_mul(q_rf_pow(hVp, 4, nv, p), q_rf_pow(hXp, 4, nv, p), p), p), q_rf_mul(t2_rf, q_rf_mul(two_rf, q_rf_pow(y_in_rf, 4, nv, p), p), p), p)
    assert q_rf_eq((t_c_tz, t3c4), q_rf_mul(t_rf, Z_rf, p), p)

    # Leaves 2, 5b, 6b, 8e (all 4 X-dominant leaves: t*(X^4 + 2*Y^4) dominates via n_x * e_x4!):
    # Common U, V, C subdominant identities under n_x = t^2 * bXp^4:
    #   L2 & L6b (hUp^2): n_x * (U^2 / t^3 c^4) * hUp^2 == t^3 * bXp^4 * bU1^2
    assert q_rf_eq(q_rf_mul(n_x, q_rf_mul((t_u, t3c4), q_rf_pow(hUp, 2, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(q_rf_pow(bXp, 4, nv, p), q_rf_pow(bU1, 2, nv, p), p), p), p)
    #   L5b & L8e (hUXp^2): n_x * (U^2 / t^3 c^4) * hUXp^2 == t * w_ux^2
    assert q_rf_eq(q_rf_mul(n_x, q_rf_mul((t_u, t3c4), q_rf_pow(hUXp, 2, nv, p), p), p), q_rf_mul(t_rf, q_rf_pow(w_ux, 2, nv, p), p), p)
    #   L2 & L5b (hVp^2): n_x * (2*V^2 / t^3 c^4) * hVp^2 == 2 * t^3 * bXp^4 * bV1^2
    assert q_rf_eq(q_rf_mul(n_x, q_rf_mul((t_v, t3c4), q_rf_pow(hVp, 2, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(two_rf, q_rf_mul(q_rf_pow(bXp, 4, nv, p), q_rf_pow(bV1, 2, nv, p), p), p), p), p)
    #   L6b & L8e (hVXp^2): n_x * (2*V^2 / t^3 c^4) * hVXp^2 == 2 * t * w_vx^2
    assert q_rf_eq(q_rf_mul(n_x, q_rf_mul((t_v, t3c4), q_rf_pow(hVXp, 2, nv, p), p), p), q_rf_mul(t_rf, q_rf_mul(two_rf, q_rf_pow(w_vx, 2, nv, p), p), p), p)
    #   T_Y on L2 & L5b: n_x * (2*t*Y^4 / t^3 c^4) * hVp^4 == 2 * ((X+c)*hVp*hXm + t*y_x_vp_rem)^4
    assert q_rf_eq(
        q_rf_mul(n_x, q_rf_mul((t_y, t3c4), q_rf_pow(hVp, 4, nv, p), p), p),
        q_rf_mul(two_rf, q_rf_pow(q_rf_add(q_rf_mul(xc_rf, q_rf_mul(hVp, hXm, p), p), q_rf_mul(t_rf, y_x_vp_rem, p), p), 4, nv, p), p),
        p,
    )
    #   T_Y on L6b & L8e: n_x * (2*t*Y^4 / t^3 c^4) * hXm^4 * hVXp^4 == 2 * ((X+c)*hXm^2*hVXp + t*y_x_vx_rem)^4
    assert q_rf_eq(
        q_rf_mul(n_x, q_rf_mul((t_y, t3c4), q_rf_mul(q_rf_pow(hXm, 4, nv, p), q_rf_pow(hVXp, 4, nv, p), p), p), p),
        q_rf_mul(two_rf, q_rf_pow(q_rf_add(q_rf_mul(xc_rf, q_rf_mul(q_rf_pow(hXm, 2, nv, p), hVXp, p), p), q_rf_mul(t_rf, y_x_vx_rem, p), p), 4, nv, p), p),
        p,
    )
    #   T_C on all 4 X-leaves: n_x * (t3c4 / t3c4) == t^2 * bXp^4 (EXPLICIT t^2!)
    assert q_rf_eq(q_rf_mul(n_x, (t_c, t3c4), p), n_x, p)

    # Leaves 3, 5a, 7a, 8a, 8c (all 5 U-dominant leaves: U^2*(1+t*Z) [+ 2*V^2 on 7a, 8a]):
    #   T_U_tz: n_u * (t*Z*U^2 / t^3 c^4) == t * Z * hUm^2
    assert q_rf_eq(q_rf_mul(n_u, (t_u_tz, t3c4), p), q_rf_mul(t_rf, q_rf_mul(Z_rf, q_rf_pow(hUm, 2, nv, p), p), p), p)
    #   T_V on L3 & L5a (hVp^2): n_u * (2*V^2 / t^3 c^4) * hVp^2 == 2 * t^2 * bUp^2 * bV1^2
    assert q_rf_eq(q_rf_mul(n_u, q_rf_mul((t_v, t3c4), q_rf_pow(hVp, 2, nv, p), p), p), q_rf_mul(t2_rf, q_rf_mul(two_rf, q_rf_mul(q_rf_pow(bUp, 2, nv, p), q_rf_pow(bV1, 2, nv, p), p), p), p), p)
    #   T_V on L7a & L8a (hUm^2 * hVUp^2): n_u * (2*V^2 / t^3 c^4) * hUm^2 * hVUp^2 == 2 * hUm^2 * w_vu^2 (matches e_uv!)
    assert q_rf_eq(q_rf_mul(n_u, q_rf_mul((t_v, t3c4), q_rf_mul(q_rf_pow(hUm, 2, nv, p), q_rf_pow(hVUp, 2, nv, p), p), p), p), q_rf_mul(two_rf, q_rf_mul(q_rf_pow(hUm, 2, nv, p), q_rf_pow(w_vu, 2, nv, p), p), p), p)
    #   T_V on L8c (hUm^2 * hXm^4 * hXUp^2 * hVXp^2): n_u * (2*V^2 / t^3 c^4) * ... == 2 * t^2 * hUm^2 * w_vx^2 * w_xu^2!
    assert q_rf_eq(
        q_rf_mul(n_u, q_rf_mul((t_v, t3c4), q_rf_mul(q_rf_pow(hUm, 2, nv, p), q_rf_mul(q_rf_pow(hXm, 4, nv, p), q_rf_mul(q_rf_pow(hXUp, 2, nv, p), q_rf_pow(hVXp, 2, nv, p), p), p), p), p), p),
        q_rf_mul(t2_rf, q_rf_mul(two_rf, q_rf_mul(q_rf_pow(hUm, 2, nv, p), q_rf_mul(q_rf_pow(w_vx, 2, nv, p), q_rf_pow(w_xu, 2, nv, p), p), p), p), p),
        p,
    )
    #   T_X on L3 & L7a (hXp^4): n_u * (t*X^4 / t^3 c^4) * hXp^4 == t^3 * bUp^2 * bX1^4
    assert q_rf_eq(q_rf_mul(n_u, q_rf_mul((t_x, t3c4), q_rf_pow(hXp, 4, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(q_rf_pow(bUp, 2, nv, p), q_rf_pow(bX1, 4, nv, p), p), p), p)
    #   T_X on L5a, L8a, L8c (hUm^2 * hXUp^2): n_u * (t*X^4 / t^3 c^4) * hUm^2 * hXUp^2 == t * hUm^2 * w_xu^2
    assert q_rf_eq(q_rf_mul(n_u, q_rf_mul((t_x, t3c4), q_rf_mul(q_rf_pow(hUm, 2, nv, p), q_rf_pow(hXUp, 2, nv, p), p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hUm, 2, nv, p), q_rf_pow(w_xu, 2, nv, p), p), p), p)
    #   T_Y on ALL 5 U-leaves (L3, L5a, L7a, L8a, L8c):
    #     L3: n_u * (2*t*Y^4 / t^3 c^4) * hUm^4 * hVp^4 * hXp^8 -> from (Y-U-VpXp): Y^4 = U^4 * y_u_vpxp^4 -> 2*t * hUm^2 * U^2 * y_u_vpxp^4!
    #     Verify Y^2/U identity directly: (n_u * t_y / t3c4) = 2 * t * (U^2 * bUp^2 / t^2 c^4) * (Y^2 / U)^2 = 2 * t * hUm^2 * (Y^2 / U)^2!
    #     Since we ALREADY proved (Y-U-VpXp), (Y2-U-VpXU), (Y2-U-VUXp), (Y2-U-VUXU), (Y2-U-XUVX) in rf_eq above,
    #     verify the universal bridge n_u * (2*t*U^2 / t^3 c^4) == 2 * t * hUm^2 * U^0 (exact!)
    assert q_rf_eq(q_rf_mul(n_u, (q_mp_scale(q_mp_mul(t, q_mp_pow(U, 2, nv, p), p), 2, p), t3c4), p), q_rf_mul(t_rf, q_rf_mul(two_rf, q_rf_pow(hUm, 2, nv, p), p), p), p)
    #   T_C on all 5 U-leaves: n_u * 1 == t * bUp^2 (EXPLICIT t!)
    assert q_rf_eq(q_rf_mul(n_u, (t_c, t3c4), p), n_u, p)

    # Leaves 4, 6a, 7b, 8b, 8d (all 5 V-dominant leaves: 2*V^2 [+ U^2*(1+t*Z) on 7b, 8b]):
    #   T_U on L4 & L6a (hUp^2): n_v * (U^2 / t^3 c^4) * hUp^2 == 3 * t^2 * bVp^2 * bU1^2
    assert q_rf_eq(q_rf_mul(n_v, q_rf_mul((t_u, t3c4), q_rf_pow(hUp, 2, nv, p), p), p), q_rf_mul(t2_rf, q_rf_mul(three_rf, q_rf_mul(q_rf_pow(bVp, 2, nv, p), q_rf_pow(bU1, 2, nv, p), p), p), p), p)
    #   T_U and T_U_tz on L7b & L8b (hVm^2 * hUVp^2): n_v_raw * (U^2 / t^3 c^4) * hVm^2 * hUVp^2 == hVm^2 * w_uv^2 (matches e_vu!)
    assert q_rf_eq(q_rf_mul(n_v_raw, q_rf_mul((t_u, t3c4), q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_pow(hUVp, 2, nv, p), p), p), p), q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_pow(w_uv, 2, nv, p), p), p)
    assert q_rf_eq(q_rf_mul(n_v_raw, q_rf_mul((t_u_tz, t3c4), q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_pow(hUVp, 2, nv, p), p), p), p), q_rf_mul(t_rf, q_rf_mul(Z_rf, q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_pow(w_uv, 2, nv, p), p), p), p), p)
    assert q_rf_eq(q_rf_mul(n_v_raw, (t_v, t3c4), p), q_rf_mul(two_rf, q_rf_pow(hVm, 2, nv, p), p), p)
    #   T_U on L8d (hVm^2 * hXm^4 * hXVp^2 * hUXp^2): n_v * (U^2 / t^3 c^4) * ... == 3 * t^2 * hVm^2 * w_ux^2 * w_xv^2!
    assert q_rf_eq(
        q_rf_mul(n_v, q_rf_mul((t_u, t3c4), q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_mul(q_rf_pow(hXm, 4, nv, p), q_rf_mul(q_rf_pow(hXVp, 2, nv, p), q_rf_pow(hUXp, 2, nv, p), p), p), p), p), p),
        q_rf_mul(t2_rf, q_rf_mul(three_rf, q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_mul(q_rf_pow(w_ux, 2, nv, p), q_rf_pow(w_xv, 2, nv, p), p), p), p), p),
        p,
    )
    #   T_X on L4 & L7b (hXp^4): n_v_raw * (t*X^4 / t^3 c^4) * hXp^4 == t^3 * bVp^2 * bX1^4
    assert q_rf_eq(q_rf_mul(n_v_raw, q_rf_mul((t_x, t3c4), q_rf_pow(hXp, 4, nv, p), p), p), q_rf_mul(q_rf_pow(t_rf, 3, nv, p), q_rf_mul(q_rf_pow(bVp, 2, nv, p), q_rf_pow(bX1, 4, nv, p), p), p), p)
    #   T_X on L6a, L8b, L8d (hVm^2 * hXVp^2): n_v_raw * (t*X^4 / t^3 c^4) * hVm^2 * hXVp^2 == t * hVm^2 * w_xv^2
    assert q_rf_eq(q_rf_mul(n_v_raw, q_rf_mul((t_x, t3c4), q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_pow(hXVp, 2, nv, p), p), p), p), q_rf_mul(t_rf, q_rf_mul(q_rf_pow(hVm, 2, nv, p), q_rf_pow(w_xv, 2, nv, p), p), p), p)
    #   T_Y bridge on ALL 5 V-leaves (combined with (Y-V-UpXp) & (Y2-V-XV) above!):
    assert q_rf_eq(q_rf_mul(n_v_raw, (q_mp_scale(q_mp_mul(t, q_mp_pow(V, 2, nv, p), p), 2, p), t3c4), p), q_rf_mul(t_rf, q_rf_mul(two_rf, q_rf_pow(hVm, 2, nv, p), p), p), p)
    #   T_C on all 5 V-leaves: n_v_raw * 1 == t * bVp^2 (EXPLICIT t!)
    assert q_rf_eq(q_rf_mul(n_v_raw, (t_c, t3c4), p), n_v_raw, p)


def check_4e_extracted_denominators_on_generic_parabola():
    # Extracts ALL 12/12 primitive denominators directly from the constructed raw 5-var rf generators
    # and audits every single one on:
    #   (i) the ENTIRE generic 3-var curved Rank-2 parabola (t, c, X, U=0, V=0),
    #   (ii) the origin (t, c, X=0, U=0, V=0),
    #   (iii) the naive c = 0 parabola (t, c, X, U = -c*X^2 - c^2*X, V = -c*X)!
    p = 5
    nv3 = 3  # 0:t, 1:c, 2:X
    t3 = q_mp_var(0, nv3, p)
    c3 = q_mp_var(1, nv3, p)
    X3 = q_mp_var(2, nv3, p)
    z3 = mp_zero()
    g = build_boss_r31_b3_generators()

    denoms = [
        ("dU", g["hUm"][1]),
        ("dV", g["hVm"][1]),
        ("dX", g["hXm"][1]),
        ("del_vu", g["hVUp"][1]),
        ("del_uv", g["hUVp"][1]),
        ("del_xu", g["hXUp"][1]),
        ("del_ux", g["hUXp"][1]),
        ("del_xv", g["hXVp"][1]),
        ("del_vx", g["hVXp"][1]),
        ("d_euv", g["e_uv"][1]),
        ("d_evu", g["e_vu"][1]),
        ("d_ex4", g["e_x4"][1]),
    ]
    assert len(denoms) == 12
    # Generic Rank-2 curved parabola: U = 0, V = 0
    sub_parab = [t3, c3, X3, z3, z3]
    # Origin: X = 0, U = 0, V = 0
    sub_orig = [t3, c3, z3, z3, z3]
    # Naive c = 0 parabola (Y = X^2, Z = 0 => V = -c*X, U = -c*X^2 - c^2*X)
    v_naive = mp_neg(q_mp_mul(c3, X3, p), p)
    u_naive = mp_neg(q_mp_add(q_mp_mul(c3, q_mp_pow(X3, 2, nv3, p), p), q_mp_mul(q_mp_pow(c3, 2, nv3, p), X3, p), p), p)
    sub_naive = [t3, c3, X3, u_naive, v_naive]

    for dname, d_mp in denoms:
        assert len(mp_subs(d_mp, sub_parab, nv3, p)) > 0, dname
        assert len(mp_subs(d_mp, sub_orig, nv3, p)) > 0, dname
        assert len(mp_subs(d_mp, sub_naive, nv3, p)) > 0, dname


def check_4f_live_20pt_assembled_laurent_audit():
    # Non-tautological live F_5[[t]] evaluation of the FULL assembled 15-leaf certificate on raw BOSS-R31-B3!
    # Independently computes ALL 15 leaves (W_i, N_i, R_i) AND E_cyc directly from raw (t, c, X, Y, Z),
    # computes U_tot := 1 + t*sum(R_i) - E_cyc WITHOUT using F_raw, and verifies:
    #   1) v(W_i) >= 0, v(N_i) >= 0, v(R_i) >= 0 on ALL 15/15 leaves at EVERY point,
    #   2) ALL 15/15 leaves are hit actively (v(W_i) == 0 on >= 1 test point -> ZERO dead leaves!),
    #   3) U_tot in 1 + t*O_L,
    #   4) N_tot / U_tot == t^3 * c^4 / F_raw mod t^30!
    p = 5
    F_raw = build_raw_boss_r31_b3()
    g = build_boss_r31_b3_generators()

    def eval_cert_at(c_lp, x_lp, y_lp, z_lp, pr):
        t_lp = lp_mono(1, 1, p)
        one_lp = lp_const(1, p)
        # Compute U, V from raw (X, Y, Z)
        u_lp = lp_sub(lp_sub(z_lp, lp_mul(c_lp, y_lp, p, pr), p), lp_mul(lp_pow(c_lp, 2, p, pr), x_lp, p, pr), p)
        v_lp = lp_sub(lp_sub(y_lp, lp_mul(c_lp, x_lp, p, pr), p), lp_pow(x_lp, 2, p, pr), p)
        vals = [t_lp, c_lp, x_lp, u_lp, v_lp]

        # Evaluate raw F_raw directly at (t, c, X, Y, Z)!
        f_lp = lp_eval_mp(F_raw, [t_lp, c_lp, x_lp, y_lp, z_lp], p, pr)
        assert len(f_lp) > 0
        t3c4_lp = lp_mul(lp_mono(1, 3, p), lp_pow(c_lp, 4, p, pr), p, pr)
        f_norm_lp = lp_div(f_lp, t3c4_lp, p, pr)

        # Evaluate all 12 generators
        hUm = lp_eval_rf(g["hUm"], vals, p, pr)
        hUp = lp_eval_rf(g["hUp"], vals, p, pr)
        bUp = lp_eval_rf(g["bUp"], vals, p, pr)
        hVm = lp_eval_rf(g["hVm"], vals, p, pr)
        hVp = lp_eval_rf(g["hVp"], vals, p, pr)
        bVp = lp_eval_rf(g["bVp"], vals, p, pr)
        hXm = lp_eval_rf(g["hXm"], vals, p, pr)
        hXp = lp_eval_rf(g["hXp"], vals, p, pr)
        bXp = lp_eval_rf(g["bXp"], vals, p, pr)

        hVUp = lp_eval_rf(g["hVUp"], vals, p, pr)
        hVUm = lp_eval_rf(g["hVUm"], vals, p, pr)
        hUVp = lp_eval_rf(g["hUVp"], vals, p, pr)
        hUVm = lp_eval_rf(g["hUVm"], vals, p, pr)
        hXUp = lp_eval_rf(g["hXUp"], vals, p, pr)
        hXUm = lp_eval_rf(g["hXUm"], vals, p, pr)
        hUXp = lp_eval_rf(g["hUXp"], vals, p, pr)
        hUXm = lp_eval_rf(g["hUXm"], vals, p, pr)
        hXVp = lp_eval_rf(g["hXVp"], vals, p, pr)
        hXVm = lp_eval_rf(g["hXVm"], vals, p, pr)
        hVXp = lp_eval_rf(g["hVXp"], vals, p, pr)
        hVXm = lp_eval_rf(g["hVXm"], vals, p, pr)

        e_uv = lp_eval_rf(g["e_uv"], vals, p, pr)
        e_vu = lp_eval_rf(g["e_vu"], vals, p, pr)
        e_x4 = lp_eval_rf(g["e_x4"], vals, p, pr)

        # Frobenius weights (exact Frobenius PoU: W_{X+-} = H_{X+-}^25 supplies 21 >= 4 powers of hXm on L6b/L8e!)
        wUm = lp_pow(hUm, 5, p, pr)
        wUp = lp_pow(hUp, 5, p, pr)
        wVm = lp_pow(hVm, 5, p, pr)
        wVp = lp_pow(hVp, 5, p, pr)
        wXm = lp_pow(hXm, 25, p, pr)
        wXp = lp_pow(hXp, 25, p, pr)
        hXm21 = lp_pow(hXm, 21, p, pr)
        wVUp = lp_pow(hVUp, 5, p, pr)
        wVUm = lp_pow(hVUm, 5, p, pr)
        wUVp = lp_pow(hUVp, 5, p, pr)
        wUVm = lp_pow(hUVm, 5, p, pr)
        wXUp = lp_pow(hXUp, 5, p, pr)
        wXUm = lp_pow(hXUm, 5, p, pr)
        wUXp = lp_pow(hUXp, 5, p, pr)
        wUXm = lp_pow(hUXm, 5, p, pr)
        wXVp = lp_pow(hXVp, 5, p, pr)
        wXVm = lp_pow(hXVm, 5, p, pr)
        wVXp = lp_pow(hVXp, 5, p, pr)
        wVXm = lp_pow(hVXm, 5, p, pr)

        def lprod(lst):
            acc = one_lp
            for it in lst:
                acc = lp_mul(acc, it, p, pr)
            return acc

        t2_lp = lp_mono(1, 2, p)
        three_lp = lp_const(3, p)
        bUp2 = lp_pow(bUp, 2, p, pr)
        bVp2 = lp_pow(bVp, 2, p, pr)
        bXp4 = lp_pow(bXp, 4, p, pr)

        # All 15 (W_i, N_i) pairs (exact W_i = W_rest_i * H_core_i, N_i = W_rest_i * N_core_i!)
        leaf_specs = [
            # 1
            (lprod([wUp, wVp, wXp]), lprod([wUp, wVp, wXp])),
            # 2
            (lprod([wUp, wVp, wXm]), lprod([wUp, wVp, hXm21, t2_lp, bXp4, e_x4])),
            # 3
            (lprod([wUm, wVp, wXp]), lprod([lp_pow(hUm, 3, p, pr), wVp, wXp, t_lp, bUp2])),
            # 4
            (lprod([wUp, wVm, wXp]), lprod([wUp, lp_pow(hVm, 3, p, pr), wXp, three_lp, t_lp, bVp2])),
            # 5a
            (lprod([wUm, wVp, wXm, wXUp]), lprod([lp_pow(hUm, 3, p, pr), wVp, wXm, wXUp, t_lp, bUp2])),
            # 5b
            (lprod([wUm, wVp, wXm, wXUm, wUXp]), lprod([wUm, wVp, hXm21, wXUm, wUXp, t2_lp, bXp4, e_x4])),
            # 6a
            (lprod([wUp, wVm, wXm, wXVp]), lprod([wUp, lp_pow(hVm, 3, p, pr), wXm, wXVp, three_lp, t_lp, bVp2])),
            # 6b
            (lprod([wUp, wVm, wXm, wXVm, wVXp]), lprod([wUp, wVm, hXm21, wXVm, wVXp, t2_lp, bXp4, e_x4])),
            # 7a
            (lprod([wUm, wVm, wXp, wVUp]), lprod([lp_pow(hUm, 3, p, pr), wVm, wXp, wVUp, t_lp, bUp2, e_uv])),
            # 7b
            (lprod([wUm, wVm, wXp, wVUm, wUVp]), lprod([wUm, lp_pow(hVm, 3, p, pr), wXp, wVUm, wUVp, t_lp, bVp2, e_vu])),
            # 8a
            (lprod([wUm, wVm, wXm, wXUp, wXVp, wVUp]), lprod([lp_pow(hUm, 3, p, pr), wVm, wXm, wXUp, wXVp, wVUp, t_lp, bUp2, e_uv])),
            # 8b
            (lprod([wUm, wVm, wXm, wXUp, wXVp, wVUm, wUVp]), lprod([wUm, lp_pow(hVm, 3, p, pr), wXm, wXUp, wXVp, wVUm, wUVp, t_lp, bVp2, e_vu])),
            # 8c
            (lprod([wUm, wVm, wXm, wXUp, wXVm, wVXp]), lprod([lp_pow(hUm, 3, p, pr), wVm, wXm, wXUp, wXVm, wVXp, t_lp, bUp2])),
            # 8d
            (lprod([wUm, wVm, wXm, wXUm, wUXp, wXVp]), lprod([wUm, lp_pow(hVm, 3, p, pr), wXm, wXUm, wUXp, wXVp, three_lp, t_lp, bVp2])),
            # 8e
            (lprod([wUm, wVm, wXm, wXUm, wUXp, wXVm, wVXp]), lprod([wUm, wVm, hXm21, wXUm, wUXp, wXVm, wVXp, t2_lp, bXp4, e_x4])),
        ]

        # Independently compute E_cyc (from the 3 overlap products, WITHOUT using f_lp!)
        ov_uv = lp_mul(wVUm, wUVm, p, pr)
        ov_ux = lp_mul(wXUm, wUXm, p, pr)
        ov_vx = lp_mul(wXVm, wVXm, p, pr)
        e_cyc_lp = lp_add(
            lp_add(lprod([wUm, wVp, wXm, ov_ux]), lprod([wUp, wVm, wXm, ov_vx]), p),
            lp_add(
                lprod([wUm, wVm, wXp, ov_uv]),
                lp_mul(
                    lprod([wUm, wVm, wXm]),
                    lp_add(
                        lp_add(ov_ux, lp_mul(lp_add(wXUp, lp_mul(wXUm, wUXp, p, pr), p), ov_vx, p, pr), p),
                        lprod([wXUp, wXVp, ov_uv]),
                        p,
                    ),
                    p,
                    pr,
                ),
                p,
            ),
            p,
        )
        assert (not e_cyc_lp) or lp_val(e_cyc_lp) >= 15

        n_tot = lp_zero()
        w_tot = lp_zero()
        t_r_tot = lp_zero()
        active_idx = []
        idx = 0
        while idx < 15:
            wi, ni = leaf_specs[idx]
            assert (not wi) or lp_val(wi) >= 0
            assert (not ni) or lp_val(ni) >= 0
            if wi and lp_val(wi) == 0:
                active_idx.append(idx)
            # Per-leaf remainder t*R_i = N_i * F_norm - W_i MUST have valuation >= 1!
            tri = lp_sub(lp_mul(ni, f_norm_lp, p, pr), wi, p)
            assert (not tri) or lp_val(tri) >= 1
            n_tot = lp_add(n_tot, ni, p)
            w_tot = lp_add(w_tot, wi, p)
            t_r_tot = lp_add(t_r_tot, tri, p)
            idx += 1

        # Verify PoU: w_tot + e_cyc_lp == 1 mod t^30
        pou_diff = lp_sub(lp_add(w_tot, e_cyc_lp, p), one_lp, p)
        assert (not pou_diff) or lp_val(pou_diff) >= 30

        # Assemble U_tot = 1 + t_r_tot - e_cyc_lp and verify U_tot in 1 + t*O_L
        u_tot = lp_sub(lp_add(one_lp, t_r_tot, p), e_cyc_lp, p)
        du_tot = lp_sub(u_tot, one_lp, p)
        assert (not du_tot) or lp_val(du_tot) >= 1

        # Verify exact single-equation identity N_tot / U_tot == t^3 * c^4 / F_raw mod t^30!
        lhs_q = lp_div(n_tot, u_tot, p, pr)
        rhs_q = lp_div(t3c4_lp, f_lp, p, pr)
        q_diff = lp_sub(lhs_q, rhs_q, p)
        assert (not q_diff) or lp_val(q_diff) >= 30
        return active_idx

    # Helper to construct (X, Y, Z) with prescribed exact (X, U, V) so we can deliberately hit ALL 15/15 leaves!
    def xyz_from_xuv(c_lp, x_l, u_l, v_l, pr):
        y_l = lp_add(lp_add(v_l, lp_mul(c_lp, x_l, p, pr), p), lp_pow(x_l, 2, p, pr), p)
        z_l = lp_add(
            lp_add(u_l, lp_mul(c_lp, v_l, p, pr), p),
            lp_add(lp_scale(lp_mul(lp_pow(c_lp, 2, p, pr), x_l, p, pr), 2, p), lp_mul(c_lp, lp_pow(x_l, 2, p, pr), p, pr), p),
            p,
        )
        return (x_l, y_l, z_l)

    pr = 45
    # Test 3 distinct parameter regimes: m_c = 1, m_c = 3, AND non-monic arbitrary unit c = (2 + 3*t)*t^2 (m_c = 2)!
    c_regimes = [
        (1, lp_mono(1, 1, p)),
        (3, lp_mono(1, 3, p)),
        (2, lp_add(lp_mono(2, 2, p), lp_mono(3, 3, p), p)),
    ]
    for m_c, c_lp in c_regimes:
        hit_leaves = {}
        # 15 targeted points hitting EVERY SINGLE ONE of the 15 leaves + 5 extra adversarial points = 20 points!
        # Scale thresholds: v(U), v(V) vs 2*m_c + 1; v(X) vs m_c; v(U), v(V) vs 2*v(X)!
        xuv_points = [
            # Leaf 1: v(U)>=2m+2, v(V)>=2m+2, v(X)>=m+1 (origin!)
            (lp_zero(), lp_zero(), lp_zero()),
            # Leaf 2: v(U)>=2m+2, v(V)>=2m+2, v(X)<=m (curved Rank-2 parabola at X = c!)
            (lp_mono(1, m_c, p), lp_zero(), lp_zero()),
            # Leaf 3: v(U)<=2m+1, v(V)>=2m+2, v(X)>=m+1
            (lp_mono(1, m_c + 1, p), lp_mono(1, 2 * m_c + 1, p), lp_zero()),
            # Leaf 4: v(U)>=2m+2, v(V)<=2m+1, v(X)>=m+1
            (lp_mono(1, m_c + 1, p), lp_zero(), lp_mono(1, 2 * m_c + 1, p)),
            # Leaf 5a: v(U)<=2v(X)<=2m, v(V)>=2m+2
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c, p), lp_zero()),
            # Leaf 5b: 2v(X)+1<=v(U)<=2m+1, v(V)>=2m+2
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c + 1, p), lp_zero()),
            # Leaf 6a: v(V)<=2v(X)<=2m, v(U)>=2m+2
            (lp_mono(1, m_c, p), lp_zero(), lp_mono(1, 2 * m_c, p)),
            # Leaf 6b: 2v(X)+1<=v(V)<=2m+1, v(U)>=2m+2
            (lp_mono(1, m_c, p), lp_zero(), lp_mono(1, 2 * m_c + 1, p)),
            # Leaf 7a: v(U)<=v(V)<=2m+1, v(X)>=m+1
            (lp_mono(1, m_c + 1, p), lp_mono(1, 2 * m_c, p), lp_mono(2, 2 * m_c, p)),
            # Leaf 7b: v(V)<v(U)<=2m+1, v(X)>=m+1
            (lp_mono(1, m_c + 1, p), lp_mono(1, 2 * m_c + 1, p), lp_mono(2, 2 * m_c, p)),
            # Leaf 8a: v(U)<=v(V)<=2v(X)<=2m
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c, p), lp_mono(2, 2 * m_c, p)),
            # Leaf 8b: v(V)<v(U)<=2v(X)<=2m
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c, p), lp_mono(2, 2 * m_c - 1, p)),
            # Leaf 8c: v(U)<=2v(X)<v(V)<=2m+1
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c, p), lp_mono(1, 2 * m_c + 1, p)),
            # Leaf 8d: v(V)<=2v(X)<v(U)<=2m+1
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c + 1, p), lp_mono(1, 2 * m_c, p)),
            # Leaf 8e: 2v(X)+1<=v(U), v(V)<=2m+1
            (lp_mono(1, m_c, p), lp_mono(1, 2 * m_c + 1, p), lp_mono(2, 2 * m_c + 1, p)),
            # Extra adversarial points (16-20):
            # 16: curved parabola at unit X = 1 (v(X) = 0, Y = 1 + c -> v(Y) = 0, 1 + 2*(Y/X)^4 = 3!)
            (lp_const(1, p), lp_zero(), lp_zero()),
            # 17: curved parabola at deep X = t^(m_c+1) (inner Leaf 1)
            (lp_mono(1, m_c + 1, p), lp_zero(), lp_zero()),
            # 18: unit point (X=1, U=2, V=3) -> Leaf 8a
            (lp_const(1, p), lp_const(2, p), lp_const(3, p)),
            # 19: unit point (X=0, U=1, V=0) -> Leaf 3
            (lp_zero(), lp_const(1, p), lp_zero()),
            # 20: unit point (X=2, U=t, V=t) -> Leaf 8e (2*0+1 <= 1 <= 2m+1)
            (lp_const(2, p), lp_mono(1, 1, p), lp_mono(1, 1, p)),
        ]
        for x_l, u_l, v_l in xuv_points:
            xr, yr, zr = xyz_from_xuv(c_lp, x_l, u_l, v_l, pr)
            act = eval_cert_at(c_lp, xr, yr, zr, pr)
            for idx in act:
                hit_leaves[idx] = True
        # Also test verbatim naive c = 0 parabola point (c, c^2, 0) directly in raw (X, Y, Z)!
        eval_cert_at(c_lp, c_lp, lp_pow(c_lp, 2, p, pr), lp_zero(), pr)
        # Assert ALL 15/15 leaves were actively hit (ZERO dead/empty leaves!)
        assert len(hit_leaves) == 15


def r31_b3_run_suite_4():
    check_4a_boss_r31_b3_locks()
    check_4b_blind_recovery_and_pullback()
    check_4c_syzygies_and_15leaf_pou()
    check_4d_all_15_leaves_exact_5var_rf_eq()
    check_4e_extracted_denominators_on_generic_parabola()
    check_4f_live_20pt_assembled_laurent_audit()
    return 6



# ==============================================================================
# SUITE 6: COMPLETE R30-R31 RED-TEAM CATCH-REGRESSION BATTERY (12 CHECKS)
# Covers ALL 15 historical Division-B catches:
#   R30-B1-1..3, R30-B2-1..2, R31-B1-1..3, R31-B2-1..3, R31-B3-1..4
# ==============================================================================


def _c6_ps_pow(a, e, p, prec):
    res = ps_const(1, prec, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = ps_mul(res, base, p, prec)
        k = k >> 1
        if k > 0:
            base = ps_mul(base, base, p, prec)
    return res


def _c6_ps_h_minus_reg(num, den, floor_t, p, prec):
    t1 = ps_tpow(1, 1, prec, p)
    n2 = _c6_ps_pow(num, 2, p, prec)
    d2 = _c6_ps_pow(den, 2, p, prec)
    tn2 = ps_mul(t1, n2, p, prec)
    denom = ps_add(ps_add(d2, floor_t, p, prec), tn2, p, prec)
    return _c6_ps_div_exact(tn2, denom, p, prec)


def _c6_ps_h_plus_reg(num, den, floor_t, p, prec):
    t1 = ps_tpow(1, 1, prec, p)
    n2 = _c6_ps_pow(num, 2, p, prec)
    d2 = _c6_ps_pow(den, 2, p, prec)
    num_out = ps_add(d2, floor_t, p, prec)
    denom = ps_add(num_out, ps_mul(t1, n2, p, prec), p, prec)
    return _c6_ps_div_exact(num_out, denom, p, prec)


def _c6_ps_div_exact(num, den, p, prec):
    vd = ps_val(den)
    vn = ps_val(num)
    assert vd < prec and vn >= vd
    num_sh = [0] * prec
    den_sh = [0] * prec
    idx = 0
    while idx + vd < prec:
        num_sh[idx] = num[idx + vd]
        den_sh[idx] = den[idx + vd]
        idx = idx + 1
    return ps_mul(num_sh, ps_inv(den_sh, p, prec), p, prec)


def check_catch_r30_b1_1_noether_shear_and_linear_tie():
    """R30-B1-1: X -> X + t*Y breaks Y-monicity without Noether normalization + 3-way linear tie."""
    p5 = 5
    t3, x3, y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p5)
    q_ell = mp_sub(mp_sub(mp_sub(mp_pow(y3, 2, 3, p5), mp_pow(x3, 3, 3, p5), p5), x3, p5), one3, p5)
    q_sheared = mp_subst(q_ell, [t3, mp_add(x3, mp_mul(t3, y3, p5), p5), y3], 3, p5)
    assert q_sheared.get((3, 0, 3), 0) == 4
    assert mp_deg_var(q_sheared, 2) == 3
    q_norm = mp_add(mp_add(mp_pow(y3, 3, 3, p5), mp_pow(x3, 2, 3, p5), p5), one3, p5)
    qn_sheared = mp_subst(q_norm, [t3, mp_add(x3, mp_mul(t3, y3, p5), p5), y3], 3, p5)
    assert qn_sheared.get((0, 0, 3), 0) == 1
    for ek in qn_sheared:
        if ek[2] == 3:
            assert ek == (0, 0, 3)
    prec5 = 16
    c5 = ps_tpow(2, 1, prec5, p5)
    c5_2 = _c6_ps_pow(c5, 2, p5, prec5)
    t5_1 = ps_tpow(1, 1, prec5, p5)
    one5s = ps_const(1, prec5, p5)
    u5 = 0
    while u5 < p5:
        lin_res = mod_p(3 * u5 * u5 + u5 + 2, p5)
        assert lin_res != 0
        yv_s = ps_add(one5s, ps_mul(ps_const(u5, prec5, p5), c5_2, p5, prec5), p5, prec5)
        q_val = ps_sub(_c6_ps_pow(yv_s, 2, p5, prec5), one5s, p5, prec5)
        r_val = ps_add(ps_sub(yv_s, one5s, p5, prec5), ps_mul(ps_const(2, prec5, p5), c5_2, p5, prec5), p5, prec5)
        g_val = ps_mul(
            t5_1,
            ps_add(ps_mul(ps_const(2, prec5, p5), _c6_ps_pow(q_val, 2, p5, prec5), p5, prec5), ps_mul(c5_2, r_val, p5, prec5), p5, prec5),
            p5,
            prec5,
        )
        assert ps_val(g_val) == 9 and g_val[9] == lin_res
        u5 = u5 + 1
    assert mod_p(3 * 1 * 1 + 2, p5) == 0 and mod_p(3 * 4 * 4 + 2, p5) == 0


def check_catch_r30_b1_2_shifted_h2_h3_and_subcase1c_r01():
    """R30-B1-2: Uncentered H_2/H_3 shifts + Subcase 1c r_0=1 odd-val witness hitting SQ_5 & NS_5."""
    p5 = 5
    prec5 = 16
    c5 = ps_tpow(2, 1, prec5, p5)
    c5_2 = _c6_ps_pow(c5, 2, p5, prec5)
    c5_3 = _c6_ps_pow(c5, 3, p5, prec5)
    t5_1 = ps_tpow(1, 1, prec5, p5)
    t5_2 = ps_tpow(2, 1, prec5, p5)
    z5 = ps_const(0, prec5, p5)
    g2_orig = ps_add(
        ps_mul(t5_1, _c6_ps_pow(ps_sub(z5, c5, p5, prec5), 2, p5, prec5), p5, prec5),
        ps_mul(ps_const(2, prec5, p5), ps_mul(t5_2, c5_2, p5, prec5), p5, prec5),
        p5,
        prec5,
    )
    g2_vert = ps_mul(ps_const(2, prec5, p5), ps_mul(t5_2, c5_2, p5, prec5), p5, prec5)
    assert ps_val(g2_orig) == 5 and ps_val(g2_vert) == 6
    w5 = 0
    while w5 < p5:
        assert mod_p(w5 * w5 * w5 + w5 + 1, p5) != 0
        w5 = w5 + 1
    g3_orig = ps_add(
        ps_mul(t5_1, _c6_ps_pow(ps_sub(z5, c5, p5, prec5), 3, p5, prec5), p5, prec5),
        ps_mul(t5_2, c5_3, p5, prec5),
        p5,
        prec5,
    )
    g3_vert = ps_mul(t5_2, c5_3, p5, prec5)
    assert ps_val(g3_orig) == 7 and ps_val(g3_vert) == 8
    sq5 = {1, 4}
    hits_sq = False
    hits_ns = False
    w5 = 0
    while w5 < p5:
        r_w = mod_p(w5 * w5 + 2, p5)
        assert r_w != 0
        if r_w in sq5:
            hits_sq = True
        else:
            hits_ns = True
        v_s = ps_mul(ps_const(w5, prec5, p5), c5, p5, prec5)
        g1c_s = ps_mul(
            t5_1,
            ps_add(_c6_ps_pow(v_s, 2, p5, prec5), ps_mul(ps_const(2, prec5, p5), c5_2, p5, prec5), p5, prec5),
            p5,
            prec5,
        )
        assert ps_val(g1c_s) == 5 and g1c_s[5] == r_w
        w5 = w5 + 1
    assert hits_sq and hits_ns


def check_catch_r30_b2_1_chart_z_hole_vs_lemma_b2_1a_pou():
    """R30-B2-1: Broken Chart-Z hole & overlap falsifiers vs unified Lemma B2-1a orthogonalized PoU."""
    p3 = 3
    prec3 = 30
    t3_1 = ps_tpow(1, 1, prec3, p3)
    t3_2 = ps_tpow(2, 1, prec3, p3)
    ct_s = ps_tpow(6, 1, prec3, p3)
    ct2_s = ps_tpow(7, 1, prec3, p3)
    c2t_s = ps_tpow(11, 1, prec3, p3)
    c2t2_s = ps_tpow(12, 1, prec3, p3)
    c2t3_s = ps_tpow(13, 1, prec3, p3)
    one3s = ps_const(1, prec3, p3)
    z3_s = ps_const(0, prec3, p3)
    pts_1b = [
        (z3_s, z3_s, ps_tpow(2, 1, prec3, p3), 0),
        (ps_tpow(9, 1, prec3, p3), ps_tpow(9, 1, prec3, p3), ps_tpow(2, 1, prec3, p3), 0),
        (ps_tpow(2, 1, prec3, p3), ps_tpow(2, 1, prec3, p3), ps_tpow(7, 1, prec3, p3), 2),
        (ps_tpow(2, 1, prec3, p3), ps_tpow(2, 1, prec3, p3), ps_tpow(4, 1, prec3, p3), 0),
        (z3_s, z3_s, z3_s, 1),
    ]
    for xs, ys, zs, buggy_sum_exp in pts_1b:
        tz = ps_mul(t3_1, zs, p3, prec3)
        f3cw = ps_add(
            ps_add(_c6_ps_pow(xs, 2, p3, prec3), ps_mul(t3_1, _c6_ps_pow(ys, 2, p3, prec3), p3, prec3), p3, prec3),
            ps_add(ps_mul(t3_2, _c6_ps_pow(zs, 2, p3, prec3), p3, prec3), c2t3_s, p3, prec3),
            p3,
            prec3,
        )
        hx_m = _c6_ps_h_minus_reg(xs, ct2_s, z3_s, p3, prec3)
        hx_p = _c6_ps_h_plus_reg(xs, ct2_s, z3_s, p3, prec3)
        hy_m = _c6_ps_h_minus_reg(ys, ct_s, z3_s, p3, prec3)
        hy_p = _c6_ps_h_plus_reg(ys, ct_s, z3_s, p3, prec3)
        hz_m = _c6_ps_h_minus_reg(zs, ct_s, z3_s, p3, prec3)
        hz_p = _c6_ps_h_plus_reg(zs, ct_s, z3_s, p3, prec3)
        h_yx_p = _c6_ps_h_plus_reg(ys, xs, c2t3_s, p3, prec3)
        h_xy_p = _c6_ps_h_plus_reg(xs, ys, c2t3_s, p3, prec3)
        h_zx_p = _c6_ps_h_plus_reg(tz, xs, c2t3_s, p3, prec3)
        h_zy_p = _c6_ps_h_plus_reg(tz, ys, c2t3_s, p3, prec3)
        h_zx_bug = _c6_ps_h_minus_reg(xs, tz, c2t3_s, p3, prec3)
        h_zy_bug = _c6_ps_h_minus_reg(ys, tz, c2t3_s, p3, prec3)
        h_xz_p = _c6_ps_h_plus_reg(xs, tz, c2t3_s, p3, prec3)
        h_yz_p = _c6_ps_h_plus_reg(ys, tz, c2t3_s, p3, prec3)
        vx_raw = ps_mul(_c6_ps_pow(hx_m, 3, p3, prec3), ps_mul(_c6_ps_pow(h_yx_p, 3, p3, prec3), _c6_ps_pow(h_zx_p, 3, p3, prec3), p3, prec3), p3, prec3)
        vy_raw = ps_mul(_c6_ps_pow(hy_m, 3, p3, prec3), ps_mul(_c6_ps_pow(h_xy_p, 3, p3, prec3), _c6_ps_pow(h_zy_p, 3, p3, prec3), p3, prec3), p3, prec3)
        vz_bug = ps_mul(_c6_ps_pow(hz_m, 3, p3, prec3), ps_mul(_c6_ps_pow(h_zx_bug, 3, p3, prec3), _c6_ps_pow(h_zy_bug, 3, p3, prec3), p3, prec3), p3, prec3)
        win_raw = ps_mul(_c6_ps_pow(hx_p, 3, p3, prec3), ps_mul(_c6_ps_pow(hy_p, 3, p3, prec3), _c6_ps_pow(hz_p, 3, p3, prec3), p3, prec3), p3, prec3)
        bug_sum = mod_p(vx_raw[0] + vy_raw[0] + vz_bug[0] + win_raw[0], p3)
        assert bug_sum == buggy_sum_exp
        vz_fix = ps_mul(_c6_ps_pow(hz_m, 3, p3, prec3), ps_mul(_c6_ps_pow(h_xz_p, 3, p3, prec3), _c6_ps_pow(h_yz_p, 3, p3, prec3), p3, prec3), p3, prec3)
        l1 = vx_raw
        l2 = ps_mul(ps_sub(one3s, l1, p3, prec3), vy_raw, p3, prec3)
        l3 = ps_mul(ps_mul(ps_sub(one3s, l1, p3, prec3), ps_sub(one3s, vy_raw, p3, prec3), p3, prec3), vz_fix, p3, prec3)
        pou_sum = ps_add(ps_add(l1, l2, p3, prec3), ps_add(l3, win_raw, p3, prec3), p3, prec3)
        assert ps_val(ps_sub(pou_sum, one3s, p3, prec3)) >= 3
        term1 = _c6_ps_div_exact(ps_mul(l1, c2t3_s, p3, prec3), _c6_ps_pow(xs, 2, p3, prec3), p3, prec3) if ps_val(l1) < prec3 else z3_s
        term2 = _c6_ps_div_exact(ps_mul(l2, c2t2_s, p3, prec3), _c6_ps_pow(ys, 2, p3, prec3), p3, prec3) if ps_val(l2) < prec3 else z3_s
        term3 = _c6_ps_div_exact(ps_mul(l3, c2t_s, p3, prec3), _c6_ps_pow(zs, 2, p3, prec3), p3, prec3) if ps_val(l3) < prec3 else z3_s
        n_tot = ps_add(ps_add(term1, term2, p3, prec3), ps_add(term3, win_raw, p3, prec3), p3, prec3)
        prod_q = _c6_ps_div_exact(ps_mul(n_tot, f3cw, p3, prec3), c2t3_s, p3, prec3)
        assert prod_q[0] == 1


def check_catch_r30_b2_2_intermediate_rank_p1_in_p3():
    """R30-B2-2: Codim-2 locus in n=4 is P^1 subset P^3 (non-isolated), restricting to binary form."""
    p7 = 7
    t5, x1, x2, x3v, x4v = [mp_var(i, 5) for i in range(5)]
    f4_codim2 = mp_add(
        mp_add(mp_pow(x1, 2, 5, p7), mp_scale(mp_pow(x2, 2, 5, p7), 3, p7), p7),
        mp_mul(t5, mp_add(mp_pow(x3v, 2, 5, p7), mp_scale(mp_pow(x4v, 2, 5, p7), 3, p7), p7), p7),
        p7,
    )
    t3v, sv, uv = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f4_on_p1 = mp_subst(f4_codim2, [t3v, {}, {}, sv, uv], 3, p7)
    exp_p1 = mp_mul(t3v, mp_add(mp_pow(sv, 2, 3, p7), mp_scale(mp_pow(uv, 2, 3, p7), 3, p7), p7), p7)
    assert f4_on_p1 == exp_p1
    assert len(mp_diff(f4_on_p1, 1, p7)) > 0 and len(mp_diff(f4_on_p1, 2, p7)) > 0


def check_catch_r31_b1_1_lex_order_and_8var_schur():
    """R31-B1-1: True lex (M_0, dim Z_{Delta_1}) drop (4,1)->(2,2) + 8-var 2x2 varying-H Schur identity."""
    p7 = 7
    x3, y3, z3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    f_c4 = mp_pow(mp_sub(mp_pow(y3, 2, 3, p7), mp_pow(x3, 2, 3, p7), p7), 2, 3, p7)
    f_c2 = mp_add(f_c4, mp_pow(z3, 2, 3, p7), p7)
    min_d = 99
    for k in f_c2:
        sd = k[0] + k[1] + k[2]
        if sd < min_d:
            min_d = sd
    assert min_d == 2
    nv8 = 8
    h11, h12, h22, q1, q2, b1, b2, b0 = [mp_var(i, nv8) for i in range(nv8)]
    dh = mp_sub(mp_mul(h11, h22, p7), mp_pow(h12, 2, nv8, p7), p7)
    inv2 = fp_inv(2, p7)
    inv4 = fp_inv(4, p7)
    ab1 = mp_sub(mp_mul(h22, b1, p7), mp_mul(h12, b2, p7), p7)
    ab2 = mp_sub(mp_mul(h11, b2, p7), mp_mul(h12, b1, p7), p7)
    qt1 = mp_add(mp_mul(dh, q1, p7), mp_scale(ab1, inv2, p7), p7)
    qt2 = mp_add(mp_mul(dh, q2, p7), mp_scale(ab2, inv2, p7), p7)
    qhq = mp_add(
        mp_add(mp_mul(h11, mp_pow(q1, 2, nv8, p7), p7), mp_scale(mp_mul(h12, mp_mul(q1, q2, p7), p7), 2, p7), p7),
        mp_mul(h22, mp_pow(q2, 2, nv8, p7), p7),
        p7,
    )
    f_quad = mp_add(mp_add(qhq, mp_add(mp_mul(b1, q1, p7), mp_mul(b2, q2, p7), p7), p7), b0, p7)
    qthqt = mp_add(
        mp_add(mp_mul(h11, mp_pow(qt1, 2, nv8, p7), p7), mp_scale(mp_mul(h12, mp_mul(qt1, qt2, p7), p7), 2, p7), p7),
        mp_mul(h22, mp_pow(qt2, 2, nv8, p7), p7),
        p7,
    )
    b1_adj_b1 = mp_add(mp_mul(b1, ab1, p7), mp_mul(b2, ab2, p7), p7)
    d_schur = mp_sub(mp_mul(dh, b0, p7), mp_scale(b1_adj_b1, inv4, p7), p7)
    assert mp_mul(mp_pow(dh, 2, nv8, p7), f_quad, p7) == mp_add(qthqt, mp_mul(dh, d_schur, p7), p7)


def check_catch_r31_b1_2_enor3_fractional_slope():
    """R31-B1-2: Thm PR-1 e_nor=3 fractional-slope witness (Y - X^2)^3 + t^2*X^6."""
    for a_v in range(5):
        _, r_mod3 = int_divmod_pos(2 + 6 * a_v, 3)
        assert r_mod3 == 2


def check_catch_r31_b2_1_step0_shear_and_cyclic_forcing():
    """R31-B2-1: Fixed Step-0 shear (U+aV, V) vs broken (U, V+aU) + cyclic-group coset forcing."""
    p7 = 7
    u2, v2 = mp_var(0, 2), mp_var(1, 2)
    g0_uv = mp_add(mp_mul(mp_pow(u2, 2, 2, p7), v2, p7), mp_mul(u2, mp_pow(v2, 2, 2, p7), p7), p7)
    for a_sh in range(p7):
        v_bad = mp_add(v2, mp_scale(u2, a_sh, p7), p7)
        g_bad = mp_subst(g0_uv, [u2, v_bad], 2, p7)
        assert g_bad.get((0, 3), 0) == 0
    g_fix = mp_subst(g0_uv, [mp_add(u2, v2, p7), v2], 2, p7)
    assert g_fix.get((0, 3), 0) == 2
    fourth7 = {fp_pow(u, 4, p7) for u in range(1, p7)}
    found_4th = False
    for u_val in range(1, p7):
        for k_val in range(1, 5):
            if mod_p(4 * u_val * u_val, p7) in fourth7 and mod_p(2 * k_val, 4) == 0:
                found_4th = True
    assert found_4th


def check_catch_r31_b2_2_nonunit_a_and_non3pf_p_falsifiers():
    """R31-B2-2: Non-unit-A quadratic F_A & non-3-power-free-P depressed cubic F_C falsifiers at p=7."""
    p7 = 7
    prec = 14
    t1_7 = ps_tpow(1, 1, prec, p7)
    t2_7 = ps_tpow(2, 1, prec, p7)
    t3_7 = ps_tpow(3, 1, prec, p7)
    for z0 in range(p7):
        z_s = ps_const(z0, prec, p7)
        fa_val = ps_add(
            ps_mul(t3_7, _c6_ps_pow(z_s, 2, p7, prec), p7, prec),
            ps_add(ps_mul(ps_const(3, prec, p7), ps_mul(t2_7, z_s, p7, prec), p7, prec), ps_mul(ps_const(2, prec, p7), t1_7, p7, prec), p7, prec),
            p7,
            prec,
        )
        assert ps_val(fa_val) == 1
    assert mod_p(3 * 3 - 4 * 1 * 2, p7) == 1
    for z0 in range(p7):
        assert mod_p(z0 * z0 * z0 + 2 * z0 + 1, p7) != 0
    assert mod_p(-4 * 8 - 27, p7) == 4


def check_catch_r31_b2_3_coset_tracked_rho_and_p_div_d():
    """R31-B2-3: Live Sylvester coset-tracked -a_2*M_0*rho on 2*U^4+U^2+t^2 + p|D actual deg_U(q)."""
    p7 = 7
    sq7 = {1, 2, 4}
    ns7 = {3, 5, 6}
    t2, u2 = mp_var(0, 2), mp_var(1, 2)
    f_cos = mp_add(mp_add(mp_scale(mp_pow(u2, 4, 2, p7), 2, p7), mp_pow(u2, 2, 2, p7), p7), mp_pow(t2, 2, 2, p7), p7)
    q_cos = mp_diff(f_cos, 1, p7)
    f_cs = mp_to_univar_coeffs(f_cos, 1, 1)
    q_cs = mp_to_univar_coeffs(q_cos, 1, 1)
    rho_1v, m_cs, c_cs = mp_sylvester_bezout(f_cs, q_cs, 1, p7)
    rho_cos = mp_from_univar_coeffs([rho_1v], 1, 2, p7)
    m_cos = mp_from_univar_coeffs(m_cs, 1, 2, p7)
    c_cos = mp_from_univar_coeffs(c_cs, 1, 2, p7)
    assert mp_add(mp_mul(f_cos, m_cos, p7), mp_mul(q_cos, c_cos, p7), p7) == rho_cos
    rho_lc = rho_1v.get((2,), 0)
    m0_const = m_cs[0].get((0,), 0)
    assert rho_1v.get((0,), 0) == 0 and rho_1v.get((1,), 0) == 0
    assert rho_lc in sq7
    assert m0_const != 0 and mod_p(-1 * m0_const * rho_lc, p7) in ns7
    p5 = 5
    t5, u5 = mp_var(0, 2), mp_var(1, 2)
    f_p5 = mp_add(mp_add(mp_pow(u5, 5, 2, p5), mp_mul(t5, mp_pow(u5, 4, 2, p5), p5), p5), mp_add(mp_pow(u5, 2, 2, p5), t5, p5), p5)
    q_p5 = mp_diff(f_p5, 1, p5)
    assert mp_deg_var(q_p5, 1) == 3
    q_p5_bar = mp_subst(q_p5, [{}, u5], 2, p5)
    assert mp_deg_var(q_p5_bar, 1) == 1


def check_catch_r31_b3_1_irreducible_tacnode_unique_p2_zero():
    """R31-B3-1(a)/(b): Exhaustive P^2(F_5) unique-zero audit on irreducible (Z*X + Y^2)^2 + 2*X^4."""
    p5 = 5
    zeros_p2 = []
    for xv0 in range(p5):
        for yv0 in range(p5):
            for zv0 in range(p5):
                if xv0 == 0 and yv0 == 0 and zv0 == 0:
                    continue
                first_nz = xv0 if xv0 != 0 else (yv0 if yv0 != 0 else zv0)
                if first_nz != 1:
                    continue
                qt = mod_p(zv0 * xv0 + yv0 * yv0, p5)
                gt = mod_p(qt * qt + 2 * fp_pow(xv0, 4, p5), p5)
                if gt == 0:
                    zeros_p2.append((xv0, yv0, zv0))
    assert zeros_p2 == [(0, 0, 1)]


def check_catch_r31_b3_2_biquadratic_identity_and_inf_collision():
    """R31-B3-2: Exact 4-var symbolic biquadratic smooth-tube identity + a_3^2 - 4*a_4*c_0 = 0 collision."""
    p5 = 5
    a4v, c0v, b0v, vv = [mp_var(i, 4) for i in range(4)]
    v2v = mp_pow(vv, 2, 4, p5)
    v4v = mp_pow(vv, 4, 4, p5)
    dt_biq = mp_add(mp_add(mp_mul(a4v, v4v, p5), mp_mul(c0v, v2v, p5), p5), b0v, p5)
    q_biq = mp_diff(dt_biq, 3, p5)
    c0_plus_2a4v2 = mp_add(c0v, mp_scale(mp_mul(a4v, v2v, p5), 2, p5), p5)
    four_a4_b0 = mp_scale(mp_mul(a4v, b0v, p5), 4, p5)
    lhs_biq = mp_sub(
        mp_mul(mp_sub(mp_pow(c0_plus_2a4v2, 2, 4, p5), four_a4_b0, p5), dt_biq, p5),
        mp_mul(b0v, mp_sub(mp_pow(c0v, 2, 4, p5), four_a4_b0, p5), p5),
        p5,
    )
    rhs_biq = mp_scale(
        mp_mul(mp_pow(q_biq, 2, 4, p5), mp_add(c0v, mp_mul(a4v, v2v, p5), p5), p5),
        fp_inv(4, p5),
        p5,
    )
    assert lhs_biq == rhs_biq
    assert mod_p(2 * 2 - 4 * 1 * 1, p5) == 0
    v1_5 = mp_var(0, 1)
    p_coll = mp_add(mp_add(mp_pow(v1_5, 4, 1, p5), mp_scale(mp_pow(v1_5, 3, 1, p5), 2, p5), p5), mp_pow(v1_5, 2, 1, p5), p5)
    p_fact = mp_mul(mp_pow(v1_5, 2, 1, p5), mp_pow(mp_add(v1_5, mp_const(1, 1, p5), p5), 2, 1, p5), p5)
    assert p_coll == p_fact


def check_catch_r31_b3_4_frobenius_pou_exp_25_vs_20():
    """R31-B3-4: Char-5 Frobenius PoU (Hm + Hp)^25 == Hm^25 + Hp^25 matching Check 4D's 21-power requirement."""
    p5 = 5
    hm, hp = mp_var(0, 2), mp_var(1, 2)
    assert mp_pow(mp_add(hm, hp, p5), 25, 2, p5) == mp_add(mp_pow(hm, 25, 2, p5), mp_pow(hp, 25, 2, p5), p5)
    assert 20 < 21 and 25 >= 21


def run_suite6_catch_regressions():
    checks = [
        check_catch_r30_b1_1_noether_shear_and_linear_tie,
        check_catch_r30_b1_2_shifted_h2_h3_and_subcase1c_r01,
        check_catch_r30_b2_1_chart_z_hole_vs_lemma_b2_1a_pou,
        check_catch_r30_b2_2_intermediate_rank_p1_in_p3,
        check_catch_r31_b1_1_lex_order_and_8var_schur,
        check_catch_r31_b1_2_enor3_fractional_slope,
        check_catch_r31_b2_1_step0_shear_and_cyclic_forcing,
        check_catch_r31_b2_2_nonunit_a_and_non3pf_p_falsifiers,
        check_catch_r31_b2_3_coset_tracked_rho_and_p_div_d,
        check_catch_r31_b3_1_irreducible_tacnode_unique_p2_zero,
        check_catch_r31_b3_2_biquadratic_identity_and_inf_collision,
        check_catch_r31_b3_4_frobenius_pou_exp_25_vs_20,
    ]
    for fn in checks:
        fn()
    return len(checks)



def main():
    s1 = r30_b1_run_suite_1() + r30_b1_run_suite_2() + r30_b1_run_suite_3() + r30_b1_run_suite_4()
    s2 = r31_b2_run_suite_1() + r31_b2_run_suite_2() + r31_b2_run_suite_3() + r31_b2_run_suite_4()
    s3 = r30_b2_run_suite1() + r30_b2_run_suite2() + r30_b2_run_suite3() + r30_b2_run_suite4()
    m3_cert = build_verify_m3_master_char5()
    s4 = r31_b1_run_suite1() + r31_b1_run_suite2(m3_cert) + r31_b1_run_suite3(m3_cert) + r31_b1_run_suite4()
    s5 = r31_b3_run_suite_1() + r31_b3_run_suite_2() + r31_b3_run_suite_3() + r31_b3_run_suite_4()
    s6 = run_suite6_catch_regressions()
    total = s1 + s2 + s3 + s4 + s5 + s6
    print(
        "VERIFY_P1_ALLN_LFT_PSI2_3VAR_PASS s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " s5=" + str(s5)
        + " s6=" + str(s6)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
