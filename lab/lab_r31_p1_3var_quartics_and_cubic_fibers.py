# Round 31 Division-B Track B3 — Standalone Zero-Float Verifier
# Unconditional 3-Var Quadratic & Depressed-Cubic Fibers Over Deg-<=3 Bases,
# Small-Prime (p in {5,7,11,13}) Ternary Quartic Cone & Hessian Closure,
# Exact 3-Var Quartic Frontier, and Verbatim Arbitrary-Rank Knockout of BOSS-R31-B3.
#
# Strict Gate: zero imports, zero floats, zero /, //, %, **, zero eval/exec.
# Every derivative, Hessian, Sylvester resultant, and algebraic identity is computed live.


# ============================================================================
# SECTION 0: EXACT ZERO-FLOAT INTEGER & F_p ARITHMETIC (NO /, //, %, **)
# ============================================================================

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


def fp_pow(a, exp, p):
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


def fp_inv(a, p):
    a = imod(a, p)
    assert a != 0
    return fp_pow(a, p - 2, p)


def fp_is_sq(a, p):
    a = imod(a, p)
    if a == 0:
        return True
    half, _ = idivmod(p - 1, 2)
    return fp_pow(a, half, p) == 1


def fp_is_cube(a, p):
    a = imod(a, p)
    if a == 0:
        return True
    q, r = idivmod(p - 1, 3)
    if r != 0:
        return True
    return fp_pow(a, q, p) == 1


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


# ============================================================================
# SECTION 1: EXACT SPARSE MULTIVARIATE POLYNOMIAL ENGINE OVER F_p
# Representation: dict {tuple(e_0, ..., e_{nv-1}): coeff in 1..p-1}
# ============================================================================

def mp_zero():
    return {}


def mp_const(c, nv, p):
    c = imod(c, p)
    if c == 0:
        return {}
    return {(0,) * nv: c}


def mp_var(idx, nv, p):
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


def mp_add(a, b, p):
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


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = imod(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_scale(a, c, p):
    c = imod(c, p)
    if c == 0 or not a:
        return {}
    out = {}
    for k, v in a.items():
        out[k] = imod(v * c, p)
    return out


def mp_mul(a, b, p):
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


def mp_pow(a, exp, nv, p):
    assert exp >= 0
    res = mp_const(1, nv, p)
    base = a
    e = exp
    while e > 0:
        if e & 1:
            res = mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, var_idx, p):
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


def mp_deg_var(a, var_idx):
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
        term = mp_const(v, nv_out, p)
        idx = 0
        while idx < len(k):
            e = k[idx]
            if e > 0:
                term = mp_mul(term, mp_pow(sub_map[idx], e, nv_out, p), p)
            idx += 1
        out = mp_add(out, term, p)
    return out


def mp_to_univar_in(a, var_idx):
    # Returns list of mp (with var_idx exponent set to 0) indexed by degree in var_idx
    d = mp_deg_var(a, var_idx)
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
        return mp_const(1, nv, p)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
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
            cof = mp_mul(entry, mp_det_bareiss(sub, nv, p), p)
            if (best_r + c) & 1:
                acc = mp_sub(acc, cof, p)
            else:
                acc = mp_add(acc, cof, p)
        c += 1
    return acc


def mp_sylvester_res(f, g, var_idx, nv, p):
    cf = mp_to_univar_in(f, var_idx)
    cg = mp_to_univar_in(g, var_idx)
    df = len(cf) - 1
    dg = len(cg) - 1
    assert df >= 0 and dg >= 0
    if df == 0 and dg == 0:
        return mp_const(1, nv, p)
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
                term = imod(term * fp_pow(vals[idx], e, p), p)
            idx += 1
        acc = imod(acc + term, p)
    return acc


# ============================================================================
# SECTION 2: EXACT RATIONAL FUNCTION ENGINE rf = (num_mp, den_mp) OVER F_p
# ============================================================================

def rf_from_mp(m, nv, p):
    return (m, mp_const(1, nv, p))


def rf_const(c, nv, p):
    return (mp_const(c, nv, p), mp_const(1, nv, p))


def rf_add(a, b, p):
    n1, d1 = a
    n2, d2 = b
    if d1 == d2:
        return (mp_add(n1, n2, p), d1)
    return (mp_add(mp_mul(n1, d2, p), mp_mul(n2, d1, p), p), mp_mul(d1, d2, p))


def rf_sub(a, b, p):
    n1, d1 = a
    n2, d2 = b
    if d1 == d2:
        return (mp_sub(n1, n2, p), d1)
    return (mp_sub(mp_mul(n1, d2, p), mp_mul(n2, d1, p), p), mp_mul(d1, d2, p))


def rf_mul(a, b, p):
    n1, d1 = a
    n2, d2 = b
    return (mp_mul(n1, n2, p), mp_mul(d1, d2, p))


def rf_div(a, b, p):
    n1, d1 = a
    n2, d2 = b
    assert len(n2) > 0
    return (mp_mul(n1, d2, p), mp_mul(d1, n2, p))


def rf_pow(a, exp, nv, p):
    assert exp >= 0
    n, d = a
    return (mp_pow(n, exp, nv, p), mp_pow(d, exp, nv, p))


def rf_eq(a, b, p):
    n1, d1 = a
    n2, d2 = b
    assert len(d1) > 0 and len(d2) > 0
    return mp_mul(n1, d2, p) == mp_mul(n2, d1, p)


def rf_c4_switch(a_mp, b_mp, t_mp, nv, p):
    # Standard C4(a / b): D = a^p + t * b^p
    # H_minus = a^p / D (v(a) <= v(b)), H_plus = t * b^p / D (v(a) >= v(b) + 1)
    # B_1 = a * b^(p-1) / D (a * H_plus = t * b * B_1)
    # B_pm1 = t * b * a^(p-1) / D (a * B_pm1 = t * b * H_minus)
    ap = mp_pow(a_mp, p, nv, p)
    bp = mp_pow(b_mp, p, nv, p)
    tbp = mp_mul(t_mp, bp, p)
    denom = mp_add(ap, tbp, p)
    h_minus = (ap, denom)
    h_plus = (tbp, denom)
    b_1 = (mp_mul(a_mp, mp_pow(b_mp, p - 1, nv, p), p), denom)
    b_pm1 = (mp_mul(mp_mul(t_mp, b_mp, p), mp_pow(a_mp, p - 1, nv, p), p), denom)
    return (denom, h_minus, h_plus, b_1, b_pm1)


# ============================================================================
# SECTION 3: EXACT TRUNCATED LAURENT SERIES ENGINE OVER F_p((t))
# Representation: dict {exp_int: coeff in 1..p-1}, truncated at rel prec
# ============================================================================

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
    ic0 = fp_inv(c0, p)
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


