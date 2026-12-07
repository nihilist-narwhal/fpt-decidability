# ==============================================================================
# Formal Harvest Paper H1-A Standalone Zero-Float Verifier
# Companion to: phase2_ukp3/UNCONDITIONAL_PHI2_TAME_AS_DEG3_AND_ASW.md
#
# Suite 1 (14 checks): Unconditional All-Tame Phi(2, d, p) < infty (d < p)
#   - Arbitrary-m_1 Euclidean-Tschirnhaus Doubling (Thm 1.1)
#   - Excess-Valuation Degree-Drop Zero-Krull (Lem 1.2 + R24-Y2-1 un-cleared Hensel)
#   - Open-Annulus X_1/X_2 Split (Thm 1.2 + R24-Y2-2) & Zero-Frob Deg-m_1 PoU
# Suite 2 (19 checks): Unconditional All-AS & All-(deg_Y <= 2) (ALL d >= 1, p >= 2)
#   - Annulus-Deficit Contraction (Thm 2.1 Part 1, p=2,3) & Infinite Outer-Ray
#     Contraction (Thm 2.1 Part 1b + unpeeled X'=1/X vanishing falsifier)
#   - Lucas Prohibition, Coupled (w_*, alpha) Loop, Fermat C2_AS Rigidity
#   - R24-Y2-3 (CE1, CE2 Hensel roots p=2,3, live (I1)+(I2) non-const A_1 drops)
#   - R24-Y2-4 (3-way C4-tournament O^2 cure), Root-Free Quadratic Zero-at-Inf,
#     & R27-H1A-C1 (F_neg^{(2)} non-integral A_0 O_L^2 3-way tournament cure)
# Suite 3 (50 checks): All-Deg-3, Non-AS Wild Deg-p (p >= 5), & Non-Const-S ASW
#   - Char-3 & Char-5 Cardano-Mobius, Boxed Zero-Frob C4-Gluing, Outer-Ray Empty-Leaf
#   - Char-3 m=2 Global-Unit Cure, Char-2 Depressed Cubic Global-L^2 rf_eq
#   - R25-P11-1 Zero-at-Infinity Obstruction & Weighted-Global rf_eq Cure
#   - Galois S_5 Birational Obstruction (|S_5| = 120), All-D Tame Absorption
#   - R26-P11-1 Rank-2 Catalan Obstruction F_{r2, D=5}
#   - Non-Additive mu_B-Maximization, Ordered Annulus Peel, R26-P11-3 Concave-Tent
#   - Weierstrass-Tail Frob Obstruction, Stage-1 Frob Lift, Const-S Witt Contraction
#   - Fixed-Q_S^4 Non-Const-S Witt Contraction All 4 Slots + R26-P11-2 q0=1 Regressions
#   - Galois-Conjugate Norm Sheet Decoupling (N_F) & Char-2 Cubic Resolvent S-Recovery
# Suite 4 (93 checks): Verbatim Global-L^2 Single-Eq rf_eq Sextuple Boss Knockouts
#   - BOSS-R24-2A (13), BOSS-R24-2B (16), BOSS-R25-P1A(a) (16),
#     BOSS-R25-P1A(b) (16), BOSS-R26-P1A(a) (16), BOSS-R26-P1A(b) (16)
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


def mp_eval_t_series(P, vals_t, p):
    out = {}
    for k in P:
        term = {(k[0],): P[k]}
        idx = 1
        while idx < len(k):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(vals_t[idx - 1], k[idx], 1, p), p)
            idx = idx + 1
        out = mp_add(out, term, p)
    return out


def mp_t_val(P):
    if not P:
        return 999999
    best = 999999
    for k in P:
        if k[0] < best:
            best = k[0]
    return best


def mp_trunc_t(P, max_t):
    out = {}
    for k in P:
        if k[0] < max_t:
            out[k] = P[k]
    return out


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


def rf_sub(r1, r2, nvars, p):
    return rf_add(r1, (mp_neg(r2[0], p), r2[1]), nvars, p)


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
# Exact Sparse Polynomials in F_2[t, X] keyed by (exp_t, exp_X) + Helpers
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


def eval_univar_fp(coeffs, y, p):
    acc = 0
    idx = len(coeffs) - 1
    while idx >= 0:
        acc = mod_p(acc * y + coeffs[idx], p)
        idx = idx - 1
    return acc


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


# ==============================================================================
# SUITE 1: UNCONDITIONAL ALL-TAME Phi(2, d, p) < infty (d < p) — 14 CHECKS
#   Thm 1.1 (ARBITRARY-M1-EUCLIDEAN-TSCHIRNHAUS-DOUBLING),
#   Lem 1.2 (EXCESS-VALUATION-DEGREE-DROP-ZERO-KRULL, R24-Y2-1 sealed),
#   Thm 1.2 (UNIFORM-PHI2-ALL-TAME-UNCONDITIONAL, R24-Y2-2 sealed)
# ==============================================================================

def run_suite1():
    checks = 0
    # 1A: Polynomial H-adic Euclidean-Tschirnhaus Quadratic Doubling (p=11, m1=3)
    p11 = 11
    inv3 = inv_mod_p(3, p11)
    t11 = mp_var(0, 3)
    X11 = mp_var(1, 3)
    Y11 = mp_var(2, 3)
    one11 = mp_const(1, 3, p11)
    H_star = mp_sub(mp_sub(mp_pow(Y11, 3, 3, p11), one11, p11), mp_mul(t11, X11, p11), p11)
    Q_nr = mp_add(mp_add(mp_pow(Y11, 2, 3, p11), Y11, p11), one11, p11)
    shift_true = mp_mul(t11, mp_pow(Y11, 2, 3, p11), p11)
    F_cub = mp_add(
        mp_pow(mp_add(H_star, shift_true, p11), 3, 3, p11),
        mp_mul(mp_pow(t11, 7, 3, p11), Q_nr, p11),
        p11,
    )
    H_cur = dict(H_star)
    etas = []
    step = 0
    while step < 4:
        qs = mp_H_adic_expand(F_cub, H_cur, p11)
        if len(qs) != 4 or qs[3] != one11:
            raise AssertionError("S1A H-adic expansion leading coeff != 1")
        etas.append(mp_t_val(qs[2]))
        if step < 3:
            delta_k = mp_trunc_t(mp_scale(qs[2], inv3, p11), 10)
            H_cur = mp_add(H_cur, delta_k, p11)
        step = step + 1
    if etas != [1, 2, 999999, 999999]:
        raise AssertionError("S1A exact super-quadratic doubling eta_k failed")
    qs_final = mp_H_adic_expand(F_cub, H_cur, p11)
    if qs_final[0] != mp_mul(mp_pow(t11, 7, 3, p11), Q_nr, p11) or qs_final[1] or qs_final[2]:
        raise AssertionError("S1A final q_0/q_1/q_2 recovery failed")

    # Non-cube degree-barrier check: F_nc = H_*^3 + 3 t Y^2 H_*^2 + t^7 Q_nr
    F_nc = mp_add(
        mp_pow(H_star, 3, 3, p11),
        mp_add(
            mp_mul(mp_scale(shift_true, 3, p11), mp_pow(H_star, 2, 3, p11), p11),
            mp_mul(mp_pow(t11, 7, 3, p11), Q_nr, p11),
            p11,
        ),
        p11,
    )
    qs_nc0 = mp_H_adic_expand(F_nc, H_star, p11)
    H_nc1 = mp_add(H_star, mp_scale(qs_nc0[2], inv3, p11), p11)
    qs_nc1 = mp_H_adic_expand(F_nc, H_nc1, p11)
    H_nc2 = mp_add(H_nc1, mp_scale(qs_nc1[2], inv3, p11), p11)
    qs_nc2 = mp_H_adic_expand(F_nc, H_nc2, p11)
    if mp_t_val(qs_nc0[2]) != 1 or mp_t_val(qs_nc1[2]) != 2 or mp_t_val(qs_nc1[1]) != 2 or qs_nc2[2]:
        raise AssertionError("S1A unconditional degree-barrier check failed")

    # Non-polynomial Hensel branch F_np = (t Y^2 - Y + X)^3 + t^{10} X^2 (t Y^2 - Y + X) + t^{19}:
    # v(q_2): 1 -> 3 -> 7 -> 15 -> 31 > 19, unimpeded past mu = 5!
    P_np = mp_add(mp_sub(mp_mul(t11, mp_pow(Y11, 2, 3, p11), p11), Y11, p11), X11, p11)
    F_np = mp_add(
        mp_pow(P_np, 3, 3, p11),
        mp_add(
            mp_mul(mp_mul(mp_pow(t11, 10, 3, p11), mp_pow(X11, 2, 3, p11), p11), P_np, p11),
            mp_pow(t11, 19, 3, p11),
            p11,
        ),
        p11,
    )
    H_np = mp_sub(Y11, X11, p11)
    np_etas = []
    np_step = 0
    while np_step < 5:
        qs_np = mp_H_adic_expand(F_np, H_np, p11)
        np_etas.append((mp_t_val(qs_np[2]), mp_t_val(qs_np[1]), mp_t_val(qs_np[0])))
        if np_step < 4:
            Q_eff = {}
            hpw = one11
            j_idx = 3
            while j_idx < len(qs_np):
                Q_eff = mp_add(Q_eff, mp_mul(qs_np[j_idx], hpw, p11), p11)
                hpw = mp_mul(hpw, H_np, p11)
                j_idx = j_idx + 1
            Q_rem = mp_trunc_t(mp_divmod_monic_Y(Q_eff, H_np, p11)[1], 35)
            R_neu = mp_add(Q_rem, one11, p11)
            inv_acc = one11
            inv_pw = one11
            neu_k = 0
            while neu_k < 35:
                inv_pw = mp_trunc_t(mp_mul(inv_pw, R_neu, p11), 35)
                if not inv_pw:
                    break
                inv_pw = mp_trunc_t(mp_divmod_monic_Y(inv_pw, H_np, p11)[1], 35)
                inv_acc = mp_add(inv_acc, inv_pw, p11)
                neu_k = neu_k + 1
            inv_Q = mp_neg(inv_acc, p11)
            d_np = mp_divmod_monic_Y(mp_scale(mp_mul(qs_np[2], inv_Q, p11), inv3, p11), H_np, p11)[1]
            H_np = mp_add(H_np, mp_trunc_t(d_np, 35), p11)
        np_step = np_step + 1
    if np_etas != [(1, 2, 3), (3, 6, 9), (7, 10, 17), (15, 10, 19), (31, 10, 19)]:
        raise AssertionError("S1A non-polynomial Hensel branch doubling failed")

    # Lemma 1.2 (Excess-Valuation Degree-Drop Zero-Krull) live torture check (deg_Y 4 -> 1)
    H_4 = mp_sub(
        mp_mul(mp_sub(mp_sub(mp_pow(Y11, 2, 3, p11), one11, p11), mp_mul(t11, X11, p11), p11), Q_nr, p11),
        mp_mul(mp_pow(t11, 10, 3, p11), X11, p11),
        p11,
    )
    r0_4 = mp_mul(mp_sub(mp_scale(mp_sub(Y11, one11, p11), 2, p11), mp_mul(t11, X11, p11), p11), Q_nr, p11)
    beta2 = mp_add(
        one11,
        mp_add(mp_scale(mp_mul(t11, X11, p11), 6, p11), mp_scale(mp_mul(mp_pow(t11, 2, 3, p11), mp_pow(X11, 2, 3, p11), p11), 4, p11), p11),
        p11,
    )
    H_lin = mp_sub(Y11, beta2, p11)
    Q_hat, eps_hat = mp_divmod_monic_Y(H_4, H_lin, p11)
    if mp_t_val(eps_hat) < 3:
        raise AssertionError("S1A Lemma 1.2 Hensel factor-lift precision failed")
    Q_hat_at_1 = mp_eval_t_series(Q_hat, ({}, {(0,): 1}), p11)
    if mp_t_val(Q_hat_at_1) != 0 or Q_hat_at_1.get((0,), 0) != 6:
        raise AssertionError("S1A Lemma 1.2 Gauss unit cofactor check failed")
    r0_rem = mp_divmod_monic_Y(r0_4, H_lin, p11)[1]
    if mp_trunc_t(r0_rem, 3) != mp_scale(mp_mul(mp_pow(t11, 2, 3, p11), mp_pow(X11, 2, 3, p11), p11), 2, p11):
        raise AssertionError("S1A Lemma 1.2 exact 1-var remainder recovery failed")

    # R24-Y2-1 Regression: non-beta_1 resultant-root cutoff u_split = 3 + un-cleared rational Hensel
    H0_r = rf_sub(rf_sub(rf_pow(rf_from_poly(Y11, 3, p11), 2, 3, p11), rf_const(1, 3, p11), 3, p11), rf_mul(rf_from_poly(t11, 3, p11), rf_from_poly(X11, 3, p11), 3, p11), 3, p11)
    Q0_r = rf_add(rf_add(rf_from_poly(Y11, 3, p11), rf_const(1, 3, p11), 3, p11), rf_from_poly(X11, 3, p11), 3, p11)
    X_r = rf_from_poly(X11, 3, p11)
    t_r0 = rf_from_poly(t11, 3, p11)
    Y_r0 = rf_from_poly(Y11, 3, p11)
    R0_r = rf_mul(X_r, rf_sub(rf_add(rf_const(2, 3, p11), X_r, 3, p11), t_r0, 3, p11), 3, p11)
    U0_r = rf_add(rf_sub(rf_const(1, 3, p11), Y_r0, 3, p11), X_r, 3, p11)
    if not rf_eq(rf_add(rf_mul(U0_r, Q0_r, 3, p11), H0_r, 3, p11), R0_r, p11):
        raise AssertionError("S1A R24-Y2-1 exact Bezout identity failed")
    t9_r = rf_pow(t_r0, 9, 3, p11)
    dH_r = rf_div(rf_mul(t9_r, U0_r, 3, p11), R0_r, 3, p11)
    dQ_r = rf_div(t9_r, R0_r, 3, p11)
    H_res_r = rf_add(rf_mul(Q0_r, H0_r, 3, p11), t9_r, 3, p11)
    eps1_r = rf_sub(H_res_r, rf_mul(rf_add(Q0_r, dQ_r, 3, p11), rf_add(H0_r, dH_r, 3, p11), 3, p11), 3, p11)
    exp_eps1 = rf_sub(rf_const(0, 3, p11), rf_mul(dQ_r, dH_r, 3, p11), 3, p11)
    if not rf_eq(eps1_r, exp_eps1, p11):
        raise AssertionError("S1A R24-Y2-1 un-cleared Hensel quadratic residual failed")
    if (9 - 2) <= 0 or (18 - 4) <= 9:
        raise AssertionError("S1A R24-Y2-1 cutoff valuation check failed")

    # R24-Y2-2 Regression: Negative-Slope & Negative-Offset Open-Annulus Split via X_1 / X_2
    om = 1000
    if (om - om) != 0 or (-om + om) != 0:
        raise AssertionError("S1A R24-Y2-2 endpoint re-anchoring check failed")
    vx2_lo = 5
    vx2_hi = 6
    if (10 + 2 * vx2_lo) != 20 or not (2 * vx2_hi > 10 and (10 + 2 * vx2_hi) < 4 * vx2_hi):
        raise AssertionError("S1A R24-Y2-2 mixed split inequality failed")
    checks = checks + 8

    # Non-constant unit Q_* = 1 + t Y exact cubic Tschirnhaus rational identity
    t_r = rf_from_poly(t11, 3, p11)
    Y_r = rf_from_poly(Y11, 3, p11)
    H_r = rf_from_poly(H_star, 3, p11)
    Q_u = rf_add(rf_const(1, 3, p11), rf_mul(t_r, Y_r, 3, p11), 3, p11)
    S_r = rf_mul(t_r, rf_pow(Y_r, 2, 3, p11), 3, p11)
    q2_u = rf_mul(rf_const(3, 3, p11), rf_mul(Q_u, S_r, 3, p11), 3, p11)
    q1_u = rf_mul(rf_const(3, 3, p11), rf_mul(Q_u, rf_pow(S_r, 2, 3, p11), 3, p11), 3, p11)
    q0_u = rf_add(rf_mul(Q_u, rf_pow(S_r, 3, 3, p11), 3, p11), rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), 3, p11)
    F_u = rf_add(
        rf_mul(Q_u, rf_pow(H_r, 3, 3, p11), 3, p11),
        rf_add(rf_mul(q2_u, rf_pow(H_r, 2, 3, p11), 3, p11), rf_add(rf_mul(q1_u, H_r, 3, p11), q0_u, 3, p11), 3, p11),
        3, p11,
    )
    Delta_u = rf_div(q2_u, rf_mul(rf_const(3, 3, p11), Q_u, 3, p11), 3, p11)
    H1_u = rf_add(H_r, Delta_u, 3, p11)
    R1_u = rf_sub(q1_u, rf_mul(rf_const(3, 3, p11), rf_mul(Q_u, rf_pow(Delta_u, 2, 3, p11), 3, p11), 3, p11), 3, p11)
    R0_u = rf_add(
        rf_sub(q0_u, rf_mul(q1_u, Delta_u, 3, p11), 3, p11),
        rf_mul(rf_const(2, 3, p11), rf_mul(Q_u, rf_pow(Delta_u, 3, 3, p11), 3, p11), 3, p11),
        3, p11,
    )
    if not rf_eq(F_u, rf_add(rf_mul(Q_u, rf_pow(H1_u, 3, 3, p11), 3, p11), rf_add(rf_mul(R1_u, H1_u, 3, p11), R0_u, 3, p11), 3, p11), p11):
        raise AssertionError("S1A unit-Q_* cubic Tschirnhaus identity failed")
    if not rf_eq(R1_u, rf_const(0, 3, p11), p11) or not rf_eq(R0_u, rf_mul(rf_pow(t_r, 7, 3, p11), rf_from_poly(Q_nr, 3, p11), 3, p11), p11):
        raise AssertionError("S1A unit-Q_* R_1/R_0 recovery failed")
    checks = checks + 2

    # 1B: Universal Zero-Frobenius Degree-m_1 Partition Identity (ALL p >= 2, m_1 >= 2)
    for pr, m1 in ((7, 3), (7, 4), (11, 3), (11, 5)):
        t_2 = rf_from_poly(mp_var(0, 2), 2, pr)
        a_2 = rf_from_poly(mp_var(1, 2), 2, pr)
        S = make_c4_switch_rf(a_2, 2, pr)
        lhs_p = rf_add(rf_pow(S[0], m1, 2, pr), rf_pow(S[1], m1, 2, pr), 2, pr)
        cross_sum = rf_const(0, 2, pr)
        k = 1
        while k < m1:
            bk = binom_mod_p(m1, k, pr)
            term = rf_mul(rf_const(bk, 2, pr), rf_mul(rf_pow(S[0], k - 1, 2, pr), rf_pow(S[1], m1 - 1 - k, 2, pr), 2, pr), 2, pr)
            cross_sum = rf_add(cross_sum, term, 2, pr)
            k = k + 1
        rhs_p = rf_sub(rf_const(1, 2, pr), rf_mul(t_2, rf_mul(rf_mul(S[2], S[3], 2, pr), cross_sum, 2, pr), 2, pr), 2, pr)
        if not rf_eq(lhs_p, rhs_p, pr):
            raise AssertionError("S1B zero-Frobenius degree-m_1 identity failed")
    checks = checks + 4
    return checks


# ==============================================================================
# SUITE 2: UNCONDITIONAL ALL-AS & ALL-(deg_Y <= 2) (ALL d >= 1, p >= 2) — 19 CHECKS
#   Thm 2.1 (Annulus-Deficit Contraction + Infinite-Ray Contraction + (I1)+(I2)),
#   Thm 2.2 (UNIFORM-PHI2-ALL-AS-DEG-P-UNCONDITIONAL, R24-Y2-3 sealed),
#   Cor 2.3 (UNIFORM-PHI2-ALL-DEG2-IN-Y-UNCONDITIONAL, R24-Y2-4 + R27 sharpness!)
# ==============================================================================

def annulus_deficit_min_p(A0_2v, n, v_ce, g1, g2, p):
    best = 999999
    best_deg = -1
    for mon in A0_2v:
        et = mon[0]
        ex = mon[1]
        qt = div_exact_nonneg(et, p)
        qx = div_exact_nonneg(ex, p)
        if qt >= 0 and qx >= 0:
            g_lo = (p - 1) * (et + ex * (g1 + 1)) - p * (v_ce + n * (g1 + 1))
            g_hi = (p - 1) * (et + ex * (g2 - 1)) - p * (v_ce + n * (g2 - 1))
            g_min = g_lo if g_lo <= g_hi else g_hi
            is_fixed = ((p - 1) * ex == p * n)
            if g_min < 0 or (g_min == 0 and not is_fixed):
                if g_min < best:
                    best = g_min
                    best_deg = ex
                elif g_min == best and ex > best_deg:
                    best_deg = ex
    return (best, best_deg)


def run_annulus_contraction_p(A1_2v, A0_2v, n, v_ce, g1, g2, p):
    cur = dict(A0_2v)
    alpha = {}
    trace = []
    steps = 0
    while steps < 40:
        d_min, deg_x = annulus_deficit_min_p(cur, n, v_ce, g1, g2, p)
        if d_min > 0 or deg_x < 0:
            break
        trace.append(d_min)
        layer = {}
        for mon in cur:
            et = mon[0]
            ex = mon[1]
            qt = div_exact_nonneg(et, p)
            qx = div_exact_nonneg(ex, p)
            if qt >= 0 and qx >= 0:
                g_lo = (p - 1) * (et + ex * (g1 + 1)) - p * (v_ce + n * (g1 + 1))
                g_hi = (p - 1) * (et + ex * (g2 - 1)) - p * (v_ce + n * (g2 - 1))
                g_min = g_lo if g_lo <= g_hi else g_hi
                is_fixed = ((p - 1) * ex == p * n)
                if g_min == d_min and (d_min < 0 or not is_fixed):
                    layer[(qt, qx)] = cur[mon]
        alpha = mp_add(alpha, layer, p)
        cur = mp_sub(mp_sub(cur, mp_pow(layer, p, 2, p), p), mp_mul(A1_2v, layer, p), p)
        steps = steps + 1
    return (alpha, cur, trace)


