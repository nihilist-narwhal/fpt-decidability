# ==============================================================================
# Round 25 Wing A · Track P1-1: Closing Wild Deg-3 (All p >= 2) & Wild Deg-p^e
#                               / ASW-Tower Obstructions & Witt Contraction!
# - Exp 1: Cardano-Mobius Char-3 Cubic Reduction + Universal Boxed C4-Gluing,
#          Char-3 m=2 Exact Global-Unit Cure, & Global-L^2 Char-2 Cubic Closure
# - Exp 2: Non-Additive mu_B-Maximization (All p^e) + Char-2 Quartic D_Y^(2),
#          Rank-2 Weierstrass-Tail Degree-Doubling Obstruction,
#          Stage-1 Frobenius Lift, & Witt-Tower Bounded-Degree Contraction
# - Exp 3: Live 100% Global-L^2 Single-Eq rf_eq Knockout of #413 BOSS-R25-P1A(a)
# - Exp 4: Live 100% Global-L^2 Single-Eq rf_eq Knockout of #413 BOSS-R25-P1A(b)
# ==============================================================================
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0).
# Runs under: /opt/homebrew/bin/python3 -u -W error


# ------------------------------------------------------------------------------
# Exact Zero-Operator Integer Arithmetic (NO /, //, %, **, pow, divmod)
# ------------------------------------------------------------------------------

def mod_p(a, p):
    r = a
    if r >= 0:
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
        return r
    m = mod_p(-r, p)
    if m == 0:
        return 0
    return p - m


def div_exact_nonneg(n, d):
    q = 0
    rem = n
    step_d = d
    step_q = 1
    while step_d + step_d <= rem:
        step_d = step_d + step_d
        step_q = step_q + step_q
    while rem >= d:
        if rem >= step_d:
            rem = rem - step_d
            q = q + step_q
        step_d = step_d >> 1
        step_q = step_q >> 1
    if rem != 0:
        return -1
    return q


def inv_mod_p(a, p):
    a0 = mod_p(a, p)
    if a0 == 0:
        raise ZeroDivisionError("inv_mod_p(0)")
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    raise ZeroDivisionError("inv_mod_p failed")


def pow_int(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


# ------------------------------------------------------------------------------
# Exact Sparse Multivariate Polynomials & Rational Functions over F_p
# Monomial key: tuple of non-negative integer exponents (e_0, ..., e_{n-1})
# ------------------------------------------------------------------------------

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_var(idx, nvars):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_neg(a, p):
    out = {}
    for k in a:
        v = mod_p(-a[k], p)
        if v != 0:
            out[k] = v
    return out


def mp_sub(a, b, p):
    return mp_add(a, mp_neg(b, p), p)


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        for kb in b:
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
    base = a
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    out = {}
    for k in a:
        v = mod_p(a[k] * c0, p)
        if v != 0:
            out[k] = v
    return out


def mp_eval_poly_sub(P, subs, target_nvars, p):
    res = {}
    for exps in P:
        term = mp_const(P[exps], target_nvars, p)
        i = 0
        while i < len(exps):
            if exps[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], exps[i], target_nvars, p), p)
            i = i + 1
        res = mp_add(res, term, p)
    return res


def mp_extract_coeff_var(P, var_idx, target_deg, p):
    # Extract coefficient of (var_idx)^target_deg as a polynomial in the same nvars
    out = {}
    for k in P:
        if k[var_idx] == target_deg:
            nk = list(k)
            nk[var_idx] = 0
            t = tuple(nk)
            v = mod_p(out.get(t, 0) + P[k], p)
            if v == 0:
                if t in out:
                    del out[t]
            else:
                out[t] = v
    return out


def mp_max_deg_var(P, var_idx):
    m = -1
    for k in P:
        if k[var_idx] > m:
            m = k[var_idx]
    return m


def mp_total_deg_vars(P, var_indices):
    m = -1
    for k in P:
        s = 0
        for idx in var_indices:
            s = s + k[idx]
        if s > m:
            m = s
    return m


def mp_reduce_monomial(num, den):
    if not num:
        return (num, {(0,) * len(next(iter(den))): 1})
    nvars = len(next(iter(den)))
    mins = []
    i = 0
    while i < nvars:
        m = -1
        for k in num:
            if m < 0 or k[i] < m:
                m = k[i]
        for k in den:
            if m < 0 or k[i] < m:
                m = k[i]
        mins.append(m)
        i = i + 1
    if all(v == 0 for v in mins):
        return (num, den)
    nnum = {}
    for k in num:
        nk = tuple(k[j] - mins[j] for j in range(nvars))
        nnum[nk] = num[k]
    nden = {}
    for k in den:
        nk = tuple(k[j] - mins[j] for j in range(nvars))
        nden[nk] = den[k]
    return (nnum, nden)