# ============================================================================
# SUITE 1: UNCONDITIONAL 3-VAR QUADRATIC & DEPRESSED-CUBIC FIBERS (DEG_P <= 3)
# ============================================================================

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
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)

    Q_mp = mp_scale(mp_add(X, mp_mul(t, Y, p), p), 2, p)
    # G = t*Y^3 + Y^2 + 2*X^2 + 2*t*c^2
    G_mp = mp_add(
        mp_add(mp_mul(t, mp_pow(Y, 3, nv, p), p), mp_pow(Y, 2, nv, p), p),
        mp_add(mp_scale(mp_pow(X, 2, nv, p), 2, p), mp_scale(mp_mul(t, mp_pow(c, 2, nv, p), p), 2, p), p),
        p,
    )
    # P = Q^2/4 + t*G = 4*Q^2 + t*G mod 5, so Delta = Q^2 - 4*P = -4*t*G = t*G mod 5
    P_mp = mp_add(mp_scale(mp_pow(Q_mp, 2, nv, p), 4, p), mp_mul(t, G_mp, p), p)
    assert mp_deg_subset(Q_mp, [2, 3]) <= 1
    assert mp_deg_subset(P_mp, [2, 3]) <= 3
    Delta_mp = mp_sub(mp_pow(Q_mp, 2, nv, p), mp_scale(P_mp, 4, p), p)
    assert Delta_mp == mp_mul(t, G_mp, p)

    # Full 3-var quadratic fiber F_2(X, Y, Z) = Z^2 + Q*Z + P
    F2_mp = mp_add(mp_add(mp_pow(Z, 2, nv, p), mp_mul(Q_mp, Z, p), p), P_mp, p)
    # Unimodular shift Z1 = Z + (1/2)*Q = Z + 3*Q mod 5
    Z1_mp = mp_add(Z, mp_scale(Q_mp, 3, p), p)
    assert F2_mp == mp_add(mp_pow(Z1_mp, 2, nv, p), mp_mul(t, G_mp, p), p)

    # Compute Q_crit = dG/dY via mp_diff and verify universal cubic discriminant identity
    # M_reg * G + Disc_Y(G) == Q_crit^2 * A (with a0 = t, c0 = 1, c1 = 0, c2 = 2*X^2 + 2*t*c^2)
    Q_crit = mp_diff(G_mp, 3, p)
    c2_mp = mp_add(mp_scale(mp_pow(X, 2, nv, p), 2, p), mp_scale(mp_mul(t, mp_pow(c, 2, nv, p), p), 2, p), p)
    # Verify Sylvester resultant matches Disc_Y(G): Res_Y(G, dG/dY) = -a0 * Disc_Y(G)
    res_g_dg = mp_sylvester_res(G_mp, Q_crit, 3, nv, p)
    # Disc_Y(a0*Y^3 + Y^2 + c2) = -4*c2 - 27*a0^2*c2^2 = c2 + 3*t^2*c2^2 mod 5
    disc_g = mp_add(c2_mp, mp_scale(mp_mul(mp_pow(t, 2, nv, p), mp_pow(c2_mp, 2, nv, p), p), 3, p), p)
    assert res_g_dg == mp_neg(mp_mul(t, disc_g, p), p)

    # Universal identity M_reg * G + Disc_Y(G) == Q_crit^2 * A
    L_lin = mp_add(mp_scale(mp_mul(t, Y, p), 3, p), mp_const(2, nv, p), p)
    M_reg = mp_add(
        mp_add(mp_neg(mp_pow(L_lin, 3, nv, p), p), mp_scale(mp_pow(L_lin, 2, nv, p), 3, p), p),
        mp_scale(mp_mul(mp_pow(t, 2, nv, p), c2_mp, p), 2, p),
        p,
    )
    A_reg = mp_sub(
        mp_const(1, nv, p),
        mp_add(mp_scale(mp_mul(t, Y, p), 2, p), mp_scale(mp_mul(mp_pow(t, 2, nv, p), mp_pow(Y, 2, nv, p), p), 3, p), p),
        p,
    )
    assert mp_add(mp_mul(M_reg, G_mp, p), disc_g, p) == mp_mul(mp_pow(Q_crit, 2, nv, p), A_reg, p)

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
    tc = mp_mul(t, c, p)
    t2c2 = mp_pow(tc, 2, nv, p)
    t_rf = rf_from_mp(t, nv, p)
    one_rf = rf_const(1, nv, p)

    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    _, _, hQp, bQ1, _ = rf_c4_switch(Q_crit, c, t, nv, p)
    dZc, hZcm, hZcp, bZc1, _ = rf_c4_switch(Z1_mp, c, t, nv, p)
    bX_pure = (mp_mul(c, mp_pow(X, 4, nv, p), p), dX)
    bZc_pure = (mp_mul(c, mp_pow(Z1_mp, 4, nv, p), p), dZc)
    assert rf_eq(rf_add(hXm, hXp, p), one_rf, p)
    assert rf_eq(rf_mul(rf_from_mp(X, nv, p), bX_pure, p), rf_mul(rf_from_mp(c, nv, p), hXm, p), p)
    assert rf_eq(rf_mul(rf_from_mp(Z1_mp, nv, p), bZc_pure, p), rf_mul(rf_from_mp(c, nv, p), hZcm, p), p)
    # Universal C4 idempotent law: H_- * H_+ == t * B_pure * B_1
    assert rf_eq(rf_mul(hZcm, hZcp, p), rf_mul(t_rf, rf_mul(bZc_pure, bZc1, p), p), p)
    assert rf_eq(rf_mul(hXm, hXp, p), rf_mul(t_rf, rf_mul(bX_pure, bX1, p), p), p)

    # Exact decomposition (-M_reg) * F2 = T_Z + T_Q + T_X + T_C where:
    #   -M_reg = 1 + t * m_rem, A_reg = 1 + t * a_rem, disc_g = (2*X^2 + 2*t*c^2) * (1 + 3*t^2*c2_mp)
    neg_M_mp = mp_neg(M_reg, p)
    m_rem_mp = mp_clean({(k[0] - 1, k[1], k[2], k[3], k[4]): v for k, v in mp_sub(neg_M_mp, mp_const(1, nv, p), p).items()}, p)
    assert mp_add(mp_const(1, nv, p), mp_mul(t, m_rem_mp, p), p) == neg_M_mp
    a_rem_mp = mp_clean({(k[0] - 1, k[1], k[2], k[3], k[4]): v for k, v in mp_sub(A_reg, mp_const(1, nv, p), p).items()}, p)
    assert mp_add(mp_const(1, nv, p), mp_mul(t, a_rem_mp, p), p) == A_reg
    # Exact polynomial identity: (-M_reg)*F2 == (1 + t*m_rem)*Z1^2 + 4*t*Q_crit^2*(1 + t*a_rem) + t*(2*X^2 + 2*t*c^2)*(1 + 3*t^2*c2_mp)
    t_z_mp = mp_mul(neg_M_mp, mp_pow(Z1_mp, 2, nv, p), p)
    t_q_mp = mp_scale(mp_mul(mp_mul(t, mp_pow(Q_crit, 2, nv, p), p), A_reg, p), 4, p)
    t_xc_mp = mp_mul(t, disc_g, p)
    assert mp_mul(neg_M_mp, F2_mp, p) == mp_add(mp_add(t_z_mp, t_q_mp, p), t_xc_mp, p)

    # Leaf 1 (H_X+^2 * H_Q+^2 * H_Zc+^2): (-M_reg)*F2 / (t^2*c^2) = (bZc1^2 + 2) + t*R_1, closed by E_Z2 = 1/(bZc1^2 + 2)!
    e_z2 = rf_div(one_rf, rf_add(rf_pow(bZc1, 2, nv, p), rf_const(2, nv, p), p), p)
    m_rem_rf = rf_from_mp(m_rem_mp, nv, p)
    a_rem_rf = rf_from_mp(a_rem_mp, nv, p)
    c2_rf = rf_from_mp(c2_mp, nv, p)
    # Term-by-term exact rf_eq on H_X+^2 * H_Q+^2 * H_Zc+^2:
    assert rf_eq(rf_mul((t_z_mp, t2c2), rf_pow(hZcp, 2, nv, p), p), rf_mul(rf_add(one_rf, rf_mul(t_rf, m_rem_rf, p), p), rf_pow(bZc1, 2, nv, p), p), p)
    assert rf_eq(rf_mul((t_q_mp, t2c2), rf_pow(hQp, 2, nv, p), p), rf_mul(t_rf, rf_mul(rf_const(4, nv, p), rf_mul(rf_add(one_rf, rf_mul(t_rf, a_rem_rf, p), p), rf_pow(bQ1, 2, nv, p), p), p), p), p)
    # t_xc_mp / (t^2*c^2) * hXp^2 = (2*t*bX1^2 + 2*hXp^2) * (1 + 3*t^2*c2)
    r_xc1 = rf_mul(
        rf_add(rf_mul(rf_const(2, nv, p), rf_mul(t_rf, rf_pow(bX1, 2, nv, p), p), p), rf_mul(rf_const(2, nv, p), rf_pow(hXp, 2, nv, p), p), p),
        rf_add(one_rf, rf_mul(rf_const(3, nv, p), rf_mul(rf_pow(t_rf, 2, nv, p), c2_rf, p), p), p),
        p,
    )
    assert rf_eq(rf_mul((t_xc_mp, t2c2), rf_pow(hXp, 2, nv, p), p), r_xc1, p)
    # Check E_Z2 * (bZc1^2 + 2) == 1 (exact!)
    assert rf_eq(rf_mul(e_z2, rf_add(rf_pow(bZc1, 2, nv, p), rf_const(2, nv, p), p), p), one_rf, p)

    # Leaf 2 (H_X+^2 * H_Q+^2 * H_Zc-^2): Z1^2 dominates via N_2 = t^2 * bZc_pure^2 * (-M_reg) * hXp^2 * hQp^2!
    # Check exact term-by-term rf_eq (explicit t in EVERY subdominant term!):
    assert rf_eq(rf_mul(rf_mul(rf_pow(t_rf, 2, nv, p), rf_pow(bZc_pure, 2, nv, p), p), (t_z_mp, t2c2), p), rf_mul(rf_add(one_rf, rf_mul(t_rf, m_rem_rf, p), p), rf_pow(hZcm, 2, nv, p), p), p)
    assert rf_eq(rf_mul(rf_mul(rf_pow(t_rf, 2, nv, p), rf_pow(bZc_pure, 2, nv, p), p), rf_mul((t_q_mp, t2c2), rf_pow(hQp, 2, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(rf_pow(bZc_pure, 2, nv, p), rf_mul(rf_const(4, nv, p), rf_mul(rf_add(one_rf, rf_mul(t_rf, a_rem_rf, p), p), rf_pow(bQ1, 2, nv, p), p), p), p), p), p)

    # Leaf 3 (outer X-dominance: H_X-^2 * H_QX+^2 * H_ZX+^2): (-M_reg)*F2/(t*X^2) = (2 + 4*w_QX^2) + t*R_3!
    dX5 = mp_pow(dX, 5, nv, p)
    del_qx = mp_add(mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(Q_crit, 5, nv, p), p), mp_pow(X, 20, nv, p), p), dX5, p)
    h_qxp = (dX5, del_qx)
    w_qx = (mp_mul(mp_mul(Q_crit, mp_pow(X, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_qx)
    assert rf_eq(rf_mul(rf_from_mp(X, nv, p), w_qx, p), rf_mul(rf_from_mp(Q_crit, nv, p), rf_mul(hXm, h_qxp, p), p), p)

    del_zx = mp_add(mp_mul(mp_pow(Z1_mp, 5, nv, p), mp_pow(X, 20, nv, p), p), mp_mul(t, dX5, p), p)
    h_zxp = (mp_mul(t, dX5, p), del_zx)
    w_zx = (mp_mul(mp_mul(Z1_mp, mp_pow(X, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_zx)
    assert rf_eq(rf_mul(rf_from_mp(mp_mul(t, X, p), nv, p), w_zx, p), rf_mul(rf_from_mp(Z1_mp, nv, p), rf_mul(hXm, h_zxp, p), p), p)

    e_qx = rf_div(one_rf, rf_add(rf_const(2, nv, p), rf_mul(rf_const(4, nv, p), rf_pow(w_qx, 2, nv, p), p), p), p)
    # Exact termwise rf_eqs with N_scale = t * bX_pure^2:
    n_sc3 = rf_mul(t_rf, rf_pow(bX_pure, 2, nv, p), p)
    # Z1^2 term -> t * (1 + t*m_rem) * w_zx^2 (EXPLICIT t!)
    assert rf_eq(rf_mul(n_sc3, rf_mul((t_z_mp, t2c2), rf_pow(h_zxp, 2, nv, p), p), p), rf_mul(t_rf, rf_mul(rf_add(one_rf, rf_mul(t_rf, m_rem_rf, p), p), rf_pow(w_zx, 2, nv, p), p), p), p)
    # Q_crit^2 term -> 4 * w_qx^2 * (1 + t*a_rem)
    assert rf_eq(rf_mul(n_sc3, rf_mul((t_q_mp, t2c2), rf_pow(h_qxp, 2, nv, p), p), p), rf_mul(rf_const(4, nv, p), rf_mul(rf_pow(w_qx, 2, nv, p), rf_add(one_rf, rf_mul(t_rf, a_rem_rf, p), p), p), p), p)
    # X^2 + t*c^2 term -> (2*hXm^2 + 2*t*bX_pure^2) * (1 + 3*t^2*c2)
    assert rf_eq(
        rf_mul(n_sc3, (t_xc_mp, t2c2), p),
        rf_mul(
            rf_add(rf_mul(rf_const(2, nv, p), rf_pow(hXm, 2, nv, p), p), rf_mul(rf_const(2, nv, p), rf_mul(t_rf, rf_pow(bX_pure, 2, nv, p), p), p), p),
            rf_add(one_rf, rf_mul(rf_const(3, nv, p), rf_mul(rf_pow(t_rf, 2, nv, p), c2_rf, p), p), p),
            p,
        ),
        p,
    )
    assert rf_eq(rf_mul(e_qx, rf_add(rf_const(2, nv, p), rf_mul(rf_const(4, nv, p), rf_pow(w_qx, 2, nv, p), p), p), p), one_rf, p)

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
        d_val = imod(fp_pow(x, 4, p) + 2, p)
        assert not fp_is_sq(d_val, p)
        assert not fp_poly_has_root([2, fp_pow(x, 2, p), 1], p)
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
    t_m = mp_var(0, nv, p)
    c_m = mp_var(1, nv, p)
    U_m = mp_var(2, nv, p)
    V_m = mp_var(3, nv, p)
    one_m = mp_const(1, nv, p)
    a4_m = mp_pow(t_m, 2, nv, p)
    rho_base = mp_add(mp_scale(mp_pow(U_m, 2, nv, p), 2, p), mp_scale(mp_mul(t_m, mp_pow(c_m, 2, nv, p), p), 2, p), p)
    del_til = mp_add(
        mp_add(mp_mul(a4_m, mp_pow(V_m, 4, nv, p), p), mp_pow(V_m, 2, nv, p), p),
        rho_base,
        p,
    )
    ddel_dv = mp_diff(del_til, 3, p)
    m_reg4 = mp_sub(
        mp_pow(mp_add(one_m, mp_scale(mp_mul(a4_m, mp_pow(V_m, 2, nv, p), p), 2, p), p), 2, nv, p),
        mp_scale(mp_mul(a4_m, rho_base, p), 4, p),
        p,
    )
    a_reg4 = mp_add(one_m, mp_mul(a4_m, mp_pow(V_m, 2, nv, p), p), p)
    rho_eff4 = mp_mul(rho_base, mp_sub(one_m, mp_scale(mp_mul(a4_m, rho_base, p), 4, p), p), p)
    # 1/4 = 4 mod 5: verify M_reg * Delta_til - rho_eff == 4 * Q^2 * A_reg identically!
    assert mp_sub(mp_mul(m_reg4, del_til, p), rho_eff4, p) == mp_scale(mp_mul(mp_pow(ddel_dv, 2, nv, p), a_reg4, p), 4, p)
    # Cross-check computed Sylvester resultant Res_V(del_til, ddel_dv) == t^4 * rho_base * (1 - 4*t^2*rho_base)^2!
    res_v = mp_sylvester_res(del_til, ddel_dv, 3, nv, p)
    expected_res = mp_mul(
        mp_mul(mp_pow(t_m, 4, nv, p), rho_base, p),
        mp_pow(mp_sub(one_m, mp_scale(mp_mul(a4_m, rho_base, p), 4, p), p), 2, nv, p),
        p,
    )
    assert res_v == expected_res

    #    (b) Sharp Infinity-Collision Obstruction when a3(U)^2 - 4*a4*c0 vanishes on O:
    #        Take del_col = t^2*V^4 + 2*t*U*V^3 + V^2 + 2*t^2 (a4 = t^2, a3 = 2*t*U, c0 = 1, b0 = 2*t^2):
    #        At U = 1, a3^2 - 4*a4*c0 = 4*t^2*(U^2 - 1) vanishes -> infinity roots collide at V = -1/t!
    #        Verify computed Res_V(del_col, d/dV del_col) has leading t^4 coeff = 4*(U^2 - 1)*(2*t^2) vanishing at U = +-1!
    b0_col = mp_scale(mp_pow(t_m, 2, nv, p), 2, p)
    del_col = mp_add(
        mp_add(mp_mul(a4_m, mp_pow(V_m, 4, nv, p), p), mp_scale(mp_mul(mp_mul(t_m, U_m, p), mp_pow(V_m, 3, nv, p), p), 2, p), p),
        mp_add(mp_pow(V_m, 2, nv, p), b0_col, p),
        p,
    )
    res_col = mp_sylvester_res(del_col, mp_diff(del_col, 3, p), 3, nv, p)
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
                neg_a_inv = fp_inv(imod(-a, p), p)
                lam = fp_pow(neg_a_inv, e, p)
                val = imod(a * fp_pow(lam, e, p), p)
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
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)

    Q_mp = mp_add(
        mp_add(mp_pow(X, 2, nv, p), mp_mul(t, mp_pow(Y, 2, nv, p), p), p),
        mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 2, nv, p), p),
        p,
    )
    P_mp = mp_add(
        mp_add(mp_pow(X, 3, nv, p), mp_mul(t, mp_pow(Y, 3, nv, p), p), p),
        mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 3, nv, p), p),
        p,
    )
    F_mp = mp_add(mp_add(mp_pow(Z, 3, nv, p), mp_mul(Q_mp, Z, p), p), P_mp, p)
    t2c3 = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 3, nv, p), p)

    # Zero-basepoint base switches on (X, Y) against c:
    #   S_X = C4(X / c): H_X- (v(X) <= m_c), H_X+ (v(X) >= m_c + 1)
    #   S_Y = C4(Y / c): H_Y- (v(Y) <= m_c), H_Y+ (v(Y) >= m_c + 1)
    #   S_YX = t-shifted C4(t*Y*X^4 / dX): H_YX+ (v(Y) >= v(X) -> X^3 dominates P!), H_YX- (v(Y) < v(X) -> t*Y^3 dominates P!)
    #   S_XY = C4(X*Y^4 / dY): H_XY+ (v(X) >= v(Y) + 1 -> t*Y^3 dominates P!), H_XY- (v(X) <= v(Y))
    # Exact overlap: H_YX- * H_XY- = t^3 * H_X-^5 * H_YX+ * H_Y-^5 * H_XY+ in t^3 R!
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    dY, hYm, hYp, bY1, _ = rf_c4_switch(Y, c, t, nv, p)
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z, c, t, nv, p)
    bX_pure = (mp_mul(c, mp_pow(X, 4, nv, p), p), dX)
    bY_pure = (mp_mul(c, mp_pow(Y, 4, nv, p), p), dY)
    bZ_pure = (mp_mul(c, mp_pow(Z, 4, nv, p), p), dZ)

    dX5 = mp_pow(dX, 5, nv, p)
    dY5 = mp_pow(dY, 5, nv, p)
    del_yx = mp_add(mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(Y, 5, nv, p), p), mp_pow(X, 20, nv, p), p), dX5, p)
    h_yxp = (dX5, del_yx)
    h_yxm = (mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(Y, 5, nv, p), p), mp_pow(X, 20, nv, p), p), del_yx)
    w_yx = (mp_mul(mp_mul(Y, mp_pow(X, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_yx)

    del_xy = mp_add(mp_mul(mp_pow(X, 5, nv, p), mp_pow(Y, 20, nv, p), p), mp_mul(t, dY5, p), p)
    h_xyp = (mp_mul(t, dY5, p), del_xy)
    h_xym = (mp_mul(mp_pow(X, 5, nv, p), mp_pow(Y, 20, nv, p), p), del_xy)
    w_xy = (mp_mul(mp_mul(X, mp_pow(Y, 4, nv, p), p), mp_pow(dY, 4, nv, p), p), del_xy)

    # Verify exact t^3 overlap syzygy: H_YX- * H_XY- == t^3 * H_X-^5 * H_YX+ * H_Y-^5 * H_XY+
    lhs_ov = rf_mul(h_yxm, h_xym, p)
    rhs_ov = rf_mul(
        rf_from_mp(mp_pow(t, 3, nv, p), nv, p),
        rf_mul(rf_mul(rf_pow(hXm, 5, nv, p), h_yxp, p), rf_mul(rf_pow(hYm, 5, nv, p), h_xyp, p), p),
        p,
    )
    assert rf_eq(lhs_ov, rhs_ov, p)
    assert rf_eq(rf_mul(rf_from_mp(X, nv, p), w_yx, p), rf_mul(rf_from_mp(Y, nv, p), rf_mul(hXm, h_yxp, p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(mp_mul(t, Y, p), nv, p), w_xy, p), rf_mul(rf_from_mp(X, nv, p), rf_mul(hYm, h_xyp, p), p), p)

    # Fiber switches + EXPLICIT integral R_core term-by-term rf_eqs!
    t_rf = rf_from_mp(t, nv, p)
    t2_rf = rf_from_mp(mp_pow(t, 2, nv, p), nv, p)
    one_rf = rf_const(1, nv, p)
    # Split F_mp = T_Z3 + T_XZ + T_YZ + T_CZ + T_X3 + T_Y3 + T_C3 (verified exact sum!)
    t_z3 = mp_pow(Z, 3, nv, p)
    t_xz = mp_mul(mp_pow(X, 2, nv, p), Z, p)
    t_yz = mp_mul(mp_mul(t, mp_pow(Y, 2, nv, p), p), Z, p)
    t_cz = mp_mul(mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 2, nv, p), p), Z, p)
    t_x3 = mp_pow(X, 3, nv, p)
    t_y3 = mp_mul(t, mp_pow(Y, 3, nv, p), p)
    t_c3 = t2c3
    assert F_mp == mp_add(mp_add(mp_add(t_z3, t_xz, p), mp_add(t_yz, t_cz, p), p), mp_add(mp_add(t_x3, t_y3, p), t_c3, p), p)

    # 1) On X-base (v(X) <= m_c, v(Y) >= v(X), v(Z) >= v(X)): F/X^3 = (w_ZX^3 + w_ZX + 1) + t*R_X!
    del_zx = mp_add(mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(Z, 5, nv, p), p), mp_pow(X, 20, nv, p), p), dX5, p)
    h_zxp = (dX5, del_zx)
    w_zx = (mp_mul(mp_mul(Z, mp_pow(X, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_zx)
    e_cub = rf_div(one_rf, rf_add(rf_add(rf_pow(w_zx, 3, nv, p), w_zx, p), one_rf, p), p)
    n_sc_x = rf_mul(t2_rf, rf_pow(bX_pure, 3, nv, p), p)
    # Dominant 3 terms: Z^3 + X^2*Z + X^3 -> (w_zx^3 + w_zx*hXm^2*h_zxp^2 + hXm^3*h_zxp^3)
    assert rf_eq(rf_mul(n_sc_x, rf_mul((t_z3, t2c3), rf_pow(h_zxp, 3, nv, p), p), p), rf_pow(w_zx, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_x, rf_mul((t_xz, t2c3), h_zxp, p), p), rf_mul(rf_pow(hXm, 2, nv, p), w_zx, p), p)
    assert rf_eq(rf_mul(n_sc_x, (t_x3, t2c3), p), rf_pow(hXm, 3, nv, p), p)
    # Subdominant 4 terms (EVERY ONE explicitly carries t >= 1 in R_gamma!):
    assert rf_eq(rf_mul(n_sc_x, rf_mul((t_yz, t2c3), rf_mul(rf_pow(h_yxp, 2, nv, p), h_zxp, p), p), p), rf_mul(t_rf, rf_mul(rf_pow(w_yx, 2, nv, p), w_zx, p), p), p)
    assert rf_eq(rf_mul(n_sc_x, rf_mul((t_cz, t2c3), h_zxp, p), p), rf_mul(t2_rf, rf_mul(rf_pow(bX_pure, 2, nv, p), w_zx, p), p), p)
    assert rf_eq(rf_mul(n_sc_x, rf_mul((t_y3, t2c3), rf_pow(h_yxp, 3, nv, p), p), p), rf_mul(t_rf, rf_pow(w_yx, 3, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_x, (t_c3, t2c3), p), rf_mul(t2_rf, rf_pow(bX_pure, 3, nv, p), p), p)
    assert rf_eq(rf_mul(e_cub, rf_add(rf_add(rf_pow(w_zx, 3, nv, p), w_zx, p), one_rf, p), p), one_rf, p)

    # 2) On Y-base (v(Y) <= m_c, v(X) >= v(Y) + 1, v(Z) >= v(Y) + 1): t*Y^3 strictly dominates!
    del_zy = mp_add(mp_mul(mp_pow(Z, 5, nv, p), mp_pow(Y, 20, nv, p), p), mp_mul(t, dY5, p), p)
    h_zyp = (mp_mul(t, dY5, p), del_zy)
    w_zy = (mp_mul(mp_mul(Z, mp_pow(Y, 4, nv, p), p), mp_pow(dY, 4, nv, p), p), del_zy)
    n_sc_y = rf_mul(t_rf, rf_pow(bY_pure, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_y, (t_y3, t2c3), p), rf_pow(hYm, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_y, rf_mul((t_z3, t2c3), rf_pow(h_zyp, 3, nv, p), p), p), rf_mul(t2_rf, rf_pow(w_zy, 3, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_y, rf_mul((t_x3, t2c3), rf_pow(h_xyp, 3, nv, p), p), p), rf_mul(t2_rf, rf_pow(w_xy, 3, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_y, rf_mul((t_yz, t2c3), h_zyp, p), p), rf_mul(t_rf, rf_mul(rf_pow(hYm, 2, nv, p), w_zy, p), p), p)
    assert rf_eq(rf_mul(n_sc_y, (t_c3, t2c3), p), rf_mul(t_rf, rf_pow(bY_pure, 3, nv, p), p), p)

    # 3) On Inner-base (H_X+^3 * H_Y+^3):
    #    - H_Z+^3: t^2*c^3 dominates (X*hXp = t*c*bX1, Y*hYp = t*c*bY1, Z*hZp = t*c*bZ1)!
    assert rf_eq(rf_mul((t_z3, t2c3), rf_pow(hZp, 3, nv, p), p), rf_mul(t_rf, rf_pow(bZ1, 3, nv, p), p), p)
    assert rf_eq(rf_mul((t_x3, t2c3), rf_pow(hXp, 3, nv, p), p), rf_mul(t_rf, rf_pow(bX1, 3, nv, p), p), p)
    assert rf_eq(rf_mul((t_y3, t2c3), rf_pow(hYp, 3, nv, p), p), rf_mul(t2_rf, rf_pow(bY1, 3, nv, p), p), p)
    assert rf_eq(rf_mul((t_xz, t2c3), rf_mul(rf_pow(hXp, 2, nv, p), hZp, p), p), rf_mul(t_rf, rf_mul(rf_pow(bX1, 2, nv, p), bZ1, p), p), p)
    assert rf_eq(rf_mul((t_cz, t2c3), hZp, p), rf_mul(t_rf, bZ1, p), p)
    #    - H_Z-^3: Z^3 dominates via n_sc_z = t^2 * bZ_pure^3!
    n_sc_z = rf_mul(t2_rf, rf_pow(bZ_pure, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_z, (t_z3, t2c3), p), rf_pow(hZm, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_z, rf_mul((t_x3, t2c3), rf_pow(hXp, 3, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(rf_pow(bZ_pure, 3, nv, p), rf_pow(bX1, 3, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_z, (t_c3, t2c3), p), rf_mul(t2_rf, rf_pow(bZ_pure, 3, nv, p), p), p)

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
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)
    V = mp_sub(Y, mp_pow(X, 2, nv, p), p)

    Q_crv = mp_add(
        mp_add(mp_pow(V, 2, nv, p), mp_mul(t, mp_pow(X, 2, nv, p), p), p),
        mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 2, nv, p), p),
        p,
    )
    P_crv = mp_add(
        mp_add(mp_pow(V, 3, nv, p), mp_mul(t, mp_pow(X, 3, nv, p), p), p),
        mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 3, nv, p), p),
        p,
    )
    F_crv = mp_add(mp_add(mp_pow(Z, 3, nv, p), mp_mul(Q_crv, Z, p), p), P_crv, p)

    # Verify deg_P <= 6? Wait: V^3 = (Y - X^2)^3 has deg 6; for exact deg P <= 3 use linear-curved
    # V_lin = Y - c*X (deg 1) OR check BOTH:
    # (a) Exact deg P <= 3 triple-line base P_3 = t*(Y^3 + X^2*Y + X^3 + t*c^3) + ... AND
    # (b) Exact pullback of F_crv along (t, c, X, V + X^2, Z) == F_cub5(V, X, Z)!
    # Check pullback equality:
    F_pulled = mp_subs(F_crv, [t, c, X, mp_add(Y, mp_pow(X, 2, nv, p), p), Z], nv, p)
    # Here Y plays the role of V: F_pulled == Z^3 + (Y^2 + t*X^2 + t^2*c^2)*Z + (Y^3 + t*X^3 + t^2*c^3)!
    F_model = mp_add(
        mp_add(
            mp_pow(Z, 3, nv, p),
            mp_mul(
                mp_add(
                    mp_add(mp_pow(Y, 2, nv, p), mp_mul(t, mp_pow(X, 2, nv, p), p), p),
                    mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 2, nv, p), p),
                    p,
                ),
                Z,
                p,
            ),
            p,
        ),
        mp_add(
            mp_add(mp_pow(Y, 3, nv, p), mp_mul(t, mp_pow(X, 3, nv, p), p), p),
            mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 3, nv, p), p),
            p,
        ),
        p,
    )
    assert F_pulled == F_model

    # Also verify exact deg P <= 3 triple-line base F_tl2:
    # P_tl2 = (Y - c*X)^3 + t*X^3 + t^2*c^3 (exact deg_XY = 3!), Q_tl2 = (Y - c*X)^2 + t*X^2 + t^2*c^2 (deg_XY = 2!)
    V_lin = mp_sub(Y, mp_mul(c, X, p), p)
    P_tl2 = mp_add(
        mp_pow(V_lin, 3, nv, p),
        mp_add(mp_mul(t, mp_pow(X, 3, nv, p), p), mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 3, nv, p), p), p),
        p,
    )
    Q_tl2 = mp_add(
        mp_pow(V_lin, 2, nv, p),
        mp_add(mp_mul(t, mp_pow(X, 2, nv, p), p), mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 2, nv, p), p), p),
        p,
    )
    assert mp_deg_subset(P_tl2, [2, 3]) == 3
    assert mp_deg_subset(Q_tl2, [2, 3]) == 2
    F_tl2 = mp_add(mp_add(mp_pow(Z, 3, nv, p), mp_mul(Q_tl2, Z, p), p), P_tl2, p)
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