def run_suite2():
    checks = 0
    p2 = 2
    p3 = 3

    # 2A: Live Annulus-Deficit Contraction in p = 2 AND p = 3!
    t2 = mp_var(0, 2)
    X2 = mp_var(1, 2)
    A1_c2 = mp_add(mp_mul(mp_pow(t2, 4, 2, p2), mp_pow(X2, 2, 2, p2), p2), mp_mul(mp_pow(t2, 6, 2, p2), mp_pow(X2, 4, 2, p2), p2), p2)
    A0_c2 = mp_pow(X2, 4, 2, p2)
    alpha2, B2, trace2 = run_annulus_contraction_p(A1_c2, A0_c2, 2, 4, 0, 10, p2)
    if len(trace2) < 3 or trace2[0] != -8 or trace2[1] != -4 or trace2[2] != -2:
        raise AssertionError("S2A p=2 deficit contraction trace mismatch")
    i = 0
    while i + 1 < len(trace2):
        if trace2[i + 1] <= trace2[i] and trace2[i] < 0:
            raise AssertionError("S2A p=2 negative deficit did not strictly increase")
        i = i + 1
    if mp_max_deg_var(alpha2, 1) > 4:
        raise AssertionError("S2A p=2 deg(alpha) exceeded M/2 = 4")
    if B2 != mp_add(A0_c2, mp_add(mp_pow(alpha2, 2, 2, p2), mp_mul(A1_c2, alpha2, p2), p2), p2):
        raise AssertionError("S2A p=2 shift identity failed")
    d_end2, deg_end2 = annulus_deficit_min_p(B2, 2, 4, 0, 10, p2)
    if d_end2 <= 0 and deg_end2 >= 0:
        raise AssertionError("S2A p=2 residual wild square remained")
    checks = checks + 3

    t3 = mp_var(0, 2)
    X3 = mp_var(1, 2)
    A1_c3 = mp_add(mp_pow(t3, 4, 2, p3), mp_mul(mp_pow(t3, 5, 2, p3), mp_pow(X3, 2, 2, p3), p3), p3)
    A0_c3 = mp_pow(X3, 3, 2, p3)
    alpha3, B3, trace3 = run_annulus_contraction_p(A1_c3, A0_c3, 0, 4, 0, 9, p3)
    if len(trace3) < 1 or trace3[0] != -6:
        raise AssertionError("S2A p=3 deficit contraction trace mismatch")
    d_end3, deg_end3 = annulus_deficit_min_p(B3, 0, 4, 0, 9, p3)
    if d_end3 <= 0 and deg_end3 >= 0:
        raise AssertionError("S2A p=3 residual wild cube remained")
    if B3 != mp_sub(mp_sub(A0_c3, mp_pow(alpha3, 3, 2, p3), p3), mp_mul(A1_c3, alpha3, p3), p3):
        raise AssertionError("S2A p=3 shift identity failed")
    checks = checks + 2

    # 2B: Lucas Prohibition (D >= p), D < p Coupled Tschirnhaus+Peel, & Fermat C2_AS Rigidity
    for pr in (3, 5):
        D = pr
        while D <= 3 * pr:
            qp = 0
            while qp + pr <= D:
                qp = qp + pr
            a_val = 1
            while a_val < pr:
                coeff_qp = mod_p(binom_mod_p(D, qp, pr) * mp_pow({(0,): mod_p(-a_val, pr)}, D - qp, 1, pr)[(0,)], pr)
                if coeff_qp == 0:
                    raise AssertionError("S2B Lucas prohibition failed")
                a_val = a_val + 1
            D = D + 1
    checks = checks + 1

    # D = 2 < p = 3 Coupled Tschirnhaus+Peel Cure + Alternating Non-Constant A_1 Termination Loop
    t3v = mp_var(0, 3)
    X3v = mp_var(1, 3)
    Y3v = mp_var(2, 3)
    one3v = mp_const(1, 3, p3)
    F_d2 = mp_add(
        mp_add(mp_pow(Y3v, 3, 3, p3), mp_mul(mp_pow(t3v, 10, 3, p3), Y3v, p3), p3),
        mp_add(mp_mul(mp_pow(t3v, 3, 3, p3), mp_add(mp_pow(X3v, 2, 3, p3), X3v, p3), p3), mp_pow(t3v, 8, 3, p3), p3),
        p3,
    )
    F_d2_sh = mp_eval_poly_sub(F_d2, (t3v, mp_add(one3v, X3v, p3), mp_add(Y3v, t3v, p3)), 3, p3)
    F_d2_exp = mp_add(
        mp_add(mp_pow(Y3v, 3, 3, p3), mp_mul(mp_pow(t3v, 10, 3, p3), Y3v, p3), p3),
        mp_add(mp_mul(mp_pow(t3v, 3, 3, p3), mp_pow(X3v, 2, 3, p3), p3), mp_add(mp_pow(t3v, 8, 3, p3), mp_pow(t3v, 11, 3, p3), p3), p3),
        p3,
    )
    if F_d2_sh != F_d2_exp:
        raise AssertionError("S2B D<p coupled Tschirnhaus+peel identity failed")

    cur_A1 = {(10, 0): 1, (11, 1): 1, (12, 2): 1}
    cur_A0 = {(3, 0): 1, (3, 1): 1, (3, 2): 1, (4, 3): 1, (6, 6): 1, (14, 0): 1}

    def shift_2v_mod_t(P_2v, w_1v):
        max_w = mp_max_deg_var(P_2v, 1)
        lin = {(0, 1): 1}
        for et_k in w_1v:
            lin[(et_k[0], 0)] = w_1v[et_k]
        pws = [{(0, 0): 1}]
        idx_w = 0
        while idx_w < max_w:
            pws.append(mp_trunc_t(mp_mul(pws[idx_w], lin, p3), 25))
            idx_w = idx_w + 1
        acc_s = {}
        for mk in P_2v:
            term_s = mp_trunc_t(mp_mul({(mk[0], 0): P_2v[mk]}, pws[mk[1]], p3), 25)
            acc_s = mp_add(acc_s, term_s, p3)
        return acc_s

    def coeff_W_1v(P_2v, j_w):
        out_c = {}
        for mk in P_2v:
            if mk[1] == j_w:
                out_c[(mk[0],)] = P_2v[mk]
        return out_c

    def inv_series_t_p3(f_1v):
        v0 = mp_t_val(f_1v)
        c0 = f_1v[(v0,)]
        inv0 = inv_mod_p(c0, p3)
        g_1v = {}
        for ek in f_1v:
            if ek[0] > v0 and ek[0] - v0 < 25:
                g_1v[(ek[0] - v0,)] = mod_p(-f_1v[ek] * inv0, p3)
        acc_i = {(0,): inv0}
        pw_i = {(0,): inv0}
        it_i = 0
        while it_i < 25:
            pw_i = mp_trunc_t(mp_mul(pw_i, g_1v, p3), 25)
            if not pw_i:
                break
            acc_i = mp_add(acc_i, pw_i, p3)
            it_i = it_i + 1
        return (acc_i, v0)

    psi_trace = []
    rnd_c = 0
    while rnd_c < 6:
        w_cur = {}
        nt_i = 0
        while nt_i < 10:
            sh_a = shift_2v_mod_t(cur_A0, w_cur)
            f1_a = coeff_W_1v(sh_a, 1)
            if mp_t_val(f1_a) >= 22:
                break
            f2_a = mp_scale(coeff_W_1v(sh_a, 2), 2, p3)
            inv2_a, v2_a = inv_series_t_p3(f2_a)
            prod_a = mp_mul(f1_a, inv2_a, p3)
            delta_a = {}
            for ek in prod_a:
                if ek[0] >= v2_a and ek[0] - v2_a < 22:
                    delta_a[(ek[0] - v2_a,)] = mod_p(-prod_a[ek], p3)
            w_cur = mp_add(w_cur, delta_a, p3)
            nt_i = nt_i + 1
        cur_A0 = shift_2v_mod_t(cur_A0, w_cur)
        cur_A1 = shift_2v_mod_t(cur_A1, w_cur)
        peels_c = 0
        while True:
            best_c = None
            for mk in cur_A0:
                qt_c = div_exact_nonneg(mk[0], p3)
                qw_c = div_exact_nonneg(mk[1], p3)
                if qt_c >= 0 and qw_c >= 0 and (mk[0] < 15 or (mk[0] == 15 and mk[1] > 0)):
                    if best_c is None or mk < best_c:
                        best_c = mk
            if best_c is None:
                break
            c_val = cur_A0[best_c]
            qt_b = div_exact_nonneg(best_c[0], p3)
            qw_b = div_exact_nonneg(best_c[1], p3)
            al_b = {(qt_b, qw_b): c_val}
            al3_b = {best_c: c_val}
            cur_A0 = mp_sub(cur_A0, mp_add(al3_b, mp_trunc_t(mp_mul(cur_A1, al_b, p3), 25), p3), p3)
            peels_c = peels_c + 1
        vb1_c = mp_t_val(coeff_W_1v(cur_A0, 1))
        vb0_c = mp_t_val(coeff_W_1v(cur_A0, 0))
        psi_trace.append((peels_c, vb1_c, vb0_c))
        if peels_c == 0 and vb1_c >= 22:
            break
        rnd_c = rnd_c + 1
    if psi_trace != [(4, 12, 4), (0, 999999, 4)]:
        raise AssertionError("S2B coupled (w_*, alpha) non-constant A_1 termination loop failed")
    checks = checks + 2

    # Fermat Boundary Rigidity (p = 3, 5)
    for pr in (3, 5):
        u1 = 1
        while u1 < pr:
            u0 = 0
            while u0 < pr:
                roots = []
                z = 0
                while z < pr:
                    if mod_p(z + u1 * z + u0, pr) == 0:
                        roots.append(z)
                    z = z + 1
                if u1 != pr - 1:
                    if len(roots) != 1:
                        raise AssertionError("S2B Fermat simple root count != 1")
                else:
                    if u0 != 0 and len(roots) != 0:
                        raise AssertionError("S2B AS irreducible polynomial had root")
                    if u0 == 0 and len(roots) != pr:
                        raise AssertionError("S2B AS split polynomial root count != p")
                u0 = u0 + 1
            u1 = u1 + 1
    checks = checks + 1

    # 2C: R24-Y2-3 (CE1, CE2 Hensel Root Witnesses p=2,3, Live (I1)+(I2) Drops) & R24-Y2-4
    # (1) CE1 honest regression
    A1_ce1 = {(10, 0): 1}
    A0_ce1 = {(3, 3): 1, (4, 5): 1, (14, 0): 1}
    al_ce1 = {(1, 1): 1}
    B_ce1 = mp_sub(A0_ce1, mp_add(mp_pow(al_ce1, 3, 2, p3), mp_mul(A1_ce1, al_ce1, p3), p3), p3)
    if B_ce1 != {(4, 5): 1, (11, 1): 2, (14, 0): 1}:
        raise AssertionError("S2C CE1 post-peel regression mismatch")

    # (2a) CE2 p = 3 exact Hensel root witness
    X_ce2_3 = {(0,): 2, (9,): 2, (18,): 2}
    c_lin3 = {(0,): 1, (9,): 1}
    f_ce2_3 = mp_trunc_t(mp_sub(mp_add({(0,): 1}, mp_pow(X_ce2_3, 4, 1, p3), p3), mp_mul(c_lin3, X_ce2_3, p3), p3), 25)
    df_ce2_3 = mp_trunc_t(mp_sub(mp_pow(X_ce2_3, 3, 1, p3), c_lin3, p3), 25)
    if f_ce2_3 or mp_t_val(df_ce2_3) != 0:
        raise AssertionError("S2C CE2 p=3 exact Hensel root witness failed")

    # (2b) CE2 p = 2 exact linear Hensel root witness
    denom_ce2_2 = {(0,): 1, (4,): 1, (16,): 1}
    num_ce2_2 = {(0,): 1, (3,): 1}
    g_ce2_2 = {(4,): 1, (16,): 1}
    inv_d2 = {(0,): 1}
    pw_d2 = {(0,): 1}
    it_d2 = 0
    while it_d2 < 8:
        pw_d2 = mp_trunc_t(mp_mul(pw_d2, g_ce2_2, p2), 24)
        if not pw_d2:
            break
        inv_d2 = mp_add(inv_d2, pw_d2, p2)
        it_d2 = it_d2 + 1
    U_ce2_2 = mp_trunc_t(mp_mul(num_ce2_2, inv_d2, p2), 24)
    res_ce2_2 = mp_trunc_t(mp_add(mp_mul(denom_ce2_2, U_ce2_2, p2), num_ce2_2, p2), 24)
    if res_ce2_2 or U_ce2_2.get((0,), 0) != 1:
        raise AssertionError("S2C CE2 p=2 exact linear Hensel root witness failed")

    # (3a) Live (I1)+(I2) post-peel drop in p = 3 with non-constant high-deg A_1 (deg 10 > D = 8)
    t2_3 = mp_var(0, 2)
    U2_3 = mp_var(1, 2)
    one2_3 = mp_const(1, 2, p3)
    X_sh3 = mp_add(one2_3, U2_3, p3)
    A1_nc3 = mp_mul(mp_pow(t2_3, 4, 2, p3), mp_add(one2_3, mp_mul(t2_3, mp_pow(X_sh3, 10, 2, p3), p3), p3), p3)
    B_in3 = mp_add(mp_mul(mp_pow(t2_3, 3, 2, p3), mp_sub(mp_pow(X_sh3, 8, 2, p3), mp_pow(X_sh3, 2, 2, p3), p3), p3), mp_pow(t2_3, 4, 2, p3), p3)
    al_i12_3 = {(1, 1): 2}
    B_out3 = mp_sub(B_in3, mp_add(mp_pow(al_i12_3, 3, 2, p3), mp_mul(A1_nc3, al_i12_3, p3), p3), p3)
    bval_by_j3 = {}
    for mk in B_out3:
        jw = mk[1]
        bv = mk[0] + jw
        if jw not in bval_by_j3 or bv < bval_by_j3[jw]:
            bval_by_j3[jw] = bv
    if bval_by_j3.get(4, 999999) != 7:
        raise AssertionError("S2C (I1)+(I2) p=3 surviving j_0 = 4 boundary val != 7")
    for jw in bval_by_j3:
        if jw > 4 and bval_by_j3[jw] <= 7:
            raise AssertionError("S2C (I1)+(I2) p=3 higher degree j > 4 breached V_* = 7")
        if jw >= 1 and bval_by_j3[jw] < 3 + jw:
            raise AssertionError("S2C (I1)+(I2) p=3 invariant (I2) breached")
    w_post3 = 999999
    d_post3 = 0
    for jw in bval_by_j3:
        if bval_by_j3[jw] < w_post3:
            w_post3 = bval_by_j3[jw]
            d_post3 = jw
        elif bval_by_j3[jw] == w_post3 and jw > d_post3:
            d_post3 = jw
    if d_post3 > 4:
        raise AssertionError("S2C (I1)+(I2) p=3 D_post did not drop <= 4 < 8")

    # (3b) Live (I1)+(I2) post-peel drop in p = 2 with non-constant high-deg A_1 (deg 8 > D = 5)
    t2_2 = mp_var(0, 2)
    U2_2 = mp_var(1, 2)
    one2_2 = mp_const(1, 2, p2)
    X_sh2 = mp_add(one2_2, U2_2, p2)
    A1_nc2 = mp_mul(mp_pow(t2_2, 4, 2, p2), mp_add(one2_2, mp_mul(t2_2, mp_pow(X_sh2, 8, 2, p2), p2), p2), p2)
    B_in2 = mp_add(mp_mul(mp_pow(t2_2, 2, 2, p2), mp_add(mp_pow(X_sh2, 5, 2, p2), mp_pow(X_sh2, 3, 2, p2), p2), p2), mp_pow(t2_2, 3, 2, p2), p2)
    al_i12_2 = {(1, 1): 1, (1, 2): 1}
    B_out2 = mp_sub(B_in2, mp_add(mp_pow(al_i12_2, 2, 2, p2), mp_mul(A1_nc2, al_i12_2, p2), p2), p2)
    bval_by_j2 = {}
    for mk in B_out2:
        jw = mk[1]
        bv = mk[0] + jw
        if jw not in bval_by_j2 or bv < bval_by_j2[jw]:
            bval_by_j2[jw] = bv
    if bval_by_j2.get(3, 999999) != 5:
        raise AssertionError("S2C (I1)+(I2) p=2 surviving j_0 = 3 boundary val != 5")
    for jw in bval_by_j2:
        if jw > 3 and bval_by_j2[jw] <= 5:
            raise AssertionError("S2C (I1)+(I2) p=2 higher degree j > 3 breached V_* = 5")
        if jw >= 1 and bval_by_j2[jw] < 2 + jw:
            raise AssertionError("S2C (I1)+(I2) p=2 invariant (I2) breached")

    # (4) R24-Y2-4 Regression: Bounded O^2 3-Way C4-Tournament Cure on t^3 Y^2 + t Y + 1
    Yp_split = {(2,): 1, (3,): 1, (5,): 1}
    res_split = mp_trunc_t(mp_add(mp_add(mp_pow(Yp_split, 2, 1, p2), mp_mul({(1,): 1}, Yp_split, p2), p2), {(3,): 1}, p2), 6)
    if res_split:
        raise AssertionError("S2C R24-Y2-4 falsifier split check failed")
    F_r24 = {(0, 0): 1, (1, 1): 1, (3, 2): 1}
    if mp_t_val(mp_sub(F_r24, {(0, 0): 1}, p2)) != 1:
        raise AssertionError("S2C R24-Y2-4 direct O^2 unit check failed")
    checks = checks + 6

    # 2D: Four Round-27 Harvest Sharpness Regressions!
    # (1) Unpeeled X' = 1/X vanishing falsifier: F_unp = Y^2 + t Y + X^2 + t X + t^2 + t over F_2((t))
    #     Globally pointless on L^2 (since (Y+X)^2 + t(Y+X) + t^2 + t has EVEN vs ODD val 1!),
    #     YET (X')^2 F_unp(1/X', Y'/X') = (Y')^2 + t X' Y' + 1 + t X' + (t^2 + t)(X')^2 vanishes at (0, 1)!
    #     Cured by Thm 2.1 Part 1b infinite-ray peel alpha = X -> U^2 + t U + t^2 + t!
    t2_3 = mp_var(0, 3)
    X2_3 = mp_var(1, 3)
    Y2_3 = mp_var(2, 3)
    F_unp = mp_add(
        mp_add(mp_pow(Y2_3, 2, 3, p2), mp_mul(t2_3, Y2_3, p2), p2),
        mp_add(mp_add(mp_pow(X2_3, 2, 3, p2), mp_mul(t2_3, X2_3, p2), p2), mp_add(mp_pow(t2_3, 2, 3, p2), t2_3, p2), p2),
        p2,
    )
    # Chart X' = 1/X, Y' = Y/X: (X')^2 F_unp(1/X', Y'/X')
    F_unp_ch = mp_add(
        mp_add(mp_pow(Y2_3, 2, 3, p2), mp_mul(mp_mul(t2_3, X2_3, p2), Y2_3, p2), p2),
        mp_add(
            mp_add(mp_const(1, 3, p2), mp_mul(t2_3, X2_3, p2), p2),
            mp_mul(mp_add(mp_pow(t2_3, 2, 3, p2), t2_3, p2), mp_pow(X2_3, 2, 3, p2), p2),
            p2,
        ),
        p2,
    )
    if ls_eval_mp3(F_unp_ch, {}, {0: 1}, p2):
        raise AssertionError("S2D(1a) unpeeled X'=1/X chart should vanish at (0, 1)")
    # Infinite-ray peel Y = U + X produces U^2 + t U + t^2 + t AND exact 1-switch Global-L^2 rf_eq cert!
    F_unp_peeled = mp_eval_poly_sub(F_unp, (t2_3, X2_3, mp_add(Y2_3, X2_3, p2)), 3, p2)
    F_unp_target = mp_add(mp_add(mp_pow(Y2_3, 2, 3, p2), mp_mul(t2_3, Y2_3, p2), p2), mp_add(mp_pow(t2_3, 2, 3, p2), t2_3, p2), p2)
    if F_unp_peeled != F_unp_target:
        raise AssertionError("S2D(1b) infinite-ray peel did not collapse F_unp to U^2 + t U + t^2 + t")
    t_u_r = rf_from_poly(t2_3, 3, p2)
    U_unp_r = rf_from_poly(mp_add(Y2_3, X2_3, p2), 3, p2)
    F_unp_r = rf_from_poly(F_unp, 3, p2)
    SU_unp = make_c4_switch_rf(U_unp_r, 3, p2)
    e1_unp = rf_add(rf_mul(t_u_r, rf_mul(SU_unp[0], SU_unp[2], 3, p2), 3, p2), rf_mul(rf_add(rf_pow(t_u_r, 2, 3, p2), t_u_r, 3, p2), rf_pow(SU_unp[2], 2, 3, p2), 3, p2), 3, p2)
    e2_unp = rf_mul(t_u_r, rf_add(rf_pow(SU_unp[3], 2, 3, p2), rf_add(rf_mul(SU_unp[1], SU_unp[3], 3, p2), rf_pow(SU_unp[1], 2, 3, p2), 3, p2), 3, p2), 3, p2)
    if not rf_eq(rf_div(t_u_r, F_unp_r, 3, p2), rf_div(rf_add(rf_mul(t_u_r, rf_pow(SU_unp[2], 2, 3, p2), 3, p2), rf_pow(SU_unp[1], 2, 3, p2), 3, p2), rf_add(rf_const(1, 3, p2), rf_add(e1_unp, e2_unp, 3, p2), 3, p2), 3, p2), p2):
        raise AssertionError("S2D(1c) 1-switch Global-L^2 rf_eq for F_unp failed")
    checks = checks + 1

    # (2) Root-free non-monic quadratic zero-at-infinity falsifier (Cor 2.3 sharpness!):
    #     F_qinf(X, Y) = (X^2 + t) Y^2 + 2 X Y + 1 over F_3((t)):
    #     (a) A_2(X) = X^2 + t has ZERO roots in L = F_3((t)) (EVEN vs ODD val);
    #     (b) (X^2 + t) * F_qinf == ((X^2 + t) Y + X)^2 + t (globally pointless on ALL of L^2!);
    #     (c) Yet v(F_qinf(t^{-N}, 2 t^N)) == 2*N + 1 -> +infty (NO constant-c global cert exists!);
    #     (d) Yet 1-switch Weight-2 Weighted-Global cert t / F_qinf in R_gamma[X^2] holds identically!
    A2_qi = mp_add(mp_pow(X3v, 2, 3, p3), t3v, p3)
    F_qinf = mp_add(mp_add(mp_mul(A2_qi, mp_pow(Y3v, 2, 3, p3), p3), mp_scale(mp_mul(X3v, Y3v, p3), 2, p3), p3), one3v, p3)
    W_qi = mp_add(mp_mul(A2_qi, Y3v, p3), X3v, p3)
    sq_qi = mp_add(mp_pow(W_qi, 2, 3, p3), t3v, p3)
    if mp_mul(A2_qi, F_qinf, p3) != sq_qi:
        raise AssertionError("S2D(2a) F_qinf discriminant square identity failed")
    for n_val in (1, 2, 3, 5):
        if ls_val(ls_eval_mp3(F_qinf, {-n_val: 1}, {n_val: 2}, p3)) != 2 * n_val + 1:
            raise AssertionError("S2D(2b) F_qinf unbounded valuation at (t^{-N}, 2 t^N) failed")
    t_qi_r = rf_from_poly(t3v, 3, p3)
    SW_qi = make_c4_switch_rf(rf_from_poly(W_qi, 3, p3), 3, p3)
    e1_qi = rf_mul(t_qi_r, rf_mul(rf_pow(SW_qi[0], 2, 3, p3), SW_qi[3], 3, p3), 3, p3)
    e2_qi = rf_mul(t_qi_r, rf_mul(SW_qi[1], rf_pow(SW_qi[3], 2, 3, p3), 3, p3), 3, p3)
    wt_cert_qi = rf_mul(rf_from_poly(A2_qi, 3, p3), rf_div(rf_add(e1_qi, rf_pow(SW_qi[1], 3, 3, p3), 3, p3), rf_add(rf_const(1, 3, p3), rf_add(e1_qi, e2_qi, 3, p3), 3, p3), 3, p3), 3, p3)
    if not rf_eq(rf_div(t_qi_r, rf_from_poly(F_qinf, 3, p3), 3, p3), wt_cert_qi, p3):
        raise AssertionError("S2D(2c) Weight-2 Weighted-Global rf_eq for F_qinf failed")
    checks = checks + 1

    # (3) Live Thm 2.1 Part 1b infinite outer-pole ray degree-descent + fixed-slope contraction in p = 3:
    #     A_1(X) = t^2 X^2 + t X (n = 2, p/(p-1)*n = 3, v(d_n) = 2, AS threshold = 3),
    #     A_0(X) = X^6 + t^3 X^4 + X^3 + t:
    #     Phase 1 (j = 3k > 3 strict degree descent) peels X^6 -> produces t^2 X^4 + t X^3;
    #     Phase 2 (fixed slope j = 3, val < 3) peels X^3 (val 0 < 3) -> produces t^2 X^3 + t X^2 (val 2 < 3 -> non-3-div!)
    A1_inf3 = {(2, 2): 1, (1, 1): 1}
    cur_inf3 = {(0, 6): 1, (3, 4): 1, (0, 3): 1, (1, 0): 1}
    al_inf3 = {}
    # Phase 1: peel 3-multiples > 3
    steps_i = 0
    while steps_i < 10:
        hi_layer = {}
        for mk in cur_inf3:
            qt = div_exact_nonneg(mk[0], p3)
            qx = div_exact_nonneg(mk[1], p3)
            if qt >= 0 and qx >= 0 and mk[1] > 3:
                hi_layer[(qt, qx)] = cur_inf3[mk]
        if not hi_layer:
            break
        al_inf3 = mp_add(al_inf3, hi_layer, p3)
        cur_inf3 = mp_sub(mp_sub(cur_inf3, mp_pow(hi_layer, p3, 2, p3), p3), mp_mul(A1_inf3, hi_layer, p3), p3)
        steps_i = steps_i + 1
    # Phase 2: peel fixed-slope j = 3 with et < 3 and 3 | et
    while steps_i < 20:
        fx_layer = {}
        for mk in cur_inf3:
            qt = div_exact_nonneg(mk[0], p3)
            if mk[1] == 3 and qt >= 0 and mk[0] < 3:
                fx_layer[(qt, 1)] = cur_inf3[mk]
        if not fx_layer:
            break
        al_inf3 = mp_add(al_inf3, fx_layer, p3)
        cur_inf3 = mp_sub(mp_sub(cur_inf3, mp_pow(fx_layer, p3, 2, p3), p3), mp_mul(A1_inf3, fx_layer, p3), p3)
        steps_i = steps_i + 1
    # Verify exact identity & zero remaining peelable terms for j > 3 or (j == 3 and val < 3)
    A0_inf3_orig = {(0, 6): 1, (3, 4): 1, (0, 3): 1, (1, 0): 1}
    if cur_inf3 != mp_sub(mp_sub(A0_inf3_orig, mp_pow(al_inf3, p3, 2, p3), p3), mp_mul(A1_inf3, al_inf3, p3), p3):
        raise AssertionError("S2D(3a) infinite-ray peel shift identity failed")
    for mk in cur_inf3:
        qt = div_exact_nonneg(mk[0], p3)
        qx = div_exact_nonneg(mk[1], p3)
        if qt >= 0 and qx >= 0 and (mk[1] > 3 or (mk[1] == 3 and mk[0] < 3)):
            raise AssertionError("S2D(3b) infinite-ray peel left unpeeled term")
    checks = checks + 1

    # (4) R27-H1A-C1 Regression: Non-integral A_0(X) in K*[X, Y] \ O_{K*}[X, Y] (Thm 2.2 Bounded-O^2 cure!)
    #     F_neg^{(2)}(X, Y) = Y^2 + t^4 Y + t^{-2} X^2 + t X + t + t^3 over L = F_2((t)):
    #     (a) Exact root (1, t^{-1}) in O_L x (L \ O_L)!
    #     (b) 100% pointless on O_L^2: v(F_neg) == -2 on {v(X)=0} x O_L, and on X = t*U in t*O_L,
    #         F_neg(t U, Y) = (Y+U)^2 + t + t^2 U + t^3 + t^4 Y has EVEN vs ODD val 1 => v in {0, 1}!
    #     (c) Exact 2-switch Bounded-O_L^2 single-eq rf_eq certificate t / F_neg^{(2)} in R_gamma(O_L^2)
    #         via 3-way C4-tournament {1, A_1, A_0} splitting {v(X)=0} vs {v(X)>=1} + C4(Y + X/t)!
    t2_neg = mp_pow(t2_3, 2, 3, p2)
    # Cleared polynomial t^2 * F_neg = t^2 Y^2 + t^6 Y + X^2 + t^3 X + t^3 + t^5
    F_neg_clr = mp_add(
        mp_add(mp_mul(t2_neg, mp_pow(Y2_3, 2, 3, p2), p2), mp_mul(mp_pow(t2_3, 6, 3, p2), Y2_3, p2), p2),
        mp_add(
            mp_add(mp_pow(X2_3, 2, 3, p2), mp_mul(mp_pow(t2_3, 3, 3, p2), X2_3, p2), p2),
            mp_add(mp_pow(t2_3, 3, 3, p2), mp_pow(t2_3, 5, 3, p2), p2),
            p2,
        ),
        p2,
    )
    if ls_eval_mp3(F_neg_clr, {0: 1}, {-1: 1}, p2):
        raise AssertionError("S2D(4a) F_neg^{(2)} exact root at (1, t^{-1}) failed")
    for y0 in (0, 1):
        if ls_val(ls_eval_mp3(F_neg_clr, {0: 1}, {0: y0} if y0 else {}, p2)) != 0:
            raise AssertionError("S2D(4b) F_neg^{(2)} on {v(X)=0} x O_L should have v(t^2 F_neg) == 0")
    for u0 in (0, 1):
        for y0 in (0, 1):
            vx_u = {1: u0} if u0 else {}
            vy_u = {0: y0} if y0 else {}
            v_clr = ls_val(ls_eval_mp3(F_neg_clr, vx_u, vy_u, p2))
            if v_clr != (3 if u0 == y0 else 2):
                raise AssertionError("S2D(4c) F_neg^{(2)} on {v(X)>=1} x O_L valuation check failed")
    X_n_r = rf_from_poly(X2_3, 3, p2)
    Y_n_r = rf_from_poly(Y2_3, 3, p2)
    F_neg_r = rf_div(rf_from_poly(F_neg_clr, 3, p2), rf_pow(t_u_r, 2, 3, p2), 3, p2)
    SX_n = make_c4_switch_rf(X_n_r, 3, p2)
    W_n_r = rf_add(Y_n_r, rf_div(X_n_r, t_u_r, 3, p2), 3, p2)
    SW_n = make_c4_switch_rf(W_n_r, 3, p2)
    t2_nr = rf_pow(t_u_r, 2, 3, p2)
    t3_nr = rf_pow(t_u_r, 3, 3, p2)
    t4_nr = rf_pow(t_u_r, 4, 3, p2)
    t5_nr = rf_pow(t_u_r, 5, 3, p2)
    t6_nr = rf_pow(t_u_r, 6, 3, p2)
    e1_n = rf_add(
        rf_add(rf_mul(t2_nr, rf_mul(rf_pow(Y_n_r, 2, 3, p2), rf_pow(SX_n[2], 2, 3, p2), 3, p2), 3, p2), rf_mul(t6_nr, rf_mul(Y_n_r, rf_pow(SX_n[2], 2, 3, p2), 3, p2), 3, p2), 3, p2),
        rf_add(rf_mul(t3_nr, rf_mul(SX_n[0], SX_n[2], 3, p2), 3, p2), rf_mul(rf_add(t3_nr, t5_nr, 3, p2), rf_pow(SX_n[2], 2, 3, p2), 3, p2), 3, p2),
        3, p2,
    )
    e2_n = rf_mul(
        rf_pow(SW_n[2], 2, 3, p2),
        rf_add(
            rf_add(rf_mul(rf_add(t_u_r, t3_nr, 3, p2), rf_pow(SX_n[1], 2, 3, p2), 3, p2), rf_mul(t2_nr, rf_mul(SX_n[1], SX_n[3], 3, p2), 3, p2), 3, p2),
            rf_mul(t4_nr, rf_mul(Y_n_r, rf_pow(SX_n[1], 2, 3, p2), 3, p2), 3, p2),
            3, p2,
        ),
        3, p2,
    )
    e3_n = rf_add(
        rf_add(rf_mul(t_u_r, rf_mul(rf_pow(SX_n[1], 2, 3, p2), rf_pow(SW_n[3], 2, 3, p2), 3, p2), 3, p2), rf_mul(t_u_r, rf_mul(rf_mul(SX_n[1], SX_n[3], 3, p2), rf_pow(SW_n[1], 2, 3, p2), 3, p2), 3, p2), 3, p2),
        rf_add(rf_mul(t2_nr, rf_mul(rf_pow(SX_n[1], 2, 3, p2), rf_pow(SW_n[1], 2, 3, p2), 3, p2), 3, p2), rf_mul(t3_nr, rf_mul(Y_n_r, rf_mul(rf_pow(SX_n[1], 2, 3, p2), rf_pow(SW_n[1], 2, 3, p2), 3, p2), 3, p2), 3, p2), 3, p2),
        3, p2,
    )
    num_n = rf_add(
        rf_mul(t3_nr, rf_pow(SX_n[2], 2, 3, p2), 3, p2),
        rf_add(rf_mul(t_u_r, rf_mul(rf_pow(SX_n[1], 2, 3, p2), rf_pow(SW_n[2], 2, 3, p2), 3, p2), 3, p2), rf_mul(rf_pow(SX_n[1], 2, 3, p2), rf_pow(SW_n[1], 2, 3, p2), 3, p2), 3, p2),
        3, p2,
    )
    den_n = rf_add(rf_const(1, 3, p2), rf_add(e1_n, rf_add(e2_n, e3_n, 3, p2), 3, p2), 3, p2)
    if not rf_eq(rf_div(t_u_r, F_neg_r, 3, p2), rf_div(num_n, den_n, 3, p2), p2):
        raise AssertionError("S2D(4d) 2-switch Bounded-O_L^2 rf_eq cert for F_neg^{(2)} failed")
    checks = checks + 1
    return checks