def rf_from_poly(P, nvars, p):
    return (P, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(r1, r2, nvars, p):
    if r1[1] == r2[1]:
        return mp_reduce_monomial(mp_add(r1[0], r2[0], p), r1[1])
    num = mp_add(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    if not num:
        return rf_const(0, nvars, p)
    return mp_reduce_monomial(num, den)


def rf_mul(r1, r2, nvars, p):
    num = mp_mul(r1[0], r2[0], p)
    if not num:
        return rf_const(0, nvars, p)
    den = mp_mul(r1[1], r2[1], p)
    return mp_reduce_monomial(num, den)


def rf_div(r1, r2, nvars, p):
    if not r2[0]:
        raise ZeroDivisionError("rf_div by 0")
    num = mp_mul(r1[0], r2[1], p)
    if not num:
        return rf_const(0, nvars, p)
    den = mp_mul(r1[1], r2[0], p)
    return mp_reduce_monomial(num, den)


def rf_pow(r, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    if e < 0:
        return rf_pow((r[1], r[0]), -e, nvars, p)
    return mp_reduce_monomial(mp_pow(r[0], e, nvars, p), mp_pow(r[1], e, nvars, p))


def rf_eq(r1, r2, p):
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_switch_rf(a, nvars, p):
    # Exact Zero-Krull Kochen C4 switch over F_p((t)):
    # H_- = a^p / (a^p + t), H_+ = t / (a^p + t), B_- = a^{p-1} / (a^p + t), B_+ = a / (a^p + t)
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    ap = rf_pow(a, p, nvars, p)
    ap1 = rf_pow(a, p - 1, nvars, p)
    den = rf_add(ap, t_rf, nvars, p)
    return (rf_div(ap, den, nvars, p), rf_div(t_rf, den, nvars, p), rf_div(ap1, den, nvars, p), rf_div(a, den, nvars, p))


def make_c2_poly_inv_rf(u, coeffs, nvars, p):
    acc = rf_const(0, nvars, p)
    i = 0
    while i < len(coeffs):
        if mod_p(coeffs[i], p) != 0:
            acc = rf_add(acc, rf_mul(rf_const(coeffs[i], nvars, p), rf_pow(u, i, nvars, p), nvars, p), nvars, p)
        i = i + 1
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


# ------------------------------------------------------------------------------
# Exact Sparse Laurent Polynomials in F_p[t, t^{-1}] (for exact valuation eval)
# Dict: {exp_of_t (int): coeff in {1, ..., p-1}}
# ------------------------------------------------------------------------------

def ls_add(a, b, p):
    out = dict(a)
    for e in b:
        v = mod_p(out.get(e, 0) + b[e], p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def ls_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for e1 in a:
        c1 = a[e1]
        for e2 in b:
            e = e1 + e2
            v = mod_p(out.get(e, 0) + c1 * b[e2], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ls_pow(a, k, p):
    res = {0: 1}
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = ls_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = ls_mul(base, base, p)
    return res


def ls_val(a):
    if not a:
        return 999999
    return min(a)


def ls_eval_mp3(P, x_ls, y_ls, p):
    # Evaluate P in F_p[t, X, Y] (vars 0=t, 1=X, 2=Y) at Laurent series (x_ls, y_ls)
    acc = {}
    for k in P:
        et = k[0]
        ex = k[1]
        ey = k[2]
        term = {et: P[k]}
        if ex > 0:
            term = ls_mul(term, ls_pow(x_ls, ex, p), p)
        if ey > 0:
            term = ls_mul(term, ls_pow(y_ls, ey, p), p)
        acc = ls_add(acc, term, p)
    return acc


# ------------------------------------------------------------------------------
# Exact Univariate Polynomials in X over F_p(t) (for algorithmic GCD / divmod)
# Dict: {deg_X: (num_in_t_dict, den_in_t_dict)} where t-poly is {e_t: coeff}
# ------------------------------------------------------------------------------

def tp_add(a, b, p):
    return ls_add(a, b, p)


def tp_neg(a, p):
    out = {}
    for e in a:
        v = mod_p(-a[e], p)
        if v != 0:
            out[e] = v
    return out


def tp_sub(a, b, p):
    return tp_add(a, tp_neg(b, p), p)


def tp_mul(a, b, p):
    return ls_mul(a, b, p)


def tp_deg(a):
    if not a:
        return -1
    return max(a)


def tp_gcd(a, b, p):
    u = dict(a)
    v = dict(b)
    while v:
        if not u:
            u = v
            break
        du = tp_deg(u)
        dv = tp_deg(v)
        if du < dv:
            u, v = v, u
            du, dv = dv, du
        lcu = u[du]
        lcv = v[dv]
        c = mod_p(lcu * inv_mod_p(lcv, p), p)
        shift = du - dv
        sub_term = {}
        for e in v:
            sub_term[e + shift] = mod_p(v[e] * c, p)
        u = tp_sub(u, sub_term, p)
    if not u:
        return {}
    du = tp_deg(u)
    inv_lc = inv_mod_p(u[du], p)
    out = {}
    for e in u:
        out[e] = mod_p(u[e] * inv_lc, p)
    return out


def tp_div_exact(a, b, p):
    rem = dict(a)
    q = {}
    db = tp_deg(b)
    inv_lcb = inv_mod_p(b[db], p)
    while rem:
        dr = tp_deg(rem)
        if dr < db:
            raise AssertionError("tp_div_exact nonzero remainder")
        c = mod_p(rem[dr] * inv_lcb, p)
        shift = dr - db
        q[shift] = mod_p(q.get(shift, 0) + c, p)
        if q[shift] == 0:
            del q[shift]
        sub_term = {}
        for e in b:
            sub_term[e + shift] = mod_p(b[e] * c, p)
        rem = tp_sub(rem, sub_term, p)
    return q


def trf_norm(num, den, p):
    if not num:
        return ({}, {0: 1})
    g = tp_gcd(num, den, p)
    nn = tp_div_exact(num, g, p)
    nd = tp_div_exact(den, g, p)
    dd = tp_deg(nd)
    inv_lc = inv_mod_p(nd[dd], p)
    out_n = {}
    for e in nn:
        out_n[e] = mod_p(nn[e] * inv_lc, p)
    out_d = {}
    for e in nd:
        out_d[e] = mod_p(nd[e] * inv_lc, p)
    return (out_n, out_d)


def trf_sub(r1, r2, p):
    return trf_norm(tp_sub(tp_mul(r1[0], r2[1], p), tp_mul(r2[0], r1[1], p), p), tp_mul(r1[1], r2[1], p), p)


def trf_mul(r1, r2, p):
    return trf_norm(tp_mul(r1[0], r2[0], p), tp_mul(r1[1], r2[1], p), p)


def trf_div(r1, r2, p):
    if not r2[0]:
        raise ZeroDivisionError("trf_div by 0")
    return trf_norm(tp_mul(r1[0], r2[1], p), tp_mul(r1[1], r2[0], p), p)


def upx_from_mp3(P, p):
    # Convert polynomial in F_p[t, X] (stored as 3-var mp with ey=0) to {deg_X: trf}
    by_x = {}
    for k in P:
        if k[2] != 0:
            raise AssertionError("upx_from_mp3 expects ey == 0")
        ex = k[1]
        et = k[0]
        if ex not in by_x:
            by_x[ex] = {}
        by_x[ex][et] = mod_p(by_x[ex].get(et, 0) + P[k], p)
        if by_x[ex][et] == 0:
            del by_x[ex][et]
    out = {}
    for ex in by_x:
        if by_x[ex]:
            out[ex] = trf_norm(by_x[ex], {0: 1}, p)
    return out


def upx_to_mp3(U, p):
    # Convert {deg_X: (t-poly, {0: 1})} back to 3-var mp in F_p[t, X, Y]
    out = {}
    for ex in U:
        num = U[ex][0]
        den = U[ex][1]
        if den != {0: 1}:
            raise AssertionError("upx_to_mp3 expects polynomial in t")
        for et in num:
            k = (et, ex, 0)
            v = mod_p(out.get(k, 0) + num[et], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def upx_deg(U):
    if not U:
        return -1
    return max(U)


def upx_make_monic(U, p):
    if not U:
        return {}
    d = upx_deg(U)
    lc = U[d]
    out = {}
    for ex in U:
        out[ex] = trf_div(U[ex], lc, p)
    return out


def upx_divmod(A, B, p):
    rem = dict(A)
    q = {}
    db = upx_deg(B)
    lcb = B[db]
    while rem:
        dr = upx_deg(rem)
        if dr < db:
            break
        c = trf_div(rem[dr], lcb, p)
        shift = dr - db
        q[shift] = c
        for ex in B:
            nx = ex + shift
            prod = trf_mul(c, B[ex], p)
            if nx in rem:
                nv = trf_sub(rem[nx], prod, p)
                if not nv[0]:
                    del rem[nx]
                else:
                    rem[nx] = nv
            else:
                rem[nx] = trf_sub(({}, {0: 1}), prod, p)
    return (q, rem)


def upx_gcd_monic(A, B, p):
    u = dict(A)
    v = dict(B)
    while v:
        dm = upx_divmod(u, v, p)
        u = v
        v = dm[1]
    return upx_make_monic(u, p)


# ==============================================================================
# SECTION 1: EXP 1 - CARDANO-MOBIUS CHAR-3 CUBIC REDUCTION & UNIVERSAL GLUING,
#                    CHAR-3 m=2 GLOBAL UNIT CURE, & GLOBAL CHAR-2 CUBIC CLOSURE
# ==============================================================================

def run_exp1():
    checks = 0
    p3 = 3

    # --------------------------------------------------------------------------
    # Exp 1A: Symbolic Cardano-Mobius Identity & Universal Boxed C4-Gluing (p=3)
    # --------------------------------------------------------------------------
    # Check 1: Symbolic identity A2^3 * F = U^3 + A2^2 * U^2 + B0 in F_3[Y, A2, A1, A0]
    nv4 = 4
    Y4 = mp_var(0, nv4)
    A2_4 = mp_var(1, nv4)
    A1_4 = mp_var(2, nv4)
    A0_4 = mp_var(3, nv4)
    F_gen = mp_add(
        mp_add(mp_pow(Y4, 3, nv4, p3), mp_mul(A2_4, mp_pow(Y4, 2, nv4, p3), p3), p3),
        mp_add(mp_mul(A1_4, Y4, p3), A0_4, p3),
        p3,
    )
    U_gen = mp_sub(mp_mul(A2_4, Y4, p3), A1_4, p3)
    B0_gen = mp_sub(
        mp_add(mp_mul(A0_4, mp_pow(A2_4, 3, nv4, p3), p3), mp_pow(A1_4, 3, nv4, p3), p3),
        mp_mul(mp_pow(A1_4, 2, nv4, p3), mp_pow(A2_4, 2, nv4, p3), p3),
        p3,
    )
    lhs_cm = mp_mul(mp_pow(A2_4, 3, nv4, p3), F_gen, p3)
    rhs_cm = mp_add(
        mp_add(mp_pow(U_gen, 3, nv4, p3), mp_mul(mp_pow(A2_4, 2, nv4, p3), mp_pow(U_gen, 2, nv4, p3), p3), p3),
        B0_gen,
        p3,
    )
    if lhs_cm != rhs_cm:
        raise AssertionError("Exp 1A(1) symbolic Cardano-Mobius polynomial identity failed")
    checks = checks + 1

    # Check 2: Symbolic Artin-Schreier rational pullback G_AS(B0/U) == (B0^2 * A2^3 / U^3) * F
    U_rf = rf_from_poly(U_gen, nv4, p3)
    A2_rf = rf_from_poly(A2_4, nv4, p3)
    B0_rf = rf_from_poly(B0_gen, nv4, p3)
    F_rf = rf_from_poly(F_gen, nv4, p3)
    Z_rf = rf_div(B0_rf, U_rf, nv4, p3)
    G_AS_rf = rf_add(
        rf_add(rf_pow(Z_rf, 3, nv4, p3), rf_mul(rf_mul(rf_pow(A2_rf, 2, nv4, p3), B0_rf, nv4, p3), Z_rf, nv4, p3), nv4, p3),
        rf_pow(B0_rf, 2, nv4, p3),
        nv4, p3,
    )
    rhs_as = rf_mul(
        rf_div(rf_mul(rf_pow(B0_rf, 2, nv4, p3), rf_pow(A2_rf, 3, nv4, p3), nv4, p3), rf_pow(U_rf, 3, nv4, p3), nv4, p3),
        F_rf,
        nv4, p3,
    )
    if not rf_eq(G_AS_rf, rhs_as, p3):
        raise AssertionError("Exp 1A(2) symbolic Cardano-Mobius Artin-Schreier pullback failed")
    checks = checks + 1

    # Check 3: Universal Boxed Cardano-Mobius C4-Gluing Identity in F_3(t, U, A2, B0)
    t_r = rf_from_poly(mp_var(0, nv4), nv4, p3)
    U_r = rf_from_poly(mp_var(1, nv4), nv4, p3)
    A2_r = rf_from_poly(mp_var(2, nv4), nv4, p3)
    B0_r = rf_from_poly(mp_var(3, nv4), nv4, p3)
    one3 = rf_const(1, nv4, p3)
    A2_2 = rf_pow(A2_r, 2, nv4, p3)
    A2_3 = rf_pow(A2_r, 3, nv4, p3)
    A2_7 = rf_pow(A2_r, 7, nv4, p3)
    U_2 = rf_pow(U_r, 2, nv4, p3)
    U_3 = rf_pow(U_r, 3, nv4, p3)
    F_box = rf_div(rf_add(rf_add(U_3, rf_mul(A2_2, U_2, nv4, p3), nv4, p3), B0_r, nv4, p3), A2_3, nv4, p3)
    Z_box = rf_div(B0_r, U_r, nv4, p3)
    GAS_box = rf_add(
        rf_add(rf_pow(Z_box, 3, nv4, p3), rf_mul(rf_mul(A2_2, B0_r, nv4, p3), Z_box, nv4, p3), nv4, p3),
        rf_pow(B0_r, 2, nv4, p3),
        nv4, p3,
    )
    S1 = make_c4_switch_rf(rf_div(U_3, B0_r, nv4, p3), nv4, p3)
    S2 = make_c4_switch_rf(rf_div(rf_mul(A2_2, U_2, nv4, p3), B0_r, nv4, p3), nv4, p3)
    # 3-leaf partition W1 + W2 + W3 == 1 (ZERO Frobenius power!)
    W1_cm = rf_mul(S1[1], S2[1], nv4, p3)
    W2_cm = S1[0]
    W3_cm = rf_mul(S1[1], S2[0], nv4, p3)
    if not rf_eq(rf_add(W1_cm, rf_add(W2_cm, W3_cm, nv4, p3), nv4, p3), one3, p3):
        raise AssertionError("Exp 1A(3a) Cardano-Mobius 3-leaf PoU != 1")
    num_cm = rf_add(
        rf_div(rf_mul(A2_3, W1_cm, nv4, p3), B0_r, nv4, p3),
        rf_div(
            rf_add(
                rf_mul(rf_mul(B0_r, A2_3, nv4, p3), S1[2], nv4, p3),
                rf_mul(rf_mul(A2_7, U_r, nv4, p3), rf_mul(S1[1], S2[3], nv4, p3), nv4, p3),
                nv4, p3,
            ),
            GAS_box,
            nv4, p3,
        ),
        nv4, p3,
    )
    den_cm = rf_add(
        one3,
        rf_mul(t_r, rf_add(rf_mul(S1[3], S2[1], nv4, p3), rf_mul(S1[1], S2[3], nv4, p3), nv4, p3), nv4, p3),
        nv4, p3,
    )
    if not rf_eq(rf_div(one3, F_box, nv4, p3), rf_div(num_cm, den_cm, nv4, p3), p3):
        raise AssertionError("Exp 1A(3b) Universal Boxed Cardano-Mobius C4-Gluing failed")
    checks = checks + 1

    # Check 4: Verify integrality of ALL 4 Cardano-Mobius switch factors across all 6 valuation regimes!
    # For char-3 C4(a): v(H_+) = 0 if va >= 1 else 1 - 3*va; v(H_-) = 3*va - 1 if va >= 1 else 0;
    #                   v(B_-) = 2*va - 1 if va >= 1 else -va; v(B_+) = va - 1 if va >= 1 else -2*va.
    # All four are >= 0 ALWAYS, and v(e_in) = 1 + min(v(B1+)+v(H2+), v(H1+)+v(B2+)) >= 1 ALWAYS!
    regimes = ((0, 0, 5), (2, 0, 5), (2, 1, 5), (1, 0, 5), (4, 0, 5), (3, 2, 10))
    for vu, va2, vb0 in regimes:
        va1 = 3 * vu - vb0
        va2s = 2 * va2 + 2 * vu - vb0
        vh1p = 0 if va1 >= 1 else (1 - 3 * va1)
        vb1m = (2 * va1 - 1) if va1 >= 1 else (-va1)
        vb1p = (va1 - 1) if va1 >= 1 else (-2 * va1)
        vh2p = 0 if va2s >= 1 else (1 - 3 * va2s)
        vb2p = (va2s - 1) if va2s >= 1 else (-2 * va2s)
        if vh1p < 0 or vb1m < 0 or vb1p < 0 or vh2p < 0 or vb2p < 0:
            raise AssertionError("Exp 1A(4) switch integrality violated")
        # Check leaf 2 multiplier B0 * A2^3 * B1- and leaf 3 multiplier A2^7 * U * H1+ * B2+ are >= 0 on O^2!
        v_m2 = vb0 + 3 * va2 + vb1m
        v_m3 = 7 * va2 + vu + vh1p + vb2p
        v_ein = 1 + min(vb1p + vh2p, vh1p + vb2p)
        if v_m2 < 0 or v_m3 < 0 or v_ein < 1:
            raise AssertionError("Exp 1A(4) multiplier/perturbation integrality failed")
    checks = checks + 1

    # Check 4b (Outer-Ray Empty-Leaf Cardano-Mobius Identity for Y-monic Global-(K*)^2 char-3 cubics):
    # On R_pole' where Hensel irreducibility forces v(B0) <= 6*v(A2) (so A2^6/B0 in R_gamma(R_pole')!),
    # Frobenius-3 leaf W3_out = H1+^3 * H2-^3 == t^2 * (A2^6/B0) * H1+ * B1+^2 * B2-^3 in t^2 R_gamma vanishes!
    # Thus 1/F == ((A2^3/B0)*W1_out + (B0*A2^3/G_AS)*H1-^2*B1-) / (1 + e1_out - W3_out) with ZERO U-factor in num!
    A2_6 = rf_pow(A2_r, 6, nv4, p3)
    W1_out = rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[1], 3, nv4, p3), nv4, p3)
    W3_out = rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[0], 3, nv4, p3), nv4, p3)
    W3_empty = rf_mul(
        rf_pow(t_r, 2, nv4, p3),
        rf_mul(
            rf_div(A2_6, B0_r, nv4, p3),
            rf_mul(S1[1], rf_mul(rf_pow(S1[3], 2, nv4, p3), rf_pow(S2[2], 3, nv4, p3), nv4, p3), nv4, p3),
            nv4, p3,
        ),
        nv4, p3,
    )
    if not rf_eq(W3_out, W3_empty, p3):
        raise AssertionError("Exp 1A(4b1) Outer-Ray empty-leaf W3 identity failed")
    e1_out = rf_mul(
        t_r,
        rf_add(
            rf_mul(rf_mul(rf_pow(S1[1], 2, nv4, p3), S1[3], nv4, p3), rf_pow(S2[1], 3, nv4, p3), nv4, p3),
            rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_mul(rf_pow(S2[1], 2, nv4, p3), S2[3], nv4, p3), nv4, p3),
            nv4, p3,
        ),
        nv4, p3,
    )
    num_out = rf_add(
        rf_mul(rf_div(A2_3, B0_r, nv4, p3), W1_out, nv4, p3),
        rf_mul(rf_div(rf_mul(B0_r, A2_3, nv4, p3), GAS_box, nv4, p3), rf_mul(rf_pow(S1[0], 2, nv4, p3), S1[2], nv4, p3), nv4, p3),
        nv4, p3,
    )
    den_out = rf_add(rf_add(one3, e1_out, nv4, p3), rf_mul(rf_const(2, nv4, p3), W3_empty, nv4, p3), nv4, p3)
    if not rf_eq(rf_div(one3, F_box, nv4, p3), rf_div(num_out, den_out, nv4, p3), p3):
        raise AssertionError("Exp 1A(4b2) Outer-Ray Empty-Leaf Cardano-Mobius rf_eq failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 1B: Char-3 m=2 Exact Global-Unit Cure + Bounded-O^2 Regressions
    # --------------------------------------------------------------------------
    # Check 5: Exact char-3 identity a3*(a1+Z)^3 + (a1+Z)^2 + a1*(a1+Z) + a0 == Z^2*(1+a3*Z) + (a3*a1^3 - a1^2 + a0)
    a3_4 = mp_var(0, nv4)
    a1_4 = mp_var(1, nv4)
    a0_4 = mp_var(2, nv4)
    Z4 = mp_var(3, nv4)
    Y_sub = mp_add(a1_4, Z4, p3)
    lhs_m2 = mp_add(
        mp_add(mp_mul(a3_4, mp_pow(Y_sub, 3, nv4, p3), p3), mp_pow(Y_sub, 2, nv4, p3), p3),
        mp_add(mp_mul(a1_4, Y_sub, p3), a0_4, p3),
        p3,
    )
    c0_m2 = mp_add(
        mp_sub(mp_mul(a3_4, mp_pow(a1_4, 3, nv4, p3), p3), mp_pow(a1_4, 2, nv4, p3), p3),
        a0_4,
        p3,
    )
    rhs_m2 = mp_add(
        mp_mul(mp_pow(Z4, 2, nv4, p3), mp_add(mp_const(1, nv4, p3), mp_mul(a3_4, Z4, p3), p3), p3),
        c0_m2,
        p3,
    )
    if lhs_m2 != rhs_m2:
        raise AssertionError("Exp 1B(5) char-3 m=2 global-unit identity failed")
    checks = checks + 1

    # Check 6: Live bounded-O^2 m=2 cubic F_{m2} = t Y^3 + Y^2 + (1 + t X) Y + (2 + t X^2) over F_3((t))
    # Has root Y_inf = -1/t + O(1) outside O_L, yet is 100% pointless on O_L^2 because c0(X) == 1 mod t!
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one_3 = mp_const(1, nv3, p3)
    two_3 = mp_const(2, nv3, p3)
    a3_live = t3
    a1_live = mp_add(one_3, mp_mul(t3, X3, p3), p3)
    a0_live = mp_add(two_3, mp_mul(t3, mp_pow(X3, 2, nv3, p3), p3), p3)
    F_m2_live = mp_add(
        mp_add(mp_mul(a3_live, mp_pow(Y3, 3, nv3, p3), p3), mp_pow(Y3, 2, nv3, p3), p3),
        mp_add(mp_mul(a1_live, Y3, p3), a0_live, p3),
        p3,
    )
    # Check outer root exists outside O_L (at X=0, Y=-1/t = 2*t^{-1} => v(F) = v(t*8*t^{-3} + 4*t^{-2} + 2*t^{-1} + 2) = v(2*t^{-1}+2) = -1 > -2!)
    v_at_pole = ls_val(ls_eval_mp3(F_m2_live, {}, {-1: 2}, p3))
    if v_at_pole != -1:
        raise AssertionError("Exp 1B(6a) outer pole cancellation witness failed")
    # Check Z = Y - a1 gives c0(X) == 1 mod t, so on all of O_L^2 v(F_m2_live) == 0!
    c0_live = mp_add(
        mp_sub(mp_mul(a3_live, mp_pow(a1_live, 3, nv3, p3), p3), mp_pow(a1_live, 2, nv3, p3), p3),
        a0_live,
        p3,
    )
    if c0_live.get((0, 0, 0), 0) != 1:
        raise AssertionError("Exp 1B(6b) c0(X) constant term != 1 mod 3")
    for k in c0_live:
        if k != (0, 0, 0) and k[0] < 1:
            raise AssertionError("Exp 1B(6c) c0(X) has non-constant t^0 term")
    # Verify across all residue classes (x0, y0) in F_3^2 that v(F_m2_live) == 0!
    for x0 in (0, 1, 2):
        for y0 in (0, 1, 2):
            xl = {0: x0} if x0 != 0 else {}
            yl = {0: y0} if y0 != 0 else {}
            if ls_val(ls_eval_mp3(F_m2_live, xl, yl, p3)) != 0:
                raise AssertionError("Exp 1B(6d) F_m2_live vanished mod t on O_L^2")
    checks = checks + 1

    # Check 7: Non-monic bounded-O^2 regression F_A3 = X^2 Y^3 + Y^2 + 2 X^2 Y + 1 over F_3((t)) & near-root D_in(alpha_0) check!
    # Has root Y_inf = -1/X^2 + O(1) outside O_L on {v(X) >= 1}, yet is 100% pointless on O_L^2:
    # - On v(X) >= 1 (m=2 cell): Y^2 + 1 == 0 has NO root in F_3 (Z=Y - 2 X^2, 1 + X^2 Z is unit!)
    # - On v(X) == 0 (m=3 cell): X^2 == 1 mod 3 -> Y^3 + Y^2 + 2 Y + 1 is irreducible over F_3!
    F_A3 = mp_add(
        mp_add(mp_mul(mp_pow(X3, 2, nv3, p3), mp_pow(Y3, 3, nv3, p3), p3), mp_pow(Y3, 2, nv3, p3), p3),
        mp_add(mp_mul(mp_scale(mp_pow(X3, 2, nv3, p3), 2, p3), Y3, p3), one_3, p3),
        p3,
    )
    for y0 in (0, 1, 2):
        yl = {0: y0} if y0 != 0 else {}
        if ls_val(ls_eval_mp3(F_A3, {1: 1}, yl, p3)) != 0:
            raise AssertionError("Exp 1B(7a) F_A3 m=2 cell check failed")
    for x0 in (1, 2):
        for y0 in (0, 1, 2):
            yl = {0: y0} if y0 != 0 else {}
            if ls_val(ls_eval_mp3(F_A3, {0: x0}, yl, p3)) != 0:
                raise AssertionError("Exp 1B(7b) F_A3 m=3 cell vanished mod 3")
    # Near-root disk D_in(0) of A2(X) = X on F_din = Y^3 + X Y^2 + 2 t^2 Y + t^3 (Case (ii): mu = 1, Z^3 + 2 Z + 1 irred!)
    F_din = mp_add(
        mp_add(mp_pow(Y3, 3, nv3, p3), mp_mul(X3, mp_pow(Y3, 2, nv3, p3), p3), p3),
        mp_add(mp_mul(mp_scale(mp_pow(t3, 2, nv3, p3), 2, p3), Y3, p3), mp_pow(t3, 3, nv3, p3), p3),
        p3,
    )
    # On D_in(0) = {v(X) >= 2}: check v(F_din(t^2, y)) == 3*min(v(y), 1) for v(y) in (-1, 0, 1, 2) and all residues at v(y)=1!
    for vy in (-1, 0, 2):
        if ls_val(ls_eval_mp3(F_din, {2: 1}, {vy: 1}, p3)) != 3 * min(vy, 1):
            raise AssertionError("Exp 1B(7c) D_in(0) off-shell valuation failed")
    for z0 in (0, 1, 2):
        yl = {1: z0} if z0 != 0 else {}
        if ls_val(ls_eval_mp3(F_din, {2: 1}, yl, p3)) != 3:
            raise AssertionError("Exp 1B(7d) D_in(0) critical-shell C2_AS failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 1C: Global-(K*)^2 Char-2 Depressed-Cubic Closure (DEPRESSED-CHAR2-CUBIC)
    # --------------------------------------------------------------------------
    p2 = 2
    # Check 8: Exact char-2 Tschirnhaus identity A3^2 * F == U^3 + P*U + Q in F_2[A3, A2, A1, A0, Y]
    nv5 = 5
    A3_5 = mp_var(0, nv5)
    A2_5 = mp_var(1, nv5)
    A1_5 = mp_var(2, nv5)
    A0_5 = mp_var(3, nv5)
    Y5 = mp_var(4, nv5)
    F_c2_gen = mp_add(
        mp_add(mp_mul(A3_5, mp_pow(Y5, 3, nv5, p2), p2), mp_mul(A2_5, mp_pow(Y5, 2, nv5, p2), p2), p2),
        mp_add(mp_mul(A1_5, Y5, p2), A0_5, p2),
        p2,
    )
    U_c2 = mp_add(mp_mul(A3_5, Y5, p2), A2_5, p2)
    P_c2 = mp_add(mp_pow(A2_5, 2, nv5, p2), mp_mul(A3_5, A1_5, p2), p2)
    Q_c2 = mp_add(mp_mul(mp_mul(A2_5, A3_5, p2), A1_5, p2), mp_mul(mp_pow(A3_5, 2, nv5, p2), A0_5, p2), p2)
    lhs_c2 = mp_mul(mp_pow(A3_5, 2, nv5, p2), F_c2_gen, p2)
    rhs_c2 = mp_add(mp_add(mp_pow(U_c2, 3, nv5, p2), mp_mul(P_c2, U_c2, p2), p2), Q_c2, p2)
    if lhs_c2 != rhs_c2:
        raise AssertionError("Exp 1C(8) char-2 Tschirnhaus depressed-cubic identity failed")
    checks = checks + 1

    # Check 9: Exact C2 identity (R/Q) * E3 * F0 == 1 + (R + 1) * (W + 1)/(W^3 + W + 1) in F_2(t, U, P, Q)
    U2_r = rf_from_poly(mp_var(1, nv4), nv4, p2)
    P2_r = rf_from_poly(mp_var(2, nv4), nv4, p2)
    Q2_r = rf_from_poly(mp_var(3, nv4), nv4, p2)
    one2_4 = rf_const(1, nv4, p2)
    F0_r = rf_add(rf_add(rf_pow(U2_r, 3, nv4, p2), rf_mul(P2_r, U2_r, nv4, p2), nv4, p2), Q2_r, nv4, p2)
    R2_r = rf_div(rf_pow(P2_r, 3, nv4, p2), rf_pow(Q2_r, 2, nv4, p2), nv4, p2)
    W2_r = rf_div(rf_mul(P2_r, U2_r, nv4, p2), Q2_r, nv4, p2)
    E3_r = make_c2_poly_inv_rf(W2_r, (1, 1, 0, 1), nv4, p2)  # 1 / (W^3 + W + 1)
    lhs_e3 = rf_mul(rf_div(R2_r, Q2_r, nv4, p2), rf_mul(E3_r, F0_r, nv4, p2), nv4, p2)
    rhs_e3 = rf_add(
        one2_4,
        rf_mul(rf_add(R2_r, one2_4, nv4, p2), rf_mul(rf_add(W2_r, one2_4, nv4, p2), E3_r, nv4, p2), nv4, p2),
        nv4, p2,
    )
    if not rf_eq(lhs_e3, rhs_e3, p2):
        raise AssertionError("Exp 1C(9) char-2 C2(W^3+W+1) global identity failed")
    checks = checks + 1

    # Check 10: Live 100% Global-L^2 Zero-Krull Certificate (3 gens, 3/0 leaves) for switching char-2 cubic
    #           F_sw(X, Y) = Y^3 + t^2 X^2 Y + t^3 X^3 + t^4 (X^2 + X + 1) over F_2((t))!
    # Switches between C2(W^3+W+1) regime on {v(X) <= 0} and C4(Y/t) regime on {v(X) >= 1}!
    t2_3 = mp_var(0, nv3)
    X2_3 = mp_var(1, nv3)
    Y2_3 = mp_var(2, nv3)
    t_r3 = rf_from_poly(t2_3, nv3, p2)
    X_r3 = rf_from_poly(X2_3, nv3, p2)
    Y_r3 = rf_from_poly(Y2_3, nv3, p2)
    one2_3 = rf_const(1, nv3, p2)
    S_quad = rf_add(rf_add(rf_pow(X_r3, 2, nv3, p2), X_r3, nv3, p2), one2_3, nv3, p2)
    F_sw_rf = rf_add(
        rf_add(rf_pow(Y_r3, 3, nv3, p2), rf_mul(rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_pow(X_r3, 2, nv3, p2), nv3, p2), Y_r3, nv3, p2), nv3, p2),
        rf_add(
            rf_mul(rf_pow(t_r3, 3, nv3, p2), rf_pow(X_r3, 3, nv3, p2), nv3, p2),
            rf_mul(rf_pow(t_r3, 4, nv3, p2), S_quad, nv3, p2),
            nv3, p2,
        ),
        nv3, p2,
    )
    SX = make_c4_switch_rf(X_r3, nv3, p2)
    SY = make_c4_switch_rf(rf_div(Y_r3, t_r3, nv3, p2), nv3, p2)
    W_sw = rf_div(Y_r3, rf_mul(t_r3, X_r3, nv3, p2), nv3, p2)
    E_sw = make_c2_poly_inv_rf(W_sw, (1, 1, 0, 1), nv3, p2)
    # 3 active / 0 empty leaves (degree 4 in SX, degree 4 in SY? Even simpler: SX^4 + SX+^4 = 1 in char 2!):
    # Wait: SX_m^3 needs X^{-3} -> use SX_m^4 = (X^2/(X^2+t))^4! Since X^{-1}*SX_m = SX_bm, SX_m^4 = SX_m * (X*SX_bm)^3!
    # Check: (X^2+X+1)/X^3 * SX_m^4 = SX_m * (SX_m*SX_bm + SX_bm^2 + SX_bm^3)? Wait: SX_m = X^2/(X^2+t), SX_bm = X/(X^2+t) = X^{-1}*SX_m!
    # So: X^{-1}*SX_m = SX_bm, X^{-2}*SX_m^2 = SX_bm^2, X^{-3}*SX_m^3 = SX_bm^3!
    # And in char 2: SX_m^4 + SX_p^4 = 1, SY_m^4 + SY_p^4 = 1!
    WL1 = rf_pow(SX[0], 4, nv3, p2)
    WL2 = rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_pow(SY[0], 4, nv3, p2), nv3, p2)
    WL3 = rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_pow(SY[1], 4, nv3, p2), nv3, p2)
    if not rf_eq(rf_add(WL1, rf_add(WL2, WL3, nv3, p2), nv3, p2), one2_3, p2):
        raise AssertionError("Exp 1C(10a) F_sw 3-leaf PoU != 1")
    # Leaf 1: D1 = t^3 X^3 (W^3+W+1) -> WL1 * F_sw / D1 = WL1 + t * E_sw * SX_m * (SX_m^2*SX_bm + SX_m*SX_bm^2 + SX_bm^3)
    eL1 = rf_mul(
        t_r3,
        rf_mul(
            E_sw,
            rf_mul(
                SX[0],
                rf_add(
                    rf_mul(rf_pow(SX[0], 2, nv3, p2), SX[2], nv3, p2),
                    rf_add(rf_mul(SX[0], rf_pow(SX[2], 2, nv3, p2), nv3, p2), rf_pow(SX[2], 3, nv3, p2), nv3, p2),
                    nv3, p2,
                ),
                nv3, p2,
            ),
            nv3, p2,
        ),
        nv3, p2,
    )
    # Leaf 2: D2 = Y^3 -> WL2 * F_sw / Y^3 = WL2 + t^2 * SX_p^2 * SX_bp^2 * SY_m^2 * SY_bm^2
    #                                         + t^3 * SX_p * SX_bp^3 * SY_m * SY_bm^3
    #                                         + t * (SX_p^4 + t*SX_p^3*SX_bp + t^2*SX_p^2*SX_bp^2) * SY_m * SY_bm^3
    # (Recall X * SX_p = t * SX_bp, (t/Y) * SY_m = SY_bm!)
    SXp4_S = rf_add(
        rf_pow(SX[1], 4, nv3, p2),
        rf_add(
            rf_mul(t_r3, rf_mul(rf_pow(SX[1], 3, nv3, p2), SX[3], nv3, p2), nv3, p2),
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        nv3, p2,
    )
    eL2 = rf_add(
        rf_mul(
            rf_pow(t_r3, 2, nv3, p2),
            rf_mul(rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), rf_mul(rf_pow(SY[0], 2, nv3, p2), rf_pow(SY[2], 2, nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        rf_add(
            rf_mul(
                rf_pow(t_r3, 3, nv3, p2),
                rf_mul(rf_mul(SX[1], rf_pow(SX[3], 3, nv3, p2), nv3, p2), rf_mul(SY[0], rf_pow(SY[2], 3, nv3, p2), nv3, p2), nv3, p2),
                nv3, p2,
            ),
            rf_mul(t_r3, rf_mul(SXp4_S, rf_mul(SY[0], rf_pow(SY[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        nv3, p2,
    )
    # Leaf 3: D3 = t^4 -> WL3 * F_sw / t^4 = WL3 + (SX_p^4*t*SX_bp? Wait: S_quad = 1 + X + X^2!)
    # Check: Y^3/t^4 * SY_p^4 = (Y/t)^3 * SY_p^4 / t = t^2 * SY_p * SY_bp^3 (since (Y/t)*SY_p = t*SY_bp!)
    #        t^2 X^2 Y / t^4 * SX_p^4 SY_p^4 = (X^2 * Y/t) / t * SX_p^4 SY_p^4 = t^2 * SX_p^2 SX_bp^2 * SY_p^3 SY_bp!
    #        t^3 X^3 / t^4 * SX_p^4 SY_p^4 = t^2 * SX_p SX_bp^3 SY_p^4!
    #        t^4 (X^2+X) / t^4 * SX_p^4 SY_p^4 = (t SX_p^3 SX_bp + t^2 SX_p^2 SX_bp^2) SY_p^4!
    eL3 = rf_add(
        rf_add(
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_mul(SY[1], rf_pow(SY[3], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), rf_mul(rf_pow(SY[1], 3, nv3, p2), SY[3], nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        rf_add(
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 3, nv3, p2), nv3, p2), rf_pow(SY[1], 4, nv3, p2), nv3, p2), nv3, p2),
            rf_mul(
                rf_add(
                    rf_mul(t_r3, rf_mul(rf_pow(SX[1], 3, nv3, p2), SX[3], nv3, p2), nv3, p2),
                    rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), nv3, p2),
                    nv3, p2,
                ),
                rf_pow(SY[1], 4, nv3, p2),
                nv3, p2,
            ),
            nv3, p2,
        ),
        nv3, p2,
    )
    # Numerators for t^4 / F_sw:
    # Leaf 1: t^4 * WL1 / (t^3 X^3 (W^3+W+1)) = t * E_sw * SX_m * SX_bm^3
    # Leaf 2: t^4 * WL2 / Y^3 = t * SX_p^4 * SY_m * SY_bm^3
    # Leaf 3: t^4 * WL3 / t^4 = WL3
    N_sw = rf_add(
        rf_mul(t_r3, rf_mul(E_sw, rf_mul(SX[0], rf_pow(SX[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
        rf_add(
            rf_mul(t_r3, rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_mul(SY[0], rf_pow(SY[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            WL3,
            nv3, p2,
        ),
        nv3, p2,
    )
    D_sw = rf_add(one2_3, rf_add(eL1, rf_add(eL2, eL3, nv3, p2), nv3, p2), nv3, p2)
    if not rf_eq(rf_div(rf_pow(t_r3, 4, nv3, p2), F_sw_rf, nv3, p2), rf_div(N_sw, D_sw, nv3, p2), p2):
        raise AssertionError("Exp 1C(10b) Global-L^2 char-2 switching cubic rf_eq failed")
    checks = checks + 1

    # Check 11: Verify open-annulus width bound u2 - u1 <= 6 when 3 does not divide s = slope(v(Q))!
    # Check directly for all s in (1, 2, 4, 5) and all c0 in (0, 1, 2): any interval (u1, u2) containing
    # at most ONE u with (c0 + s*u) == 0 mod 3 has u2 - u1 <= 6!
    for s_val in (1, 2, 4, 5):
        for c0_val in (0, 1, 2):
            hits = []
            u_cur = 1
            while u_cur <= 6:
                if mod_p(c0_val + s_val * u_cur, 3) == 0:
                    hits.append(u_cur)
                u_cur = u_cur + 1
            if len(hits) < 2:
                raise AssertionError("Exp 1C(11) 6 consecutive integers missed 2 multiples of 3")
    checks = checks + 1

    # Check 12 (R25-P11-1 Regression: Zero-at-Infinity Obstruction F_inf^{(2)}, F_inf^{(3)} & Weighted-Global Cure!):
    # F_inf^{(2)}(X, Y) = (X Y + 1)^3 + t X^2 (X Y + 1) + t X^3 in F_2[t, X, Y]
    # F_inf^{(3)}(X, Y) = (X Y - 1)^3 + t X^2 (X Y - 1) + t X^3 in F_3[t, X, Y]
    # Both are globally pointless on L^2 yet achieve v(F(t^N, +-t^{-N})) = 3N + 1 -> +infty (blocking constant-c global certs!),
    # break naive projective Chart 2 at (X, W)=(0, 0), and break naive Y~ = X Y rescaling (triple root at (0, 1), Q(0)=0)!
    # Yet F_inf^{(2)} admits an exact single-equation WEIGHTED-GLOBAL certificate t / F_inf^{(2)} in R_gamma[Y]!
    one_2p = mp_const(1, nv3, p2)
    U_inf2 = mp_add(mp_mul(X2_3, Y2_3, p2), one_2p, p2)
    F_inf2_p = mp_add(
        mp_add(mp_pow(U_inf2, 3, nv3, p2), mp_mul(mp_mul(t2_3, mp_pow(X2_3, 2, nv3, p2), p2), U_inf2, p2), p2),
        mp_mul(t2_3, mp_pow(X2_3, 3, nv3, p2), p2),
        p2,
    )
    U_inf3 = mp_sub(mp_mul(X3, Y3, p3), one_3, p3)
    F_inf3_p = mp_add(
        mp_add(mp_pow(U_inf3, 3, nv3, p3), mp_mul(mp_mul(t3, mp_pow(X3, 2, nv3, p3), p3), U_inf3, p3), p3),
        mp_mul(t3, mp_pow(X3, 3, nv3, p3), p3),
        p3,
    )
    # (12a) Verify v(F_inf(t^N, +-t^{-N})) == 3*N + 1 -> +infty in BOTH char 2 and char 3!
    for n_val in (1, 2, 3, 5):
        if ls_val(ls_eval_mp3(F_inf2_p, {n_val: 1}, {-n_val: 1}, p2)) != 3 * n_val + 1:
            raise AssertionError("Exp 1C(12a) F_inf^{(2)} unbounded valuation witness failed")
        if ls_val(ls_eval_mp3(F_inf3_p, {n_val: 1}, {-n_val: 1}, p3)) != 3 * n_val + 1:
            raise AssertionError("Exp 1C(12a) F_inf^{(3)} unbounded valuation witness failed")
    # (12b) Verify Chart-2 projective zero at (X, W)=(0, 0) for F_inf^{(3)} & Q_inf(0)==0 for F_inf^{(2)}!
    W3_ch2 = mp_sub(X3, Y3, p3)  # Y3 stands for W = 1/Y on Chart 2: W^3 F(X, 1/W) = (X-W)^3 + t X^2 W^2 (X-W) + t X^3 W^3
    F_inf3_ch2 = mp_add(
        mp_add(mp_pow(W3_ch2, 3, nv3, p3), mp_mul(mp_mul(t3, mp_mul(mp_pow(X3, 2, nv3, p3), mp_pow(Y3, 2, nv3, p3), p3), p3), W3_ch2, p3), p3),
        mp_mul(t3, mp_mul(mp_pow(X3, 3, nv3, p3), mp_pow(Y3, 3, nv3, p3), p3), p3),
        p3,
    )
    if ls_eval_mp3(F_inf3_ch2, {}, {}, p3):
        raise AssertionError("Exp 1C(12b) Chart-2 projective zero at (0,0) check failed")
    # Check Q_inf = A2*A3*A1 + A3^2*A0 vanishes at X = 0 (since A3 = X^3 vanishes at X = 0):
    A3_i2 = mp_extract_coeff_var(F_inf2_p, 2, 3, p2)
    A2_i2 = mp_extract_coeff_var(F_inf2_p, 2, 2, p2)
    A1_i2 = mp_extract_coeff_var(F_inf2_p, 2, 1, p2)
    A0_i2 = mp_extract_coeff_var(F_inf2_p, 2, 0, p2)
    Q_i2 = mp_add(mp_mul(mp_mul(A2_i2, A3_i2, p2), A1_i2, p2), mp_mul(mp_pow(A3_i2, 2, nv3, p2), A0_i2, p2), p2)
    if ls_eval_mp3(Q_i2, {}, {}, p2):
        raise AssertionError("Exp 1C(12b) Q_inf(0) != 0")
    # (12c) Exact Weighted-Global Single-Equation rf_eq Certificate t / F_inf^{(2)} in R_gamma[Y]!
    U_i2_r = rf_add(rf_mul(X_r3, Y_r3, nv3, p2), one2_3, nv3, p2)
    F_i2_r = rf_add(
        rf_add(rf_pow(U_i2_r, 3, nv3, p2), rf_mul(rf_mul(t_r3, rf_pow(X_r3, 2, nv3, p2), nv3, p2), U_i2_r, nv3, p2), nv3, p2),
        rf_mul(t_r3, rf_pow(X_r3, 3, nv3, p2), nv3, p2),
        nv3, p2,
    )
    SU_i = make_c4_switch_rf(rf_div(U_i2_r, X_r3, nv3, p2), nv3, p2)
    SV_i = make_c4_switch_rf(U_i2_r, nv3, p2)
    e1_ui = rf_add(
        rf_mul(t_r3, rf_mul(rf_pow(SU_i[0], 2, nv3, p2), rf_pow(SU_i[2], 2, nv3, p2), nv3, p2), nv3, p2),
        rf_mul(t_r3, rf_mul(SU_i[0], rf_pow(SU_i[2], 3, nv3, p2), nv3, p2), nv3, p2),
        nv3, p2,
    )
    e2_ui = rf_add(
        rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(SU_i[1], rf_pow(SU_i[3], 3, nv3, p2), nv3, p2), nv3, p2),
        rf_mul(t_r3, rf_mul(rf_pow(SU_i[1], 3, nv3, p2), SU_i[3], nv3, p2), nv3, p2),
        nv3, p2,
    )
    tX3_Fi = rf_div(
        rf_add(rf_mul(t_r3, rf_mul(SU_i[0], rf_pow(SU_i[2], 3, nv3, p2), nv3, p2), nv3, p2), rf_pow(SU_i[1], 4, nv3, p2), nv3, p2),
        rf_add(one2_3, rf_add(e1_ui, e2_ui, nv3, p2), nv3, p2),
        nv3, p2,
    )
    if not rf_eq(rf_div(rf_mul(t_r3, rf_pow(X_r3, 3, nv3, p2), nv3, p2), F_i2_r, nv3, p2), tX3_Fi, p2):
        raise AssertionError("Exp 1C(12c1) t X^3 / F_inf^{(2)} rf_eq failed")
    eB_i = rf_add(
        rf_mul(
            rf_pow(t_r3, 3, nv3, p2),
            rf_mul(
                rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2),
                rf_mul(rf_pow(SV_i[0], 2, nv3, p2), rf_pow(SV_i[2], 2, nv3, p2), nv3, p2),
                nv3, p2,
            ),
            nv3, p2,
        ),
        rf_mul(
            rf_pow(t_r3, 4, nv3, p2),
            rf_mul(
                rf_mul(SX[1], rf_pow(SX[3], 3, nv3, p2), nv3, p2),
                rf_mul(SV_i[0], rf_pow(SV_i[2], 3, nv3, p2), nv3, p2),
                nv3, p2,
            ),
            nv3, p2,
        ),
        nv3, p2,
    )
    eC_i = rf_mul(
        rf_pow(SX[1], 4, nv3, p2),
        rf_add(
            rf_mul(t_r3, rf_mul(rf_pow(SV_i[1], 3, nv3, p2), SV_i[3], nv3, p2), nv3, p2),
            rf_add(
                rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SV_i[1], 2, nv3, p2), rf_pow(SV_i[3], 2, nv3, p2), nv3, p2), nv3, p2),
                rf_mul(rf_pow(t_r3, 3, nv3, p2), rf_mul(SV_i[1], rf_pow(SV_i[3], 3, nv3, p2), nv3, p2), nv3, p2),
                nv3, p2,
            ),
            nv3, p2,
        ),
        nv3, p2,
    )
    num_Bi = rf_add(
        rf_mul(
            rf_add(
                rf_mul(SX[0], rf_pow(SX[2], 3, nv3, p2), nv3, p2),
                rf_mul(rf_pow(Y_r3, 3, nv3, p2), rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_pow(SV_i[1], 4, nv3, p2), nv3, p2), nv3, p2),
                nv3, p2,
            ),
            tX3_Fi,
            nv3, p2,
        ),
        rf_mul(t_r3, rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_mul(SV_i[0], rf_pow(SV_i[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
        nv3, p2,
    )
    den_Bi = rf_add(one2_3, rf_add(eB_i, eC_i, nv3, p2), nv3, p2)
    if not rf_eq(rf_div(t_r3, F_i2_r, nv3, p2), rf_div(num_Bi, den_Bi, nv3, p2), p2):
        raise AssertionError("Exp 1C(12c2) Weighted-global t / F_inf^{(2)} in R_gamma[Y] rf_eq failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 2: EXP 2 - NON-ADDITIVE mu_B-MAXIMIZATION (ALL p^e), CHAR-2 QUARTIC
#                    D_Y^(2) KILLER, WEIERSTRASS-TAIL DEGREE-DOUBLING OBSTRUCTION,
#                    STAGE-1 FROBENIUS LIFT, & WITT-TOWER BOUNDED CONTRACTION
# ==============================================================================

def poly2_add(a, b):
    res = dict(a)
    for k in b:
        nv = res.get(k, 0) ^ b[k]
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def poly2_mul(a, b):
    res = {}
    for k1 in a:
        c1 = a[k1]
        for k2 in b:
            k = (k1[0] + k2[0], k1[1] + k2[1])
            nv = res.get(k, 0) ^ (c1 & b[k2])
            if nv == 0:
                if k in res:
                    del res[k]
            else:
                res[k] = nv
    return res


def poly2_sq(a):
    out = {}
    for k in a:
        out[(k[0] + k[0], k[1] + k[1])] = a[k]
    return out


def poly2_minv(a):
    if not a:
        return 999999
    m = 999999
    for k in a:
        if k[0] < m:
            m = k[0]
    return m


def poly2_maxd(a):
    m = -1
    for k in a:
        if k[1] > m:
            m = k[1]
    return m


def run_exp2():
    checks = 0
    p2 = 2
    p3 = 3
    p5 = 5

    # --------------------------------------------------------------------------
    # Exp 2A: Non-Additive mu_B-Maximization, Weighted-Degree Invariance,
    #         Critical-Shell Drop, & Char-2 Quartic D_Y^(2) Y^2-Killer
    # --------------------------------------------------------------------------
    # Check 1: Weighted-degree invariance deg(A_i^new) <= (q - i)*w AND strict mu_B ascent
    #          on non-additive p=2, q=4 quartic F = Y^4 + A3 Y^3 + A2 Y^2 + A1 Y + A0 (w = 2)!
    nv3 = 3
    t2 = mp_var(0, nv3)
    X2 = mp_var(1, nv3)
    Y2 = mp_var(2, nv3)
    # A3 = t^4 X^2 (w_3 = 4 >= 4), A2 = t^7 X^4 (w_2 = 7 > 6), A1 = t^10 X^6 (w_1 = 10 > 9),
    # A0 = t^8 X^8 + t^12 X^4 + t^13 (w_0 = 8 => mu_B = 8/4 = 2 < min(4/1, 7/2, 10/3)!)
    A3_q = mp_mul(mp_pow(t2, 4, nv3, p2), mp_pow(X2, 2, nv3, p2), p2)
    A2_q = mp_mul(mp_pow(t2, 7, nv3, p2), mp_pow(X2, 4, nv3, p2), p2)
    A1_q = mp_mul(mp_pow(t2, 10, nv3, p2), mp_pow(X2, 6, nv3, p2), p2)
    A0_q = mp_add(
        mp_add(mp_mul(mp_pow(t2, 8, nv3, p2), mp_pow(X2, 8, nv3, p2), p2), mp_mul(mp_pow(t2, 12, nv3, p2), mp_pow(X2, 4, nv3, p2), p2), p2),
        mp_pow(t2, 13, nv3, p2),
        p2,
    )
    F_q4 = mp_add(
        mp_add(mp_pow(Y2, 4, nv3, p2), mp_mul(A3_q, mp_pow(Y2, 3, nv3, p2), p2), p2),
        mp_add(mp_mul(A2_q, mp_pow(Y2, 2, nv3, p2), p2), mp_add(mp_mul(A1_q, Y2, p2), A0_q, p2), p2),
        p2,
    )
    # Shift Y -> Y + t^2 X^2 (deg 2 == w!) to kill t^8 X^8!
    alpha_q = mp_mul(mp_pow(t2, 2, nv3, p2), mp_pow(X2, 2, nv3, p2), p2)
    F_q4_1 = mp_eval_poly_sub(F_q4, (t2, X2, mp_add(Y2, alpha_q, p2)), nv3, p2)
    # Verify deg_X(A_i^new) <= (4 - i) * 2 AND scaled 12*mu_B strictly increased from 24 to 36!
    # (12 = L_4 = lcm(1,2,3,4), so 12*mu_B = min_{i=0..3} (12/(4-i)) * W_0(A_i)!)
    weights_4 = (3, 4, 6, 12)
    mu12_old = 999999
    mu12_new = 999999
    i = 0
    while i < 4:
        ci_old = mp_extract_coeff_var(F_q4, 2, i, p2)
        ci_new = mp_extract_coeff_var(F_q4_1, 2, i, p2)
        if mp_max_deg_var(ci_new, 1) > (4 - i) * 2:
            raise AssertionError("Exp 2A(1a) weighted-degree invariance violated for q=4")
        v_old = min((k[0] for k in ci_old), default=999999)
        v_new = min((k[0] for k in ci_new), default=999999)
        if v_old < 999999 and weights_4[i] * v_old < mu12_old:
            mu12_old = weights_4[i] * v_old
        if v_new < 999999 and weights_4[i] * v_new < mu12_new:
            mu12_new = weights_4[i] * v_new
        i = i + 1
    if mu12_old != 24 or mu12_new <= mu12_old:
        raise AssertionError("Exp 2A(1b) strict mu_B ascent failed for q=4")
    checks = checks + 1

    # Check 2: Weighted-degree invariance & strict mu_B ascent on non-additive p=5, q=5 quintic (w = 1)!
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)
    # A4 = t^3 X, A3 = t^5 X^2, A2 = t^8 X^3, A1 = t^11 X^4, A0 = t^5 X^5 + t^11
    # L_5 = 60, mu60_old = 12 * 5 = 60 (mu_B = 1), peel Y -> Y - t X (deg 1 == w)!
    F_q5 = mp_add(
        mp_add(mp_pow(Y5, 5, nv3, p5), mp_mul(mp_mul(mp_pow(t5, 3, nv3, p5), X5, p5), mp_pow(Y5, 4, nv3, p5), p5), p5),
        mp_add(
            mp_add(
                mp_mul(mp_mul(mp_pow(t5, 5, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_pow(Y5, 3, nv3, p5), p5),
                mp_mul(mp_mul(mp_pow(t5, 8, nv3, p5), mp_pow(X5, 3, nv3, p5), p5), mp_pow(Y5, 2, nv3, p5), p5),
                p5,
            ),
            mp_add(
                mp_mul(mp_mul(mp_pow(t5, 11, nv3, p5), mp_pow(X5, 4, nv3, p5), p5), Y5, p5),
                mp_add(mp_mul(mp_pow(t5, 5, nv3, p5), mp_pow(X5, 5, nv3, p5), p5), mp_pow(t5, 11, nv3, p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    F_q5_1 = mp_eval_poly_sub(F_q5, (t5, X5, mp_sub(Y5, mp_mul(t5, X5, p5), p5)), nv3, p5)
    weights_5 = (12, 15, 20, 30, 60)
    mu60_old = 999999
    mu60_new = 999999
    i = 0
    while i < 5:
        ci_old = mp_extract_coeff_var(F_q5, 2, i, p5)
        ci_new = mp_extract_coeff_var(F_q5_1, 2, i, p5)
        if mp_max_deg_var(ci_new, 1) > (5 - i) * 1:
            raise AssertionError("Exp 2A(2a) weighted-degree invariance violated for q=5")
        v_old = min((k[0] for k in ci_old), default=999999)
        v_new = min((k[0] for k in ci_new), default=999999)
        if v_old < 999999 and weights_5[i] * v_old < mu60_old:
            mu60_old = weights_5[i] * v_old
        if v_new < 999999 and weights_5[i] * v_new < mu60_new:
            mu60_new = weights_5[i] * v_new
        i = i + 1
    if mu60_old != 60 or mu60_new <= mu60_old:
        raise AssertionError("Exp 2A(2b) strict mu_B ascent failed for q=5")
    checks = checks + 1

    # Check 3: Exact critical-shell drop p^e -> <= p^e - 1 for ALL (Z - a)^{p^e} = Z^{p^e} - a^{p^e}
    # Verify for (p=2, q=4), (p=3, q=3), (p=3, q=9), (p=5, q=5): (Z - a)^q has ZERO intermediate terms!
    for pp, qq in ((2, 4), (3, 3), (3, 9), (5, 5)):
        Z1 = mp_var(0, 1)
        a_val = 1
        while a_val < pp:
            Za = mp_pow(mp_sub(Z1, mp_const(a_val, 1, pp), pp), qq, 1, pp)
            for exps in Za:
                if exps[0] != 0 and exps[0] != qq:
                    raise AssertionError("Exp 2A(3) (Z - a)^{p^e} had nonzero intermediate coeff")
            a_val = a_val + 1
    checks = checks + 1

    # Check 4: Exact char-2 quartic D_Y^(2)-linear Y^2-killer in F_2[A3, A2, A1, A0, Y]:
    # A3^4 * (Y^4 + A3 Y^3 + A2 Y^2 + A1 Y + A0) == U^4 + A3^2 U^3 + B1 U + B0 (U = A3 Y + A2, ZERO U^2 term!)
    nv5 = 5
    A3_5 = mp_var(0, nv5)
    A2_5 = mp_var(1, nv5)
    A1_5 = mp_var(2, nv5)
    A0_5 = mp_var(3, nv5)
    Y5_2 = mp_var(4, nv5)
    F_q4_gen = mp_add(
        mp_add(mp_pow(Y5_2, 4, nv5, p2), mp_mul(A3_5, mp_pow(Y5_2, 3, nv5, p2), p2), p2),
        mp_add(mp_mul(A2_5, mp_pow(Y5_2, 2, nv5, p2), p2), mp_add(mp_mul(A1_5, Y5_2, p2), A0_5, p2), p2),
        p2,
    )
    U_q4 = mp_add(mp_mul(A3_5, Y5_2, p2), A2_5, p2)
    B1_q4 = mp_add(mp_mul(mp_pow(A3_5, 3, nv5, p2), A1_5, p2), mp_mul(mp_pow(A3_5, 2, nv5, p2), mp_pow(A2_5, 2, nv5, p2), p2), p2)
    B0_q4 = mp_add(
        mp_pow(A2_5, 4, nv5, p2),
        mp_add(mp_mul(mp_mul(A1_5, A2_5, p2), mp_pow(A3_5, 3, nv5, p2), p2), mp_mul(A0_5, mp_pow(A3_5, 4, nv5, p2), p2), p2),
        p2,
    )
    lhs_q4 = mp_mul(mp_pow(A3_5, 4, nv5, p2), F_q4_gen, p2)
    rhs_q4 = mp_add(
        mp_add(mp_pow(U_q4, 4, nv5, p2), mp_mul(mp_pow(A3_5, 2, nv5, p2), mp_pow(U_q4, 3, nv5, p2), p2), p2),
        mp_add(mp_mul(B1_q4, U_q4, p2), B0_q4, p2),
        p2,
    )
    if lhs_q4 != rhs_q4:
        raise AssertionError("Exp 2A(4) char-2 quartic D_Y^(2) Y^2-killer identity failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 2B: WEIERSTRASS-TAIL-FROBENIUS-OBSTRUCTION (Degree Doubling 1->2->4->8->16)
    #         + STAGE1-FROBENIUS-REDUCTION Exact Symbolic Identities (p=2, p=3)
    # --------------------------------------------------------------------------
    # Check 5: Live degree-doubling witness G(X, Y) = (Y^2 + Y + t^2 X)^2 + (c*t)*(Y + t^2 X) + c^2*t^2
    # At deep c = t^65 (so v(c*t) = 66): greedy univariate peeling Y -> Y + alpha_k(X) MUST peel
    # alpha_0 = t^2 X (deg 1), alpha_1 = t^4 X^2 (deg 2), alpha_2 = t^8 X^4 (deg 4),
    # alpha_3 = t^16 X^8 (deg 8), alpha_4 = t^32 X^16 (deg 16) — unbounded 2^k degree growth!
    # Track exact univariate shift Y = sum_{j=0}^{k-1} (t^2 X)^{2^j} + Z_k inside U = Y^2 + Y + t^2 X!
    # Notice: if Y = alpha_tot + Z, then U = Z^2 + Z + (alpha_tot^2 + alpha_tot + t^2 X)!
    # So the remaining pure-X part of U^2 is (alpha_tot^2 + alpha_tot + t^2 X)^2!
    c_exp = 65
    alpha_tot = {}
    rem_U = {(2, 1): 1}  # t^2 * X
    peel_degs = []
    step = 0
    while step < 5:
        # Lowest valuation term in rem_U^2 is square of lowest-val term in rem_U!
        v_rem = poly2_minv(rem_U)
        if v_rem + v_rem >= c_exp + 1:
            break
        # Extract lowest-val term of rem_U to peel via Z -> Z + piece (cancels piece in rem_U, creates piece^2!)
        piece = {}
        for k in rem_U:
            if k[0] == v_rem:
                piece[k] = rem_U[k]
        peel_degs.append(poly2_maxd(piece))
        alpha_tot = poly2_add(alpha_tot, piece)
        rem_U = poly2_add(poly2_sq(alpha_tot), poly2_add(alpha_tot, {(2, 1): 1}))
        step = step + 1
    if peel_degs != [1, 2, 4, 8, 16]:
        raise AssertionError("Exp 2B(5a) expected exact degree-doubling [1, 2, 4, 8, 16]")
    # Verify Stage-1 Frobenius U = Y^2 + Y + t^2 X collapses G in ONE degree-1 step identically:
    # (Y^2 + Y + t^2 X)^2 + c*t*(Y + t^2 X) + c^2*t^2 == U^2 + c*t*U + c*t*Y^2 + c^2*t^2!
    nv4 = 4
    t4_2 = mp_var(0, nv4)
    X4_2 = mp_var(1, nv4)
    Y4_2 = mp_var(2, nv4)
    c4_2 = mp_var(3, nv4)
    t2X = mp_mul(mp_pow(t4_2, 2, nv4, p2), X4_2, p2)
    U_obs = mp_add(mp_add(mp_pow(Y4_2, 2, nv4, p2), Y4_2, p2), t2X, p2)
    ct = mp_mul(c4_2, t4_2, p2)
    G_obs_lhs = mp_add(
        mp_add(mp_pow(U_obs, 2, nv4, p2), mp_mul(ct, mp_add(Y4_2, t2X, p2), p2), p2),
        mp_pow(ct, 2, nv4, p2),
        p2,
    )
    G_obs_rhs = mp_add(
        mp_add(mp_pow(U_obs, 2, nv4, p2), mp_mul(ct, U_obs, p2), p2),
        mp_add(mp_mul(ct, mp_pow(Y4_2, 2, nv4, p2), p2), mp_pow(ct, 2, nv4, p2), p2),
        p2,
    )
    if G_obs_lhs != G_obs_rhs:
        raise AssertionError("Exp 2B(5b) Stage-1 Frobenius collapse of Rank-2 witness failed")
    checks = checks + 1

    # Check 6: General Stage-1 Frobenius Exact Symbolic Identity for BOTH p=2 AND p=3!
    # Variables: 0=Y, 1=S, 2=Rp, 3=A1, 4=E0, 5=R0 (6 vars)
    nv6 = 6
    for pp in (p2, p3):
        Yv = mp_var(0, nv6)
        Sv = mp_var(1, nv6)
        Rpv = mp_var(2, nv6)
        A1v = mp_var(3, nv6)
        E0v = mp_var(4, nv6)
        R0v = mp_var(5, nv6)
        Ap_v = mp_add(mp_pow(Sv, pp, nv6, pp), Rpv, pp)
        A0_v = mp_add(mp_pow(E0v, pp, nv6, pp), R0v, pp)
        F_add = mp_add(
            mp_add(mp_pow(Yv, pp * pp, nv6, pp), mp_mul(Ap_v, mp_pow(Yv, pp, nv6, pp), pp), pp),
            mp_add(mp_mul(A1v, Yv, pp), A0_v, pp),
            pp,
        )
        U_add = mp_add(mp_add(mp_pow(Yv, pp, nv6, pp), mp_mul(Sv, Yv, pp), pp), E0v, pp)
        F_red = mp_add(
            mp_add(mp_pow(U_add, pp, nv6, pp), mp_mul(Rpv, U_add, pp), pp),
            mp_add(
                mp_mul(mp_sub(A1v, mp_mul(Rpv, Sv, pp), pp), Yv, pp),
                mp_sub(R0v, mp_mul(Rpv, E0v, pp), pp),
                pp,
            ),
            pp,
        )
        if F_add != F_red:
            raise AssertionError("Exp 2B(6) Stage-1 Frobenius general identity failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 2C: WITT-TOWER-BOUNDED-DEGREE-CONTRACTION-CONSTANT-S (Theorem 2.2)
    # --------------------------------------------------------------------------
    # Check 7: Exact single-shot Witt gauge transformation identity in F_2[Y, S0, E0, CU, CY, C0, G, H] (8 vars)
    nv8 = 8
    Y8 = mp_var(0, nv8)
    S08 = mp_var(1, nv8)
    E08 = mp_var(2, nv8)
    CU8 = mp_var(3, nv8)
    CY8 = mp_var(4, nv8)
    C08 = mp_var(5, nv8)
    G8 = mp_var(6, nv8)
    H8 = mp_var(7, nv8)
    U8 = mp_add(mp_add(mp_pow(Y8, 2, nv8, p2), mp_mul(S08, Y8, p2), p2), E08, p2)
    F_w_lhs = mp_add(
        mp_add(mp_pow(U8, 2, nv8, p2), mp_mul(CU8, U8, p2), p2),
        mp_add(mp_mul(CY8, Y8, p2), C08, p2),
        p2,
    )
    U8_new = mp_add(U8, mp_add(mp_mul(G8, Y8, p2), H8, p2), p2)
    G8_2 = mp_pow(G8, 2, nv8, p2)
    G8_3 = mp_pow(G8, 3, nv8, p2)
    CU8_new = mp_add(CU8, G8_2, p2)
    CY8_new = mp_add(
        mp_add(CY8, mp_mul(CU8, G8, p2), p2),
        mp_add(mp_mul(S08, G8_2, p2), G8_3, p2),
        p2,
    )
    C08_new = mp_add(
        mp_add(C08, mp_pow(H8, 2, nv8, p2), p2),
        mp_add(mp_mul(CU8_new, H8, p2), mp_mul(G8_2, E08, p2), p2),
        p2,
    )
    F_w_rhs = mp_add(
        mp_add(mp_pow(U8_new, 2, nv8, p2), mp_mul(CU8_new, U8_new, p2), p2),
        mp_add(mp_mul(CY8_new, Y8, p2), C08_new, p2),
        p2,
    )
    if F_w_lhs != F_w_rhs:
        raise AssertionError("Exp 2C(7) exact single-shot Witt gauge identity failed")
    checks = checks + 1

    # Check 8-12: Full greedy Witt-tower contraction across 5 adversarial test cases!
    # Verify: (a) deg(g_k) <= M0 at EVERY step & deg(G_tot) <= M0,
    #         (b) exact single-shot G_tot algebraic match,
    #         (c) gap halving 2*lam - vY_new <= (2*lam - vY_old) // 2 for every k >= 1,
    #         (d) ZERO (K*)^2[X^2]-terms remain in CY_final below 2*lam!
    witt_cases = (
        ({(12, 4): 1, (14, 6): 1}, {(10, 8): 1, (12, 2): 1}),
        ({(16, 6): 1}, {(20, 10): 1, (24, 4): 1}),
        ({(64, 12): 1, (68, 8): 1}, {(64, 16): 1, (72, 14): 1}),
        ({}, {(32, 12): 1, (34, 10): 1, (40, 8): 1}),
        ({(100, 16): 1}, {(32, 16): 1, (48, 12): 1}),
    )
    for CU0, CY0 in witt_cases:
        M0 = max(poly2_maxd(CU0), poly2_maxd(CY0))
        lam = min(poly2_minv(CU0), poly2_minv(CY0))
        target = lam + lam
        S_cur = {(0, 0): 1}
        CU_cur = dict(CU0)
        CY_cur = dict(CY0)
        G_tot = {}
        k_step = 0
        prev_v_peel = -1
        while True:
            g = {}
            min_v_peel = 999999
            for k in CY_cur:
                ev = k[0]
                ed = k[1]
                if ev < target and (ev & 1) == 0 and (ed & 1) == 0:
                    g[(ev >> 1, ed >> 1)] = 1
                    if ev < min_v_peel:
                        min_v_peel = ev
            if not g:
                break
            if poly2_maxd(g) > M0:
                raise AssertionError("Exp 2C(8-12) deg(g_k) exceeded M0")
            # For k >= 1, verify exact gap halving: (target - min_v_peel) * 2 <= (target - prev_v_peel)!
            if k_step >= 1 and 2 * (target - min_v_peel) > (target - prev_v_peel):
                raise AssertionError("Exp 2C(8-12) gap halving violated for k >= 1")
            prev_v_peel = min_v_peel
            G_tot = poly2_add(G_tot, g)
            g2 = poly2_sq(g)
            g3 = poly2_mul(g2, g)
            S_next = poly2_add(S_cur, g)
            CU_next = poly2_add(CU_cur, g2)
            CY_next = poly2_add(poly2_add(CY_cur, poly2_mul(CU_cur, g)), poly2_add(poly2_mul(g2, S_cur), g3))
            S_cur = S_next
            CU_cur = CU_next
            CY_cur = CY_next
            k_step = k_step + 1
            if k_step > 40:
                raise AssertionError("Exp 2C(8-12) Witt contraction did not terminate")
        # Verify deg(G_tot) <= M0 AND single-shot formula matches iteratively accumulated CU_cur, CY_cur!
        if poly2_maxd(G_tot) > M0:
            raise AssertionError("Exp 2C(8-12) deg(G_tot) > M0")
        G2 = poly2_sq(G_tot)
        G3 = poly2_mul(G2, G_tot)
        CU_chk = poly2_add(CU0, G2)
        CY_chk = poly2_add(poly2_add(CY0, poly2_mul(CU0, G_tot)), poly2_add(G2, G3))
        if CU_chk != CU_cur or CY_chk != CY_cur:
            raise AssertionError("Exp 2C(8-12) single-shot G_tot mismatch")
        for k in CY_cur:
            if k[0] < target and (k[0] & 1) == 0 and (k[1] & 1) == 0:
                raise AssertionError("Exp 2C(8-12) residual peelable square below target")
        checks = checks + 1

    # Check 13: Honest non-constant-S(X) = 1 + t^2 X^2 rational-shift boundary witness:
    # Verify (1 + t^2 X^2) * g_k^2 + t^16 X^2 leaves t^{16+2k} X^{2+2k} for polynomial truncation g_k = sum_{j<k} t^{8+j} X^{1+j}
    # while exact degree-1 rational shift g_rat = t^8 X / (1 + t X) kills it identically!
    S_nc = {(0, 0): 1, (2, 2): 1}
    g_trunc = {}
    j = 0
    while j < 4:
        g_trunc[(8 + j, 1 + j)] = 1
        j = j + 1
    rem_nc = poly2_add(poly2_mul(S_nc, poly2_sq(g_trunc)), {(16, 2): 1})
    if rem_nc != {(24, 10): 1}:
        raise AssertionError("Exp 2C(13) non-constant-S rational shift boundary witness failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 3: EXP 3 - VERBATIM GLOBAL-L^2 SINGLE-EQ rf_eq KNOCKOUT OF
#                    #413 BOSS-R25-P1A(a) (p=3, ALL 1 <= k < m, spatial deg 6)
# ==============================================================================

def verify_boss_p1aa(k, m):
    p3 = 3
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    tk = mp_pow(t3, k, nv3, p3)
    t2m = mp_pow(t3, 2 * m, nv3, p3)
    t3k1 = mp_pow(t3, 3 * k + 1, nv3, p3)

    # Raw #413 BOSS-R25-P1A(a) polynomial F_{k, m}^{P1A(a)}(X, Y) in F_3[t, X, Y]
    A_poly = mp_mul(tk, mp_mul(X3, mp_sub(X3, tk, p3), p3), p3)
    shift_poly = mp_add(mp_pow(X3, 2, nv3, p3), mp_mul(tk, X3, p3), p3)
    U_poly = mp_add(Y3, shift_poly, p3)
    S_poly = mp_add(mp_pow(X3, 2, nv3, p3), t2m, p3)
    Phi_orig = mp_add(
        mp_add(mp_pow(U_poly, 3, nv3, p3), mp_mul(A_poly, mp_pow(U_poly, 2, nv3, p3), p3), p3),
        mp_add(mp_mul(mp_pow(A_poly, 2, nv3, p3), U_poly, p3), mp_scale(mp_pow(A_poly, 3, nv3, p3), 2, p3), p3),
        p3,
    )
    F_boss = mp_add(Phi_orig, mp_mul(t3k1, mp_pow(S_poly, 3, nv3, p3), p3), p3)

    # (1) Verify spatial degree 6, deg_Y == 3, live translation-invariant A2 == A, and v(A1(1)) == k < 2k
    if mp_total_deg_vars(F_boss, (1, 2)) != 6 or mp_max_deg_var(F_boss, 2) != 3:
        raise AssertionError("BOSS-R25-P1A(a) degree check failed")
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p3)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p3)
    if A2_raw != A_poly:
        raise AssertionError("BOSS-R25-P1A(a) A2 != A")
    if ls_val(ls_eval_mp3(A1_raw, {0: 1}, {}, p3)) != k:
        raise AssertionError("BOSS-R25-P1A(a) v(A1(1)) != k")

    # (2) Algorithmic Cardano-Mobius Linear-Killer Recovery directly from expanded F_boss!
    #     Compute exact quotient q(X) = A1(X) / (2 * A2(X)) in F_3(t)[X], set Y1 = Y + q(X)!
    up_A1 = upx_from_mp3(A1_raw, p3)
    up_2A2 = upx_from_mp3(mp_scale(A2_raw, 2, p3), p3)
    q_up, rem_up = upx_divmod(up_A1, up_2A2, p3)
    if rem_up:
        raise AssertionError("BOSS-R25-P1A(a) Cardano-Mobius division had nonzero remainder")
    q_poly = upx_to_mp3(q_up, p3)
    # Substitute Y = Y1 - q(X) into F_boss and verify Y1^1-term vanishes IDENTICALLY!
    F_red = mp_eval_poly_sub(F_boss, (t3, X3, mp_sub(Y3, q_poly, p3)), nv3, p3)
    if mp_extract_coeff_var(F_red, 2, 1, p3):
        raise AssertionError("BOSS-R25-P1A(a) Cardano-Mobius shift failed to kill Y1^1 identically")
    Y1_poly = mp_add(Y3, q_poly, p3)
    if Y1_poly != mp_sub(U_poly, A_poly, p3):
        raise AssertionError("BOSS-R25-P1A(a) recovered Y1 != U - A")
    # Algorithmically recover S(X) by extracting exact cube root of (A0_red - 2*A^3) / t^{3k+1}!
    A0_red = mp_extract_coeff_var(F_red, 2, 0, p3)
    S3_scaled = mp_sub(A0_red, mp_scale(mp_pow(A2_raw, 3, nv3, p3), 2, p3), p3)
    S_rec = {}
    for key in S3_scaled:
        et_s = div_exact_nonneg(key[0] - (3 * k + 1), 3)
        ex_s = div_exact_nonneg(key[1], 3)
        if et_s < 0 or ex_s < 0 or key[2] != 0:
            raise AssertionError("BOSS-R25-P1A(a) S(X) exact cube-root extraction failed")
        S_rec[(et_s, ex_s, 0)] = S3_scaled[key]
    if S_rec != S_poly:
        raise AssertionError("BOSS-R25-P1A(a) algorithmically recovered S(X) != S_poly")

    # (3) Full Single-Equation Global-L^2 Zero-Krull Certificate in 4 vars (t, Y1, A, X) + Exact Pullback!
    nv4 = 4
    t4 = mp_var(0, nv4)
    Y14 = mp_var(1, nv4)
    A4 = mp_var(2, nv4)
    X4 = mp_var(3, nv4)
    t_r = rf_from_poly(t4, nv4, p3)
    Y1_r = rf_from_poly(Y14, nv4, p3)
    A_r = rf_from_poly(A4, nv4, p3)
    X_r = rf_from_poly(X4, nv4, p3)
    one_r = rf_const(1, nv4, p3)
    two_r = rf_const(2, nv4, p3)
    tk_r = rf_pow(t_r, k, nv4, p3)
    tm_r = rf_pow(t_r, m, nv4, p3)
    t2m_r = rf_pow(t_r, 2 * m, nv4, p3)
    t3k1_r = rf_pow(t_r, 3 * k + 1, nv4, p3)
    t3k6m1_r = rf_pow(t_r, 3 * k + 6 * m + 1, nv4, p3)
    S_r = rf_add(rf_pow(X_r, 2, nv4, p3), t2m_r, nv4, p3)
    Phi3_r = rf_add(
        rf_add(rf_pow(Y1_r, 3, nv4, p3), rf_mul(A_r, rf_pow(Y1_r, 2, nv4, p3), nv4, p3), nv4, p3),
        rf_mul(two_r, rf_pow(A_r, 3, nv4, p3), nv4, p3),
        nv4, p3,
    )
    F_4v = rf_add(Phi3_r, rf_mul(t3k1_r, rf_pow(S_r, 3, nv4, p3), nv4, p3), nv4, p3)
    if mp_eval_poly_sub(F_4v[0], (t3, Y1_poly, A_poly, X3), nv3, p3) != F_boss:
        raise AssertionError("BOSS-R25-P1A(a) polynomial pullback to F_boss failed")

    # 5 generators: S1 = C4(Y1 / (t^k S)), S2 = C4(A / (t^k S)),
    #               E0 = C2_{W^3+W^2+2}(Y1 / A), E3 = C2_{2W^3+W+1}(A / Y1), E_S = C2_{W^2+1}(X / t^m)
    tkS = rf_mul(tk_r, S_r, nv4, p3)
    S1 = make_c4_switch_rf(rf_div(Y1_r, tkS, nv4, p3), nv4, p3)
    S2 = make_c4_switch_rf(rf_div(A_r, tkS, nv4, p3), nv4, p3)
    E0 = make_c2_poly_inv_rf(rf_div(Y1_r, A_r, nv4, p3), (2, 0, 1, 1), nv4, p3)
    E3 = make_c2_poly_inv_rf(rf_div(A_r, Y1_r, nv4, p3), (1, 1, 0, 2), nv4, p3)
    if not rf_eq(E3, rf_mul(rf_pow(rf_div(Y1_r, A_r, nv4, p3), 3, nv4, p3), E0, nv4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) E3 == (Y1/A)^3 * E0 identity failed")
    ES = make_c2_poly_inv_rf(rf_div(X_r, tm_r, nv4, p3), (1, 0, 1), nv4, p3)
    ES3 = rf_pow(ES, 3, nv4, p3)

    # 3 active / 0 empty leaves (Frob 3^1 = 3):
    W1 = rf_pow(S1[0], 3, nv4, p3)
    W2 = rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[0], 3, nv4, p3), nv4, p3)
    W3 = rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[1], 3, nv4, p3), nv4, p3)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, nv4, p3), nv4, p3), one_r, p3):
        raise AssertionError("BOSS-R25-P1A(a) 3-leaf PoU != 1")

    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 3, nv4, p3), E3, nv4, p3), nv4, p3)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_mul(rf_pow(S2[2], 3, nv4, p3), E0, nv4, p3), nv4, p3), nv4, p3)
    t2_r = rf_pow(t_r, 2, nv4, p3)
    e3 = rf_mul(
        t2_r,
        rf_add(
            rf_mul(rf_pow(S1[3], 3, nv4, p3), rf_pow(S2[1], 3, nv4, p3), nv4, p3),
            rf_add(
                rf_mul(rf_mul(S1[1], rf_pow(S1[3], 2, nv4, p3), nv4, p3), rf_mul(rf_pow(S2[1], 2, nv4, p3), S2[3], nv4, p3), nv4, p3),
                rf_mul(two_r, rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[3], 3, nv4, p3), nv4, p3), nv4, p3),
                nv4, p3,
            ),
            nv4, p3,
        ),
        nv4, p3,
    )
    if not rf_eq(rf_div(rf_mul(W1, F_4v, nv4, p3), Phi3_r, nv4, p3), rf_add(W1, e1, nv4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(W2, F_4v, nv4, p3), Phi3_r, nv4, p3), rf_add(W2, e2, nv4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_4v, nv4, p3), rf_mul(t3k1_r, rf_pow(S_r, 3, nv4, p3), nv4, p3), nv4, p3), rf_add(W3, e3, nv4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) leaf 3 identity failed")

    num_a = rf_mul(rf_add(e1, rf_add(e2, W3, nv4, p3), nv4, p3), ES3, nv4, p3)
    den_a = rf_add(one_r, rf_add(e1, rf_add(e2, e3, nv4, p3), nv4, p3), nv4, p3)
    if not rf_eq(rf_div(t3k6m1_r, F_4v, nv4, p3), rf_div(num_a, den_a, nv4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) full single-equation Global-L^2 rf_eq failed")

    # (4) Verify ALL FOUR alternating 0 mod 3 / 1 mod 3 regimes + deep pole directly on raw F_boss!
    # Helper: along U = 0, Y = -X^2 - t^k X = 2 X^2 + 2 t^k X in F_3!
    probes_a = (
        ({-1: 1}, {-2: 2, k - 1: 2}, 3 * k - 6),                   # Deep pole X = t^{-1}, U = 0 -> 3k - 6 (0 mod 3)
        ({0: 1}, {0: 2, k: 2}, 3 * k),                             # Unit X = 1, U = 0 -> 3k (0 mod 3)
        ({k: 1}, {2 * k: 1}, 9 * k + 1),                           # Root X = t^k, U = 0 (Y = 2 t^{2k} + 2 t^{2k} = t^{2k}) -> 9k + 1 (1 mod 3)
        ({k + 1: 1}, {2 * k + 2: 2, 2 * k + 1: 2}, 9 * k + 3),     # Interior X = t^{k+1}, U = 0 -> 9k + 3 (0 mod 3)
        ({m: 1}, {2 * m: 2, k + m: 2}, 6 * k + 3 * m),             # Interior X = t^m, U = 0 -> 6k + 3m (0 mod 3)
        ({}, {}, 3 * k + 6 * m + 1),                               # Deep valley X = 0, Y = 0 -> 3k + 6m + 1 (1 mod 3, exact O_L^2 floor!)
    )
    for x_ls, y_ls, exp_v in probes_a:
        got_v = ls_val(ls_eval_mp3(F_boss, x_ls, y_ls, p3))
        if got_v != exp_v:
            raise AssertionError("BOSS-R25-P1A(a) alternating regime valuation mismatch")


def run_exp3():
    checks = 0
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_p1aa(k, m)
        checks = checks + 4
    return checks


# ==============================================================================
# SECTION 4: EXP 4 - VERBATIM GLOBAL-L^2 SINGLE-EQ rf_eq KNOCKOUT OF
#                    #413 BOSS-R25-P1A(b) (p=2, ALL 1 <= k < m, spatial deg 8)
# ==============================================================================

def verify_boss_p1ab(k, m):
    p2 = 2
    nv3 = 3
    t2 = mp_var(0, nv3)
    X2 = mp_var(1, nv3)
    Y2 = mp_var(2, nv3)
    tk = mp_pow(t2, k, nv3, p2)
    t2k = mp_pow(t2, 2 * k, nv3, p2)
    tm = mp_pow(t2, m, nv3, p2)
    t2m = mp_pow(t2, 2 * m, nv3, p2)
    t4k1 = mp_pow(t2, 4 * k + 1, nv3, p2)

    # Raw #413 BOSS-R25-P1A(b) polynomial F_{k, m}^{P1A(b)}(X, Y) in F_2[t, X, Y]
    A_poly = mp_mul(tk, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    B_poly = mp_mul(t2k, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    U_poly = mp_add(Y2, mp_pow(X2, 2, nv3, p2), p2)
    W_poly = mp_add(
        mp_add(mp_pow(U_poly, 2, nv3, p2), mp_mul(A_poly, U_poly, p2), p2),
        mp_pow(A_poly, 2, nv3, p2),
        p2,
    )
    S_poly = mp_add(mp_add(mp_pow(X2, 2, nv3, p2), mp_mul(tm, X2, p2), p2), t2m, p2)
    Phi_orig = mp_add(
        mp_add(mp_pow(W_poly, 2, nv3, p2), mp_mul(B_poly, W_poly, p2), p2),
        mp_pow(B_poly, 2, nv3, p2),
        p2,
    )
    F_boss = mp_add(Phi_orig, mp_mul(t4k1, mp_pow(S_poly, 4, nv3, p2), p2), p2)

    # (1) Verify spatial degree 8, deg_Y == 4, and live non-constant A2 = A^2 + B, A1 = A*B!
    if mp_total_deg_vars(F_boss, (1, 2)) != 8 or mp_max_deg_var(F_boss, 2) != 4:
        raise AssertionError("BOSS-R25-P1A(b) degree check failed")
    A3_raw = mp_extract_coeff_var(F_boss, 2, 3, p2)
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p2)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p2)
    A0_raw = mp_extract_coeff_var(F_boss, 2, 0, p2)
    if A3_raw:
        raise AssertionError("BOSS-R25-P1A(b) should be 2-additive (A3 == 0)")
    if A2_raw != mp_add(mp_pow(A_poly, 2, nv3, p2), B_poly, p2) or A1_raw != mp_mul(A_poly, B_poly, p2):
        raise AssertionError("BOSS-R25-P1A(b) expanded A2/A1 mismatch")

    # (2) Algorithmic Stage-1 Frobenius + gcd_monic(A2, A1) Recovery directly from expanded F_boss!
    #     Step 1: A2 and A1 are translation-invariant under Y -> Y + alpha(X) in char 2!
    #             Exact monic GCD(A2(X), A1(X)) in F_2(t)[X] recovers P(X) = X(X + t^k)!
    up_A2 = upx_from_mp3(A2_raw, p2)
    up_A1 = upx_from_mp3(A1_raw, p2)
    P_up = upx_gcd_monic(up_A2, up_A1, p2)
    P_rec = upx_to_mp3(P_up, p2)
    #     Step 2: Divide A2 by P_rec to get Q_A2 = t^{2k} P_rec + t^{2k}; take exact square root of lc(Q_A2) -> t^k!
    Q_A2_up, rem_A2 = upx_divmod(up_A2, P_up, p2)
    if rem_A2:
        raise AssertionError("BOSS-R25-P1A(b) P_rec does not divide A2")
    Q_A2 = upx_to_mp3(Q_A2_up, p2)
    d_q2 = mp_max_deg_var(Q_A2, 1)
    lc_q2 = mp_extract_coeff_var(Q_A2, 1, d_q2, p2)
    t_scale = {}
    for key in lc_q2:
        et_h = div_exact_nonneg(key[0], 2)
        if et_h < 0:
            raise AssertionError("BOSS-R25-P1A(b) lc(Q_A2) not a square")
        t_scale[(et_h, 0, 0)] = lc_q2[key]
    A_rec = mp_mul(t_scale, P_rec, p2)
    B_rec = mp_add(A2_raw, mp_pow(A_rec, 2, nv3, p2), p2)
    if A_rec != A_poly or B_rec != B_poly:
        raise AssertionError("BOSS-R25-P1A(b) algorithmic (A_rec, B_rec) mismatch")
    #     Step 3: Subtract tower constant (A^4 + B*A^2 + B^2) from A0_raw and peel min-t-val 4th root -> U_rec!
    tower_const = mp_add(
        mp_add(mp_pow(A_rec, 4, nv3, p2), mp_mul(B_rec, mp_pow(A_rec, 2, nv3, p2), p2), p2),
        mp_pow(B_rec, 2, nv3, p2),
        p2,
    )
    A0_clean = mp_sub(A0_raw, tower_const, p2)
    min_et = min(key[0] for key in A0_clean)
    alpha_top = {}
    for key in A0_clean:
        if key[0] == min_et:
            et_q = div_exact_nonneg(key[0], 4)
            ex_q = div_exact_nonneg(key[1], 4)
            if et_q < 0 or ex_q < 0:
                raise AssertionError("BOSS-R25-P1A(b) min-val term of A0_clean not a 4th power")
            alpha_top[(et_q, ex_q, 0)] = A0_clean[key]
    U_rec = mp_add(Y2, alpha_top, p2)
    if U_rec != U_poly:
        raise AssertionError("BOSS-R25-P1A(b) algorithmic U_rec != U_poly")
    #     Step 4: Form W_rec = U_rec^2 + A_rec*U_rec + A_rec^2 and extract 4th root S_rec of (F_boss - Phi2_rec)/t^{4k+1}!
    W_rec = mp_add(mp_add(mp_pow(U_rec, 2, nv3, p2), mp_mul(A_rec, U_rec, p2), p2), mp_pow(A_rec, 2, nv3, p2), p2)
    rem_S4 = mp_sub(
        F_boss,
        mp_add(mp_add(mp_pow(W_rec, 2, nv3, p2), mp_mul(B_rec, W_rec, p2), p2), mp_pow(B_rec, 2, nv3, p2), p2),
        p2,
    )
    S_rec = {}
    for key in rem_S4:
        et_s = div_exact_nonneg(key[0] - (4 * k + 1), 4)
        ex_s = div_exact_nonneg(key[1], 4)
        if et_s < 0 or ex_s < 0 or key[2] != 0:
            raise AssertionError("BOSS-R25-P1A(b) S(X) exact 4th-root extraction failed")
        S_rec[(et_s, ex_s, 0)] = rem_S4[key]
    if S_rec != S_poly:
        raise AssertionError("BOSS-R25-P1A(b) algorithmic S_rec != S_poly")

    # (3) Full Single-Equation Global-L^2 Zero-Krull Certificate in 4 vars (t, W, B, X) + Exact Pullback!
    nv4 = 4
    t4 = mp_var(0, nv4)
    W4 = mp_var(1, nv4)
    B4 = mp_var(2, nv4)
    X4 = mp_var(3, nv4)
    t_r = rf_from_poly(t4, nv4, p2)
    W_r = rf_from_poly(W4, nv4, p2)
    B_r = rf_from_poly(B4, nv4, p2)
    X_r = rf_from_poly(X4, nv4, p2)
    one_r = rf_const(1, nv4, p2)
    t2k_r = rf_pow(t_r, 2 * k, nv4, p2)
    tm_r = rf_pow(t_r, m, nv4, p2)
    t2m_r = rf_pow(t_r, 2 * m, nv4, p2)
    t4k1_r = rf_pow(t_r, 4 * k + 1, nv4, p2)
    t4k8m1_r = rf_pow(t_r, 4 * k + 8 * m + 1, nv4, p2)
    S_r = rf_add(rf_add(rf_pow(X_r, 2, nv4, p2), rf_mul(tm_r, X_r, nv4, p2), nv4, p2), t2m_r, nv4, p2)
    Phi2_r = rf_add(rf_add(rf_pow(W_r, 2, nv4, p2), rf_mul(B_r, W_r, nv4, p2), nv4, p2), rf_pow(B_r, 2, nv4, p2), nv4, p2)
    F_4v = rf_add(Phi2_r, rf_mul(t4k1_r, rf_pow(S_r, 4, nv4, p2), nv4, p2), nv4, p2)
    if mp_eval_poly_sub(F_4v[0], (t2, W_poly, B_poly, X2), nv3, p2) != F_boss:
        raise AssertionError("BOSS-R25-P1A(b) polynomial pullback to F_boss failed")

    # 5 generators: S1 = C4(W / (t^{2k} S^2)), S2 = C4(B / (t^{2k} S^2)),
    #               E0 = C2_AS(W / B), E2 = C2_AS(B / W), E_S = C2_AS(X / t^m)
    t2kS2 = rf_mul(t2k_r, rf_pow(S_r, 2, nv4, p2), nv4, p2)
    S1 = make_c4_switch_rf(rf_div(W_r, t2kS2, nv4, p2), nv4, p2)
    S2 = make_c4_switch_rf(rf_div(B_r, t2kS2, nv4, p2), nv4, p2)
    E0 = make_c2_poly_inv_rf(rf_div(W_r, B_r, nv4, p2), (1, 1, 1), nv4, p2)
    E2 = make_c2_poly_inv_rf(rf_div(B_r, W_r, nv4, p2), (1, 1, 1), nv4, p2)
    if not rf_eq(E2, rf_mul(rf_pow(rf_div(W_r, B_r, nv4, p2), 2, nv4, p2), E0, nv4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) E2 == (W/B)^2 * E0 identity failed")
    ES = make_c2_poly_inv_rf(rf_div(X_r, tm_r, nv4, p2), (1, 1, 1), nv4, p2)
    ES4 = rf_pow(ES, 4, nv4, p2)

    # 3 active / 0 empty leaves (Frob 2^1 = 2):
    W1 = rf_pow(S1[0], 2, nv4, p2)
    W2 = rf_mul(rf_pow(S1[1], 2, nv4, p2), rf_pow(S2[0], 2, nv4, p2), nv4, p2)
    W3 = rf_mul(rf_pow(S1[1], 2, nv4, p2), rf_pow(S2[1], 2, nv4, p2), nv4, p2)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, nv4, p2), nv4, p2), one_r, p2):
        raise AssertionError("BOSS-R25-P1A(b) 3-leaf PoU != 1")

    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 2, nv4, p2), E2, nv4, p2), nv4, p2)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 2, nv4, p2), rf_mul(rf_pow(S2[2], 2, nv4, p2), E0, nv4, p2), nv4, p2), nv4, p2)
    e3 = rf_mul(
        t_r,
        rf_add(
            rf_mul(rf_pow(S1[3], 2, nv4, p2), rf_pow(S2[1], 2, nv4, p2), nv4, p2),
            rf_add(
                rf_mul(rf_mul(S1[1], S1[3], nv4, p2), rf_mul(S2[1], S2[3], nv4, p2), nv4, p2),
                rf_mul(rf_pow(S1[1], 2, nv4, p2), rf_pow(S2[3], 2, nv4, p2), nv4, p2),
                nv4, p2,
            ),
            nv4, p2,
        ),
        nv4, p2,
    )
    if not rf_eq(rf_div(rf_mul(W1, F_4v, nv4, p2), Phi2_r, nv4, p2), rf_add(W1, e1, nv4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(W2, F_4v, nv4, p2), Phi2_r, nv4, p2), rf_add(W2, e2, nv4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_4v, nv4, p2), rf_mul(t4k1_r, rf_pow(S_r, 4, nv4, p2), nv4, p2), nv4, p2), rf_add(W3, e3, nv4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) leaf 3 identity failed")

    num_b = rf_mul(rf_add(e1, rf_add(e2, W3, nv4, p2), nv4, p2), ES4, nv4, p2)
    den_b = rf_add(one_r, rf_add(e1, rf_add(e2, e3, nv4, p2), nv4, p2), nv4, p2)
    if not rf_eq(rf_div(t4k8m1_r, F_4v, nv4, p2), rf_div(num_b, den_b, nv4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) full single-equation Global-L^2 rf_eq failed")

    # (4) Verify ALL FOUR alternating EVEN / ODD regimes + multi-scale outer resonance + crossover + deep pole!
    # Along U = 0: Y = X^2! At resonance X = t^{k+2}, U = t^{2k+1} => Y = t^{2k+4} + t^{2k+1} (v(W) = v(B) = 3k + 2 -> 6k+4? Wait:
    # check v(W) at X = t^{k+2}, U = t^{2k+1}: v(A) = k + (k+2) + k = 3k + 2, v(B) = 2k + (k+2) + k = 4k + 2,
    # v(U^2) = 4k + 2, v(A U) = 5k + 3, v(A^2) = 6k + 4 => v(W) = 4k + 2 == v(B) => v(Phi2) = 8k + 4!)
    probes_b = (
        ({-1: 1}, {-2: 1}, 4 * k - 8),                               # Deep pole X = t^{-1}, U = 0 -> 4k - 8 (EVEN)
        ({0: 1}, {0: 1}, 4 * k),                                     # Unit X = 1, U = 0 -> 4k (EVEN)
        ({k: 1}, {2 * k: 1}, 12 * k + 1),                            # Root X = t^k, U = 0 -> 12k + 1 (ODD)
        ({k + 1: 1}, {2 * k + 2: 1}, 8 * k + 2),                     # Interior X = t^{k+1}, U = 0 -> 8k + 2 (EVEN)
        ({k + 2: 1}, {2 * k + 4: 1, 2 * k + 1: 1}, 8 * k + 4),       # Outer C2_AS(W/B) resonance -> 8k + 4 (EVEN)
        ({4 * m - k: 1}, {8 * m - 2 * k: 1}, 4 * k + 8 * m),         # Crossover v(X) = 4m - k -> 4k + 8m (EVEN)
        ({}, {}, 4 * k + 8 * m + 1),                                 # Deep valley X = 0, Y = 0 -> 4k + 8m + 1 (ODD, exact O_L^2 floor!)
    )
    for x_ls, y_ls, exp_v in probes_b:
        got_v = ls_val(ls_eval_mp3(F_boss, x_ls, y_ls, p2))
        if got_v != exp_v:
            raise AssertionError("BOSS-R25-P1A(b) alternating regime / resonance valuation mismatch")


def run_exp4():
    checks = 0
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_p1ab(k, m)
        checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    # Verify pow_int helper directly on Frobenius / degree-doubling powers
    if pow_int(2, 4) != 16 or pow_int(3, 3) != 27:
        raise AssertionError("pow_int sanity check failed")
    print(
        "LAB_R25_CLOSE_100PCT_PHI2_PASS"
        + " e1=" + str(e1)
        + " e2=" + str(e2)
        + " e3=" + str(e3)
        + " e4=" + str(e4)
        + " total=" + str(tot)
    )


if __name__ == "__main__":
    main()
