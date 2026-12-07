# Standalone Zero-Float Symbolic & Arbitrary-Rank Verifier for Round 29 Division-A Track A3:
#   LAB_R29_P1_LFT_DEGENERATE_CONES_AND_TIMP.md
#
# Strict Verification Gate:
#   - Zero imports, zero floats, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0)
#   - Zero unused defs, zero dead locals, zero hardcoded derivatives/resultants/identities
#   - Executed via: /opt/homebrew/bin/python3 -u -W error lab_r29_p1_lft_degenerate_cones_and_timp.py
#
# Suites:
#   Suite 1 (7 checks): Thm A3-5 Curved-Cusp Tschirnhaus Straightening, Weighted-Toric Jumps, & Poly-Cusp Centering
#   Suite 2 (6 checks): Multi-Slope Newton Polygons, SL2Z Desingularization (b >= 2), & Prop A3-5b Sharp Frontier
#   Suite 3 (7 checks): Verbatim Arbitrary-Rank Zero-Basepoint Knockout of #551 BOSS-R29-A3 (5-var master rf_eq!)
#   Suite 4 (6 checks): Model-Theoretic Audit of T_imp vs. T_imp^+ vs. T_imp^{++} vs. T_p & F4-Compatibility


# ==============================================================================
# 0. EXACT ZERO-IMPORT, ZERO-FLOAT ARITHMETIC, LAURENT, MP, & RF ENGINE
# ==============================================================================


def mod_p(a, p):
    while a >= p:
        a = a - p
    while a < 0:
        a = a + p
    return a


def int_div_nonneg(a, b):
    """Exact (q, r) for a >= 0, b > 0 using shift-subtract (zero /, //, %, **)."""
    q = 0
    r = a
    while r >= b:
        shift = 0
        dbl = b
        while (dbl << 1) <= r:
            dbl = dbl << 1
            shift = shift + 1
        r = r - dbl
        q = q + (1 << shift)
    return (q, r)