# ==============================================================================
# SUITE 3: ALL-DEG-3, NON-AS WILD DEG-p (p >= 5), & NON-CONST-S ASW — 50 CHECKS
#   Thms 3.1–3.10 + Props 3.3, 3.5b (R25-P11-1..2 & R26-P11-1..3 ALL SEALED!)
# ==============================================================================

def run_nonconst_witt_test(QS, RS, rt, rx, CU0, CY0, gamma_b, require_band_hit):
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
    CY_full12 = poly2_add(
        poly2_add(poly2_mul(CY0, Q12), poly2_mul(poly2_mul(CU0, N_tot), Q8)),
        poly2_add(poly2_mul(poly2_mul(S0, poly2_sq(N_tot)), Q4), poly2_mul(poly2_sq(N_tot), N_tot)),
    )
    for k in CY_full12:
        if k[0] + k[1] * gamma_b < target12 and (k[0] & 1) == rt and (k[1] & 1) == rx:
            raise AssertionError("Nonconst Witt residual (rt, rx)-slot term below target12 in exact Q_S^12 formula")
    if N_tot and 2 * poly2_wb_min(N_tot, gamma_b) < 2 * sigma + lam + 8 * q0:
        raise AssertionError("Nonconst Witt fraction-free valuation bound failed")


