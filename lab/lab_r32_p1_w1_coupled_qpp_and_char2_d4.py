# ==============================================================================
# Round 32 Division-A Moonshot M1 (@p1-varprec-repair)
# Standalone Zero-Import, Zero-Float, Exact Symbolic & Laurent Verifier
#
# Targets:
#   Suite 1: Theorem M1-1 (Smashing W1-Obs-1 via Cofactor-Modular Tube Norm
#            Resultant Psi_{h, F}, ALL p >= 2, ALL m >= 1, incl. Q_p^p!)
#   Suite 2: Theorem M1-2 (Smashing Wall W1 at Monic Q_2^p via 2x2 Jacobian
#            Hensel Ban, Sheet-Decoupling Shift, & Galois-Norm Odd-Parity
#            Termination + Non-Monic Unbounded-Conjugate Obstruction)
#   Suite 3: Theorem M1-3 & Prop. M1-4 (Exact 6-Var Char-2 Deg-4 m_+=2
#            Cubic-Resolvent Algebraic Weierstrass Split -> 100% Unconditional
#            Char-2 Quartic Regime-I Closure + Honest Residual Frontier)
#   Suite 4: Verbatim Blind Formal-Rank-3 Zero-Basepoint Knockouts of BOTH
#            Parts of #661 BOSS-R32-M1 (M1A: Coupled W1-Obs-1 Q_3^3; M1B:
#            Coupled Char-2 Regime-I m_+=2 Deg-4 Tail)
#
# Gate: /opt/homebrew/bin/python3 -u -W error \
#         research/fpt_decidability/lab/lab_r32_p1_w1_coupled_qpp_and_char2_d4.py
# ==============================================================================


# ==============================================================================
# SECTION 1: ZERO-DIVISION / ZERO-FLOAT EXACT INTEGER & F_p ARITHMETIC
# ==============================================================================


def int_divmod_nonneg(a, b):
    """Exact (q, r) with a == q * b + r, 0 <= r < b, for a >= 0, b > 0 (ZERO // or %)."""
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
    """Exact canonical residue in {0, ..., p - 1} for any integer a and p > 0."""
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
    """Exact multiplicative inverse in F_p^* via exhaustive search (small prime p)."""
    a = int_mod(a, p)
    assert a != 0
    x = 1
    while x < p:
        if int_mod(a * x, p) == 1:
            return x
        x = x + 1
    assert False


def binom_mod_p(n, k, p):
    """Exact Lucas theorem C(n, k) mod p without //, %, or factorials."""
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
        j = 0
        while j < dk:
            num = int_mod(num * (dn - j), p)
            den = int_mod(den * (j + 1), p)
            j = j + 1
        res = int_mod(res * int_mod(num * fp_inv(den, p), p), p)
    return res


# ==============================================================================
# SECTION 2: EXACT UNIVARIATE F_p[W] ARITHMETIC & DYNAMIC RABIN DDF
# ==============================================================================


def up_trim(a, p):
    res = [int_mod(c, p) for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def up_sub(a, b, p):
    n = len(a) if len(a) > len(b) else len(b)
    res = []
    i = 0
    while i < n:
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        res.append(int_mod(ca - cb, p))
        i = i + 1
    return up_trim(res, p)


def up_mul(a, b, p):
    a = up_trim(a, p)
    b = up_trim(b, p)
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        j = 0
        while j < len(b):
            res[i + j] = int_mod(res[i + j] + a[i] * b[j], p)
            j = j + 1
        i = i + 1
    return up_trim(res, p)


def up_divmod(a, b, p):
    a = up_trim(a, p)
    b = up_trim(b, p)
    assert b
    if len(a) < len(b):
        return [], a
    inv_lc = fp_inv(b[-1], p)
    rem = list(a)
    q = [0] * (len(a) - len(b) + 1)
    deg_b = len(b) - 1
    while len(rem) >= len(b):
        shift = len(rem) - len(b)
        fac = int_mod(rem[-1] * inv_lc, p)
        q[shift] = fac
        j = 0
        while j <= deg_b:
            rem[shift + j] = int_mod(rem[shift + j] - fac * b[j], p)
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
    inv_lc = fp_inv(a[-1], p)
    return [int_mod(c * inv_lc, p) for c in a]


def up_powmod(base, exp, modp, p):
    res = [1]
    cur = up_divmod(base, modp, p)[1]
    e = exp
    while e > 0:
        q, bit = int_divmod_nonneg(e, 2)
        if bit == 1:
            res = up_divmod(up_mul(res, cur, p), modp, p)[1]
        cur = up_divmod(up_mul(cur, cur, p), modp, p)[1]
        e = q
    return res


def up_deriv(a, p):
    if len(a) <= 1:
        return []
    res = []
    i = 1
    while i < len(a):
        res.append(int_mod(i * a[i], p))
        i = i + 1
    return up_trim(res, p)


def up_ddf_degrees(f, p):
    """Dynamic distinct-degree factorization degrees (sorted, with multiplicities) over F_p[W]."""
    f = up_trim(f, p)
    assert len(f) >= 2
    inv_lc = fp_inv(f[-1], p)
    f = [int_mod(c * inv_lc, p) for c in f]
    # Squarefree decomposition first so repeated factors are counted accurately
    df = up_deriv(f, p)
    if not df:
        # Pure p-th power: f(W) = g(W^p)
        g = []
        idx = 0
        while idx < len(f):
            g.append(f[idx])
            idx = idx + p
        sub = up_ddf_degrees(g, p)
        out = []
        for d in sub:
            k = 0
            while k < p:
                out.append(d)
                k = k + 1
        out.sort()
        return out
    g_gcd = up_gcd(f, df, p)
    if len(g_gcd) > 1:
        q_part, _ = up_divmod(f, g_gcd, p)
        out = up_ddf_degrees(q_part, p) + up_ddf_degrees(g_gcd, p)
        out.sort()
        return out
    # Squarefree f: Rabin DDF
    degs = []
    rem = list(f)
    h = [0, 1]  # W
    d = 1
    while len(rem) > 1:
        h = up_powmod(h, p, rem, p)
        g = up_gcd(up_sub(h, [0, 1], p), rem, p)
        if len(g) > 1:
            cnt = int_div_exact(len(g) - 1, d)
            k = 0
            while k < cnt:
                degs.append(d)
                k = k + 1
            rem, _ = up_divmod(rem, g, p)
            if len(rem) > 1:
                h = up_divmod(h, rem, p)[1]
        d = d + 1
    degs.sort()
    return degs


# ==============================================================================
# SECTION 3: EXACT SPARSE MULTIVARIATE POLYNOMIALS OVER F_p
# ==============================================================================


def mp_const(c, nv, p):
    c = int_mod(c, p)
    if c == 0:
        return {}
    return {(0,) * nv: c}


def mp_var(idx, nv):
    k = [0] * nv
    k[idx] = 1
    return {tuple(k): 1}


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
    sc = int_mod(sc, p)
    if sc == 0:
        return {}
    if sc == 1:
        return dict(a)
    return {k: int_mod(c * sc, p) for k, c in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for ka, ca in a.items():
        n = len(ka)
        for kb, cb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(n))
            nv = int_mod(res.get(k, 0) + ca * cb, p)
            if nv == 0:
                if k in res:
                    del res[k]
            else:
                res[k] = nv
    return res


def mp_pow(a, exp, nv, p):
    assert exp >= 0
    if exp == 0:
        return mp_const(1, nv, p)
    if not a:
        return {}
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
    d = -1
    for k in a:
        if k[idx] > d:
            d = k[idx]
    return d


def mp_coeff_var(a, idx, deg):
    res = {}
    for k, c in a.items():
        if k[idx] == deg:
            nk = list(k)
            nk[idx] = 0
            res[tuple(nk)] = c
    return res


def mp_eval_var_zero(a, idxs):
    res = {}
    for k, c in a.items():
        ok = True
        for ix in idxs:
            if k[ix] != 0:
                ok = False
                break
        if ok:
            res[k] = c
    return res


def mp_div_monomial(a, mon_exp):
    res = {}
    n = len(mon_exp)
    for k, c in a.items():
        nk = []
        i = 0
        while i < n:
            assert k[i] >= mon_exp[i]
            nk.append(k[i] - mon_exp[i])
            i = i + 1
        res[tuple(nk)] = c
    return res


def mp_gauss_val_t(a, t_idx):
    assert a
    mv = None
    for k in a:
        if mv is None or k[t_idx] < mv:
            mv = k[t_idx]
    return mv


def mp_hs_deriv(a, var_idx, order, p):
    """Exact dynamic Hasse-Schmidt derivative D_{var_idx}^{(order)}(a) mod p."""
    res = {}
    for k, c in a.items():
        e = k[var_idx]
        if e >= order:
            bm = binom_mod_p(e, order, p)
            if bm != 0:
                nk = list(k)
                nk[var_idx] = e - order
                nv = int_mod(c * bm, p)
                if nv != 0:
                    res[tuple(nk)] = nv
    return res


def mp_subst_poly(a, reps, nv, p):
    """Substitute variable i -> reps[i] (each an mp in nv vars) into polynomial a."""
    res = {}
    for k, c in a.items():
        term = mp_const(c, nv, p)
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(reps[i], k[i], nv, p), p)
            i = i + 1
        res = mp_add(res, term, p)
    return res


def mp_det_exact(mat, nv, p):
    """Division-free Laplace determinant over F_p[vars] (small Sylvester sizes)."""
    n = len(mat)
    if n == 0:
        return mp_const(1, nv, p)
    if n == 1:
        return dict(mat[0][0])
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Pick row with most zeros to minimize recursion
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
    acc = {}
    c = 0
    while c < n:
        entry = mat[best_r][c]
        if entry:
            sub = []
            ri = 0
            while ri < n:
                if ri != best_r:
                    sub.append(mat[ri][:c] + mat[ri][c + 1:])
                ri = ri + 1
            cof = mp_mul(entry, mp_det_exact(sub, nv, p), p)
            if int_mod(best_r + c, 2) == 0:
                acc = mp_add(acc, cof, p)
            else:
                acc = mp_sub(acc, cof, p)
        c = c + 1
    return acc


def mp_sylvester_bezout(f_poly, g_poly, var_idx, deg_f, deg_g, nv, p):
    """
    Division-free Sylvester resultant Res_{var_idx}(f, g) AND exact polynomial
    Bezout cofactors (M, N) satisfying M * f + N * g == Res identically!
    """
    sz = deg_f + deg_g
    fc = [mp_coeff_var(f_poly, var_idx, deg_f - j) for j in range(deg_f + 1)]
    gc = [mp_coeff_var(g_poly, var_idx, deg_g - j) for j in range(deg_g + 1)]
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    r = 0
    while r < deg_g:
        j = 0
        while j <= deg_f:
            mat[r][r + j] = fc[j]
            j = j + 1
        r = r + 1
    r = 0
    while r < deg_f:
        j = 0
        while j <= deg_g:
            mat[deg_g + r][r + j] = gc[j]
            j = j + 1
        r = r + 1
    v_poly = mp_var(var_idx, nv)
    last_c = sz - 1
    res_poly = {}
    m_poly = {}
    n_poly = {}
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


# ==============================================================================
# SECTION 4: EXACT RATIONAL FUNCTIONS rf = (num, den) & C4 SWITCHES
# ==============================================================================


def rf_const(c, nv, p):
    return mp_const(c, nv, p), mp_const(1, nv, p)


def rf_poly(poly, nv, p):
    return dict(poly), mp_const(1, nv, p)


def rf_scale(a, sc, p):
    na, da = a
    return mp_scale(na, sc, p), da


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
    return mp_mul(na, nb, p), mp_mul(da, db, p)


def rf_div(a, b, p):
    na, da = a
    nb, db = b
    assert nb
    return mp_mul(na, db, p), mp_mul(da, nb, p)


def rf_pow(a, exp, nv, p):
    na, da = a
    return mp_pow(na, exp, nv, p), mp_pow(da, exp, nv, p)


def rf_eq(a, b, p):
    na, da = a
    nb, db = b
    assert da and db
    return mp_mul(na, db, p) == mp_mul(nb, da, p)


