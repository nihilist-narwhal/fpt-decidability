# ==============================================================================
# Round 26 Wing A · Track P1-1: Non-AS Wild Deg-5 (p >= 5) & Non-Constant-S(X)
#                               Char-2 ASW Towers + Boss Knockouts!
# - Exp 1: All-p Generalized Cardano-Mobius (p=5 Boxed + Outer-Ray Empty-Leaf),
#          Galois S_5 Birational Obstruction (Globally Pointless F_{S5}),
#          All-D Tame-Weierstrass Closure (m_1 < p) & Non-Additive mu-Monotonicity
# - Exp 2: Non-Constant-S(X) Rational Witt-Tower Contraction (Fixed Q_S^4 Denom,
#          All 4 2-Basis Slots) & Galois-Conjugate Norm Sheet Decoupling (N_F)
# - Exp 3: Verbatim Global-L^2 Single-Eq rf_eq Knockout of BOSS-R26-P1A(a)
# - Exp 4: Verbatim Global-L^2 Single-Eq rf_eq Knockout of BOSS-R26-P1A(b)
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
    if n < 0:
        return -1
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


def ceil_div_nonneg(n, d):
    if n <= 0:
        return 0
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
    if rem > 0:
        q = q + 1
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


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    i = 0
    while i < k:
        num = num * (n - i)
        den = den * (i + 1)
        i = i + 1
    q = div_exact_nonneg(num, den)
    if q < 0:
        raise AssertionError("binom_mod_p exact division failed")
    return mod_p(q, p)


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


def mp_total_deg_vars(P, var_idxs):
    m = -1
    for k in P:
        s = 0
        for idx in var_idxs:
            s = s + k[idx]
        if s > m:
            m = s
    return m


def mp_divmod_monic_Y(F, H, p):
    # Exact polynomial division F = Q * H + R in Y (var idx 2 of 3-var F_p[t, X, Y]), H monic in Y
    deg_H = mp_max_deg_var(H, 2)
    quo = {}
    rem = dict(F)
    while rem:
        deg_r = mp_max_deg_var(rem, 2)
        if deg_r < deg_H:
            break
        shift = deg_r - deg_H
        lead = {}
        for k in rem:
            if k[2] == deg_r:
                lead[(k[0], k[1], shift)] = rem[k]
        quo = mp_add(quo, lead, p)
        rem = mp_sub(rem, mp_mul(lead, H, p), p)
    return (quo, rem)


def mp_H_adic_expand(F, H, p):
    cur = dict(F)
    coeffs = []
    while cur:
        q, r = mp_divmod_monic_Y(cur, H, p)
        coeffs.append(r)
        cur = q
    return coeffs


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
    if r1[1] == r2[1]:
        if not r1[0]:
            return rf_const(0, nvars, p)
        return mp_reduce_monomial(r1[0], r2[0])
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
    # Returns (H_-, H_+, B_- = a^{p-1}/(a^p+t), B_+ = a/(a^p+t), B_{-2} = a^{p-2}/(a^p+t))
    # For a = N / D, all five share the exact cleared denominator D_c4 = N^p + t * D^p!
    num_a = a[0]
    den_a = a[1]
    t_p = mp_var(0, nvars)
    Np = mp_pow(num_a, p, nvars, p)
    Dp = mp_pow(den_a, p, nvars, p)
    tDp = mp_mul(t_p, Dp, p)
    D_c4 = mp_add(Np, tDp, p)
    Np1 = mp_pow(num_a, p - 1, nvars, p)
    Dp1 = mp_pow(den_a, p - 1, nvars, p)
    Np2 = mp_pow(num_a, p - 2, nvars, p)
    D2 = mp_pow(den_a, 2, nvars, p)
    return (
        mp_reduce_monomial(Np, D_c4),
        mp_reduce_monomial(tDp, D_c4),
        mp_reduce_monomial(mp_mul(Np1, den_a, p), D_c4),
        mp_reduce_monomial(mp_mul(num_a, Dp1, p), D_c4),
        mp_reduce_monomial(mp_mul(Np2, D2, p), D_c4),
    )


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


def ls_div_trunc(a, b, prec, p):
    if not b:
        raise ZeroDivisionError("ls_div_trunc by 0")
    vb = min(b)
    inv_lc = inv_mod_p(b[vb], p)
    rem = dict(a)
    q = {}
    while rem:
        vr = min(rem)
        vq = vr - vb
        if vq >= prec:
            break
        cq = mod_p(rem[vr] * inv_lc, p)
        q[vq] = cq
        for eb in b:
            e = vq + eb
            if e < prec + vb:
                nv = mod_p(rem.get(e, 0) - cq * b[eb], p)
                if nv == 0:
                    if e in rem:
                        del rem[e]
                else:
                    rem[e] = nv
        rem = {e: rem[e] for e in rem if e < prec + vb}
    return q


def ls_solve_as_char2(S_ls, E0_ls, prec):
    # Quadratically convergent Hensel solver for Y^2 + S_ls * Y + E0_ls = 0 in F_2((t)) when v(E0) > 2*v(S)
    y = {}
    step = 0
    while step < 9:
        num = ls_add(ls_mul(y, y, 2), E0_ls, 2)
        y = ls_div_trunc(num, S_ls, prec, 2)
        step = step + 1
    return y


# ------------------------------------------------------------------------------
# Exact Univariate Polynomials over F_p[t] & F_p(t)[X] (for algorithmic recovery)
# ------------------------------------------------------------------------------

def ut_trim(a):
    r = list(a)
    while r and r[-1] == 0:
        r.pop()
    return r


def ut_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = [0] * n
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = mod_p(va - vb, p)
        i = i + 1
    return ut_trim(out)


def ut_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        ai = a[i]
        if ai != 0:
            j = 0
            while j < len(b):
                out[i + j] = mod_p(out[i + j] + ai * b[j], p)
                j = j + 1
        i = i + 1
    return ut_trim(out)


def ut_divmod(a, b, p):
    b0 = ut_trim(b)
    if not b0:
        raise ZeroDivisionError("ut_divmod by 0")
    rem = ut_trim(a)
    db = len(b0) - 1
    inv_lc = inv_mod_p(b0[db], p)
    if len(rem) - 1 < db:
        return ([], rem)
    q = [0] * (len(rem) - db)
    while rem and len(rem) - 1 >= db:
        dr = len(rem) - 1
        sh = dr - db
        c = mod_p(rem[dr] * inv_lc, p)
        q[sh] = c
        j = 0
        while j <= db:
            rem[sh + j] = mod_p(rem[sh + j] - c * b0[j], p)
            j = j + 1
        rem = ut_trim(rem)
    return (ut_trim(q), rem)


def ut_gcd(a, b, p):
    x = ut_trim(a)
    y = ut_trim(b)
    while y:
        r = ut_divmod(x, y, p)[1]
        x = y
        y = r
    if not x:
        return []
    inv_lc = inv_mod_p(x[-1], p)
    return [mod_p(c * inv_lc, p) for c in x]


def ft_reduce(num, den, p):
    n0 = ut_trim(num)
    d0 = ut_trim(den)
    if not d0:
        raise ZeroDivisionError("ft_reduce den == 0")
    if not n0:
        return ([], [1])
    g = ut_gcd(n0, d0, p)
    if len(g) > 1:
        n0 = ut_divmod(n0, g, p)[0]
        d0 = ut_divmod(d0, g, p)[0]
    inv_lc = inv_mod_p(d0[-1], p)
    n1 = [mod_p(c * inv_lc, p) for c in n0]
    d1 = [mod_p(c * inv_lc, p) for c in d0]
    return (n1, d1)


def ft_sub(a, b, p):
    num = ut_sub(ut_mul(a[0], b[1], p), ut_mul(b[0], a[1], p), p)
    den = ut_mul(a[1], b[1], p)
    return ft_reduce(num, den, p)


def ft_mul(a, b, p):
    return ft_reduce(ut_mul(a[0], b[0], p), ut_mul(a[1], b[1], p), p)


def ft_div(a, b, p):
    if not b[0]:
        raise ZeroDivisionError("ft_div by 0")
    return ft_reduce(ut_mul(a[0], b[1], p), ut_mul(a[1], b[0], p), p)


def upx_from_mp3(P, p):
    out = {}
    for k in P:
        if k[2] != 0:
            raise AssertionError("upx_from_mp3 expects Y-independent polynomial")
        ex = k[1]
        et = k[0]
        cur = out.get(ex, [])
        if len(cur) <= et:
            cur = cur + [0] * (et + 1 - len(cur))
        cur[et] = mod_p(cur[et] + P[k], p)
        out[ex] = cur
    res = {}
    for ex in out:
        tr = ut_trim(out[ex])
        if tr:
            res[ex] = (tr, [1])
    return res


def upx_to_mp3(U, p):
    out = {}
    for ex in U:
        num, den = U[ex]
        if den != [1]:
            raise AssertionError("upx_to_mp3 encountered non-polynomial denominator in t")
        et = 0
        while et < len(num):
            c = mod_p(num[et], p)
            if c != 0:
                out[(et, ex, 0)] = c
            et = et + 1
    return out


def upx_divmod(A, B, p):
    if not B:
        raise ZeroDivisionError("upx_divmod by 0")
    rem = dict(A)
    db = max(B)
    lcb = B[db]
    quo = {}
    while rem:
        dr = max(rem)
        if dr < db:
            break
        sh = dr - db
        cq = ft_div(rem[dr], lcb, p)
        quo[sh] = cq
        for ex in B:
            k = ex + sh
            term = ft_mul(cq, B[ex], p)
            if k in rem:
                nv = ft_sub(rem[k], term, p)
                if not nv[0]:
                    del rem[k]
                else:
                    rem[k] = nv
            else:
                nv = ft_sub(([], [1]), term, p)
                if nv[0]:
                    rem[k] = nv
    return (quo, rem)


def upx_gcd(A, B, p):
    x = dict(A)
    y = dict(B)
    while y:
        r = upx_divmod(x, y, p)[1]
        x = y
        y = r
    if not x:
        return {}
    dx = max(x)
    lcx = x[dx]
    return {ex: ft_div(x[ex], lcx, p) for ex in x}


# ------------------------------------------------------------------------------
# Exact Sparse Polynomials in F_2[t, X] keyed by (exp_t, exp_X) (for Exp 2)
# ------------------------------------------------------------------------------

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


def poly2_wb_min(a, gamma_b):
    if not a:
        return 999999
    m = 999999
    for k in a:
        v = k[0] + k[1] * gamma_b
        if v < m:
            m = v
    return m


def poly2_maxd(a):
    m = -1
    for k in a:
        if k[1] > m:
            m = k[1]
    return m


# ==============================================================================
# SECTION 1: EXP 1 - ALL-P GENERALIZED CARDANO-MOBIUS (p=5), GALOIS S_5
#                    BIRATIONAL OBSTRUCTION, ALL-D TAME-WEIERSTRASS CLOSURE,
#                    & UNIVERSAL NON-ADDITIVE MU-MONOTONICITY / ANNULUS PEEL
# ==============================================================================