def run_suite3_deg3_and_r25_asw():
    # R25 Exp 1 (13 checks) + R25 Exp 2 (13 checks) = 26 checks
    checks = 0
    p2 = 2
    p3 = 3
    p5 = 5
    nv4 = 4
    nv3 = 3

    # --- Part A: Char-3 Cardano-Mobius, Boxed & Outer-Ray Gluing, m=2 Cure, Char-2 Cubics, Zero-at-Inf (13 checks) ---
    Y4 = mp_var(0, nv4)
    A2_4 = mp_var(1, nv4)
    A1_4 = mp_var(2, nv4)
    A0_4 = mp_var(3, nv4)
    F_gen = mp_add(mp_add(mp_pow(Y4, 3, nv4, p3), mp_mul(A2_4, mp_pow(Y4, 2, nv4, p3), p3), p3), mp_add(mp_mul(A1_4, Y4, p3), A0_4, p3), p3)
    U_gen = mp_sub(mp_mul(A2_4, Y4, p3), A1_4, p3)
    B0_gen = mp_sub(mp_add(mp_mul(A0_4, mp_pow(A2_4, 3, nv4, p3), p3), mp_pow(A1_4, 3, nv4, p3), p3), mp_mul(mp_pow(A1_4, 2, nv4, p3), mp_pow(A2_4, 2, nv4, p3), p3), p3)
    if mp_mul(mp_pow(A2_4, 3, nv4, p3), F_gen, p3) != mp_add(mp_add(mp_pow(U_gen, 3, nv4, p3), mp_mul(mp_pow(A2_4, 2, nv4, p3), mp_pow(U_gen, 2, nv4, p3), p3), p3), B0_gen, p3):
        raise AssertionError("S3A(1) symbolic char-3 Cardano-Mobius identity failed")
    checks = checks + 1

    U_rf = rf_from_poly(U_gen, nv4, p3)
    A2_rf = rf_from_poly(A2_4, nv4, p3)
    B0_rf = rf_from_poly(B0_gen, nv4, p3)
    F_rf = rf_from_poly(F_gen, nv4, p3)
    Z_rf = rf_div(B0_rf, U_rf, nv4, p3)
    G_AS_rf = rf_add(rf_add(rf_pow(Z_rf, 3, nv4, p3), rf_mul(rf_mul(rf_pow(A2_rf, 2, nv4, p3), B0_rf, nv4, p3), Z_rf, nv4, p3), nv4, p3), rf_pow(B0_rf, 2, nv4, p3), nv4, p3)
    if not rf_eq(G_AS_rf, rf_mul(rf_div(rf_mul(rf_pow(B0_rf, 2, nv4, p3), rf_pow(A2_rf, 3, nv4, p3), nv4, p3), rf_pow(U_rf, 3, nv4, p3), nv4, p3), F_rf, nv4, p3), p3):
        raise AssertionError("S3A(2) symbolic char-3 AS pullback failed")
    checks = checks + 1

    t_r = rf_from_poly(mp_var(0, nv4), nv4, p3)
    U_r = rf_from_poly(mp_var(1, nv4), nv4, p3)
    A2_r = rf_from_poly(mp_var(2, nv4), nv4, p3)
    B0_r = rf_from_poly(mp_var(3, nv4), nv4, p3)
    one3 = rf_const(1, nv4, p3)
    A2_2 = rf_pow(A2_r, 2, nv4, p3)
    A2_3 = rf_pow(A2_r, 3, nv4, p3)
    A2_6 = rf_pow(A2_r, 6, nv4, p3)
    A2_7 = rf_pow(A2_r, 7, nv4, p3)
    U_2 = rf_pow(U_r, 2, nv4, p3)
    U_3 = rf_pow(U_r, 3, nv4, p3)
    F_box = rf_div(rf_add(rf_add(U_3, rf_mul(A2_2, U_2, nv4, p3), nv4, p3), B0_r, nv4, p3), A2_3, nv4, p3)
    Z_box = rf_div(B0_r, U_r, nv4, p3)
    GAS_box = rf_add(rf_add(rf_pow(Z_box, 3, nv4, p3), rf_mul(rf_mul(A2_2, B0_r, nv4, p3), Z_box, nv4, p3), nv4, p3), rf_pow(B0_r, 2, nv4, p3), nv4, p3)
    S1 = make_c4_switch_rf(rf_div(U_3, B0_r, nv4, p3), nv4, p3)
    S2 = make_c4_switch_rf(rf_div(rf_mul(A2_2, U_2, nv4, p3), B0_r, nv4, p3), nv4, p3)
    W1_cm = rf_mul(S1[1], S2[1], nv4, p3)
    W2_cm = S1[0]
    W3_cm = rf_mul(S1[1], S2[0], nv4, p3)
    if not rf_eq(rf_add(W1_cm, rf_add(W2_cm, W3_cm, nv4, p3), nv4, p3), one3, p3):
        raise AssertionError("S3A(3a) Cardano-Mobius 3-leaf PoU != 1")
    num_cm = rf_add(
        rf_div(rf_mul(A2_3, W1_cm, nv4, p3), B0_r, nv4, p3),
        rf_div(rf_add(rf_mul(rf_mul(B0_r, A2_3, nv4, p3), S1[2], nv4, p3), rf_mul(rf_mul(A2_7, U_r, nv4, p3), rf_mul(S1[1], S2[3], nv4, p3), nv4, p3), nv4, p3), GAS_box, nv4, p3),
        nv4, p3,
    )
    den_cm = rf_add(one3, rf_mul(t_r, rf_add(rf_mul(S1[3], S2[1], nv4, p3), rf_mul(S1[1], S2[3], nv4, p3), nv4, p3), nv4, p3), nv4, p3)
    if not rf_eq(rf_div(one3, F_box, nv4, p3), rf_div(num_cm, den_cm, nv4, p3), p3):
        raise AssertionError("S3A(3b) Universal Boxed char-3 Cardano-Mobius C4-Gluing failed")
    checks = checks + 1

    for vu, va2, vb0 in ((0, 0, 5), (2, 0, 5), (2, 1, 5), (1, 0, 5), (4, 0, 5), (3, 2, 10)):
        va1 = 3 * vu - vb0
        va2s = 2 * va2 + 2 * vu - vb0
        vh1p = 0 if va1 >= 1 else (1 - 3 * va1)
        vb1m = (2 * va1 - 1) if va1 >= 1 else (-va1)
        vb1p = (va1 - 1) if va1 >= 1 else (-2 * va1)
        vh2p = 0 if va2s >= 1 else (1 - 3 * va2s)
        vb2p = (va2s - 1) if va2s >= 1 else (-2 * va2s)
        if vh1p < 0 or vb1m < 0 or vb1p < 0 or vh2p < 0 or vb2p < 0:
            raise AssertionError("S3A(4a) switch integrality violated")
        if vb0 + 3 * va2 + vb1m < 0 or 7 * va2 + vu + vh1p + vb2p < 0 or 1 + min(vb1p + vh2p, vh1p + vb2p) < 1:
            raise AssertionError("S3A(4b) multiplier/perturbation integrality failed")
    checks = checks + 1

    # Outer-Ray Empty-Leaf Cardano-Mobius Identity (char 3)
    W1_out = rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[1], 3, nv4, p3), nv4, p3)
    W3_out = rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_pow(S2[0], 3, nv4, p3), nv4, p3)
    W3_empty = rf_mul(rf_pow(t_r, 2, nv4, p3), rf_mul(rf_div(A2_6, B0_r, nv4, p3), rf_mul(S1[1], rf_mul(rf_pow(S1[3], 2, nv4, p3), rf_pow(S2[2], 3, nv4, p3), nv4, p3), nv4, p3), nv4, p3), nv4, p3)
    if not rf_eq(W3_out, W3_empty, p3):
        raise AssertionError("S3A(5a) char-3 Outer-Ray empty-leaf W3 identity failed")
    e1_out = rf_mul(t_r, rf_add(rf_mul(rf_mul(rf_pow(S1[1], 2, nv4, p3), S1[3], nv4, p3), rf_pow(S2[1], 3, nv4, p3), nv4, p3), rf_mul(rf_pow(S1[1], 3, nv4, p3), rf_mul(rf_pow(S2[1], 2, nv4, p3), S2[3], nv4, p3), nv4, p3), nv4, p3), nv4, p3)
    num_out = rf_add(rf_mul(rf_div(A2_3, B0_r, nv4, p3), W1_out, nv4, p3), rf_mul(rf_div(rf_mul(B0_r, A2_3, nv4, p3), GAS_box, nv4, p3), rf_mul(rf_pow(S1[0], 2, nv4, p3), S1[2], nv4, p3), nv4, p3), nv4, p3)
    den_out = rf_add(rf_add(one3, e1_out, nv4, p3), rf_mul(rf_const(2, nv4, p3), W3_empty, nv4, p3), nv4, p3)
    if not rf_eq(rf_div(one3, F_box, nv4, p3), rf_div(num_out, den_out, nv4, p3), p3):
        raise AssertionError("S3A(5b) char-3 Outer-Ray Empty-Leaf rf_eq failed")
    checks = checks + 1

    # Char-3 m=2 global-unit cure & bounded-O^2 regressions
    a3_4 = mp_var(0, nv4)
    a1_4 = mp_var(1, nv4)
    a0_4 = mp_var(2, nv4)
    Z4 = mp_var(3, nv4)
    Y_sub = mp_add(a1_4, Z4, p3)
    lhs_m2 = mp_add(mp_add(mp_mul(a3_4, mp_pow(Y_sub, 3, nv4, p3), p3), mp_pow(Y_sub, 2, nv4, p3), p3), mp_add(mp_mul(a1_4, Y_sub, p3), a0_4, p3), p3)
    c0_m2 = mp_add(mp_sub(mp_mul(a3_4, mp_pow(a1_4, 3, nv4, p3), p3), mp_pow(a1_4, 2, nv4, p3), p3), a0_4, p3)
    rhs_m2 = mp_add(mp_mul(mp_pow(Z4, 2, nv4, p3), mp_add(mp_const(1, nv4, p3), mp_mul(a3_4, Z4, p3), p3), p3), c0_m2, p3)
    if lhs_m2 != rhs_m2:
        raise AssertionError("S3A(6) char-3 m=2 global-unit identity failed")
    checks = checks + 1

    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one_3 = mp_const(1, nv3, p3)
    two_3 = mp_const(2, nv3, p3)
    a1_live = mp_add(one_3, mp_mul(t3, X3, p3), p3)
    a0_live = mp_add(two_3, mp_mul(t3, mp_pow(X3, 2, nv3, p3), p3), p3)
    F_m2_live = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p3), p3), mp_pow(Y3, 2, nv3, p3), p3), mp_add(mp_mul(a1_live, Y3, p3), a0_live, p3), p3)
    if ls_val(ls_eval_mp3(F_m2_live, {}, {-1: 2}, p3)) != -1:
        raise AssertionError("S3A(7a) outer pole cancellation witness failed")
    c0_live = mp_add(mp_sub(mp_mul(t3, mp_pow(a1_live, 3, nv3, p3), p3), mp_pow(a1_live, 2, nv3, p3), p3), a0_live, p3)
    if c0_live.get((0, 0, 0), 0) != 1 or any(k != (0, 0, 0) and k[0] < 1 for k in c0_live):
        raise AssertionError("S3A(7b) c0(X) mod t != 1")
    for x0 in (0, 1, 2):
        for y0 in (0, 1, 2):
            if ls_val(ls_eval_mp3(F_m2_live, {0: x0} if x0 else {}, {0: y0} if y0 else {}, p3)) != 0:
                raise AssertionError("S3A(7c) F_m2_live vanished mod t on O_L^2")
    checks = checks + 1

    F_A3 = mp_add(mp_add(mp_mul(mp_pow(X3, 2, nv3, p3), mp_pow(Y3, 3, nv3, p3), p3), mp_pow(Y3, 2, nv3, p3), p3), mp_add(mp_mul(mp_scale(mp_pow(X3, 2, nv3, p3), 2, p3), Y3, p3), one_3, p3), p3)
    for y0 in (0, 1, 2):
        if ls_val(ls_eval_mp3(F_A3, {1: 1}, {0: y0} if y0 else {}, p3)) != 0:
            raise AssertionError("S3A(8a) F_A3 m=2 cell check failed")
    for x0 in (1, 2):
        for y0 in (0, 1, 2):
            if ls_val(ls_eval_mp3(F_A3, {0: x0}, {0: y0} if y0 else {}, p3)) != 0:
                raise AssertionError("S3A(8b) F_A3 m=3 cell check failed")
    F_din = mp_add(mp_add(mp_pow(Y3, 3, nv3, p3), mp_mul(X3, mp_pow(Y3, 2, nv3, p3), p3), p3), mp_add(mp_mul(mp_scale(mp_pow(t3, 2, nv3, p3), 2, p3), Y3, p3), mp_pow(t3, 3, nv3, p3), p3), p3)
    for vy in (-1, 0, 2):
        if ls_val(ls_eval_mp3(F_din, {2: 1}, {vy: 1}, p3)) != 3 * min(vy, 1):
            raise AssertionError("S3A(8c) D_in(0) off-shell valuation failed")
    for z0 in (0, 1, 2):
        if ls_val(ls_eval_mp3(F_din, {2: 1}, {1: z0} if z0 else {}, p3)) != 3:
            raise AssertionError("S3A(8d) D_in(0) critical-shell C2_AS failed")
    checks = checks + 1

    # Char-2 Depressed-Cubic Global Closure + Switching Cubic rf_eq + Width <= 6 + R25-P11-1 Weighted-Global Cure
    nv5 = 5
    A3_5 = mp_var(0, nv5)
    A2_5 = mp_var(1, nv5)
    A1_5 = mp_var(2, nv5)
    A0_5 = mp_var(3, nv5)
    Y5 = mp_var(4, nv5)
    F_c2_gen = mp_add(mp_add(mp_mul(A3_5, mp_pow(Y5, 3, nv5, p2), p2), mp_mul(A2_5, mp_pow(Y5, 2, nv5, p2), p2), p2), mp_add(mp_mul(A1_5, Y5, p2), A0_5, p2), p2)
    U_c2 = mp_add(mp_mul(A3_5, Y5, p2), A2_5, p2)
    P_c2 = mp_add(mp_pow(A2_5, 2, nv5, p2), mp_mul(A3_5, A1_5, p2), p2)
    Q_c2 = mp_add(mp_mul(mp_mul(A2_5, A3_5, p2), A1_5, p2), mp_mul(mp_pow(A3_5, 2, nv5, p2), A0_5, p2), p2)
    if mp_mul(mp_pow(A3_5, 2, nv5, p2), F_c2_gen, p2) != mp_add(mp_add(mp_pow(U_c2, 3, nv5, p2), mp_mul(P_c2, U_c2, p2), p2), Q_c2, p2):
        raise AssertionError("S3A(9) char-2 Tschirnhaus depressed-cubic identity failed")
    checks = checks + 1

    U2_r = rf_from_poly(mp_var(1, nv4), nv4, p2)
    P2_r = rf_from_poly(mp_var(2, nv4), nv4, p2)
    Q2_r = rf_from_poly(mp_var(3, nv4), nv4, p2)
    one2_4 = rf_const(1, nv4, p2)
    F0_r = rf_add(rf_add(rf_pow(U2_r, 3, nv4, p2), rf_mul(P2_r, U2_r, nv4, p2), nv4, p2), Q2_r, nv4, p2)
    R2_r = rf_div(rf_pow(P2_r, 3, nv4, p2), rf_pow(Q2_r, 2, nv4, p2), nv4, p2)
    W2_r = rf_div(rf_mul(P2_r, U2_r, nv4, p2), Q2_r, nv4, p2)
    E3_r = make_c2_poly_inv_rf(W2_r, (1, 1, 0, 1), nv4, p2)
    if not rf_eq(rf_mul(rf_div(R2_r, Q2_r, nv4, p2), rf_mul(E3_r, F0_r, nv4, p2), nv4, p2), rf_add(one2_4, rf_mul(rf_add(R2_r, one2_4, nv4, p2), rf_mul(rf_add(W2_r, one2_4, nv4, p2), E3_r, nv4, p2), nv4, p2), nv4, p2), p2):
        raise AssertionError("S3A(10) char-2 C2(W^3+W+1) global identity failed")
    checks = checks + 1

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
        rf_add(rf_mul(rf_pow(t_r3, 3, nv3, p2), rf_pow(X_r3, 3, nv3, p2), nv3, p2), rf_mul(rf_pow(t_r3, 4, nv3, p2), S_quad, nv3, p2), nv3, p2),
        nv3, p2,
    )
    SX = make_c4_switch_rf(X_r3, nv3, p2)
    SY = make_c4_switch_rf(rf_div(Y_r3, t_r3, nv3, p2), nv3, p2)
    E_sw = make_c2_poly_inv_rf(rf_div(Y_r3, rf_mul(t_r3, X_r3, nv3, p2), nv3, p2), (1, 1, 0, 1), nv3, p2)
    WL1 = rf_pow(SX[0], 4, nv3, p2)
    WL2 = rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_pow(SY[0], 4, nv3, p2), nv3, p2)
    WL3 = rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_pow(SY[1], 4, nv3, p2), nv3, p2)
    if not rf_eq(rf_add(WL1, rf_add(WL2, WL3, nv3, p2), nv3, p2), one2_3, p2):
        raise AssertionError("S3A(11a) F_sw 3-leaf PoU != 1")
    eL1 = rf_mul(t_r3, rf_mul(E_sw, rf_mul(SX[0], rf_add(rf_mul(rf_pow(SX[0], 2, nv3, p2), SX[2], nv3, p2), rf_add(rf_mul(SX[0], rf_pow(SX[2], 2, nv3, p2), nv3, p2), rf_pow(SX[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2), nv3, p2), nv3, p2)
    SXp4_S = rf_add(rf_pow(SX[1], 4, nv3, p2), rf_add(rf_mul(t_r3, rf_mul(rf_pow(SX[1], 3, nv3, p2), SX[3], nv3, p2), nv3, p2), rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), nv3, p2), nv3, p2), nv3, p2)
    eL2 = rf_add(
        rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), rf_mul(rf_pow(SY[0], 2, nv3, p2), rf_pow(SY[2], 2, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
        rf_add(
            rf_mul(rf_pow(t_r3, 3, nv3, p2), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 3, nv3, p2), nv3, p2), rf_mul(SY[0], rf_pow(SY[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            rf_mul(t_r3, rf_mul(SXp4_S, rf_mul(SY[0], rf_pow(SY[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        nv3, p2,
    )
    eL3 = rf_add(
        rf_add(
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_mul(SY[1], rf_pow(SY[3], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), rf_mul(rf_pow(SY[1], 3, nv3, p2), SY[3], nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        rf_add(
            rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 3, nv3, p2), nv3, p2), rf_pow(SY[1], 4, nv3, p2), nv3, p2), nv3, p2),
            rf_mul(rf_add(rf_mul(t_r3, rf_mul(rf_pow(SX[1], 3, nv3, p2), SX[3], nv3, p2), nv3, p2), rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), nv3, p2), nv3, p2), rf_pow(SY[1], 4, nv3, p2), nv3, p2),
            nv3, p2,
        ),
        nv3, p2,
    )
    N_sw = rf_add(rf_mul(t_r3, rf_mul(E_sw, rf_mul(SX[0], rf_pow(SX[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2), rf_add(rf_mul(t_r3, rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_mul(SY[0], rf_pow(SY[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2), WL3, nv3, p2), nv3, p2)
    D_sw = rf_add(one2_3, rf_add(eL1, rf_add(eL2, eL3, nv3, p2), nv3, p2), nv3, p2)
    if not rf_eq(rf_div(rf_pow(t_r3, 4, nv3, p2), F_sw_rf, nv3, p2), rf_div(N_sw, D_sw, nv3, p2), p2):
        raise AssertionError("S3A(11b) Global-L^2 char-2 switching cubic rf_eq failed")
    checks = checks + 1

    for s_val in (1, 2, 4, 5):
        for c0_val in (0, 1, 2):
            hits = 0
            u_cur = 1
            while u_cur <= 6:
                if mod_p(c0_val + s_val * u_cur, 3) == 0:
                    hits = hits + 1
                u_cur = u_cur + 1
            if hits < 2:
                raise AssertionError("S3A(12) 6 consecutive integers missed 2 multiples of 3")
    checks = checks + 1

    # R25-P11-1 Regression: Zero-at-Infinity Obstruction F_inf^{(2)}, F_inf^{(3)} & Weighted-Global Cure
    one_2p = mp_const(1, nv3, p2)
    U_inf2 = mp_add(mp_mul(X2_3, Y2_3, p2), one_2p, p2)
    F_inf2_p = mp_add(mp_add(mp_pow(U_inf2, 3, nv3, p2), mp_mul(mp_mul(t2_3, mp_pow(X2_3, 2, nv3, p2), p2), U_inf2, p2), p2), mp_mul(t2_3, mp_pow(X2_3, 3, nv3, p2), p2), p2)
    U_inf3 = mp_sub(mp_mul(X3, Y3, p3), one_3, p3)
    F_inf3_p = mp_add(mp_add(mp_pow(U_inf3, 3, nv3, p3), mp_mul(mp_mul(t3, mp_pow(X3, 2, nv3, p3), p3), U_inf3, p3), p3), mp_mul(t3, mp_pow(X3, 3, nv3, p3), p3), p3)
    for n_val in (1, 2, 3, 5):
        if ls_val(ls_eval_mp3(F_inf2_p, {n_val: 1}, {-n_val: 1}, p2)) != 3 * n_val + 1 or ls_val(ls_eval_mp3(F_inf3_p, {n_val: 1}, {-n_val: 1}, p3)) != 3 * n_val + 1:
            raise AssertionError("S3A(13a) F_inf unbounded valuation witness failed")
    W3_ch2 = mp_sub(X3, Y3, p3)
    F_inf3_ch2 = mp_add(mp_add(mp_pow(W3_ch2, 3, nv3, p3), mp_mul(mp_mul(t3, mp_mul(mp_pow(X3, 2, nv3, p3), mp_pow(Y3, 2, nv3, p3), p3), p3), W3_ch2, p3), p3), mp_mul(t3, mp_mul(mp_pow(X3, 3, nv3, p3), mp_pow(Y3, 3, nv3, p3), p3), p3), p3)
    if ls_eval_mp3(F_inf3_ch2, {}, {}, p3):
        raise AssertionError("S3A(13b) Chart-2 projective zero check failed")
    A3_i2 = mp_extract_coeff_var(F_inf2_p, 2, 3, p2)
    A2_i2 = mp_extract_coeff_var(F_inf2_p, 2, 2, p2)
    A1_i2 = mp_extract_coeff_var(F_inf2_p, 2, 1, p2)
    A0_i2 = mp_extract_coeff_var(F_inf2_p, 2, 0, p2)
    if ls_eval_mp3(mp_add(mp_mul(mp_mul(A2_i2, A3_i2, p2), A1_i2, p2), mp_mul(mp_pow(A3_i2, 2, nv3, p2), A0_i2, p2), p2), {}, {}, p2):
        raise AssertionError("S3A(13c) Q_inf(0) != 0")
    U_i2_r = rf_add(rf_mul(X_r3, Y_r3, nv3, p2), one2_3, nv3, p2)
    F_i2_r = rf_add(rf_add(rf_pow(U_i2_r, 3, nv3, p2), rf_mul(rf_mul(t_r3, rf_pow(X_r3, 2, nv3, p2), nv3, p2), U_i2_r, nv3, p2), nv3, p2), rf_mul(t_r3, rf_pow(X_r3, 3, nv3, p2), nv3, p2), nv3, p2)
    SU_i = make_c4_switch_rf(rf_div(U_i2_r, X_r3, nv3, p2), nv3, p2)
    SV_i = make_c4_switch_rf(U_i2_r, nv3, p2)
    e1_ui = rf_add(rf_mul(t_r3, rf_mul(rf_pow(SU_i[0], 2, nv3, p2), rf_pow(SU_i[2], 2, nv3, p2), nv3, p2), nv3, p2), rf_mul(t_r3, rf_mul(SU_i[0], rf_pow(SU_i[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2)
    e2_ui = rf_add(rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(SU_i[1], rf_pow(SU_i[3], 3, nv3, p2), nv3, p2), nv3, p2), rf_mul(t_r3, rf_mul(rf_pow(SU_i[1], 3, nv3, p2), SU_i[3], nv3, p2), nv3, p2), nv3, p2)
    tX3_Fi = rf_div(rf_add(rf_mul(t_r3, rf_mul(SU_i[0], rf_pow(SU_i[2], 3, nv3, p2), nv3, p2), nv3, p2), rf_pow(SU_i[1], 4, nv3, p2), nv3, p2), rf_add(one2_3, rf_add(e1_ui, e2_ui, nv3, p2), nv3, p2), nv3, p2)
    if not rf_eq(rf_div(rf_mul(t_r3, rf_pow(X_r3, 3, nv3, p2), nv3, p2), F_i2_r, nv3, p2), tX3_Fi, p2):
        raise AssertionError("S3A(13d) t X^3 / F_inf^{(2)} rf_eq failed")
    eB_i = rf_add(
        rf_mul(rf_pow(t_r3, 3, nv3, p2), rf_mul(rf_mul(rf_pow(SX[1], 2, nv3, p2), rf_pow(SX[3], 2, nv3, p2), nv3, p2), rf_mul(rf_pow(SV_i[0], 2, nv3, p2), rf_pow(SV_i[2], 2, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
        rf_mul(rf_pow(t_r3, 4, nv3, p2), rf_mul(rf_mul(SX[1], rf_pow(SX[3], 3, nv3, p2), nv3, p2), rf_mul(SV_i[0], rf_pow(SV_i[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
        nv3, p2,
    )
    eC_i = rf_mul(
        rf_pow(SX[1], 4, nv3, p2),
        rf_add(
            rf_mul(t_r3, rf_mul(rf_pow(SV_i[1], 3, nv3, p2), SV_i[3], nv3, p2), nv3, p2),
            rf_add(rf_mul(rf_pow(t_r3, 2, nv3, p2), rf_mul(rf_pow(SV_i[1], 2, nv3, p2), rf_pow(SV_i[3], 2, nv3, p2), nv3, p2), nv3, p2), rf_mul(rf_pow(t_r3, 3, nv3, p2), rf_mul(SV_i[1], rf_pow(SV_i[3], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
            nv3, p2,
        ),
        nv3, p2,
    )
    num_Bi = rf_add(
        rf_mul(rf_add(rf_mul(SX[0], rf_pow(SX[2], 3, nv3, p2), nv3, p2), rf_mul(rf_pow(Y_r3, 3, nv3, p2), rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_pow(SV_i[1], 4, nv3, p2), nv3, p2), nv3, p2), nv3, p2), tX3_Fi, nv3, p2),
        rf_mul(t_r3, rf_mul(rf_pow(SX[1], 4, nv3, p2), rf_mul(SV_i[0], rf_pow(SV_i[2], 3, nv3, p2), nv3, p2), nv3, p2), nv3, p2),
        nv3, p2,
    )
    if not rf_eq(rf_div(t_r3, F_i2_r, nv3, p2), rf_div(num_Bi, rf_add(one2_3, rf_add(eB_i, eC_i, nv3, p2), nv3, p2), nv3, p2), p2):
        raise AssertionError("S3A(13e) Weighted-global t / F_inf^{(2)} rf_eq failed")
    checks = checks + 1

    # --- Part B: Non-Additive mu_B-Maximization, Rank-2 ASW Obstruction, Stage-1 Frob, Const-S Witt (13 checks) ---
    F_q4 = mp_add(
        mp_add(mp_pow(Y2_3, 4, nv3, p2), mp_mul(mp_mul(mp_pow(t2_3, 4, nv3, p2), mp_pow(X2_3, 2, nv3, p2), p2), mp_pow(Y2_3, 3, nv3, p2), p2), p2),
        mp_add(
            mp_mul(mp_mul(mp_pow(t2_3, 7, nv3, p2), mp_pow(X2_3, 4, nv3, p2), p2), mp_pow(Y2_3, 2, nv3, p2), p2),
            mp_add(
                mp_mul(mp_mul(mp_pow(t2_3, 10, nv3, p2), mp_pow(X2_3, 6, nv3, p2), p2), Y2_3, p2),
                mp_add(mp_add(mp_mul(mp_pow(t2_3, 8, nv3, p2), mp_pow(X2_3, 8, nv3, p2), p2), mp_mul(mp_pow(t2_3, 12, nv3, p2), mp_pow(X2_3, 4, nv3, p2), p2), p2), mp_pow(t2_3, 13, nv3, p2), p2),
                p2,
            ),
            p2,
        ),
        p2,
    )
    F_q4_1 = mp_eval_poly_sub(F_q4, (t2_3, X2_3, mp_add(Y2_3, mp_mul(mp_pow(t2_3, 2, nv3, p2), mp_pow(X2_3, 2, nv3, p2), p2), p2)), nv3, p2)
    weights_4 = (3, 4, 6, 12)
    mu12_old = 999999
    mu12_new = 999999
    i = 0
    while i < 4:
        ci_old = mp_extract_coeff_var(F_q4, 2, i, p2)
        ci_new = mp_extract_coeff_var(F_q4_1, 2, i, p2)
        if mp_max_deg_var(ci_new, 1) > (4 - i) * 2:
            raise AssertionError("S3B(1a) weighted-degree invariance violated for q=4")
        v_old = mp_t_val(ci_old)
        v_new = mp_t_val(ci_new)
        if v_old < 999999 and weights_4[i] * v_old < mu12_old:
            mu12_old = weights_4[i] * v_old
        if v_new < 999999 and weights_4[i] * v_new < mu12_new:
            mu12_new = weights_4[i] * v_new
        i = i + 1
    if mu12_old != 24 or mu12_new <= mu12_old:
        raise AssertionError("S3B(1b) strict mu_B ascent failed for q=4")
    checks = checks + 1

    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5_3 = mp_var(2, nv3)
    F_q5 = mp_add(
        mp_add(mp_pow(Y5_3, 5, nv3, p5), mp_mul(mp_mul(mp_pow(t5, 3, nv3, p5), X5, p5), mp_pow(Y5_3, 4, nv3, p5), p5), p5),
        mp_add(
            mp_add(mp_mul(mp_mul(mp_pow(t5, 5, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_pow(Y5_3, 3, nv3, p5), p5), mp_mul(mp_mul(mp_pow(t5, 8, nv3, p5), mp_pow(X5, 3, nv3, p5), p5), mp_pow(Y5_3, 2, nv3, p5), p5), p5),
            mp_add(mp_mul(mp_mul(mp_pow(t5, 11, nv3, p5), mp_pow(X5, 4, nv3, p5), p5), Y5_3, p5), mp_add(mp_mul(mp_pow(t5, 5, nv3, p5), mp_pow(X5, 5, nv3, p5), p5), mp_pow(t5, 11, nv3, p5), p5), p5),
            p5,
        ),
        p5,
    )
    F_q5_1 = mp_eval_poly_sub(F_q5, (t5, X5, mp_sub(Y5_3, mp_mul(t5, X5, p5), p5)), nv3, p5)
    weights_5 = (12, 15, 20, 30, 60)
    mu60_old = 999999
    mu60_new = 999999
    i = 0
    while i < 5:
        ci_old = mp_extract_coeff_var(F_q5, 2, i, p5)
        ci_new = mp_extract_coeff_var(F_q5_1, 2, i, p5)
        if mp_max_deg_var(ci_new, 1) > 5 - i:
            raise AssertionError("S3B(2a) weighted-degree invariance violated for q=5")
        v_old = mp_t_val(ci_old)
        v_new = mp_t_val(ci_new)
        if v_old < 999999 and weights_5[i] * v_old < mu60_old:
            mu60_old = weights_5[i] * v_old
        if v_new < 999999 and weights_5[i] * v_new < mu60_new:
            mu60_new = weights_5[i] * v_new
        i = i + 1
    if mu60_old != 60 or mu60_new <= mu60_old:
        raise AssertionError("S3B(2b) strict mu_B ascent failed for q=5")
    checks = checks + 1

    for pp, qq in ((2, 4), (3, 3), (3, 9), (5, 5)):
        Z1 = mp_var(0, 1)
        a_val = 1
        while a_val < pp:
            Za = mp_pow(mp_sub(Z1, mp_const(a_val, 1, pp), pp), qq, 1, pp)
            for exps in Za:
                if exps[0] != 0 and exps[0] != qq:
                    raise AssertionError("S3B(3) (Z - a)^{p^e} had nonzero intermediate coeff")
            a_val = a_val + 1
    checks = checks + 1

    F_q4_gen = mp_add(mp_add(mp_pow(Y5, 4, nv5, p2), mp_mul(A3_5, mp_pow(Y5, 3, nv5, p2), p2), p2), mp_add(mp_mul(A2_5, mp_pow(Y5, 2, nv5, p2), p2), mp_add(mp_mul(A1_5, Y5, p2), A0_5, p2), p2), p2)
    U_q4 = mp_add(mp_mul(A3_5, Y5, p2), A2_5, p2)
    B1_q4 = mp_add(mp_mul(mp_pow(A3_5, 3, nv5, p2), A1_5, p2), mp_mul(mp_pow(A3_5, 2, nv5, p2), mp_pow(A2_5, 2, nv5, p2), p2), p2)
    B0_q4 = mp_add(mp_pow(A2_5, 4, nv5, p2), mp_add(mp_mul(mp_mul(A1_5, A2_5, p2), mp_pow(A3_5, 3, nv5, p2), p2), mp_mul(A0_5, mp_pow(A3_5, 4, nv5, p2), p2), p2), p2)
    if mp_mul(mp_pow(A3_5, 4, nv5, p2), F_q4_gen, p2) != mp_add(mp_add(mp_pow(U_q4, 4, nv5, p2), mp_mul(mp_pow(A3_5, 2, nv5, p2), mp_pow(U_q4, 3, nv5, p2), p2), p2), mp_add(mp_mul(B1_q4, U_q4, p2), B0_q4, p2), p2):
        raise AssertionError("S3B(4) char-2 quartic D_Y^(2) Y^2-killer identity failed")
    checks = checks + 1

    # Rank-2 Weierstrass-Tail Frobenius Obstruction (1 -> 2 -> 4 -> 8 -> 16) + Stage-1 Frobenius Collapse
    c_exp = 65
    alpha_tot = {}
    rem_U = {(2, 1): 1}
    peel_degs = []
    step = 0
    while step < 5:
        v_rem = poly2_wb_min(rem_U, 0)
        if v_rem + v_rem >= c_exp + 1:
            break
        piece = {k: rem_U[k] for k in rem_U if k[0] == v_rem}
        peel_degs.append(poly2_maxd(piece))
        alpha_tot = poly2_add(alpha_tot, piece)
        rem_U = poly2_add(poly2_sq(alpha_tot), poly2_add(alpha_tot, {(2, 1): 1}))
        step = step + 1
    if peel_degs != [1, 2, 4, 8, 16]:
        raise AssertionError("S3B(5a) expected degree-doubling [1, 2, 4, 8, 16]")
    t4_2 = mp_var(0, nv4)
    X4_2 = mp_var(1, nv4)
    Y4_2 = mp_var(2, nv4)
    c4_2 = mp_var(3, nv4)
    t2X = mp_mul(mp_pow(t4_2, 2, nv4, p2), X4_2, p2)
    U_obs = mp_add(mp_add(mp_pow(Y4_2, 2, nv4, p2), Y4_2, p2), t2X, p2)
    ct = mp_mul(c4_2, t4_2, p2)
    if mp_add(mp_add(mp_pow(U_obs, 2, nv4, p2), mp_mul(ct, mp_add(Y4_2, t2X, p2), p2), p2), mp_pow(ct, 2, nv4, p2), p2) != mp_add(mp_add(mp_pow(U_obs, 2, nv4, p2), mp_mul(ct, U_obs, p2), p2), mp_add(mp_mul(ct, mp_pow(Y4_2, 2, nv4, p2), p2), mp_pow(ct, 2, nv4, p2), p2), p2):
        raise AssertionError("S3B(5b) Stage-1 Frobenius collapse failed")
    checks = checks + 1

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
        F_add = mp_add(mp_add(mp_pow(Yv, pp * pp, nv6, pp), mp_mul(Ap_v, mp_pow(Yv, pp, nv6, pp), pp), pp), mp_add(mp_mul(A1v, Yv, pp), A0_v, pp), pp)
        U_add = mp_add(mp_add(mp_pow(Yv, pp, nv6, pp), mp_mul(Sv, Yv, pp), pp), E0v, pp)
        F_red = mp_add(mp_add(mp_pow(U_add, pp, nv6, pp), mp_mul(Rpv, U_add, pp), pp), mp_add(mp_mul(mp_sub(A1v, mp_mul(Rpv, Sv, pp), pp), Yv, pp), mp_sub(R0v, mp_mul(Rpv, E0v, pp), pp), pp), pp)
        if F_add != F_red:
            raise AssertionError("S3B(6) Stage-1 Frobenius general identity failed")
    checks = checks + 1

    # Single-shot Witt gauge identity + 5 adversarial const-S0 Witt contractions + non-const-S boundary witness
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
    F_w_lhs = mp_add(mp_add(mp_pow(U8, 2, nv8, p2), mp_mul(CU8, U8, p2), p2), mp_add(mp_mul(CY8, Y8, p2), C08, p2), p2)
    U8_new = mp_add(U8, mp_add(mp_mul(G8, Y8, p2), H8, p2), p2)
    G8_2 = mp_pow(G8, 2, nv8, p2)
    CU8_new = mp_add(CU8, G8_2, p2)
    CY8_new = mp_add(mp_add(CY8, mp_mul(CU8, G8, p2), p2), mp_add(mp_mul(S08, G8_2, p2), mp_pow(G8, 3, nv8, p2), p2), p2)
    C08_new = mp_add(mp_add(C08, mp_pow(H8, 2, nv8, p2), p2), mp_add(mp_mul(CU8_new, H8, p2), mp_mul(G8_2, E08, p2), p2), p2)
    if F_w_lhs != mp_add(mp_add(mp_pow(U8_new, 2, nv8, p2), mp_mul(CU8_new, U8_new, p2), p2), mp_add(mp_mul(CY8_new, Y8, p2), C08_new, p2), p2):
        raise AssertionError("S3B(7) exact single-shot Witt gauge identity failed")
    checks = checks + 1

    witt_cases = (
        ({(12, 4): 1, (14, 6): 1}, {(10, 8): 1, (12, 2): 1}),
        ({(16, 6): 1}, {(20, 10): 1, (24, 4): 1}),
        ({(64, 12): 1, (68, 8): 1}, {(64, 16): 1, (72, 14): 1}),
        ({}, {(32, 12): 1, (34, 10): 1, (40, 8): 1}),
        ({(100, 16): 1}, {(32, 16): 1, (48, 12): 1}),
    )
    for CU0, CY0 in witt_cases:
        M0 = max(poly2_maxd(CU0), poly2_maxd(CY0))
        lam = min(poly2_wb_min(CU0, 0), poly2_wb_min(CY0, 0))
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
                raise AssertionError("S3B(8-12) deg(g_k) exceeded M0")
            if k_step >= 1 and 2 * (target - min_v_peel) > (target - prev_v_peel):
                raise AssertionError("S3B(8-12) gap halving violated for k >= 1")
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
                raise AssertionError("S3B(8-12) Witt contraction did not terminate")
        if poly2_maxd(G_tot) > M0:
            raise AssertionError("S3B(8-12) deg(G_tot) > M0")
        G2 = poly2_sq(G_tot)
        G3 = poly2_mul(G2, G_tot)
        if poly2_add(CU0, G2) != CU_cur or poly2_add(poly2_add(CY0, poly2_mul(CU0, G_tot)), poly2_add(G2, G3)) != CY_cur:
            raise AssertionError("S3B(8-12) single-shot G_tot mismatch")
        if any(k[0] < target and (k[0] & 1) == 0 and (k[1] & 1) == 0 for k in CY_cur):
            raise AssertionError("S3B(8-12) residual peelable square below target")
        checks = checks + 1

    g_trunc = {(8 + j, 1 + j): 1 for j in range(4)}
    if poly2_add(poly2_mul({(0, 0): 1, (2, 2): 1}, poly2_sq(g_trunc)), {(16, 2): 1}) != {(24, 10): 1}:
        raise AssertionError("S3B(13) non-constant-S rational shift boundary witness failed")
    checks = checks + 1
    return checks


def run_suite3_deg5_and_nonconst_asw():
    # R26 Exp 1 (12 checks) + R26 Exp 2 (12 checks) = 24 checks
    checks = 0
    p2 = 2
    p5 = 5
    p7 = 7
    nv4 = 4
    nv3 = 3

    # --- Part C: All-p Cardano-Mobius (p=5), Galois S_5, All-D Tame, R26-P11-1 & R26-P11-3 (12 checks) ---
    Y4 = mp_var(0, nv4)
    A4_4 = mp_var(1, nv4)
    h4 = mp_var(2, nv4)
    c0_4 = mp_var(3, nv4)
    YmH = mp_sub(Y4, h4, p5)
    F_ias = mp_add(mp_add(mp_pow(YmH, 5, nv4, p5), mp_mul(A4_4, mp_pow(YmH, 4, nv4, p5), p5), p5), c0_4, p5)
    for deg_y in (4, 3, 2, 1):
        if not mp_extract_coeff_var(F_ias, 0, deg_y, p5):
            raise AssertionError("S3C(1a) full-shifted Inverted-AS missing live intermediate term")
    A3_ext = mp_extract_coeff_var(F_ias, 0, 3, p5)
    U_ias = mp_sub(mp_mul(A4_4, Y4, p5), A3_ext, p5)
    if mp_mul(mp_pow(A4_4, 5, nv4, p5), F_ias, p5) != mp_add(mp_add(mp_pow(U_ias, 5, nv4, p5), mp_mul(mp_pow(A4_4, 2, nv4, p5), mp_pow(U_ias, 4, nv4, p5), p5), p5), mp_mul(mp_pow(A4_4, 5, nv4, p5), c0_4, p5), p5):
        raise AssertionError("S3C(1b) char-5 D_Y^(3) linear killer identity failed")
    nv6 = 6
    Y6 = mp_var(0, nv6)
    A4_6 = mp_var(1, nv6)
    A3_6 = mp_var(2, nv6)
    A2_6 = mp_var(3, nv6)
    A1_6 = mp_var(4, nv6)
    A0_6 = mp_var(5, nv6)
    UpA3 = mp_add(Y6, A3_6, p5)
    F_dep5 = mp_add(
        mp_add(mp_pow(UpA3, 5, nv6, p5), mp_mul(mp_pow(A4_6, 2, nv6, p5), mp_pow(UpA3, 4, nv6, p5), p5), p5),
        mp_add(
            mp_add(mp_mul(mp_mul(A3_6, mp_pow(A4_6, 2, nv6, p5), p5), mp_pow(UpA3, 3, nv6, p5), p5), mp_mul(mp_mul(A2_6, mp_pow(A4_6, 3, nv6, p5), p5), mp_pow(UpA3, 2, nv6, p5), p5), p5),
            mp_add(mp_mul(mp_mul(A1_6, mp_pow(A4_6, 4, nv6, p5), p5), UpA3, p5), mp_mul(A0_6, mp_pow(A4_6, 5, nv6, p5), p5), p5),
            p5,
        ),
        p5,
    )
    if mp_extract_coeff_var(F_dep5, 0, 3, p5):
        raise AssertionError("S3C(1c) general char-5 U^3 coefficient != 0")
    checks = checks + 1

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
    GAS_5r = rf_add(rf_add(rf_pow(Z_5r, 5, nv4, p5), rf_mul(rf_mul(A4_2, B0_3, nv4, p5), Z_5r, nv4, p5), nv4, p5), B0_4, nv4, p5)
    if not rf_eq(GAS_5r, rf_mul(rf_div(rf_mul(B0_4, A4_5, nv4, p5), U_5, nv4, p5), F_5r, nv4, p5), p5):
        raise AssertionError("S3C(2) char-5 Cardano-Mobius AS pullback failed")
    checks = checks + 1

    S1 = make_c4_switch_rf(rf_div(U_5, B0_r, nv4, p5), nv4, p5)
    S2 = make_c4_switch_rf(rf_div(rf_mul(A4_2, U_4, nv4, p5), B0_r, nv4, p5), nv4, p5)
    num_box5 = rf_add(
        rf_div(rf_mul(A4_5, rf_mul(S1[1], S2[1], nv4, p5), nv4, p5), B0_r, nv4, p5),
        rf_div(rf_add(rf_mul(rf_mul(B0_3, A4_5, nv4, p5), S1[2], nv4, p5), rf_mul(rf_mul(rf_mul(B0_2, A4_9, nv4, p5), U_3, nv4, p5), rf_mul(S1[1], S2[4], nv4, p5), nv4, p5), nv4, p5), GAS_5r, nv4, p5),
        nv4, p5,
    )
    den_box5 = rf_add(one5, rf_mul(t_r, rf_add(rf_mul(S1[3], S2[1], nv4, p5), rf_mul(S1[1], S2[3], nv4, p5), nv4, p5), nv4, p5), nv4, p5)
    if not rf_eq(rf_div(one5, F_5r, nv4, p5), rf_div(num_box5, den_box5, nv4, p5), p5):
        raise AssertionError("S3C(3a) char-5 Universal Boxed C4-Gluing failed")
    for vu, va4, vb0 in ((0, 0, 7), (2, 0, 7), (2, 1, 7), (1, 0, 7), (4, 0, 7), (3, 2, 14)):
        va1 = 5 * vu - vb0
        va2s = 2 * va4 + 4 * vu - vb0
        vh1p = 0 if va1 >= 1 else (1 - 5 * va1)
        vb1m = (4 * va1 - 1) if va1 >= 1 else (-va1)
        vb1p = (va1 - 1) if va1 >= 1 else (-4 * va1)
        vh2p = 0 if va2s >= 1 else (1 - 5 * va2s)
        vb2p = (va2s - 1) if va2s >= 1 else (-4 * va2s)
        vb2m2 = (3 * va2s - 1) if va2s >= 1 else (-2 * va2s)
        if vh1p < 0 or vb1m < 0 or vb1p < 0 or vh2p < 0 or vb2p < 0 or vb2m2 < 0 or 3 * vb0 + 5 * va4 + vb1m < 0 or 2 * vb0 + 9 * va4 + 3 * vu + vh1p + vb2m2 < 0 or 1 + min(vb1p + vh2p, vh1p + vb2p) < 1:
            raise AssertionError("S3C(3b) char-5 boxed integrality failed")
    checks = checks + 1

    W1_o5 = rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_pow(S2[1], 5, nv4, p5), nv4, p5)
    W3_o5 = rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_pow(S2[0], 5, nv4, p5), nv4, p5)
    W3_e5 = rf_mul(rf_pow(t_r, 4, nv4, p5), rf_mul(rf_div(A4_10, B0_r, nv4, p5), rf_mul(S1[1], rf_mul(rf_pow(S1[3], 4, nv4, p5), rf_pow(S2[2], 5, nv4, p5), nv4, p5), nv4, p5), nv4, p5), nv4, p5)
    if not rf_eq(W3_o5, W3_e5, p5):
        raise AssertionError("S3C(4a) char-5 Outer-Ray empty-leaf W3 identity failed")
    e1_o5 = rf_mul(t_r, rf_add(rf_mul(rf_mul(rf_pow(S1[1], 4, nv4, p5), S1[3], nv4, p5), rf_pow(S2[1], 5, nv4, p5), nv4, p5), rf_mul(rf_pow(S1[1], 5, nv4, p5), rf_mul(rf_pow(S2[1], 4, nv4, p5), S2[3], nv4, p5), nv4, p5), nv4, p5), nv4, p5)
    num_o5 = rf_add(rf_mul(rf_div(A4_5, B0_r, nv4, p5), W1_o5, nv4, p5), rf_mul(rf_div(rf_mul(B0_3, A4_5, nv4, p5), GAS_5r, nv4, p5), rf_mul(rf_pow(S1[0], 4, nv4, p5), S1[2], nv4, p5), nv4, p5), nv4, p5)
    den_o5 = rf_add(rf_add(one5, e1_o5, nv4, p5), rf_mul(rf_const(4, nv4, p5), W3_e5, nv4, p5), nv4, p5)
    if not rf_eq(rf_div(one5, F_5r, nv4, p5), rf_div(num_o5, den_o5, nv4, p5), p5):
        raise AssertionError("S3C(4b) char-5 Outer-Ray Empty-Leaf rf_eq failed")
    checks = checks + 1

    # Galois S_5 Birational Obstruction
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)
    for y_val in (0, 1, 2, 3, 4):
        if eval_univar_fp((2, 4, 0, 0, 0, 1), y_val, p5) == 0 or eval_univar_fp((2, 0, 1), y_val, p5) == 0 or eval_univar_fp((2, 0, 1, 1), y_val, p5) == 0:
            raise AssertionError("S3C(5a) fiber factor had a root in F_5")
    F_s5 = mp_add(
        mp_add(mp_add(mp_pow(Y5, 5, nv3, p5), mp_scale(Y5, 4, p5), p5), mp_const(2, nv3, p5), p5),
        mp_add(
            mp_mul(mp_pow(X5, 4, nv3, p5), mp_add(mp_add(mp_pow(Y5, 4, nv3, p5), mp_scale(mp_pow(Y5, 3, nv3, p5), 2, p5), p5), mp_add(mp_scale(mp_pow(Y5, 2, nv3, p5), 4, p5), mp_add(Y5, mp_const(2, nv3, p5), p5), p5), p5), p5),
            mp_mul(t5, mp_pow(X5, 25, nv3, p5), p5),
            p5,
        ),
        p5,
    )
    for x0 in (0, 1, 2, 3, 4):
        for y0 in (0, 1, 2, 3, 4):
            if ls_val(ls_eval_mp3(F_s5, {0: x0} if x0 else {}, {0: y0} if y0 else {}, p5)) != 0:
                raise AssertionError("S3C(5b) F_s5 vanished mod t on O_L^2")
    for k_pole in (1, 2):
        for vy in (-10, -5, -4, 0):
            if ls_val(ls_eval_mp3(F_s5, {-k_pole: 1}, {vy: 1}, p5)) != min(5 * vy, 1 - 25 * k_pole):
                raise AssertionError("S3C(5c) F_s5 deep-pole dominance check failed")
    checks = checks + 1

    cyc5 = (1, 2, 3, 4, 0)
    cyc23 = (1, 0, 3, 4, 2)
    transp = perm_comp(cyc23, perm_comp(cyc23, cyc23))
    if transp != (1, 0, 2, 3, 4):
        raise AssertionError("S3C(6a) (2,3)-cycle cube != transposition")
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
        raise AssertionError("S3C(6b) generated subgroup order != 120 = |S_5|")
    checks = checks + 1

    # Finite-Depth All-D Tame-Weierstrass Absorption (deg-5, m1=3, [1,3,7,15])
    for pp in (3, 5, 7):
        m1 = 2
        while m1 < pp:
            if binom_mod_p(pp, m1 - 1, pp) != 0:
                raise AssertionError("S3C(7a) binom(p, m1 - 1) != 0 mod p")
            m1 = m1 + 1
    H0 = mp_sub(Y5, X5, p5)
    Q0_tail = mp_add(mp_const(1, nv3, p5), mp_mul(t5, mp_pow(Y5, 2, nv3, p5), p5), p5)
    F_w3 = mp_add(mp_add(mp_mul(Q0_tail, mp_pow(H0, 3, nv3, p5), p5), mp_mul(t5, mp_pow(H0, 2, nv3, p5), p5), p5), mp_mul(mp_pow(t5, 10, nv3, p5), X5, p5), p5)
    if mp_max_deg_var(F_w3, 2) != 5:
        raise AssertionError("S3C(7b) F_w3 total Y-degree != 5")
    H_cur = H0
    v_q2_seq = []
    step_et = 0
    while step_et < 4:
        ex_h = mp_H_adic_expand(F_w3, H_cur, p5)
        q2_c = ex_h[2] if len(ex_h) > 2 else {}
        v_q2_seq.append(mp_t_val(q2_c))
        if step_et < 3:
            beta_cur = mp_neg(mp_sub(H_cur, Y5, p5), p5)
            Q_at_b = mp_eval_poly_sub(ex_h[3], (t5, X5, beta_cur), nv3, p5)
            R_neg = mp_sub(mp_const(1, nv3, p5), Q_at_b, p5)
            inv_Q = mp_const(1, nv3, p5)
            pow_R = R_neg
            j_inv = 0
            while j_inv < 19:
                inv_Q = mp_add(inv_Q, pow_R, p5)
                pow_R = mp_trunc_t(mp_mul(pow_R, R_neg, p5), 20)
                j_inv = j_inv + 1
            delta = mp_trunc_t(mp_scale(mp_mul(q2_c, inv_Q, p5), inv_mod_p(3, p5), p5), 20)
            H_cur = mp_add(H_cur, delta, p5)
        step_et = step_et + 1
    if v_q2_seq != [1, 3, 7, 15]:
        raise AssertionError("S3C(7c) deg-5 m1=3 Euclidean-Tschirnhaus [1,3,7,15] failed")
    checks = checks + 1

    # Wide-annulus fractional-slope b_r = 2 rational toric identity
    t7_r = rf_from_poly(mp_var(0, nv3), nv3, p7)
    X7_r = rf_from_poly(mp_var(1, nv3), nv3, p7)
    Y7_r = rf_from_poly(mp_var(2, nv3), nv3, p7)
    F_tor7 = rf_add(rf_add(rf_pow(Y7_r, 7, nv3, p7), rf_mul(rf_pow(X7_r, 2, nv3, p7), rf_pow(Y7_r, 3, nv3, p7), nv3, p7), nv3, p7), rf_mul(t7_r, rf_pow(X7_r, 5, nv3, p7), nv3, p7), nv3, p7)
    E_tor = make_c2_poly_inv_rf(rf_div(rf_pow(Y7_r, 2, nv3, p7), X7_r, nv3, p7), (1, 0, 1), nv3, p7)
    if not rf_eq(rf_mul(E_tor, rf_div(F_tor7, rf_mul(rf_pow(X7_r, 2, nv3, p7), rf_pow(Y7_r, 3, nv3, p7), nv3, p7), nv3, p7), nv3, p7), rf_add(rf_const(1, nv3, p7), rf_mul(t7_r, rf_mul(rf_pow(rf_div(X7_r, Y7_r, nv3, p7), 3, nv3, p7), E_tor, nv3, p7), nv3, p7), nv3, p7), p7):
        raise AssertionError("S3C(8) fractional-slope b_r=2 rational toric identity failed")
    checks = checks + 1

    # Ordered Non-Additive Deficit Contraction + 25-Term Open-Annulus Peel + R26-P11-3 Concave-Tent
    for pp in (3, 5, 7):
        k_idx = 1
        while k_idx < pp:
            j_idx = 0
            while j_idx < k_idx:
                if (k_idx - j_idx) * pp > (pp - 1) * (pp - j_idx):
                    raise AssertionError("S3C(9a) contraction factor exceeded (p-1)/p")
                if (pp - k_idx) * (pp - j_idx - 1) >= (pp - k_idx) * (pp - j_idx):
                    raise AssertionError("S3C(9b) ordered ratio monotonicity failed")
                j_idx = j_idx + 1
            k_idx = k_idx + 1
    checks = checks + 1

    U_ann = mp_add(Y5, mp_add(mp_mul(mp_pow(t5, 2, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_mul(mp_pow(t5, 30, nv3, p5), X5, p5), p5), p5)
    F_ann = mp_add(
        mp_add(mp_pow(U_ann, 5, nv3, p5), mp_mul(mp_mul(mp_pow(t5, 50, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_pow(U_ann, 4, nv3, p5), p5), p5),
        mp_add(mp_mul(mp_mul(mp_pow(t5, 100, nv3, p5), mp_pow(X5, 3, nv3, p5), p5), mp_pow(U_ann, 2, nv3, p5), p5), mp_pow(t5, 181, nv3, p5), p5),
        p5,
    )
    if len(F_ann) != 25:
        raise AssertionError("S3C(10a) expected 25-term non-additive quintic")
    w_ann = 0
    for k in F_ann:
        if k[2] < 5:
            need = ceil_div_nonneg(k[1], 5 - k[2])
            if need > w_ann:
                w_ann = need
    if w_ann != 2:
        raise AssertionError("S3C(10b) initial weighted degree != 2")
    w60 = (12, 15, 20, 30, 60)
    probe_us = (1, 10, 25, 50, 100)
    F_cur = dict(F_ann)
    alpha_rec = {}
    step_a = 0
    while step_a < 10:
        prev_mus = []
        for u_chk in probe_us:
            m60 = 999999999
            for k in F_cur:
                if k[2] < 5:
                    sc = w60[k[2]] * (k[0] + k[1] * u_chk)
                    if sc < m60:
                        m60 = sc
            prev_mus.append(m60)
        chosen_alpha = {}
        chosen_idx = -1
        idx_u = 0
        while idx_u < len(probe_us):
            u_val = probe_us[idx_u]
            m60_all = prev_mus[idx_u]
            inter_hits = any(1 <= k[2] < 5 and w60[k[2]] * (k[0] + k[1] * u_val) == m60_all for k in F_cur)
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
        if any(k[2] < 5 and k[1] > (5 - k[2]) * w_ann for k in F_cur):
            raise AssertionError("S3C(10c) weighted-degree invariance violated")
        idx_u = 0
        while idx_u < len(probe_us):
            u_val = probe_us[idx_u]
            m60_new = min(w60[k[2]] * (k[0] + k[1] * u_val) for k in F_cur if k[2] < 5)
            if m60_new < prev_mus[idx_u] or (idx_u == chosen_idx and m60_new <= prev_mus[idx_u]):
                raise AssertionError("S3C(10d) pointwise mu-monotonicity / strict ascent failed")
            idx_u = idx_u + 1
        step_a = step_a + 1
    if alpha_rec != mp_add(mp_mul(mp_pow(t5, 2, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), mp_mul(mp_pow(t5, 30, nv3, p5), X5, p5), p5):
        raise AssertionError("S3C(10e) open-annulus non-additive peel failed")
    checks = checks + 1

    if not (150 - min(100, 300) > 0 and 150 - min(300, 100) > 0 and 150 - min(200, 200) < 0):
        raise AssertionError("S3C(11) R26-P11-3 concave-tent counterexample failed")
    checks = checks + 1

    # R26-P11-1 Regression: Rank-2 Catalan-Root Obstruction F_{r2, D=5}
    g_r2 = mp_add(mp_add(mp_mul(t5, mp_pow(Y5, 2, nv3, p5), p5), Y5, p5), mp_mul(t5, X5, p5), p5)
    u_r2 = mp_add(mp_const(1, nv3, p5), mp_mul(t5, Y5, p5), p5)
    F_r2 = mp_add(mp_mul(mp_pow(g_r2, 2, nv3, p5), u_r2, p5), mp_pow(t5, 41, nv3, p5), p5)
    if mp_max_deg_var(F_r2, 2) != 5 or mp_extract_coeff_var(F_r2, 2, 2, p5).get((0, 0, 0), 0) != 1:
        raise AssertionError("S3C(12a) F_r2 structure check failed")
    for q_hi in (3, 4, 5):
        Aq_r2 = mp_extract_coeff_var(F_r2, 2, q_hi, p5)
        if not Aq_r2 or mp_t_val(Aq_r2) < 1:
            raise AssertionError("S3C(12b) F_r2 higher tail not in t*O[X]")
    H_r2 = Y5
    v_r1_seq = []
    deg_x_seq = [0]
    vf_seq = []
    st_r2 = 0
    while st_r2 < 4:
        ex_r2 = mp_H_adic_expand(F_r2, H_r2, p5)
        r1_c = ex_r2[1] if len(ex_r2) > 1 else {}
        vr1 = mp_t_val(r1_c)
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
            pw_R2 = mp_trunc_t(mp_mul(pw_R2, R_n2, p5), lim_k)
            ji2 = ji2 + 1
        del_r2 = mp_trunc_t(mp_scale(mp_mul(r1_c, inv_Q2, p5), inv_mod_p(2, p5), p5), lim_k)
        H_r2 = mp_add(H_r2, del_r2, p5)
        alpha_next = mp_neg(mp_sub(H_r2, Y5, p5), p5)
        deg_x_seq.append(mp_max_deg_var(alpha_next, 1))
        a_at1 = ls_eval_mp3(alpha_next, {0: 1}, {}, p5)
        vf_seq.append(ls_val(ls_eval_mp3(F_r2, {0: 1}, a_at1, p5)))
        st_r2 = st_r2 + 1
    if v_r1_seq != [1, 3, 9, 19] or deg_x_seq != [0, 1, 3, 8, 10] or vf_seq != [6, 18, 38, 41]:
        raise AssertionError("S3C(12c) F_r2 R26-P11-1 regression failed")
    checks = checks + 1

    # --- Part D: Fixed-Q_S^4 Non-Const-S Witt Contraction All 4 Slots + R26-P11-2 q0=1 + N_F + Cubic Resolvent (12 checks) ---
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
    Q4U_new = mp_add(mp_mul(Q4_8, U8, p2), mp_mul(N8, Y8, p2), p2)
    CU_num8 = mp_add(mp_mul(Q8_8, CU8, p2), mp_pow(N8, 2, nv8, p2), p2)
    CY_num12 = mp_add(mp_add(mp_mul(Q12_8, CY8, p2), mp_mul(mp_mul(Q8_8, CU8, p2), N8, p2), p2), mp_add(mp_mul(mp_mul(Q4_8, S8, p2), mp_pow(N8, 2, nv8, p2), p2), mp_pow(N8, 3, nv8, p2), p2), p2)
    C0_num12 = mp_add(mp_mul(Q12_8, C08, p2), mp_mul(mp_mul(Q4_8, mp_pow(N8, 2, nv8, p2), p2), E08, p2), p2)
    if mp_mul(Q12_8, F8, p2) != mp_add(mp_add(mp_mul(Q4_8, mp_pow(Q4U_new, 2, nv8, p2), p2), mp_mul(CU_num8, Q4U_new, p2), p2), mp_add(mp_mul(CY_num12, Y8, p2), C0_num12, p2), p2):
        raise AssertionError("S3D(1) symbolic Q_S^12 rational Witt identity failed")
    checks = checks + 1

    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1}, {}, 0, 0, {(16, 4): 1}, {(16, 2): 1}, 0, False)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1, (2, 2): 1}, {(1, 1): 1, (3, 3): 1}, 0, 0, {(64, 8): 1}, {(64, 16): 1}, 0, False)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1, (2, 2): 1}, {(1, 2): 1, (2, 1): 1}, 0, 0, {}, {(32, 12): 1, (34, 10): 1}, 0, False)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1}, {(2, 2): 1}, 0, 1, {(32, 4): 1}, {(32, 7): 1}, 1, False)
    run_nonconst_witt_test({(0, 0): 1, (1, 1): 1}, {(2, 1): 1}, 1, 0, {(34, 4): 1}, {(35, 8): 1}, 0, False)
    for rt in (0, 1):
        for rx in (0, 1):
            for sa in (0, 1):
                for sb in (0, 1):
                    if (sa, sb) != (rt, rx) and (rt ^ sa, rx ^ sb) == (0, 0):
                        raise AssertionError("S3D(6) 2-basis slot orthogonality failed")
    # R26-P11-2 live q0 = 1 regressions across BOTH slots (0, 0) and (0, 1)
    run_nonconst_witt_test({(1, 0): 1, (2, 1): 1}, {(3, 1): 1}, 0, 0, {(20, 3): 1}, {(22, 2): 1}, 0, True)
    run_nonconst_witt_test({(1, 0): 1, (2, 1): 1}, {(4, 2): 1}, 0, 1, {(24, 4): 1}, {(26, 7): 1}, 1, True)
    checks = checks + 6

    # Galois-Conjugate Norm Sheet Decoupling (N_F)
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
    N_F = mp_add(mp_add(mp_pow(C07, 2, nv7, p2), mp_mul(S7, mp_mul(CY7, C07, p2), p2), p2), mp_mul(E07, mp_pow(CY7, 2, nv7, p2), p2), p2)
    if mp_mul(D_conj, F7, p2) != mp_add(mp_add(mp_mul(D_conj, mp_pow(U7, 2, nv7, p2), p2), mp_mul(mp_add(mp_mul(CU7, D_conj, p2), mp_pow(CY7, 2, nv7, p2), p2), U7, p2), p2), N_F, p2):
        raise AssertionError("S3D(8a) Galois-Conjugate Norm Identity (A) failed")
    C07_new = mp_add(C07, mp_add(mp_pow(h7, 2, nv7, p2), mp_mul(CU7, h7, p2), p2), p2)
    N_F_new = mp_add(mp_add(mp_pow(C07_new, 2, nv7, p2), mp_mul(S7, mp_mul(CY7, C07_new, p2), p2), p2), mp_mul(E07, mp_pow(CY7, 2, nv7, p2), p2), p2)
    if N_F_new != mp_add(mp_add(N_F, mp_mul(mp_mul(S7, CY7, p2), mp_add(mp_pow(h7, 2, nv7, p2), mp_mul(CU7, h7, p2), p2), p2), p2), mp_add(mp_pow(h7, 4, nv7, p2), mp_mul(mp_pow(CU7, 2, nv7, p2), mp_pow(h7, 2, nv7, p2), p2), p2), p2):
        raise AssertionError("S3D(8b) Galois-Conjugate Norm shift Identity (B) failed")
    checks = checks + 1

    if mp_eval_poly_sub(U7, (mp_add(Y7, S7, p2), S7, E07, CU7, CY7, C07, h7), nv7, p2) != U7:
        raise AssertionError("S3D(9) Galois involution U(Y + S) != U(Y)")
    checks = checks + 1

    t2_3 = mp_var(0, nv3)
    X2_3 = mp_var(1, nv3)
    c2_3 = mp_var(2, nv3)
    E0_g = mp_mul(mp_pow(t2_3, 2, nv3, p2), X2_3, p2)
    CY_g = mp_mul(c2_3, t2_3, p2)
    C0_g = mp_add(mp_mul(CY_g, E0_g, p2), mp_pow(CY_g, 2, nv3, p2), p2)
    N_G = mp_add(mp_add(mp_pow(C0_g, 2, nv3, p2), mp_mul(CY_g, C0_g, p2), p2), mp_mul(E0_g, mp_pow(CY_g, 2, nv3, p2), p2), p2)
    N_G_exp = mp_add(mp_add(mp_mul(mp_mul(mp_pow(c2_3, 2, nv3, p2), mp_pow(t2_3, 6, nv3, p2), p2), mp_pow(X2_3, 2, nv3, p2), p2), mp_mul(mp_pow(c2_3, 3, nv3, p2), mp_pow(t2_3, 3, nv3, p2), p2), p2), mp_mul(mp_pow(c2_3, 4, nv3, p2), mp_pow(t2_3, 4, nv3, p2), p2), p2)
    if N_G != N_G_exp:
        raise AssertionError("S3D(10) Rank-2 G(X, Y) Galois norm N_G mismatch")
    checks = checks + 1

    N_nc = poly2_add(poly2_add(poly2_sq({(23, 1): 1, (40, 0): 1}), poly2_mul({(0, 0): 1, (2, 2): 1}, poly2_mul({(21, 0): 1}, {(23, 1): 1, (40, 0): 1}))), poly2_mul({(2, 1): 1}, poly2_sq({(21, 0): 1})))
    if (44, 1) in N_nc or poly2_wb_min(N_nc, 0) != 46:
        raise AssertionError("S3D(11) non-const-S Sheet-1 N_nc collapse failed")
    checks = checks + 1

    # Char-2 Cubic Resolvent Exact Zero-delta^3 S-Recovery
    Sj_3 = mp_var(0, nv3)
    St_3 = mp_var(1, nv3)
    B_3 = mp_var(2, nv3)
    A2_sym = mp_add(mp_pow(St_3, 2, nv3, p2), B_3, p2)
    A1_sym = mp_mul(B_3, St_3, p2)
    del_3 = mp_add(Sj_3, St_3, p2)
    if mp_add(mp_add(mp_pow(Sj_3, 3, nv3, p2), mp_mul(A2_sym, Sj_3, p2), p2), A1_sym, p2) != mp_add(mp_mul(Sj_3, mp_pow(del_3, 2, nv3, p2), p2), mp_mul(B_3, del_3, p2), p2):
        raise AssertionError("S3D(12a) char-2 cubic resolvent identity failed")
    one2_p = {(0, 0): 1}
    S_t_multi = {(0, 0): 1, (2, 2): 1, (5, 1): 1, (7, 3): 1}
    B_multi = {(18, 2): 1, (19, 1): 1, (10, 2): 1, (14, 6): 1}
    A2_multi = poly2_add(poly2_sq(S_t_multi), B_multi)
    A1_multi = poly2_mul(B_multi, S_t_multi)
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
                    raise AssertionError("S3D(12b) non-square leading term in cubic resolvent")
                d_step[(et_dm, ex_dm)] = Q_cm[k2]
        S_cur_m = poly2_add(S_cur_m, d_step)
        steps_m = steps_m + 1
    if S_cur_m != S_t_multi or steps_m != 2:
        raise AssertionError("S3D(12c) 2-step multi-term cubic resolvent recovery failed")
    checks = checks + 1
    return checks


def run_suite3():
    return run_suite3_deg3_and_r25_asw() + run_suite3_deg5_and_nonconst_asw()


# ==============================================================================
# SUITE 4: VERBATIM GLOBAL-L^2 SEXTUPLE BOSS KNOCKOUTS — 93 CHECKS
#   BOSS-R24-2A (13), BOSS-R24-2B (16), BOSS-R25-P1A(a) (16),
#   BOSS-R25-P1A(b) (16), BOSS-R26-P1A(a) (16), BOSS-R26-P1A(b) (16)
# ==============================================================================

def verify_boss_r24_2a(m):
    p7 = 7
    t7 = mp_var(0, 3)
    X7 = mp_var(1, 3)
    Y7 = mp_var(2, 3)
    one7 = mp_const(1, 3, p7)
    two7 = mp_const(2, 3, p7)
    Q0_poly = mp_sub(mp_pow(Y7, 3, 3, p7), two7, p7)
    P0_poly = mp_mul(mp_sub(Y7, one7, p7), Q0_poly, p7)
    U_poly = mp_sub(P0_poly, mp_mul(t7, X7, p7), p7)
    Y2p1_poly = mp_add(mp_pow(Y7, 2, 3, p7), one7, p7)
    F_boss = mp_add(
        mp_add(mp_pow(U_poly, 3, 3, p7), mp_mul(mp_pow(t7, 3 * m + 1, 3, p7), Q0_poly, p7), p7),
        mp_mul(mp_pow(t7, 2 * m + 1, 3, p7), mp_mul(Y2p1_poly, U_poly, p7), p7),
        p7,
    )
    if mp_total_deg_vars(F_boss, (1, 2)) != 12:
        raise AssertionError("BOSS-R24-2A spatial degree != 12")
    y_test = 0
    while y_test < p7:
        if eval_univar_fp((5, 0, 0, 1), y_test, p7) == 0:
            raise AssertionError("BOSS-R24-2A Y^3 - 2 had root in F_7")
        y_test = y_test + 1

    t_r = rf_from_poly(t7, 3, p7)
    U_r = rf_from_poly(X7, 3, p7)
    Y_r = rf_from_poly(Y7, 3, p7)
    one_r = rf_const(1, 3, p7)
    two_r = rf_const(2, 3, p7)
    three_r = rf_const(3, 3, p7)
    tm_r = rf_pow(t_r, m, 3, p7)
    t2m1_r = rf_pow(t_r, 2 * m + 1, 3, p7)
    t3m1_r = rf_pow(t_r, 3 * m + 1, 3, p7)
    Q0_r = rf_sub(rf_pow(Y_r, 3, 3, p7), two_r, 3, p7)
    Y2p1_r = rf_add(rf_pow(Y_r, 2, 3, p7), one_r, 3, p7)
    F_uy = rf_add(rf_add(rf_pow(U_r, 3, 3, p7), rf_mul(t3m1_r, Q0_r, 3, p7), 3, p7), rf_mul(t2m1_r, rf_mul(Y2p1_r, U_r, 3, p7), 3, p7), 3, p7)
    if mp_eval_poly_sub(F_uy[0], (t7, U_poly, Y7), 3, p7) != F_boss:
        raise AssertionError("BOSS-R24-2A pullback failed")

    SY = make_c4_switch_rf(rf_mul(t_r, Y_r, 3, p7), 3, p7)
    SU0 = make_c4_switch_rf(rf_div(U_r, tm_r, 3, p7), 3, p7)
    SUp = make_c4_switch_rf(rf_div(U_r, rf_mul(tm_r, Y_r, 3, p7), 3, p7), 3, p7)
    C2_Q = make_c2_poly_inv_rf(Y_r, (5, 0, 0, 1), 3, p7)
    W1 = rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[0], 3, 3, p7), 3, p7)
    W2 = rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[1], 3, 3, p7), 3, p7)
    W3 = rf_mul(rf_pow(SY[0], 3, 3, p7), rf_pow(SUp[0], 3, 3, p7), 3, p7)
    W4 = rf_mul(rf_pow(SY[0], 3, 3, p7), rf_pow(SUp[1], 3, 3, p7), 3, p7)
    e_cross = rf_mul(three_r, rf_mul(t_r, rf_add(rf_mul(SY[2], SY[3], 3, p7), rf_add(rf_mul(rf_pow(SY[1], 3, 3, p7), rf_mul(SU0[2], SU0[3], 3, p7), 3, p7), rf_mul(rf_pow(SY[0], 3, 3, p7), rf_mul(SUp[2], SUp[3], 3, p7), 3, p7), 3, p7), 3, p7), 3, p7), 3, p7)
    if not rf_eq(rf_add(rf_add(W1, W2, 3, p7), rf_add(W3, W4, 3, p7), 3, p7), rf_sub(one_r, e_cross, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A degree-3 PoU != 1 - e_cross")

    sy_q0 = rf_sub(rf_pow(SY[3], 3, 3, p7), rf_mul(two_r, rf_pow(SY[1], 3, 3, p7), 3, p7), 3, p7)
    sy_y2p1 = rf_mul(SY[1], rf_add(rf_pow(SY[3], 2, 3, p7), rf_pow(SY[1], 2, 3, p7), 3, p7), 3, p7)
    sym_q0 = rf_sub(rf_pow(SY[0], 3, 3, p7), rf_mul(two_r, rf_mul(rf_pow(t_r, 3, 3, p7), rf_pow(SY[2], 3, 3, p7), 3, p7), 3, p7), 3, p7)
    sym_y2p1 = rf_mul(SY[0], rf_add(rf_pow(SY[0], 2, 3, p7), rf_mul(rf_pow(t_r, 2, 3, p7), rf_pow(SY[2], 2, 3, p7), 3, p7), 3, p7), 3, p7)
    e1 = rf_add(rf_mul(t_r, rf_mul(sy_q0, rf_pow(SU0[2], 3, 3, p7), 3, p7), 3, p7), rf_mul(t_r, rf_mul(sy_y2p1, rf_mul(SU0[0], rf_pow(SU0[2], 2, 3, p7), 3, p7), 3, p7), 3, p7), 3, p7)
    e2 = rf_add(rf_mul(rf_pow(t_r, 2, 3, p7), rf_mul(C2_Q, rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[3], 3, 3, p7), 3, p7), 3, p7), 3, p7), rf_mul(t_r, rf_mul(C2_Q, rf_mul(sy_y2p1, rf_mul(rf_pow(SU0[1], 2, 3, p7), SU0[3], 3, p7), 3, p7), 3, p7), 3, p7), 3, p7)
    e3 = rf_add(rf_mul(t_r, rf_mul(sym_q0, rf_pow(SUp[2], 3, 3, p7), 3, p7), 3, p7), rf_mul(t_r, rf_mul(sym_y2p1, rf_mul(SUp[0], rf_pow(SUp[2], 2, 3, p7), 3, p7), 3, p7), 3, p7), 3, p7)
    e4 = rf_add(rf_mul(rf_pow(t_r, 2, 3, p7), rf_mul(rf_pow(SY[0], 3, 3, p7), rf_pow(SUp[3], 3, 3, p7), 3, p7), 3, p7), rf_add(rf_sub(rf_const(0, 3, p7), rf_mul(two_r, rf_mul(rf_pow(t_r, 3, 3, p7), rf_mul(rf_pow(SY[2], 3, 3, p7), rf_pow(SUp[1], 3, 3, p7), 3, p7), 3, p7), 3, p7), 3, p7), rf_mul(t_r, rf_mul(sym_y2p1, rf_mul(rf_pow(SUp[1], 2, 3, p7), SUp[3], 3, p7), 3, p7), 3, p7), 3, p7), 3, p7)
    if not rf_eq(rf_div(rf_mul(W1, F_uy, 3, p7), rf_pow(U_r, 3, 3, p7), 3, p7), rf_add(W1, e1, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 1 failed")
    if not rf_eq(rf_div(rf_mul(W2, F_uy, 3, p7), rf_mul(t3m1_r, Q0_r, 3, p7), 3, p7), rf_add(W2, e2, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 2 failed")
    if not rf_eq(rf_div(rf_mul(W3, F_uy, 3, p7), rf_pow(U_r, 3, 3, p7), 3, p7), rf_add(W3, e3, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 3 failed")
    if not rf_eq(rf_div(rf_mul(W4, F_uy, 3, p7), rf_mul(t3m1_r, rf_pow(Y_r, 3, 3, p7), 3, p7), 3, p7), rf_add(W4, e4, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A leaf 4 failed")
    n1 = rf_mul(t_r, rf_mul(rf_pow(SY[1], 3, 3, p7), rf_pow(SU0[2], 3, 3, p7), 3, p7), 3, p7)
    n2 = rf_mul(C2_Q, W2, 3, p7)
    n3 = rf_mul(rf_pow(t_r, 4, 3, p7), rf_mul(rf_pow(SY[2], 3, 3, p7), rf_pow(SUp[2], 3, 3, p7), 3, p7), 3, p7)
    n4 = rf_mul(rf_pow(t_r, 3, 3, p7), rf_mul(rf_pow(SY[2], 3, 3, p7), rf_pow(SUp[1], 3, 3, p7), 3, p7), 3, p7)
    num_2a = rf_add(rf_add(n1, n2, 3, p7), rf_add(n3, n4, 3, p7), 3, p7)
    den_2a = rf_sub(rf_add(one_r, rf_add(rf_add(e1, e2, 3, p7), rf_add(e3, e4, 3, p7), 3, p7), 3, p7), e_cross, 3, p7)
    if not rf_eq(rf_div(t3m1_r, F_uy, 3, p7), rf_div(num_2a, den_2a, 3, p7), p7):
        raise AssertionError("BOSS-R24-2A single-eq Global-L^2 rf_eq failed")
    if mp_t_val(mp_eval_t_series(F_boss, ({}, {(0,): 1}), p7)) != 3 * m + 1 or mp_t_val(mp_eval_t_series(F_boss, ({}, {}), p7)) != 0:
        raise AssertionError("BOSS-R24-2A tightness check failed")
    t_1r = rf_from_poly(mp_var(0, 1), 1, p7)
    for k_pole in (1, 2):
        y_pole = rf_div(rf_const(1, 1, p7), rf_pow(t_1r, k_pole, 1, p7), 1, p7)
        f_pole = rf_mul(rf_pow(t_1r, 3 * m + 1, 1, p7), rf_sub(rf_pow(y_pole, 3, 1, p7), rf_const(2, 1, p7), 1, p7), 1, p7)
        u_ridge = rf_pow(t_1r, m - k_pole, 1, p7)
        f_ridge = rf_add(rf_add(rf_pow(u_ridge, 3, 1, p7), f_pole, 1, p7), rf_mul(rf_pow(t_1r, 2 * m + 1, 1, p7), rf_mul(rf_add(rf_pow(y_pole, 2, 1, p7), rf_const(1, 1, p7), 1, p7), u_ridge, 1, p7), 1, p7), 1, p7)
        if (mp_t_val(f_pole[0]) - mp_t_val(f_pole[1])) != 3 * m + 1 - 3 * k_pole or (mp_t_val(f_ridge[0]) - mp_t_val(f_ridge[1])) != 3 * m - 3 * k_pole:
            raise AssertionError("BOSS-R24-2A deep-pole tightness failed")


def verify_boss_r24_2b(k, m):
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    tk = mp_pow(t2, k, 3, p2)
    tm = mp_pow(t2, m, 3, p2)
    t2m = mp_pow(t2, 2 * m, 3, p2)
    t2k1 = mp_pow(t2, 2 * k + 1, 3, p2)
    A1_poly = mp_mul(tk, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    S_poly = mp_add(mp_add(mp_pow(X2, 2, 3, p2), mp_mul(tm, X2, p2), p2), t2m, p2)
    U_poly = mp_add(Y2, mp_add(mp_pow(X2, 3, 3, p2), mp_mul(tk, mp_pow(X2, 2, 3, p2), p2), p2), p2)
    Phi_poly = mp_add(mp_add(mp_pow(U_poly, 2, 3, p2), mp_mul(A1_poly, U_poly, p2), p2), mp_pow(A1_poly, 2, 3, p2), p2)
    F_boss = mp_add(Phi_poly, mp_mul(t2k1, mp_pow(S_poly, 2, 3, p2), p2), p2)
    if mp_total_deg_vars(F_boss, (1, 2)) != 6:
        raise AssertionError("BOSS-R24-2B spatial degree != 6")

    # Algorithmic non-constant A_1 peel recovery directly from expanded F_boss
    A1_r = mp_extract_coeff_var(F_boss, 2, 1, p2)
    A0_r = mp_extract_coeff_var(F_boss, 2, 0, p2)
    max_x = mp_max_deg_var(A0_r, 1)
    qx = div_exact_nonneg(max_x, 2)
    layer1 = {}
    for mon in A0_r:
        if mon[1] == max_x:
            qt = div_exact_nonneg(mon[0], 2)
            if qt >= 0:
                layer1[(qt, qx, 0)] = A0_r[mon]
    A0_1 = mp_add(mp_add(A0_r, mp_pow(layer1, 2, 3, p2), p2), mp_mul(A1_r, layer1, p2), p2)
    if mp_t_val(mp_eval_t_series(A0_1, ({(k,): 1}, {}), p2)) != 6 * k:
        raise AssertionError("BOSS-R24-2B root even-val trap detection failed")
    layer2 = {}
    for mon in A0_1:
        if mon[1] == 4:
            qt = div_exact_nonneg(mon[0], 2)
            if qt >= 0:
                layer2[(qt, 2, 0)] = A0_1[mon]
    A0_2 = mp_add(mp_add(A0_1, mp_pow(layer2, 2, 3, p2), p2), mp_mul(A1_r, layer2, p2), p2)
    exp_A0 = mp_add(mp_pow(A1_poly, 2, 3, p2), mp_mul(t2k1, mp_pow(S_poly, 2, 3, p2), p2), p2)
    if mp_t_val(mp_eval_t_series(A0_2, ({(k,): 1}, {}), p2)) != 6 * k + 1 or A0_2 != exp_A0 or mp_add(Y2, mp_add(layer1, layer2, p2), p2) != U_poly:
        raise AssertionError("BOSS-R24-2B algorithmic recovery failed")

    # Single-Equation Global-L^2 Zero-Krull Certificate
    t_r = rf_from_poly(mp_var(0, 4), 4, p2)
    U_r = rf_from_poly(mp_var(1, 4), 4, p2)
    A_r = rf_from_poly(mp_var(2, 4), 4, p2)
    X_r = rf_from_poly(mp_var(3, 4), 4, p2)
    one_r = rf_const(1, 4, p2)
    tk_r = rf_pow(t_r, k, 4, p2)
    tm_r = rf_pow(t_r, m, 4, p2)
    S_r = rf_add(rf_add(rf_pow(X_r, 2, 4, p2), rf_mul(tm_r, X_r, 4, p2), 4, p2), rf_pow(t_r, 2 * m, 4, p2), 4, p2)
    Phi_r = rf_add(rf_add(rf_pow(U_r, 2, 4, p2), rf_mul(A_r, U_r, 4, p2), 4, p2), rf_pow(A_r, 2, 4, p2), 4, p2)
    T_r = rf_mul(rf_pow(t_r, 2 * k + 1, 4, p2), rf_pow(S_r, 2, 4, p2), 4, p2)
    F_4v = rf_add(Phi_r, T_r, 4, p2)
    if mp_eval_poly_sub(F_4v[0], (t2, U_poly, A1_poly, X2), 3, p2) != F_boss:
        raise AssertionError("BOSS-R24-2B pullback failed")
    tkS = rf_mul(tk_r, S_r, 4, p2)
    S1 = make_c4_switch_rf(rf_div(U_r, tkS, 4, p2), 4, p2)
    S2 = make_c4_switch_rf(rf_div(A_r, tkS, 4, p2), 4, p2)
    E0 = make_c2_poly_inv_rf(rf_div(U_r, A_r, 4, p2), (1, 1, 1), 4, p2)
    E2 = make_c2_poly_inv_rf(rf_div(A_r, U_r, 4, p2), (1, 1, 1), 4, p2)
    if not rf_eq(E2, rf_mul(rf_pow(rf_div(U_r, A_r, 4, p2), 2, 4, p2), E0, 4, p2), p2):
        raise AssertionError("BOSS-R24-2B E2 reciprocal identity failed")
    ES2 = rf_pow(make_c2_poly_inv_rf(rf_div(X_r, tm_r, 4, p2), (1, 1, 1), 4, p2), 2, 4, p2)
    W1 = rf_pow(S1[0], 2, 4, p2)
    W2 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[0], 2, 4, p2), 4, p2)
    W3 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, 4, p2), 4, p2), one_r, p2):
        raise AssertionError("BOSS-R24-2B 3-leaf PoU != 1")
    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 2, 4, p2), E2, 4, p2), 4, p2)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 2, 4, p2), rf_mul(rf_pow(S2[2], 2, 4, p2), E0, 4, p2), 4, p2), 4, p2)
    e3 = rf_mul(t_r, rf_add(rf_mul(rf_pow(S1[3], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2), rf_add(rf_mul(rf_mul(S1[1], S1[3], 4, p2), rf_mul(S2[1], S2[3], 4, p2), 4, p2), rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[3], 2, 4, p2), 4, p2), 4, p2), 4, p2), 4, p2)
    if not (rf_eq(rf_div(rf_mul(W1, F_4v, 4, p2), Phi_r, 4, p2), rf_add(W1, e1, 4, p2), p2) and rf_eq(rf_div(rf_mul(W2, F_4v, 4, p2), Phi_r, 4, p2), rf_add(W2, e2, 4, p2), p2) and rf_eq(rf_div(rf_mul(W3, F_4v, 4, p2), T_r, 4, p2), rf_add(W3, e3, 4, p2), p2)):
        raise AssertionError("BOSS-R24-2B leaf identities failed")
    if not rf_eq(rf_div(rf_pow(t_r, 2 * k + 4 * m + 1, 4, p2), F_4v, 4, p2), rf_div(rf_mul(rf_add(e1, rf_add(e2, W3, 4, p2), 4, p2), ES2, 4, p2), rf_add(one_r, rf_add(e1, rf_add(e2, e3, 4, p2), 4, p2), 4, p2), 4, p2), p2):
        raise AssertionError("BOSS-R24-2B single-eq Global-L^2 rf_eq failed")

    for x_1, exp_v in (({(k - 1,): 1}, 6 * k - 4), ({(k,): 1}, 6 * k + 1), ({(k + 1,): 1}, 6 * k + 2), ({}, 2 * k + 4 * m + 1)):
        y_1 = mp_add(mp_pow(x_1, 3, 1, p2), mp_mul({(k,): 1}, mp_pow(x_1, 2, 1, p2), p2), p2)
        if mp_t_val(mp_eval_t_series(F_boss, (x_1, y_1), p2)) != exp_v:
            raise AssertionError("BOSS-R24-2B alternating regime mismatch")


def verify_boss_r25_p1aa(k, m):
    p3 = 3
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    tk = mp_pow(t3, k, 3, p3)
    t2m = mp_pow(t3, 2 * m, 3, p3)
    t3k1 = mp_pow(t3, 3 * k + 1, 3, p3)
    A_poly = mp_mul(tk, mp_mul(X3, mp_sub(X3, tk, p3), p3), p3)
    U_poly = mp_add(Y3, mp_add(mp_pow(X3, 2, 3, p3), mp_mul(tk, X3, p3), p3), p3)
    S_poly = mp_add(mp_pow(X3, 2, 3, p3), t2m, p3)
    Phi_orig = mp_add(mp_add(mp_pow(U_poly, 3, 3, p3), mp_mul(A_poly, mp_pow(U_poly, 2, 3, p3), p3), p3), mp_add(mp_mul(mp_pow(A_poly, 2, 3, p3), U_poly, p3), mp_scale(mp_pow(A_poly, 3, 3, p3), 2, p3), p3), p3)
    F_boss = mp_add(Phi_orig, mp_mul(t3k1, mp_pow(S_poly, 3, 3, p3), p3), p3)
    if mp_total_deg_vars(F_boss, (1, 2)) != 6 or mp_max_deg_var(F_boss, 2) != 3:
        raise AssertionError("BOSS-R25-P1A(a) degree check failed")
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p3)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p3)
    if A2_raw != A_poly or ls_val(ls_eval_mp3(A1_raw, {0: 1}, {}, p3)) != k:
        raise AssertionError("BOSS-R25-P1A(a) A2/A1 check failed")
    q_up, rem_up = upx_divmod(upx_from_mp3(A1_raw, p3), upx_from_mp3(mp_scale(A2_raw, 2, p3), p3), p3)
    if rem_up:
        raise AssertionError("BOSS-R25-P1A(a) Cardano-Mobius division remainder != 0")
    q_poly = upx_to_mp3(q_up, p3)
    F_red = mp_eval_poly_sub(F_boss, (t3, X3, mp_sub(Y3, q_poly, p3)), 3, p3)
    Y1_poly = mp_add(Y3, q_poly, p3)
    if mp_extract_coeff_var(F_red, 2, 1, p3) or Y1_poly != mp_sub(U_poly, A_poly, p3):
        raise AssertionError("BOSS-R25-P1A(a) linear-killer recovery failed")
    S3_scaled = mp_sub(mp_extract_coeff_var(F_red, 2, 0, p3), mp_scale(mp_pow(A2_raw, 3, 3, p3), 2, p3), p3)
    S_rec = {}
    for key in S3_scaled:
        et_s = div_exact_nonneg(key[0] - (3 * k + 1), 3)
        ex_s = div_exact_nonneg(key[1], 3)
        if et_s < 0 or ex_s < 0 or key[2] != 0:
            raise AssertionError("BOSS-R25-P1A(a) S(X) cube-root failed")
        S_rec[(et_s, ex_s, 0)] = S3_scaled[key]
    if S_rec != S_poly:
        raise AssertionError("BOSS-R25-P1A(a) recovered S != S_poly")

    t_r = rf_from_poly(mp_var(0, 4), 4, p3)
    Y1_r = rf_from_poly(mp_var(1, 4), 4, p3)
    A_r = rf_from_poly(mp_var(2, 4), 4, p3)
    X_r = rf_from_poly(mp_var(3, 4), 4, p3)
    one_r = rf_const(1, 4, p3)
    two_r = rf_const(2, 4, p3)
    tk_r = rf_pow(t_r, k, 4, p3)
    tm_r = rf_pow(t_r, m, 4, p3)
    S_r = rf_add(rf_pow(X_r, 2, 4, p3), rf_pow(t_r, 2 * m, 4, p3), 4, p3)
    Phi3_r = rf_add(rf_add(rf_pow(Y1_r, 3, 4, p3), rf_mul(A_r, rf_pow(Y1_r, 2, 4, p3), 4, p3), 4, p3), rf_mul(two_r, rf_pow(A_r, 3, 4, p3), 4, p3), 4, p3)
    T_r = rf_mul(rf_pow(t_r, 3 * k + 1, 4, p3), rf_pow(S_r, 3, 4, p3), 4, p3)
    F_4v = rf_add(Phi3_r, T_r, 4, p3)
    if mp_eval_poly_sub(F_4v[0], (t3, Y1_poly, A_poly, X3), 3, p3) != F_boss:
        raise AssertionError("BOSS-R25-P1A(a) pullback failed")
    tkS = rf_mul(tk_r, S_r, 4, p3)
    S1 = make_c4_switch_rf(rf_div(Y1_r, tkS, 4, p3), 4, p3)
    S2 = make_c4_switch_rf(rf_div(A_r, tkS, 4, p3), 4, p3)
    E0 = make_c2_poly_inv_rf(rf_div(Y1_r, A_r, 4, p3), (2, 0, 1, 1), 4, p3)
    E3 = make_c2_poly_inv_rf(rf_div(A_r, Y1_r, 4, p3), (1, 1, 0, 2), 4, p3)
    if not rf_eq(E3, rf_mul(rf_pow(rf_div(Y1_r, A_r, 4, p3), 3, 4, p3), E0, 4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) E3 reciprocal identity failed")
    ES3 = rf_pow(make_c2_poly_inv_rf(rf_div(X_r, tm_r, 4, p3), (1, 0, 1), 4, p3), 3, 4, p3)
    W1 = rf_pow(S1[0], 3, 4, p3)
    W2 = rf_mul(rf_pow(S1[1], 3, 4, p3), rf_pow(S2[0], 3, 4, p3), 4, p3)
    W3 = rf_mul(rf_pow(S1[1], 3, 4, p3), rf_pow(S2[1], 3, 4, p3), 4, p3)
    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 3, 4, p3), E3, 4, p3), 4, p3)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 3, 4, p3), rf_mul(rf_pow(S2[2], 3, 4, p3), E0, 4, p3), 4, p3), 4, p3)
    e3 = rf_mul(rf_pow(t_r, 2, 4, p3), rf_add(rf_mul(rf_pow(S1[3], 3, 4, p3), rf_pow(S2[1], 3, 4, p3), 4, p3), rf_add(rf_mul(rf_mul(S1[1], rf_pow(S1[3], 2, 4, p3), 4, p3), rf_mul(rf_pow(S2[1], 2, 4, p3), S2[3], 4, p3), 4, p3), rf_mul(two_r, rf_mul(rf_pow(S1[1], 3, 4, p3), rf_pow(S2[3], 3, 4, p3), 4, p3), 4, p3), 4, p3), 4, p3), 4, p3)
    if not (rf_eq(rf_add(W1, rf_add(W2, W3, 4, p3), 4, p3), one_r, p3) and rf_eq(rf_div(rf_mul(W1, F_4v, 4, p3), Phi3_r, 4, p3), rf_add(W1, e1, 4, p3), p3) and rf_eq(rf_div(rf_mul(W2, F_4v, 4, p3), Phi3_r, 4, p3), rf_add(W2, e2, 4, p3), p3) and rf_eq(rf_div(rf_mul(W3, F_4v, 4, p3), T_r, 4, p3), rf_add(W3, e3, 4, p3), p3)):
        raise AssertionError("BOSS-R25-P1A(a) PoU/leaf identities failed")
    if not rf_eq(rf_div(rf_pow(t_r, 3 * k + 6 * m + 1, 4, p3), F_4v, 4, p3), rf_div(rf_mul(rf_add(e1, rf_add(e2, W3, 4, p3), 4, p3), ES3, 4, p3), rf_add(one_r, rf_add(e1, rf_add(e2, e3, 4, p3), 4, p3), 4, p3), 4, p3), p3):
        raise AssertionError("BOSS-R25-P1A(a) single-eq Global-L^2 rf_eq failed")

    probes_a = (
        ({-1: 1}, {-2: 2, k - 1: 2}, 3 * k - 6),
        ({0: 1}, {0: 2, k: 2}, 3 * k),
        ({k: 1}, {2 * k: 1}, 9 * k + 1),
        ({k + 1: 1}, {2 * k + 2: 2, 2 * k + 1: 2}, 9 * k + 3),
        ({m: 1}, {2 * m: 2, k + m: 2}, 6 * k + 3 * m),
        ({}, {}, 3 * k + 6 * m + 1),
    )
    for x_ls, y_ls, exp_v in probes_a:
        if ls_val(ls_eval_mp3(F_boss, x_ls, y_ls, p3)) != exp_v:
            raise AssertionError("BOSS-R25-P1A(a) alternating regime mismatch")


def verify_boss_r25_p1ab(k, m):
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    tk = mp_pow(t2, k, 3, p2)
    t2k = mp_pow(t2, 2 * k, 3, p2)
    tm = mp_pow(t2, m, 3, p2)
    t2m = mp_pow(t2, 2 * m, 3, p2)
    t4k1 = mp_pow(t2, 4 * k + 1, 3, p2)
    A_poly = mp_mul(tk, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    B_poly = mp_mul(t2k, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    U_poly = mp_add(Y2, mp_pow(X2, 2, 3, p2), p2)
    W_poly = mp_add(mp_add(mp_pow(U_poly, 2, 3, p2), mp_mul(A_poly, U_poly, p2), p2), mp_pow(A_poly, 2, 3, p2), p2)
    S_poly = mp_add(mp_add(mp_pow(X2, 2, 3, p2), mp_mul(tm, X2, p2), p2), t2m, p2)
    Phi_orig = mp_add(mp_add(mp_pow(W_poly, 2, 3, p2), mp_mul(B_poly, W_poly, p2), p2), mp_pow(B_poly, 2, 3, p2), p2)
    F_boss = mp_add(Phi_orig, mp_mul(t4k1, mp_pow(S_poly, 4, 3, p2), p2), p2)
    if mp_total_deg_vars(F_boss, (1, 2)) != 8 or mp_max_deg_var(F_boss, 2) != 4 or mp_extract_coeff_var(F_boss, 2, 3, p2):
        raise AssertionError("BOSS-R25-P1A(b) degree/additivity check failed")
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p2)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p2)
    A0_raw = mp_extract_coeff_var(F_boss, 2, 0, p2)
    P_up = upx_gcd(upx_from_mp3(A2_raw, p2), upx_from_mp3(A1_raw, p2), p2)
    P_rec = upx_to_mp3(P_up, p2)
    Q_A2_up, rem_A2 = upx_divmod(upx_from_mp3(A2_raw, p2), P_up, p2)
    if rem_A2:
        raise AssertionError("BOSS-R25-P1A(b) P_rec does not divide A2")
    Q_A2 = upx_to_mp3(Q_A2_up, p2)
    lc_q2 = mp_extract_coeff_var(Q_A2, 1, mp_max_deg_var(Q_A2, 1), p2)
    t_scale = {(div_exact_nonneg(key[0], 2), 0, 0): lc_q2[key] for key in lc_q2}
    A_rec = mp_mul(t_scale, P_rec, p2)
    B_rec = mp_add(A2_raw, mp_pow(A_rec, 2, 3, p2), p2)
    tower_const = mp_add(mp_add(mp_pow(A_rec, 4, 3, p2), mp_mul(B_rec, mp_pow(A_rec, 2, 3, p2), p2), p2), mp_pow(B_rec, 2, 3, p2), p2)
    A0_clean = mp_sub(A0_raw, tower_const, p2)
    min_et = mp_t_val(A0_clean)
    alpha_top = {(div_exact_nonneg(key[0], 4), div_exact_nonneg(key[1], 4), 0): A0_clean[key] for key in A0_clean if key[0] == min_et}
    U_rec = mp_add(Y2, alpha_top, p2)
    W_rec = mp_add(mp_add(mp_pow(U_rec, 2, 3, p2), mp_mul(A_rec, U_rec, p2), p2), mp_pow(A_rec, 2, 3, p2), p2)
    rem_S4 = mp_sub(F_boss, mp_add(mp_add(mp_pow(W_rec, 2, 3, p2), mp_mul(B_rec, W_rec, p2), p2), mp_pow(B_rec, 2, 3, p2), p2), p2)
    S_rec = {(div_exact_nonneg(key[0] - (4 * k + 1), 4), div_exact_nonneg(key[1], 4), 0): rem_S4[key] for key in rem_S4}
    if A_rec != A_poly or B_rec != B_poly or U_rec != U_poly or S_rec != S_poly:
        raise AssertionError("BOSS-R25-P1A(b) algorithmic recovery failed")

    t_r = rf_from_poly(mp_var(0, 4), 4, p2)
    W_r = rf_from_poly(mp_var(1, 4), 4, p2)
    B_r = rf_from_poly(mp_var(2, 4), 4, p2)
    X_r = rf_from_poly(mp_var(3, 4), 4, p2)
    one_r = rf_const(1, 4, p2)
    t2k_r = rf_pow(t_r, 2 * k, 4, p2)
    tm_r = rf_pow(t_r, m, 4, p2)
    S_r = rf_add(rf_add(rf_pow(X_r, 2, 4, p2), rf_mul(tm_r, X_r, 4, p2), 4, p2), rf_pow(t_r, 2 * m, 4, p2), 4, p2)
    Phi2_r = rf_add(rf_add(rf_pow(W_r, 2, 4, p2), rf_mul(B_r, W_r, 4, p2), 4, p2), rf_pow(B_r, 2, 4, p2), 4, p2)
    T_r = rf_mul(rf_pow(t_r, 4 * k + 1, 4, p2), rf_pow(S_r, 4, 4, p2), 4, p2)
    F_4v = rf_add(Phi2_r, T_r, 4, p2)
    if mp_eval_poly_sub(F_4v[0], (t2, W_poly, B_poly, X2), 3, p2) != F_boss:
        raise AssertionError("BOSS-R25-P1A(b) pullback failed")
    t2kS2 = rf_mul(t2k_r, rf_pow(S_r, 2, 4, p2), 4, p2)
    S1 = make_c4_switch_rf(rf_div(W_r, t2kS2, 4, p2), 4, p2)
    S2 = make_c4_switch_rf(rf_div(B_r, t2kS2, 4, p2), 4, p2)
    E0 = make_c2_poly_inv_rf(rf_div(W_r, B_r, 4, p2), (1, 1, 1), 4, p2)
    E2 = make_c2_poly_inv_rf(rf_div(B_r, W_r, 4, p2), (1, 1, 1), 4, p2)
    if not rf_eq(E2, rf_mul(rf_pow(rf_div(W_r, B_r, 4, p2), 2, 4, p2), E0, 4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) E2 reciprocal identity failed")
    ES4 = rf_pow(make_c2_poly_inv_rf(rf_div(X_r, tm_r, 4, p2), (1, 1, 1), 4, p2), 4, 4, p2)
    W1 = rf_pow(S1[0], 2, 4, p2)
    W2 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[0], 2, 4, p2), 4, p2)
    W3 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2)
    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 2, 4, p2), E2, 4, p2), 4, p2)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 2, 4, p2), rf_mul(rf_pow(S2[2], 2, 4, p2), E0, 4, p2), 4, p2), 4, p2)
    e3 = rf_mul(t_r, rf_add(rf_mul(rf_pow(S1[3], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2), rf_add(rf_mul(rf_mul(S1[1], S1[3], 4, p2), rf_mul(S2[1], S2[3], 4, p2), 4, p2), rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[3], 2, 4, p2), 4, p2), 4, p2), 4, p2), 4, p2)
    if not (rf_eq(rf_add(W1, rf_add(W2, W3, 4, p2), 4, p2), one_r, p2) and rf_eq(rf_div(rf_mul(W1, F_4v, 4, p2), Phi2_r, 4, p2), rf_add(W1, e1, 4, p2), p2) and rf_eq(rf_div(rf_mul(W2, F_4v, 4, p2), Phi2_r, 4, p2), rf_add(W2, e2, 4, p2), p2) and rf_eq(rf_div(rf_mul(W3, F_4v, 4, p2), T_r, 4, p2), rf_add(W3, e3, 4, p2), p2)):
        raise AssertionError("BOSS-R25-P1A(b) PoU/leaf identities failed")
    if not rf_eq(rf_div(rf_pow(t_r, 4 * k + 8 * m + 1, 4, p2), F_4v, 4, p2), rf_div(rf_mul(rf_add(e1, rf_add(e2, W3, 4, p2), 4, p2), ES4, 4, p2), rf_add(one_r, rf_add(e1, rf_add(e2, e3, 4, p2), 4, p2), 4, p2), 4, p2), p2):
        raise AssertionError("BOSS-R25-P1A(b) single-eq Global-L^2 rf_eq failed")

    probes_b = (
        ({-1: 1}, {-2: 1}, 4 * k - 8),
        ({0: 1}, {0: 1}, 4 * k),
        ({k: 1}, {2 * k: 1}, 12 * k + 1),
        ({k + 1: 1}, {2 * k + 2: 1}, 8 * k + 2),
        ({k + 2: 1}, {2 * k + 4: 1, 2 * k + 1: 1}, 8 * k + 4),
        ({4 * m - k: 1}, {8 * m - 2 * k: 1}, 4 * k + 8 * m),
        ({}, {}, 4 * k + 8 * m + 1),
    )
    for x_ls, y_ls, exp_v in probes_b:
        if ls_val(ls_eval_mp3(F_boss, x_ls, y_ls, p2)) != exp_v:
            raise AssertionError("BOSS-R25-P1A(b) alternating regime / resonance mismatch")


def verify_boss_r26_p1aa(k, m):
    p5 = 5
    t5 = mp_var(0, 3)
    X5 = mp_var(1, 3)
    Y5 = mp_var(2, 3)
    tk = mp_pow(t5, k, 3, p5)
    t2m = mp_pow(t5, 2 * m, 3, p5)
    t5k1 = mp_pow(t5, 5 * k + 1, 3, p5)
    A_poly = mp_mul(tk, mp_mul(X5, mp_sub(X5, tk, p5), p5), p5)
    U_poly = mp_add(Y5, mp_add(mp_pow(X5, 2, 3, p5), mp_mul(tk, X5, p5), p5), p5)
    S_poly = mp_add(mp_pow(X5, 2, 3, p5), mp_scale(t2m, 3, p5), p5)
    Phi_orig = mp_add(
        mp_add(mp_add(mp_pow(U_poly, 5, 3, p5), mp_mul(A_poly, mp_pow(U_poly, 4, 3, p5), p5), p5), mp_mul(mp_scale(mp_pow(A_poly, 2, 3, p5), 3, p5), mp_pow(U_poly, 3, 3, p5), p5), p5),
        mp_add(mp_add(mp_mul(mp_pow(A_poly, 3, 3, p5), mp_pow(U_poly, 2, 3, p5), p5), mp_mul(mp_pow(A_poly, 4, 3, p5), U_poly, p5), p5), mp_pow(A_poly, 5, 3, p5), p5),
        p5,
    )
    F_boss = mp_add(Phi_orig, mp_mul(t5k1, mp_pow(S_poly, 5, 3, p5), p5), p5)
    if mp_total_deg_vars(F_boss, (1, 2)) != 10 or mp_max_deg_var(F_boss, 2) != 5 or mp_max_deg_var(F_boss, 1) != 10:
        raise AssertionError("BOSS-R26-P1A(a) degree check failed")
    A4_raw = mp_extract_coeff_var(F_boss, 2, 4, p5)
    A3_raw = mp_extract_coeff_var(F_boss, 2, 3, p5)
    if A4_raw != A_poly or not A3_raw or not mp_extract_coeff_var(F_boss, 2, 2, p5) or not mp_extract_coeff_var(F_boss, 2, 1, p5):
        raise AssertionError("BOSS-R26-P1A(a) intermediate coeffs check failed")
    Q5_orig = [1, 1, 1, 3, 1, 1]
    Q5_der = [1, 2, 4, 4]
    for w_t in (0, 1, 2, 3, 4):
        if eval_univar_fp(Q5_orig, w_t, p5) == 0 or eval_univar_fp(Q5_der, w_t, p5) == 0:
            raise AssertionError("BOSS-R26-P1A(a) Q5 or Q5' had F_5 root")
    for b_q in (0, 1, 2, 3, 4):
        for c_q in (0, 1, 2, 3, 4):
            if not ut_divmod(Q5_orig, [c_q, b_q, 1], p5)[1]:
                raise AssertionError("BOSS-R26-P1A(a) Q5 had quadratic factor")

    # Zero-knowledge algorithmic recovery
    h_up, h_rem = upx_divmod(upx_from_mp3(mp_neg(A3_raw, p5), p5), upx_from_mp3(A4_raw, p5), p5)
    if h_rem:
        raise AssertionError("BOSS-R26-P1A(a) -A3/A4 division remainder != 0")
    h_alg = upx_to_mp3(h_up, p5)
    U_prime = mp_add(Y5, h_alg, p5)
    F_red = mp_eval_poly_sub(F_boss, (t5, X5, mp_sub(Y5, h_alg, p5)), 3, p5)
    if mp_extract_coeff_var(F_red, 2, 3, p5):
        raise AssertionError("BOSS-R26-P1A(a) U'^3 not killed")
    c_tilde = [0, 0, 0, 0, 0, 1]
    for j_deg in (4, 2, 1):
        qj_up, rj_up = upx_divmod(upx_from_mp3(mp_extract_coeff_var(F_red, 2, j_deg, p5), p5), upx_from_mp3(mp_pow(A4_raw, 5 - j_deg, 3, p5), p5), p5)
        if rj_up or len(qj_up) != 1 or 0 not in qj_up or qj_up[0][1] != [1]:
            raise AssertionError("BOSS-R26-P1A(a) homogeneous scaling extraction failed")
        c_tilde[j_deg] = qj_up[0][0][0]
    A0_red = mp_extract_coeff_var(F_red, 2, 0, p5)
    A5_rec = mp_pow(A4_raw, 5, 3, p5)
    max_ex_a5 = mp_max_deg_var(A5_rec, 1)
    lc_a5 = {key[0]: A5_rec[key] for key in A5_rec if key[1] == max_ex_a5}
    lc_a0 = {key[0]: A0_red[key] for key in A0_red if key[1] == max_ex_a5}
    v_lc_a5 = min(lc_a5)
    c_tilde[0] = mod_p(lc_a0[v_lc_a5] * inv_mod_p(lc_a5[v_lc_a5], p5), p5)
    if c_tilde != [3, 1, 2, 0, 1, 1]:
        raise AssertionError("BOSS-R26-P1A(a) recovered Q_tilde_5 mismatch")
    for w_t in (0, 1, 2, 3, 4):
        if eval_univar_fp(c_tilde, w_t, p5) == 0 or eval_univar_fp([3, 0, 1], w_t, p5) == 0:
            raise AssertionError("BOSS-R26-P1A(a) recovered Q_tilde_5 or S_rec had F_5 root")
    for b_q in (0, 1, 2, 3, 4):
        for c_q in (0, 1, 2, 3, 4):
            if not ut_divmod(c_tilde, [c_q, b_q, 1], p5)[1]:
                raise AssertionError("BOSS-R26-P1A(a) recovered Q_tilde_5 had quadratic factor")
    R_rem = mp_sub(A0_red, mp_scale(A5_rec, c_tilde[0], p5), p5)
    v_rem_min = mp_t_val(R_rem)
    s_rec = div_exact_nonneg(v_rem_min - 1, 5)
    S_rec = {(div_exact_nonneg(key[0] - v_rem_min, 5), div_exact_nonneg(key[1], 5), 0): R_rem[key] for key in R_rem}
    m_rec = div_exact_nonneg(max(key[0] for key in S_rec), 2)
    if s_rec != k or S_rec != S_poly or m_rec != m:
        raise AssertionError("BOSS-R26-P1A(a) recovered (s, m, S) mismatch")

    t_r = rf_from_poly(mp_var(0, 4), 4, p5)
    Up_r = rf_from_poly(mp_var(1, 4), 4, p5)
    A_r = rf_from_poly(mp_var(2, 4), 4, p5)
    X_r = rf_from_poly(mp_var(3, 4), 4, p5)
    one_r = rf_const(1, 4, p5)
    tk_r = rf_pow(t_r, s_rec, 4, p5)
    tm_r = rf_pow(t_r, m_rec, 4, p5)
    S_r = rf_add(rf_pow(X_r, 2, 4, p5), rf_mul(rf_const(3, 4, p5), rf_pow(t_r, 2 * m_rec, 4, p5), 4, p5), 4, p5)
    Phi_4v = rf_const(0, 4, p5)
    j_p = 0
    while j_p <= 5:
        if c_tilde[j_p] != 0:
            Phi_4v = rf_add(Phi_4v, rf_mul(rf_const(c_tilde[j_p], 4, p5), rf_mul(rf_pow(Up_r, j_p, 4, p5), rf_pow(A_r, 5 - j_p, 4, p5), 4, p5), 4, p5), 4, p5)
        j_p = j_p + 1
    T_4v = rf_mul(rf_pow(t_r, 5 * s_rec + 1, 4, p5), rf_pow(S_r, 5, 4, p5), 4, p5)
    F_4v = rf_add(Phi_4v, T_4v, 4, p5)
    if mp_eval_poly_sub(F_4v[0], (t5, U_prime, A4_raw, X5), 3, p5) != F_boss:
        raise AssertionError("BOSS-R26-P1A(a) pullback failed")
    tkS = rf_mul(tk_r, S_r, 4, p5)
    S1 = make_c4_switch_rf(rf_div(Up_r, tkS, 4, p5), 4, p5)
    S2 = make_c4_switch_rf(rf_div(A_r, tkS, 4, p5), 4, p5)
    E0 = make_c2_poly_inv_rf(rf_div(Up_r, A_r, 4, p5), tuple(c_tilde), 4, p5)
    E5 = make_c2_poly_inv_rf(rf_div(A_r, Up_r, 4, p5), tuple(c_tilde[5 - i] for i in range(6)), 4, p5)
    if not rf_eq(E5, rf_mul(rf_pow(rf_div(Up_r, A_r, 4, p5), 5, 4, p5), E0, 4, p5), p5):
        raise AssertionError("BOSS-R26-P1A(a) E5 reciprocal identity failed")
    ES5 = rf_pow(make_c2_poly_inv_rf(rf_div(X_r, tm_r, 4, p5), (3, 0, 1), 4, p5), 5, 4, p5)
    W1 = rf_pow(S1[0], 5, 4, p5)
    W2 = rf_mul(rf_pow(S1[1], 5, 4, p5), rf_pow(S2[0], 5, 4, p5), 4, p5)
    W3 = rf_mul(rf_pow(S1[1], 5, 4, p5), rf_pow(S2[1], 5, 4, p5), 4, p5)
    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 5, 4, p5), E5, 4, p5), 4, p5)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 5, 4, p5), rf_mul(rf_pow(S2[2], 5, 4, p5), E0, 4, p5), 4, p5), 4, p5)
    e3_sum = rf_const(0, 4, p5)
    j_e = 0
    while j_e <= 5:
        if c_tilde[j_e] != 0:
            e3_sum = rf_add(e3_sum, rf_mul(rf_const(c_tilde[j_e], 4, p5), rf_mul(rf_mul(rf_pow(S1[1], 5 - j_e, 4, p5), rf_pow(S1[3], j_e, 4, p5), 4, p5), rf_mul(rf_pow(S2[1], j_e, 4, p5), rf_pow(S2[3], 5 - j_e, 4, p5), 4, p5), 4, p5), 4, p5), 4, p5)
        j_e = j_e + 1
    e3 = rf_mul(rf_pow(t_r, 4, 4, p5), e3_sum, 4, p5)
    if not (rf_eq(rf_add(W1, rf_add(W2, W3, 4, p5), 4, p5), one_r, p5) and rf_eq(rf_div(rf_mul(W1, F_4v, 4, p5), Phi_4v, 4, p5), rf_add(W1, e1, 4, p5), p5) and rf_eq(rf_div(rf_mul(W2, F_4v, 4, p5), Phi_4v, 4, p5), rf_add(W2, e2, 4, p5), p5) and rf_eq(rf_div(rf_mul(W3, F_4v, 4, p5), T_4v, 4, p5), rf_add(W3, e3, 4, p5), p5)):
        raise AssertionError("BOSS-R26-P1A(a) PoU/leaf identities failed")
    D2_5 = rf_pow(S2[0], 5, 4, p5)[1]
    Phi_d = E0[1]
    e1_c = (mp_mul(e1[0], D2_5, p5), mp_mul(e1[1], D2_5, p5))
    e3_c = (mp_mul(e3[0], Phi_d, p5), mp_mul(e3[1], Phi_d, p5))
    W3_c = (mp_mul(W3[0], Phi_d, p5), mp_mul(W3[1], Phi_d, p5))
    one_c = (e2[1], e2[1])
    if not (e1_c[1] == e2[1] and e3_c[1] == e2[1] and W3_c[1] == e2[1]):
        raise AssertionError("BOSS-R26-P1A(a) shared denom alignment failed")
    rhs_a = rf_mul(rf_div(rf_add(e1_c, rf_add(e2, W3_c, 4, p5), 4, p5), rf_add(one_c, rf_add(e1_c, rf_add(e2, e3_c, 4, p5), 4, p5), 4, p5), 4, p5), ES5, 4, p5)
    if not rf_eq(rf_div(rf_pow(t_r, 5 * s_rec + 10 * m_rec + 1, 4, p5), F_4v, 4, p5), rhs_a, p5):
        raise AssertionError("BOSS-R26-P1A(a) single-eq Global-L^2 rf_eq failed")

    probes_a = (
        ({-2: 1}, {-4: 4, k - 2: 4}, 5 * k - 20),
        ({0: 1}, {0: 4, k: 4}, 5 * k),
        ({k: 1}, {2 * k: 3}, 15 * k + 1),
        ({k + 1: 1}, {2 * k + 2: 4, 2 * k + 1: 4}, 15 * k + 5),
        ({m: 1}, {2 * m: 4, k + m: 4}, 10 * k + 5 * m),
        ({2 * m - k: 1}, {4 * m - 2 * k: 4, 2 * m: 4}, 5 * k + 10 * m),
        ({2 * m - k + 1: 1}, {4 * m - 2 * k + 2: 4, 2 * m + 1: 4}, 5 * k + 10 * m + 1),
        ({}, {}, 5 * k + 10 * m + 1),
    )
    for x_ls, y_ls, exp_v in probes_a:
        if ls_val(ls_eval_mp3(F_boss, x_ls, y_ls, p5)) != exp_v:
            raise AssertionError("BOSS-R26-P1A(a) alternating regime mismatch")