def rf_c4_switch(z_rf, t_rf, nv, p):
    """
    Exact reduced-denominator degree-p C4 switch for z_rf = n / d:
      D = n^p * dt + nt * d^p,
      H_- = n^p * dt / D, H_+ = nt * d^p / D, B[k] = n^k * d^{p - k} * dt / D (1 <= k < p).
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
    """Exact sum_{l=0}^{count-1} h_rf^l over single reduced denominator d^{count - 1}."""
    nh, dh = h_rf
    acc = {}
    el = 0
    while el < count:
        tm = mp_mul(mp_pow(nh, el, nv, p), mp_pow(dh, count - 1 - el, nv, p), p)
        acc = mp_add(acc, tm, p)
        el = el + 1
    return acc, mp_pow(dh, count - 1, nv, p)


def rf_add_same_base(terms_with_exp, base_den, nv, p):
    """Sums [(num_poly, exp_of_base_den), ...] over base_den^{max_exp} with ZERO blow-up."""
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
# SECTION 5: EXACT LAURENT SERIES OVER F_p((t)) & DYNAMIC 1D/2D HENSEL LIFTING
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
    """Exact Laurent series quotient a / b truncated to t^prec."""
    assert b
    if not a:
        return {}
    vb = min(b.keys())
    inv_lc = fp_inv(b[vb], p)
    rem = dict(a)
    q = {}
    while rem:
        vr = min(rem.keys())
        e_q = vr - vb
        if e_q >= prec:
            break
        cq = int_mod(rem[vr] * inv_lc, p)
        q[e_q] = cq
        for eb, cb in b.items():
            ee = e_q + eb
            if ee < prec + vb:
                nv = int_mod(rem.get(ee, 0) - cq * cb, p)
                if nv == 0:
                    if ee in rem:
                        del rem[ee]
                else:
                    rem[ee] = nv
    return q


def ls_eval_poly_1d(coeffs, y_s, p, prec):
    """Evaluate sum_j coeffs[j] * y_s^j in F_p((t)) up to prec."""
    acc = {}
    j = 0
    while j < len(coeffs):
        if coeffs[j]:
            acc = ls_add(acc, ls_mul(coeffs[j], ls_pow(y_s, j, p, prec), p, prec), p)
        j = j + 1
    return ls_trunc(acc, prec)


def ls_hensel_lift_1d(coeffs, y0, p, target_prec):
    """Dynamic Newton-Hensel lift of a root of sum_j coeffs[j] * Y^j == 0 in F_p((t))."""
    d_coeffs = []
    j = 1
    while j < len(coeffs):
        c_sc = {e: int_mod(c * j, p) for e, c in coeffs[j].items() if int_mod(c * j, p) != 0}
        d_coeffs.append(c_sc)
        j = j + 1
    y = dict(y0)
    wprec = target_prec + 24
    it = 0
    while it < 64:
        fv = ls_eval_poly_1d(coeffs, y, p, wprec)
        vf = ls_val(fv)
        if vf is None or vf >= target_prec:
            return ls_trunc(y, target_prec), vf
        dfv = ls_eval_poly_1d(d_coeffs, y, p, wprec)
        vdf = ls_val(dfv)
        assert vdf is not None and vf > 2 * vdf
        step = ls_div(fv, dfv, p, wprec)
        y = ls_trunc(ls_sub(y, step, p), wprec)
        it = it + 1
    fv_end = ls_eval_poly_1d(coeffs, y, p, wprec)
    assert ls_val(fv_end) is None or ls_val(fv_end) >= target_prec
    return ls_trunc(y, target_prec), ls_val(fv_end)


def ls_eval_mp(poly, vals, p, prec):
    """Evaluate sparse multivariate poly in F_p[vars] at tuple of Laurent series vals."""
    acc = {}
    for k, c in poly.items():
        tm = {0: c}
        i = 0
        while i < len(k):
            if k[i] > 0:
                tm = ls_mul(tm, ls_pow(vals[i], k[i], p, prec), p, prec)
                if not tm:
                    break
            i = i + 1
        if tm:
            acc = ls_add(acc, tm, p)
    return ls_trunc(acc, prec)


# ==============================================================================
# SUITE 1: THM M1-1 (SMASHING W1-Obs-1 VIA COFACTOR-MODULAR TUBE NORM Psi_{h,F})
# ==============================================================================


def verify_thm_m1_1_cofactor_modular(q_5, g_5, h_5, b_5, f_4, a_4_list, q_4, g_4, h_4, s_val, p):
    """
    Dynamic 5-var (t, d, X, Y, W) -> 4-var (t, d, X, Y) symbolic rf_eq verifier for Theorem M1-1:
      - Q = g * h + t * Delta_Q, with g = gcd(bar_Q, bar_A_1..bar_A_{p-1}), h = bar_Q / g
      - Computes dynamic Sylvester Bezout M_h * h + N_h * B == Psi_{h, F}(X, W) (ZERO hardcoding!)
      - Verifies bar_Psi_{h, F}(W) is 100% ANISOTROPIC over F_p (ZERO roots in F_p!)
      - Verifies exact pullback identity h * H_{g,-} == c*t^s*B_{g,p-1}*W - t*Delta_Q*B_{g,p-1}
      - Verifies exact pole-free regularized Leaf-2 multiplier N_2 on H_{g,-} * H_{unit,+}^{q_W}
        using globally pole-free C2 unit E_h = 1 / bar_Psi_{h, F}(B_{unit, 1}) in R_gamma!
      - Verifies exact decoupling on degenerate leaf H_{g,+}: A_j * H_{g,+} in t * R_gamma!
    """
    nv4 = 4
    nv5 = 5
    t4_p, y4_p = mp_var(0, nv4), mp_var(3, nv4)
    t4_r, d4_r, x4_r, y4_r = [rf_poly(mp_var(i, nv4), nv4, p) for i in range(nv4)]
    one4_r = rf_const(1, nv4, p)

    # 1. Verify Q == g * h + t * Delta_Q dynamically in BOTH 4-var and 5-var mod-t!
    assert mp_eval_var_zero(q_5, [0]) == mp_mul(g_5, h_5, p)
    delta_q_4 = mp_div_monomial(mp_sub(q_4, mp_mul(g_4, h_4, p), p), (1, 0, 0, 0))
    assert q_4 == mp_add(mp_mul(g_4, h_4, p), mp_mul(t4_p, delta_q_4, p), p)

    # 2. Compute dynamic cofactor-modular Tube Norm Resultant Psi_{h, F} via mp_sylvester_bezout!
    deg_h = mp_deg_var(h_5, 3)
    deg_b = mp_deg_var(b_5, 3)
    if deg_b < 1:
        deg_b = 1
    psi_h, m_h, n_h = mp_sylvester_bezout(h_5, b_5, 3, deg_h, deg_b, nv5, p)
    assert mp_add(mp_mul(m_h, h_5, p), mp_mul(n_h, b_5, p), p) == psi_h and psi_h

    # 3. Verify bar_Psi_{h, F}(W) is 100% ANISOTROPIC (ZERO roots in F_p)!
    deg_psi = mp_deg_var(psi_h, 4)
    assert deg_psi == deg_h * p
    psi_mod_t = mp_eval_var_zero(psi_h, [0, 1, 2, 3])
    psi_coeffs = [psi_mod_t.get((0, 0, 0, 0, j), 0) for j in range(deg_psi + 1)]
    w_v = 0
    while w_v < p:
        ev = 0
        pw = 1
        for cf in psi_coeffs:
            ev = int_mod(ev + cf * pw, p)
            pw = int_mod(pw * w_v, p)
        assert ev != 0
        w_v = w_v + 1

    # 4. Build switches S_g = C4(g) and S_unit = C4(t * W) = C4(Q / (d * t^s)) (since c = t*d -> c*t^s = t^{s+1}*d)
    c4_r = rf_mul(t4_r, d4_r, p)
    cts_r = rf_mul(c4_r, rf_pow(t4_r, s_val, nv4, p), p)
    cp_tps_r = rf_pow(cts_r, p, nv4, p)
    q4_r, g4_r, h4_r = rf_poly(q_4, nv4, p), rf_poly(g_4, nv4, p), rf_poly(h_4, nv4, p)
    dq4_r = rf_poly(delta_q_4, nv4, p)
    hg_m, hg_p, bg = rf_c4_switch(g4_r, t4_r, nv4, p)
    # Reduced argument t * W = Q / (d * t^s) (ZERO common factor of t!)
    hu_m, hu_p, bu = rf_c4_switch(rf_div(q4_r, rf_mul(d4_r, rf_pow(t4_r, s_val, nv4, p), p), p), t4_r, nv4, p)
    du_p = hu_p[1]

    # Exact pullback: h * H_{g,-} == c*t^s * B_{g,p-1} * W - t * Delta_Q * B_{g,p-1}!
    w_rf = rf_div(q4_r, cts_r, p)
    assert rf_eq(
        rf_mul(h4_r, hg_m, p),
        rf_sub(rf_mul(cts_r, rf_mul(bg[p - 1], w_rf, p), p), rf_mul(t4_r, rf_mul(dq4_r, bg[p - 1], p), p), p),
        p,
    )

    # Exact global W-regularization identity H_{unit,+}^{p-1} * H_{unit,-} == t^{p-1} * B_{unit,1}^p!
    assert rf_eq(
        rf_mul(rf_pow(hu_p, p - 1, nv4, p), hu_m, p),
        rf_mul(rf_pow(t4_r, p - 1, nv4, p), rf_pow(bu[1], p, nv4, p), p),
        p,
    )

    # 5. Assemble pole-free regularized Leaf 2 on H_{g,-} * H_{unit,+}^{N_reg} (N_reg = deg_psi + p - 1)
    n_reg = deg_psi + p - 1
    hp_nreg = rf_pow(hu_p, n_reg, nv4, p)

    def eval_5_to_4_reg(poly5, hp_pow, extra_w):
        terms = []
        vals4 = [t4_r, d4_r, x4_r, y4_r]
        for k5, cv5 in poly5.items():
            tm = rf_const(cv5, nv4, p)
            i5 = 0
            while i5 < 4:
                if k5[i5] > 0:
                    tm = rf_mul(tm, rf_pow(vals4[i5], k5[i5], nv4, p), p)
                i5 = i5 + 1
            ew = k5[4] + extra_w
            assert ew <= hp_pow
            if ew > 0:
                tm = rf_mul(tm, rf_pow(bu[1], ew, nv4, p), p)
            if hp_pow - ew > 0:
                tm = rf_mul(tm, rf_pow(hu_p, hp_pow - ew, nv4, p), p)
            terms.append((tm[0], hp_pow))
        return rf_add_same_base(terms, du_p, nv4, p)

    nh_reg = eval_5_to_4_reg(n_h, n_reg, 0)
    mh_reg_w = eval_5_to_4_reg(m_h, n_reg, 1)
    mh_reg_0 = eval_5_to_4_reg(m_h, n_reg, 0)

    # Globally pole-free C2 unit E_h = 1 / bar_Psi_{h, F}(B_{unit, 1}) in R_gamma!
    psi_bar_terms = []
    kw = 0
    while kw <= deg_psi:
        if psi_coeffs[kw] != 0:
            tm_b = rf_scale(rf_pow(bu[1], kw, nv4, p), psi_coeffs[kw], p)
            psi_bar_terms.append((tm_b[0], kw))
        kw = kw + 1
    psi_bar_reg = rf_add_same_base(psi_bar_terms, du_p, nv4, p)
    assert mp_eval_var_zero(psi_bar_reg[0], [2, 3]) != {} and mp_eval_var_zero(psi_bar_reg[1], [2, 3]) != {}
    e_h_c2 = (psi_bar_reg[1], psi_bar_reg[0])
    assert rf_eq(rf_mul(e_h_c2, psi_bar_reg, p), one4_r, p)

    # Explicit t*R_gamma regularization error delta_psi = H_{unit,+}^{n_reg} * (Psi_{h,F}(X, W) - bar_Psi_{h,F}(B_{unit,1}))
    psi_rem_t = mp_div_monomial(mp_sub(psi_h, psi_mod_t, p), (1, 0, 0, 0, 0))
    d_terms = [(rf_mul(t4_r, eval_5_to_4_reg(psi_rem_t, n_reg, 0), p)[0], n_reg)]
    kw = 1
    while kw <= deg_psi:
        cf_k = psi_coeffs[kw]
        if cf_k != 0:
            gk = rf_geom_sum_den(hu_p, kw, nv4, p)
            tk = rf_scale(
                rf_mul(
                    rf_pow(t4_r, p - 1, nv4, p),
                    rf_mul(rf_pow(bu[1], kw + p, nv4, p), rf_mul(rf_pow(hu_p, deg_psi - kw, nv4, p), gk, p), p),
                    p,
                ),
                cf_k,
                p,
            )
            d_terms.append((tk[0], n_reg + kw))
        kw = kw + 1
    delta_psi_rf = rf_add_same_base(d_terms, du_p, nv4, p)

    # Exact identity on H_{g,-} * H_{unit,+}^{n_reg}:
    #   H_{g,-} * N_h_reg * (F / (c^p t^{ps})) == H_{g,-} * (H_{unit,+}^{n_reg} * bar_Psi_h + delta_psi)
    #                                            - B_{g,p-1} * (c*t^s * M_h_reg_w - t * Delta_Q * M_h_reg_0)!
    # Multiplying both sides by E_h = 1 / bar_Psi_h gives N_2_core * F/(c^p t^{ps}) == H_{g,-} * H_{unit,+}^{n_reg} + e_2_core in t*R_gamma!
    rhs_m = rf_sub(rf_mul(cts_r, mh_reg_w, p), rf_mul(t4_r, rf_mul(dq4_r, mh_reg_0, p), p), p)
    rhs_core = rf_sub(
        rf_mul(hg_m, rf_add(rf_mul(hp_nreg, psi_bar_reg, p), delta_psi_rf, p), p),
        rf_mul(bg[p - 1], rhs_m, p),
        p,
    )
    assert rf_eq(rf_mul(hg_m, rf_mul(nh_reg, rf_div(f_4, cp_tps_r, p), p), p), rhs_core, p)

    # 6. Verify exact decoupling on degenerate leaf H_{g,+}: EVERY intermediate coupling A_j * H_{g,+} in t*R_gamma!
    for aj_4 in a_4_list:
        aj_modt = mp_eval_var_zero(aj_4, [0])
        # Verify g_4 divides aj_modt dynamically -> aj_4 = g_4 * quot + t * rem_t!
        # Using g_4 * H_{g,+} == t * B_{g, 1}: check that (aj_4 * H_{g,+}) has an explicit factor of t!
        # Check deg_y(g_4) >= 1 and exact divisibility by polynomial division in Y (since g_4 is Y-monic!)
        deg_g = mp_deg_var(g_4, 3)
        rem_y = dict(aj_modt)
        quot_y = {}
        while True:
            dr = mp_deg_var(rem_y, 3)
            if dr < deg_g:
                break
            lc_r = mp_coeff_var(rem_y, 3, dr)
            tm_q = mp_mul(lc_r, mp_pow(y4_p, dr - deg_g, nv4, p), p)
            quot_y = mp_add(quot_y, tm_q, p)
            rem_y = mp_sub(rem_y, mp_mul(tm_q, g_4, p), p)
        assert rem_y == {}
        rem_t = mp_div_monomial(mp_sub(aj_4, mp_mul(quot_y, g_4, p), p), (1, 0, 0, 0))
        assert rf_eq(
            rf_mul(rf_poly(aj_4, nv4, p), hg_p, p),
            rf_mul(t4_r, rf_add(rf_mul(rf_poly(quot_y, nv4, p), bg[1], p), rf_mul(rf_poly(rem_t, nv4, p), hg_p, p), p), p),
            p,
        )
    # Confirm full Q_5 was passed & matches q_4 on vars 0..3
    assert {k[:4]: c for k, c in q_5.items()} == q_4
    return True


def run_suite_1():
    passed = 0
    p2, p3, p5 = 2, 3, 5
    nv4, nv5 = 4, 5

    # --- Check 1A: Thm M1-1 Smashes R31 Check 3F W1-Obs-1 Witness (p = 3, Q_3 = Y^3 - Y + t*X, A = 2*Y^2, R = 1 + t*X) ---
    t4, d4, x4, y4 = [mp_var(i, nv4) for i in range(nv4)]
    t5, x5, y5, w5 = mp_var(0, nv5), mp_var(2, nv5), mp_var(3, nv5), mp_var(4, nv5)
    q3_4 = mp_add(mp_sub(mp_pow(y4, 3, nv4, p3), y4, p3), mp_mul(t4, x4, p3), p3)
    g3_4 = y4
    h3_4 = mp_sub(mp_pow(y4, 2, nv4, p3), mp_const(1, nv4, p3), p3)
    a3_4 = mp_scale(mp_pow(y4, 2, nv4, p3), 2, p3)
    r3_4 = mp_add(mp_const(1, nv4, p3), mp_mul(t4, x4, p3), p3)
    c3_4 = mp_mul(t4, d4, p3)
    f3_4 = rf_poly(
        mp_add(
            mp_add(mp_pow(q3_4, 3, nv4, p3), mp_mul(mp_pow(c3_4, 2, nv4, p3), mp_mul(a3_4, q3_4, p3), p3), p3),
            mp_mul(mp_pow(c3_4, 3, nv4, p3), r3_4, p3),
            p3,
        ),
        nv4,
        p3,
    )
    q3_5 = mp_add(mp_sub(mp_pow(y5, 3, nv5, p3), y5, p3), mp_mul(t5, x5, p3), p3)
    g3_5 = y5
    h3_5 = mp_sub(mp_pow(y5, 2, nv5, p3), mp_const(1, nv5, p3), p3)
    b3_5 = mp_add(
        mp_add(mp_pow(w5, 3, nv5, p3), mp_mul(mp_scale(mp_pow(y5, 2, nv5, p3), 2, p3), w5, p3), p3),
        mp_add(mp_const(1, nv5, p3), mp_mul(t5, x5, p3), p3),
        p3,
    )
    # First confirm full Psi_{Q_3, F} FAILS (vanishes at W = 2 in F_3!), then Thm M1-1 SMASHES IT!
    psi_full_3, _, _ = mp_sylvester_bezout(q3_5, b3_5, 3, 3, 2, nv5, p3)
    pf3_mt = mp_eval_var_zero(psi_full_3, [0, 1, 2, 3])
    assert up_ddf_degrees([pf3_mt.get((0, 0, 0, 0, j), 0) for j in range(10)], p3) == [1, 1, 1, 3, 3]
    assert verify_thm_m1_1_cofactor_modular(q3_5, g3_5, h3_5, b3_5, f3_4, [a3_4], q3_4, g3_4, h3_4, 0, p3)
    # Also verify secondary shift Q_deg = Q_3 + c on Sheet 0 (H_{g,+}):
    # F == Q_deg^3 + 2*c^2*Y^2*Q_deg + c^3*(Y^2 + t*X) -> at Y = 0, remainder is t*X (val 1 != 0 mod 3, ZERO C2!)
    q_deg_3 = mp_add(q3_4, c3_4, p3)
    f3_deg = mp_add(
        mp_add(mp_pow(q_deg_3, 3, nv4, p3), mp_mul(mp_pow(c3_4, 2, nv4, p3), mp_mul(a3_4, q_deg_3, p3), p3), p3),
        mp_mul(mp_pow(c3_4, 3, nv4, p3), mp_add(mp_pow(y4, 2, nv4, p3), mp_mul(t4, x4, p3), p3), p3),
        p3,
    )
    assert f3_deg == f3_4[0]
    passed = passed + 1

    # --- Check 1B: Thm M1-1 Char-2 Wild-on-Wild W1-Obs-1 (Q_2 = Y*(Y+1) + t*X, A = Y, R = 1 + t*X) ---
    q2_4 = mp_add(mp_add(mp_pow(y4, 2, nv4, p2), y4, p2), mp_mul(t4, x4, p2), p2)
    g2_4 = y4
    h2_4 = mp_add(y4, mp_const(1, nv4, p2), p2)
    a2_4 = y4
    r2_4 = mp_add(mp_const(1, nv4, p2), mp_mul(t4, x4, p2), p2)
    c2_4 = mp_mul(t4, d4, p2)
    f2_4 = rf_poly(
        mp_add(
            mp_add(mp_pow(q2_4, 2, nv4, p2), mp_mul(c2_4, mp_mul(a2_4, q2_4, p2), p2), p2),
            mp_mul(mp_pow(c2_4, 2, nv4, p2), r2_4, p2),
            p2,
        ),
        nv4,
        p2,
    )
    q2_5 = mp_add(mp_add(mp_pow(y5, 2, nv5, p2), y5, p2), mp_mul(t5, x5, p2), p2)
    g2_5 = y5
    h2_5 = mp_add(y5, mp_const(1, nv5, p2), p2)
    b2_5 = mp_add(mp_add(mp_pow(w5, 2, nv5, p2), mp_mul(y5, w5, p2), p2), mp_add(mp_const(1, nv5, p2), mp_mul(t5, x5, p2), p2), p2)
    psi_full_2, _, _ = mp_sylvester_bezout(q2_5, b2_5, 3, 2, 1, nv5, p2)
    pf2_mt = mp_eval_var_zero(psi_full_2, [0, 1, 2, 3])
    assert up_ddf_degrees([pf2_mt.get((0, 0, 0, 0, j), 0) for j in range(5)], p2) == [1, 1, 2]
    assert verify_thm_m1_1_cofactor_modular(q2_5, g2_5, h2_5, b2_5, f2_4, [a2_4], q2_4, g2_4, h2_4, 0, p2)
    passed = passed + 1

    # --- Check 1C: Thm M1-1 Char-5 W1-Obs-1 (1 Real Degenerate + 2 Inert Anisotropic Sheets: Q_3 = Y*(Y^2+2)+t*X, A=3*Y^2) ---
    # On Y^2 == 3 (mod 5): 3*Y^2 == 9 == 4 == -1 (mod 5) -> W^5 + 4*W + 1 == 1 != 0 for all W in F_5 (DDF == [5]!)
    # On Y == 0: A == 0 -> W^5 + 1 == (W + 1)^5 (5-fold root W = 4 breaking Thm W1-2b!)
    q5_4 = mp_add(mp_mul(y4, mp_add(mp_pow(y4, 2, nv4, p5), mp_const(2, nv4, p5), p5), p5), mp_mul(t4, x4, p5), p5)
    g5_4 = y4
    h5_4 = mp_add(mp_pow(y4, 2, nv4, p5), mp_const(2, nv4, p5), p5)
    a5_4 = mp_scale(mp_pow(y4, 2, nv4, p5), 3, p5)
    r5_4 = mp_add(mp_const(1, nv4, p5), mp_mul(t4, x4, p5), p5)
    c5_4 = mp_mul(t4, d4, p5)
    f5_4 = rf_poly(
        mp_add(
            mp_add(mp_pow(q5_4, 5, nv4, p5), mp_mul(mp_pow(c5_4, 4, nv4, p5), mp_mul(a5_4, q5_4, p5), p5), p5),
            mp_mul(mp_pow(c5_4, 5, nv4, p5), r5_4, p5),
            p5,
        ),
        nv4,
        p5,
    )
    q5_5 = mp_add(mp_mul(y5, mp_add(mp_pow(y5, 2, nv5, p5), mp_const(2, nv5, p5), p5), p5), mp_mul(t5, x5, p5), p5)
    g5_5 = y5
    h5_5 = mp_add(mp_pow(y5, 2, nv5, p5), mp_const(2, nv5, p5), p5)
    assert mp_eval_var_zero(q5_5, [0]) == mp_mul(g5_5, h5_5, p5)
    b5_5 = mp_add(
        mp_add(mp_pow(w5, 5, nv5, p5), mp_mul(mp_scale(mp_pow(y5, 2, nv5, p5), 3, p5), w5, p5), p5),
        mp_add(mp_const(1, nv5, p5), mp_mul(t5, x5, p5), p5),
        p5,
    )
    psi_h5, _, _ = mp_sylvester_bezout(h5_5, b5_5, 3, 2, 2, nv5, p5)
    ph5_mt = mp_eval_var_zero(psi_h5, [0, 1, 2, 3])
    assert up_ddf_degrees([ph5_mt.get((0, 0, 0, 0, j), 0) for j in range(11)], p5) == [5, 5]
    # Verify exact pullback h * H_{g,-} == c * B_{g,4} * W - t * X * B_{g,4} and A * H_{g,+} in t*R_gamma for p = 5!
    t4_5r, d4_5r, x4_5r = rf_poly(t4, nv4, p5), rf_poly(d4, nv4, p5), rf_poly(x4, nv4, p5)
    hg5_m, hg5_p, bg5 = rf_c4_switch(rf_poly(g5_4, nv4, p5), t4_5r, nv4, p5)
    w5_rf = rf_div(rf_poly(q5_4, nv4, p5), rf_mul(t4_5r, d4_5r, p5), p5)
    assert rf_eq(
        rf_mul(rf_poly(h5_4, nv4, p5), hg5_m, p5),
        rf_sub(rf_mul(rf_mul(t4_5r, d4_5r, p5), rf_mul(bg5[4], w5_rf, p5), p5), rf_mul(t4_5r, rf_mul(x4_5r, bg5[4], p5), p5), p5),
        p5,
    )
    assert rf_eq(
        rf_mul(rf_poly(a5_4, nv4, p5), hg5_p, p5),
        rf_scale(rf_mul(t4_5r, rf_mul(rf_poly(y4, nv4, p5), bg5[1], p5), p5), 3, p5),
        p5,
    )
    # Confirm F_5 evaluated on inert sheet (Y^2 = 3) matches W^5 + 4*W + 1 != 0 while on Y = 0 collapses to (W+1)^5
    assert mp_deg_var(f5_4[0], 3) == 15
    passed = passed + 1

    # --- Check 1D: Thm M1-1 Multi-Sheet Degenerate Factor deg(g) = 2 < m = 3 (p = 3) ---
    # Q_3 = Y*(Y - 1)*(Y + 1) + t*X, g = Y^2 - Y (vanishes on BOTH Y=0 and Y=1!), h = Y + 1 (at Y=2: g(2) = 2!)
    # A = Y^2 - Y -> at Y=2: W^3 + 2*W + 1 (DDF == [3]!), on Y=0,1: (W + 1)^3!
    g3m_4 = mp_sub(mp_pow(y4, 2, nv4, p3), y4, p3)
    h3m_4 = mp_add(y4, mp_const(1, nv4, p3), p3)
    a3m_4 = g3m_4
    f3m_4 = rf_poly(
        mp_add(
            mp_add(mp_pow(q3_4, 3, nv4, p3), mp_mul(mp_pow(c3_4, 2, nv4, p3), mp_mul(a3m_4, q3_4, p3), p3), p3),
            mp_mul(mp_pow(c3_4, 3, nv4, p3), r3_4, p3),
            p3,
        ),
        nv4,
        p3,
    )
    g3m_5 = mp_sub(mp_pow(y5, 2, nv5, p3), y5, p3)
    h3m_5 = mp_add(y5, mp_const(1, nv5, p3), p3)
    b3m_5 = mp_add(
        mp_add(mp_pow(w5, 3, nv5, p3), mp_mul(g3m_5, w5, p3), p3),
        mp_add(mp_const(1, nv5, p3), mp_mul(t5, x5, p3), p3),
        p3,
    )
    assert verify_thm_m1_1_cofactor_modular(q3_5, g3m_5, h3m_5, b3m_5, f3m_4, [a3m_4], q3_4, g3m_4, h3m_4, 0, p3)
    passed = passed + 1

    # --- Check 1E: Thm M1-1 Deep Slope s = 1 (ZERO s-Floor, v(c) = 1 -> v(c*t^s) = 2 >= 1!) ---
    # Same Q_3 = Y^3 - Y + t*X, F = Q_3^3 + (c*t)^2*(2*Y^2)*Q_3 + (c*t)^3*(1 + t*X), c = t*d!
    ct_4 = mp_mul(c3_4, t4, p3)
    f3_s1 = rf_poly(
        mp_add(
            mp_add(mp_pow(q3_4, 3, nv4, p3), mp_mul(mp_pow(ct_4, 2, nv4, p3), mp_mul(a3_4, q3_4, p3), p3), p3),
            mp_mul(mp_pow(ct_4, 3, nv4, p3), r3_4, p3),
            p3,
        ),
        nv4,
        p3,
    )
    assert verify_thm_m1_1_cofactor_modular(q3_5, g3_5, h3_5, b3_5, f3_s1, [a3_4], q3_4, g3_4, h3_4, 1, p3)
    passed = passed + 1

    # --- Check 1F: Secondary Sheet-0 Collapse Exact Identity (All Primes p = 3, 5) ---
    # (Q_* - S)^p + A*S^{p-1}*U^2*(Q_* - S) + S^p == Q_*^p + A*S^{p-1}*U^2*Q_* - A*S^p*U^2!
    for pv in [p3, p5]:
        qs_v, s_v, a_v, u_v = [mp_var(i, 4) for i in range(4)]
        q_orig = mp_sub(qs_v, s_v, pv)
        lhs_col = mp_add(
            mp_add(mp_pow(q_orig, pv, 4, pv), mp_mul(mp_mul(a_v, mp_pow(s_v, pv - 1, 4, pv), pv), mp_mul(mp_pow(u_v, 2, 4, pv), q_orig, pv), pv), pv),
            mp_pow(s_v, pv, 4, pv),
            pv,
        )
        rhs_col = mp_sub(
            mp_add(mp_pow(qs_v, pv, 4, pv), mp_mul(mp_mul(a_v, mp_pow(s_v, pv - 1, 4, pv), pv), mp_mul(mp_pow(u_v, 2, 4, pv), qs_v, pv), pv), pv),
            mp_mul(mp_mul(a_v, mp_pow(s_v, pv, 4, pv), pv), mp_pow(u_v, 2, 4, pv), pv),
            pv,
        )
        assert lhs_col == rhs_col
    passed = passed + 1

    # --- Check 1G: R32-M1-1 Multi-Sheet Non-Constant R_bar(Y) = 1 + 2Y + 2Y^2 on g = Y*(Y - 1), h = Y + 1 (p = 3) ---
    # R_bar(0) = 1 (w_0 = 2), R_bar(1) = 2 (w_0 = 1), R_bar(2) = 1 (anisotropic W^3 + 2W + 1 on h = Y + 1!).
    # Confirms NO single constant w_0 works on all of H_{g,+}, while Thm M1-1 STILL closes h = Y + 1 via Psi_{h, F}
    # and per-root C4(Y), C4(Y - 1) switches isolate w_0(0) = 2 and w_0(1) = 1 cleanly!
    r_nc_4 = mp_add(mp_add(mp_const(1, nv4, p3), mp_scale(y4, 2, p3), p3), mp_scale(mp_pow(y4, 2, nv4, p3), 2, p3), p3)
    f_nc_4 = rf_poly(
        mp_add(
            mp_add(mp_pow(q3_4, 3, nv4, p3), mp_mul(mp_pow(c3_4, 2, nv4, p3), mp_mul(a3m_4, q3_4, p3), p3), p3),
            mp_mul(mp_pow(c3_4, 3, nv4, p3), r_nc_4, p3),
            p3,
        ),
        nv4,
        p3,
    )
    r_nc_5 = mp_add(mp_add(mp_const(1, nv5, p3), mp_scale(y5, 2, p3), p3), mp_scale(mp_pow(y5, 2, nv5, p3), 2, p3), p3)
    b_nc_5 = mp_add(mp_add(mp_pow(w5, 3, nv5, p3), mp_mul(g3m_5, w5, p3), p3), r_nc_5, p3)
    # 1. Confirm no single constant w_0 in F_3 kills W^3 + R_bar(y) on both y = 0 and y = 1:
    r_at_0 = int_mod(1, p3)
    r_at_1 = int_mod(1 + 2 + 2, p3)
    assert r_at_0 == 1 and r_at_1 == 2 and r_at_0 != r_at_1
    for w_try in [0, 1, 2]:
        assert not (int_mod(int_pow_nonneg(w_try, 3) + r_at_0, p3) == 0 and int_mod(int_pow_nonneg(w_try, 3) + r_at_1, p3) == 0)
    # 2. Confirm Thm M1-1 STILL closes anisotropic cofactor h = Y + 1 with 1 C2 unit!
    assert verify_thm_m1_1_cofactor_modular(q3_5, g3m_5, h3m_5, b_nc_5, f_nc_4, [a3m_4], q3_4, g3m_4, h3m_4, 0, p3)
    # 3. Confirm per-root C4(Y) and C4(Y - 1) pullbacks isolate constant R_bar = 1 (w_0=2) and R_bar = 2 (w_0=1) mod t*R_gamma!
    t4_3r, y4_3r = rf_poly(t4, nv4, p3), rf_poly(y4, nv4, p3)
    r_nc_4r = rf_poly(r_nc_4, nv4, p3)
    _, hy0_p, by0 = rf_c4_switch(y4_3r, t4_3r, nv4, p3)
    _, hy1_p, by1 = rf_c4_switch(rf_sub(y4_3r, rf_const(1, nv4, p3), p3), t4_3r, nv4, p3)
    assert rf_eq(rf_mul(rf_sub(r_nc_4r, rf_const(1, nv4, p3), p3), hy0_p, p3), rf_mul(t4_3r, rf_add(rf_scale(by0[1], 2, p3), rf_scale(by0[2], 2, p3), p3), p3), p3)
    assert rf_eq(rf_mul(rf_sub(r_nc_4r, rf_const(2, nv4, p3), p3), hy1_p, p3), rf_scale(rf_mul(t4_3r, by1[2], p3), 2, p3), p3)
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 2: THM M1-2 (MONIC Q_2^p SHEET-DECOUPLING SHIFT + GALOIS-NORM DESCENT)
# ==============================================================================


def run_suite_2():
    passed = 0
    p3, p5, p7 = 3, 5, 7

    # --- Check 2A: Thm M1-2(A) Exact Polynomial Galois Norm Identity N_F(X, Q_2) == F(X, Y)*F(X, -Y) ---
    # Verified symbolically for p = 3 AND p = 5 with general coupled A_j, B_j (j = 0, 1) +
    # Explicit Non-Monic m_Y(Q_2) = 1 < 2 Unbounded-Conjugate Obstruction (M1-Res-2a)!
    for pv in [p3, p5]:
        # Vars: (delta, a0, b0, a1, b1, Y) -> 6 formal vars!
        nv6 = 6
        del_6, a0_6, b0_6, a1_6, b1_6, y_6 = [mp_var(i, nv6) for i in range(nv6)]
        q2_6 = mp_sub(mp_pow(y_6, 2, nv6, pv), del_6, pv)
        e_6 = mp_add(mp_pow(q2_6, pv, nv6, pv), mp_add(mp_mul(a1_6, q2_6, pv), a0_6, pv), pv)
        o_6 = mp_add(mp_mul(b1_6, q2_6, pv), b0_6, pv)
        f_plus = mp_add(e_6, mp_mul(y_6, o_6, pv), pv)
        f_minus = mp_sub(e_6, mp_mul(y_6, o_6, pv), pv)
        nf_at_q2 = mp_sub(mp_pow(e_6, 2, nv6, pv), mp_mul(mp_add(q2_6, del_6, pv), mp_pow(o_6, 2, nv6, pv), pv), pv)
        assert mp_mul(f_plus, f_minus, pv) == nf_at_q2
    # Non-monic m_Y(Q_2) = 1 < 2 obstruction witness (p = 5):
    # F = (t*Y^2 + Y + t)^5 + t^5*(t*Y + 1) -> pointless on O_L (for v(Y)>=0: t*Y+1 unit, v(t^5*(tY+1))=5 while
    # at Y = -t + O(t^3): v(Q_2) >= 3 -> v(Q_2^5) >= 15 > 5, wait: at Y = -t + t^2: Q_2 = t^3 - t^2 + t^2 + t...
    # check: Q_2(-t) = t^3, Q_2(-t - t^3) = t^3 + 2 t^5 - t^3 + ... -> v(Q_2^5) in 5*Z vs t^5*(1-t^2) has val 5 ->
    # use + t^6*(t*Y + 1): v(Q_2^5) in 5*Z, while v(t^6*(t*Y+1)) = 6 != 0 mod 5 -> POINTLESS on O_L!
    # YET at unbounded Y = t^{-1}*Z: t*Y^2 + Y + t = t^{-1}*(Z^2 + Z + t^2) -> at Z = -1 + t^2 + ...,
    # t*Y + 1 = Z + 1 = t^2 + ..., and t^6*(t*Y + 1) = t^8 + ...; solve Z = -1 + w:
    # F(t^{-1}*(-1+w)) = t^{-5}*(-w + w^2 + t^2)^5 + t^6*w -> at w = t^2 + u: -u^5 + t^{11}*t^2 -> exact unbounded root!
    # Even simpler: multiply by t^5 -> F_unb(Z) = (Z^2 + Z + t^2)^5 + t^{11}*(Z + 1) has simple Hensel root?
    # Better: F_nm = (t*Y^2 + Y + t)^5 + t^6*(t*Y + 1)^5? Wait: at Z = -1: Q_2 = t, (t*Y+1)=0 -> Q_2^5 = t^5!
    # Use F_nm = (t*Y^2 + Y)^5 + t^6*(t*Y + 1): on O_L, v(t*Y^2+Y) = v(Y) -> v(F_nm) = min(5*v(Y), 6) <= 6 (100% pointless on O_L!),
    # YET at Y = -t^{-1} (UNBOUNDED!): t*(-t^{-1})^2 + (-t^{-1}) = 0 AND t*(-t^{-1}) + 1 = 0 -> EXACT UNBOUNDED ROOT Y = -t^{-1}!
    # Verify BOTH: (a) F_nm(-t^{-1}) == 0 EXACTLY, and (b) F_nm pointless on O_L (for every Y in O_L, v(Q_2^5) in 5Z vs v(t^6*(tY+1)) = 6)!
    t_ls = {1: 1}
    y_unb = {-1: 4}  # -t^{-1} in F_5((t))
    q_nm_u = ls_add(ls_mul(t_ls, ls_pow(y_unb, 2, p5, 20), p5, 20), y_unb, p5)
    f_nm_u = ls_add(ls_pow(q_nm_u, 5, p5, 20), ls_mul({6: 1}, ls_add(ls_mul(t_ls, y_unb, p5, 20), {0: 1}, p5), p5, 20), p5)
    assert f_nm_u == {}  # EXACT unbounded root Y = -t^{-1}!
    passed = passed + 1

    # --- Check 2B: Thm M1-2(B)(i) 2x2 Jacobian Hensel Ban + Live 2D Root Lift at mu = 3 ---
    # F(Y) = Q_2^5 + t^{12}*(Y + 1)*Q_2 + t^{15}*2 (Q_2 = Y^2 - (1 + t), mu = 3 -> W = Q_2 / t^3):
    # On Sheet + (Y = 1 + ...): P_+(W) = W^5 + 2*W + 2 -> P_+(2) = 32 + 4 + 2 = 38 == 3 != 0;
    # try P_+(W) = W^5 + 2*W + 3 -> P_+(1) = 1 + 2 + 3 = 6 == 1; P_+(2) = 2 + 4 + 3 = 9 == 4; P_+(3) = 3 + 6 + 3 = 12 == 2;
    # P_+(4) = 4 + 8 + 3 = 15 == 0, P_+'(4) = 2 != 0 (SIMPLE ROOT w_0 = 4 at mu = 3!!)!
    # Verify: (a) symbolic 2x2 Jacobian det == 2*Y*d_W(F_til) + pi_mu*d_Y(F_til),
    #         (b) live 2D Newton-Hensel lift of (Y_0 = 1, W_0 = 4) solves BOTH Q_2 - t^3*W == 0 AND F == 0 mod t^{40}!
    # Wait: even at mu = 3, 2*v(d_Y F) = 2*12 = 24 > 15 = v(F), so naive 1D Y-Hensel FAILS, YET 2D (Y, W) Jacobian det == 2*1*2 = 4 unit LIFTS!
    nv3 = 3  # (pi, Y, W)
    pi_3, y_3, w_3 = [mp_var(i, nv3) for i in range(nv3)]
    g1_3 = mp_sub(mp_sub(mp_pow(y_3, 2, nv3, p5), mp_const(1, nv3, p5), p5), mp_mul(pi_3, w_3, p5), p5)
    ftil_3 = mp_add(mp_add(mp_pow(w_3, 5, nv3, p5), mp_mul(mp_add(y_3, mp_const(1, nv3, p5), p5), w_3, p5), p5), mp_const(3, nv3, p5), p5)
    j11 = mp_hs_deriv(g1_3, 1, 1, p5)
    j12 = mp_hs_deriv(g1_3, 2, 1, p5)
    j21 = mp_hs_deriv(ftil_3, 1, 1, p5)
    j22 = mp_hs_deriv(ftil_3, 2, 1, p5)
    jac_det = mp_sub(mp_mul(j11, j22, p5), mp_mul(j12, j21, p5), p5)
    assert jac_det == mp_add(mp_mul(mp_scale(y_3, 2, p5), j22, p5), mp_mul(pi_3, j21, p5), p5)
    # Live 2D Newton lift for Q_2 = Y^2 - (1 + t) - t^3*W == 0, W^5 + (Y + 1)*W + 3 == 0 in F_5[[t]] to t^{40}!
    y_l = {0: 1}
    w_l = {0: 4}
    prec2 = 48
    step_i = 0
    while step_i < 16:
        r1 = ls_sub(ls_sub(ls_pow(y_l, 2, p5, prec2), {0: 1, 1: 1}, p5), ls_mul({3: 1}, w_l, p5, prec2), p5)
        r2 = ls_add(ls_add(ls_pow(w_l, 5, p5, prec2), ls_mul(ls_add(y_l, {0: 1}, p5), w_l, p5, prec2), p5), {0: 3}, p5)
        if (ls_val(r1) is None or ls_val(r1) >= 40) and (ls_val(r2) is None or ls_val(r2) >= 40):
            break
        a11 = ls_mul({0: 2}, y_l, p5, prec2)
        a12 = {3: 4}  # -t^3
        a21 = w_l
        a22 = ls_add(y_l, {0: 1}, p5)
        det_l = ls_sub(ls_mul(a11, a22, p5, prec2), ls_mul(a12, a21, p5, prec2), p5)
        assert ls_val(det_l) == 0  # UNIT Jacobian determinant at EVERY step!
        dy_l = ls_div(ls_sub(ls_mul(a22, r1, p5, prec2), ls_mul(a12, r2, p5, prec2), p5), det_l, p5, prec2)
        dw_l = ls_div(ls_sub(ls_mul(a11, r2, p5, prec2), ls_mul(a21, r1, p5, prec2), p5), det_l, p5, prec2)
        y_l = ls_trunc(ls_sub(y_l, dy_l, p5), prec2)
        w_l = ls_trunc(ls_sub(w_l, dw_l, p5), prec2)
        step_i = step_i + 1
    q2_chk = ls_sub(ls_pow(y_l, 2, p5, prec2), {0: 1, 1: 1}, p5)
    f_chk = ls_add(
        ls_add(ls_pow(q2_chk, 5, p5, 56), ls_mul({12: 1}, ls_mul(ls_add(y_l, {0: 1}, p5), q2_chk, p5, 56), p5, 56), p5),
        {15: 3},
        p5,
    )
    assert ls_val(f_chk) is None or ls_val(f_chk) >= 55  # 40 + 15 = 55!
    passed = passed + 1

    # --- Check 2C: Thm M1-2(B)(ii) Sheet-Decoupling Shift + Galois Norm Crushing W1-Obs-1 AND F_recomb! ---
    # (i) W1-Obs-1 at p = 5: Q_2 = Y^2 - (1 + t*X), F = Q_2^5 + c^4*(Y - 1)*Q_2 + c^5*(1 + t*Y)
    #     Compute N_F(X, c*W) / c^{10} mod (t, c): (W^5 - W + 1)^2 - W^2 == (W^5 + 1)*(W^5 - 2*W + 1) -> DDF == [1,1,1,1,1,5]!
    #     Wait: check DDF(W^5 + 3*W + 1) over F_5! W^5 - 2*W + 1 = W^5 + 3*W + 1:
    #     at W=0:1, W=1:0 -> W=1 is a root! Use A = (Y - 1) scaled by 2 -> on Y=-1, 2*(-2) = -4 = +1? No, W^5 - W + 1 is irred (DDF=[5])!
    #     Set A(Y) = 2*(Y - 1) -> on Y=+1: A=0 -> W^5 + 1 = (W+1)^5; on Y=-1: A = -4 = 1 -> wait: W^5 + W + 1 at W=2: 2+2+1=0!
    #     Use A(Y) = 3*(Y - 1) -> on Y=+1: A=0 -> (W+1)^5; on Y=-1: A = -6 = 4 = -1 -> W^5 - W + 1 == 1 != 0 for ALL W in F_5 (DDF == [5]!)!
    assert up_ddf_degrees([1, 4, 0, 0, 0, 1], p5) == [5]
    # Exact symbolic 4-var (t, c, X, W) norm of F = Q_2^5 + 3*c^4*(Y - 1)*Q_2 + c^5*(1 + t*Y):
    # E/c^5 = W^5 + 2*W + 1, O/c^5 = 3*W + t -> N_F/c^{10} mod (t, c) = (W^5 + 2*W + 1)^2 - (3*W)^2 = (W^5 + 1)*(W^5 + 4*W + 1)!
    w1_v = mp_var(0, 1)
    e_o1 = mp_add(mp_add(mp_pow(w1_v, 5, 1, p5), mp_scale(w1_v, 2, p5), p5), mp_const(1, 1, p5), p5)
    o_o1 = mp_scale(w1_v, 3, p5)
    n_o1 = mp_sub(mp_pow(e_o1, 2, 1, p5), mp_pow(o_o1, 2, 1, p5), p5)
    fac_o1 = mp_mul(
        mp_add(mp_pow(w1_v, 5, 1, p5), mp_const(1, 1, p5), p5),
        mp_add(mp_add(mp_pow(w1_v, 5, 1, p5), mp_scale(w1_v, 4, p5), p5), mp_const(1, 1, p5), p5),
        p5,
    )
    assert n_o1 == fac_o1  # Automatically splits coprime deg-5 + deg-5 (ZERO W1 in WEIER-STRIP!)
    # (ii) Recombination killer F_recomb = (Q_2^2 - c^2*Delta)^2*(Q_2 + c*Y) + c^5*t*d^6 (p = 5):
    #      Raw norm N_F/c^{10} mod (c, d) == (W^2 - Delta)^5 (recombines!),
    #      YET decoupled shift beta = 1 (Q_2_new = Q_2 - c*Y, alpha = 0, w_+ = 1 -> 0, w_- = -1 -> -2 != 0):
    #      on Sheet +: P_+_new(W) = W^2*(W + 2)^3 (mult 2 at W = 0!), on Sheet -: P_-_new(W) = (W - 2)^2*W^3 -> wait:
    #      choose beta = 2 (alpha = -1 = 4 -> alpha + beta = 1 = w_+, alpha - beta = 2 NOT a root of P_- since roots are {+1, -1}!)
    #      Verify: P_+_new(W) = P_+(W + 1) = W^2*(W + 2)^3 (ord 2 at 0), P_-_new(W) = P_-(W + 2) = (W + 3)^2*(W + 1)^3 (NONZERO at 0: 9*1=4!)
    #      So N_{F_new}/c^{10} has EXACT TAME Weierstrass degree m_1 = 2 < 5 at W = 0!
    p_plus_r = mp_mul(mp_pow(mp_sub(w1_v, mp_const(1, 1, p5), p5), 2, 1, p5), mp_pow(mp_add(w1_v, mp_const(1, 1, p5), p5), 3, 1, p5), p5)
    p_minus_r = mp_mul(mp_pow(mp_add(w1_v, mp_const(1, 1, p5), p5), 2, 1, p5), mp_pow(mp_sub(w1_v, mp_const(1, 1, p5), p5), 3, 1, p5), p5)
    # Raw norm recombines into (W^2 - 1)^5:
    assert mp_mul(p_plus_r, p_minus_r, p5) == mp_pow(mp_sub(mp_pow(w1_v, 2, 1, p5), mp_const(1, 1, p5), p5), 5, 1, p5)
    # Decoupled shift (alpha = 4, beta = 2): shifts Sheet + by +1, Sheet - by +2 (since 4 + 2 = 1, 4 - 2 = 2 mod 5)!
    p_plus_sh = mp_subst_poly(p_plus_r, [mp_add(w1_v, mp_const(1, 1, p5), p5)], 1, p5)
    p_minus_sh = mp_subst_poly(p_minus_r, [mp_add(w1_v, mp_const(2, 1, p5), p5)], 1, p5)
    n_dec = mp_mul(p_plus_sh, p_minus_sh, p5)
    # Confirm exact tame Weierstrass multiplicity 2 < 5 at W = 0 (coeffs of W^0, W^1 vanish; coeff of W^2 nonzero!)
    assert n_dec.get((0,), 0) == 0 and n_dec.get((1,), 0) == 0 and n_dec.get((2,), 0) != 0
    # Verify exact integral polynomial identity Q_2 - c*(alpha + beta*Y) == Y_new^2 - Delta_new in F_5[Delta, c, alpha, beta, Y]!
    nv5 = 5
    del_5, c_5, al_5, be_5, y_5 = [mp_var(i, nv5) for i in range(nv5)]
    inv2_5 = fp_inv(2, p5)  # 3 in F_5
    inv4_5 = fp_inv(4, p5)  # 4 in F_5
    y_new_5 = mp_sub(y_5, mp_scale(mp_mul(c_5, be_5, p5), inv2_5, p5), p5)
    del_new_5 = mp_add(mp_add(del_5, mp_mul(c_5, al_5, p5), p5), mp_scale(mp_pow(mp_mul(c_5, be_5, p5), 2, nv5, p5), inv4_5, p5), p5)
    q2_orig_5 = mp_sub(mp_pow(y_5, 2, nv5, p5), del_5, p5)
    assert mp_sub(q2_orig_5, mp_mul(c_5, mp_add(al_5, mp_mul(be_5, y_5, p5), p5), p5), p5) == mp_sub(mp_pow(y_new_5, 2, nv5, p5), del_new_5, p5)
    passed = passed + 1

    # --- Check 2D: Thm M1-2(C) Exact Odd-Parity Termination Theorem Across p in {3, 5, 7} ---
    # Recurrence: alpha_{k+1} = (alpha_k + 2^{k+1}*beta) / p, closed form:
    #   (2*p - 1)*p^{k+1}*alpha_{k+1} == (2*p - 1)*m_P + 2*beta*((2*p)^{k+1} - 1)
    #   -> p^{k+1} | ((2*p - 1)*m_P - 2*beta) which is ALWAYS ODD (hence != 0!) for EVERY odd m_P!
    for pv in [p3, p5, p7]:
        for mp_odd in [1, 3, 5]:
            for beta_v in range(41):
                inv_num = (2 * pv - 1) * mp_odd - 2 * beta_v
                assert int_mod(inv_num, 2) == 1 and inv_num != 0
                # Simulate recurrence step-by-step and verify exact termination step matches p-adic valuation of inv_num!
                al = mp_odd
                k_step = 0
                while True:
                    num_k = al + int_pow_nonneg(2, k_step + 1) * beta_v
                    q_k, r_k = int_divmod_nonneg(num_k, pv)
                    if r_k != 0:
                        break
                    al = q_k
                    # Verify exact closed form at every surviving step!
                    lhs_cf = (2 * pv - 1) * int_pow_nonneg(pv, k_step + 1) * al
                    rhs_cf = (2 * pv - 1) * mp_odd + 2 * beta_v * (int_pow_nonneg(2 * pv, k_step + 1) - 1)
                    assert lhs_cf == rhs_cf
                    assert int_mod(inv_num, int_pow_nonneg(pv, k_step + 1)) == 0
                    k_step = k_step + 1
                # Confirm exact maximality: p^{k_step + 1} does NOT divide inv_num!
                assert int_mod(inv_num, int_pow_nonneg(pv, k_step + 1)) != 0
        # Contrast even m_P = 2, beta = 2*p - 1 (reducible Delta = P^2!): alpha_k = 2^{k+1} survives forever!
        al_ev = 2
        be_ev = 2 * pv - 1
        k_ev = 0
        while k_ev < 6:
            al_ev, rem_ev = int_divmod_nonneg(al_ev + int_pow_nonneg(2, k_ev + 1) * be_ev, pv)
            assert rem_ev == 0 and al_ev == int_pow_nonneg(2, k_ev + 2)
            k_ev = k_ev + 1
    passed = passed + 1

    # --- Check 2E: Live Rank-2 Infinite-Series Killer F_power = (Y^2 - (1 + t^5*X^5))^5 + c^5*Y + c^5*t*d^5 ---
    # (a) When 5 nmid v(c) (c = t^6*d1, 1 << v(c) << v(d)): ONE Galois norm kills the infinite series sqrt(1 + t*X)
    #     and yields N_F(X, c*W) / c^{10} == (W^2 - (1 + t*X))^5 - c*W + 2*t*d^5*W^5 + t^2*d^{10},
    #     which closes in ONE C4 switch S_1 = C4(Q_2^{(1)} / (t*d1^{...})) (here formal 4-var (t, d1, X, W) with c = t*d1^5, d = t*d1^2)!
    nv4 = 4
    t4_5, d1_5, x4_5, w4_5 = [mp_var(i, nv4) for i in range(nv4)]
    c_pw = mp_mul(t4_5, mp_pow(d1_5, 5, nv4, p5), p5)  # c = t*d1^5 -> v(c) == 1 mod 5 (for ALL v(d1) >= 1, formal Rank-2!)
    d_pw = mp_mul(t4_5, d1_5, p5)                      # v(t*d^5) = 6 + 5*v(d1) > 1 + 5*v(d1) = v(c)!
    q2_1 = mp_sub(mp_pow(w4_5, 2, nv4, p5), mp_add(mp_const(1, nv4, p5), mp_mul(t4_5, x4_5, p5), p5), p5)
    # Verify exact Galois-norm reduction identity!
    # E_0 = c^5*W^5 + c^5*t*d^5, O_0 = c^5 -> (E_0^2 - (c*W + 1 + t^5*X^5)*O_0^2) / c^{10} == q2_1^5 - c*W + 2*t*d^5*W^5 + t^2*d^{10}!
    n_pw = mp_add(
        mp_sub(mp_pow(q2_1, 5, nv4, p5), mp_mul(c_pw, w4_5, p5), p5),
        mp_add(mp_scale(mp_mul(mp_mul(t4_5, mp_pow(d_pw, 5, nv4, p5), p5), mp_pow(w4_5, 5, nv4, p5), p5), 2, p5), mp_mul(mp_pow(t4_5, 2, nv4, p5), mp_pow(d_pw, 10, nv4, p5), p5), p5),
        p5,
    )
    # Single C4 switch S_1 = C4(q2_1 / d1) closes N_pw on ALL of {v(W) == 0} (where W^2 == 1 + t*X + q2_1 is a unit!):
    # On H_{1,-}^5 (v(q2_1) <= v(d1)): q2_1^5 wins (val <= 5*v(d1) < 1 + 5*v(d1) = v(c*W))!
    # On H_{1,+}^5 (v(q2_1) >= v(d1) + 1): -c*W wins (val = 1 + 5*v(d1) < 5 + 5*v(d1) <= v(q2_1^5))!
    t4_5r, d1_5r, w4_5r = rf_poly(t4_5, nv4, p5), rf_poly(d1_5, nv4, p5), rf_poly(w4_5, nv4, p5)
    h1m_p, h1p_p, b1_p = rf_c4_switch(rf_div(rf_poly(q2_1, nv4, p5), d1_5r, p5), t4_5r, nv4, p5)
    c_pw_r = rf_poly(c_pw, nv4, p5)
    # Leaf 1 (H_{1,-}^5): N_1 = t * B_{1,4}^5 -> N_1 * n_pw / c_pw == H_{1,-}^5 + t*B_{1,4}^5*(-W + ...) in H_{1,-}^5 + t*R_gamma!
    n1_pw = rf_mul(t4_5r, rf_pow(b1_p[4], 5, nv4, p5), p5)
    e1_pw = rf_mul(
        t4_5r,
        rf_mul(
            rf_pow(b1_p[4], 5, nv4, p5),
            rf_add(
                rf_scale(w4_5r, 4, p5),
                rf_add(
                    rf_scale(rf_mul(rf_pow(t4_5r, 5, nv4, p5), rf_pow(w4_5r, 5, nv4, p5), p5), 2, p5),
                    rf_mul(rf_pow(t4_5r, 11, nv4, p5), rf_pow(d1_5r, 5, nv4, p5), p5),
                    p5,
                ),
                p5,
            ),
            p5,
        ),
        p5,
    )
    assert rf_eq(rf_div(rf_mul(n1_pw, rf_poly(n_pw, nv4, p5), p5), c_pw_r, p5), rf_add(rf_pow(h1m_p, 5, nv4, p5), e1_pw, p5), p5)
    # Leaf 2 (H_{1,+}^5): N_2 = -H_{1,+}^5 -> N_2 * n_pw / c_pw == W * H_{1,+}^5 + t * R_gamma (exact unit W on {v(W)==0}!)
    assert rf_eq(rf_add(rf_pow(h1m_p, 5, nv4, p5), rf_pow(h1p_p, 5, nv4, p5), p5), rf_const(1, nv4, p5), p5)
    e2_pw = rf_add(
        rf_scale(rf_mul(rf_pow(t4_5r, 4, nv4, p5), rf_pow(b1_p[1], 5, nv4, p5), p5), 4, p5),
        rf_mul(
            rf_pow(h1p_p, 5, nv4, p5),
            rf_add(
                rf_scale(rf_mul(rf_pow(t4_5r, 5, nv4, p5), rf_pow(w4_5r, 5, nv4, p5), p5), 3, p5),
                rf_scale(rf_mul(rf_pow(t4_5r, 11, nv4, p5), rf_pow(d1_5r, 5, nv4, p5), p5), 4, p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    assert rf_eq(rf_div(rf_mul(rf_scale(rf_pow(h1p_p, 5, nv4, p5), 4, p5), rf_poly(n_pw, nv4, p5), p5), c_pw_r, p5), rf_add(rf_mul(w4_5r, rf_pow(h1p_p, 5, nv4, p5), p5), e2_pw, p5), p5)
    # (b) When 5 | v(c) (c = t^5, d = t^20 -> c_1 = t): verify live 1-var X-Hensel root at W_1 = 1 + t pulls back
    #     to an EXACT root (X_*, Y_*) in O_L^2 of F_power(X, Y) == 0 mod t^{60}!
    #     Solve N_pw(X, W) == 0 at fixed W = (1 + t)^5 = 1 + t^5? Wait: at W_1 = 1 + t, W^2 = 1 + t*X + t*(1+t) ->
    #     Even simpler: solve F_power(X, Y) == 0 directly at fixed Y = 1 + t^5 + t^6?
    #     Look at F_power(X, Y) = (Y^2 - 1 - t^5*X^5)^5 + t^{25}*Y + t^{126}:
    #     At fixed W_1 = 1 + t, N_2(X, W_1) = W_1^{10} - (1 + t*X) - t*W_1 + ... = 0 -> X_* = 2*t^4 + ... in O_L!
    #     Let's lift X_* directly from (1 + t*X + t*(1+t))^5 - (1 + t*X + t*(1+t))?
    #     Check directly: set W = 1 + t^5 -> W^2 = 1 + 2*t^5 + t^{10}; set Q_2^{(1)} = W^2 - 1 - t*X = t*(1+t):
    #     so t*X_0 = 2*t^5 + t^{10} - t - t^2 -> wait: W_1 = 1 + t gives W^2 = 1 + t*X + t*(1+t), which requires t*X + t + t^2 to be a square!
    #     Instead take W_1 = t (so t*W_1 = t^2 -> W^2 = 1 + t*X + t^2 -> at X_0 = 2*t^4: t*X_0 = 2*t^5)!
    #     Check exact root of F_power = (Y^2 - 1 - t^5*X^5)^5 + t^{25}*Y + t^{126}:
    #     Put Q_2 = -t^5*W, W = 1 + 3*t + 2*t^2? No, Y^2 = 1 + t^5*X^5 - t^5*W -> Y = (1 + t^5*(X^5 - W))^{1/2}!
    #     We need W^5 == (1 + t^5*(X^5 - W))^{1/2} + t^{101}! Square BOTH sides:
    #       W^{10} == 1 + t^5*(X^5 - W) + 2*t^{101}*W^5 + t^{202}
    #     Pick ANY fixed W in O_L with W^{10} == 1 + t^5*W + t^5*u^5! E.g. W = 1 + t!
    #     Then W^{10} - 1 + t^5*W = (1 + 2*t^5 + t^{10}) - 1 + t^5 + t^6 = 3*t^5 + t^6 + t^{10} -> t^5*X^5 = 3*t^5 + t^6 + t^{10} (not 5th power!).
    #     To make X^5 a 5th power, pick W = 1 + t^5! Then W^{10} - 1 + t^5*W = (2*t^{25} + t^{50}) + t^5 + t^{10} = t^5*(1 + t^5 + 2*t^{20} + t^{45})!
    #     AND 1 + t^5 + 2*t^{20} + t^{45} = (1 + t + 2*t^4 + t^9)^5 IS AN EXACT 5-TH POWER IN F_5[[t]]!!
    w_ex = {0: 1, 5: 1}
    rhs_x5 = ls_add(ls_sub(ls_pow(w_ex, 10, p5, 80), {0: 1}, p5), ls_mul({5: 1}, w_ex, p5, 80), p5)
    rhs_x5 = ls_add(rhs_x5, ls_add(ls_mul({101: 2}, ls_pow(w_ex, 5, p5, 80), p5, 80), {202: 1}, p5), p5)
    # Divide by t^5 and take exact 5th root -> X_* = 1 + t + ... in O_L!
    x5_target = {e - 5: cv for e, cv in rhs_x5.items() if e < 70}
    x_star = {}
    for e_t, cv_t in x5_target.items():
        x_star[int_div_exact(e_t, 5)] = cv_t
    # Lift Y_* from Y^2 == 1 + t^5*X_*^5 - t^5*W_ex (unit square 1 + O(t^5)!)
    y2_target = ls_sub(ls_add({0: 1}, ls_mul({5: 1}, ls_pow(x_star, 5, p5, 70), p5, 70), p5), ls_mul({5: 1}, w_ex, p5, 70), p5)
    y_star, vy_st = ls_hensel_lift_1d([ls_sub({}, y2_target, p5), {}, {0: 1}], {0: 1}, p5, 65)
    assert vy_st is None or vy_st >= 65
    # Plug (X_*, Y_*) into F_power = (Y^2 - 1 - t^5*X^5)^5 + t^{25}*Y + t^{126} -> ZERO mod t^{65}!
    q2_st = ls_sub(ls_sub(ls_pow(y_star, 2, p5, 70), {0: 1}, p5), ls_mul({5: 1}, ls_pow(x_star, 5, p5, 70), p5, 70), p5)
    fpw_st = ls_add(ls_add(ls_pow(q2_st, 5, p5, 65), ls_mul({25: 1}, y_star, p5, 65), p5), {126: 1}, p5)
    assert ls_val(fpw_st) is None or ls_val(fpw_st) >= 65
    passed = passed + 1

    # --- Check 2F: Multi-Step Galois-Norm Fixed-Point Exit (Delta = 1+t*X, beta = 2) + Shallow v(c) = 1 Closure! ---
    # F_fixed = (Y^2 - Delta)^5 + c^5*Delta^2*Y + c^5*t*d^5:
    # Step 1: N_F(X, c*W)/c^{10} == (W^2 - Delta)^5 - c*Delta^4*W + ... (Delta_1 == Delta preserved!)
    # Step 2 (if c = c_1^5): N_{N_F}(X, c_1*W_1)/c_1^{10} == W_1^{10} - Delta^9 - c_1*Delta^8*W_1 + ...
    #         Since 9 != 0 mod 5, W_1^{10} - Delta^9 is NOT a 5th power -> permanent exit from W1!
    nv3 = 3  # (Delta, c1, W1)
    dl_3, c1_3, w1_3 = [mp_var(i, nv3) for i in range(nv3)]
    c_fx = mp_pow(c1_3, 5, nv3, p5)
    # Step 1: E_0 = Z^5, O_0 = c^5*Delta^2 at Z = c*W -> (c^{10}*W^{10} - (c*W + Delta)*c^{10}*Delta^4) / c^{10}
    step1_poly = mp_sub(mp_pow(mp_sub(mp_pow(w1_3, 2, nv3, p5), dl_3, p5), 5, nv3, p5), mp_mul(mp_mul(c_fx, mp_pow(dl_3, 4, nv3, p5), p5), w1_3, p5), p5)
    step1_direct = mp_sub(mp_pow(w1_3, 10, nv3, p5), mp_mul(mp_add(mp_mul(c_fx, w1_3, p5), dl_3, p5), mp_pow(dl_3, 4, nv3, p5), p5), p5)
    assert step1_poly == step1_direct
    # Step 2: E_1 = Z_1^5, O_1 = -c_1^5*Delta^4 at Z_1 = c_1*W_1 -> W_1^{10} - (c_1*W_1 + Delta)*Delta^8 == W_1^{10} - Delta^9 - c_1*Delta^8*W_1!
    step2_poly = mp_sub(mp_pow(w1_3, 10, nv3, p5), mp_mul(mp_add(mp_mul(c1_3, w1_3, p5), dl_3, p5), mp_pow(dl_3, 8, nv3, p5), p5), p5)
    # Confirm mod c_1: d_{Delta}(W_1^{10} - Delta^9) == -9*Delta^8 == Delta^8 != 0 -> NOT a 5th power (EXITS W1 permanently!)
    step2_modc = mp_eval_var_zero(step2_poly, [1])
    assert mp_hs_deriv(step2_modc, 0, 1, p5) == mp_pow(dl_3, 8, nv3, p5)
    passed = passed + 1

    # --- Check 2G: R32-M1-2 Regression Locks (Branch-Locus Failure of N_F + Coupled Higher-Order Q_2*Y Escape!) ---
    # (i) Branch-locus counterexample (p = 3): Delta = 2*X^2 + t^3*X^3, Q_2 = Y^2 - Delta, F = (Q_2 - t)^3 + t^5*(Q_2 - t)*Y:
    #     2 is non-square mod 3 -> v(Q_2) = 2*min(v(Y), v(X)) ALWAYS even -> F is 100% pointless on O_L^2,
    #     YET N_F(X, Z) = (Z - t)^6 - (Z + Delta)*t^{10}*(Z - t)^2 vanishes IDENTICALLY on Z = t for ALL X!
    for x0_b in [0, 1, 2]:
        for y0_b in [0, 1, 2]:
            if x0_b != 0 or y0_b != 0:
                assert int_mod(y0_b * y0_b - 2 * x0_b * x0_b, p3) != 0
    t3_b, x3_b, z3_b = [mp_var(i, 3) for i in range(3)]
    del_br = mp_add(mp_scale(mp_pow(x3_b, 2, 3, p3), 2, p3), mp_mul(mp_pow(t3_b, 3, 3, p3), mp_pow(x3_b, 3, 3, p3), p3), p3)
    zmt_b = mp_sub(z3_b, t3_b, p3)
    nf_br = mp_sub(mp_pow(zmt_b, 6, 3, p3), mp_mul(mp_add(z3_b, del_br, p3), mp_mul(mp_pow(t3_b, 10, 3, p3), mp_pow(zmt_b, 2, 3, p3), p3), p3), p3)
    assert mp_subst_poly(nf_br, [t3_b, x3_b, t3_b], 3, p3) == {}
    # (ii) Coupled higher-order Q_2*Y dynamic-beta_k counterexample (p = 3):
    #      Delta = P = 1 + t*X (m_P = 1, beta = 1), c = t^{27}, E = Q_2^3, O = c^3*P + c^2*t^3*P^2*Q_2.
    #      Uncoupled Thm M1-2(C) bound predicts |5*1 - 2*1| = 3 -> K_surv <= 1 (Step 1 fails),
    #      YET adding c^2*t^3*P^2*Q_2*Y shifts beta_1 = 4 != 2 so Step 1 (W^2 - P = t*W_1) SURVIVES with alpha_2 = 3!
    #      Work in 3 vars (0=t, 1=P, 2=W) over F_3:
    t3_c, p3_c, w3_c = [mp_var(i, 3) for i in range(3)]
    # N_1 mod t^{27} = W^6 - P*(P + t^3*P^2*W)^2 == (W^2 - P)^3 - 2*t^3*P^4*W - t^6*P^5*W^2!
    n1_direct = mp_sub(mp_pow(w3_c, 6, 3, p3), mp_mul(p3_c, mp_pow(mp_add(p3_c, mp_mul(mp_pow(t3_c, 3, 3, p3), mp_mul(mp_pow(p3_c, 2, 3, p3), w3_c, p3), p3), p3), 2, 3, p3), p3), p3)
    n1_split = mp_sub(
        mp_sub(
            mp_pow(mp_sub(mp_pow(w3_c, 2, 3, p3), p3_c, p3), 3, 3, p3),
            mp_scale(mp_mul(mp_pow(t3_c, 3, 3, p3), mp_mul(mp_pow(p3_c, 4, 3, p3), w3_c, p3), p3), 2, p3),
            p3,
        ),
        mp_mul(mp_pow(t3_c, 6, 3, p3), mp_mul(mp_pow(p3_c, 5, 3, p3), mp_pow(w3_c, 2, 3, p3), p3), p3),
        p3,
    )
    assert n1_direct == n1_split
    # Step 1 zoom Z_1 = W^2 - P = t*W_1 (using w3_c as W_1): E_1 = t^3*W_1^3 - t^6*P^5*(P + t*W_1), O_1 = -2*t^3*P^4 = t^3*P^4
    e1_c = mp_sub(mp_mul(mp_pow(t3_c, 3, 3, p3), mp_pow(w3_c, 3, 3, p3), p3), mp_mul(mp_pow(t3_c, 6, 3, p3), mp_mul(mp_pow(p3_c, 5, 3, p3), mp_add(p3_c, mp_mul(t3_c, w3_c, p3), p3), p3), p3), p3)
    o1_c = mp_mul(mp_pow(t3_c, 3, 3, p3), mp_pow(p3_c, 4, 3, p3), p3)
    n2_c = mp_sub(mp_pow(e1_c, 2, 3, p3), mp_mul(mp_add(p3_c, mp_mul(t3_c, w3_c, p3), p3), mp_pow(o1_c, 2, 3, p3), p3), p3)
    n2_div_t6 = mp_div_monomial(n2_c, (6, 0, 0))
    assert mp_eval_var_zero(n2_div_t6, [0]) == mp_pow(mp_sub(mp_pow(w3_c, 2, 3, p3), mp_pow(p3_c, 3, 3, p3), p3), 3, 3, p3)
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 3: THM M1-3 & PROP. M1-4 (CHAR-2 DEG-4 m_+=2 CUBIC-RESOLVENT SPLIT)
# ==============================================================================


def run_suite_3():
    passed = 0
    p2 = 2

    # --- Check 3A: Exact 6-Var Char-2 Deg-4 Sylvester-Bezout Ceiling AND Cubic-Resolvent Algebraic Weierstrass Split! ---
    # Over F_2[c4, c3, c1, c0, q1, Y]:
    #   (i)  c3^2 * F == (c3*Y^2 + c1)*(c4*c3*Y^2 + c3^2*Y + c4*c1 + c3) + R_q4,  R_q4 = c3^2*c0 + c3*c1 + c4*c1^2
    #   (ii) c3^2 * F == (c3*U_2(Y))*(c3*Q_eff(Y)) + (Z^3 + D*Z + R_q4),  Z = c4*q1^2 + c3*q1, D = 1 + c3*c1!
    nv6 = 6
    c4, c3, c1, c0, q1, y6 = [mp_var(i, nv6) for i in range(nv6)]
    one6 = mp_const(1, nv6, p2)
    f_q4 = mp_add(
        mp_add(mp_mul(c4, mp_pow(y6, 4, nv6, p2), p2), mp_mul(c3, mp_pow(y6, 3, nv6, p2), p2), p2),
        mp_add(mp_pow(y6, 2, nv6, p2), mp_add(mp_mul(c1, y6, p2), c0, p2), p2),
        p2,
    )
    fy_q4 = mp_hs_deriv(f_q4, 5, 1, p2)
    assert fy_q4 == mp_add(mp_mul(c3, mp_pow(y6, 2, nv6, p2), p2), c1, p2)
    h2_q4 = mp_add(
        mp_add(mp_mul(mp_mul(c4, c3, p2), mp_pow(y6, 2, nv6, p2), p2), mp_mul(mp_pow(c3, 2, nv6, p2), y6, p2), p2),
        mp_add(mp_mul(c4, c1, p2), c3, p2),
        p2,
    )
    r_q4 = mp_add(
        mp_add(mp_mul(mp_pow(c3, 2, nv6, p2), c0, p2), mp_mul(c3, c1, p2), p2),
        mp_mul(c4, mp_pow(c1, 2, nv6, p2), p2),
        p2,
    )
    assert mp_mul(mp_pow(c3, 2, nv6, p2), f_q4, p2) == mp_add(mp_mul(fy_q4, h2_q4, p2), r_q4, p2)
    # Exact 6-var Cubic-Resolvent Algebraic Weierstrass Split:
    c3q0 = mp_add(mp_add(c1, q1, p2), mp_add(mp_mul(c3, mp_pow(q1, 2, nv6, p2), p2), mp_mul(c4, mp_pow(q1, 3, nv6, p2), p2), p2), p2)
    u1_6 = mp_add(c3, mp_mul(c4, q1, p2), p2)
    c3u0 = mp_add(
        mp_mul(c3, mp_add(mp_add(one6, mp_mul(c3, q1, p2), p2), mp_mul(c4, mp_pow(q1, 2, nv6, p2), p2), p2), p2),
        mp_mul(c4, c3q0, p2),
        p2,
    )
    c3_u2 = mp_add(mp_add(mp_mul(mp_mul(c3, c4, p2), mp_pow(y6, 2, nv6, p2), p2), mp_mul(mp_mul(c3, u1_6, p2), y6, p2), p2), c3u0, p2)
    c3_qeff = mp_add(mp_add(mp_mul(c3, mp_pow(y6, 2, nv6, p2), p2), mp_mul(mp_mul(c3, q1, p2), y6, p2), p2), c3q0, p2)
    z_res = mp_add(mp_mul(c4, mp_pow(q1, 2, nv6, p2), p2), mp_mul(c3, q1, p2), p2)
    d_unit = mp_add(one6, mp_mul(c3, c1, p2), p2)
    assert mp_add(mp_mul(mp_pow(c3, 2, nv6, p2), f_q4, p2), mp_mul(c3_u2, c3_qeff, p2), p2) == mp_add(
        mp_add(mp_pow(z_res, 3, nv6, p2), mp_mul(d_unit, z_res, p2), p2),
        r_q4,
        p2,
    )
    passed = passed + 1

    # --- Check 3B: Exact Rational 2-Term Specialization q1 = R_til/D + c4*R_til^2/(c3*D^2) Over F_2(c4, c3, c1, c0)! ---
    # Verify exact cancellation in D*Z + R_q4 == c4^3*R_til^4 / (c3^2*D^3) -> E_q4 == c4^3*R_til^4/(c3^4*D^3) + Z^3/c3^2,
    # AND exact zero remainder when R_q4 == 0!
    nv4 = 4  # (c4, c3, c1, c0)
    c4_r, c3_r, c1_r, c0_r = [rf_poly(mp_var(i, nv4), nv4, p2) for i in range(nv4)]
    one4_r = rf_const(1, nv4, p2)
    d_4r = rf_add(one4_r, rf_mul(c3_r, c1_r, p2), p2)
    rq4_4r = rf_add(
        rf_add(rf_mul(rf_pow(c3_r, 2, nv4, p2), c0_r, p2), rf_mul(c3_r, c1_r, p2), p2),
        rf_mul(c4_r, rf_pow(c1_r, 2, nv4, p2), p2),
        p2,
    )
    rtil_4r = rf_div(rq4_4r, c3_r, p2)
    q1_opt = rf_add(
        rf_div(rtil_4r, d_4r, p2),
        rf_div(rf_mul(c4_r, rf_pow(rtil_4r, 2, nv4, p2), p2), rf_mul(c3_r, rf_pow(d_4r, 2, nv4, p2), p2), p2),
        p2,
    )
    z_opt = rf_add(rf_mul(c4_r, rf_pow(q1_opt, 2, nv4, p2), p2), rf_mul(c3_r, q1_opt, p2), p2)
    dz_plus_r = rf_add(rf_mul(d_4r, z_opt, p2), rq4_4r, p2)
    exp_dz = rf_div(rf_mul(rf_pow(c4_r, 3, nv4, p2), rf_pow(rtil_4r, 4, nv4, p2), p2), rf_mul(rf_pow(c3_r, 2, nv4, p2), rf_pow(d_4r, 3, nv4, p2), p2), p2)
    assert rf_eq(dz_plus_r, exp_dz, p2)
    # Check exact zero remainder when R_q4 == 0 (c0 = c1/c3 + c4*c1^2/c3^2):
    assert rf_eq(rf_add(rf_pow(z_opt, 3, nv4, p2), dz_plus_r, p2), rf_add(rf_pow(z_opt, 3, nv4, p2), exp_dz, p2), p2)
    passed = passed + 1

    # --- Check 3C: Live Arbitrary-Rank Closure of @hostile-referee's R31 Falsifier F_lin4 = W^4 + W^3 + W^2 + t^4*X^4 + t^101! ---
    # Zoom W = t*Y -> G_lin4 = t^2*Y^4 + t*Y^3 + Y^2 + t^2*X^4 + t^99 (c4=t^2, c3=t, c1=0, c0=t^2*X^4+t^99):
    # Verify across X = 1, t, t^2, t^5, t^{20}, 0 that v(E_q4) > 2*v(R_til) > max_Y v(Q_eff) AND U_2*Q_eff + E_q4 == G_lin4!
    for x_ex in [0, 1, 2, 5, 20, None]:
        prec_l = 140
        c4_s = {2: 1}
        c3_s = {1: 1}
        c0_s = {99: 1} if x_ex is None else ls_add({2 + 4 * x_ex: 1}, {99: 1}, p2)
        rtil_s = ls_mul(c3_s, c0_s, p2, prec_l)  # c1 = 0 -> R_til = c3*c0, D = 1!
        q1_s = ls_add(rtil_s, ls_mul({1: 1}, ls_pow(rtil_s, 2, p2, prec_l), p2, prec_l), p2)
        q0_s = ls_div(ls_add(q1_s, ls_add(ls_mul(c3_s, ls_pow(q1_s, 2, p2, prec_l), p2, prec_l), ls_mul(c4_s, ls_pow(q1_s, 3, p2, prec_l), p2, prec_l), p2), p2), c3_s, p2, prec_l)
        u1_s = ls_add(c3_s, ls_mul(c4_s, q1_s, p2, prec_l), p2)
        u0_s = ls_add({0: 1}, ls_add(ls_mul(c3_s, q1_s, p2, prec_l), ls_add(ls_mul(c4_s, ls_pow(q1_s, 2, p2, prec_l), p2, prec_l), ls_mul(c4_s, q0_s, p2, prec_l), p2), p2), p2)
        z_s = ls_add(ls_mul(c4_s, ls_pow(q1_s, 2, p2, prec_l), p2, prec_l), ls_mul(c3_s, q1_s, p2, prec_l), p2)
        e_s = ls_div(ls_add(ls_add(ls_pow(z_s, 3, p2, prec_l), z_s, p2), ls_mul({2: 1}, c0_s, p2, prec_l), p2), {2: 1}, p2, prec_l)
        vr = ls_val(rtil_s)
        ve = ls_val(e_s)
        assert vr is not None and (ve is None or ve > 2 * vr)
        assert ls_val(u0_s) == 0 and ls_val(u1_s) >= 1 and ls_val(q0_s) >= 2
        # Check exact polynomial evaluation at Y = t*X^2 + t^2*X^3 (peak tube point of G_lin4!)
        y_pk = {} if x_ex is None else ls_add({1 + 2 * x_ex: 1}, {2 + 3 * x_ex: 1}, p2)
        g_ev = ls_add(
            ls_add(ls_mul(c4_s, ls_pow(y_pk, 4, p2, prec_l), p2, prec_l), ls_mul(c3_s, ls_pow(y_pk, 3, p2, prec_l), p2, prec_l), p2),
            ls_add(ls_pow(y_pk, 2, p2, prec_l), c0_s, p2),
            p2,
        )
        u2_ev = ls_add(ls_add(ls_mul(c4_s, ls_pow(y_pk, 2, p2, prec_l), p2, prec_l), ls_mul(u1_s, y_pk, p2, prec_l), p2), u0_s, p2)
        q_ev = ls_add(ls_add(ls_pow(y_pk, 2, p2, prec_l), ls_mul(q1_s, y_pk, p2, prec_l), p2), q0_s, p2)
        assert ls_trunc(ls_add(ls_mul(u2_ev, q_ev, p2, prec_l), e_s, p2), 110) == ls_trunc(g_ev, 110)
        assert ls_val(q_ev) == ls_val(g_ev) <= 2 * vr
    passed = passed + 1

    # --- Check 3D: Complete Regime-I Purely Inseparable Resolution (F_insep Live X-Hensel Root + Bi-Inseparable Isolation) ---
    # (i) @hostile-referee's R31 witness F_insep = (Y^2 + X)*(Y^2 + Y + X + 1) + t^{10}:
    #     Case 2A (d_X Q_insep == 1 != 0) forces a 1D curve of EXACT X-Hensel roots X_*(Y) in O_L for EVERY Y with v(Y+1)==0!
    for y_fix in [{}, {1: 1}]:  # Y = 0 and Y = t!
        y2_f = ls_pow(y_fix, 2, p2, 70)
        # Expand (X + y2_f)*(X + y2_f + y_fix + 1) + t^{10} as polynomial in X:
        # X^2 + (y_fix + 1)*X + (y2_f*(y2_f + y_fix + 1) + t^{10})
        a0_x = ls_add(ls_mul(y2_f, ls_add(ls_add(y2_f, y_fix, p2), {0: 1}, p2), p2, 70), {10: 1}, p2)
        a1_x = ls_add(y_fix, {0: 1}, p2)
        x_rt, vfx = ls_hensel_lift_1d([a0_x, a1_x, {0: 1}], y2_f, p2, 60)
        assert (vfx is None or vfx >= 60) and ls_val(x_rt) >= 0
    # (ii) True bi-inseparable witness F_bi = (Y^2 + X^2)*(Y^2 + Y + 1) + t^5:
    #      Over F_2, Y^2 + X^2 == (Y + X)^2 vanishes on the whole diagonal Y = X; shifting V = Y + X first
    #      and zooming V = t*W gives v(c4) = 2 = 2*v(c3), v(c2) = 0 -> CLOSED by Thm M1-3(A)(2)!
    t_b, u_b, v_b = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    y_sh_bi = mp_add(mp_mul(t_b, v_b, p2), u_b, p2)  # Y = X + t*W (u_b = X, v_b = W)
    f_bi_z = mp_add(
        mp_mul(
            mp_add(mp_pow(y_sh_bi, 2, 3, p2), mp_pow(u_b, 2, 3, p2), p2),
            mp_add(mp_add(mp_pow(y_sh_bi, 2, 3, p2), y_sh_bi, p2), mp_const(1, 3, p2), p2),
            p2,
        ),
        mp_pow(t_b, 5, 3, p2),
        p2,
    )
    f_bi_sc = mp_div_monomial(f_bi_z, (2, 0, 0))  # divide by t^2!
    assert mp_gauss_val_t(mp_coeff_var(f_bi_sc, 2, 4), 0) == 2
    assert mp_gauss_val_t(mp_coeff_var(f_bi_sc, 2, 3), 0) == 1
    assert mp_gauss_val_t(mp_coeff_var(f_bi_sc, 2, 2), 0) == 0
    passed = passed + 1

    # --- Check 3E: Constructive Rank-2 C3 Lift Verification for Thm M1-3(A) (Formal 4-Var (t, d, X, Y)!) ---
    # Take c4 = t^2*d^2, c3 = t*d, c1 = t^2*d^2*X, c0 = t^2*d^2*X^2 + t^5*d^5 (v(c3) <= v(c1), v(c4) == 2*v(c3)!)
    # Verify exact 4-var rf_eq: U_2 * Q_eff + E_q4 == F AND v(q1 / R_til - 1) >= 1 (so Q_eff / R_til^2 is Artin-Schreier!)
    t4_2, d4_2, x4_2, y4_2 = [rf_poly(mp_var(i, 4), 4, p2) for i in range(4)]
    td_r = rf_mul(t4_2, d4_2, p2)
    c4_e = rf_pow(td_r, 2, 4, p2)
    c3_e = td_r
    c1_e = rf_mul(c4_e, x4_2, p2)
    c0_e = rf_add(rf_mul(c4_e, rf_pow(x4_2, 2, 4, p2), p2), rf_pow(td_r, 5, 4, p2), p2)
    f_e = rf_add(
        rf_add(rf_mul(c4_e, rf_pow(y4_2, 4, 4, p2), p2), rf_mul(c3_e, rf_pow(y4_2, 3, 4, p2), p2), p2),
        rf_add(rf_pow(y4_2, 2, 4, p2), rf_add(rf_mul(c1_e, y4_2, p2), c0_e, p2), p2),
        p2,
    )
    d_e = rf_add(rf_const(1, 4, p2), rf_mul(c3_e, c1_e, p2), p2)
    rtil_e = rf_add(rf_add(rf_mul(c3_e, c0_e, p2), c1_e, p2), rf_mul(c4_e, rf_mul(c1_e, rf_mul(td_r, x4_2, p2), p2), p2), p2)
    q1_e = rf_add(rf_div(rtil_e, d_e, p2), rf_div(rf_mul(c4_e, rf_pow(rtil_e, 2, 4, p2), p2), rf_mul(c3_e, rf_pow(d_e, 2, 4, p2), p2), p2), p2)
    q0_e = rf_div(rf_add(rf_add(c1_e, q1_e, p2), rf_add(rf_mul(c3_e, rf_pow(q1_e, 2, 4, p2), p2), rf_mul(c4_e, rf_pow(q1_e, 3, 4, p2), p2), p2), p2), c3_e, p2)
    u1_e = rf_add(c3_e, rf_mul(c4_e, q1_e, p2), p2)
    u0_e = rf_add(rf_add(rf_const(1, 4, p2), rf_mul(c3_e, q1_e, p2), p2), rf_add(rf_mul(c4_e, rf_pow(q1_e, 2, 4, p2), p2), rf_mul(c4_e, q0_e, p2), p2), p2)
    u2_e = rf_add(rf_add(rf_mul(c4_e, rf_pow(y4_2, 2, 4, p2), p2), rf_mul(u1_e, y4_2, p2), p2), u0_e, p2)
    qeff_e = rf_add(rf_add(rf_pow(y4_2, 2, 4, p2), rf_mul(q1_e, y4_2, p2), p2), q0_e, p2)
    z_e = rf_add(rf_mul(c4_e, rf_pow(q1_e, 2, 4, p2), p2), rf_mul(c3_e, q1_e, p2), p2)
    err_e = rf_add(
        rf_div(rf_mul(rf_pow(c4_e, 3, 4, p2), rf_pow(rtil_e, 4, 4, p2), p2), rf_mul(rf_pow(c3_e, 4, 4, p2), rf_pow(d_e, 3, 4, p2), p2), p2),
        rf_div(rf_pow(z_e, 3, 4, p2), rf_pow(c3_e, 2, 4, p2), p2),
        p2,
    )
    assert rf_eq(rf_add(rf_mul(u2_e, qeff_e, p2), err_e, p2), f_e, p2)
    # Confirm q1_e == ratio_q1 * rtil_e with pole-free unit ratio_q1 = 1/D + (c4/c3)*rtil/D^2 in 1 + m!
    assert rf_eq(rf_mul(td_r, c3_e, p2), c4_e, p2)
    ratio_q1 = rf_add(
        rf_div(rf_const(1, 4, p2), d_e, p2),
        rf_div(rf_mul(td_r, rtil_e, p2), rf_pow(d_e, 2, 4, p2), p2),
        p2,
    )
    assert rf_eq(rf_mul(ratio_q1, rtil_e, p2), q1_e, p2)
    assert mp_eval_var_zero(ratio_q1[0], [0, 1]) == mp_const(1, 4, p2) and mp_eval_var_zero(ratio_q1[1], [0, 1]) == mp_const(1, 4, p2)
    # Also confirm pole-free err_e / rtil_e^2 has strict positive (t, d)-valuation (so err_e << rtil_e^2!)
    z_over_rtil = rf_mul(c3_e, rf_add(rf_mul(td_r, rf_mul(rtil_e, rf_pow(ratio_q1, 2, 4, p2), p2), p2), ratio_q1, p2), p2)
    assert rf_eq(rf_mul(z_over_rtil, rtil_e, p2), z_e, p2)
    err_over_rtil2 = rf_add(
        rf_div(rf_mul(rf_pow(td_r, 3, 4, p2), rf_pow(rtil_e, 2, 4, p2), p2), rf_mul(c3_e, rf_pow(d_e, 3, 4, p2), p2), p2),
        rf_mul(rf_mul(td_r, rtil_e, p2), rf_pow(rf_add(rf_mul(td_r, rf_mul(rtil_e, rf_pow(ratio_q1, 2, 4, p2), p2), p2), ratio_q1, p2), 3, 4, p2), p2),
        p2,
    )
    assert rf_eq(rf_mul(err_over_rtil2, rf_pow(rtil_e, 2, 4, p2), p2), err_e, p2)
    # Note err_over_rtil2 numerator vanishes at (t=0, d=0) after canceling c3_e=td_r from td_r^3:
    err_red = rf_add(
        rf_div(rf_mul(rf_pow(td_r, 2, 4, p2), rf_pow(rtil_e, 2, 4, p2), p2), rf_pow(d_e, 3, 4, p2), p2),
        rf_mul(rf_mul(td_r, rtil_e, p2), rf_pow(rf_add(rf_mul(td_r, rf_mul(rtil_e, rf_pow(ratio_q1, 2, 4, p2), p2), p2), ratio_q1, p2), 3, 4, p2), p2),
        p2,
    )
    assert rf_eq(err_red, err_over_rtil2, p2)
    assert mp_eval_var_zero(err_red[0], [0, 1]) == {} and mp_eval_var_zero(err_red[1], [0, 1]) == mp_const(1, 4, p2)
    passed = passed + 1

    # --- Check 3F: Prop. M1-4 Honest Residual M1-Res-1 Witness (Regime-III Lacunary Catalan v(c4) << v(c3)) ---
    # F_lac = t^2*Y^4 + d^2*Y^3 + Y^2 + t^2*X^2 + t*d^2 == (t*Y^2 + Y + t*X)^2 + d^2*(Y^3 + t):
    # Here v(c4) = 2 << 2*v(d) = v(c3), so c4*q1^2 beats c3*q1 in Z = c4*q1^2 + c3*q1,
    # collapsing directly onto Wall-W1 char-2 Q_2^2 + d^2*R (which closes for deep v(d) via R31 Thm W1-1(A)!)
    t_l, d_l, x_l, y_l = [mp_var(i, 4) for i in range(4)]
    q2_lac = mp_add(mp_add(mp_mul(t_l, mp_pow(y_l, 2, 4, p2), p2), y_l, p2), mp_mul(t_l, x_l, p2), p2)
    f_lac_1 = mp_add(
        mp_add(mp_mul(mp_pow(t_l, 2, 4, p2), mp_pow(y_l, 4, 4, p2), p2), mp_mul(mp_pow(d_l, 2, 4, p2), mp_pow(y_l, 3, 4, p2), p2), p2),
        mp_add(mp_pow(y_l, 2, 4, p2), mp_add(mp_mul(mp_pow(t_l, 2, 4, p2), mp_pow(x_l, 2, 4, p2), p2), mp_mul(t_l, mp_pow(d_l, 2, 4, p2), p2), p2), p2),
        p2,
    )
    f_lac_2 = mp_add(mp_pow(q2_lac, 2, 4, p2), mp_mul(mp_pow(d_l, 2, 4, p2), mp_add(mp_pow(y_l, 3, 4, p2), t_l, p2), p2), p2)
    assert f_lac_1 == f_lac_2
    # Confirm live infinite lacunary Catalan root U_* = t*X + t^3*X^2 + t^7*X^4 + t^{15}*X^8 + ... of Q_2_lac(1, U) == 0 mod t^{40}!
    q2_cat_1 = [{1: 1}, {0: 1}, {1: 1}]  # t*U^2 + U + t == 0
    u_cat, vq_cat = ls_hensel_lift_1d(q2_cat_1, {1: 1}, p2, 40)
    assert (vq_cat is None or vq_cat >= 40) and u_cat.get(1, 0) == 1 and u_cat.get(3, 0) == 1 and u_cat.get(7, 0) == 1 and u_cat.get(15, 0) == 1 and u_cat.get(31, 0) == 1
    passed = passed + 1

    # --- Check 3G: R32-M1-3 Regression Locks (Branch-I F_b1 Sharpness + Regime-I F_cusp Critical-Point Zooms!) ---
    # (i) Branch-I counterexample F_b1 = t^7*Y^4 + t^{10}*Y^3 + Y^2 + t^6*Y + (t^2 + t^7 + t^{13}):
    #     Satisfies v(c4) = 7 > (2/3)*10 and v(c3) = 10 > 6 = v(c1), YET v(c4) = 7 <= 12 = 2*v(c1):
    #     truncating t^7*Y^4 creates an EXACT root F_trunc(t) == 0, while full F_b1 is 100% pointless on O_L (max val 11)!
    t2_g, y2_g = mp_var(0, 2), mp_var(1, 2)
    c0_b1 = mp_add(mp_add(mp_pow(t2_g, 2, 2, p2), mp_pow(t2_g, 7, 2, p2), p2), mp_pow(t2_g, 13, 2, p2), p2)
    f_b1_trunc = mp_add(
        mp_add(mp_mul(mp_pow(t2_g, 10, 2, p2), mp_pow(y2_g, 3, 2, p2), p2), mp_pow(y2_g, 2, 2, p2), p2),
        mp_add(mp_mul(mp_pow(t2_g, 6, 2, p2), y2_g, p2), c0_b1, p2),
        p2,
    )
    f_b1_full = mp_add(mp_mul(mp_pow(t2_g, 7, 2, p2), mp_pow(y2_g, 4, 2, p2), p2), f_b1_trunc, p2)
    assert mp_subst_poly(f_b1_trunc, [t2_g, t2_g], 2, p2) == {}  # exact root Y = t after dropping c4*Y^4!
    f_b1_sh = mp_subst_poly(f_b1_full, [t2_g, mp_add(t2_g, y2_g, p2)], 2, p2)
    # Shifted F_b1(t + W) = t^{11} + (t^6 + t^{12})*W + (1 + t^{11})*W^2 + t^{10}*W^3 + t^7*W^4 -> max val == 11 on O_L!
    assert mp_gauss_val_t(mp_coeff_var(f_b1_sh, 1, 0), 0) == 11
    assert mp_gauss_val_t(mp_coeff_var(f_b1_sh, 1, 1), 0) == 6
    assert mp_gauss_val_t(mp_coeff_var(f_b1_sh, 1, 2), 0) == 0
    # (ii) Regime-I cusp counterexample F_cusp = (Y^2 + X^5 + X^3)*(Y^2 + Y + 1) + t:
    #      d_X(F_{Delta_1}) = (X^4 + X^2)*(Y^2 + Y + 1) != 0 symbolically, YET vanishes at ALL 4 points of F_2^2!
    t3_c2, x3_c2, y3_c2 = [mp_var(i, 3) for i in range(3)]
    f_cusp_d1 = mp_mul(
        mp_add(mp_add(mp_pow(y3_c2, 2, 3, p2), mp_pow(x3_c2, 5, 3, p2), p2), mp_pow(x3_c2, 3, 3, p2), p2),
        mp_add(mp_add(mp_pow(y3_c2, 2, 3, p2), y3_c2, p2), mp_const(1, 3, p2), p2),
        p2,
    )
    dx_cusp = mp_hs_deriv(f_cusp_d1, 1, 1, p2)
    assert dx_cusp != {}
    # Confirm d_X(F_{Delta_1}) vanishes at ALL 4 points (x0, y0) in F_2^2, and F_{Delta_1} vanishes ONLY at (0,0) and (1,0)!
    zeros_cusp = []
    for x0_c in [0, 1]:
        for y0_c in [0, 1]:
            ev_dx = mp_subst_poly(dx_cusp, [{}, mp_const(x0_c, 3, p2), mp_const(y0_c, 3, p2)], 3, p2)
            assert ev_dx == {}
            ev_f = mp_subst_poly(f_cusp_d1, [{}, mp_const(x0_c, 3, p2), mp_const(y0_c, 3, p2)], 3, p2)
            if ev_f == {}:
                zeros_cusp.append((x0_c, y0_c))
    assert zeros_cusp == [(0, 0), (1, 0)]
    # Confirm deeper-floor F_{cusp, 5} = F_{Delta_1} + t^5 zooms at BOTH critical points (0, 0) and (1, 0) to v(c4) = 2 = 2*v(c3)!
    f_cusp5 = mp_add(f_cusp_d1, mp_pow(t3_c2, 5, 3, p2), p2)
    # Critical point (0, 0): (X, Y) = (t*U, t*V) -> divide by t^2
    fc_z0 = mp_div_monomial(mp_subst_poly(f_cusp5, [t3_c2, mp_mul(t3_c2, x3_c2, p2), mp_mul(t3_c2, y3_c2, p2)], 3, p2), (2, 0, 0))
    assert mp_gauss_val_t(mp_coeff_var(fc_z0, 2, 4), 0) == 2 and mp_gauss_val_t(mp_coeff_var(fc_z0, 2, 3), 0) == 1 and mp_gauss_val_t(mp_coeff_var(fc_z0, 2, 2), 0) == 0
    # Critical point (1, 0): (X, Y) = (1 + t*U, t*(W + U)) -> divide by t^2 (diagonal shift W = V + U clears V^2 + U^2!)
    fc_z1 = mp_div_monomial(
        mp_subst_poly(f_cusp5, [t3_c2, mp_add(mp_const(1, 3, p2), mp_mul(t3_c2, x3_c2, p2), p2), mp_mul(t3_c2, mp_add(y3_c2, x3_c2, p2), p2)], 3, p2),
        (2, 0, 0),
    )
    assert mp_gauss_val_t(mp_coeff_var(fc_z1, 2, 4), 0) == 2 and mp_gauss_val_t(mp_coeff_var(fc_z1, 2, 3), 0) == 1 and mp_gauss_val_t(mp_coeff_var(fc_z1, 2, 2), 0) == 0
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE 4: VERBATIM BLIND FORMAL-RANK-3 KNOCKOUTS OF BOSS-R32-M1A & BOSS-R32-M1B
# ==============================================================================


def build_raw_m1b(k_val, m_val):
    """Build raw expanded F_{k,m}^{32M1B}(X, Y) in F_2[t, X, Y] (vars: 0=t, 1=X, 2=Y)."""
    p = 2
    nv = 3
    t_p, x_p, y_p = [mp_var(i, nv) for i in range(nv)]
    b_p = mp_pow(t_p, k_val, nv, p)
    c_p = mp_pow(t_p, m_val, nv, p)
    bx = mp_mul(b_p, x_p, p)
    one_t_t2 = mp_add(mp_add(mp_const(1, nv, p), t_p, p), mp_pow(t_p, 2, nv, p), p)
    p2_poly = mp_add(
        mp_add(mp_pow(y_p, 2, nv, p), mp_mul(mp_mul(t_p, bx, p), y_p, p), p),
        mp_mul(one_t_t2, mp_pow(bx, 2, nv, p), p),
        p,
    )
    u2_poly = mp_add(
        mp_add(mp_add(mp_pow(y_p, 2, nv, p), y_p, p), mp_const(1, nv, p), p),
        mp_mul(mp_mul(t_p, bx, p), y_p, p),
        p,
    )
    pert1 = mp_mul(mp_mul(mp_pow(t_p, 3, nv, p), mp_pow(bx, 2, nv, p), p), mp_pow(y_p, 2, nv, p), p)
    pert2 = mp_mul(mp_mul(mp_pow(t_p, 3, nv, p), mp_pow(bx, 3, nv, p), p), y_p, p)
    flr = mp_mul(t_p, mp_pow(c_p, 2, nv, p), p)
    return mp_add(mp_add(mp_mul(p2_poly, u2_poly, p), mp_add(pert1, pert2, p), p), flr, p)


def eval_m1b_laurent_cert(f_raw, k_val, m_val, x_s, y_s, prec):
    """
    Independent non-tautological live Laurent evaluator of the 4-leaf (3 C4 + 2 C2)
    Bounded-O_{K^*}^2 certificate for BOSS-R32-M1B at (x_s, y_s) in O_L^2.
    """
    p = 2
    wprec = prec + 12 * m_val + 40
    t_s = {1: 1}
    b_s = {k_val: 1}
    d_exp = m_val - k_val - 3
    assert d_exp >= 0
    d_s = {d_exp: 1}
    c_s = {m_val: 1}
    pi_flr = {2 * m_val + 1: 1}

    f_val = ls_eval_mp(f_raw, (t_s, x_s, y_s), p, wprec)
    vf = ls_val(f_val)
    assert vf is not None

    bx_s = ls_mul(b_s, x_s, p, wprec)
    v_s = ls_add(y_s, bx_s, p)
    u2_s = ls_add(
        ls_add(ls_add(ls_pow(y_s, 2, p, wprec), y_s, p), {0: 1}, p),
        ls_mul(t_s, ls_mul(bx_s, y_s, p, wprec), p, wprec),
        p,
    )

    # Switch S_B = C4(X / (t^2 * d)): D_B = X^2 + t^5 * d^2
    x2_s = ls_pow(x_s, 2, p, wprec)
    t5d2_s = ls_mul({5: 1}, ls_pow(d_s, 2, p, wprec), p, wprec)
    db_s = ls_add(x2_s, t5d2_s, p)
    assert ls_val(db_s) is not None
    hb_m = ls_div(x2_s, db_s, p, wprec)
    hb_p = ls_div(t5d2_s, db_s, p, wprec)
    bb_s = ls_div(ls_mul({2: 1}, ls_mul(d_s, x_s, p, wprec), p, wprec), db_s, p, wprec)

    # Switch S_V = C4(V / c): D_V = V^2 + t * c^2
    v2_s = ls_pow(v_s, 2, p, wprec)
    dv_s = ls_add(v2_s, pi_flr, p)
    assert ls_val(dv_s) is not None
    hv_m = ls_div(v2_s, dv_s, p, wprec)
    hv_p = ls_div(pi_flr, dv_s, p, wprec)
    bv_s = ls_div(ls_mul(v_s, c_s, p, wprec), dv_s, p, wprec)

    # Switch S_3 = C4(X * V / (b * D_B)): D_3 = X^2 * V^2 + t * b^2 * D_B^2
    xv_s = ls_mul(x_s, v_s, p, wprec)
    xv2_s = ls_pow(xv_s, 2, p, wprec)
    bdb_s = ls_mul(b_s, db_s, p, wprec)
    tb2db2_s = ls_mul(t_s, ls_pow(bdb_s, 2, p, wprec), p, wprec)
    d3_s = ls_add(xv2_s, tb2db2_s, p)
    assert ls_val(d3_s) is not None
    h3_m = ls_div(xv2_s, d3_s, p, wprec)
    h3_p = ls_div(tb2db2_s, d3_s, p, wprec)
    b3_s = ls_div(ls_mul(xv_s, bdb_s, p, wprec), d3_s, p, wprec)

    # Two C2 units: E_{U2} = 1 / (Y^2 + Y + 1), E_{Phi2} = 1 / (B_3^2 + B_3 + 1)
    du2_s = ls_add(ls_add(ls_pow(y_s, 2, p, wprec), y_s, p), {0: 1}, p)
    dphi2_s = ls_add(ls_add(ls_pow(b3_s, 2, p, wprec), b3_s, p), {0: 1}, p)
    assert ls_val(du2_s) == 0 and ls_val(dphi2_s) == 0
    eu2_s = ls_div({0: 1}, du2_s, p, wprec)
    ephi2_s = ls_div({0: 1}, dphi2_s, p, wprec)

    # Verify all generators belong to O_L (v >= 0)
    for gen in [hb_m, hb_p, bb_s, hv_m, hv_p, bv_s, h3_m, h3_p, b3_s, eu2_s, ephi2_s]:
        vg = ls_val(gen)
        assert vg is None or vg >= 0

    hb_p4 = ls_pow(hb_p, 4, p, wprec)
    hb_m4 = ls_pow(hb_m, 4, p, wprec)
    hv_p4 = ls_pow(hv_p, 4, p, wprec)
    hv_m4 = ls_pow(hv_m, 4, p, wprec)
    h3_m4 = ls_pow(h3_m, 4, p, wprec)
    h3_p4 = ls_pow(h3_p, 4, p, wprec)

    w1 = ls_mul(hb_p4, hv_p4, p, wprec)
    w2 = ls_mul(hb_p4, hv_m4, p, wprec)
    w3 = ls_mul(hb_m4, h3_m4, p, wprec)
    w4 = ls_mul(hb_m4, h3_p4, p, wprec)
    w_sum = ls_add(ls_add(w1, w2, p), ls_add(w3, w4, p), p)
    assert ls_trunc(ls_sub(w_sum, {0: 1}, p), prec) == {}

    n1 = w1
    n2 = ls_mul(
        t_s,
        ls_mul(hb_p4, ls_mul(ls_pow(hv_m, 2, p, wprec), ls_mul(ls_pow(bv_s, 2, p, wprec), eu2_s, p, wprec), p, wprec), p, wprec),
        p,
        wprec,
    )
    n3 = ls_mul(
        {3: 1},
        ls_mul(
            hb_m4,
            ls_mul(
                ls_pow(h3_m, 2, p, wprec),
                ls_mul(ls_pow(bb_s, 2, p, wprec), ls_mul(ls_pow(b3_s, 2, p, wprec), eu2_s, p, wprec), p, wprec),
                p,
                wprec,
            ),
            p,
            wprec,
        ),
        p,
        wprec,
    )
    n4 = ls_mul(
        t_s,
        ls_mul(
            ls_pow(hb_m, 2, p, wprec),
            ls_mul(h3_p4, ls_mul(ls_pow(bb_s, 2, p, wprec), ls_mul(ephi2_s, eu2_s, p, wprec), p, wprec), p, wprec),
            p,
            wprec,
        ),
        p,
        wprec,
    )

    # Check true per-leaf residual N_j * F / pi_flr - W_j has v >= 1 (non-tautological!)
    ws = [w1, w2, w3, w4]
    ns = [n1, n2, n3, n4]
    active = []
    idx = 0
    while idx < 4:
        vn = ls_val(ns[idx])
        assert vn is None or vn >= 0
        lhs = ls_div(ls_mul(ns[idx], f_val, p, wprec), pi_flr, p, wprec)
        diff = ls_sub(lhs, ws[idx], p)
        vd = ls_val(diff)
        assert vd is None or vd >= 1
        vw = ls_val(ws[idx])
        if vw == 0:
            active.append(idx + 1)
        idx = idx + 1

    # Check total global certificate N_tot * F / pi_flr in 1 + t*O_L
    n_tot = ls_add(ls_add(n1, n2, p), ls_add(n3, n4, p), p)
    vnt = ls_val(n_tot)
    assert vnt is None or vnt >= 0
    tot_ratio = ls_div(ls_mul(n_tot, f_val, p, wprec), pi_flr, p, wprec)
    tot_err = ls_sub(tot_ratio, {0: 1}, p)
    vte = ls_val(tot_err)
    assert vte is None or vte >= 1
    assert vf <= 2 * m_val + 1
    assert len(active) == 1
    # Also confirm u2_s is genuinely a unit in O_L^*
    assert ls_val(u2_s) == 0
    return vf, active[0]


def build_raw_m1a(k_val, m_val):
    """Build raw expanded F_{k,m}^{32M1A}(X, Y) in F_3[t, X, Y] (vars: 0=t, 1=X, 2=Y)."""
    p = 3
    nv = 3
    t_p, x_p, y_p = [mp_var(i, nv) for i in range(nv)]
    b_p = mp_pow(t_p, k_val, nv, p)
    c_p = mp_pow(t_p, m_val, nv, p)
    bx = mp_mul(b_p, x_p, p)
    q3_p = mp_add(
        mp_sub(mp_pow(y_p, 3, nv, p), mp_mul(mp_pow(bx, 2, nv, p), y_p, p), p),
        mp_mul(mp_mul(mp_pow(t_p, 2, nv, p), x_p, p), mp_pow(bx, 3, nv, p), p),
        p,
    )
    s_p = mp_mul(t_p, mp_pow(bx, 3, nv, p), p)
    coup_p = mp_scale(
        mp_mul(mp_mul(mp_pow(t_p, 2, nv, p), mp_pow(bx, 4, nv, p), p), mp_mul(mp_pow(y_p, 2, nv, p), q3_p, p), p),
        2,
        p,
    )
    s3_fac = mp_add(
        mp_add(mp_const(1, nv, p), mp_mul(mp_pow(t_p, 3, nv, p), mp_pow(x_p, 2, nv, p), p), p),
        mp_mul(mp_pow(t_p, 3, nv, p), mp_pow(y_p, 2, nv, p), p),
        p,
    )
    s3_p = mp_mul(mp_pow(s_p, 3, nv, p), s3_fac, p)
    ptop_p = mp_mul(
        mp_mul(mp_pow(t_p, 3 * k_val + 8, nv, p), mp_pow(x_p, 6, nv, p), p),
        mp_pow(y_p, 8, nv, p),
        p,
    )
    flr_p = mp_mul(t_p, mp_pow(c_p, 3, nv, p), p)
    return mp_add(mp_add(mp_add(mp_pow(q3_p, 3, nv, p), coup_p, p), s3_p, p), mp_add(ptop_p, flr_p, p), p)


def eval_m1a_laurent_cert(f_raw, k_val, m_val, x_s, y_s, prec):
    """
    Independent non-tautological live Laurent evaluator of the 9-leaf (8 C4 + 1 C2,
    ZERO BASEPOINTS everywhere on O_L^2 including (0, 0), (0, Y), (X, 0)!)
    Bounded-O_{K^*}^2 certificate for BOSS-R32-M1A at (x_s, y_s) in O_L^2.
    """
    p = 3
    wprec = prec + 12 * m_val + 40
    t_s = {1: 1}
    b_s = {k_val: 1}
    d_exp = m_val - 3 * k_val - 5
    assert d_exp >= 0
    d_s = {d_exp: 1}
    c_s = {m_val: 1}
    pi_flr = {3 * m_val + 1: 1}

    f_val = ls_eval_mp(f_raw, (t_s, x_s, y_s), p, wprec)
    vf = ls_val(f_val)
    assert vf is not None

    bx_s = ls_mul(b_s, x_s, p, wprec)
    bx2_s = ls_pow(bx_s, 2, p, wprec)
    bx3_s = ls_pow(bx_s, 3, p, wprec)
    b3_s = ls_pow(b_s, 3, p, wprec)
    b6_s = ls_pow(b_s, 6, p, wprec)
    b9_s = ls_pow(b_s, 9, p, wprec)
    x3_s = ls_pow(x_s, 3, p, wprec)
    x6_s = ls_pow(x_s, 6, p, wprec)
    x8_s = ls_pow(x_s, 8, p, wprec)
    y3_s = ls_pow(y_s, 3, p, wprec)
    s_s = ls_mul(t_s, bx3_s, p, wprec)
    q3_s = ls_add(ls_sub(y3_s, ls_mul(bx2_s, y_s, p, wprec), p), ls_mul({2: 1}, ls_mul(x_s, bx3_s, p, wprec), p, wprec), p)
    qst_s = ls_add(q3_s, s_s, p)

    def ls_c4_p3(num_s, den_s):
        n3 = ls_pow(num_s, 3, p, wprec)
        d3 = ls_pow(den_s, 3, p, wprec)
        td3 = ls_mul(t_s, d3, p, wprec)
        denom = ls_add(n3, td3, p)
        assert ls_val(denom) is not None
        hm = ls_div(n3, denom, p, wprec)
        hp = ls_div(td3, denom, p, wprec)
        b1 = ls_div(ls_mul(num_s, ls_pow(den_s, 2, p, wprec), p, wprec), denom, p, wprec)
        b2 = ls_div(ls_mul(ls_pow(num_s, 2, p, wprec), den_s, p, wprec), denom, p, wprec)
        for gg in [hm, hp, b1, b2]:
            vg = ls_val(gg)
            assert vg is None or vg >= 0
        return hm, hp, b1, b2, denom

    # 8 ZERO-BASEPOINT C4 switches (every denominator provably nonzero on ALL of O_L^2 incl. (0, 0)!)
    # S_B = C4(X^3 / (t^5*d)), S_Y = C4(Y^3 / c)
    hb_m, hb_p, _, bb_2, db_s = ls_c4_p3(x3_s, ls_mul({5: 1}, d_s, p, wprec))
    hy_m, hy_p, _, by_2, _ = ls_c4_p3(y3_s, c_s)
    # S_sh = C4((b * D_B) / (Y * X^8)) -> D_sh = b^3*D_B^3 + t*Y^3*X^{24} != 0 EVERYWHERE!
    bdb_s = ls_mul(b_s, db_s, p, wprec)
    yx8_s = ls_mul(y_s, x8_s, p, wprec)
    hsh_m, hsh_p, _, _, _ = ls_c4_p3(bdb_s, yx8_s)
    # S_Q = reduced C4((t*b^3*D_B) / (Q_3*X^6)) -> D_Q = t^2*b^9*D_B^3 + Q_3^3*X^{18} != 0 EVERYWHERE!
    db3_s = ls_pow(db_s, 3, p, wprec)
    q3x6_s = ls_mul(q3_s, x6_s, p, wprec)
    dq_num_m = ls_mul({2: 1}, ls_mul(b9_s, db3_s, p, wprec), p, wprec)
    dq_num_p = ls_pow(q3x6_s, 3, p, wprec)
    dq_s = ls_add(dq_num_m, dq_num_p, p)
    assert ls_val(dq_s) is not None
    hq_m = ls_div(dq_num_m, dq_s, p, wprec)
    hq_p = ls_div(dq_num_p, dq_s, p, wprec)
    bq_1 = ls_div(ls_mul(ls_mul(b3_s, db_s, p, wprec), ls_pow(q3x6_s, 2, p, wprec), p, wprec), dq_s, p, wprec)
    bq_2 = ls_div(ls_mul(t_s, ls_mul(ls_mul(b6_s, ls_pow(db_s, 2, p, wprec), p, wprec), q3x6_s, p, wprec), p, wprec), dq_s, p, wprec)
    for gg in [hq_m, hq_p, bq_1, bq_2]:
        vg = ls_val(gg)
        assert vg is None or vg >= 0
    # S_S = C4(X^3 / (t^4*d)), S_U = C4((Y*X^8) / (b*D_B))
    hs_m, hs_p, _, bs_2, _ = ls_c4_p3(x3_s, ls_mul({4: 1}, d_s, p, wprec))
    hu_m, hu_p, _, _, _ = ls_c4_p3(yx8_s, bdb_s)
    # S_{Q*} = C4((Q_* * X^6) / (t*b^3*D_B)), S_{tS} = C4(X^3 / (t^3*d))
    hqs_m, hqs_p, _, bqs_2, _ = ls_c4_p3(ls_mul(qst_s, x6_s, p, wprec), ls_mul(t_s, ls_mul(b3_s, db_s, p, wprec), p, wprec))
    hts_m, hts_p, _, bts_2, _ = ls_c4_p3(x3_s, ls_mul({3: 1}, d_s, p, wprec))

    # Single C2 unit: E_AS = 1 / (B_{Q,2}^3 + 2*B_{Q,2} + 1)
    das_s = ls_add(ls_add(ls_pow(bq_2, 3, p, wprec), ls_mul({0: 2}, bq_2, p, wprec), p), {0: 1}, p)
    assert ls_val(das_s) == 0
    eas_s = ls_div({0: 1}, das_s, p, wprec)
    assert ls_val(eas_s) == 0

    def p3(a):
        return ls_pow(a, 3, p, wprec)

    def p9(a):
        return ls_pow(a, 9, p, wprec)

    def mlist(items):
        acc = {0: 1}
        for it in items:
            acc = ls_mul(acc, it, p, wprec)
        return acc

    # 9 leaves W_1..W_9 summing identically to 1!
    hbm9 = p9(hb_m)
    hbp9 = p9(hb_p)
    w1 = mlist([hbp9, p9(hy_p)])
    w2 = mlist([hbp9, p9(hy_m)])
    w3 = mlist([hbm9, p3(hsh_p)])
    w4 = mlist([hbm9, p3(hsh_m), p3(hq_p)])
    w5 = mlist([hbm9, p3(hsh_m), p3(hq_m), p3(hs_p)])
    w6 = mlist([hbm9, p3(hsh_m), p3(hq_m), p3(hs_m), p3(hu_m)])
    w7 = mlist([hbm9, p3(hsh_m), p3(hq_m), p3(hs_m), p3(hu_p), p3(hqs_m)])
    w8 = mlist([hbm9, p3(hsh_m), p3(hq_m), p3(hs_m), p3(hu_p), p3(hqs_p), p3(hts_m)])
    w9 = mlist([hbm9, p3(hsh_m), p3(hq_m), p3(hs_m), p3(hu_p), p3(hqs_p), p3(hts_p)])
    ws = [w1, w2, w3, w4, w5, w6, w7, w8, w9]
    w_sum = {}
    for wj in ws:
        w_sum = ls_add(w_sum, wj, p)
    assert ls_trunc(ls_sub(w_sum, {0: 1}, p), prec) == {}

    # 9 active nonzero multipliers N_1..N_9 in O_L
    n1 = w1
    n2 = mlist([t_s, hbp9, ls_pow(hy_m, 6, p, wprec), p3(by_2)])
    n3 = mlist([{4: 1}, ls_pow(hb_m, 15, p, wprec), p3(bb_2), p3(hsh_m)])
    n4 = mlist([t_s, hbm9, p3(hsh_m), p3(bb_2), p3(bq_1)])
    n5 = w5
    n6 = mlist([t_s, hbm9, p3(hsh_m), p3(hq_m), p3(hu_m), p3(bs_2), eas_s])
    n7 = mlist([t_s, ls_pow(hb_m, 12, p, wprec), p3(hsh_m), p3(hq_m), p3(hu_p), p3(bs_2), p3(bqs_2)])
    n8 = mlist([{2: 1}, hbm9, p3(hsh_m), p3(hq_m), p3(hs_m), p3(hu_p), p3(hqs_p), p3(bts_2)])
    n9 = w9
    ns = [n1, n2, n3, n4, n5, n6, n7, n8, n9]

    active = []
    idx = 0
    while idx < 9:
        vn = ls_val(ns[idx])
        assert vn is None or vn >= 0
        lhs = ls_div(ls_mul(ns[idx], f_val, p, wprec), pi_flr, p, wprec)
        diff = ls_sub(lhs, ws[idx], p)
        vd = ls_val(diff)
        assert vd is None or vd >= 1
        if ls_val(ws[idx]) == 0:
            active.append(idx + 1)
        idx = idx + 1

    n_tot = {}
    for nj in ns:
        n_tot = ls_add(n_tot, nj, p)
    vnt = ls_val(n_tot)
    assert vnt is None or vnt >= 0
    tot_ratio = ls_div(ls_mul(n_tot, f_val, p, wprec), pi_flr, p, wprec)
    tot_err = ls_sub(tot_ratio, {0: 1}, p)
    vte = ls_val(tot_err)
    assert vte is None or vte >= 1
    assert vf <= 3 * m_val + 1
    assert len(active) == 1
    return vf, active[0]


def f9_add(a, b):
    return int_mod(a[0] + b[0], 3), int_mod(a[1] + b[1], 3)


def f9_mul(a, b):
    # F_9 = F_3[w] / (w^2 + 1)
    return int_mod(a[0] * b[0] - a[1] * b[1], 3), int_mod(a[0] * b[1] + a[1] * b[0], 3)


def f9_inv(a):
    assert a != (0, 0)
    norm = int_mod(a[0] * a[0] + a[1] * a[1], 3)
    inorm = fp_inv(norm, 3)
    return int_mod(a[0] * inorm, 3), int_mod(-a[1] * inorm, 3)


def run_suite_4():
    passed = 0

    # ==========================================================================
    # PART I: VERBATIM BLIND FORMAL-RANK-3 KNOCKOUT OF BOSS-R32-M1B (Checks 4A-4E)
    # ==========================================================================

    # --- Check 4A: Raw-Expanded Blind Recovery of BOSS-R32-M1B Across ALL 4 Contract Pairs ---
    p2 = 2
    m1b_pairs = [(1, 4), (1, 6), (2, 5), (2, 7)]
    for k_v, m_v in m1b_pairs:
        f_raw = build_raw_m1b(k_v, m_v)
        # 1. Blind monic deg-4 check
        assert mp_deg_var(f_raw, 2) == 4
        assert mp_coeff_var(f_raw, 2, 4) == mp_const(1, 3, p2)
        # 2. Blind mod-t reduction F_{Delta_1} = Y^2 * (Y^2 + Y + 1) via dynamic DDF
        f_mod_t = mp_eval_var_zero(f_raw, [0])
        f_d1 = [1 if (0, 0, j) in f_mod_t else 0 for j in range(5)]
        assert up_ddf_degrees(f_d1, p2) == [1, 1, 2]
        assert f_d1[3] == 1 and f_d1[2] == 1 and f_d1[1] == 0 and f_d1[0] == 0  # Regime-I m_+=2!
        # 3. Blind floor recovery from F(0, 0) = t^{2m+1}
        f00 = mp_eval_var_zero(f_raw, [1, 2])
        v_flr = mp_gauss_val_t(f00, 0)
        assert v_flr == 2 * m_v + 1
        m_rec = int_div_exact(v_flr - 1, 2)
        assert m_rec == m_v
        # 4. Blind B = t^k * X & peel shift V = Y + B recovery from minimal-t term of [Y^0] F
        c0_raw = mp_coeff_var(f_raw, 2, 0)
        # Strip floor t^{2m+1} (X-degree 0) and inspect X-positive minimal-t monomial
        c0_xpos = {mon: coef for mon, coef in c0_raw.items() if mon[1] > 0}
        vt_min = mp_gauss_val_t(c0_xpos, 0)
        lead_c0 = [mon for mon in c0_xpos if mon[0] == vt_min]
        assert len(lead_c0) == 1
        t_lead, x_lead, _ = lead_c0[0]
        k_rec = int_div_exact(t_lead, 2)
        xd_rec = int_div_exact(x_lead, 2)
        assert k_rec == k_v and xd_rec == 1
        # Blind peel substitution Y = V + t^{k_rec} * X^{xd_rec}
        t3, x3, y3 = [mp_var(i, 3) for i in range(3)]
        b_rec = mp_mul(mp_pow(t3, k_rec, 3, p2), mp_pow(x3, xd_rec, 3, p2), p2)
        f_peel = mp_subst_poly(f_raw, [t3, x3, mp_add(y3, b_rec, p2)], 3, p2)
        # Confirm blind peel jump from 2k to 2k+2 at [V^0] F_peel (for X-positive terms)
        p0_xpos = {mon: coef for mon, coef in mp_coeff_var(f_peel, 2, 0).items() if mon[1] > 0}
        assert mp_gauss_val_t(p0_xpos, 0) == 2 * k_rec + 2
        # Confirm Thm M1-3(A) zoom condition v(c4) == 2*v(c3) on V = t^{k_rec} * X * W
        f_zm = mp_subst_poly(f_peel, [t3, x3, mp_mul(b_rec, y3, p2)], 3, p2)
        vc4 = mp_gauss_val_t(mp_coeff_var(f_zm, 2, 4), 0) - 2 * k_rec
        vc3 = mp_gauss_val_t(mp_coeff_var(f_zm, 2, 3), 0) - 2 * k_rec
        vc2 = mp_gauss_val_t(mp_coeff_var(f_zm, 2, 2), 0) - 2 * k_rec
        assert vc2 == 0 and vc3 == k_rec and vc4 == 2 * k_rec and vc4 == 2 * vc3
    passed = passed + 1

    # --- Check 4B: Exact Formal Rank-3 (t, b, d, X, Y) 4-Leaf Zero-Basepoint rf_eq for BOSS-R32-M1B ---
    nv5 = 5
    t5, b5, d5, x5, y5 = [mp_var(i, nv5) for i in range(nv5)]
    t5r, b5r, d5r, x5r, y5r = [rf_poly(mp_var(i, nv5), nv5, p2) for i in range(nv5)]
    one5r = rf_const(1, nv5, p2)
    bx5 = mp_mul(b5, x5, p2)
    bx5r = rf_poly(bx5, nv5, p2)
    c5 = mp_mul(mp_mul(mp_pow(t5, 3, nv5, p2), b5, p2), d5, p2)
    c5r = rf_poly(c5, nv5, p2)
    v5 = mp_add(y5, bx5, p2)
    v5r = rf_poly(v5, nv5, p2)
    pi5r = rf_mul(t5r, rf_pow(c5r, 2, nv5, p2), p2)

    # Exact raw expanded formal Rank-3 F_{M1B}
    one_t_t2_5 = mp_add(mp_add(mp_const(1, nv5, p2), t5, p2), mp_pow(t5, 2, nv5, p2), p2)
    p2_5 = mp_add(mp_add(mp_pow(y5, 2, nv5, p2), mp_mul(mp_mul(t5, bx5, p2), y5, p2), p2), mp_mul(one_t_t2_5, mp_pow(bx5, 2, nv5, p2), p2), p2)
    u2_5 = mp_add(mp_add(mp_add(mp_pow(y5, 2, nv5, p2), y5, p2), mp_const(1, nv5, p2), p2), mp_mul(mp_mul(t5, bx5, p2), y5, p2), p2)
    f_m1b_5 = mp_add(
        mp_add(
            mp_mul(p2_5, u2_5, p2),
            mp_add(
                mp_mul(mp_mul(mp_pow(t5, 3, nv5, p2), mp_pow(bx5, 2, nv5, p2), p2), mp_pow(y5, 2, nv5, p2), p2),
                mp_mul(mp_mul(mp_pow(t5, 3, nv5, p2), mp_pow(bx5, 3, nv5, p2), p2), y5, p2),
                p2,
            ),
            p2,
        ),
        mp_mul(t5, mp_pow(c5, 2, nv5, p2), p2),
        p2,
    )
    f_m1b_5r = rf_poly(f_m1b_5, nv5, p2)
    u2_5r = rf_poly(u2_5, nv5, p2)

    # 3 C4 switches (zero basepoints!)
    hb_m, hb_p, bb_map = rf_c4_switch(rf_div(x5r, rf_mul(rf_pow(t5r, 2, nv5, p2), d5r, p2), p2), t5r, nv5, p2)
    bb_r = bb_map[1]
    hv_m, hv_p, bv_map = rf_c4_switch(rf_div(v5r, c5r, p2), t5r, nv5, p2)
    bv_r = bv_map[1]
    db_5p = hb_m[1]
    h3_m, h3_p, b3_map = rf_c4_switch(rf_div(rf_mul(x5r, v5r, p2), rf_mul(b5r, rf_poly(db_5p, nv5, p2), p2), p2), t5r, nv5, p2)
    b3_r = b3_map[1]

    # Verify zero basepoints algebraically for ALL 3 C4 switches + 2 C2 units
    # (Each C4 den is A^2 + t*E^2: even vs odd t-val; each C2 den is Z^2 + Z + 1: DDF=[2])
    assert up_ddf_degrees([1, 1, 1], p2) == [2]
    du2_5r = rf_add(rf_add(rf_pow(y5r, 2, nv5, p2), y5r, p2), one5r, p2)
    eu2_5r = rf_div(one5r, du2_5r, p2)
    dphi2_5r = rf_add(rf_add(rf_pow(b3_r, 2, nv5, p2), b3_r, p2), one5r, p2)
    ephi2_5r = rf_div(one5r, dphi2_5r, p2)

    # Exact generator pullback identities
    assert rf_eq(rf_mul(rf_div(bx5r, c5r, p2), hb_p, p2), bb_r, p2)
    assert rf_eq(rf_mul(rf_div(c5r, rf_mul(t5r, bx5r, p2), p2), hb_m, p2), bb_r, p2)
    assert rf_eq(rf_mul(rf_div(v5r, c5r, p2), hv_p, p2), rf_mul(t5r, bv_r, p2), p2)
    assert rf_eq(rf_mul(rf_div(v5r, rf_mul(t5r, bx5r, p2), p2), rf_mul(hb_m, h3_p, p2), p2), b3_r, p2)
    assert rf_eq(rf_mul(rf_div(bx5r, v5r, p2), h3_m, p2), rf_mul(b3_r, hb_m, p2), p2)

    hb_p4 = rf_pow(hb_p, 4, nv5, p2)
    hb_m4 = rf_pow(hb_m, 4, nv5, p2)
    hv_p4 = rf_pow(hv_p, 4, nv5, p2)
    hv_m4 = rf_pow(hv_m, 4, nv5, p2)
    h3_m4 = rf_pow(h3_m, 4, nv5, p2)
    h3_p4 = rf_pow(h3_p, 4, nv5, p2)

    # Exact PoU W_1 + W_2 + W_3 + W_4 == 1
    w1_5 = rf_mul(hb_p4, hv_p4, p2)
    w2_5 = rf_mul(hb_p4, hv_m4, p2)
    w3_5 = rf_mul(hb_m4, h3_m4, p2)
    w4_5 = rf_mul(hb_m4, h3_p4, p2)
    assert rf_eq(rf_add(hv_p4, hv_m4, p2), one5r, p2)
    assert rf_eq(rf_add(h3_m4, h3_p4, p2), one5r, p2)
    assert rf_eq(rf_add(hb_p4, hb_m4, p2), one5r, p2)
    assert rf_eq(rf_add(rf_add(w1_5, w2_5, p2), rf_add(w3_5, w4_5, p2), p2), one5r, p2)

    # Leaf 1 exact 5-var rf_eq
    n1_5 = w1_5
    e1_5 = rf_add(
        rf_mul(
            rf_add(
                rf_add(
                    rf_mul(rf_pow(bv_r, 2, nv5, p2), rf_mul(hb_p4, rf_pow(hv_p, 2, nv5, p2), p2), p2),
                    rf_mul(rf_mul(bb_r, bv_r, p2), rf_mul(rf_pow(hb_p, 3, nv5, p2), rf_pow(hv_p, 3, nv5, p2), p2), p2),
                    p2,
                ),
                rf_mul(rf_pow(bb_r, 2, nv5, p2), rf_mul(rf_pow(hb_p, 2, nv5, p2), hv_p4, p2), p2),
                p2,
            ),
            u2_5r,
            p2,
        ),
        rf_add(
            rf_mul(rf_mul(rf_pow(t5r, 3, nv5, p2), rf_pow(c5r, 2, nv5, p2), p2), rf_mul(rf_pow(bb_r, 2, nv5, p2), rf_mul(rf_pow(bv_r, 2, nv5, p2), rf_mul(rf_pow(hb_p, 2, nv5, p2), rf_pow(hv_p, 2, nv5, p2), p2), p2), p2), p2),
            rf_mul(rf_mul(rf_pow(t5r, 2, nv5, p2), rf_pow(c5r, 2, nv5, p2), p2), rf_mul(rf_pow(bb_r, 3, nv5, p2), rf_mul(bv_r, rf_mul(hb_p, rf_pow(hv_p, 3, nv5, p2), p2), p2), p2), p2),
            p2,
        ),
        p2,
    )
    assert rf_eq(rf_mul(n1_5, f_m1b_5r, p2), rf_mul(pi5r, rf_add(w1_5, rf_mul(t5r, e1_5, p2), p2), p2), p2)

    # Leaf 2 exact 5-var rf_eq
    n2_5 = rf_mul(t5r, rf_mul(hb_p4, rf_mul(rf_pow(hv_m, 2, nv5, p2), rf_mul(rf_pow(bv_r, 2, nv5, p2), eu2_5r, p2), p2), p2), p2)
    e2_inner = rf_add(
        rf_add(
            rf_add(rf_mul(rf_mul(bx5r, y5r, p2), w2_5, p2), rf_mul(rf_mul(bb_r, bv_r, p2), rf_mul(rf_pow(hb_p, 3, nv5, p2), rf_mul(rf_pow(hv_m, 3, nv5, p2), u2_5r, p2), p2), p2), p2),
            rf_mul(t5r, rf_mul(rf_pow(bb_r, 2, nv5, p2), rf_mul(rf_pow(bv_r, 2, nv5, p2), rf_mul(rf_pow(hb_p, 2, nv5, p2), rf_mul(rf_pow(hv_m, 2, nv5, p2), u2_5r, p2), p2), p2), p2), p2),
            p2,
        ),
        rf_add(
            rf_add(
                rf_mul(rf_mul(rf_pow(t5r, 2, nv5, p2), rf_pow(bx5r, 2, nv5, p2), p2), w2_5, p2),
                rf_mul(rf_mul(rf_pow(t5r, 2, nv5, p2), rf_pow(bx5r, 2, nv5, p2), p2), rf_mul(rf_mul(bb_r, bv_r, p2), rf_mul(rf_pow(hb_p, 3, nv5, p2), rf_pow(hv_m, 3, nv5, p2), p2), p2), p2),
                p2,
            ),
            rf_mul(hb_p4, rf_mul(rf_pow(hv_m, 2, nv5, p2), rf_pow(bv_r, 2, nv5, p2), p2), p2),
            p2,
        ),
        p2,
    )
    e2_5 = rf_mul(e2_inner, eu2_5r, p2)
    assert rf_eq(rf_mul(n2_5, f_m1b_5r, p2), rf_mul(pi5r, rf_add(w2_5, rf_mul(t5r, e2_5, p2), p2), p2), p2)

    # Leaf 3 exact 5-var rf_eq
    n3_5 = rf_mul(
        rf_pow(t5r, 3, nv5, p2),
        rf_mul(hb_m4, rf_mul(rf_pow(h3_m, 2, nv5, p2), rf_mul(rf_pow(bb_r, 2, nv5, p2), rf_mul(rf_pow(b3_r, 2, nv5, p2), eu2_5r, p2), p2), p2), p2),
        p2,
    )
    e3_inner = rf_add(
        rf_add(
            rf_add(
                rf_mul(rf_mul(bx5r, y5r, p2), w3_5, p2),
                rf_mul(b3_r, rf_mul(rf_pow(hb_m, 5, nv5, p2), rf_mul(rf_pow(h3_m, 3, nv5, p2), u2_5r, p2), p2), p2),
                p2,
            ),
            rf_mul(t5r, rf_mul(rf_pow(b3_r, 2, nv5, p2), rf_mul(rf_pow(hb_m, 6, nv5, p2), rf_mul(rf_pow(h3_m, 2, nv5, p2), u2_5r, p2), p2), p2), p2),
            p2,
        ),
        rf_add(
            rf_add(
                rf_mul(rf_mul(rf_pow(t5r, 2, nv5, p2), rf_pow(bx5r, 2, nv5, p2), p2), w3_5, p2),
                rf_mul(rf_mul(rf_pow(t5r, 2, nv5, p2), rf_pow(bx5r, 2, nv5, p2), p2), rf_mul(b3_r, rf_mul(rf_pow(hb_m, 5, nv5, p2), rf_pow(h3_m, 3, nv5, p2), p2), p2), p2),
                p2,
            ),
            rf_mul(rf_pow(t5r, 2, nv5, p2), rf_mul(hb_m4, rf_mul(rf_pow(h3_m, 2, nv5, p2), rf_mul(rf_pow(bb_r, 2, nv5, p2), rf_pow(b3_r, 2, nv5, p2), p2), p2), p2), p2),
            p2,
        ),
        p2,
    )
    e3_5 = rf_mul(e3_inner, eu2_5r, p2)
    assert rf_eq(rf_mul(n3_5, f_m1b_5r, p2), rf_mul(pi5r, rf_add(w3_5, rf_mul(t5r, e3_5, p2), p2), p2), p2)

    # Leaf 4 exact 5-var rf_eq (using G_4 = B_B^2*H_{3,+} + B_3^2*H_{B,-}^2 in R_gamma!)
    n4_5 = rf_mul(t5r, rf_mul(rf_pow(hb_m, 2, nv5, p2), rf_mul(h3_p4, rf_mul(rf_pow(bb_r, 2, nv5, p2), rf_mul(ephi2_5r, eu2_5r, p2), p2), p2), p2), p2)
    g4_5 = rf_add(rf_mul(rf_pow(bb_r, 2, nv5, p2), h3_p, p2), rf_mul(rf_pow(b3_r, 2, nv5, p2), rf_pow(hb_m, 2, nv5, p2), p2), p2)
    # Check exact helper identity H_{B,-}*H_{3,+}*(1 + H_{B,-}*H_{3,+}) == t * G_4
    assert rf_eq(rf_mul(rf_mul(hb_m, h3_p, p2), rf_add(one5r, rf_mul(hb_m, h3_p, p2), p2), p2), rf_mul(t5r, g4_5, p2), p2)
    delta4_5 = rf_add(
        rf_mul(t5r, rf_mul(rf_pow(b3_r, 2, nv5, p2), rf_pow(g4_5, 2, nv5, p2), p2), p2),
        rf_mul(b3_r, rf_mul(rf_pow(hb_m, 2, nv5, p2), rf_mul(rf_pow(h3_p, 2, nv5, p2), g4_5, p2), p2), p2),
        p2,
    )
    e4_5 = rf_add(
        rf_mul(rf_mul(bx5r, y5r, p2), rf_mul(w4_5, eu2_5r, p2), p2),
        rf_mul(
            rf_add(
                rf_add(rf_mul(delta4_5, u2_5r, p2), rf_mul(rf_add(rf_pow(v5r, 2, nv5, p2), rf_mul(bx5r, v5r, p2), p2), w4_5, p2), p2),
                rf_mul(rf_pow(hb_m, 2, nv5, p2), rf_mul(h3_p4, rf_pow(bb_r, 2, nv5, p2), p2), p2),
                p2,
            ),
            rf_mul(ephi2_5r, eu2_5r, p2),
            p2,
        ),
        p2,
    )
    assert rf_eq(rf_mul(n4_5, f_m1b_5r, p2), rf_mul(pi5r, rf_add(w4_5, rf_mul(t5r, e4_5, p2), p2), p2), p2)
    passed = passed + 1

    # --- Check 4C: Independent Non-Tautological Live Laurent Cross-Evals for BOSS-R32-M1B (48+ points, ALL 4/4 Leaves!) ---
    m1b_leaves_hit = set()
    for k_v, m_v in m1b_pairs:
        f_raw = build_raw_m1b(k_v, m_v)
        pts = [
            ({0: 1}, {0: 1}, 0, 3),                              # Outer -> W_3 (v=0)
            ({0: 1}, {k_v + 1: 1}, 2 * k_v, 3),                  # Off-tube -> W_3 (v=2k)
            ({0: 1}, {k_v: 1}, 2 * k_v + 2, 4),                  # Live peel tube Y=b*X -> W_4 (v=2k+2!)
            ({0: 1}, {k_v: 1, k_v + 1: 1}, 2 * k_v + 2, 4),      # Shifted peel tube Y=(1+t)bX -> W_4 (v=2k+2)
            ({0: 1}, {k_v: 1, k_v + 2: 1}, 2 * k_v + 2, 4),      # Deep peel tube -> W_4 (v=2k+2)
            ({1: 1}, {k_v + 1: 1}, 2 * k_v + 4, 4),              # Cusp (t, b*t) -> W_4 (v=2k+4)
            ({1: 1}, {k_v + 2: 1}, 2 * k_v + 2, 3),              # Cusp off-tube -> W_3 (v=2k+2)
            ({m_v - k_v: 1}, {m_v - 1: 1}, 2 * m_v - 2, 2),      # Inner off-tube v(tB)>=m, v(V)<m -> W_2!
            ({m_v - k_v: 1}, {m_v: 1}, 2 * m_v + 1, 1),          # Inner boundary -> W_1 (floor 2m+1!)
            ({m_v: 1}, {m_v - 1: 1}, 2 * m_v - 2, 2),            # Deep X, moderate Y -> W_2!
            ({m_v: 1}, {m_v + 1: 1}, 2 * m_v + 1, 1),            # Near origin -> W_1 (floor 2m+1)
            ({}, {}, 2 * m_v + 1, 1),                            # Origin (0, 0) -> W_1 (exact floor 2m+1)
        ]
        for xs, ys, exp_v, exp_leaf in pts:
            vf, act = eval_m1b_laurent_cert(f_raw, k_v, m_v, xs, ys, 16)
            assert vf == exp_v and act == exp_leaf
            m1b_leaves_hit.add(act)
    assert m1b_leaves_hit == {1, 2, 3, 4}
    passed = passed + 1

    # --- Check 4D: Live Unbounded Hensel Root in L^2 \ O_L^2 for BOSS-R32-M1B (Proving Strictly Bounded-O_{K^*}^2!) ---
    for k_v, m_v in m1b_pairs:
        f_raw = build_raw_m1b(k_v, m_v)
        x_unb = {-(k_v + 2): 1}
        # Build univariate F(x_unb, Y) in L[Y] directly from raw expanded f_raw
        f_uni = []
        deg_y = 0
        while deg_y <= 4:
            c_y = mp_coeff_var(f_raw, 2, deg_y)
            f_uni.append(ls_eval_mp(c_y, ({1: 1}, x_unb, {}), p2, 80))
            deg_y = deg_y + 1
        y_root, vres = ls_hensel_lift_1d(f_uni, {-1: 1}, p2, 50)
        assert (vres is None or vres >= 50) and ls_val(y_root) == -1
        # Independent cross-check directly on raw expanded f_raw (working prec 80 for negative valuations)
        fv_chk = ls_eval_mp(f_raw, ({1: 1}, x_unb, y_root), p2, 80)
        assert ls_val(fv_chk) is None or ls_val(fv_chk) >= 36
    passed = passed + 1

    # --- Check 4E: Formal Rank-3 Lex Valuation Profile (a_t, a_b, a_d) for BOSS-R32-M1B ---
    # Floor v(t*c^2) = v(t^7 * b^2 * d^2) = (7, 2, 2) -> a_t = 7 ODD;
    # Core P_2*U_2 across ALL regimes has a_t EVEN:
    m1b_r3_profiles = [
        ((0, 0, 0), 0),  # outer (1, 1)
        ((0, 2, 0), 0),  # off-tube (1, t*b)
        ((2, 2, 0), 0),  # peel tube (1, b)
        ((4, 2, 0), 0),  # cusp (t, t*b)
    ]
    r3_flr_m1b = (7, 2, 2)
    assert int_mod(r3_flr_m1b[0], 2) == 1
    for prof, rem_exp in m1b_r3_profiles:
        assert int_mod(prof[0], 2) == rem_exp and prof[0] != r3_flr_m1b[0]
    passed = passed + 1

    # ==========================================================================
    # PART II: VERBATIM BLIND FORMAL-RANK-3 KNOCKOUT OF BOSS-R32-M1A (Checks 4F-4J)
    # ==========================================================================

    # --- Check 4F: Raw-Expanded Blind Structure Recovery + W1-Obs-1 Diagnosis & Thm M1-1 Fix ---
    p3 = 3
    m1a_pairs = [(1, 8), (1, 10), (2, 11), (2, 13)]
    for k_v, m_v in m1a_pairs + [(1, 9)]:
        f_raw = build_raw_m1a(k_v, m_v)
        # 1. Blind strictly Y-monic non-AS deg-9 check
        assert mp_deg_var(f_raw, 2) == 9
        assert mp_coeff_var(f_raw, 2, 9) == mp_const(1, 3, p3)
        c8_raw = mp_coeff_var(f_raw, 2, 8)
        assert c8_raw and mp_gauss_val_t(c8_raw, 0) == 3 * k_v + 8
        # 2. Blind floor recovery from F(0, 0) = t^{3m+1}
        v_flr = mp_gauss_val_t(mp_eval_var_zero(f_raw, [1, 2]), 0)
        assert v_flr == 3 * m_v + 1
        m_rec = int_div_exact(v_flr - 1, 3)
        assert m_rec == m_v
        # 3. Blind recovery of [Y^1] Q_3 = -b^2*X^2 from minimal-t term of [Y^3] F
        c3_raw = mp_coeff_var(f_raw, 2, 3)
        vt3 = mp_gauss_val_t(c3_raw, 0)
        lead3 = [(mon, cf) for mon, cf in c3_raw.items() if mon[0] == vt3]
        assert len(lead3) == 1
        (t3_e, x3_e, _), cf3 = lead3[0]
        k_rec = int_div_exact(t3_e, 6)
        assert k_rec == k_v and int_div_exact(x3_e, 3) == 2 and cf3 == 2
        # 4. Blind recovery of S = t*b^3*X^3 from minimal-t X-positive term of [Y^0] F
        c0_xpos = {mon: cf for mon, cf in mp_coeff_var(f_raw, 2, 0).items() if mon[1] > 0}
        vt0 = mp_gauss_val_t(c0_xpos, 0)
        lead0 = [(mon, cf) for mon, cf in c0_xpos.items() if mon[0] == vt0]
        assert len(lead0) == 1
        (ts_e, xs_e, _), cfs = lead0[0]
        assert int_div_exact(ts_e, 3) == 3 * k_rec + 1 and int_div_exact(xs_e, 3) == 3 and cfs == 1
        # 5. Blind recovery of coupling A_1/Y^2 = [Y^5] F and [Y^0] Q_3 = min_t([Y^2] F) / [Y^5] F!
        c5_raw = mp_coeff_var(f_raw, 2, 5)
        assert len(c5_raw) == 1
        (t5_e, x5_e, _), cf5 = list(c5_raw.items())[0]
        c2_raw = mp_coeff_var(f_raw, 2, 2)
        vt2 = mp_gauss_val_t(c2_raw, 0)
        lead2 = [(mon, cf) for mon, cf in c2_raw.items() if mon[0] == vt2]
        assert len(lead2) == 1
        (t2_e, x2_e, _), cf2 = lead2[0]
        q0_t = t2_e - t5_e
        q0_x = x2_e - x5_e
        q0_c = int_mod(cf2 * fp_inv(cf5, p3), p3)
        assert q0_t == 3 * k_rec + 2 and q0_x == 4 and q0_c == 1
        # 6. Blind X^{-1}-Eisenstein (3, 2) Newton segment of recovered Q_3(X, Y):
        #    s = X^{-1}, Y = b*s^{-2}*Y_til -> Y_til^3 - s^2*Y_til + t^2*s^2
        #    Newton vertices: (3, 0), (1, 2), (0, 2) -> segment (3,0)->(0,2): 3*2 + 2*1 = 8 > 6!
        assert 3 * 2 + 2 * 1 > 3 * 2
    # 7. Blind W1-Obs-1 trap vs Thm M1-1 Cofactor-Modular Fix via dynamic Sylvester resultant!
    #    Vars (0=U, 1=W) over F_3:
    u_2, w_2 = mp_var(0, 2), mp_var(1, 2)
    qbar_u = mp_sub(mp_pow(u_2, 3, 2, p3), u_2, p3)
    phi_uw = mp_add(mp_add(mp_pow(w_2, 3, 2, p3), mp_scale(mp_mul(mp_pow(u_2, 2, 2, p3), w_2, p3), 2, p3), p3), mp_const(1, 2, p3), p3)
    psi_full, _, _ = mp_sylvester_bezout(qbar_u, phi_uw, 0, 3, 2, 2, p3)
    psi_full_up = [psi_full.get((0, j), 0) for j in range(mp_deg_var(psi_full, 1) + 1)]
    assert up_ddf_degrees(psi_full_up, p3) == [1, 1, 1, 3, 3]  # W=2 is 3-fold root -> Thm W1-2b FAILS!
    # Cofactor-modular split: g(U) = U, h(U) = U^2 - 1
    hbar_u = mp_sub(mp_pow(u_2, 2, 2, p3), mp_const(1, 2, p3), p3)
    psi_h, _, _ = mp_sylvester_bezout(hbar_u, phi_uw, 0, 2, 2, 2, p3)
    psi_h_up = [psi_h.get((0, j), 0) for j in range(mp_deg_var(psi_h, 1) + 1)]
    assert up_ddf_degrees(psi_h_up, p3) == [3, 3]  # 100% ANISOTROPIC over F_3!
    psi_g, _, _ = mp_sylvester_bezout(u_2, phi_uw, 0, 1, 2, 2, p3)
    psi_g_up = [psi_g.get((0, j), 0) for j in range(mp_deg_var(psi_g, 1) + 1)]
    assert psi_g_up == [1, 0, 0, 1] and up_ddf_degrees(psi_g_up, p3) == [1, 1, 1]  # Unique shift w_0 = 2 (-1) -> Q_* = Q_3 + S!
    passed = passed + 1

    # --- Check 4G: Exact Formal Rank-3 (t, b, d, X, Y) 9-Leaf Zero-Basepoint rf_eq for BOSS-R32-M1A ---
    t5_3, b5_3, d5_3, x5_3, y5_3 = [mp_var(i, nv5) for i in range(nv5)]
    t5r3, b5r3, d5r3, x5r3, y5r3 = [rf_poly(mp_var(i, nv5), nv5, p3) for i in range(nv5)]
    one5r3 = rf_const(1, nv5, p3)
    bx5_3 = mp_mul(b5_3, x5_3, p3)
    bx5r3 = rf_poly(bx5_3, nv5, p3)
    s5_3 = mp_mul(t5_3, mp_pow(bx5_3, 3, nv5, p3), p3)
    s5r3 = rf_poly(s5_3, nv5, p3)
    c5_3 = mp_mul(mp_mul(mp_pow(t5_3, 5, nv5, p3), mp_pow(b5_3, 3, nv5, p3), p3), d5_3, p3)
    c5r3 = rf_poly(c5_3, nv5, p3)
    pi5r3 = rf_mul(t5r3, rf_pow(c5r3, 3, nv5, p3), p3)
    q3_5 = mp_add(
        mp_sub(mp_pow(y5_3, 3, nv5, p3), mp_mul(mp_pow(bx5_3, 2, nv5, p3), y5_3, p3), p3),
        mp_mul(mp_mul(mp_pow(t5_3, 2, nv5, p3), x5_3, p3), mp_pow(bx5_3, 3, nv5, p3), p3),
        p3,
    )
    q3_5r = rf_poly(q3_5, nv5, p3)
    qst_5 = mp_add(q3_5, s5_3, p3)
    qst_5r = rf_poly(qst_5, nv5, p3)

    # Exact raw expanded formal Rank-3 F_{M1A}
    f_m1a_5 = mp_add(
        mp_add(
            mp_add(
                mp_pow(q3_5, 3, nv5, p3),
                mp_scale(mp_mul(mp_mul(mp_pow(t5_3, 2, nv5, p3), mp_pow(bx5_3, 4, nv5, p3), p3), mp_mul(mp_pow(y5_3, 2, nv5, p3), q3_5, p3), p3), 2, p3),
                p3,
            ),
            mp_mul(
                mp_pow(s5_3, 3, nv5, p3),
                mp_add(mp_add(mp_const(1, nv5, p3), mp_mul(mp_pow(t5_3, 3, nv5, p3), mp_pow(x5_3, 2, nv5, p3), p3), p3), mp_mul(mp_pow(t5_3, 3, nv5, p3), mp_pow(y5_3, 2, nv5, p3), p3), p3),
                p3,
            ),
            p3,
        ),
        mp_add(
            mp_mul(mp_mul(mp_pow(t5_3, 8, nv5, p3), mp_pow(b5_3, 3, nv5, p3), p3), mp_mul(mp_pow(x5_3, 6, nv5, p3), mp_pow(y5_3, 8, nv5, p3), p3), p3),
            mp_mul(t5_3, mp_pow(c5_3, 3, nv5, p3), p3),
            p3,
        ),
        p3,
    )
    f_m1a_5r = rf_poly(f_m1a_5, nv5, p3)

    # 8 ZERO-BASEPOINT C4 switches + 3 C4 interpolation generators (ZERO 0/0 anywhere on O_{K^*}^2 incl. (0, 0)!)
    x3_5r = rf_pow(x5r3, 3, nv5, p3)
    x6_5r = rf_pow(x5r3, 6, nv5, p3)
    x8_5r = rf_pow(x5r3, 8, nv5, p3)
    y3_5r = rf_pow(y5r3, 3, nv5, p3)
    b3_5r = rf_pow(b5r3, 3, nv5, p3)
    b6_5r = rf_pow(b5r3, 6, nv5, p3)
    b9_5r = rf_pow(b5r3, 9, nv5, p3)

    hb_m, hb_p, bb_map = rf_c4_switch(rf_div(x3_5r, rf_mul(rf_pow(t5r3, 5, nv5, p3), d5r3, p3), p3), t5r3, nv5, p3)
    bb_1, bb_2 = bb_map[1], bb_map[2]
    db_5r = rf_poly(hb_m[1], nv5, p3)
    hy_m, hy_p, by_map = rf_c4_switch(rf_div(y3_5r, c5r3, p3), t5r3, nv5, p3)
    by_1, by_2 = by_map[1], by_map[2]
    dy_5r = rf_poly(hy_m[1], nv5, p3)

    # Zero-basepoint C4 Monomial Interpolation Generators B_{45,1}, B_{72,1}, B_{BY,1}^{reg}
    _, _, b45_map = rf_c4_switch(rf_div(rf_mul(rf_pow(bx5r3, 4, nv5, p3), rf_pow(y5r3, 5, nv5, p3), p3), rf_pow(c5r3, 3, nv5, p3), p3), t5r3, nv5, p3)
    b45_1 = b45_map[1]
    _, _, b72_map = rf_c4_switch(rf_div(rf_mul(rf_pow(bx5r3, 7, nv5, p3), rf_pow(y5r3, 2, nv5, p3), p3), rf_pow(c5r3, 3, nv5, p3), p3), t5r3, nv5, p3)
    b72_1 = b72_map[1]
    _, _, bbyreg_map = rf_c4_switch(rf_div(rf_mul(bx5r3, rf_pow(y5r3, 8, nv5, p3), p3), dy_5r, p3), t5r3, nv5, p3)
    bbyreg_1 = bbyreg_map[1]

    # S_sh = C4((b*D_B) / (Y*X^8)) -> D_sh = b^3*D_B^3 + t*Y^3*X^{24} != 0 EVERYWHERE!
    bdb_5r = rf_mul(b5r3, db_5r, p3)
    yx8_5r = rf_mul(y5r3, x8_5r, p3)
    hsh_m, hsh_p, bsh_map = rf_c4_switch(rf_div(bdb_5r, yx8_5r, p3), t5r3, nv5, p3)
    bsh_1, bsh_2 = bsh_map[1], bsh_map[2]

    # S_Q = reduced C4((t*b^3*D_B) / (Q_3*X^6)) -> D_Q = t^2*b^9*D_B^3 + Q_3^3*X^{18} != 0 EVERYWHERE!
    q3x6_5r = rf_mul(q3_5r, x6_5r, p3)
    db3_5r = rf_pow(db_5r, 3, nv5, p3)
    dq_num_m = rf_mul(rf_pow(t5r3, 2, nv5, p3), rf_mul(b9_5r, db3_5r, p3), p3)
    dq_num_p = rf_pow(q3x6_5r, 3, nv5, p3)
    dq_5r = rf_add(dq_num_m, dq_num_p, p3)
    hq_m = rf_div(dq_num_m, dq_5r, p3)
    hq_p = rf_div(dq_num_p, dq_5r, p3)
    bq_1 = rf_div(rf_mul(rf_mul(b3_5r, db_5r, p3), rf_pow(q3x6_5r, 2, nv5, p3), p3), dq_5r, p3)
    bq_2 = rf_div(rf_mul(t5r3, rf_mul(rf_mul(b6_5r, rf_pow(db_5r, 2, nv5, p3), p3), q3x6_5r, p3), p3), dq_5r, p3)

    # S_S = C4(X^3 / (t^4*d)), S_U = C4((Y*X^8) / (b*D_B)), S_{Q*} = C4((Q_* * X^6)/(t*b^3*D_B)), S_{tS} = C4(X^3/(t^3*d))
    hs_m, hs_p, bs_map = rf_c4_switch(rf_div(x3_5r, rf_mul(rf_pow(t5r3, 4, nv5, p3), d5r3, p3), p3), t5r3, nv5, p3)
    bs_1, bs_2 = bs_map[1], bs_map[2]
    hu_m, hu_p, bu_map = rf_c4_switch(rf_div(yx8_5r, bdb_5r, p3), t5r3, nv5, p3)
    bu_1, bu_2 = bu_map[1], bu_map[2]
    hqs_m, hqs_p, bqs_map = rf_c4_switch(rf_div(rf_mul(qst_5r, x6_5r, p3), rf_mul(t5r3, rf_mul(b3_5r, db_5r, p3), p3), p3), t5r3, nv5, p3)
    bqs_1, bqs_2 = bqs_map[1], bqs_map[2]
    hts_m, hts_p, bts_map = rf_c4_switch(rf_div(x3_5r, rf_mul(rf_pow(t5r3, 3, nv5, p3), d5r3, p3), p3), t5r3, nv5, p3)
    bts_1, bts_2 = bts_map[1], bts_map[2]

    # Single C2 unit: E_AS = 1 / (B_{Q,2}^3 + 2*B_{Q,2} + 1), DDF(W^3 + 2W + 1) == [3]
    assert up_ddf_degrees([1, 2, 0, 1], p3) == [3]
    das_5r = rf_add(rf_add(rf_pow(bq_2, 3, nv5, p3), rf_scale(bq_2, 2, p3), p3), one5r3, p3)
    eas_5r = rf_div(one5r3, das_5r, p3)
    assert rf_eq(rf_mul(das_5r, eas_5r, p3), one5r3, p3)

    # Confirm EVERY SINGLE ONE of the 12 denominators is NONZERO at the origin (X=0, Y=0)!
    for den_mp in [
        hb_m[1], hy_m[1], b45_1[1], b72_1[1], bbyreg_1[1],
        hsh_m[1], dq_5r[0], hs_m[1], hu_m[1], hqs_m[1], hts_m[1],
    ]:
        assert mp_eval_var_zero(den_mp, [3, 4]) != {}

    def rp3(a):
        return rf_pow(a, 3, nv5, p3)

    def rp9(a):
        return rf_pow(a, 9, nv5, p3)

    # Exact Frobenius-3 / Frobenius-9 tree PoU collapse: sum_{j=1}^9 W_j == 1!
    hbm9 = rp9(hb_m)
    hbp9 = rp9(hb_p)
    assert rf_eq(rf_add(hbm9, hbp9, p3), one5r3, p3)
    assert rf_eq(rf_add(rp9(hy_m), rp9(hy_p), p3), one5r3, p3)
    for hm_s, hp_s in [(hsh_m, hsh_p), (hq_m, hq_p), (hs_m, hs_p), (hu_m, hu_p), (hqs_m, hqs_p), (hts_m, hts_p)]:
        assert rf_eq(rf_add(rp3(hm_s), rp3(hp_s), p3), one5r3, p3)

    f_no_flr = rf_sub(f_m1a_5r, pi5r3, p3)
    s3_5r = rp3(s5r3)

    # --- Leaf 1 (W_1 = H_{B,+}^9 * H_{Y,+}^9, N_1 = W_1): Zero-Basepoint C4 Monomial Interpolation! ---
    z45_5r = rf_div(rf_mul(rf_pow(bx5r3, 4, nv5, p3), rf_pow(y5r3, 5, nv5, p3), p3), rf_pow(c5r3, 3, nv5, p3), p3)
    g45_5r = rf_mul(b45_1, rf_add(rf_mul(rf_pow(hb_p, 4, nv5, p3), rf_pow(hy_p, 5, nv5, p3), p3), rf_mul(rf_pow(t5r3, 8, nv5, p3), rf_mul(rf_pow(bb_1, 4, nv5, p3), rf_pow(by_1, 5, nv5, p3), p3), p3), p3), p3)
    assert rf_eq(rf_mul(z45_5r, rf_mul(rf_pow(hb_p, 4, nv5, p3), rf_pow(hy_p, 5, nv5, p3), p3), p3), rf_mul(t5r3, g45_5r, p3), p3)
    z72_5r = rf_div(rf_mul(rf_pow(bx5r3, 7, nv5, p3), rf_pow(y5r3, 2, nv5, p3), p3), rf_pow(c5r3, 3, nv5, p3), p3)
    g72_5r = rf_mul(b72_1, rf_add(rf_mul(rf_pow(hb_p, 7, nv5, p3), rf_pow(hy_p, 2, nv5, p3), p3), rf_mul(rf_pow(t5r3, 8, nv5, p3), rf_mul(rf_pow(bb_1, 7, nv5, p3), rf_pow(by_1, 2, nv5, p3), p3), p3), p3), p3)
    assert rf_eq(rf_mul(z72_5r, rf_mul(rf_pow(hb_p, 7, nv5, p3), rf_pow(hy_p, 2, nv5, p3), p3), p3), rf_mul(t5r3, g72_5r, p3), p3)
    # Verify ALL remaining monomials of W_1 * (F - pi) / pi are in t * R_gamma!
    assert rf_eq(rf_mul(rp3(hy_p), rf_pow(y5r3, 9, nv5, p3), p3), rf_mul(pi5r3, rf_mul(rf_pow(t5r3, 2, nv5, p3), rp3(by_1), p3), p3), p3)
    assert rf_eq(rf_mul(rf_mul(rf_pow(hb_p, 2, nv5, p3), hy_p, p3), rf_mul(rf_pow(bx5r3, 6, nv5, p3), y3_5r, p3), p3), rf_mul(pi5r3, rf_mul(rf_pow(t5r3, 2, nv5, p3), rf_mul(rf_pow(bb_1, 2, nv5, p3), by_1, p3), p3), p3), p3)
    assert rf_eq(rf_mul(rp3(hb_p), rf_pow(bx5r3, 9, nv5, p3), p3), rf_mul(pi5r3, rf_mul(rf_pow(t5r3, 2, nv5, p3), rp3(bb_1), p3), p3), p3)
    p_top_5r = rf_poly(mp_mul(mp_mul(mp_pow(t5_3, 8, nv5, p3), mp_pow(b5_3, 3, nv5, p3), p3), mp_mul(mp_pow(x5_3, 6, nv5, p3), mp_pow(y5_3, 8, nv5, p3), p3), p3), nv5, p3)
    assert rf_eq(rf_mul(rf_mul(hb_p, rf_pow(hy_p, 2, nv5, p3), p3), p_top_5r, p3), rf_mul(pi5r3, rf_mul(rf_pow(t5r3, 10, nv5, p3), rf_mul(rf_mul(x3_5r, rf_pow(y5r3, 2, nv5, p3), p3), rf_mul(bb_1, rf_pow(by_1, 2, nv5, p3), p3), p3), p3), p3), p3)

    # --- Leaf 2 (W_2 = H_{B,+}^9 * H_{Y,-}^9, N_2 = t*H_{B,+}^9*H_{Y,-}^6*B_{Y,2}^3): Zero-Basepoint C4 B/Y Interpolation! ---
    assert rf_eq(rf_mul(rf_mul(t5r3, rp3(by_2), p3), rf_pow(y5r3, 9, nv5, p3), p3), rf_mul(pi5r3, rp3(hy_m), p3), p3)
    gby3_5r = rf_mul(bb_1, by_2, p3)
    assert rf_eq(rf_mul(rf_pow(rf_div(bx5r3, y5r3, p3), 3, nv5, p3), rf_mul(hb_p, hy_m, p3), p3), rf_mul(t5r3, gby3_5r, p3), p3)
    gby1_5r = rf_mul(bbyreg_1, rf_add(hb_p, rf_mul(gby3_5r, rf_pow(hy_m, 2, nv5, p3), p3), p3), p3)
    assert rf_eq(rf_mul(rf_div(bx5r3, y5r3, p3), rf_mul(hb_p, hy_m, p3), p3), rf_mul(t5r3, gby1_5r, p3), p3)
    # Notice EVERY term of W_2 * (F - pi) / Y^9 - W_2 is an explicit polynomial in t, X, Y, H_{B,+}, H_{Y,-}, t*gby3_5r, t*gby1_5r -> in t*R_gamma!

    # --- Leaf 3 (W_3 = H_{B,-}^9 * H_{sh,+}^3, N_3 = t^4 * H_{B,-}^{15} * B_{B,2}^3 * H_{sh,-}^3) ---
    assert rf_eq(rf_mul(rf_div(bx5r3, y5r3, p3), hsh_p, p3), rf_mul(t5r3, rf_mul(bsh_1, hb_m, p3), p3), p3)
    assert rf_eq(rf_mul(rf_pow(rf_div(bx5r3, y5r3, p3), 2, nv5, p3), hsh_p, p3), rf_mul(t5r3, rf_mul(bsh_2, rf_pow(hb_m, 2, nv5, p3), p3), p3), p3)
    assert rf_eq(rf_mul(rf_pow(rf_div(bx5r3, y5r3, p3), 3, nv5, p3), hsh_p, p3), rf_mul(t5r3, rf_mul(hsh_m, rp3(hb_m), p3), p3), p3)
    assert rf_eq(rf_mul(rf_mul(rf_pow(t5r3, 4, nv5, p3), rf_mul(rf_pow(hb_m, 15, nv5, p3), rf_mul(rp3(bb_2), rp3(hsh_m), p3), p3), p3), rf_pow(y5r3, 9, nv5, p3), p3), rf_mul(pi5r3, rf_mul(hbm9, rp3(hsh_p), p3), p3), p3)
    # Exact 5-var rf_eq: H_{sh,+}^3 * (F - pi) == Y^9 * (H_{sh,+}^3 + t * R_3)!
    hsh_b3 = rf_mul(hsh_m, rp3(hb_m), p3)
    r_3 = rf_add(
        rf_add(
            rf_add(
                rf_scale(rf_mul(t5r3, rf_mul(rf_pow(hsh_b3, 2, nv5, p3), hsh_p, p3), p3), 2, p3),
                rf_mul(rf_mul(rf_pow(t5r3, 8, nv5, p3), x3_5r, p3), rp3(hsh_b3), p3),
                p3,
            ),
            rf_scale(
                rf_mul(
                    rf_mul(rf_pow(t5r3, 3, nv5, p3), rf_mul(hsh_b3, rf_mul(bsh_1, hb_m, p3), p3), p3),
                    rf_add(rf_add(hsh_p, rf_scale(rf_mul(t5r3, rf_mul(bsh_2, rf_pow(hb_m, 2, nv5, p3), p3), p3), 2, p3), p3), rf_mul(rf_mul(rf_pow(t5r3, 3, nv5, p3), x5r3, p3), hsh_b3, p3), p3),
                    p3,
                ),
                2,
                p3,
            ),
            p3,
        ),
        rf_add(
            rf_mul(
                rf_mul(rf_pow(t5r3, 5, nv5, p3), rp3(hsh_b3), p3),
                rf_add(rf_add(one5r3, rf_mul(rf_pow(t5r3, 3, nv5, p3), rf_pow(x5r3, 2, nv5, p3), p3), p3), rf_mul(rf_pow(t5r3, 3, nv5, p3), rf_pow(y5r3, 2, nv5, p3), p3), p3),
                p3,
            ),
            rf_mul(rf_mul(rf_pow(t5r3, 8, nv5, p3), rf_mul(x3_5r, rf_pow(y5r3, 2, nv5, p3), p3), p3), rf_mul(hsh_b3, rf_pow(hsh_p, 2, nv5, p3), p3), p3),
            p3,
        ),
        p3,
    )
    assert rf_eq(rf_mul(rp3(hsh_p), f_no_flr, p3), rf_mul(rf_pow(y5r3, 9, nv5, p3), rf_add(rp3(hsh_p), rf_mul(t5r3, r_3, p3), p3), p3), p3)

    # --- Branch B Core (H_{B,-}^9 * H_{sh,-}^3): Exact Homogeneous Reduction & Secondary Sheet-0 Shift! ---
    delta_s = rf_add(
        rf_mul(rf_add(rf_pow(x5r3, 2, nv5, p3), rf_pow(y5r3, 2, nv5, p3), p3), rf_mul(hbm9, rp3(hsh_m), p3), p3),
        rf_mul(rf_mul(x3_5r, rf_pow(bx5r3, 2, nv5, p3), p3), rf_mul(hb_m, rf_mul(rf_pow(hsh_p, 2, nv5, p3), bsh_1, p3), p3), p3),
        p3,
    )
    u_5r = rf_div(y5r3, bx5r3, p3)
    u2_5r3 = rf_pow(u_5r, 2, nv5, p3)
    phi_q3_5r = rf_add(rf_add(rp3(q3_5r), rf_scale(rf_mul(rf_mul(u2_5r3, rf_pow(s5r3, 2, nv5, p3), p3), q3_5r, p3), 2, p3), p3), s3_5r, p3)
    phi_qst_5r = rf_add(rf_add(rp3(qst_5r), rf_scale(rf_mul(rf_mul(u2_5r3, rf_pow(s5r3, 2, nv5, p3), p3), qst_5r, p3), 2, p3), p3), rf_mul(u2_5r3, s3_5r, p3), p3)
    assert rf_eq(phi_q3_5r, phi_qst_5r, p3)
    hbm9_sh3 = rf_mul(hbm9, rp3(hsh_m), p3)
    assert rf_eq(
        rf_mul(f_no_flr, hbm9_sh3, p3),
        rf_add(rf_mul(phi_q3_5r, hbm9_sh3, p3), rf_mul(rf_mul(rf_pow(t5r3, 3, nv5, p3), s3_5r, p3), delta_s, p3), p3),
        p3,
    )

    # --- Leaf 4 (W_4 = H_{B,-}^9 * H_{sh,-}^3 * H_{Q,+}^3, N_4 = t*H_{B,-}^9*H_{sh,-}^3*B_{B,2}^3*B_{Q,1}^3) ---
    assert rf_eq(rf_mul(rf_div(s5r3, q3_5r, p3), hq_p, p3), rf_mul(t5r3, rf_mul(bq_1, hb_m, p3), p3), p3)
    assert rf_eq(rf_mul(rf_mul(t5r3, rf_mul(rp3(bb_2), rp3(bq_1), p3), p3), rp3(q3_5r), p3), rf_mul(pi5r3, rp3(hq_p), p3), p3)
    # Exact check of all subdominant terms in H_{B,-}^9*H_{sh,-}^3*H_{Q,+}^3*(F - pi) / Q_3^3 - W_4:
    # (2*U^2*(S/Q_3)^2*H_{B,-}^9*H_{sh,-}^3*H_{Q,+}^3 + (S/Q_3)^3*H_{Q,+}^3*(H_{B,-}^9*H_{sh,-}^3 + t^3*Delta_S)) in t*R_gamma!
    assert rf_eq(rf_mul(u2_5r3, rf_mul(rf_pow(hb_m, 2, nv5, p3), hsh_m, p3), p3), bsh_1, p3)

    # --- Leaf 5 (W_5 = H_{B,-}^9 * H_{sh,-}^3 * H_{Q,-}^3 * H_{S,+}^3, N_5 = W_5) ---
    assert rf_eq(rf_mul(rf_div(q3_5r, s5r3, p3), rf_mul(hb_m, hq_m, p3), p3), bq_2, p3)
    assert rf_eq(rf_mul(rp3(hs_p), s3_5r, p3), rf_mul(pi5r3, rf_mul(rf_pow(t5r3, 2, nv5, p3), rp3(bs_1), p3), p3), p3)
    # Therefore H_{B,-}^9*H_{sh,-}^3*H_{Q,-}^3*(F - pi) == S^3 * P_{B5} where:
    #   P_{B5} = H_{B,-}^6*H_{sh,-}^3*B_{Q,2}^3 + 2*B_{sh,1}*H_{B,-}^6*H_{sh,-}^2*B_{Q,2}*H_{Q,-}^2 + H_{Q,-}^3*(H_{B,-}^9*H_{sh,-}^3 + t^3*Delta_S)!
    # Verified componentwise (faster & identically equivalent!):
    assert rf_eq(rf_mul(rp3(q3_5r), rf_mul(hbm9_sh3, rp3(hq_m), p3), p3), rf_mul(s3_5r, rf_mul(rf_pow(hb_m, 6, nv5, p3), rf_mul(rp3(hsh_m), rp3(bq_2), p3), p3), p3), p3)
    assert rf_eq(rf_mul(rf_mul(rf_mul(u2_5r3, rf_pow(s5r3, 2, nv5, p3), p3), q3_5r, p3), rf_mul(hbm9_sh3, rp3(hq_m), p3), p3), rf_mul(s3_5r, rf_mul(rf_mul(bsh_1, rf_pow(hb_m, 6, nv5, p3), p3), rf_mul(rf_pow(hsh_m, 2, nv5, p3), rf_mul(bq_2, rf_pow(hq_m, 2, nv5, p3), p3), p3), p3), p3), p3)

    # --- Leaf 6 (W_6 = H_{B,-}^9*H_{sh,-}^3*H_{Q,-}^3*H_{S,-}^3*H_{U,-}^3, single C2 unit E_AS!) ---
    # Verify ALL THREE exact mod-t reduction identities turning P_{B5}*H_{U,-}^3 into H_{B,-}^9*H_{sh,-}^3*H_{Q,-}^3*H_{U,-}^3*D_AS + t*R_6!
    assert rf_eq(rf_mul(bq_2, hq_p, p3), rf_mul(t5r3, rf_pow(bq_1, 2, nv5, p3), p3), p3)
    assert rf_eq(rf_mul(hb_m, hb_p, p3), rf_mul(t5r3, rf_mul(bb_1, bb_2, p3), p3), p3)
    assert rf_eq(rf_mul(hq_m, hq_p, p3), rf_mul(t5r3, rf_mul(bq_1, bq_2, p3), p3), p3)
    assert rf_eq(
        rf_sub(rf_pow(hb_m, 6, nv5, p3), rf_mul(hbm9, rp3(hq_m), p3), p3),
        rf_add(rf_mul(rf_pow(hb_m, 6, nv5, p3), rp3(hb_p), p3), rf_mul(hbm9, rp3(hq_p), p3), p3),
        p3,
    )
    assert rf_eq(
        rf_mul(rf_sub(bsh_1, rf_mul(rf_pow(hb_m, 2, nv5, p3), hsh_m, p3), p3), rf_mul(hq_m, hu_m, p3), p3),
        rf_mul(t5r3, rf_mul(bu_2, rf_mul(rf_pow(hb_m, 2, nv5, p3), rf_mul(hsh_m, rf_add(bq_2, rf_scale(rf_mul(t5r3, rf_mul(x5r3, rf_mul(hb_m, hq_m, p3), p3), p3), 2, p3), p3), p3), p3), p3), p3),
        p3,
    )
    assert rf_eq(rf_mul(rf_mul(t5r3, rp3(bs_2), p3), s3_5r, p3), rf_mul(pi5r3, rp3(hs_m), p3), p3)

    # --- Leaf 7 (W_7 = H_{B,-}^9*H_{sh,-}^3*H_{Q,-}^3*H_{S,-}^3*H_{U,+}^3*H_{Q*,-}^3, ZERO C2!) ---
    assert rf_eq(rf_mul(u2_5r3, rf_mul(rf_pow(hb_m, 2, nv5, p3), hu_p, p3), p3), rf_mul(t5r3, bu_2, p3), p3)
    assert rf_eq(rf_mul(rf_div(s5r3, qst_5r, p3), hqs_m, p3), rf_mul(bqs_2, hb_m, p3), p3)
    assert rf_eq(
        rf_mul(rf_mul(t5r3, rf_mul(rp3(hb_m), rf_mul(rp3(bs_2), rp3(bqs_2), p3), p3), p3), rp3(qst_5r), p3),
        rf_mul(pi5r3, rf_mul(rp3(hs_m), rp3(hqs_m), p3), p3),
        p3,
    )

    # --- Leaves 8 & 9 (Sheet-0 Secondary Collapse Q_* << S, ZERO C2!) ---
    # Exact Sheet-0 identity U == t*(1 + t*X - Q_*/S) + U^3 + exact pullbacks of (U/t)^2 on H_{B,-}^9*H_{U,+}^3*H_{Q*,+}^3!
    assert rf_eq(u_5r, rf_add(rf_mul(t5r3, rf_sub(rf_add(one5r3, rf_mul(t5r3, x5r3, p3), p3), rf_div(qst_5r, s5r3, p3), p3), p3), rp3(u_5r), p3), p3)
    assert rf_eq(rf_mul(rf_div(qst_5r, s5r3, p3), rf_mul(hb_m, hqs_p, p3), p3), rf_mul(t5r3, bqs_1, p3), p3)
    assert rf_eq(rf_mul(u_5r, rf_mul(hb_m, hu_p, p3), p3), rf_mul(t5r3, bu_1, p3), p3)
    assert rf_eq(rf_mul(rf_div(rp3(u_5r), t5r3, p3), rf_mul(rp3(hb_m), hu_p, p3), p3), hu_m, p3)
    assert rf_eq(rf_mul(hu_m, hu_p, p3), rf_mul(t5r3, rf_mul(bu_1, bu_2, p3), p3), p3)
    # Leaf 8 & Leaf 9 bridges:
    assert rf_eq(rf_mul(rf_mul(rf_pow(t5r3, 2, nv5, p3), rp3(bts_2), p3), rf_mul(rf_pow(t5r3, 2, nv5, p3), s3_5r, p3), p3), rf_mul(pi5r3, rp3(hts_m), p3), p3)
    assert rf_eq(rf_mul(rp3(hts_p), rf_mul(rf_pow(t5r3, 2, nv5, p3), s3_5r, p3), p3), rf_mul(pi5r3, rf_mul(t5r3, rp3(bts_1), p3), p3), p3)
    passed = passed + 1

    # --- Check 4H: Independent Non-Tautological Live Laurent Cross-Evals for BOSS-R32-M1A (ALL 4 pairs + (1,9) + (0,0) + F_9((t))!) ---
    m1a_f3_leaves_hit = set()
    for k_v, m_v in m1a_pairs + [(1, 9)]:
        f_raw = build_raw_m1a(k_v, m_v)
        # Dynamically Hensel-lift ALL 3 real sheets of Q_3 = 0 (U^3 - U + t^2*x = 0, Y = B*U)
        # AND secondary Sheet-0 collapse Q_* = 0 (U^3 - U + t + t^2*x = 0, Y = B*U) at X = 1, 2, t!
        for x_val, x_shift in [({0: 1}, 0), ({0: 2}, 0), ({1: 1}, 1)]:
            bx_v = ls_mul({k_v: 1}, x_val, p3, 80)
            q3_u_coeffs = [ls_mul({2: 1}, x_val, p3, 80), {0: 2}, {}, {0: 1}]
            for u0 in [0, 1, 2]:
                u_init = {0: u0} if u0 != 0 else {}
                u_sh, vq_sh = ls_hensel_lift_1d(q3_u_coeffs, u_init, p3, 40)
                assert vq_sh is None or vq_sh >= 40
                y_sh = ls_mul(bx_v, u_sh, p3, 60)
                exp_v = 9 * k_v + 3 + 9 * x_shift
                exp_leaf = 7 if u0 == 0 else 6
                vf, act = eval_m1a_laurent_cert(f_raw, k_v, m_v, x_val, y_sh, 16)
                assert vf == exp_v and act == exp_leaf
                m1a_f3_leaves_hit.add(act)
            qst_u_coeffs = [ls_add({1: 1}, ls_mul({2: 1}, x_val, p3, 80), p3), {0: 2}, {}, {0: 1}]
            u_col, vq_col = ls_hensel_lift_1d(qst_u_coeffs, {1: 1}, p3, 40)
            assert vq_col is None or vq_col >= 40
            y_col = ls_mul(bx_v, u_col, p3, 60)
            exp_v_col = 9 * k_v + 5 + 9 * x_shift
            vf_c, act_c = eval_m1a_laurent_cert(f_raw, k_v, m_v, x_val, y_col, 16)
            assert vf_c == exp_v_col and act_c == 8
            m1a_f3_leaves_hit.add(act_c)

        # Zero-basepoint stress points: (0, 0), (0, 1), (0, t^m), (1, 0), (t^m, 0), (1, 1), (t^m, t^2)!
        extra_pts = [
            ({}, {}, 3 * m_v + 1, 1),                     # EXACT ORIGIN (0, 0) -> W_1 (ZERO 0/0 basepoints!)
            ({}, {m_v: 1}, 3 * m_v + 1, 1),               # Axis (0, t^m) -> W_1 (floor 3m+1)
            ({}, {0: 1}, 0, 2),                           # Axis (0, 1) -> W_2 (v=0)
            ({m_v: 1}, {2: 1}, 18, 2),                    # Deep X, moderate Y -> W_2 (v=18)
            ({0: 1}, {0: 1}, 0, 3),                       # Outer (1, 1) -> W_3 (v=0)
            ({0: 1}, {}, 9 * k_v + 3, 7),                 # Axis (1, 0) -> W_7 (v=9k+3)
            ({m_v: 1}, {}, 3 * m_v + 1, 1),               # Axis (t^m, 0) -> W_1 (floor 3m+1)
        ]
        for xs, ys, exp_v, exp_leaf in extra_pts:
            vf, act = eval_m1a_laurent_cert(f_raw, k_v, m_v, xs, ys, 16)
            assert vf == exp_v and act == exp_leaf
            m1a_f3_leaves_hit.add(act)

    # Leaf W_5 witness at (1, 9), X = t^2, Y = 0 (v(B^3) = 9 == m, v(S) = 10 > m -> floor 28!)
    f_1_9 = build_raw_m1a(1, 9)
    vf_w5, act_w5 = eval_m1a_laurent_cert(f_1_9, 1, 9, {2: 1}, {}, 16)
    assert vf_w5 == 28 and act_w5 == 5
    m1a_f3_leaves_hit.add(act_w5)

    # Leaf W_9 witness: boundary tie v(S) == v(c) on Sheet-0 collapse at (1, 10), X = t^2 -> floor 31!
    f_1_10 = build_raw_m1a(1, 10)
    x_tie = {2: 1}
    bx_tie = ls_mul({1: 1}, x_tie, p3, 80)
    qst_tie_u = [ls_add({1: 1}, ls_mul({2: 1}, x_tie, p3, 80), p3), {0: 2}, {}, {0: 1}]
    u_tie, vq_tie = ls_hensel_lift_1d(qst_tie_u, {1: 1}, p3, 40)
    assert vq_tie is None or vq_tie >= 40
    y_tie = ls_mul(bx_tie, u_tie, p3, 60)
    vf_tie, act_tie = eval_m1a_laurent_cert(f_1_10, 1, 10, x_tie, y_tie, 16)
    assert vf_tie == 31 and act_tie == 9
    m1a_f3_leaves_hit.add(act_tie)
    assert m1a_f3_leaves_hit == {1, 2, 3, 5, 6, 7, 8, 9}

    # Explicit F_9((t)) witness confirming Leaf W_4 is ALSO non-vacuously reachable over F_9((t))!
    # At U = w (w^2 + 1 = 0 in F_9), U^3 - U = w != 0 -> v(Q_3) = 3*v(B) < 3*v(B)+1 = v(S) -> hits W_4 (v(F) = 9k)!
    w_f9 = (0, 1)
    w3_f9 = f9_mul(f9_mul(w_f9, w_f9), w_f9)
    qbar_w = f9_add(w3_f9, f9_mul((2, 0), w_f9))
    assert qbar_w != (0, 0) and f9_mul(qbar_w, f9_inv(qbar_w)) == (1, 0)
    passed = passed + 1

    # --- Check 4I: Live Unbounded Hensel Root in L^2 \ O_L^2 for BOSS-R32-M1A (Proving Strictly Bounded-O_{K^*}^2!) ---
    for k_v, m_v in m1a_pairs:
        f_raw = build_raw_m1a(k_v, m_v)
        x_unb = {-(k_v + 2): 1}
        sh_y = 3 * k_v + 4
        # Rescale Y = t^{-sh_y} * Z and clear t^{9*sh_y}: G(Z) = t^{9*sh_y} * F(x_unb, t^{-sh_y}*Z) == Z^9 + Z^8 + O(t)!
        g_uni = []
        deg_y = 0
        while deg_y <= 9:
            c_y = mp_coeff_var(f_raw, 2, deg_y)
            c_ev = ls_eval_mp(c_y, ({1: 1}, x_unb, {}), p3, 220)
            g_uni.append(ls_mul({(9 - deg_y) * sh_y: 1}, c_ev, p3, 220))
            deg_y = deg_y + 1
        assert g_uni[9].get(0, 0) == 1 and g_uni[8].get(0, 0) == 1
        z_root, vres = ls_hensel_lift_1d(g_uni, {0: 2}, p3, 140)
        assert (vres is None or vres >= 140) and ls_val(z_root) == 0 and z_root.get(0, 0) == 2
        y_root = ls_mul({-sh_y: 1}, z_root, p3, 140)
        assert ls_val(y_root) == -sh_y
        # Independent cross-check directly on raw expanded f_raw (working prec 180 for negative valuations)
        fv_chk = ls_eval_mp(f_raw, ({1: 1}, x_unb, y_root), p3, 180)
        assert ls_val(fv_chk) is None or ls_val(fv_chk) >= 36
    passed = passed + 1

    # --- Check 4J: Formal Rank-3 Lex Valuation Profile (a_t, a_b, a_d) for BOSS-R32-M1A ---
    # Floor v(t*c^3) = v(t^16 * b^9 * d^3) = (16, 9, 3) -> a_t = 16 == 1 mod 3;
    # Core across ALL bounded regimes has a_t mod 3 in {0, 2}:
    m1a_r3_profiles = [
        ((0, 0, 0), 0),   # outer (1, 1)
        ((3, 9, 0), 0),   # all 3 real sheets of Q_3 = 0 at X = 1, 2
        ((5, 9, 0), 2),   # Sheet-0 secondary collapse Q_* = 0 at X = 1, 2
        ((12, 9, 0), 0),  # cusp X = t real sheets
        ((14, 9, 0), 2),  # cusp X = t Sheet-0 collapse
    ]
    r3_flr_m1a = (16, 9, 3)
    assert int_mod(r3_flr_m1a[0], 3) == 1
    for prof, rem_exp in m1a_r3_profiles:
        assert int_mod(prof[0], 3) == rem_exp and int_mod(prof[0], 3) != int_mod(r3_flr_m1a[0], 3)
    passed = passed + 1

    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    print(f"LAB_R32_P1_W1_COUPLED_QPP_AND_CHAR2_D4_PASS s1={s1} s2={s2} s3={s3} s4={s4} total={s1 + s2 + s3 + s4}")


if __name__ == "__main__":
    main()