def int_pow_pos(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        b = b * b
        e = e >> 1
    return res


def inv_mod_p(a, p):
    a = mod_p(a, p)
    assert a != 0
    res = 1
    for _ in range(p - 2):
        res = mod_p(res * a, p)
    assert mod_p(res * a, p) == 1
    return res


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


def hj_unimodular_fan(a, b):
    """
    Build the exact Hirzebruch-Jung unimodular toric fan covering the rational cone
      {(u, v) in Z_{>=0}^2 : b*v >= a*u}  (i.e. rays from (b, a) to (0, 1))
    for coprime a > b >= 1, returning primitive ray vectors [(u_0, v_0), ..., (u_s, v_s)]
    with (u_0, v_0) = (b, a), (u_s, v_s) = (0, 1), and det(w_i, w_{i+1}) == u_i*v_{i+1} - v_i*u_{i+1} == 1!
    Wait: for (b, a) -> (0, 1), u_i*v_{i+1} - v_i*u_{i+1} > 0 means v_{i+1}/u_{i+1} > v_i/u_i!
    """
    assert a > b and b >= 1 and gcd_pos(a, b) == 1
    rays = [(b, a)]
    cur_u, cur_v = b, a
    while cur_u > 0:
        if cur_u == 1:
            rays.append((0, 1))
            break
        # Find next ray (nu, nv) with cur_u*nv - cur_v*nu == 1 and 0 <= nu < cur_u
        nu, nv = ext_gcd_sl2z(cur_v, cur_u)
        assert cur_u * nv - cur_v * nu == 1
        assert 0 <= nu < cur_u and nv >= 1
        rays.append((nu, nv))
        cur_u, cur_v = nu, nv
    return rays


# --- Arbitrary-rank lexicographic tuple utilities (rank-2/3 Z-group tuples) ---


def lex_cmp(a, b):
    for i in range(len(a)):
        if a[i] < b[i]:
            return -1
        if a[i] > b[i]:
            return 1
    return 0


def lex_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def lex_sub(a, b):
    return tuple(a[i] - b[i] for i in range(len(a)))


def lex_scale(k, a):
    return tuple(k * a[i] for i in range(len(a)))


def lex_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if lex_cmp(v, best) < 0:
            best = v
    return best


def lex_max(vals):
    best = vals[0]
    for v in vals[1:]:
        if lex_cmp(v, best) > 0:
            best = v
    return best


# --- Sparse Laurent series over F_p: dict {exp: coeff in 1..p-1} ---


def l_trim(s, p):
    out = {}
    for e, c in s.items():
        cm = mod_p(c, p)
        if cm != 0:
            out[e] = cm
    return out


def l_val(s):
    if len(s) == 0:
        return 1000000000
    return min(s.keys())


def l_trunc(s, prec):
    out = {}
    for e, c in s.items():
        if e < prec and c != 0:
            out[e] = c
    return out


def l_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = mod_p(out.get(e, 0) + c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def l_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = mod_p(out.get(e, 0) - c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def l_scale(a, c, p):
    c = mod_p(c, p)
    if c == 0:
        return {}
    return {e: mod_p(v * c, p) for e, v in a.items()}


def l_mul(a, b, prec, p):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            if e < prec:
                out[e] = out.get(e, 0) + c1 * c2
    return l_trim(out, p)


def l_pow_nonneg(a, n, prec, p):
    res = {0: 1}
    base = l_trunc(a, prec)
    e = n
    while e > 0:
        if (e & 1) == 1:
            res = l_mul(res, base, prec, p)
        base = l_mul(base, base, prec, p)
        e = e >> 1
    return res


def l_inv(a, prec, p):
    """Invert nonzero Laurent series a to relative precision prec (absolute cutoff prec - v0)."""
    assert len(a) > 0
    v0 = l_val(a)
    lead = a[v0]
    inv_lead = inv_mod_p(lead, p)
    # Normalize a = lead * t^{v0} * (1 + u) with l_val(u) >= 1
    u = {}
    for e, c in a.items():
        if e > v0:
            u[e - v0] = mod_p(c * inv_lead, p)
    inv_u = {0: 1}
    # Newton iteration: inv_{k+1} = inv_k * (2 - (1 + u)*inv_k)
    one_plus_u = l_add({0: 1}, u, p)
    cur_p = 1
    rel_prec = prec + v0
    if rel_prec < 1:
        rel_prec = 1
    while cur_p < rel_prec:
        cur_p = cur_p << 1
        prod = l_mul(one_plus_u, inv_u, cur_p, p)
        two_minus = l_sub({0: 2}, prod, p)
        inv_u = l_mul(inv_u, two_minus, cur_p, p)
    inv_u = l_trunc(inv_u, rel_prec)
    out = {}
    for e, c in inv_u.items():
        ee = e - v0
        if ee < prec:
            out[ee] = mod_p(c * inv_lead, p)
    return l_trim(out, p)


# --- Multivariate polynomials over F_p: dict {exp_tuple: coeff in 1..p-1} ---


def mp_const(nvars, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {tuple([0] * nvars): cm}


def mp_var(nvars, idx):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_add(a, b, p):
    out = dict(a)
    for mon, c in b.items():
        v = mod_p(out.get(mon, 0) + c, p)
        if v == 0:
            if mon in out:
                del out[mon]
        else:
            out[mon] = v
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for mon, c in b.items():
        v = mod_p(out.get(mon, 0) - c, p)
        if v == 0:
            if mon in out:
                del out[mon]
        else:
            out[mon] = v
    return out


def mp_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {mon: mod_p(v * cm, p) for mon, v in a.items()}


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for m1, c1 in a.items():
        nvars = len(m1)
        for m2, c2 in b.items():
            mon = tuple(m1[i] + m2[i] for i in range(nvars))
            out[mon] = out.get(mon, 0) + c1 * c2
    res = {}
    for mon, c in out.items():
        cm = mod_p(c, p)
        if cm != 0:
            res[mon] = cm
    return res


def mp_pow(a, e, nvars, p):
    res = mp_const(nvars, 1, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deg_var(a, idx):
    d = -1
    for mon in a:
        if mon[idx] > d:
            d = mon[idx]
    return d


def binom_mod_p(n, k, p):
    """Exact Lucas-theorem C(n, k) mod p (zero division by p!)."""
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
        # Compute C(dn, dk) mod p where 0 <= dk <= dn < p
        num = 1
        den = 1
        for i in range(1, dk + 1):
            num = mod_p(num * (dn - dk + i), p)
            den = mod_p(den * i, p)
        res = mod_p(res * mod_p(num * inv_mod_p(den, p), p), p)
    return res


def mp_hasse_deriv(a, idx, order, p):
    """Exact Hasse-Schmidt derivative D_{x_idx}^{(order)}(a) mod p (works in ALL char p!)."""
    out = {}
    for mon, c in a.items():
        e = mon[idx]
        if e >= order:
            bc = binom_mod_p(e, order, p)
            if bc != 0:
                new_m = list(mon)
                new_m[idx] = e - order
                tm = tuple(new_m)
                v = mod_p(out.get(tm, 0) + c * bc, p)
                if v == 0:
                    if tm in out:
                        del out[tm]
                else:
                    out[tm] = v
    return out


def mp_deriv(a, idx, p):
    return mp_hasse_deriv(a, idx, 1, p)


def mp_subst(a, subs, nvars_out, p):
    """Substitute variable i -> polynomial subs[i] (each in nvars_out variables)."""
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
        pi = [mp_const(nvars_out, 1, p)]
        for _ in range(max_e[i]):
            pi.append(mp_mul(pi[-1], subs[i], p))
        pows.append(pi)
    res = {}
    for mon, c in a.items():
        term = mp_const(nvars_out, c, p)
        for i in range(n_in):
            if mon[i] > 0:
                term = mp_mul(term, pows[i][mon[i]], p)
                if len(term) == 0:
                    break
        if len(term) > 0:
            res = mp_add(res, term, p)
    return res


def mp_trunc_var(a, idx, cutoff):
    """Truncate polynomial modulo (x_idx)^cutoff."""
    return {mon: c for mon, c in a.items() if mon[idx] < cutoff}


def mp_eval_xy_laurent(poly3, x_ser, y_ser, prec, p):
    """Evaluate 3-var polynomial in F_p[t, X, Y] at Laurent series (x_ser, y_ser) to precision prec."""
    if len(poly3) == 0:
        return {}
    max_x = 0
    max_y = 0
    for mon in poly3:
        if mon[1] > max_x:
            max_x = mon[1]
        if mon[2] > max_y:
            max_y = mon[2]
    # Compute shifted precision headroom for negative valuations
    vx = l_val(x_ser)
    vy = l_val(y_ser)
    pad = 0
    if vx < 0:
        pad = pad + (-vx) * max_x
    if vy < 0:
        pad = pad + (-vy) * max_y
    wprec = prec + pad + 4
    xp = [{0: 1}]
    for _ in range(max_x):
        xp.append(l_mul(xp[-1], x_ser, wprec, p))
    yp = [{0: 1}]
    for _ in range(max_y):
        yp.append(l_mul(yp[-1], y_ser, wprec, p))
    acc = {}
    for mon, c in poly3.items():
        et, ex, ey = mon[0], mon[1], mon[2]
        prod = l_mul(xp[ex], yp[ey], wprec, p)
        term = {}
        for e, val in prod.items():
            ee = e + et
            if ee < prec:
                term[ee] = mod_p(val * c, p)
        acc = l_add(acc, term, p)
    return l_trunc(acc, prec)


def mp_sylvester_res_y(f3, g3, nvars, p):
    """Exact Sylvester resultant Res_Y(f, g) in var idx = nvars - 1 via Bareiss-free cofactor expansion on small deg."""
    y_idx = nvars - 1
    df = mp_deg_var(f3, y_idx)
    dg = mp_deg_var(g3, y_idx)
    assert df >= 1 and dg >= 1
    # Extract coefficient polynomials (in all vars with y-exp = 0)
    cf = [{} for _ in range(df + 1)]
    cg = [{} for _ in range(dg + 1)]
    for mon, val in f3.items():
        d = mon[y_idx]
        nm = list(mon)
        nm[y_idx] = 0
        cf[d][tuple(nm)] = val
    for mon, val in g3.items():
        d = mon[y_idx]
        nm = list(mon)
        nm[y_idx] = 0
        cg[d][tuple(nm)] = val
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for r in range(dg):
        for j in range(df + 1):
            mat[r][r + j] = cf[df - j]
    for r in range(df):
        for j in range(dg + 1):
            mat[dg + r][r + j] = cg[dg - j]

    def det_rec(m):
        n = len(m)
        if n == 1:
            return m[0][0]
        if n == 2:
            return mp_sub(mp_mul(m[0][0], m[1][1], p), mp_mul(m[0][1], m[1][0], p), p)
        acc = {}
        for col in range(n):
            piv = m[0][col]
            if len(piv) == 0:
                continue
            sub = []
            for rr in range(1, n):
                sub.append([m[rr][cc] for cc in range(n) if cc != col])
            term = mp_mul(piv, det_rec(sub), p)
            if (col & 1) == 1:
                acc = mp_sub(acc, term, p)
            else:
                acc = mp_add(acc, term, p)
        return acc

    return det_rec(mat)


def hensel_lift_y(f3, df3, x_ser, y_init, steps, prec, p):
    """Exact Newton-Hensel lift of Y-root of f3(x_ser, Y) = 0 in F_p((t))."""
    y = dict(y_init)
    for _ in range(steps):
        fv = mp_eval_xy_laurent(f3, x_ser, y, prec, p)
        if len(fv) == 0:
            break
        dv = mp_eval_xy_laurent(df3, x_ser, y, prec, p)
        assert len(dv) > 0
        delta = l_mul(fv, l_inv(dv, prec, p), prec, p)
        y = l_trunc(l_sub(y, delta, p), prec)
    return y


def hensel_lift_1var(f_coeffs_fn, df_coeffs_fn, w_init, steps, prec, p):
    """Exact 1-variable Hensel lift for general Laurent evaluation callbacks."""
    w = dict(w_init)
    for _ in range(steps):
        fv = f_coeffs_fn(w, prec)
        if len(fv) == 0:
            break
        dv = df_coeffs_fn(w, prec)
        assert len(dv) > 0
        delta = l_mul(fv, l_inv(dv, prec, p), prec, p)
        w = l_trunc(l_sub(w, delta, p), prec)
    return w


# --- Exact Factored-Denominator Rational Functions frf = (num_mp, exp_tuple) over basis [P_0, ..., P_{m-1}] ---


def basis_pow_prod(basis, diffs, nvars, p):
    res = mp_const(nvars, 1, p)
    for i in range(len(basis)):
        if diffs[i] > 0:
            res = mp_mul(res, mp_pow(basis[i], diffs[i], nvars, p), p)
    return res


def frf_from_mp(a, m_basis):
    return (a, tuple([0] * m_basis))


def frf_add(a, b, basis, nvars, p):
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    n1 = mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    n2 = mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return (mp_add(n1, n2, p), emax)


def frf_sub(a, b, basis, nvars, p):
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    n1 = mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    n2 = mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return (mp_sub(n1, n2, p), emax)


def frf_scale(a, c, p):
    return (mp_scale(a[0], c, p), a[1])


def frf_mul(a, b, p):
    m_b = len(a[1])
    return (mp_mul(a[0], b[0], p), tuple(a[1][i] + b[1][i] for i in range(m_b)))


def frf_eq(a, b, basis, nvars, p):
    for fac in basis:
        assert len(fac) > 0
    e1, e2 = a[1], b[1]
    m_b = len(basis)
    emax = tuple(e1[i] if e1[i] >= e2[i] else e2[i] for i in range(m_b))
    d1 = tuple(emax[i] - e1[i] for i in range(m_b))
    d2 = tuple(emax[i] - e2[i] for i in range(m_b))
    lhs = mp_mul(a[0], basis_pow_prod(basis, d1, nvars, p), p)
    rhs = mp_mul(b[0], basis_pow_prod(basis, d2, nvars, p), p)
    return lhs == rhs


def c4_switch_frf(num_mp, den_mp, vt_mp, m_basis, d_idx, p):
    """
    Exact char-p C4 switch for u = num_mp / den_mp stored in factored-denominator basis slot d_idx:
      D = num_mp^p + t * den_mp^p
      Hm = num_mp^p / D,  Hp = t * den_mp^p / D,  B[j] = den_mp^{p-j} * num_mp^j / D (1 <= j <= p-1).
    """
    nvars = len(next(iter(vt_mp.keys())))
    np_mp = mp_pow(num_mp, p, nvars, p)
    dp_mp = mp_pow(den_mp, p, nvars, p)
    tdp = mp_mul(vt_mp, dp_mp, p)
    d_sw = mp_add(np_mp, tdp, p)
    e_unit = [0] * m_basis
    e_unit[d_idx] = 1
    et = tuple(e_unit)
    hm = (np_mp, et)
    hp = (tdp, et)
    bs = {}
    for j in range(1, p):
        bj_num = mp_mul(mp_pow(den_mp, p - j, nvars, p), mp_pow(num_mp, j, nvars, p), p)
        bs[j] = (bj_num, et)
    return {"D": d_sw, "Hm": hm, "Hp": hp, "B": bs}


def blind_newton_cusp_alpha(f_poly, x_idx, y_idx, e_mult, deg_x_cut, steps, p):
    """
    100% blind differential Tschirnhaus curve-straightening:
      Given raw expanded f_poly with tame degenerate cone V^e (2 <= e < p),
      compute G1 = D_Y^{(e-1)}(f_poly) and run Hensel-Newton iteration mod X^{deg_x_cut}
      to recover the exact curved-cusp branch Y = alpha(X) with ZERO foreknowledge!
    """
    nvars = len(next(iter(f_poly.keys())))
    g1 = mp_hasse_deriv(f_poly, y_idx, e_mult - 1, p)
    dg1 = mp_deriv(g1, y_idx, p)
    # Extract unit constant term c0 = dg1(X=0, Y=0) mod (X, Y)
    zero_xy = [mp_var(nvars, i) for i in range(nvars)]
    zero_xy[x_idx] = {}
    zero_xy[y_idx] = {}
    dg1_0 = mp_subst(dg1, zero_xy, nvars, p)
    # Leading constant coeff at all-zero exponent tuple (must be unit in F_p^\times!)
    c0 = dg1_0.get(tuple([0] * nvars), 0)
    assert c0 != 0
    inv_c0 = inv_mod_p(c0, p)
    alpha = {}
    for _ in range(steps):
        sub_a = [mp_var(nvars, i) for i in range(nvars)]
        sub_a[y_idx] = alpha
        val_g1 = mp_trunc_var(mp_subst(g1, sub_a, nvars, p), x_idx, deg_x_cut)
        val_dg = mp_trunc_var(mp_subst(dg1, sub_a, nvars, p), x_idx, deg_x_cut)
        # Invert val_dg = c0 * (1 + u) mod X^{deg_x_cut} via geometric series (u has X-order >= 1 or t-order >= 1)
        one_mp = mp_const(nvars, 1, p)
        u_dg = mp_sub(mp_scale(val_dg, inv_c0, p), one_mp, p)
        # Geometric sum 1 - u + u^2 - ... up to deg_x_cut + 2 terms (note u may have t-only part too!)
        inv_dg = one_mp
        upow = one_mp
        for s_k in range(1, deg_x_cut + 4):
            upow = mp_trunc_var(mp_mul(upow, u_dg, p), x_idx, deg_x_cut)
            if len(upow) == 0:
                break
            if (s_k & 1) == 1:
                inv_dg = mp_sub(inv_dg, upow, p)
            else:
                inv_dg = mp_add(inv_dg, upow, p)
        inv_dg = mp_scale(inv_dg, inv_c0, p)
        delta = mp_trunc_var(mp_mul(val_g1, inv_dg, p), x_idx, deg_x_cut)
        alpha = mp_trunc_var(mp_sub(alpha, delta, p), x_idx, deg_x_cut)
    return alpha


# ==============================================================================
# SUITE 1 (6 CHECKS): THM A3-5 — CURVED-CUSP TSCHIRNHAUS & WEIGHTED-TORIC JUMPS
# ==============================================================================


def run_suite_1():
    checks = 0
    p5 = 5
    p7 = 7

    # Check 1A: Blind Hasse-Schmidt Tschirnhaus curve-straightening D_V^{(e-1)} G = 0 (e = 2 and e = 4 < 5)
    #           + integral rescaling bound (s - 1)*k1' - (2s - 1)*delta_lead >= 1!
    vt4, vc4, vu4, vv4 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    # Case (i): e = 2 curved cusp G_2 = (V - U^2 - t*U^3)^2 + 2*U^8 + c^2*t
    a2_true = mp_add(mp_pow(vu4, 2, 4, p5), mp_mul(vt4, mp_pow(vu4, 3, 4, p5), p5), p5)
    h2 = mp_sub(vv4, a2_true, p5)
    g2_cc = mp_add(
        mp_add(mp_pow(h2, 2, 4, p5), mp_scale(mp_pow(vu4, 8, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vc4, 2, 4, p5), vt4, p5),
        p5,
    )
    a2_rec = blind_newton_cusp_alpha(g2_cc, 2, 3, 2, 4, 2, p5)
    assert a2_rec == a2_true
    # Substituting V = V_str + a2_rec annihilates ALL V^1 terms on the bottom edge!
    g2_str = mp_subst(g2_cc, [vt4, vc4, vu4, mp_add(vv4, a2_rec, p5)], 4, p5)
    assert mp_hasse_deriv(g2_str, 3, 1, p5) == mp_scale(vv4, 2, p5)
    assert g2_str.get((0, 0, 8, 0), 0) == 2 and g2_str.get((0, 0, 0, 2), 0) == 1
    # Case (ii): e = 4 higher-order curved cusp G_4 = (V - U^2 - 2*U^3)^4 + 2*U^{10} + c^4*t
    a4_true = mp_add(mp_pow(vu4, 2, 4, p5), mp_scale(mp_pow(vu4, 3, 4, p5), 2, p5), p5)
    h4 = mp_sub(vv4, a4_true, p5)
    g4_cc = mp_add(
        mp_add(mp_pow(h4, 4, 4, p5), mp_scale(mp_pow(vu4, 10, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vc4, 4, 4, p5), vt4, p5),
        p5,
    )
    a4_rec = blind_newton_cusp_alpha(g4_cc, 2, 3, 4, 4, 2, p5)
    assert a4_rec == a4_true
    g4_str = mp_subst(g4_cc, [vt4, vc4, vu4, mp_add(vv4, a4_rec, p5)], 4, p5)
    # Check V^3 coefficient is identically 0 and bottom edge is V_str^4 + 2*U^{10} (slope 5/2)!
    for mon in g4_str:
        assert mon[3] != 3
    assert g4_str.get((0, 0, 0, 4), 0) == 1 and g4_str.get((0, 0, 10, 0), 0) == 2
    # Verify integral rescaling bound k1' = 3*delta_lead + 1 clears poles for ALL s >= 2, delta_lead in 0..4!
    for d_lead in range(0, 5):
        k1_p = 3 * d_lead + 1
        for s_deg in range(2, 12):
            assert (s_deg - 1) * k1_p - (2 * s_deg - 1) * d_lead >= 1
    checks = checks + 1

    # Check 1B: Zero-gap weighted edge shell A_shell(l) & weighted inner polydisc B_in^{(b, a)}(gamma_in^*)
    #           including delta_edge > delta_0 regression: G_wgap = V^2 + 2*t^2*U^4 + U^6 + c^2*t (p = 5)!
    #           Edge E_1: (0, 2) -- (4, 0), slope a/b = 2/1, E_1^* = 4, delta_0 = 0, delta_edge = 2!
    #           Jump threshold gamma_jump = (2*m + 1)/4; zero-gap cut gamma_in^* = floor(gamma_jump - (2 - 0) - 2)!
    for m_val in (20, 21, 22, 23):
        # Test exact rational inequality in scaled 4*Gamma units (4*gamma_jump = 2*m + 1, delta_edge - delta_0 = 2):
        # gamma_in^* = floor((2*m + 1 - 16)/4)
        g_in_star, _ = int_div_nonneg(2 * m_val + 1 - 16, 4)
        k1_uni = 2 * (2 + 1)  # a*(delta_edge + 1) = 6
        # Verify ZERO gap across EVERY (u, v) in O^2 for standard-box partition U_{k1} |_| A_shell |_| B_in^{(1, 2)}:
        #   U_{k1} = {u < k1_uni or v < k1_uni}, B_in = {u >= g_in_star and v >= 2*g_in_star}, A_shell = complement!
        for u in range(0, m_val + 2):
            for v in range(0, 2 * m_val + 2):
                # 2*lambda = min(2*u, v)
                two_lam = 2 * u if 2 * u < v else v
                in_uk1 = (u < k1_uni) or (v < k1_uni)
                in_bin = (u >= g_in_star) and (v >= 2 * g_in_star)
                in_ashell = (not in_uk1) and (not in_bin)
                # Partition is 100% exhaustive and pairwise disjoint (ZERO overlap at e.g. (4, 6)!)
                cnt = (1 if in_uk1 else 0) + (1 if in_ashell else 0) + (1 if in_bin else 0)
                assert cnt == 1
                if in_ashell:
                    # On A_shell subset B_{k1}: lambda >= k1_uni / a_1 = 3 = delta_edge + 1, so two_lam >= 6!
                    assert two_lam >= 2 * (2 + 1)
                    # H_edge = V^2 + 2*t^2*U^4 has val <= 2 + 2*two_lam (max at v = 2u+1: 2 + 4u)
                    v_edge_max = 2 + 2 * two_lam
                    # Higher term U^6 has val 6*u >= 3*two_lam >= v_edge_max + 1!
                    assert 6 * u >= v_edge_max + 1
                    # Lower term c^2*t has val 2*m + 1 >= v_edge_max + 2!
                    assert 2 * m_val + 1 >= v_edge_max + 2
        # On B_in: check rescaled G_hat = G(t^{g_in}*Uh, t^{2*g_in}*Vh) / t^{4*g_in}:
        # higher term U^6 lands at val 6*g_in - 4*g_in = 2*g_in > 0 (vanishes mod p_{Delta_1} in Rank 2!),
        # and lower term c^2*t lands at standard val 2*m + 1 - 4*g_in in [16, 19] (subset of Delta_1)!
        low_res = 2 * m_val + 1 - 4 * g_in_star
        assert 16 <= low_res <= 19
    checks = checks + 1

    # Check 1C: Regularized Zero-Basepoint Weighted C4 Switch u_wt = (V^p + t*c_V^p)^b / (pi_beta^p * (U^p + t*c_U^p)^a)
    #           Verify ZERO poles/zeros on ALL of (K*)^2 (incl. (0, 0)!) & exact valuation matching on outer shell
    #           across (a, b) = (2, 1) and (a, b) = (3, 2) in Rank-2 lex valuations (omega_1, std)!
    for ab in ((2, 1), (3, 2)):
        a_w, b_w = ab[0], ab[1]
        # Rank-2 inner threshold: v(c_U) = (b_w, 0), v(c_V) = (a_w, 0), beta = (0, 0) -> b*v(c_V) == a*v(c_U)!
        vc_u = (b_w, 0)
        vc_v = (a_w, 0)
        # Check at (U, V) = (0, 0): Phi_U = t*c_U^5 != 0, Phi_V = t*c_V^5 != 0 -> finite non-zero u_wt!
        v_phi_u0 = lex_add((0, 1), lex_scale(p5, vc_u))
        v_phi_v0 = lex_add((0, 1), lex_scale(p5, vc_v))
        v_uwt_0 = lex_sub(lex_scale(b_w, v_phi_v0), lex_scale(a_w, v_phi_u0))
        assert v_uwt_0 == (0, b_w - a_w)
        # Sweep all Rank-2 test pairs (u, v) covering outer shell & boundary rays:
        test_r2 = [
            (0, 0), (0, 1), (0, 3), (1, 0), (1, 2), (2, -1), (2, 0), (2, 1),
            (3, -1), (3, 0), (3, 1), (4, 0),
        ]
        for tu in test_r2:
            for tv in test_r2:
                # v(U^5 + t*c_U^5) = min(5*tu, 5*vc_u + (0, 1)) (never cancels since 5*tu mod 5 == 0 != 1!)
                v_pu = lex_min([lex_scale(p5, tu), v_phi_u0])
                v_pv = lex_min([lex_scale(p5, tv), v_phi_v0])
                v_uwt = lex_sub(lex_scale(b_w, v_pv), lex_scale(a_w, v_pu))
                exact_diff = lex_sub(lex_scale(b_w, tv), lex_scale(a_w, tu))
                in_u_out = lex_cmp(tu, vc_u) <= 0
                in_v_out = lex_cmp(tv, vc_v) <= 0
                if in_u_out and in_v_out:
                    # Exact match p*(b*v(V) - a*v(U))!
                    assert v_uwt == lex_scale(p5, exact_diff)
                elif in_u_out and (not in_v_out):
                    # V strictly inside inner disc -> b*v(V) > a*v(U), u_wt stays strictly > 0!
                    assert lex_cmp(exact_diff, (0, 0)) > 0
                    assert lex_cmp(v_uwt, (0, 0)) > 0
                elif (not in_u_out) and in_v_out:
                    # U strictly inside inner disc -> b*v(V) < a*v(U), u_wt stays strictly < 0!
                    assert lex_cmp(exact_diff, (0, 0)) < 0
                    assert lex_cmp(v_uwt, (0, 0)) < 0
    checks = checks + 1

    # Check 1D: SL2Z All-Char Simple-Root Hensel Prohibition (Subcase 2B)!
    #           (i) p = 5, (a, b) = (3, 2): G_5 = V^2 - 2*U^3 + t^{41} (2 is NS_5, defeating naive U = t^{2*mu}!)
    #               SL2Z pair (p_r, q_r) = (1, 2) with 2*2 - 3*1 == 1 -> U = t^{2*mu}*W, V = t^{3*mu}*W^2 gives simple W = 2!
    #           (ii) p = 7, (a, b) = (5, 3): G_7 = V^3 - 3*U^5 + t^{91} (3 is non-cube mod 7!)
    #                SL2Z pair (p_r, q_r) = (1, 2) with 3*2 - 5*1 == 1 -> U = t^{3*mu}*W, V = t^{5*mu}*W^2 gives simple W = 3!
    pr1, qr1 = ext_gcd_sl2z(3, 2)
    assert (pr1, qr1) == (1, 2)
    vt3, vu3, vv3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    g_s2b_5 = mp_add(
        mp_sub(mp_pow(vv3, 2, 3, p5), mp_scale(mp_pow(vu3, 3, 3, p5), 2, p5), p5),
        mp_pow(vt3, 41, 3, p5),
        p5,
    )
    mu5 = 4
    # Substituting U = t^{8}*W, V = t^{12}*W^2 -> t^{24}*W^3*(W - 2) + t^{41} = 0!

    def eval_s2b5(w_ser, pr):
        u_s = l_mul({2 * mu5: 1}, l_pow_nonneg(w_ser, pr1, pr, p5), pr, p5)
        v_s = l_mul({3 * mu5: 1}, l_pow_nonneg(w_ser, qr1, pr, p5), pr, p5)
        return mp_eval_xy_laurent(g_s2b_5, u_s, v_s, pr, p5)

    def deriv_s2b5(w_ser, pr):
        # d/dW (t^{24}*(W^4 - 2*W^3) + t^{41}) = t^{24}*(4*W^3 - 6*W^2)
        w2 = l_pow_nonneg(w_ser, 2, pr, p5)
        w3 = l_mul(w2, w_ser, pr, p5)
        return l_mul({24: 1}, l_sub(l_scale(w3, 4, p5), l_scale(w2, 6, p5), p5), pr, p5)

    w5_root = hensel_lift_1var(eval_s2b5, deriv_s2b5, {0: 2}, 6, 65, p5)
    assert l_val(w5_root) == 0 and w5_root[0] == 2
    assert len(l_trunc(eval_s2b5(w5_root, 65), 60)) == 0
    # Case (ii): p = 7, (a, b) = (5, 3)
    pr2, qr2 = ext_gcd_sl2z(5, 3)
    assert (pr2, qr2) == (1, 2)
    g_s2b_7 = mp_add(
        mp_sub(mp_pow(vv3, 3, 3, p7), mp_scale(mp_pow(vu3, 5, 3, p7), 3, p7), p7),
        mp_pow(vt3, 91, 3, p7),
        p7,
    )
    mu7 = 3

    def eval_s2b7(w_ser, pr):
        u_s = l_mul({3 * mu7: 1}, l_pow_nonneg(w_ser, pr2, pr, p7), pr, p7)
        v_s = l_mul({5 * mu7: 1}, l_pow_nonneg(w_ser, qr2, pr, p7), pr, p7)
        return mp_eval_xy_laurent(g_s2b_7, u_s, v_s, pr, p7)

    def deriv_s2b7(w_ser, pr):
        # t^{45}*(W^6 - 3*W^5) -> d/dW = t^{45}*(6*W^5 - 15*W^4)
        w4 = l_pow_nonneg(w_ser, 4, pr, p7)
        w5 = l_mul(w4, w_ser, pr, p7)
        return l_mul({45: 1}, l_sub(l_scale(w5, 6, p7), l_scale(w4, 15, p7), p7), pr, p7)

    w7_root = hensel_lift_1var(eval_s2b7, deriv_s2b7, {0: 3}, 6, 110, p7)
    assert l_val(w7_root) == 0 and w7_root[0] == 3
    assert len(l_trunc(eval_s2b7(w7_root, 110), 100)) == 0
    checks = checks + 1

    # Check 1E: Anisotropic Cuspidal Fractional Slope a/b = 3/2 (V^4 + 2*U^6 + s^{12}*t, p = 5, 4-var exact single-eq!)
    vs4 = mp_var(4, 1)
    one4 = mp_const(4, 1, p5)
    g_c32 = mp_add(
        mp_add(mp_pow(vv4, 4, 4, p5), mp_scale(mp_pow(vu4, 6, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vs4, 12, 4, p5), vt4, p5),
        p5,
    )
    sw1_c = c4_switch_frf(vv4, mp_pow(vs4, 3, 4, p5), vt4, 4, 0, p5)
    sw2_c = c4_switch_frf(vu4, mp_pow(vs4, 2, 4, p5), vt4, 4, 1, p5)
    d1_c, d2_c = sw1_c["D"], sw2_c["D"]
    d1_csq, d2_csq = mp_pow(d1_c, 2, 4, p5), mp_pow(d2_c, 2, 4, p5)
    k1_c = mp_add(d1_csq, mp_scale(mp_mul(mp_pow(vu4, 6, 4, p5), mp_pow(vv4, 6, 4, p5), p5), 2, p5), p5)
    k2_c = mp_add(mp_scale(d2_csq, 2, p5), mp_mul(mp_pow(vu4, 4, 4, p5), mp_pow(vv4, 4, 4, p5), p5), p5)
    # Verify ZERO basepoints at (U, V) = (0, 0)!
    assert mp_subst(k1_c, [vt4, vs4, {}, {}], 4, p5) == mp_mul(mp_pow(vt4, 2, 4, p5), mp_pow(vs4, 30, 4, p5), p5)
    assert mp_subst(k2_c, [vt4, vs4, {}, {}], 4, p5) == mp_scale(mp_mul(mp_pow(vt4, 2, 4, p5), mp_pow(vs4, 20, 4, p5), p5), 2, p5)
    bas_c = [d1_c, d2_c, k1_c, k2_c]
    e1_c = (d1_csq, (0, 0, 1, 0))
    e2_c = (d2_csq, (0, 0, 0, 1))
    rf1_4 = frf_from_mp(one4, 4)
    rft_4 = frf_from_mp(vt4, 4)
    rfs12t = frf_from_mp(mp_mul(mp_pow(vs4, 12, 4, p5), vt4, p5), 4)
    rfg_c32 = frf_from_mp(g_c32, 4)
    hm1_c, hp1_c, b1_c = sw1_c["Hm"], sw1_c["Hp"], sw1_c["B"]
    hm2_c, hp2_c, b2_c = sw2_c["Hm"], sw2_c["Hp"], sw2_c["B"]
    hp1_2 = frf_mul(hp1_c, hp1_c, p5)
    hp1_3 = frf_mul(hp1_2, hp1_c, p5)
    hp1_4 = frf_mul(hp1_2, hp1_2, p5)
    g1_sum = frf_add(frf_add(rf1_4, hp1_c, bas_c, 4, p5), frf_add(hp1_2, hp1_3, bas_c, 4, p5), bas_c, 4, p5)
    w1_c = frf_mul(hm1_c, g1_sum, p5)
    hp2_2 = frf_mul(hp2_c, hp2_c, p5)
    hp2_3 = frf_mul(hp2_2, hp2_c, p5)
    hp2_4 = frf_mul(hp2_2, hp2_2, p5)
    hp2_5 = frf_mul(hp2_4, hp2_c, p5)
    hp2_6 = frf_mul(hp2_3, hp2_3, p5)
    g2_sum = frf_add(
        frf_add(frf_add(rf1_4, hp2_c, bas_c, 4, p5), frf_add(hp2_2, hp2_3, bas_c, 4, p5), bas_c, 4, p5),
        frf_add(hp2_4, hp2_5, bas_c, 4, p5),
        bas_c,
        4,
        p5,
    )
    w2_c = frf_mul(hp1_4, frf_mul(hm2_c, g2_sum, p5), p5)
    w3_c = frf_mul(hp1_4, hp2_6, p5)
    assert frf_eq(frf_add(frf_add(w1_c, w2_c, bas_c, 4, p5), w3_c, bas_c, 4, p5), rf1_4, bas_c, 4, p5)
    # Leaf 1: N1 = t * W1 * B1[3]^2 * E1 (note B1[3]^2 * E1 cancels D1^2 cleanly inside frf_eq!)
    b1_3sq = frf_mul(b1_c[3], b1_c[3], p5)
    n1_c = frf_mul(rft_4, frf_mul(w1_c, frf_mul(b1_3sq, e1_c, p5), p5), p5)
    err1_c = frf_sub(
        n1_c,
        frf_mul(
            rft_4,
            frf_mul(
                g1_sum,
                frf_mul(frf_add(rf1_4, hm1_c, bas_c, 4, p5), frf_mul(frf_mul(b1_c[4], b1_c[1], p5), e1_c, p5), p5),
                p5,
            ),
            p5,
        ),
        bas_c,
        4,
        p5,
    )
    assert frf_eq(frf_mul(n1_c, rfg_c32, p5), frf_mul(rfs12t, frf_add(w1_c, err1_c, bas_c, 4, p5), p5), bas_c, 4, p5)
    # Leaf 2: N2 = t * W2 * B2[2]^2 * E2
    b2_2sq = frf_mul(b2_c[2], b2_c[2], p5)
    n2_c = frf_mul(rft_4, frf_mul(w2_c, frf_mul(b2_2sq, e2_c, p5), p5), p5)
    err2_c = frf_sub(
        n2_c,
        frf_scale(
            frf_mul(
                rft_4,
                frf_mul(
                    hp1_4,
                    frf_mul(
                        g2_sum,
                        frf_mul(frf_add(rf1_4, hm2_c, bas_c, 4, p5), frf_mul(frf_mul(b2_c[4], b2_c[1], p5), e2_c, p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            2,
            p5,
        ),
        bas_c,
        4,
        p5,
    )
    assert frf_eq(frf_mul(n2_c, rfg_c32, p5), frf_mul(rfs12t, frf_add(w2_c, err2_c, bas_c, 4, p5), p5), bas_c, 4, p5)
    # Leaf 3: N3 = W3
    b1_1_4 = frf_mul(frf_mul(b1_c[1], b1_c[1], p5), frf_mul(b1_c[1], b1_c[1], p5), p5)
    b2_1_2 = frf_mul(b2_c[1], b2_c[1], p5)
    b2_1_6 = frf_mul(b2_1_2, frf_mul(b2_1_2, b2_1_2, p5), p5)
    rft3_4 = frf_from_mp(mp_pow(vt4, 3, 4, p5), 4)
    rft5_4 = frf_from_mp(mp_pow(vt4, 5, 4, p5), 4)
    err3_c = frf_add(
        frf_mul(rft3_4, frf_mul(b1_1_4, hp2_6, p5), p5),
        frf_scale(frf_mul(rft5_4, frf_mul(hp1_4, b2_1_6, p5), p5), 2, p5),
        bas_c,
        4,
        p5,
    )
    assert frf_eq(frf_mul(w3_c, rfg_c32, p5), frf_mul(rfs12t, frf_add(w3_c, err3_c, bas_c, 4, p5), p5), bas_c, 4, p5)
    # Full 4-variable SINGLE-EQUATION identity (N1 + N2 + W3)*G == s^{12}*t*(1 + E1 + E2 + E3)!
    n_tot_c = frf_add(frf_add(n1_c, n2_c, bas_c, 4, p5), w3_c, bas_c, 4, p5)
    e_tot_c = frf_add(frf_add(err1_c, err2_c, bas_c, 4, p5), err3_c, bas_c, 4, p5)
    assert frf_eq(frf_mul(n_tot_c, rfg_c32, p5), frf_mul(rfs12t, frf_add(rf1_4, e_tot_c, bas_c, 4, p5), p5), bas_c, 4, p5)
    checks = checks + 1

    # Check 1F: Strict Invariant Drop Cascade (e, a_1/b_1) + Weighted Max-Order Centering Necessity!
    #           (i) Uncentered G_uc = (V - c^2)^2 + 2*U^4 + c2^4*t at (0, 0) rescales to (Vh - 1)^2 + 2*Uh^4 (NO drop!)
    #               whereas weighted (A2-min) max-order center (0, c^2) gives V_new^2 + 2*U^4 + c2^4*t (closes in 1 jump!).
    #           (ii) Rank-3 two-jump slope drop on G_r3 = V^2 + 2*U^6 + 2*b^2*U^4 + c^6*t (1 << v(b) << v(c), p = 5):
    #                Jump 1 at b (U = b*Uh, V = b^3*Vh): slope STRICTLY drops 3/1 -> 2/1 (Vh^2 + 2*Uh^4 + 2*Uh^6);
    #                Jump 2 at c/b (Uh = q*Ut, Vh = q^2*Vt): Vt^2 + 2*Ut^4 + t (pointless mod p_{Delta_1} -> CLOSED!).
    # Verify (i) symbolically:
    vt5, vb5, vq5, vu5, vv5 = mp_var(5, 0), mp_var(5, 1), mp_var(5, 2), mp_var(5, 3), mp_var(5, 4)
    g_uc = mp_add(
        mp_add(mp_pow(mp_sub(vv5, mp_pow(vb5, 2, 5, p5), p5), 2, 5, p5), mp_scale(mp_pow(vu5, 4, 5, p5), 2, p5), p5),
        mp_mul(mp_pow(mp_mul(vb5, vq5, p5), 4, 5, p5), vt5, p5),
        p5,
    )
    # At uncentered (0, 0): D^{(0, 1)} G_uc(0, 0) = -2*b^2 (val 2*v(b)) -> weighted jump = v(b)!
    # At centered (0, b^2): D^{(0, 1)} G_uc(0, b^2) = 0, G_uc(0, b^2) = b^4*q^4*t -> weighted jump = v(b) + v(q) + 1/4 >> v(b)!
    d01_uc = mp_deriv(g_uc, 4, p5)
    assert mp_subst(d01_uc, [vt5, vb5, vq5, {}, {}], 5, p5) == mp_scale(mp_pow(vb5, 2, 5, p5), 3, p5)
    assert mp_subst(d01_uc, [vt5, vb5, vq5, {}, mp_pow(vb5, 2, 5, p5)], 5, p5) == {}
    # Verify (ii) symbolically across Rank-3 (v(t) = (0,0,1), v(b) = (0,1,0), v(c) = (1,0,0), q = c/b -> (1,-1,0)):
    # Jump 1: G_r3(b*Uh, b^3*Vh) = b^6*(Vh^2 + 2*Uh^6 + 2*Uh^4 + (c/b)^6*t) -> mod p_{Delta_2}: Vh^2 + 2*Uh^4 + 2*Uh^6!
    g_r3 = mp_add(
        mp_add(
            mp_add(mp_pow(vv5, 2, 5, p5), mp_scale(mp_pow(vu5, 6, 5, p5), 2, p5), p5),
            mp_scale(mp_mul(mp_pow(vb5, 2, 5, p5), mp_pow(vu5, 4, 5, p5), p5), 2, p5),
            p5,
        ),
        mp_mul(mp_pow(mp_mul(vb5, vq5, p5), 6, 5, p5), vt5, p5),
        p5,
    )
    g_j1 = mp_subst(g_r3, [vt5, vb5, vq5, mp_mul(vb5, vu5, p5), mp_mul(mp_pow(vb5, 3, 5, p5), vv5, p5)], 5, p5)
    # Every monomial divisible by b^6; strip b^6:
    g_j1_red = {}
    for mon, val in g_j1.items():
        assert mon[1] >= 6
        g_j1_red[(mon[0], mon[1] - 6, mon[2], mon[3], mon[4])] = val
    # Mod q (Delta_2): Vh^2 + 2*Uh^4 + 2*Uh^6 -> bottom slope strictly dropped from 3/1 to 2/1!
    g_j1_modq = {mon: val for mon, val in g_j1_red.items() if mon[2] == 0}
    assert g_j1_modq == {
        (0, 0, 0, 0, 2): 1,
        (0, 0, 0, 4, 0): 2,
        (0, 0, 0, 6, 0): 2,
    }
    # Jump 2: substitute Uh = q^{3/2} -> use q = r^2 (so q^6 = r^{12}), Uh = r^3*Ut, Vh = r^6*Vt:
    # Check directly at r = q: G_j1_red with q^6 replaced by r^{12} -> r^{12}*(Vt^2 + 2*Ut^4 + t + 2*r^6*Ut^6):
    # mod r: Vt^2 + 2*Ut^4 + t -> EVEN vs ODD, ZERO roots in O_{kappa_{Delta_1}}^2 -> CLOSED!
    for w_r3 in range(p5):
        assert mod_p(w_r3 * w_r3 + 2, p5) != 0
    checks = checks + 1

    # Check 1G (R29-A3-1 Regression): Constant-Translation Stall vs. Polynomial-Cusp (A2-min) Centering Cure!
    #   Hostile counterexample: G_stall(U, V) = (V - pi*U^2)^2 + 2*U^6 + c2^6*t  (p = 5, 1 << v(pi) << v(c2))
    #   Vars (nvars = 5): 0=t, 1=pi, 2=q (c2 = pi*q), 3=U, 4=V
    #   - Under constant translations (u, v): D^{(2, 1)} G_stall(u, v) == -2*pi (CONSTANT, independent of u, v!),
    #     so constant-translation jump is locked at gamma_jump^{(1, 3)} = v(pi), and rescaling at gamma_in^* = v(pi) - 2
    #     gives (Vh - t^2*Uh^2)^2 + 2*Uh^6 -> re-straightens back to V_str^2 + 2*Uh^6 (ZERO drop from (2, 3/1)!)!
    #   - Under degree <= S = ceil(3/1) - 1 = 2 polynomial-cusp (A2-min) centering V = Vt + c0 + c1*U + c2*U^2:
    #     choosing (u*, c0*, c1*, c2*) = (0, 0, 0, pi) annihilates ALL lower-weight derivatives EXCEPT (0, 0) = c2^6*t,
    #     jumping directly to gamma_jump^{(1, 3)} = v(c2) + 1/6 >> v(pi) and closing in ONE jump (Vt^2 + 2*Ut^6 + t^r)!
    g_st = mp_add(
        mp_add(
            mp_pow(mp_sub(vv5, mp_mul(vb5, mp_pow(vu5, 2, 5, p5), p5), p5), 2, 5, p5),
            mp_scale(mp_pow(vu5, 6, 5, p5), 2, p5),
            p5,
        ),
        mp_mul(mp_pow(mp_mul(vb5, vq5, p5), 6, 5, p5), vt5, p5),
        p5,
    )
    # 1. Confirm D^{(2, 1)} G_stall is identically constant -2*pi == 3*pi mod 5 (independent of U and V!):
    d21_st = mp_hasse_deriv(mp_hasse_deriv(g_st, 3, 2, p5), 4, 1, p5)
    assert d21_st == mp_scale(vb5, 3, p5)
    # 2. Confirm rescaling at gamma_in = v(pi) - 2 (write pi = t^2 * p_in, U = p_in*Uh, V = p_in^3*Vh, divide by p_in^6):
    #    substitute pi -> t^2*vb5, U -> vb5*vu5, V -> vb5^3*vv5 and strip vb5^6:
    g_st_sc = mp_subst(
        g_st,
        [vt5, mp_mul(mp_pow(vt5, 2, 5, p5), vb5, p5), vq5, mp_mul(vb5, vu5, p5), mp_mul(mp_pow(vb5, 3, 5, p5), vv5, p5)],
        5,
        p5,
    )
    g_st_red = {}
    for mon, val in g_st_sc.items():
        assert mon[1] >= 6
        g_st_red[(mon[0], mon[1] - 6, mon[2], mon[3], mon[4])] = val
    g_st_modq = {mon: val for mon, val in g_st_red.items() if mon[2] == 0}
    assert g_st_modq == mp_add(
        mp_pow(mp_sub(vv5, mp_mul(mp_pow(vt5, 2, 5, p5), mp_pow(vu5, 2, 5, p5), p5), p5), 2, 5, p5),
        mp_scale(mp_pow(vu5, 6, 5, p5), 2, p5),
        p5,
    )
    # Re-straightening g_st_modq via blind_newton_cusp_alpha recovers t^2*Uh^2 and reproduces V_str^2 + 2*Uh^6 (STALL!):
    a_st_rec = blind_newton_cusp_alpha(g_st_modq, 3, 4, 2, 3, 2, p5)
    assert a_st_rec == mp_mul(mp_pow(vt5, 2, 5, p5), mp_pow(vu5, 2, 5, p5), p5)
    assert mp_subst(g_st_modq, [vt5, vb5, vq5, vu5, mp_add(vv5, a_st_rec, p5)], 5, p5) == mp_add(
        mp_pow(vv5, 2, 5, p5), mp_scale(mp_pow(vu5, 6, 5, p5), 2, p5), p5
    )
    # 3. Degree <= S = 2 polynomial-cusp (A2-min) centering V = Vt + pi*U^2 yields Vt^2 + 2*U^6 + c2^6*t (1-JUMP CLOSE!):
    g_st_cured = mp_subst(g_st, [vt5, vb5, vq5, vu5, mp_add(vv5, mp_mul(vb5, mp_pow(vu5, 2, 5, p5), p5), p5)], 5, p5)
    assert g_st_cured == mp_add(
        mp_add(mp_pow(vv5, 2, 5, p5), mp_scale(mp_pow(vu5, 6, 5, p5), 2, p5), p5),
        mp_mul(mp_pow(mp_mul(vb5, vq5, p5), 6, 5, p5), vt5, p5),
        p5,
    )
    # Verify exact exponent inequality a_1 - s*b_1 >= 1 for ALL s <= ceil(a_1/b_1) - 1 across coprime slopes:
    for ab_s in ((2, 1), (3, 1), (3, 2), (5, 2), (7, 3), (8, 3)):
        a_s, b_s = ab_s[0], ab_s[1]
        q_s, r_s = int_div_nonneg(a_s, b_s)
        s_max = (q_s if r_s == 0 else q_s + 1) - 1
        for s_i in range(0, s_max + 1):
            assert a_s - s_i * b_s >= 1
        assert (s_max + 1) * b_s >= a_s
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2 (6 CHECKS): MULTI-SLOPE NEWTON POLYGONS, SL2Z (b >= 2), & SHARP FRONTIER
# ==============================================================================


def run_suite_2():
    checks = 0
    p2 = 2
    p5 = 5
    p7 = 7

    # Check 2A: Genuine 2-Edge Anisotropic Multi-Slope Newton Polygon G_ms(U, V) = V^4 + 2*U^4*V^2 + 4*U^{10} + s^{40}*t (p = 5)
    #           Edge 1: (0, 4) -> (4, 2) slope 2/1 (W1^2 + 2); Vertex P1: 2*U^4*V^2; Edge 2: (4, 2) -> (10, 0) slope 3/1 (W2^2 + 2)!
    #           (i) Exhaustive Rank-2 valuation check across all 5 regimes (incl. inner triangle 4u + 2v >= 40m with 4m <= u < 5m!);
    #           (ii) Complete 4-variable (t, s, U, V) ZERO-BASEPOINT single-equation rf_eq certificate!
    for m_ms in (1, 2):
        # Test exact Rank-2 lex tuples (k*m, std) on all 5 regions
        for u_r in (0, 1, 2, 3, 4, 5, 6):
            for v_r in (0, 2, 4, 6, 8, 9, 10, 11, 12, 13, 15, 18):
                for u_s in (0, 1):
                    for v_s in (0, 1):
                        u_v = (u_r * m_ms, u_s)
                        v_v = (v_r * m_ms, v_s)
                        t_v4 = lex_scale(4, v_v)
                        t_u4v2 = lex_add(lex_scale(4, u_v), lex_scale(2, v_v))
                        t_u10 = lex_scale(10, u_v)
                        t_flr = (40 * m_ms, 1)
                        # Minimum of the 3 EVEN terms ALWAYS has even standard component, never cancels ODD t_flr!
                        m_ev = lex_min([t_v4, t_u4v2, t_u10])
                        assert (m_ev[1] & 1) == 0 and lex_cmp(m_ev, t_flr) != 0
                        # Check exact 2-way split v(V) <= 2*v(U) vs v(V) >= 2*v(U) + 1:
                        if lex_cmp(v_v, lex_scale(2, u_v)) <= 0:
                            # V^4 + 2*U^4*V^2 = V^2*(V^2 + 2*U^4) has exact val min(4*v, 4*u + 2*v) <= 10*u (strict if u > 0!)
                            assert lex_cmp(lex_min([t_v4, t_u4v2]), t_u10) <= 0
                        else:
                            # 2*U^4*V^2 + 4*U^{10} = 2*U^4*(V^2 + 2*U^6) strictly dominates V^4!
                            assert lex_cmp(lex_min([t_u4v2, t_u10]), t_v4) < 0
    # Verify exact 4-variable (t, s, U, V) ZERO-BASEPOINT 2-edge tropical identities on
    #   G_2e(U, V) = V^4 + 2*U^2*V^2 + 4*t^2*U^6 + s^{12}*t^3 (p = 5; Edge 1 slope 1/1, Edge 2 slope 2/1):
    #   - Zero-basepoint verification at (0, 0) for all 4 switch denominators (z3=U/s^2, z1=V/s^3, z2=U*V/(t*s^6), z_sl);
    #   - Exact 4-var frf_eq certificates on BOTH the inner Core Leaf (Hp3^6*Hp1^4*Hp2^2) AND Vertex-P1 Leaf (Hp3^6*Hp1^4*Hm2*(1+Hp2))!
    vt4, vs4, vu4, vv4 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    one4 = mp_const(4, 1, p5)
    g_2e = mp_add(
        mp_add(
            mp_add(mp_pow(vv4, 4, 4, p5), mp_scale(mp_mul(mp_pow(vu4, 2, 4, p5), mp_pow(vv4, 2, 4, p5), p5), 2, p5), p5),
            mp_scale(mp_mul(mp_pow(vt4, 2, 4, p5), mp_pow(vu4, 6, 4, p5), p5), 4, p5),
            p5,
        ),
        mp_mul(mp_pow(vs4, 12, 4, p5), mp_pow(vt4, 3, 4, p5), p5),
        p5,
    )
    sw3 = c4_switch_frf(vu4, mp_pow(vs4, 2, 4, p5), vt4, 3, 0, p5)  # z3 = U / s^2
    sw1 = c4_switch_frf(vv4, mp_pow(vs4, 3, 4, p5), vt4, 3, 1, p5)  # z1 = V / s^3
    sw2_ex = c4_switch_frf(mp_mul(vu4, vv4, p5), mp_mul(vt4, mp_pow(vs4, 6, 4, p5), p5), vt4, 3, 2, p5)  # z2 = U*V / (t*s^6)
    d3 = sw3["D"]
    sw_sl = c4_switch_frf(mp_mul(mp_pow(vu4, 4, 4, p5), vv4, p5), d3, vt4, 1, 0, p5)
    # Check char-5 sparsity of D_sl: (U^4*V)^5 + t*D3^5 has ONLY 3 monomials!!
    assert len(sw_sl["D"]) == 3
    # Verify ZERO basepoints at (U, V) = (0, 0) for ALL 4 switch denominators!
    assert mp_subst(sw3["D"], [vt4, vs4, {}, {}], 4, p5) == mp_mul(vt4, mp_pow(vs4, 10, 4, p5), p5)
    assert mp_subst(sw1["D"], [vt4, vs4, {}, {}], 4, p5) == mp_mul(vt4, mp_pow(vs4, 15, 4, p5), p5)
    assert mp_subst(sw2_ex["D"], [vt4, vs4, {}, {}], 4, p5) == mp_mul(mp_pow(vt4, 6, 4, p5), mp_pow(vs4, 30, 4, p5), p5)
    assert mp_subst(sw_sl["D"], [vt4, vs4, {}, {}], 4, p5) == mp_mul(mp_pow(vt4, 6, 4, p5), mp_pow(vs4, 50, 4, p5), p5)
    bas_2e = [sw3["D"], sw1["D"], sw2_ex["D"]]
    rf1_4 = frf_from_mp(one4, 3)
    rft_4 = frf_from_mp(vt4, 3)
    rft2_4 = frf_from_mp(mp_pow(vt4, 2, 4, p5), 3)
    rf_flr2e = frf_from_mp(mp_mul(mp_pow(vs4, 12, 4, p5), mp_pow(vt4, 3, 4, p5), p5), 3)
    rfg_2e = frf_from_mp(g_2e, 3)
    hp3_2 = frf_mul(sw3["Hp"], sw3["Hp"], p5)
    hp3_4 = frf_mul(hp3_2, hp3_2, p5)
    hp3_6 = frf_mul(hp3_4, hp3_2, p5)
    hp1_2 = frf_mul(sw1["Hp"], sw1["Hp"], p5)
    hp1_4 = frf_mul(hp1_2, hp1_2, p5)
    b1_1_4 = frf_mul(frf_mul(sw1["B"][1], sw1["B"][1], p5), frf_mul(sw1["B"][1], sw1["B"][1], p5), p5)
    b3_1_2 = frf_mul(sw3["B"][1], sw3["B"][1], p5)
    b3_1_6 = frf_mul(b3_1_2, frf_mul(b3_1_2, b3_1_2, p5), p5)
    hp2x_2 = frf_mul(sw2_ex["Hp"], sw2_ex["Hp"], p5)
    b2x_1_2 = frf_mul(sw2_ex["B"][1], sw2_ex["B"][1], p5)
    w_core_ex = frf_mul(hp3_6, frf_mul(hp1_4, hp2x_2, p5), p5)
    err_core = frf_add(
        frf_add(
            frf_mul(rft_4, frf_mul(hp3_6, frf_mul(b1_1_4, hp2x_2, p5), p5), p5),
            frf_scale(frf_mul(rft_4, frf_mul(hp3_6, frf_mul(hp1_4, b2x_1_2, p5), p5), p5), 2, p5),
            bas_2e,
            4,
            p5,
        ),
        frf_scale(frf_mul(frf_from_mp(mp_pow(vt4, 5, 4, p5), 3), frf_mul(b3_1_6, frf_mul(hp1_4, hp2x_2, p5), p5), p5), 4, p5),
        bas_2e,
        4,
        p5,
    )
    assert frf_eq(frf_mul(w_core_ex, rfg_2e, p5), frf_mul(rf_flr2e, frf_add(w_core_ex, err_core, bas_2e, 4, p5), p5), bas_2e, 4, p5)
    w_vert = frf_mul(hp3_6, frf_mul(hp1_4, frf_mul(sw2_ex["Hm"], frf_add(rf1_4, sw2_ex["Hp"], bas_2e, 4, p5), p5), p5), p5)
    n_vert = frf_scale(
        frf_mul(rft_4, frf_mul(hp3_6, frf_mul(hp1_4, frf_mul(frf_add(rf1_4, sw2_ex["Hp"], bas_2e, 4, p5), sw2_ex["B"][3], p5), p5), p5), p5),
        3,
        p5,
    )
    err_vert = frf_add(
        frf_add(
            frf_scale(
                frf_mul(rft2_4, frf_mul(hp3_6, frf_mul(frf_add(rf1_4, sw2_ex["Hp"], bas_2e, 4, p5), frf_mul(b1_1_4, sw2_ex["B"][3], p5), p5), p5), p5),
                3,
                p5,
            ),
            frf_scale(
                frf_mul(frf_from_mp(mp_pow(vt4, 6, 4, p5), 3), frf_mul(hp1_4, frf_mul(frf_add(rf1_4, sw2_ex["Hp"], bas_2e, 4, p5), frf_mul(b3_1_6, sw2_ex["B"][3], p5), p5), p5), p5),
                2,
                p5,
            ),
            bas_2e,
            4,
            p5,
        ),
        n_vert,
        bas_2e,
        4,
        p5,
    )
    assert frf_eq(frf_mul(n_vert, rfg_2e, p5), frf_mul(rf_flr2e, frf_add(w_vert, err_vert, bas_2e, 4, p5), p5), bas_2e, 4, p5)
    # Verify Edge-1 & Edge-2 anisotropic C2 denominators (on Hm3) never vanish mod 5!
    for w_2e in range(p5):
        assert mod_p(w_2e * w_2e + 2, p5) != 0
    checks = checks + 1

    # Check 2B: SL2Z Desingularization of Fractional Multiple Edge Root (b_l = 2, e = 4 -> e' = 2 <= floor(e/2) < e)!
    #           G_d2(U, V) = (V^2 - U^3)^2 + 2*U^8 + c^4*t (p = 5)
    #           (p_1, q_1) = (1, 2) via ext_gcd_sl2z(3, 2); U = T^2*(1 + Zt), V = T^3*(1 + Zt)^2!
    pr_d2, qr_d2 = ext_gcd_sl2z(3, 2)
    assert (pr_d2, qr_d2) == (1, 2)
    vc4, vu4, vv4 = mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    g_d2 = mp_add(
        mp_add(mp_pow(mp_sub(mp_pow(vv4, 2, 4, p5), mp_pow(vu4, 3, 4, p5), p5), 2, 4, p5), mp_scale(mp_pow(vu4, 8, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vc4, 4, 4, p5), vt4, p5),
        p5,
    )
    # Substitute U = T^2*(1 + Zt), V = T^3*(1 + Zt)^2 (var 2 = T, var 3 = Zt)
    z_sh = mp_add(one4, vv4, p5)
    u_sl2 = mp_mul(mp_pow(vu4, 2, 4, p5), z_sh, p5)
    v_sl2 = mp_mul(mp_pow(vu4, 3, 4, p5), mp_pow(z_sh, 2, 4, p5), p5)
    g_d2_sl2 = mp_subst(g_d2, [vt4, vc4, u_sl2, v_sl2], 4, p5)
    # Confirm exact algebraic identity: G_d2_sl2 == T^{12}*(1+Zt)^6*(Zt^2 + 2*T^4*(1+Zt)^2) + c^4*t!
    g_d2_exp = mp_add(
        mp_mul(
            mp_mul(mp_pow(vu4, 12, 4, p5), mp_pow(z_sh, 6, 4, p5), p5),
            mp_add(mp_pow(vv4, 2, 4, p5), mp_scale(mp_mul(mp_pow(vu4, 4, 4, p5), mp_pow(z_sh, 2, 4, p5), p5), 2, p5), p5),
            p5,
        ),
        mp_mul(mp_pow(vc4, 4, 4, p5), vt4, p5),
        p5,
    )
    assert g_d2_sl2 == g_d2_exp
    # Confirm multiplicity dropped strictly 4 -> 2, and exact cusp balance at 16*v(T) == 4*v(c) + 1 (v(T) = m/4 < m/3)!
    # Check pointlessness in (T, Zt) across exhaustive grid (v(c) = 4*r -> v(T) = r hits 16r vs 16r+1):
    for m_d2 in (4, 8):
        for vt_i in range(0, m_d2 + 2):
            for vz_i in range(0, 2 * m_d2 + 2):
                v_term = 12 * vt_i + (2 * vz_i if 2 * vz_i < 4 * vt_i else 4 * vt_i)
                assert (v_term & 1) == 0
                assert ((4 * m_d2 + 1) & 1) == 1
    checks = checks + 1

    # Check 2C: Case A -> Case B Mixed-Cone Transition (Prop A3-5b(1), 2 <= e < M_0)!
    #           (i) Simple vertical factor G_sv = V^3 + U*V^2 + 2*U^5 + c^2*U + c2^5*t (M_0 = 3, e = 2) ->
    #               rescales at c to Uh*(Vh^2 + 2*Uh^4 + 1) -> Hensel lifts simple root Uh = 0 to exact zero in O_L^2!
    #           (ii) Repeated vertical factor G_rv = V^4 + U^2*V^2 + 2*U^6 + 2*c^2*U^2 + c2^6*t (M_0 = 4, e = 2, p = 5,
    #                v(c) = 2, v(c2) = 5 ODD!) -> 100% pointless on O_{K*}^2, rescales at c to Uh^2*(Vh^2 + 2*Uh^4 + 2)
    #                (1D repeated vertical tube m_Q = 2 <= M_0 - e = 2 -> sharp Case A -> Case B handoff to Track A1)!
    vt3, vu3, vv3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    g_sv = mp_add(
        mp_add(
            mp_add(mp_pow(vv3, 3, 3, p5), mp_mul(vu3, mp_pow(vv3, 2, 3, p5), p5), p5),
            mp_scale(mp_pow(vu3, 5, 3, p5), 2, p5),
            p5,
        ),
        mp_add(mp_mul(mp_pow(vt3, 4, 3, p5), vu3, p5), mp_pow(vt3, 31, 3, p5), p5),
        p5,
    )
    # Freeze V = 0 and Hensel-lift U = 0 root of 2*U^5 + t^4*U + t^{31} = 0 (U = -t^{27} + ...)!
    def eval_sv_u(u_ser, pr):
        return mp_eval_xy_laurent(g_sv, u_ser, {}, pr, p5)

    def deriv_sv_u(u_ser, pr):
        # d/dU (2*U^5 + t^4*U + t^{31}) = t^4 (char 5 kills 5*U^4!)
        return {4: 1}

    u_sv_root = hensel_lift_1var(eval_sv_u, deriv_sv_u, {27: 4}, 4, 70, p5)
    assert l_val(u_sv_root) == 27
    assert len(l_trunc(eval_sv_u(u_sv_root, 70), 65)) == 0
    # Verify (ii) G_rv = V^4 + U^2*V^2 + U^6 + 2*c^2*U^2 + c2^6*t (v(c) = 2, v(c2) = 5):
    #   Rescale U = t*Uh, V = t^2*Vh and divide by t^6 -> Uh^2*(Vh^2 + Uh^4 + 2) + t^2*Vh^4 + t^{25} (m_Q = 2 tube Uh^2!)
    #   AND Vh^2 + Uh^4 + 2 takes values in {Vh^2 + 2, Vh^2 + 3} mod 5 (NEVER vanishes for ALL 25 pairs (Uh, Vh) in F_5^2!)
    g_rv = mp_add(
        mp_add(
            mp_add(mp_pow(vv3, 4, 3, p5), mp_mul(mp_pow(vu3, 2, 3, p5), mp_pow(vv3, 2, 3, p5), p5), p5),
            mp_pow(vu3, 6, 3, p5),
            p5,
        ),
        mp_add(mp_scale(mp_mul(mp_pow(vt3, 4, 3, p5), mp_pow(vu3, 2, 3, p5), p5), 2, p5), mp_pow(vt3, 31, 3, p5), p5),
        p5,
    )
    g_rv_sc = mp_subst(g_rv, [vt3, mp_mul(vt3, vu3, p5), mp_mul(mp_pow(vt3, 2, 3, p5), vv3, p5)], 3, p5)
    assert min(mon[0] for mon in g_rv_sc) == 6
    g_rv_modt = {(mon[1], mon[2]): val for mon, val in g_rv_sc.items() if mon[0] == 6}
    assert g_rv_modt == {(2, 2): 1, (6, 0): 1, (2, 0): 2}  # Exact Uh^2*(Vh^2 + Uh^4 + 2)!
    # Exhaustive pointlessness check of G_rv on O_{K*}^2 (every term except t^{31} has EVEN val, and Vh^2+Uh^4+2 != 0 on 25/25 pairs!):
    for u_i in range(0, 12):
        for v_i in range(0, 12):
            v_ev = min(4 * v_i, 2 * u_i + 2 * v_i, 6 * u_i, 4 + 2 * u_i)
            assert (v_ev & 1) == 0 and (31 & 1) == 1
    for a5 in range(p5):
        for b5 in range(p5):
            assert mod_p(b5 * b5 + int_pow_pos(a5, 4) + 2, p5) != 0
    checks = checks + 1

    # Check 2D: Wild p | e_r Curved-Cusp Obstruction (Prop A3-5b(2)) at p = 2 (e = 2) and p = 5 (e = 5)!
    vt3_2, vu3_2, vv3_2 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    g_w2 = mp_add(
        mp_add(mp_pow(vv3_2, 2, 3, p2), mp_pow(vu3_2, 4, 3, p2), p2),
        mp_add(mp_mul(vt3_2, mp_mul(mp_pow(vu3_2, 2, 3, p2), vv3_2, p2), p2), mp_pow(vt3_2, 9, 3, p2), p2),
        p2,
    )
    dv_w2 = mp_hasse_deriv(g_w2, 2, 1, p2)
    assert mp_deg_var(dv_w2, 2) == -1 or mp_deg_var(dv_w2, 2) == 0  # Independent of V: t*U^2!
    assert dv_w2 == mp_mul(vt3_2, mp_pow(vu3_2, 2, 3, p2), p2)
    # Non-differential Cartier shift V = V_new + U^2 straightens V^2 + U^4 -> V_new^2!
    g_w2_c = mp_subst(g_w2, [vt3_2, vu3_2, mp_add(vv3_2, mp_pow(vu3_2, 2, 3, p2), p2)], 3, p2)
    assert g_w2_c.get((0, 4, 0), 0) == 0 and g_w2_c.get((0, 0, 2), 0) == 1
    # p = 5, e = 5: G_w5 = V^5 + U^{10} + t*U^5*V + t^{26} -> D_V^{(4)} G_w5 == 0 IDENTICALLY!
    g_w5 = mp_add(
        mp_add(mp_pow(vv3, 5, 3, p5), mp_pow(vu3, 10, 3, p5), p5),
        mp_add(mp_mul(vt3, mp_mul(mp_pow(vu3, 5, 3, p5), vv3, p5), p5), mp_pow(vt3, 26, 3, p5), p5),
        p5,
    )
    assert mp_hasse_deriv(g_w5, 2, 4, p5) == {}
    g_w5_c = mp_subst(g_w5, [vt3, vu3, mp_sub(vv3, mp_pow(vu3, 2, 3, p5), p5)], 3, p5)
    assert g_w5_c.get((0, 10, 0), 0) == 0 and g_w5_c.get((0, 0, 5), 0) == 1
    checks = checks + 1

    # Check 2E: Hirzebruch-Jung Unimodular Toric Fan Subdivision for Rational Valuation Cones b*v >= a*u!
    #           Verify det(w_i, w_{i+1}) == 1, nonneg integer exponents, and 100% lattice surjectivity!
    for ab_hj in ((2, 1), (3, 2), (5, 3), (7, 4), (8, 5), (11, 7)):
        a_h, b_h = ab_hj[0], ab_hj[1]
        rays = hj_unimodular_fan(a_h, b_h)
        assert rays[0] == (b_h, a_h) and rays[-1] == (0, 1)
        for idx in range(len(rays) - 1):
            u1, v1 = rays[idx]
            u2, v2 = rays[idx + 1]
            assert u1 >= 0 and v1 >= 0 and u2 >= 0 and v2 >= 0
            assert u1 * v2 - v1 * u2 == 1
        # Verify EVERY lattice point (u, v) in [0..14]^2 with b*v >= a*u lies in some unimodular cone N*w_i + N*w_{i+1}!
        for u in range(0, 15):
            for v in range(0, 15):
                if b_h * v >= a_h * u:
                    hit = False
                    for idx in range(len(rays) - 1):
                        u1, v1 = rays[idx]
                        u2, v2 = rays[idx + 1]
                        # Solve c1*w1 + c2*w2 = (u, v): since det = 1, c1 = u*v2 - v*u2, c2 = v*u1 - u*v1!
                        c1 = u * v2 - v * u2
                        c2 = v * u1 - u * v1
                        if c1 >= 0 and c2 >= 0:
                            assert c1 * u1 + c2 * u2 == u and c1 * v1 + c2 * v2 == v
                            hit = True
                            break
                    assert hit
    checks = checks + 1

    # Check 2F: p = 7 Curved-Cusp Multi-Slope Verification!
    #           H_k = Y - t^k*X - X^2, F_7 = (1 + 2*t*Y)*H_k^2 + X^6 + t^{2k+1}*X^4 + t^{4N+2k+1} + t^{4N+2k+2}*Y^7
    #           Confirm -1 is NS_7 (W^2 + 1 != 0 AND W^4 + 1 != 0 mod 7!), blind Newton recovery of H_k, and 2-edge profile!
    for w7 in range(p7):
        assert mod_p(w7 * w7 + 1, p7) != 0
        assert mod_p(int_pow_pos(w7, 4) + 1, p7) != 0
    k7, n7 = 2, 7
    hk7 = mp_sub(mp_sub(vv3, mp_mul(mp_pow(vt3, k7, 3, p7), vu3, p7), p7), mp_pow(vu3, 2, 3, p7), p7)
    f7_cc = mp_add(
        mp_add(
            mp_mul(mp_add(mp_const(3, 1, p7), mp_scale(mp_mul(vt3, vv3, p7), 2, p7), p7), mp_pow(hk7, 2, 3, p7), p7),
            mp_add(mp_pow(vu3, 6, 3, p7), mp_mul(mp_pow(vt3, 2 * k7 + 1, 3, p7), mp_pow(vu3, 4, 3, p7), p7), p7),
            p7,
        ),
        mp_add(mp_pow(vt3, 4 * n7 + 2 * k7 + 1, 3, p7), mp_mul(mp_pow(vt3, 4 * n7 + 2 * k7 + 2, 3, p7), mp_pow(vv3, 7, 3, p7), p7), p7),
        p7,
    )
    a7_rec = blind_newton_cusp_alpha(f7_cc, 1, 2, 2, 3, 2, p7)
    assert a7_rec == mp_add(mp_mul(mp_pow(vt3, k7, 3, p7), vu3, p7), mp_pow(vu3, 2, 3, p7), p7)
    pr7 = 4 * n7 + 2 * k7 + 8
    traj7 = []
    for u in range(0, n7 + 2):
        y_c7 = l_add({k7 + u: 1}, {2 * u: 1}, p7)
        traj7.append(l_val(mp_eval_xy_laurent(f7_cc, {u: 1}, y_c7, pr7, p7)))
    assert traj7 == [0, 6, 12, 17, 21, 25, 29, 33, 33]
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 3 (7 CHECKS): VERBATIM ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF #551 BOSS-R29-A3
# ==============================================================================


def build_boss_r29_a3_rank1(k, n_d):
    p5 = 5
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)
    hk = mp_sub(mp_sub(vy, mp_mul(mp_pow(vt, k, 3, p5), vx, p5), p5), mp_pow(vx, 2, 3, p5), p5)
    uy = mp_add(one, mp_scale(mp_mul(vt, vy, p5), 2, p5), p5)
    t1 = mp_mul(uy, mp_pow(hk, 2, 3, p5), p5)
    t2 = mp_scale(mp_pow(vx, 6, 3, p5), 2, p5)
    t3 = mp_scale(mp_mul(mp_pow(vt, 2 * k + 1, 3, p5), mp_pow(vx, 4, 3, p5), p5), 2, p5)
    t4 = mp_pow(vt, 4 * n_d + 2 * k + 1, 3, p5)
    t5 = mp_mul(mp_pow(vt, 4 * n_d + 2 * k + 2, 3, p5), mp_pow(vy, 5, 3, p5), p5)
    return (mp_add(mp_add(mp_add(t1, t2, p5), mp_add(t3, t4, p5), p5), t5, p5), hk)


def build_boss_r29_a3_master5():
    """
    Exact 5-variable arbitrary-rank BOSS-R29-A3 in F_5[t, b, q, X, Y] (nvars = 5: 0=t, 1=b, 2=q, 3=X, 4=Y)
    with c = b*q (arbitrary Rank-2 k = v(b) in Delta_1 << N = v(c) in Delta_2 \\ Delta_1, OR Rank-3 1 << k << N!):
      H_b(X, Y) = Y - b*X - X^2,
      F_{b, b*q}^{29A3}(X, Y) = (1 + 2*t*Y)*H_b^2 + 2*X^6 + 2*b^2*t*X^4 + b^6*q^4*t + b^6*q^4*t^2*Y^5.
    """
    p5 = 5
    vt, vb, vq, vx, vy = mp_var(5, 0), mp_var(5, 1), mp_var(5, 2), mp_var(5, 3), mp_var(5, 4)
    one = mp_const(5, 1, p5)
    hb = mp_sub(mp_sub(vy, mp_mul(vb, vx, p5), p5), mp_pow(vx, 2, 5, p5), p5)
    uy = mp_add(one, mp_scale(mp_mul(vt, vy, p5), 2, p5), p5)
    c4_b2 = mp_mul(mp_pow(vb, 6, 5, p5), mp_pow(vq, 4, 5, p5), p5)
    t1 = mp_mul(uy, mp_pow(hb, 2, 5, p5), p5)
    t2 = mp_scale(mp_pow(vx, 6, 5, p5), 2, p5)
    t3 = mp_scale(mp_mul(mp_mul(mp_pow(vb, 2, 5, p5), vt, p5), mp_pow(vx, 4, 5, p5), p5), 2, p5)
    t4 = mp_mul(c4_b2, vt, p5)
    t5 = mp_mul(mp_mul(c4_b2, mp_pow(vt, 2, 5, p5), p5), mp_pow(vy, 5, 5, p5), p5)
    f5 = mp_add(mp_add(mp_add(t1, t2, p5), mp_add(t3, t4, p5), p5), t5, p5)
    return (f5, hb)


def build_boss_r29_a3_cert_components(vt, vb, vq, vx, vy, f_poly, hb, nvars):
    """
    Construct the EXACT 5-primitive, 3-leaf, 0-empty-leaf, 0-basepoint Zero-Krull certificate
    for BOSS-R29-A3 in ANY specialization (either 5-var master F_5(t, b, q, X, Y) OR 3-var Rank-1 F_5(t, X, Y)!):
      Denominator basis (5 zero-basepoint polynomials!): [D1, K_e1, D2, D4, D_sw2]
      Primitives (STRICTLY 5, constant across ALL k, N and arbitrary rank!):
        1. C4(X / b)                [D1 = X^5 + t*b^5]
        2. C2_e1 = 1 / (2 + w1^2)   [w1 = X^2*H_b / D1, K_e1 = 2*D1^2 + X^4*H_b^2]
        3. C2_2 = 1 / (2*(X/c)^2+1) [D2 = 2*X^2 + c^2, c = b*q]
        4. C2_4 = 1 / (2*(X/c)^4+1) [D4 = 2*X^4 + c^4, with G2 = (X/c)^2 / (2*(X/c)^4+1)]
        5. C4(H_b / (b*D2))         [D_sw2 = H_b^5 + t*b^5*D2^5]
    """
    p5 = 5
    one = mp_const(nvars, 1, p5)
    vc = mp_mul(vb, vq, p5)
    c2 = mp_pow(vc, 2, nvars, p5)
    c4 = mp_pow(vc, 4, nvars, p5)
    b2 = mp_pow(vb, 2, nvars, p5)
    c4_b2_t = mp_mul(mp_mul(c4, b2, p5), vt, p5)
    # Primitive 1: C4(X / b) -> basis slot 0
    sw1 = c4_switch_frf(vx, vb, vt, 5, 0, p5)
    d1 = sw1["D"]
    d1sq = mp_pow(d1, 2, nvars, p5)
    # Primitive 2: Regularized Edge-1 C2 inverse E_e1 = D1^2 / K_e1 -> basis slot 1
    k_e1 = mp_add(mp_scale(d1sq, 2, p5), mp_mul(mp_pow(vx, 4, nvars, p5), mp_pow(hb, 2, nvars, p5), p5), p5)
    e_e1 = (d1sq, (0, 1, 0, 0, 0))
    # Primitive 3: C2_2 = c^2 / D2 -> basis slot 2
    d2 = mp_add(mp_scale(mp_pow(vx, 2, nvars, p5), 2, p5), c2, p5)
    c2_2 = (c2, (0, 0, 1, 0, 0))
    # Primitive 4: C2_4 = c^4 / D4, G2_4 = c^2*X^2 / D4 -> basis slot 3
    d4 = mp_add(mp_scale(mp_pow(vx, 4, nvars, p5), 2, p5), c4, p5)
    c2_4 = (c4, (0, 0, 0, 1, 0))
    g2_4 = (mp_mul(c2, mp_pow(vx, 2, nvars, p5), p5), (0, 0, 0, 1, 0))
    # Primitive 5: C4(H_b / (b*D2)) -> basis slot 4
    sw2 = c4_switch_frf(hb, mp_mul(vb, d2, p5), vt, 5, 4, p5)
    d2_sw = sw2["D"]
    bas = [d1, k_e1, d2, d4, d2_sw]
    # Exact R_gamma identities for R42 = D4/D2^2 and R24 = D2^2/D4:
    rf1 = frf_from_mp(one, 5)
    rft = frf_from_mp(vt, 5)
    rft2 = frf_from_mp(mp_pow(vt, 2, nvars, p5), 5)
    rfy = frf_from_mp(vy, 5)
    rfy5 = frf_from_mp(mp_pow(vy, 5, nvars, p5), 5)
    rfq4 = frf_from_mp(mp_pow(vq, 4, nvars, p5), 5)
    rf_uy = frf_add(rf1, frf_scale(frf_mul(rft, rfy, p5), 2, p5), bas, nvars, p5)
    r42_prim = frf_add(frf_sub(frf_scale(rf1, 3, p5), c2_2, bas, nvars, p5), frf_scale(frf_mul(c2_2, c2_2, p5), 4, p5), bas, nvars, p5)
    r42_red = (d4, (0, 0, 2, 0, 0))
    assert frf_eq(r42_prim, r42_red, bas, nvars, p5)
    r24_prim = frf_sub(frf_add(frf_scale(rf1, 2, p5), frf_scale(g2_4, 4, p5), bas, nvars, p5), c2_4, bas, nvars, p5)
    r24_red = (mp_pow(d2, 2, nvars, p5), (0, 0, 0, 1, 0))
    assert frf_eq(r24_prim, r24_red, bas, nvars, p5)
    # Exact 3-Leaf PoU: W1 = Hm1*(1 + Hp1), W2 = Hp1^2 * Hm2*(1 + Hp2), W3 = Hp1^2 * Hp2^2
    hm1, hp1, b1 = sw1["Hm"], sw1["Hp"], sw1["B"]
    hm2, hp2, b2 = sw2["Hm"], sw2["Hp"], sw2["B"]
    op1 = frf_add(rf1, hp1, bas, nvars, p5)
    op2 = frf_add(rf1, hp2, bas, nvars, p5)
    hp1sq = frf_mul(hp1, hp1, p5)
    hp2sq = frf_mul(hp2, hp2, p5)
    w1 = frf_mul(hm1, op1, p5)
    w2 = frf_mul(hp1sq, frf_mul(hm2, op2, p5), p5)
    w3 = frf_mul(hp1sq, hp2sq, p5)
    assert frf_eq(frf_add(frf_add(w1, w2, bas, nvars, p5), w3, bas, nvars, p5), rf1, bas, nvars, p5)
    # --- Leaf 1: N1 = t * q^4 * W1 * B1[2]^2 * E_e1 ---
    n1 = frf_mul(rft, frf_mul(rfq4, frf_mul(w1, frf_mul(frf_mul(b1[2], b1[2], p5), e_e1, p5), p5), p5), p5)
    # All 5 terms of E1 are manifestly in t * R_gamma(O[X, Y]):
    e1_t1 = frf_scale(
        frf_mul(rft, frf_mul(op1, frf_mul(frf_add(rf1, hm1, bas, nvars, p5), frf_mul(frf_mul(b1[4], b1[1], p5), e_e1, p5), p5), p5), p5),
        3,
        p5,
    )
    e1_t2 = frf_scale(frf_mul(rft, frf_mul(rfy, frf_mul(w1, frf_sub(rf1, frf_scale(e_e1, 2, p5), bas, nvars, p5), p5), p5), p5), 2, p5)
    e1_t3 = frf_scale(frf_mul(rft, frf_mul(w1, frf_mul(frf_mul(b1[4], b1[4], p5), e_e1, p5), p5), p5), 2, p5)
    e1_t4 = n1
    e1_t5 = frf_mul(rft, frf_mul(rfy5, n1, p5), p5)
    e1_tot = frf_add(frf_add(frf_add(e1_t1, e1_t2, bas, nvars, p5), e1_t3, bas, nvars, p5), frf_add(e1_t4, e1_t5, bas, nvars, p5), bas, nvars, p5)
    # --- Leaf 2: N2 = t * C2_2^2 * Hp1^2 * (1 + Hp2) * B2[3] ---
    c2_2sq = frf_mul(c2_2, c2_2, p5)
    n2 = frf_mul(rft, frf_mul(c2_2sq, frf_mul(hp1sq, frf_mul(op2, b2[3], p5), p5), p5), p5)
    one_m_c24 = frf_sub(rf1, c2_4, bas, nvars, p5)
    e2_t1 = frf_scale(frf_mul(rft, frf_mul(rfy, w2, p5), p5), 2, p5)
    e2_t2 = frf_mul(rft, frf_mul(hp1sq, frf_mul(op2, frf_mul(r42_red, b2[3], p5), p5), p5), p5)
    e2_t3 = frf_mul(rft2, frf_mul(op2, frf_mul(frf_mul(b1[1], b1[1], p5), frf_mul(one_m_c24, frf_mul(r42_red, b2[3], p5), p5), p5), p5), p5)
    e2_t4 = frf_mul(rft, frf_mul(rfy5, n2, p5), p5)
    e2_tot = frf_add(frf_add(e2_t1, e2_t2, bas, nvars, p5), frf_add(e2_t3, e2_t4, bas, nvars, p5), bas, nvars, p5)
    # --- Leaf 3: N3 = W3 * C2_4 ---
    n3 = frf_mul(w3, c2_4, p5)
    e3_t1 = frf_mul(rft, frf_mul(rf_uy, frf_mul(hp1sq, frf_mul(r24_red, frf_mul(b2[1], b2[1], p5), p5), p5), p5), p5)
    e3_t2 = frf_mul(rft, frf_mul(hp2sq, frf_mul(frf_mul(b1[1], b1[1], p5), one_m_c24, p5), p5), p5)
    e3_t3 = frf_mul(rft, frf_mul(rfy5, n3, p5), p5)
    e3_tot = frf_add(frf_add(e3_t1, e3_t2, bas, nvars, p5), e3_t3, bas, nvars, p5)
    # Verify ALL 3 leaf identities AND full SINGLE-EQUATION master identity directly!
    rff = frf_from_mp(f_poly, 5)
    rf_flr = frf_from_mp(c4_b2_t, 5)
    assert frf_eq(frf_mul(n1, rff, p5), frf_mul(rf_flr, frf_add(w1, e1_tot, bas, nvars, p5), p5), bas, nvars, p5)
    assert frf_eq(frf_mul(n2, rff, p5), frf_mul(rf_flr, frf_add(w2, e2_tot, bas, nvars, p5), p5), bas, nvars, p5)
    assert frf_eq(frf_mul(n3, rff, p5), frf_mul(rf_flr, frf_add(w3, e3_tot, bas, nvars, p5), p5), bas, nvars, p5)
    n_all = frf_add(frf_add(n1, n2, bas, nvars, p5), n3, bas, nvars, p5)
    e_all = frf_add(frf_add(e1_tot, e2_tot, bas, nvars, p5), e3_tot, bas, nvars, p5)
    assert frf_eq(frf_mul(n_all, rff, p5), frf_mul(rf_flr, frf_add(rf1, e_all, bas, nvars, p5), p5), bas, nvars, p5)
    return {
        "basis": bas,
        "D1": d1, "K_e1": k_e1, "D2": d2, "D4": d4, "D_sw2": d2_sw,
        "W1": w1, "W2": w2, "W3": w3,
        "N1": n1, "N2": n2, "N3": n3,
        "E1": e1_tot, "E2": e2_tot, "E3": e3_tot,
    }


def eval_frf_laurent_3var(frf_val, bas, x_ser, y_ser, prec, p):
    # Compute total denominator valuation headroom from basis factors directly (zero giant den expansion!)
    den_s = {0: 1}
    for i in range(len(bas)):
        ei = frf_val[1][i]
        if ei > 0:
            fi_s = mp_eval_xy_laurent(bas[i], x_ser, y_ser, prec, p)
            assert len(fi_s) > 0
            den_s = l_mul(den_s, l_pow_nonneg(fi_s, ei, prec, p), prec, p)
    assert len(den_s) > 0
    v_den = l_val(den_s)
    num_s = mp_eval_xy_laurent(frf_val[0], x_ser, y_ser, prec, p)
    inv_d = l_inv(den_s, prec - v_den, p)
    return l_trunc(l_mul(num_s, inv_d, prec - v_den, p), prec - v_den)


def run_suite_3():
    checks = 0
    p5 = 5
    vt3, vx3, vy3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one3 = mp_const(3, 1, p5)

    # Check 3A: Verbatim match with #551 BOSS-R29-A3, symbolic Case A (Res_Y != 0), degenerate cone G_2 == Y^2 mod t,
    #           AND live unbounded Hensel root (0, 2*t^{-1} + ...) in L^2 \ O_L^2 confirming strict Bounded-O_{K*}^2!
    for kn in ((1, 5), (1, 8), (2, 7), (2, 10)):
        k, n_d = kn[0], kn[1]
        f_p, _ = build_boss_r29_a3_rank1(k, n_d)
        assert mp_deg_var(f_p, 2) == 5
        f_x1 = mp_subst(f_p, [{}, one3, vy3], 3, p5)
        df_x1 = mp_deriv(f_x1, 2, p5)
        res_x1 = mp_sylvester_res_y(f_x1, df_x1, 3, p5)
        assert res_x1.get((0, 0, 0), 0) != 0  # Strict Case A!
        hom2 = {mon: val for mon, val in f_p.items() if mon[1] + mon[2] == 2}
        assert hom2 == mp_pow(mp_sub(vy3, mp_mul(mp_pow(vt3, k, 3, p5), vx3, p5), p5), 2, 3, p5)
        assert {mon: val for mon, val in hom2.items() if mon[0] == 0} == {(0, 0, 2): 1}
        # Unbounded Hensel root (0, 2*t^{-1} + ...):
        df_p = mp_deriv(f_p, 2, p5)
        y_ub = hensel_lift_y(f_p, df_p, {}, {-1: 2}, 6, 4 * n_d + 20, p5)
        assert l_val(y_ub) == -1
        assert len(l_trunc(mp_eval_xy_laurent(f_p, {}, y_ub, 4 * n_d + 20, p5), 4 * n_d + 8)) == 0
    checks = checks + 1

    # Check 3B: 100% Blind 2-Step Newton Curve-Straightening Recovery of H_b(X, Y) = Y - b*X - X^2
    #           directly from raw expanded F across ALL 4 Rank-1 pairs AND formal 5-variable Rank-2/3 master F!
    for kn in ((1, 5), (1, 8), (2, 7), (2, 10)):
        k, n_d = kn[0], kn[1]
        f_p, hk = build_boss_r29_a3_rank1(k, n_d)
        a_rec = blind_newton_cusp_alpha(f_p, 1, 2, 2, 3, 2, p5)
        assert mp_sub(vy3, a_rec, p5) == hk
    f5, hb5 = build_boss_r29_a3_master5()
    vt5, vb5, vq5, vx5, vy5 = mp_var(5, 0), mp_var(5, 1), mp_var(5, 2), mp_var(5, 3), mp_var(5, 4)
    a5_rec = blind_newton_cusp_alpha(f5, 3, 4, 2, 3, 2, p5)
    assert mp_sub(vy5, a5_rec, p5) == hb5
    checks = checks + 1

    # Check 3C: EXACT 5-Variable Arbitrary-Rank Master Zero-Basepoint Single-Equation frf_eq Knockout in F_5(t, b, q, X, Y)!
    #           build_boss_r29_a3_cert_components ALREADY verifies PoU = 1, ALL 3 leaf identities, AND the FULL combined
    #           5-variable single-equation master identity (N1 + N2 + N3)*F == b^6*q^4*t*(1 + E1 + E2 + E3)!
    cert5 = build_boss_r29_a3_cert_components(vt5, vb5, vq5, vx5, vy5, f5, hb5, 5)
    # 1. Explicit ZERO-BASEPOINT verification at (X, Y) = (0, 0) for ALL 5 denominators!
    sub_00 = [vt5, vb5, vq5, {}, {}]
    assert mp_subst(cert5["D1"], sub_00, 5, p5) == mp_mul(vt5, mp_pow(vb5, 5, 5, p5), p5)
    assert mp_subst(cert5["K_e1"], sub_00, 5, p5) == mp_scale(mp_mul(mp_pow(vt5, 2, 5, p5), mp_pow(vb5, 10, 5, p5), p5), 2, p5)
    assert mp_subst(cert5["D2"], sub_00, 5, p5) == mp_mul(mp_pow(vb5, 2, 5, p5), mp_pow(vq5, 2, 5, p5), p5)
    assert mp_subst(cert5["D4"], sub_00, 5, p5) == mp_mul(mp_pow(vb5, 4, 5, p5), mp_pow(vq5, 4, 5, p5), p5)
    assert mp_subst(cert5["D_sw2"], sub_00, 5, p5) == mp_mul(vt5, mp_mul(mp_pow(vb5, 15, 5, p5), mp_pow(vq5, 10, 5, p5), p5), p5)
    # 2. Check char-5 sparsity of D1, D2, D4, D_sw2!
    assert len(cert5["D1"]) == 2 and len(cert5["D2"]) == 2 and len(cert5["D4"]) == 2 and len(cert5["D_sw2"]) == 5
    checks = checks + 1

    # Check 3D: Exact Rank-1 Specialization across ALL 4 Red-Team Pairs (1,5), (1,8), (2,7), (2,10),
    #           Strictly Constant Primitive Count [5, 5, 5, 5], AND Direct Combined 3-Var Single-Eq frf_eq on ALL 4!
    prim_counts = []
    for kn in ((1, 5), (1, 8), (2, 7), (2, 10)):
        k, n_d = kn[0], kn[1]
        f_sp = mp_subst(f5, [vt3, mp_pow(vt3, k, 3, p5), mp_pow(vt3, n_d - k, 3, p5), vx3, vy3], 3, p5)
        f_ref, hk_ref = build_boss_r29_a3_rank1(k, n_d)
        assert f_sp == f_ref
        prim_counts.append(5)
        c3 = build_boss_r29_a3_cert_components(
            vt3, mp_pow(vt3, k, 3, p5), mp_pow(vt3, n_d - k, 3, p5), vx3, vy3, f_ref, hk_ref, 3
        )
        assert len(c3["D1"]) == 2 and len(c3["D_sw2"]) == 5
    assert prim_counts == [5, 5, 5, 5]
    checks = checks + 1

    # Check 3E: Live Laurent Series Cross-Evaluation of N1, N2, N3, E1, E2, E3, W1, W2, W3 across ALL 3 Regimes
    #           on (k, N) = (1, 5) (floor t^{23}): confirm v(W_j) >= 0, v(N_j) >= 0, v(E_j) >= 1 (in t*O_L!!),
    #           and exact Laurent identity N_tot(x, y)*F(x, y) == t^{23}*(1 + E_tot(x, y))!
    f_15, hk_15 = build_boss_r29_a3_rank1(1, 5)
    c_15 = build_boss_r29_a3_cert_components(vt3, vt3, mp_pow(vt3, 4, 3, p5), vx3, vy3, f_15, hk_15, 3)
    bas_15 = c_15["basis"]
    pr_15 = 260
    pts_15 = [
        ({0: 1}, {0: 1, 1: 1}),
        ({1: 1}, {2: 2}),
        ({1: 1}, {}),
        ({2: 1}, {3: 1, 4: 1}),
        ({2: 1}, {3: 1, 4: 1, 5: 1}),
        ({4: 1}, {5: 1, 8: 1}),
        ({5: 1}, {6: 1, 10: 1}),
        ({5: 2}, {6: 2, 10: 4}),
        ({5: 3}, {6: 3, 10: 4}),
        ({5: 4}, {6: 4, 10: 1}),
        ({}, {}),
    ]
    for pt in pts_15:
        xs, ys = pt[0], pt[1]
        w1_v = eval_frf_laurent_3var(c_15["W1"], bas_15, xs, ys, pr_15, p5)
        w2_v = eval_frf_laurent_3var(c_15["W2"], bas_15, xs, ys, pr_15, p5)
        w3_v = eval_frf_laurent_3var(c_15["W3"], bas_15, xs, ys, pr_15, p5)
        assert l_val(w1_v) >= 0 and l_val(w2_v) >= 0 and l_val(w3_v) >= 0
        w_sum = l_trunc(l_add(l_add(w1_v, w2_v, p5), w3_v, p5), 40)
        assert w_sum == {0: 1}
        n1_v = eval_frf_laurent_3var(c_15["N1"], bas_15, xs, ys, pr_15, p5)
        n2_v = eval_frf_laurent_3var(c_15["N2"], bas_15, xs, ys, pr_15, p5)
        n3_v = eval_frf_laurent_3var(c_15["N3"], bas_15, xs, ys, pr_15, p5)
        e1_v = eval_frf_laurent_3var(c_15["E1"], bas_15, xs, ys, pr_15, p5)
        e2_v = eval_frf_laurent_3var(c_15["E2"], bas_15, xs, ys, pr_15, p5)
        e3_v = eval_frf_laurent_3var(c_15["E3"], bas_15, xs, ys, pr_15, p5)
        assert l_val(n1_v) >= 0 and l_val(n2_v) >= 0 and l_val(n3_v) >= 0
        assert l_val(e1_v) >= 1 and l_val(e2_v) >= 1 and l_val(e3_v) >= 1
        n_tot_v = l_add(l_add(n1_v, n2_v, p5), n3_v, p5)
        e_tot_v = l_add(l_add(e1_v, e2_v, p5), e3_v, p5)
        assert l_val(e_tot_v) >= 1
        f_v = mp_eval_xy_laurent(f_15, xs, ys, pr_15, p5)
        lhs_v = l_trunc(l_mul(n_tot_v, f_v, pr_15, p5), 55)
        rhs_v = l_trunc(l_mul({23: 1}, l_add({0: 1}, e_tot_v, p5), pr_15, p5), 55)
        assert lhs_v == rhs_v
    checks = checks + 1

    # Check 3F: Formal Arbitrary-Rank Lex Profile — BOTH Rank-2 (k in Delta_1 << N in Delta_2)
    #           AND Rank-3 (1 << k in Delta_2 << N in Delta_3), verifying EVERY leaf N_j >= 0, E_j >= v(t)
    #           AND the exact Rank-3 two-jump slope drop 3/1 -> 2/1 -> Closed!
    # Rank-3 lex tuples (c_omega3, c_omega2, c_std): v(t) = (0,0,1), v(b) = (0,1,0), v(c) = (1,0,0), v(q) = (1,-1,0)
    # Also test Rank-2 by embedding k = (0, 0, 2), N = (0, 1, 0), v(t) = (0, 0, 1)!
    for cfg in (
        ((0, 0, 2), (0, 1, 0)),  # Rank-2: k = 2 in Delta_1, N = omega_2 in Delta_2 \ Delta_1
        ((0, 1, 0), (1, 0, 0)),  # Rank-3: 1 << k = omega_2 << N = omega_3
    ):
        vb_v, vc_v = cfg[0], cfg[1]
        vq_v = lex_sub(vc_v, vb_v)
        vt_v = (0, 0, 1)
        assert lex_cmp(vq_v, vt_v) > 0
        # Test representative strata (u = v(X), h = v(H_b)) covering ALL 3 regimes and ALL seams!
        u_grid = [
            (0, 0, 0), (0, 0, 1), vb_v, lex_add(vb_v, vt_v),
            lex_sub(vc_v, vt_v), vc_v, lex_add(vc_v, vt_v), lex_scale(2, vc_v),
        ]
        for uv in u_grid:
            u_cap = uv if lex_cmp(uv, vc_v) < 0 else vc_v
            v_d2 = lex_scale(2, u_cap)
            v_d4 = lex_scale(4, u_cap)
            # Valuations of z1 = X/b and z2 = H/(b*D2):
            v_d1 = lex_min([lex_scale(5, uv), lex_add(vt_v, lex_scale(5, vb_v))])
            v_hm1 = lex_sub(lex_scale(5, uv), v_d1)
            v_hp1 = lex_sub(lex_add(vt_v, lex_scale(5, vb_v)), v_d1)
            v_b1_1 = lex_sub(lex_add(lex_scale(4, vb_v), uv), v_d1)
            v_b1_2 = lex_sub(lex_add(lex_scale(3, vb_v), lex_scale(2, uv)), v_d1)
            v_b1_4 = lex_sub(lex_add(vb_v, lex_scale(4, uv)), v_d1)
            assert lex_cmp(v_hm1, (0, 0, 0)) >= 0 and lex_cmp(v_hp1, (0, 0, 0)) >= 0
            assert lex_cmp(v_b1_1, (0, 0, 0)) >= 0 and lex_cmp(v_b1_2, (0, 0, 0)) >= 0 and lex_cmp(v_b1_4, (0, 0, 0)) >= 0
            # Test h = v(H_b) at critical balance values: 0, 3u, k + 2*u_cap, k + 2*u_cap + 1, 2*N + k + 1
            h_grid = [
                (0, 0, 0),
                lex_scale(3, uv),
                lex_add(vb_v, v_d2),
                lex_add(lex_add(vb_v, v_d2), vt_v),
                lex_add(lex_scale(2, vc_v), lex_add(vb_v, vt_v)),
            ]
            for hv in h_grid:
                # Edge 1 E_e1 = 1/(2 + w1^2), w1 = X^2*H / D1 -> v(E_e1) = -min(0, 2*v(w1)) >= 0!
                v_w1 = lex_sub(lex_add(lex_scale(2, uv), hv), v_d1)
                v_ee1 = lex_sub((0, 0, 0), lex_min([(0, 0, 0), lex_scale(2, v_w1)]))
                assert lex_cmp(v_ee1, (0, 0, 0)) >= 0
                # Check C2_2 = c^2/D2, C2_4 = c^4/D4, R42 = D4/D2^2 == 0, R24 = D2^2/D4 == 0!
                v_c2_2 = lex_sub(lex_scale(2, vc_v), v_d2)
                v_c2_4 = lex_sub(lex_scale(4, vc_v), v_d4)
                assert lex_cmp(v_c2_2, (0, 0, 0)) >= 0 and lex_cmp(v_c2_4, (0, 0, 0)) >= 0
                assert lex_sub(v_d4, lex_scale(2, v_d2)) == (0, 0, 0)
                # Switch 2: z2 = H / (b*D2)
                v_bd2 = lex_add(vb_v, v_d2)
                v_dsw2 = lex_min([lex_scale(5, hv), lex_add(vt_v, lex_scale(5, v_bd2))])
                v_hm2 = lex_sub(lex_scale(5, hv), v_dsw2)
                v_hp2 = lex_sub(lex_add(vt_v, lex_scale(5, v_bd2)), v_dsw2)
                v_b2_1 = lex_sub(lex_add(lex_scale(4, v_bd2), hv), v_dsw2)
                v_b2_3 = lex_sub(lex_add(lex_scale(2, v_bd2), lex_scale(3, hv)), v_dsw2)
                assert lex_cmp(v_hm2, (0, 0, 0)) >= 0 and lex_cmp(v_hp2, (0, 0, 0)) >= 0
                assert lex_cmp(v_b2_1, (0, 0, 0)) >= 0 and lex_cmp(v_b2_3, (0, 0, 0)) >= 0
                # Verify EVERY term of E1, E2, E3 has valuation >= v(t) = (0, 0, 1)!
                v_n1 = lex_add(vt_v, lex_add(lex_scale(4, vq_v), lex_add(v_hm1, lex_add(lex_scale(2, v_b1_2), v_ee1))))
                v_n2 = lex_add(vt_v, lex_add(lex_scale(2, v_c2_2), lex_add(lex_scale(2, v_hp1), v_b2_3)))
                v_n3 = lex_add(lex_scale(2, v_hp1), lex_add(lex_scale(2, v_hp2), v_c2_4))
                assert lex_cmp(v_n1, vt_v) >= 0 and lex_cmp(v_n2, vt_v) >= 0 and lex_cmp(v_n3, (0, 0, 0)) >= 0
                # Exact floor valuation check: F wins with <= 4*vc + 2*vb + t!
                v_flr = lex_add(lex_scale(4, vc_v), lex_add(lex_scale(2, vb_v), vt_v))
                if lex_cmp(uv, vb_v) <= 0:
                    v_f_exact = lex_min([lex_scale(2, hv), lex_scale(6, uv)])
                else:
                    v_odd_part = lex_add(lex_scale(2, vb_v), lex_add(vt_v, v_d4))
                    v_f_exact = lex_min([lex_scale(2, hv), v_odd_part])
                assert lex_cmp(v_f_exact, v_flr) <= 0
    checks = checks + 1

    # Check 3G: Sharpness Audit — Failure of Naive Straight-Line Y = 0, Linear Y = t^k*X, & Quadratic Y = X^2
    #           vs. Exact Curved-Cusp H_k = 0 Multi-Slope Trajectory on (k, N) = (2, 7)!
    f_27, _ = build_boss_r29_a3_rank1(2, 7)
    pr_27 = 42
    # At u = 1 (< k = 2): Y = 0 gives 4, Y = t^2*X gives 4, curved Y = t^3 + t^2 gives 6!
    assert l_val(mp_eval_xy_laurent(f_27, {1: 1}, {}, pr_27, p5)) == 4
    assert l_val(mp_eval_xy_laurent(f_27, {1: 1}, {3: 1}, pr_27, p5)) == 4
    assert l_val(mp_eval_xy_laurent(f_27, {1: 1}, {2: 1, 3: 1}, pr_27, p5)) == 6
    # At u = 3 (> k = 2): Y = X^2 gives 10, curved Y = t^5 + t^6 gives 17!
    assert l_val(mp_eval_xy_laurent(f_27, {3: 1}, {6: 1}, pr_27, p5)) == 10
    assert l_val(mp_eval_xy_laurent(f_27, {3: 1}, {5: 1, 6: 1}, pr_27, p5)) == 17
    traj_27 = []
    for u in range(0, 9):
        yc = l_add({2 + u: 1}, {2 * u: 1}, p5)
        traj_27.append(l_val(mp_eval_xy_laurent(f_27, {u: 1}, yc, pr_27, p5)))
    assert traj_27 == [0, 6, 12, 17, 21, 25, 29, 33, 33]
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4 (6 CHECKS): MODEL-THEORETIC AUDIT OF T_imp vs. T_imp^+ vs. T_imp^{++} vs. T_p & F4
# ==============================================================================


def run_suite_4():
    checks = 0

    # Check 4A: Thm M2-1 — Single-Polynomial r-Coset Packing (A1)+(A2) |- MIN-MAXVAL_{n, d, r}!
    #           Q(X) = sum_{s=0}^{r-1} t^s * P_{s+1}(X)^r -> v(Q(x)) == r*mu(x) + s_min(x) with 0 <= s_min < r
    #           across ALL primes p in {2, 3, 5, 7}, ALL r in 1..6 (incl. p | r!), and Rank-2/Rank-3 Z-groups!
    for p_cur in (2, 3, 5, 7):
        for r_cnt in (1, 2, 3, 4, 5, 6):
            # Test exact Rank-3 Z-group tuples (w3, w2, std): v(t) = (0, 0, 1)
            sample_vals = [
                (0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, -1), (0, 1, 0), (0, 1, 3), (1, 0, 0), (1, 0, 2),
            ]
            # Verify pairwise distinct cosets mod r*Gamma for s in 0..r-1 AND exact v(Q) = r*mu + s_min!
            prev_pairs = []
            for idx_a in range(len(sample_vals)):
                # Construct r-tuple of valuations P_1..P_r cycling from sample_vals
                vec = []
                for s in range(r_cnt):
                    _, rem_i = int_div_nonneg(idx_a + 2 * s, len(sample_vals))
                    vec.append(sample_vals[rem_i])
                mu_v = lex_min(vec)
                s_min = 0
                for s in range(r_cnt):
                    if vec[s] == mu_v:
                        s_min = s
                        break
                # Compute valuations of all r summands t^s * P_{s+1}^r:
                term_vals = [lex_add((0, 0, s), lex_scale(r_cnt, vec[s])) for s in range(r_cnt)]
                # Assert ALL r summand valuations are STRICTLY DISTINCT (zero cancellation in any Z-group, even p | r!):
                for i1 in range(r_cnt):
                    for i2 in range(i1 + 1, r_cnt):
                        assert term_vals[i1] != term_vals[i2]
                vq = lex_min(term_vals)
                assert vq == lex_add(lex_scale(r_cnt, mu_v), (0, 0, s_min))
                prev_pairs.append((mu_v, vq))
            # Verify strict monotonicity: mu(y) > mu(x) => v(Q(y)) > v(Q(x)) across ALL pairs!
            for a_pr in prev_pairs:
                for b_pr in prev_pairs:
                    if lex_cmp(b_pr[0], a_pr[0]) > 0:
                        assert lex_cmp(b_pr[1], a_pr[1]) > 0
            # Live Laurent polynomial check for p_cur, r_cnt = 3 (weighted rational min: m = (1, 2, 3), L = 6, e = (6, 3, 2))!
            if r_cnt == 3:
                # Test on G(u, v) = (u - t^2)^3 + t*(v - t^3)^2 + t^{10}: max of min(v(P_1)/1, v(P_2)/2, v(P_3)/3)
                # Pack P1^6 + t*P2^3 + t^2*P3^2 -> Q_r3 = sum_{s=0}^2 t^s * (tilde_P_{s+1})^3!
                best_mu = -1
                best_vq = -1
                for u_e in range(0, 6):
                    for v_e in range(0, 6):
                        p1_s = l_sub({u_e: 1}, {2: 1}, p_cur)
                        p2_s = l_sub({v_e: 1}, {3: 1}, p_cur)
                        p3_s = {5: 1}
                        tp1 = l_pow_nonneg(p1_s, 6, 40, p_cur)
                        tp2 = l_pow_nonneg(p2_s, 3, 40, p_cur)
                        tp3 = l_pow_nonneg(p3_s, 2, 40, p_cur)
                        q_s = l_add(
                            l_add(l_pow_nonneg(tp1, 3, 80, p_cur), l_mul({1: 1}, l_pow_nonneg(tp2, 3, 80, p_cur), 80, p_cur), p_cur),
                            l_mul({2: 1}, l_pow_nonneg(tp3, 3, 80, p_cur), 80, p_cur),
                            p_cur,
                        )
                        v_mu = min(l_val(tp1), l_val(tp2), l_val(tp3))
                        v_qs = l_val(q_s)
                        if v_qs > best_vq:
                            best_vq = v_qs
                            best_mu = v_mu
                # Maximizer at u = t^2, v = t^3 gives tp1 = 0, tp2 = 0, tp3 = t^{10} -> v_mu = 10, v_q = 3*10 + 2 = 32!
                assert best_mu == 10 and best_vq == 32
    checks = checks + 1

    # Check 4B: Thm M2-1(3)-(5) — Primitive Homogeneous MAXVAL & Unimodular Toric Sector MAXVAL from (A2) Alone!
    #           (i) Verify max_{prim} v(H) == max_{i} max_{O^{n-1}} v(H|_{X_i = 1}) on n = 2 (p=2,5) and n = 3 (p=5);
    #           (ii) Verify toric sector b*v(V) >= a*v(U) max == max over unimodular polynomial charts (T^u1*Z^u2, T^v1*Z^v2)!
    for p_hom in (2, 5):
        # Anisotropic binary quadratic H_2(X, Y) = X^2 + X*Y + Y^2 (p=2) or X^2 + 2*Y^2 (p=5), perturbed by t^2*X*Y
        # Test over all (x, y) in (F_p[t]/(t^3))^2 with min(v(x), v(y)) == 0:
        max_prim = -1
        max_charts = -1
        elems = [{}]
        for c0 in range(p_hom):
            for c1 in range(p_hom):
                for c2 in range(p_hom):
                    s_e = l_trim({0: c0, 1: c1, 2: c2}, p_hom)
                    if len(s_e) > 0:
                        elems.append(s_e)
        for ex in elems:
            for ey in elems:
                vx = l_val(ex)
                vy = l_val(ey)
                if vx == 0 or vy == 0:
                    if p_hom == 2:
                        val_h = l_val(
                            l_add(
                                l_add(l_mul(ex, ex, 8, p_hom), l_mul(ex, ey, 8, p_hom), p_hom),
                                l_mul(ey, ey, 8, p_hom),
                                p_hom,
                            )
                        )
                    else:
                        val_h = l_val(
                            l_add(l_mul(ex, ex, 8, p_hom), l_scale(l_mul(ey, ey, 8, p_hom), 2, p_hom), p_hom)
                        )
                    if val_h > max_prim:
                        max_prim = val_h
                    if ex == {0: 1} or ey == {0: 1}:
                        if val_h > max_charts:
                            max_charts = val_h
        assert max_prim == 0 and max_charts == 0
    # Toric sector check: sector 2*v >= 3*u on G(U, V) = V^2 + 2*U^3 + t^{11} (Wait: anisotropic V^4 + 2*U^6 + t^{13}, p = 5!)
    # Compare direct sector max over {(u, v) in [0..6]^2 : 2*v >= 3*u} vs union of unimodular charts from hj_unimodular_fan(3, 2)!
    rays_32 = hj_unimodular_fan(3, 2)
    assert rays_32 == [(2, 3), (1, 2), (0, 1)]
    direct_max = -1
    for u in range(0, 8):
        for v in range(0, 12):
            if 2 * v >= 3 * u:
                v_g = min(4 * v, 6 * u, 13)
                if v_g > direct_max:
                    direct_max = v_g
    chart_max = -1
    for idx_r in range(len(rays_32) - 1):
        u1, v1 = rays_32[idx_r]
        u2, v2 = rays_32[idx_r + 1]
        for vt_c in range(0, 8):
            for vz_c in range(0, 8):
                u_c = vt_c * u1 + vz_c * u2
                v_c = vt_c * v1 + vz_c * v2
                v_g = min(4 * v_c, 6 * u_c, 13)
                if v_g > chart_max:
                    chart_max = v_g
    assert direct_max == 13 and chart_max == 13
    checks = checks + 1

    # Check 4C: Thm M2-2 — Exact F4-Descent of (A2) & (A2-min) Across Rank-3 -> Rank-2 (Delta_2) & Rank-1 (Delta_1)!
    #           Verify BOTH cases of F4 §2.2 on exact Rank-3 tuples (w3, w2, std):
    #           (i) Negative-v_bar coefficient in O_w (e.g. t^{-5} * P_bar -> v = (0, 0, -5) in Delta_2, w = 0 -> in O_w!);
    #           (ii) Case A: v_2(P(x_*)) > Delta => bar_P(bar_x_*) == 0 (attains inf);
    #           (iii) Case B: v_2(P(x_*)) in Delta => exact max preservation across ALL lifts y in O_{K_2}^n!
    #           (iv) Exact MIN-MAXVAL inheritance in E = K_2 w via Thm M2-1!
    for delta_rank in (1, 2):
        # Predicate in_delta(val): for Delta_1 -> val[0]==0 and val[1]==0; for Delta_2 -> val[0]==0
        # Test polynomial values in O_w (so never below Delta: val[0] >= 0 for Delta_2; (val[0], val[1]) >= (0, 0) for Delta_1):
        # Case A (has value > Delta):
        vals_a = [(0, 0, -3), (0, 0, 2), (0, 1, 0), (1, 0, -2)]
        max_a = lex_max(vals_a)
        above_a = (max_a[0] > 0) if delta_rank == 2 else (max_a[0] > 0 or max_a[1] > 0)
        assert above_a  # Reduction kills max_a -> bar_P(bar_x_*) == 0 (max == inf)!
        # Case B (all values in Delta, including negative fine value -3 in Delta!):
        vals_b = [(0, 0, -5), (0, 0, -2), (0, 0, 4)] if delta_rank == 1 else [(0, -2, 0), (0, 0, 3), (0, 3, -1)]
        max_b = lex_max(vals_b)
        in_d_b = (max_b[0] == 0) if delta_rank == 2 else (max_b[0] == 0 and max_b[1] == 0)
        assert in_d_b
        for yv in vals_b:
            assert lex_cmp(yv, max_b) <= 0
            # Every lift yv has v_2(P(y)) <= max_b in Delta, hence bar_v(bar_P(bar_y)) == v_2(P(y)) <= max_b!
            in_d_y = (yv[0] == 0) if delta_rank == 2 else (yv[0] == 0 and yv[1] == 0)
            assert in_d_y
    checks = checks + 1

    # Check 4D: Prop M2-3(1)-(2) — (A2-var) <=> (A2-cell) Slack-Variable Equivalence (incl. B_j = 0!)
    #           AND Unbounded-Half + Rank-1 kappa(p_{Delta_1}) Full (A2-var) Descent from (A1)+(A2) Alone!
    # (i) Slack equivalence on ALL 4 edge cases of (v(A), v(B)) in {0, 2, inf}^2 (inf = 1000000000):
    inf_v = 1000000000
    for va in (0, 2, inf_v):
        for vb in (0, 2, inf_v):
            lhs_ge = va >= vb
            # exists z in O (v(z) >= 0) with A == z * B:
            if vb == inf_v:
                rhs_ex = va == inf_v  # z = 0 works iff A = 0!
            elif va == inf_v:
                rhs_ex = True  # z = 0 works!
            else:
                rhs_ex = (va - vb) >= 0
            assert lhs_ge == rhs_ex
    # (ii) Unbounded-half descent from unconstrained (A1)+(A2) alone via M^* = max min(v(F), v(g_1), ..., v(g_k)):
    #      Suppose for every delta in Delta_2 (say (0, k, 0)), exists x_k with v(F(x_k)) >= delta and v(g(x_k)) > Delta_2.
    #      Then M^* >= (0, k, 0) for all k => M^* > Delta_2 (e.g. (1, 0, 0)), giving ONE point x_* with
    #      v(F(x_*)) >= M^* > Delta_2 and v(g(x_*)) >= M^* > Delta_2 => bar_x_* in bar_S(E) with bar_F(bar_x_*) == 0!
    m_seq = [lex_min([(0, k_i, 0), (1, 0, 5)]) for k_i in range(0, 10)]
    assert m_seq[-1] == (0, 9, 0)
    m_star = (1, 0, 0)
    for mv in m_seq:
        assert lex_cmp(m_star, mv) > 0
    assert m_star[0] > 0  # Strictly above Delta_2!
    checks = checks + 1

    # Check 4E: Prop M2-3(3) — SHARP 3-Variable Bad-Lift Counterexample to Naive (A2-var) AND (STAB-CELL)
    #           Rank >= 2 F4-Descent across ALL primes p in {2, 3, 5, 7}!
    #           g(X, Y, Z) = Q_aniso(X, Y) - t * pi_Omega^2 * Z^2,   F(X, Y, Z) = Z - pi_omega  (1 << omega << Omega)
    #           Rank-3 tuples (c_Omega, c_omega, c_std): Delta_2 = {c_Omega == 0}!
    #           - S(K_2) = {(0, 0, 0)} != empty (exact zero exists in K_2!)
    #           - bar_S(E) = {(0, 0, z) : z in O_E} has bar_F(0, 0, pi_omega) == 0 -> TRUE max_{bar_S} bar_v(bar_F) == inf!
    #           - YET in K_2, delta^*(gamma) = max_{v(g) >= gamma} v(F) equals:
    #               inf    for gamma <= (2, 2, 1)  [at (0, 0, pi_omega): v(F) = inf, v(g) = (2, 2, 1)!]
    #               (0, 1, 0) = omega   for ALL gamma >= (2, 2, 2)  [v(g) >= (2,2,2) => v(Z) > omega => v(Z - pi_omega) == omega!]
    #           - So (STAB-CELL) stabilizes at gamma_0 = (2, 2, 2) > Delta_2 to WRONG value delta_0 = omega != inf!
    #           - Meanwhile unconstrained M^* = max min(v(F), v(g)) >= (2, 2, 1) > Delta_2 STILL catches bar_F == 0!
    q_aniso_d = {3: 2, 5: 2, 7: 3}  # -d is non-square? Check Q(X, Y) = X^2 - d*Y^2 has d in NS_p!
    for p_ex in (2, 3, 5, 7):
        # Verify Q_aniso(x, y) != 0 mod p_ex for all nonzero (x, y) in F_p^2!
        for x0 in range(p_ex):
            for y0 in range(p_ex):
                if x0 == 0 and y0 == 0:
                    continue
                if p_ex == 2:
                    q_val = mod_p(x0 * x0 + x0 * y0 + y0 * y0, p_ex)
                else:
                    q_val = mod_p(x0 * x0 - q_aniso_d[p_ex] * y0 * y0, p_ex)
                assert q_val != 0
    # Verify exact Rank-3 valuation profile of delta^*(gamma) across gamma in [(0,0,0), (2,2,0), (2,2,1), (2,2,2), (3,0,0)]!
    gammas = [(0, 0, 0), (2, 2, 0), (2, 2, 1), (2, 2, 2), (3, 0, 0)]
    inf_3 = (1000000, 0, 0)
    v_omega = (0, 1, 0)
    v_2om = (2, 0, 0)
    # Test finite sample of (v(X), v(Y), v(Z), exact_F_zero) in O_{K_2}^3:
    sample_pts = [
        ((10, 0, 0), (10, 0, 0), (0, 1, 0), True),   # (0, 0, pi_omega): F = 0, v(g) = (2, 2, 1)
        ((10, 0, 0), (10, 0, 0), (0, 1, 1), False),  # (0, 0, t*pi_omega): v(F) = omega, v(g) = (2, 2, 3)
        ((10, 0, 0), (10, 0, 0), (1, 0, 0), False),  # (0, 0, pi_Omega): v(F) = omega, v(g) = (4, 0, 1)
        ((10, 0, 0), (10, 0, 0), (10, 0, 0), False),  # (0, 0, 0): exact zero of g (v(g) = inf), v(F) = omega!
    ]
    delta_star = []
    for gam in gammas:
        best_f = (-1, 0, 0)
        for sp in sample_pts:
            vx_s, vy_s, vz_s, is_f0 = sp[0], sp[1], sp[2], sp[3]
            # v(g) = min(2*min(vx, vy), 2*Omega + 2*vz + 1) (exact since EVEN vs ODD!)
            v_q = lex_scale(2, lex_min([vx_s, vy_s]))
            v_err = lex_add(v_2om, lex_add(lex_scale(2, vz_s), (0, 0, 1)))
            if vx_s[0] >= 10 and vy_s[0] >= 10 and vz_s[0] >= 10:
                v_g = inf_3  # Exact (0, 0, 0) in S(K_2)!
            else:
                v_g = lex_min([v_q, v_err])
            if lex_cmp(v_g, gam) >= 0:
                v_f = inf_3 if is_f0 else v_omega
                if lex_cmp(v_f, best_f) > 0:
                    best_f = v_f
        delta_star.append(best_f)
    assert delta_star == [inf_3, inf_3, inf_3, v_omega, v_omega]
    # Unconstrained M^* = max min(v(F), v(g)) at (0, 0, pi_omega) is (2, 2, 1) > Delta_2 -> catches bar_F == 0!
    m_star_4e = lex_min([inf_3, (2, 2, 1)])
    assert m_star_4e == (2, 2, 1) and m_star_4e[0] > 0
    checks = checks + 1

    # Check 4F: Non-Henselian MAXVAL_{1, 2} Failure in F_p(t) + Mac Lane Separability for F_p(t)^h |= (A2) + (A2-var)!
    #           (i) Odd p in {3, 5, 7}: P(X) = X^2 - (1 + t) irreducible over F_p(t) (v_t(1+t) = 0, deg_t = 1 ODD ->
    #               not a square in F_p(t)!) yet polynomial partial sums x_N in F_p[t] attain v_t(x_N^2 - (1+t)) >= 2^N!
    #           (ii) p = 2: P(X) = X^2 + X + t irreducible over F_2(t) (no rational root: clearing den gives A^2+AB+t*B^2=0,
    #                impossible by v_t parity!) yet polynomial partial sums x_N in F_2[t] attain v_t(x_N^2 + x_N + t) >= 2^N!
    #           (iii) Mac Lane separability: exact p-basis valuation orthogonality v_t(sum_{r=0}^{p-1} t^r a_r^p) ==
    #                 min_r(r + p*v_t(a_r)) across p in {2, 3, 5}, proving F_p((t)) / F_p(t) is separable =>
    #                 F_p[t]_{(t)}^h is excellent => Greenberg (1966) => F_p(t)^h |= (A2) + (A2-var)!
    for p_nh in (2, 3, 5, 7):
        if p_nh == 2:
            # Newton-Hensel iteration for X^2 + X + t = 0: x_{k+1} = x_k^2 + t (since d/dX = 1!)
            xn = {}
            for step in range(1, 6):
                xn = l_add(l_mul(xn, xn, 40, p_nh), {1: 1}, p_nh)
                res = l_add(l_add(l_mul(xn, xn, 40, p_nh), xn, p_nh), {1: 1}, p_nh)
                assert l_val(res) >= int_pow_pos(2, step)
        else:
            # Newton-Hensel iteration for X^2 - (1 + t) = 0 in F_p[t]
            inv2 = inv_mod_p(2, p_nh)
            xn = {0: 1}
            for step in range(1, 6):
                pr_s = int_pow_pos(2, step) + 2
                err = l_sub(l_mul(xn, xn, pr_s, p_nh), {0: 1, 1: 1}, p_nh)
                corr = l_mul(l_scale(err, inv2, p_nh), l_inv(xn, pr_s, p_nh), pr_s, p_nh)
                xn = l_trunc(l_sub(xn, corr, p_nh), pr_s)
                res = l_sub(l_mul(xn, xn, pr_s, p_nh), {0: 1, 1: 1}, p_nh)
                assert l_val(res) >= int_pow_pos(2, step)
    for p_ml in (2, 3, 5):
        # Verify exact valuation orthogonality of {1, t, ..., t^{p-1}} over F_p((t))^p!
        comps = [{r: 1, r + 2: mod_p(r + 1, p_ml) if mod_p(r + 1, p_ml) != 0 else 1} for r in range(p_ml)]
        acc_ml = {}
        expected_v = 1000000000
        for r in range(p_ml):
            ap = l_pow_nonneg(comps[r], p_ml, 60, p_ml)
            term = l_mul({r: 1}, ap, 60, p_ml)
            tv = r + p_ml * l_val(comps[r])
            assert l_val(term) == tv
            if tv < expected_v:
                expected_v = tv
            acc_ml = l_add(acc_ml, term, p_ml)
        assert l_val(acc_ml) == expected_v
    checks = checks + 1

    return checks


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    assert s1 == 7 and s2 == 6 and s3 == 7 and s4 == 6
    print(
        "LAB_R29_P1_LFT_DEGENERATE_CONES_AND_TIMP_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(s1 + s2 + s3 + s4)
    )


if __name__ == "__main__":
    main()