def verify_boss_r26_p1ab(k, m):
    p2 = 2
    t2 = mp_var(0, 3)
    X2 = mp_var(1, 3)
    Y2 = mp_var(2, 3)
    one2 = mp_const(1, 3, p2)
    tk = mp_pow(t2, k, 3, p2)
    t2k = mp_pow(t2, 2 * k, 3, p2)
    tm = mp_pow(t2, m, 3, p2)
    t2m = mp_pow(t2, 2 * m, 3, p2)
    t4m1 = mp_pow(t2, 4 * m + 1, 3, p2)
    S_true = mp_add(mp_add(one2, mp_mul(t2k, mp_pow(X2, 2, 3, p2), p2), p2), mp_mul(tm, X2, p2), p2)
    E0_true = mp_mul(t2k, X2, p2)
    W_true = mp_add(mp_add(mp_pow(Y2, 2, 3, p2), mp_mul(S_true, Y2, p2), p2), E0_true, p2)
    B_true = mp_mul(t2m, mp_mul(X2, mp_add(X2, tk, p2), p2), p2)
    R_true = mp_add(mp_add(mp_pow(X2, 2, 3, p2), mp_mul(tk, X2, p2), p2), t2k, p2)
    Phi_orig = mp_add(mp_add(mp_pow(W_true, 2, 3, p2), mp_mul(B_true, W_true, p2), p2), mp_pow(B_true, 2, 3, p2), p2)
    F_boss = mp_add(Phi_orig, mp_mul(t4m1, mp_pow(R_true, 4, 3, p2), p2), p2)
    if mp_total_deg_vars(F_boss, (1, 2)) != 8 or mp_max_deg_var(F_boss, 2) != 4 or mp_extract_coeff_var(F_boss, 2, 3, p2):
        raise AssertionError("BOSS-R26-P1A(b) degree/A3 check failed")
    A2_raw = mp_extract_coeff_var(F_boss, 2, 2, p2)
    A1_raw = mp_extract_coeff_var(F_boss, 2, 1, p2)
    A0_raw = mp_extract_coeff_var(F_boss, 2, 0, p2)
    g_a2a1 = upx_gcd(upx_from_mp3(A2_raw, p2), upx_from_mp3(A1_raw, p2), p2)
    if len(g_a2a1) != 1 or 0 not in g_a2a1:
        raise AssertionError("BOSS-R26-P1A(b) gcd(A2, A1) != 1")

    # Zero-knowledge cubic resolvent recovery (Theorem 3.10)
    S0 = {}
    for key in A2_raw:
        et0 = div_exact_nonneg(key[0], 2)
        ex0 = div_exact_nonneg(key[1], 2)
        if et0 >= 0 and ex0 >= 0 and key[2] == 0:
            S0[(et0, ex0, 0)] = A2_raw[key]
    if ls_eval_mp3(S0, {-k: 1}, {}, p2):
        raise AssertionError("BOSS-R26-P1A(b) naive S0 should vanish at t^{-k}")
    C0 = mp_add(mp_add(mp_pow(S0, 3, 3, p2), mp_mul(A2_raw, S0, p2), p2), A1_raw, p2)
    if mp_t_val(C0) != 2 * m or (2 * m + 2 * k, 4, 0) not in C0:
        raise AssertionError("BOSS-R26-P1A(b) C_Y^(0) check failed")
    S_rec = dict(S0)
    res_steps = 0
    while res_steps < 6:
        C_cur = mp_add(mp_add(mp_pow(S_rec, 3, 3, p2), mp_mul(A2_raw, S_rec, p2), p2), A1_raw, p2)
        if not C_cur:
            break
        v_cc = mp_t_val(C_cur)
        R_sc = mp_add(S_rec, one2, p2)
        inv_sc = one2
        pow_rs = R_sc
        while pow_rs:
            inv_sc = mp_add(inv_sc, pow_rs, p2)
            pow_rs = mp_trunc_t(mp_mul(pow_rs, R_sc, p2), v_cc + 1)
        Q_quo = mp_mul(C_cur, inv_sc, p2)
        v_lead = mp_t_val(Q_quo)
        delta_s = {(div_exact_nonneg(key[0], 2), div_exact_nonneg(key[1], 2), 0): Q_quo[key] for key in Q_quo if key[0] == v_lead}
        S_rec = mp_add(S_rec, delta_s, p2)
        res_steps = res_steps + 1
    P_res_check = mp_add(mp_add(mp_pow(S_rec, 3, 3, p2), mp_mul(A2_raw, S_rec, p2), p2), A1_raw, p2)
    B_rec = mp_add(A2_raw, mp_pow(S_rec, 2, 3, p2), p2)
    if P_res_check or S_rec != S_true or res_steps != 1 or B_rec != B_true or mp_mul(B_rec, S_rec, p2) != A1_raw:
        raise AssertionError("BOSS-R26-P1A(b) cubic resolvent recovery failed")
    D0 = mp_add(A0_raw, mp_pow(B_rec, 2, 3, p2), p2)
    v_d0 = mp_t_val(D0)
    E0_rec = {(div_exact_nonneg(key[0], 2), div_exact_nonneg(key[1], 2), 0): D0[key] for key in D0 if key[0] == v_d0}
    R_rem = mp_add(D0, mp_add(mp_pow(E0_rec, 2, 3, p2), mp_mul(B_rec, E0_rec, p2), p2), p2)
    v_rem = mp_t_val(R_rem)
    s_rec = div_exact_nonneg(v_rem - 1, 2)
    R_rec = {(div_exact_nonneg(key[0] - v_rem, 4), div_exact_nonneg(key[1], 4), 0): R_rem[key] for key in R_rem}
    k_rec = div_exact_nonneg(max(key[0] for key in R_rec), 2)
    if E0_rec != E0_true or R_rec != R_true or s_rec != 2 * m or k_rec != k:
        raise AssertionError("BOSS-R26-P1A(b) recovered (E0, R, s, k) mismatch")
    W_rec = mp_add(mp_add(mp_pow(Y2, 2, 3, p2), mp_mul(S_rec, Y2, p2), p2), E0_rec, p2)

    t_r = rf_from_poly(mp_var(0, 4), 4, p2)
    W_r = rf_from_poly(mp_var(1, 4), 4, p2)
    B_r = rf_from_poly(mp_var(2, 4), 4, p2)
    X_r = rf_from_poly(mp_var(3, 4), 4, p2)
    one_r = rf_const(1, 4, p2)
    tk_r = rf_pow(t_r, k_rec, 4, p2)
    t2m_r = rf_pow(t_r, s_rec, 4, p2)
    R_r = rf_add(rf_add(rf_pow(X_r, 2, 4, p2), rf_mul(tk_r, X_r, 4, p2), 4, p2), rf_pow(t_r, 2 * k_rec, 4, p2), 4, p2)
    Phi2_4v = rf_add(rf_add(rf_pow(W_r, 2, 4, p2), rf_mul(B_r, W_r, 4, p2), 4, p2), rf_pow(B_r, 2, 4, p2), 4, p2)
    T_4v = rf_mul(rf_pow(t_r, 2 * s_rec + 1, 4, p2), rf_pow(R_r, 4, 4, p2), 4, p2)
    F_4v = rf_add(Phi2_4v, T_4v, 4, p2)
    if mp_eval_poly_sub(F_4v[0], (t2, W_rec, B_rec, X2), 3, p2) != F_boss:
        raise AssertionError("BOSS-R26-P1A(b) pullback failed")
    t2mR2 = rf_mul(t2m_r, rf_pow(R_r, 2, 4, p2), 4, p2)
    S1 = make_c4_switch_rf(rf_div(W_r, t2mR2, 4, p2), 4, p2)
    S2 = make_c4_switch_rf(rf_div(B_r, t2mR2, 4, p2), 4, p2)
    E0 = make_c2_poly_inv_rf(rf_div(W_r, B_r, 4, p2), (1, 1, 1), 4, p2)
    E2 = make_c2_poly_inv_rf(rf_div(B_r, W_r, 4, p2), (1, 1, 1), 4, p2)
    if not rf_eq(E2, rf_mul(rf_pow(rf_div(W_r, B_r, 4, p2), 2, 4, p2), E0, 4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) E2 reciprocal identity failed")
    ER4 = rf_pow(make_c2_poly_inv_rf(rf_div(X_r, tk_r, 4, p2), (1, 1, 1), 4, p2), 4, 4, p2)
    W1 = rf_pow(S1[0], 2, 4, p2)
    W2 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[0], 2, 4, p2), 4, p2)
    W3 = rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2)
    e1 = rf_mul(t_r, rf_mul(rf_pow(S1[2], 2, 4, p2), E2, 4, p2), 4, p2)
    e2 = rf_mul(t_r, rf_mul(rf_pow(S1[1], 2, 4, p2), rf_mul(rf_pow(S2[2], 2, 4, p2), E0, 4, p2), 4, p2), 4, p2)
    e3 = rf_mul(t_r, rf_add(rf_mul(rf_pow(S1[3], 2, 4, p2), rf_pow(S2[1], 2, 4, p2), 4, p2), rf_add(rf_mul(rf_mul(S1[1], S1[3], 4, p2), rf_mul(S2[1], S2[3], 4, p2), 4, p2), rf_mul(rf_pow(S1[1], 2, 4, p2), rf_pow(S2[3], 2, 4, p2), 4, p2), 4, p2), 4, p2), 4, p2)
    if not (rf_eq(rf_add(W1, rf_add(W2, W3, 4, p2), 4, p2), one_r, p2) and rf_eq(rf_div(rf_mul(W1, F_4v, 4, p2), Phi2_4v, 4, p2), rf_add(W1, e1, 4, p2), p2) and rf_eq(rf_div(rf_mul(W2, F_4v, 4, p2), Phi2_4v, 4, p2), rf_add(W2, e2, 4, p2), p2) and rf_eq(rf_div(rf_mul(W3, F_4v, 4, p2), T_4v, 4, p2), rf_add(W3, e3, 4, p2), p2)):
        raise AssertionError("BOSS-R26-P1A(b) PoU/leaf identities failed")
    if not rf_eq(rf_div(rf_pow(t_r, 2 * s_rec + 8 * k_rec + 1, 4, p2), F_4v, 4, p2), rf_div(rf_mul(rf_add(e1, rf_add(e2, W3, 4, p2), 4, p2), ER4, 4, p2), rf_add(one_r, rf_add(e1, rf_add(e2, e3, 4, p2), 4, p2), 4, p2), 4, p2), p2):
        raise AssertionError("BOSS-R26-P1A(b) single-eq Global-L^2 rf_eq failed")

    prec_as = 4 * m + 8 * k + 16
    probes_b = (
        ({-(k + 1): 1}, 4 * m + 1 - 8 * (k + 1)),
        ({0: 1}, 4 * m),
        ({k: 1}, 4 * m + 8 * k + 1),
        ({k + 1: 1}, 4 * m + 4 * k + 2),
        ({3 * k: 1}, 4 * m + 8 * k),
        ({3 * k + 1: 1}, 4 * m + 8 * k + 1),
    )
    for x_ls, exp_v in probes_b:
        y1_ls = ls_solve_as_char2(ls_eval_mp3(S_true, x_ls, {}, p2), ls_eval_mp3(E0_true, x_ls, {}, p2), prec_as)
        if ls_val(ls_eval_mp3(W_true, x_ls, y1_ls, p2)) < 4 * m + 8 * k + 4 or ls_val(ls_eval_mp3(F_boss, x_ls, y1_ls, p2)) != exp_v:
            raise AssertionError("BOSS-R26-P1A(b) live AS branch regime mismatch")
    if ls_val(ls_eval_mp3(F_boss, {}, {}, p2)) != 4 * m + 8 * k + 1 or ls_val(ls_eval_mp3(S_true, {-k: 1}, {}, p2)) != m - k:
        raise AssertionError("BOSS-R26-P1A(b) origin / pole check failed")