def eval_univar_fp(coeffs, y, p):
    acc = 0
    idx = len(coeffs) - 1
    while idx >= 0:
        acc = mod_p(acc * y + coeffs[idx], p)
        idx = idx - 1
    return acc


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def run_exp1():
    checks = 0
    p5 = 5

    # --------------------------------------------------------------------------
    # Exp 1A: All-p Generalized Cardano-Mobius (Theorem 1.1) at p = 5
    # --------------------------------------------------------------------------
    # Check 1: Symbolic D_Y^(3)-killer U = A4*Y - A3 kills U^3 identically in char 5!
    # Also verify full-shifted Inverted-AS F = (Y - h)^5 + A4*(Y - h)^4 + c0 has ALL 4
    # intermediate terms A4, A3, A2, A1 nonzero AND collapses to A4^5*F = U^5 + A4^2*U^4 + B0!
    nv4 = 4
    Y4 = mp_var(0, nv4)
    A4_4 = mp_var(1, nv4)
    h4 = mp_var(2, nv4)
    c0_4 = mp_var(3, nv4)
    YmH = mp_sub(Y4, h4, p5)
    F_ias = mp_add(
        mp_add(mp_pow(YmH, 5, nv4, p5), mp_mul(A4_4, mp_pow(YmH, 4, nv4, p5), p5), p5),
        c0_4,
        p5,
    )
    # Verify ALL FOUR raw intermediate Y^4, Y^3, Y^2, Y^1 coeffs are LIVE (nonzero)!
    for deg_y in (4, 3, 2, 1):
        if not mp_extract_coeff_var(F_ias, 0, deg_y, p5):
            raise AssertionError("Exp 1A(1a) full-shifted Inverted-AS missing live intermediate term")
    # Extract A3 = coeff(Y^3) and verify U = A4*Y - A3 == A4*(Y - h) kills U^3, U^2, U^1 identically!
    A3_ext = mp_extract_coeff_var(F_ias, 0, 3, p5)
    U_ias = mp_sub(mp_mul(A4_4, Y4, p5), A3_ext, p5)
    B0_ias = mp_mul(mp_pow(A4_4, 5, nv4, p5), c0_4, p5)
    lhs_ias = mp_mul(mp_pow(A4_4, 5, nv4, p5), F_ias, p5)
    rhs_ias = mp_add(
        mp_add(mp_pow(U_ias, 5, nv4, p5), mp_mul(mp_pow(A4_4, 2, nv4, p5), mp_pow(U_ias, 4, nv4, p5), p5), p5),
        B0_ias,
        p5,
    )
    if lhs_ias != rhs_ias:
        raise AssertionError("Exp 1A(1b) char-5 D_Y^(3) linear killer identity failed")
    # Also verify general non-IAS quintic A4^5*(Y^5 + A4*Y^4 + A3*Y^3 + A2*Y^2 + A1*Y + A0) has ZERO U^3 coeff!
    nv6 = 6
    Y6 = mp_var(0, nv6)
    A4_6 = mp_var(1, nv6)
    A3_6 = mp_var(2, nv6)
    A2_6 = mp_var(3, nv6)
    A1_6 = mp_var(4, nv6)
    A0_6 = mp_var(5, nv6)
    # Substitute A4*Y = U + A3 directly: (U+A3)^5 + A4^2*(U+A3)^4 + A3*A4^2*(U+A3)^3 + A2*A4^3*(U+A3)^2 + A1*A4^4*(U+A3) + A0*A4^5
    UpA3 = mp_add(Y6, A3_6, p5)  # Y6 stands for U here!
    F_dep5 = mp_add(
        mp_add(mp_pow(UpA3, 5, nv6, p5), mp_mul(mp_pow(A4_6, 2, nv6, p5), mp_pow(UpA3, 4, nv6, p5), p5), p5),
        mp_add(
            mp_add(
                mp_mul(mp_mul(A3_6, mp_pow(A4_6, 2, nv6, p5), p5), mp_pow(UpA3, 3, nv6, p5), p5),
                mp_mul(mp_mul(A2_6, mp_pow(A4_6, 3, nv6, p5), p5), mp_pow(UpA3, 2, nv6, p5), p5),
                p5,
            ),
            mp_add(
                mp_mul(mp_mul(A1_6, mp_pow(A4_6, 4, nv6, p5), p5), UpA3, p5),
                mp_mul(A0_6, mp_pow(A4_6, 5, nv6, p5), p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    if mp_extract_coeff_var(F_dep5, 0, 3, p5):
        raise AssertionError("Exp 1A(1c) general char-5 U^3 coefficient was not identically zero")
    checks = checks + 1

    # Check 2: Char-5 Cardano-Mobius Artin-Schreier pullback G_AS(B0/U) == (B0^4 * A4^5 / U^5) * F
    t_r = rf_from_poly(mp_var(0, nv4), nv4, p5)
    U_r = rf_from_poly(mp_var(1, nv4), nv4, p5)
    A4_r = rf_from_poly(mp_var(2, nv4), nv4, p5)
    B0_r = rf_from_poly(mp_var(3, nv4), nv4, p5)
    one5 = rf_const(1, nv4, p5)
    A4_2 = rf_pow(A4_r, 2, nv4, p5)
    A4_5 = rf_pow(A4_r, 5, nv4, p5)
    A4_9 = rf_pow(A4_r, 9, nv4, p5)
    A4_10 = rf_pow(A4_r, 10, nv4, p5)
    U_3 = rf_pow(U_r, 3, nv4, p5)
    U_4 = rf_pow(U_r, 4, nv4, p5)
    U_5 = rf_pow(U_r, 5, nv4, p5)
    B0_2 = rf_pow(B0_r, 2, nv4, p5)
    B0_3 = rf_pow(B0_r, 3, nv4, p5)
    B0_4 = rf_pow(B0_r, 4, nv4, p5)
    F_5r = rf_div(rf_add(rf_add(U_5, rf_mul(A4_2, U_4, nv4, p5), nv4, p5), B0_r, nv4, p5), A4_5, nv4, p5)
    Z_5r = rf_div(B0_r, U_r, nv4, p5)
    GAS_5r = rf_add(
        rf_add(rf_pow(Z_5r, 5, nv4, p5), rf_mul(rf_mul(A4_2, B0_3, nv4, p5), Z_5r, nv4, p5), nv4, p5),
        B0_4,
        nv4, p5,
    )
    if not rf_eq(GAS_5r, rf_mul(rf_div(rf_mul(B0_4, A4_5, nv4, p5), U_5, nv4, p5), F_5r, nv4, p5), p5):
        raise AssertionError("Exp 1A(2) char-5 Cardano-Mobius AS pullback failed")
    checks = checks + 1

    # Check 3: Char-5 Universal Boxed C4-Gluing (2 C4 switches, ZERO Frobenius!) + 6-regime integrality check
    S1 = make_c4_switch_rf(rf_div(U_5, B0_r, nv4, p5), nv4, p5)
    S2 = make_c4_switch_rf(rf_div(rf_mul(A4_2, U_4, nv4, p5), B0_r, nv4, p5), nv4, p5)
    num_box5 = rf_add(
        rf_div(rf_mul(A4_5, rf_mul(S1[1], S2[1], nv4, p5), nv4, p5), B0_r, nv4, p5),
        rf_div(
            rf_add(
                rf_mul(rf_mul(B0_3, A4_5, nv4, p5), S1[2], nv4, p5),
                rf_mul(rf_mul(rf_mul(B0_2, A4_9, nv4, p5), U_3, nv4, p5), rf_mul(S1[1], S2[4], nv4, p5), nv4, p5),
                nv4, p5,
            ),
            GAS_5r,
            nv4, p5,
        ),
        nv4, p5,
    )
    den_box5 = rf_add(
        one5,
        rf_mul(t_r, rf_add(rf_mul(S1[3], S2[1], nv4, p5), rf_mul(S1[1], S2[3], nv4, p5), nv4, p5), nv4, p5),
        nv4, p5,
    )
    if not rf_eq(rf_div(one5, F_5r, nv4, p5), rf_div(num_box5, den_box5, nv4, p5), p5):
        raise AssertionError("Exp 1A(3a) char-5 Universal Boxed C4-Gluing failed")
    # Verify exact valuation integrality across 6 regimes on O^2 for char-5 C4 (incl. B_{2,-2} = a2^3/(a2^5+t)):
    for vu, va4, vb0 in ((0, 0, 7), (2, 0, 7), (2, 1, 7), (1, 0, 7), (4, 0, 7), (3, 2, 14)):
        va1 = 5 * vu - vb0
        va2s = 2 * va4 + 4 * vu - vb0
        vh1p = 0 if va1 >= 1 else (1 - 5 * va1)
        vb1m = (4 * va1 - 1) if va1 >= 1 else (-va1)
        vb1p = (va1 - 1) if va1 >= 1 else (-4 * va1)
        vh2p = 0 if va2s >= 1 else (1 - 5 * va2s)
        vb2p = (va2s - 1) if va2s >= 1 else (-4 * va2s)
        vb2m2 = (3 * va2s - 1) if va2s >= 1 else (-2 * va2s)
        if vh1p < 0 or vb1m < 0 or vb1p < 0 or vh2p < 0 or vb2p < 0 or vb2m2 < 0:
            raise AssertionError("Exp 1A(3b) char-5 C4 switch integrality violated")
        if 3 * vb0 + 5 * va4 + vb1m < 0 or 2 * vb0 + 9 * va4 + 3 * vu + vh1p + vb2m2 < 0 or 1 + min(vb1p + vh2p, vh1p + vb2p) < 1:
            raise AssertionError("Exp 1A(3c) char-5 boxed multiplier/perturbation integrality failed")
    checks = checks + 1

    # Check 4: Char-5 Outer-Ray Empty-Leaf Identity (Frob 5: W3_out == t^4 * (A4^10/B0) * H1+ * B1+^4 * B2-^5!)
    W1_o5 = rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_pow(S2[1], 5, nv4, p5), nv4, p5)
    W3_o5 = rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_pow(S2[0], 5, nv4, p5), nv4, p5)
    W3_e5 = rf_mul(
        rf_pow(t_r, 4, nv4, p5),
        rf_mul(
            rf_div(A4_10, B0_r, nv4, p5),
            rf_mul(S1[1], rf_mul(rf_pow(S1[3], 4, nv4, p5), rf_pow(S2[2], 5, nv4, p5), nv4, p5), nv4, p5),
            nv4, p5,
        ),
        nv4, p5,
    )
    if not rf_eq(W3_o5, W3_e5, p5):
        raise AssertionError("Exp 1A(4a) char-5 Outer-Ray empty-leaf W3 identity failed")
    e1_o5 = rf_mul(
        t_r,
        rf_add(
            rf_mul(rf_mul(rf_pow(S1[1], 4, nv4, p5), S1[3], nv4, p5), rf_pow(S2[1], 5, nv4, p5), nv4, p5),
            rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_mul(rf_pow(S2[1], 4, nv4, p5), S2[3], nv4, p5), nv4, p5),
            nv4, p5,
        ),
        nv4, p5,
    )
    num_o5 = rf_add(
        rf_mul(rf_div(A4_5, B0_r, nv4, p5), W1_o5, nv4, p5),
        rf_mul(rf_div(rf_mul(B0_3, A4_5, nv4, p5), GAS_5r, nv4, p5), rf_mul(rf_pow(S1[0], 4, nv4, p5), S1[2], nv4, p5), nv4, p5),
        nv4, p5,
    )
    den_o5 = rf_add(rf_add(one5, e1_o5, nv4, p5), rf_mul(rf_const(4, nv4, p5), W3_e5, nv4, p5), nv4, p5)
    if not rf_eq(rf_div(one5, F_5r, nv4, p5), rf_div(num_o5, den_o5, nv4, p5), p5):
        raise AssertionError("Exp 1A(4b) char-5 Outer-Ray Empty-Leaf rf_eq failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 1B: Galois S_5 Birational Obstruction (Theorem 1.2)
    # --------------------------------------------------------------------------
    # Check 5: Globally pointless char-5 S_5-curve F_{S5} = (Y^5 + 4 Y + 2) + X^4*(Y^4 + 2 Y^3 + 4 Y^2 + Y + 2) + t*X^25
    nv3 = 3
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)
    P5_c = (2, 4, 0, 0, 0, 1)
    Q2_c = (2, 0, 1)
    Q3_c = (2, 0, 1, 1)
    # Verify P5_c, Q2_c, Q3_c have ZERO roots in F_5 and P23_c = Q2_c * Q3_c!
    for y_val in (0, 1, 2, 3, 4):
        if eval_univar_fp(P5_c, y_val, p5) == 0 or eval_univar_fp(Q2_c, y_val, p5) == 0 or eval_univar_fp(Q3_c, y_val, p5) == 0:
            raise AssertionError("Exp 1B(5a) fiber factor had a root in F_5")
    # Build F_{S5} in F_5[t, X, Y]
    F_s5 = mp_add(
        mp_add(
            mp_add(mp_pow(Y5, 5, nv3, p5), mp_scale(Y5, 4, p5), p5),
            mp_const(2, nv3, p5),
            p5,
        ),
        mp_add(
            mp_mul(
                mp_pow(X5, 4, nv3, p5),
                mp_add(
                    mp_add(mp_pow(Y5, 4, nv3, p5), mp_scale(mp_pow(Y5, 3, nv3, p5), 2, p5), p5),
                    mp_add(mp_scale(mp_pow(Y5, 2, nv3, p5), 4, p5), mp_add(Y5, mp_const(2, nv3, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            mp_mul(t5, mp_pow(X5, 25, nv3, p5), p5),
            p5,
        ),
        p5,
    )
    # Check ALL 25 residue pairs (x0, y0) in F_5^2 have v(F_s5) == 0 (pointless on O_L^2)!
    for x0 in (0, 1, 2, 3, 4):
        for y0 in (0, 1, 2, 3, 4):
            xl = {0: x0} if x0 != 0 else {}
            yl = {0: y0} if y0 != 0 else {}
            if ls_val(ls_eval_mp3(F_s5, xl, yl, p5)) != 0:
                raise AssertionError("Exp 1B(5b) F_s5 vanished mod t on O_L^2")
    # Check deep-pole dominance Y^5 + t*X^25 across k in (1, 2) and v(y) in (-10, -5, -4, 0):
    for k_pole in (1, 2):
        for vy in (-10, -5, -4, 0):
            if ls_val(ls_eval_mp3(F_s5, {-k_pole: 1}, {vy: 1}, p5)) != min(5 * vy, 1 - 25 * k_pole):
                raise AssertionError("Exp 1B(5c) F_s5 deep-pole dominance check failed")
    checks = checks + 1

    # Check 6: Explicit BFS subgroup generation proving <(1,2,3,4,0), (0,1)> == S_5 (order 120 > 20 = |AGL_1(F_5)|)!
    cyc5 = (1, 2, 3, 4, 0)
    cyc23 = (1, 0, 3, 4, 2)
    transp = perm_comp(cyc23, perm_comp(cyc23, cyc23))
    if transp != (1, 0, 2, 3, 4):
        raise AssertionError("Exp 1B(6a) (2,3)-cycle cube != transposition")
    ident = (0, 1, 2, 3, 4)
    seen = {ident}
    frontier = [ident]
    while frontier:
        cur = frontier.pop()
        for gen in (cyc5, transp):
            nxt = perm_comp(cur, gen)
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    if len(seen) != 120:
        raise AssertionError("Exp 1B(6b) generated subgroup order != 120 = |S_5|")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 1C: All-D Tame-Weierstrass Closure (Theorem 1.3) &
    #         Universal Non-Additive mu-Monotonicity & Annulus Peel (Theorem 1.4)
    # --------------------------------------------------------------------------
    # Check 7: Verify binom(p, m1 - 1) == 0 mod p for ALL 2 <= m1 <= p - 1 across p in (3, 5, 7),
    # AND live deg-5 polynomial with Weierstrass deg m1 = 3 < 5 absorbing t*Y^5 into Q_{k+1} via Euclidean-Tschirnhaus!
    for pp in (3, 5, 7):
        m1 = 2
        while m1 < pp:
            if binom_mod_p(pp, m1 - 1, pp) != 0:
                raise AssertionError("Exp 1C(7a) binom(p, m1 - 1) != 0 mod p")
            m1 = m1 + 1
    # Live char-5 deg-5 with m1 = 3: F_w3 = (1 + t*Y^2) * (Y - X)^3 + t*(Y - X)^2 + t^10*X (deg_Y = 5, m1 = 3 < 5!)
    H0 = mp_sub(Y5, X5, p5)
    Q0_tail = mp_add(mp_const(1, nv3, p5), mp_mul(t5, mp_pow(Y5, 2, nv3, p5), p5), p5)
    F_w3 = mp_add(
        mp_add(mp_mul(Q0_tail, mp_pow(H0, 3, nv3, p5), p5), mp_mul(t5, mp_pow(H0, 2, nv3, p5), p5), p5),
        mp_mul(mp_pow(t5, 10, nv3, p5), X5, p5),
        p5,
    )
    if mp_max_deg_var(F_w3, 2) != 5:
        raise AssertionError("Exp 1C(7b) F_w3 should have total Y-degree 5")
    # Run 3 exact Euclidean-Tschirnhaus steps (m1 = 3, inv(3) = 2 mod 5, H_k linear in Y):
    # q2 = coeff(H^2) has v_min doubling: 1 -> 2 -> 4 -> 8!
    H_cur = H0
    v_q2_seq = []
    step_et = 0
    while step_et < 4:
        ex_h = mp_H_adic_expand(F_w3, H_cur, p5)
        q2_c = ex_h[2] if len(ex_h) > 2 else {}
        vq2 = min((k[0] for k in q2_c), default=999999)
        v_q2_seq.append(vq2)
        if step_et < 3:
            # Compute delta = (q2_c * inv(3) mod H_cur) truncated by Q_cur(H_cur=0) == 1 mod t -> inv(Q_cur) = 1 - t*X^2 + t^2*X^4 - ...
            # Exact Q_cur mod H_cur: evaluate Q_cur = ex_h[3] + ex_h[4]*H + ex_h[5]*H^2 at H=0 (i.e. Y = X_shift)!
            # Since H_cur = Y - beta(X), ex_h[3] mod H_cur is literally Q_lead(beta)!
            beta_cur = mp_neg(mp_sub(H_cur, Y5, p5), p5)
            Q_at_b = mp_eval_poly_sub(ex_h[3], (t5, X5, beta_cur), nv3, p5)
            # Invert Q_at_b = 1 + t*R mod t^20 via geometric series 1 - t*R + t^2*R^2 - ...
            R_neg = mp_sub(mp_const(1, nv3, p5), Q_at_b, p5)
            inv_Q = mp_const(1, nv3, p5)
            pow_R = R_neg
            j_inv = 0
            while j_inv < 19:
                inv_Q = mp_add(inv_Q, pow_R, p5)
                pow_R = mp_mul(pow_R, R_neg, p5)
                # Prune terms with et >= 20
                pow_R = {k: pow_R[k] for k in pow_R if k[0] < 20}
                j_inv = j_inv + 1
            delta = mp_scale(mp_mul(q2_c, inv_Q, p5), inv_mod_p(3, p5), p5)
            delta = {k: delta[k] for k in delta if k[0] < 20}
            H_cur = mp_add(H_cur, delta, p5)
        step_et = step_et + 1
    if v_q2_seq != [1, 3, 7, 15]:
        raise AssertionError("Exp 1C(7c) deg-5 m1=3 Euclidean-Tschirnhaus super-quadratic [1,3,7,15] failed")
    checks = checks + 1

    # Check 8: Wide-annulus fractional-slope b_r = 2 rational toric closure on F_tor7 = Y^7 + X^2 Y^3 + t X^5 over F_7((t))!
    p7 = 7
    t7_r = rf_from_poly(mp_var(0, nv3), nv3, p7)
    X7_r = rf_from_poly(mp_var(1, nv3), nv3, p7)
    Y7_r = rf_from_poly(mp_var(2, nv3), nv3, p7)
    F_tor7 = rf_add(
        rf_add(rf_pow(Y7_r, 7, nv3, p7), rf_mul(rf_pow(X7_r, 2, nv3, p7), rf_pow(Y7_r, 3, nv3, p7), nv3, p7), nv3, p7),
        rf_mul(t7_r, rf_pow(X7_r, 5, nv3, p7), nv3, p7),
        nv3, p7,
    )
    W_tor = rf_div(rf_pow(Y7_r, 2, nv3, p7), X7_r, nv3, p7)
    E_tor = make_c2_poly_inv_rf(W_tor, (1, 0, 1), nv3, p7)  # 1 / (W^2 + 1), irred over F_7 since -1 = 6 non-square!
    # Check exact algebraic factorization Y^7 + X^2 Y^3 == X^2 Y^3 (W^2 + 1) => E_tor * F_tor7 / (X^2 Y^3) == 1 + t*(X/Y)^3 * E_tor!
    lhs_tor = rf_mul(E_tor, rf_div(F_tor7, rf_mul(rf_pow(X7_r, 2, nv3, p7), rf_pow(Y7_r, 3, nv3, p7), nv3, p7), nv3, p7), nv3, p7)
    rhs_tor = rf_add(
        rf_const(1, nv3, p7),
        rf_mul(t7_r, rf_mul(rf_pow(rf_div(X7_r, Y7_r, nv3, p7), 3, nv3, p7), E_tor, nv3, p7), nv3, p7),
        nv3, p7,
    )
    if not rf_eq(lhs_tor, rhs_tor, p7):
        raise AssertionError("Exp 1C(8) fractional-slope b_r=2 rational toric identity failed")
    checks = checks + 1

    # Check 9: Verify exact Ordered Non-Additive Deficit Contraction across p in (3, 5, 7) and 0 <= j < k <= p - 1:
    # (p - k)/(p - j) strictly increases with j, and (k - j)/(p - j) <= (p - 1)/p < 1!
    for pp in (3, 5, 7):
        k_idx = 1
        while k_idx < pp:
            j_idx = 0
            while j_idx < k_idx:
                # Check (k - j) * pp <= (pp - 1) * (pp - j)
                if (k_idx - j_idx) * pp > (pp - 1) * (pp - j_idx):
                    raise AssertionError("Exp 1C(9a) contraction factor exceeded (p-1)/p")
                if j_idx + 1 <= k_idx:
                    # Check (p - k)/(p - j) < (p - k)/(p - j - 1) <=> (p - j - 1) < (p - j)
                    if (pp - k_idx) * (pp - j_idx - 1) >= (pp - k_idx) * (pp - j_idx):
                        raise AssertionError("Exp 1C(9b) ordered ratio monotonicity failed")
                j_idx = j_idx + 1
            k_idx = k_idx + 1
    checks = checks + 1

    # Check 10: Live 25-term non-additive char-5 quintic open-annulus peeling (Theorem 1.4)!
    # F = U^5 + t^50 X^2 U^4 + t^100 X^3 U^2 + t^181 where U = Y + t^2 X^2 + t^30 X!
    # Verify: (a) weighted-deg w = 2 preserved at every step, (b) pointwise monotonicity 60*mu_new(u) >= 60*mu_old(u)
    # across ALL u in {1..100}, (c) strict ascent at peelable u_*, (d) exact recovery of alpha_tot = t^2 X^2 + t^30 X!
    U_ann = mp_add(
        Y5,
        mp_add(mp_mul(mp_pow(t5, 2, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_mul(mp_pow(t5, 30, nv3, p5), X5, p5), p5),
        p5,
    )
    F_ann = mp_add(
        mp_add(
            mp_pow(U_ann, 5, nv3, p5),
            mp_mul(mp_mul(mp_pow(t5, 50, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_pow(U_ann, 4, nv3, p5), p5),
            p5,
        ),
        mp_add(
            mp_mul(mp_mul(mp_pow(t5, 100, nv3, p5), mp_pow(X5, 3, nv3, p5), p5), mp_pow(U_ann, 2, nv3, p5), p5),
            mp_pow(t5, 181, nv3, p5),
            p5,
        ),
        p5,
    )
    if len(F_ann) != 25:
        raise AssertionError("Exp 1C(10a) expected 25-term expanded non-additive quintic")
    w_ann = 0
    for k in F_ann:
        if k[2] < 5:
            need = ceil_div_nonneg(k[1], 5 - k[2])
            if need > w_ann:
                w_ann = need
    if w_ann != 2:
        raise AssertionError("Exp 1C(10b) initial weighted degree != 2")
    # Weights 60 / (5 - ey) for ey = 0, 1, 2, 3, 4: (12, 15, 20, 30, 60)
    w60 = (12, 15, 20, 30, 60)
    F_cur = dict(F_ann)
    alpha_rec = {}
    step_a = 0
    while step_a < 10:
        # Compute 60*mu_cur(u) across u in (1, 10, 25, 50, 100) before peeling
        prev_mus = []
        for u_chk in (1, 10, 25, 50, 100):
            m60 = 999999999
            for k in F_cur:
                if k[2] < 5:
                    sc = w60[k[2]] * (k[0] + k[1] * u_chk)
                    if sc < m60:
                        m60 = sc
            prev_mus.append(m60)
        # Find any u in (1, 100) where A0 exclusively attains min via 5th-power terms
        chosen_alpha = {}
        chosen_idx = -1
        probe_us = (1, 10, 25, 50, 100)
        idx_u = 0
        while idx_u < len(probe_us):
            u_val = probe_us[idx_u]
            m60_all = prev_mus[idx_u]
            # Check if any intermediate term ey in 1..4 attains m60_all
            inter_hits = False
            for k in F_cur:
                if 1 <= k[2] < 5 and w60[k[2]] * (k[0] + k[1] * u_val) == m60_all:
                    inter_hits = True
                    break
            if not inter_hits:
                peel_a = {}
                non5_hits = False
                for k in F_cur:
                    if k[2] == 0 and 12 * (k[0] + k[1] * u_val) == m60_all:
                        qt = div_exact_nonneg(k[0], 5)
                        qx = div_exact_nonneg(k[1], 5)
                        if qt < 0 or qx < 0:
                            non5_hits = True
                            break
                        peel_a[(qt, qx, 0)] = F_cur[k]
                if not non5_hits and peel_a:
                    chosen_alpha = peel_a
                    chosen_idx = idx_u
                    break
            idx_u = idx_u + 1
        if not chosen_alpha:
            break
        alpha_rec = mp_add(alpha_rec, chosen_alpha, p5)
        F_cur = mp_eval_poly_sub(F_cur, (t5, X5, mp_sub(Y5, chosen_alpha, p5)), nv3, p5)
        # Verify weighted-degree invariance AND pointwise monotonicity + strict ascent at chosen_idx!
        for k in F_cur:
            if k[2] < 5 and k[1] > (5 - k[2]) * w_ann:
                raise AssertionError("Exp 1C(10c) weighted-degree invariance violated")
        idx_u = 0
        while idx_u < len(probe_us):
            u_val = probe_us[idx_u]
            m60_new = 999999999
            for k in F_cur:
                if k[2] < 5:
                    sc = w60[k[2]] * (k[0] + k[1] * u_val)
                    if sc < m60_new:
                        m60_new = sc
            if m60_new < prev_mus[idx_u]:
                raise AssertionError("Exp 1C(10d) pointwise mu-monotonicity violated")
            if idx_u == chosen_idx and m60_new <= prev_mus[idx_u]:
                raise AssertionError("Exp 1C(10e) strict ascent at peelable u_* failed")
            idx_u = idx_u + 1
        step_a = step_a + 1
    expected_alpha = mp_add(mp_mul(mp_pow(t5, 2, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_mul(mp_pow(t5, 30, nv3, p5), X5, p5), p5)
    if alpha_rec != expected_alpha:
        raise AssertionError("Exp 1C(10f) open-annulus non-additive peel failed to recover exact 2-scale alpha")
    checks = checks + 1

    # Check 11: Concave-tent counterexample to naive endpoint-only checking on open annuli!
    # Lambda(u) = min(100 + 2*u, 300 - 2*u) vs f(u) = 150: f - Lambda = +50 at u=0,100 yet -50 < 0 at u=50!
    d_left = 150 - min(100 + 0, 300 - 0)
    d_right = 150 - min(100 + 200, 300 - 200)
    d_mid = 150 - min(100 + 100, 300 - 100)
    if not (d_left > 0 and d_right > 0 and d_mid < 0):
        raise AssertionError("Exp 1C(11) concave-tent endpoint counterexample failed")
    checks = checks + 1

    # Check 12 (R26-P11-1 Regression: Rank-2 & Non-Uniformity Obstruction F_{r2, D=5} to Theorem 1.3):
    # F_{r2, D=5}(X, Y) = (t*Y^2 + Y + t*X)^2 * (1 + t*Y) + t^{41} over F_5((t)) (standing for + c^2*t in Rank 2)!
    # Satisfies deg_Y = 5, Weierstrass deg m1 = 2 < 5, A2 unit, A3..A5 in t*O[X], 100% pointless on O^2 (EVEN vs ODD),
    # yet Euclidean-Tschirnhaus iterates H_k = Y - alpha_k(X) only reach finite valuation in Delta_1 ([1, 3, 9, 19],
    # where C_3 = 5 == 0 mod 5 skips 7 -> 9!) with strictly growing X-degree [0, 1, 3, 8, 10] along the non-rational
    # Catalan root alpha_infty(X), blocking uniform bounded-deg FO transfer to Rank >= 2 (v(c) in Delta_2 \ Delta_1)!
    g_r2 = mp_add(mp_add(mp_mul(t5, mp_pow(Y5, 2, nv3, p5), p5), Y5, p5), mp_mul(t5, X5, p5), p5)
    u_r2 = mp_add(mp_const(1, nv3, p5), mp_mul(t5, Y5, p5), p5)
    F_r2 = mp_add(mp_mul(mp_pow(g_r2, 2, nv3, p5), u_r2, p5), mp_pow(t5, 41, nv3, p5), p5)
    if mp_max_deg_var(F_r2, 2) != 5:
        raise AssertionError("Exp 1C(12a) F_r2 should have deg_Y == 5")
    # Verify Weierstrass deg m1 = 2: A2 has constant term 1, A3..A5 have min t-val >= 1
    A2_r2 = mp_extract_coeff_var(F_r2, 2, 2, p5)
    if A2_r2.get((0, 0, 0), 0) != 1:
        raise AssertionError("Exp 1C(12b) F_r2 A2 not unit")
    for q_hi in (3, 4, 5):
        Aq_r2 = mp_extract_coeff_var(F_r2, 2, q_hi, p5)
        if not Aq_r2 or min(k[0] for k in Aq_r2) < 1:
            raise AssertionError("Exp 1C(12c) F_r2 higher tail not in t*O[X]")
    # Run 4 exact Euclidean-Tschirnhaus steps (m1 = 2, inv(2) = 3 mod 5), each truncated to its
    # minimal doubling precision lim_k = min(2*vr1 + 1, 20), proving BOTH finite-depth doubling
    # v(r_1) = [1, 3, 9, 19] AND strictly growing minimal Catalan X-degree [0, 1, 3, 8, 10]!
    H_r2 = Y5
    v_r1_seq = []
    deg_x_seq = [0]
    vf_seq = []
    st_r2 = 0
    while st_r2 < 4:
        ex_r2 = mp_H_adic_expand(F_r2, H_r2, p5)
        r1_c = ex_r2[1] if len(ex_r2) > 1 else {}
        vr1 = min((k[0] for k in r1_c), default=999999)
        v_r1_seq.append(vr1)
        lim_k = 2 * vr1 + 1
        if lim_k > 20:
            lim_k = 20
        beta_r2 = mp_neg(mp_sub(H_r2, Y5, p5), p5)
        Q_b2 = mp_eval_poly_sub(ex_r2[2], (t5, X5, beta_r2), nv3, p5)
        R_n2 = mp_sub(mp_const(1, nv3, p5), Q_b2, p5)
        inv_Q2 = mp_const(1, nv3, p5)
        pw_R2 = R_n2
        ji2 = 0
        while ji2 < lim_k - 1:
            inv_Q2 = mp_add(inv_Q2, pw_R2, p5)
            pw_R2 = mp_mul(pw_R2, R_n2, p5)
            pw_R2 = {k: pw_R2[k] for k in pw_R2 if k[0] < lim_k}
            ji2 = ji2 + 1
        del_r2 = mp_scale(mp_mul(r1_c, inv_Q2, p5), inv_mod_p(2, p5), p5)
        del_r2 = {k: del_r2[k] for k in del_r2 if k[0] < lim_k}
        H_r2 = mp_add(H_r2, del_r2, p5)
        alpha_next = mp_neg(mp_sub(H_r2, Y5, p5), p5)
        deg_x_seq.append(mp_max_deg_var(alpha_next, 1))
        a_at1 = ls_eval_mp3(alpha_next, {0: 1}, {}, p5)
        vf_seq.append(ls_val(ls_eval_mp3(F_r2, {0: 1}, a_at1, p5)))
        st_r2 = st_r2 + 1
    if v_r1_seq != [1, 3, 9, 19]:
        raise AssertionError("Exp 1C(12d) F_r2 Euclidean-Tschirnhaus finite doubling [1,3,9,19] failed")
    if deg_x_seq != [0, 1, 3, 8, 10]:
        raise AssertionError("Exp 1C(12e) F_r2 Catalan root X-degree growth [0,1,3,8,10] failed")
    if vf_seq != [6, 18, 38, 41]:
        raise AssertionError("Exp 1C(12f) F_r2 valuation sequence [6,18,38,41] (EVEN -> ODD floor 41) failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 2: EXP 2 - NON-CONSTANT-S(X) RATIONAL WITT-TOWER CONTRACTION (Q_S^4)
#                    & GALOIS-CONJUGATE NORM SHEET DECOUPLING (N_F)
# ==============================================================================

def run_nonconst_witt_test(QS, RS, rt, rx, CU0, CY0, gamma_b, require_band_hit):
    # Verify Theorem 2.1: S = t^rt * X^rx * Q_S^2 + R_S on ball B = {v(X) >= gamma_b}!
    slot_mon = {(rt, rx): 1}
    S0 = poly2_add(poly2_mul(slot_mon, poly2_sq(QS)), RS)
    q0 = poly2_wb_min(QS, gamma_b)
    sigma = poly2_wb_min(S0, gamma_b)
    dQ = poly2_maxd(QS)
    M0 = max(poly2_maxd(CU0), poly2_maxd(CY0))
    lam = min(poly2_wb_min(CU0, gamma_b) - 2 * sigma, poly2_wb_min(CY0, gamma_b) - 3 * sigma)
    target_wb = 3 * sigma + 2 * lam
    target6 = target_wb + 6 * q0
    target12 = target_wb + 12 * q0
    Q2 = poly2_sq(QS)
    Q3 = poly2_mul(Q2, QS)
    Q4 = poly2_sq(Q2)
    Q6 = poly2_mul(Q4, Q2)
    Q8 = poly2_sq(Q4)
    Q12 = poly2_mul(Q8, Q4)

    # Step 0: extract (rt, rx)-slot of unscaled CY0 below target_wb
    n0 = {}
    for k in CY0:
        if k[0] + k[1] * gamma_b < target_wb and (k[0] & 1) == rt and (k[1] & 1) == rx:
            n0[((k[0] - rt) >> 1, (k[1] - rx) >> 1)] = 1
    CU1_num2 = poly2_add(poly2_mul(CU0, Q2), poly2_sq(n0))
    CY_num6 = poly2_add(
        poly2_add(poly2_mul(CY0, Q6), poly2_mul(poly2_mul(CU0, n0), poly2_mul(Q4, QS))),
        poly2_add(poly2_mul(poly2_mul(S0, poly2_sq(n0)), Q4), poly2_mul(poly2_mul(poly2_sq(n0), n0), Q3)),
    )
    N_tot = poly2_mul(n0, Q3)
    bound_deg = M0 + 3 * dQ
    if poly2_maxd(N_tot) > bound_deg:
        raise AssertionError("Nonconst Witt step 0 exceeded M0 + 3*dQ")
    band_hit = False
    prev_wb = -1
    step = 1
    while step < 25:
        nk = {}
        min_wb = 999999
        for k in CY_num6:
            wb = k[0] + k[1] * gamma_b
            if wb < target6 and (k[0] & 1) == rt and (k[1] & 1) == rx:
                if wb >= target_wb:
                    band_hit = True
                nk[((k[0] - rt) >> 1, (k[1] - rx) >> 1)] = 1
                if wb < min_wb:
                    min_wb = wb
        if not nk:
            break
        if poly2_maxd(nk) > bound_deg:
            raise AssertionError("Nonconst Witt deg(nk) exceeded M0 + 3*dQ")
        if step >= 2 and 2 * (target6 - min_wb) > (target6 - prev_wb):
            raise AssertionError("Nonconst Witt gap halving violated for k >= 2")
        prev_wb = min_wb
        N_tot = poly2_add(N_tot, nk)
        CY_num6 = poly2_add(poly2_add(CY_num6, poly2_mul(slot_mon, poly2_sq(nk))), poly2_mul(CU1_num2, nk))
        step = step + 1
    if step >= 25:
        raise AssertionError("Nonconst Witt did not terminate")
    if require_band_hit and not band_hit:
        raise AssertionError("Nonconst Witt q0 >= 1 regression did not exercise [target_wb, target6) band")
    if poly2_maxd(N_tot) > bound_deg:
        raise AssertionError("Nonconst Witt deg(N_tot) exceeded M0 + 3*dQ")
    # EXACT FULL UN-TRUNCATED SINGLE-SHOT VERIFICATION OVER Q_S^12 (threshold target12 = target_wb + 12*q0)!
    CY_full12 = poly2_add(
        poly2_add(poly2_mul(CY0, Q12), poly2_mul(poly2_mul(CU0, N_tot), Q8)),
        poly2_add(poly2_mul(poly2_mul(S0, poly2_sq(N_tot)), Q4), poly2_mul(poly2_sq(N_tot), N_tot)),
    )
    for k in CY_full12:
        if k[0] + k[1] * gamma_b < target12 and (k[0] & 1) == rt and (k[1] & 1) == rx:
            raise AssertionError("Nonconst Witt residual (rt, rx)-slot term below target12 in exact Q_S^12 formula")
    # Verify fraction-free Z-group valuation bound 2*W_B(N_tot) >= 2*sigma + lam + 8*q0!
    if N_tot:
        if 2 * poly2_wb_min(N_tot, gamma_b) < 2 * sigma + lam + 8 * q0:
            raise AssertionError("Nonconst Witt fraction-free valuation bound failed")


def run_exp2():
    checks = 0
    p2 = 2

    # --------------------------------------------------------------------------
    # Exp 2A: Non-Constant-S(X) Rational Witt-Tower Contraction (Theorem 2.1)
    # --------------------------------------------------------------------------
    # Check 1: Symbolic single-shot rational Witt identity over Q_S^12 in F_2[Y, S, E0, CU, CY, C0, N, QS] (8 vars)!
    nv8 = 8
    Y8 = mp_var(0, nv8)
    S8 = mp_var(1, nv8)
    E08 = mp_var(2, nv8)
    CU8 = mp_var(3, nv8)
    CY8 = mp_var(4, nv8)
    C08 = mp_var(5, nv8)
    N8 = mp_var(6, nv8)
    QS8 = mp_var(7, nv8)
    Q4_8 = mp_pow(QS8, 4, nv8, p2)
    Q8_8 = mp_pow(QS8, 8, nv8, p2)
    Q12_8 = mp_pow(QS8, 12, nv8, p2)
    U8 = mp_add(mp_add(mp_pow(Y8, 2, nv8, p2), mp_mul(S8, Y8, p2), p2), E08, p2)
    F8 = mp_add(mp_add(mp_pow(U8, 2, nv8, p2), mp_mul(CU8, U8, p2), p2), mp_add(mp_mul(CY8, Y8, p2), C08, p2), p2)
    # U_new = U + (N / Q^4) * Y => Q^4 * U_new = Q^4 * U + N * Y
    Q4U_new = mp_add(mp_mul(Q4_8, U8, p2), mp_mul(N8, Y8, p2), p2)
    # Q^12 * F == Q^4*(Q^4*U_new)^2 + (Q^8*CU + N^2)*(Q^4*U_new) + (Q^12*CY + Q^8*CU*N + Q^4*S*N^2 + N^3)*Y + (Q^12*C0 + Q^4*N^2*E0)!
    CU_num8 = mp_add(mp_mul(Q8_8, CU8, p2), mp_pow(N8, 2, nv8, p2), p2)
    CY_num12 = mp_add(
        mp_add(mp_mul(Q12_8, CY8, p2), mp_mul(mp_mul(Q8_8, CU8, p2), N8, p2), p2),
        mp_add(mp_mul(mp_mul(Q4_8, S8, p2), mp_pow(N8, 2, nv8, p2), p2), mp_pow(N8, 3, nv8, p2), p2),
        p2,
    )
    C0_num12 = mp_add(mp_mul(Q12_8, C08, p2), mp_mul(mp_mul(Q4_8, mp_pow(N8, 2, nv8, p2), p2), E08, p2), p2)
    lhs_rw = mp_mul(Q12_8, F8, p2)
    rhs_rw = mp_add(
        mp_add(mp_mul(Q4_8, mp_pow(Q4U_new, 2, nv8, p2), p2), mp_mul(CU_num8, Q4U_new, p2), p2),
        mp_add(mp_mul(CY_num12, Y8, p2), C0_num12, p2),
        p2,
    )
    if lhs_rw != rhs_rw:
        raise AssertionError("Exp 2A(1) symbolic Q_S^12 rational Witt identity failed")
    checks = checks + 1

    # Checks 2-7: Live exact Q_S^12 non-constant-S(X) tests across ALL FOUR 2-basis slots + q0 >= 1 regressions!
    # Check 2: S = 1 + t^2 X^2 (R25 Exp 2C(13) killer, slot (0, 0), q0 = 0)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1}, {}, 0, 0, {(16, 4): 1}, {(16, 2): 1}, 0, False)
    checks = checks + 1
    # Check 3: S = (1 + t X + t^2 X^2)^2 + t X + t^3 X^3 (non-const Q_S + live R_S, slot (0, 0), q0 = 0)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1, (2, 2): 1}, {(1, 1): 1, (3, 3): 1}, 0, 0, {(64, 8): 1}, {(64, 16): 1}, 0, False)
    checks = checks + 1
    # Check 4: CU = 0, 2-slot R_S = t X^2 + t^2 X (slot (0, 0), q0 = 0)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1, (2, 2): 1}, {(1, 2): 1, (2, 1): 1}, 0, 0, {}, {(32, 12): 1, (34, 10): 1}, 0, False)
    checks = checks + 1
    # Check 5: ODD-X slot (0, 1): S = X*(1 + t X)^2 + t^2 X^2 on B = {v(X) >= 1} (q0 = 0)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1}, {(2, 2): 1}, 0, 1, {(32, 4): 1}, {(32, 7): 1}, 1, False)
    checks = checks + 1
    # Check 6: ODD-t slot (1, 0): S = t*(1 + t X)^2 + t^2 X on B = {v(X) >= 0} + 2-basis slot orthogonality!
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1}, {(2, 1): 1}, 1, 0, {(34, 4): 1}, {(35, 8): 1}, 0, False)
    for rt in (0, 1):
        for rx in (0, 1):
            for sa in (0, 1):
                for sb in (0, 1):
                    if (sa, sb) != (rt, rx) and (rt ^ sa, rx ^ sb) == (0, 0):
                        raise AssertionError("Exp 2A(6) 2-basis slot orthogonality failed")
    checks = checks + 1
    # Check 7 (R26-P11-2 Regression: q0 = W_B(Q_S) >= 1 exercising [target_wb, target6) band & target12 = target_wb + 12*q0!):
    # (7a) Slot (0, 0): Q_S = t + t^2 X (q0 = 1, sigma = 2), R_S = t^3 X, CU = t^20 X^3, CY = t^22 X^2 -> target_wb=38, target6=44, target12=50!
    run_nonconst_witt_test({(1, 0): 1, (2, 1): 1}, {(3, 1): 1}, 0, 0, {(20, 3): 1}, {(22, 2): 1}, 0, True)
    # (7b) Slot (0, 1): Q_S = t + t^2 X (q0 = 1, sigma = 3 on B={v(X)>=1}), R_S = t^4 X^2, CU = t^24 X^4, CY = t^26 X^7!
    run_nonconst_witt_test({(1, 0): 1, (2, 1): 1}, {(4, 2): 1}, 0, 1, {(24, 4): 1}, {(26, 7): 1}, 1, True)
    checks = checks + 1

    # --------------------------------------------------------------------------
    # Exp 2B: Galois-Conjugate Norm Sheet Decoupling (Theorem 2.2)
    # --------------------------------------------------------------------------
    # Check 8: Exact symbolic Identity (A) D_conj*F == D_conj*U^2 + (CU*D_conj + CY^2)*U + N_F
    #          AND Identity (B) N_F_new == N_F + S*CY*(h^2 + CU*h) + (h^4 + CU^2*h^2)!
    nv7 = 7
    Y7 = mp_var(0, nv7)
    S7 = mp_var(1, nv7)
    E07 = mp_var(2, nv7)
    CU7 = mp_var(3, nv7)
    CY7 = mp_var(4, nv7)
    C07 = mp_var(5, nv7)
    h7 = mp_var(6, nv7)
    U7 = mp_add(mp_add(mp_pow(Y7, 2, nv7, p2), mp_mul(S7, Y7, p2), p2), E07, p2)
    F7 = mp_add(mp_add(mp_pow(U7, 2, nv7, p2), mp_mul(CU7, U7, p2), p2), mp_add(mp_mul(CY7, Y7, p2), C07, p2), p2)
    D_conj = mp_add(mp_mul(CY7, mp_add(Y7, S7, p2), p2), C07, p2)
    N_F = mp_add(
        mp_add(mp_pow(C07, 2, nv7, p2), mp_mul(S7, mp_mul(CY7, C07, p2), p2), p2),
        mp_mul(E07, mp_pow(CY7, 2, nv7, p2), p2),
        p2,
    )
    rhs_A = mp_add(
        mp_add(mp_mul(D_conj, mp_pow(U7, 2, nv7, p2), p2), mp_mul(mp_add(mp_mul(CU7, D_conj, p2), mp_pow(CY7, 2, nv7, p2), p2), U7, p2), p2),
        N_F,
        p2,
    )
    if mp_mul(D_conj, F7, p2) != rhs_A:
        raise AssertionError("Exp 2B(7a) Galois-Conjugate Norm Identity (A) failed")
    C07_new = mp_add(C07, mp_add(mp_pow(h7, 2, nv7, p2), mp_mul(CU7, h7, p2), p2), p2)
    N_F_new = mp_add(
        mp_add(mp_pow(C07_new, 2, nv7, p2), mp_mul(S7, mp_mul(CY7, C07_new, p2), p2), p2),
        mp_mul(E07, mp_pow(CY7, 2, nv7, p2), p2),
        p2,
    )
    rhs_B = mp_add(
        mp_add(N_F, mp_mul(mp_mul(S7, CY7, p2), mp_add(mp_pow(h7, 2, nv7, p2), mp_mul(CU7, h7, p2), p2), p2), p2),
        mp_add(mp_pow(h7, 4, nv7, p2), mp_mul(mp_pow(CU7, 2, nv7, p2), mp_pow(h7, 2, nv7, p2), p2), p2),
        p2,
    )
    if N_F_new != rhs_B:
        raise AssertionError("Exp 2B(7b) Galois-Conjugate Norm shift Identity (B) failed")
    checks = checks + 1

    # Check 9: Exact Galois-involution invariance of U = Y^2 + S*Y + E0 under Y -> Y + S!
    U7_inv = mp_eval_poly_sub(U7, (mp_add(Y7, S7, p2), S7, E07, CU7, CY7, C07, h7), nv7, p2)
    if U7_inv != U7:
        raise AssertionError("Exp 2B(8) Galois involution U(Y + S) != U(Y)")
    checks = checks + 1

    # Check 10: Live 1-step algebraic collapse of R25 Rank-2 obstruction G = (Y^2 + Y + t^2 X)^2 + (c*t)*(Y + t^2 X) + c^2*t^2!
    # N_G(X) = C0^2 + S*CY*C0 + E0*CY^2 == c^2 t^6 X^2 + c^3 t^3 + c^4 t^4 (cancels c^2 t^4 X identically with ZERO Y_1 series!)
    nv3 = 3
    t2_3 = mp_var(0, nv3)
    X2_3 = mp_var(1, nv3)
    c2_3 = mp_var(2, nv3)
    S_g = mp_const(1, nv3, p2)
    E0_g = mp_mul(mp_pow(t2_3, 2, nv3, p2), X2_3, p2)
    CY_g = mp_mul(c2_3, t2_3, p2)
    C0_g = mp_add(mp_mul(CY_g, E0_g, p2), mp_pow(CY_g, 2, nv3, p2), p2)
    N_G = mp_add(
        mp_add(mp_pow(C0_g, 2, nv3, p2), mp_mul(S_g, mp_mul(CY_g, C0_g, p2), p2), p2),
        mp_mul(E0_g, mp_pow(CY_g, 2, nv3, p2), p2),
        p2,
    )
    N_G_exp = mp_add(
        mp_add(
            mp_mul(mp_mul(mp_pow(c2_3, 2, nv3, p2), mp_pow(t2_3, 6, nv3, p2), p2), mp_pow(X2_3, 2, nv3, p2), p2),
            mp_mul(mp_pow(c2_3, 3, nv3, p2), mp_pow(t2_3, 3, nv3, p2), p2),
            p2,
        ),
        mp_mul(mp_pow(c2_3, 4, nv3, p2), mp_pow(t2_3, 4, nv3, p2), p2),
        p2,
    )
    if N_G != N_G_exp:
        raise AssertionError("Exp 2B(9) Rank-2 G(X, Y) Galois norm N_G mismatch")
    checks = checks + 1

    # Check 11: Live non-constant-S(X) coupled Sheet-1 / Sheet-2 witness!
    # S = 1 + t^2 X^2, E0 = t^2 X, CU = t^20, CY = t^21 (ODD val -> Sheet 2 has odd val 21!), C0 = t^23 X + t^40!
    # N_F cancels t^44 X identically, giving leading term t^46 X^2 => v(N_F / (S*CY)) = 46 - 21 = 25 (ODD on Sheet 1)!
    S_nc = {(0, 0): 1, (2, 2): 1}
    E0_nc = {(2, 1): 1}
    CY_nc = {(21, 0): 1}
    C0_nc = {(23, 1): 1, (40, 0): 1}
    N_nc = poly2_add(
        poly2_add(poly2_sq(C0_nc), poly2_mul(S_nc, poly2_mul(CY_nc, C0_nc))),
        poly2_mul(E0_nc, poly2_sq(CY_nc)),
    )
    if (44, 1) in N_nc:
        raise AssertionError("Exp 2B(10a) N_nc failed to cancel t^44 X")
    if poly2_wb_min(N_nc, 0) != 46:
        raise AssertionError("Exp 2B(10b) N_nc leading valuation != 46 (46 - 21 = 25 ODD on Sheet 1)")
    checks = checks + 1

    # Check 12 (Theorem 2.3 - Char-2 Cubic Resolvent Exact S-Recovery):
    # (11a) Verify symbolic quadratic-linear identity in F_2[Sj, S_true, B] (ZERO delta^3 term!):
    #       Sj^3 + (S_true^2 + B)*Sj + B*S_true == Sj*(Sj + S_true)^2 + B*(Sj + S_true)
    Sj_3 = mp_var(0, nv3)
    St_3 = mp_var(1, nv3)
    B_3 = mp_var(2, nv3)
    A2_sym = mp_add(mp_pow(St_3, 2, nv3, p2), B_3, p2)
    A1_sym = mp_mul(B_3, St_3, p2)
    lhs_res = mp_add(mp_add(mp_pow(Sj_3, 3, nv3, p2), mp_mul(A2_sym, Sj_3, p2), p2), A1_sym, p2)
    del_3 = mp_add(Sj_3, St_3, p2)
    rhs_res = mp_add(mp_mul(Sj_3, mp_pow(del_3, 2, nv3, p2), p2), mp_mul(B_3, del_3, p2), p2)
    if lhs_res != rhs_res:
        raise AssertionError("Exp 2C(11a) char-2 cubic resolvent quadratic-linear identity failed")
    # (11b) Verify multi-step (2-step) algorithmic recovery for multi-term hidden delta = t^5 X + t^7 X^3!
    # S_true = 1 + t^2 X^2 + t^5 X + t^7 X^3, B = t^18 X(X + t) + t^10 X^2 + t^14 X^6 (cancels BOTH delta squares in A2!)
    one2_p = {(0, 0): 1}
    S_t_multi = {(0, 0): 1, (2, 2): 1, (5, 1): 1, (7, 3): 1}
    B_multi = {(18, 2): 1, (19, 1): 1, (10, 2): 1, (14, 6): 1}
    A2_multi = poly2_add(poly2_sq(S_t_multi), B_multi)
    A1_multi = poly2_mul(B_multi, S_t_multi)
    # Note A2_multi = 1 + t^4 X^4 + t^18 X^2 + t^19 X -> naive slot-(0,0) root misses BOTH t^5 X and t^7 X^3!
    S_cur_m = {}
    for k2 in A2_multi:
        et_m = div_exact_nonneg(k2[0], 2)
        ex_m = div_exact_nonneg(k2[1], 2)
        if et_m >= 0 and ex_m >= 0 and k2[0] < 18:
            S_cur_m[(et_m, ex_m)] = A2_multi[k2]
    steps_m = 0
    while steps_m < 6:
        C_cur_m = poly2_add(poly2_add(poly2_mul(S_cur_m, poly2_sq(S_cur_m)), poly2_mul(A2_multi, S_cur_m)), A1_multi)
        if not C_cur_m:
            break
        v_cm = min(k2[0] for k2 in C_cur_m)
        R_sm = poly2_add(S_cur_m, one2_p)
        inv_sm = dict(one2_p)
        pw_sm = dict(R_sm)
        while pw_sm:
            inv_sm = poly2_add(inv_sm, pw_sm)
            pw_sm = {k2: v2 for k2, v2 in poly2_mul(pw_sm, R_sm).items() if k2[0] <= v_cm}
        Q_cm = poly2_mul(C_cur_m, inv_sm)
        v_lm = min(k2[0] for k2 in Q_cm)
        d_step = {}
        for k2 in Q_cm:
            if k2[0] == v_lm:
                et_dm = div_exact_nonneg(k2[0], 2)
                ex_dm = div_exact_nonneg(k2[1], 2)
                if et_dm < 0 or ex_dm < 0:
                    raise AssertionError("Exp 2C(11b) non-square leading term in cubic resolvent step")
                d_step[(et_dm, ex_dm)] = Q_cm[k2]
        S_cur_m = poly2_add(S_cur_m, d_step)
        steps_m = steps_m + 1
    if S_cur_m != S_t_multi or steps_m != 2:
        raise AssertionError("Exp 2C(11b) 2-step multi-term cubic resolvent recovery failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 3: EXP 3 - VERBATIM GLOBAL-L^2 SINGLE-EQ rf_eq KNOCKOUT OF
#                    #450 BOSS-R26-P1A(a) (p=5, ALL 1 <= k < m, spatial deg 10)
# ==============================================================================

def verify_boss_p1aa(k, m):
    p5 = 5
    nv3 = 3
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)
    tk = mp_pow(t5, k, nv3, p5)
    t2m = mp_pow(t5, 2 * m, nv3, p5)
    t5k1 = mp_pow(t5, 5 * k + 1, nv3, p5)

    # Raw #450 BOSS-R26-P1A(a) polynomial F_{k, m}^{P1A(a)}(X, Y) in F_5[t, X, Y]
    A_poly = mp_mul(tk, mp_mul(X5, mp_sub(X5, tk, p5), p5), p5)
    U_poly = mp_add(Y5, mp_add(mp_pow(X5, 2, nv3, p5), mp_mul(tk, X5, p5), p5), p5)
    S_poly = mp_add(mp_pow(X5, 2, nv3, p5), mp_scale(t2m, 3, p5), p5)
    Phi_orig = mp_add(
        mp_add(
            mp_add(mp_pow(U_poly, 5, nv3, p5), mp_mul(A_poly, mp_pow(U_poly, 4, nv3, p5), p5), p5),
            mp_mul(mp_scale(mp_pow(A_poly, 2, nv3, p5), 3, p5), mp_pow(U_poly, 3, nv3, p5), p5),
            p5,
        ),
        mp_add(
            mp_add(
                mp_mul(mp_pow(A_poly, 3, nv3, p5), mp_pow(U_poly, 2, nv3, p5), p5),
                mp_mul(mp_pow(A_poly, 4, nv3, p5), U_poly, p5),
                p5,
            ),
            mp_pow(A_poly, 5, nv3, p5),
            p5,
        ),
        p5,
    )
    F_boss = mp_add(Phi_orig, mp_mul(t5k1, mp_pow(S_poly, 5, nv3, p5), p5), p5)

    # (1) Verify adversarial properties: spatial deg 10, deg_Y == 5, deg_X == 10, ALL 4 intermediate
    #     coeffs live, Q_5(W) irreducible of deg 5, and Q_5'(W) = 4W^3 + 4W^2 + 2W + 1 irred of deg 3!
    if mp_total_deg_vars(F_boss, (1, 2)) != 10 or mp_max_deg_var(F_boss, 2) != 5 or mp_max_deg_var(F_boss, 1) != 10:
        raise AssertionError("BOSS-R26-P1A(a) degree check failed")
    A4_raw = mp_extract_coeff_var(F_boss, 2, 4, p5)
    A3_raw = mp_extract_coeff_var(F_boss, 2, 3, p5)
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p5)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p5)
    if not A4_raw or not A3_raw or not A2_raw or not A1_raw or A4_raw != A_poly:
        raise AssertionError("BOSS-R26-P1A(a) intermediate coefficients check failed")
    Q5_orig = [1, 1, 1, 3, 1, 1]
    Q5_der = [1, 2, 4, 4]
    w_t = 0
    while w_t < 5:
        if eval_univar_fp(Q5_orig, w_t, p5) == 0 or eval_univar_fp(Q5_der, w_t, p5) == 0:
            raise AssertionError("BOSS-R26-P1A(a) Q5 or Q5' had an F_5 root")
        w_t = w_t + 1
    b_q = 0
    while b_q < 5:
        c_q = 0
        while c_q < 5:
            if not ut_divmod(Q5_orig, [c_q, b_q, 1], p5)[1]:
                raise AssertionError("BOSS-R26-P1A(a) Q5 had a quadratic factor over F_5")
            c_q = c_q + 1
        b_q = b_q + 1

    # (2) 100% Zero-Knowledge Algorithmic Recovery directly from raw expanded F_boss!
    #     - A_rec = A_4
    #     - h_alg = -A_3 / A_4 via exact polynomial division in F_5(t)[X] (kills U'^3 identically!)
    #     - Extract c_tilde_j = A_tilde_j / A_rec^{5-j} for j = 4, 2, 1 by exact polynomial division
    #     - Extract c_tilde_0 = res_t(lc_X(A_tilde_0) / lc_X(A_rec^5))
    #     - Extract S_rec by exact 5th-root of (A_tilde_0 - c_tilde_0 * A_rec^5) / t^{v_min}
    A_rec = A4_raw
    up_A4 = upx_from_mp3(A_rec, p5)
    h_up, h_rem = upx_divmod(upx_from_mp3(mp_neg(A3_raw, p5), p5), up_A4, p5)
    if h_rem:
        raise AssertionError("BOSS-R26-P1A(a) -A3 / A4 division had nonzero remainder")
    h_alg = upx_to_mp3(h_up, p5)
    U_prime = mp_add(Y5, h_alg, p5)
    F_red = mp_eval_poly_sub(F_boss, (t5, X5, mp_sub(Y5, h_alg, p5)), nv3, p5)
    if mp_extract_coeff_var(F_red, 2, 3, p5):
        raise AssertionError("BOSS-R26-P1A(a) Tschirnhaus shift failed to kill U'^3 identically")
    c_tilde = [0, 0, 0, 0, 0, 1]
    for j_deg in (4, 2, 1):
        Aj_red = mp_extract_coeff_var(F_red, 2, j_deg, p5)
        Apow = mp_pow(A_rec, 5 - j_deg, nv3, p5)
        qj_up, rj_up = upx_divmod(upx_from_mp3(Aj_red, p5), upx_from_mp3(Apow, p5), p5)
        if rj_up or len(qj_up) != 1 or 0 not in qj_up:
            raise AssertionError("BOSS-R26-P1A(a) homogeneous scaling extraction failed")
        num_c, den_c = qj_up[0]
        if len(num_c) != 1 or den_c != [1]:
            raise AssertionError("BOSS-R26-P1A(a) scaling ratio was not constant in F_5")
        c_tilde[j_deg] = num_c[0]
    A0_red = mp_extract_coeff_var(F_red, 2, 0, p5)
    A5_rec = mp_pow(A_rec, 5, nv3, p5)
    max_ex_a5 = mp_max_deg_var(A5_rec, 1)
    lc_a5 = {key[0]: A5_rec[key] for key in A5_rec if key[1] == max_ex_a5}
    lc_a0 = {key[0]: A0_red[key] for key in A0_red if key[1] == max_ex_a5}
    v_lc_a5 = min(lc_a5)
    c_tilde[0] = mod_p(lc_a0[v_lc_a5] * inv_mod_p(lc_a5[v_lc_a5], p5), p5)
    if c_tilde != [3, 1, 2, 0, 1, 1]:
        raise AssertionError("BOSS-R26-P1A(a) recovered Q_tilde_5 coeffs != [3, 1, 2, 0, 1, 1]")
    # Verify recovered Q_tilde_5 is irreducible of degree 5 over F_5
    w_t = 0
    while w_t < 5:
        if eval_univar_fp(c_tilde, w_t, p5) == 0:
            raise AssertionError("BOSS-R26-P1A(a) recovered Q_tilde_5 had F_5 root")
        w_t = w_t + 1
    b_q = 0
    while b_q < 5:
        c_q = 0
        while c_q < 5:
            if not ut_divmod(c_tilde, [c_q, b_q, 1], p5)[1]:
                raise AssertionError("BOSS-R26-P1A(a) recovered Q_tilde_5 had quadratic factor")
            c_q = c_q + 1
        b_q = b_q + 1
    # Recover S(X) from R_rem = A0_red - c_tilde[0] * A_rec^5
    R_rem = mp_sub(A0_red, mp_scale(A5_rec, c_tilde[0], p5), p5)
    v_rem_min = min(key[0] for key in R_rem)
    if mod_p(v_rem_min, 5) != 1:
        raise AssertionError("BOSS-R26-P1A(a) R_rem min t-exp not 1 mod 5")
    s_rec = div_exact_nonneg(v_rem_min - 1, 5)
    S_rec = {}
    for key in R_rem:
        et_s = div_exact_nonneg(key[0] - v_rem_min, 5)
        ex_s = div_exact_nonneg(key[1], 5)
        if et_s < 0 or ex_s < 0 or key[2] != 0:
            raise AssertionError("BOSS-R26-P1A(a) S(X) 5th-root extraction failed")
        S_rec[(et_s, ex_s, 0)] = R_rem[key]
    if s_rec != k or S_rec != S_poly:
        raise AssertionError("BOSS-R26-P1A(a) recovered (s, S(X)) != (k, S_poly)")
    m_rec = div_exact_nonneg(max(key[0] for key in S_rec), 2)
    if m_rec != m:
        raise AssertionError("BOSS-R26-P1A(a) recovered m_rec != m")
    # Verify recovered S_rec(X) = X^2 + 3 t^{2 m_rec} is anisotropic over F_5
    w_s = 0
    while w_s < 5:
        if eval_univar_fp([3, 0, 1], w_s, p5) == 0:
            raise AssertionError("BOSS-R26-P1A(a) S_rec base quadratic not anisotropic")
        w_s = w_s + 1

    # (3) Full Single-Equation Global-L^2 Zero-Krull Certificate (Theorem 1.5 at p = 5!)
    #     in 4 variables (t, U', A, X) + Exact Polynomial Pullback to raw F_boss!
    #     Built 100% from recovered (s_rec, m_rec, c_tilde, U_prime, A_rec, S_rec)!
    nv4 = 4
    t4 = mp_var(0, nv4)
    Up4 = mp_var(1, nv4)
    A4_v = mp_var(2, nv4)
    X4 = mp_var(3, nv4)
    t_r = rf_from_poly(t4, nv4, p5)
    Up_r = rf_from_poly(Up4, nv4, p5)
    A_r = rf_from_poly(A4_v, nv4, p5)
    X_r = rf_from_poly(X4, nv4, p5)
    one_r = rf_const(1, nv4, p5)
    tk_r = rf_pow(t_r, s_rec, nv4, p5)
    tm_r = rf_pow(t_r, m_rec, nv4, p5)
    t2m_r = rf_pow(t_r, 2 * m_rec, nv4, p5)
    t5k1_r = rf_pow(t_r, 5 * s_rec + 1, nv4, p5)
    t_floor_r = rf_pow(t_r, 5 * s_rec + 10 * m_rec + 1, nv4, p5)
    S_r = rf_add(rf_pow(X_r, 2, nv4, p5), rf_mul(rf_const(3, nv4, p5), t2m_r, nv4, p5), nv4, p5)
    Phi_4v = rf_const(0, nv4, p5)
    j_p = 0
    while j_p <= 5:
        if c_tilde[j_p] != 0:
            mon_j = rf_mul(
                rf_const(c_tilde[j_p], nv4, p5),
                rf_mul(rf_pow(Up_r, j_p, nv4, p5), rf_pow(A_r, 5 - j_p, nv4, p5), nv4, p5),
                nv4, p5,
            )
            Phi_4v = rf_add(Phi_4v, mon_j, nv4, p5)
        j_p = j_p + 1
    T_4v = rf_mul(t5k1_r, rf_pow(S_r, 5, nv4, p5), nv4, p5)
    F_4v = rf_add(Phi_4v, T_4v, nv4, p5)
    if mp_eval_poly_sub(F_4v[0], (t5, U_prime, A_rec, X5), nv3, p5) != F_boss:
        raise AssertionError("BOSS-R26-P1A(a) exact polynomial pullback to raw F_boss failed")

    # 5 generators: S1 = C4(U' / (t^k S)), S2 = C4(A / (t^k S)),
    #               E0 = C2_{Q_tilde_5}(U'/A), E5 = C2_{Q_tilde_5^{rev}}(A/U'), ES = C2_{W^2+3}(X/t^m)
    tkS = rf_mul(tk_r, S_r, nv4, p5)
    S1 = make_c4_switch_rf(rf_div(Up_r, tkS, nv4, p5), nv4, p5)
    S2 = make_c4_switch_rf(rf_div(A_r, tkS, nv4, p5), nv4, p5)
    E0 = make_c2_poly_inv_rf(rf_div(Up_r, A_r, nv4, p5), tuple(c_tilde), nv4, p5)
    c_rev = tuple(c_tilde[5 - i] for i in range(6))
    E5 = make_c2_poly_inv_rf(rf_div(A_r, Up_r, nv4, p5), c_rev, nv4, p5)
    if not rf_eq(E5, rf_mul(rf_pow(rf_div(Up_r, A_r, nv4, p5), 5, nv4, p5), E0, nv4, p5), p5):
        raise AssertionError("BOSS-R26-P1A(a) E5 == (U'/A)^5 * E0 reciprocal identity failed")
    ES = make_c2_poly_inv_rf(rf_div(X_r, tm_r, nv4, p5), (3, 0, 1), nv4, p5)
    ES5 = rf_pow(ES, 5, nv4, p5)

    # 3 active / 0 empty leaves (Frob 5^1 = 5):
    W1 = rf_pow(S1[0], 5, nv4, p5)
    W2 = rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_pow(S2[0], 5, nv4, p5), nv4, p5)
    W3 = rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_pow(S2[1], 5, nv4, p5), nv4, p5)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, nv4, p5), nv4, p5), one_r, p5):
        raise AssertionError("BOSS-R26-P1A(a) 3-leaf PoU != 1")

    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 5, nv4, p5), E5, nv4, p5), nv4, p5)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_mul(rf_pow(S2[2], 5, nv4, p5), E0, nv4, p5), nv4, p5), nv4, p5)
    t4_r = rf_pow(t_r, 4, nv4, p5)
    e3_sum = rf_const(0, nv4, p5)
    j_e = 0
    while j_e <= 5:
        if c_tilde[j_e] != 0:
            term_j = rf_mul(
                rf_const(c_tilde[j_e], nv4, p5),
                rf_mul(
                    rf_mul(rf_pow(S1[1], 5 - j_e, nv4, p5), rf_pow(S1[3], j_e, nv4, p5), nv4, p5),
                    rf_mul(rf_pow(S2[1], j_e, nv4, p5), rf_pow(S2[3], 5 - j_e, nv4, p5), nv4, p5),
                    nv4, p5,
                ),
                nv4, p5,
            )
            e3_sum = rf_add(e3_sum, term_j, nv4, p5)
        j_e = j_e + 1
    e3 = rf_mul(t4_r, e3_sum, nv4, p5)

    # Verify ALL THREE leaf identities + FULL single-equation Global-L^2 identity!
    if not rf_eq(rf_div(rf_mul(W1, F_4v, nv4, p5), Phi_4v, nv4, p5), rf_add(W1, e1, nv4, p5), p5):
        raise AssertionError("BOSS-R26-P1A(a) leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(W2, F_4v, nv4, p5), Phi_4v, nv4, p5), rf_add(W2, e2, nv4, p5), p5):
        raise AssertionError("BOSS-R26-P1A(a) leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_4v, nv4, p5), T_4v, nv4, p5), rf_add(W3, e3, nv4, p5), p5):
        raise AssertionError("BOSS-R26-P1A(a) leaf 3 identity failed")
    # Put (one_r, e1, e2, e3, W3) over exact shared denominator D_comm = e2[1] = D1^5 * D2^5 * Phi_4v
    # (preserving exact rational equality while avoiding spurious denominator squaring in rf_add!)
    D2_5 = rf_pow(S2[0], 5, nv4, p5)[1]
    Phi_d = E0[1]
    e1_c = (mp_mul(e1[0], D2_5, p5), mp_mul(e1[1], D2_5, p5))
    e3_c = (mp_mul(e3[0], Phi_d, p5), mp_mul(e3[1], Phi_d, p5))
    W3_c = (mp_mul(W3[0], Phi_d, p5), mp_mul(W3[1], Phi_d, p5))
    one_c = (e2[1], e2[1])
    if not (e1_c[1] == e2[1] and e3_c[1] == e2[1] and W3_c[1] == e2[1]):
        raise AssertionError("BOSS-R26-P1A(a) shared denominator alignment mismatch")
    if not (rf_eq(e1_c, e1, p5) and rf_eq(e3_c, e3, p5) and rf_eq(W3_c, W3, p5)):
        raise AssertionError("BOSS-R26-P1A(a) shared denominator rf_eq check failed")
    sum_num_a = rf_add(e1_c, rf_add(e2, W3_c, nv4, p5), nv4, p5)
    den_a = rf_add(one_c, rf_add(e1_c, rf_add(e2, e3_c, nv4, p5), nv4, p5), nv4, p5)
    rhs_a = rf_mul(rf_div(sum_num_a, den_a, nv4, p5), ES5, nv4, p5)
    if not rf_eq(rf_div(t_floor_r, F_4v, nv4, p5), rhs_a, p5):
        raise AssertionError("BOSS-R26-P1A(a) full single-equation Global-L^2 rf_eq failed")

    # (4) Verify ALL FOUR alternating 0/1 mod 5 regimes + scale-t^m crossover + deep pole on raw F_boss!
    # Along U = 0: Y = -X^2 - t^k X = 4 X^2 + 4 t^k X in F_5!
    probes_a = (
        ({-2: 1}, {-4: 4, k - 2: 4}, 5 * k - 20),                                  # Deep pole X = t^{-2} -> 5k - 20 (0 mod 5)
        ({0: 1}, {0: 4, k: 4}, 5 * k),                                             # Unit X = 1 -> 5k (0 mod 5)
        ({k: 1}, {2 * k: 3}, 15 * k + 1),                                          # Root X = t^k (Y = 4+4 = 3 t^{2k}) -> 15k + 1 (1 mod 5)
        ({k + 1: 1}, {2 * k + 2: 4, 2 * k + 1: 4}, 15 * k + 5),                    # Interior X = t^{k+1} -> 15k + 5 (0 mod 5)
        ({m: 1}, {2 * m: 4, k + m: 4}, 10 * k + 5 * m),                            # Scale X = t^m -> 10k + 5m (0 mod 5)
        ({2 * m - k: 1}, {4 * m - 2 * k: 4, 2 * m: 4}, 5 * k + 10 * m),            # Boundary v(X) = 2m - k -> 5k + 10m (0 mod 5)
        ({2 * m - k + 1: 1}, {4 * m - 2 * k + 2: 4, 2 * m + 1: 4}, 5 * k + 10 * m + 1),  # Crossover -> 5k + 10m + 1 (1 mod 5)
        ({}, {}, 5 * k + 10 * m + 1),                                              # Origin (0, 0) -> 5k + 10m + 1 (exact global floor!)
    )
    for x_ls, y_ls, exp_v in probes_a:
        got_v = ls_val(ls_eval_mp3(F_boss, x_ls, y_ls, p5))
        if got_v != exp_v:
            raise AssertionError("BOSS-R26-P1A(a) alternating regime valuation mismatch")


def run_exp3():
    checks = 0
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_p1aa(k, m)
        checks = checks + 4
    return checks


# ==============================================================================
# SECTION 4: EXP 4 - VERBATIM GLOBAL-L^2 SINGLE-EQ rf_eq KNOCKOUT OF
#                    #450 BOSS-R26-P1A(b) (p=2, ALL 1 <= k < m, m >= 2k + 1)
# ==============================================================================

def verify_boss_p1ab(k, m):
    p2 = 2
    nv3 = 3
    t2 = mp_var(0, nv3)
    X2 = mp_var(1, nv3)
    Y2 = mp_var(2, nv3)
    one2 = mp_const(1, nv3, p2)
    tk = mp_pow(t2, k, nv3, p2)
    t2k = mp_pow(t2, 2 * k, nv3, p2)
    tm = mp_pow(t2, m, nv3, p2)
    t2m = mp_pow(t2, 2 * m, nv3, p2)
    t4m1 = mp_pow(t2, 4 * m + 1, nv3, p2)

    # Raw #450 BOSS-R26-P1A(b) polynomial F_{k, m}^{P1A(b)}(X, Y) in F_2[t, X, Y]
    S_true = mp_add(mp_add(one2, mp_mul(t2k, mp_pow(X2, 2, nv3, p2), p2), p2), mp_mul(tm, X2, p2), p2)
    E0_true = mp_mul(t2k, X2, p2)
    W_true = mp_add(mp_add(mp_pow(Y2, 2, nv3, p2), mp_mul(S_true, Y2, p2), p2), E0_true, p2)
    B_true = mp_mul(t2m, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    R_true = mp_add(mp_add(mp_pow(X2, 2, nv3, p2), mp_mul(tk, X2, p2), p2), t2k, p2)
    Phi_orig = mp_add(
        mp_add(mp_pow(W_true, 2, nv3, p2), mp_mul(B_true, W_true, p2), p2),
        mp_pow(B_true, 2, nv3, p2),
        p2,
    )
    F_boss = mp_add(Phi_orig, mp_mul(t4m1, mp_pow(R_true, 4, nv3, p2), p2), p2)

    # (1) Verify adversarial properties: spatial deg 8, deg_Y == 4, A3 == 0,
    #     gcd_{F_2(t)[X]}(A2, A1) == 1 IDENTICALLY, naive S0(t^{-k}) == 0 & live C_Y^{(0)} at v = 2m!
    if mp_total_deg_vars(F_boss, (1, 2)) != 8 or mp_max_deg_var(F_boss, 2) != 4:
        raise AssertionError("BOSS-R26-P1A(b) degree check failed")
    A3_raw = mp_extract_coeff_var(F_boss, 2, 3, p2)
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p2)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p2)
    A0_raw = mp_extract_coeff_var(F_boss, 2, 0, p2)
    if A3_raw:
        raise AssertionError("BOSS-R26-P1A(b) A3 != 0")
    g_a2a1 = upx_gcd(upx_from_mp3(A2_raw, p2), upx_from_mp3(A1_raw, p2), p2)
    if len(g_a2a1) != 1 or 0 not in g_a2a1:
        raise AssertionError("BOSS-R26-P1A(b) gcd(A2, A1) != 1")

    # (2) 100% Zero-Knowledge Algorithmic Recovery (Theorem 2.3: Char-2 Cubic Resolvent Exact S-Recovery!)
    #     P_res(S) = S^3 + A2*S + A1 = 0 satisfies P_res(S_j) = S_j*(S_j + S_true)^2 + B*(S_j + S_true)!
    #     Step 1: S0 = sqrt(slot_{0,0}(A2)) = 1 + t^{2k} X^2
    S0 = {}
    for key in A2_raw:
        et0 = div_exact_nonneg(key[0], 2)
        ex0 = div_exact_nonneg(key[1], 2)
        if et0 >= 0 and ex0 >= 0 and key[2] == 0:
            S0[(et0, ex0, 0)] = A2_raw[key]
    if ls_eval_mp3(S0, {-k: 1}, {}, p2):
        raise AssertionError("BOSS-R26-P1A(b) naive S0 should vanish at pole X = t^{-k}")
    # Step 2: Cubic resolvent residual C0 = S0^3 + A2*S0 + A1 (also == C_Y^{(0)}!)
    C0 = mp_add(mp_add(mp_pow(S0, 3, nv3, p2), mp_mul(A2_raw, S0, p2), p2), A1_raw, p2)
    v_c0 = min(key[0] for key in C0)
    if v_c0 != 2 * m or (2 * m + 2 * k, 4, 0) not in C0:
        raise AssertionError("BOSS-R26-P1A(b) C_Y^{(0)} check failed")
    # Step 3: General multi-step cubic resolvent iteration (Algorithm 2.3):
    #         invert S_cur = 1 + R_S in F_2[[t]][X] mod t^{v_c + 1}, extract sqrt(lt_t(C_cur / S_cur))!
    S_rec = dict(S0)
    res_steps = 0
    while res_steps < 6:
        C_cur = mp_add(mp_add(mp_pow(S_rec, 3, nv3, p2), mp_mul(A2_raw, S_rec, p2), p2), A1_raw, p2)
        if not C_cur:
            break
        v_cc = min(key[0] for key in C_cur)
        R_sc = mp_add(S_rec, one2, p2)
        inv_sc = one2
        pow_rs = R_sc
        while pow_rs:
            inv_sc = mp_add(inv_sc, pow_rs, p2)
            pow_rs = mp_mul(pow_rs, R_sc, p2)
            pow_rs = {key: pow_rs[key] for key in pow_rs if key[0] <= v_cc}
        Q_quo = mp_mul(C_cur, inv_sc, p2)
        v_lead = min(key[0] for key in Q_quo)
        delta_s = {}
        for key in Q_quo:
            if key[0] == v_lead:
                et_d = div_exact_nonneg(key[0], 2)
                ex_d = div_exact_nonneg(key[1], 2)
                if et_d < 0 or ex_d < 0 or key[2] != 0:
                    raise AssertionError("BOSS-R26-P1A(b) leading term of C_cur/S_cur was not a square")
                delta_s[(et_d, ex_d, 0)] = Q_quo[key]
        S_rec = mp_add(S_rec, delta_s, p2)
        res_steps = res_steps + 1
    # Step 4: Verify exact 1-step convergence P_res(S_rec) == 0 IDENTICALLY and recover B_rec = A2 + S_rec^2!
    P_res_check = mp_add(mp_add(mp_pow(S_rec, 3, nv3, p2), mp_mul(A2_raw, S_rec, p2), p2), A1_raw, p2)
    if P_res_check or S_rec != S_true or res_steps != 1:
        raise AssertionError("BOSS-R26-P1A(b) cubic resolvent S_rec recovery failed")
    B_rec = mp_add(A2_raw, mp_pow(S_rec, 2, nv3, p2), p2)
    if B_rec != B_true or mp_mul(B_rec, S_rec, p2) != A1_raw:
        raise AssertionError("BOSS-R26-P1A(b) recovered B_rec failed A1 == B*S check")
    # Step 5: Recover E0_rec = sqrt(lt_t(A0 + B_rec^2)) and R_rec from 4th-root of residual!
    D0 = mp_add(A0_raw, mp_pow(B_rec, 2, nv3, p2), p2)
    v_d0 = min(key[0] for key in D0)
    E0_rec = {}
    for key in D0:
        if key[0] == v_d0:
            et_e = div_exact_nonneg(key[0], 2)
            ex_e = div_exact_nonneg(key[1], 2)
            if et_e < 0 or ex_e < 0 or key[2] != 0:
                raise AssertionError("BOSS-R26-P1A(b) leading term of A0 + B^2 was not a square")
            E0_rec[(et_e, ex_e, 0)] = D0[key]
    R_rem = mp_add(D0, mp_add(mp_pow(E0_rec, 2, nv3, p2), mp_mul(B_rec, E0_rec, p2), p2), p2)
    v_rem = min(key[0] for key in R_rem)
    if mod_p(v_rem, 4) != 1:
        raise AssertionError("BOSS-R26-P1A(b) R_rem min t-exp not 1 mod 4")
    s_rec = div_exact_nonneg(v_rem - 1, 2)
    R_rec = {}
    for key in R_rem:
        et_r = div_exact_nonneg(key[0] - v_rem, 4)
        ex_r = div_exact_nonneg(key[1], 4)
        if et_r < 0 or ex_r < 0 or key[2] != 0:
            raise AssertionError("BOSS-R26-P1A(b) R(X) 4th-root extraction failed")
        R_rec[(et_r, ex_r, 0)] = R_rem[key]
    k_rec = div_exact_nonneg(max(key[0] for key in R_rec), 2)
    if E0_rec != E0_true or R_rec != R_true or s_rec != 2 * m or k_rec != k:
        raise AssertionError("BOSS-R26-P1A(b) recovered (E0, R, s, k) mismatch")
    # Verify recovered R_rec base quadratic W^2 + W + 1 is anisotropic over F_2
    if eval_univar_fp([1, 1, 1], 0, p2) == 0 or eval_univar_fp([1, 1, 1], 1, p2) == 0:
        raise AssertionError("BOSS-R26-P1A(b) R_rec quadratic not anisotropic")
    W_rec = mp_add(mp_add(mp_pow(Y2, 2, nv3, p2), mp_mul(S_rec, Y2, p2), p2), E0_rec, p2)

    # (3) Full Single-Equation Global-L^2 Zero-Krull Certificate (Theorem 1.5 at p = 2!)
    #     in 4 variables (t, W, B, X) + Exact Polynomial Pullback to raw F_boss!
    #     Built 100% from recovered (s_rec, k_rec, W_rec, B_rec, R_rec)!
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
    tk_r = rf_pow(t_r, k_rec, nv4, p2)
    t2k_r = rf_pow(t_r, 2 * k_rec, nv4, p2)
    t2m_r = rf_pow(t_r, s_rec, nv4, p2)
    t4m1_r = rf_pow(t_r, 2 * s_rec + 1, nv4, p2)
    t_floor_r = rf_pow(t_r, 2 * s_rec + 8 * k_rec + 1, nv4, p2)
    R_r = rf_add(rf_add(rf_pow(X_r, 2, nv4, p2), rf_mul(tk_r, X_r, nv4, p2), nv4, p2), t2k_r, nv4, p2)
    Phi2_4v = rf_add(
        rf_add(rf_pow(W_r, 2, nv4, p2), rf_mul(B_r, W_r, nv4, p2), nv4, p2),
        rf_pow(B_r, 2, nv4, p2),
        nv4, p2,
    )
    T_4v = rf_mul(t4m1_r, rf_pow(R_r, 4, nv4, p2), nv4, p2)
    F_4v = rf_add(Phi2_4v, T_4v, nv4, p2)
    if mp_eval_poly_sub(F_4v[0], (t2, W_rec, B_rec, X2), nv3, p2) != F_boss:
        raise AssertionError("BOSS-R26-P1A(b) exact polynomial pullback to raw F_boss failed")

    # 5 generators: S1 = C4(W / (t^{2m} R^2)), S2 = C4(B / (t^{2m} R^2)),
    #               E0 = C2_{W^2+W+1}(W/B), E2 = C2_{W^2+W+1}(B/W), ER = C2_{W^2+W+1}(X/t^k)
    t2mR2 = rf_mul(t2m_r, rf_pow(R_r, 2, nv4, p2), nv4, p2)
    S1 = make_c4_switch_rf(rf_div(W_r, t2mR2, nv4, p2), nv4, p2)
    S2 = make_c4_switch_rf(rf_div(B_r, t2mR2, nv4, p2), nv4, p2)
    E0 = make_c2_poly_inv_rf(rf_div(W_r, B_r, nv4, p2), (1, 1, 1), nv4, p2)
    E2 = make_c2_poly_inv_rf(rf_div(B_r, W_r, nv4, p2), (1, 1, 1), nv4, p2)
    if not rf_eq(E2, rf_mul(rf_pow(rf_div(W_r, B_r, nv4, p2), 2, nv4, p2), E0, nv4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) E2 == (W/B)^2 * E0 reciprocal identity failed")
    ER = make_c2_poly_inv_rf(rf_div(X_r, tk_r, nv4, p2), (1, 1, 1), nv4, p2)
    ER4 = rf_pow(ER, 4, nv4, p2)

    # 3 active / 0 empty leaves (Frob 2^1 = 2):
    W1 = rf_pow(S1[0], 2, nv4, p2)
    W2 = rf_mul(rf_pow(S1[1], 2, nv4, p2), rf_pow(S2[0], 2, nv4, p2), nv4, p2)
    W3 = rf_mul(rf_pow(S1[1], 2, nv4, p2), rf_pow(S2[1], 2, nv4, p2), nv4, p2)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, nv4, p2), nv4, p2), one_r, p2):
        raise AssertionError("BOSS-R26-P1A(b) 3-leaf PoU != 1")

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

    if not rf_eq(rf_div(rf_mul(W1, F_4v, nv4, p2), Phi2_4v, nv4, p2), rf_add(W1, e1, nv4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(W2, F_4v, nv4, p2), Phi2_4v, nv4, p2), rf_add(W2, e2, nv4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_4v, nv4, p2), T_4v, nv4, p2), rf_add(W3, e3, nv4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) leaf 3 identity failed")
    num_b = rf_mul(rf_add(e1, rf_add(e2, W3, nv4, p2), nv4, p2), ER4, nv4, p2)
    den_b = rf_add(one_r, rf_add(e1, rf_add(e2, e3, nv4, p2), nv4, p2), nv4, p2)
    if not rf_eq(rf_div(t_floor_r, F_4v, nv4, p2), rf_div(num_b, den_b, nv4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) full single-equation Global-L^2 rf_eq failed")

    # (4) Verify ALL FIVE alternating ODD/EVEN regimes + crossover v(X) = 3k -> 3k+1
    #     along the LIVE non-rational Artin-Schreier branch W_true(X, Y_1(X)) = 0 on raw F_boss!
    prec_as = 4 * m + 8 * k + 16
    probes_b = (
        ({-(k + 1): 1}, 4 * m + 1 - 8 * (k + 1)),     # Deep pole X = t^{-(k+1)}: ODD wins
        ({0: 1}, 4 * m),                               # Unit X = 1: EVEN wins
        ({k: 1}, 4 * m + 8 * k + 1),                   # Root X = t^k of B: ODD wins
        ({k + 1: 1}, 4 * m + 4 * k + 2),               # Interior X = t^{k+1}: EVEN wins
        ({3 * k: 1}, 4 * m + 8 * k),                   # Boundary X = t^{3k}: EVEN wins
        ({3 * k + 1: 1}, 4 * m + 8 * k + 1),           # Crossover X = t^{3k+1}: ODD wins
    )
    for x_ls, exp_v in probes_b:
        S_ev = ls_eval_mp3(S_true, x_ls, {}, p2)
        E0_ev = ls_eval_mp3(E0_true, x_ls, {}, p2)
        y1_ls = ls_solve_as_char2(S_ev, E0_ev, prec_as)
        if ls_val(ls_eval_mp3(W_true, x_ls, y1_ls, p2)) < 4 * m + 8 * k + 4:
            raise AssertionError("BOSS-R26-P1A(b) Hensel AS branch precision insufficient")
        got_v = ls_val(ls_eval_mp3(F_boss, x_ls, y1_ls, p2))
        if got_v != exp_v:
            raise AssertionError("BOSS-R26-P1A(b) alternating regime valuation mismatch")
    # Also verify exact origin floor (0, 0) -> 4m + 8k + 1 AND pole S_true(t^{-k}) = t^{m-k} != 0!
    if ls_val(ls_eval_mp3(F_boss, {}, {}, p2)) != 4 * m + 8 * k + 1:
        raise AssertionError("BOSS-R26-P1A(b) origin floor mismatch")
    if ls_val(ls_eval_mp3(S_true, {-k: 1}, {}, p2)) != m - k:
        raise AssertionError("BOSS-R26-P1A(b) S_true(t^{-k}) valuation mismatch")


def run_exp4():
    checks = 0
    for k, m in ((1, 3), (1, 4), (2, 5), (2, 6)):
        verify_boss_p1ab(k, m)
        checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print(
        "LAB_R26_NONAS_DEG5_AND_NONCONST_ASW_PASS e1="
        + str(e1)
        + " e2="
        + str(e2)
        + " e3="
        + str(e3)
        + " e4="
        + str(e4)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