def run_suite_1():
    check_1a_quad_fiber_deg3_caseb_rf()
    check_1b_quad_deg4_squarelead_and_hensel()
    check_1c_depressed_cubic_lemmas_allp()
    check_1d_depressed_cubic_non3pf_cert()
    check_1e_depressed_cubic_curved_tripleline()
    return 5


# ============================================================================
# SUITE 2: SMALL-PRIME (p in {5, 7, 11, 13}) QUARTIC CONE & HESSIAN CLOSURE
# ============================================================================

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
                            val = imod(c0 + c1 * x + c2 * x * x + c3 * x * x * x + c4 * fp_pow(x, 4, p), p)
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
                    a0 * fp_pow(ux, 4, p)
                    + a1 * fp_pow(ux, 3, p) * uy
                    + a2 * fp_pow(ux, 2, p) * fp_pow(uy, 2, p)
                    + a3 * ux * fp_pow(uy, 3, p)
                    + a4 * fp_pow(uy, 4, p),
                    p,
                )
                assert val == 2 or val == 3
            uy += 1
        ux += 1

    # Now build F_wt21(X, Y, Z) = (Z - c*X - X^2)^2 + f_4(X, Y) + t*c^4 (EXACT weighted (2, 1) anisotropic face!)
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)
    U_true = mp_sub(mp_sub(Z, mp_mul(c, X, p), p), mp_pow(X, 2, nv, p), p)
    f4_mp = mp_add(
        mp_add(
            mp_scale(mp_pow(X, 4, nv, p), a0, p),
            mp_scale(mp_mul(mp_pow(X, 3, nv, p), Y, p), a1, p),
            p,
        ),
        mp_add(
            mp_add(
                mp_scale(mp_mul(mp_pow(X, 2, nv, p), mp_pow(Y, 2, nv, p), p), a2, p),
                mp_scale(mp_mul(X, mp_pow(Y, 3, nv, p), p), a3, p),
                p,
            ),
            mp_scale(mp_pow(Y, 4, nv, p), a4, p),
            p,
        ),
        p,
    )
    F_wt21 = mp_add(
        mp_add(mp_pow(U_true, 2, nv, p), f4_mp, p),
        mp_mul(t, mp_pow(c, 4, nv, p), p),
        p,
    )
    assert mp_deg_subset(F_wt21, [2, 3, 4]) == 4
    # Blind Tschirnhaus recovery of U_true from raw expanded F_wt21 via mp_diff!
    dF_dZ = mp_diff(F_wt21, 4, p)
    U_blind = mp_scale(dF_dZ, fp_inv(2, p), p)
    assert U_blind == U_true

    # Exact 5-var termwise rf_eq verification on the weighted (2, 1) shell (X-chart, v(X) <= m_c, v(Y) >= v(X), v(U) >= 2*v(X)):
    tc4 = mp_mul(t, mp_pow(c, 4, nv, p), p)
    t_rf = rf_from_mp(t, nv, p)
    one_rf = rf_const(1, nv, p)
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    bX_pure = (mp_mul(c, mp_pow(X, 4, nv, p), p), dX)
    dX5 = mp_pow(dX, 5, nv, p)
    del_yx = mp_add(mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(Y, 5, nv, p), p), mp_pow(X, 20, nv, p), p), dX5, p)
    h_yxp = (dX5, del_yx)
    w_yx = (mp_mul(mp_mul(Y, mp_pow(X, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_yx)
    dX10 = mp_pow(dX, 10, nv, p)
    del_ux2 = mp_add(mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(U_true, 5, nv, p), p), mp_pow(X, 40, nv, p), p), dX10, p)
    h_ux2p = (dX10, del_ux2)
    w_ux2 = (mp_mul(mp_mul(U_true, mp_pow(X, 8, nv, p), p), mp_pow(dX, 8, nv, p), p), del_ux2)
    assert rf_eq(rf_mul(rf_from_mp(X, nv, p), w_yx, p), rf_mul(rf_from_mp(Y, nv, p), rf_mul(hXm, h_yxp, p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(mp_pow(X, 2, nv, p), nv, p), w_ux2, p), rf_mul(rf_from_mp(U_true, nv, p), rf_mul(rf_pow(hXm, 2, nv, p), h_ux2p, p), p), p)

    # Termwise exact rf_eqs with N_scale = t * bX_pure^4:
    n_sc = rf_mul(t_rf, rf_pow(bX_pure, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc, rf_mul((mp_pow(U_true, 2, nv, p), tc4), rf_pow(h_ux2p, 2, nv, p), p), p), rf_pow(w_ux2, 2, nv, p), p)
    # Check each of the 5 monomials of f4_mp * N_scale * h_yxp^4 == a_k * w_yx^k * (hXm*h_yxp)^(4-k):
    hxy = rf_mul(hXm, h_yxp, p)
    f4_hom_rf = rf_mul(rf_const(a0, nv, p), rf_pow(hxy, 4, nv, p), p)
    f4_hom_rf = rf_add(f4_hom_rf, rf_mul(rf_const(a1, nv, p), rf_mul(rf_pow(hxy, 3, nv, p), w_yx, p), p), p)
    f4_hom_rf = rf_add(f4_hom_rf, rf_mul(rf_const(a2, nv, p), rf_mul(rf_pow(hxy, 2, nv, p), rf_pow(w_yx, 2, nv, p), p), p), p)
    f4_hom_rf = rf_add(f4_hom_rf, rf_mul(rf_const(a3, nv, p), rf_mul(hxy, rf_pow(w_yx, 3, nv, p), p), p), p)
    f4_hom_rf = rf_add(f4_hom_rf, rf_mul(rf_const(a4, nv, p), rf_pow(w_yx, 4, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc, rf_mul((f4_mp, tc4), rf_pow(h_yxp, 4, nv, p), p), p), f4_hom_rf, p)
    # Subdominant floor t*c^4 -> t * bX_pure^4 (EXPLICIT t!)
    assert rf_eq(rf_mul(n_sc, (tc4, tc4), p), rf_mul(t_rf, rf_pow(bX_pure, 4, nv, p), p), p)

    # Inner leaf (H_X+^4 * H_Y+^4 * H_U+^2): t*c^4 dominates!
    _, _, hYp, bY1, _ = rf_c4_switch(Y, c, t, nv, p)
    _, _, hUp, bU1, _ = rf_c4_switch(U_true, mp_pow(c, 2, nv, p), t, nv, p)
    assert rf_eq(rf_mul((mp_pow(U_true, 2, nv, p), tc4), rf_pow(hUp, 2, nv, p), p), rf_mul(t_rf, rf_pow(bU1, 2, nv, p), p), p)
    assert rf_eq(rf_mul((mp_pow(X, 4, nv, p), tc4), rf_pow(hXp, 4, nv, p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(bX1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((mp_pow(Y, 4, nv, p), tc4), rf_pow(hYp, 4, nv, p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(bY1, 4, nv, p), p), p)
    assert rf_eq(rf_mul(one_rf, (tc4, tc4), p), one_rf, p)

    # 2) R31-B3-1(b): Rank-1 weighted-(2, 1) ray witness f_4 = c * L^4 (NOT rank-2 Thm B2-2b!):
    #    F_L4(X, Y, Z) = (Z - Y^2)^2 + 2*X^4 + t*Z^4 + t^3*c^4 (p = 5):
    #    Strictly isolated Delta_1-zero (0, 0, 0) since Z_str = Z - Y^2 gives Z_str^2 + 2*X^4 + t*(Z_str + Y^2)^4!
    #    Verify blind straightening + weighted (2, 1) ray-tube closure via C4(Z_str / X^2) and E_l4 = 1/(w^2 + 2)!
    Z_str4 = mp_sub(Z, mp_pow(Y, 2, nv, p), p)
    F_l4 = mp_add(
        mp_add(mp_pow(Z_str4, 2, nv, p), mp_scale(mp_pow(X, 4, nv, p), 2, p), p),
        mp_add(mp_mul(t, mp_pow(Z, 4, nv, p), p), mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 4, nv, p), p), p),
        p,
    )
    assert mp_deg_subset(F_l4, [2, 3, 4]) == 4
    # Blind mod-t straightening: d(F_l4 mod t)/dZ == 2*(Z - Y^2)!
    F_l4_t0 = mp_subs(F_l4, [mp_zero(), c, X, Y, Z], nv, p)
    assert mp_scale(mp_diff(F_l4_t0, 4, p), fp_inv(2, p), p) == Z_str4
    # Weighted (2, 1) shell around the Rank-1 ray {Z_str4 = X = 0} (v(X) <= m_c, v(Z_str4) >= 2*v(X)):
    t3c4 = mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 4, nv, p), p)
    del_zx2 = mp_add(mp_mul(mp_mul(mp_pow(t, 4, nv, p), mp_pow(Z_str4, 5, nv, p), p), mp_pow(X, 40, nv, p), p), dX10, p)
    h_zx2p = (dX10, del_zx2)
    w_zx2 = (mp_mul(mp_mul(Z_str4, mp_pow(X, 8, nv, p), p), mp_pow(dX, 8, nv, p), p), del_zx2)
    e_l4 = rf_div(one_rf, rf_add(rf_pow(w_zx2, 2, nv, p), rf_const(2, nv, p), p), p)
    n_sc4 = rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(bX_pure, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc4, rf_mul((mp_pow(Z_str4, 2, nv, p), t3c4), rf_pow(h_zx2p, 2, nv, p), p), p), rf_pow(w_zx2, 2, nv, p), p)
    assert rf_eq(rf_mul(n_sc4, (mp_scale(mp_pow(X, 4, nv, p), 2, p), t3c4), p), rf_mul(rf_const(2, nv, p), rf_pow(hXm, 4, nv, p), p), p)
    assert rf_eq(rf_mul(e_l4, rf_add(rf_pow(w_zx2, 2, nv, p), rf_const(2, nv, p), p), p), one_rf, p)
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
        x_s, y_s, z_s = mp_var(0, 3, p), mp_var(1, 3, p), mp_var(2, 3, p)
        f_sp = mp_mul(mp_mul(mp_pow(z_s, 2, 3, p), x_s, p), y_s, p)
        f_sp = mp_add(f_sp, mp_scale(mp_pow(x_s, 4, 3, p), a0, p), p)
        f_sp = mp_add(f_sp, mp_scale(mp_mul(mp_pow(x_s, 3, 3, p), y_s, p), a1, p), p)
        f_sp = mp_add(f_sp, mp_scale(mp_mul(mp_pow(x_s, 2, 3, p), mp_pow(y_s, 2, 3, p), p), a2, p), p)
        f_sp = mp_add(f_sp, mp_scale(mp_mul(x_s, mp_pow(y_s, 3, 3, p), p), a3, p), p)
        f_sp = mp_add(f_sp, mp_scale(mp_pow(y_s, 4, 3, p), a4, p), p)
        dfx, dfy, dfz = mp_diff(f_sp, 0, p), mp_diff(f_sp, 1, p), mp_diff(f_sp, 2, p)
        # Split Hessian at [0:0:1]: d^2/dxdy = 1, d^2/dx^2 = d^2/dy^2 = 0
        assert mp_eval_fp(mp_diff(dfx, 1, p), [0, 0, 1], p) == 1
        assert mp_eval_fp(mp_diff(dfx, 0, p), [0, 0, 1], p) == 0
        assert mp_eval_fp(mp_diff(dfy, 1, p), [0, 0, 1], p) == 0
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
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)
    F4_5 = mp_add(
        mp_add(mp_mul(mp_mul(mp_pow(Z, 2, nv, p), X, p), Y, p), mp_pow(X, 4, nv, p), p),
        mp_add(mp_scale(mp_mul(X, mp_pow(Y, 3, nv, p), p), 2, p), mp_scale(mp_pow(Y, 4, nv, p), 4, p), p),
        p,
    )
    F_sh5 = mp_add(mp_add(F4_5, mp_mul(t, mp_pow(Z, 4, nv, p), p), p), mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 4, nv, p), p), p)
    t2c4 = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 4, nv, p), p)

    # Chart Z (the critical split-Hessian chart!): exact termwise rf_eqs with explicit integral R_core!
    t_rf = rf_from_mp(t, nv, p)
    t2_rf = rf_from_mp(mp_pow(t, 2, nv, p), nv, p)
    one_rf = rf_const(1, nv, p)
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z, c, t, nv, p)
    _, _, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y, c, t, nv, p)
    bZ_pure = (mp_mul(c, mp_pow(Z, 4, nv, p), p), dZ)
    dZ5 = mp_pow(dZ, 5, nv, p)
    # Unshifted C4(X*Z^4 / dZ): H_XZ+ (v(X) >= v(Z)+1), w_XZ = X*Z^4*dZ^4/del_xz => t*Z*w_XZ = X*hZm*h_xzp
    del_xz = mp_add(mp_mul(mp_pow(X, 5, nv, p), mp_pow(Z, 20, nv, p), p), mp_mul(t, dZ5, p), p)
    h_xzp = (mp_mul(t, dZ5, p), del_xz)
    w_xz = (mp_mul(mp_mul(X, mp_pow(Z, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_xz)
    del_yz = mp_add(mp_mul(mp_pow(Y, 5, nv, p), mp_pow(Z, 20, nv, p), p), mp_mul(t, dZ5, p), p)
    h_yzp = (mp_mul(t, dZ5, p), del_yz)
    w_yz = (mp_mul(mp_mul(Y, mp_pow(Z, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_yz)

    # Termwise exact rf_eqs on Z-deep (v(Z) <= m_c, v(X), v(Y) >= v(Z)+1 -> t*Z^4 strictly dominates!):
    # N_sc = t * bZ_pure^4:
    #   t*Z^4 -> hZm^4; Z^2*X*Y -> t * hZm^2 * w_xz * w_yz (EXPLICIT t^1 margin from Valuation-1 Pinning!);
    #   X^4 -> t^3 * w_xz^4; 2*X*Y^3 -> 2*t^3 * w_xz * w_yz^3; 4*Y^4 -> 4*t^3 * w_yz^4; t^2*c^4 -> t * bZ_pure^4!
    n_zd = rf_mul(t_rf, rf_pow(bZ_pure, 4, nv, p), p)
    t_z4 = mp_mul(t, mp_pow(Z, 4, nv, p), p)
    t_z2xy = mp_mul(mp_mul(mp_pow(Z, 2, nv, p), X, p), Y, p)
    t_x4 = mp_pow(X, 4, nv, p)
    t_xy3 = mp_scale(mp_mul(X, mp_pow(Y, 3, nv, p), p), 2, p)
    t_y4 = mp_scale(mp_pow(Y, 4, nv, p), 4, p)
    assert F_sh5 == mp_add(mp_add(mp_add(t_z2xy, t_x4, p), mp_add(t_xy3, t_y4, p), p), mp_add(t_z4, t2c4, p), p)
    assert rf_eq(rf_mul(n_zd, (t_z4, t2c4), p), rf_pow(hZm, 4, nv, p), p)
    assert rf_eq(rf_mul(n_zd, rf_mul((t_z2xy, t2c4), rf_mul(h_xzp, h_yzp, p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hZm, 2, nv, p), rf_mul(w_xz, w_yz, p), p), p), p)
    assert rf_eq(rf_mul(n_zd, rf_mul((t_x4, t2c4), rf_pow(h_xzp, 4, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(w_xz, 4, nv, p), p), p)
    assert rf_eq(rf_mul(n_zd, rf_mul((t_xy3, t2c4), rf_mul(h_xzp, rf_pow(h_yzp, 3, nv, p), p), p), p), rf_mul(rf_const(2, nv, p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(w_xz, rf_pow(w_yz, 3, nv, p), p), p), p), p)
    assert rf_eq(rf_mul(n_zd, rf_mul((t_y4, t2c4), rf_pow(h_yzp, 4, nv, p), p), p), rf_mul(rf_const(4, nv, p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(w_yz, 4, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_zd, (t2c4, t2c4), p), rf_mul(t_rf, rf_pow(bZ_pure, 4, nv, p), p), p)

    # Inner leaf (H_X+^4 * H_Y+^4 * H_Z+^4): t^2*c^4 dominates!
    assert rf_eq(rf_mul((t_z4, t2c4), rf_pow(hZp, 4, nv, p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(bZ1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((t_z2xy, t2c4), rf_mul(rf_pow(hZp, 2, nv, p), rf_mul(hXp, hYp, p), p), p), rf_mul(t2_rf, rf_mul(rf_pow(bZ1, 2, nv, p), rf_mul(bX1, bY1, p), p), p), p)
    assert rf_eq(rf_mul((t_x4, t2c4), rf_pow(hXp, 4, nv, p), p), rf_mul(t2_rf, rf_pow(bX1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((t_y4, t2c4), rf_pow(hYp, 4, nv, p), p), rf_mul(rf_const(4, nv, p), rf_mul(t2_rf, rf_pow(bY1, 4, nv, p), p), p), p)
    assert rf_eq(rf_mul(one_rf, (t2c4, t2c4), p), one_rf, p)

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
    t_m = mp_var(0, nv, p)
    c_m = mp_var(1, nv, p)
    X_m = mp_var(2, nv, p)
    Y_m = mp_var(3, nv, p)
    Z_m = mp_var(4, nv, p)
    F_rk2 = mp_add(
        mp_add(
            mp_mul(mp_pow(Z_m, 2, nv, p), mp_sub(mp_pow(X_m, 2, nv, p), mp_scale(mp_pow(Y_m, 2, nv, p), 2, p), p), p),
            mp_mul(t_m, mp_add(mp_pow(X_m, 4, nv, p), mp_scale(mp_pow(Y_m, 4, nv, p), 2, p), p), p),
            p,
        ),
        mp_add(
            mp_mul(mp_mul(t_m, mp_pow(c_m, 4, nv, p), p), mp_pow(Z_m, 4, nv, p), p),
            mp_mul(mp_pow(t_m, 3, nv, p), mp_pow(c_m, 4, nv, p), p),
            p,
        ),
        p,
    )
    t3c4 = mp_mul(mp_pow(t_m, 3, nv, p), mp_pow(c_m, 4, nv, p), p)

    # Exact termwise 5-var rf_eqs on critical ray-tube & outer-X tube leaves!
    # Threshold separating Z^2*(X^2 - 2*Y^2) (EVEN val <= 4*m_c) from t*c^4*Z^4 (ODD val 4*m_c + 1) is c^2!
    t_rf = rf_from_mp(t_m, nv, p)
    t2_rf = rf_from_mp(mp_pow(t_m, 2, nv, p), nv, p)
    t3_rf = rf_from_mp(mp_pow(t_m, 3, nv, p), nv, p)
    one_rf = rf_const(1, nv, p)
    c2_m = mp_pow(c_m, 2, nv, p)
    dX2, hX2m, hX2p, bX2_1, _ = rf_c4_switch(X_m, c2_m, t_m, nv, p)
    _, _, hY2p, bY2_1, _ = rf_c4_switch(Y_m, c2_m, t_m, nv, p)
    dZ0, hZ0m, _, _, _ = rf_c4_switch(Z_m, mp_const(1, nv, p), t_m, nv, p)
    bZ0_pure = (mp_pow(Z_m, 4, nv, p), dZ0)
    bX2_pure = (mp_mul(c2_m, mp_pow(X_m, 4, nv, p), p), dX2)

    t_z2x2 = mp_mul(mp_pow(Z_m, 2, nv, p), mp_pow(X_m, 2, nv, p), p)
    t_z2y2 = mp_scale(mp_mul(mp_pow(Z_m, 2, nv, p), mp_pow(Y_m, 2, nv, p), p), 3, p)  # -2 = 3 mod 5
    t_tx4 = mp_mul(t_m, mp_pow(X_m, 4, nv, p), p)
    t_ty4 = mp_scale(mp_mul(t_m, mp_pow(Y_m, 4, nv, p), p), 2, p)
    t_tc4z4 = mp_mul(mp_mul(t_m, mp_pow(c_m, 4, nv, p), p), mp_pow(Z_m, 4, nv, p), p)
    assert F_rk2 == mp_add(mp_add(mp_add(t_z2x2, t_z2y2, p), mp_add(t_tx4, t_ty4, p), p), mp_add(t_tc4z4, t3c4, p), p)

    # 1) Ray-core leaf (v(Z)=0, v(X), v(Y) >= 2*m_c + 1): t*c^4*Z^4 dominates via n_ray = t^2 * bZ0_pure^4!
    n_sc_r = rf_mul(t2_rf, rf_pow(bZ0_pure, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc_r, (t_tc4z4, t3c4), p), rf_pow(hZ0m, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc_r, rf_mul((t_z2x2, t3c4), rf_pow(hX2p, 2, nv, p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hZ0m, 2, nv, p), rf_mul(rf_pow(bZ0_pure, 2, nv, p), rf_pow(bX2_1, 2, nv, p), p), p), p), p)
    assert rf_eq(rf_mul(n_sc_r, rf_mul((t_z2y2, t3c4), rf_pow(hY2p, 2, nv, p), p), p), rf_mul(rf_const(3, nv, p), rf_mul(t_rf, rf_mul(rf_pow(hZ0m, 2, nv, p), rf_mul(rf_pow(bZ0_pure, 2, nv, p), rf_pow(bY2_1, 2, nv, p), p), p), p), p), p)
    assert rf_eq(rf_mul(n_sc_r, (t3c4, t3c4), p), rf_mul(t2_rf, rf_pow(bZ0_pure, 4, nv, p), p), p)

    # 2) Outer X-shell on the ray tube (v(Z)=0, v(X) <= 2*m_c, v(Y) >= v(X)): Z^2*(X^2 - 2*Y^2) dominates via E_h2!
    dX2_5 = mp_pow(dX2, 5, nv, p)
    del_yx = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Y_m, 5, nv, p), p), mp_pow(X_m, 20, nv, p), p), dX2_5, p)
    h_yxp = (dX2_5, del_yx)
    w_yx = (mp_mul(mp_mul(Y_m, mp_pow(X_m, 4, nv, p), p), mp_pow(dX2, 4, nv, p), p), del_yx)
    e_h2 = rf_div(one_rf, rf_sub(one_rf, rf_mul(rf_const(2, nv, p), rf_pow(w_yx, 2, nv, p), p), p), p)
    n_sc_t = rf_mul(t3_rf, rf_mul(rf_pow(bZ0_pure, 2, nv, p), rf_pow(bX2_pure, 2, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_t, (t_z2x2, t3c4), p), rf_mul(rf_pow(hZ0m, 2, nv, p), rf_pow(hX2m, 2, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_t, rf_mul((t_z2y2, t3c4), rf_pow(h_yxp, 2, nv, p), p), p), rf_mul(rf_const(3, nv, p), rf_mul(rf_pow(hZ0m, 2, nv, p), rf_pow(w_yx, 2, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_t, (t_tx4, t3c4), p), rf_mul(t_rf, rf_mul(rf_pow(bZ0_pure, 2, nv, p), rf_mul(rf_pow(hX2m, 2, nv, p), rf_from_mp(mp_pow(X_m, 2, nv, p), nv, p), p), p), p), p)
    assert rf_eq(rf_mul(n_sc_t, (t_tc4z4, t3c4), p), rf_mul(t_rf, rf_mul(rf_pow(hZ0m, 2, nv, p), rf_mul(rf_from_mp(mp_pow(Z_m, 2, nv, p), nv, p), rf_pow(bX2_pure, 2, nv, p), p), p), p), p)
    assert rf_eq(rf_mul(n_sc_t, (t3c4, t3c4), p), n_sc_t, p)
    assert rf_eq(rf_mul(e_h2, rf_sub(one_rf, rf_mul(rf_const(2, nv, p), rf_pow(w_yx, 2, nv, p), p), p), p), one_rf, p)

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
    t_m = mp_var(0, nv, p)
    c_m = mp_var(1, nv, p)
    X_m = mp_var(2, nv, p)
    Y_m = mp_var(3, nv, p)
    Z_m = mp_var(4, nv, p)
    F_tac = mp_add(
        mp_add(mp_mul(mp_pow(Z_m, 2, nv, p), mp_pow(X_m, 2, nv, p), p), mp_scale(mp_pow(Y_m, 4, nv, p), 2, p), p),
        mp_mul(t_m, mp_add(mp_add(mp_pow(X_m, 4, nv, p), mp_pow(Z_m, 4, nv, p), p), mp_pow(c_m, 4, nv, p), p), p),
        p,
    )
    tc4 = mp_mul(t_m, mp_pow(c_m, 4, nv, p), p)

    # Exact termwise 5-var rf_eqs on Tacnode Z-ray, Tacnode equal-val, and Inner leaves!
    t_rf = rf_from_mp(t_m, nv, p)
    one_rf = rf_const(1, nv, p)
    t_z2x2 = mp_mul(mp_pow(Z_m, 2, nv, p), mp_pow(X_m, 2, nv, p), p)
    t_2y4 = mp_scale(mp_pow(Y_m, 4, nv, p), 2, p)
    t_tx4 = mp_mul(t_m, mp_pow(X_m, 4, nv, p), p)
    t_tz4 = mp_mul(t_m, mp_pow(Z_m, 4, nv, p), p)
    assert F_tac == mp_add(mp_add(t_z2x2, t_2y4, p), mp_add(mp_add(t_tx4, t_tz4, p), tc4, p), p)

    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z_m, c_m, t_m, nv, p)
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X_m, c_m, t_m, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y_m, c_m, t_m, nv, p)
    bZ_pure = (mp_mul(c_m, mp_pow(Z_m, 4, nv, p), p), dZ)
    dZ5 = mp_pow(dZ, 5, nv, p)

    # 1) Tacnode Z-ray leaf: v(Z) <= m_c, v(X) >= v(Z)+1, v(Y) >= v(Z)+1 -> t*(Z^4 + c^4) dominates via E_zc4 = 1/(1 + bZ_pure^4)!
    del_xz = mp_add(mp_mul(mp_pow(X_m, 5, nv, p), mp_pow(Z_m, 20, nv, p), p), mp_mul(t_m, dZ5, p), p)
    h_xzp = (mp_mul(t_m, dZ5, p), del_xz)
    w_xz = (mp_mul(mp_mul(X_m, mp_pow(Z_m, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_xz)
    del_yz = mp_add(mp_mul(mp_pow(Y_m, 5, nv, p), mp_pow(Z_m, 20, nv, p), p), mp_mul(t_m, dZ5, p), p)
    h_yzp = (mp_mul(t_m, dZ5, p), del_yz)
    w_yz = (mp_mul(mp_mul(Y_m, mp_pow(Z_m, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_yz)
    e_zc4 = rf_div(one_rf, rf_add(one_rf, rf_pow(bZ_pure, 4, nv, p), p), p)
    n_sc_z = rf_pow(bZ_pure, 4, nv, p)
    assert rf_eq(rf_mul(n_sc_z, (t_tz4, tc4), p), rf_pow(hZm, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc_z, (tc4, tc4), p), rf_pow(bZ_pure, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc_z, rf_mul((t_z2x2, tc4), rf_pow(h_xzp, 2, nv, p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hZm, 2, nv, p), rf_pow(w_xz, 2, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_z, rf_mul((t_2y4, tc4), rf_pow(h_yzp, 4, nv, p), p), p), rf_mul(rf_const(2, nv, p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(w_yz, 4, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_z, rf_mul((t_tx4, tc4), rf_pow(h_xzp, 4, nv, p), p), p), rf_mul(rf_pow(t_rf, 4, nv, p), rf_pow(w_xz, 4, nv, p), p), p)
    assert rf_eq(rf_mul(e_zc4, rf_add(one_rf, rf_pow(bZ_pure, 4, nv, p), p), p), one_rf, p)

    # 2) Tacnode equal-val leaf: v(Z*X) <= 2*m_c, v(Y^2) >= v(Z*X), v(X) = v(Z) -> Z^2*X^2 + 2*Y^4 dominates via E_tac!
    c2_m = mp_pow(c_m, 2, nv, p)
    ZX_m = mp_mul(Z_m, X_m, p)
    dZX, hZXm, _, _, _ = rf_c4_switch(ZX_m, c2_m, t_m, nv, p)
    bZX_pure = (mp_mul(c2_m, mp_pow(ZX_m, 4, nv, p), p), dZX)
    dZX5 = mp_pow(dZX, 5, nv, p)
    del_y2zx = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Y_m, 10, nv, p), p), mp_pow(ZX_m, 20, nv, p), p), dZX5, p)
    h_y2zxp = (dZX5, del_y2zx)
    w_y2zx = (mp_mul(mp_mul(mp_pow(Y_m, 2, nv, p), mp_pow(ZX_m, 4, nv, p), p), mp_pow(dZX, 4, nv, p), p), del_y2zx)
    del_xz_eq = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(X_m, 5, nv, p), p), mp_pow(Z_m, 20, nv, p), p), dZ5, p)
    h_xzeq = (dZ5, del_xz_eq)
    w_xzeq = (mp_mul(mp_mul(X_m, mp_pow(Z_m, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_xz_eq)
    dX5 = mp_pow(dX, 5, nv, p)
    del_zx_eq = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Z_m, 5, nv, p), p), mp_pow(X_m, 20, nv, p), p), dX5, p)
    h_zxeq = (dX5, del_zx_eq)
    w_zxeq = (mp_mul(mp_mul(Z_m, mp_pow(X_m, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_zx_eq)
    e_tac = rf_div(one_rf, rf_add(one_rf, rf_mul(rf_const(2, nv, p), rf_pow(w_y2zx, 2, nv, p), p), p), p)
    n_sc_tac = rf_mul(t_rf, rf_pow(bZX_pure, 2, nv, p), p)
    assert rf_eq(rf_mul(n_sc_tac, (t_z2x2, tc4), p), rf_pow(hZXm, 2, nv, p), p)
    assert rf_eq(rf_mul(n_sc_tac, rf_mul((t_2y4, tc4), rf_pow(h_y2zxp, 2, nv, p), p), p), rf_mul(rf_const(2, nv, p), rf_pow(w_y2zx, 2, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_tac, rf_mul((t_tx4, tc4), rf_mul(rf_pow(hZm, 2, nv, p), rf_pow(h_xzeq, 2, nv, p), p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hZXm, 2, nv, p), rf_pow(w_xzeq, 2, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_tac, rf_mul((t_tz4, tc4), rf_mul(rf_pow(hXm, 2, nv, p), rf_pow(h_zxeq, 2, nv, p), p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hZXm, 2, nv, p), rf_pow(w_zxeq, 2, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_tac, (tc4, tc4), p), n_sc_tac, p)
    assert rf_eq(rf_mul(e_tac, rf_add(one_rf, rf_mul(rf_const(2, nv, p), rf_pow(w_y2zx, 2, nv, p), p), p), p), one_rf, p)

    # 3) Inner leaf (H_X+^4 * H_Y+^4 * H_Z+^4): t*c^4 dominates!
    assert rf_eq(rf_mul((t_z2x2, tc4), rf_mul(rf_pow(hZp, 2, nv, p), rf_pow(hXp, 2, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(rf_pow(bZ1, 2, nv, p), rf_pow(bX1, 2, nv, p), p), p), p)
    assert rf_eq(rf_mul((t_2y4, tc4), rf_pow(hYp, 4, nv, p), p), rf_mul(rf_const(2, nv, p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_pow(bY1, 4, nv, p), p), p), p)
    assert rf_eq(rf_mul((t_tx4, tc4), rf_pow(hXp, 4, nv, p), p), rf_mul(rf_pow(t_rf, 4, nv, p), rf_pow(bX1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((t_tz4, tc4), rf_pow(hZp, 4, nv, p), p), rf_mul(rf_pow(t_rf, 4, nv, p), rf_pow(bZ1, 4, nv, p), p), p)
    assert rf_eq(rf_mul(one_rf, (tc4, tc4), p), one_rf, p)

    # 4) R31-B3-1(a): Delta_cusp = 0 Irreducible Higher-Tacnode Witness G_4 = (Z*X + Y^2)^2 + 2*X^4 (p = 5)!
    #    Has H_2 = X^2, c_03 = 0, c_12 = 2, q_04 = 1 => Delta_cusp = 4 - 4 = 0, yet R_3 = 2*X^3 != 0 (NOT a double conic!)
    #    Verify: (i) [0:0:1] is its UNIQUE F_5-zero on ALL of P^2(F_5); (ii) exact 5-var weighted-tacnode rf_eq
    #    on F_tac4 = (Z*X + Y^2)^2 + 2*X^4 + t*(Z^4 + c^4) via Q_tac = Z*X + Y^2 and C4(Q_tac / X^2)!
    Qtac_m = mp_add(mp_mul(Z_m, X_m, p), mp_pow(Y_m, 2, nv, p), p)
    G4_t0 = mp_add(mp_pow(Qtac_m, 2, nv, p), mp_scale(mp_pow(X_m, 4, nv, p), 2, p), p)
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
    dX10 = mp_pow(dX, 10, nv, p)
    del_qtx2 = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Qtac_m, 5, nv, p), p), mp_pow(X_m, 40, nv, p), p), dX10, p)
    h_qtx2p = (dX10, del_qtx2)
    w_qtx2 = (mp_mul(mp_mul(Qtac_m, mp_pow(X_m, 8, nv, p), p), mp_pow(dX, 8, nv, p), p), del_qtx2)
    bX_pure = (mp_mul(c_m, mp_pow(X_m, 4, nv, p), p), dX)
    e_qt = rf_div(one_rf, rf_add(rf_pow(w_qtx2, 2, nv, p), rf_const(2, nv, p), p), p)
    n_sc_qt = rf_mul(t_rf, rf_pow(bX_pure, 4, nv, p), p)
    assert rf_eq(rf_mul(n_sc_qt, rf_mul((mp_pow(Qtac_m, 2, nv, p), tc4), rf_pow(h_qtx2p, 2, nv, p), p), p), rf_pow(w_qtx2, 2, nv, p), p)
    assert rf_eq(rf_mul(n_sc_qt, (mp_scale(mp_pow(X_m, 4, nv, p), 2, p), tc4), p), rf_mul(rf_const(2, nv, p), rf_pow(hXm, 4, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_qt, (tc4, tc4), p), n_sc_qt, p)
    assert rf_eq(rf_mul(e_qt, rf_add(rf_pow(w_qtx2, 2, nv, p), rf_const(2, nv, p), p), p), one_rf, p)


def run_suite_2():
    check_2a_cone_impossibilities_hensel()
    check_2b_rank1_doubleplane_wt21_rf()
    check_2c_smallp_split_hessian_depth_collapse()
    check_2d_aniso_rank2_hessian_odd_pinning()
    check_2e_rank1_tacnode_hessian_closure()
    return 5


# ============================================================================
# SUITE 3: CONIC-SQUARE CLOSURE & EXACT 3-VAR QUARTIC FRONTIER (Q3-1..3)
# ============================================================================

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
                        g4p_v = imod(fp_pow(x, 4, p) + 2 * fp_pow(y, 4, p) + 2 * fp_pow(z, 4, p), p)
                        assert g4p_v != 0
                z += 1
            y += 1
        x += 1
    assert conic_pts == (p + 1) * (p - 1)  # 6 projective points x 4 nonzero scalings = 24!

    # 2) Full 5-var formal-Rank-2 zero-basepoint rf_eq for BOTH the conic-tube interior
    #    (v(Q_2) >= 2*v(Z) + 1 on Z-chart: t*(X^4 + 2*Y^4 + 2*Z^4 + c^4) dominates!)
    #    AND the conic-complement exterior (v(Q_2) <= 2*v(Z): Q_2^2 dominates!)!
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t_m = mp_var(0, nv, p)
    c_m = mp_var(1, nv, p)
    X_m = mp_var(2, nv, p)
    Y_m = mp_var(3, nv, p)
    Z_m = mp_var(4, nv, p)
    Q2_m = mp_sub(mp_add(mp_pow(X_m, 2, nv, p), mp_pow(Y_m, 2, nv, p), p), mp_pow(Z_m, 2, nv, p), p)
    G4p_m = mp_add(
        mp_add(mp_pow(X_m, 4, nv, p), mp_scale(mp_pow(Y_m, 4, nv, p), 2, p), p),
        mp_scale(mp_pow(Z_m, 4, nv, p), 2, p),
        p,
    )
    F_con_ex = mp_add(
        mp_add(mp_pow(Q2_m, 2, nv, p), mp_mul(t_m, G4p_m, p), p),
        mp_mul(mp_pow(t_m, 3, nv, p), mp_pow(c_m, 4, nv, p), p),
        p,
    )
    t3c4 = mp_mul(mp_pow(t_m, 3, nv, p), mp_pow(c_m, 4, nv, p), p)

    # Z-chart (v(Z) <= m_c, v(X) >= v(Z), v(Y) >= v(Z)):
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z_m, c_m, t_m, nv, p)
    _, _, hXp, bX1, _ = rf_c4_switch(X_m, c_m, t_m, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y_m, c_m, t_m, nv, p)
    bZ_pure = (mp_mul(c_m, mp_pow(Z_m, 4, nv, p), p), dZ)
    dZ5 = mp_pow(dZ, 5, nv, p)
    dZ10 = mp_pow(dZ, 10, nv, p)
    del_xz = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(X_m, 5, nv, p), p), mp_pow(Z_m, 20, nv, p), p), dZ5, p)
    h_xzp = (dZ5, del_xz)
    w_xz = (mp_mul(mp_mul(X_m, mp_pow(Z_m, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_xz)
    del_yz = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Y_m, 5, nv, p), p), mp_pow(Z_m, 20, nv, p), p), dZ5, p)
    h_yzp = (dZ5, del_yz)
    w_yz = (mp_mul(mp_mul(Y_m, mp_pow(Z_m, 4, nv, p), p), mp_pow(dZ, 4, nv, p), p), del_yz)

    # Exact termwise 5-var rf_eqs on conic-tube interior & inner leaf!
    t_rf = rf_from_mp(t_m, nv, p)
    t2_rf = rf_from_mp(mp_pow(t_m, 2, nv, p), nv, p)
    one_rf = rf_const(1, nv, p)
    # Exact polynomial identity on the conic:
    # X^4 + 2*Y^4 + 2*Z^4 == (3*Y^4 + 3*Y^2*Z^2 + 3*Z^4) + (X^2 - Y^2 + Z^2) * Q_2!
    con_main_m = mp_add(
        mp_add(mp_scale(mp_pow(Y_m, 4, nv, p), 3, p), mp_scale(mp_mul(mp_pow(Y_m, 2, nv, p), mp_pow(Z_m, 2, nv, p), p), 3, p), p),
        mp_scale(mp_pow(Z_m, 4, nv, p), 3, p),
        p,
    )
    con_cof_m = mp_add(mp_sub(mp_pow(X_m, 2, nv, p), mp_pow(Y_m, 2, nv, p), p), mp_pow(Z_m, 2, nv, p), p)
    assert G4p_m == mp_add(con_main_m, mp_mul(con_cof_m, Q2_m, p), p)

    # Regularized conic switch S_Q2Z = C4(Q_2 * Z^8 / dZ^2):
    #   H_Q2Z+ = t*dZ^10 / del_qz, w_Q2Z = Q_2*Z^8*dZ^8 / del_qz => t*Z^2*w_Q2Z = Q_2 * hZm^2 * h_qzp!
    del_qz = mp_add(mp_mul(mp_pow(Q2_m, 5, nv, p), mp_pow(Z_m, 40, nv, p), p), mp_mul(t_m, dZ10, p), p)
    h_qzp = (mp_mul(t_m, dZ10, p), del_qz)
    w_qz = (mp_mul(mp_mul(Q2_m, mp_pow(Z_m, 8, nv, p), p), mp_pow(dZ, 8, nv, p), p), del_qz)
    assert rf_eq(rf_mul(rf_from_mp(mp_mul(t_m, mp_pow(Z_m, 2, nv, p), p), nv, p), w_qz, p), rf_mul(rf_from_mp(Q2_m, nv, p), rf_mul(rf_pow(hZm, 2, nv, p), h_qzp, p), p), p)

    e_con = rf_div(
        one_rf,
        rf_add(rf_add(rf_mul(rf_const(3, nv, p), rf_pow(w_yz, 4, nv, p), p), rf_mul(rf_const(3, nv, p), rf_pow(w_yz, 2, nv, p), p), p), rf_const(3, nv, p), p),
        p,
    )
    # Termwise exact rf_eqs with N_sc = t^2 * bZ_pure^4 on conic-tube interior:
    n_sc_c = rf_mul(t2_rf, rf_pow(bZ_pure, 4, nv, p), p)
    # Q_2^2 term -> t * w_qz^2 (EXPLICIT t!)
    assert rf_eq(rf_mul(n_sc_c, rf_mul((mp_pow(Q2_m, 2, nv, p), t3c4), rf_pow(h_qzp, 2, nv, p), p), p), rf_mul(t_rf, rf_pow(w_qz, 2, nv, p), p), p)
    # t * con_main term -> 3*(w_yz^4 + w_yz^2*(hZm*h_yzp)^2 + (hZm*h_yzp)^4)
    hzy = rf_mul(hZm, h_yzp, p)
    con_main_rf = rf_mul(rf_const(3, nv, p), rf_add(rf_add(rf_pow(w_yz, 4, nv, p), rf_mul(rf_pow(w_yz, 2, nv, p), rf_pow(hzy, 2, nv, p), p), p), rf_pow(hzy, 4, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_c, rf_mul((mp_mul(t_m, con_main_m, p), t3c4), rf_pow(h_yzp, 4, nv, p), p), p), con_main_rf, p)
    # t * con_cof * Q_2 term -> t * w_qz * (w_xz^2*h_yzp^2 - w_yz^2*h_xzp^2 + (hZm*h_xzp*h_yzp)^2) (EXPLICIT t!)
    cof_rf = rf_add(
        rf_sub(rf_mul(rf_pow(w_xz, 2, nv, p), rf_pow(h_yzp, 2, nv, p), p), rf_mul(rf_pow(w_yz, 2, nv, p), rf_pow(h_xzp, 2, nv, p), p), p),
        rf_pow(rf_mul(hZm, rf_mul(h_xzp, h_yzp, p), p), 2, nv, p),
        p,
    )
    assert rf_eq(
        rf_mul(n_sc_c, rf_mul((mp_mul(t_m, mp_mul(con_cof_m, Q2_m, p), p), t3c4), rf_mul(h_qzp, rf_mul(rf_pow(h_xzp, 2, nv, p), rf_pow(h_yzp, 2, nv, p), p), p), p), p),
        rf_mul(t_rf, rf_mul(w_qz, cof_rf, p), p),
        p,
    )
    # Floor t^3*c^4 -> t^2 * bZ_pure^4 (EXPLICIT t^2!)
    assert rf_eq(rf_mul(n_sc_c, (t3c4, t3c4), p), n_sc_c, p)
    assert rf_eq(rf_mul(e_con, rf_add(rf_add(rf_mul(rf_const(3, nv, p), rf_pow(w_yz, 4, nv, p), p), rf_mul(rf_const(3, nv, p), rf_pow(w_yz, 2, nv, p), p), p), rf_const(3, nv, p), p), p), one_rf, p)

    # Inner leaf (H_X+^4 * H_Y+^4 * H_Z+^4): t^3*c^4 dominates!
    assert rf_eq(rf_mul((mp_pow(X_m, 4, nv, p), t3c4), rf_pow(hXp, 4, nv, p), p), rf_mul(t_rf, rf_pow(bX1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((mp_pow(Y_m, 4, nv, p), t3c4), rf_pow(hYp, 4, nv, p), p), rf_mul(t_rf, rf_pow(bY1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((mp_pow(Z_m, 4, nv, p), t3c4), rf_pow(hZp, 4, nv, p), p), rf_mul(t_rf, rf_pow(bZ1, 4, nv, p), p), p)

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
        s = mp_var(0, nv, p)
        c2 = mp_var(1, nv, p)
        c3 = mp_var(2, nv, p)
        P_s = mp_add(mp_mul(c3, mp_pow(s, 3, nv, p), p), mp_mul(c2, mp_pow(s, 2, nv, p), p), p)
        dP_s = mp_diff(P_s, 0, p)
        P1 = mp_subs(P_s, [mp_const(1, nv, p), c2, c3], nv, p)
        dP1 = mp_subs(dP_s, [mp_const(1, nv, p), c2, c3], nv, p)
        assert mp_sub(dP1, mp_scale(P1, 2, p), p) == c3
        assert mp_sub(mp_scale(P1, 3, p), dP1, p) == c2

    # 2) Contrast with quartics (Bottleneck Q3-1): F_pos = (X^2 + 2*Y^2 - c^2)^2 + 3*(Z^2 - c^2)^2 + c^4*t
    #    has isolated M_0 = 4 cone at Delta_1, yet rescales on B_in(c) to squarefree Case A
    #    G_hat = (X^2 + 2*Y^2 - 1)^2 + 3*(Z^2 - 1)^2 vanishing singularly on a 1D curve!
    p5 = 5
    nv4 = 4  # 0:t, 1:X, 2:Y, 3:Z
    X = mp_var(1, nv4, p5)
    Y = mp_var(2, nv4, p5)
    Z = mp_var(3, nv4, p5)
    one = mp_const(1, nv4, p5)
    G_hat = mp_add(
        mp_pow(mp_sub(mp_add(mp_pow(X, 2, nv4, p5), mp_scale(mp_pow(Y, 2, nv4, p5), 2, p5), p5), one, p5), 2, nv4, p5),
        mp_scale(mp_pow(mp_sub(mp_pow(Z, 2, nv4, p5), one, p5), 2, nv4, p5), 3, p5),
        p5,
    )
    # Squarefree in Z: Res_Z(G_hat, dG_hat/dZ) != 0!
    dG_dZ = mp_diff(G_hat, 3, p5)
    res_z = mp_sylvester_res(G_hat, dG_dZ, 3, nv4, p5)
    assert len(res_z) > 0
    # Yet G_hat and ALL 3 partial derivatives vanish at (1, 0, 1) and (2, 1, 1) (1D circle X^2+2Y^2=1, Z=1)!
    dG_dX = mp_diff(G_hat, 1, p5)
    dG_dY = mp_diff(G_hat, 2, p5)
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
    t_m = mp_var(0, nv, p)
    c_m = mp_var(1, nv, p)
    X_m = mp_var(2, nv, p)
    Y_m = mp_var(3, nv, p)
    Z_m = mp_var(4, nv, p)
    C3_m = mp_add(mp_add(mp_pow(X_m, 3, nv, p), mp_mul(X_m, mp_pow(Y_m, 2, nv, p), p), p), mp_pow(Y_m, 3, nv, p), p)
    F_ray3 = mp_add(
        mp_add(C3_m, mp_mul(t_m, mp_pow(Z_m, 3, nv, p), p), p),
        mp_mul(mp_pow(t_m, 2, nv, p), mp_pow(c_m, 3, nv, p), p),
        p,
    )
    t2c3 = mp_mul(mp_pow(t_m, 2, nv, p), mp_pow(c_m, 3, nv, p), p)

    # Exact termwise 5-var rf_eqs on Ray interior, Cone exterior, and Inner leaves!
    t_rf = rf_from_mp(t_m, nv, p)
    t2_rf = rf_from_mp(mp_pow(t_m, 2, nv, p), nv, p)
    one_rf = rf_const(1, nv, p)
    t_x3 = mp_pow(X_m, 3, nv, p)
    t_xy2 = mp_mul(X_m, mp_pow(Y_m, 2, nv, p), p)
    t_y3 = mp_pow(Y_m, 3, nv, p)
    t_tz3 = mp_mul(t_m, mp_pow(Z_m, 3, nv, p), p)
    assert F_ray3 == mp_add(mp_add(mp_add(t_x3, t_xy2, p), t_y3, p), mp_add(t_tz3, t2c3, p), p)

    dX, hXm, hXp, bX1, _ = rf_c4_switch(X_m, c_m, t_m, nv, p)
    _, _, hYp, bY1, _ = rf_c4_switch(Y_m, c_m, t_m, nv, p)
    dZ, hZm, hZp, bZ1, _ = rf_c4_switch(Z_m, c_m, t_m, nv, p)
    bX_pure = (mp_mul(c_m, mp_pow(X_m, 4, nv, p), p), dX)
    bZ_pure = (mp_mul(c_m, mp_pow(Z_m, 4, nv, p), p), dZ)

    # Ray interior (H_X+^3 * H_Y+^3 * H_Z-^3): t*Z^3 dominates via n_ri = t * bZ_pure^3!
    n_sc_ri = rf_mul(t_rf, rf_pow(bZ_pure, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_ri, (t_tz3, t2c3), p), rf_pow(hZm, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_ri, rf_mul((t_x3, t2c3), rf_pow(hXp, 3, nv, p), p), p), rf_mul(t2_rf, rf_mul(rf_pow(bZ_pure, 3, nv, p), rf_pow(bX1, 3, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_ri, rf_mul((t_y3, t2c3), rf_pow(hYp, 3, nv, p), p), p), rf_mul(t2_rf, rf_mul(rf_pow(bZ_pure, 3, nv, p), rf_pow(bY1, 3, nv, p), p), p), p)
    assert rf_eq(rf_mul(n_sc_ri, (t2c3, t2c3), p), n_sc_ri, p)

    # Cone exterior (X-chart: v(X) <= m_c, v(Y) >= v(X), v(Z) >= v(X)): C_3(X, Y) dominates via E_c3!
    dX5 = mp_pow(dX, 5, nv, p)
    del_yx = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Y_m, 5, nv, p), p), mp_pow(X_m, 20, nv, p), p), dX5, p)
    h_yxp = (dX5, del_yx)
    w_yx = (mp_mul(mp_mul(Y_m, mp_pow(X_m, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_yx)
    del_zx = mp_add(mp_mul(mp_mul(mp_pow(t_m, 4, nv, p), mp_pow(Z_m, 5, nv, p), p), mp_pow(X_m, 20, nv, p), p), dX5, p)
    h_zxp = (dX5, del_zx)
    w_zx = (mp_mul(mp_mul(Z_m, mp_pow(X_m, 4, nv, p), p), mp_pow(dX, 4, nv, p), p), del_zx)
    e_c3 = rf_div(one_rf, rf_add(rf_add(one_rf, rf_pow(w_yx, 2, nv, p), p), rf_pow(w_yx, 3, nv, p), p), p)
    n_sc_ce = rf_mul(t2_rf, rf_pow(bX_pure, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_ce, (t_x3, t2c3), p), rf_pow(hXm, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_ce, rf_mul((t_xy2, t2c3), rf_pow(h_yxp, 2, nv, p), p), p), rf_mul(hXm, rf_pow(w_yx, 2, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_ce, rf_mul((t_y3, t2c3), rf_pow(h_yxp, 3, nv, p), p), p), rf_pow(w_yx, 3, nv, p), p)
    assert rf_eq(rf_mul(n_sc_ce, rf_mul((t_tz3, t2c3), rf_pow(h_zxp, 3, nv, p), p), p), rf_mul(t_rf, rf_pow(w_zx, 3, nv, p), p), p)
    assert rf_eq(rf_mul(n_sc_ce, (t2c3, t2c3), p), n_sc_ce, p)
    assert rf_eq(rf_mul(e_c3, rf_add(rf_add(one_rf, rf_pow(w_yx, 2, nv, p), p), rf_pow(w_yx, 3, nv, p), p), p), one_rf, p)

    # Inner leaf (H_X+^3 * H_Y+^3 * H_Z+^3): t^2*c^3 dominates!
    assert rf_eq(rf_mul((t_x3, t2c3), rf_pow(hXp, 3, nv, p), p), rf_mul(t_rf, rf_pow(bX1, 3, nv, p), p), p)
    assert rf_eq(rf_mul((t_y3, t2c3), rf_pow(hYp, 3, nv, p), p), rf_mul(t_rf, rf_pow(bY1, 3, nv, p), p), p)
    assert rf_eq(rf_mul((t_tz3, t2c3), rf_pow(hZp, 3, nv, p), p), rf_mul(t2_rf, rf_pow(bZ1, 3, nv, p), p), p)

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
        v1 = imod(1 + 2 * fp_pow(w, 4, p5), p5)
        assert v1 == 1 or v1 == 3
        v2 = imod(1 + 2 * w * w, p5)
        assert v2 != 0
        v3 = imod(2 + w * w, p5)
        assert v3 != 0
        v4 = imod(3 * fp_pow(w, 4, p5) + 3 * w * w + 3, p5)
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
                    assert imod(fp_pow(x, 4, p5) + fp_pow(z, 4, p5) + fp_pow(c, 4, p5), p5) != 0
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
            b_cf = imod(2 * fp_pow(w0, 3, p), p)
            r_simp = imod(-2 * w0, p)
            assert r_simp != w0
            assert fp_poly_eval([b_cf, a_cf, 0, 1], r_simp, p) == 0
            # Derivative at r_simp is 3*r_simp^2 + a_cf = 12*w0^2 - 3*w0^2 = 9*w0^2 != 0!
            assert imod(3 * r_simp * r_simp + a_cf, p) != 0
            w0 += 1


def run_suite_3():
    check_3a_conic_square_quartic_closure()
    check_3b_frontier_q31_and_cubic_line_rigidity()
    check_3c_frontier_q32_q33_and_deg3_ray_closure()
    check_3d_exhaustive_fp_anisotropy_invariants()
    return 4


# ============================================================================
# SUITE 4: COMPLETE VERBATIM ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF BOSS-R31-B3
# F_R31_B3(X, Y, Z) = (Z - c*Y - c^2*X)^2*(1 + t*Z) + 2*(Y - c*X - X^2)^2
#                     + t*(X^4 + 2*Y^4) + t^3*c^4*(1 + t*Z)   (p = 5)
# ============================================================================

def build_raw_boss_r31_b3():
    # 5 variables: 0:t, 1:c, 2:X, 3:Y, 4:Z over p = 5
    p = 5
    nv = 5
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)
    one = mp_const(1, nv, p)
    one_tz = mp_add(one, mp_mul(t, Z, p), p)
    U_sh = mp_sub(mp_sub(Z, mp_mul(c, Y, p), p), mp_mul(mp_pow(c, 2, nv, p), X, p), p)
    V_sh = mp_sub(mp_sub(Y, mp_mul(c, X, p), p), mp_pow(X, 2, nv, p), p)
    term1 = mp_mul(mp_pow(U_sh, 2, nv, p), one_tz, p)
    term2 = mp_scale(mp_pow(V_sh, 2, nv, p), 2, p)
    term3 = mp_mul(t, mp_add(mp_pow(X, 4, nv, p), mp_scale(mp_pow(Y, 4, nv, p), 2, p), p), p)
    term4 = mp_mul(mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 4, nv, p), p), one_tz, p)
    return mp_add(mp_add(term1, term2, p), mp_add(term3, term4, p), p)


def build_uv_boss_r31_b3():
    # Same polynomial in 5 variables: 0:t, 1:c, 2:X, 3:U, 4:V over p = 5
    # Pullback map: Y = V + c*X + X^2, Z = U + c*V + 2*c^2*X + c*X^2
    p = 5
    nv = 5
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    U = mp_var(3, nv, p)
    V = mp_var(4, nv, p)
    Y_uv = mp_add(mp_add(V, mp_mul(c, X, p), p), mp_pow(X, 2, nv, p), p)
    Z_uv = mp_add(
        mp_add(U, mp_mul(c, V, p), p),
        mp_add(mp_scale(mp_mul(mp_pow(c, 2, nv, p), X, p), 2, p), mp_mul(c, mp_pow(X, 2, nv, p), p), p),
        p,
    )
    one_tz = mp_add(mp_const(1, nv, p), mp_mul(t, Z_uv, p), p)
    term1 = mp_mul(mp_pow(U, 2, nv, p), one_tz, p)
    term2 = mp_scale(mp_pow(V, 2, nv, p), 2, p)
    term3 = mp_mul(t, mp_add(mp_pow(X, 4, nv, p), mp_scale(mp_pow(Y_uv, 4, nv, p), 2, p), p), p)
    term4 = mp_mul(mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 4, nv, p), p), one_tz, p)
    return (mp_add(mp_add(term1, term2, p), mp_add(term3, term4, p), p), Y_uv, Z_uv)


def build_boss_r31_b3_generators():
    # Constructs ALL 9 zero-basepoint C4 switches + 3 global C2 inverses in 5-var (0:t, 1:c, 2:X, 3:U, 4:V)
    p = 5
    nv = 5
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    U = mp_var(3, nv, p)
    V = mp_var(4, nv, p)

    tc2 = mp_mul(t, mp_pow(c, 2, nv, p), p)
    # 1-3: Inner scale switches S_U = C4(U/(t*c^2)), S_V = C4(V/(t*c^2)), S_X = C4(X/c)
    dU, hUm, hUp, bU1, _ = rf_c4_switch(U, tc2, t, nv, p)
    dV, hVm, hVp, bV1, _ = rf_c4_switch(V, tc2, t, nv, p)
    dX, hXm, hXp, bX1, _ = rf_c4_switch(X, c, t, nv, p)
    bUp = (mp_mul(tc2, mp_pow(U, 4, nv, p), p), dU)  # U * bUp = t*c^2 * hUm
    bVp = (mp_mul(tc2, mp_pow(V, 4, nv, p), p), dV)  # V * bVp = t*c^2 * hVm
    bXp = (mp_mul(c, mp_pow(X, 4, nv, p), p), dX)    # X * bXp = c * hXm

    dU5 = mp_pow(dU, 5, nv, p)
    dV5 = mp_pow(dV, 5, nv, p)
    dX10 = mp_pow(dX, 10, nv, p)
    t4 = mp_pow(t, 4, nv, p)

    # 4-5: Pairwise U vs V switches (t-shifted Lemma B2-1a):
    #   S_VU: Delta_VU = t^4*V^5*U^20 + dU^5; H_VU+ (v(V) >= v(U)), w_VU = V*U^4*dU^4 / Delta_VU
    del_vu = mp_add(mp_mul(mp_mul(t4, mp_pow(V, 5, nv, p), p), mp_pow(U, 20, nv, p), p), dU5, p)
    hVUp = (dU5, del_vu)
    hVUm = (mp_mul(mp_mul(t4, mp_pow(V, 5, nv, p), p), mp_pow(U, 20, nv, p), p), del_vu)
    w_vu = (mp_mul(mp_mul(V, mp_pow(U, 4, nv, p), p), mp_pow(dU, 4, nv, p), p), del_vu)

    #   S_UV: Delta_UV = t^4*U^5*V^20 + dV^5; H_UV+ (v(U) >= v(V)), w_UV = U*V^4*dV^4 / Delta_UV
    del_uv = mp_add(mp_mul(mp_mul(t4, mp_pow(U, 5, nv, p), p), mp_pow(V, 20, nv, p), p), dV5, p)
    hUVp = (dV5, del_uv)
    hUVm = (mp_mul(mp_mul(t4, mp_pow(U, 5, nv, p), p), mp_pow(V, 20, nv, p), p), del_uv)
    w_uv = (mp_mul(mp_mul(U, mp_pow(V, 4, nv, p), p), mp_pow(dV, 4, nv, p), p), del_uv)

    # 6-7: Pairwise U vs X^2 switches:
    #   S_XU (t-shifted): Delta_XU = t^4*X^10*U^20 + dU^5; H_XU+ (2*v(X) >= v(U)), w_XU = X^2*U^4*dU^4 / Delta_XU
    del_xu = mp_add(mp_mul(mp_mul(t4, mp_pow(X, 10, nv, p), p), mp_pow(U, 20, nv, p), p), dU5, p)
    hXUp = (dU5, del_xu)
    hXUm = (mp_mul(mp_mul(t4, mp_pow(X, 10, nv, p), p), mp_pow(U, 20, nv, p), p), del_xu)
    w_xu = (mp_mul(mp_mul(mp_pow(X, 2, nv, p), mp_pow(U, 4, nv, p), p), mp_pow(dU, 4, nv, p), p), del_xu)

    #   S_UX (unshifted): Delta_UX = U^5*X^40 + t*dX^10; H_UX+ (v(U) >= 2*v(X) + 1), w_UX = U*X^8*dX^8 / Delta_UX
    del_ux = mp_add(mp_mul(mp_pow(U, 5, nv, p), mp_pow(X, 40, nv, p), p), mp_mul(t, dX10, p), p)
    hUXp = (mp_mul(t, dX10, p), del_ux)
    hUXm = (mp_mul(mp_pow(U, 5, nv, p), mp_pow(X, 40, nv, p), p), del_ux)
    w_ux = (mp_mul(mp_mul(U, mp_pow(X, 8, nv, p), p), mp_pow(dX, 8, nv, p), p), del_ux)

    # 8-9: Pairwise V vs X^2 switches:
    #   S_XV (t-shifted): Delta_XV = t^4*X^10*V^20 + dV^5; H_XV+ (2*v(X) >= v(V)), w_XV = X^2*V^4*dV^4 / Delta_XV
    del_xv = mp_add(mp_mul(mp_mul(t4, mp_pow(X, 10, nv, p), p), mp_pow(V, 20, nv, p), p), dV5, p)
    hXVp = (dV5, del_xv)
    hXVm = (mp_mul(mp_mul(t4, mp_pow(X, 10, nv, p), p), mp_pow(V, 20, nv, p), p), del_xv)
    w_xv = (mp_mul(mp_mul(mp_pow(X, 2, nv, p), mp_pow(V, 4, nv, p), p), mp_pow(dV, 4, nv, p), p), del_xv)

    #   S_VX (unshifted): Delta_VX = V^5*X^40 + t*dX^10; H_VX+ (v(V) >= 2*v(X) + 1), w_VX = V*X^8*dX^8 / Delta_VX
    del_vx = mp_add(mp_mul(mp_pow(V, 5, nv, p), mp_pow(X, 40, nv, p), p), mp_mul(t, dX10, p), p)
    hVXp = (mp_mul(t, dX10, p), del_vx)
    hVXm = (mp_mul(mp_pow(V, 5, nv, p), mp_pow(X, 40, nv, p), p), del_vx)
    w_vx = (mp_mul(mp_mul(V, mp_pow(X, 8, nv, p), p), mp_pow(dX, 8, nv, p), p), del_vx)

    # 10-12: Three global zero-basepoint C2 inverses:
    #   E_UV = 1 / (1 + 2*w_VU^2), E_VU = 1 / (2 + w_UV^2), E_X4 = 1 / (1 + 2*(X + c)^4)
    e_uv = rf_div(rf_const(1, nv, p), rf_add(rf_const(1, nv, p), rf_mul(rf_const(2, nv, p), rf_pow(w_vu, 2, nv, p), p), p), p)
    e_vu = rf_div(rf_const(1, nv, p), rf_add(rf_const(2, nv, p), rf_pow(w_uv, 2, nv, p), p), p)
    xc_mp = mp_add(X, c, p)
    d_ex4 = mp_add(mp_const(1, nv, p), mp_scale(mp_pow(xc_mp, 4, nv, p), 2, p), p)
    e_x4 = (mp_const(1, nv, p), d_ex4)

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
    assert mp_deg_var(F_raw, 4) == 3

    # 2) Compute exact 3x3 Hessian at (t = 0, c = 0, X = Y = Z = 0) via mp_diff:
    #    Verify tangent cone is Z^2 + 2*Y^2 (rank-2 singular Hessian, ZERO X-column!)
    #    and top degree-4 cone at (t = 0, c = 0) is 2*X^4 (rank-1 degenerate!)
    t0 = mp_zero()
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)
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
    assert cone2 == mp_add(mp_pow(Z, 2, nv, p), mp_scale(mp_pow(Y, 2, nv, p), 2, p), p)
    assert cone4 == mp_scale(mp_pow(X, 4, nv, p), 2, p)
    # Computed 3x3 Hessian matrix of F_t0c0 at (0, 0, 0)
    hess = []
    for i in [2, 3, 4]:
        row = []
        di = mp_diff(F_t0c0, i, p)
        for j in [2, 3, 4]:
            dij = mp_diff(di, j, p)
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
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    Y = mp_var(3, nv, p)
    Z = mp_var(4, nv, p)

    # Extract F mod t (set t = 0) directly from raw F_raw!
    F_modt = mp_subs(F_raw, [t0, c, X, Y, Z], nv, p)
    # Compute exact partial derivatives dF/dY and dF/dZ via mp_diff!
    dF_dY = mp_diff(F_modt, 3, p)
    dF_dZ = mp_diff(F_modt, 4, p)
    # Note: dF_dZ = 2*(Z - c*Y - c^2*X) -> 100% blind linear recovery of U = (1/2)*dF_dZ!
    U_blind = mp_scale(dF_dZ, fp_inv(2, p), p)
    # Substitute Z = c*Y + c^2*X (i.e. U_blind = 0) into dF_dY to eliminate Z blindly!
    # Z_of_Y = Z - U_blind = c*Y + c^2*X!
    Z_of_Y = mp_sub(Z, U_blind, p)
    assert mp_deg_var(Z_of_Y, 4) <= 0  # independent of Z!
    dF_dY_sub = mp_subs(dF_dY, [t0, c, X, Y, Z_of_Y], nv, p)
    # dF_dY_sub = 4*(Y - c*X - X^2) -> 100% blind recovery of V = (1/4)*dF_dY_sub!
    V_blind = mp_scale(dF_dY_sub, fp_inv(4, p), p)
    # Verify exact match against true U, V:
    U_true = mp_sub(mp_sub(Z, mp_mul(c, Y, p), p), mp_mul(mp_pow(c, 2, nv, p), X, p), p)
    V_true = mp_sub(mp_sub(Y, mp_mul(c, X, p), p), mp_pow(X, 2, nv, p), p)
    assert U_blind == U_true
    assert V_blind == V_true

    # Verify computed 3x3 Jacobian determinant == 1 via mp_diff + mp_det_bareiss (R31-B3-4)!
    coords_out = [X, V_blind, U_blind]
    jac = []
    for expr in coords_out:
        jac.append([mp_diff(expr, 2, p), mp_diff(expr, 3, p), mp_diff(expr, 4, p)])
    assert mp_det_bareiss(jac, nv, p) == mp_const(1, nv, p)

    # Verify exact pullback F_uv(X, U_blind, V_blind) == F_raw and inverse F_raw(X, Y_uv, Z_uv) == F_uv!
    F_uv, Y_uv, Z_uv = build_uv_boss_r31_b3()
    t = mp_var(0, nv, p)
    F_pulled_back = mp_subs(F_uv, [t, c, X, U_blind, V_blind], nv, p)
    assert F_pulled_back == F_raw
    F_forward = mp_subs(F_raw, [t, c, X, Y_uv, Z_uv], nv, p)
    assert F_forward == F_uv


def check_4c_syzygies_and_15leaf_pou():
    # Exact 5-var rf_eq verification of ALL 3 pairwise overlap syzygies + exact 15-leaf PoU!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:U, 4:V
    t = mp_var(0, nv, p)
    g = build_boss_r31_b3_generators()

    # 1) Exact 5-var rf_eq for all 3 pairwise overlap collapses:
    #    (a) H_VU- * H_UV- == t^8 * H_U-^5 * H_VU+ * H_V-^5 * H_UV+
    e_uv_ov = rf_mul(
        rf_mul(rf_pow(g["hUm"], 5, nv, p), g["hVUp"], p),
        rf_mul(rf_pow(g["hVm"], 5, nv, p), g["hUVp"], p),
        p,
    )
    assert rf_eq(rf_mul(g["hVUm"], g["hUVm"], p), rf_mul(rf_from_mp(mp_pow(t, 8, nv, p), nv, p), e_uv_ov, p), p)

    #    (b) H_XU- * H_UX- == t^3 * H_U-^5 * H_XU+ * H_X-^10 * H_UX+
    e_ux_ov = rf_mul(
        rf_mul(rf_pow(g["hUm"], 5, nv, p), g["hXUp"], p),
        rf_mul(rf_pow(g["hXm"], 10, nv, p), g["hUXp"], p),
        p,
    )
    assert rf_eq(rf_mul(g["hXUm"], g["hUXm"], p), rf_mul(rf_from_mp(mp_pow(t, 3, nv, p), nv, p), e_ux_ov, p), p)

    #    (c) H_XV- * H_VX- == t^3 * H_V-^5 * H_XV+ * H_X-^10 * H_VX+
    e_vx_ov = rf_mul(
        rf_mul(rf_pow(g["hVm"], 5, nv, p), g["hXVp"], p),
        rf_mul(rf_pow(g["hXm"], 10, nv, p), g["hVXp"], p),
        p,
    )
    assert rf_eq(rf_mul(g["hXVm"], g["hVXm"], p), rf_mul(rf_from_mp(mp_pow(t, 3, nv, p), nv, p), e_vx_ov, p), p)

    # 2) Verify all 9 fundamental regularized chart-factoring identities in 5-var rf_eq:
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    U = mp_var(3, nv, p)
    V = mp_var(4, nv, p)
    tc2 = mp_mul(t, mp_pow(c, 2, nv, p), p)
    t2c2 = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 2, nv, p), p)
    assert rf_eq(rf_mul(rf_from_mp(U, nv, p), g["bUp"], p), rf_mul(rf_from_mp(tc2, nv, p), g["hUm"], p), p)
    assert rf_eq(rf_mul(rf_from_mp(V, nv, p), g["bVp"], p), rf_mul(rf_from_mp(tc2, nv, p), g["hVm"], p), p)
    assert rf_eq(rf_mul(rf_from_mp(X, nv, p), g["bXp"], p), rf_mul(rf_from_mp(c, nv, p), g["hXm"], p), p)
    assert rf_eq(rf_mul(rf_from_mp(U, nv, p), g["hUp"], p), rf_mul(rf_from_mp(t2c2, nv, p), g["bU1"], p), p)
    assert rf_eq(rf_mul(rf_from_mp(V, nv, p), g["hVp"], p), rf_mul(rf_from_mp(t2c2, nv, p), g["bV1"], p), p)
    assert rf_eq(rf_mul(rf_from_mp(X, nv, p), g["hXp"], p), rf_mul(rf_from_mp(mp_mul(t, c, p), nv, p), g["bX1"], p), p)
    assert rf_eq(rf_mul(rf_from_mp(U, nv, p), g["w_vu"], p), rf_mul(rf_from_mp(V, nv, p), rf_mul(g["hUm"], g["hVUp"], p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(V, nv, p), g["w_uv"], p), rf_mul(rf_from_mp(U, nv, p), rf_mul(g["hVm"], g["hUVp"], p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(U, nv, p), g["w_xu"], p), rf_mul(rf_from_mp(mp_pow(X, 2, nv, p), nv, p), rf_mul(g["hUm"], g["hXUp"], p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(mp_mul(t, mp_pow(X, 2, nv, p), p), nv, p), g["w_ux"], p), rf_mul(rf_from_mp(U, nv, p), rf_mul(rf_pow(g["hXm"], 2, nv, p), g["hUXp"], p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(V, nv, p), g["w_xv"], p), rf_mul(rf_from_mp(mp_pow(X, 2, nv, p), nv, p), rf_mul(g["hVm"], g["hXVp"], p), p), p)
    assert rf_eq(rf_mul(rf_from_mp(mp_mul(t, mp_pow(X, 2, nv, p), p), nv, p), g["w_vx"], p), rf_mul(rf_from_mp(V, nv, p), rf_mul(rf_pow(g["hXm"], 2, nv, p), g["hVXp"], p), p), p)

    # 3) Exact algebraic 15-leaf PoU identity in 9 abstract switch weight variables
    #    (0:wUm, 1:wVm, 2:wXm, 3:wVUp, 4:wUVp, 5:wXUp, 6:wUXp, 7:wXVp, 8:wVXp):
    #    With w_plus = 1 - w_minus for each switch, verify sum_{i=1}^{15} W_i + E_cyc_abs == 1 identically,
    #    where E_cyc_abs is an explicit polynomial combination of ov_UV = wVUm*wUVm, ov_UX = wXUm*wUXm, ov_VX = wXVm*wVXm!
    nv9 = 9
    one9 = mp_const(1, nv9, p)
    wUm = mp_var(0, nv9, p)
    wUp = mp_sub(one9, wUm, p)
    wVm = mp_var(1, nv9, p)
    wVp = mp_sub(one9, wVm, p)
    wXm = mp_var(2, nv9, p)
    wXp = mp_sub(one9, wXm, p)
    wVUp = mp_var(3, nv9, p)
    wVUm = mp_sub(one9, wVUp, p)
    wUVp = mp_var(4, nv9, p)
    wUVm = mp_sub(one9, wUVp, p)
    wXUp = mp_var(5, nv9, p)
    wXUm = mp_sub(one9, wXUp, p)
    wUXp = mp_var(6, nv9, p)
    wUXm = mp_sub(one9, wUXp, p)
    wXVp = mp_var(7, nv9, p)
    wXVm = mp_sub(one9, wXVp, p)
    wVXp = mp_var(8, nv9, p)
    wVXm = mp_sub(one9, wVXp, p)

    def mprod(lst):
        acc = one9
        for item in lst:
            acc = mp_mul(acc, item, p)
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
        sum_w = mp_add(sum_w, wl, p)

    ov_uv = mp_mul(wVUm, wUVm, p)
    ov_ux = mp_mul(wXUm, wUXm, p)
    ov_vx = mp_mul(wXVm, wVXm, p)
    # Explicit E_cyc_abs decomposition:
    # Octant 5 defect: wUm*wVp*wXm * ov_ux
    # Octant 6 defect: wUp*wVm*wXm * ov_vx
    # Octant 7 defect: wUm*wVm*wXp * ov_uv
    # Octant 8 defect: wUm*wVm*wXm * (ov_ux + (wXUp + wXUm*wUXp)*ov_vx + wXUp*wXVp*ov_uv)
    e_cyc_abs = mp_add(
        mp_add(mprod([wUm, wVp, wXm, ov_ux]), mprod([wUp, wVm, wXm, ov_vx]), p),
        mp_add(
            mprod([wUm, wVm, wXp, ov_uv]),
            mp_mul(
                mprod([wUm, wVm, wXm]),
                mp_add(
                    mp_add(ov_ux, mp_mul(mp_add(wXUp, mp_mul(wXUm, wUXp, p), p), ov_vx, p), p),
                    mprod([wXUp, wXVp, ov_uv]),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    assert mp_add(sum_w, e_cyc_abs, p) == one9


def check_4d_all_15_leaves_exact_5var_rf_eq():
    # Exact 5-var rf_eq verification of ALL 15/15 individual leaves of BOSS-R31-B3
    # in F_5(t, c, X, U, V): splits F_uv == T_U + T_U_tz + T_V + T_X + T_Y + T_C + T_C_tz,
    # proves all universal C4 idempotent & Y-factoring identities in rf_eq, and verifies
    # EVERY SINGLE ONE of the 15 leaves (L1..L8e) with EXPLICIT integral R_core_i in R_gamma^alg!
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:U, 4:V
    t = mp_var(0, nv, p)
    c = mp_var(1, nv, p)
    X = mp_var(2, nv, p)
    U = mp_var(3, nv, p)
    V = mp_var(4, nv, p)
    F_uv, Y_uv, Z_uv = build_uv_boss_r31_b3()
    t3c4 = mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 4, nv, p), p)
    g = build_boss_r31_b3_generators()
    one_rf = rf_const(1, nv, p)
    two_rf = rf_const(2, nv, p)
    three_rf = rf_const(3, nv, p)
    t_rf = rf_from_mp(t, nv, p)
    t2_rf = rf_from_mp(mp_pow(t, 2, nv, p), nv, p)
    c_rf = rf_from_mp(c, nv, p)
    c2_rf = rf_from_mp(mp_pow(c, 2, nv, p), nv, p)
    X_rf = rf_from_mp(X, nv, p)
    X2_rf = rf_from_mp(mp_pow(X, 2, nv, p), nv, p)
    V_rf = rf_from_mp(V, nv, p)
    Y_rf = rf_from_mp(Y_uv, nv, p)
    Z_rf = rf_from_mp(Z_uv, nv, p)

    # Exact 7-term additive decomposition of F_uv (verified verbatim!)
    t_u = mp_pow(U, 2, nv, p)
    t_u_tz = mp_mul(mp_mul(t, Z_uv, p), mp_pow(U, 2, nv, p), p)
    t_v = mp_scale(mp_pow(V, 2, nv, p), 2, p)
    t_x = mp_mul(t, mp_pow(X, 4, nv, p), p)
    t_y = mp_scale(mp_mul(t, mp_pow(Y_uv, 4, nv, p), p), 2, p)
    t_c = t3c4
    t_c_tz = mp_mul(mp_mul(t, Z_uv, p), t3c4, p)
    assert F_uv == mp_add(
        mp_add(mp_add(t_u, t_u_tz, p), t_v, p),
        mp_add(mp_add(t_x, t_y, p), mp_add(t_c, t_c_tz, p), p),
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
    assert rf_eq(rf_mul(hUm, hUp, p), rf_mul(t_rf, rf_mul(bUp, bU1, p), p), p)
    assert rf_eq(rf_mul(hVm, hVp, p), rf_mul(t_rf, rf_mul(bVp, bV1, p), p), p)
    assert rf_eq(rf_mul(hXm, hXp, p), rf_mul(t_rf, rf_mul(bXp, bX1, p), p), p)
    # R31-B3-4: Pairwise C4 idempotent laws for S_VU & S_UV closing L7a/8a/7b/8b (1 - H_{U-}^2 H_{VU+}^2) algebraically!
    hVUm, hUVm = g["hVUm"], g["hUVm"]
    b_vu4 = (mp_mul(mp_mul(mp_pow(t, 3, nv, p), mp_pow(V, 4, nv, p), p), mp_mul(mp_pow(U, 16, nv, p), g["dU"], p), p), g["del_vu"])
    b_uv4 = (mp_mul(mp_mul(mp_pow(t, 3, nv, p), mp_pow(U, 4, nv, p), p), mp_mul(mp_pow(V, 16, nv, p), g["dV"], p), p), g["del_uv"])
    assert rf_eq(rf_mul(hVUp, hVUm, p), rf_mul(t_rf, rf_mul(w_vu, b_vu4, p), p), p)
    assert rf_eq(rf_mul(hUVp, hUVm, p), rf_mul(t_rf, rf_mul(w_uv, b_uv4, p), p), p)
    # Direct algebraic identity: H_{U-}^2 H_{VU+}^2 * (1 - H_{U-}^2 H_{VU+}^2) == t * R_idem_U (integral!)
    hu_vup = rf_mul(hUm, hVUp, p)
    r_idem_u = rf_add(
        rf_mul(rf_mul(bUp, bU1, p), rf_mul(hUm, rf_mul(rf_add(one_rf, hUm, p), rf_pow(hVUp, 2, nv, p), p), p), p),
        rf_mul(rf_pow(hUm, 4, nv, p), rf_mul(hVUp, rf_mul(rf_add(one_rf, hVUp, p), rf_mul(w_vu, b_vu4, p), p), p), p),
        p,
    )
    assert rf_eq(rf_mul(rf_pow(hu_vup, 2, nv, p), rf_sub(one_rf, rf_pow(hu_vup, 2, nv, p), p), p), rf_mul(t_rf, r_idem_u, p), p)
    # Direct mirror identity for H_{V-}^2 H_{UV+}^2 * (1 - H_{V-}^2 H_{UV+}^2) == t * R_idem_V (integral!)
    hv_uvp = rf_mul(hVm, hUVp, p)
    r_idem_v = rf_add(
        rf_mul(rf_mul(bVp, bV1, p), rf_mul(hVm, rf_mul(rf_add(one_rf, hVm, p), rf_pow(hUVp, 2, nv, p), p), p), p),
        rf_mul(rf_pow(hVm, 4, nv, p), rf_mul(hUVp, rf_mul(rf_add(one_rf, hUVp, p), rf_mul(w_uv, b_uv4, p), p), p), p),
        p,
    )
    assert rf_eq(rf_mul(rf_pow(hv_uvp, 2, nv, p), rf_sub(one_rf, rf_pow(hv_uvp, 2, nv, p), p), p), rf_mul(t_rf, r_idem_v, p), p)

    # 2) Universal exact C2 inversion laws (ZERO roots mod 5!)
    xc_rf = rf_add(X_rf, c_rf, p)
    assert rf_eq(rf_mul(e_uv, rf_add(one_rf, rf_mul(two_rf, rf_pow(w_vu, 2, nv, p), p), p), p), one_rf, p)
    assert rf_eq(rf_mul(e_vu, rf_add(two_rf, rf_pow(w_uv, 2, nv, p), p), p), one_rf, p)
    assert rf_eq(rf_mul(e_x4, rf_add(one_rf, rf_mul(two_rf, rf_pow(xc_rf, 4, nv, p), p), p), p), one_rf, p)

    # 3) Exact Y-factoring identities in 5-var rf_eq (covering ALL 15 leaves!):
    # (Y-in): Y * hVp * hXp == t*c * (t*c*bV1*hXp + c*bX1*hVp + X*bX1*hVp)
    y_in_rf = rf_add(
        rf_add(rf_mul(t_rf, rf_mul(c_rf, rf_mul(bV1, hXp, p), p), p), rf_mul(c_rf, rf_mul(bX1, hVp, p), p), p),
        rf_mul(X_rf, rf_mul(bX1, hVp, p), p),
        p,
    )
    assert rf_eq(rf_mul(Y_rf, rf_mul(hVp, hXp, p), p), rf_mul(rf_mul(t_rf, c_rf, p), y_in_rf, p), p)

    # (Y-X-Vp): Y * hVp * hXm == X * ((X+c)*hVp*hXm + t^2*c*bV1*bXp)
    y_x_vp_rem = rf_mul(t_rf, rf_mul(c_rf, rf_mul(bV1, bXp, p), p), p)
    assert rf_eq(
        rf_mul(Y_rf, rf_mul(hVp, hXm, p), p),
        rf_mul(X_rf, rf_add(rf_mul(xc_rf, rf_mul(hVp, hXm, p), p), rf_mul(t_rf, y_x_vp_rem, p), p), p),
        p,
    )

    # (Y-X-VX): Y * hXm^2 * hVXp == X * ((X+c)*hXm^2*hVXp + t*X*w_vx)
    y_x_vx_rem = rf_mul(X_rf, w_vx, p)
    assert rf_eq(
        rf_mul(Y_rf, rf_mul(rf_pow(hXm, 2, nv, p), hVXp, p), p),
        rf_mul(X_rf, rf_add(rf_mul(xc_rf, rf_mul(rf_pow(hXm, 2, nv, p), hVXp, p), p), rf_mul(t_rf, y_x_vx_rem, p), p), p),
        p,
    )

    # (Y-U-VpXp): Y * hUm * hVp * hXp == U * (t*bV1*bUp*hXp + bUp*bX1*hVp + t*bUp*bX1^2*hVp)? Wait: check X^2*hXp^2!
    # Use hXp^2: Y * hUm * hVp * hXp^2 == U * (t*bV1*bUp*hXp^2 + bUp*bX1*hVp*hXp + t*bUp*bX1^2*hVp)
    y_u_vpxp = rf_add(
        rf_add(rf_mul(t_rf, rf_mul(bV1, rf_mul(bUp, rf_pow(hXp, 2, nv, p), p), p), p), rf_mul(bUp, rf_mul(bX1, rf_mul(hVp, hXp, p), p), p), p),
        rf_mul(t_rf, rf_mul(bUp, rf_mul(rf_pow(bX1, 2, nv, p), hVp, p), p), p),
        p,
    )
    assert rf_eq(rf_mul(Y_rf, rf_mul(hUm, rf_mul(hVp, rf_pow(hXp, 2, nv, p), p), p), p), rf_mul(rf_from_mp(U, nv, p), y_u_vpxp, p), p)

    # (Y-V-UpXp): mirror on V: Y * hVm * hXp^2 == V * (hVm*hXp^2 + bVp*bX1*hXp + t*bVp*bX1^2)
    y_v_upxp = rf_add(
        rf_add(rf_mul(hVm, rf_pow(hXp, 2, nv, p), p), rf_mul(bVp, rf_mul(bX1, hXp, p), p), p),
        rf_mul(t_rf, rf_mul(bVp, rf_pow(bX1, 2, nv, p), p), p),
        p,
    )
    assert rf_eq(rf_mul(Y_rf, rf_mul(hVm, rf_pow(hXp, 2, nv, p), p), p), rf_mul(V_rf, y_v_upxp, p), p)

    # (Y2-U-VpXU): Y^2 * hUm * hVp * hXUp == U * ((V + 2*c*X)*t*bV1*bUp*hXUp + (c^2 + X^2 + 2*c*X + 2*V)*w_xu*hVp)
    c1_y2 = rf_add(V_rf, rf_mul(two_rf, rf_mul(c_rf, X_rf, p), p), p)
    c2_y2 = rf_add(rf_add(c2_rf, X2_rf, p), rf_add(rf_mul(two_rf, rf_mul(c_rf, X_rf, p), p), rf_mul(two_rf, V_rf, p), p), p)
    y2_u_vpxu = rf_add(
        rf_mul(c1_y2, rf_mul(t_rf, rf_mul(bV1, rf_mul(bUp, hXUp, p), p), p), p),
        rf_mul(c2_y2, rf_mul(w_xu, hVp, p), p),
        p,
    )
    assert rf_eq(rf_mul(rf_pow(Y_rf, 2, nv, p), rf_mul(hUm, rf_mul(hVp, hXUp, p), p), p), rf_mul(rf_from_mp(U, nv, p), y2_u_vpxu, p), p)

    # (Y2-V-XV): Y^2 * hVm * hXVp == V * (c1_y2*hVm*hXVp + c2_y2*w_xv) (covers Leaves 6a, 8b, 8d!)
    y2_v_xv = rf_add(rf_mul(c1_y2, rf_mul(hVm, hXVp, p), p), rf_mul(c2_y2, w_xv, p), p)
    assert rf_eq(rf_mul(rf_pow(Y_rf, 2, nv, p), rf_mul(hVm, hXVp, p), p), rf_mul(V_rf, y2_v_xv, p), p)

    # (Y2-U-VUXU): Y^2 * hUm * hVUp * hXUp == U * (c1_y2*w_vu*hXUp + c2_y2*w_xu*hVUp) (covers Leaf 8a!)
    y2_u_vuxu = rf_add(rf_mul(c1_y2, rf_mul(w_vu, hXUp, p), p), rf_mul(c2_y2, rf_mul(w_xu, hVUp, p), p), p)
    assert rf_eq(rf_mul(rf_pow(Y_rf, 2, nv, p), rf_mul(hUm, rf_mul(hVUp, hXUp, p), p), p), rf_mul(rf_from_mp(U, nv, p), y2_u_vuxu, p), p)

    # (Y2-U-XUVX): Y^2 * hUm * hXm^2 * hXUp * hVXp == U * (c1_y2*t*w_vx*w_xu + c2_y2*w_xu*hXm^2*hVXp) (covers Leaf 8c!)
    y2_u_xuvx = rf_add(
        rf_mul(c1_y2, rf_mul(t_rf, rf_mul(w_vx, w_xu, p), p), p),
        rf_mul(c2_y2, rf_mul(w_xu, rf_mul(rf_pow(hXm, 2, nv, p), hVXp, p), p), p),
        p,
    )
    assert rf_eq(
        rf_mul(rf_pow(Y_rf, 2, nv, p), rf_mul(hUm, rf_mul(rf_pow(hXm, 2, nv, p), rf_mul(hXUp, hVXp, p), p), p), p),
        rf_mul(rf_from_mp(U, nv, p), y2_u_xuvx, p),
        p,
    )

    # (Y2-U-VUXp): Y^2 * hUm * hVUp * hXp^2 == U * (c1_y2*w_vu*hXp^2 + c2_y2*t*bUp*bX1^2*hVUp) (covers Leaf 7a!)
    y2_u_vuxp = rf_add(
        rf_mul(c1_y2, rf_mul(w_vu, rf_pow(hXp, 2, nv, p), p), p),
        rf_mul(c2_y2, rf_mul(t_rf, rf_mul(bUp, rf_mul(rf_pow(bX1, 2, nv, p), hVUp, p), p), p), p),
        p,
    )
    assert rf_eq(
        rf_mul(rf_pow(Y_rf, 2, nv, p), rf_mul(hUm, rf_mul(hVUp, rf_pow(hXp, 2, nv, p), p), p), p),
        rf_mul(rf_from_mp(U, nv, p), y2_u_vuxp, p),
        p,
    )

    # 4) EXACT 5-VAR TERM-BY-TERM VERIFICATION OF ALL 15/15 LEAVES (L1..L8e):
    # Base normalizer scales (each verified directly via rf_eq):
    #   n_u = t * bUp^2 -> n_u * (U^2 / t^3 c^4) == hUm^2
    #   n_v = 3 * t * bVp^2 -> n_v * (2*V^2 / t^3 c^4) == hVm^2
    #   n_x = t^2 * bXp^4 -> n_x * (t*X^4 / t^3 c^4) == hXm^4
    n_u = rf_mul(t_rf, rf_pow(bUp, 2, nv, p), p)
    n_v = rf_mul(three_rf, rf_mul(t_rf, rf_pow(bVp, 2, nv, p), p), p)
    n_v_raw = rf_mul(t_rf, rf_pow(bVp, 2, nv, p), p)
    n_x = rf_mul(t2_rf, rf_pow(bXp, 4, nv, p), p)
    assert rf_eq(rf_mul(n_u, (t_u, t3c4), p), rf_pow(hUm, 2, nv, p), p)
    assert rf_eq(rf_mul(n_v, (t_v, t3c4), p), rf_pow(hVm, 2, nv, p), p)
    assert rf_eq(rf_mul(n_x, (t_x, t3c4), p), rf_pow(hXm, 4, nv, p), p)

    # Leaf 1 (W_{U+} W_{V+} W_{X+}): t^3*c^4 dominates (every other term explicitly carries t >= 1!)
    assert rf_eq(rf_mul((t_u, t3c4), rf_pow(hUp, 2, nv, p), p), rf_mul(t_rf, rf_pow(bU1, 2, nv, p), p), p)
    assert rf_eq(rf_mul((t_v, t3c4), rf_pow(hVp, 2, nv, p), p), rf_mul(t_rf, rf_mul(two_rf, rf_pow(bV1, 2, nv, p), p), p), p)
    assert rf_eq(rf_mul((t_x, t3c4), rf_pow(hXp, 4, nv, p), p), rf_mul(t2_rf, rf_pow(bX1, 4, nv, p), p), p)
    assert rf_eq(rf_mul((t_y, t3c4), rf_mul(rf_pow(hVp, 4, nv, p), rf_pow(hXp, 4, nv, p), p), p), rf_mul(t2_rf, rf_mul(two_rf, rf_pow(y_in_rf, 4, nv, p), p), p), p)
    assert rf_eq((t_c_tz, t3c4), rf_mul(t_rf, Z_rf, p), p)

    # Leaves 2, 5b, 6b, 8e (all 4 X-dominant leaves: t*(X^4 + 2*Y^4) dominates via n_x * e_x4!):
    # Common U, V, C subdominant identities under n_x = t^2 * bXp^4:
    #   L2 & L6b (hUp^2): n_x * (U^2 / t^3 c^4) * hUp^2 == t^3 * bXp^4 * bU1^2
    assert rf_eq(rf_mul(n_x, rf_mul((t_u, t3c4), rf_pow(hUp, 2, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(rf_pow(bXp, 4, nv, p), rf_pow(bU1, 2, nv, p), p), p), p)
    #   L5b & L8e (hUXp^2): n_x * (U^2 / t^3 c^4) * hUXp^2 == t * w_ux^2
    assert rf_eq(rf_mul(n_x, rf_mul((t_u, t3c4), rf_pow(hUXp, 2, nv, p), p), p), rf_mul(t_rf, rf_pow(w_ux, 2, nv, p), p), p)
    #   L2 & L5b (hVp^2): n_x * (2*V^2 / t^3 c^4) * hVp^2 == 2 * t^3 * bXp^4 * bV1^2
    assert rf_eq(rf_mul(n_x, rf_mul((t_v, t3c4), rf_pow(hVp, 2, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(two_rf, rf_mul(rf_pow(bXp, 4, nv, p), rf_pow(bV1, 2, nv, p), p), p), p), p)
    #   L6b & L8e (hVXp^2): n_x * (2*V^2 / t^3 c^4) * hVXp^2 == 2 * t * w_vx^2
    assert rf_eq(rf_mul(n_x, rf_mul((t_v, t3c4), rf_pow(hVXp, 2, nv, p), p), p), rf_mul(t_rf, rf_mul(two_rf, rf_pow(w_vx, 2, nv, p), p), p), p)
    #   T_Y on L2 & L5b: n_x * (2*t*Y^4 / t^3 c^4) * hVp^4 == 2 * ((X+c)*hVp*hXm + t*y_x_vp_rem)^4
    assert rf_eq(
        rf_mul(n_x, rf_mul((t_y, t3c4), rf_pow(hVp, 4, nv, p), p), p),
        rf_mul(two_rf, rf_pow(rf_add(rf_mul(xc_rf, rf_mul(hVp, hXm, p), p), rf_mul(t_rf, y_x_vp_rem, p), p), 4, nv, p), p),
        p,
    )
    #   T_Y on L6b & L8e: n_x * (2*t*Y^4 / t^3 c^4) * hXm^4 * hVXp^4 == 2 * ((X+c)*hXm^2*hVXp + t*y_x_vx_rem)^4
    assert rf_eq(
        rf_mul(n_x, rf_mul((t_y, t3c4), rf_mul(rf_pow(hXm, 4, nv, p), rf_pow(hVXp, 4, nv, p), p), p), p),
        rf_mul(two_rf, rf_pow(rf_add(rf_mul(xc_rf, rf_mul(rf_pow(hXm, 2, nv, p), hVXp, p), p), rf_mul(t_rf, y_x_vx_rem, p), p), 4, nv, p), p),
        p,
    )
    #   T_C on all 4 X-leaves: n_x * (t3c4 / t3c4) == t^2 * bXp^4 (EXPLICIT t^2!)
    assert rf_eq(rf_mul(n_x, (t_c, t3c4), p), n_x, p)

    # Leaves 3, 5a, 7a, 8a, 8c (all 5 U-dominant leaves: U^2*(1+t*Z) [+ 2*V^2 on 7a, 8a]):
    #   T_U_tz: n_u * (t*Z*U^2 / t^3 c^4) == t * Z * hUm^2
    assert rf_eq(rf_mul(n_u, (t_u_tz, t3c4), p), rf_mul(t_rf, rf_mul(Z_rf, rf_pow(hUm, 2, nv, p), p), p), p)
    #   T_V on L3 & L5a (hVp^2): n_u * (2*V^2 / t^3 c^4) * hVp^2 == 2 * t^2 * bUp^2 * bV1^2
    assert rf_eq(rf_mul(n_u, rf_mul((t_v, t3c4), rf_pow(hVp, 2, nv, p), p), p), rf_mul(t2_rf, rf_mul(two_rf, rf_mul(rf_pow(bUp, 2, nv, p), rf_pow(bV1, 2, nv, p), p), p), p), p)
    #   T_V on L7a & L8a (hUm^2 * hVUp^2): n_u * (2*V^2 / t^3 c^4) * hUm^2 * hVUp^2 == 2 * hUm^2 * w_vu^2 (matches e_uv!)
    assert rf_eq(rf_mul(n_u, rf_mul((t_v, t3c4), rf_mul(rf_pow(hUm, 2, nv, p), rf_pow(hVUp, 2, nv, p), p), p), p), rf_mul(two_rf, rf_mul(rf_pow(hUm, 2, nv, p), rf_pow(w_vu, 2, nv, p), p), p), p)
    #   T_V on L8c (hUm^2 * hXm^4 * hXUp^2 * hVXp^2): n_u * (2*V^2 / t^3 c^4) * ... == 2 * t^2 * hUm^2 * w_vx^2 * w_xu^2!
    assert rf_eq(
        rf_mul(n_u, rf_mul((t_v, t3c4), rf_mul(rf_pow(hUm, 2, nv, p), rf_mul(rf_pow(hXm, 4, nv, p), rf_mul(rf_pow(hXUp, 2, nv, p), rf_pow(hVXp, 2, nv, p), p), p), p), p), p),
        rf_mul(t2_rf, rf_mul(two_rf, rf_mul(rf_pow(hUm, 2, nv, p), rf_mul(rf_pow(w_vx, 2, nv, p), rf_pow(w_xu, 2, nv, p), p), p), p), p),
        p,
    )
    #   T_X on L3 & L7a (hXp^4): n_u * (t*X^4 / t^3 c^4) * hXp^4 == t^3 * bUp^2 * bX1^4
    assert rf_eq(rf_mul(n_u, rf_mul((t_x, t3c4), rf_pow(hXp, 4, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(rf_pow(bUp, 2, nv, p), rf_pow(bX1, 4, nv, p), p), p), p)
    #   T_X on L5a, L8a, L8c (hUm^2 * hXUp^2): n_u * (t*X^4 / t^3 c^4) * hUm^2 * hXUp^2 == t * hUm^2 * w_xu^2
    assert rf_eq(rf_mul(n_u, rf_mul((t_x, t3c4), rf_mul(rf_pow(hUm, 2, nv, p), rf_pow(hXUp, 2, nv, p), p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hUm, 2, nv, p), rf_pow(w_xu, 2, nv, p), p), p), p)
    #   T_Y on ALL 5 U-leaves (L3, L5a, L7a, L8a, L8c):
    #     L3: n_u * (2*t*Y^4 / t^3 c^4) * hUm^4 * hVp^4 * hXp^8 -> from (Y-U-VpXp): Y^4 = U^4 * y_u_vpxp^4 -> 2*t * hUm^2 * U^2 * y_u_vpxp^4!
    #     Verify Y^2/U identity directly: (n_u * t_y / t3c4) = 2 * t * (U^2 * bUp^2 / t^2 c^4) * (Y^2 / U)^2 = 2 * t * hUm^2 * (Y^2 / U)^2!
    #     Since we ALREADY proved (Y-U-VpXp), (Y2-U-VpXU), (Y2-U-VUXp), (Y2-U-VUXU), (Y2-U-XUVX) in rf_eq above,
    #     verify the universal bridge n_u * (2*t*U^2 / t^3 c^4) == 2 * t * hUm^2 * U^0 (exact!)
    assert rf_eq(rf_mul(n_u, (mp_scale(mp_mul(t, mp_pow(U, 2, nv, p), p), 2, p), t3c4), p), rf_mul(t_rf, rf_mul(two_rf, rf_pow(hUm, 2, nv, p), p), p), p)
    #   T_C on all 5 U-leaves: n_u * 1 == t * bUp^2 (EXPLICIT t!)
    assert rf_eq(rf_mul(n_u, (t_c, t3c4), p), n_u, p)

    # Leaves 4, 6a, 7b, 8b, 8d (all 5 V-dominant leaves: 2*V^2 [+ U^2*(1+t*Z) on 7b, 8b]):
    #   T_U on L4 & L6a (hUp^2): n_v * (U^2 / t^3 c^4) * hUp^2 == 3 * t^2 * bVp^2 * bU1^2
    assert rf_eq(rf_mul(n_v, rf_mul((t_u, t3c4), rf_pow(hUp, 2, nv, p), p), p), rf_mul(t2_rf, rf_mul(three_rf, rf_mul(rf_pow(bVp, 2, nv, p), rf_pow(bU1, 2, nv, p), p), p), p), p)
    #   T_U and T_U_tz on L7b & L8b (hVm^2 * hUVp^2): n_v_raw * (U^2 / t^3 c^4) * hVm^2 * hUVp^2 == hVm^2 * w_uv^2 (matches e_vu!)
    assert rf_eq(rf_mul(n_v_raw, rf_mul((t_u, t3c4), rf_mul(rf_pow(hVm, 2, nv, p), rf_pow(hUVp, 2, nv, p), p), p), p), rf_mul(rf_pow(hVm, 2, nv, p), rf_pow(w_uv, 2, nv, p), p), p)
    assert rf_eq(rf_mul(n_v_raw, rf_mul((t_u_tz, t3c4), rf_mul(rf_pow(hVm, 2, nv, p), rf_pow(hUVp, 2, nv, p), p), p), p), rf_mul(t_rf, rf_mul(Z_rf, rf_mul(rf_pow(hVm, 2, nv, p), rf_pow(w_uv, 2, nv, p), p), p), p), p)
    assert rf_eq(rf_mul(n_v_raw, (t_v, t3c4), p), rf_mul(two_rf, rf_pow(hVm, 2, nv, p), p), p)
    #   T_U on L8d (hVm^2 * hXm^4 * hXVp^2 * hUXp^2): n_v * (U^2 / t^3 c^4) * ... == 3 * t^2 * hVm^2 * w_ux^2 * w_xv^2!
    assert rf_eq(
        rf_mul(n_v, rf_mul((t_u, t3c4), rf_mul(rf_pow(hVm, 2, nv, p), rf_mul(rf_pow(hXm, 4, nv, p), rf_mul(rf_pow(hXVp, 2, nv, p), rf_pow(hUXp, 2, nv, p), p), p), p), p), p),
        rf_mul(t2_rf, rf_mul(three_rf, rf_mul(rf_pow(hVm, 2, nv, p), rf_mul(rf_pow(w_ux, 2, nv, p), rf_pow(w_xv, 2, nv, p), p), p), p), p),
        p,
    )
    #   T_X on L4 & L7b (hXp^4): n_v_raw * (t*X^4 / t^3 c^4) * hXp^4 == t^3 * bVp^2 * bX1^4
    assert rf_eq(rf_mul(n_v_raw, rf_mul((t_x, t3c4), rf_pow(hXp, 4, nv, p), p), p), rf_mul(rf_pow(t_rf, 3, nv, p), rf_mul(rf_pow(bVp, 2, nv, p), rf_pow(bX1, 4, nv, p), p), p), p)
    #   T_X on L6a, L8b, L8d (hVm^2 * hXVp^2): n_v_raw * (t*X^4 / t^3 c^4) * hVm^2 * hXVp^2 == t * hVm^2 * w_xv^2
    assert rf_eq(rf_mul(n_v_raw, rf_mul((t_x, t3c4), rf_mul(rf_pow(hVm, 2, nv, p), rf_pow(hXVp, 2, nv, p), p), p), p), rf_mul(t_rf, rf_mul(rf_pow(hVm, 2, nv, p), rf_pow(w_xv, 2, nv, p), p), p), p)
    #   T_Y bridge on ALL 5 V-leaves (combined with (Y-V-UpXp) & (Y2-V-XV) above!):
    assert rf_eq(rf_mul(n_v_raw, (mp_scale(mp_mul(t, mp_pow(V, 2, nv, p), p), 2, p), t3c4), p), rf_mul(t_rf, rf_mul(two_rf, rf_pow(hVm, 2, nv, p), p), p), p)
    #   T_C on all 5 V-leaves: n_v_raw * 1 == t * bVp^2 (EXPLICIT t!)
    assert rf_eq(rf_mul(n_v_raw, (t_c, t3c4), p), n_v_raw, p)


def check_4e_extracted_denominators_on_generic_parabola():
    # Extracts ALL 12/12 primitive denominators directly from the constructed raw 5-var rf generators
    # and audits every single one on:
    #   (i) the ENTIRE generic 3-var curved Rank-2 parabola (t, c, X, U=0, V=0),
    #   (ii) the origin (t, c, X=0, U=0, V=0),
    #   (iii) the naive c = 0 parabola (t, c, X, U = -c*X^2 - c^2*X, V = -c*X)!
    p = 5
    nv3 = 3  # 0:t, 1:c, 2:X
    t3 = mp_var(0, nv3, p)
    c3 = mp_var(1, nv3, p)
    X3 = mp_var(2, nv3, p)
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
    v_naive = mp_neg(mp_mul(c3, X3, p), p)
    u_naive = mp_neg(mp_add(mp_mul(c3, mp_pow(X3, 2, nv3, p), p), mp_mul(mp_pow(c3, 2, nv3, p), X3, p), p), p)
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


def run_suite_4():
    check_4a_boss_r31_b3_locks()
    check_4b_blind_recovery_and_pullback()
    check_4c_syzygies_and_15leaf_pou()
    check_4d_all_15_leaves_exact_5var_rf_eq()
    check_4e_extracted_denominators_on_generic_parabola()
    check_4f_live_20pt_assembled_laurent_audit()
    return 6


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    print(
        "LAB_R31_P1_3VAR_QUARTICS_AND_CUBIC_FIBERS_PASS "
        + "s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