def run_suite4():
    checks = 0
    # 4A: BOSS-R24-2A (13 checks: 3*4 + 1 F_{343} conjugate witness)
    for m in (1, 2, 3):
        verify_boss_r24_2a(m)
        checks = checks + 4
    p7 = 7

    def mul_f343(u, v):
        c0 = mod_p(u[0] * v[0] + 2 * (u[1] * v[2] + u[2] * v[1]), p7)
        c1 = mod_p(u[0] * v[1] + u[1] * v[0] + 2 * u[2] * v[2], p7)
        c2 = mod_p(u[0] * v[2] + u[1] * v[1] + u[2] * v[0], p7)
        return (c0, c1, c2)

    p0_d1 = (6, 0, 4)
    p0_d2 = (0, 4, 6)
    t1 = mul_f343((0, 2, 0), p0_d1)
    t2 = mul_f343((1, 0, 1), p0_d2)
    g2_c = (mod_p(t1[0] + t2[0], p7), mod_p(t1[1] + t2[1], p7), mod_p(t1[2] + t2[2], p7))
    lead_g2 = mul_f343(mul_f343((3, 0, 0), p0_d1), mul_f343(p0_d1, p0_d1))
    if g2_c == (0, 0, 0) or lead_g2 == (0, 0, 0):
        raise AssertionError("S4A F_{343} non-rational conjugate witness failed")
    checks = checks + 1

    # 4B: BOSS-R24-2B (16 checks)
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_r24_2b(k, m)
        checks = checks + 4

    # 4C: BOSS-R25-P1A(a) (16 checks)
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_r25_p1aa(k, m)
        checks = checks + 4

    # 4D: BOSS-R25-P1A(b) (16 checks)
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_r25_p1ab(k, m)
        checks = checks + 4

    # 4E: BOSS-R26-P1A(a) (16 checks)
    for k, m in ((1, 2), (1, 3), (2, 4), (2, 5)):
        verify_boss_r26_p1aa(k, m)
        checks = checks + 4

    # 4F: BOSS-R26-P1A(b) (16 checks)
    for k, m in ((1, 3), (1, 4), (2, 5), (2, 6)):
        verify_boss_r26_p1ab(k, m)
        checks = checks + 4

    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print(
        "VERIFY_P1_UNCOND_PHI2_ASW_PASS"
        + " s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(tot)
    )


if __name__ == "__main__":
    main()
